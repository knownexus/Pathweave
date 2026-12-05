import importlib.util
import sys
from pathlib import Path
import tempfile
import unittest

MODULE = Path(__file__).with_name('transcript_voice_lint.py')
spec = importlib.util.spec_from_file_location('transcript_voice_lint', MODULE)
lint = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = lint  # dataclasses look the module up by name
spec.loader.exec_module(lint)

VOICES = '''# Voice blocks

## VOICE: Jake
- **identity:** he/him | Vex **🦋** (never 🏹)
- **lexicon-:** "Umby" | a running gag

---

## VOICE: Villy
- **identity:** he/him | Vex 🐍.
- **lexicon-:** "brat" for Phill

## VOICE: Clara
- **identity:** she/her | **no Vex icon established** (never invent one)
- **lexicon-:** servility | profanity (she does not swear)
'''


def export(*messages, start=1):
    parts = [f'# Chat\n\nMessages in this chunk: {len(messages)} (#{start}–#{start + len(messages) - 1} of 99)\n\n---\n']
    for role, text in messages:
        parts.append(f'\n**{"You" if role == "u" else "ChatGPT"}**:\n\n{text}\n\n---\n')
    return ''.join(parts)


class VoiceLintTests(unittest.TestCase):
    def setUp(self):
        self.voices = lint.parse_voices(VOICES)

    def run_lint(self, text, **kw):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'chat.md'
            p.write_text(text, encoding='utf-8')
            findings, _ = lint.lint(lint.read_messages([p]), self.voices, **kw)
        return findings

    def checks(self, findings, kind):
        return [f for f in findings if f['check'] == kind]

    def test_parses_voice_blocks(self):
        self.assertEqual(self.voices['Jake'].emoji, '🦋')
        self.assertEqual(self.voices['Villy'].emoji, '🐍')
        self.assertTrue(self.voices['Clara'].no_emoji)
        self.assertFalse(self.voices['Clara'].swears)
        self.assertIn('Umby', self.voices['Jake'].banned)

    def test_vex_emoji_checked_through_personas(self):
        f = self.run_lint(export(('a', '> 🦊 **Jake:** hi\n> 🦋 **Pew Pew:** fine\n> 🦊 **Mix Mix:** no\n> 🌙 **Sis Sis:** hello')))
        vex = self.checks(f, 'vex')
        self.assertEqual([(x['speaker'], x['detail'].split()[0]) for x in vex], [('Jake', '🦊'), ('Villy', '🦊'), ('Clara', '🌙')])

    def test_cover_leak_only_in_order_scenes_and_only_aloud(self):
        text = export(('a', '> 🦋 **Pew Pew:** Lunch?'),
                      ('a', 'Umbra: Oh, Villy!\n\n> 🦋 **Pew Pew:** the System is weird'),
                      ('u', 'next'),
                      start=1)
        cover = self.checks(self.run_lint(text), 'cover')
        self.assertEqual([(x['msg'], x['speaker']) for x in cover], [(2, 'Umbra')])
        far = export(('a', '> 🦋 **Pew Pew:** Lunch?'), *[('u', 'x')] * 20, ('a', 'Umbra: Oh, Villy!'))
        self.assertEqual(self.checks(self.run_lint(far), 'cover'), [])

    def test_lexicon_and_no_swear_voice(self):
        f = self.run_lint(export(('a', 'Jake: Morning, Umby.\nClara: Well, shit.\nVilly: Morning, brat.')))
        self.assertEqual([x['speaker'] for x in self.checks(f, 'lexicon')], ['Jake', 'Villy'])
        self.assertEqual([x['speaker'] for x in self.checks(f, 'profanity')], ['Clara'])

    def test_profanity_ratio(self):
        lines = '\n'.join(['Jake: fucking great idea there'] * 5 + ['Jake: a perfectly clean line number %d' % i for i in range(7)])
        f = self.checks(self.run_lint(export(('a', lines)), swear_ratio=0.25), 'profanity')
        self.assertEqual(len(f), 1)
        self.assertIn('5 of 12', f[0]['detail'])

    def test_repeat_and_ooc(self):
        text = export(('a', 'Jake: Imagine having the System as your little sister.'),
                      ('u', 'ok ((why would he say that?))'),
                      ('a', 'Jake: Imagine having the System as your little sister!'))
        f = self.run_lint(text)
        self.assertEqual([x['msg'] for x in self.checks(f, 'repeat')], [3])
        self.assertEqual([x['detail'] for x in self.checks(f, 'ooc')], ['why would he say that?'])

    def test_numbering_follows_export_header_and_groups_parts(self):
        msgs = lint.read_messages([])
        self.assertEqual(msgs, [])
        with tempfile.TemporaryDirectory() as d:
            a = Path(d) / 'Chat_part-001-of-002.md'
            b = Path(d) / 'Chat_part-002-of-002.md'
            a.write_text(export(('u', 'hi'), ('a', 'Jake: hello'), start=1), encoding='utf-8')
            b.write_text(export(('u', 'again'), ('a', 'Jake: hi'), start=3), encoding='utf-8')
            (Path(d) / 'README.md').write_text('# inbox', encoding='utf-8')
            files = lint.collect([d])
            self.assertEqual(list(lint.groups(files)), ['Chat'])
            self.assertEqual([m[0] for m in lint.read_messages(files)], [1, 2, 3, 4])
            pkg = Path(d) / 'TX-ASC-20261205-001'
            pkg.mkdir()
            for name in ('shard-001_messages-0001-0002.md', 'shard-002_messages-0003-0004.md'):
                (pkg / name).write_text(export(('u', 'hi')), encoding='utf-8')
            self.assertEqual(list(lint.groups(lint.collect([str(pkg)]))), ['TX-ASC-20261205-001'])

    def test_live_voice_blocks_parse(self):
        root = Path(__file__).resolve().parents[2]
        voices = lint.parse_voices((root / 'canons/ASCENDANT' / lint.VOICE_BLOCKS).read_text(encoding='utf-8'))
        self.assertEqual(voices['Jake'].emoji, '🦋')
        self.assertEqual(voices['Villy'].emoji, '🐍')
        self.assertTrue(voices['Clara'].no_emoji)
        self.assertFalse(voices['Clara'].swears)


if __name__ == '__main__':
    unittest.main()
