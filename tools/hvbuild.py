import re,json,unicodedata
from opencc import OpenCC
cc=OpenCC('s2t')
src=open('/tmp/hv/package/src/hanvietData.js',encoding='utf8').read()
D=json.loads(src[src.index('{'):src.rindex('}')+1])
html=open('/home/user/dongthanh/index.html',encoding='utf8').read()
TM={}
for t,ch in enumerate(['āēīōūǖ','áéíóúǘ','ǎěǐǒǔǚ','àèìòùǜ'],1):
    for c,b in zip(ch,'aeiouü'):TM[c]=(b,t)
def num(syl):
    t=5;o=''
    for c in syl:
        if c in TM:b,t=TM[c];o+=b
        else:o+=c
    return o.replace('ü','u:')+str(t)
def look(ch,syl):
    k=num(syl);cands=[cc.convert(ch),ch]
    for tc in cands:
        e=D.get(tc)
        if not e:continue
        if '*' in e and len(e)==1:
            v=e['*']
        elif k in e:v=e[k]
        elif k.endswith('5'):
            v=[]
            for t in '1234':
                v+=e.get(k[:-1]+t,[])
        else:
            v=[]
        if v:return v[0]
    if not k.endswith('5') or True:
        for t in '12345':
            kk=k[:-1]+t
            for tc in cands:
                e=D.get(tc)
                if e and '*' not in e and e.get(kk):return e[kk][0]
    return None
HZ=r'[一-鿿]'
toks=set(re.findall(r"([一-鿿]+):([A-Za-züāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ+]+)",html))
HVC={};miss={}
for h,p in toks:
    sy=p.split('+')
    if len(sy)!=len(h):continue
    for ch,s in zip(h,sy):
        k=ch+s
        if k in HVC or k in miss:continue
        v=look(ch,s)
        if v:HVC[k]=v
        else:miss[k]=1
print('tokens',len(toks),'pairs',len(HVC),'missing',len(miss),list(miss)[:60])
js='const HVC='+json.dumps(HVC,ensure_ascii=False,separators=(',',':'))+';'
open('/tmp/hvc.js','w',encoding='utf8').write(js);print(len(js))
for k in ['衣yī','服fú','美měi','女nǚ','行xíng','长cháng','长zhǎng','银yín','行háng','学xué','生shēng','中zhōng','国guó','好hǎo','得de','发fā','什shén','么me','了le','的de']:print(k,HVC.get(k))
