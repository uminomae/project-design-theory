#!/usr/bin/env python3
"""心の状態遷移のコアを、As-Is/To-Be 分析の図に載せる（state-loop-cases の図。広い版と狭い版）。

  python3 -I pd/scripts/build-state-core-svg.py          描き直し、READER の表も書き直す
  python3 -I pd/scripts/build-state-core-svg.py --check  食い違えば 1（英語の図も照らす）

正本は pd/knowledge/research/project-pattern-state/state-core.json。丸の名前は judge で出し、下の段と READER の表は正本の値から出す。
英語の図（-en.svg）の字と置き場所は、隣の state-core-en.json から取る。英語の無い字があれば止める。
表の行き先：「状態」は state-loop、物語の事例は state-loop-cases。
五つのプロパティ（PROPS）は増減させない。欠け・空があれば止める。広い版は 1280×720（拡大して読める）、狭い版は幅 430。
"""
import json,math,re,sys
from pathlib import Path
INK,MID,NAVY,RUST,W="#0f172a","#334155","#2e3a6e","#a04a2a","#ffffff"
FONT="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif"
ROOT=Path(__file__).resolve().parents[1]; SRC=ROOT/'knowledge/research/project-pattern-state/state-core.json'; MD_CASES=ROOT/'knowledge/research/state-loop-cases/READER-state-loop-cases.md'; MD_STATE=ROOT/'knowledge/research/state-loop/READER-state-loop.md'; OUT=ROOT/'assets/img'
PROPS=("恐れ","囚われ","耐性","圧","支え"); R=42; GX=1205; G={1:(GX,226),2:(GX,82)}; TOP=506
SRC_EN=SRC.with_name('state-core-en.json'); FONT_EN="Helvetica Neue, Helvetica, Arial, sans-serif"; EN=None  # EN は、英語の図を描くあいだだけ state-core-en.json の中身
def tr(s):
    """英語の図のときだけ、日本語の字を英語に替える"""
    if EN is None: return s
    if s in EN['字']: return EN['字'][s]
    if re.search('[\u3000-\u30ff\u4e00-\u9fff\uff00-\uffef]',s): sys.exit(f'英語の字が無い：{s}（state-core-en.json）')
    return s
def width(s,z,bold=False):
    """英語の字の幅の見積もり（Helvetica。少し広めに取る）"""
    w=sum(.25 if c in "ijl'" else .31 if c in ' .,;:!|fItr()“”-' else .88 if c in 'mwMW' else .72 if c.isupper() else .57 for c in s)
    return w*z*(1.06 if bold else 1)
def fold(s,px,z,n,bold=False):
    """英語の字を、語の切れ目で幅 px に折る。n 行を超えたら止める"""
    o=['']
    for w in s.split(' '):
        if o[-1] and width(o[-1]+' '+w,z,bold)>px: o.append(w)
        else: o[-1]=(o[-1]+' '+w).strip()
    if len(o)>n: sys.exit(f'{n} 行に入らない：{s}')
    return o
def face(rows,z,g,r):
    """丸の中の字。英語の図では、行を state-core-en.json から取り、丸に入る大きさにする"""
    if EN is None: return rows,z,g
    rows=EN['丸'][''.join(rows)]; g=min(g,18)
    while any(width(s,z,True)/2>math.sqrt((r-3)**2-min(r-4,abs(g*(i-(len(rows)-1)/2))+z*.35)**2) for i,s in enumerate(rows)): z-=1
    return rows,z,g
def english(q):
    """事例を写し、置き場所だけを英語の図のものに替える"""
    d=q['図']; e=EN['図'][d['file']]
    return {**q,'図':{**d,**e,'steps':[{**a,**b} for a,b in zip(d['steps'],e['steps'])]}}
def t(x,y,s,size=16,fill=INK,bold=False,anchor="middle",halo=True):
    s=tr(s)
    b=' font-weight="700"' if bold else ''; h=f' stroke="{W}" stroke-width="5" stroke-linejoin="round" paint-order="stroke"' if halo else ''
    return f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{b}{h}>{s}</text>'
