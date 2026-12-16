import re,json
from pypinyin import lazy_pinyin,Style
html=open('/home/user/dongthanh/index.html',encoding='utf8').read()
vals=re.findall(r"""\b(?:t|te|pat|vi|en):('(?:[^'\\]|\\.)*'|"(?:[^"\\]|\\.)*")""",html)
runs=set()
for v in vals:
    for m in re.findall(r'[一-鿿]+',v):runs.add(m)
M={}
for r in sorted(runs):
    py=lazy_pinyin(r,style=Style.TONE,neutral_tone_with_five=False)
    if len(py)!=len(r) or any(not x for x in py):continue
    M[r]=' '.join(py)
js='const PYR='+json.dumps(M,ensure_ascii=False,separators=(',',':'))+';'
open('/tmp/pyr.js','w',encoding='utf8').write(js)
print(len(vals),len(runs),len(M),len(js))
for k in list(M)[:12]:print(k,M[k])
