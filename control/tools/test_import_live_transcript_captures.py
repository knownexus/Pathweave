import hashlib
import importlib.util
from pathlib import Path
import tempfile
import unittest

MODULE = Path(__file__).with_name('import_live_transcript_captures.py')
spec = importlib.util.spec_from_file_location('import_live_transcript_captures', MODULE)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

REGISTRY = '''project: Pathweave
primary: ASCENDANT
branches:
  ASCENDANT:
    path: canons/ASCENDANT
    transcript:
      capture_manifest: canons/ASCENDANT/transcripts/live/manifest.yaml
      capture_root: canons/ASCENDANT/transcripts/live/captures
'''
PACKAGES = '''schema: pathweave-transcript-package-index/v1
canon: ASCENDANT
package_root: transcripts/sessions
packages:
active_spool:
  id: TX-ASC-LIVE-001
  path: canons/ASCENDANT/legacy.md
  status: legacy_frozen
'''
INDEX = '''# Index

## Imported ASCENDANT packages

| Order | Package ID | Date | Source | Coverage / note |
|---:|---|---|---|---|

## Legacy live spool chain
'''
MANIFEST = '''schema: pathweave-live-capture-manifest/v1
canon: ASCENDANT
capture_root: canons/ASCENDANT/transcripts/live/captures
next_sequence: 2
total_captures: 1
total_messages: 2
last_capture:
  id: CAP-ASC-20261019-000001
  path: canons/ASCENDANT/transcripts/live/captures/CAP-ASC-20261019-000001.md
  sha256: unused-by-import-test
  message_count: 2
recent_message_limit: 64
recent_message_hashes: []
'''

def capture():
    payload = b'### USER\n\nhello\n\n### ASSISTANT\n\nworld\n'
    return (b'# Pathweave Live Transcript Capture\n\n'
            b'schema: pathweave-live-capture/v1\ncanon: ASCENDANT\n'
            b'capture_id: CAP-ASC-20261019-000001\nsequence: 1\n'
            b'captured_at: 2026-10-19T12:00:00Z\nsource: exact-visible-chat-tail\n'
            b'previous_capture_id: none\noverlap_messages_dropped: 0\nmessage_count: 2\n'
            + f'message_payload_sha256: {hashlib.sha256(payload).hexdigest()}\n\n'.encode()
            + b'## Exact visible messages\n\n' + payload)

class ImportLiveCaptureTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        canon = self.root / 'canons/ASCENDANT'
        (self.root / 'control').mkdir(parents=True)
        (self.root / 'control/branch_registry.yaml').write_text(REGISTRY)
        (canon / 'transcripts/live/captures').mkdir(parents=True)
        (canon / 'transcripts/live/manifest.yaml').write_text(MANIFEST)
        (canon / 'transcripts/sessions').mkdir(parents=True)
        (canon / 'transcripts/packages.yaml').write_text(PACKAGES)
        (canon / '12_TRANSCRIPT_INDEX.md').write_text(INDEX)
        (canon / 'transcripts/live/captures/CAP-ASC-20261019-000001.md').write_bytes(capture())
        self.canon = canon
    def tearDown(self): self.tmp.cleanup()
    def test_packages_capture_without_rewriting_it(self):
        path = self.canon / 'transcripts/live/captures/CAP-ASC-20261019-000001.md'
        before = path.read_bytes()
        report = mod.run(self.root, apply=True)
        self.assertEqual(path.read_bytes(), before)
        self.assertEqual(len(report), 1)
        self.assertIn('semantic_index: pending', (self.canon / 'transcripts/packages.yaml').read_text())
        manifests = list((self.canon / 'transcripts/sessions').glob('*/*/manifest.yaml'))
        self.assertEqual(len(manifests), 1)
        self.assertIn('classification: live_capture_chunk', manifests[0].read_text())
    def test_rerun_is_noop(self):
        mod.run(self.root, apply=True)
        self.assertEqual(mod.run(self.root, apply=True), [])

if __name__ == '__main__': unittest.main()
