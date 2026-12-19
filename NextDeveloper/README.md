[English](README.md) · [Türkçe](README.tr.md)

# NextDeveloper working rules

Follow the [NextDesign labeling rule for synthetic previews](../NextDesign/README.md). Do not treat synthetic data as real records or release evidence.

## Default: development and test only

NextLife work remains in development and test until Murat Delen explicitly announces a move to production and states what will go live and where. Continue ordinary development and verification in test while awaiting that decision. Passing tests, merging a pull request, or using a university-branded URL does not authorize a production rollout.

- Use synthetic data and dedicated test accounts for routine testing. Use test credentials only where needed, in their intended test environment and with the minimum permissions necessary. Do not copy them into source code, commits, reports, prompts, screenshots, or external AI services. Do not use production credentials or actual institutional records as fixtures.
- Use synthetic inputs for AI routing tests. When testing whether institutional-only content stays inside the institution, label a synthetic fixture as internal and use a mock external connector to verify rejection without sending real data. A provider label or successful test by itself does not prove that the data stayed inside.
- Keep deployments, migrations, real notifications, and production configuration changes out of development tests. Record the environment and whether evidence comes from a fixture, isolated integration, or an authorized production check.

## HumanAI · Development standard: GitHub → localhost → GitHub

1. **Start from the current GitHub source.** Identify the module’s authoritative repository and target branch. Check open pull requests, fetch the current revision, and record the starting commit. Preserve the user’s existing local edits.
2. **Make only the requested change.** Edit the module’s own source files. Run relevant automated tests and, when needed, rebuild or restart only the affected local services.
3. **Verify the real NextLife journey in Google Chrome.** On the Mac, start at `http://nextlife.localhost/` and open the module through its menu. Verify the revision, required session and permissions, and the outcome of the changed operation. For NextAgora, this includes discussion selection, the active round, and the human contribution preview. A temporary port, a stale build, or a health check alone does not satisfy this step.
4. **Send the verified change to GitHub.** Push only the tested change to the appropriate repository and working branch; open or update the associated PR. If verification fails or the actual route is inaccessible, report the blocker before pushing. Share the PR link, tested commit, and verified route. This rule does not authorize merging or production deployment.

This sequence complements the [open-PR preflight](../NextEthics/HUMANAI-PR-PREFLIGHT.md), [localhost rules](localhost/README.md), and [human approval requirements](APPROVAL-AND-PREAPPROVAL.md). Pushing code to GitHub is not permission to publish a discussion contribution on a user’s behalf.

## Human-centered software development with AI

1. [Local source, Docker and browser verification](localhost/README.md).
2. [Human advance approval and its scope](APPROVAL-AND-PREAPPROVAL.md).
3. [GitHub review and main-branch safeguards](github/pull-requests.md).
4. **Verify installation from the approved NextSetup release.** At the institution’s target address, validate the revision, sign-in and affected modules. A local test or merge is not production authorization. Preserve existing data volumes and verified backups.

[**Retire obsolete components from active systems**](RETIRE-OBSOLETE-COMPONENTS.md).

Development evidence: [ETH-E002 · NextEvidence / NextDeveloper / Human AI](https://github.com/human-centered-computing/nextevidence/blob/9f500408fb86ba9234809af53b12ccee65e9c028/evidence/nextdeveloper/human-ai/ETH-E002.md) (restricted access). Keep case records in NextEvidence; NextEthics records the rule and the reference only.

[NextDesign: Design guidance](../NextDesign/README.md)

[Human advance and subsequent approval](APPROVAL-AND-PREAPPROVAL.md).

## Localhost development rules

[Read the single source of localhost developer rules](localhost/README.md).

[AI commands](ai-commands/README.md)
