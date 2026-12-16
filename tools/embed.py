import os,re,sys
root='/home/user/dongthanh';ad=root+'/audio'
ks=sorted(f[:-4] for f in os.listdir(ad) if f.endswith('.ogg'))
mb=round(sum(os.path.getsize(f'{ad}/{k}.ogg') for k in ks)/1048576)
s=open(root+'/index.html',encoding='utf8').read()
s=re.sub(r"/\*AUD\*/.*?/\*/AUD\*/","/*AUD*/'"+' '.join(ks)+"'/*/AUD*/",s,count=1,flags=re.S)
s=re.sub(r"/\*AUDMB\*/.*?/\*/AUDMB\*/",f"/*AUDMB*/{mb}/*/AUDMB*/",s,count=1)
open(root+'/index.html','w',encoding='utf8').write(s)
print(len(ks),'files',mb,'MB')
