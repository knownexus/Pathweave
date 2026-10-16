from pathlib import Path
import hashlib,math,re,subprocess
p7=Path('canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001'); legacy=p7/'legacy_source'
old=subprocess.check_output(['git','show','origin/main:canons/ASCENDANT/transcripts/sessions/2026-10-15/TX-ASC-20261015-001/manifest.yaml'],text=True)
blocks=re.split(r'\n  - sequence:\s*\d{3}\s*\n','\n'+old.split('\nparts:\n',1)[1])[1:]
sources=[]
for b in blocks:
    f=re.search(r'^    file:\s*(\S+)',b,re.M).group(1); name=re.search(r'^    source_original_name:\s*(\S+)',b,re.M).group(1); count=int(re.search(r'^    message_count:\s*(\d+)',b,re.M).group(1)); src=legacy/name
    if not src.exists(): raise SystemExit(f'missing legacy source {src}')
    sources.append((src,name,count))
if sum(x[2] for x in sources)!=1850: raise SystemExit('source count mismatch')

def slices(data,declared):
    if declared<=130:return [(0,len(data),declared)]
    markers=list(re.finditer(br'(?m)^\*\*(You|ChatGPT)\*\*:',data)); k=math.ceil(declared/100); base,rem=divmod(declared,k); counts=[base+(i<rem) for i in range(k)]; cuts=[]; cum=0
    for c in counts[:-1]:
        cum+=c; want=round(len(markers)*cum/declared); cand=[i for i in range(max(1,want-8),min(len(markers),want+9)) if markers[i].group(1)==b'You']; idx=min(cand,key=lambda i:abs(i-want)); sep=data.rfind(b'------------------------------------------------------------------------',0,markers[idx].start()); cuts.append(sep)
    bounds=[0]+cuts+[len(data)]; return [(bounds[i],bounds[i+1],int(counts[i])) for i in range(k)]
for f in p7.glob('shard-*.md'):f.unlink()
parts=[]; seq=1; ordinal=1; combined=hashlib.sha256()
for si,(src,name,declared) in enumerate(sources):
    data=src.read_bytes();combined.update(data);ss=slices(data,declared)
    for j,(a,b,count) in enumerate(ss):
        out=f'shard-{seq:03d}_messages-{ordinal:04d}-{ordinal+count-1:04d}.md';payload=data[a:b];(p7/out).write_bytes(payload);blob=subprocess.check_output(['git','hash-object',str(p7/out)],text=True).strip();reason='source-end' if si==len(sources)-1 and j==len(ss)-1 else ('source-context-split' if len(ss)>1 and j<len(ss)-1 else 'source-editorial-chapter');parts.append((seq,out,src,name,a,b,blob,len(payload),hashlib.sha256(payload).hexdigest(),count,ordinal,ordinal+count-1,reason));seq+=1;ordinal+=count
lines=['schema: pathweave-transcript-package/v1','transcript_id: TX-ASC-20261015-001','canon: ASCENDANT','date: 2026-10-15','title: Nevermore Floors 27–32 / Scout continuity session','classification: exact_normalized','status: immutable','canon_effect: evidence_only','legacy_compatibility: true',f'combined_sha256: {combined.hexdigest()}','notes: |','  User-supplied cleaned transcript set covering 1,850 retained-message ordinals.','  Original 13 editorial chapter sources are preserved under legacy_source; oversized chapters are split near 100 declared message ordinals at user-message boundaries.','  Repairs the former Floor 27–31 source gap and continues through the Floor-32 frictionless-spar / elf-ball endpoint.','sharding:','  target_messages: 100','  hard_max_messages: 130','  preserve_user_assistant_exchange: true','  range_basis: retained-visible-message-ordinal','parts:']
for q in parts:
    seq,out,src,name,a,b,blob,nbytes,sha,count,ms,me,reason=q;lines += [f'  - sequence: {seq:03d}',f'    file: {out}',f'    legacy_path: {src.as_posix()}',f'    source_original_name: {name}',f'    legacy_byte_start: {a}',f'    legacy_byte_end: {b}',f'    git_blob: {blob}',f'    bytes: {nbytes}',f'    sha256: {sha}',f'    message_count: {count}',f'    messages_start: {ms:04d}',f'    messages_end: {me:04d}',f'    boundary_reason: {reason}']
(p7/'manifest.yaml').write_text('\n'.join(lines)+'\n');print('sources',len(sources),'parts',len(parts),'messages',ordinal-1)
