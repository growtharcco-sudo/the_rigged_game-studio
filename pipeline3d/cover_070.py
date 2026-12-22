"""cover for 070: python3 pipeline3d/cover_070.py <out.png>"""
import sys; import shots_070 as m; from eng import *
t=46.2; im=np.ascontiguousarray(render(m.build_at(t),t,8))
s=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(1080,1920,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType),im,1080*4); c=s.getCanvas()
c.drawRect(skia.Rect(0,1080,1080,1920),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,1080),(0,1460)],[0x00000000,0xD8000000])))
m.text(c,'THIS DECK HAS',540,1330,m.fnt('Mono-Bold',54),(240,230,210)); m.text(c,'NEVER',540,1492,m.fnt('Playfair-Black',178),m.GO,glow=.7); m.text(c,'EXISTED',540,1650,m.fnt('Playfair-Black',178),m.GO,glow=.7)
cv2.imwrite(sys.argv[1],im[:,:,:3])
