"""ARO 243 și descărcarea lui în Cuba. PLAN=m_aro_chei | m_aro_drum (sufixul _v = vertical)
Cote: 4,035 x 1,775 x 2,015 m, ampatament 2,35 m, ecartament 1,445 m (automobile-catalog.com, ARO 243 din 1975). Fără plan: formele sunt citite din trei fotografii
Wikimedia Commons (ARO_243.jpg din față, OMMMA_2011 din lateral, 1989_ARO_243_grey_rear din spate). Originea = mijlocul punții față, la sol; +X înainte."""
import bpy,math,os,sys,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
PLAN=os.environ.get("PLAN","m_aro_chei"); VERT=PLAN.endswith("_v"); BAZA=PLAN[:-2] if VERT else PLAN; os.environ["PLAN"]="m_racheta"
import maine as K, racheta3d as Q
from mathutils import Vector as V, Matrix, noise
import bmesh
D=bpy.data; R=random.Random(243); nod=Q.nod; ss=Q.ss; mix=Q.mix
CUL={"portocaliu":(.62,.13,.03),"crem":(.66,.58,.40),"verde":(.09,.17,.10),"albastru":(.07,.17,.30),"alb":(.72,.72,.68)}
def leg(o): bpy.context.scene.collection.objects.link(o); return o
def solid(n,side,yf,m,bev=.045,seg=3,taie=()):
    """contur lateral (x,z) extrudat cu lățimea yf(z), muchii rotunjite, tăiat de cilindrii pasajelor de roată"""
    b=bmesh.new(); A=[b.verts.new((x,-yf(z),z)) for x,z in side]; B=[b.verts.new((x,yf(z),z)) for x,z in side]; k=len(side); b.faces.new(A); b.faces.new(B[::-1])
    for i in range(k): j=(i+1)%k; b.faces.new((A[i],B[i],B[j],A[j]))
    bmesh.ops.recalc_face_normals(b,faces=b.faces); bmesh.ops.bevel(b,geom=b.edges[:],offset=bev,segments=seg,affect="EDGES",profile=.6,clamp_overlap=True); me=D.meshes.new(n); b.to_mesh(me); b.free(); me.materials.append(K.M[m]); o=leg(D.objects.new(n,me))
    if taie:
        for x,r,y0,y1 in taie:
            bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=r,depth=y1-y0,location=(x,(y0+y1)/2,.40),rotation=(math.pi/2,0,0)); c=bpy.context.object; md=o.modifiers.new("t","BOOLEAN"); md.object=c; md.operation="DIFFERENCE"; md.solver="EXACT"; c.hide_render=True; c.name="taietor"
        bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); me2=D.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me2
        for c in [c for c in D.objects if c.name.startswith("taietor")]: D.objects.remove(c)
        if not me2.materials: me2.materials.append(K.M[m])
    for p in o.data.polygons: p.use_smooth=True; p.material_index=0
    o.data.set_sharp_from_angle(angle=math.radians(32)); o.parent=K.ROOT; return o
def placa(n,c,m,off,rot=.22,g=0.):
    """geam sau panou cu colțuri rotunde, întins între 4 colțuri; off = distanța față de caroserie, g = cât depășește marginea"""
    c=[V(p) for p in c]; nn=(c[1]-c[0]).cross(c[3]-c[0]).normalized(); w=(c[1]-c[0]).length; h=(c[3]-c[0]).length; P=[]
    for cx,cy,a0 in((1,1,0),(0,1,90),(0,0,180),(1,0,270)):
        r=min(rot*h,.48*w,.48*h)
        for i in range(7):
            a=math.radians(a0+15*i); u=(cx*w+(r if cx==0 else -r)+math.cos(a)*(r+g)); v=(cy*h+(r if cy==0 else -r)+math.sin(a)*(r+g)); u/=w; v/=h; P.append((c[0]*(1-u)+c[1]*u)*(1-v)+(c[3]*(1-u)+c[2]*u)*v+nn*off)
    return K.add(n,[tuple(p) for p in P],[tuple(range(len(P)))],m)
