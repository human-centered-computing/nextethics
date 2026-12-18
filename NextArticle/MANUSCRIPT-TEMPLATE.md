# NextArticle research manuscript template / Araştırma makalesi şablonu

Editorial working standard · 2026-12-18. This is the default structure for NextArticle research drafts, not a claim that every SCIE-indexed journal requires an identical structure. The selected journal's author instructions and study-type reporting guideline take precedence for submission. The template does not change ethics, reviewer, authorization or publication gates.

| Order | Canonical heading | Türkçe | Required purpose |
| --- | --- | --- | --- |
| Front matter | Title, authors and contributions, abstract, keywords | Başlık, yazar ve katkıları, öz, anahtar kelimeler | Identify the scope, question, approach, principal result or protocol status, and major limitation. |
| 1 | Introduction | Giriş | State the human need, research question, scope and original contribution. |
| 2 | Related Work / Literature Review | Literatür Araştırması | Compare relevant prior work and identify the gap. Report the search method proportionate to the review type; do not call a narrative review systematic. |
| 3 | Materials and Methods | Materyal ve Yöntem | Describe the case, sources, research design, discussion, design and analysis decisions, implementation procedure, evaluation criteria, and context. Distinguish proposed from executed steps. |
| 4 | Results | Bulgular | Present the resulting artifact or findings with versioned evidence. Distinguish design, implementation, integration, test and measured human outcomes. A protocol without results says so explicitly. |
| 5 | Discussion and Limitations | Tartışma ve Sınırlılıklar | Interpret findings against alternatives and prior research; report limitations, evidence gaps and threats to validity. |
| 6 | Conclusion | Sonuç | Answer the research question within the verified scope. |
| 7 | Future Work | Gelecek Çalışmalar | Identify next steps, prerequisites and open validation questions. |
| Unnumbered, before References | Human Contribution and Labor | İnsan Katkısı ve Emeği | State documented human contributions and link to evidence where public and appropriate. |
| 8 | References | Kaynakça | List the cited sources in the target venue’s required style. |
| Back matter | Statements and Appendices | Beyanlar ve Ekler | Include applicable ethics and consent, contributions and AI-use disclosure, funding and conflicts, data/code and evidence availability and separately labelled appendices. |

## Human Contribution and Labor / İnsan Katkısı ve Emeği

**Standard English paragraph.** This section makes human contribution and labor visible when AI provides substantial production support. It describes how people defined the research question and goals, what they selected or corrected, their reasons for decisions, the work of verification and evaluation, and the responsibilities they assumed. Documented contributions are linked to relevant decisions, evidence and revisions where possible; planned work is not reported as completed labor.

**Standart Türkçe paragraf.** Bu bölüm, yapay zekâ yoğun üretim desteği sağladığında insan katkısının ve emeğinin görünmez kalmaması için vardır. İnsanın araştırma sorusunu ve amacı belirlemesini, yaptığı seçim ve düzeltmeleri, kararlarının gerekçesini, doğrulama ve değerlendirme emeğini ve üstlendiği sorumluluğu açıklar. Kaydı bulunan katkılar mümkün olduğunda ilgili karar, kanıt ve sürüme bağlanır; yapılmamış iş, tamamlanmış katkı olarak yazılmaz.

This statement does not require a second section cataloguing AI outputs in every manuscript. Keep any AI-use disclosure required by the target venue; detailed public per-model evidence belongs in the [NextAgora contribution record](../NextEvidencePublic/NextAgora/README.md). Examples include setting the aim, defining acceptable evidence, deciding between alternatives, revising a claim, and safeguarding the rights of affected people. Report effort qualitatively unless time or counts were actually recorded. Do not expose contributor personal data, raw private conversations or records lacking consent. The unnumbered statement does not change the eight main section numbers.

## Manuscript Components

Before drafting or reviewing a research article, record its components in this order. Keep the template flexible for the article type; the journal's instructions override presentation details.

