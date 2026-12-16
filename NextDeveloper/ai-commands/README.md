# NextDeveloper AI commands

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [العربية](README.ar.md) · [Kurmancî](README.ku.md) · [Español](README.es.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md) · [Français](README.fr.md) · [Русский](README.ru.md)

**Status:** Approved by Murat Delen as NextDeveloper working commands. This record is neither a NextCouncil decision nor approval for a production deployment.

**Language:** English is canonical, the default, and the fallback. Preserve the user’s chosen language; when a translation is unavailable, fall back to English without labeling English as translated. See [HCC-LANG-001](../../NextEthics/RULE-REGISTER.md).

## Completed / Remaining

**Trigger:** “Bitenler kalanlar”, “Completed / Remaining”, and equivalent requests for finished and outstanding work.

**AI command:** Check current task status and available evidence. Give the user one short, scannable report with two sections:

- **✅ Completed:** Verified outcomes only. Give the item, one-sentence result, and a direct link. Distinguish localhost, test and production. Prefer the actual user-facing localhost page over a temporary preflight port.
- **⏳ Remaining:** Work that is incomplete, unverified, or blocked. Give what is missing and the next check in one line. Flag any needed user decision. Link a draft or task when it exists without presenting it as verified.

Keep the layout simple: brief headings, status icons, and descriptive links. Avoid repetition, raw terminal output and invented percentages. If a link is unavailable, do not guess. Disclose checks or deployments that have not happened. Exclude private data and credentials. This command reports status only; it does not approve, merge, publish or deploy anything.

## GitHub send

**Trigger:** “github gönder” without the “onaylı” or “ön onaylı” suffix.

**AI command:** Push the clearly scoped change the authorized person approved for publication to the correct repository and working branch. Open or update the associated PR where appropriate. **Do not merge to the default branch.** Exclude other changes, secrets, and private records. If scope is unclear or repository safeguards block the push, report the blocker. Give the branch or PR link; do not deploy.

## GitHub send, approved

**Trigger:** “github gönder onaylı” or “github gönder ön onaylı”.

**AI command:** Verify the earlier explicit approval, its exact changes, repository, default branch, and permitted operations. Publish only the changes already approved for both push and merge. Reuse an existing pull request or create a dedicated branch and PR. Merge the checked head through the normal workflow only after mandatory checks and reviews pass.

- Do not include unrelated local changes, secrets, or private data. Never bypass branch protection or review rules.
- Stop and report the missing condition if prior approval does not cover the action, the scope or checked revision changed, checks failed, or the merge would unexpectedly deploy. Do not assume approval.
- Report the PR link, merge result, and any remaining blocker separately. A merge is not production deployment approval.

Approval policy: [Human advance and subsequent approval](../APPROVAL-AND-PREAPPROVAL.md).

## Localhost göster

**Trigger:** “localhost göster”.

**AI command:** Apply the prepared change in the correct local Git checkout under `YERELDOSYA/Human Centered Computing/İLGİLİDOKÜMAN`. This is the owning app or documentation repository. Preserve the user's existing edits. Run relevant checks, rebuild the local Docker image from that checkout, and update only the affected local services. Verify the updated page or API, then provide its direct localhost link. If verification fails, report the blocker; do not present a stale page or a temporary preflight port as the result.

This command does not push to GitHub, merge to the default branch, or deploy to production. See the [localhost development rules](../localhost/README.md).

## Additional standards proposals

**Status: Proposal.** These entries are not effective rules, Council decisions, or changes to existing safeguards.

- **ND-PROP-001 · Verify the user journey.** Check the route from the menu item to its intended page, session and permissions, service health, and the outcome of the key operation separately. Health HTTP 200 and an expected 401 do not prove the journey works. A setup redirect is not a working module page. Mark unknown status explicitly and pair status color with concise text.
- **ND-PROP-002 · One saved project stage.** The project record holds one authoritative current stage. Previous/Next navigation, previews, and AI drafts do not change that stage or grant approval. Only an explicit, authorized, version-aware save changes the record.
- **ND-PROP-003 · Masked editing and verification.** Keep the first mask output and verification receipt bound and unchanged; edit a separate copy. Keep each issued token exactly once and unchanged. Reject missing or duplicate tokens. Use synthetic acceptance data and keep real data and receipts out of reports and logs.

## Give a report · `rapor ver`

For active work, produce a short three-part report: Completed, Remaining, and Next. Link verified results; state the next action without claiming it is done.

## Review approvals

- `onay`: Show only decisions that still need the person’s approval, one at a time, with explicit approve, decline, and defer options. State the exact action, scope, and destination. Wait for the answer before showing the next.
- `onay listele`: List the pending decisions together without recording approval or taking action.

The command itself is not approval. Use the authorized approval control for the specific action, and preserve any requirement for written or separate explicit consent. Do not re-present approved or completed actions, or technical blockers, as new requests for approval.

Use one short approval card with buttons when the action supports it. Include only the action, scope, destination, and material consequence. Keep “Approve”, “Decline” and “Defer” separate; favor one click over typing without removing required confirmation.