def geam(n,c): placa(n+"_g",c,"garnitura",.006,g=.022); placa(n,c,"geam",.010)
def roata():
    e=Q.sub(Q.gol("roata")); n=40
    def inel(prof,m):
        v=[(r*math.cos(2*math.pi*i/n),y,r*math.sin(2*math.pi*i/n)) for y,r in prof for i in range(n)]; K.add("r",v,[(a*n+i,(a+1)*n+i,(a+1)*n+(i+1)%n,a*n+(i+1)%n) for a in range(len(prof)-1) for i in range(n)],m,True)
    inel([(-.075,.215),(-.092,.24),(-.098,.31),(-.085,.355),(-.06,.375),(.06,.375),(.085,.355),(.098,.31),(.092,.24),(.075,.215)],"cauciuc")
    for s in(-1,1): inel([(s*.076,.218),(s*.062,.205),(s*.03,.19),(s*.022,.12),(s*.055,.095),(s*.058,.0)][::s],"janta"); inel([(s*.055,.055),(s*.085,.05),(s*.088,0)][::s],"crom")
    for i in range(34):
        a=2*math.pi*i/34
        for s in(-1,1): o=K.box("c",-.018,.018,-.034,.034,-.012,.010,"cauciuc"); o.location=(math.cos(a+.05*s)*.374,.045*s,math.sin(a+.05*s)*.374); o.rotation_euler=(0,math.pi/2-a-.05*s,0)
    return Q.uneste(e,"roata")
def aro(cul):
    e=Q.sub(Q.gol("aro")); c="v_"+cul; W=.862
    yl=lambda z:W-.02*max(0,(.75-z)/.2)-.018*max(0,(z-.95)/.22)
    pas=[(x,.475,y0,y1) for x in(0,-2.35) for y0,y1 in((.46,1.3),(-1.3,-.46))]
    solid("jos",[(.56,.60),(.585,1.035),(-.60,1.155),(-3.085,1.155),(-3.10,.60)],yl,c,.04,3,pas)
    yc=lambda z:.832-.115*(z-1.15)
    solid("cabina",[(-.60,1.14),(-1.00,1.885),(-1.20,1.935),(-2.93,1.955),(-3.065,1.14)],yc,c,.055,4)
    solid("tavan",[(-1.62,1.93),(-1.80,2.010),(-2.86,2.015),(-2.95,1.93)],lambda z:.60-.9*max(0,z-1.95),c,.02,2)
    # capota: panou ridicat, fante de aer în față
    solid("capota",[(.50,1.035),(.49,1.072),(-.56,1.180),(-.58,1.13)],lambda z:.60,c,.014,2)
    for i in range(3): K.box("fanta",.30+i*.045,.322+i*.045,-.42,.42,1.075-.004*i,1.098-.004*i,"garnitura")
    # aripi umflate la pasajele roților
    for x in(0,-2.35):
        for s in(-1,1):
            P=[(x+.488*math.cos(a),.40+.488*math.sin(a)) for a in(math.radians(-22+i*224/22) for i in range(23))]; P=[p for p in P if p[1]>.61]
            for p,q in zip(P,P[1:]): K.tube("ar",(p[0],s*(W-.012),p[1]),(q[0],s*(W-.012),q[1]),.026,c,n=8,cap=False)
    # parbriz, geamuri
    z0,z1=1.225,1.825; px=lambda z:-.60-.40*(z-1.14)/.745
    geam("parbriz",[(px(z0),-.70,z0),(px(z0),.70,z0),(px(z1),.655,z1),(px(z1),-.655,z1)])
    for s in(-1,1):
        def lat(n,xa,xb,za,zb,xa2=None,xb2=None):
            q=[(xa,s*yc(za),za),(xb,s*yc(za),za),(xb2 or xb,s*yc(zb),zb),(xa2 or xa,s*yc(zb),zb)]
            if s>0: q=[q[1],q[0],q[3],q[2]]
            geam(n,q)
        lat("usa",-1.60,-.86,1.25,1.80,-1.60,-1.12); lat("spate",-2.78,-1.84,1.32,1.80)
        # ușa, mânerul, oglinda, linia caroseriei
        for x in(-.70,-1.70): K.box("linie",x-.005,x+.005,s*(W-.03),s*(W+.0012),.66,1.13,"garnitura")
        K.box("linie",-1.70,-.70,s*(W-.03),s*(W+.0012),.655,.665,"garnitura"); K.box("maner",-1.62,-1.47,s*W,s*(W+.028),1.035,1.060,"crom")
        K.tube("brat",(-.80,s*.84,1.20),(-.74,s*1.02,1.27),.011,"crom",n=8); o=K.tube("ogl",(-.752,s*1.04,1.33),(-.722,s*1.04,1.33),.082,"garnitura",n=20)
        K.box("prag",-1.86,-.50,s*(W-.10),s*(W-.02),.52,.60,"garnitura")
        # faruri, poziții, lămpi spate
        for r,m,dx in((.108,"crom",0),(.094,"far",.012)): K.tube("far",(.555,s*.585,.895),(.590+dx,s*.585,.895),r,m,n=28)
        K.tube("poz",(.56,s*.70,.755),(.605,s*.70,.755),.038,"chihlimbar",n=16); K.tube("st",(-3.08,s*.70,.90),(-3.125,s*.70,.90),.045,"stop",n=16); K.tube("st",(-3.08,s*.70,.78),(-3.125,s*.70,.78),.040,"chihlimbar",n=16)
        K.box("noroi",-2.93,-2.91,s*.60,s*.86,.32,.60,"garnitura"); K.box("cioc",.60,.70,s*.27-.035,s*.27+.035,.50,.72,"garnitura")
    K.box("masca",.570,.588,-.455,.455,.745,1.005,"garnitura")
    for i in range(13): y=-.42+i*.07; K.box("sipca",.585,.603,y-.017,y+.017,.765,.990,c)
    K.box("bara",.565,.665,-.875,.875,.53,.645,"garnitura"); [K.box("barasp",-3.235,-3.13,min(s*.42,s*.875),max(s*.42,s*.875),.55,.655,"garnitura") for s in(-1,1)]; K.box("numar",.700,.706,-.20,.20,.545,.635,"alb2")
    # spate: ușa, geamul, geamuri de colț
    xs=lambda z:-3.065+.135*(z-1.14)/.815
    geam("luneta",[(xs(1.28),.46,1.28),(xs(1.28),-.46,1.28),(xs(1.82),-.44,1.82),(xs(1.82),.44,1.82)])
    for s in(-1,1): a,b=(.74,.56) if s>0 else(-.56,-.74); geam("colt",[(xs(1.28),a,1.28),(xs(1.28),b,1.28),(xs(1.80),b*.97,1.80),(xs(1.80),a*.97,1.80)])
    for s in(-1,1): K.box("lusa",-3.112,-3.09,s*.50-.005,s*.50+.005,.68,1.14,"garnitura")
    K.tube("rez",(-3.10,.0,.93),(-3.30,0,.93),.355,"cauciuc",n=36); K.tube("rezj",(-3.301,0,.93),(-3.306,0,.93),.20,"janta",n=28)
    geam("alpin",[(-1.640,-.50,1.945),(-1.640,-.04,1.945),(-1.775,-.04,2.000),(-1.775,-.50,2.000)]); geam("alpin",[(-1.640,.04,1.945),(-1.640,.50,1.945),(-1.775,.50,2.000),(-1.775,.04,2.000)])
    K.box("sasiu",-3.0,.5,-.40,.40,.42,.60,"garnitura"); [K.tube("punte",(x,-.68,.375),(x,.68,.375),.05,"garnitura") for x in(0,-2.35)]
    return Q.uneste(e,"aro_"+cul)
