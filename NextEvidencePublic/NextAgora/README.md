# NextEvidence Public / NextAgora

## Amaç / Purpose

Keep a public, evidence-linked account of what each human and each AI model actually contributed to a NextAgora discussion. Do not collapse multiple models into one “AI did it” record; do not attribute an output to a model without evidence. Detailed model records complement the [Human Contribution and Labor statement](../../NextArticle/MANUSCRIPT-TEMPLATE.md#human-contribution-and-labor--insan-katkısı-ve-emeği); they do not establish human authorship, approval or independent peer review.

Her insan ve her yapay zekâ modeli ayrı kaydedilir. İnsan kaydı, soru, karar, gerekçe, emek ve sorumluluğu; model kaydı ise doğrulanmış öneri, üretilen çıktı, kanıt ve varsa etkilenen kararı gösterir. Son karar ve sorumluluk insanda kalır.

## Künye ve dosya düzeni / Metadata and layout

- Keep the canonical NextAgora identifier, for example `NA-00000000001`. In the topic-root `discussion.json`, store the full 11-digit numeric portion as a string, e.g. `"no": "00000000001"`. Retain all leading zeroes; do not use a short value in `no`. Record the actual origin; use NextArticle only for a discussion that returned from a manuscript.
- Proposed public namespace: `NextAgora/<topic-id>/<round-id>/` within NextEvidence Public. Link the exact source revision, round and article where relevant. Existing topic IDs and private archive histories do not change.
- Human contribution: stable permitted participant label or `Human record / İnsan kaydı`, exact round and source, contribution, rationale if documented, and outcome. Do not insert a personal name or impersonate a GitHub commit author merely to identify the contribution's source.
- AI contribution: verified model/provider label and known version, record identifier, actual proposal/output, evidence pointer, and status. Use `not received`, `not verified`, `not selected` or `adopted` as appropriate. Do not infer a model version from a role label. Link to the human decision that accepted, rejected or combined a suggestion; do not infer causation from chronology.
- Publish only already-approved material with no personal details, secret or institutional information, restricted review/approval records, operational security details or raw private transcripts. Keep restricted evidence and metadata in private NextEvidence. If no safe public copy exists, state the verification limit without exposing the private location. This rule does not change the visibility of an existing repository or certify deployment.

## Tartışmaya geri dönüş / Returning to discussion

A manuscript may identify a distinct question worth opening in NextAgora. Record the manuscript's pinned revision as origin, any root topic and actual dependencies, and the human opening question. Independent editorial tracks can proceed in parallel; missing field results are never promoted to findings. When only Round 1 is authorized, record the opening and evidence without fabricating replies or opening further rounds.
