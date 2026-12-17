# Developer Rules for Localhost Work

[Türkçe](README.tr.md)

## One source, one localhost address

Build each module from its assigned canonical Git checkout. Record the repository, branch, commit, artifact identifier, and exact address. Verify the result in a browser at the actual NextLife localhost address used by the person. A separate checkout, old artifact, or different-port pretest is not delivery. Preserve existing edits. Keep temporary files, tests, and reports in the user-designated workspace.

Apply changes to the owning repository and synchronize the intended branch without overwriting local edits. NextLife owns the Java backend; NextDesign owns the shared Angular UI. Use designated `CHATGPT` or `GEMINE` folders for scratch work. Do not create parallel working roots or build from scratch copies or archives.

## Mandatory delivery gate: “show it on localhost”

“Show it on localhost” means the running product at `http://nextlife.localhost/` on the user’s Mac, on the exact affected route (for the workspace, `/home`). Change the owning module’s canonical source in the user’s Human Centered Computing workspace. NextDesign owns shared interface and layout changes. Build the normal local Docker artifact from that source and run it at the existing address. Scratch folders hold drafts, checks and backups only.

A separate preview, an alternate port, a different computer, or manual edits or file copies to a running container do not meet this gate. Do not report “applied” until the changed source and resulting artifact are identified and the visible behavior is reproduced on the actual route. If only a preview exists, or access/sign-in prevents verification, say exactly what was tested and what remains. Keep scope-specific GitHub and main-branch approvals separate; a localhost request is not approval to publish or merge.

## Showing the result

After a module update, give the verified result with its actual localhost link. Do not present a NextAPI pretest or any other alternate port as the product address. Distinguish live status, isolated tests, and unavailable dependencies.

## Publishing and merging under advance approval

When the person previously approved sending a specific change to GitHub and merging it into the main branch, verify the source in the canonical repository and run the required tests. If the scope, target repository and branch match the valid approval, use the normal PR workflow and merge after the mandatory checks pass without seeking duplicate approval. Do not bypass protections or required independent review.

Stop for new scope, unexpected automated deployment, failed checks, or changed approval conditions. Do not merge an outstanding PR merely to clear the list. Report preparation, PR, merge and deployment separately.

## Docker, NextSetup and evidence

- Local development and institutional installation are separate. Starting a module manually does not demonstrate that NextSetup installs it. Validate the approved GitHub revision or pinned image in a separate clean institution profile.
- Repeat the same user flow with the approved code and equivalent behavior-affecting conditions. Record revision, local edits, Docker image, port, data, authorization, sign-in and health conditions. If an experiment deliberately differs, do not treat it as release evidence.
- Verify health, access and essential behavior separately. Distinguish running, stopped, not-installed and unverified Docker services. Administrative inventory visibility does not grant service privileges.
- The implementer records reproducible evidence and failed attempts. Independent verification should use the actual address the person opens. Mark the work Done only for the verified scope.
- Save evidence in the matching NextEvidence module category without changing access. Keep credentials and raw institutional data out of reports and GitHub.

Before human testing, record behavior-affecting feature flags and configuration. Do not introduce undisclosed settings, helpers, prebuilt images or special routes. Compare local work with a clean NextSetup installation using the approved GitHub revision before claiming parity.

Case and evidence: [ETH-E003 · NextEvidence / NextDeveloper / Human AI](https://github.com/human-centered-computing/nextevidence/blob/3760d3f8b252b6abb3d89fa2e89c039cd6d90bd9/evidence/nextdeveloper/human-ai/ETH-E003.md) (restricted access).

Related sources: [NextDeveloper rules](../README.md) and [human approval](../APPROVAL-AND-PREAPPROVAL.md).
