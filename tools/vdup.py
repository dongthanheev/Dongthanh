import json,re,sys,collections
d=json.load(open('/tmp/w/data.json'))
V={x['h'] for L in d['LESSONS'] for x in L['phrases'] if L.get('gt')}
ws=[]
for f in sys.argv[1:]:
  for l in open(f):
    m=re.match(r"^\{s:'([^ ':]+):[^ ']+',vi:",l)
    if m: ws.append(m.group(1))
print(len(ws),'vocab; dup with HSK1-3:',[w for w in ws if w in V],'; dup within:',[w for w,c in collections.Counter(ws).items() if c>1])
