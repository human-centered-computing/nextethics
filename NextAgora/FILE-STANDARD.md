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
