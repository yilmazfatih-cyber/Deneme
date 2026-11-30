// Demo ERP · KVKK Göstergesi: metni süreli eşlemeyle maskele, süre içinde geri aç, süre dolunca (veya elle) imha; denetim özeti.
import { api } from "../../api.js";
import { badge, confirmDialog, fill, fmt, h, icon, pretty, toast } from "../../components.js";
import { aiWhere, dataTable, errorCard, modBadge, screenHead, setBusy } from "./ortak.js";

// Sentetik örnek: TCKN sağlama algoritmasına uygun, IBAN yaygın kullanılan örnek numaradır; gerçek kişi yoktur.
const SAMPLE = "Sayın Ayşe Örnek,\n12.11.2026 tarihli ödemeniz için TCKN 10000000146 ile kayıtlı hesabınıza (IBAN TR33 0006 1005 1978 6457 8413 26) "
  + "iade yapılacaktır. Sorularınız için 0532 000 00 00 numaralı telefondan veya ayse.ornek@ornek.test adresinden bize ulaşabilirsiniz.";

const TYPES = { TR_TCKN: "TC kimlik no", TR_IBAN: "IBAN", TR_PHONE: "Telefon", EMAIL_ADDRESS: "E-posta", PERSON: "Kişi adı", TR_VKN: "Vergi no", LOCATION: "Adres/yer", CREDIT_CARD: "Kart no" };

const TTLS = [
  [300, "5 dakika"],
  [3600, "1 saat"],
  [86400, "1 gün"],
  [0, "Özel (dakika)"],
];
let timer = null;

function remainingText(sec) {
  if (sec <= 0) return "0 sn";
  const d = Math.floor(sec / 86400), hh = Math.floor((sec % 86400) / 3600), m = Math.floor((sec % 3600) / 60), s = sec % 60;
  if (d) return `${d} gün ${hh} sa`;
  if (hh) return `${hh} sa ${m} dk`;
  return m ? `${m} dk ${String(s).padStart(2, "0")} sn` : `${s} sn`;
}

function localTime(iso) {
  return iso ? new Date(iso).toLocaleString("tr-TR", { dateStyle: "short", timeStyle: "medium" }) : "—";
}

