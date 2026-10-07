from pathlib import Path

p = Path('canons/ALT/02_Phill_Stat_Sheet.md')
text = p.read_text(encoding='utf-8')
norm = text.replace('\\', '')
needle = '**[Instincts of the Unwritten Hunt]** — TRANSCENDENT.'
if needle not in norm:
    anchor = "During the continuing consensual Eve/Nevermore shared-weave state and subsequent Valdemar training, Phill's cognitive-thread load acclimated further."
    if anchor not in text:
        raise RuntimeError('updated cognition anchor missing')
    bullet = "- **[Instincts of the Unwritten Hunt]** — TRANSCENDENT. Evolved from the Mythical skill during the post-Floor-100 Artemis support-hunt. It turns legitimately available observations, principles, causal/relational structures, models, contradictions, uncertainties and sufficiently grounded predictions into an adaptive, continuously self-revising instinctive information architecture. Information can be scheduled across cognitive processes, compressed into action, and automatically promoted back to conscious/deeper review when contradiction or context makes the compression unsafe. Local inefficiency may remain meaningful in a larger causal structure. It does not create knowledge, truth, certainty, choice-authority, mind-reading or additional raw cognitive capacity.\n"
    text = text.replace(anchor, bullet + anchor, 1)
p.write_text(text, encoding='utf-8')
