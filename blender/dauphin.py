"""Aérospatiale SA 365N Dauphin 2. Cote din P. Roesch (Aérospatiale), „Aerodynamic design of the SA 365 N Dauphin 2”, ERF 1980: lungime 11,44 m, înălțime 4,010 m,
lățimea cabinei 2,03 m, stabilizator 3,21 m; rotor 11,93 m, fenestron 1,10 m. Profilul lateral e citit din fotografia „Aerospatiale SA 365N Dauphin 2, Vinair JP5844804” (Wikimedia Commons, 77,3 px/m).
Originea = axul rotorului, la sol; +X înainte. Vopsit alb simplu: schema exactă a aparatului din 22 decembrie 1989 nu e documentată aici."""
import bpy,math
from mathutils import Vector as V, Matrix
from kit import *
from dacia import lin,rot,umfla,fata,loft
MX=3.96
TOP=[(0,.98),(.15,1.10),(.54,1.27),(.84,1.42),(1.2,1.72),(1.62,2.04),(2.0,2.17),(2.4,2.20),(3.4,2.16),(4.8,2.08),(6.0,2.04),(7.4,1.94),(9.3,1.74),(9.9,1.70)]
BOT=[(0,.84),(.12,.72),(.45,.60),(.9,.49),(1.6,.455),(3.0,.45),(4.2,.45),(5.0,.50),(5.8,.60),(6.9,.80),(8.7,1.18),(9.9,1.30)]
WID=[(0,.05),(.12,.22),(.35,.42),(.7,.66),(1.2,.86),(1.8,.98),(2.4,1.015),(4.6,1.015),(5.4,.93),(6.4,.68),(7.4,.46),(8.6,.29),(9.9,.20)]
EXP=[(0,2.),(.6,2.3),(1.6,3.0),(2.4,3.6),(4.8,3.6),(6.0,2.8),(7.4,2.2),(9.9,2.)]
def sec(x): return lin(1,x,TOP),lin(1,x,BOT),lin(1,x,WID),lin(1,x,EXP)
def ys(x,z):
    t,b,w,e=sec(x); c=(t+b)/2; h=(t-b)/2; q=min(.999,abs(z-c)/h); return w*(1-q**e)**(1/e)
def inel(x,n=40):
    t,b,w,e=sec(x); c=(t+b)/2; h=(t-b)/2; P=[]
    for k in range(n):
        a=2*math.pi*k/n; cs,sn=math.cos(a),math.sin(a); P.append((w*math.copysign(abs(cs)**(2/e),cs),c+h*math.copysign(abs(sn)**(2/e),sn)))
    return P
CT=[(2.55,2.16),(2.8,2.33),(3.2,2.62),(3.55,2.90),(3.95,3.13),(4.4,3.18),(4.9,3.14),(5.3,3.02),(5.7,2.72),(6.3,2.38),(7.3,1.98)]
CW=[(2.55,.18),(2.9,.44),(3.4,.64),(4.0,.74),(5.2,.70),(5.7,.56),(6.4,.34),(7.3,.10)]
def capota(x,n=28):
    t=lin(1,x,CT); w=lin(1,x,CW); b=1.90; e=2.6; P=[(w*math.copysign(abs(math.cos(a))**(2/e),math.cos(a)),b+(t-b)*abs(math.sin(a))**(2/e)) for a in(math.pi*k/n for k in range(n+1))]; return P
def mats(M):
    def pl(n,c,r,me=0,sp=None):
        t=NT('h_'+n); M[n]=t.set(c,r,me); return t
    t=NT('h_alb'); f=t.noise(1.6,8); g=t.noise(9,6,off=3); c=t.mix(t.ramp(f,.35,.75),(.80,.80,.78),(.70,.70,.68)); c=t.mix(t.math('MULTIPLY',t.ramp(g,.62,.8),.35),c,(.45,.43,.40)); M['alb']=t.set(c,t.ramp(f,.24,.36))
    pl('hneg',(.016,.016,.018),.4); pl('hgri',(.30,.31,.32),.45,.4); pl('hmet',(.55,.55,.55),.3,.9); pl('pala',(.055,.055,.06),.55); pl('hrosu',(.55,.02,.02),.3)
    t=pl('hgeam',(.012,.017,.020),.05); t.b.inputs['Specular IOR Level'].default_value=.65; M['hanv']=simple('h_anv',(.02,.02,.02),(.05,.048,.045),20,.9); return M
