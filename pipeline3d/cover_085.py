"""cover for 085: python3 pipeline3d/cover_085.py <out.png>"""
import sys; import shots_085 as m; from eng import *
t=1.2; im=np.ascontiguousarray(render(m.build_at(t),t,8))
s=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(1080,1920,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType),im,1080*4); c=s.getCanvas()
c.drawRect(skia.Rect(0,1000,1080,1920),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,1000),(0,1400)],[0x00000000,0xDC000000])))
m.text(c,'INSIDE EVERY CASINO',540,1405,m.fnt('Mono-Bold',54),(240,230,210)); m.text(c,'BLACK',540,1545,m.fnt('Playfair-Black',170),m.GO,glow=.7); m.text(c,'HOLE',540,1702,m.fnt('Playfair-Black',170),m.GO,glow=.7)
cv2.imwrite(sys.argv[1],im[:,:,:3])
