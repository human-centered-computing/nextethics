# NextArticle: repeatable manuscript revision and assessment

[English](REPEATABLE-REVIEW.md) · [Türkçe](REPEATABLE-REVIEW.tr.md)

**Workflow NA-W01, revision 1.** Project-owner direction; no NextCouncil enactment or application enforcement is asserted. Use together with [author ethics](Authors/README.md), [reviewer ethics](Reviewers/README.md), and the [SCIE research and release gate](../docs/governance/SCIE-RESEARCH-AND-RELEASE-GATE.md). The stricter applicable gate prevails. This record does not authorize early distribution, appointment of reviewers, preprints, or public release.

1. **Freeze one candidate per article.** Record article ID, language, exact commit, packet manifest and SHA-256, allowable evidence, redactions, and checks to repeat. Link to pinned NextAgora decisions and technical evidence where permitted. Keep observations, synthetic demonstrations, and expected benefits separate. Check the journal’s current scope and indexing for SCIE-targeted work.
2. **Search in every substantive revision.** Record changed claims/methods, date, sources or indexes, search terms, inclusion/exclusion decisions, and any null finding. Check original authors, title, date, DOI/version, relevant passage, corrections or retractions, and exact support for the claim. Gemini can suggest leads; verify them from primary sources, do not pad references, and check the same claim and qualifiers in each language.
3. **Review the exact version only when sharing is allowed.** Apply the release gate first. A permitted preliminary AI critique is not a human referee report, journal peer review, or approval. Ask for a critical, domain-specific review in the style of a human journal referee without misrepresenting identity. Capture originality, methods, reproducibility, form and ethics; request a decision, reasons and minimum changes that would alter it. Record provider/model if verified, sent materials, receipt, access gaps and an attributable response. Internal AI, external AI, and independent human reviews remain separately labeled. No answer, blocked delivery, or unread source counts. If a permitted channel is unavailable, continue with another eligible reviewer without bypassing controls.
4. **Respond and verify.** Keep each required objection with the cited evidence, disposition (accepted, rejected with reason, or open), exact change and renewed verification. Record author interventions by attributed, authorized paraphrase. Preserve negative findings and dissent. Verify the manuscript structure, source links, figures, accessibility claims and the distinction between test and human outcome.
5. **Save → check → reassess.** Commit the approved-to-archive materials and permissible reports in NextArticle, merge into `main` under its safeguards, and verify the changes. Do this before the next permitted request. Send the author the changed Turkish version privately after each real revision. The repository record is not the article's formal publication. If a repo or branch exposes content the gate protects, do not push it there; use an authorized private record, preserving hashes and redacted public metadata where permitted.
6. **Close a round without manufacturing progress.** Do not overwrite prior versions or repeat unchanged requests merely to get agreement. For workflows requiring four AI readiness opinions, record four genuine decisions for the same candidate and preserve any disagreement; those decisions do not substitute for accountable human release authority or a journal's decision. Track author decision, venue clearance and receipt of publication separately. Continue until a qualified release, a human stop, or a documented blocker; ongoing inquiry can return a new question to NextAgora and later inform NextTeach and NextLife.

## Copyable round record

```yaml
article_id:
round_id:
utc_timestamp:
candidate_commit:
language_versions: []
packet_sha256:
evidence_manifest:
sharing_scope_and_gate:
author_direction_public_summary:
literature:
  date:
  databases_or_publishers: []
  queries: []
  claim_source_findings: []
  exclusions_or_no_new_sources:
reviews: # provider, identity confirmed?, sent, received, read scope, limitations, decision, report link
  - {}
responses: # objection, evidence, required/optional, disposition, change locator, verification
  - {}
checks_repeated: []
main_merge_sha:
turkish_delivery:
next_allowed_action:
publication_state:
```

Worked example (not a readiness decision): [NextArticle review and revision ledger](https://github.com/human-centered-computing/nextarticle/blob/5819034a620baaae667848e6fc85dc0f6d933518/Research/NextLife-R18/Studies/PeerReview/4928257/REVIEW-LEDGER.en.md).

[Formative domain lesson annex](FORMATIVE-LESSON.md).

For authorized, attributable review records, use the article’s `Review/<candidate-version>/` folder or a permitted equivalent. Use a stable verified reviewer identifier and keep actual receipt, known access scope, status, response and author disposition together. Record only channels actually used for that candidate. Review-file presence is not a decision; venue and human-release gates are unchanged.
