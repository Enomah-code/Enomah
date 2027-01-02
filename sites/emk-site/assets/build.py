# Builds a single file with every asset embedded (to open on a phone).
# Usage: python3 assets/build.py maquette-v5.html output.html
import base64,glob,os,re,sys
d=os.path.dirname(os.path.abspath(__file__));root=os.path.dirname(d)
src,out=sys.argv[1],sys.argv[2]
s=open(os.path.join(root,src),encoding='utf-8').read()
mime={'webp':'image/webp','png':'image/png','jpg':'image/jpeg','mp4':'video/mp4'}
uri=lambda f:'data:'+mime[f.rsplit('.',1)[1]]+';base64,'+base64.b64encode(open(f,'rb').read()).decode()
fr=sorted(glob.glob(os.path.join(d,'rot','*.webp')))
a="im.src='assets/rot/'+String(i+1).padStart(3,'0')+'.webp'"
assert a in s; s=s.replace(a,"im.src=FR[i]")
s=s.replace("const NB=79,img=[];","const FR=["+','.join('"'+uri(f)+'"' for f in fr)+"];const NB=FR.length,img=[];")
cache={}
def rep(m):
  p=m.group(0);f=os.path.join(root,p)
  if p not in cache: cache[p]=uri(f)
  return cache[p]
s=re.sub(r'assets/[A-Za-z0-9_\-/]+\.(?:webp|png|jpg|mp4)',rep,s)
open(out,'w',encoding='utf-8').write(s)
print(len(fr),'images,',len(cache),'fichiers,',round(len(s)/1e6,1),'Mo')
