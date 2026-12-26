"""cover for 093: python3 pipeline3d/cover_093.py <out.png>"""
import sys; import shots_093 as m; from eng import *
t=2.75; im=np.ascontiguousarray(render(m.build_at(t),t,8))
s=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(1080,1920,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType),im,1080*4); c=s.getCanvas()
c.drawRect(skia.Rect(0,1240,1080,1920),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,1240),(0,1460)],[0x00000000,0xDC000000])))
m.text(c,'WEIRD POKER',540,1440,m.fnt('Mono-Bold',58),(240,230,210)); m.text(c,'CARIBBEAN STUD',540,1570,m.fnt('Playfair-Black',106),m.GO,glow=.7); m.text(c,'THE DEALER CAN SAY NO',540,1680,m.fnt('Inter-Black',62),m.WH)
cv2.imwrite(sys.argv[1],im[:,:,:3])
