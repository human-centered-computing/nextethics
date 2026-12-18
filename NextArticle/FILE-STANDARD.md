# NextArticle file standard / NextArticle dosya standardı

**Scope / Kapsam:** Reusable editorial convention, not a new ethics dossier for each article and not an automated GitHub restriction.

Keep the NextAgora topic identifier as the shared work identifier. It is `NA-` plus 11 digits. Keep exactly the same number in NextArticle and any public evidence package, with no additional article/reviewer prefix. The `no` JSON field holds the 11 digits as a string. English is the default and all locale codes follow the discussion convention.

```text
Research/NA-00000000001/
  README.md
  article.json
  NA-00000000001.en.html
  Translations/
    tr/
      NA-00000000001.tr.html
  Review/
    README.md
  Authors/
    README.md
```

- **`README.md`** links to the research series, article metadata, each available full language edition, Review, Authors, and the actual NextAgora topic or follow-up.
- **`article.json`** records the full ID and string number, exact source revision, status, actual discussion origin and location, available languages and paths, and record links. The English edition `<id>.en.html` stays at the research root as default. Each non-English full edition lives in its own `Translations/<locale>/` folder and keeps the common filename `<id>.<locale>.html`, including `Translations/tr/` for Turkish. Preserve canonical citations, IDs, limitations, provenance and review state. Mark machine-assisted translations as drafts until authorized human review; do not list an absent or partial edition as complete.
- **`Review/`** records actual evaluations by revision with distinct author-side, automated, independent-human and journal stages. Never count a draft or an automated checklist as external peer review. Use only shareable records or links.
- **`Authors/`** records public, verified human contributions, decisions, responsibilities and responses to reviews, and links to the [Human Contribution and Labor statement](MANUSCRIPT-TEMPLATE.md). A GitHub account operation does not by itself prove intellectual contribution; do not expose private author or participant information.
- **Navigation:** `Authors/README.md` and `Review/README.md` link back to `../README.md` and `../article.json`, and to one another. History remains accessible; do not delete old versions or break existing source references when adopting the layout.
- **Evidence:** NextEvidence remains restricted. In a separately authorized NextEvidence Public repository, use `NextArticle/<id>/` for public article evidence, exact versions and permissible sources. Do not copy private history, identifiers, approval records or security-sensitive detail.

Türkçe özet: Üç makalenin de klasörü ve tam metin dosyası aynı `NA-` kimliğiyle başlar. `Review/` değerlendirme, `Authors/` yazarın kararı, insan katkısı ve emek kaydı içindir. Her ikisi aynı gezinme düzenini izler. İngilizce tam metin araştırma kökünde kalır; Türkçe dahil diğer dillerin her biri `Translations/<dil>/` altında ayrı klasördedir. Makale başına NextEthics klasörü açılmaz; bu ortak standart kullanılır.

See [NextAgora file standard](../NextAgora/FILE-STANDARD.md) and [public contribution evidence](../NextEvidencePublic/NextAgora/README.md).
