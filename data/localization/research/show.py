from read14 import *
import pymupdf as f
for ix,arg in enumerate(sys.argv[1:]):
 i,j,w,*c=arg.split(':')
 doc=f.open(r[i]['项目内PDF'])
 a=doc[int(j)-1]
 b=a.rect
 if c:b=f.Rect(*[float(v)*z for v,z in zip(c,[b.width,b.height]*2)])
 a.get_pixmap(matrix=f.Matrix(int(w)/b.width,int(w)/b.width),clip=b).save(str(p/f'crop{ix}.png'))
