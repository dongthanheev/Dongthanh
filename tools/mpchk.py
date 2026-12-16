import sys;sys.path.insert(0,'/tmp/w')
from mp import MP
from pypinyin import pinyin,Style
for g in MP:
  for pr in g[3]:
    for it in pr:
      h,p,v=it.split(':',2)
      d=pinyin(h,style=Style.TONE)[0][0];het=pinyin(h,style=Style.TONE,heteronym=True)[0]
      if d!=p or len(het)>1: print(g[0],h,p,'default',d,'all',het)
