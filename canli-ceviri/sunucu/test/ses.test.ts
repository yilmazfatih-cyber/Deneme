// S04: dolar bütçesi, ücretsiz deneme bütçesi ve POST /v1/ses (Soniox TTS) testleri. Workers çalışma zamanında
// koşar; Durable Object'ler gerçektir, Soniox sahtedir. Kayıt biçimi testleri oturum.test.ts'te kalır (orada yalnız
// `olay: oturum` kayıtları beklenir); bu dosya kendi kayıtlarını ayrıca denetler.

import { env as calismaOrtami } from 'cloudflare:workers'
import { afterEach, beforeAll, describe, expect, it, vi } from 'vitest'
import type { Env } from '../src/ayarlar'
import { kokuHazirla } from '../src/jws'
import { DAKIKADA_SES_ISTEGI } from '../src/sayac'
import type { GetirIslevi } from '../src/soniox'
import { type Isleyici, SES_METIN_SINIRI, isleyiciOlustur } from '../src/uygulama'
import { type Zincir, jwsImzala, x5c, zincirUret } from './destek'

const env = calismaOrtami as unknown as Env
const SONIOX_ANAHTARI = env.SONIOX_API_KEY ?? ''
const GUN_MS = 86_400_000
const T0 = Date.UTC(2026, 11, 3, 12, 0, 0)
/** wrangler.toml: 0,80 $ / (0,18 $/saat) = 16 000 sn; deneme 0,10 $ = 2000 sn; Sandbox günlük 1800 sn; dilim 120 sn. */
const HAFTALIK_SN = 16_000
const DENEME_SN = 2000
const SANDBOX_SN = 1800
const DILIM_SN = 120
/** Karakter başına saniye eşdeğeri: 14 µ$ / (0,18 $ / 3600 sn) = 0,28 sn. */
const SN_KARAKTER = 0.28

let saat = T0
let zincir: Zincir
let isleyici: Isleyici
let kimlikSayaci = 0
let ipSayaci = 0

interface Cagri {
  adres: string
  govde: Record<string, unknown>
  yetki: string | null
}
const cagrilar: Cagri[] = []
const SAHTE_MP3 = new Uint8Array([0x49, 0x44, 0x33, 0x04, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xff, 0xfb])

function sonioxBasarili(adres: string): Response {
  if (adres.startsWith('https://tts-rt.soniox.com/')) {
    return new Response(SAHTE_MP3, { status: 200, headers: { 'Content-Type': 'audio/mpeg' } })
  }
  return Response.json({ api_key: `temp:ses-testi-${cagrilar.length}` }, { status: 201 })
}
let sonioxYaniti: (adres: string) => Response = sonioxBasarili

const sahteGetir: GetirIslevi = async (adres, secenekler) => {
  cagrilar.push({
    adres,
    govde: JSON.parse(String(secenekler.body)) as Record<string, unknown>,
    yetki: new Headers(secenekler.headers).get('Authorization'),
  })
  return sonioxYaniti(adres)
}

const kayitlar: string[] = []
const metinler: string[] = []

function yeniKimlik(): string {
  return String(2_000_000_990_000_000 + ++kimlikSayaci)
}

function yuk(degisiklik: Record<string, unknown> = {}): Record<string, unknown> {
  return {
    transactionId: String(2_000_000_995_000_000 + kimlikSayaci),
    originalTransactionId: yeniKimlik(),
    bundleId: 'com.yilmazfatih.canliceviri',
    productId: 'canliceviri.haftalik',
    type: 'Auto-Renewable Subscription',
    environment: 'Production',
    purchaseDate: saat - GUN_MS,
    expiresDate: saat + 6 * GUN_MS,
    signedDate: saat - 1000,
    inAppOwnershipType: 'PURCHASED',
    ...degisiklik,
  }
}

function islem(degisiklik: Record<string, unknown> = {}): Promise<string> {
  return jwsImzala(
    { alg: 'ES256', x5c: x5c(zincir.yaprak, zincir.ara, zincir.kok) },
    yuk(degisiklik),
    zincir.yaprak.anahtarlar.privateKey,
  )
}

