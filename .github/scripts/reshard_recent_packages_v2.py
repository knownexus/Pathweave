from pathlib import Path
import hashlib,math,re,shutil,subprocess

def split_source(data,declared,target=100,hard=130):
    if declared<=hard: return [(0,len(data),declared)]
    markers=list(re.finditer(br'(?m)^\*\*(You|ChatGPT)\*\*:',data))
    k=math.ceil(declared/target)
    while math.ceil(declared/k)>hard: k+=1
    base,rem=divmod(declared,k); counts=[base+(1 if i<rem else 0) for i in range(k)]
    cuts=[]; cum=0
    for c in counts[:-1]:
        cum+=c; desired=round(len(markers)*cum/declared)
        candidates=[i for i in range(max(1,desired-8),min(len(markers),desired+9)) if markers[i].group(1)==b'You']
        if not candidates: candidates=[i for i in range(1,len(markers)) if markers[i].group(1)==b'You']
        idx=min(candidates,key=lambda i:abs(i-desired)); pos=markers[idx].start(); sep=data.rfind(b'------------------------------------------------------------------------',0,pos)
        if sep<0: raise RuntimeError('no separator before split')
        if cuts and sep<=cuts[-1]: raise RuntimeError('non-increasing split')
        cuts.append(sep)
    bounds=[0]+cuts+[len(data)]
    return [(bounds[i],bounds[i+1],counts[i]) for i in range(k)]

def build(tid,title,sources,notes):
    date=tid[7:15]; d=f'{date[:4]}-{date[4:6]}-{date[6:8]}'; pkg=Path('canons/ASCENDANT/transcripts/sessions')/d/tid
    for f in pkg.glob('shard-*.md'): f.unlink()
    parts=[]; ordinal=1; seq=1; combined=hashlib.sha256()
    for si,(src,name,declared) in enumerate(sources):
        data=src.read_bytes(); combined.update(data); slices=split_source(data,declared)
        for j,(a,b,count) in enumerate(slices):
            out=f'shard-{seq:03d}_messages-{ordinal:04d}-{ordinal+count-1:04d}.md'; payload=data[a:b]; (pkg/out).write_bytes(payload)
            blob=subprocess.check_output(['git','hash-object',str(pkg/out)],text=True).strip()
            reason='source-end' if si==len(sources)-1 and j==len(slices)-1 else ('source-context-split' if len(slices)>1 and j<len(slices)-1 else 'source-editorial-chapter')
            parts.append((seq,out,src.as_posix(),name,a,b,blob,len(payload),hashlib.sha256(payload).hexdigest(),count,ordinal,ordinal+count-1,reason))
            ordinal+=count; seq+=1
    lines=['schema: pathweave-transcript-package/v1',f'transcript_id: {tid}','canon: ASCENDANT',f'date: {d}',f'title: {title}','classification: exact_normalized','status: immutable','canon_effect: evidence_only','legacy_compatibility: true',f'combined_sha256: {combined.hexdigest()}','notes: |']+['  '+x for x in notes]+['sharding:','  target_messages: 100','  hard_max_messages: 130','  preserve_user_assistant_exchange: true','  range_basis: retained-visible-message-ordinal','parts:']
    for q in parts:
        seq,out,legacy,name,a,b,blob,nbytes,sha,count,ms,me,reason=q
        lines += [f'  - sequence: {seq:03d}',f'    file: {out}',f'    legacy_path: {legacy}',f'    source_original_name: {name}',f'    legacy_byte_start: {a}',f'    legacy_byte_end: {b}',f'    git_blob: {blob}',f'    bytes: {nbytes}',f'    sha256: {sha}',f'    message_count: {count}',f'    messages_start: {ms:04d}',f'    messages_end: {me:04d}',f'    boundary_reason: {reason}']
    (pkg/'manifest.yaml').write_text('\n'.join(lines)+'\n')
    return ordinal-1,len(parts)

p7=Path('canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001'); m=(p7/'manifest.yaml').read_text(); blocks=re.split(r'\n  - sequence:\s*\d{3}\s*\n',m.split('\nparts:\n',1)[1])[1:]; legacy=p7/'legacy_source'; legacy.mkdir(exist_ok=True); s7=[]
for b in blocks:
    f=re.search(r'^    file:\s*(\S+)',b,re.M).group(1); name=re.search(r'^    source_original_name:\s*(\S+)',b,re.M).group(1); count=int(re.search(r'^    message_count:\s*(\d+)',b,re.M).group(1)); dest=legacy/name
    if not dest.exists(): shutil.copyfile(p7/f,dest)
    s7.append((dest,name,count))
print('p7',build('TX-ASC-20261015-001','Nevermore Floors 27–32 / Scout continuity session',s7,['User-supplied cleaned transcript set covering 1,850 retained-message ordinals.','Original 13 editorial chapter sources are preserved under legacy_source; oversized chapters are split near 100 declared message ordinals at user-message boundaries.','Repairs the former Floor 27–31 source gap and continues through the Floor-32 frictionless-spar / elf-ball endpoint.']))

base=Path('canons/ASCENDANT/transcripts/sessions/2026-10-16'); names=['Chapter_86_Cuddles_Archery_and_Prey.md','Chapter_87_Cheese_for_Primordials.md','Chapter_88_Wyrmgod_and_the_Shape_of_Authority.md','Chapter_89_Eggbert_Breakfast_and_Superior_Bows.md','Chapter_90_The_Authority_Tasting_Club.md','Chapter_91_A_Suit_for_Umbra.md','Chapter_92_Dinner_with_the_Mistress_of_Shadows.md','Chapter_93_Gardens_Memo_Snakes_and_Umby.md','Chapter_94_The_Reading_Nook.md','Chapter_95_Umbra_in_a_Box.md','Chapter_96_Romance_Without_Riddles.md','Chapter_97_Primordial_Proof_Chairs_and_Assassin_Training.md','Chapter_98_Girlfriend_Status_and_Court_Lines.md','Chapter_99_Murderability_and_Mine.md']; s8=[]
for n in names:
    src=base/n; head=src.read_text(errors='replace')[:1200]; mm=re.search(r'Cleaned message range:\*\*\s*(\d+)--(\d+)',head); count=int(mm.group(2))-int(mm.group(1))+1; s8.append((src,n,count))
print('p8',build('TX-ASC-20261016-001','Cuddles, Authority, and Umbra second date',s8,['User-supplied de-duplicated transcript covering 935 retained-message ordinals.','Fourteen editorial chapter sources are preserved; retrieval shards stay at or below 130 declared message ordinals and split only at user-message boundaries.','Supplies exact CP016→CP017 source and resolves ALT-COVERAGE-REPAIR-20261016-008.']))

g=Path('canons/ASCENDANT/transcripts/gaps/GAP-ASC-20261016-001.yaml'); t=g.read_text(); t=t.replace('id: GAP-ASC-20261016-001','gap_id: GAP-ASC-20261016-001'); g.write_text(t)
repls={'0000–0173':'0001–0174','0174–0707':'0175–0708','0708–1552':'0709–1553','1553–1849':'1554–1850','0000–0201':'0001–0202','0202–0415':'0203–0416','0416–0705':'0417–0706','0706–0934':'0707–0935'}
for p in Path('canons/ASCENDANT/reference/transcript_callback_index').glob('*.md'):
    s=p.read_text()
    for a,b in repls.items(): s=s.replace(a,b)
    p.write_text(s)
