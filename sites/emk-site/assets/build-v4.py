# Builds maquette-v4-complete.html: a single file with the images and the video embedded (to open on a phone).
import base64,glob,os
d=os.path.dirname(os.path.abspath(__file__));root=os.path.dirname(d)
s=open(os.path.join(root,'maquette-v4.html'),encoding='utf-8').read()
fr=sorted(glob.glob(os.path.join(d,'rot','*.webp')))
arr='['+','.join('"data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()+'"' for f in fr)+']'
a="im.src='assets/rot/'+String(i+1).padStart(3,'0')+'.webp'"
assert a in s; s=s.replace(a,"im.src=FR[i]")
s=s.replace("const NB=79,img=[];","const FR="+arr+";const NB=FR.length,img=[];")
v='data:video/mp4;base64,'+base64.b64encode(open(os.path.join(d,'diamant-video.mp4'),'rb').read()).decode()
s=s.replace('src="assets/diamant-video.mp4"','src="'+v+'"')
open(os.path.join(root,'maquette-v4-complete.html') if len(__import__('sys').argv)<2 else __import__('sys').argv[1],'w',encoding='utf-8').write(s)
print(len(fr),'images',round(len(s)/1e6,1),'Mo')
