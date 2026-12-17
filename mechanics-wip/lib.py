import re,pathlib,sys
sys.stdout.reconfigure(encoding='utf-8')
H=pathlib.Path(__file__).parent
R=lambda n:(H/n).read_text(encoding='utf-8').splitlines()
SRC={'D':R('mechanics_detail_damage_ailments_defence.md'),'G':R('mechanics_detail_gems_passives_crafting.md'),'S':R('mechanics_detail_stance_1_0_unconfirmed.md'),'C':R('mechanics_detail_campaign_combat_items_endgame.md')}
T=re.compile(r'`?\[(?:F:|W:|S\]|D\]|G\]|RAID|EXILEDB|MOBA|WIKI|PE-|GN-|FACTS|GLOSS|SKILL|facts:|deltas:|glossary\]|2026-12-14|poe2db\.tw|Game8)[^\]]*\]?(?:の検索結果\])?`?')
def strip(l):
    if l.lstrip().startswith('```'): return l.rstrip()
    prev=None
    while prev!=l: prev=l; l=T.sub('',l)
    l=l.replace('``','').replace('（）','').replace('（、','（').replace('、）','）')
    l=re.sub(r' +([。、）|])',lambda m:(' |' if m[1]=='|' else m[1]),l); l=re.sub(r'([^\s|]) {2,}',r'\1 ',l)
    return l.replace(' （','（').rstrip()
def take(f,a,b,ed=None):
    """旧ファイルの a〜b 行を写す。ed={行:None(消す)/文字列(差し替え)/[(旧,新)](部分置換)}"""
    ed=ed or {}; out=[]
    for i in range(a,b+1):
        l=SRC[f][i-1]
        if i in ed:
            e=ed[i]
            if e is None: continue
            if isinstance(e,str): out+=e.split('\n'); continue
            l=strip(l)
            for x,y in e:
                assert x in l,(f,i,x,l); l=l.replace(x,y)
            out.append(l); continue
        out.append(strip(l))
    assert all(a<=k<=b for k in ed),(f,a,b)
    return out
OUT=pathlib.Path(sys.argv[1])/'mechanics'
def write(name,title,*parts,note=''):
    OUT.mkdir(exist_ok=True)
    L=[f'# {title}','','印の意味と確認した時点は `mechanics.md` を見る。'+note,'']
    for p in parts: L+=(p.split('\n') if isinstance(p,str) else p)+['']
    s=re.sub(r'\n{3,}','\n\n','\n'.join(L)).replace('\n---\n','\n').strip()+'\n'
    s=re.sub(r'\n{3,}','\n\n',s)
    (OUT/name).write_text(s,encoding='utf-8',newline='\n'); print(name,len(s.encode()))
