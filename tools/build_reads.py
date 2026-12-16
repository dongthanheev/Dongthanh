import sys,re,json,collections
from pypinyin import lazy_pinyin,Style
d=json.load(open('/tmp/w/data.json'))
# pinyin dictionary from existing corpus
cnt=collections.defaultdict(collections.Counter)
def tok(s):
    for t in s.split():
        if ':' in t:
            h,p=t.split(':',1);cnt[h][p]+=1
import glob
src=open('/home/user/dongthanh/index.html').read()
for m in re.finditer(r"([一-鿿]+):([A-Za-züāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ+]+)",src):cnt[m.group(1)][m.group(2)]+=1
DICT={h:c.most_common(1)[0][0] for h,c in cnt.items()}
GL=set(d['GL'].keys())
T1='āēīōūǖ';T2='áéíóúǘ';T3='ǎěǐǒǔǚ';T4='àèìòùǜ'
def tn(s):
    for c in s:
        if c in T1:return 1
        if c in T2:return 2
        if c in T3:return 3
        if c in T4:return 4
    return 5
PUNCT='，。？！、：；'
def pin(w):
    if w in PUNCT:return None
    if len(w)>1 and w.endswith('儿'):
        b=w[:-1];ps=pin(b);return ps+['r']
    if w in DICT:return DICT[w].split('+')
    ps=lazy_pinyin(w,style=Style.TONE,neutral_tone_with_five=False)
    if len(ps)!=len(w):raise Exception('len '+w)
    if w=='个':ps=['ge']
    return ps
def fix(toks):
    P=[pin(w) for w in toks]
    for i,(w,p) in enumerate(zip(toks,P)):
        if p is None or w in DICT:continue
        # reduplication
        if len(w)==2 and w[0]==w[1] and p[1] not in ('',):p[1]=re.sub('[āáǎà]','a',p[1]) if False else p[1]
    # 一/不 sandhi
    flat=[]
    for i,(w,p) in enumerate(zip(toks,P)):
        if p is None or len(p)!=len(w):continue
        for j,c in enumerate(w):
            flat.append((i,j,c))
    seq=[(i,j,c,P[i][j]) for (i,j,c) in flat]
    for k,(i,j,c,py) in enumerate(seq):
        if len(toks[i])>1 and toks[i] in DICT:continue
        if c in '一不' and k+1<len(seq):
            nt=tn(seq[k+1][3])
            if c=='不':
                if nt==4:P[i][j]='bú'
                else:P[i][j]='bù'
            else:
                prev=seq[k-1][2] if k>0 else ''
                nxt=seq[k+1][2]
                if prev in '第十二三四五六七八九' or nxt in '月号日':P[i][j]='yī'
                elif nt==4:P[i][j]='yí'
                elif nt in (1,2,3):P[i][j]='yì'
    return P
def tokstr(toks):
    P=fix(toks);out=[]
    for w,p in zip(toks,P):
        out.append(w if p is None else w+':'+'+'.join(p))
    return ' '.join(out)
q=lambda s:s.replace('\\','\\\\').replace("'","\\'")
def build(files):
    reads=[];missing=collections.OrderedDict()
    for f in files:
        cur=None
        for ln in open(f,encoding='utf8'):
            ln=ln.rstrip('\n')
            if not ln.strip() or ln.startswith('#'):continue
            if ln.startswith('@'):
                if cur:reads.append(cur)
                h=[x.strip() for x in ln[1:].split('|')]
                cur=dict(id='gx'+h[0][1:] if h[0].startswith('h') else h[0],of=h[0][:4],k=h[1],title=h[2],en=h[3],seal=h[4],roles=dict(x.split('=') for x in h[5].split(';')) if len(h)>5 and h[5] else {},lines=[])
                continue
            parts=[x.strip() for x in ln.split('‖')]
            assert len(parts)==3,ln
            zh,vi,en=parts;r=None
            m=re.match(r'^([AB]):\s*(.*)$',zh)
            if m:r=m.group(1);zh=m.group(2)
            toks=zh.split()
            for w in toks:
                if w not in PUNCT and w not in GL:missing[w]=1
            cur['lines'].append((r,tokstr(toks),vi,en))
        if cur:reads.append(cur)
    return reads,list(missing)
if __name__=='__main__':
    out=sys.argv[1];reads,miss=build(sys.argv[2:])
    js=[]
    for T in reads:
        ro=','+'roles:{'+','.join(f"{k}:'{q(v)}'" for k,v in T['roles'].items())+'}' if T['roles'] else ''
        ls=[]
        for r,s,vi,en in T['lines']:
            ls.append('{'+(f"r:'{r}'," if r else '')+f"s:'{q(s)}',vi:'{q(vi)}',en:'{q(en)}'"+'}')
        js.append(f"{{id:'{T['id']}',of:'{T['of']}',gt:1,k:'{T['k']}',seal:'{q(T['seal'])}',title:'{q(T['title'])}',en:'{q(T['en'])}'{ro},lines:[\n"+',\n'.join(ls)+']}')
    import os;os.makedirs(out,exist_ok=True)
    open(out+'/reads.js','w',encoding='utf8').write(',\n'.join(js))
    open(out+'/missing.txt','w',encoding='utf8').write(' '.join(miss))
    print(len(reads),'passages',sum(len(t['lines']) for t in reads),'lines; missing',len(miss))
