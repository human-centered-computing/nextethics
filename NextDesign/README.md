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

## Search standard

Both behaviors share a layout: the label above the row and the input and any action side by side. Place the action at the right in left-to-right languages and at the logical end in right-to-left languages. Enter and **Search** do the same thing without submitting the enclosing form.

1. **Show all:** Start with the complete list the current user is allowed to browse, such as units or programs. Typing narrows it; **Show all** clears the filter. Do not silently change the current selection.
2. **Search to retrieve:** An identity directory or query-only source starts empty. Once the query is sufficient, the end-aligned **Search** action or Enter retrieves results. Never bulk-list people; fetch only the fields needed to make a selection from the authorized source. Clear prior results and selection when the query changes.

Separate loading, empty results, and source failures. NextVoice unit selection uses **Show all**; the NextVoiceCenter NextID directory uses **Search to retrieve**. This records project design direction, not a separate Council ruling.

## Simple and Detailed view standard

- **Simple** puts the main task first: required fields, the primary action, current status, and warnings needed to proceed. Keep optional or infrequent controls behind a short, clearly labeled disclosure. Hide lengthy guidance, examples, and secondary details.
- **Detailed** presents the same task with explanations in context. Help first-time users choose with short examples, why a field matters, what happens if they leave it blank, and what to do next. Repeating text or only changing the selected button's color is not enough.
- Switching views preserves drafts, record selection, destination, progress, and permissions. Essential warnings and action requirements remain accessible in both views. The choice works with a keyboard and exposes its selected state to assistive technology.
- **Acceptance check:** Compare both views, including on a narrow screen. Enter a draft, switch modes, and verify it remains intact. For example, NextVoice Simple shows the basic submission form with a collapsible destination; Detailed opens the destination selector and adds the getting-started and tracking guides.

This is a project design standard. It does not constitute a Council decision or grant authority to process personal data.

## Information icon standard

Use the shared **lightbulb** with an **Information** label or an equivalent descriptive heading for guides, tips, and explanatory callouts. The icon must not carry the meaning alone. Assistive technology reads the adjacent text; the decorative SVG is not announced separately. Errors, warnings, successes, and mandatory action notices retain their own icons and labels. The NextVoice Detailed view’s “How it works” guide is an example.

## Information and status panel standard

- Use one panel frame: a centered icon and visible label on a tinted header, with the explanation below it. Guides and tips use the **Information** label and lightbulb; the header expands the explanation within the same panel.
- Use a distinct icon, label and tint for **Error**, **Warning**, **Success**, **Loading** and **No results**. Never rely on color or icon alone. Keep the short status summary visible; optional warning detail may expand within the panel. Never hide urgent errors or essential safety information. Blocking errors and important warnings stay visible in both Simple and Detailed views.
- Say what happened and what to do next. Reserve `alert` for urgent failures and use `status` for non-urgent dynamic updates; static guidance should not be a live announcement. Distinguish a failed request from an empty list and from an unmatched search. Keep valid selections and drafts when the status changes.
- Use the shared NextDesign components `nd-info-note-panel` and `nd-status-panel` in new screens. The NextVoice QR designer distinguishes loading, NextOrg unavailability and an empty result.

Simple and Detailed use the same preference across the shared workspace. The selected state uses text, a check mark and an accessible pressed state rather than color alone. Detailed view adds an inline module guide; technical information must not replace or reset the draft, search or open record. A working design preview does not prove that the standalone or deployed module has been adapted.