/** Süreli eşleme paneli: geri sayım, geri açma, hemen imha. */
function mappingPanel(r, onChange) {
  const id = r.mapping_id;
  const stateBadge = h("span", {});
  const countdown = h("strong", { "aria-live": "off" });
  const expiresAt = new Date(r.meta.expires_at).getTime();
  const back = h("textarea", { id: "kv-back", rows: "4", style: "font-family:inherit;font-size:15px" });
  back.value = r.masked_text;
  const backOut = h("div", { "aria-live": "polite" });
  const unmaskBtn = h("button", { type: "button", class: "btn" }, "Geri aç (kimin olduğunu göster)");
  const destroyBtn = h("button", { type: "button", class: "btn danger" }, icon("trash"), "Hemen imha et");

  function setDestroyed(info) {
    if (timer) { clearInterval(timer); timer = null; }
    fill(stateBadge, badge("İmha edildi", "fail"));
    fill(countdown, `imha: ${localTime(info && info.destroyed_at)}${info && info.destroy_reason === "manual" ? " (elle)" : " (süre doldu)"}`);
    unmaskBtn.disabled = destroyBtn.disabled = true;
  }
  async function refresh() {
    try {
      const info = await api.get(`/api/kvkk/mappings/${encodeURIComponent(id)}`, { quiet: true });
      if (info.state === "destroyed") setDestroyed(info);
      return info;
    } catch { return null; }
  }
  function tick() {
    const left = Math.max(0, Math.round((expiresAt - Date.now()) / 1000));
    fill(countdown, `kalan süre: ${remainingText(left)}`);
    if (left === 0) refresh();  // sunucu süresi dolanı imha eder
  }
  fill(stateBadge, badge("Etkin — geri açılabilir", "ok"));
  tick();
  if (timer) clearInterval(timer);
  timer = setInterval(() => { if (!document.contains(countdown)) { clearInterval(timer); timer = null; return; } tick(); }, 1000);

  unmaskBtn.addEventListener("click", async () => {
    unmaskBtn.disabled = true;
    try {
      const u = await api.post("/api/kvkk/unmask", { text: back.value, mapping_id: id }, { quiet: true });
      fill(backOut, h("h3", {}, "Geri açılmış metin"), h("pre", { style: "font-size:15px" }, u.text));
    } catch (e) {
      if (e.status === 410) { fill(backOut, errorCard(e)); await refresh(); } else fill(backOut, errorCard(e, "kvkk-kalkani"));
    } finally {
      if (!destroyBtn.disabled) unmaskBtn.disabled = false;
    }
  });
  destroyBtn.addEventListener("click", async () => {
    if (!(await confirmDialog("Eşleme şimdi kalıcı olarak imha edilsin mi? Takma adların kime ait olduğu bir daha bulunamaz.", { okText: "İmha et", danger: true }))) return;
    try {
      const info = await api.del(`/api/kvkk/mappings/${encodeURIComponent(id)}`, { quiet: true });
      setDestroyed(info);
      toast("Eşleme imha edildi.", "ok");
      onChange();
    } catch (e) { fill(backOut, errorCard(e, "kvkk-kalkani")); }
  });

  return h("div", { class: "erp-panel", style: "margin-top:1rem" },
    h("div", { class: "row" }, h("h3", { class: "grow", style: "margin:0" }, "Süreli eşleme"), stateBadge),
    h("p", { class: "erp-meta" }, `Kimlik ${id} · bitiş ${localTime(r.meta.expires_at)} · `, countdown),
    h("p", { class: "erp-meta" }, "Bu süre içinde takma adlar geri açılabilir. Süre dolunca eşlemenin anahtarı güvenli silinir; "
      + "maskeli metin bundan sonra kimseyle eşleştirilemez (yedekler dahil)."),
    h("div", { class: "field" }, h("label", { for: "kv-back" }, "Geri açılacak metin (ör. dil modelinin maskeli yanıtı)"), back),
    h("div", { class: "row" }, unmaskBtn, destroyBtn),
    backOut);
}

