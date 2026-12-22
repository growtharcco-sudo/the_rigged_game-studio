import sys,importlib; sys.path.insert(0,'/home/claude/the_rigged_game-studio/pipeline3d'); from eng import *; import time
m=importlib.import_module(sys.argv[1]); ts=[float(x) for x in sys.argv[3].split(',')]; sc=float(sys.argv[4]) if len(sys.argv)>4 else 1/3; o=[]
for t in ts:
    a=time.time(); im=render(m.build_at(t),t,4,scale=sc)[:,:,:3].copy(); cv2.putText(im,f'{t:.2f} {time.time()-a:.1f}s',(8,24),0,.6,(255,255,255),1); o.append(im)
c=min(6,len(o)); o+= [np.zeros_like(o[0])]*((-len(o))%c); cv2.imwrite(sys.argv[2],np.vstack([np.hstack(o[i:i+c]) for i in range(0,len(o),c)]))
