import importlib.util
from pathlib import Path
import unittest

MODULE = Path(__file__).with_name('startup_check.py')
spec = importlib.util.spec_from_file_location('startup_check', MODULE)
startup = importlib.util.module_from_spec(spec)
spec.loader.exec_module(startup)

REGISTRY = 'primary: ASCENDANT\nbranches:\n  ROOT:\n    path: canons/ROOT\n  ASCENDANT:\n    path: canons/ASCENDANT\n'

class StartupCheckTests(unittest.TestCase):
    def setUp(self):
        self.files = {path: '# populated\n' for path in startup.required_paths('ASCENDANT', 'canons/ASCENDANT')
                      + startup.on_demand_paths('ASCENDANT', 'canons/ASCENDANT')}
        self.files['control/branch_registry.yaml'] = REGISTRY
        self.files['control/00b_Project_Instructions_and_Session_Rules.md'] = '\n'.join(f'## {i}. section' for i in range(1,17))
    def read(self, path):
        if path not in self.files: raise startup.StartupError('Missing required file: ' + path)
        return self.files[path]
    def test_resolves_primary_and_reads_mandatory_files(self):
        result = startup.inspect_snapshot(self.read, None)
        self.assertEqual(result['canon'], 'ASCENDANT')
        self.assertIn('canons/ASCENDANT/07a_Communication_and_Knowledge_Invariants.md', result['files'])
    def test_on_demand_files_are_verified_but_not_loaded(self):
        result = startup.inspect_snapshot(self.read, None)
        self.assertNotIn('canons/ASCENDANT/01_Character_Bible.md', result['files'])
        self.assertIn('canons/ASCENDANT/01_Character_Bible.md', result['on_demand'])
        self.assertIn('canons/ASCENDANT/07b_Mechanics_Reference.md', result['on_demand'])
        del self.files['canons/ASCENDANT/03_Relationship_Map.md']
        with self.assertRaisesRegex(startup.StartupError, '03_Relationship_Map'):
            startup.inspect_snapshot(self.read, None)
    def test_missing_file_fails_closed(self):
        del self.files['canons/ASCENDANT/11_LIVE_SESSION_LEDGER.md']
        with self.assertRaisesRegex(startup.StartupError, '11_LIVE_SESSION_LEDGER'):
            startup.inspect_snapshot(self.read, None)
    def test_truncated_manual_fails_closed(self):
        self.files['control/00b_Project_Instructions_and_Session_Rules.md'] = '## 1. section\n## 10. section'
        with self.assertRaisesRegex(startup.StartupError, 'manual'):
            startup.inspect_snapshot(self.read, None)
    def test_explicit_branch_is_case_insensitive(self):
        for path in startup.required_paths('ROOT', 'canons/ROOT') + startup.on_demand_paths('ROOT', 'canons/ROOT'):
            self.files.setdefault(path, '# populated\n')
        self.assertEqual(startup.inspect_snapshot(self.read, 'root')['canon'], 'ROOT')
    def test_frozen_canon_is_explicit_only(self):
        frozen = 'primary: ROOT\nbranches:\n  ROOT:\n    path: canons/ROOT\n    status: legacy_frozen\n  ASCENDANT:\n    path: canons/ASCENDANT\n    status: active\n'
        for path in startup.required_paths('ROOT', 'canons/ROOT') + startup.on_demand_paths('ROOT', 'canons/ROOT'):
            self.files.setdefault(path, '# populated\n')
        self.files['control/branch_registry.yaml'] = frozen
        with self.assertRaises(startup.StartupError): startup.inspect_snapshot(self.read, None)
        self.assertEqual(startup.inspect_snapshot(self.read, 'ROOT')['status'], 'legacy_frozen')
        self.files['control/branch_registry.yaml'] = frozen.replace('primary: ROOT', 'primary: ASCENDANT')
        self.assertEqual(startup.inspect_snapshot(self.read, None)['status'], 'active')
    def test_bad_registry_or_unknown_branch_fails_closed(self):
        with self.assertRaises(startup.StartupError): startup.inspect_snapshot(self.read, 'UNKNOWN')
        self.files['control/branch_registry.yaml'] = 'primary: ASCENDANT\nbranches:\n  ASCENDANT:\n    path: ../escape\n'
        with self.assertRaises(startup.StartupError): startup.inspect_snapshot(self.read, None)

    def test_voice_blocks_for_present_cast(self):
        self.files['canons/ASCENDANT/00_CURRENT_STATE.md'] = '# State\n**Present:** Phill, Jake, Gudrun and Clara.\n'
        self.files['canons/ASCENDANT/character_sheets/00_VOICE_BLOCKS.md'] = (
            '# Voice blocks\n\n## VOICE: Jake\n- **identity:** Vex 🦋\n\n---\n\n## VOICE: Villy\n- x\n\n'
            '# Added later\n\n## VOICE: Clara\n- **identity:** she/her\n')
        voices = startup.inspect_snapshot(self.read, None)['voices']
        self.assertEqual(voices['present'], ['Phill', 'Jake', 'Gudrun', 'Clara'])
        self.assertEqual(voices['loaded'], ['Jake', 'Clara'])
        self.assertEqual(voices['missing'], ['Phill', 'Gudrun'])
        self.assertIn('🦋', voices['blocks']['Jake'])
        self.assertNotIn('Villy', voices['blocks']['Jake'])
        self.assertTrue(voices['blocks']['Clara'].startswith('## VOICE: Clara'))
    def test_present_cast_uses_active_resume_section(self):
        state = ('# State\n**Current checkpoint:** `CP-2`\n\n## Resume instruction — CP-2\n\n'
                 '**Present in the immediate lunch exchange:** Phill (Make Make avatar), Clara Thayne, Jake and Umbra. Others are not assumed present.\n\n'
                 '## Earlier resume instruction — CP-1 (historical)\n\n**Present:** Phill, Novi, Gudrun.\n')
        self.assertEqual(startup.present_cast(state), ['Phill', 'Clara Thayne', 'Jake', 'Umbra'])
        self.files['canons/ASCENDANT/00_CURRENT_STATE.md'] = state
        self.files['canons/ASCENDANT/character_sheets/00_VOICE_BLOCKS.md'] = '## VOICE: Clara\n- x\n\n## VOICE: Jake\n- y\n'
        voices = startup.inspect_snapshot(self.read, None)['voices']
        self.assertEqual(voices['loaded'], ['Clara Thayne', 'Jake'])
        self.assertTrue(voices['blocks']['Clara Thayne'].startswith('## VOICE: Clara'))
    def test_live_voice_blocks_cover_the_main_cast(self):
        root = Path(__file__).resolve().parents[2] / 'canons/ASCENDANT/character_sheets/00_VOICE_BLOCKS.md'
        blocks = startup.voice_blocks(root.read_text(encoding='utf-8'))
        for name in ('Villy', 'Jake', 'Caleb', 'Clara', 'Novi', 'Umbra'):
            self.assertIn(name, blocks)
            self.assertIn('**identity:**', blocks[name])

if __name__ == '__main__': unittest.main()