function istek(yol: string, govde: Record<string, unknown>, ortam: Env = env): Promise<Response> {
  return isleyici(
    new Request(`https://sunucu.test${yol}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', 'CF-Connecting-IP': `2001:db8:5e5::${(++ipSayaci).toString(16)}` },
      body: JSON.stringify(govde),
    }),
    ortam,
  )
}

async function oturum(jws: string, ortam: Env = env): Promise<Record<string, unknown>> {
  const yanit = await istek('/v1/oturum', { islem: jws }, ortam)
  const govde = (await yanit.json()) as Record<string, unknown>
  return { durum: yanit.status, ...govde }
}

beforeAll(async () => {
  for (const ad of ['log', 'info', 'warn', 'error', 'debug'] as const) {
    vi.spyOn(console, ad).mockImplementation((...parcalar: unknown[]) => {
      kayitlar.push(parcalar.map((parca) => (typeof parca === 'string' ? parca : JSON.stringify(parca))).join(' '))
    })
  }
  zincir = await zincirUret(T0, 'Ses Test Kok')
  isleyici = isleyiciOlustur({ kok: kokuHazirla(zincir.kok.der), simdi: () => saat, getir: sahteGetir })
})

afterEach(() => {
  saat = T0
  sonioxYaniti = sonioxBasarili
  cagrilar.length = 0
})

describe('dolar bütçesi', () => {
  it('haftalık 0,80 $ → 16 000 sn eşdeğeri; ilk dilimden sonra 15 880 kalır', async () => {
    const bitis = saat + 6 * GUN_MS
    expect(await oturum(await islem({ expiresDate: bitis }))).toMatchObject({
      durum: 200,
      sure_sn: DILIM_SN,
      kalan_sn: HAFTALIK_SN - DILIM_SN,
      donem_bitis_ms: bitis,
    })
  })

  it('ücretsiz deneme dönemi 0,10 $ alır; ücretli döneme geçince 0,80 $ ile yenilenir', async () => {
    const kimlik = yeniKimlik()
    const denemeBitis = saat + 3 * GUN_MS
    const deneme = await islem({
      originalTransactionId: kimlik,
      expiresDate: denemeBitis,
      offerType: 1,
      offerDiscountType: 'FREE_TRIAL',
      price: 0,
    })
    expect(await oturum(deneme)).toMatchObject({ durum: 200, kalan_sn: DENEME_SN - DILIM_SN, donem_bitis_ms: denemeBitis })

    const ucretliBitis = denemeBitis + 7 * GUN_MS
    const ucretli = await islem({ originalTransactionId: kimlik, expiresDate: ucretliBitis })
    expect(await oturum(ucretli)).toMatchObject({ durum: 200, kalan_sn: HAFTALIK_SN - DILIM_SN })
  })

  it('ücretli tanıtım teklifi (PAY_AS_YOU_GO) deneme sayılmaz', async () => {
    const jws = await islem({ offerType: 1, offerDiscountType: 'PAY_AS_YOU_GO', price: 990 })
    expect(await oturum(jws)).toMatchObject({ kalan_sn: HAFTALIK_SN - DILIM_SN })
  })

  it('deneme bütçesi dolunca sinir_doldu ve dönem sonu döner', async () => {
    const denemeBitis = saat + 3 * GUN_MS
    const jws = await islem({ expiresDate: denemeBitis, offerType: 1, offerDiscountType: 'FREE_TRIAL' })
    const kucuk = { ...env, DENEME_BUTCE_DOLAR: '0.006' } as Env // 0,006 $ = 120 sn: tek dilim
    expect(await oturum(jws, kucuk)).toMatchObject({ durum: 200, kalan_sn: 0 })
    expect(await oturum(jws, kucuk)).toMatchObject({ durum: 429, hata: 'sinir_doldu', donem_bitis_ms: denemeBitis })
  })

  it('Sandbox: deneme varsa günlük bütçeyle denemenin küçüğü', async () => {
    const jws = await islem({ environment: 'Sandbox', offerType: 1, offerDiscountType: 'FREE_TRIAL' })
    expect(await oturum(jws)).toMatchObject({ kalan_sn: Math.min(SANDBOX_SN, DENEME_SN) - DILIM_SN })
  })
})

describe('POST /v1/ses', () => {
  it('MP3 döner; maliyet karakter sayısından düşülür ve Soniox TTS isteği doğrudur', async () => {
    const metin = 'Lütfen biletinizi yanınızda bulundurun.'
    const karakter = [...metin].length
    const yanit = await istek('/v1/ses', { islem: await islem(), metin, dil: 'tr' })
    expect(yanit.status).toBe(200)
    expect(yanit.headers.get('Content-Type')).toBe('audio/mpeg')
    expect(yanit.headers.get('Cache-Control')).toBe('no-store')
    expect(new Uint8Array(await yanit.arrayBuffer())).toEqual(SAHTE_MP3)
    const maliyet = Math.ceil(karakter * SN_KARAKTER - 1e-9)
    expect(yanit.headers.get('X-Kalan-Sn')).toBe(String(HAFTALIK_SN - maliyet))

    expect(cagrilar).toHaveLength(1)
    const cagri = cagrilar[0]!
    expect(cagri.adres).toBe('https://tts-rt.soniox.com/tts')
    expect(cagri.yetki).toBe(`Bearer ${SONIOX_ANAHTARI}`)
    expect(cagri.govde).toMatchObject({ model: 'tts-rt-v2', language: 'tr', voice: 'Adrian', audio_format: 'mp3', text: metin })
    expect(cagri.govde.client_reference_id).toMatch(/^[0-9a-f]{24}$/)
  })

  it('seslendirme ve tanıma aynı bütçeden düşer', async () => {
    const kimlik = yeniKimlik()
    const bitis = saat + 6 * GUN_MS
    const metin = 'a'.repeat(100) // 100 × 0,28 = 28 sn
    const ses = await istek('/v1/ses', { islem: await islem({ originalTransactionId: kimlik, expiresDate: bitis }), metin, dil: 'en' })
    expect(ses.headers.get('X-Kalan-Sn')).toBe(String(HAFTALIK_SN - 28))
    expect(await oturum(await islem({ originalTransactionId: kimlik, expiresDate: bitis }))).toMatchObject({
      kalan_sn: HAFTALIK_SN - 28 - DILIM_SN,
    })
  })

  it('metin yok, boş, çok uzun ya da dil bozuksa 400', async () => {
    const jws = await islem()
    for (const govde of [
      { islem: jws, dil: 'tr' },
      { islem: jws, metin: '   ', dil: 'tr' },
      { islem: jws, metin: 'x'.repeat(SES_METIN_SINIRI + 1), dil: 'tr' },
      { islem: jws, metin: 'merhaba', dil: 'Türkçe' },
      { islem: jws, metin: 'merhaba' },
    ]) {
      const yanit = await istek('/v1/ses', govde)
      expect(yanit.status).toBe(400)
      expect(await yanit.json()).toMatchObject({ hata: 'gecersiz_istek' })
    }
    expect(cagrilar).toHaveLength(0)
  })

  it('Soniox ses üretemezse 502; bütçe iade edilir', async () => {
    const kimlik = yeniKimlik()
    const bitis = saat + 6 * GUN_MS
    sonioxYaniti = (adres) =>
      adres.startsWith('https://tts-rt.soniox.com/') ? new Response('yok', { status: 503 }) : sonioxBasarili(adres)
    const yanit = await istek('/v1/ses', { islem: await islem({ originalTransactionId: kimlik, expiresDate: bitis }), metin: 'merhaba', dil: 'tr' })
    expect(yanit.status).toBe(502)
    expect(await yanit.json()).toMatchObject({ hata: 'sunucu_hatasi' })
    expect(await oturum(await islem({ originalTransactionId: kimlik, expiresDate: bitis }))).toMatchObject({
      kalan_sn: HAFTALIK_SN - DILIM_SN,
    })
  })

  it('bütçe maliyete yetmezse 429 sinir_doldu; Soniox çağrılmaz', async () => {
    const bitis = saat + 6 * GUN_MS
    const kucuk = { ...env, DONEM_SANIYE: '10' } as Env
    const yanit = await istek('/v1/ses', { islem: await islem({ expiresDate: bitis }), metin: 'a'.repeat(100), dil: 'tr' }, kucuk)
    expect(yanit.status).toBe(429)
    expect(await yanit.json()).toMatchObject({ hata: 'sinir_doldu', donem_bitis_ms: bitis })
    expect(cagrilar).toHaveLength(0)
  })

  it(`abonelik başına dakikada ${DAKIKADA_SES_ISTEGI} seslendirme isteğinden fazlası 429 cok_sik alır`, async () => {
    const kimlik = yeniKimlik()
    const bitis = saat + 6 * GUN_MS
    const jws = await islem({ originalTransactionId: kimlik, expiresDate: bitis })
    for (let i = 0; i < DAKIKADA_SES_ISTEGI; i++) {
      expect((await istek('/v1/ses', { islem: jws, metin: 'ok', dil: 'tr' })).status).toBe(200)
    }
    const fazla = await istek('/v1/ses', { islem: jws, metin: 'ok', dil: 'tr' })
    expect(fazla.status).toBe(429)
    expect(await fazla.json()).toMatchObject({ hata: 'cok_sik' })
    // Seslendirme hızı tanıma isteklerini etkilemez.
    expect(await oturum(jws)).toMatchObject({ durum: 200 })
  })

  it('geçersiz imza ve süresi dolmuş abonelik /v1/oturum ile aynı yanıtları alır', async () => {
    const bozuk = await istek('/v1/ses', { islem: 'a.b.c', metin: 'merhaba', dil: 'tr' })
    expect(bozuk.status).toBe(401)
    const dolmus = await istek('/v1/ses', { islem: await islem({ expiresDate: saat - GUN_MS }), metin: 'merhaba', dil: 'tr' })
    expect(dolmus.status).toBe(403)
  })

  it('kayıtlarda metin, abonelik kimliği ya da Soniox anahtarı geçmez', async () => {
    const metin = 'Bu cümle hiçbir kayda yazılmamalı.'
    await istek('/v1/ses', { islem: await islem(), metin, dil: 'tr' })
    metinler.push(metin)
    for (const kayit of kayitlar) {
      const alanlar = JSON.parse(kayit) as Record<string, unknown>
      expect(['oturum', 'ses']).toContain(alanlar.olay)
      for (const ad of Object.keys(alanlar)) expect(['olay', 'sonuc', 'ortam', 'ozet', 'kaynak']).toContain(ad)
      for (const gizli of [...metinler, SONIOX_ANAHTARI]) expect(kayit.includes(gizli)).toBe(false)
    }
  })
})
