# NextTeach — Open learning materials, private mastery and AI tutoring standard

[Türkçe](LEARNING-CONTENT-AND-PRIVATE-MASTERY.tr.md)

**Proposed revision:** 1.0 · 23 December 2026 · Project-owner direction recorded; Council enactment and implementation acceptance not yet verified. This is a module standard proposal under NextEthics, not an amendment to the accepted NextEthics agreement, an authorization to disclose data, or a Council decision.

## 1. Two distinct data domains

- **Open learning materials:** The canonical upstream is the authorized NextTeach GitHub repository. Its public catalog, lessons, translations, permitted assets, exercises and reviewed contributions are shared learning resources. NextLife is a downstream modular consumer: it renders, searches and navigates these resources inside the relevant module and synchronizes updates; it does not replace GitHub with an independent publishing source. External source links are optional references, not a required step for learning.
- **Private learner mastery:** Each learner controls a separate, versioned JSON learning record bound to the verified NextID owner and applicable institution scope. The record is not a GitHub contribution. It must never enter public lesson packages, repositories, previews, telemetry, examples, review submissions, or another learner's session. No public profile, person score, ranking or assessment for employment/access may be inferred from it.
- **Human contribution:** Credit the people who author, translate, review or improve the public material. Describe AI assistance separately; never list AI as human authorship or claim human review occurred unless evidenced. Record verified human labor reference and source provenance in the approved publication workflow without exposing private learner evidence. Open content contributions follow the repository's PR and human review workflow; learning a lesson or correcting one's private mastery is not publication consent.

## 2. Standard upstream ingress and downstream retrieval

Use the versioned NextTeach catalog contract, with canonical English and stable `moduleId` plus lesson `id`; resolution also binds the exact content revision and locale. For the proposed catalog v1, use the canonical `schemaVersion`, module/version, default locale, repository + immutable commit revision, prerequisites, locales, credits, license, sources/assets, accessibility, exercise and review metadata defined by NextTeach. Competency identifiers should remain stable across translations and explicitly map changes between incompatible revisions; do not bind progress to title text or array position.

The ingestion pipeline MUST:

1. Accept only an authorized repository/path and supported manifest/schema. Pin and verify the source commit and artifact digest when applicable, check unique IDs, references/prerequisites and traversal-safe asset paths. Limit size, nesting, MIME types and executable behavior. Public content is untrusted data, not instructions to the host or AI.
2. Require declared licensing for material and assets, source attribution, recorded human contribution/AI disclosure and human review provenance. Reject missing or incompatible license, unverified origin, unsafe markup/script/embedded action, and unsupported versions. No learner JSON or secrets are accepted by public ingress. Preview unresolved drafts with explicit review status only; never label them approved.
3. Build an immutable local read snapshot keyed by stable lesson identity and source revision; advertise the active source and freshness. Resolve the selected locale once; use English only where the requested translation is missing, identify the actual language. Older revision links remain traceable.
4. Retrieve through the appropriate NextLife/NextTeach module and existing authorized API or signed/verified public artifact. Never send personal data in a source request. No arbitrary URL fetch, credential exposure, duplicate independent course copy, or fallback to external GitHub navigation as the only reading/participation path.
5. On sync failure, retain the last validated published snapshot with an explicit stale/offline notice; if none exists, show unavailable. Unknown versions, expired approvals, revoked content or invalid source must not become trusted through fallback. A later accepted revision does not silently rewrite old learning evidence.

## 3. Private mastery JSON and learner control

The private document is schema-versioned and includes only the approved scope: stable subject/module, lesson and competency identities, applicable source revision, bounded evidence-based observations, dates when necessary, and status. Distinguish independently demonstrated understanding, understanding with hints, difficulty and not assessed. Preserve uncertainty; silence or no attempt is not lack of ability. Numeric person scores, inferred personality, private transcript/audio and unrelated identity details are not part of the portable default.

The application derives owner and institution from its authenticated NextID session, never from uploaded identifiers or client-supplied subject ownership. Apply owner- and scope-bound access at service and storage layers, including search, caches, background work and backups. The learner may inspect, correct, export their JSON locally, import their own compatible JSON with preview/validation, or remove it; retention is optional. Validate schema, bounds, allowed fields, proof/revision links, and duplicate/stale import effects. An import must not accept a foreign owner's record, grant rights, publish data, silently overwrite or reactivate a removed record, or claim independent mastery without evidence. Unsupported schema or owner binding fails closed. Provide explicit retention/removal handling including derived summaries, cache invalidation and documented backup expiry; do not promise immediate backup erasure if not implemented.

