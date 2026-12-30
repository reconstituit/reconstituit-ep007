"""Poziția de lansare R-12, Cuba, octombrie 1962. PLAN=m_racheta (racheta se ridică pe rampă) | m_poiana (vedere din U-2, norii se dau la o parte)
Cote: R-12 = 22,1 m cu tot cu focos, corpul 18,4 m, diametru 1,65 m, deschiderea stabilizatoarelor 2,94 m (FAS, Wikipedia). Profilul cozii, remorca și brațul
8U210 = măsurate pe fotografiile oficiale din inventarul INF (nuke.fas.org/guide/russia/theater), la scara corpului rachetei."""
import bpy,math,os,sys,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import maine as K
from mathutils import Vector as V, noise
D=bpy.data; PLAN=os.environ.get("PLAN","m_racheta"); R=random.Random(1962)
ss=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x))); mix=lambda a,b,t:tuple(p+(q-p)*t for p,q in zip(a,b))
def nod(nt,k,**a):
    n=nt.nodes.new(k)
    for i,j in a.items(): setattr(n,i,j)
    return n
def var(n,c1,c2,sc,rough=.9,bump=0.,bs=None):
    """material cu două culori amestecate de zgomot, ca nimic să nu fie uniform"""
    m=K.mat(n,c1,rough); nt=m.node_tree; b=next(x for x in nt.nodes if x.type=="BSDF_PRINCIPLED"); g=nod(nt,"ShaderNodeNewGeometry"); t=nod(nt,"ShaderNodeTexNoise"); t.inputs["Scale"].default_value=sc; t.inputs["Detail"].default_value=8; nt.links.new(g.outputs["Position"],t.inputs["Vector"]); r=nod(nt,"ShaderNodeValToRGB"); r.color_ramp.elements[0].position=.36; r.color_ramp.elements[1].position=.66; r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*c2,1); nt.links.new(t.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs["Base Color"])
    if bump:
        q=nod(nt,"ShaderNodeTexNoise"); q.inputs["Scale"].default_value=bs or sc*6; q.inputs["Detail"].default_value=6; nt.links.new(g.outputs["Position"],q.inputs["Vector"]); p=nod(nt,"ShaderNodeBump"); p.inputs["Strength"].default_value=.7; p.inputs["Distance"].default_value=bump; nt.links.new(q.outputs[0],p.inputs["Height"]); nt.links.new(p.outputs[0],b.inputs["Normal"])
    return m
def gol(n,p=None):
    e=D.objects.new(n,None); bpy.context.scene.collection.objects.link(e); e.parent=p; return e
def sub(e):
    K.ROOT=e; return e
def obj(name,v,f,m,smooth=True): return K.add(name,v,f,m,smooth)
def uneste(e,nume):
    """toate piesele unui gol devin un singur mesh, bun de instanțiat"""
    import bmesh
    bpy.context.view_layer.update(); b=bmesh.new(); ms=[]
    for o in [o for o in e.children_recursive if o.type=="MESH"]:
        me=o.data.copy(); me.transform(e.matrix_world.inverted()@o.matrix_world); mp=[]
        for m in me.materials:
            if m not in ms: ms.append(m)
            mp.append(ms.index(m))
        n0=len(b.faces); b.from_mesh(me); b.faces.ensure_lookup_table()
        for f in b.faces[n0:]: f.material_index=mp[f.material_index] if mp else 0
        D.objects.remove(o); D.meshes.remove(me)
    me=D.meshes.new(nume); b.to_mesh(me); b.free(); [me.materials.append(m) for m in ms]; D.objects.remove(e); return me
def pune(me,x,y,z=0,r=0,s=1.):
    o=D.objects.new(me.name,me); bpy.context.scene.collection.objects.link(o); o.location=(x,y,z); o.rotation_euler=(0,0,r); o.scale=(s,s,s); return o
def materiale():
    K.mats(); var("racheta",(.115,.135,.075),(.15,.165,.095),.9,.42); var("masina",(.055,.068,.036),(.085,.095,.05),1.4,.55); K.mat("cauciuc",(.018,.018,.018),.85); K.mat("geam",(.03,.05,.06),.08); K.mat("metal",(.32,.32,.31),.35,.9); K.mat("duza",(.05,.045,.04),.5,.7)
    var("prelata",(.085,.095,.05),(.13,.135,.075),2.2,.95,.03,9); var("cort",(.16,.16,.095),(.22,.21,.13),1.2,.95,.03,6); K.mat("uniforma",(.12,.13,.065),.9); K.mat("piele",(.42,.27,.18),.7); K.mat("bocanc",(.03,.025,.02),.7)
    var("trunchi",(.36,.34,.30),(.24,.22,.18),1.3,.9,.03,8); var("frunza",(.05,.11,.025),(.09,.16,.035),.8,.55); var("frunza2",(.035,.075,.02),(.06,.11,.03),.5,.7); var("iarba",(.10,.14,.035),(.19,.17,.06),.35,.9); K.mat("cablu",(.02,.02,.02),.6); K.mat("alb2",(.7,.7,.66),.6)
