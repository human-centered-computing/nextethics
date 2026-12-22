from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
STATES = {"HUMAN_APPROVED", "NO_HUMAN_DECISION", "HUMAN_REJECTED"}
LOCALES = {"en","tr","de","ar","ku","es","ja","zh-CN","fr","ru"}

class RuleRegisterTest(unittest.TestCase):
    def test_both_editions_have_all_states_and_locales(self):
        for name in ("RULE-REGISTER.md", "RULE-REGISTER.tr.md"):
            path = ROOT / "NextEthics" / name
            text = path.read_text(encoding="utf-8")
            rows = re.findall(r"^\| `([A-Z_]+)` \|", text, flags=re.M)
            self.assertEqual(set(rows), STATES, name)
            self.assertEqual(len(rows), len(STATES), name)
            self.assertEqual(set(re.findall(r"`([a-z][A-Za-z-]+)`", text)), LOCALES, name)
            for ref in re.findall(r"\]\(([^:)]+)\)", text):
                self.assertTrue((path.parent / ref).is_file(), ref)

    def test_directory_is_complete_and_bilingual(self):
        modules = {"NextEthics", "NextCouncil", "NextContribution", "NextAgora",
                   "NextArticle", "NextDeveloper", "NextDesign", "NextTeach", "NextAPI", "NextShield"}
        expected = set()
        for module in modules:
            for path in (ROOT / module).rglob("*.md"):
                if not any(path.name.endswith(f".{locale}.md") for locale in LOCALES - {"en"}):
                    expected.add(path.relative_to(ROOT).as_posix())
        for name, heading in (("README.md", "Categorized rule directory"),
                              ("README.tr.md", "Kategorili kural dizini")):
            directory = (ROOT / name).read_text(encoding="utf-8").split(f"## {heading}\n", 1)[1]
            refs = re.findall(r"\]\(([^#)]+)(?:#[^)]+)?\)", directory)
            self.assertEqual(len(refs), len(set(refs)), name)
            for ref in refs:
                self.assertTrue((ROOT / ref).is_file(), ref)
            normalized = {ref.replace(".tr.md", ".md") for ref in refs}
            self.assertEqual(normalized, expected, name)

    def test_nextdeveloper_commands_follow_the_ten_language_standard(self):
        folder = ROOT / "NextDeveloper" / "ai-commands"
        names = {"README.md"} | {f"README.{lang}.md" for lang in LOCALES - {"en"}}
        self.assertEqual({p.name for p in folder.glob("README*.md")}, names)
        commands = ("bitenler", "github gönder", "github gönder onaylı", "localhost göster", "rapor ver", "`onay`", "onay listele")
        proposal_ids = ("ND-PROP-001", "ND-PROP-002", "ND-PROP-003")
        for name in sorted(names):
            text = (folder / name).read_text(encoding="utf-8")
            for phrase in commands + proposal_ids:
                self.assertIn(phrase.lower(), text.lower(), name)

    def test_all_repository_markdown_paths_resolve(self):
        for path in ROOT.rglob("*.md"):
            if ".git" in path.parts:
                continue
            for ref in re.findall(r"\]\(([^#):]+)(?:#[^)]+)?\)", path.read_text(encoding="utf-8")):
                self.assertTrue((path.parent / ref).exists(), f"{path.relative_to(ROOT)}: {ref}")

if __name__ == "__main__":
    unittest.main()