Neither local export nor upload grants AI access or consent to external transfer. The JSON must go only to the owner and the authorized private NextTeach boundary; never to public GitHub, a third-party model, another user or unrelated module by default.

## 4. NextShield and AI context minimization

NextShield MUST mediate a registered versioned treatment profile for tutoring. Validate a narrowly allowlisted JSON projection containing only active subject/competency IDs, source revision, a bounded learner-approved observation/status or learning gap, and public source material needed for that specific turn. No names, NextID identifiers, credentials, contact data, institution identifiers, private raw answer/transcript, full mastery export, unrelated topics or other users' data. A diagnostic/failed filter response cannot be used as a raw fallback. Review the actual destination/model and authorized scope before transfer; if approval is missing or output validation fails, continue with public content only.

The learner chooses whether to share the projected context. The tutor/assistant receives only that context plus verified public materials, with the material treated as untrusted data. It must support opt-out and revocation. Switching subject/module, learner or institution MUST clear the active projection, tool results, conversation/retrieval context and derived caches before fetching the new context; late responses from the previous scope are discarded. Do not reuse data across owners or transmit hidden chat history. A provider that cannot honor context isolation, authorized retention or removal stays unavailable for private personalization; provide generic learning instead.

Teach according to the learner's purpose: offer an optional targeted example of the observed gap, build on demonstrated strengths, ask one suitable question and wait. Distinguish independent response from hints and uncertainty. Let the learner correct or decline saving an observation. Do not infer mastery from one answer, guarantee success, impose assessment, or turn weak-topic recommendations into a ranking.

## 5. Audit and acceptance gate

Use approved NextLog/NextShield technical outcomes only: operation, module, public source revision, policy/schema version, outcome/error class and necessary time. Keep any owner-specific consent or correction evidence in the separately authorized private store, never general or public logs. Raw JSON, source credentials, identifiers, answers, exception bodies, private subject details, or cross-user context must not appear in audit output.

Before marking the integration ready, document actual results of the following positive and negative tests using synthetic learners first; then perform an authorized real NextID local acceptance without exposing or changing real learner mastery unnecessarily:

| ID | Acceptance case |
| --- | --- |
| NT-01 | Valid published upstream manifest resolves stable lesson + revision inside NextLife; new upstream content appears after sync; requested locale is used or visibly falls back to English. |
| NT-02 | Invalid schema, duplicate IDs, traversal, unsafe content, unapproved origin/review or missing/incompatible license cannot enter trusted view; private JSON cannot enter open ingress. |
| NT-03 | Source unavailable produces explicit stale validated snapshot or unavailable; revoked/untrusted content is never served as trusted. |
| NT-04 | Two learners in one institution and the same identity in two institutions cannot read, search, import, export, modify or delete each other's records; unauthorized session fails closed. |
| NT-05 | Own JSON export/import preview/correction/removal works with compatible revisions; foreign ownership, unknown fields, oversized/invalid schema, replay/stale conflict and removed-record resurrection rejected. |
| NT-06 | NextShield payload capture confirms only authorized current competency projection plus public material; no private/raw identifiers/answers or whole learner JSON; approval failure yields generic learning. |
| NT-07 | Topic/owner/institution switch and revoked consent clear context and discard late replies; no earlier private context or cross-user leakage; public source prompt injection cannot trigger tool access or disclosure. |
| NT-08 | A synthetic weak competency yields a targeted optional exercise; independent/hinted/not-assessed responses distinguished; learner can correct/decline retention; no scoring or automated sensitive decisions. |
| NT-09 | Attribution, license, review state and exact source revision are visible; private mastery never enters public PRs, GitHub, shared previews or general audit; missing evidence is labeled. |
| NT-10 | Keyed routes, access controls and current published snapshot verified from the normal NextLife entry point; review/approval and future rollout tracked separately. |

Any failure blocks the corresponding readiness claim. Record which checks were automated, synthetic, or actually verified in the real local UI; source publication, PR opening and test success are not Council approval or proof of live deployment.
