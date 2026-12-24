"""cover for 087: python3 pipeline3d/cover_087.py <out.png>"""
import sys; import shots_087 as m; from eng import *
t=3.32; im=np.ascontiguousarray(render(m.build_at(t),t,8))
s=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(1080,1920,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType),im,1080*4); c=s.getCanvas()
c.drawRect(skia.Rect(0,1000,1080,1920),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,1000),(0,1400)],[0x00000000,0xDC000000])))
m.text(c,'WEIRD POKER',540,1355,m.fnt('Mono-Bold',58),(240,230,210)); m.text(c,'FOLLOW',540,1500,m.fnt('Playfair-Black',158),m.GO,glow=.7); m.text(c,'THE QUEEN',540,1645,m.fnt('Playfair-Black',158),m.GO,glow=.7); m.text(c,'ONE CARD CHANGES IT ALL',540,1730,m.fnt('Inter-Black',52),m.WH)
cv2.imwrite(sys.argv[1],im[:,:,:3])
