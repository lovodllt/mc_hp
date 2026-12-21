from paths import *
import re
for path,artifact in [('intermap.jar','intermediary/1.20.1/intermediary-1.20.1-v2.jar'),('tiny.jar','tiny-remapper/0.11.2/tiny-remapper-0.11.2-fat.jar'),('yarn.jar','yarn/1.20.1+build.10/yarn-1.20.1+build.10-v2.jar')]:
 if not (cache/path).exists():
  url='https://maven.fabricmc.net/net/fabricmc/'+artifact
  execp('curl.exe','-fsSL','--retry','3',url,'-o',path)
  digest=subprocess.check_output(['curl.exe','-fsSL',url+'.sha1']).decode().strip().split()[0]
  assert hashlib.sha1((cache/path).read_bytes()).hexdigest()==digest
def tiny(file):
 classes={};fields={}
 with zipfile.ZipFile(cache/file) as z:
  for row in z.read('mappings/mappings.tiny').decode().splitlines()[1:]:
   x=row.split('\t')
   if x[0]=='c':c=x[1];classes[c]=x[2]
   elif x[1] in ['m','f']:fields[c,x[3],x[2]]=x[4]
 return classes,fields
ic,im=tiny('intermap.jar')
yc,ym=tiny('yarn.jar')
sc={};sm={}
for row in (lib/f'de/oceanlabs/mcp/mcp_config/{mcp}/mcp_config-{mcp}-mappings-merged.txt').read_text().splitlines()[1:]:
 if row.startswith('\t\t'):continue
 a=row.split()
 if not row.startswith('\t'):c=a[0];sc[c]=a[1]
 elif len(a) in [2,3]:sm[c,a[0],a[1] if len(a)==3 else '']=a[-1]
def desc(d,cm):return re.sub(r'L([^;]+);',lambda m:'L'+cm.get(m[1],m[1])+';',d)
members={}
for (c,k,d),iv in im.items():
 if c not in sc:continue
 method=d[0]=='('
 sv=sm.get((c,k,d if method else ''),k)
 v=ym.get((ic[c],iv,desc(d,ic)),iv)
 if k.startswith('<') or sv==v:continue
 members.setdefault(c,[]).append('\t' + ('m' if method else 'f')+f'\t{desc(d,sc)}\t{sv}\t{v}')
with (cache/'forge.tiny').open('w',encoding='utf8') as out:
 print('tiny\t2\t0\tsrg\tnamed',file=out)
 for c,v in sc.items():
  if c not in ic:continue
  print(f'c\t{v}\t{yc.get(ic[c],ic[c])}',file=out)
  for member in members.get(c,[]):print(member,file=out)
seen=set()
with zipfile.ZipFile(cache/'joined.jar','w') as z:
 for f in fg_base:
  with zipfile.ZipFile(f) as src:
   for n in src.namelist():
    if not n.endswith('.class') or n in seen or n.startswith(('META-INF','module-info')):continue
    seen.add(n);z.writestr(n,src.read(n))
remap('joined.jar','forge.jar')
execp('java','-cp','tiny.jar',base/'ForgeAccess.java')
