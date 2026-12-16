import re,sys
L=open('/tmp/h4/ng4.txt').read().split('\n')
out=[];mode=None
for l in L:
  t=l.strip()
  if not t or t.startswith('Tiếng Trung 24/7'): continue
  if re.match(r'^\d+\.\d+\s',t): out.append('## '+re.sub(r'☐.*','',t).strip());mode='h';continue
  if t.startswith('BÀI'): out.append('# '+t[:60]);mode=None;continue
  if t.startswith('Ôn tập tổng hợp'): out.append('# '+t);mode=None;continue
  if t.startswith('CÔNG THỨC'): mode='f';continue
  if t.startswith('NGHĨA'): mode='n';out.append('  N: '+t[5:].strip());continue
  if t.startswith('LƯU Ý') or t.startswith('✗→✓') or t.startswith('VÍ DỤ'): mode=None;continue
  if mode=='f': out.append('  F: '+re.sub(r'\s+',' ',t))
  elif mode=='n': out[-1]+=' '+t
  elif mode=='h' and not out[-1].startswith('  '): out[-1]+=' '+t
open('/tmp/h4/dig.txt','w').write('\n'.join(out))
