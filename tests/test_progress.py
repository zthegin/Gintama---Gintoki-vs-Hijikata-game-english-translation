# Unofficial fan translation project for Gintama: Gintoki vs. Hijikata!? Kabukichou Gintama Dai Soudatsusen!! (Nintendo DS).
# I do not own Gintama or the original game. No affiliation or endorsement is implied.
# Use only legally obtained ROMs; piracy is discouraged. See RIGHTS.md for licensing and rights limits.
import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ProgressTests(unittest.TestCase):
    def test_battle_progress_distinguishes_editable_index_from_scanned_records(self):
        index = json.loads((ROOT / "reference/battle_index.json").read_text())
        pack = json.loads((ROOT / "reference/battle.json").read_text())
        editable = sum(len(s["records"]) for s in index["scripts"])
        scanned = sum(s["record_count"] for s in pack["scripts"])
        filled = sum(len(s["messages"]) for s in pack["scripts"])
        self.assertGreater(scanned, editable)
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / "tools/progress.py")],
            capture_output=True, text=True, check=True,
        )
        self.assertIn(f"Battle: {filled}/{editable} editable indexed records", result.stdout)
        self.assertIn(f"{scanned - editable} outside the editable index", result.stdout)
