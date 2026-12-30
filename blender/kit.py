"""Unelte comune: geometrie (bmesh), materiale procedurale, împrăștiere prin Geometry Nodes. Merge pe bpy 5.x."""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix
D=bpy.data
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
_BEV={}
class Mesh:
    """adună piese pe materiale, apoi face un singur obiect"""
    def __init__(s): s.bm=bmesh.new(); s.mats=[]
    def mi(s,m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def _tag(s,faces,m,smooth=False):
        i=s.mi(m)
        for f in faces: f.material_index=i; f.smooth=smooth
    def box(s,x0,x1,y0,y1,z0,z1,m,bev=0,rot=None,piv=None):
        dx,dy,dz=x1-x0,y1-y0,z1-z0; bev=min(bev,min(dx,dy,dz)*.49)
        if bev>0:
            k=(round(dx,5),round(dy,5),round(dz,5),round(bev,5)); 
            if k not in _BEV:
                b=bmesh.new(); r=bmesh.ops.create_cube(b,size=1)
                for v in b.verts: v.co=Vector((v.co.x*dx,v.co.y*dy,v.co.z*dz))
                bmesh.ops.bevel(b,geom=list(b.edges),offset=bev,segments=2,affect='EDGES',profile=.6); b.verts.index_update()
                _BEV[k]=([v.co.copy() for v in b.verts],[[v.index for v in f.verts] for f in b.faces]); b.free()
            vs,fs=_BEV[k]
        else:
            vs=[Vector((a*dx/2,b*dy/2,c*dz/2)) for a in (-1,1) for b in (-1,1) for c in (-1,1)]; fs=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
        c=Vector(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)); vs=[v+c for v in vs]
        if rot: P=Vector(piv); vs=[rot@(v-P)+P for v in vs]
        W=[s.bm.verts.new(v) for v in vs]; i=s.mi(m)
        for f in fs: q=s.bm.faces.new([W[k] for k in f]); q.material_index=i
    def cyl(s,a,b,r,m,n=20,r2=None,caps=True):
        a,b=Vector(a),Vector(b);d=(b-a).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); r2=r if r2 is None else r2; i=s.mi(m)
        C=[u*math.cos(2*math.pi*k/n)+w*math.sin(2*math.pi*k/n) for k in range(n)]; A=[s.bm.verts.new(a+c*r) for c in C]; B=[s.bm.verts.new(b+c*r2) for c in C]
        for k in range(n): f=s.bm.faces.new((A[k],A[(k+1)%n],B[(k+1)%n],B[k])); f.material_index=i; f.smooth=True
        if caps: 
            for q in (A[::-1],B): f=s.bm.faces.new(q); f.material_index=i
    def tube(s,pts,r,m,n=8):
        for a,b in zip(pts,pts[1:]): s.cyl(a,b,r,m,n)
    def torus(s,c,R,r,m,axis='Y',n=32,k=8):
        c=Vector(c);g=[]
        for i in range(n):
            t=2*math.pi*i/n;row=[]
            for j in range(k):
                p=2*math.pi*j/k;q=R+r*math.cos(p);u,v,w=q*math.cos(t),q*math.sin(t),r*math.sin(p)
                row.append(s.bm.verts.new(c+(Vector((u,w,v)) if axis=='Y' else Vector((w,u,v)))))
            g.append(row)
        for i in range(n):
            for j in range(k):
                f=s.bm.faces.new((g[i][j],g[(i+1)%n][j],g[(i+1)%n][(j+1)%k],g[i][(j+1)%k])); f.material_index=s.mi(m); f.smooth=True
    def strip(s,prof,x0,x1,m,thick=.03,smooth=True,closed=False):
        """profil (y,z) extrudat pe x, cu grosime spre interior"""
        n=len(prof);P=[Vector((0,y,z)) for y,z in prof];N=[]
        for i in range(n):
            a=P[max(i-1,0)];b=P[min(i+1,n-1)];t=(b-a).normalized();N.append(Vector((0,-t.z,t.y)))
        def ring(x): return [s.bm.verts.new(p+Vector((x,0,0))) for p in P],[s.bm.verts.new(p+q*thick+Vector((x,0,0))) for p,q in zip(P,N)]
        a,ai=ring(x0);b,bi=ring(x1);i0=s.mi(m)
        def q(*v,sm=False):
            f=s.bm.faces.new(v); f.material_index=i0; f.smooth=sm
        for i in range(n-1):
            q(a[i],a[i+1],b[i+1],b[i],sm=smooth); q(ai[i],bi[i],bi[i+1],ai[i+1],sm=smooth)
            q(a[i],ai[i],ai[i+1],a[i+1]); q(b[i],b[i+1],bi[i+1],bi[i])
        q(a[0],b[0],bi[0],ai[0]); q(a[-1],ai[-1],bi[-1],b[-1])
    def poly(s,pts,y0,y1,m):
        """poligon (x,z) extrudat pe y"""
        A=[s.bm.verts.new((x,y0,z)) for x,z in pts];B=[s.bm.verts.new((x,y1,z)) for x,z in pts];i0=s.mi(m)
        fs=[s.bm.faces.new(A),s.bm.faces.new(B[::-1])]
        for i in range(len(pts)): j=(i+1)%len(pts); fs.append(s.bm.faces.new((A[i],B[i],B[j],A[j])))
        for f in fs: f.material_index=i0
    def obj(s,name,parent=None,sharp=35):
        bmesh.ops.recalc_face_normals(s.bm,faces=s.bm.faces)
        for e in s.bm.edges:
            if len(e.link_faces)==2 and e.calc_face_angle(0)>math.radians(sharp): e.smooth=False
        me=D.meshes.new(name); s.bm.to_mesh(me); s.bm.free()
        for m in s.mats: me.materials.append(m)
        o=D.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
        if parent: o.parent=parent
        return o
