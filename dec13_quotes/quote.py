# usage: quote.py out.png cream|dark "text"
import sys
from PIL import Image,ImageDraw,ImageFont
def render(out,mode,text,size=60):
    bg,fg,hc=((240,237,231),(52,52,52),(70,70,70)) if mode=='cream' else ((12,12,12),(245,245,245),(200,200,200))
    W,H=1080,1350; img=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(img)
    f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',size)
    maxw=W-2*150 if mode=='cream' else W-2*120
    words=text.split(' '); lines=[];cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)>maxw and cur: lines.append(cur);cur=w
        else: cur=t
    lines.append(cur); lh=int(size*1.22); h=lh*len(lines)
    if h>H-400: return render(out,mode,text,size-4)
    y=(H-h)//2
    for l in lines:
        if mode=='cream': x=150
        else: x=(W-d.textlength(l,font=f))//2
        d.text((x,y),l,font=f,fill=fg); y+=lh
    hf=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf',30)
    d.text((70,H-95),'@goodmoneytheory',font=hf,fill=hc)
    img.save(out); print(out,size,len(lines))
render(sys.argv[1],sys.argv[2],sys.argv[3].replace("'",'’'))
