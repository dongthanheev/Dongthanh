import sys,re
d=sys.argv[1];p='/home/user/dongthanh/index.html';s=open(p).read()
les=open(d+'/les.js').read().strip().rstrip(',')
rd=open(d+'/reads.js').read().strip().rstrip(',')
gl=open(d+'/gl.txt').read().strip()
m="\n];\n\n/* ---------- long listening"
assert s.count(m)==1; s=s.replace(m,",\n\n"+les+m)
m2="}]}];\nconst GL="
assert s.count(m2)==1; s=s.replace(m2,"}]},\n"+rd+"];\nconst GL=")
i=s.index("const GL=Object.fromEntries(");j=s.index("\n",i)
line="{const GL2=`"+gl+"`;Object.assign(GL,Object.fromEntries(GL2.split(/;(?! )/).map(e=>{const[k,v]=e.split('=');const[vi,en]=v.split('|');return[k,{vi,en}]})))}"
s=s[:j+1]+line+"\n"+s[j+1:]
s=s.replace('<h3 class="sec">HSK 3</h3>','<h3 class="sec">Chủ đề mở rộng (HSK 2–3)</h3>')
open(p,'w').write(s)
