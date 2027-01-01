"""Miniatura aleasă (proprietarul, 2 ian 2027, 00:48): „SUNT EI!”, cu perechea îmbrăcată ca în „MAI AU 3 ZILE”. Editare Qwen-Image-Edit (reconstituit-ep001/images/suntei); plăcuța estompată."""
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.environ.get("CORE","../../reconstituit-core")+"/montaj")
from miniatura import *
im=cv2.imread("src/suntei.jpg"); im[456:478,462:524]=cv2.GaussianBlur(im[456:478,462:524],(0,0),7)
yy=np.arange(im.shape[0],dtype=np.float32)[:,None,None]/im.shape[0]; k=1-.42*np.clip(1-yy/.42,0,1)**.9; im=(im*k).clip(0,255).astype(np.uint8); cv2.imwrite("/tmp/se.png",im)
go("ep007_9_sunt_ei.jpg",low(base("/tmp/se.png",.5,.5,1,.66,1.18),470,.45),[("SUNT EI!",32,692,196,RD,"l")])
