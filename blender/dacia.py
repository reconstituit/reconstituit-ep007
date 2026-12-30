"""Dacia 1310 berlină. Cote: 4,340 x 1,636 x 1,430 m, ampatament 2,440, ecartament 1,312 (auto-data.net, automoli.com, cararac.com).
Profilul e citit din fotografia laterală „Grey Dacia on Świętego Marka street in Kraków (5)” (Wikimedia Commons, 246 px/m), fața și spatele din (3), (4), (1).
Originea = mijlocul punții față, la sol; +X înainte. armat=1: foile de cauciuc și grilajul din raport; sina=1: jenți pentru șină (forma lor e presupusă: raportul spune doar „jenți modificate, cu bandă de cauciuc”)."""
import bpy,bmesh,math,random
from mathutils import Vector as V
from kit import *
AMP=2.44; RT=.286
def lin(t,x,pts):
    pts=sorted(pts)
    if x<=pts[0][0]: return pts[0][1]
    for a,b in zip(pts,pts[1:]):
        if x<=b[0]:
            u=(x-a[0])/(b[0]-a[0])
            if t: u=u*u*(3-2*u)*.45+u*.55
            return a[1]+(b[1]-a[1])*u
    return pts[-1][1]
YC=[(-3.36,.735),(-3.0,.775),(-2.44,.805),(-1.2,.816),(-.3,.808),(.3,.785),(.62,.752),(.745,.725)]
ZS=[(-3.36,.800),(-3.0,.865),(-2.6,.925),(-1.2,.925),(-.36,.925),(.1,.875),(.5,.800),(.745,.750)]
YSI=[(-3.36,.045),(-2.44,.070),(-1.2,.078),(-.36,.078),(.4,.060),(.745,.035)]
ZT=[(-3.36,.825),(-3.0,.905),(-2.75,.965),(-.36,.965),(.1,.915),(.5,.840),(.745,.775)]
ZB=[(-3.36,.42),(-2.9,.33),(-2.3,.30),(-.2,.30),(.45,.33),(.745,.40)]
def yc(x): return lin(1,x,YC)
def ylat(x,z):
    """semilățimea caroseriei la înălțimea z, sub linia geamurilor"""
    y=yc(x); zs=lin(1,x,ZS); zb=lin(1,x,ZB)
    if z>=.66: return y-lin(1,x,YSI)*((z-.66)/max(zs-.66,.01))**1.25
    return y-.075*((.66-z)/(.66-zb))**1.7
def H(x):
    """linia de sus a cabinei"""
    par=.940+(-.33-x)*.835; tav=lin(1,x,[(-2.35,1.375),(-2.0,1.415),(-1.5,1.430),(-1.0,1.408),(-.85,1.385)]); lun=.985+(x+2.80)*.735
    k=.03; m=min(par,tav,lun); s=sum(math.exp(-(q-m)/k) for q in(par,tav,lun)); return m-k*math.log(s)*.8
def w(z): return .738-.150*max(0,(z-.925))/.46
def loft(s,X,inel,m,cap=(1,1)):
    R=[[s.bm.verts.new((x if len(p)<3 else x+p[2],p[0],p[1])) for p in inel(x)] for x in X]; i=s.mi(m); n=len(R[0])
    for a,b in zip(R,R[1:]):
        for k in range(n): f=s.bm.faces.new((a[k],a[(k+1)%n],b[(k+1)%n],b[k])); f.material_index=i; f.smooth=True
    for q,c in((R[0],cap[0]),(R[-1],cap[1])):
        if c: f=s.bm.faces.new(q); f.material_index=i
def r_corp(x):
    zs=lin(1,x,ZS); zb=lin(1,x,ZB); zt=lin(1,x,ZT); P=[(.0,zb),(.55,zb)]; P+=[(ylat(x,z),z) for z in(zb+.012,zb+.05,zb+.12,.52,.60,.642,.655,.664,.678,.72,.76)if z<zs-.012]
    while len(P)<13: P.append((ylat(x,zs-.012*(14-len(P))/3),zs-.012*(14-len(P))/3))
    y=ylat(x,zs); P+=[(y,zs-.004),(y-.008,zs+.006),(y-.025,zs+.013),(y-.10,zs+.013+(zt-zs-.013)*.35),(y*.55,zt-.004),(0,zt)]
    e=lin(0,x,[(-3.36,-1),(-3.1,0),(.55,0),(.745,1)])      # botul și spatele, ușor înclinate
    P=[(a,b,(-.045*(.66-b) if e<0 else .03*(b-.62))*abs(e)) for a,b in P]
    return P+[(-a,b,c) for a,b,c in P[-2:0:-1]]