def stergator():
    e=Q.sub(Q.gol("st")); K.box("b",-.006,.006,0,.36,.012,.024,"garnitura"); K.box("l",-.010,.010,.10,.47,.004,.014,"garnitura"); return Q.uneste(e,"stergator")
STA=[]; 
def masina(cul,x,y,r=0.,z=0.,st=False):
    o=leg(D.objects.new("m",AR[cul])); o.location=(x,y,z); o.rotation_euler=(0,0,r); RO=[]
    for wx in(0,-2.35):
        for s in(-1,1): w=leg(D.objects.new("w",ROA)); w.parent=o; w.location=(wx,s*.7225,.375); w.rotation_euler=(0,R.uniform(0,6),0); RO.append(w)
    for k,yy in enumerate((-.50,.06)):
        b=leg(D.objects.new("s",STE)); b.parent=o; n=V((.745,0,.40)).normalized(); up=V((-.40,0,.745)).normalized(); B=Matrix((( 0,up.x,n.x),(1,up.y,n.y),(0,up.z,n.z))).to_4x4(); B.translation=V((-.655,yy,1.222))+n*.014; b["b"]=[c for row in B for c in row]; b.matrix_local=B@Matrix.Rotation(math.radians(80),4,"Z"); STA.append((b,B,st,R.uniform(0,1)))
    return o,RO
