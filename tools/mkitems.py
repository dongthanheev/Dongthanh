import json,re
d=json.load(open('/tmp/w/data.json'));s=open('/home/user/dongthanh/index.html').read()
items=[];seen=set()
def add(l,t):
  if t and (l,t) not in seen: seen.add((l,t));items.append([l,t])
for L in d['LESSONS']:
  for x in L['phrases']+[e for g in L['grammar'] for e in g['ex']]+L['dialog']:
    add('zh',x['h']);add('en',x['en'])
for T in d['READS']:
  for x in T['lines']: add('zh',x['h']);add('en',x['en'])
for k in d['GL']: add('zh',k)
for n in ('TQ1','TQ2'):
  m=re.search(r"\b"+n+r"='([^']*)'",s)
  if m:
    for w in m.group(1).split(): add('zh',w.split(':')[0])
  else: print('no',n)
m=re.search(r"const MPG=(\[.*?\]);",s,re.S);mp=json.loads(m.group(1))
for g in mp:
  for pr in g['p']:
    for w in pr: add('zh',w.split(':')[0])
old=json.load(open('/tmp/w/items.json'))
print(len(items),'new vs old',len(old),'missing-old',len([o for o in old if tuple(o) not in seen]))
json.dump(items,open('/tmp/w/items.json','w'),ensure_ascii=False)
