"""python pipeline3d/render3d.py shots_070 <out dir> [shot numbers]. One file per shot, resumable; 1080x1920, 30 fps, H.264 High CRF 14."""
import sys,importlib,time; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from eng import *
def frame(m,t,spp=6):
    im=render(m.build_at(t),t,spp); f_=m.flash(t)
    if f_>.004: im[:,:,:3]=cv2.addWeighted(im[:,:,:3],1-f_,np.full_like(im[:,:,:3],getattr(m,'flashcol',lambda t:(205,232,255))(t)),f_,0)
    c=skia.Canvas(skia.Bitmap()) if False else None; s=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W,H,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType),im,W*4); m.overlay(s.getCanvas(),t); s.flushAndSubmit() if False else None; return im
if __name__=='__main__':
    m=importlib.import_module(sys.argv[1]); out=sys.argv[2]; os.makedirs(out,exist_ok=True); want=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(len(m.SHOTS))
    # split shots into parts of at most 60 frames, so a stopped render loses little
    # STEP: frames per part. LIMIT: stop before starting a part that would run past this many seconds
    STEP=int(os.environ.get('STEP',60)); LIMIT=float(os.environ.get('LIMIT',1e9)); T0=time.time(); last=0; parts=[]
    for k,(a,b,_) in enumerate(m.SHOTS):
        A,B=round(a*30),round(b*30)
        parts+=[(k,x,min(x+STEP,B)) for x in range(A,B,STEP)]
    for k,A,B in parts:
        dst=f'{out}/p{A:05d}.mp4'
        if k not in want or os.path.exists(dst) or A<int(os.environ.get('START',0)) or A>=int(os.environ.get('END',10**9)): continue
        if time.time()-T0+last*1.1>LIMIT: print('time limit, run again to continue'); break
        t0=time.time(); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-profile:v','high','-crf','14','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-video_track_timescale','15360',f'{out}/tmp.mp4'],stdin=subprocess.PIPE)
        for n in range(A,B): p.stdin.write(frame(m,n/30+1e-6).tobytes())
        p.stdin.close(); assert p.wait()==0; os.rename(f'{out}/tmp.mp4',dst); last=time.time()-t0; print(f'shot {k} frames {A}-{B} {(time.time()-t0)/(B-A):.1f}s/frame',flush=True)
