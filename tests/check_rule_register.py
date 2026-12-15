from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
STATES = {"HUMAN_APPROVED", "NO_HUMAN_DECISION", "HUMAN_REJECTED"}
LOCALES = {"en","tr","de","ar","ku","es","ja","zh-CN","fr","ru"}

class RuleRegisterTest(unittest.TestCase):
    def test_both_editions_have_all_states_and_locales(self):
        for name in ("RULE-REGISTER.md", "RULE-REGISTER.tr.md"):
            path = ROOT / "docs" / name
            text = path.read_text(encoding="utf-8")
            rows = re.findall(r"^\| `([A-Z_]+)` \|", text, flags=re.M)
            self.assertEqual(set(rows), STATES, name)
            self.assertEqual(len(rows), len(STATES), name)
            self.assertEqual(set(re.findall(r"`([a-z][A-Za-z-]+)`", text)), LOCALES, name)
            for ref in re.findall(r"\]\(([^:)]+)\)", text):
                self.assertTrue((path.parent / ref).is_file(), ref)

if __name__ == "__main__":
    unittest.main()