def dauphin(M,name='dauphin',tren=1):
    """întoarce (rădăcina, rotorul, fenestronul)"""
    sc=bpy.context.scene.collection; root=D.objects.new(name,None); sc.objects.link(root); W=lambda x:MX-x
    s=Mesh(); X=[0,.03,.07,.12,.2]+[.3+i*.12 for i in range(81)]; loft(s,[W(x) for x in X if x<=9.9],lambda X_:inel(W(X_)),M['alb']); s.obj('fuselaj',root,30)
    s=Mesh(); loft(s,[W(2.55+i*.1) for i in range(48)],lambda X_:[(a,b) for a,b in capota(W(X_))],M['alb'],(1,1)); s.obj('capota',root,40)
    s=Mesh(); G=M['hgeam']; N=M['hneg']; A=M['alb']
    f=lambda sg,d:(lambda p:(W(p.x),sg*(ys(p.x,p.y)+d),p.y))
    def lat(P,sg,r=.06,m=None,d=.010):
        """un petic lipit pe fuselaj: rețea fină, ca să urmeze curbura"""
        P=rot([V(p) for p in P],r); xs=[p.x for p in P]; zs=[p.y for p in P]; from mathutils.geometry import delaunay_2d_cdt
        pts=list(P); n0=len(P); a,b,c0,c1=min(xs),max(xs),min(zs),max(zs); nx=max(2,int((b-a)/.07)); nz=max(2,int((c1-c0)/.07))
        def ind(q):
            ok=False
            for i in range(n0):
                p,r_=P[i],P[i-1]
                if (p.y>q.y)!=(r_.y>q.y) and q.x<(r_.x-p.x)*(q.y-p.y)/(r_.y-p.y)+p.x: ok=not ok
            return ok
        pts+=[q for q in(V((a+(b-a)*(i+.5)/nx,c0+(c1-c0)*(j+.5)/nz)) for i in range(nx) for j in range(nz)) if ind(q)]
        v,_,F,*_r=delaunay_2d_cdt([V((p.x,p.y)) for p in pts],[],[list(range(n0))],1,1e-5); g=f(sg,d); q=[s.bm.verts.new(g(p)) for p in v]; i=s.mi(m or G)
        for t in F: k=s.bm.faces.new([q[j] for j in(t if sg>0 else t[::-1])]); k.material_index=i; k.smooth=True
    for sg in(-1,1):
        for P in([(1.80,1.22),(2.22,1.22),(2.22,1.93),(1.93,1.93)],[(2.36,1.28),(3.36,1.28),(3.36,1.93),(2.36,1.93)],[(3.58,1.34),(4.28,1.34),(4.28,1.93),(3.58,1.93)]): lat([(P[0][0]-.035,P[0][1]-.035),(P[1][0]+.035,P[1][1]-.035),(P[2][0]+.035,P[2][1]+.03),(P[3][0]-.035,P[3][1]+.03)],sg,.09,N,.006); lat(P,sg,.07)
        lat([(.92,.78),(1.42,.74),(1.62,1.12),(1.02,1.18)],sg,.05); lat([(1.55,.76),(2.10,.76),(2.16,1.10),(1.76,1.12)],sg,.05)      # geamurile de jos ale postului de pilotaj
        lat([(.98,1.30),(1.66,1.24),(1.84,1.90),(1.62,1.93)],sg,.05)      # parbrizul, partea laterală
        for x in(2.29,3.46,4.40): s.tube([(W(x),sg*(ys(x,z)+.002),z) for z in(.56+.13*k for k in range(12))],.006,M['hgri'],6)
        s.tube([(W(x),sg*(ys(x,1.22)+.004),1.22) for x in(2.3+.2*k for k in range(11))],.005,M['hgri'],6)
        s.box(W(3.30),W(3.18),min(sg*1.0,sg*1.04),max(sg*1.0,sg*1.04),1.14,1.17,N,.01); s.box(W(4.22),W(4.10),min(sg*1.0,sg*1.04),max(sg*1.0,sg*1.04),1.14,1.17,N,.01)
        # prizele de aer și evacuarea
        s.cyl((W(3.42),sg*.56,2.60),(W(3.70),sg*.60,2.60),.155,A,24,.17); s.cyl((W(3.415),sg*.56,2.60),(W(3.43),sg*.56,2.60),.125,N,24); s.cyl((W(5.35),sg*.46,2.52),(W(6.02),sg*.52,2.50),.19,M['hgri'],26,.17); s.cyl((W(6.02),sg*.52,2.50),(W(6.03),sg*.52,2.50),.15,N,24)
        # bombeul trenului principal
        s.box(W(5.35),W(4.35),min(sg*.70,sg*1.03),max(sg*.70,sg*1.03),.47,.70,A,.10)
        # derive laterale
        s.poly([(W(9.20),2.02),(W(9.62),2.02),(W(10.05),.98),(W(9.78),.66),(W(9.34),.66),(W(9.50),.98)][::sg],sg*1.60-.018,sg*1.60+.018,A)
        s.cyl((W(1.55),sg*.60,.50),(W(1.55),sg*.60,.47),.05,N,12)
    # parbrizul din față (două panouri) și stâlpul
    def fr(P,m,d):
        q=[]; 
        for x,y in P: t,b,w,ex=sec(x); c=(t+b)/2; h=(t-b)/2; q.append(s.bm.verts.new((W(x)+d*.7,y,c+h*(1-min(.999,abs(y)/w)**ex)**(1/ex)+d)))
        return q
    for sg in(-1,1):
        n=8; R=[]
        for i in range(n+1):
            x=.93+(1.72-.93)*i/n; w=lin(1,x,WID); R.append(fr([(x,sg*(.035+(w*.80-.035)*j/8)) for j in range(9)],G,.010))
        for a,b in zip(R,R[1:]):
            for j in range(8): k=s.bm.faces.new((a[j],a[j+1],b[j+1],b[j])[::sg]); k.material_index=s.mi(G); k.smooth=True
    s.cyl((W(-.0),0,.91),(W(.10),0,.92),.05,N,16,.17)
    # deriva cu fenestron
    s.poly([(W(x),z) for x,z in((9.72,2.38),(10.48,3.92),(10.62,4.01),(11.34,4.01),(10.95,2.36))],-.075,.075,A); s.obj('piese',root,40)
    s=Mesh(); O=[(9.66,2.10),(9.75,2.42),(10.96,2.40),(11.44,1.54),(10.86,.90),(10.0,.84),(9.55,1.22)]; n=72; cx,cz,r=10.37,1.60,.555; out=[]
    for k in range(n):
        a=2*math.pi*k/n; d=V((math.cos(a),math.sin(a))); best=9
        for p,q in zip(O,O[1:]+O[:1]):
            p=V(p)-V((cx,cz)); q=V(q)-V((cx,cz)); e=q-p; den=d.x*e.y-d.y*e.x
            if abs(den)>1e-9:
                t=(p.x*e.y-p.y*e.x)/den; u=(p.x*d.y-p.y*d.x)/den
                if t>0 and -1e-6<=u<=1+1e-6: best=min(best,t)
        out.append((cx+d.x*best,cz+d.y*best))
    ri=[(cx+r*math.cos(2*math.pi*k/n),cz+r*math.sin(2*math.pi*k/n)) for k in range(n)]; i=s.mi(A)
    rings=[]
    for P,y in((out,-.10),([(cx+(a-cx)*.62+(b-cx)*.38,cz+(c-cz)*.62+(d_-cz)*.38) for (a,c),(b,d_) in zip(out,ri)],-.165),(ri,-.15),(ri,.15),([(cx+(a-cx)*.62+(b-cx)*.38,cz+(c-cz)*.62+(d_-cz)*.38) for (a,c),(b,d_) in zip(out,ri)],.165),(out,.10)): rings.append([s.bm.verts.new((W(x),y,z)) for x,z in P])
    for a,b in zip(rings,rings[1:]+rings[:1]):
        for k in range(n): q=s.bm.faces.new((a[k],a[(k+1)%n],b[(k+1)%n],b[k])); q.material_index=i; q.smooth=True
    s.cyl((W(cx),-.09,cz),(W(cx),.05,cz),.15,A,28); [s.cyl((W(cx),.06,cz),(W(cx+.56*math.cos(a)),.06,cz+.56*math.sin(a)),.022,A,10) for a in(math.pi/2+2*math.pi*k/3 for k in range(3))]
    s.box(W(9.72),W(9.18),-1.60,1.60,1.36,1.405,A,.02); s.cyl((W(10.9),0,4.01),(W(10.9),0,4.09),.04,M['hrosu'],14,.02); s.tube([(W(10.2),0,.84),(W(10.6),0,.70),(W(10.95),0,.66)],.014,N,8); s.obj('fenestron_carcasa',root,40)
    # tren
    s=Mesh(); av=M['hanv']; mt=M['hmet']
    for x,ys_,zz in((1.01,(-.11,.11),.62),(4.75,(-.95,.95),.62)):
        for y in ys_: s.torus((W(x),y,.185),.125,.060,av,'Y',36,14); s.cyl((W(x),y-.045,.185),(W(x),y+.045,.185),.105,mt,22)
        if x<2: s.cyl((W(x),0,.185),(W(x)-.05,0,zz),.045,mt,14); s.cyl((W(x),-.11,.185),(W(x),.11,.185),.022,mt,10); s.tube([(W(x),0,.34),(W(x)-.25,0,.52)],.02,mt,8)
        else:
            for y in ys_: s.cyl((W(x),y*.88,.185),(W(x)+.02,y*.86,zz),.05,mt,14); s.cyl((W(x),y*.86,.185),(W(x),y,.185),.026,mt,10); s.tube([(W(x),y*.87,.36),(W(x)-.35,y*.86,.55)],.02,mt,8)
    s.obj('tren',root,40)
    # rotorul principal: Starflex, patru pale de 5,965 m, coardă .385
    rt=D.objects.new(name+'_rotor',None); sc.objects.link(rt); rt.parent=root; rt.location=(0,0,3.42); s=Mesh(); s.cyl((0,0,-.36),(0,0,.02),.11,mt,24); s.cyl((0,0,-.02),(0,0,.10),.24,M['hneg'],28,.20); s.cyl((0,0,.10),(0,0,.15),.13,mt,24,.06)
    for k in range(4):
        a=math.pi/2*k+.35; R=Matrix.Rotation(a,3,'Z'); nr=14; P_=[]
        for j in range(nr+1):
            x=.95+(5.965-.95)*j/nr; ch=.385 if j<nr else .22; z=-.02-.0+.0105*(x-.95)-.0062*(x-.95)**2*.55; tw=math.radians(6-9*j/nr); ring=[]
            for u,h in((-.25,0),(-.20,.028),(0,.040),(.35,.026),(.75,0),(.35,-.014),(0,-.022),(-.20,-.016)): y=u*ch; ring.append(s.bm.verts.new(R@V((x,-(y*math.cos(tw)-h*math.sin(tw)*.9),z+y*math.sin(tw)*-1+h*.9))))
            P_.append(ring)
        i=s.mi(M['pala']); 
        for p,q in zip(P_,P_[1:]):
            for j in range(8): w_=s.bm.faces.new((p[j],p[(j+1)%8],q[(j+1)%8],q[j])); w_.material_index=i; w_.smooth=True
        s.bm.faces.new(P_[-1]).material_index=i; s.bm.faces.new(P_[0][::-1]).material_index=i
        s.cyl(R@V((.10,0,.04)),R@V((.62,0,0)),.07,mt,12,.055); s.cyl(R@V((.55,.05,.01)),R@V((1.10,.05,-.02)),.035,mt,10); s.cyl(R@V((.55,-.05,.01)),R@V((1.10,-.05,-.02)),.035,mt,10); s.cyl(R@V((.60,-.13,-.16)),R@V((.60,.13,.12)),.05,M['hneg'],12)
    s.obj('pale',rt,40)
    fn=D.objects.new(name+'_fen',None); sc.objects.link(fn); fn.parent=root; fn.location=(W(cx),-.02,cz); s=Mesh()
    for k in range(13): a=2*math.pi*k/13; R=Matrix.Rotation(a,3,'Y'); s.box(.13,.54,-.022,.022,-.026,.026,M['hneg'],.006,R@Matrix.Rotation(.5,3,'X'),(0,0,0))
    s.obj('pale_fen',fn,40)
    return root,rt,fn
