# NextArticle ethics

[English](README.md) · [Türkçe](README.tr.md) · [Deutsch](README.de.md) · [Parent](../README.md)

English is canonical. Directories, role names and stable identifiers are maintained in English.

These rules correspond to the NextCouncil NextArticle working group and apply within the authorized scope. **NextEthics owns the versioned rule text**; authorized humans use it for review. Link each review to the relevant rule IDs and rule revision. Never treat an internal ethics check as institutional clearance or journal peer review. These rules are a design standard, not a grant to collect data, appoint people or release a manuscript.

[NextArticle working group](https://github.com/human-centered-computing/nextcouncil/blob/main/NextArticle/README.md)

- [Author ethics](Authors/README.md)
- [Reviewer ethics](Reviewers/README.md)

## Article research, review and release loop

The following rules describe the NextArticle project workflow for an article that adopts the four-model gate. They supplement the author and reviewer rules above. The gate is an internal release condition, not a scholarly standard or a substitute for an editor, human reviewers or an institutional ethics committee.

### NA-W01 — From human need to renewed implementation

**Discussion → implementation → article → education → renewed implementation.** Record the human needs and decisions in NextAgora, test the resulting implementation, report what the evidence warrants, and prepare separate NextTeach material. Apply the lessons back to the implementation. Newly identified needs start a new discussion; they are not retroactively counted as outcomes of the prior cycle. In a human-centered Industry 5.0 and beyond project, justify design choices by agency, human responsibility, ability to seek help or challenge decisions, and outcomes for affected people, not solely by automation or throughput.

### NA-W02 — Human accountability, research integrity and sources

The responsible human author owns claims, attribution, revisions and the release decision. Document conflicts, material AI assistance, negative results, unresolved limitations, and applicable consent and institutional ethics requirements. AI is neither an author nor a journal reviewer. In each revision cycle reconsider human feedback and the literature; add new sources that directly address the changes when they exist. Verify titles, authors, publication status, and DOI or canonical publisher/source links, and confirm that each source actually supports the cited claim. Prefer relevant primary research and authoritative originals. Do not invent or pad citations, evidence, participant data, metrics, endorsements or approvals. Preserve material corrections and counterevidence visibly.

### NA-W03 — Distinguish evidence from claims

Separate a technical replay (including synthetic inputs, versioned fixtures, expected behavior, hashes and reproducibility limits), an AI-assisted audit, observed operational behavior, and measured human outcomes. A replay proves only the behavior exercised: it does not establish production readiness, accessibility conformance, human authorization, or effectiveness. A model's rating or verdict does not measure user benefit. Pin the exact decisions, implementation, artifacts, tests and results; state what was and was not exercised, which context or actors were simulated, and whether evidence comes from one environment or from the field. Record planned work, field-data and consent gaps as pending, not as results. Keep NextTeach materials and teaching examples distinct from research evidence.

### NA-W04 — Freeze, register and send the same candidate

1. Revise from substantive human or reviewer feedback; preserve an immutable English/Turkish manuscript registry. For each actual manuscript revision, send the updated Turkish file privately to the authorized recipient.
2. Save the revision and allowed evidence on GitHub through a guarded PR, and verify the intended version on `main` before sending it to reviewers. Record the manuscript commit, artifact manifest and packet digest. `main` is source/version history, not a web publication or journal submission.
3. Send **the same frozen candidate and scope** to genuine ChatGPT, Gemini, Claude and Codex review sessions. Include the authorized manuscript, actual artifacts and test outputs, the [living NextAgora index](https://github.com/human-centered-computing/nextagora/tree/main/NA-00000000001), and the immutable source locators used for the claims. A living index is a navigation aid, not a substitute for pinned evidence. Use public or specifically authorized material only; do not expose protected data, secrets, private session links or unapproved conversations. Submission of a URL does not mean the reviewer opened it.
4. Continue revisions and the work of available reviewers while another reviewer is unavailable; keep the absent response marked pending or unavailable. Never simulate, substitute or invent a verdict. A superseding manuscript revision must be reviewed again; earlier decisions do not approve the new candidate.

### NA-W05 — Review ledger and author response

For each genuine response, add an English record to `NextArticle/PeerReview/<manuscript-version>/<model-name>.md`, with the exact candidate commit and packet digest, supplied review task and evidence, actual material accessed or not inspected, model identity and known version, the original verdict, concerns, and the author response or pending status. Distinguish a complete response, a verified decision capture and an editorial summary. Explain redactions; omit private provider/session links, unauthorized content, sensitive personal data and credentials. Preserve disagreements, withheld decisions and precise scope. Save and merge each permitted record on the guarded source branch; do not silently overwrite earlier review history.

### NA-W06 — Separate repository merge from explicit release

Publish through NextArticle only when **all four actual model reviewers explicitly approve the same final manuscript version** and the accountable human author and required evidence, rights, confidentiality and institutional review gates are satisfied. A missing response, conditional or withheld judgment, older verdict, request for revision, positive reaction, or GitHub merge is not release approval. Even four favorable AI assessments are internal pre-submission checks; do not report actual journal peer review, indexing, acceptance, submission or accreditation. Do not contact or submit to a journal under this workflow. Retain a versioned release decision and carry the learning into NextTeach and the next implementation.
