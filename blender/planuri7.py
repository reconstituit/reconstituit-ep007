"""Planurile 3D ale ep. 007. PLAN=p_ateriz FR=1-150 SB_RES SB_SAMPLES SB_OUT; sufix _v = vertical.
Șoseaua e pe axa X (bandă dreapta: y<0 spre +X), lanul de orz de toamnă e la sud (y<0), arătura la nord. Decembrie, soare jos: 21 de grade la ora unu."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,math,random,time
from mathutils import Vector,Matrix
def ss(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def mx(a,b,t): return a+(b-a)*t
tr=lambda t,f=1:0.      # fără tremur adăugat (core/docs/adr/011)
ZI=dict(el=21,az=200); SEARA=dict(el=-1.5,az=235,exp=2.1); R_=(.36,.028,.022); N_=(.018,.018,.020); A_=(.66,.66,.63); BJ=(.48,.42,.30); AB=(.10,.18,.27); VE=(.12,.18,.13)
# camera care urmărește o mașină pornește și se oprește lin (fără smucitură)
def lin(v,lo,hi,w=2.5):
    a=lo+w*math.log1p(math.exp(min(60,(v-lo)/w))); return hi-w*math.log1p(math.exp(min(60,(hi-a)/w)))
P={
# deschiderea: câmpul și șoseaua, de sus
"p_camp":   dict(n=150,cars=[(BJ,lambda t:(-70+15*t,-1.75,0))],cam=lambda t:((-34+5*t,-46,24-1.0*t),(4+2*t,4,0),30)),
"p_trece":  dict(n=150,cars=[(AB,lambda t:(-42+17*t,-1.75,0))],cam=lambda t:((3.5,-7.4,.85),(lin(-43.5+17*t,-11,17),-1.5,.75),30),blur=.5,fs=5.6),
"p_trece2": dict(n=150,cars=[(BJ,lambda t:(44-17*t,1.75,math.pi))],cam=lambda t:((-6,-5.2,1.35),(lin(45-17*t,-22,12),1.2,.7),34),blur=.5,fs=5.6),
"p_patru":  dict(n=150,env='studio',cars=[(R_,lambda t:(0,3.3,0)),(N_,lambda t:(-.5,1.1,0)),(A_,lambda t:(-1.0,-1.1,0),1)],aro=lambda t:(-1.5,-3.4,0),cam=lambda t:((8.8-.7*t,-5.8+1.3*t,1.5),(-.6,-.1,.30),31)),
# acoperișul
"p_acop":   dict(n=150,env='acop',rot=.75,heli=lambda t:(0,0,.02,0,0,0),cam=lambda t:((13.5-1.0*t,-9.5+.5*t,2.0),(-.8,0,2.0),30),blur=.5),
"p_urca":   dict(n=120,env='acop',rot=1,heli=lambda t:(0,0,.02,0,0,0),cam=lambda t:((3.6+.10*t,-4.1,1.55),(.9,-.4,1.35),27),blur=.5,fs=4),
"p_cade":   dict(n=180,env='acop',rot=1,heli=lambda t:(2.75*max(0,t-.5)**2 if t<3.3 else 21.56+15.4*(t-3.3),0,.02+1.5*ss(t/1.1)-10.5*ss((t-2.75)/1.9)+7*ss((t-4.5)/1.6),0,math.radians(10)*ss((t-.4)/1.0)-math.radians(7)*ss((t-3.9)/1.3),math.radians(4)*math.sin(t*2.7)*ss(t)),cam=lambda t:((19,-27,3.2-1.0*ss((t-2)/2)),(2.6*max(0,t-.5)**2 if t<3.3 else 20.4+13.5*(t-3.3),0,1.9-7.2*ss((t-2.75)/1.9)+4*ss((t-4.5)/1.6)),27),blur=.5),
# lacul
"p_lac":    dict(n=150,env='lac',rot=1,heli=lambda t:(-46+15*t,2,26-1.8*t,0,math.radians(3),math.radians(2*math.sin(t))),cam=lambda t:((-62+15*t,-16,33-1.8*t),(-38+15*t,2,21-1.8*t),27),blur=.5),
# lanul
"p_umbra":  dict(n=120,rot=1,heli=lambda t:(-20+13*t,-48,8,0,math.radians(4),0),ascuns=1,cam=lambda t:((-41+13*t,-43,13),(-26+13*t,-27,0),28),blur=.4),
"p_ateriz": dict(n=180,rot=1,heli=lambda t:(-16+16*ss(t/5.2),-30,.0-.42+13*(1-ss(t/5.4))**1.3,math.radians(18),-math.radians(7)*(1-ss(t/4.6)),math.radians(2.5)*math.sin(t*1.7)*(1-ss(t/5))),cam=lambda t:((18,-49,1.5),(-6+5.5*ss(t/5),-30,1.6+7*(1-ss(t/5))),31),blur=.5),
"p_pleaca": dict(n=180,rot=1,heli=lambda t:(-2+1.7*t*t,-31-.5*t*t,-.42+.55*t*t,math.radians(-14),math.radians(11)*ss(t/2),math.radians(-4)*ss(t/3)),cam=lambda t:((-13,-41,1.55),(0+1.4*t*t,-31-.5*t*t,2+.55*t*t),mx(28,36,ss(t/6))),blur=.5),
"p_singur": dict(n=150,cam=lambda t:((-5+.55*t,-24,1.62),(9+.4*t,-2,1.0),30)),
# Dacia roșie
"p_rosie":  dict(n=150,cars=[(R_,lambda t:(-46+16*t-(1.45*t*t if t<5 else 0)-.0,-1.75-1.55*ss((t-1.6)/2.6),0))],cam=lambda t:((7.4,-6.0,1.25),(-8+2.0*t,-2.6,.75),33),blur=.4,fs=5.6),
"p_drum_r": dict(n=150,cars=[(R_,lambda t:(-30+16*t,-1.75,0))],cam=lambda t:((-30+16*t+5.6-.35*t,-5.9,1.0+tr(t)*.4),(-30+16*t-1.1,-1.4,.72),32),blur=.45),
"p_drum_s": dict(n=150,cars=[(R_,lambda t:(-24+16*t,-1.75,0)),(BJ,lambda t:(62-15*t,1.75,math.pi))],cam=lambda t:((-24+16*t-12,-12,15),(-24+16*t+6,-1,0),30),blur=.4),
"p_dreapta":dict(n=150,cars=[(R_,lambda t:(-9+7.5*t-.9375*t*t if t<4 else 6.0,-1.75-2.9*ss(t/3.0),0))],cam=lambda t:((-14.5+.2*t,-3.0,1.15),(1+.6*t,-3.4,.6),36),blur=.4),
# Dacia neagră
"p_neagra": dict(n=150,cars=[(N_,lambda t:(-32+15*t,-1.75,0))],cam=lambda t:((-32+15*t-6.8+.4*t,-5.4,1.5+tr(t)*.5),(-32+15*t+1.0,-1.7,.75),30),blur=.45),
"p_roata":  dict(n=162,cars=[(N_,lambda t:(-20+17*t,-1.75,0))],cam=lambda t:((-20+17*t+1.25,-4.0,.42+tr(t)*.4),(-20+17*t-.2,-2.3,.33),33),blur=.45,fs=5.6),
# mașina Miliției
"p_alba":   dict(n=150,cars=[(A_,lambda t:(-30+17*t,-1.75,0),1)],cam=lambda t:((-30+17*t+7.0-.5*t,.9,.62+tr(t)*.4),(-30+17*t-1.2,-1.75,.75),33),blur=.45),
"p_urm":    dict(n=180,cars=[(A_,lambda t:(-30+19*t,-1.75+.9*math.sin(t*1.3),.05*math.cos(t*1.3)),1),(BJ,lambda t:(-37.5+19.05*t,-1.3-1.2*math.sin(t*1.05),-.055*math.cos(t*1.05))),(VE,lambda t:(-44.5+19.15*t,1.4+.5*math.sin(t),.02*math.cos(t))),(AB,lambda t:(-52+19.1*t,-1.6+.6*math.sin(t*.8),.02*math.cos(t*.8)))],cam=lambda t:((-30+19*t-31+1.2*t,-11.5,13.5),(-30+19*t-5,-.6,0),31),blur=.45),
"p_urm2":   dict(n=120,cars=[(A_,lambda t:(-30+19*t,-1.75,0),1),(BJ,lambda t:(-36.6+19*t+1.55*ss((t-1.2)/1.0)-1.2*ss((t-2.3)/1.2),-1.55,0))],cam=lambda t:((-30+19*t-3.0,-8.2,1.05+tr(t)*.8),(-30+19*t-3.7,-1.7,.72),30),blur=.45),
# stuful
"p_stuf":   dict(n=180,env='stuf',cars=[(A_,lambda t:(0,-30,.35),1)],acoper=lambda t:ss((t-.6)/4.2),cam=lambda t:((7.2-.35*t,-36.6,1.5),(-1.1,-30.1,.8),32),fs=5.6),
"p_faruri": dict(n=150,env='stuf',lum=SEARA,cars=[(A_,lambda t:(0,-30,.35),1)],far=lambda t:1. if t>1.3 else 0.,acoper=lambda t:1.,cam=lambda t:((9.6,-31.5+.12*t,1.05),(-.6,-30.2,.75),36),fs=5.6),
# ARO
"p_aro":    dict(n=150,lum=SEARA,aro=lambda t:(-34+14*t,-1.75,0),farA=1,cam=lambda t:((-34+14*t+6.6-.4*t,-5.6,1.05+tr(t)*.4),(-34+14*t-1.1,-1.6,.95),32),blur=.45,fs=5.6),
"p_aro_d":  dict(n=175,lum=SEARA,aro=lambda t:(-9+13*t,-1.75,0),farA=1,cam=lambda t:((-13,-3.6,1.2),(6+4*t,-1.5,.9),34),blur=.4,fs=5.6),
# finalul: mașina pleacă, șoseaua rămâne goală
"p_final":  dict(n=240,cars=[(R_,lambda t:(-2+1.3*max(0,t-.8)**2 if t<5.8 else 30.5+13*(t-5.8),-3.6+1.85*ss((t-1.2)/2.4),0))],cam=lambda t:((-11.5,-3.2,1.35+.25*ss(t/8)),(12,-2.2,.9),34)),
}
# unghiuri noi, ca nicio scenă să nu se repete
_dt=lambda f,d:(lambda t:f(t+d))
P["p_cade2"]=dict(n=120,env='acop',rot=1,heli=_dt(P["p_cade"]["heli"],2.4),cam=lambda t:((66,-15,-3.),(P["p_cade"]["heli"](t+2.4)[0],0,P["p_cade"]["heli"](t+2.4)[2]+1.6),34),blur=.5)
P["p_sus2"]=dict(n=120,rot=1,heli=lambda t:(-40+14*t,-40,15-1.6*t,0,math.radians(3),math.radians(2*math.sin(t))),cam=lambda t:((-58+14*t,-47,20.5-1.6*t),(-28+14*t,-36,9-1.6*t),27),blur=.5)
P["p_praf"]=dict(n=120,rot=1,heli=_dt(P["p_ateriz"]["heli"],2.6),cam=lambda t:((-25+.6*t,-13,3.4),(-1,-30,2.4+2.2*(1-ss(t/2.4))),30),blur=.5)
P["p_camp2"]=dict(n=120,cam=lambda t:((-22+1.2*t,-66,10),(8,0,0),32))
P["p_neagra2"]=dict(n=150,cars=[(N_,lambda t:(-52+15*t,-1.75,0))],cam=lambda t:((9,-6.6,1.15),(lin(-53+15*t,-30,60),-1.7,.7),34),blur=.45,fs=5.6)
P["p_semafor"]=dict(n=120,cars=P["p_urm2"]["cars"],cam=lambda t:((-30+19*t+9-.5*t,1.3,.95+tr(t)*.4),(-30+19*t-2,-1.7,.75),36),blur=.45)
P["p_final2"]=dict(n=160,cars=[(R_,_dt(P["p_final"]["cars"][0][1],3.4))],cam=lambda t:((-20,-17,7.5+.4*t),(12+4*t,-1.5,0),32))
if __name__=='__main__':
    t0=time.time(); pn=os.environ['PLAN']; VERT=pn.endswith('_v'); S=dict(P[pn] if pn in P else P[pn[:-2]]); LV=dict(p_rosie=1.7,p_neagra2=1.8,p_aro_d=1.7,p_stuf=1.4,p_alba=1.4,p_pleaca=1.15,p_dreapta=1.4).get(pn[:-2],1) if VERT else 1; _c0=S['cam']; S['cam']=(lambda t:(*_c0(t)[:2],_c0(t)[2]*LV)); EN=S.get('env','camp'); LU=S.get('lum',ZI)
    if pn=='p_rosie_v': _c1=S['cam']; S['cam']=lambda t:(_c1(t)[0],(max(-30,S['cars'][0][1](t)[0])+1.0,-2.7,.85),_c1(t)[2])      # pe verticală mașina rămâne în cadru
    fr=os.environ.get('FR','1'); FR=list(range(int(fr.split('-')[0]),int(fr.split('-')[1])+1)) if '-' in fr else [int(q) for q in fr.split(',')]
    from kit import *
    reset(); sc=bpy.context.scene; import dacia as DA,dauphin as H,scena; mis=[]; link=sc.collection.objects.link
    def cheie(o,f,*d): [o.keyframe_insert(k,frame=f) for k in d]
    T=[f/30 for f in range(0,S['n'],2)]+[(S['n']-1)/30]      # TOT planul, nu cadrele jobului: altfel fiecare job plantează alt sol și pământul tremură (ADR 012)
    cx=[S['cam'](t)[0][0] for t in T]; tx=[S['cam'](t)[1][0] for t in T]; x0,x1=min(cx+tx)-34,max(cx+tx)+44
    # ---- lumina ----
    w=D.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; bg=t.nodes['Background']
    if EN=='studio':
        bg.inputs[0].default_value=(.0016,.0020,.0028,1)
        def arie(p,tg,e,col,a,b):
            l=D.lights.new('ar','AREA'); l.energy=e; l.color=col; l.shape='RECTANGLE'; l.size=a; l.size_y=b; o=D.objects.new('ar',l); link(o); o.location=p; o.rotation_euler=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y').to_euler()
        arie((2,-1,7),(-1,0,.4),900,(1,.90,.76),8,3); arie((-8,6,4),(-1,0,.7),600,(.55,.70,1),3,5); arie((9,-6,3),(0,-1,.5),300,(1,.93,.84),1.5,4)
        s=Mesh(); s.box(-90,90,-90,90,-.75,0,simple('podea',(.045,.045,.047),(.075,.073,.07),2.2,.42,0,.004),0); s.obj('podea'); sc.view_settings.exposure=.1
    else:
        sky=t.nodes.new('ShaderNodeTexSky'); sky.sky_type='MULTIPLE_SCATTERING'; sky.sun_elevation=math.radians(LU['el']); sky.sun_rotation=math.radians(LU['az']); sky.sun_size=math.radians(1.2); sky.sun_intensity=.8
        for k,v in (('aerosol_density',3.2),('air_density',1.1),('altitude',90)):
            if hasattr(sky,k): setattr(sky,k,v)
        # nori subțiri, înalți
        tc=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,3.6); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.1; n.inputs['Detail'].default_value=11; n.inputs['Roughness'].default_value=.58; r=t.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value=.44; r.inputs[2].default_value=.72; r.inputs[4].default_value=.55
        ct=t.nodes.new('ShaderNodeMix'); ct.data_type='RGBA'; ct.inputs[7].default_value=(4.6,4.7,4.9,1) if LU['el']>0 else (.5,.34,.32,1); L=t.links.new; L(tc.outputs['Generated'],mp.inputs[0]); L(mp.outputs[0],n.inputs['Vector']); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],ct.inputs[0]); L(sky.outputs[0],ct.inputs[6]); L(ct.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=.10
        sc.view_settings.exposure=LU.get('exp',.35)
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
    ns=__import__('mathutils').noise
    # ---- câmpul și șoseaua ----
    def hz(x,y):
        a=abs(y); z=-.02*(a/3.5)**2 if a<3.5 else -.02-.05*ss((a-3.5)/1.3) if a<4.8 else -.07-.75*ss((a-4.8)/1.7)+.42*ss((a-6.9)/1.9)
        return z+(ns.noise(Vector((x*.02,y*.02,1)))*.9*ss((a-9)/40)+ns.noise(Vector((x*.5,y*.5,4)))*.05*ss((a-4)/2))
    def bare(seed):
        """copac fără frunze: trunchi și patru generații de crengi"""
        r=random.Random(seed); s=Mesh(); bk=simple(f'scoarta{seed}',(.105,.088,.070),(.055,.046,.038),12,.95)
        def cr(p,d,l,q,g):
            e=p; k=3 if g<3 else 2
            for i in range(k):
                d=(d+Vector((r.gauss(0,.10),r.gauss(0,.10),.05+r.gauss(0,.06)))).normalized(); e2=e+d*l/k; s.cyl(e,e2,q*(1-.28*i/k),bk,8 if g<2 else 4,q*(1-.28*(i+1)/k),False); e=e2
                if g<4 and(i or g):
                    for _ in range(2 if g<3 else 3): a=r.uniform(0,6.28); v=(d*.75+Vector((math.cos(a),math.sin(a),.25))*r.uniform(.55,.95)).normalized(); cr(e2,v,l*r.uniform(.50,.72),q*.48,g+1)
            if g<4: cr(e,d,l*.6,q*.6,g+1)
        cr(Vector((0,0,-.3)),Vector((0,0,1)),r.uniform(3.0,3.8),.16,0); return s.obj(f'copac{seed}')
    def tuft(seed,h,n,cols,spread,mats):
        r=random.Random(seed); s=Mesh()
        for i in range(n):
            m=mats[r.choice(cols)]; x,y=r.gauss(0,spread),r.gauss(0,spread); a=r.uniform(0,6.283); hh=h*r.uniform(.55,1.1); le=hh*r.uniform(.10,.65); q0=r.uniform(.0028,.0055)*(1.6 if h>1 else 1); dx,dy=math.cos(a),math.sin(a); vs=[]
            for k in range(5):
                u=k/4; q=q0*(1-u*.88); p=(x+dx*le*u*u,y+dy*le*u*u,hh*(u-.2*u*u*le/hh)); vs.append((s.bm.verts.new((p[0]-dy*q,p[1]+dx*q,p[2])),s.bm.verts.new((p[0]+dy*q,p[1]-dx*q,p[2]))))
            for A,B in zip(vs,vs[1:]): f=s.bm.faces.new((A[0],A[1],B[1],B[0])); f.material_index=s.mi(m); f.smooth=True
            if h>1 and r.random()<.5: s.cyl(p,(p[0]+dx*.06,p[1]+dy*.06,p[2]+.20),.017,mats['spic'],6,.004)
        return s.obj('smoc')
    def frunza(n,c):
        t=NT(n); oi=t.n('ShaderNodeObjectInfo'); q=t.ramp(oi.outputs['Random'],0,1); t.set(t.mix(q,c,tuple(x*.62 for x in c)),.7); tr_=t.n('ShaderNodeBsdfTranslucent'); tr_.inputs[0].default_value=(*[x*1.2 for x in c],1); m=t.n('ShaderNodeMixShader'); m.inputs[0].default_value=.3; t.l(t.b.outputs[0],m.inputs[1]); t.l(tr_.outputs[0],m.inputs[2]); t.l(m.outputs[0],t.out.inputs[0]); return t.m
    if EN in('camp','stuf'):
        GM=dict(orz=frunza('orz',(.105,.145,.050)),orz2=frunza('orz2',(.17,.18,.075)),usc=frunza('usc',(.42,.34,.19)),usc2=frunza('usc2',(.33,.26,.15)),spic=frunza('spic',(.26,.19,.12)))
        def panza(nm,X,Y,mats,sel,h=hz):
            V=[(x,y,h(x,y)) for x in X for y in Y]; m=len(Y); F=[(i*m+j,(i+1)*m+j,(i+1)*m+j+1,i*m+j+1) for i in range(len(X)-1) for j in range(m-1)]; me=D.meshes.new(nm); me.from_pydata(V,[],F); [me.materials.append(q) for q in mats]; o=D.objects.new(nm,me); link(o)
            me.polygons.foreach_set('material_index',[sel((V[f[0]][1]+V[f[2]][1])/2) for f in F]); me.polygons.foreach_set('use_smooth',[True]*len(F)); return o
        t=NT('asfalt'); a=t.noise(.35,8); b=t.noise(60,4,off=2); z_=t.n('ShaderNodeSeparateXYZ'); gm=t.n('ShaderNodeNewGeometry'); t.l(gm.outputs['Position'],z_.inputs[0]); y_=t.math('ABSOLUTE',z_.outputs[1],0); urm=t.ramp(t.math('ABSOLUTE',t.math('SUBTRACT',t.math('ABSOLUTE',t.math('SUBTRACT',y_,1.75),0),.68),0),0,.45); c=t.mix(t.ramp(a,.3,.7),(.098,.096,.092),(.150,.146,.138)); c=t.mix(t.math('MULTIPLY',t.math('SUBTRACT',1,urm),.35),c,(.062,.061,.060)); c=t.mix(t.math('MULTIPLY',t.ramp(b,.55,.75),.5),c,(.22,.21,.195)); t.bump(b,.004,.5); asf=t.set(c,.86)
        gr=simple('acostament',(.24,.20,.15),(.33,.285,.22),9,.95,0,.03); so=simple('sol_orz',(.13,.105,.07),(.19,.15,.10),3,.96,0,.04); ar=simple('aratura',(.085,.062,.044),(.15,.11,.078),2,.97,0,.10,(.25,5,1)); ia=simple('pajiste',(.24,.21,.11),(.33,.28,.16),2.5,.95,0,.04)
        X=sorted({-900+i*20 for i in range(91)}|{round(x0+i*.8,2) for i in range(int((x1-x0)/.8)+1)}); Y=[-700,-450,-300,-220,-160,-120,-95]+[-80+i*1.0 for i in range(70)]+[-10+i*.35 for i in range(58)]+[10.4+i*1.2 for i in range(50)]+[75,95,130,180,260,400,700]
        G=panza('teren',X,Y,[asf,gr,ia,so,ar],lambda y:0 if abs(y)<3.5 else 1 if abs(y)<4.9 else 2 if abs(y)<9.2 else 3 if y<0 else 4)
        s=Mesh(); alb=worn('marcaj',(.62,.61,.57),.52)
        for k in range(int(x0/9)-12,int(x1/9)+12): s.box(k*9,k*9+3,-.06,.06,-.002,.004,alb)
        s.obj('marcaj')
        # vegetația, doar lângă cameră
        cy=[S['cam'](q)[0][1] for q in T]; YC=sum(cy)/len(cy); sol=so
        orz=hidden('orzul',[tuft(i,.17,22,['orz','orz','orz2'],.045,GM) for i in range(4)]); iar=hidden('iarba',[tuft(30+i,.38,34,['usc','usc2','orz2'],.07,GM) for i in range(4)]); stf=hidden('stuful',[tuft(50+i,2.3,46,['usc','usc2'],.16,GM) for i in range(4)])
        def petic(nm,xa,xb,ya,yb,coll,dens,seed,*a):
            if xb<=xa or yb<=ya: return
            o=panza(nm,[xa+(xb-xa)*i/max(2,int((xb-xa)/1.5)) for i in range(max(2,int((xb-xa)/1.5))+1)],[ya+(yb-ya)*i/max(2,int((yb-ya)/.7)) for i in range(max(2,int((yb-ya)/.7))+1)],[sol],lambda y:0,lambda x,y:hz(x,y)-.012); scatter(nm,o,coll,dens,seed,*a)
        sus=max(S['cam'](q)[0][2] for q in T)>8
        petic('orz1',x0,x1,-46,-9.4,orz,16 if sus else 34,3,.8,1.35,.15); petic('orz2',x0-60,x1+60,-85,-46,orz,9,4,1.2,1.9,.15); petic('orz3',x1,x1+70,-46,-9.4,orz,14,5,1.1,1.6,.15); petic('orz4',x0-60,x0,-46,-9.4,orz,12,6,1.1,1.6,.15)
        for sg in(-1,1): petic(f'marg{sg}',x0-40,x1+60,min(sg*4.7,sg*9.3),max(sg*4.7,sg*9.3),iar,7,8+sg,.6,1.3,.2)
        if EN=='stuf':
            petic('stf1',-16,14,-27.2,-22,stf,2.6,21,.75,1.2,.12); petic('stf2',-22,-5.0,-37,-27.2,stf,2.4,22,.75,1.2,.12); petic('stf3',-16,-3,-46,-37,stf,2.0,23,.7,1.1,.12); petic('stf4',3.5,16,-27.4,-24,stf,2.0,24,.7,1.1,.12)
        TT=[bare(i) for i in range(4)]; hidden('copaci_src',TT); r=random.Random(5)
        def cop(x,y,q): o=D.objects.new('copac',TT[r.randrange(4)].data); link(o); o.location=(x,y,hz(x,y)-.1); o.scale=(q,q,q*r.uniform(.9,1.15)); o.rotation_euler=(0,0,r.uniform(0,6.28))
        for k in range(-60,70):
            if r.random()<.8 and not(-14<k*13<10 and S.get('liber')): cop(k*13+r.uniform(-1,1),7.9+r.uniform(-.3,.3),r.uniform(.75,1.05))
            if k%3==0 and abs(k*13)>70: cop(k*13+5,-8.1,r.uniform(.7,1.0))
        for i in range(420): x=r.uniform(-800,800); y=r.uniform(230,330)*(1 if i%2 else -1); cop(x,y,r.uniform(1.0,1.9))
        s=Mesh(); st=simple('stalp_b',(.42,.40,.37),(.30,.29,.27),5,.92,0,.006); fi=simple('fir',(.03,.03,.03),(.05,.05,.05)); PX=[-440+40*k for k in range(23)]
        for x in PX: s.cyl((x,13,-.9),(x,13,8.2),.15,st,14,.10); s.box(x-.05,x+.05,12.3,13.7,7.7,7.8,st)
        for a,b in zip(PX,PX[1:]):
            for d in(-.6,0,.6): s.tube([(a+(b-a)*u/10,13+d,7.85-.9*4*(u/10)*(1-u/10)) for u in range(11)],.008,fi,4)
        s.obj('stalpi')
        # satul din zare
        s=Mesh(); pz=[simple(f'zid{i}',c,tuple(q*.8 for q in c),3,.9) for i,c in enumerate([(.52,.48,.40),(.44,.46,.42),(.55,.53,.50)])]; tg=simple('tigla',(.24,.10,.06),(.17,.07,.045),6,.9)
        for i in range(46):
            x=r.uniform(-420,420); y=r.uniform(170,225); a,b,h=r.uniform(4,6),r.uniform(3.5,5),r.uniform(2.8,3.4); s.box(x-a,x+a,y-b,y+b,-1,h,r.choice(pz)); s.poly([(x-a-.4,h),(x+a+.4,h),(x+a*.55,h+2.4),(x-a*.55,h+2.4)],y-b-.4,y+b+.4,tg)
        s.obj('satul')
    if EN=='lac':
        t=NT('apa'); a=t.noise(.9,7); b=t.noise(.12,5,off=3); t.bump(t.math('ADD',a,t.math('MULTIPLY',b,1.5)),.09,.55); m=t.set((.018,.034,.038),.06); s=Mesh(); s.box(-900,900,-700,95,-1,0,m); s.obj('apa'); so=simple('mal',(.20,.17,.10),(.28,.24,.14),2.5,.95,0,.05); s=Mesh()
        s.box(-900,900,94,600,-1,1.0,so); s.poly([(-900,-.3),(900,-.3),(900,-.29),(-900,-.29)],92,96,so); s.obj('mal'); TT=[bare(i) for i in range(4)]; hidden('copaci_src',TT); r=random.Random(5)
        for i in range(1400): o=D.objects.new('copac',TT[i%4].data); link(o); x=r.uniform(-330,420); o.location=(x,97+abs(r.gauss(0,60)),.8); q=r.uniform(1.1,2.3); o.scale=(q,q,q); o.rotation_euler=(0,0,r.uniform(0,6.28))
        s=Mesh(); s.box(20,60,112,126,1,7.5,simple('zidp',(.60,.57,.50),(.50,.47,.41),3,.9)); s.box(19,61,111,127,7.5,8.0,simple('atic',(.45,.43,.38),(.38,.36,.32))); fe=simple('fer',(.03,.035,.04),(.05,.055,.06),4,.1)
        for k in range(9): s.box(22+k*4.2,24+k*4.2,111.9,112.1,2.6,5.6,fe)
        s.obj('palat')
    if EN=='acop':
        # terasă generică: hidroizolație, parapet de piatră; în jur, orașul în ceață. Clădirea reală nu e redesenată aici
        bt=simple('bitum',(.115,.112,.108),(.18,.175,.165),1.6,.9,0,.012); pt=simple('piatra_p',(.46,.43,.37),(.36,.335,.29),2.5,.88,0,.01); s=Mesh(); s.box(-26,9.0,-13,13,-1,0,bt); s.box(8.4,9.4,-13.6,13.6,-24,.95,pt,.04); s.box(8.2,9.6,-13.8,13.8,.95,1.10,pt,.03); s.box(-26,8.4,12.8,13.8,-24,.95,pt,.04); s.box(-26,8.4,-13.8,-12.8,-24,.95,pt,.04); s.box(-26,8.2,-14,-12.6,.95,1.105,pt,.03); s.box(-26,8.2,12.6,14,.95,1.105,pt,.03)
        for k in range(12): s.box(-25+k*3,-24.96+k*3,-12.8,12.8,0,.006,simple('rost',(.05,.05,.05),(.07,.07,.07)))
        s.box(-22,-13,2,9,0,3.4,pt,.03); s.box(-13.02,-12.96,4.6,5.7,0,2.2,simple('usa',(.05,.045,.04),(.07,.06,.05))); 
        fe=simple('ferestre',(.03,.035,.04),(.06,.065,.07),4,.12)
        for k in range(8):
            for z in(-4.5,-9,-13.5,-18): s.box(9.38,9.44,-12+k*3.2,-10.5+k*3.2,z,z+2.6,fe)
            for z in(-4.5,-9,-13.5,-18): s.box(-24+k*4.2,-22.4+k*4.2,-13.84,-13.78,z,z+2.6,fe)
        s.obj('terasa'); r=random.Random(9); s=Mesh(); zz=[simple(f'bloc{i}',c,tuple(q*.8 for q in c),.5,.9) for i,c in enumerate([(.42,.40,.36),(.50,.47,.41),(.36,.35,.33),(.46,.42,.35)])]; fz=simple('gz',(.05,.06,.07),(.09,.10,.11),2,.2)
        s.box(-900,900,-900,900,-24.2,-24,simple('piata',(.22,.215,.205),(.30,.29,.275),.3,.9))
        for i in range(420):
            x,y=r.uniform(-420,520),r.uniform(-420,420)
            if -60<x<125 and -75<y<75: continue
            a,b,h=r.uniform(8,24),r.uniform(7,14),r.choice((14,17,20,24,28,33)); s.box(x-a,x+a,y-b,y+b,-24,-24+h,r.choice(zz))
            if math.hypot(x,y)<240:
                for z in range(2,int(h)-1,3):
                    for q in range(int(a*2/3)): s.box(x-a+1+q*3,x-a+2.4+q*3,y-b-.05,y-b,-24+z,-24+z+1.5,fz) if y>0 else s.box(x-a+1+q*3,x-a+2.4+q*3,y+b,y+b+.05,-24+z,-24+z+1.5,fz)
                    for q in range(int(b*2/3)): s.box(x-a-.05,x-a,y-b+1+q*3,y-b+2.4+q*3,-24+z,-24+z+1.5,fz)
        s.obj('oras')
    if EN!='studio':
        v=D.materials.new('aer'); v.use_nodes=True; vt=v.node_tree; vt.nodes.clear(); vo=vt.nodes.new('ShaderNodeOutputMaterial'); vs=vt.nodes.new('ShaderNodeVolumeScatter'); vs.inputs['Color'].default_value=(.93,.95,1,1); vs.inputs['Density'].default_value=.0016 if EN!='acop' else .0022; vs.inputs['Anisotropy'].default_value=.5; vt.links.new(vs.outputs[0],vo.inputs[1]); h=Mesh(); h.box(-880,880,-690,690,-26,60,v); h.obj('aer')
    # ---- elicopterul ----
    if 'heli' in S:
        M={}; H.mats(M); he,rt,fn=H.dauphin(M); rt.rotation_mode=fn.rotation_mode='XYZ'
        for o in list(rt.children)+list(fn.children): o.cycles.motion_steps=3
        if S.get('ascuns'):
            for o in he.children_recursive: o.visible_camera=False
        def zbor(t,f):
            x,y,z,ya,pi,ro=S['heli'](t); he.location=(x,y,z); he.rotation_euler=(ro,pi,ya); cheie(he,f,'location','rotation_euler'); q=S.get('rot',1)*36.6; rt.rotation_euler=(0,0,-q*t); fn.rotation_euler=(0,q*4.1*t,0); cheie(rt,f,'rotation_euler'); cheie(fn,f,'rotation_euler')
        mis.append(zbor)
    # ---- Daciile ----
    for i,cc in enumerate(S.get('cars',[])):
        MD=DA.mats_d(cc[0]); far='far' in S; car,RO=DA.dacia(MD,f'car{i}',aprins=1 if far else 0); fn_=cc[1]
        if len(cc)>2:      # girofar pe plafon
            s=Mesh(); ab=simple('girofar',(.02,.05,.42),(.02,.05,.36),5,.12); s.cyl((-1.25,0,1.425),(-1.25,0,1.455),.085,MD['negru'],24); s.cyl((-1.25,0,1.455),(-1.25,0,1.56),.070,ab,24,.055); s.obj('gir',car)
        d_=[0.]
        def masina(t,f,car=car,RO=RO,fn_=fn_):
            x,y,r=fn_(t); z=hz(x,y) if EN in('camp','stuf') else 0; car.location=(x,y,z+(0. if fn_(1)!=fn_(0) else 0)); car.rotation_euler=(.003*math.sin(t*5.3),0,r); cheie(car,f,'location','rotation_euler')
            for q in RO: q.rotation_euler.y=q['sg']*(x-fn_(0)[0])*(1 if abs(r)<1.6 else -1)/DA.RT; cheie(q,f,'rotation_euler')
        mis.append(masina)
        if far:
            LS=[o for o in car.children_recursive if o.type=='LIGHT']; E0=[l.data.energy for l in LS]; EM=[m for m in D.materials if m.use_nodes and any(n.type=='BSDF_PRINCIPLED' and n.inputs['Emission Strength'].default_value>1 for n in m.node_tree.nodes)]; ES=[[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0].inputs['Emission Strength'] for m in EM]; V0=[e.default_value for e in ES]
            def lum(t,f):
                u=S['far'](t)
                for l,e in zip(LS,E0): l.data.energy=e*u; l.data.keyframe_insert('energy',frame=f)
                for e,v_ in zip(ES,V0): e.default_value=v_*u; e.keyframe_insert('default_value',frame=f)
            mis.append(lum)
        if 'acoper' in S:      # stuful adus peste mașină, snop cu snop
            r=random.Random(77); dg=bpy.context.evaluated_depsgraph_get(); SN=[]
            for k in range(560):
                x=r.uniform(-3.45,.85); y=r.uniform(-.86,.86); top=1.43 if -2.35<x<-.85 else mx(.80,1.40,ss((x+3.0)/.65)) if x<-2.35 else mx(1.40,.93,ss((x+.85)/.5)); top=top if abs(y)<.72 else top*.72; o=D.objects.new('snop',stf.objects[k%4].data); link(o); o.parent=car; q=r.uniform(.42,.66); o.scale=(q,q,q); a=r.uniform(0,6.28); o['p']=(x-math.cos(a)*.35,y-math.sin(a)*.35,top+r.uniform(-.02,.07)); o['r']=(0,math.radians(r.uniform(72,92)),a); o['u']=r.random()*.86; o.rotation_mode='XYZ'
                if k>=300:      # snopi sprijiniți de laturi, de la sol
                    q=r.uniform(.44,.66); o.scale=(q,q,q); e=r.random()
                    if e<.40: o['p']=(r.uniform(-3.4,.8),-1.02,-.05); o['r']=(r.uniform(-.34,-.14),r.uniform(-.25,.25),r.uniform(0,.4))
                    elif e<.70: o['p']=(1.02,r.uniform(-.85,.85),-.05); o['r']=(r.uniform(-.2,.2),r.uniform(-.40,-.18),0)
                    else: o['p']=(r.uniform(-3.4,.8),1.02,-.05); o['r']=(r.uniform(.14,.34),r.uniform(-.25,.25),0)
                SN.append(o)
            def snopi(t,f):
                u=S['acoper'](t)
                for o in SN:
                    q=ss((u-o['u'])/.14); p=o['p']; o.location=(p[0]*1.0,p[1]*(1+.35*(1-q)),p[2]+.45*(1-q)); o.rotation_euler=(o['r'][0]+.6*(1-q),o['r'][1]-.5*(1-q),o['r'][2]); o.hide_render=q<.02; cheie(o,f,'location','rotation_euler','hide_render')
            mis.append(snopi)
    # ---- ARO ----
    if 'aro' in S:
        ex=os.environ['PLAN']; import aro3d as AR3; os.environ['PLAN']=ex; AR3.materiale(); AR3.CUL['m']=0; me=AR3.aro('verde'); ro=AR3.roata(); AR3.AR={'verde':me}; AR3.ROA=ro; AR3.STE=AR3.stergator(); ao,AO=AR3.masina('verde',0,0)
        for o in list(sc.collection.objects):
            if o.name.startswith('taietor'): o.hide_render=True
        if S.get('farA'):
            for sg in(-1,1):
                l=D.lights.new('fa','SPOT'); l.energy=900; l.color=(1,.88,.66); l.spot_size=.75; l.spot_blend=.7; l.shadow_soft_size=.08; o=D.objects.new('fa',l); link(o); o.parent=ao; o.location=(.80,sg*.55,.90); o.rotation_euler=(Vector((8,sg*.7,0))-Vector((.8,sg*.55,.9))).to_track_quat('-Z','Y').to_euler()
                s=Mesh(); m=D.materials.new('bec'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.88,.66,1); b.inputs['Emission Strength'].default_value=45; s.cyl((.735,sg*.55,.90),(.75,sg*.55,.90),.085,m,24); s.obj('bec',ao)
        if S.get('farA'):
            for sg in(-1,1):
                s=Mesh(); m=D.materials.new('stopA'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.03,.02,1); b.inputs['Emission Strength'].default_value=9; s.box(-3.315,-3.29,sg*.70-.04,sg*.70+.04,.80,.92,m); s.obj('stopA',ao)
        def aro_(t,f):
            x,y,r=S['aro'](t); ao.location=(x,y,hz(x,y) if EN=='camp' else 0); ao.rotation_euler=(.004*math.sin(t*5),0,r); cheie(ao,f,'location','rotation_euler')
            for q in AO: q.rotation_euler.y=(x-S['aro'](0)[0])/.375; cheie(q,f,'rotation_euler')
        mis.append(aro_)
    # ---- camera ----
    cd=D.cameras.new('cam'); cam=D.objects.new('cam',cd); link(cam); sc.camera=cam; cam.rotation_mode='QUATERNION'; cd.dof.use_dof=True; cd.dof.aperture_fstop=S.get('fs',11); cd.clip_end=2500; last=None
    for f in sorted({g for q in FR for g in(q-1,q,q+1)}):
        t=(f-1)/30; p,tg,le=S['cam'](t); p=Vector(p); tg=Vector(tg); cam.location=p; q=(tg-p).to_track_quat('-Z','Y')
        if last and last.dot(q)<0: q.negate()
        last=q; cam.rotation_quaternion=q; cd.lens=le*(.80 if VERT else 1); cd.dof.focus_distance=(tg-p).length; cheie(cam,f,'location','rotation_quaternion'); cd.dof.keyframe_insert('focus_distance',frame=f); cd.keyframe_insert('lens',frame=f)
        for m in mis: m(max(0,t),f)
    scena.setari(); sc.cycles.adaptive_threshold=float(os.environ.get('SB_PRAG','.03')); sc.cycles.filter_width=float(os.environ.get('SB_FILTRU','1.5')); W_,H_=sc.render.resolution_x,sc.render.resolution_y
    if VERT and W_>H_: sc.render.resolution_x,sc.render.resolution_y=H_,W_
    sc.render.use_motion_blur='blur' in S; sc.render.motion_blur_shutter=S.get('blur',.4); sc.render.fps=30; sc.frame_end=700
    out=os.environ.get('SB_OUT','/tmp/d7/')+pn+'_'; os.makedirs(os.path.dirname(out),exist_ok=True); print('construit',round(time.time()-t0),flush=True)
    for f in FR: sc.frame_set(f); sc.render.filepath=f'{out}{f:04d}'; bpy.ops.render.render(write_still=True); print('gata',f,round(time.time()-t0),flush=True)
