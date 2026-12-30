"""python scripts/depth_maps.py <part> <of> [id…]: hărți de adâncime (Depth Anything V2 Small, CPU) pentru r/img/*.jpg -> out/<id>.png (8 biți, 1024x576, netezite)"""
import sys,glob,os,numpy as np,cv2
from PIL import Image
from transformers import pipeline
A=[a for a in sys.argv[1:] if not a.startswith("src=")]; os.environ.update({"SRC":a[4:] for a in sys.argv if a.startswith("src=")})
p,n=int(A[0]),int(A[1]);only=A[2:]
SRC=os.environ.get("SRC","r/img"); F=sorted(glob.glob(SRC+"/*.jpg"));F=[f for f in F if not only or os.path.basename(f)[:-4] in only][p::n]
pipe=pipeline("depth-estimation",model="depth-anything/Depth-Anything-V2-Small-hf",device=-1)
for f in F:
    d=pipe(Image.open(f).convert("RGB"))["predicted_depth"].squeeze().numpy().astype(np.float32)
    d=(d-d.min())/max(1e-6,d.max()-d.min()); d=cv2.GaussianBlur(cv2.resize(d,(1024,576),interpolation=cv2.INTER_CUBIC),(0,0),3)
    cv2.imwrite("out/"+os.path.basename(f)[:-4]+".png",np.clip(d*255,0,255).astype(np.uint8)); print(f,flush=True)
