from pathlib import Path
import hashlib,re,shutil,subprocess
R=Path('.')

def split_source(data,target=100,hard=130):
    markers=list(re.finditer(br'(?m)^\*\*(You|ChatGPT)\*\*:',data))
    n=len(markers)
    if n<=hard: return [(0,len(data),n)]
    cuts=[]; start_idx=0
    while n-start_idx>hard:
        desired=start_idx+target
        candidates=[i for i in range(max(start_idx+2,desired-12),min(n, start_idx+hard)+1) if i<n and markers[i].group(1)==b'You']
        if not candidates:
            candidates=[i for i in range(start_idx+2,min(n,start_idx+hard)+1) if i<n and markers[i].group(1)==b'You']
        cut_idx=min(candidates,key=lambda i:abs(i-desired))
        marker_pos=markers[cut_idx].start()
        sep=data.rfind(b'------------------------------------------------------------------------',0,marker_pos)
        if sep<0: raise RuntimeError('no separator before cut')
        cuts.append((cut_idx,sep)); start_idx=cut_idx
    out=[]; prev_byte=0; prev_idx=0
    for idx,bpos in cuts:
        out.append((prev_byte,bpos,idx-prev_idx)); prev_byte=bpos; prev_idx=idx
    out.append((prev_byte,len(data),n-prev_idx))
    return out

def build_package(tid,title,sources,notes):
    pkg=Path('canons/ASCENDANT/transcripts/sessions')/tid[7:15]/tid
    for f in pkg.glob('shard-*.md'): f.unlink()
    parts=[]; global_msg=1; combined=hashlib.sha256(); seq=1
    for legacy_path,source_name in sources:
        data=legacy_path.read_bytes(); combined.update(data)
        slices=split_source(data)
        for j,(a,b,count) in enumerate(slices):
            out=f'shard-{seq:03d}_messages-{global_msg:04d}-{global_msg+count-1:04d}.md'
            payload=data[a:b]; (pkg/out).write_bytes(payload)
            blob=subprocess.check_output(['git','hash-object',str(pkg/out)],text=True).strip()
            parts.append((seq,out,legacy_path.as_posix(),source_name,a,b,blob,len(payload),hashlib.sha256(payload).hexdigest(),count,global_msg,global_msg+count-1,'source-end' if (legacy_path,source_name)==sources[-1] and j==len(slices)-1 else ('source-context-split' if len(slices)>1 and j<len(slices)-1 else 'source-editorial-chapter')))
            global_msg+=count; seq+=1
    lines=['schema: pathweave-transcript-package/v1',f'transcript_id: {tid}','canon: ASCENDANT',f'date: {tid[7:15][:4]}-{tid[7:15][4:6]}-{tid[7:15][6:8]}',f'title: {title}','classification: exact_normalized','status: immutable','canon_effect: evidence_only','legacy_compatibility: true',f'combined_sha256: {combined.hexdigest()}','notes: |']
    lines += ['  '+x for x in notes]
    lines += ['sharding:','  target_messages: 100','  hard_max_messages: 130','  preserve_user_assistant_exchange: true','  range_basis: retained-visible-message-ordinal','parts:']
    for q in parts:
        seq,out,legacy,source,a,b,blob,nbytes,sha,count,ms,me,reason=q
        lines += [f'  - sequence: {seq:03d}',f'    file: {out}',f'    legacy_path: {legacy}',f'    source_original_name: {source}',f'    legacy_byte_start: {a}',f'    legacy_byte_end: {b}',f'    git_blob: {blob}',f'    bytes: {nbytes}',f'    sha256: {sha}',f'    message_count: {count}',f'    messages_start: {ms:04d}',f'    messages_end: {me:04d}',f'    boundary_reason: {reason}']
    (pkg/'manifest.yaml').write_text('\n'.join(lines)+'\n')
    return global_msg-1,len(parts)

# Package 007: preserve its 13 original source shards under a legacy-source subdirectory before re-sharding.
p7=Path('canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001')
m7=(p7/'manifest.yaml').read_text()
blocks=re.split(r'\n  - sequence:\s*\d{3}\s*\n',m7.split('\nparts:\n',1)[1])[1:]
s7=[]
legacy7=p7/'legacy_source'; legacy7.mkdir(exist_ok=True)
for block in blocks:
    f=re.search(r'^    file:\s*(\S+)',block,re.M).group(1)
    name=re.search(r'^    source_original_name:\s*(\S+)',block,re.M).group(1)
    dest=legacy7/name
    if not dest.exists(): shutil.copyfile(p7/f,dest)
    s7.append((dest,name))
count7,parts7=build_package('TX-ASC-20261015-001','Nevermore Floors 27–32 / Scout continuity session',s7,[
'User-supplied cleaned transcript set covering 1,850 retained visible messages.','Original 13 editorial chapter boundaries remain preserved as legacy sources; oversized chapters are now split near 100 messages without splitting user/assistant exchanges.','This package repairs the former Floor 27–31 source gap and continues through the Floor-32 frictionless-spar / elf-ball endpoint.'
])

base8=Path('canons/ASCENDANT/transcripts/sessions/2026-10-16')
names8=['Chapter_86_Cuddles_Archery_and_Prey.md','Chapter_87_Cheese_for_Primordials.md','Chapter_88_Wyrmgod_and_the_Shape_of_Authority.md','Chapter_89_Eggbert_Breakfast_and_Superior_Bows.md','Chapter_90_The_Authority_Tasting_Club.md','Chapter_91_A_Suit_for_Umbra.md','Chapter_92_Dinner_with_the_Mistress_of_Shadows.md','Chapter_93_Gardens_Memo_Snakes_and_Umby.md','Chapter_94_The_Reading_Nook.md','Chapter_95_Umbra_in_a_Box.md','Chapter_96_Romance_Without_Riddles.md','Chapter_97_Primordial_Proof_Chairs_and_Assassin_Training.md','Chapter_98_Girlfriend_Status_and_Court_Lines.md','Chapter_99_Murderability_and_Mine.md']
s8=[(base8/n,n) for n in names8]
count8,parts8=build_package('TX-ASC-20261016-001','Cuddles, Authority, and Umbra second date',s8,[
'User-supplied de-duplicated raw conversation transcript covering 935 retained visible messages.','Fourteen editorial chapter boundaries are retained as context sources; all retrieval shards remain at or below 130 messages and preserve user/assistant exchange boundaries.','This package supplies exact CP016→CP017 source and resolves ALT-COVERAGE-REPAIR-20261016-008.'
])

# Structured gap schema expected by validator.
g=Path('canons/ASCENDANT/transcripts/gaps/GAP-ASC-20261016-001.yaml'); t=g.read_text(); t=t.replace('id: GAP-ASC-20261016-001','gap_id: GAP-ASC-20261016-001'); g.write_text(t)

# Align callback locators with manifest's 1-based retained-message ordinals.
repls={'0000–0173':'0001–0174','0174–0707':'0175–0708','0708–1552':'0709–1553','1553–1849':'1554–1850','0000–0201':'0001–0202','0202–0415':'0203–0416','0416–0705':'0417–0706','0706–0934':'0707–0935'}
for p in Path('canons/ASCENDANT/reference/transcript_callback_index').glob('*.md'):
    s=p.read_text()
    for a,b in repls.items(): s=s.replace(a,b)
    p.write_text(s)
print('package7',count7,parts7,'package8',count8,parts8)
