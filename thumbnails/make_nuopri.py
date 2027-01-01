"""Miniatura „NU OPRI!” (2 ian 2027, 00:33): un trecător inventat strigă spre Dacie; perechea strict din spate, fără chip. Fundal Z-Image (src/nuopri_b.jpg), plăcuța estompată."""
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.environ.get("CORE","../../reconstituit-core")+"/montaj")
from miniatura import *
im=cv2.imread("src/nuopri_b.jpg"); y0,y1,x0,x1=660,686,880,962; im[y0:y1,x0:x1]=cv2.GaussianBlur(im[y0:y1,x0:x1],(0,0),9); cv2.imwrite("/tmp/np.jpg",im,[1,96])
b=lambda:low(base("/tmp/np.jpg",.12,.72,.90,.66,1.5),430,.45)
go("ep007_7_nu_opri.jpg",b(),[("NU OPRI!",36,690,214,RD,"l")])
go("ep007_8_sunt_ei.jpg",b(),[("SUNT EI!",36,690,214,RD,"l")])
