[English](README.md) · [Türkçe](README.tr.md)

# NextDeveloper: Synthetic-data preview rule

When a development preview uses synthetic data for a planned module whose real integration is missing or not yet verified, put a compact red label beside the sample content. The only visible text in the label is the canonical module name, for example `NextMessage`. The label marks the integration gap; it does not say the live service is offline. Describe its meaning in a localized accessible name or tooltip, not in a repeated paragraph.

- Enable examples only in explicitly selected development previews. Do not substitute them for real account data, unread counts, approvals or delivery receipts in a normal session. They must not send real messages, create real approvals or affect operational metrics.
- In reviews, verify both paths: the sample has its marker, while the normal route has no synthetic content. Cover keyboard use, theme contrast and text alternatives so color is not the only way to understand the state.
- Remove the sample marker from the normal feature only after authorized tests verify the real flow, access restrictions and failure states. Keep isolated fixtures available for development. An example is not release evidence.

This documents a development rule. It does not approve a deployment, grant access, or record a NextCouncil decision.

[NextDesign: Design guidance](../NextDesign/README.md)
