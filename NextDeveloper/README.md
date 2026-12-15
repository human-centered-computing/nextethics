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

[NextDesign: Design guidance](../NextDesign/README.md)

[Human advance and subsequent approval](APPROVAL-AND-PREAPPROVAL.md).
