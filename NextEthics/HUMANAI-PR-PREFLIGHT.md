# HumanAI rule: Check open pull requests before editing

**Rule:** `HUMANAI-PR-001` · [Türkçe](HUMANAI-PR-PREFLIGHT.tr.md)

1. Before a new change, inspect open pull requests in the target repository, its main branch and the intended files. First consider reusing or completing any existing PR for the same work or overlapping files.
2. Merge a relevant predecessor only when its scope is appropriate, current head and target are verified, required checks pass, no unresolved objection or conflict remains, and the action is authorized. Pin the expected head for the merge.
3. Do not bulk-merge or close blocked, failing or unrelated PRs. Record the reason. If genuinely independent, continue in separate files and a separate branch; recheck the base after advancing main.
4. Verify the result on main. A merge does not authorize deployment, external peer review or article publication.

This is documented HumanAI working practice, not a new GitHub ruleset, branch protection or automated gate.
