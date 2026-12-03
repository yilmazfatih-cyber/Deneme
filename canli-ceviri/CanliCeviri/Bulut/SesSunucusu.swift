import Foundation

/// Seslendirme istekleri: çerez ve önbellek tutmayan oturum; bağlantı yoksa beklemeden hata verir.
private let sesOturumu: URLSession = {
    let ayar = URLSessionConfiguration.ephemeral
    ayar.waitsForConnectivity = false
    ayar.timeoutIntervalForRequest = sesSunucuSuresi
    ayar.timeoutIntervalForResource = sesSunucuSuresi
    return URLSession(configuration: ayar)
}()

/// Soniox seslendirmesi (S04): çeviri metni geçici anahtar sunucusunun `/v1/ses` uç noktasına gider; sunucu aboneliği
/// doğrular, maliyeti haftalık kotadan düşer ve Soniox TTS'in ürettiği MP3'ü döndürür. Uzun ömürlü Soniox anahtarı
/// uygulamada yoktur.
///
/// Sözleşme: `POST <sunucu>/v1/ses`, gövde `{"islem": "<JWS>", "metin": "...", "dil": "tr"}`. 200: gövde `audio/mpeg`,
/// başlıklarda `X-Kalan-Sn` ve `X-Donem-Bitis-Ms`. Hata gövdesi `/v1/oturum` ile aynıdır (`AnahtarSunucusu.yanitiCoz`).
///
/// Metin, imzalı işlem ve ses verisi hiçbir kayda yazılmaz; Tanılama'ya yalnız süre ve hata kodu yazılır (ilke 3).
enum SesSunucusu {
    static let yol = "/v1/ses"
    /// Sunucunun kabul ettiği en uzun metin (karakter); daha uzun çeviri kırpılmaz, cihaz sesiyle okunur.
    static let metinSiniri = 600

    /// Uç noktanın adresi; yalnız `https` (bkz. `AnahtarSunucusu.adres`).
    static func adres(kok: String) -> URL? {
        guard let oturum = AnahtarSunucusu.adres(kok: kok) else { return nil }
        return URL(string: oturum.absoluteString.replacingOccurrences(of: AnahtarSunucusu.yol, with: yol))
    }

    /// İstek gövdesi. `islem` yalnız burada, gövdede yer alır.
    static func istekGovdesi(islem: String, metin: String, dil: String) -> Data? {
        guard !islem.isEmpty, !metin.isEmpty, !dil.isEmpty else { return nil }
        return try? JSONSerialization.data(withJSONObject: ["islem": islem, "metin": metin, "dil": dil])
    }

    /// Çeviri metnini MP3'e çevirir; kalan kotayı `Kota`'ya yazar. Alınamazsa `AnahtarHatasi` fırlatır.
    @MainActor
    static func sesAl(_ metin: String, dil: String) async throws -> Data {
        guard metin.count <= metinSiniri else { throw AnahtarHatasi.gecersizIstek }
        guard let adres = adres(kok: sunucuAdresi) else { throw AnahtarHatasi.ulasilamadi(kod: "adres_gecersiz") }
        guard let islem = await Abonelik.imzaliIslem(),
              let govde = istekGovdesi(islem: islem, metin: metin, dil: dil) else {
            throw AnahtarHatasi.abonelikYok
        }
        let sonuc = await gonder(govde, adres)
        switch sonuc {
        case .success(let yanit):
            if let kalan = yanit.kalanSn {
                Kota.ortak.guncelle(kalanSn: kalan, donemBitisMs: yanit.donemBitisMs)
            }
            return yanit.ses
        case .failure(let hata):
            if case .sinirDoldu(let donemBitisMs) = hata {
                Kota.ortak.guncelle(kalanSn: 0, donemBitisMs: donemBitisMs)
            }
            throw hata
        }
    }

    struct Yanit: Sendable {
        let ses: Data
        let kalanSn: Int?
        let donemBitisMs: Int?
    }

    /// İsteği gönderir ve yanıtı çözer (ana aktör dışında). Ağ hatasında yalnız alan/kod alınır (ilke 3).
    private static func gonder(_ govde: Data, _ adres: URL) async -> Result<Yanit, AnahtarHatasi> {
        var istek = URLRequest(url: adres)
        istek.httpMethod = "POST"
        istek.timeoutInterval = sesSunucuSuresi
        istek.setValue("application/json", forHTTPHeaderField: "Content-Type")
        istek.httpBody = govde
        do {
            let (veri, yanit) = try await sesOturumu.data(for: istek)
            let http = yanit as? HTTPURLResponse
            return yanitiCoz(durum: http?.statusCode ?? 0,
                             icerikTuru: http?.value(forHTTPHeaderField: "Content-Type"),
                             kalan: http?.value(forHTTPHeaderField: "X-Kalan-Sn"),
                             donemBitis: http?.value(forHTTPHeaderField: "X-Donem-Bitis-Ms"),
                             retryAfter: http?.value(forHTTPHeaderField: "Retry-After"),
                             govde: veri)
        } catch {
            let n = error as NSError
            return .failure(.ulasilamadi(kod: "ag \(n.domain)/\(n.code)"))
        }
    }

    /// Saf çözücü (test edilebilir): 200 + `audio/*` ses verisidir; geri kalan her yanıt `/v1/oturum` hata biçimidir.
    static func yanitiCoz(durum: Int, icerikTuru: String?, kalan: String?, donemBitis: String?,
                          retryAfter: String?, govde: Data) -> Result<Yanit, AnahtarHatasi> {
        if durum == 200, let tur = icerikTuru?.lowercased(), tur.hasPrefix("audio/"), !govde.isEmpty {
            let kalanSn = kalan.flatMap { Int($0.trimmingCharacters(in: .whitespaces)) }.map { max(0, $0) }
            let bitis = donemBitis.flatMap { Int($0.trimmingCharacters(in: .whitespaces)) }.flatMap { $0 > 0 ? $0 : nil }
            return .success(Yanit(ses: govde, kalanSn: kalanSn, donemBitisMs: bitis))
        }
        switch AnahtarSunucusu.yanitiCoz(durum: durum, govde: govde, retryAfter: retryAfter) {
        case .failure(let hata):
            return .failure(hata)
        case .success:
            return .failure(.ulasilamadi(kod: "http_\(durum)_ses_yok"))
        }
    }
}