def materiale():
    Q.materiale()
    for k,c in CUL.items():
        m=K.mat("v_"+k,c,.34); b=next(x for x in m.node_tree.nodes if x.type=="BSDF_PRINCIPLED"); b.inputs["Coat Weight"].default_value=.55; b.inputs["Coat Roughness"].default_value=.12; nt=m.node_tree; g=nod(nt,"ShaderNodeNewGeometry"); n=nod(nt,"ShaderNodeTexNoise"); n.inputs["Scale"].default_value=3.; n.inputs["Detail"].default_value=8; nt.links.new(g.outputs["Position"],n.inputs["Vector"]); r=nod(nt,"ShaderNodeMapRange"); r.inputs[3].default_value=.26; r.inputs[4].default_value=.50; nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs["Roughness"])
        if BAZA=="m_aro_drum":      # praf roșu, mai gros jos
            s=nod(nt,"ShaderNodeSeparateXYZ"); tc=nod(nt,"ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"],s.inputs[0]); mr=nod(nt,"ShaderNodeMapRange"); mr.inputs[1].default_value=1.45; mr.inputs[2].default_value=.55; mr.inputs[4].default_value=.8; nt.links.new(s.outputs[2],mr.inputs[0]); mu=nod(nt,"ShaderNodeMath",operation="MULTIPLY"); nt.links.new(mr.outputs[0],mu.inputs[0]); nt.links.new(n.outputs[0],mu.inputs[1]); mx=nod(nt,"ShaderNodeMixRGB"); mx.inputs[1].default_value=(*c,1); mx.inputs[2].default_value=(.34,.15,.075,1); nt.links.new(mu.outputs[0],mx.inputs[0]); nt.links.new(mx.outputs[0],b.inputs["Base Color"])
    K.mat("garnitura",(.022,.022,.024),.6); K.mat("crom",(.62,.62,.60),.22,.95); K.mat("janta",(.60,.58,.52),.45); K.mat("far",(.75,.78,.78),.08,.3); K.mat("chihlimbar",(.75,.24,.02),.25); K.mat("stop",(.45,.02,.02),.25); K.M["geam"].node_tree.nodes; K.mat("nava",(.035,.06,.10),.5); K.mat("navarosu",(.26,.045,.03),.6); K.mat("galben",(.55,.36,.06),.5); K.mat("chingi",(.30,.26,.20),.8)
def cer(elev,az,tarie,sun,soft,culs):
    sc=bpy.context.scene; w=D.worlds.new("w"); sc.world=w; w.use_nodes=True; t=w.node_tree; sk=t.nodes.new("ShaderNodeTexSky"); sk.sky_type="MULTIPLE_SCATTERING" if "MULTIPLE_SCATTERING" in sk.bl_rna.properties["sky_type"].enum_items else "NISHITA"; sk.sun_elevation=math.radians(elev); sk.sun_rotation=math.radians(az); sk.sun_disc=False; b=next(n for n in t.nodes if n.type=="BACKGROUND"); b.inputs[1].default_value=tarie
    tc=nod(t,"ShaderNodeTexCoord"); mp=nod(t,"ShaderNodeMapping"); mp.name="NM"; mp.inputs["Scale"].default_value=(1,1,3.4); n=nod(t,"ShaderNodeTexNoise"); n.inputs["Scale"].default_value=2.3; n.inputs["Detail"].default_value=12; n.inputs["Roughness"].default_value=.58; t.links.new(tc.outputs["Generated"],mp.inputs[0]); t.links.new(mp.outputs[0],n.inputs["Vector"]); r=nod(t,"ShaderNodeMapRange",interpolation_type="SMOOTHSTEP"); r.inputs[1].default_value=.42 if BAZA=="m_aro_chei" else .52; r.inputs[2].default_value=.72; r.inputs[4].default_value=.92; t.links.new(n.outputs[0],r.inputs[0]); mx=nod(t,"ShaderNodeMixRGB"); mx.inputs[2].default_value=(5.2,5.2,5.3,1) if BAZA=="m_aro_chei" else (6.5,5.9,5.2,1); t.links.new(r.outputs[0],mx.inputs[0]); t.links.new(sk.outputs[0],mx.inputs[1]); t.links.new(mx.outputs[0],b.inputs[0])
    l=D.lights.new("soare","SUN"); l.energy=sun; l.color=culs; l.angle=soft; o=leg(D.objects.new("soare",l)); e,a=math.radians(elev),math.radians(az); o.rotation_euler=V((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e))).to_track_quat("Z","Y").to_euler()
