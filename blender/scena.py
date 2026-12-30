"""Decorul comun: cale, balast, iarbă, copaci, stâlpi, cer. scena(M, catenara) se cheamă după reset()."""
import bpy,math,random,os,bmesh
import numpy as np
from mathutils import Vector,Matrix
import kit
from kit import *
def scena(M,catenara=False,c0=0,c1=0):
    """c0..c1 = intervalul pe x in care sta camera; detaliul se pune in jurul lui, mereu acelasi pentru aceeasi dala"""
    sc=bpy.context.scene; c0,c1=min(c0,c1),max(c0,c1); T=20.
    aproape=(c0-60,c1+20); departe=(c0-140,c1+40)
    # ---- calea ----
    s=Mesh()
    rail=simple('sina_lat',(.11,.055,.03),(.21,.115,.06),16,.92); top=simple('sina_sus',(.45,.44,.42),(.30,.27,.24),6,.25,1,.001,(.1,4,4)); rtop=simple('sina_ruginita',(.24,.12,.055),(.14,.07,.035),9,.85)
    slp=simple('traversa_beton',(.36,.34,.30),(.22,.205,.18),6,.9); slw=simple('traversa_lemn',(.13,.105,.08),(.07,.055,.042),5,.92,0,.02,(8,.6,8)); fast=simple('prinderi',(.10,.055,.03),(.17,.09,.05),20,.9)
    def track(y0,wood,tp):
        for q in (-1,1):
            y=y0+q*.7525
            s.box(-750,120,y-.036,y+.036,-.045,0,tp,.008); s.box(-750,120,y-.0085,y+.0085,-.14,-.04,rail); s.box(-750,120,y-.07,y+.07,-.172,-.145,rail)
        for i in range(int(departe[0]/.6),int((c1+60)/.6)):
            rnd=random.Random(i*7+int(y0*10)); x=i*.6+rnd.uniform(-.02,.02); a=rnd.uniform(-.012,.012)
            s.box(x-.13,x+.13,y0-1.25,y0+1.25,-.36,-.172,slw if wood else slp,.02,Matrix.Rotation(a,4,'Z'),(x,y0,0))
            if aproape[0]<x<aproape[1]:
                for q in (-1,1):
                    y=y0+q*.7525; s.box(x-.10,x+.10,y-.14,y+.14,-.172,-.158,fast)
                    for w in (-.10,.10): s.cyl((x,y+w,-.16),(x,y+w,-.11),.017,fast,6)
    UN=bool(os.environ.get('UNIC')); DR=os.environ.get('DRUM'); LEMN=bool(os.environ.get('LEMN'))
    track(0,LEMN,top)
    if not UN: track(-4.75,True,rtop)
    D2=(lambda y:np.abs(y)) if UN else (lambda y:np.minimum(np.abs(y),np.abs(y+4.75)+.25))
    s.obj('cale')
    # ---- teren ----
    def ground():
        xs=np.concatenate([np.linspace(-700,-345,60),np.arange(-340,60.1,.5),np.linspace(63,220,40)]); ys=np.concatenate([np.linspace(-160,-27,50),np.linspace(-26,-9,40),np.linspace(-8.8,5,110),np.linspace(5.3,60,60),np.linspace(63,260,50)])
        X,Y=np.meshgrid(xs,ys,indexing='ij'); rng=np.random.default_rng(2)
        n=sum(np.sin(X*f*.7+p)*np.cos(Y*f+q)/f for f,p,q in ((.35,1,2),(.9,3,.5),(2.1,.2,1.7),(4.3,2,4)))*.03
        d=D2(Y); bal=np.clip((3.0-d)/1.2,0,1); Z=-.62+bal*.36+n*(.5+.5*(1-bal))
        Z=np.where(d<1.9,-.262+n*.35,Z)
        V=np.stack([X,Y,Z],-1).reshape(-1,3); ny=len(ys); F=[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(len(xs)-1) for j in range(ny-1)]
        me=D.meshes.new('teren'); me.from_pydata(V.tolist(),[],F); o=D.objects.new('teren',me); sc.collection.objects.link(o)
        yc=np.array([ (V[f[0],1]+V[f[2],1])/2 for f in F]); return o,F,yc,V
    g,F,yc,V=ground()
    soil=simple('pamant',(.19,.145,.095),(.31,.25,.165),3,.96,0,.03); grav=simple('piatra',(.17,.15,.13),(.26,.235,.205),30,.95,0,.03)
    g.data.materials.append(soil); g.data.materials.append(grav)
    db=D2(yc); g.data.polygons.foreach_set('material_index',(db<2.7).astype(int)); g.data.polygons.foreach_set('use_smooth',[True]*len(F))
    F_=np.array(F); V_=V
    def tiles(name,mask,coll,dens,seed,*a,zona=None):
        z0,z1=zona or aproape
        for k in range(math.floor(z0/T),math.floor(z1/T)+1):
            q=np.nonzero(mask&(xc>=k*T)&(xc<(k+1)*T))[0]
            if len(q)==0: continue
            f=F_[q]; u,inv=np.unique(f,return_inverse=True); me=D.meshes.new(name); me.from_pydata(V_[u].tolist(),[],inv.reshape(f.shape).tolist()); o=D.objects.new(f'{name}{k}',me); sc.collection.objects.link(o); me.materials.append(solm); o.location.z=-.004
            scatter(f'{name}{k}',o,coll,dens,seed+(k+40)*101,*a)
    solm=simple('sol_dale',(.2,.17,.12),(.3,.25,.17),5,.95)
    xc=np.array([V[f[0],0] for f in F])
    # pietre
    def rock(seed,col,col2):
        r=random.Random(seed); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=.034)
        for v in bm.verts: v.co*=r.uniform(.65,1.25)
        for v in bm.verts: v.co.z*=.72
        me=D.meshes.new('piatra'); bm.to_mesh(me); bm.free(); me.materials.append(simple(f'p{seed}',col,col2,40,.93,0,.004)); return D.objects.new('piatra',me)
    rocks=hidden('pietre',[rock(i,*c) for i,c in enumerate([((.30,.27,.235),(.20,.175,.15)),((.36,.33,.29),(.24,.21,.18)),((.26,.205,.155),(.17,.125,.09)),((.19,.175,.16),(.12,.108,.10)),((.33,.29,.24),(.21,.17,.13))])])
    near=np.ones(len(xc),bool) if DR is None else np.abs(xc-float(DR))>2.7; far=near
    tiles('balast',(db<2.35)&near&(yc>-7.6)&(yc<3),rocks,900,1,.55,1.25,3.1)
    tiles('balast_rar',(db>=2.35)&(db<3.2)&near&(yc>-9),rocks,130,2,.4,1.0,3.1)
    bf=(yc>-7.6)&(yc<3)
    tiles('balast_dep',(db<2.5)&bf&near,rocks,170,3,1.3,2.4,3.1,zona=(departe[0],aproape[0]-T))
    # iarba
    def tuft(seed,h,n,cols,seedhead=False,spread=.07):
        r=random.Random(seed); s=Mesh()
        ms=[tuftmat(c) for c in cols]
        for i in range(n):
            m=r.choice(ms); x,y=r.gauss(0,spread),r.gauss(0,spread); a=r.uniform(0,6.283); H=h*r.uniform(.5,1.1); le=H*r.uniform(.08,.55); w=r.uniform(.0022,.005)*(1.2 if h>.5 else 1); dx,dy=math.cos(a),math.sin(a); P=[]
            for k in range(5):
                t=k/4; ww=w*(1-t*.88); P.append((x+dx*le*t*t,y+dy*le*t*t,H*(t-.18*t*t*le/H),ww))
            vs=[(s.bm.verts.new((p-dy*q,l+dx*q,z)),s.bm.verts.new((p+dy*q,l-dx*q,z))) for p,l,z,q in P]
            for A,B in zip(vs,vs[1:]): f=s.bm.faces.new((A[0],A[1],B[1],B[0])); f.material_index=s.mi(m); f.smooth=True
            if seedhead and r.random()<.35:
                p=P[-1]; s.cyl((p[0],p[1],p[2]-.10*h),(p[0]+dx*.015,p[1]+dy*.015,p[2]+.03),.006,ms[0],6,.002)
        return s.obj('smoc')
    global _tm; _tm={}
    def tuftmat(c):
        if c in _tm: return _tm[c]
        t=NT('iarba'); oi=t.n('ShaderNodeObjectInfo'); r=t.ramp(oi.outputs['Random'],0,1); t.set(t.mix(r,c,tuple(x*.6 for x in c)),.75); t.b.inputs['Transmission Weight'].default_value=0
        tr=t.n('ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value=(*[x*1.2 for x in c],1); mx=t.n('ShaderNodeMixShader'); mx.inputs[0].default_value=.35; t.l(t.b.outputs[0],mx.inputs[1]); t.l(tr.outputs[0],mx.inputs[2]); t.l(mx.outputs[0],t.out.inputs[0]); _tm[c]=t.m; return t.m
    DRY=[(.44,.34,.155),(.36,.27,.12),(.50,.41,.22)]; GR=[(.115,.155,.04),(.17,.19,.06),(.36,.29,.12)]
    tall=hidden('iarba_inalta',[tuft(i,.75,46,DRY+[GR[1]],True,.10) for i in range(4)]+[tuft(9,.5,50,GR,False,.10)])
    low=hidden('iarba_joasa',[tuft(20+i,.22,34,(DRY if i%2 else GR),False,.05) for i in range(4)])
    tiles('inalta1',(yc>3.2)&(yc<16)&far,tall,9,5,.7,1.35,.12,zona=departe)
    tiles('inalta2',(yc>=16)&(yc<60)&far,tall,2.6,6,1.0,1.8,.12,zona=departe)
    tiles('inalta3',(yc<-7.7)&(yc>-9.5)&near,tall,2.0,7,.45,.9,.12,zona=departe)
    tiles('inalta4',(yc<-9.5)&(yc>-60)&near,tall,2.2,12,.9,1.7,.12,zona=departe)
    tiles('margini',(yc>-9.5)&(yc<3.2)&(db>2.2)&near,tall,1.6,13,.5,1.0,.12,zona=departe)
    tiles('joasa1',(db>2.1)&(yc>-11)&(yc<4)&near,low,11,8,.6,1.4,.2)
    tiles('joasa2',(np.abs(yc+4.75)<1.7)&near&(not UN),low,3.0,9,.6,1.5,.2)
    tiles('joasa3',(np.abs(yc)<1.7)&near,low,.8,10,.5,1.0,.2)
    # copaci in zare: volum din frunze
    def tree(seed):
        r=random.Random(seed); s=Mesh(); lf=[tuftmat((.085,.125,.04)),tuftmat((.12,.155,.05))]; bk=simple(f'scoarta{seed}',(.13,.10,.075),(.07,.055,.04),12,.95)
        H=r.uniform(6,9.5); s.cyl((0,0,-.5),(0,0,H*.55),.16,bk,10,.09); C=[]
        for i in range(16):
            a=r.uniform(0,6.28); q=r.uniform(.3,2.3); z=H*r.uniform(.35,1); q*=1.2-abs(z/H-.6); C.append((math.cos(a)*q,math.sin(a)*q,z)); s.cyl((0,0,z*.55),C[-1],.05,bk,6,.015)
        for i in range(6500):
            cx,cy,cz=r.choice(C); v=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,.8))).normalized()*r.uniform(.5,1.25); p=Vector((cx,cy,cz))+v
            u=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized(); w=u.orthogonal().normalized(); k=r.uniform(.07,.14)
            f=s.bm.faces.new([s.bm.verts.new(p+u*k),s.bm.verts.new(p+w*k*.6),s.bm.verts.new(p-u*k),s.bm.verts.new(p-w*k*.6)]); f.material_index=s.mi(r.choice(lf))
        return s.obj(f'copac{seed}')
    T_=[tree(i) for i in range(4)]; r=random.Random(8); hidden('copaci_src',T_)
    for i in range(75):
        o=D.objects.new('copac',T_[i%4].data); sc.collection.objects.link(o); y=r.uniform(38,88); o.location=(r.uniform(-1,1)*(y*1.1+18),y,-.7); o.rotation_euler=(0,0,r.uniform(0,6.28)); q=r.uniform(.7,1.25); o.scale=(q,q,q)
    for i in range(130):
        o=D.objects.new('copac',T_[i%4].data); sc.collection.objects.link(o)
        if i<70: o.location=(r.uniform(-250,-50),-r.uniform(24,70),-.7)
        else: o.location=(r.uniform(-310,-120),r.uniform(14,90),-.7)
        q=r.uniform(.7,1.3); o.scale=(q,q,q); o.rotation_euler=(0,0,r.uniform(0,6.28))
    for i in range(260):
        o=D.objects.new('copac',T_[i%4].data); sc.collection.objects.link(o); y=r.uniform(26,100)*(1 if i%3 else -1.1); o.location=(r.uniform(-690,-70),y,-.7); q=r.uniform(.7,1.3); o.scale=(q,q,q); o.rotation_euler=(0,0,r.uniform(0,6.28))
    # stalpi de lemn cu lampa si fire de telegraf
    if catenara: fire(M)
    s=Mesh(); bk=simple('stalp_lemn',(.20,.155,.11),(.115,.09,.065),9,.95,0,.006,(8,8,.6))
    em=D.materials.new('bec_em'); em.use_nodes=True; em.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.62,.28,1); em.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=25
    PX=[31-21.5*k for k in range(24)][::-1]
    for x in PX:
        s.cyl((x,9,-.7),(x+.05,9,7.6),.12,bk,14,.085); s.box(x-.6,x+.7,8.94,9.06,7.05,7.17,bk,.01)
        for d in (-.5,-.2,.3,.6): s.cyl((x+d,9,7.17),(x+d,9,7.30),.03,M['white'],10)
        os.environ.get('CAMP') or (s.cyl((x,9,6.5),(x-.1,7.9,6.75),.025,M['steel'],8),s.cyl((x-.1,7.9,6.78),(x-.1,7.9,6.6),.04,M['steel'],14,.20))
    for a,b in zip(PX,PX[1:]):
        for d in (-.5,-.2,.3,.6):
            P=[(a+d+(b-a)*t/12,9,7.30-.55*4*(t/12)*(1-t/12)) for t in range(13)]; s.tube(P,.006,M['steel'],5)
    s.obj('stalpi')
    # sigiliul rupt pe pietris si lada cazuta? nu: doar usa deschisa (fapta e descoperita abia aici)
    # ---- lumina: soare de iulie, ora 15:30 ----
    w=D.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; sky=t.nodes.new('ShaderNodeTexSky')
    sky.sky_type='MULTIPLE_SCATTERING' if 'MULTIPLE_SCATTERING' in sky.bl_rna.properties['sky_type'].enum_items else 'NISHITA'
    sky.sun_elevation=math.radians(float(os.environ.get('SUNEL','46'))); sky.sun_rotation=math.radians(float(os.environ.get('SUNR','215'))); sky.sun_size=math.radians(.8); sky.sun_intensity=.9
    for k,v in (('dust_density',4.0),('aerosol_density',4.0),('air_density',1.2),('altitude',20)):
        if hasattr(sky,k): setattr(sky,k,v)
    bg=t.nodes['Background']; t.links.new(sky.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=float(os.environ.get('SKY','.10'))
    if os.environ.get('NOAPTE'):   # doua noaptea: luna dinspre camera, becuri calde pe stalpi, cer aproape negru
        t.links.remove(bg.inputs[0].links[0]); bg.inputs[0].default_value=(.020,.034,.070,1); bg.inputs[1].default_value=float(os.environ.get('CER_N','.9'))
        l=D.lights.new('luna','SUN'); l.energy=float(os.environ.get('LUNA','1.9')); l.color=(.60,.72,1); l.angle=.02; o=D.objects.new('luna',l); sc.collection.objects.link(o); o.rotation_euler=Vector((-.45,.72,-.62)).to_track_quat('-Z','Y').to_euler()
        for i,x in enumerate(PX if not os.environ.get('CAMP') else []):
            if departe[0]<x<c1+45 and i%2==0:
                l=D.lights.new('bec_stalp','SPOT'); l.energy=1500; l.color=(1,.63,.30); l.spot_size=2.5; l.spot_blend=.6; l.shadow_soft_size=.08; o=D.objects.new('bec_stalp',l); sc.collection.objects.link(o); o.location=(x-.1,7.9,6.55); o.rotation_euler=(-.12,0,0)
                l=D.lights.new('far_triaj','SPOT'); l.energy=5200; l.color=(1,.66,.34); l.spot_size=1.9; l.spot_blend=.8; l.shadow_soft_size=.15; o=D.objects.new('far_triaj',l); sc.collection.objects.link(o); o.location=(x+10,-13,9.5); o.rotation_euler=(Vector((x+10,0,1.6))-o.location).to_track_quat('-Z','Y').to_euler()   # proiectoarele triajului, din spatele camerei
                q=Mesh(); q.cyl((x-.1,7.9,6.61),(x-.1,7.9,6.55),.10,em,16); q.obj('bec_vizibil')
    v=D.materials.new('aer'); v.use_nodes=True; vt=v.node_tree; vt.nodes.clear(); vo=vt.nodes.new('ShaderNodeOutputMaterial'); vs=vt.nodes.new('ShaderNodeVolumeScatter'); vs.inputs['Color'].default_value=(1,.93,.82,1); vs.inputs['Density'].default_value=float(os.environ.get('HAZE','.0009')); vs.inputs['Anisotropy'].default_value=.55; vt.links.new(vs.outputs[0],vo.inputs[1])
    h=Mesh(); h.box(-760,225,-165,265,-3,45,v); h.obj('aer')
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=float(os.environ.get('EXP','0'))

def fire(M):
    """catenara: stalpi de beton la 48 m, consola, fir purtator, fir de contact la 5,5 m"""
    s=Mesh(); bt=simple('stalp_beton',(.42,.40,.36),(.28,.265,.235),5,.92,0,.006,(3,3,.4)); st=M['steel']; iz=simple('izolator',(.10,.035,.02),(.16,.06,.035),30,.3)
    X=[-9+i*48 for i in range(-13,3)]
    for x in X:
        s.cyl((x,3.3,-.8),(x,3.3,8.2),.17,bt,20,.125)
        s.tube([(x,3.15,5.75),(x,1.9,6.35),(x,0,6.95)],.028,st,10); s.tube([(x,3.15,7.0),(x,0,6.95)],.022,st,8); s.tube([(x,1.9,6.35),(x,1.2,5.72),(x,-.2,5.62)],.018,st,8)
        for a,b in (((x,3.12,5.76),(x,2.55,6.04)),((x,3.12,7.0),(x,2.55,6.99))):
            A,B=Vector(a),Vector(b)
            for k in range(6): p=A.lerp(B,(k+.5)/6); q=A.lerp(B,(k+.62)/6); s.cyl(p,q,.075,iz,16)
    for a,b in zip(X,X[1:]):
        n=16; pur=[(a+(b-a)*t/n,0,6.95-.85*4*(t/n)*(1-t/n)) for t in range(n+1)]; s.tube(pur,.0075,st,6)
        for t in range(1,n,2): s.cyl(pur[t],(pur[t][0],0,5.5),.003,st,5)
        s.cyl((a,-.18 if int(a)%2 else .18,5.5),(b,.18 if int(a)%2 else -.18,5.5),.0075,st,6)
    s.obj('catenara')

def setari():
    sc=bpy.context.scene; R=os.environ.get('SB_RES','1280x720').split('x'); sc.render.resolution_x,sc.render.resolution_y=map(int,R)
    sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=int(os.environ.get('SB_SAMPLES','64')); c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.max_bounces=5; c.diffuse_bounces=3; c.transparent_max_bounces=12
    sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=94; sc.frame_end=1; sc.render.use_persistent_data=True
def randeaza(cams):
    setari(); sc=bpy.context.scene
    def cam(name):
        p,q,f=cams[name]; cd=D.cameras.new(name); o=D.objects.new(name,cd); sc.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cd.lens=f; cd.dof.use_dof=True; cd.dof.focus_distance=(Vector(q)-Vector(p)).length; cd.dof.aperture_fstop=8; return o
    out=os.environ.get('SB_OUT','/tmp/vag_')
    for n in os.environ.get('CAMS','larg').split(','):
        sc.camera=cam(n); sc.render.filepath=out+n; bpy.ops.render.render(write_still=True)