def racheta(p):
    """axa pe +X, coada la x=0; 18,4 m corp + 3,7 m focos"""
    e=sub(gol("racheta",p)); r=.825
    def rot(prof,m,n=48):
        v=[(x,q*math.cos(2*math.pi*i/n),q*math.sin(2*math.pi*i/n)) for x,q in prof for i in range(n)]; f=[(a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i) for a in range(len(prof)-1) for i in range(n)]; return obj("corp",v,f,m)
    rot([(0,.96),(.02,1.0),(.9,.955),(2.5,r),(18.4,r)],"racheta"); rot([(18.4,r),(18.43,.79),(18.52,.79),(18.55,.775),(20.2,.46),(21.6,.17),(21.95,.10),(22.08,.045),(22.1,0)],"racheta"); rot([(.05,.94),(.3,.9),(.32,0)],"duza")
    for x in(2.5,5.6,9.4,9.9,13.8,16.9): rot([(x-.03,r+.004),(x-.028,r+.016),(x+.028,r+.016),(x+.03,r+.004)],"racheta")
    for a in range(4):
        t=a*math.pi/2; c,s=math.cos(t),math.sin(t); T=lambda x,q,w:(x,q*c-w*s,q*s+w*c)
        P=[(0,.95),(0,1.47),(.55,1.42),(1.75,.88)]; obj("aripa",[T(x,q,w) for w in(-.03,.03) for x,q in P],[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)],"racheta",False)
        t+=math.pi/4; K.tube("duza",(-.28,.42*math.cos(t),.42*math.sin(t)),(.3,.40*math.cos(t),.40*math.sin(t)),.30,"duza",.17,24,False)
    K.box("canal",1.6,17.9,-.09,.09,r-.02,r+.085,"racheta"); return e
def roata(x,y,q,w,p=None):
    K.tube("roata",(x,y-w/2,q),(x,y+w/2,q),q,"cauciuc",n=30); K.tube("janta",(x,y-w/2-.012,q),(x,y+w/2+.012,q),q*.5,"masina",n=20)
    n=26
    for i in range(n):
        a=2*math.pi*i/n; o=K.box("crampon",-.05,.05,-w*.5,w*.5,-.02,.035,"cauciuc"); o.location=(x+math.cos(a)*q,y,q+math.sin(a)*q); o.rotation_euler=(0,math.pi/2-a,0)
def instalator():
    """8U210: semiremorca, 4 axe duble, pivotul la spate (x=0), cabina la x~16; cotele din fotografia INF"""
    e=sub(gol("instalator"))
    for y in(-1.15,1.15):
        K.box("lonj",.9,11.6,y-.09,y+.09,1.55,1.95,"masina"); K.prism("furca",[(-.35,y-.12),(1.6,y-.12),(1.6,y+.12),(-.35,y+.12)],1.2,2.25,"masina")
        for x in(3.0,5.0): roata(x,y*1.02,.72,.55)
        for x in(1.8,4.,6.2,8.4,10.6): K.box("trav",x-.06,x+.06,-1.1,1.1,1.62,1.88,"masina")
        K.box("ladita",6.6,7.4,y-.12,y+.12,.95,1.5,"masina"); K.box("ladita",8.2,9.,y-.12,y+.12,.95,1.5,"masina"); K.tube("sprijin",(.6,y*1.25,0.05),(.6,y*1.25,1.5),.11,"metal"); K.lathe("talpa",.6,y*1.25,[(.34,0),(.34,.07),(.1,.12)],"masina",20)
    # tractorul MAZ-529 (o axă) + cabina
    K.box("gat",11.2,15.2,-.55,.55,1.55,2.1,"masina"); [roata(14.2,y,.95,.62) for y in(-1.15,1.15)]
    for y in(-1.15,1.15):
        for i in range(9):
            a=math.pi*i/8; b=math.pi*(i+.98)/8; K.add("aripa",[(14.2+1.12*math.cos(t),y+w,.95+1.12*math.sin(t)) for t in(a,b) for w in(-.36,.36)],[(0,1,3,2)],"masina")
    K.box("cabina",14.6,16.3,-1.2,1.2,1.5,3.25,"masina"); K.box("parbriz",16.29,16.33,-1.05,1.05,2.35,3.05,"geam"); [K.box("geamlat",14.9,16.0,y-.012,y+.012,2.35,3.05,"geam") for y in(-1.2,1.2)]; K.box("capota",16.3,18.2,-1.0,1.0,1.2,2.25,"masina"); K.box("bara",18.15,18.35,-1.25,1.25,.75,1.05,"masina"); [K.lathe("far",18.1,y,[(.0,2.2),(.16,2.22),(.16,2.42),(0,2.44)],"alb2",16) for y in(-.75,.75)]; K.tube("evacuare",(14.45,1.05,2.),(14.45,1.05,3.6),.07,"metal")
    return e
