"""USS Maine (1894), construit după planul Bureau of Construction and Repair (blender/planuri/uss_maine_1894.png).
Toate cotele sunt în pixeli de plan; S = pixeli pe metru (318 ft pe linia de plutire = 1870 px). X spre prova, Y spre babord, Z=0 la apă.
import maine; root = maine.build()   |   python3 blender/maine.py <dir>  -> suprapunere peste plan + o vedere"""
import bpy, math, os, sys
S=1870/96.93; CX,CY,WL=1103,1155,660
X=lambda px:(px-CX)/S
Y=lambda py:(CY-py)/S
Z=lambda py:(WL-py)/S
L=lambda px:px/S
M={}
def mat(n,c,rough=.55,metal=0.,emit=0.):
    if n in M: return M[n]
    m=bpy.data.materials.new("maine_"+n); m.use_nodes=True
    b=next(x for x in m.node_tree.nodes if x.type=="BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value=(*c,1); b.inputs["Roughness"].default_value=rough; b.inputs["Metallic"].default_value=metal
    if emit: b.inputs["Emission Color"].default_value=(*c,1); b.inputs["Emission Strength"].default_value=emit
    M[n]=m; return m
def mats():
    M.clear()
    mat("alb",(.78,.77,.72)); mat("rosu",(.22,.035,.025),.8); mat("ocru",(.62,.40,.17)); mat("punte",(.33,.22,.12),.75)
    mat("negru",(.02,.02,.022),.5); mat("otel",(.09,.09,.1),.35,.7); mat("hublou",(1.,.62,.25),emit=6.); mat("lemn",(.42,.28,.14),.6); mat("sfoara",(.12,.1,.08),.9)
ROOT=None
def add(name,v,f,m,smooth=False,parent=None):
    me=bpy.data.meshes.new(name); me.from_pydata(v,[],f); me.validate(); me.update()
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); o.data.materials.append(M[m]); o.parent=parent or ROOT
    if smooth:
        for p in me.polygons: p.use_smooth=True
    return o
def prism(name,poly,z0,z1,m,top=None):
    n=len(poly); v=[(x,y,z0) for x,y in poly]+[(x,y,z1) for x,y in poly]
    a=sum(poly[i][0]*poly[(i+1)%n][1]-poly[(i+1)%n][0]*poly[i][1] for i in range(n))
    q=range(n) if a>0 else range(n-1,-1,-1); q=list(q)
    f=[(q[i],q[(i+1)%n],q[(i+1)%n]+n,q[i]+n) for i in range(n)]
    o=add(name,v,f+[tuple(reversed(q)),tuple(i+n for i in q)],m)
    if top: o.data.materials.append(M[top]); o.data.polygons[-1].material_index=1
    return o
def box(name,x0,x1,y0,y1,z0,z1,m,top=None): return prism(name,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],z0,z1,m,top)
def tube(name,p,q,r,m,r2=None,n=10,cap=True,parent=None):
    from mathutils import Vector as V
    p,q=V(p),V(q); d=(q-p).normalized(); u=d.cross(V((0,0,1)) if abs(d.z)<.9 else V((1,0,0))).normalized(); w=d.cross(u); r2=r if r2 is None else r2
    v=[p+(u*math.cos(t)+w*math.sin(t))*r for t in (2*math.pi*i/n for i in range(n))]+[q+(u*math.cos(t)+w*math.sin(t))*r2 for t in (2*math.pi*i/n for i in range(n))]
    f=[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+([tuple(range(n-1,-1,-1)),tuple(range(n,2*n))] if cap else [])
    return add(name,[tuple(a) for a in v],f,m,n>8,parent)
def lathe(name,cx,cy,prof,m,n=40,sx=1.,sy=1.,parent=None):
    v=[(cx+r*sx*math.cos(2*math.pi*i/n),cy+r*sy*math.sin(2*math.pi*i/n),z) for r,z in prof for i in range(n)]
    f=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(prof)-1) for i in range(n)]
    return add(name,v,f+[tuple(range(n-1,-1,-1)),tuple((len(prof)-1)*n+i for i in range(n))],m,False,parent)
