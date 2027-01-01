"""Miniatura aleasă (proprietarul, 2 ian 2027, 00:48 și 00:55): „SUNT EI!”, perechea îmbrăcată ca în „MAI AU 3 ZILE”, Dacia mai aproape, cu număr de epocă vizibil.
Editare Qwen-Image-Edit (reconstituit-ep001/images/suntei). Plăcuța: formatul 1966–1992, prefix-județ-număr, negru pe alb; DB = Dâmbovița; numărul e inventat."""
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.environ.get("CORE","../../reconstituit-core")+"/montaj")
from miniatura import *
from PIL import Image,ImageDraw,ImageFont
FT="/usr/share/fonts/truetype/google-fonts/ofl/barlowcondensed/BarlowCondensed-SemiBold.ttf"
FT=FT if os.path.exists(FT) else os.popen("fc-match -f '%{file}' 'Barlow Condensed:semibold'").read()
S=1.47
im=cv2.imread("src/suntei.jpg").astype(np.float32); yy=np.arange(im.shape[0],dtype=np.float32)[:,None,None]/im.shape[0]; im=(im*(1-.42*np.clip(1-yy/.42,0,1)**.9)).clip(0,255).astype(np.uint8); cv2.imwrite("/tmp/se.png",im)
b=base("/tmp/se.png",.5,.5,1,.66,1.18)
# decupaj Dacia
x0,y0,x1,y1=392,338,592,492; R=b[y0:y1,x0:x1].copy(); PL=np.array([[415,410],[433,378],[440,366],[452,355],[490,351],[535,351],[550,357],[561,376],[576,394],[578,430],[574,462],[566,464],[552,466],[548,476],[530,478],[526,466],[440,465],[430,475],[412,474],[408,452],[407,432]]); a=np.zeros(R.shape[:2],np.uint8); cv2.fillPoly(a,[PL-np.array([x0,y0])],255)
w,h=int((x1-x0)*S),int((y1-y0)*S); C=cv2.resize(R,(w,h),interpolation=cv2.INTER_LANCZOS4); bl=cv2.GaussianBlur(C,(0,0),1.6); C=cv2.addWeighted(C,1.6,bl,-.6,0); A=cv2.GaussianBlur(cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC),(0,0),1.0)
# plăcuța, în coordonatele mașinii mărite
px,py,pw,ph=[int(v*S) for v in(447-x0,433-y0,46,12)]; k=16; P=Image.new("RGB",(pw*k,ph*k),(238,236,228)); d=ImageDraw.Draw(P); d.rounded_rectangle((3,3,pw*k-4,ph*k-4),14,outline=(25,25,25),width=9)
f=ImageFont.truetype(FT,int(ph*k*.84)); t="7-DB-221"; bb=d.textbbox((0,0),t,font=f); d.text(((pw*k-bb[2]-bb[0])/2,(ph*k-bb[3]-bb[1])/2),t,font=f,fill=(12,12,12)); P=cv2.cvtColor(np.array(P.resize((pw,ph),Image.LANCZOS)),cv2.COLOR_RGB2BGR); C[py:py+ph,px:px+pw]=P; A[py:py+ph,px:px+pw]=255
X,Y=int(sys.argv[1]) if len(sys.argv)>1 else 316,int(sys.argv[2]) if len(sys.argv)>2 else 297
o=b.copy(); sh=np.zeros((H,W),np.float32); cv2.ellipse(sh,(X+w//2+4,Y+int((469-y0)*S)),(int(80*S),int(8*S)),0,0,360,1,-1); sh=cv2.GaussianBlur(sh,(0,0),6); o=(o*(1-.92*sh[...,None]))
al=A[...,None].astype(np.float32)/255; o[Y:Y+h,X:X+w]=o[Y:Y+h,X:X+w]*(1-al)+C*al
# ce stă în față: omul (stânga) și mâna + mâneca ei (dreapta), păstrate din imaginea de bază
g=np.full((H,W),2,np.uint8); F=np.zeros((H,W),np.float32); poly=[np.array([[0,0],[600,0],[600,262],[560,285],[470,330],[330,400],[329,520],[318,720],[0,720]]),np.array([[553,318],[566,308],[602,322],[640,330],[1280,330],[1280,720],[545,720],[612,520],[622,430],[600,412],[580,385],[577,362],[560,352]])]
for p in poly: cv2.fillPoly(F,[p],1)
F=cv2.GaussianBlur(F,(0,0),1.1)[...,None]; o=(o*(1-F)+b*F).clip(0,255).astype(np.uint8)
go("ep007_9_sunt_ei.jpg",low(o,490,.45),[("SUNT EI!",32,696,188,RD,"l")])
# textul ales de proprietar (2 ian, 01:04)
go("ep007_10_autostopul.jpg",low(o,490,.55),[("FĂCEAU",32,548,98,I,"l"),("AUTOSTOPUL",30,696,160,RD,"l")])