def block(x,y,rows,col,an): return [t(x,y+21*i,s,18 if i==1 else 15,col,i==1,an) for i,s in enumerate(rows)]
def wrap(s,n):
    """読点・句点で折り、だめなら字数で折る。二行を超えたら止める"""
    if len(s)<=n: return [s]
    cut=[m.end() for m in re.finditer('[、。]',s) if m.end()<=n and len(s)-m.end()<=n]
    k=cut[-1] if cut else n
    if len(s)-k>n: sys.exit(f'二行に入らない：{s}')
    return [s[:k],s[k:]]
def judge(hold,press):
    """囚われと、圧（耐性・支えと比べた大きさ）だけから、状態の名前を出す"""
    if hold=='強い': return '守っている'
    return {'小さい':'いつも通り','迫る':'揺れている','続くが、収まる':'抱えている','超える':'持ちこたえられない（仮）'}.get(press)
def name_of(v):
    """場面の状態の名前。囚われの文が「仮」で始まるのは、守り方が見えず、圧が小さいので「中くらい」と仮に置いた場面"""
    n=judge(*v['判定']); return n+'（仮）' if n and v['囚われ'].startswith('仮') else n
def usual(n): return ['いつも','通り']+(['（仮）'] if n.endswith('（仮）') else [])
WEIGHT=('ゆるい','中くらい','強い')
def arrow_ok(q):
    """変わっている矢印は、囚われが前よりゆるみ、前後の場面の値とつながること"""
    (k,v),=q['矢印'].items(); a,b=(WEIGHT.index(x) for x in v['判定']); hold=[WEIGHT.index(s['判定'][0]) for s in q['場面'].values()]; i=q['図']['arrowcol']
    return b<a and hold[i-1]==a and (i>=len(hold) or hold[i]==b)
def shown(q): return [s for s in q['場面'] if s not in q['図'].get('省く',[])]
def cases():
    D=json.loads(SRC.read_text(encoding='utf-8'))
    for n,q in D['事例'].items():
        for k,v in list(q['場面'].items())+list(q['矢印'].items()):
            if [p for p in v if p!='判定']!=list(PROPS) or not all(v[p] for p in PROPS): sys.exit(f'{n}・{k}：五つのプロパティがそろっていない')
        for k,v in q['場面'].items():
            if judge(*v['判定']) is None: sys.exit(f'{n}・{k}：名前の付かない組')
        if not arrow_ok(q): sys.exit(f'{n}：矢印の囚われが、ゆるむ向きでないか、前後の場面とつながらない')
        if set(q['図'].get('省く',[]))-set(q['場面']): sys.exit(f'{n}：省く場面の名が、正本に無い')
    return D
