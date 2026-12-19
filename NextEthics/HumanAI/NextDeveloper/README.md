# HumanAI · NextDeveloper / Development

[English](README.md) · [Türkçe](README.tr.md)

1. **Start from the current GitHub source.** Identify the module’s authoritative repository and target branch. Check open pull requests, fetch the current revision, and record the starting commit. Preserve the user’s existing local edits.
2. **Make only the requested change.** Edit the module’s own source files. Run relevant automated tests and, when needed, rebuild or restart only the affected local services.
3. **Verify the real NextLife journey in Google Chrome.** On the Mac, start at `http://nextlife.localhost/` and open the module through its menu. Verify the revision, required session and permissions, and the outcome of the changed operation. For NextAgora, this includes discussion selection, the active round, and the human contribution preview. A temporary port, a stale build, or a health check alone does not satisfy this step.
4. **Send the verified change to GitHub.** Push only the tested change to the appropriate repository and working branch; open or update the associated PR. If verification fails or the actual route is inaccessible, report the blocker before pushing. Share the PR link, tested commit, and verified route. This rule does not authorize merging or production deployment.

This sequence complements the [open-PR preflight](../../HUMANAI-PR-PREFLIGHT.md), [localhost rules](../../../NextDeveloper/localhost/README.md), and [human approval requirements](../../../NextDeveloper/APPROVAL-AND-PREAPPROVAL.md). Pushing code to GitHub is not permission to publish a discussion contribution on a user’s behalf.

