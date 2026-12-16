import json,re
from pypinyin import pinyin,Style
d=json.load(open('/tmp/w/data.json'))
TM={}
for i,s in enumerate(['āēīōūǖ','áéíóúǘ','ǎěǐǒǔǚ','àèìòùǜ']):
  for c in s: TM[c]=i+1
tone=lambda s:next((TM[c] for c in s if c in TM),5)
t1=[];t2=[];seen=set()
for L in d['LESSONS']:
  if not L.get('gt'): continue
  for x in L['phrases']:
    w=[t for t in x['w'] if t['p']]
    if len(w)!=1: continue
    h=w[0]['h'];p=w[0]['p']
    if h in seen or not re.fullmatch(r'[一-鿿]+',h) or len(h)!=len(p): continue
    seen.add(h)
    ts=[tone(s) for s in p]
    if any(t==5 for t in ts) or '一' in h or '不' in h: continue
    dp=[a[0] for a in pinyin(h,style=Style.TONE)]
    if dp!=p: continue
    if len(h)==1: t1.append(h)
    elif len(h)==2 and ts!=[3,3]: t2.append(h)
print(len(t1),len(t2));print(' '.join(t1));print(' '.join(t2[:80]))
json.dump({'t1':t1,'t2':t2},open('/tmp/w/tq.json','w'),ensure_ascii=False)