1. **Title and article metadata.** Give a specific title, article type, accountable human authors, affiliations, and corresponding author details as applicable. Preserve author consent; use persistent identifiers only when verified.
2. **Abstract.** Place immediately after the title and author information, before the main text. Summarize the context, research objective or question, study design, principal verified findings, and key conclusion or limitation. Use the venue's structured headings and length if required. For a protocol or incomplete study, identify the status and do not invent findings.
3. **Keywords.** Identify the subject, method and domain using the venue's limits.
4. **Main text.** Keep Introduction, Literature Review, Materials and Methods, Results, Discussion and Limitations, Conclusion, and Future Work distinct in the house structure. In a design case, Methods can present analysis, interface development, and development of microservice modules in that logical order. The workstreams may overlap.
5. **Human Contribution and Labor; declarations and availability.** Place the unnumbered contribution statement after Future Work and before References. Use the shared paragraph and then describe only documented, study-specific human work. Include applicable author contributions, AI-use disclosure, funding, conflicts of interest, ethics and consent, data/code and evidence availability, and acknowledgements. Add an explicit non-applicability statement where the target venue requires one; never infer approval or consent.
6. **References, figures, tables and appendices.** Match in-text citations to reviewed bibliographic entries. Give figures and tables captions, citations or data provenance and accessible alternatives where applicable. Identify supplementary artifacts and exact versions. The house numbered Reference section is section 8; the venue may place declarations or supplements elsewhere.

## Applying the template to a design study

- In **Methods**, document how the team moved from a discussion scenario and prior analysis to design decisions, then how it implemented and checked selected changes.
- In **Results**, show what was actually produced or verified and clearly label the environment, version, scope, and evidence. Put a large design catalog in a linked appendix. In the R18 NextLife study this means all 66 design views, with their visual evidence or clearly labelled illustrations, purpose, responsibility, workflow, relationships and acceptance criteria. Do not conflate view counts and deployed-service counts.
- In **Discussion**, separate an author's reported benefit, a verified design or system observation, and an actual user outcome. Do not cite a fictional scenario, test fixture, or AI review as independent human or field validation.

Guide examples: [PLOS One submission guidelines](https://journals.plos.org/plosone/s/submission-guidelines) and [Scientific Reports submission guidelines](https://www.nature.com/srep/author-instructions/submission-guidelines). Workflow rules remain in [NA-W01](REPEATABLE-REVIEW.md).

## Parallel drafting and explicit gaps / Paralel yazım ve açık eksikler

Continue independent manuscript sections while implementation, validation, figures, analysis, or source verification remain unfinished. Do not wait on an unrelated workstream, and do not bypass an actual dependency. Place a visible red square-bracketed notice exactly where the missing evidence or result belongs. Include the work item, its destination (section or appendix), and the phase or acceptance condition after which it can be added. Example: <strong style="color:#a02020">[YAPILACAK · Görev: Son arayüz görselini ekle · Yer: Bulgular, Atlas eki · Aşama: Modüller geliştirildikten, devreye alındıktan ve son sürüm doğrulandıktan sonra.]</strong> In HTML, use visible text as well as color; for plain-text exports preserve the brackets and TODO wording. Distinguish a missing task from a deliberate limitation.

### Choose a sequential or parallel workflow / Sıralı veya paralel ilerleme

- **Sequential:** NextAgora deliberation → NextArticle drafting, review and authorized publication → application or implementation, where that order fits the work.
- **Parallel:** NextAgora deliberation, NextArticle drafting and authorized development or implementation can run concurrently. A gap or unresolved assumption encountered in drafting or implementation can return to NextAgora as a focused question. Link the discussion, exact revisions, evidence and resulting decision back to the affected manuscript and work item. Continue independent work while a genuine dependency remains open.
- **Türkçe:** Çalışma, NextAgora tartışması → NextArticle yazımı, değerlendirmesi ve onaylı yayını → uygulamaya geçirme sırasıyla ilerleyebilir. Uygun olduğunda NextAgora, NextArticle ve yetkili geliştirme/uygulama eşzamanlı yürütülebilir. Makalede veya uygulamada görülen eksik ve soyut varsayımlar, kapsamı açık bir soru olarak NextAgora’ya geri taşınabilir. Tartışma, sürüm, kanıt ve karar ilgili makale ile iş kaydına bağlanır. Gerçek bir bağımlılık varsa yalnızca o adım bekler.

Parallel work does not establish a result or permit premature release. The human retains decision authority; existing rights, evidence, review and release requirements apply in either workflow. This is a working rule in NextEthics, not a new GitHub enforcement rule.

A marker is not a result, approval, or claim of completion. Do not create screenshots labelled final before the verified application milestone. Before submission or final release, replace resolved markers with verified evidence, or rewrite genuinely out-of-scope items as explicit limitations and remove editorial placeholders; unresolved prerequisites still block release.