# jumătatea lățimii punții principale, măsurată pe plan (media celor două borduri)
HB=[(168,1),(180,11),(240,50),(300,75),(360,97),(420,113),(480,126),(540,136),(600,144),(660,151),(720,156),(780,160),(840,163),(900,165),(1020,168),(1140,168),(1260,167),(1380,163),(1500,156),(1600,146),(1700,131),(1800,112),(1880,90),(1950,60),(2000,27),(2020,2)]
def lerp(T,x):
    if x<=T[0][0]: return T[0][1]
    for (a,b),(c,d) in zip(T,T[1:]):
        if x<=c: return b+(d-b)*(x-a)/(c-a)
    return T[-1][1]
# prova și pupa pe înălțimi: (y plan, x pupa, x prova, plinătate)
LV=[(585,171,2021,1.),(610,167,2024,1.),(640,166,2032,.995),(660,168,2038,.985),(690,180,2062,.96),(705,192,2073,.93),(725,212,2066,.86),(750,226,2035,.74),(770,230,1975,.55),(781,234,1900,.24)]
def hull():
    n=90; v=[]; f=[]
    for py,a,b,k in LV:
        ring=[]
        for i in range(n+1):
            t=i/n; t=.5-.5*math.cos(math.pi*t); px=a+(b-a)*t; ref=168+(2020-168)*t
            fin=max(0.,1-abs(2*t-1)**(9 if py<700 else 5)*(0 if py<665 else (py-660)/75)); h=lerp(HB,ref)*k*fin
            if i in(0,n): h=.4
            ring.append((X(px),L(h),Z(py)))
        v+=ring+[(x,-y,z) for x,y,z in reversed(ring)]
    N=2*(n+1)
    for r in range(len(LV)-1):
        for i in range(N): f.append((r*N+i,r*N+(i+1)%N,(r+1)*N+(i+1)%N,(r+1)*N+i))
    f.append(tuple(range(N-1,-1,-1))); f.append(tuple((len(LV)-1)*N+i for i in range(N)))
    o=add("coca",v,f,"alb"); 
    for m in ("rosu","punte"): o.data.materials.append(M[m])
    for p in o.data.polygons:
        if p.index<(len(LV)-1)*N:
            p.use_smooth=True
            if p.index//N>=3: p.material_index=1
        elif len(p.vertices)>10: p.material_index=2 if p.center.z>0 else 1
    # ireparabil altfel: normalele spre exterior
    import bmesh; b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free()
def deckhouse(name,pts,py0,py1): return prism(name,[(X(a),Y(b)) for a,b in pts],Z(py0),Z(py1),"alb","punte")
def rail(pts,z,h=1.05,close=False):
    P=[(X(a),Y(b)) for a,b in pts]; P=P+[P[0]] if close else P
    for a,b in zip(P,P[1:]):
        d=math.dist(a,b); n=max(1,round(d/1.6))
        for k in (.5,1.): tube("balustrada",(*a,z+h*k),(*b,z+h*k),.022,"alb",n=5,cap=False)
        for i in range(n+1):
            t=i/n; x,y=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t; tube("stalp",(x,y,z),(x,y,z+h),.025,"alb",n=5,cap=False)
def turret(name,cx,cy,aim):
    e=bpy.data.objects.new(name,None); bpy.context.scene.collection.objects.link(e); e.parent=ROOT; e.location=(X(cx),Y(cy),0); zb=Z(585)
    lathe("barbeta",X(cx),Y(cy),[(L(66),Z(632)),(L(77),Z(600)),(L(80),zb),(L(80),zb+.55)],"alb",48)
    lathe("turela",0,0,[(L(70),zb+.5),(L(70),Z(541)),(L(66),Z(537)),(0.02,Z(535))],"ocru",48,parent=e)
    lathe("cupola",0,0,[(L(13),Z(537)),(L(13),Z(530)),(.02,Z(527))],"ocru",20,parent=e)
    for s in(-1,1):
        y=s*L(18); z=Z(558)
        tube("tun",(L(50)*aim,y,z),(L(92)*aim,y,z),.36,"otel",.33,18,parent=e); tube("tun",(L(92)*aim,y,z),(L(152)*aim,y,z),.29,"otel",.2,18,parent=e)
        tube("gura",(L(152)*aim,y,z),(L(155)*aim,y,z),.23,"otel",.23,18,parent=e)
    return e
