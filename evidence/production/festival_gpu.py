"""Render one reserved partition. Launch from the festival supervisor in tmux."""
import bpy,sys,time,os
from pathlib import Path
root=Path.cwd()
args=sys.argv[sys.argv.index('--')+1:]
mode,worker=args[0],int(args[1])
assert mode in ['test','movie'] and 0<=worker<=3
s=bpy.context.scene;r=s.render;c=s.cycles
assert r.engine=='CYCLES' and not r.use_sequencer and s.camera and s.frame_end==2100
assert s.sequence_editor.strips[0].sound.packed_file and len(bpy.data.collections['Fireworks'].all_objects)>0
assert all(i.packed_file for i in bpy.data.images if i.filepath and i.type=='IMAGE')
assert r.use_motion_blur and r.fps==60 and r.resolution_x==2560 and r.resolution_y==1440
prefs=bpy.context.preferences.addons['cycles'].preferences;prefs.compute_device_type='OPTIX';prefs.refresh_devices()
for dev in prefs.devices:
 dev.use=dev.type=='OPTIX'
 if dev.use:print('Using',dev.name,dev.id,flush=True)
assert sum(d.use for d in prefs.devices)==1
c.device='GPU';c.denoiser='OPTIX';c.use_denoising=True
r.use_persistent_data=True;r.compositor_device='CPU';r.image_settings.compression=10
r.image_settings.file_format='PNG';r.use_placeholder=False;r.image_settings.color_mode='RGB'
out=root/'Renders'/'Fireworks'
def draw(dest,f):
 s.frame_set(f);r.filepath=str(dest/f'SZ_{f:04d}.png')
 bpy.ops.render.render(write_still=True)
 print('DONE',f,flush=True)
if mode=='test':
 r.resolution_percentage=40;r.use_overwrite=True;c.samples=9;c.adaptive_min_samples=5
 for frame in [2100,1941,557,1361,1856,2054]:draw(root/'Previews',frame)
else:
 r.resolution_percentage=100;c.samples=48;r.use_overwrite=True
 for frame in [1,347,557,908,1361,2100,2054,1941][worker::4]:draw(out/'Stills',frame)
 r.use_overwrite=False;c.samples=24;c.adaptive_min_samples=8;c.adaptive_threshold=.021
 r.filepath=str(out/'Sequence'/'SZ_')
 import fcntl
 # Claim a complete block at a time. With similar cost per worker, 32 frames per block keeps the GPUs balanced.
 blocks=list(range(1,2101,32))
 blocks.sort(key=lambda a:(0 if a>=1760 else 1,a))
 for first in blocks:
  last=min(first+31,2100)
  with open(root/'Logs'/f'lock-{first}','a') as lock:
   try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
   except BlockingIOError:continue
   if all(Path(r.frame_path(frame=f)).is_file() for f in range(first,last+1)):continue
   s.frame_start=first;s.frame_end=last;s.frame_set(first)
   bpy.ops.render.render(animation=True)
   print('BLOCK',first,last,flush=True)
print('FESTIVAL SUCCESS',mode,worker,flush=True)
