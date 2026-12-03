// Worker bağlamaları ve yapılandırmanın okunması.

import type { AbonelikSayaci, IpSayaci } from './sayac'

export interface Env {
  SAYAC: DurableObjectNamespace<AbonelikSayaci>
  IP_SAYAC: DurableObjectNamespace<IpSayaci>
  // Gizli değerler (yalnız `wrangler secret put`; depoya yazılmaz).
  SONIOX_API_KEY?: string
  OZET_TUZU?: string
  // wrangler.toml [vars]
  PAKET_KIMLIGI?: string
  URUN_KIMLIGI?: string
  DONEM_SANIYE?: string
  SANDBOX_GUNLUK_SANIYE?: string
  OTURUM_SANIYE?: string
  SANDBOX_IZINLI?: string
  // Dolar cinsinden bütçe (S04). Verilirse saniye bütçesinin yerine geçer (bkz. `ayarlariOku`).
  HAFTALIK_BUTCE_DOLAR?: string
  DENEME_BUTCE_DOLAR?: string
  STT_DOLAR_SAAT?: string
  TTS_MIKRODOLAR_KARAKTER?: string
  SONIOX_SES?: string
}

export interface Ayarlar {
  sonioxAnahtari: string
  ozetTuzu: string
  paketKimligi: string
  urunKimligi: string
  /** Production: abonelik dönemi (bir yenilemeden ötekine) başına bütçe (sn). */
  donemSaniye: number
  /** Sandbox: UTC günü başına bütçe (sn). */
  sandboxGunlukSaniye: number
  /** Tek anahtarın (dilimin) en uzun süresi (sn). */
  oturumSaniye: number
  sandboxIzinli: boolean
  /**
   * Ücretsiz deneme dönemi (işlemde `offerDiscountType = FREE_TRIAL`) başına bütçe (sn). Yapılandırılmadıysa `null`:
   * deneme dönemi de tam dönem bütçesini alır (eski davranış).
   */
  denemeSaniye: number | null
  /** Seslendirmede karakter başına bütçeden düşülen süre (sn; kesirli). Konuşma tanımanın saniye maliyetine göre. */
  sesSaniyeKarakter: number
  /** Soniox TTS sesi. */
  sonioxSes: string
}

/**
 * Bütçe dolar olarak verildiğinde saniyeye çevirmek için konuşma tanıma + çevirinin saatlik maliyeti (dolar).
 * Soniox gerçek zamanlı tanıma 0,12 $/saat; çeviri çıktısı (metin jetonları) ile birlikte ~0,18 $/saat varsayılır.
 */
const VARSAYILAN_STT_DOLAR_SAAT = 0.18
/** Soniox TTS: 0,70 $ / saat üretilen ses ≈ 50 000 karakter → karakter başına 14 mikrodolar. */
const VARSAYILAN_TTS_MIKRODOLAR_KARAKTER = 14
const VARSAYILAN_SES = 'Adrian'

/** Bir anahtar için verilebilecek en kısa süre; kalan bütçe bundan azsa anahtar verilmez. */
export const EN_KISA_OTURUM_SN = 30
/** Soniox'un `max_session_duration_seconds` üst sınırı. */
const EN_UZUN_OTURUM_SN = 18_000
/** Dönem bütçesinin üst sınırı: bir haftanın saniye sayısı (ürün haftalık üyeliktir). */
const EN_BUYUK_DONEM_SN = 604_800
const EN_KISA_TUZ = 16

function metin(deger: string | undefined): string | null {
  const kirpilmis = typeof deger === 'string' ? deger.trim() : ''
  return kirpilmis === '' ? null : kirpilmis
}

function saniye(deger: string | undefined, varsayilan: number, enAz: number, enCok: number): number | null {
  const ham = metin(deger)
  if (ham === null) return varsayilan
  if (!/^\d{1,6}$/.test(ham)) return null
  const sayi = Number(ham)
  return sayi >= enAz && sayi <= enCok ? sayi : null
}

/** Ondalıklı, eksi olmayan sayı ("0.80", "14"); boşsa `varsayilan`, bozuksa ya da aralık dışıysa `null`. */
function ondalik(deger: string | undefined, varsayilan: number | null, enCok: number): number | null | undefined {
  const ham = metin(deger)
  if (ham === null) return varsayilan
  if (!/^\d{1,4}(\.\d{1,6})?$/.test(ham)) return undefined
  const sayi = Number(ham)
  return Number.isFinite(sayi) && sayi >= 0 && sayi <= enCok ? sayi : undefined
}

