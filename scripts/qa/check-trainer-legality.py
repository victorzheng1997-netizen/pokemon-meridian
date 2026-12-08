#!/usr/bin/env python3
"""Check every Meridian trainer Pokémon against the pinned engine's Gen 9 data.

A move is legal if the species or a pre-evolution learns it by level-up at or below
the trainer's level, by TM or tutor, or as an egg move. Species must be at or above
their evolution level, and abilities must belong to the species.
Usage: scripts/qa/check-trainer-legality.py [TRAINER_ID ...]   (default: all Meridian trainers)
"""
import re, glob, sys
from pathlib import Path
E=Path(__file__).resolve().parents[2]/'.local/engine'

info=''.join(open(f).read() for f in sorted(glob.glob(str(E/'src/data/pokemon/species_info/*.h'))))
# species blocks
blocks={}
for m in re.finditer(r'\[(SPECIES_[A-Z0-9_]+)\]\s*=\s*\{(.*?)\n    \},', info, re.S):
    blocks[m.group(1)]=m.group(2)
def field(sp,name):
    b=blocks.get(sp,''); m=re.search(r'\.'+name+r'\s*=\s*([^\n]+)',b); return m.group(1).strip().rstrip(',') if m else None
lvl={}; 
for m in re.finditer(r'static const struct LevelUpMove (s\w+LevelUpLearnset)\[\] = \{(.*?)\};', open(E/'src/data/pokemon/level_up_learnsets/gen_9.h').read(), re.S):
    lvl[m.group(1)]=[(int(a),b) for a,b in re.findall(r'LEVEL_UP_MOVE\(\s*(\d+),\s*(MOVE_\w+)\)',m.group(2))]
teach={m.group(1):set(re.findall(r'MOVE_\w+',m.group(2))) for m in re.finditer(r'static const u16 (s\w+TeachableLearnset)\[\] = \{(.*?)\};', open(E/'src/data/pokemon/teachable_learnsets.h').read(), re.S)}
egg={m.group(1):set(re.findall(r'MOVE_\w+',m.group(2))) for m in re.finditer(r'static const u16 (s\w+EggMoveLearnset)\[\] = \{(.*?)\};', open(E/'src/data/pokemon/egg_moves.h').read(), re.S)}
# evolutions: parent -> (child, method, param), and direct unconditional level-up evos: sp -> [(req_lv, child)]
parent={}
level_evos={}
for sp,b in blocks.items():
    m=re.search(r'\.evolutions\s*=\s*EVOLUTION\(',b)
    if not m: continue
    start=m.end(); d=1; i=start
    while i<len(b) and d>0:
        if b[i]=='(': d+=1
        elif b[i]==')': d-=1
        i+=1
    body=b[start:i-1]
    j=0
    while j<len(body):
        if body[j]=='{':
            dd=1; k=j+1
            while k<len(body) and dd>0:
                if body[k]=='{': dd+=1
                elif body[k]=='}': dd-=1
                k+=1
            m2=re.match(r'(EVO_\w+)\s*,\s*([^,]+)\s*,\s*(SPECIES_\w+)(.*)',body[j+1:k-1].strip(),re.S)
            if m2:
                meth,param,target,rest=m2.group(1).strip(),m2.group(2).strip(),m2.group(3).strip(),m2.group(4).strip().lstrip(',').strip()
                parent.setdefault(target,[]).append((sp,meth,param))
                if meth=='EVO_LEVEL' and param.isdigit() and int(param)>0 and not rest:
                    level_evos.setdefault(sp,[]).append((int(param),target))
            j=k
        else:
            j+=1
def chain(sp):
    out=[sp]; cur=sp
    while cur in parent:
        cur=parent[cur][0][0]; out.append(cur)
    return out
def minlevel(sp):
    m=0
    cur=sp
    while cur in parent:
        p,meth,param=parent[cur][0]
        if meth=='EVO_LEVEL' and param.isdigit(): m=max(m,int(param))
        cur=p
    return m