def boat(cx,cy,ln,wd,py,rot=0.,m="alb",sup=True):
    n=20; v=[]; f=[]; a=math.radians(rot); z=Z(py); h=1.05*(ln/170)**.5
    for i in range(n+1):
        t=i/n; u=(t-.5)*ln/S; w=wd/S/2*(1-abs(2*t-1)**2.6); sh=.28*(2*t-1)**2
        for k,(yy,zz) in enumerate(((-w,h+sh),(-w*.82,h*.45),(-.03,sh*.6),(.03,sh*.6),(w*.82,h*.45),(w,h+sh),(w*.86,h*.72+sh),(-w*.86,h*.72+sh))):
            v.append((X(cx)+u*math.cos(a)-yy*math.sin(a),Y(cy)+u*math.sin(a)+yy*math.cos(a),z+zz))
    for i in range(n):
        for k in range(8): f.append((i*8+k,i*8+(k+1)%8,(i+1)*8+(k+1)%8,(i+1)*8+k))
    o=add("barca",v,f,m); o.data.materials.append(M["lemn"])
    for p in o.data.polygons:
        if p.index%8==6: p.material_index=1
    for q in((-.3,.3) if sup else ()): box("suport",X(cx)+q*ln/S-.08,X(cx)+q*ln/S+.08,Y(cy)-wd/S*.3,Y(cy)+wd/S*.3,z-.5,z+.1,"alb")
def vent(cx,cy,py0,py1,r=.3):
    x,y=X(cx),Y(cy); tube("aerisire",(x,y,Z(py0)),(x,y,Z(py1)),r,"ocru",n=14); tube("palnie",(x-.1,y,Z(py1)-.05),(x+r*2,y,Z(py1)+r*1.1),r*1.02,"ocru",r*1.75,16)
def mast(cx,foot,arm):
    x=X(cx); P=Z(330)
    tube("catarg",(x,0,Z(foot)),(x,0,P),.42,"ocru",.36,20)
    for s in(-1,1): tube("scara",(x-.35,s*1.,Z(foot)),(x-.05,s*.35,P-.2),.05,"ocru",n=6)
    lathe("gabie",x,0,[(.5,P-.2),(L(26),Z(322)),(L(33),Z(314)),(L(33),Z(296)),(L(30),Z(296)),(L(30),Z(316)),(.02,Z(316))],"ocru",32)
    tube("sageata",(x,0,Z(316)),(x,0,Z(258)),.3,"ocru",.27,16); lathe("proiector",x,0,[(.5,Z(262)),(.5,Z(256)),(.02,Z(254))],"ocru",16)
    tube("sageata2",(x,0,Z(256)),(x,0,Z(120)),.2,"ocru",.14,12); tube("varf",(x,0,Z(120)),(x,0,Z(80)),.1,"ocru",.05,8)
    for s in(-1,1):
        tube("mitraliera",(x+s*.9,s*.4,Z(293)),(x+s*L(43),s*.4,Z(294)),.07,"otel",.05,8)
        for dx in(-1.3,0,1.3): tube("sart",(x+dx-.6,s*L(74),Z(foot)),(x+dx*.2,s*.5,Z(322)),.018,"sfoara",n=4,cap=False)
    tube("ghiu",(x-.3,0,Z(355)),(x-L(156),0,Z(249 if cx<900 else 245)),.12,"ocru",.08,8)
