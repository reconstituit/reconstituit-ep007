import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *; import dacia as DA
reset(); sc=bpy.context.scene; M=DA.mats_d(); a=int(os.environ.get('ARM','0')); r,W=DA.dacia(M,armat=a,sina=0,aprins=0)
s=Mesh(); s.box(-60,60,-60,60,-.1,0,simple('jos',(.16,.16,.155),(.22,.215,.2),3,.8)); s.obj('jos')
w=D.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; sk=t.nodes.new('ShaderNodeTexSky'); sk.sky_type='MULTIPLE_SCATTERING'; sk.sun_elevation=.6; sk.sun_rotation=3.7; sk.sun_intensity=.6; t.links.new(sk.outputs[0],t.nodes['Background'].inputs[0]); t.nodes['Background'].inputs[1].default_value=.10
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'
sc.render.engine='CYCLES'; sc.cycles.samples=24; sc.cycles.use_denoising=True; sc.render.resolution_x,sc.render.resolution_y=960,540
for n,p,q,f in(('lat',(-1.3,9,1.3),(-1.3,0,.72),62),('fata',(4.2,3.2,1.9),(-.7,0,.62),42),('spate',(-7,3.4,1.8),(-2.0,0,.66),46),('nas',(5.5,0,1.0),(0,0,.7),70)):
    if n not in os.environ.get('CAMS','lat,fata,spate,nas'): continue
    c=D.cameras.new(n); o=D.objects.new(n,c); sc.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler(); c.lens=f; sc.camera=o; sc.render.filepath=f'/tmp/dac_{n}{a}'; sc.render.image_settings.file_format='JPEG'; bpy.ops.render.render(write_still=True)