def brat(p):
    """grinda cu zăbrele care ridică racheta, pivot în origine, pe +X"""
    e=sub(gol("brat",p))
    for y in(-.62,.62):
        K.box("g",-.3,12.6,y-.07,y+.07,-.16,.16,"masina")
        for x in range(0,12): K.tube("z",(x+.2,y,.16),(x+.9,y*.8,.42),.035,"masina",n=6)
    for x in(0.,2.,4.,6.,8.,10.,12.3): K.box("t",x,x+.12,-.62,.62,-.1,.1,"masina")
    for x in(3.4,9.6,12.3):   # colierele
        for y in(-1,1):
            q=[(math.cos(a)*.92,math.sin(a)*.92) for a in(math.radians(-90+i*13*y) for i in range(12))]
            for a,b in zip(q,q[1:]): K.tube("col",(x,a[0]*1.,a[1]+1.28),(x,b[0],b[1]+1.28),.05,"metal",n=6)
        K.box("sa",x-.12,x+.12,-.6,.6,.1,.44,"masina")
    K.box("platf",10.9,12.5,-.95,.95,-.25,-.19,"masina"); return e
def masa_lansare():
    e=sub(gol("masa")); K.lathe("inel",0,0,[(1.05,1.0),(1.22,1.0),(1.22,1.3),(1.05,1.3),(1.05,1.0)],"masina",40); K.lathe("con",0,0,[(.95,.05),(.6,.3),(.06,.95),(0,.97)],"duza",32)
    for i in range(4):
        a=math.pi/4+i*math.pi/2; c,s=math.cos(a),math.sin(a); K.tube("pic",(1.13*c,1.13*s,1.1),(1.6*c,1.6*s,.08),.09,"masina"); K.lathe("talpa",1.6*c,1.6*s,[(.3,0),(.3,.08),(.1,.13)],"masina",18); K.tube("sup",(1.13*c,1.13*s,1.3),(1.0*c,1.0*s,1.42),.07,"metal")
    return e
def om(p=0,brate="jos"):
    """soldat văzut de departe: proporții 1,75 m, cască, fără chip"""
    e=sub(gol("om"))
    for s in(-1,1):
        f=.16*s*p; K.tube("cr",(0,.10*s,.92),(f*.5,.10*s,.50),.085,"uniforma",.066); K.tube("cr",(f*.5,.10*s,.50),(f-.05*abs(p),.10*s,.12),.066,"uniforma",.05); K.box("b",f-.13,f+.15,.10*s-.05,.10*s+.05,0,.13,"bocanc")
        if brate=="jos": a,b=(-.12*s*p,.25*s,1.12),(-.18*s*p+.05,.26*s,.86)
        elif brate=="sus": a,b=(.15,.27*s,1.55),(.27,.20*s,1.80)
        else: a,b=(.22,.24*s,1.18),(.45,.14*s,1.22)
        K.tube("br",(0,.20*s,1.43),a,.058,"uniforma",.047); K.tube("br",a,b,.046,"uniforma",.036); K.lathe("m",b[0],b[1],[(.0,b[2]-.05),(.04,b[2]-.02),(.04,b[2]+.03),(0,b[2]+.06)],"piele",10)
    K.lathe("t",0,0,[(.0,.86),(.155,.88),(.15,1.02),(.17,1.2),(.19,1.38),(.12,1.48),(.05,1.52),(.05,1.58)],"uniforma",18,.72,1.12); K.lathe("cap",.01,0,[(0,1.54),(.06,1.56),(.088,1.64),(.09,1.71),(0,1.78)],"piele",16); K.lathe("casca",0,0,[(.135,1.67),(.128,1.72),(.10,1.80),(.05,1.835),(0,1.84)],"masina",18)
    return uneste(e,"om")
