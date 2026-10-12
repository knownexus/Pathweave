from pathlib import Path

source = Path('.github/scripts/ascendant_sync_cp013.py').read_text(encoding='utf-8')

old_heading = "replace_once(p, '## ASCENDANT Current Living-State Update — ALT-SYNC-20261011-010', '## ASCENDANT Current Living-State Update — ALT-SYNC-20261011-011')"
new_heading = "replace_once(p, '\\\\#\\\\# ASCENDANT Current Living-State Update — ALT-SYNC-20261011-010', '\\\\#\\\\# ASCENDANT Current Living-State Update — ALT-SYNC-20261011-011')"
if old_heading not in source:
    raise RuntimeError('Could not locate Character Bible heading anchor in source helper')
source = source.replace(old_heading, new_heading, 1)

old_miranda = "    '- **Miranda:** at the current Haven endpoint she still understands Vex as Jake’s fox companion, not Phill. Preserve that knowledge boundary until Phill reveals otherwise in-story.',\n    '- **Miranda:** she has now spent substantial time with Vex and regards him as a fully intelligent **friend**, not merely an animal/pet, while still believing Vex and Phill are separate. Phill reinforced the hidden identity with a convincing human-Phill departure presentation while Vex remained present. Miranda believes the presented `Vex — Fox — Level 119` line and has observed Vex use acrobatics, shadow movement and precise knife work; treat those as her knowledge of Vex, not knowledge of Phill’s hidden mechanics. She knows Vex identifies Jake as family, has other close family and a chosen home, and fears losing people he loves; she attributes those disclosures to Vex. Miranda and Vex have also begun a bounded prank war. Preserve the identity boundary until Phill reveals otherwise in-story.'"
new_miranda = "    '\\\\- \\\\*\\\\*Miranda:\\\\*\\\\* at the current Haven endpoint she still understands Vex as Jake’s fox companion, not Phill. Preserve that knowledge boundary until Phill reveals otherwise in-story.',\n    '\\\\- \\\\*\\\\*Miranda:\\\\*\\\\* she has now spent substantial time with Vex and regards him as a fully intelligent \\\\*\\\\*friend\\\\*\\\\*, not merely an animal/pet, while still believing Vex and Phill are separate. Phill reinforced the hidden identity with a convincing human-Phill departure presentation while Vex remained present. Miranda believes the presented `Vex — Fox — Level 119` line and has observed Vex use acrobatics, shadow movement and precise knife work; treat those as her knowledge of Vex, not knowledge of Phill’s hidden mechanics. She knows Vex identifies Jake as family, has other close family and a chosen home, and fears losing people he loves; she attributes those disclosures to Vex. Miranda and Vex have also begun a bounded prank war. Preserve the identity boundary until Phill reveals otherwise in-story.'"
if old_miranda not in source:
    raise RuntimeError('Could not locate Miranda Character Bible anchor in source helper')
source = source.replace(old_miranda, new_miranda, 1)

exec(compile(source, '<ascendant-sync-cp013-v2>', 'exec'), {'__name__': '__main__'})
