"""cover for 081: python3 pipeline3d/cover_081.py <out.png>"""
import sys; import shots_081 as m; from eng import *
t=.12; im=np.ascontiguousarray(render(m.build_at(t),t,8))
s=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(1080,1920,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType),im,1080*4); c=s.getCanvas()
c.drawRect(skia.Rect(0,1080,1080,1920),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,1080),(0,1420)],[0x00000000,0xD0000000])))
m.text(c,'THE CASINO ROBBED BY ITS',540,1400,m.fnt('Mono-Bold',52),(240,230,210)); m.text(c,'FISH',540,1555,m.fnt('Playfair-Black',178),m.GO,glow=.7); m.text(c,'TANK',540,1712,m.fnt('Playfair-Black',178),m.GO,glow=.7)
cv2.imwrite(sys.argv[1],im[:,:,:3])