def r_cab(x):
    h=H(x); z0=.90; cr=lin(1,x,[(-2.75,0),(-2.2,.022),(-1,.022),(-.55,0)]); r=min(.085,max(.004,(h-z0)*.45)); zz=h-cr-r; P=[(0,z0)]+[(w(z0+(zz-z0)*k/6),z0+(zz-z0)*k/6) for k in range(7)]; y=w(zz)
    P+=[(y-r*(1-math.cos(math.radians(a)))*1.05,zz+r*math.sin(math.radians(a))) for a in(15,30,45,60,75,90)]; P+=[(y*.60,h-cr*.35),(y*.3,h-cr*.08),(0,h)]
    return P+[(-a,b) for a,b in P[-2:0:-1]]
def rot(pts,r,n=6):
    """colțuri rotunjite pentru un poligon 2D"""
    P=[V(p) for p in pts]; o=[]
    for i,p in enumerate(P):
        a=(P[i-1]-p); b=(P[(i+1)%len(P)]-p); q=min(r,a.length*.45,b.length*.45); A=p+a.normalized()*q; B=p+b.normalized()*q
        for k in range(n+1): t=k/n; o.append((A*(1-t)+p*t)*(1-t)+(p*(1-t)+B*t)*t)
    return o
def umfla(P,g):
    c=sum(P,V((0,0)))/len(P); return [p+(p-c).normalized()*g for p in P]
def fata(s,P,f,m,flip=False):
    q=[s.bm.verts.new(f(p)) for p in P]; k=s.bm.faces.new(q[::-1] if flip else q); k.material_index=s.mi(m); return k
def mats_d(cul=(.62,.60,.54)):
    M={}
    t=NT('d_vopsea'); f=t.noise(2.2,8); z=t.z(); lo=t.math('MULTIPLY',t.ramp(z,.62,.28),t.ramp(t.noise(6,8,off=4),.25,.7)); c=t.mix(t.ramp(f,.3,.75),cul,tuple(q*.90 for q in cul)); c=t.mix(t.math('MULTIPLY',lo,.7),c,(.17,.13,.085)); M['v']=t.set(c,t.ramp(f,.3,.8,.26,.42)); t.b.inputs['Coat Weight'].default_value=.45; t.b.inputs['Coat Roughness'].default_value=.12
    def pl(n,c,r,me=0): 
        t=NT('d_'+n); M[n]=t.set(c,r,me); return t
    pl('negru',(.018,.018,.019),.55); pl('crom',(.68,.68,.66),.18,1.); pl('jnt',(.42,.42,.40),.42,.6); pl('otel',(.30,.28,.26),.38,.9); pl('numar',(.70,.70,.66),.5); pl('sarma',(.25,.23,.2),.5,.7)
    t=pl('geam',(.010,.014,.015),.045); t.b.inputs['Specular IOR Level'].default_value=.6
    M['cauciuc']=simple('d_cauciuc',(.022,.021,.020),(.045,.043,.040),14,.88,0,.006); M['anv']=simple('d_anv',(.020,.020,.020),(.055,.050,.042),20,.92)
    M['banda']=simple('d_banda',(.10,.045,.028),(.06,.03,.022),25,.9)
    t=pl('far',(.80,.84,.84),.06,.35); M['far_nt']=t
    pl('stop',(.36,.012,.010),.18); pl('chih',(.62,.20,.02),.2); pl('mers',(.7,.7,.68),.2); return M
