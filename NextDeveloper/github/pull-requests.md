# Pull request review and temporary exceptions

[Turkish](pull-requests.tr.md)

## Default rules

1. Compare the pull request against the current target branch. Check whether the change is still needed, superseded, duplicated, or conflicting.
2. Inspect the exact proposed revision. Run the required checks and relevant functional tests. State what passed, what remains unverified, and whether merging could deploy or change access, private data, or published artifacts.
3. If the change should merge, show the responsible human the proposal and obtain explicit approval for that repository, target branch, and revision before merging. An explicit instruction to merge the identified, checked PR or clearly scoped set of PRs is itself approval; do not ask again for that same merge. If the approval clearly includes later merges within the stated scope, perform them after their checks as well. New substantive commits, an unclear scope, or consequences outside that approval need fresh authorization. Respect branch protection and the organization’s authorized roles.
4. If the proposal is obsolete, duplicated, or no longer needed, explain why and close it without merging. Preserve the source branch unless deletion was authorized. If only part remains useful, propose a focused replacement.
5. After merging or closing, verify the GitHub result. A merge, package publication, and deployment are separate actions; approval of one does not imply the others.

## Temporary exceptions

In a special work session, an authorized human may explicitly approve a temporary change to the review process. Record the repositories and branches, exactly which steps can be changed, the authorized person, and the expiry time or end condition. Ambiguous instructions do not create exceptions. The approver may revoke the exception at any time; the default rules resume at expiry. Exceptions do not override privacy, security, required authorization, or branch controls, and do not permit secret disclosure or unauthorized deployment.

## Murat Delen’s authority and default-branch merges

- Project rules, bots, and automation must not restrict, revoke, or transfer the existing administrator and pull-request merge authority of Murat Delen’s personal GitHub account (`muratdelen`). Additional human review may be defined later by a separate decision; it must not reduce his administrator or merge role.
- In NextEthics, default-branch merge authority is limited to Murat Delen and the explicitly identified GitHub apps: ChatGPT Codex Connector and Google Antigravity’s GitHub integration for Gemini. Other contributors may propose changes; opening a PR does not grant merge authority.
- Merge authority is not automatic merging. Use pull requests, attributable records, and applicable checks rather than direct pushes to the default branch. An app must not present its own work as an independent human review. When GitHub blocks an operation, establish the failing condition; do not fix it by reducing the owner’s authority or indiscriminately removing safeguards.

### Separate merge authority from safeguards

Use two active rulesets for NextEthics’ default branch. The access ruleset contains only **Restrict updates**, with PR-only exceptions for the three named identities. The independent safeguards ruleset has no exceptions; it requires pull requests, protects against force pushes and deletion, and retains applicable review and test requirements without introducing an additional blanket review requirement. Keep these safeguards effective before changing the access ruleset. GitHub may still label the scoped access exception “bypass rules”; it must never bypass the independent safeguards.