# ---------- materiale ----------
class NT:
    def __init__(s,name):
        s.m=D.materials.new(name); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear()
        s.out=s.n('ShaderNodeOutputMaterial'); s.b=s.n('ShaderNodeBsdfPrincipled'); s.l(s.b.outputs[0],s.out.inputs[0])
        s.co=s.n('ShaderNodeTexCoord').outputs['Object']
        oi=s.n('ShaderNodeObjectInfo'); s.rnd=oi.outputs['Random']; cx=s.n('ShaderNodeCombineXYZ'); s.l(s.math('MULTIPLY',s.rnd,57.),cx.inputs[0]); s.l(s.math('MULTIPLY',s.rnd,31.),cx.inputs[1])
        va=s.n('ShaderNodeVectorMath',operation='ADD'); s.l(s.co,va.inputs[0]); s.l(cx.outputs[0],va.inputs[1]); s.cr=va.outputs[0]
    def n(s,t,**k):
        x=s.t.nodes.new(t)
        for a,v in k.items(): setattr(x,a,v)
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def noise(s,scale,detail=6,rough=.6,stretch=None,off=0):
        c=s.cr
        if stretch or off:
            mp=s.n('ShaderNodeMapping'); s.l(c,mp.inputs[0]); mp.inputs['Location'].default_value=(off,off*.7,off*.3)
            if stretch: mp.inputs['Scale'].default_value=stretch
            c=mp.outputs[0]
        x=s.n('ShaderNodeTexNoise'); s.l(c,x.inputs['Vector']); x.inputs['Scale'].default_value=scale; x.inputs['Detail'].default_value=detail; x.inputs['Roughness'].default_value=rough
        return x.outputs[0]
    def ramp(s,f,a,b,va=0,vb=1):
        x=s.n('ShaderNodeMapRange'); x.interpolation_type='SMOOTHSTEP'; s.l(f,x.inputs[0])
        for i,v in zip((1,2,3,4),(a,b,va,vb)): x.inputs[i].default_value=v
        return x.outputs[0]
    def math(s,op,a,b):
        x=s.n('ShaderNodeMath',operation=op)
        for i,v in enumerate((a,b)):
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: s.l(v,x.inputs[i])
        return x.outputs[0]
    def mix(s,f,a,b):
        x=s.n('ShaderNodeMix',data_type='RGBA'); 
        if isinstance(f,(int,float)): x.inputs[0].default_value=f
        else: s.l(f,x.inputs[0])
        for i,v in ((6,a),(7,b)):
            if isinstance(v,tuple): x.inputs[i].default_value=(*v,1)
            else: s.l(v,x.inputs[i])
        return x.outputs[2]
    def z(s):
        x=s.n('ShaderNodeSeparateXYZ'); s.l(s.co,x.inputs[0]); return x.outputs[2]
    def bump(s,h,dist=.01,st=.5):
        x=s.n('ShaderNodeBump'); x.inputs['Strength'].default_value=st; x.inputs['Distance'].default_value=dist; s.l(h,x.inputs['Height']); s.l(x.outputs[0],s.b.inputs['Normal'])
    def set(s,col=None,rough=None,metal=None):
        for k,v in (('Base Color',col),('Roughness',rough),('Metallic',metal)):
            if v is None: continue
            if isinstance(v,tuple): s.b.inputs[k].default_value=(*v,1)
            elif isinstance(v,(int,float)): s.b.inputs[k].default_value=v
            else: s.l(v,s.b.inputs[k])
        return s.m
