# NextAgora file standard / NextAgora dosya standardı

**Scope / Kapsam:** Reusable discussion documentation convention. It does not start discussions, grant permissions, or change repository settings.

```text
NA-00000000001/
  README.md
  discussion.json
  rands/
    rand-0001/
      README.md
      EVIDENCE.md
      NA-00000000001.en.html
  rands-tr/
    rand-0001/
      NA-00000000001.tr.html
```

- **`NA-` + 11 digits** is the shared identity from discussion to manuscript to public evidence. In `discussion.json` at the topic root, use `"id": "NA-00000000001"` and `"no": "00000000001"`. Preserve leading zeros as strings. Never encode the type of work with a competing identifier prefix.
- **`README.md`** links to the metadata, opening, rounds and evidence. **`discussion.json`** records actual origin (e.g. NextAgora or return from NextArticle), the human opener or its provenance, current round or pause, default language and linked article revision. A new opening under the same topic keeps the same ID and explicitly links to older rounds; do not count an archived round as new model participation.
- **Rounds** use `rands/rand-0001` and continue sequentially in that track. Link the round agenda, attributed contributions/decisions when present, and the evidence index. Record absence of contributions or outcome rather than manufacturing them. If a manuscript is archived in a round, use `<id>.<locale>.html` and record the exact source revision; old archival names and links need not be removed.
- **Language editions** use canonical English under `rands/`, with translated editions under `rands-<locale>/` for existing locales `tr`, `de`, `ar`, `ku`, `es`, `ja`, `zh-CN`, `fr` and `ru`. Add a reachable index for actual full editions. Preserve evidence and claim limits; mark human review status. This describes the supported language layout, not completion of all translations for every topic.
- **Human and model contributions** are separate, per contributor and per verified model where recorded. Use the human label when no public person name is needed. Do not infer whose decision a GitHub authoring operation represents. Apply [public evidence rules](../NextEvidencePublic/NextAgora/README.md); retain restricted evidence in the private archive.
- **Cross-repository navigation:** use the same identifier for the [NextArticle record](../NextArticle/FILE-STANDARD.md) and the authorized public evidence package. Use role and directory rather than a competing prefix.

Türkçe özet: Tartışma künyesi kökteki `discussion.json` dosyasıdır. Aynı 11 haneli `NA-` kimliği makale ve açık kanıt kayıtlarında korunur. İngilizce temel dil, tamamlanan diğer diller ayrı klasörlerdedir. Yeni açılış önceki turları silmez; duraklatılmış tartışma kendi kendine yürütülmez.


## Reader-language acceptance / Okuyucu dili kabul standardı

- Maintain one canonical topic and round identity across languages. Select the reader’s locale first; if no equivalent translation exists, explicitly identify the English canonical fallback. Localized round content takes precedence over an English README, and visible document labels are localized. Exact paths and optional GitHub references stay in Detailed view; reading, inspection and participation remain in NextAgora.
- Keep the rule and module-owned localization standard aligned. On repeatable defects, document the cause, correct the standard and implementation, and add a regression acceptance check with real catalogue data before release.

Türkçe: Her dilde aynı konu ve tur kimliği korunur. Seçilen dildeki karşılık önceliklidir; yoksa İngilizce kaynak olduğu açıkça belirtilir. Seçilen dildeki tur içeriği İngilizce README’den önce açılır; belge etiketleri yerelleştirilir. Tam kaynak yolları ve isteğe bağlı GitHub referansları Ayrıntılı görünümde kalır; okuma, inceleme ve katılım NextAgora içinde yürütülür. Tekrarlanabilir hatalarda kök neden kaydedilir; modülün kendi dil standardı ve uygulaması düzeltilir, gerçek katalog verisiyle tekrarını engelleyen kabul testi eklenir. NextEthics ve modül standardı tutarlı tutulur.

## Continuous topics and next-round requests / Sürekli konu ve Yeni Tur Açma Talebi

A topic remains open indefinitely. A participant may submit a reasoned request to open the next round, bound to the topic identity, most recent round and reviewed source revision. The request is neither approval nor automatic closure or finalization of the current round. Preserve prior rounds, requests and authorized decisions. Display ongoing topics and other recorded topics without implying permanent closure.

Türkçe: Konu her zaman tartışmaya açık kalır. Katılımcı konu kimliği, son tur ve incelenen kaynak sürümüyle bağlantılı gerekçeli “Yeni Tur Açma Talebi” verebilir. Talep onay veya mevcut turun otomatik sonuçlandırılması değildir. Önceki turlar, talepler ve yetkili karar geçmişi korunur. Genel Bakış devam eden konular ile diğer kayıtlı konuları gösterir; kalıcı kapanma durumu oluşturmaz.

## Three GitHub-first contribution routes / Üç GitHub gönderim yolu

1. Current-round contribution: if the original round is still current on the authoritative main branch, file it there.
2. Late contribution: if the current round advanced, file it in the current round and retain the intended original round plus immutable source reference. Never rewrite the previous round.
3. Explicit next-round request: a contributor may target only the immediate next round and submit a proposal with their contribution. A reviewed, approved pull request against the verified current base atomically finalizes the preceding round, opens the next round, and records the contribution. The topic remains open. If another merge already opened the requested round, do not open it again; file in the verified current round and preserve the original reference when necessary.

Türkçe: (1) Katkının hazırlandığı tur hâlâ güncelse mevcut tura kaydedilir. (2) Gönderim öncesinde yeni tur açılmışsa güncel tura kaydedilir ve eski hedef turla kaynak sürümü korunur; ‘4. tura ait değerlendirme’ gibi not düşülür. (3) Kişi yalnız hemen sonraki tur için gerekçeli Yeni Tur Açma Talebi ve katkısı içeren pull request hazırlayabilir. Yetkili inceleme ve doğrulanmış ana dal sürümüyle birleştiğinde önceki tur sonuçlandırılır, yeni tur ve katkı tek işlemde kaydedilir. Konu süresiz açık kalır. Başka bir birleştirme aynı turu önce açmışsa ikinci kez açılmaz, katkı güncel tura yönlendirilir. GitHub hesabı, NextID yetkileri, güncel kaynak ve özgün katkı niyeti gönderim/birleştirme öncesi tekrar doğrulanır. Taslak onay veya gerçek gönderim değildir.
