# Human-Centered Computing rule register

[English](RULE-REGISTER.md) · [Türkçe](RULE-REGISTER.tr.md)

This register distinguishes a project instruction confirmed by a human from an effective Council decision. Repository publication does not activate a rule or prove that an application enforces it.

| Rule ID / revision | Scope | Human confirmation | Council activation |
| --- | --- | --- | --- |
| HCC-LANG-001 / 2 | HCC-wide: user interfaces, public documentation and stories | Confirmed as a project standard | No verified Council decision recorded here |
| HCC-GOV-001 / 1 | Intake and activation of proposed rules | Proposal captured; formal decision not recorded | Pending; not a new effective Council rule |
| HCC-RES-001 / 1 | SCIE-targeted research, submission, and discussion rounds | Project owner direction recorded | Council enactment not verified |
| HCC-PROJ-001 / 1 | Project-specific personal data access and processing | Explicit direction from declared sole member recorded | Independent effective decision not verified |
| NCT-LOCAL-001 / 1 | Institution-local effort evidence; no points or coin | Project-owner direction recorded | Council enactment not verified |

## HCC-LANG-001: Default and supported languages

English is the canonical, default and fallback language. The standard is **ten languages in total**:

| Language | Locale |
| --- | --- |
| English | `en` |
| Turkish | `tr` |
| German | `de` |
| Arabic | `ar` |
| Kurmanji (Kurmancî) | `ku` |
| Spanish | `es` |
| Japanese | `ja` |
| Simplified Chinese | `zh-CN` |
| French | `fr` |
| Russian | `ru` |

Users can explicitly select any supported language. Arabic presentation is right-to-left. Missing translations fall back to English without labeling the English content as translated. Use the canonical locale codes in new integrations; existing filenames are not renamed by this record. This is a project-wide target, not evidence that every module already supports all ten languages. Report verified support or gaps separately for each module and surface (interface, documentation and stories). Preserve existing public links. Revision 2 supersedes revision 1; the original eight-language list remains in the repository history. Existing zh-Hans locale keys remain valid aliases for Simplified Chinese; they do not create an eleventh language.

## HCC-GOV-001: Recording a proposal and proving approval

When an authorized person identifies a new rule, record its scope, proposed revision and explicit human approval status. A recorded proposal is not active. Only an authorized human decision for that exact revision and scope can allow activation. Silence, standing tool permission, a repository merge and an AI recommendation are not rule approval.

Follow the [Council decision lifecycle](../NextCouncil/COUNCIL-DECISIONS.md). Before activation, verify the authoritative NextCouncil decision reference and revision, issuer authority, audience and effective period. Preserve prior revisions and distinguish approval from enforcement. In public records, publish only permitted metadata; do not include private conversations, personal data or restricted evidence. Missing or unverifiable approval stays pending or on hold.

### Interim handling before the human Council is operational

Per the current project instruction, a disclosed, low-risk and reversible pilot may proceed **provisionally** if no authorized human objects within its stated review window. Record the scope, owner, review deadline, rollback, expiry and visible objection route before it starts. Label it **provisional — no human approval recorded**, not effective Council policy. An objection stops the pilot and triggers rollback; expiry or the Council becoming operational ends this route. The Council then explicitly adopts, rejects or revises binding rules.

This interim instruction does not authorize consequential actions, live deployment, permission or identity changes, sharing outside the authorized audience, disclosure of private data, irreversible changes, or action contrary to safety requirements. These still require the applicable explicit authorization. Silence never becomes a positive approval.

### Human disposition: three alternatives, not steps

| State | Meaning and effect |
| --- | --- |
| `HUMAN_APPROVED` | An authorized human explicitly approved this exact version and scope. Within scope and validity, no routine reapproval is needed. Record authority and decision evidence, audit use, and honor expiry, revocation and newer rejection. This does not replace approval independently required for a consequential action. |
| `NO_HUMAN_DECISION` | Neither approval nor rejection has been recorded. Only a specifically scoped, human-owner-authored rule can enter the disclosed, time-limited, low-risk reversible pilot route above before the Council is operational. AI-generated proposals cannot derive any authority from silence. Keep this state visible separately from approval. |
| `HUMAN_REJECTED` | Stop applying the rejected version. Record the reason in the authorized register, review and revert provisional effects, and create a new version if revised. Never revive the rejected version silently. |

These states are mutually exclusive for an exact revision at a given time. A changed rule is a new version with no inherited disposition. A newer valid rejection prevails over earlier approval. Existing NextCouncil authority and the separate activation, accountability and publication checks remain unchanged.

## HCC-RES-001: SCIE readiness and discussion rounds

[Readiness, author submission gate, NextAgora pause and the ceiling of 1,000 rounds](../docs/governance/SCIE-RESEARCH-AND-RELEASE-GATE.md). This record does not start external publication, a review assignment, or a paused discussion.

## HCC-AI-001: Mutual development

[Proposal in the General Ethics Rules](GENERAL-ETHICS-RULES.md). Murat Delen’s direction is recorded; no Council adoption or effective date is recorded.

## HUMANAI-OVERSIGHT-001: Human oversight and HumanAI review

[Revision 1](HUMANAI-OVERSIGHT.md). Project-owner direction recorded; Council enactment and enforcement not verified.

[Project-specific data processing and ethical consent (HCC-PROJ-001)](PROJECT-DATA-CONSENT.md)

## NextShield: Masking and sanitized output

[NextShield rule](../NextShield/README.md): The module selects a treatment appropriate for the purpose and uses only the validated sanitized response. Failure never permits raw data to enter logging or sharing.

## NextAPI: API contracts for every module

[NextAPI rule](../NextAPI/README.md): Every module is represented. Document contracts, authorization, releases, synthetic examples and verification; never present missing or private APIs as public live tests.

## NCT-LOCAL-001: Institution-local evidence of effort

[Institution-local evidence of effort](../NextContribution/LOCAL-EFFORT-EVIDENCE.md)
