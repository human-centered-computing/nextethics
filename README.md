# HumanAI 1.0 website presentation

The Pages branch presents one current **working agreement**, HumanAI 1.0. Continue updating its exact source revision under this label until the owner explicitly requests a new version. Do not change release tags or Council status by changing a web label. The authoritative English and Turkish source revisions are pinned by commit and SHA-256 in the current working-text record.

- Current working text: approved by the project owner on 22 December 2026; the explicit Legal Council enactment and publication approval of 23 December 2026 is recorded (reported 1/1 eligible vote). Membership and representative authority were not independently audited; no signature or third-party vote was inferred. See the bilingual decision in `decisions/`.
- The canonical text files are byte-for-byte copies of commit `da2a63601d9a0cf65cd3e825e6bbc6b4193ef169` in the agreement repository. Maintain the status statement, source pin and checksums together in HTML, clipboard helper, and `releases/current-working-1.0.txt`.
- English and Turkish are the current verified source languages. Other locale URLs go to the translation draft tool, drawing from current English; they are not advertised as verified translations.
- Older URLs redirect or point to the current source. Prior text, formal release records and translations are preserved in Git history; the historical release records are preserved and marked as historical evidence, not active choices.
- Validate before deployment: `python3 tests/check_current_agreement.py` and `node --check language-current.js`. For publication, update only the configured Pages branch, not main or release tags, and verify the live URLs and source bytes again.