def draw(q):
    d=q['図']; P=d['id']; tab,arr=q['場面'],q['矢印']; scenes=shown(q); A=list(arr)[0]
    name=[name_of(tab[s]) for s in scenes]
    if len(scenes)+(1 if d.get('open') else 0)!=len(d['steps']): sys.exit('丸の数が、正本の場面の数と合わない')
    pa=lambda q,c,w,dash='':f'<path d="{q}" fill="none" stroke="{c}" stroke-width="{w}"'+(f' stroke-dasharray="{dash}"' if dash else '')+f' marker-end="url(#{P}{c[1:]})"/>'
    def ball(x,y,rows,c=INK,dash='',r=R,f="#eef2f7"):
        rows,z,g=face(rows,17,21,r)
        return [f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{c}" stroke-width="3.5"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>']+[t(x,y+6-g/2*(len(rows)-1)+g*i,s,z,c,True,halo=False) for i,s in enumerate(rows)]
    L,B,T=[],[],[]; st=d['steps']
    for k,s in enumerate(st):
        x,y=s['at']
        if k<len(scenes): n=name[k]; B+=ball(x,y,usual(n) if n.startswith('いつも通り') else [n[:-2],n[-2:]])
        else: B+=ball(x,y,['？'],MID,'6 5',R,W)
        rows=([('現状（As-Is）',INK,16)] if k==0 else [])+[(s['scene'],INK,16)]+[(q,MID,15) for q in s['note']]
        T+=[t(x+s.get('ndx',0),y+R+21+19*i,q,z,c,z>15) for i,(q,c,z) in enumerate(rows)]
        if 'do' not in s: continue
        g=G[s['goal']]; n=math.dist((x,y),g); ux,uy=(g[0]-x)/n,(g[1]-y)/n; tx,ty=x+ux*s['len'],y+uy*s['len']
        L.append(pa(f"M{x+ux*R:.0f},{y+uy*R:.0f} L{tx:.0f},{ty:.0f}",NAVY,3 if s.get('still') else 8,'3 6' if s.get('still') else ''))
        dx,dy,an=s.get('dat',[-16,-58,'end']); T+=block(tx+dx,ty+dy,['能動']+s['do'],NAVY,an)
        if 'falling' in s:
            nx,ny=st[k+1]['at']; ex,ey=nx-R*.72-3,ny-R*.72-3; last=st[k+1] is st[-1]
            cx,cy=(tx+ex)/2+30,min(ty,ey)-s.get('arc',26)
            L.append(pa(f"M{tx+4:.0f},{ty:.0f} Q{cx:.0f},{cy:.0f} {ex:.0f},{ey:.0f}",RUST,8 if last else 5,'14 7' if last else '10 6'))
            fx,fy=s.get('fat',[8,-84]); T+=block(tx+fx,ty+fy,['変わっている' if last else 'Falling']+s['falling'],RUST,'start')
    X=d['cols']; ends=X[1:]+[1262]; heads=[name[i] for i in range(len(scenes))]; colsrc=[tab[s] for s in scenes]
    pos=sum(s in scenes for s in list(tab)[:d['arrowcol']]); heads.insert(pos,'→ 変わっている'); colsrc.insert(pos,arr[A])
    if len(X)!=len(heads): sys.exit('列の数が合わない')
    H=[22,22,38,38,38,38]; ys=[TOP]
    if EN: cells={p:[fold(tr(c[p]),ends[i]-X[i]-14,13,3) for i,c in enumerate(colsrc)] for p in PROPS[1:]}; H=[21,21]+[15*max(2,*map(len,cells[p]))+7 for p in PROPS[1:]]
    if TOP+sum(H)>714: sys.exit('下の段が、図の高さに入らない')
    for h in H: ys.append(ys[-1]+h)
    C=[f'<rect x="16" y="{TOP}" width="1248" height="{sum(H)}" rx="10" fill="#f8fafc" stroke="#c3ccd8" stroke-width="1.5"/>',
       f'<rect x="{X[pos]-8}" y="{TOP}" width="{ends[pos]-X[pos]}" height="{sum(H)}" fill="#fbf1ec"/>']+[f'<path d="M16,{y} H1264" stroke="#c3ccd8"/>' for y in ys[1:-1]]
    for i,h in enumerate(heads): T.append(t(X[i],TOP+16,h,14,RUST if i==pos else INK,True,'start',False))
    for r,p in enumerate(PROPS):
        y=ys[r+1]; T.append(t(26,y+(H[r+1]/2+5 if EN else 16 if r==0 else 24),p,14,INK,True,'start',False))
        vs=[c[p] for c in colsrc]
        if r==0:
            if len(set(vs))!=1: sys.exit('恐れが場面で変わっている')
            T.append(t(X[0],y+16,vs[0]+'（ずっと、同じ）',14,MID,False,'start',False)); continue
        if EN:
            for i,w in enumerate(cells[p]): T+=[t(X[i],y+H[r+1]/2+4.5-7.5*(len(w)-1)+15*j,q,13,MID,False,'start',False) for j,q in enumerate(w)]
            continue
        for i,v in enumerate(vs):
            w=wrap(v,int((ends[i]-X[i]-10)/14)); T+=[t(X[i],y+(24 if len(w)==1 else 16+17*j),q,14,MID,False,'start',False) for j,q in enumerate(w)]
    (x1,y1),(x2,y2)=G[1],G[2]; mk=f'url(#{P}{MID[1:]})'
    L+=[f'<path d="M28,{y2} H{x2-R}" stroke="{MID}" stroke-width="1.2" stroke-dasharray="2 6"/>',f'<path d="M28,{st[0]["at"][1]} V{y2+3}" stroke="{MID}" stroke-width="2.5" marker-start="{mk}" marker-end="{mk}"/>',pa(f"M{x1},{y1-36} V{y2+R+3}",RUST,5,'10 6')]
    B+=ball(x1,y1,d['first'],MID,'6 5',34,W)+ball(x2,y2,d['goal'],INK,'',R,W)
    T+=[t(x2-R-12,y2-12,'目標・成果（To-Be）',19,INK,True,'end'),t(x1,y1+53,'はじめの目標',15,MID),t(42,264 if EN else 292,'ギャップ',18,MID,True,'start'),t(42,285 if EN else 313,'現状と目標の差',15,MID,False,'start')]
    T+=block(x1-16,144,['Falling']+d['change'],RUST,'end')+[t(28,34,d['title'],23,INK,True,'start'),t(28,58,d['lead'],15,MID,False,'start')]
    C.append(f'<rect x="46" y="94" width="560" height="{144 if EN else 172}" rx="10" fill="#f8fafc" stroke="#c3ccd8" stroke-width="1.5"/>')
    K=[('能動',NAVY,'目標へ向けて、環境に働きかける'),('Falling',RUST,'選ばずに、気づくとなっている'),('変わっている',RUST,'Falling のうち、囚われがゆるむ動き'),('状態',INK,'五つのプロパティの組み合わせに付けた名前')]
    for n,(a,c,e) in enumerate(K):
        y=118+n*32 if EN else 120+n*39
        C+=[[pa(f"M66,{y+5} L122,{y-7}",NAVY,8),pa(f"M66,{y-6} Q104,{y-14} 118,{y+9}",RUST,5,'10 6'),pa(f"M66,{y-6} Q104,{y-14} 118,{y+9}",RUST,8,'14 7'),f'<circle cx="94" cy="{y}" r="14" fill="#eef2f7" stroke="{INK}" stroke-width="3.5"/>'][n],t(138,y+6,a,17,c,True,'start',False),t(262,y+6,e,15.5,INK,False,'start',False)]
    ms=''.join(f'<marker id="{P}{c[1:]}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="{q}" markerHeight="{q}" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for c,q in((MID,16),(NAVY,23),(RUST,21)))
    alt=f"{d['title']}。"+'、'.join(f'{s}は{n}' for s,n in zip(scenes,name))+f"。{A}が、変わっている矢印。値は、下の表と同じ。"
    if EN: alt=f"{tr(d['title'])}. "+'; '.join(f'{tr(s)}: {tr(n)}' for s,n in zip(scenes,name))+f". {tr(A)}: the arrow for Changing. The values are the same as in the table below."
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720" font-family="{FONT_EN if EN else FONT}" role="img" aria-label="{alt}"><rect width="1280" height="720" fill="{W}"/><defs>{ms}</defs>'+'\n'.join(C+L+B+T)+'</svg>'
def narrow(q):
    """狭い版。上から下へ、丸と矢印だけを並べる（五つのプロパティは、図の下の表で読む）"""
    d=q['図']; P=d['id']+'n'; scenes=shown(q); name=[name_of(q['場面'][s]) for s in scenes]; st=d['steps']; X=66; r=38; y=96; gap=226; b=[]
    j=lambda v:''.join(v)
    if EN: b+=[t(12,22+20*i,v,17,INK,True,'start',False) for i,v in enumerate(fold(tr(d['title']),400,17,2,True))]+[t(12,61,'上から下へ、目標に向かう',14,MID,False,'start',False)]
    else: b+=[t(12,28,d['title'],18,INK,True,'start',False),t(12,50,'上から下へ、目標に向かう',14,MID,False,'start',False)]
    for k,s in enumerate(st):
        n=name[k] if k<len(scenes) else '？'; rows=usual(n) if n.startswith('いつも通り') else [n] if n=='？' else [n[:-2],n[-2:]]
        b.append(f'<circle cx="{X}" cy="{y+14}" r="{r}" fill="{"#eef2f7" if n!="？" else W}" stroke="{INK if n!="？" else MID}" stroke-width="3"'+(' stroke-dasharray="6 5"' if n=='？' else '')+'/>')
        rows,z,g=face(rows,16,19,r); b+=[t(X,y+20-g/2*(len(rows)-1)+g*i,v,z,INK,True,halo=False) for i,v in enumerate(rows)]
        if k==0: b.append(t(120,y-8,'現状（As-Is）',14,MID,False,'start',False))
        b.append(t(120,y+14,s['scene'],16,INK,True,'start',False))
        if s['note']: b.append(t(120,y+35,j(s['note']),14,MID,False,'start',False))
        if 'do' not in s: y+=80; continue
        y1=y+14+r; last=k==len(st)-1; still=s.get('still'); mid=y1+62
        b.append(f'<path d="M{X},{y1+4} V{mid}" stroke="{NAVY}" stroke-width="{2.5 if still else 6}"'+(' stroke-dasharray="3 5"' if still else '')+f' marker-end="url(#{P}N)"/>')
        b+=[t(96,y1+30,'能動',13,NAVY,False,'start',False),t(136,y1+30,s['do'][0],16,NAVY,True,'start',False),t(136,y1+50,s['do'][1],14,NAVY,False,'start',False)]
        if 'falling' in s:
            ch=k+1==len(st)-1; f=s['falling']
            b.append(f'<path d="M{X},{mid+8} V{y+gap+14-r-5}" stroke="{RUST}" stroke-width="{6 if ch else 4}" stroke-dasharray="9 5" marker-end="url(#{P}R)"/>')
            b+=[t(96,mid+26,'変わっている' if ch else 'Falling',13,RUST,False,'start',False),t(96,mid+47,f[0],16,RUST,True,'start',False)]+[t(96,mid+66+18*i,v,14,RUST,False,'start',False) for i,v in enumerate(f[1:])]
        y+=gap if 'falling' in s else 130
    b+=[f'<rect x="12" y="{y}" width="406" height="94" rx="10" fill="{W}" stroke="{INK}" stroke-width="2.5"/>',t(28,y+28,'目標・成果（To-Be）',15,INK,True,'start',False),t(28,y+53,f"はじめ：{j(d['first'])}",14.5,MID,False,'start',False),t(28,y+76,f"途中から：{j(d['goal'])}",14.5,MID,False,'start',False)]
    ms=''.join(f'<marker id="{P}{i}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="17" markerHeight="17" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for i,c in(('N',NAVY),('R',RUST)))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 430 {y+106}" font-family="{FONT_EN if EN else FONT}" role="img" aria-label="{tr(d["title"])}"><rect width="430" height="{y+106}" fill="{W}"/><defs>{ms}</defs>'+'\n'.join(b)+'</svg>'
def table(head,rows): return '<div><div class="tablefit ks-stack"><table><thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>\n'+'\n'.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'\n</tbody></table></div></div>'
def tables(D):
    o={'状態':table(['状態',*PROPS],[[f'<b>{k}</b>',*v.values()] for k,v in D['状態'].items()]+[[f'<b>{k}（矢印）</b>',*v.values()] for k,v in D['移り変わり'].items()])}
    for n,q in D['事例'].items():
        rows=[[k,name_of(v),*(v[p] for p in PROPS[1:])] for k,v in q['場面'].items()]; k,v=next(iter(q['矢印'].items()))
        rows.insert(q['図']['arrowcol'],[k,'→ 変わっている',*(v[p] for p in PROPS[1:])]); o[n]=table(['場面','状態',*PROPS[1:]],rows)
    return o
if __name__=='__main__':
    D=cases(); chk='--check' in sys.argv; bad=[]
    out={OUT/f"state-core-{q['図']['file']}{e}.svg":f(q)+'\n' for q in D['事例'].values() for e,f in(('',draw),('-narrow',narrow))}
    EN=json.loads(SRC_EN.read_text(encoding='utf-8'))
    out.update({OUT/f"state-core-{q['図']['file']}{e}-en.svg":f(english(q))+'\n' for q in D['事例'].values() for e,f in(('',draw),('-narrow',narrow))})
    EN=None
    md={p:p.read_text(encoding='utf-8') for p in(MD_CASES,MD_STATE)}
    for k,v in tables(D).items():
        a,z=f'<!--CORE:{k}-->',f'<!--/CORE:{k}-->'
        for p in (MD_STATE,) if k=='状態' else (MD_CASES,):
            m=md[p]
            if m.count(a)!=1 or m.count(z)!=1: sys.exit(f'{p.name} に {a} の組が無い')
            md[p]=m[:m.index(a)+len(a)]+'\n'+v+'\n'+m[m.index(z):]
    out.update(md)
    for f,v in out.items():
        if chk: bad+=[f.name]*(not f.exists() or f.read_text(encoding='utf-8')!=v)
        else: f.write_text(v,encoding='utf-8')
    if bad: print('正本と食い違う：'+'・'.join(bad)); sys.exit(1)
    print('コアの図と表は合っている' if chk else 'コアの図と表を書いた')
