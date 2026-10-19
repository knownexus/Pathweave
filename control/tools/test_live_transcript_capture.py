import importlib.util
from pathlib import Path
import tempfile
import unittest

MODULE = Path(__file__).with_name('live_transcript_capture.py')
spec = importlib.util.spec_from_file_location('live_capture', MODULE)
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
MANIFEST = '''schema: pathweave-live-capture-manifest/v1
canon: ASCENDANT
capture_root: canons/ASCENDANT/transcripts/live/captures
next_sequence: 1
total_captures: 0
total_messages: 0
last_capture:
  id: null
  path: null
  sha256: null
  message_count: 0
recent_message_limit: 64
recent_message_hashes: []
'''

def tail(*pairs):
    out=[]
    for u,a in pairs:
        out.append(f'### USER\n\n{u}\n\n### ASSISTANT\n\n{a}\n')
    return '\n'.join(out).encode()

class CaptureTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        (self.root/'control').mkdir()
        (self.root/'control/branch_registry.yaml').write_text(REGISTRY)
        live=self.root/'canons/ASCENDANT/transcripts/live'
        (live/'captures').mkdir(parents=True)
        (live/'manifest.yaml').write_text(MANIFEST)
    def tearDown(self): self.tmp.cleanup()

    def test_first_capture(self):
        r=mod.plan(self.root,'ASCENDANT',tail(('u1','a1'),('u2','a2')),'2026-10-19T12:00:00Z')
        self.assertFalse(r['noop'])
        self.assertEqual(r['message_count'],4)
        self.assertEqual(r['capture_id'],'CAP-ASC-20261019-000001')
        self.assertIn(b'### USER\n\nu1',r['capture_bytes'])
        self.assertIn('next_sequence: 2',r['manifest_text'])

    def test_overlap_only_drops_proven_prefix(self):
        first=mod.plan(self.root,'ASCENDANT',tail(('u1','a1'),('u2','a2')),'2026-10-19T12:00:00Z')
        p=self.root/first['capture_path']; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(first['capture_bytes'])
        (self.root/first['manifest_path']).write_text(first['manifest_text'])
        second=mod.plan(self.root,'ASCENDANT',tail(('u2','a2'),('u3','a3')),'2026-10-19T12:10:00Z')
        self.assertEqual(second['overlap'],2)
        self.assertEqual(second['message_count'],2)
        self.assertNotIn(b'u2',second['capture_bytes'].split(b'## Exact visible messages\n\n',1)[1])
        self.assertIn(b'u3',second['capture_bytes'])

    def test_exact_repeat_is_noop(self):
        first=mod.plan(self.root,'ASCENDANT',tail(('u1','a1')),'2026-10-19T12:00:00Z')
        (self.root/first['capture_path']).parent.mkdir(parents=True,exist_ok=True)
        (self.root/first['capture_path']).write_bytes(first['capture_bytes'])
        (self.root/first['manifest_path']).write_text(first['manifest_text'])
        second=mod.plan(self.root,'ASCENDANT',tail(('u1','a1')),'2026-10-19T12:10:00Z')
        self.assertTrue(second['noop'])
        self.assertEqual(second['overlap'],2)

    def test_unproven_noncontiguous_repeat_is_not_dropped(self):
        first=mod.plan(self.root,'ASCENDANT',tail(('u1','a1'),('u2','a2')),'2026-10-19T12:00:00Z')
        (self.root/first['capture_path']).parent.mkdir(parents=True,exist_ok=True)
        (self.root/first['capture_path']).write_bytes(first['capture_bytes'])
        (self.root/first['manifest_path']).write_text(first['manifest_text'])
        second=mod.plan(self.root,'ASCENDANT',tail(('u1','a1'),('u3','a3')),'2026-10-19T12:10:00Z')
        self.assertEqual(second['overlap'],0)
        self.assertEqual(second['message_count'],4)

if __name__=='__main__': unittest.main()
