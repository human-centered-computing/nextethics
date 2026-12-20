[English](README.md) · [Türkçe](README.tr.md)

# NextDesign: Mark missing integrations in previews

When designing with synthetic data for an unavailable or unverified module connection, place a compact red label next to the example it qualifies. Show only the canonical module name: **NextMessage**, for example. Keep the main sentence natural. Do not add brackets or a repeated explanation to the layout. Use an accessible name and a short tooltip that explain the label; it must not be read as a real outage. Support high contrast, narrow layouts and right-to-left reading order.

Example: “You have three new messages.” **NextMessage** (the module name is red in the interface).

Show the example only in the development preview. Do not present the sample counter, message, approval or action as real data on the standard screen. Show realistic states and keep unrelated controls usable. During handoff, state which connection is missing and what a real successful flow would demonstrate.

[NextDeveloper: Implementation and acceptance rule](../NextDeveloper/README.md)

## Shared module navigation standard

- Selecting a module by name opens its overview at `/<module-id>`. Do not require a stop at a components page.
- Label submenu entries with the component's name. Use `/<module-id>/bilesen` for the list and `/<module-id>/bilesen1`, `bilesen2` and so on for numbered pages, without hyphens. Keep previous shared addresses working where possible.
- Use sentence case for module header slogans. Preserve proper names and abbreviations.
- Follow the [NextTeach standard](../NextTeach/README.md#module-lessons-and-access-standard) for the support-to-training path.