export async function render(box) {
  if (timer) { clearInterval(timer); timer = null; }
  const ta = h("textarea", { id: "kv-text", rows: "6", style: "font-family:inherit;font-size:16px;min-height:150px" });
  ta.value = SAMPLE;
  const ttlSel = h("select", { id: "kv-ttl" }, TTLS.map(([v, label]) => h("option", { value: String(v), selected: v === 3600 }, label)));
  const ttlCustom = h("input", { type: "text", inputmode: "numeric", id: "kv-ttl-dk", value: "30", style: "width:5rem", "aria-label": "Süre (dakika)", hidden: true });
  ttlSel.addEventListener("change", () => { ttlCustom.hidden = ttlSel.value !== "0"; });
  const ttlSeconds = () => (ttlSel.value === "0" ? Math.max(1, Number(ttlCustom.value) || 0) * 60 : Number(ttlSel.value));
  const out = h("div", { "aria-live": "polite" });
  const sumBox = h("div", {});
  const btn = h("button", { type: "button", class: "btn primary ai" }, h("span", { class: "ai-tag", "aria-hidden": "true" }, "AI"), "Maskele");
  btn.addEventListener("click", async () => {
    btn.disabled = true;
    setBusy(out, "Kişisel veriler aranıyor…");
    try {
      const r = await api.post("/api/kvkk/mask", { text: ta.value, ttl_seconds: ttlSeconds() }, { quiet: true });
      const meta = r.meta || {};
      fill(out,
        h("h3", {}, "Maskeli metin (LLM'e yalnız bu gider)"),
        h("pre", { style: "font-size:15px" }, r.masked_text),
        h("p", { class: "erp-meta" }, `Motor: ${meta.engine || "—"} · Ad tanıma (NER): ${meta.ner || "—"}${meta.ner_reason ? ` (${meta.ner_reason})` : ""}`),
        dataTable([
          { key: "entity_type", label: "Tür", render: (f) => TYPES[f.entity_type] || f.entity_type },
          { key: "placeholder", label: "Yer tutucu", render: (f) => h("code", {}, f.placeholder) },
          { key: "source", label: "Bulan", render: (f) => (f.source === "kural" ? badge("kural (sağlama algoritması/desen)", "") : badge(f.source, "info")) },
          { key: "score", label: "Skor", num: true, render: (f) => fmt.num(f.score, 2) },
        ], r.findings || [], { caption: "Bulunan kişisel veriler", empty: "Kişisel veri bulunmadı." }),
        mappingPanel(r, () => loadSummary(sumBox)));
      loadSummary(sumBox);
    } catch (e) {
      fill(out, errorCard(e, "kvkk-kalkani"));
    } finally {
      btn.disabled = false;
    }
  });
  fill(box,
    screenHead("KVKK Göstergesi", "Kişisel veriler dil modeline gitmeden maskelenir; her çağrı denetim günlüğüne yazılır.",
      aiWhere([
        { module: "kvkk-kalkani", text: "\"Maskele\": TCKN, IBAN, telefon, e-posta kurallarla (sağlama algoritması) bulunur; KVKK Kalkanı kuruluysa ad/adres de NER modeliyle yakalanır." },
        { module: null, text: "Süreli eşleme AI değildir: seçilen süre boyunca takma adlar geri açılabilir, süre dolunca eşleme anahtarı silinir ve geri dönüş kalmaz." },
        { module: null, text: "Kartlar AI değildir: denetim günlüğünden (audit_log) sayılır. İçerik değil, yalnız özet ve sayılar tutulur." },
      ])),
    h("div", { class: "erp-split even" },
      h("div", { class: "erp-panel" },
        h("div", { class: "row" }, h("h3", { class: "grow", style: "margin:0" }, "Metin"), h("span", {}, "KVKK Kalkanı: ", modBadge("kvkk-kalkani"))),
        h("div", { class: "field", style: "margin-top:.5rem" }, h("label", { for: "kv-text" }, "Müşteriye gidecek metin"), ta),
        h("div", { class: "row" },
          h("label", { for: "kv-ttl" }, "Eşleme süresi"), ttlSel, ttlCustom),
        h("div", { class: "row", style: "margin-top:.5rem" }, btn, h("button", { type: "button", class: "btn", onclick: () => { ta.value = SAMPLE; } }, icon("refresh"), "Örnek metin")),
        out),
      h("div", { class: "erp-panel" }, h("h3", {}, "Denetim günlüğü özeti"), sumBox)));
  loadSummary(sumBox);
}

async function loadSummary(box) {
  setBusy(box, "Özet okunuyor…");
  let s;
  try {
    s = await api.get("/api/audit/summary", { quiet: true });
  } catch (e) {
    fill(box, errorCard(e));
    return;
  }
  const card = (label, value) => h("div", { class: "card" }, h("div", { class: "label" }, label), h("div", { class: "value" }, String(value)));
  fill(box,
    h("div", { class: "result-cards" },
      card("Toplam çağrı", fmt.num(s.total_calls, 0)),
      card("Maskelenen varlık", fmt.num(s.masked_entities_total, 0)),
      card("Hatalı çağrı", fmt.num(s.errors_total, 0))),
    dataTable([
      { key: "module", label: "Modül", render: (m) => h("code", {}, m.module) },
      { key: "calls", label: "Çağrı", num: true },
      { key: "masked_entities", label: "Maskelenen", num: true },
      { key: "errors", label: "Hata", num: true },
      { key: "avg_duration_ms", label: "Ort. süre (ms)", num: true, render: (m) => fmt.num(m.avg_duration_ms, 0) },
    ], s.modules || [], { caption: "Modül kullanımı", empty: "Henüz çağrı yok." }),
    h("p", { class: "erp-meta" }, h("a", { href: "#/denetim" }, "Tüm denetim günlüğü →")),
    s.available === false ? h("p", { class: "erp-meta" }, "Denetim modülü bu kurulumda yok.") : null,
    h("details", {}, h("summary", {}, "Ham yanıt"), pretty(s)));
}