def roata_drum(M,name='rd'):
    s=Mesh(); n=48
    def inel(P,m):
        i=s.mi(m); R=[[s.bm.verts.new((r*math.cos(2*math.pi*k/n),y,r*math.sin(2*math.pi*k/n))) for k in range(n)] for y,r in P]
        for a,b in zip(R,R[1:]):
            for k in range(n): f=s.bm.faces.new((a[k],a[(k+1)%n],b[(k+1)%n],b[k])); f.material_index=i; f.smooth=True
    inel([(-.070,.175),(-.080,.20),(-.080,.245),(-.070,.275),(-.055,RT),(.055,RT),(.070,.275),(.080,.245),(.080,.20),(.070,.175)],M['anv'])
    inel([(.070,.178),(.058,.172),(.045,.155),(.030,.150),(.026,.135),(.040,.118),(.048,.085),(.045,0.001)],M['jnt']); inel([(-.07,.178),(-.03,.16),(-.03,.001)],M['jnt'])
    for k in range(10): a=2*math.pi*k/10; s.cyl((math.cos(a)*.140,.030,math.sin(a)*.140),(math.cos(a)*.140,.034,math.sin(a)*.140),.013,M['negru'],12)
    for k in range(6): a=2*math.pi*k/6; s.cyl((math.cos(a)*.050,.045,math.sin(a)*.050),(math.cos(a)*.050,.060,math.sin(a)*.050),.010,M['crom'],8)
    s.cyl((0,.045,0),(0,.066,0),.036,M['crom'],20,.028); return s.obj(name)
RS=.250     # raza pe șină
def roata_sina(M,name='rs'):
    """disc de oțel cu buză interioară; banda de cauciuc e suprafața care calcă pe șină. y=0 la mijlocul șinei; +y spre exterior"""
    s=Mesh(); n=56
    def inel(P,m):
        i=s.mi(m); R=[[s.bm.verts.new((r*math.cos(2*math.pi*k/n),y,r*math.sin(2*math.pi*k/n))) for k in range(n)] for y,r in P]
        for a,b in zip(R,R[1:]):
            for k in range(n): f=s.bm.faces.new((a[k],a[(k+1)%n],b[(k+1)%n],b[k])); f.material_index=i; f.smooth=True
    inel([(-.070,.001),(-.070,.262),(-.066,.274),(-.058,.274),(-.052,.262),(-.046,.240),(.050,.240),(.054,.236),(.054,.205),(.030,.190),(.010,.150),(-.010,.090),(.030,.080),(.034,.001)],M['otel'])
    inel([(-.046,.236),(-.046,RS-.004),(-.042,RS),(.046,RS),(.050,RS-.004),(.050,.236)],M['banda'])
    for k in range(6): a=2*math.pi*k/6+.3; s.cyl((math.cos(a)*.055,.03,math.sin(a)*.055),(math.cos(a)*.055,.052,math.sin(a)*.055),.011,M['crom'],6)
    for k in range(6): a=2*math.pi*k/6; s.box(.10,.20,.002,.010,-.012,.012,M['otel'],0,Matrix.Rotation(-a,3,'Y'),(0,0,0))
    return s.obj(name)
