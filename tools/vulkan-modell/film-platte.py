import re,sys,numpy as np
from PIL import Image
B=int(sys.argv[2])
g=np.array(Image.open('glut.png')); c=np.array(Image.open('vorn.png').convert('RGB')).astype(np.float32)
from scipy.ndimage import gaussian_filter,binary_dilation
m=gaussian_filter(binary_dilation(g>0,iterations=3).astype(np.float32),1.2)[...,None]; gr=c.mean(-1,keepdims=True); rng=np.random.default_rng(1)
n=sum(gaussian_filter(rng.normal(0,1,g.shape).astype(np.float32),s)*s*k for s,k in((1.2,3),(4,5),(12,5)))[...,None]
kalt=np.array((62,54,51),np.float32)+n*6
Image.fromarray(np.clip(c*(1-m)+kalt*m,0,255).astype(np.uint8)).save('/tmp/w/vf/vornkalt.png')
s=open('block.py').read()
s=s.replace("bildmat('vorn','vorn.png'","bildmat('vorn','/tmp/w/vf/vornkalt.png'").replace("ma.inputs[1].default_value=.09","ma.inputs[1].default_value=0")
i=s.index("sc.render.resolution_x=B"); s=s[:i]
s=s.replace("(60,60,ZB-.01),(-60,60,ZB-.01)","(400,900,ZB-.01),(-400,900,ZB-.01)").replace("(-60,-40,ZB-.01),(60,-40,ZB-.01)","(-400,-40,ZB-.01),(400,-40,ZB-.01)")
s+='''
sc.render.resolution_x=B; sc.render.resolution_y=B*3//4; ca.sensor_fit='HORIZONTAL'; ca.shift_y=.09
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.25
vl=sc.view_layers[0]; vl.use_pass_position=True; vl.use_pass_normal=True
st=sc.render.image_settings; 
try: st.media_type='MULTI_LAYER_IMAGE'
except Exception as e: print(e)
st.file_format='OPEN_EXR_MULTILAYER'; st.color_depth='16'
st.color_depth='32'
L=[o for o in bpy.data.objects if o.type=='LIGHT']; key=max(L,key=lambda o:o.data.energy); bgn=[x for x in wo.node_tree.nodes if x.bl_idname=='ShaderNodeBackground']
for nm in ('key','rest'):
    for o in L: o.hide_render=(o!=key) if nm=='key' else (o==key)
    for q in bgn: q.inputs[1].default_value=0 if nm=='key' else .5
    sc.render.filepath=AUS+nm+'.exr'; bpy.ops.render.render(write_still=True)
bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get(); P=k.calc_matrix_camera(dg,x=B,y=B*3//4)@k.matrix_world.inverted()
np.savez(AUS+'kam.npz',P=np.array(P),o=np.array(k.location),key=np.array(key.location))
# Farbtabelle AgX: Eingabe log2 von -10 bis 6
N=48; v=2.**(np.linspace(-10,6,N)); g=np.stack(np.meshgrid(v,v,v,indexing='ij'),-1).reshape(N,N*N,3); a=np.ones((N,N*N,4),np.float32); a[...,:3]=g
im=bpy.data.images.new('lut',N*N,N,float_buffer=True); im.colorspace_settings.name='Linear Rec.709'; im.pixels.foreach_set(a.ravel()); 
try: st.media_type='IMAGE'
except Exception: pass
st.file_format='PNG'; st.color_depth='16'; st.color_mode='RGB'; im.save_render(AUS+'lut.png',scene=sc)
'''
sys.argv=['block',sys.argv[1],sys.argv[2],sys.argv[3]]
exec(compile(s,'b','exec'))