RUST=(.15,.055,.022); RUST2=(.20,.10,.05)
def paint(name,base,dirt=(.085,.07,.05),rust=.5,low=(1.1,1.9),seams=0,dust=.35,off=0):
    t=NT(name); z=t.z()
    c=t.mix(t.ramp(t.noise(.7,4,off=off),.35,.7),base,tuple(x*.78 for x in base)); c=t.mix(t.math('MULTIPLY',t.rnd,.30),c,dirt)
    st=t.ramp(t.noise(5,8,.65,(3.2,3.2,.16),off+3),.5,.78)
    c=t.mix(t.math('MULTIPLY',st,.8),c,dirt); fst=t.ramp(t.noise(11,8,.7,(3,3,.09),off+13),.55,.74); c=t.mix(t.math('MULTIPLY',fst,.5),c,tuple(x*.8 for x in dirt)); rs=t.math('MULTIPLY',t.ramp(t.noise(8,8,.7,(3,3,.11),off+17),.62,.76),rust); c=t.mix(rs,c,RUST2)
    lo=t.math('MULTIPLY',t.ramp(z,low[1],low[0]),t.ramp(t.noise(3.5,8,off=off+9),.25,.65))
    c=t.mix(t.math('MULTIPLY',lo,.75),c,dirt)
    r=t.ramp(t.noise(4.2,12,.72,off=off+21),.665-.12*rust,.715-.1*rust)
    fine=t.ramp(t.noise(38,8,.7,off=off+2),.60,.69); r=t.math('MAXIMUM',r,t.math('MULTIPLY',fine,.55*rust))
    c=t.mix(r,c,t.mix(t.noise(26,6),RUST,RUST2))
    c=t.mix(t.math('MULTIPLY',t.ramp(t.noise(1.9,9,off=off+5),.42,.8),dust),c,(.33,.27,.18))
    h=t.math('ADD',t.math('MULTIPLY',t.noise(2.1,3,off=off+1),1.0),t.math('MULTIPLY',r,-.12))
    if seams:
        w=t.math('FRACT',t.math('DIVIDE',z,seams),0); w=t.math('ABSOLUTE',t.math('SUBTRACT',w,.5),0); w=t.ramp(w,0,.05)
        h=t.math('ADD',h,t.math('MULTIPLY',w,.5)); c=t.mix(t.math('MULTIPLY',t.math('SUBTRACT',1,w),.45),c,dirt)
    t.bump(h,.012,.55)
    return t.set(c,t.mix(r,(.55,)*3,(.9,)*3) if 0 else t.math('ADD',.52,t.math('MULTIPLY',r,.36)),0)
def simple(name,col,col2,scale=8,rough=.85,metal=0,bump=.01,stretch=None):
    t=NT(name); f=t.noise(scale,9,.65,stretch); t.bump(f,bump,.6); return t.set(t.mix(t.ramp(f,.3,.7),col,col2),rough,metal)
def worn(name,col,keep=.5):
    """vopsea ștearsă: transparentă pe alocuri"""
    t=NT(name); f=t.ramp(t.math('ADD',t.math('MULTIPLY',t.noise(7,10,.75),.6),t.math('MULTIPLY',t.noise(5,8,.65,(3.2,3.2,.16),3),.4)),keep-.07,keep+.07,.92,.0)
    t.l(f,t.b.inputs['Alpha']); return t.set(t.mix(t.noise(3),col,tuple(x*.7+.06 for x in col)),.7)
# ---------- împrăștiere ----------
def scatter(name,surf,coll,density,seed=0,smin=.7,smax=1.3,tilt=.25,maxd=None):
    ng=D.node_groups.new(name,'GeometryNodeTree')
    ng.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); ng.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    N=ng.nodes.new;L=ng.links.new
    i=N('NodeGroupInput');o=N('NodeGroupOutput');d=N('GeometryNodeDistributePointsOnFaces');d.inputs['Density'].default_value=density;d.inputs['Seed'].default_value=seed
    ci=N('GeometryNodeCollectionInfo');ci.inputs[0].default_value=coll;ci.inputs['Separate Children'].default_value=True;ci.inputs['Reset Children'].default_value=True
    ins=N('GeometryNodeInstanceOnPoints');ins.inputs['Pick Instance'].default_value=True
    rr=N('FunctionNodeRandomValue');rr.data_type='FLOAT_VECTOR';[setattr(q,'default_value',v) for v,nm in (((-tilt,-tilt,0),'Min'),((tilt,tilt,6.283),'Max')) for q in rr.inputs if q.name==nm and q.type=='VECTOR'];rr.inputs['Seed'].default_value=seed+1
    rs=N('FunctionNodeRandomValue');rs.data_type='FLOAT';[setattr(q,'default_value',v) for v,nm in ((smin,'Min'),(smax,'Max')) for q in rs.inputs if q.name==nm and q.type=='VALUE'];rs.inputs['Seed'].default_value=seed+2
    j=N('GeometryNodeJoinGeometry')
    L(i.outputs[0],d.inputs[0]);L(d.outputs['Points'],ins.inputs['Points']);L(ci.outputs[0],ins.inputs['Instance']);L([q for q in rr.outputs if q.type=='VECTOR'][0],ins.inputs['Rotation']);L([q for q in rs.outputs if q.type=='VALUE'][0],ins.inputs['Scale'])
    L(ins.outputs[0],j.inputs[0]);L(i.outputs[0],j.inputs[0]);L(j.outputs[0],o.inputs[0])
    m=surf.modifiers.new(name,'NODES');m.node_group=ng
def hidden(name,objs):
    c=D.collections.new(name)
    for o in objs:
        for q in list(o.users_collection): q.objects.unlink(o)
        c.objects.link(o)
    return c
