# Human approval: advance and subsequent approval

An authorized person can explicitly approve a task at two points.

- **Advance approval:** The person authorizes identified work and its boundaries in advance. When the recorded approval still covers the action, scope and applicable revision, do not ask again. For example, express authority to merge a jointly scoped change can be used through the normal pull request process without a second confirmation.
- **Subsequent approval:** If there is no valid prior decision, or the AI prepared work the person was not aware of, summarize the work, verified results and proposed action. The person decides after reviewing that summary but before the merge, deployment or other consequential action.

Record the decision-maker, task and action, constraints, exact revision where applicable, and validity. Ask again if the record is missing or ambiguous, approval was revoked, or the action, scope or revision falls outside it. Silence is not approval. Advance approval does not authorize unspecified repositories, production deployment, or bypassing protections.

NextAI and other AI systems cannot grant human approval or approve their own work. Report preparation, tests, merges and production delivery separately. Mark finished work “Done”; for unfinished work report verified steps, remaining work and failures.

## Evidence-based delivery and approval

1. The implementer records the objective, exact revision, changed files, reproducible tests, failed attempts and unverified work.
2. A separate reviewer reproduces a material outcome, preferably through the actual entry point the person will use. Evidence from a different version or only a simulation is labeled as such. Insufficient evidence is not reported as done.
3. Record verified and unverified results in the applicable NextEvidence module category without changing their access level. If new human approval is required, include verified evidence and its limits with the decision summary. Do not repeat a still-valid advance approval for the same scope; advance approval does not waive evidence or independent verification. AI verification is not human approval.

For implementation and merge details, see the [localhost standard](localhost/README.md).
