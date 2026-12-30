import sys; sys.path.insert(0,"../reconstituit-core/montaj")
from miniatura import *
R=sys.argv[1]; O="thumbnails/ep007_"
go(O+"1_autostop.jpg",low(base(f"{R}/img/t_autostop.jpg",.9,.05,.80,.52,1.35),380,.5),[("OPREȘTE!",36,652,205,RD,"l")])
go(O+"2_nimeni.jpg",low(base(f"{R}/img/t_autostop.jpg",.6,.12,.93,.52,1.35),380,.5),[("NIMENI",36,690,215,RD,"l")])
