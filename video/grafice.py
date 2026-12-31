"""Graficele ep. 007. Harta: Natural Earth 1:10m; pozițiile localităților după coordonate; traseul e desenat în linie dreaptă (nu e drumul exact)."""
import math
from gfx import *
BUC=(26.10,44.43); SNA=(26.17,44.71); SAL=(25.53,44.66); VAC=(25.50,44.84); TGV=(25.46,44.93); COL={"ROU":(.95,.62,.30)}
def _bg(c,t):
    for i in range(9): y=(i*140+t*9)%(H+140)-70; line(c,0,y,W,y,(.5,.6,.7),.05,1)
def nota(c,s,t,a0=.6): text(c,s,W/2,H-60,40,GREY,eo(pr(t,a0,.4)),MD,"c",1)
def loc(c,P,q,s,t,dx=26,dy=-16,z=60,al="l",col=INK): x,y=P(*q); pin(c,x,y,t,ORG,11); text(c,s,x+dx,y+dy,z,col,eo(t*2.5),SB,al)
def om(c,x,y,s,col,a=1.): circ(c,x,y-34*s,13*s,col,a); c.new_path(); c.arc(x,y,20*s,math.pi,0); c.line_to(x+20*s,y+26*s); c.line_to(x-20*s,y+26*s); c.close_path(); c.set_source_rgba(*col,a); c.fill()
def drum(c,P,L,p,col=ORG,w=9):
    """linie frântă desenată până la fracția p"""
    Q=[P(*q) for q in L]; D_=[math.dist(a,b) for a,b in zip(Q,Q[1:])]; r=sum(D_)*cl(p)
    for a,b,d in zip(Q,Q[1:],D_):
        if r<=0: break
        k=min(1,r/d); line(c,*a,a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,col,1,w); r-=d
def locuri(c,t,d,T):
    q=at(T,"e7b05","șapte",1.6)
    for i in range(9): p=eo(pr(t,.1+i*.09,.25)); om(c,W/2+(i-4)*180,520,3.3,ORG if i>=7 else INK,p)
    for i in range(7): rect(c,W/2+(i-4)*180-72,640,144,18,(.45,.52,.60),eo(pr(t,q+i*.05,.25)))
    text(c,"9 OAMENI",W/2-90,300,130,INK,eo(pr(t,.2,.3)),B,"r",4); text(c,"7 LOCURI",W/2+90,300,130,ORG,eo(pr(t,q,.3)),B,"l",4)
def ora1209(c,t,d,T): text(c,"12:09",W/2,620,440,ORG,eo(t/.2),B,"c",8); text(c,"după 24 de ani la putere",W/2,760,86,INK,eo(pr(t,at(T,"e7b09","după",2.6)-.1,.3)),SB,"c",2)
def judete(c,t,d,T):
    _bg(c,t); P=cam((25.2+.05*t/d,45.75),205,.5,.5); harta(c,P,"ro",COL,1.); L=((("Dolj.",(23.80,44.32)),"DOLJ","r"),(("Constanța.",(28.64,44.18)),"CONSTANȚA","r"),(("Cluj.",(23.59,46.77)),"CLUJ","l"),(("Argeș.",(24.87,44.95)),"ARGEȘ","l")); x0,y0=P(*SNA)
    for i,((w_,q),s,al) in enumerate(L):
        k=at(T,"e7c02",w_,2.4+i*.6); p=eo(pr(t,k-.05,.35)); x,y=P(*q); line(c,x0,y0,x0+(x-x0)*p,y0+(y-y0)*p,ORG,.85*p,5)
        if p>.5: pin(c,x,y,t-k,ORG,11); text(c,s,x+(26 if al=="l" else -26),y-20,64,INK,eo(pr(t,k+.1,.25)),SB,al)
    pin(c,x0,y0,t,INK,12); text(c,"SNAGOV",x0+28,y0-20,60,INK,1,SB)
def radar(c,t,d,T):
    cx,cy,r=W/2,H/2+10,430; circ(c,cx,cy,r,(.02,.10,.07),1); a=t*1.5-1.2
    for k in range(60): g=a-k*.022; c.new_path(); c.move_to(cx,cy); c.arc(cx,cy,r,g-.024,g); c.close_path(); c.set_source_rgba(.25,.95,.55,.34*(1-k/60)**1.6); c.fill()
    [circ(c,cx,cy,r*q,(.3,.9,.55),.35,2) for q in(.25,.5,.75,1)]; line(c,cx-r,cy,cx+r,cy,(.3,.9,.55),.3,2); line(c,cx,cy-r,cx,cy+r,(.3,.9,.55),.3,2)
    x=cx-70-34*t; y=cy-96+10*t; g=math.atan2(y-cy,x-cx); v=(a-g)%(2*math.pi); circ(c,x,y,13,(.75,1,.8),max(.25,1-v/3.6)); circ(c,x,y,34,ORG,eo(pr(t,1.6,.3)),5); text(c,"203",x+50,y-30,54,ORG,eo(pr(t,1.8,.3)),SB,"l"); nota(c,"reprezentare grafică",t,.3)