def legal(sp,move,level):
    for s in chain(sp):
        if any(l<=level and mv==move for l,mv in lvl.get(field(s,'levelUpLearnset') or '',[])): return 'level'
    for s in chain(sp):
        if move in teach.get(field(s,'teachableLearnset') or '',set()): return 'tm/tutor'
    for s in chain(sp):
        if move in egg.get(field(s,'eggMoveLearnset') or '',set()): return 'egg'
    return None
party=open(E/'src/data/trainers.party').read()
ALIAS=dict(re.findall(r'(SPECIES_\w+) = (SPECIES_\w+),', open(E/'include/constants/species.h').read()))
trainers=set(sys.argv[1:] or re.findall(r'=== (TRAINER_MERIDIAN_\w+) ===',party))
checked=set()
failed=0
# Check the approved hidden slots even when no trainer uses them.
for species in ('SPECIES_MUDKIP', 'SPECIES_MARSHTOMP', 'SPECIES_SWAMPERT'):
    abilities=re.findall(r'ABILITY_\w+',field(species,'abilities') or '')
    if abilities != ['ABILITY_TORRENT', 'ABILITY_NONE', 'ABILITY_SWIFT_SWIM']:
        print(f'{species}: expected Torrent in slot 0 and Meridian Swift Swim in slot 2', file=sys.stderr)
        failed+=1
for t in re.split(r'\n(?====)',party):
    h=re.match(r'=== (TRAINER_\w+) ===',t)
    if not h or h.group(1) not in trainers: continue
    checked.add(h.group(1))
    name=re.search(r'Name: (.*)',t).group(1)
    for mon in re.split(r'\n\n+',t)[1:]:
        lines=[l for l in mon.strip().split('\n') if l]
        if not lines: continue
        head=lines[0]
        spn=head.partition(' @ ')[0].strip()
        nickname=re.fullmatch(r'.+ \(([^()]+)\)',spn)
        if nickname:
            spn=nickname[1]
        sp='SPECIES_'+re.sub(r'[^A-Z0-9]+','_',spn.upper()).strip('_')
        sp=ALIAS.get(sp,sp)
        lv=next((int(l.split(':')[1]) for l in lines if l.startswith('Level:')),None)
        ab=next((l.split(':',1)[1].strip() for l in lines if l.startswith('Ability:')),None)
        moves=['MOVE_'+re.sub(r'[^A-Z0-9]+','_',l[2:].strip().upper()).strip('_') for l in lines if l.startswith('- ')]
        probs=[]
        if sp not in blocks: probs.append('unknown species')
        if lv is not None and lv<minlevel(sp): probs.append(f'below evolution level {minlevel(sp)}')
        if lv is not None and ' @ Eviolite' not in head and ' @ Everstone' not in head:
            for req,tgt in level_evos.get(sp,[]):
                if lv>=req:
                    probs.append(f'unevolved at/above level {req} ({tgt})')
                    break
        if ab:
            abilities=re.findall(r'ABILITY_\w+',field(sp,'abilities') or '')
            if 'ABILITY_'+re.sub(r'[^A-Z0-9]','_',ab.upper()).strip('_') not in abilities: probs.append(f'ability {ab} not in {abilities}')
        how={mv:legal(sp,mv,lv or 100) for mv in moves}
        bad=[mv for mv,h2 in how.items() if not h2]
        if bad: probs.append(f'illegal moves {bad}')
        if probs: failed+=1
        print(f'{h.group(1)} {name}: {head} Lv{lv} ab={ab} moves={[(m[5:],how[m]) for m in moves]} {"OK" if not probs else "PROBLEM "+str(probs)}')

missing=trainers-checked
if missing:
    print(f'Trainer parties not found: {", ".join(sorted(missing))}', file=sys.stderr)
    failed+=len(missing)
print(f'{failed} problem(s)')
sys.exit(1 if failed else 0)
