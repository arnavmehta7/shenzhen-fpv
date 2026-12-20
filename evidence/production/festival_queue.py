"""Supervise an independent, resumable QHD pass in tmux, using only GPUs 0 and 3."""
from pathlib import Path
import shutil,time,sys,os,hashlib,struct,subprocess as sp,datetime,json
root=Path.cwd()
assert root==Path('/REDACTED/Fireworks')
app=root.parent/'blender-5.3.1-linux-x64'/'blender'
src=root/'Shenzhen_Night_Architecture_QHD.blend'
base=root/'Shenzhen_Night_Photography_QHD.blend'
film=root/'Shenzhen_Night_Fireworks_QHD.blend'
out=root/'Renders'/'Fireworks';log=root/'Logs'
def note(msg):
 msg=datetime.datetime.now(datetime.timezone.utc).strftime('%F %T UTC  ')+msg
 print(msg,flush=True)
 (log/'festival.tmp').write_text(msg+'\n');(log/'festival.tmp').rename(log/'festival.status')
def checksum(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def submit(blend,scr,tag,g,args=[]):
 env=dict(os.environ,CUDA_VISIBLE_DEVICES=str(g),CUDA_DEVICE_ORDER='PCI_BUS_ID')
 f=open(log/(tag+'.log'),'w')
 with f:
  return sp.Popen([str(app),'--background','--factory-startup','--disable-autoexec','-t','12',str(blend),'--python-exit-code','1','-P',str(root/'Scripts'/scr),'--',*args],env=env,stdout=f,stderr=sp.STDOUT)
def verify(p,w=2560,h=1440):
 if not p.is_file() or p.stat().st_size<8096:return False
 with p.open('rb') as f:
  data=f.read(24);f.seek(-12,2)
  return data[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',data[16:24])==(w,h) and f.read()==b'\0\0\0\0IEND\xaeB`\x82'
def encode():
 target=out/'Shenzhen_Night_Fireworks_1440p60.mp4'
 tmp=target.with_suffix('.encoding.mp4')
 assert not target.exists()
 note('Encoding 2100 Cycles frames and original stereo score')
 ff=str(root.parent/'bin'/'ffmpeg')
 sp.run([ff,'-v','error','-nostdin','-y','-xerror','-framerate','60','-start_number','1','-i',str(out/'Sequence/SZ_%04d.png'),'-i',str(root/'Assets/Futian_After_Dark.wav'),'-map','0:v:0','-map','1:a:0','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1','-c:v','libx264','-preset','medium','-threads','16','-profile:v','high','-level:v','5.1','-g','120','-crf','14','-maxrate','85M','-bufsize','135M','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-c:a','aac','-b:a','320k','-ar','48000','-ac','2','-af','volume=-3dB','-t','35','-movflags','+faststart','-metadata','title=Shenzhen • Futian After Dark | Fireworks','-metadata','comment=© OpenStreetMap contributors, ODbL. Relief derived from Copernicus GLO-30.',str(tmp)],check=True)
 info=json.loads(sp.check_output(['ffprobe','-v','error','-count_frames','-show_entries','format=duration,size:stream=codec_name,width,height,avg_frame_rate,nb_read_frames,duration,channels,sample_rate','-of','json',str(tmp)]))
 v,a=info['streams'];assert (v['width'],v['height'],v['avg_frame_rate'],int(v['nb_read_frames']))==(2560,1440,'60/1',2100)
 assert a['channels']==2 and int(a['sample_rate'])==48000 and all(abs(float(d['duration'])-35)<.001 for d in (a,v,info['format']))
 pts=sorted(float(i) for i in sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts_time','-of','csv=p=0',str(tmp)]).splitlines() if i)
 assert len(pts)==2100 and max(abs(i/60-x) for i,x in enumerate(pts))<.000002
 info['sha256']=checksum(tmp);target.with_suffix('.json').write_text(json.dumps(info,indent=2));tmp.rename(target)
 note('Complete and verified '+str(target))
def run(mode):
 if mode=='base':
  assert checksum(src)=='c762362bb59dcc432f8630041c95cd0ed63d58d0dd9fcf892ee879305c524060'
  note('Building vehicle, glass and lighting revisions')
  assert submit(src,'night_photography.py','base',0).wait()==0 and base.exists()
  note('Photographic base built')
 elif mode=='test':
  assert base.is_file() and not (log/'approved.sha256').exists()
  note('Building civic architecture and animated fireworks')
  assert submit(base,'civic_festival.py','build',0).wait()==0 and film.exists()
  note('OptiX look tests')
  assert submit(film,'festival_gpu.py','test',3,['test','0']).wait()==0
  for f in [2100,1941,557,1361,1856,2054]:assert verify(root/'Previews'/f'SZ_{f:04}.png',1024,576)
  ident=checksum(film);(log/'preview.sha256').write_text(ident);note('OptiX previews ready '+ident)
 elif mode=='movie':
  assert (log/'approved.sha256').read_text()==(log/'preview.sha256').read_text()==checksum(film)
  prev=root.parent/'Renders'/'Architecture'/'Shenzhen_Night_Architecture_1440p60.mp4'
  while not prev.is_file():
   n=len(list((prev.parent/'Sequence').glob('SZ_*.png')))
   note(f'Queued behind Architecture ({n} of 2100). Reserved GPUs 0 and 3.')
   status=(root.parent/'Logs'/'architecture.status').read_text()
   if 'Error ' in status and not any('optix_production' in p or 'optix_help' in p for p in sp.getoutput('ps -eo args').splitlines() if 'blender' in p):break
   time.sleep(20)
  assert shutil.disk_usage(root).free>25*1024**3
  assert (log/'approved.sha256').read_text()==checksum(film)
  procs=[submit(film,'festival_gpu.py',f'movie-{i}',g,['movie',str(i)]) for i,g in enumerate((0,3,0,3))]
  while any(p.poll() is None for p in procs):
   n=len(list((out/'Sequence').glob('SZ_*.png')))
   note(f'Fireworks • OptiX • 2560 × 1440 • {n}/2100')
   time.sleep(15)
  assert sum(p.returncode==0 for p in procs)>0
  assert all(verify(out/'Sequence'/f'SZ_{i:04}.png') for i in range(1,2101))
  assert all(verify(out/'Stills'/f'SZ_{i:04}.png') for i in (1,347,557,908,1361,2100,2054,1941))
  encode()
 else:raise ValueError(mode)
try:run(sys.argv[1])
except Exception as err:
 note('Stopped. Inspect log for '+repr(err));raise

