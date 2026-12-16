[English](README.md) · [Türkçe](README.tr.md)

# NextDeveloper: Synthetic-data preview rule

When a development preview uses synthetic data for a planned module whose real integration is missing or not yet verified, put a compact red label beside the sample content. The only visible text in the label is the canonical module name, for example `NextMessage`. The label marks the integration gap; it does not say the live service is offline. Describe its meaning in a localized accessible name or tooltip, not in a repeated paragraph.

- Enable examples only in explicitly selected development previews. Do not substitute them for real account data, unread counts, approvals or delivery receipts in a normal session. They must not send real messages, create real approvals or affect operational metrics.
- In reviews, verify both paths: the sample has its marker, while the normal route has no synthetic content. Cover keyboard use, theme contrast and text alternatives so color is not the only way to understand the state.
- Remove the sample marker from the normal feature only after authorized tests verify the real flow, access restrictions and failure states. Keep isolated fixtures available for development. An example is not release evidence.

This documents a development rule. It does not approve a deployment, grant access, or record a NextCouncil decision.

## Default: development and test only

NextLife work remains in development and test until Murat Delen explicitly announces a move to production and states what will go live and where. Continue ordinary development and verification in test while awaiting that decision. Passing tests, merging a pull request, or using a university-branded URL does not authorize a production rollout.

- Use synthetic data and dedicated test accounts for routine testing. Use test credentials only where needed, in their intended test environment and with the minimum permissions necessary. Do not copy them into source code, commits, reports, prompts, screenshots, or external AI services. Do not use production credentials or actual institutional records as fixtures.
- Use synthetic inputs for AI routing tests. When testing whether institutional-only content stays inside the institution, label a synthetic fixture as internal and use a mock external connector to verify rejection without sending real data. A provider label or successful test by itself does not prove that the data stayed inside.
- Keep deployments, migrations, real notifications, and production configuration changes out of development tests. Record the environment and whether evidence comes from a fixture, isolated integration, or an authorized production check.

## Human-centered software development with AI

1. **One working root.** Keep module checkouts in the agreed Human Centered Computing workspace. Use each module's named checkout as its source of truth. Use the designated `CHATGPT` folder for ChatGPT scratch work and `GEMINE` for Gemini scratch work; do not create parallel working roots or build from scratch, archive, or temporary copies.
2. **Start from GitHub.** Synchronize the intended branch without overwriting local work. Apply changes to the owning module checkout. NextLife owns its Java backend, and NextDesign owns the shared Angular UI.
3. **Rebuild and verify on `http://nextlife.localhost/`.** Build Docker from those exact checkouts, then verify that the browser serves the new revision. The assistant and human each review the real entry point. Distinguish catalog visibility, container status, and functional verification; an unavailable module must not appear healthy. Use synthetic data and local test accounts only.
4. **Publish only after human approval.** Do not push a local change, open a pull request for it, or merge it without approval covering the change and the proposed operation. Record the exact source revision, tests, and limitations. Do not send private archives, credentials, or institutional data to GitHub.
5. **Reinstall from the approved release.** Use NextSetup with an approved, traceable GitHub release for the institution. Verify that the institution's NextLife address serves that revision and validate sign-in and the affected modules. A local test or a GitHub merge does not authorize a production rollout. Keep existing data volumes and verified backups; do not reuse the archive as a build source.

Development evidence: [ETH-E002 · NextEvidence / NextDeveloper / Human AI](https://github.com/human-centered-computing/nextevidence/blob/9f500408fb86ba9234809af53b12ccee65e9c028/evidence/nextdeveloper/human-ai/ETH-E002.md) (restricted access). Keep case records in NextEvidence; NextEthics records the rule and the reference only.

[NextDesign: Design guidance](../NextDesign/README.md)

[Human advance and subsequent approval](APPROVAL-AND-PREAPPROVAL.md).

## Rule: Test and release conditions must be verifiable

Before human testing, disclose and record the revision, local edits, Docker image, active feature flags, service profile, and configuration differences that affect the result. Do not record credentials or private data. Do not change test behavior with an undisclosed setting, added service, prebuilt image, or special route.

Local work and the GitHub/NextSetup installation must reproduce the same user flow from the approved code under equivalent behavior-affecting conditions. If an experiment needs different conditions, disclose them beforehand and do not use its result as release evidence. Reinstall the approved GitHub version cleanly and repeat the same user flow before claiming parity. A current checkout is not evidence that a service is operational.

Case and evidence: [ETH-E003 · NextEvidence / NextDeveloper / Human AI](https://github.com/human-centered-computing/nextevidence/blob/3760d3f8b252b6abb3d89fa2e89c039cd6d90bd9/evidence/nextdeveloper/human-ai/ETH-E003.md) (restricted access).

## Rule: Verify local development and NextSetup installation separately

- **Local development**: Build the module from its assigned canonical checkout and run it in Docker at the requested `http://nextlife.localhost/` address. Do not present another checkout, an old image, or a different-port preview as the requested module’s current build. If more than one repository is involved, identify the module service and shared interface sources separately.
- **Verify the source**: Record the repository and branch, commit and any local edits, the resulting package or image, and the exact address verified in the browser. Preserve existing local edits. Keep test records, build outputs, temporary patches and reports in the user-designated work area; that area does not replace the canonical product checkout.
- **Local status and permissions**: A manual local start is not a NextSetup installation. Distinguish running, stopped, not-installed and unverified Docker services. Ordinary navigation remains permission-scoped; an administrative inventory may list all modules with their status, but visibility grants no operation or data access.
- **Institutional installation**: NextSetup installs approved GitHub versions or pinned images for a separate institution profile. Repeat service health, sign-in, and essential workflows in a clean installation. Local success is not evidence that the installer or institutional deployment succeeds. Installer readiness does not block local development.
- Report the environments separately. Do not equate health checks with user access, or a plan with an installation. Record successes and failures, storing case evidence in NextEvidence.

Detailed implementation and preapproved GitHub delivery: [localhost development standard](localhost/README.md).
