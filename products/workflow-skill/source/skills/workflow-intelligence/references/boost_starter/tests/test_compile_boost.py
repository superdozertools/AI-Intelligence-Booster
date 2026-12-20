import sys, tempfile, unittest, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from compile_boost import compile_document, write_document, PROFILES, ROOT, digest

class TestCompiler(unittest.TestCase):
    def test_all_profiles(self):
        for profile, card in PROFILES.items():
            for mode in ["prepare", "amplify"]:
                with self.subTest(profile=profile, mode=mode):
                    result = compile_document(profile, mode, "unverified target", "My task")
                    self.assertIn(f"Mode: {mode.upper()}", result)
                    self.assertIn("Use only currently available authorized tools.", result)
                    self.assertNotIn("EXPERIMENTAL", result)
                    self.assertNotIn("Model-level benefit", result)
                    self.assertIn("Missing evidence", result)
                    if card:
                        self.assertIn(f"references/{card}.md", result)
                        self.assertIn("MIT License", result)
                    else:
                        self.assertIn("No external procedure card", result)
    def test_deterministic(self):
        self.assertEqual(compile_document("workflow","amplify","Chat"),compile_document("workflow","amplify","Chat"))
    def test_budget_rejects(self):
        with self.assertRaises(ValueError): compile_document("review","amplify","Chat",max_words=5)
    def test_unknown_profile(self):
        with self.assertRaises(ValueError): compile_document("arbitrary","amplify","Chat")
    def test_requires_goal_prepare(self):
        with self.assertRaises(ValueError): compile_document("general","prepare","Chat")
    def test_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"x.md"; s=write_document(p,"original")
            self.assertEqual(s,digest(b"original"))
            with self.assertRaises(FileExistsError): write_document(p,"replacement")
            self.assertEqual(p.read_text(),"original")
    def test_authority_names(self):
        with tempfile.TemporaryDirectory() as d:
            for n in ["AGENTS.md","SKILL.md","CLAUDE.md","GEMINI.md","x.exe"]:
                with self.assertRaises(ValueError): write_document(Path(d)/n,"text")
    def test_card_integrity(self):
        rec=json.loads((ROOT/"METHODS.json").read_text())
        for r in rec: self.assertEqual(digest((ROOT/r["path"]).read_bytes()),r["sha256"])
    def test_compact_core_only(self):
        result=compile_document("general","amplify","Chat")
        self.assertNotIn("## Selected reference procedure",result)
        self.assertNotIn("MIT License",result)
    def test_mode_difference(self):
        self.assertNotEqual(compile_document("workflow","prepare","Chat","goal"),compile_document("workflow","amplify","Chat","goal"))

if __name__ == "__main__": unittest.main()