def plan(n,x0,x1,y0,y1,z,m): return K.add(n,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m)
def chei():
    # beton ud: băltoacele sunt zonele netede
    m=K.mat("beton",(.17,.165,.155),.6); nt=m.node_tree; b=next(x for x in nt.nodes if x.type=="BSDF_PRINCIPLED"); g=nod(nt,"ShaderNodeNewGeometry"); n=nod(nt,"ShaderNodeTexNoise"); n.inputs["Scale"].default_value=.16; n.inputs["Detail"].default_value=7; n2=nod(nt,"ShaderNodeTexNoise"); n2.inputs["Scale"].default_value=4.; n2.inputs["Detail"].default_value=9; [nt.links.new(g.outputs["Position"],q.inputs["Vector"]) for q in(n,n2)]
    r=nod(nt,"ShaderNodeMapRange",interpolation_type="SMOOTHSTEP"); r.inputs[1].default_value=.44; r.inputs[2].default_value=.60; r.inputs[3].default_value=.58; r.inputs[4].default_value=.05; nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs["Roughness"]); c=nod(nt,"ShaderNodeValToRGB"); c.color_ramp.elements[0].color=(.085,.082,.078,1); c.color_ramp.elements[1].color=(.23,.22,.20,1); c.color_ramp.elements[0].position=.3; c.color_ramp.elements[1].position=.7; nt.links.new(n2.outputs[0],c.inputs[0]); nt.links.new(c.outputs[0],b.inputs["Base Color"])
    p=nod(nt,"ShaderNodeBump"); p.inputs["Strength"].default_value=.35; p.inputs["Distance"].default_value=.01; nt.links.new(n2.outputs[0],p.inputs["Height"]); nt.links.new(p.outputs[0],b.inputs["Normal"]); plan("chei",-90,160,-70,20,0,"beton"); K.box("muchie",-90,160,19.6,20.2,-3,.30,"beton")
    for x in range(-88,160,8): K.lathe("baba",x,18.6,[(.26,0),(.20,.12),(.17,.42),(.30,.50),(.30,.60),(0,.64)],"garnitura",20)
    a=K.mat("apa",(.012,.035,.04),.07); nt=a.node_tree; b=next(x for x in nt.nodes if x.type=="BSDF_PRINCIPLED"); g=nod(nt,"ShaderNodeNewGeometry"); n=nod(nt,"ShaderNodeTexNoise",noise_dimensions="4D"); n.name="VAL"; n.inputs["Scale"].default_value=.7; n.inputs["Detail"].default_value=6; nt.links.new(g.outputs["Position"],n.inputs["Vector"]); p=nod(nt,"ShaderNodeBump"); p.inputs["Strength"].default_value=.6; p.inputs["Distance"].default_value=.25; nt.links.new(n.outputs[0],p.inputs["Height"]); nt.links.new(p.outputs[0],b.inputs["Normal"]); plan("apa",-1500,1500,20,2500,-2.2,"apa")
    # cargoul: 110 m, nemarcat
    K.ROOT=nv=Q.gol("nava"); nv.location=(18,30.5,0); n=40
    L=[(-4,.80,-52,50,"navarosu"),(-1.2,.97,-54,53,"navarosu"),(-1.19,.97,-54,53,"nava"),(6.4,1.,-55.5,57,"nava")]; v=[]
    for z,k,xa,xb,_ in L:
        for s in(-1,1):
            for i in range(n+1):
                t=i/n if s<0 else 1-i/n; x=xa+(xb-xa)*t; h=8.6*k*min(1,(1-t)/.24*1.0)**.55*min(1,.55+t/.10*.45); v.append((x,s*max(h,.05),z))
    N=2*(n+1); f=[(r*N+i,r*N+(i+1)%N,(r+1)*N+(i+1)%N,(r+1)*N+i) for r in(0,2) for i in range(N)]; o=K.add("coca",v,f+[tuple(3*N+i for i in range(N))],"nava",True); o.data.materials.append(K.M["navarosu"]); [setattr(p,"material_index",1) for p in o.data.polygons if p.index<N]; o.data.set_sharp_from_angle(angle=.6)
    K.box("parapet",-55,30,-8.7,-8.5,6.4,7.5,"nava"); K.box("supr",-52,-37,-7.4,7.4,6.4,16.,"alb2"); K.box("punte",-51,-39,-8.6,8.6,16,18.6,"alb2"); K.box("gp",-38.98,-38.9,-8,8,16.8,18.1,"geam"); K.box("cos",-49,-45,-2,2,18.6,24.5,"galben")
    for z in(8,10.6,13.2): [K.box("hub",x,x+.7,-7.43,-7.38,z,z+.8,"geam") for x in range(-51,-38,2)]
    for x in(-14,14): K.box("gura",x-9,x+9,-5,5,6.4,7.6,"nava")
    for x in(0,): K.tube("catarg",(x,0,6.4),(x,0,27),.75,"galben",.5,20); K.box("cabm",x-1.4,x+1.4,-1.6,1.6,10,12.6,"alb2")
    K.ROOT=None
    B=[K.tube("bigă",(0,0,0),(0,0,1),.34,"galben",.22,16)]; CB=[K.tube("cablu",(0,0,0),(0,0,1),.035,"garnitura",n=8) for _ in range(5)]; CB.append(K.tube("carlig",(0,0,0),(0,0,1),.02,"garnitura",n=8))
    # rândurile de mașini
    C=["crem","verde","portocaliu","albastru","alb"]
    for i in range(26):
        for j in range(7):
            x,y=-22+i*2.75,-1.5-j*6.2
            if -4.2<x<4.2 and j==0 : continue
            masina(C[(i*3+j*2+(i*j)%3)%5],x,y,math.pi/2*-1+R.uniform(-.02,.02),0,st=(j<4))
    sus,_=masina("portocaliu",0,0); K.mat("salopeta",(.05,.08,.13),.85); K.mat("cascad",(.62,.60,.54),.4); om=[Q.om(0,"sus"),Q.om(.35,"tine"),Q.om(0,"jos")]
    for me in om:
        for i,q in enumerate(me.materials):
            if q.name=="maine_uniforma": me.materials[i]=K.M["salopeta"]
            if q.name=="maine_masina": me.materials[i]=K.M["cascad"]
    K.ROOT=None
    for x,y,r,k in((-3.4,8.8,.6,0),(4.2,9.4,2.6,1),(6.4,6.2,2.4,2),(-9,10.5,.2,2)): Q.pune(om[k],x,y,0,r)
    return sus,B[0],CB
