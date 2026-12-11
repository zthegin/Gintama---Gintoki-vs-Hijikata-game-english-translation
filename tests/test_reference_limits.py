# Unofficial fan translation; no game ownership is claimed. See RIGHTS.md.
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import check_issue_import
import issue_imports
import validate_pr
import validate_promotion
from test_project import Fixture, HASH


BATTLE = "reference/battle.json"
SCRIPT = "battle/script/message/example.msb"


def padded_json(value, size):
    raw = json.dumps(value, separators=(",", ":")).encode("utf-8")
    # Legal JSON whitespace exercises byte limits without a large fake inventory.
    return raw + b" " * max(0, size - len(raw))


class ReferenceLoadLimitTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.path = Path(temporary.name) / "battle.json"

    def test_only_exact_battle_reference_gets_the_larger_limit(self):
        self.path.write_bytes(padded_json({}, 2_000_001))
        self.assertEqual(validate_pr.load_reference(self.path, BATTLE), {})
        for relative in ("reference/opening_scene.json", "reference/cutscenes/s02.json"):
            with self.subTest(relative=relative):
                with self.assertRaisesRegex(ValueError, "Oversized file"):
                    validate_pr.load_reference(self.path, relative)
        with self.assertRaisesRegex(ValueError, "Oversized file"):
            validate_pr.load(self.path)
        for relative in ("translations/ready/battle.json", "other/battle.json"):
            with self.subTest(relative=relative):
                with self.assertRaisesRegex(ValueError, "Unsupported reference"):
                    validate_pr.load_reference(self.path, relative)

    def test_battle_limit_accepts_ten_million_bytes_and_rejects_one_more(self):
        self.path.write_bytes(padded_json({}, 10_000_000))
        self.assertEqual(validate_pr.load_reference(self.path, BATTLE), {})
        with self.path.open("ab") as stream:
            stream.write(b" ")
        with self.assertRaisesRegex(ValueError, "Oversized file"):
            validate_pr.load_reference(self.path, BATTLE)

    def test_large_battle_json_still_rejects_duplicate_and_nonfinite_values(self):
        for raw in (b'{"x":1,"x":2}', b'{"x":NaN}', b'{"x":Infinity}',
                    b'{"x":-Infinity}', b'{"x":1e999}'):
            self.path.write_bytes(raw + b" " * 2_000_001)
            with self.subTest(raw=raw):
                with self.assertRaisesRegex(ValueError, "Duplicate JSON key|Non-finite"):
                    validate_pr.load_reference(self.path, BATTLE)


class LargeBattleValidationTests(Fixture):
    def setUp(self):
        super().setUp()
        self.pack = {
            "format": "gintama-battle-v1", "notes": [],
            "scripts": [{
                "script": SCRIPT, "source_msb_sha256": "b" * 64,
                "source_cdb_sha256": "c" * 64, "record_count": 1,
                "messages": [{"offset": 4, "source_words_sha256": HASH,
                              "parts": ["Old line."]}],
            }],
        }
        for root in (self.base, self.candidate):
            (root / "graphics").mkdir()
            self.write(root, "graphics/ui_recipes.json", {"source_rom_sha256": "d" * 64})
            self.write(root, "reference/battle_index.json", {
                "format": "gintama-battle-index-v1", "source_rom_sha256": "d" * 64,
                "scripts": [{"script": SCRIPT, "source_msb_sha256": "b" * 64,
                             "records": [[4, 20, HASH, 1]]}],
            })
            self.write(root, "credits/issue_imports.json", {
                "format": "gintama-issue-imports-v1", "entries": [],
            })
            (root / BATTLE).write_bytes(padded_json(self.pack, 2_000_001))
        self.proposed = copy.deepcopy(self.pack)
        self.proposed["scripts"][0]["messages"][0]["parts"] = ["New line."]
        (self.candidate / BATTLE).write_bytes(padded_json(self.proposed, 2_000_001))

    def test_large_battle_edit_passes_real_pr_and_promotion_validation(self):
        self.assertEqual(validate_pr.validate(self.base, self.candidate)["english_changes"], 1)
        self.assertEqual(validate_promotion.validate(self.base, self.candidate)["changed_files"], 1)

    def test_oversized_battle_is_rejected_in_repository_pr_and_promotion_paths(self):
        (self.candidate / BATTLE).write_bytes(padded_json(self.proposed, 10_000_001))
        with self.assertRaisesRegex(ValueError, "Oversized file"):
            validate_pr.check_repo(self.candidate)
        for validate in (validate_pr.validate, validate_promotion.validate):
            with self.subTest(validator=validate.__module__):
                with self.assertRaisesRegex(ValueError, "Oversized file"):
                    validate(self.base, self.candidate)

    def test_large_battle_edit_does_not_allow_code_changes(self):
        for root in (self.base, self.candidate):
            (root / "tools").mkdir()
            (root / "tools/helper.py").write_text("VALUE = 1\n", encoding="utf-8")
        (self.candidate / "tools/helper.py").write_text("VALUE = 2\n", encoding="utf-8")
        for validate, message in (
            (validate_pr.validate, "Ordinary PRs"),
            (validate_promotion.validate, "Only staged translations"),
        ):
            with self.subTest(validator=validate.__module__):
                with self.assertRaisesRegex(ValueError, message):
                    validate(self.base, self.candidate)

    def test_issue_import_reconstructs_and_promotes_a_large_battle_reference(self):
        issue = {
            "number": 7,
            "repository_url": f"https://api.github.com/repos/{issue_imports.REPOSITORY}",
            "html_url": f"https://github.com/{issue_imports.REPOSITORY}/issues/7",
            "user": {"login": "example-translator", "id": 42, "type": "User"},
            "updated_at": "2026-10-29T01:00:00Z",
            "body": (
                "Battle translation suggestion\n\nID: message_example_00000004\n"
                f"Script: {SCRIPT}\nOffset: 4\nSource SHA-256: {HASH}\n"
                'English parts (JSON):\n["Try me!"]\n\n'
                "Keep the parts in order. No source game text is included.\n"
                "A maintainer must review the English and test a local build."
            ),
        }
        outputs, _ = issue_imports.propose(self.base, issue)
        for name, raw in outputs.items():
            (self.candidate / name).write_bytes(raw)
        result = check_issue_import.validate(
            self.base, self.candidate, fetch=lambda number, token=None: issue
        )
        self.assertEqual(result["english_changes"], 1)
        self.assertEqual(validate_promotion.validate(self.base, self.candidate)["staged_issues"], 1)


if __name__ == "__main__":
    unittest.main()
