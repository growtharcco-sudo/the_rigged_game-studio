"""cover for 089: python3 pipeline3d/cover_089.py <out.png>"""
import sys; import shots_089 as m; from eng import *
t=9.3; f=lambda q: (lambda d: {**d,'prims':np.concatenate([d['prims'],m.moon(q,15.05,1,1,.12)]),'cam':m.cam((0,-24,9.5),(0,24,8.6),60),'parts':d['parts'][:0]})(m.build_at(t)(q)); im=np.ascontiguousarray(render(f,t,8))
s=skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(1080,1920,skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType),im,1080*4); c=s.getCanvas()
c.drawRect(skia.Rect(0,1300,1080,1920),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,1300),(0,1500)],[0x00000000,0xDC000000])))
m.text(c,'WEIRD POKER',540,1455,m.fnt('Mono-Bold',58),(240,230,210)); m.text(c,'BASEBALL',540,1615,m.fnt('Playfair-Black',178),m.GO,glow=.7); m.text(c,'3s AND 9s ARE WILD',540,1712,m.fnt('Inter-Black',66),m.WH)
cv2.imwrite(sys.argv[1],im[:,:,:3])