def intre(o,a,b): a,b=V(a),V(b); o.location=a; o.rotation_euler=(b-a).to_track_quat("Z","Y").to_euler(); o.scale=(1,1,(b-a).length)
def hz(x,y): return .5*noise.noise(V((x*.03,y*.05,3)))*min(1,max(0,(abs(y)-5)/9))*3+.05*noise.noise(V((x*.45,y*.8,1)))+(.0 if abs(y)<4 else .25*ss((abs(y)-4)/3))
def drum():
    m=K.mat("pamr",(.3,.12,.06),.95); nt=m.node_tree; b=next(x for x in nt.nodes if x.type=="BSDF_PRINCIPLED"); g=nod(nt,"ShaderNodeNewGeometry"); n=nod(nt,"ShaderNodeTexNoise"); n.inputs["Scale"].default_value=1.3; n.inputs["Detail"].default_value=11; nt.links.new(g.outputs["Position"],n.inputs["Vector"]); c=nod(nt,"ShaderNodeValToRGB"); c.color_ramp.elements[0].position=.30; c.color_ramp.elements[1].position=.72; c.color_ramp.elements[0].color=(.20,.062,.028,1); c.color_ramp.elements[1].color=(.44,.20,.10,1); nt.links.new(n.outputs[0],c.inputs[0]); s=nod(nt,"ShaderNodeSeparateXYZ"); nt.links.new(g.outputs["Position"],s.inputs[0]); a=nod(nt,"ShaderNodeMath",operation="ABSOLUTE"); nt.links.new(s.outputs[1],a.inputs[0]); q=nod(nt,"ShaderNodeMath",operation="MULTIPLY_ADD"); q.inputs[1].default_value=5.; nt.links.new(n.outputs[0],q.inputs[0]); nt.links.new(a.outputs[0],q.inputs[2]); r=nod(nt,"ShaderNodeMapRange",interpolation_type="SMOOTHSTEP"); r.inputs[1].default_value=6.2; r.inputs[2].default_value=9.; nt.links.new(q.outputs[0],r.inputs[0]); mx=nod(nt,"ShaderNodeMixRGB"); mx.inputs[2].default_value=(.10,.12,.035,1); nt.links.new(r.outputs[0],mx.inputs[0]); nt.links.new(c.outputs[0],mx.inputs[1]); nt.links.new(mx.outputs[0],b.inputs["Base Color"]); p=nod(nt,"ShaderNodeBump"); p.inputs["Strength"].default_value=.8; p.inputs["Distance"].default_value=.05; n3=nod(nt,"ShaderNodeTexNoise"); n3.inputs["Scale"].default_value=9; n3.inputs["Detail"].default_value=8; nt.links.new(g.outputs["Position"],n3.inputs["Vector"]); nt.links.new(n3.outputs[0],p.inputs["Height"]); nt.links.new(p.outputs[0],b.inputs["Normal"])
    X=[-120+i*.9 for i in range(420)]; Yy=[math.copysign(abs(u)**2.1,u)*190 for u in(j/70-1 for j in range(141))]; K.add("pam",[(x,y,hz(x,y)) for y in Yy for x in X],[(j*420+i,j*420+i+1,(j+1)*420+i+1,(j+1)*420+i) for j in range(140) for i in range(419)],"pamr",True)
    P=[Q.palmier(i) for i in range(5)]; T=[Q.tufa(i,2.4,"frunza2" if i%2 else "frunza") for i in range(5)]; G=[Q.smoc(i) for i in range(6)]; K.ROOT=None
    n=0
    while n<230:
        x,y=R.uniform(-110,250),R.choice((-1,1))*R.uniform(9,120)
        if y<0 and y>-26: continue
        Q.pune(P[n%5],x,y,hz(x,y)-.1,R.uniform(0,6.28),R.uniform(.75,1.15)); n+=1
    n=0
    while n<1500:
        x,y=R.uniform(-115,255),R.choice((-1,1))*(12+abs(R.gauss(0,46)))
        if -30<y<0: continue
        Q.pune(T[n%5],x,y,hz(x,y)-.3,R.uniform(0,6.28),R.uniform(.35,1.5)); n+=1
    for i in range(9000):
        x,y=R.uniform(-60,110),R.choice((-1,1))*(4.6+abs(R.gauss(0,6))); Q.pune(G[i%6],x,y,hz(x,y),R.uniform(0,6.28),R.uniform(.6,1.5))
    m=D.materials.new("praf"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nod(nt,"ShaderNodeOutputMaterial"); pv=nod(nt,"ShaderNodeVolumePrincipled"); pv.inputs["Color"].default_value=(.78,.46,.28,1); pv.inputs["Anisotropy"].default_value=.35; nt.links.new(pv.outputs[0],o.inputs["Volume"]); g=nod(nt,"ShaderNodeNewGeometry"); mp=nod(nt,"ShaderNodeMapping"); mp.name="M"; nt.links.new(g.outputs["Position"],mp.inputs[0]); s=nod(nt,"ShaderNodeSeparateXYZ"); nt.links.new(mp.outputs[0],s.inputs[0])
    n=nod(nt,"ShaderNodeTexNoise",noise_dimensions="4D"); n.name="N"; n.inputs["Scale"].default_value=.85; n.inputs["Detail"].default_value=7; n.inputs["Roughness"].default_value=.6; nt.links.new(g.outputs["Position"],n.inputs["Vector"])
    def ma(op,a,b,c=None):
        q=nod(nt,"ShaderNodeMath",operation=op)
        for i,z in enumerate((a,b,c)):
            if z is None: continue
            if hasattr(z,"links"): nt.links.new(z,q.inputs[i])
            else: q.inputs[i].default_value=z
        return q.outputs[0]
    u=ma("MULTIPLY",s.outputs[0],-1); vf=ma("MULTIPLY_ADD",ma("POWER",ma("MAXIMUM",u,.001),.62),.52,.35)      # raza norului crește în urma mașinii
    d=ma("SQRT",ma("ADD",ma("POWER",ma("DIVIDE",s.outputs[1],ma("ADD",vf,.75)),2),ma("POWER",ma("DIVIDE",ma("SUBTRACT",s.outputs[2],.15),vf),2)),0); k=ma("SUBTRACT",ma("MULTIPLY_ADD",n.outputs[0],-2.1,2.05),d); k=ma("MINIMUM",ma("MAXIMUM",k,0),.8); fr=nod(nt,"ShaderNodeMapRange",interpolation_type="SMOOTHSTEP"); fr.inputs[1].default_value=0; fr.inputs[2].default_value=1.4; nt.links.new(u,fr.inputs[0]); st=nod(nt,"ShaderNodeMapRange"); st.inputs[1].default_value=3; st.inputs[2].default_value=46; st.inputs[3].default_value=1; st.inputs[4].default_value=0; nt.links.new(u,st.inputs[0]); nt.links.new(ma("MULTIPLY",ma("MULTIPLY",ma("MULTIPLY",k,fr.outputs[0]),st.outputs[0]),.85),pv.inputs["Density"])
    bpy.ops.mesh.primitive_cube_add(size=1); b=bpy.context.object; b.name="cutie"; b.scale=(48,16,8); b.data.materials.append(m); return b,m
def main():
    global AR,ROA,STE
    fr=os.environ.get("FR","1"); a,b=(int(v) for v in(fr.split("-") if "-" in fr else(fr,fr))); W,H=(int(v) for v in os.environ.get("SB_RES","1080x1920" if VERT else "1920x1080").split("x"))
    if VERT and W>H: W,H=H,W
    out=os.environ.get("SB_OUT","/tmp/m3/"); os.makedirs(out,exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; materiale(); ROA=roata(); STE=stergator(); AR={k:aro(k) for k in(CUL if BAZA=="m_aro_chei" else("portocaliu",))}; K.ROOT=None
    if BAZA=="m_aro_chei": sus,biga,CB=chei(); cer(34,250,.13,1.5,.22,(1,.95,.88))
    else: cut,praf=drum(); car,RO=masina("portocaliu",0,0); cer(23,150,.15,4.4,.01,(1,.84,.64))
    c=D.cameras.new("c"); co=leg(D.objects.new("c",c)); sc.camera=co; c.clip_end=4000; c.dof.use_dof=True; c.dof.aperture_fstop=5.6
    r=sc.render; r.engine="CYCLES"; y=sc.cycles; y.device="CPU"; y.samples=int(os.environ.get("SB_SAMPLES","44")); y.use_adaptive_sampling=True; y.adaptive_threshold=.03; y.use_denoising=True; y.denoiser="OPENIMAGEDENOISE"; y.max_bounces=5; y.volume_bounces=1; y.sample_clamp_indirect=4; r.use_persistent_data=True; r.resolution_x,r.resolution_y=W,H; r.fps=30; r.image_settings.file_format="JPEG"; r.image_settings.quality=95; sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Medium High Contrast"; sc.view_settings.exposure=.25; r.use_motion_blur=BAZA=="m_aro_drum"; r.motion_blur_shutter=.35
    def stare(t):
        for o,B,on,ph in STA:
            ang=80-(78*(.5-.5*math.cos((t*1.15+ph)*2*math.pi)) if on else 0); o.matrix_local=B@Matrix.Rotation(math.radians(ang),4,"Z")
        sc.world.node_tree.nodes["NM"].inputs["Location"].default_value=(t*.012,0,0)
        if BAZA=="m_aro_chei":
            D.materials["maine_apa"].node_tree.nodes["VAL"].inputs["W"].default_value=t*.35; h=6.2-5.0*ss(t/6.2)+.02*math.sin(t*2); sw=math.radians(2.2*math.sin(t*1.25)); sus.location=(1.2,7.6,h); sus.rotation_euler=(sw*.5,0,math.radians(8+7*math.sin(t*.55))); bpy.context.view_layer.update(); vf=V((18-0,30.5,21.)); cap=V((1.2,7.6,24.)); intre(biga,vf-V((0,0,3)),cap); ca=V((.1,7.6,h+4.6)); M=sus.matrix_world; intre(CB[0],cap,ca)
            for k,(x,s) in enumerate(((.05,-.88),(.05,.88),(-2.45,-.88),(-2.45,.88))): intre(CB[k+1],ca,M@V((x,s,.62)))
            intre(CB[5],V((18,30.5,26.5)),cap)
        else:
            s=13.*t-22; z=lambda x:hz(x,-.72)*.5+hz(x,.72)*.5; zf,zr=z(s),z(s-2.35); car.location=(s,0,zf+.025*math.sin(t*11)); car.rotation_euler=(math.radians(.9*math.sin(t*7.3)),math.atan2(zr-zf,2.35)+math.radians(.6*math.sin(t*9)),math.radians(.8*math.sin(t*1.7)))
            for w in RO: w.rotation_euler=(0,13.*t/.375,0)
            cut.location=(s-2.6-24,0,3.9); praf.node_tree.nodes["M"].inputs["Location"].default_value=(-(s-2.5),0,0); praf.node_tree.nodes["N"].inputs["W"].default_value=t*.55
    for f in range(a,b+1):
        t=(f-1)/30
        if r.use_motion_blur:
            for dt in(-1,0,1):
                stare(t+dt/30); [x.keyframe_insert(p,frame=f+dt) for x in [car]+RO for p in("location","rotation_euler")]
            stare(t)
        else: stare(t)
        if BAZA=="m_aro_chei": u=ss(t/6.4); p=mix((-13.5,-13.2,3.9),(-10.2,-10.6,3.5),u) if not VERT else mix((-7.2,-11.6,3.0),(-5.6,-9.8,2.7),u); to=mix((1.0,6,2.6),(1.6,6,1.5),u) if not VERT else mix((.6,7,4.0),(1.0,7,2.4),u); c.lens=27 if not VERT else 25; fo=(V((1.2,7.6,2))-V(p)).length
        else:
            def cd(t):
                u=ss(t/6.2); s=13.*t-22
                return ((mix((s+7.2,-5.6,.95),(s+1.0,-6.6,1.15),u),(s-1.2,0,.98)) if not VERT else (mix((s+7.6,-5.0,.85),(s+2.2,-6.6,1.0),u),(s-1.0,0,1.35)))
            c.lens=32 if not VERT else 27
            for dt in(-1,0,1):
                p,to=cd(t+dt/30); co.location=p; co.rotation_euler=(V(to)-V(p)).to_track_quat("-Z","Y").to_euler(); co.keyframe_insert("location",frame=f+dt); co.keyframe_insert("rotation_euler",frame=f+dt)
            p,to=cd(t); fo=(V(to)-V(p)).length
        co.location=p; co.rotation_euler=(V(to)-V(p)).to_track_quat("-Z","Y").to_euler(); c.dof.focus_distance=fo
        if r.use_motion_blur: co.keyframe_insert("location",frame=f); co.keyframe_insert("rotation_euler",frame=f)
        sc.frame_set(f); r.filepath=f"{out}/{PLAN}_{f:04d}.jpg"; bpy.ops.render.render(write_still=True)
if __name__=="__main__": main()