def dacia(M,name='dacia',armat=0,sina=0,aprins=0,roti=1):
    root=D.objects.new(name,None); bpy.context.scene.collection.objects.link(root)
    s=Mesh(); X=sorted({round(-3.36+i*.05,3) for i in range(83)}|{-3.36,.745,.72,.735,-3.35,-3.33}); X=[x for x in X if x<=.745]; loft(s,X,r_corp,M['v']); o=s.obj('caros',root,30)
    for x in(0,-AMP):        # pasajele roților
        for sg in(-1,1):
            bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=.342 if x==0 else .335,depth=.46,location=(x,sg*.70,.285),rotation=(math.pi/2,0,0)); c=bpy.context.object; c.name='taie'; md=o.modifiers.new('t','BOOLEAN'); md.object=c; md.operation='DIFFERENCE'; md.solver='EXACT'
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); me=D.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; me.materials.clear(); me.materials.append(M['v']); me.materials.append(M['negru'])
    for p in me.polygons:
        q=p.center; p.material_index=int(.44<abs(q.y)<ylat(q.x,max(.31,min(q.z,.7)))-.012 and min(math.hypot(q.x,q.z-.285),math.hypot(q.x+AMP,q.z-.285))<.344)
    for c in [c for c in D.objects if c.name.startswith('taie')]: D.objects.remove(c)
    s=Mesh(); loft(s,[-2.80+i*.035 for i in range(71)],r_cab,M['v']); s.obj('cabina',root,40)
    s=Mesh(); G=M['geam']; N=M['negru']; v=M['v']
    # aripi: buza pasajelor
    for x,r in((0,.345),(-AMP,.338)):
        for sg in(-1,1):
            P=[(x+r*math.cos(a),.285+r*math.sin(a)) for a in(math.radians(-3+i*186/30) for i in range(31))]; s.tube([(px,sg*(ylat(px,max(pz,.31))-.004),pz) for px,pz in P],.012,v,8)
    # geamuri laterale (x,z) citite din fotografie
    ZG=.955
    def lat(P,sg,r=.03,rama=1):
        P=rot(P,r); f=lambda d:(lambda p:(p.x,sg*(w(p.y)+d),p.y))
        if rama: fata(s,umfla(P,.016),f(.0035),M['crom'],sg>0); fata(s,umfla(P,.008),f(.005),N,sg>0)
        fata(s,P,f(.0065),G,sg>0)
    for sg in(-1,1):
        lat([(-.60,ZG),(-1.355,ZG),(-1.325,1.342),(-1.00,1.338)],sg); lat([(-1.465,ZG),(-2.225,ZG+.01),(-2.055,1.33),(-1.84,1.352),(-1.435,1.345)],sg)
        P=rot([(-2.205,1.325),(-2.245,1.325),(-2.425,1.035),(-2.375,1.035)],.012); fata(s,P,lambda p:(p.x,sg*(w(p.y)+.004),p.y),N,sg>0)      # fanta din stâlpul spate
        L=lambda x,z:(x,sg*(ylat(x,z) if z<.925 else w(z)),z); d=.0015
        for U in([(-.395,.925),(-.385,.66),(-.44,.36)],[(-1.40,1.37),(-1.41,.66),(-1.41,.34)],[(-2.30,.955),(-2.315,.90),(-2.26,.60),(-2.13,.50)],[(-.44,.345),(-1.41,.335),(-2.08,.335)]):
            Q=[]; 
            for a,b in zip(U,U[1:]): Q+=[(a[0]+(b[0]-a[0])*k/8,a[1]+(b[1]-a[1])*k/8) for k in range(8)]
            Q.append(U[-1]); s.tube([(x,sg*((ylat(x,z) if z<.925 else w(z))-.0015),z) for x,z in Q],.0042,N,6)
        for x in(-1.24,-2.17): z=.845; y=ylat(x,z); s.box(x-.10,x+.10,min(sg*(y+.010),sg*(y+.026)),max(sg*(y+.010),sg*(y+.026)),z-.010,z+.010,M['crom'],.006); s.cyl((x-.08,sg*(y-.01),z),(x-.08,sg*(y+.02),z),.013,M['crom'],12); s.cyl((x+.085,sg*(y-.01),z),(x+.085,sg*(y+.024),z),.016,M['crom'],12)
        s.box(-2.10,-.35,min(sg*.60,sg*.752),max(sg*.60,sg*.752),.255,.315,N,.02)      # prag
        s.box(-.66,-.56,min(sg*.775,sg*.905),max(sg*.775,sg*.905),.99,1.075,N,.02); s.cyl((-.62,sg*.72,.97),(-.62,sg*.80,1.01),.011,N,8)      # oglinda
        s.box(-2.98,-2.955,min(sg*.57,sg*.74),max(sg*.57,sg*.74),.14,.38,M['cauciuc'],.006)       # apărători
    # parbriz și lunetă
    def panta(x0,z0,x1,z1,b,t,r,m2=1):
        A=V((x0,0,z0)); B=V((x1,0,z1)); u=(B-A); n=u.cross(V((0,1,0))).normalized(); n=n if n.z>0 else -n; h=u.length; u.normalize(); Q=rot([(-b,0),(b,0),(t,h),(-t,h)],r); f=lambda d:(lambda p:A+V((0,p.x,0))+u*p.y+n*d); fl=x0>x1
        fata(s,umfla(Q,.026),f(.008),N,not fl); fata(s,Q,f(.013),G,not fl); return A,u,n
    A,u,n=panta(-.395,.994,-.800,1.332,.625,.500,.07); panta(-2.715,1.0475,-2.350,1.3157,.590,.470,.07)
    for y0 in(-.42,.10): s.tube([A+V((0,y0,-.012))+n*.03,A+V((0,y0+.40,0))+u*.055+n*.024],.007,N,6); s.cyl(A+V((0,y0,-.035)),A+V((0,y0,-.01))+n*.03,.012,N,10)
    # capota: rosturi, fantele de aer
    zt=lambda x,y:lin(1,x,ZT)-.004*(abs(y)/.45)
    def sus(x,y):
        zs=lin(1,x,ZS); yy=ylat(x,zs); t=lin(1,x,ZT); P=[(0,t),(yy*.55,t-.004),(yy-.10,zs+.013+(t-zs-.013)*.35),(yy-.025,zs+.013),(yy,zs-.004)]; return lin(0,abs(y),P)
    for sg in(-1,1):
        for x0,x1,y0,y1 in((-.27,.735,.655,.612),(-3.345,-2.80,.655,.690)): s.tube([(x0+(x1-x0)*k/20,sg*(y0+(y1-y0)*k/20),sus(x0+(x1-x0)*k/20,y0+(y1-y0)*k/20)-.0005) for k in range(21)],.0045,N,6)
    s.tube([(-.27,-.655+i*.1092,sus(-.27,-.655+i*.1092)-.0005) for i in range(13)],.0045,N,6)
    for i in range(38): y=-.36+i*.0195; s.box(-.355,-.315,y-.006,y+.006,sus(-.335,y)-.006,sus(-.335,y)+.0025,N)
    # fața: grila neagră și patru faruri rotunde
    xf=lambda z:.745+.10*(z-.62)
    s.box(.725,.752,-.690,.690,.565,.735,N,.012)
    for i in range(9): z=.580+i*.0175; s.box(.748,.762,-.385,.385,z,z+.007,N,.002)
    s.box(.756,.766,-.035,.035,.625,.675,M['crom'],.006)
    em=None
    for y in(-.60,-.455,.455,.60):
        s.cyl((.742,y,.650),(.760,y,.650),.071,M['crom'],36); s.cyl((.748,y,.650),(.764,y,.650),.064,M['far'],36,.058)
    # bara față: crom cu colțuri negre, semnalizatoare, număr
    def bara(x,z,sg_,h=.085):
        P=[(-.80,-.13),(-.79,-.035),(-.72,0),(-.35,.012),(0,.016),(.35,.012),(.72,0),(.79,-.035),(.80,-.13)]; i=s.mi(M['crom']); Rr=[]
        for y,dx in P:
            X0=x+sg_*dx; Rr.append([s.bm.verts.new((X0+sg_*a,y,z+b)) for a,b in((-.03,-h/2),(.0,-h/2+.004),(.022,-h/2+.02),(.026,0),(.022,h/2-.02),(0,h/2-.004),(-.03,h/2))])
        for a,b in zip(Rr,Rr[1:]):
            for k in range(6): f=s.bm.faces.new((a[k],a[k+1],b[k+1],b[k])); f.material_index=i; f.smooth=True
        for q in(-1,1): s.box(min(x-sg_*.20,x+sg_*.012),max(x-sg_*.20,x+sg_*.012),min(q*.735,q*.818),max(q*.735,q*.818),z-.052,z+.052,N,.024); s.box(x-sg_*.03-.03,x+sg_*.03+.03,q*.33-.035,q*.33+.035,z-.06,z+.055,N,.015)
    bara(.795,.475,1); bara(-3.455,.475,-1)
    for y in(-.60,.60): s.box(.79,.826,y-.075,y+.075,.440,.472,M['chih'],.005)
    if not armat: s.box(.80,.812,-.235,.235,.345,.445,M['numar'],.003)
    # spatele: banda neagră, stopurile, numărul, lampa
    xr=-3.36
    s.box(xr-.014,xr+.02,-.615,.615,.755,.795,N,.004)
    for sg in(-1,1):
        def st(a,b,z0,z1,m): s.box(xr-.018,xr+.02,min(sg*a,sg*b),max(sg*a,sg*b),z0,z1,m,.006)
        st(.425,.715,.560,.735,N); xr-=.004; st(.438,.560,.652,.725,M['mers']); st(.565,.703,.652,.725,M['chih']); st(.438,.703,.570,.646,M['stop']); xr+=.004
    s.box(xr-.012,xr+.01,-.33,.18,.600,.710,N,.004); 
    s.box(xr-.016,xr+.01,-.315,.165,.610,.700,M['numar'],.003); s.cyl((xr+.01,-.27+.0,.0),(xr+.011,-.27,.001),.001,N,3)
    s.cyl((-2.9,-.45,.27),(-3.40,-.45,.27),.024,M['otel'],16); s.box(-3.0,.45,-.42,.42,.215,.34,N,.02)
    for x in(0,-AMP): s.cyl((x,-.64,RT),(x,.64,RT),.035,N,12)
    s.obj('detalii',root)
    if armat:       # raportul: foi de cauciuc pe laterale până la jumătatea geamurilor; grilaj sub bara față
        s=Mesh(); R=random.Random(313); ru=M['cauciuc']; i0=s.mi(ru)
        for sg in(-1,1):
            for xa,xb in((-.42,-1.395),(-1.415,-2.02),(-2.03,-2.86)):
                nx,nz=16,12; g=[]
                for a in range(nx+1):
                    x=xa+(xb-xa)*a/nx; zj=.345 if x>-2.03 else (.345 if abs(x+AMP)>.36 else .285+math.sqrt(max(0,.36**2-(x+AMP)**2))); zu=1.150 if x>-2.60 else 1.150-(-2.60-x)*.95; g.append([(x,sg*((ylat(x,z) if z<.925 else w(z))+.018+.004*math.sin(x*9+z*13)+(.012*math.sin(z*7) if 0 else 0)),z) for z in(zj+(zu-zj)*b/nz for b in range(nz+1))])
                for off in(0,.012):
                    q=[[s.bm.verts.new((p[0],p[1]+sg*off,p[2])) for p in c] for c in g]
                    for a in range(nx):
                        for b in range(nz): f=s.bm.faces.new((q[a][b],q[a+1][b],q[a+1][b+1],q[a][b+1])); f.material_index=i0; f.smooth=True
                    if off: ext=q
                    else: inn=q
                bd=[(a,0) for a in range(nx)]+[(nx,b) for b in range(nz)]+[(a,nz) for a in range(nx,0,-1)]+[(0,b) for b in range(nz,0,-1)]
                for p,r in zip(bd,bd[1:]+bd[:1]): f=s.bm.faces.new((inn[p[0]][p[1]],inn[r[0]][r[1]],ext[r[0]][r[1]],ext[p[0]][p[1]])); f.material_index=i0
                for a,b in((1,1),(nx-1,1),(1,nz-1),(nx-1,nz-1),(nx//2,nz-1),(nx//2,1)): p=V(g[a][b]); s.cyl(p,p+V((0,sg*.019,0)),.013,M['otel'],8)
        for y in[-.62+i*.0775 for i in range(17)]: s.cyl((.80,y,.43),(.86,y,.10 if sina else .15),.011,M['otel'],8)
        s.cyl((.80,-.66,.43),(.80,.66,.43),.017,M['otel'],10); s.cyl((.86,-.66,.10 if sina else .15),(.86,.66,.10 if sina else .15),.017,M['otel'],10); s.cyl((.83,-.66,.27),(.83,.66,.27),.012,M['otel'],8)
        for y in(-.45,.45): s.cyl((.83,y,.27),(.40,y,.30),.014,M['otel'],8)
        s.obj('armura',root)
    if aprins:
        e=D.materials.new('d_aprins'); e.use_nodes=True; b=e.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.84,.56,1); b.inputs['Emission Strength'].default_value=45; r=D.materials.new('d_poz'); r.use_nodes=True; b=r.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.3,.01,.01,1); b.inputs['Emission Color'].default_value=(1,.03,.02,1); b.inputs['Emission Strength'].default_value=5; q=Mesh()
        for y in(-.60,.60): q.cyl((.7645,y,.650),(.766,y,.650),.055,e,32)
        for y in(-.57,.57): q.box(xr-.024,xr-.020,y-.12,y+.12,.578,.638,r)
        q.obj('lumini',root)
        for y in(-.60,.60): l=D.lights.new('far_d','SPOT'); l.energy=1700*aprins; l.color=(1,.84,.58); l.spot_size=.95; l.spot_blend=.9; l.shadow_soft_size=.06; o=D.objects.new('far_d',l); bpy.context.scene.collection.objects.link(o); o.parent=root; o.location=(.80,y,.650); o.rotation_euler=V((1,0,-.07)).to_track_quat('-Z','Y').to_euler()
    W=[]
    if roti:
        src=roata_sina(M) if sina else roata_drum(M); rr=RS if sina else RT; yy=.7525 if sina else .656
        for x in(0,-AMP):
            for sg in(-1,1):
                a=D.objects.new('ax',None); bpy.context.scene.collection.objects.link(a); a.parent=root; a.location=(x,sg*yy,rr); a.rotation_euler=(0,0,0 if sg>0 else math.pi); q=D.objects.new('roata',src.data); bpy.context.scene.collection.objects.link(q); q.parent=a; q['sg']=sg; W.append(q)
        D.objects.remove(src)
    if sina: root['dz']=RS-RT       # caroseria coboară odată cu raza
    return root,W