def camion():
    e=sub(gol("camion")); [roata(x,y,.52,.3) for x in(0,3.9,5.1) for y in(-.95,.95)]; K.box("sas",-.7,6.2,-.5,.5,.75,.98,"masina"); K.box("cab",.75,2.1,-1.1,1.1,.95,2.35,"masina"); K.box("cap",-.75,.75,-.62,.62,.85,1.65,"masina"); K.box("gl",.74,.76,-.95,.95,1.7,2.25,"geam"); K.box("ben",2.3,6.3,-1.2,1.2,1.0,1.65,"masina")
    n=12; v=[(x,1.18*math.cos(math.pi*i/n),1.65+1.25*math.sin(math.pi*i/n)**.7) for x in(2.3,6.3) for i in range(n+1)]; K.add("prel",v,[(i,i+1,i+n+2,i+n+1) for i in range(n)]+[tuple(range(n,-1,-1)),tuple(range(n+1,2*n+2))],"prelata"); return uneste(e,"camion")
def cisterna():
    e=sub(gol("cisterna")); [roata(x,y,.6,.5) for x in(1.,2.7,8.2) for y in(-1.05,1.05)]; K.box("sasiu",0,9.6,-1.2,1.2,1.05,1.5,"masina"); K.box("dulap",0,1.9,-1.25,1.25,1.2,2.4,"masina"); K.tube("rez",(.3,0,2.15),(9.5,0,2.15),1.02,"masina",n=36); K.box("cap",2.,7.6,-.3,.3,3.12,3.22,"masina"); return uneste(e,"cisterna")
def cort(l=31.,w=6.2,h=4.2):
    """adăpostul lung al rachetelor (~31 m)"""
    e=sub(gol("cort")); nx,ny=32,10; v=[]
    for i in range(nx+1):
        for j in range(ny+1):
            u=j/ny*2-1; z=h*(1-abs(u)**1.7)+1.2*(1-abs(u)**9); z=max(0,z-.14*abs(math.sin(i*math.pi/4))*(1-u*u)); v.append((l*i/nx,u*w/2,z*.8))
    f=[(i*(ny+1)+j,(i+1)*(ny+1)+j,(i+1)*(ny+1)+j+1,i*(ny+1)+j+1) for i in range(nx) for j in range(ny)]; K.add("c",v,f,"cort",True); K.add("fund",[v[j] for j in range(ny+1)],[tuple(range(ny+1))],"prelata"); return uneste(e,"cort")
def cort_mic():
    e=sub(gol("cm")); K.add("c",[(-2.2,-2.2,.9),(2.2,-2.2,.9),(2.2,2.2,.9),(-2.2,2.2,.9),(0,0,3.1),(-2.2,-2.2,0),(2.2,-2.2,0),(2.2,2.2,0),(-2.2,2.2,0)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)]+[(5+i,5+(i+1)%4,(i+1)%4,i) for i in range(4)],"cort"); return uneste(e,"cm")
def palmier(seed):
    r=random.Random(seed); e=sub(gol("palm")); H=r.uniform(11,16); bx,by=r.uniform(-.8,.8),r.uniform(-.8,.8); P=[(bx*(i/9)**2,by*(i/9)**2,H*i/9) for i in range(10)]
    for i,(a,b) in enumerate(zip(P,P[1:])): K.tube("tr",a,b,.24-.008*i+(.05 if 3<i<6 else 0),"trunchi",.24-.008*(i+1)+(.05 if 2<i<5 else 0),12,False)
    top=V(P[-1]); K.tube("mug",tuple(top),tuple(top+V((0,0,1.5))),.17,"frunza",.09,10); top+=V((0,0,1.4)); v=[];f=[]
    for k in range(27):
        a=k*2.399+r.uniform(-.2,.2); el=r.uniform(-.35,1.15); L=r.uniform(3.4,4.6); d=V((math.cos(a),math.sin(a),0)); n=22; pt=[]
        for i in range(n+1): u=i/n; pt.append(top+d*(L*u*math.cos(el*.7))+V((0,0,L*(u*math.sin(el)-.62*u*u*(1.25-el*.35)))))
        side=V((-d.y,d.x,0))
        for i in range(1,n):
            t=(pt[i+1]-pt[i]).normalized(); w=1.12*math.sin(math.pi*(i/n)**.75)+.12
            for s in(-1,1):
                tip=pt[i]+side*s*w+t*.45+V((0,0,-.32*w+r.uniform(-.08,.08))); b=len(v); v+=[tuple(pt[i]-t*.085),tuple(pt[i]+t*.095),tuple(tip)]; f.append((b,b+1,b+2))
        for i in range(n): b=len(v); q=side*.03; v+=[tuple(pt[i]-q),tuple(pt[i]+q),tuple(pt[i+1]+q),tuple(pt[i+1]-q)]; f.append((b,b+1,b+2,b+3))
    K.add("fr",v,f,"frunza"); return uneste(e,"palm")
