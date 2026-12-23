"""cover for 080: python3 pipeline3d/cover_080.py <out.png>"""
import sys; import shots_080 as m; from eng import *
t=43.5; im=np.ascontiguousarray(render(m.build_at(t),t,8))
s=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(1080,1920,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType),im,1080*4); c=s.getCanvas()
c.drawRect(skia.Rect(0,1120,1080,1920),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,1120),(0,1440)],[0x00000000,0xE0000000])))
m.text(c,'THIS COIN IS WORTH',540,1390,m.fnt('Mono-Bold',54),(240,230,210)); m.text(c,'INFINITE',540,1545,m.fnt('Playfair-Black',170),m.GO,glow=.7); m.text(c,'MONEY',540,1700,m.fnt('Playfair-Black',170),m.GO,glow=.7)
cv2.imwrite(sys.argv[1],im[:,:,:3])