def minute23(c,t,d,T): n=int(23*eo(pr(t,0,min(2.0,d*.6)))); text(c,str(n),W/2,650,480,ORG,1,B,"c",8); text(c,"DE MINUTE PE MARGINEA ȘOSELEI",W/2,790,90,INK,eo(pr(t,.2,.3)),SB,"c",5)
def _z(c,t,d,z=2250,c0=(25.72,44.77)): _bg(c,t); P=cam((c0[0]+.02*t/d,c0[1]),z+z*.05*t/d,.5,.5); harta(c,P,"ro",{},1.); return P
def spre_targoviste(c,t,d,T): P=_z(c,t,d); drum(c,P,[BUC,SNA,SAL],1,(.75,.80,.86),5); drum(c,P,[SAL,VAC],pr(t,.2,d*.7)); loc(c,P,SNA,"Snagov",9); loc(c,P,SAL,"Sălcuța",9,-26,40,al="r"); loc(c,P,TGV,"TÂRGOVIȘTE",t-.4,26,-16,78,col=ORG); nota(c,"traseu schematic",t,.4)
def litri20(c,t,d,T):
    q=at(T,"e7e11","20",1.8); text(c,"20 L",W/2,600,430,ORG,eo(pr(t,q-.1,.25)),B,"c",8); text(c,"PE LUNĂ",W/2,740,120,INK,eo(pr(t,q+.6,.3)),SB,"c",8)
    if t<q: text(c,"BENZINA",W/2,560,230,INK,eo(t/.2)*(1-eo(pr(t,q-.25,.25))),B,"c",10)
def fuga(c,t,d,T):
    P=_z(c,t,d,4300,(25.535,44.90)); L=[TGV,(25.497,44.893),(25.583,44.885)]; drum(c,P,L,pr(t,.1,d*.7)); loc(c,P,TGV,"TÂRGOVIȘTE",9,-26,-20,74,"r"); loc(c,P,L[1],"Ulmi",t-.9,-26,64,54,"r"); loc(c,P,L[2],"Comișani",t-1.7,26,-16,54); nota(c,"traseu schematic, după dispecerul Miliției",t,.4)
def ani37(c,t,d,T): text(c,"2026",W/2,640,420,INK,eo(t/.2),B,"c",6); text(c,"ANUL ÎN CARE APARE NOTA",W/2,780,110,GREY,eo(pr(t,.2,.3)),SB,"c",8)
def doua_ceasuri(c,t,d,T):
    q=[at(T,"e7h03","oră",2.2),at(T,"e7h03","patru",4.)]
    for i,(x,mn,s,sb) in enumerate(((600,90,"1 H 30","o mărturie"),(1320,240,"4 ORE","nota milițianului"))):
        k=eo(pr(t,.15+.12*i,.3)); p=eo(pr(t,q[i]-.6,1.0)); m=mn*p; ceasf(c,x,430,230,3+m//60,m%60,k); text(c,s,x,800,130,ORG,eo(pr(t,q[i]-.1,.3)),B,"c",3); text(c,sb,x,880,54,GREY,eo(pr(t,q[i]+.1,.3)),MD,"c")
def sase26(c,t,d,T): text(c,"12:09 – 18:35",W/2,330,120,GREY,eo(t/.3),SB,"c",4); m=int(386*eo(pr(t,.3,min(2.4,d*.6)))); text(c,f"{m//60} H {m%60:02d}",W/2,690,370,ORG,1,B,"c",6)
LOC=(("PILOTUL","un câmp"),("MEDICUL","un rezervor gol"),("PETRIȘOR","o cameră de lângă hol"),("MILIȚIENII","un petic de stuf"))
def _loc4(c,t,A_):
    _bg(c,t)
    for i,(a,b) in enumerate(LOC): y=250+i*200; k=eo(pr(t,A_[i],.3)); text(c,a,W/2-60,y,110,ORG,k,B,"r",3); text(c,b,W/2+60,y,84,INK,eo(pr(t,A_[i]+.35,.3)),SB,"l"); line(c,W/2-6,y-80,W/2-6,y+14,GREY,.6*k,4)
def patru_locuri(c,t,d,T): _loc4(c,t,[.05,at(T,"e7k01","medicul",2.)-.05,99,99])
def patru_locuri2(c,t,d,T): _loc4(c,t,[-9,-9,.05,at(T,"e7k01","milițienii",3.)-.05])