def tufa(seed,q=2.6,m="frunza2"):
    r=random.Random(seed); v=[];f=[]
    for i in range(1500):
        d=V((r.gauss(0,1),r.gauss(0,1),abs(r.gauss(0,1)))).normalized(); p=V((d.x*q,d.y*q,d.z*q*1.15))*r.uniform(.72,1.05)*(1+.25*noise.noise(d*2.2+V((seed,0,0)))); u=V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized(); w=u.orthogonal(); s=r.uniform(.10,.22)*q/2.6*1.3; b=len(v); v+=[tuple(p+u*s),tuple(p+w*s*.6),tuple(p-u*s),tuple(p-w*s*.6)]; f.append((b,b+1,b+2,b+3))
    me=D.meshes.new("tufa"); me.from_pydata(v,[],f); me.materials.append(K.M[m]); return me
def smoc(seed):
    r=random.Random(seed); v=[];f=[]
    for i in range(46):
        a=r.uniform(0,6.28); d=r.uniform(0,.38); h=r.uniform(.12,.45); x,y=d*math.cos(a),d*math.sin(a); b=r.uniform(0,6.28); bx,by=math.cos(b)*h*.5,math.sin(b)*h*.5; w=.008; c,s=math.cos(b+1.57)*w,math.sin(b+1.57)*w; k=len(v); v+=[(x-c,y-s,0),(x+c,y+s,0),(x+bx*.35+c*.7,y+by*.35+s*.7,h*.6),(x+bx*.35-c*.7,y+by*.35-s*.7,h*.6),(x+bx,y+by,h)]; f+=[(k,k+1,k+2,k+3),(k+3,k+2,k+4)]
    me=D.meshes.new("smoc"); me.from_pydata(v,[],f); me.materials.append(K.M["iarba"]); return me
def hz(x,y): return .25*noise.noise(V((x*.03,y*.03,0)))*min(1,max(0,(math.hypot(x-6,y)-24)/20))*6+.04*noise.noise(V((x*.5,y*.5,3)))
PIST=[]
URME=[]   # drumuri de pământ: (x0,y0,x1,y1,lățime)
def pamant():
    m=K.mat("pamant",(.2,.13,.07),.95); nt=m.node_tree; b=next(x for x in nt.nodes if x.type=="BSDF_PRINCIPLED"); vc=nod(nt,"ShaderNodeVertexColor",layer_name="drum"); g=nod(nt,"ShaderNodeNewGeometry"); n1=nod(nt,"ShaderNodeTexNoise"); n1.inputs["Scale"].default_value=.22; n1.inputs["Detail"].default_value=9; n2=nod(nt,"ShaderNodeTexNoise"); n2.inputs["Scale"].default_value=5; n2.inputs["Detail"].default_value=8
    for n in(n1,n2): nt.links.new(g.outputs["Position"],n.inputs["Vector"])
    def ramp(src,c1,c2,a=.35,z=.68): r=nod(nt,"ShaderNodeValToRGB"); r.color_ramp.elements[0].position=a; r.color_ramp.elements[1].position=z; r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*c2,1); nt.links.new(src,r.inputs[0]); return r.outputs[0]
    ie=ramp(n1.outputs[0],(.055,.085,.022),(.135,.13,.045)); pa=ramp(n2.outputs[0],(.125,.080,.038),(.27,.185,.092)); ad=nod(nt,"ShaderNodeMath",operation="MULTIPLY_ADD"); ad.inputs[1].default_value=.55; nt.links.new(n1.outputs[0],ad.inputs[0]); sp=nod(nt,"ShaderNodeSeparateColor"); nt.links.new(vc.outputs[0],sp.inputs[0]); nt.links.new(sp.outputs[0],ad.inputs[2]); k=nod(nt,"ShaderNodeMapRange"); k.inputs[1].default_value=.55; k.inputs[2].default_value=.85; nt.links.new(ad.outputs[0],k.inputs[0]); mx=nod(nt,"ShaderNodeMix",data_type="RGBA"); nt.links.new(k.outputs[0],mx.inputs["Factor"]); nt.links.new(ie,mx.inputs[6]); nt.links.new(pa,mx.inputs[7]); nt.links.new(mx.outputs[2],b.inputs["Base Color"]); bp=nod(nt,"ShaderNodeBump"); bp.inputs["Distance"].default_value=.06; bp.inputs["Strength"].default_value=.8; nt.links.new(n2.outputs[0],bp.inputs["Height"]); nt.links.new(bp.outputs[0],b.inputs["Normal"])
    n=460; q=420; co=lambda i:(lambda u:math.copysign(abs(u)**1.55,u)*q)(i/n*2-1); v=[(co(i)+6,co(j),hz(co(i)+6,co(j))) for j in range(n+1) for i in range(n+1)]; f=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)]
    me=D.meshes.new("pamant"); me.from_pydata(v,[],f); me.materials.append(m); a=me.color_attributes.new("drum","FLOAT_COLOR","POINT"); a.data.foreach_set("color",[c for p in v for c in((lambda d:(d,d,d,1))(drum(p[0],p[1])))]); [setattr(p,"use_smooth",True) for p in me.polygons]; bpy.context.scene.collection.objects.link(D.objects.new("pamant",me))
