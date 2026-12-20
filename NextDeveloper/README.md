[English](README.md) · [Türkçe](README.tr.md)

# NextDeveloper working rules

Follow the [NextDesign labeling rule for synthetic previews](../NextDesign/README.md). Do not treat synthetic data as real records or release evidence.

## Default: development and test only

NextLife work remains in development and test until Murat Delen explicitly announces a move to production and states what will go live and where. Continue ordinary development and verification in test while awaiting that decision. Passing tests, merging a pull request, or using a university-branded URL does not authorize a production rollout.

- Use synthetic data and dedicated test accounts for routine testing. Use test credentials only where needed, in their intended test environment and with the minimum permissions necessary. Do not copy them into source code, commits, reports, prompts, screenshots, or external AI services. Do not use production credentials or actual institutional records as fixtures.
- Use synthetic inputs for AI routing tests. When testing whether institutional-only content stays inside the institution, label a synthetic fixture as internal and use a mock external connector to verify rejection without sending real data. A provider label or successful test by itself does not prove that the data stayed inside.
- Keep deployments, migrations, real notifications, and production configuration changes out of development tests. Record the environment and whether evidence comes from a fixture, isolated integration, or an authorized production check.

## HumanAI

[HumanAI · NextDeveloper / Development](../NextEthics/HumanAI/NextDeveloper/README.md)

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

## Define and verify standards while developing

1. **Check the current standard before implementation.** Follow [NextDesign](../NextDesign/README.md) and [NextTeach](../NextTeach/README.md) for module, menu, route, support and training changes.
2. **Make uncertainty visible.** For a new or nonconforming case, distinguish a product deviation from a gap in the standard. Fix the product if the rule covers the case; otherwise propose a rule or revision with an example and evidence. Do not silently treat a one-off solution as the standard.
3. **Verify the complete user journey.** Follow the user's entry point through to the working feature. For example, seeing a lesson heading does not prove that its exercise works.
4. **Share the verified standard.** Document agreed rules in NextEthics with examples, acceptance criteria and migration guidance where needed. Update shared components and tests in affected modules. This is how open possibilities become verified common practice.