def build():
    global ROOT
    mats(); ROOT=None; r=bpy.data.objects.new("USS_Maine",None); bpy.context.scene.collection.objects.link(r); ROOT=r
    hull()
    # trei suprastructuri, cu golurile turelelor între ele
    poop=[(186,1155),(238,1108),(330,1080),(668,1080),(668,1230),(330,1230),(238,1202)]
    mid=[(905,1078),(1424,1078),(1440,1105),(1440,1205),(1424,1232),(905,1232)]
    fwd=[(1636,1144),(1674,1073),(1846,1073),(1905,1094),(1990,1132),(2013,1155),(1990,1178),(1905,1216),(1846,1237),(1674,1237),(1636,1166)]
    deckhouse("dunet",poop,585,543); deckhouse("centru",mid,585,514); deckhouse("teuga",fwd,585,532)
    deckhouse("pasarela_pupa",[(668,1130),(905,1130),(905,1180),(668,1180)],543,535); deckhouse("pasarela_prova",[(1440,1190),(1640,1190),(1640,1208),(1440,1208)],529,521)
    for a in(700,780,860): box("stalp",X(a)-.1,X(a)+.1,Y(1165),Y(1145),Z(585),Z(543),"alb")
    for a in(1470,1540,1610): box("stalp",X(a)-.1,X(a)+.1,Y(1204),Y(1194),Z(585),Z(529),"alb")
    for a,b in(((720,1155),585),((1560,1140),585)): lathe("luminator",X(a[0]),Y(a[1]),[(.8,Z(b)),(.8,Z(b)+.6),(.02,Z(b)+.95)],"ocru",20)
    rail(poop,Z(543),close=True); rail(fwd,Z(532),close=True); rail([(905,1078),(1424,1078),(1440,1105)],Z(514)); rail([(905,1232),(1424,1232),(1440,1205)],Z(514))
    turret("turela_pupa",827,1052,-1); turret("turela_prova",1511,1256,1)
    # coșurile, ovale ca pe plan
    for a in(1115,1258):
        lathe("cos_baza",X(a),0,[(L(33),Z(514)),(L(33),Z(496)),(L(27),Z(490))],"ocru",40)
        lathe("cos",X(a),0,[(L(26),Z(514)),(L(26),Z(328)),(L(26),Z(326))],"ocru",40)
        for py in(460,390,330): lathe("inel",X(a),0,[(L(26.8),Z(py+2)),(L(27.4),Z(py)),(L(26.8),Z(py-2))],"ocru",40)
        for i in range(12): t=2*math.pi*i/12; tube("tirant",(X(a)+L(25.5)*math.cos(t),L(25.5)*math.sin(t),Z(328)),(X(a)+L(25.5)*math.cos(t),L(25.5)*math.sin(t),Z(311)),.05,"ocru",n=5)
        lathe("capac",X(a),0,[(L(32),Z(312)),(L(31),Z(309)),(L(12),Z(305)),(.02,Z(305))],"ocru",40)
        tube("abur",(X(a)-L(30),0,Z(500)),(X(a)-L(30),0,Z(330)),.14,"ocru",n=10)
    # timoneria și pasarela pe toată lățimea
    deckhouse("blockhaus",[(1335,1100),(1448,1112),(1448,1198),(1335,1210)],514,466); deckhouse("timonerie",[(1328,1128),(1400,1118),(1414,1155),(1400,1192),(1328,1182)],466,443)
    box("ferestre",X(1402),X(1408),Y(1180),Y(1130),Z(461),Z(449),"negru"); box("pasarela",X(1355),X(1380),Y(1320),Y(985),Z(468),Z(464),"alb","punte")
    for y in(985,1320): tube("contravanta",(X(1367),Y(y),Z(466)),(X(1367),Y(1110 if y<1100 else 1200),Z(585)),.08,"alb",n=6)
    rail([(1355,1320),(1355,985),(1380,985),(1380,1320)],Z(464),close=True); rail([(1328,1128),(1400,1118),(1414,1155),(1400,1192),(1328,1182)],Z(443),.95,True)
    mast(577,543,-1); mast(1724,532,-1)
    for a,b in(((577,0,120),(1000,0,470)),((577,0,120),(440,0,543)),((1724,0,112),(1940,0,532)),((1724,0,112),(1600,0,532)),((1724,0,318),(1930,0,532)),((577,0,256),(1724,0,256))):
        tube("cablu",(X(a[0]),0,Z(a[2])),(X(b[0]),0,Z(b[2])),.02,"sfoara",n=4,cap=False)
    # macaraua de bărci
    tube("macara",(X(585),0,Z(340)),(X(765),0,Z(402)),.16,"ocru",.12,10); tube("macara2",(X(595),0,Z(490)),(X(765),0,Z(402)),.16,"ocru",.12,10); tube("palan",(X(768),0,Z(402)),(X(768),0,Z(445)),.05,"sfoara",n=6)
    for a in((335,1115,170,46,522,14),(337,1203,170,46,522,-14),(560,1066,162,42,512,0),(558,1248,162,42,512,0),(765,1122,350,56,497,2),(765,1190,350,56,497,-2),(1048,1103,188,52,492,0),(1046,1206,190,52,492,0),(1245,1098,160,46,492,0),(1266,1206,176,46,492,0)): boat(*a)
    for y in(1122,1190): deckhouse("cabina_salupa",[(700,y-12),(820,y-12),(820,y+12),(700,y+12)],480,464); tube("cos_salupa",(X(788),Y(y),Z(464)),(X(788),Y(y),Z(412)),.17,"ocru",n=12)
    for a,b,c in((262,1100,472),(262,1210,472),(392,1090,472),(392,1220,472),(490,1070,480),(490,1244,480),(632,1070,480),(632,1244,480)):
        s=1 if b<CY else -1; tube("gruie",(X(a),Y(b),Z(543)),(X(a),Y(b),Z(c+12)),.09,"alb",n=8); tube("gruie",(X(a),Y(b),Z(c+12)),(X(a)+.5,Y(b)+s*1.3,Z(c)),.08,"alb",n=8)
    for c in((975,1155,514,462,.32),(1160,1155,514,452,.34),(1200,1130,514,448,.3),(1330,1165,466,400,.32),(455,1155,543,508,.3),(480,1155,543,512,.24),(645,1112,543,512,.28),(1010,1110,514,470,.26)): vent(*c)
    # tunuri de 6 inch în centru și la capete, plus artileria ușoară
    for a,b,dx,dy in((1325,1095,-1,.9),(1046,1206,-1,-.9)): tube("tun6",(X(a),Y(b),Z(522)),(X(a)+dx*2.2,Y(b)+dy*3.6,Z(520)),.2,"otel",.12,14)
    for s in(-1,1):
        tube("tun6",(X(285),s*L(66),Z(566)),(X(225),s*L(60),Z(566)),.2,"otel",.12,14); tube("tun6",(X(1895),s*L(58),Z(556)),(X(1962),s*L(50),Z(556)),.2,"otel",.12,14)
        yb=L(lerp(HB,1765)); tube("ancora",(X(1765),s*(yb-.5),Z(585)+.18),(X(1812),s*(L(lerp(HB,1812))-.5),Z(585)+.18),.16,"negru",n=8); tube("ancora",(X(1757),s*(yb-1.2),Z(585)+.18),(X(1762),s*(yb+.35),Z(585)+.18),.13,"negru",n=8)
        for a,b in((1990,20),(1970,24)): lathe("nara",X(a),s*L(b),[(.42,Z(577)),(.42,Z(566))],"negru",14)
    for a,b,z in((1874,1090,532),(1874,1212,532),(1965,1150,532),(240,1155,520),(433,1092,543),(433,1222,543),(1200,1075,514),(1200,1232,514)):
        tube("afet",(X(a),Y(b),Z(z)),(X(a),Y(b),Z(z)+1.),.16,"otel",.1,10); d=1 if a>1100 else -1; tube("tun_usor",(X(a)-d*.5,Y(b),Z(z)+1.1),(X(a)+d*2.,Y(b),Z(z)+1.15),.07,"otel",.045,10)
    lathe("cabestan",X(1785),0,[(.75,Z(532)),(.5,Z(526)),(.5,Z(516)),(.8,Z(511)),(.02,Z(510))],"otel",20)
    # hublouri: rândul de jos pe bord, cel de sus pe suprastructuri
    low=[249,284,325,367,410,452,517,562,586,634,681,730,775,802,847,894,940,987,1035,1081,1128,1175,1222,1268,1315,1361,1410,1597,1644,1690,1736,1783,1830,1875,1910,1944]
    for a in low:
        for s in(-1,1): h=L(lerp(HB,a)); tube("hublou",(X(a),s*(h-.12),Z(604)),(X(a),s*(h+.03),Z(604)),.17,"hublou",n=14)
    for a,h in [(a,78) for a in(940,1013,1100,1170,1240,1311,1382)]+[(a,75) for a in(391,452,491,543,585,633)]+[(a,82) for a in(1692,1737,1797)]:
        for s in(-1,1): tube("hublou",(X(a),s*(L(h)-.12),Z(552)),(X(a),s*(L(h)+.04),Z(552)),.2,"hublou",n=14)
    for a in(670,900,1645):
        for s in(-1,1): tube("scara",(X(a),s*L(60),Z(543)),(X(a)+1.6,s*L(60),Z(585)),.07,"lemn",n=6)
    # cârma și elicele
    box("carma",X(148),X(214),-.18,.18,Z(781),Z(702),"rosu")
    for s in(-1,1):
        tube("ax",(X(240),s*2.6,Z(738)),(X(430),s*2.2,Z(738)),.22,"otel",n=12)
        for i in range(4): t=math.pi/2*i+.4; tube("pala",(X(236),s*2.6,Z(738)),(X(236),s*2.6+2.2*math.cos(t),Z(738)+2.2*math.sin(t)),.2,"otel",.42,8)
    tube("bat_pupa",(X(182),0,Z(543)),(X(148),0,Z(427)),.07,"ocru",.04,8)
    tube("bompres",(X(2005),0,Z(530)),(X(2073),0,Z(524)),.1,"ocru",.06,8)
    return r