def drum(x,y):
    z=0
    for x0,y0,x1,y1,w in URME:
        dx,dy=x1-x0,y1-y0; t=min(1,max(0,((x-x0)*dx+(y-y0)*dy)/(dx*dx+dy*dy+1e-6))); d=math.hypot(x-x0-t*dx,y-y0-t*dy)+1.9*noise.noise(V((x*.16,y*.16,1)))+.8*noise.noise(V((x*.55,y*.55,2))); k=1-ss((d-w*.55)/(w*.75)); z=max(z,k*(.62+.38*min(1,abs(abs(d)-w*.28)/.5)) if w<8 else k)
    return z
def scena():
    global URME
    URME=[(0,0,40,0,7),(0,0,0,.1,15),(40,0,70,-60,5),(40,0,70,70,5),(70,-60,70,-60.1,12),(70,70,70,70.1,12),(40,0,130,0,6),(130,0,190,-120,5),(-75,55,-75,55.1,13),(-75,55,40,0,5),(130,0,170,60,5),(95,-22,95,-22.1,12)]
    pamant(); inst=instalator(); br=brat(gol("pivot")); ra=racheta(br); ra.location=(-.42,0,1.28); masa=masa_lansare(); K.ROOT=None
    # instalatorul stă cu spatele la masă; pivotul e la 1,28 m în fața axei mesei
    inst.location=(1.70,0,0); br.parent.location=(1.70-.0,0,1.85)
    cam,cis,co,cm=camion(),cisterna(),cort(),cort_mic()
    for x,y,r in((26,9,.2),(33,12,.15),(30,-13,2.9),(98,-30,1.2),(103,-31,1.25),(108,-32,1.3),(-60,48,.5),(120,8,.1),(150,28,.9),(80,55,2.)): pune(cam,x,y,hz(x,y),r)
    for x,y,r in((20,-15,.35),(19,-20.5,.35),(84,-22,1.5),(88.5,-22,1.5),(93,-22,1.5),(97.5,-22,1.5)): pune(cis,x,y,hz(x,y),r)
    for x,y,r in((34,24,.35),(78,-88,.2),(78,92,-.2),(-70,75,.4)): pune(co,x,y,hz(x,y)-.1,r)
    for i in range(18): x,y=150+(i%6)*8+R.uniform(-1,1),40+(i//6)*9+R.uniform(-1,1); pune(cm,x,y,hz(x,y),R.uniform(-.1,.1))
    # al doilea și al treilea loc de lansare, cu rachetele acoperite de prelată
    for x,y,r in((70,-60,.4),(70,70,2.4),(-75,55,-.4)):
        o=D.objects.new("rama",None); bpy.context.scene.collection.objects.link(o); o.location=(x,y,hz(x,y)); o.rotation_euler=(0,0,r); sub(o); K.tube("lung",(0,0,1.9),(20,0,1.9),1.15,"prelata",1.0,20); [K.box("rt",a,a+1.2,-1.3,1.3,0,1.1,"cauciuc") for a in(3,16)]; K.ROOT=None
    P=[palmier(i) for i in range(5)]; T=[tufa(i) for i in range(4)]; G=[smoc(i) for i in range(6)]
    liber=lambda x,y,k:drum(x,y)<k and not(-9<x<30 and -9<y<8)
    n=0
    while n<330:
        x,y=R.uniform(-260,330),R.uniform(-260,260); d=math.hypot(x-20,y); 
        if d<34 or not liber(x,y,.02) or (d<120 and R.random()<.62): continue
        pune(P[n%5],x,y,hz(x,y)-.1,R.uniform(0,6.28),R.uniform(.8,1.2)); n+=1
    n=0
    while n<2600:
        x,y=R.uniform(-330,400),R.uniform(-330,330); d=math.hypot(x-20,y)
        if d<44 or not liber(x,y,.02) or (d<150 and noise.noise(V((x*.02,y*.02,5)))<.06): continue
        pune(T[n%4],x,y,hz(x,y)-.4,R.uniform(0,6.28),R.uniform(.7,2.1)); n+=1
    if PLAN=="m_racheta":
        n=0
        while n<15000:
            x,y=R.gauss(-6,20),R.gauss(-13,14)
            if drum(x,y)>.25+.35*R.random(): continue
            pune(G[n%6],x,y,hz(x,y),R.uniform(0,6.28),R.uniform(.6,1.35)); n+=1
    sub(gol("cabluri"))
    for k in range(4):
        p=[(1.2+i*.9,-1.5-k*.25-i*.55+.22*math.sin(i*1.3+k),.05) for i in range(24)]
        for a,b in zip(p,p[1:]): K.tube("cablu",a,b,.035,"cablu",n=6,cap=False)
    K.ROOT=None; PIST[:]=[(K.tube('cil',(0,0,0),(3.0,0,0),.15,'masina',n=18),K.tube('tija',(0,0,0),(3.6,0,0),.085,'metal',n=18),y) for y in(-.42,.42)]; return br,ra
def lumina():
    sc=bpy.context.scene; w=D.worlds.new("w"); sc.world=w; w.use_nodes=True; t=w.node_tree; sk=t.nodes.new("ShaderNodeTexSky"); sk.sky_type="MULTIPLE_SCATTERING" if "MULTIPLE_SCATTERING" in sk.bl_rna.properties["sky_type"].enum_items else "NISHITA"
    sk.sun_elevation=math.radians(24 if PLAN=="m_racheta" else 38); sk.sun_rotation=math.radians(232); sk.sun_disc=False; b=next(n for n in t.nodes if n.type=="BACKGROUND"); b.inputs[1].default_value=.16; tc=nod(t,"ShaderNodeTexCoord"); sp=nod(t,"ShaderNodeSeparateXYZ"); t.links.new(tc.outputs["Generated"],sp.inputs[0]); mz=nod(t,"ShaderNodeMath",operation="MAXIMUM"); mz.inputs[1].default_value=.05; t.links.new(sp.outputs[2],mz.inputs[0]); dv=nod(t,"ShaderNodeVectorMath",operation="DIVIDE"); t.links.new(tc.outputs["Generated"],dv.inputs[0]); t.links.new(mz.outputs[0],dv.inputs[1]); ns=nod(t,"ShaderNodeTexNoise"); ns.name="NOR"; ns.inputs["Scale"].default_value=.75; ns.inputs["Detail"].default_value=12; ns.inputs["Roughness"].default_value=.58; mp=nod(t,"ShaderNodeMapping"); mp.name="NM"; mp.inputs["Scale"].default_value=(1,1.6,0); t.links.new(dv.outputs[0],mp.inputs[0]); t.links.new(mp.outputs[0],ns.inputs["Vector"]); rg=nod(t,"ShaderNodeMapRange",interpolation_type="SMOOTHSTEP"); rg.inputs[1].default_value=.50; rg.inputs[2].default_value=.74; rg.inputs[4].default_value=.8; t.links.new(ns.outputs[0],rg.inputs[0]); mx=nod(t,"ShaderNodeMix",data_type="RGBA"); t.links.new(rg.outputs[0],mx.inputs["Factor"]); t.links.new(sk.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(6.2,5.7,5.2,1); t.links.new(mx.outputs[2],b.inputs[0])
    l=D.lights.new("soare","SUN"); l.energy=4.2; l.color=(1,.88,.72); l.angle=.009; o=D.objects.new("soare",l); sc.collection.objects.link(o); e=sk.sun_elevation; a=math.radians(232); d=V((math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e))); o.rotation_euler=d.to_track_quat("Z","Y").to_euler()
def nori():
    """trei straturi de nor care se dau la o parte sub avion"""
    L=[]
    for i,(z,s) in enumerate(((330,1.),(270,.8),(215,.6))):
        m=D.materials.new(f"nor{i}"); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); o=nod(nt,"ShaderNodeOutputMaterial"); mx=nod(nt,"ShaderNodeMixShader"); tr=nod(nt,"ShaderNodeBsdfTransparent"); em=nod(nt,"ShaderNodeEmission"); em.inputs[0].default_value=(.93,.95,1,1); em.inputs[1].default_value=1.05
        g=nod(nt,"ShaderNodeNewGeometry"); mp=nod(nt,"ShaderNodeMapping"); mp.name="M"; n=nod(nt,"ShaderNodeTexNoise"); n.inputs["Scale"].default_value=.011/s; n.inputs["Detail"].default_value=11; n.inputs["Roughness"].default_value=.6; nt.links.new(g.outputs["Position"],mp.inputs[0]); nt.links.new(mp.outputs[0],n.inputs["Vector"]); r=nod(nt,"ShaderNodeMapRange",interpolation_type="SMOOTHSTEP"); r.name="R"; nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],mx.inputs[0]); nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(em.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],o.inputs[0])
        me=D.meshes.new("nor"); q=900; me.from_pydata([(-q,-q,z),(q,-q,z),(q,q,z),(-q,q,z)],[],[(0,1,2,3)]); me.materials.append(m); ob=D.objects.new("nor",me); ob.visible_shadow=False; bpy.context.scene.collection.objects.link(ob); L.append(nt)
    return L