/** Dolar bütçesini, konuşma tanımanın saniye maliyetine göre saniyeye çevirir (aşağı yuvarlanır). */
function dolardanSaniye(dolar: number, sttDolarSaat: number, enCok: number): number {
  return Math.min(enCok, Math.floor((dolar / sttDolarSaat) * 3600))
}

/**
 * Yapılandırmayı okur. Zorunlu bir değer eksik ya da bozuksa `null` döner; çağıran `sunucu_hatasi` verir.
 * `OZET_TUZU` yoksa başka bir değerden türetilmez.
 */
export function ayarlariOku(env: Env): Ayarlar | null {
  const sonioxAnahtari = metin(env.SONIOX_API_KEY)
  const ozetTuzu = metin(env.OZET_TUZU)
  const paketKimligi = metin(env.PAKET_KIMLIGI)
  const urunKimligi = metin(env.URUN_KIMLIGI)
  // Varsayılan dönem bütçesi 160 dakika: haftalık fiyat / 10 / saatlik Soniox maliyeti (bkz. README, "Sınırlar").
  const saniyeButcesi = saniye(env.DONEM_SANIYE, 9600, 0, EN_BUYUK_DONEM_SN)
  const sandboxGunlukSaniye = saniye(env.SANDBOX_GUNLUK_SANIYE, 1800, 0, 86_400)
  const oturumSaniye = saniye(env.OTURUM_SANIYE, 120, EN_KISA_OTURUM_SN, EN_UZUN_OTURUM_SN)

  // S04: bütçe dolar olarak verilebilir. Saniyeye konuşma tanımanın saatlik maliyetiyle çevrilir; seslendirme
  // karakter başına aynı birime (saniye eşdeğeri) çevrilip aynı bütçeden düşülür.
  const sttDolarSaat = ondalik(env.STT_DOLAR_SAAT, VARSAYILAN_STT_DOLAR_SAAT, 100)
  const ttsMikrodolar = ondalik(env.TTS_MIKRODOLAR_KARAKTER, VARSAYILAN_TTS_MIKRODOLAR_KARAKTER, 10_000)
  const haftalikDolar = ondalik(env.HAFTALIK_BUTCE_DOLAR, null, 1000)
  const denemeDolar = ondalik(env.DENEME_BUTCE_DOLAR, null, 1000)
  if (
    sttDolarSaat === undefined ||
    sttDolarSaat === null ||
    sttDolarSaat <= 0 ||
    ttsMikrodolar === undefined ||
    ttsMikrodolar === null ||
    haftalikDolar === undefined ||
    denemeDolar === undefined
  ) {
    return null
  }
  // Öncelik: açıkça verilen DONEM_SANIYE → HAFTALIK_BUTCE_DOLAR → varsayılan 9600 sn.
  const donemSaniyeVerildi = metin(env.DONEM_SANIYE) !== null
  const donemSaniye =
    saniyeButcesi === null || donemSaniyeVerildi || haftalikDolar === null
      ? saniyeButcesi
      : dolardanSaniye(haftalikDolar, sttDolarSaat, EN_BUYUK_DONEM_SN)
  const denemeSaniye = denemeDolar === null ? null : dolardanSaniye(denemeDolar, sttDolarSaat, EN_BUYUK_DONEM_SN)
  // 1 sn tanıma = sttDolarSaat / 3600 dolar; karakter başına saniye eşdeğeri = (mikrodolar / 1e6) / (dolar / sn).
  const sesSaniyeKarakter = ttsMikrodolar / 1e6 / (sttDolarSaat / 3600)

  if (
    sonioxAnahtari === null ||
    ozetTuzu === null ||
    ozetTuzu.length < EN_KISA_TUZ ||
    paketKimligi === null ||
    urunKimligi === null ||
    donemSaniye === null ||
    sandboxGunlukSaniye === null ||
    oturumSaniye === null
  ) {
    return null
  }
  return {
    sonioxAnahtari,
    ozetTuzu,
    paketKimligi,
    urunKimligi,
    donemSaniye,
    sandboxGunlukSaniye,
    oturumSaniye,
    sandboxIzinli: metin(env.SANDBOX_IZINLI) === 'true',
    denemeSaniye,
    sesSaniyeKarakter,
    sonioxSes: metin(env.SONIOX_SES) ?? VARSAYILAN_SES,
  }
}