def ortho(path,view,res):
    s=bpy.context.scene; c=bpy.data.cameras.new("c"); c.type="ORTHO"; c.ortho_scale=2374/S; c.clip_end=500; o=bpy.data.objects.new("c",c); s.collection.objects.link(o)
    if view=="lat": o.location=(X(1187),-120,Z(772)); o.rotation_euler=(math.pi/2,0,0)
    else: o.location=(X(1187),Y(772),150)
    s.camera=o; s.render.resolution_x,s.render.resolution_y=res; s.render.filepath=path; bpy.ops.render.render(write_still=True)
def light(sun=3.5,sky=.7):
    s=bpy.context.scene; l=bpy.data.lights.new("s","SUN"); l.energy=sun; l.angle=.03; o=bpy.data.objects.new("s",l); o.rotation_euler=(.75,.25,-.5); s.collection.objects.link(o)
    w=s.world or bpy.data.worlds.new("w"); s.world=w; w.use_nodes=True; b=next(n for n in w.node_tree.nodes if n.type=="BACKGROUND"); b.inputs[0].default_value=(.6,.72,.85,1); b.inputs[1].default_value=sky
if __name__=="__main__":
    out=sys.argv[-1]; os.makedirs(out,exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); build(); light()
    s=bpy.context.scene; s.render.engine="CYCLES"; s.cycles.device="CPU"; s.cycles.samples=16; s.cycles.use_denoising=False; s.render.film_transparent=True
    ortho(out+"/lat.png","lat",(2374,1544)); ortho(out+"/sus.png","sus",(2374,1544))
    s.render.film_transparent=False; s.cycles.samples=40
    import bmesh
    m=bpy.data.materials.new("apa"); m.use_nodes=True; b=next(n for n in m.node_tree.nodes if n.type=="BSDF_PRINCIPLED"); b.inputs["Base Color"].default_value=(.01,.05,.07,1); b.inputs["Roughness"].default_value=.12
    me=bpy.data.meshes.new("apa"); me.from_pydata([(-600,-600,0),(600,-600,0),(600,600,0),(-600,600,0)],[],[(0,1,2,3)]); me.materials.append(m); w=bpy.data.objects.new("apa",me); s.collection.objects.link(w)
    c=bpy.data.cameras.new("p"); c.lens=42; c.clip_end=2000; o=bpy.data.objects.new("p",c); s.collection.objects.link(o); o.location=(78,-62,13)
    from mathutils import Vector as V; o.rotation_euler=(V((4,0,8))-o.location).to_track_quat("-Z","Y").to_euler(); s.camera=o; s.render.resolution_x,s.render.resolution_y=1920,1080; s.render.filepath=out+"/persp.png"; bpy.ops.render.render(write_still=True)