def main():
    fr=os.environ.get("FR","1"); a,b=(int(v) for v in(fr.split("-") if "-" in fr else(fr,fr))); W,H=(int(v) for v in os.environ.get("SB_RES","1920x1080").split("x")); out=os.environ.get("SB_OUT","/tmp/m3/"); os.makedirs(out,exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; materiale(); br,ra=scena(); lumina(); piv=br.parent
    mers=[om(math.sin(k*math.pi/4)) for k in range(8)]; stat=om(0,"jos"); arat=om(.3,"sus"); tine=om(.4,"tine")
    fix=[(-3.6,-3.2,.6,arat),(-4.4,2.6,-.5,stat),(4.6,-3.4,1.6,tine),(7.8,-3.2,2.,stat),(-7.5,-6.5,.7,stat),(14,3.6,-1.8,stat)]; [pune(m,x,y,0,r) for x,y,r,m in fix]
    umbla=[(pune(mers[0],0,0),p,q,ph) for p,q,ph in(((-12,-9.5),(-4,-6.),0),((22,-7),(10,-5.4),.5),((24,-7.6),(12,-6.2),.2),((-9,7),(-2.6,4.4),.7))]
    N=nori() if PLAN=="m_poiana" else None
    c=D.cameras.new("c"); co=D.objects.new("c",c); sc.collection.objects.link(co); sc.camera=co; c.clip_end=4000
    r=sc.render; r.engine="CYCLES"; y=sc.cycles; y.device="CPU"; y.samples=int(os.environ.get("SB_SAMPLES","44")); y.use_adaptive_sampling=True; y.adaptive_threshold=.03; y.use_denoising=True; y.denoiser="OPENIMAGEDENOISE"; y.max_bounces=5; y.transparent_max_bounces=8; y.sample_clamp_indirect=4; r.use_persistent_data=True; r.resolution_x,r.resolution_y=W,H; r.fps=30; r.image_settings.file_format="JPEG"; r.image_settings.quality=95; sc.view_settings.view_transform="AgX"; sc.view_settings.look="AgX - Medium High Contrast"; sc.view_settings.exposure=.15
    for f in range(a,b+1):
        sc.frame_set(f); t=(f-1)/30
        ang=math.radians(18+66*ss(t/6.2)) if PLAN=="m_racheta" else 0; piv.rotation_euler=(0,-ang,0)
        A=V((6.9,0,1.55)); Bp=V((1.7+4.4*math.cos(ang),0,1.85+4.4*math.sin(ang)-.0)); d=(A-Bp).normalized()
        for ci,ti,yy in PIST: ci.location=A+V((0,yy,0)); ci.rotation_euler=(-d).to_track_quat("X","Z").to_euler(); ti.location=Bp+V((0,yy,0)); ti.rotation_euler=d.to_track_quat("X","Z").to_euler()
        for o,p,q,ph in umbla:
            d=math.hypot(q[0]-p[0],q[1]-p[1]); s=min(d,1.25*t+ph*2); u=s/d; o.data=mers[int(s/1.45*8)%8]; x,yy=p[0]+(q[0]-p[0])*u,p[1]+(q[1]-p[1])*u; o.location=(x,yy,hz(x,yy)); o.rotation_euler=(0,0,math.atan2(q[1]-p[1],q[0]-p[0]))
        sc.world.node_tree.nodes['NM'].inputs['Location'].default_value=(t*.02,0,0)
        if PLAN=="m_racheta": p=mix((-15.5,-21,1.25),(-14.2,-19.6,1.35),ss(t/6)); to=mix((7.5,0,5.2),(3.8,0,10.4),ss(t/6)); c.lens=24
        else:
            p=(-20+9*t,-8,400-10*t); to=(35+9*t,6,0); c.lens=42
            for i,nt in enumerate(N): u=ss((t-.2-i*.25)/3.4); nt.nodes["M"].inputs["Location"].default_value=(.0+t*(9+7*i),t*3,i*40.); q=nt.nodes["R"]; q.inputs[1].default_value=.38+.36*u; q.inputs[2].default_value=.62+.34*u
        co.location=p; co.rotation_euler=(V(to)-V(p)).to_track_quat("-Z","Y").to_euler(); r.filepath=f"{out}/{PLAN}_{f:04d}.jpg"; bpy.ops.render.render(write_still=True)
if __name__=="__main__": main()
