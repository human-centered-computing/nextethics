# Human-Centered Computing rule register

[English](RULE-REGISTER.md) · [Türkçe](RULE-REGISTER.tr.md)

This register distinguishes a project instruction confirmed by a human from an effective Council decision. Repository publication does not activate a rule or prove that an application enforces it.

| Rule ID / revision | Scope | Human confirmation | Council activation |
| --- | --- | --- | --- |
| HCC-LANG-001 / 1 | Public documentation and user-facing interfaces | Confirmed as a project standard | No verified Council decision recorded here |
| HCC-GOV-001 / 1 | Intake and activation of proposed rules | Proposal captured; formal decision not recorded | Pending; not a new effective Council rule |

## HCC-LANG-001: Default and supported languages

English is the canonical, default and fallback language. The standard is **eight languages in total**, not English plus eight:

| Language | Locale |
| --- | --- |
| English | `en` |
| Turkish | `tr` |
| German | `de` |
| Arabic | `ar` |
| Kurmanji (Kurmancî) | `ku` |
| Spanish | `es` |
| Japanese | `ja` |
| Simplified Chinese | `zh-Hans` |

Users can explicitly select any supported language. Arabic presentation is right-to-left. Missing translations fall back to English without labeling the English content as translated. Use the canonical locale codes in new integrations; existing filenames are not renamed by this record. Support and deployment must be verified separately for each application.

## HCC-GOV-001: Recording a proposal and proving approval

When an authorized person identifies a new rule, record its scope, proposed revision and explicit human approval status. A recorded proposal is not active. Only an authorized human decision for that exact revision and scope can allow activation. Silence, standing tool permission, a repository merge and an AI recommendation are not rule approval.

Follow the [Council decision lifecycle](COUNCIL-DECISIONS.md). Before activation, verify the authoritative NextCouncil decision reference and revision, issuer authority, audience and effective period. Preserve prior revisions and distinguish approval from enforcement. In public records, publish only permitted metadata; do not include private conversations, personal data or restricted evidence. Missing or unverifiable approval stays pending or on hold.

### Interim handling before the human Council is operational

Per the current project instruction, a disclosed, low-risk and reversible pilot may proceed **provisionally** if no authorized human objects within its stated review window. Record the scope, owner, review deadline, rollback, expiry and visible objection route before it starts. Label it **provisional — no human approval recorded**, not effective Council policy. An objection stops the pilot and triggers rollback; expiry or the Council becoming operational ends this route. The Council then explicitly adopts, rejects or revises binding rules.

This interim instruction does not authorize consequential actions, live deployment, permission or identity changes, sharing outside the authorized audience, disclosure of private data, irreversible changes, or action contrary to safety requirements. These still require the applicable explicit authorization. Silence never becomes a positive approval.
