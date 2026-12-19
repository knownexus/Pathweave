import datetime as dt
import importlib.util
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location('sync_status', Path(__file__).with_name('sync_status.py'))
sync_status = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync_status)

REGISTRY = """project: X
primary: ASC
branches:
  ASC:
    path: canons/ASC
    legacy_id: ALT
    transcript:
      packages: canons/ASC/transcripts/packages.yaml
      gaps: canons/ASC/transcripts/gaps
"""
STATE = """# state
**Current checkpoint:** `ALT-CP-20261210-003` — somewhere
**Latest sync attempt:** `ALT-SYNC-20261211-005`, PARTIAL
**Last complete safe-canon sync:** `ALT-SYNC-20261201-004`.
**Saved endpoint:** `TX-ASC-20261210-002` msg 0010, the hall
"""
LEDGER = """# ledger

## Coverage repairs still open

### ALT-COVERAGE-REPAIR-20261101-001 — a gap
**Status:** `PENDING`.

## ALT-CP-20261205-001 — old
**Status:** MERGED by `ALT-SYNC-20261201-004`.

## ALT-CP-20261208-002 — facts to merge
**Status:** PENDING

## ALT-SYNC-20261211-005 — partial
**Status:** PARTIAL (checkpointed by `ALT-CP-20261210-003`).

## ALT-CP-20261210-003 — scene save
**Status:** PENDING (scene-save; every fact is already MERGED by `ALT-SYNC-20261211-005`; no new facts).
"""
PACKAGES = """schema: x
packages:
  - order: 001
    id: TX-ASC-20261210-001
    semantic_index: done
  - order: 002
    id: TX-ASC-20261210-002
    semantic_index: done
  - order: 003
    id: TX-ASC-20261212-001
    semantic_index: pending
active_spool:
  id: TX-ASC-LIVE-001
"""


class SyncStatusTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for rel, text in {'control/branch_registry.yaml': REGISTRY, 'canons/ASC/00_CURRENT_STATE.md': STATE,
                          'canons/ASC/11_LIVE_SESSION_LEDGER.md': LEDGER, 'canons/ASC/transcripts/packages.yaml': PACKAGES}.items():
            (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.root / rel).write_text(text, encoding='utf-8')

    def tearDown(self):
        self.tmp.cleanup()

    def test_report(self):
        s = sync_status.status(self.root, today=dt.date(2026, 12, 21))
        self.assertEqual(s['canon'], 'ASC')
        self.assertEqual(s['last_complete_sync'], 'ALT-SYNC-20261201-004')
        self.assertEqual(s['last_complete_sync_age_days'], 20)
        self.assertEqual([e['id'] for e in s['open_checkpoints']], ['ALT-CP-20261208-002', 'ALT-CP-20261210-003'])
        self.assertEqual(s['relabel_candidates'], ['ALT-CP-20261210-003'])
        self.assertEqual(s['checkpoints_needing_merge'], ['ALT-CP-20261208-002'])
        self.assertEqual(s['open_syncs'], ['ALT-SYNC-20261211-005'])
        self.assertEqual(s['open_coverage_repairs'], 1)
        self.assertEqual(s['packages_after_endpoint'], {'count': 1, 'ids': ['TX-ASC-20261212-001']})
        self.assertEqual(s['packages_awaiting_semantic_index']['ids'], ['TX-ASC-20261212-001'])
        self.assertTrue(s['attention'])
        self.assertIn('1 packages awaiting /index-transcripts', s['reasons'])
        self.assertIn('relabel MERGED', sync_status.render(s))

    def test_thresholds_and_unknown_endpoint(self):
        (self.root / 'canons/ASC/transcripts/packages.yaml').write_text('packages: []\n', encoding='utf-8')
        s = sync_status.status(self.root, thresholds={'open_checkpoints': 1})
        self.assertIsNone(s['packages_after_endpoint'])
        self.assertEqual(s['reasons'], ['1 checkpoints with facts not yet merged'])
        with self.assertRaises(SystemExit):
            sync_status.status(self.root, 'NOPE')


if __name__ == '__main__':
    unittest.main()