if __name__=='__main__':
    import sys; reset(); M={}; mats(M); r,rt,fn=dauphin(M); sc=bpy.context.scene
    g=Mesh(); g.box(-60,60,-60,60,-.1,0,simple('sol',(.36,.36,.35),(.30,.30,.29),6,.9)); g.obj('sol')
    w=D.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.62,.72,.86,1); w.node_tree.nodes['Background'].inputs[1].default_value=.8
    l=D.lights.new('s','SUN'); l.energy=3.2; l.angle=.02; o=D.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=(.8,.25,.6)
    cd=D.cameras.new('c'); cam=D.objects.new('c',cd); sc.collection.objects.link(cam); sc.camera=cam; sc.render.engine='CYCLES'; sc.cycles.samples=24; sc.cycles.use_denoising=True; sc.render.resolution_x,sc.render.resolution_y=1280,720; sc.view_settings.view_transform='AgX'
    for n,p,t,f in(('lat',(-1.3,-26,2.2),(-1.3,0,2.0),70),('fata',(9.5,-8.5,2.4),(0,0,1.7),38),('spate',(-14,-7,3.4),(-2.5,0,1.9),40)):
        cam.location=p; cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=(V(t)-V(p)).to_track_quat('-Z','Y'); cd.lens=f; sc.render.filepath=f'/tmp/h_{n}.png'; bpy.ops.render.render(write_still=True)
