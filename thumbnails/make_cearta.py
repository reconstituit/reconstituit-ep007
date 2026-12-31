"""Miniatura „N-A OPRIT!” (proprietarul, 31 dec 2026, 23:15): el și soția se ceartă, mașina trece. Din spate, fără chip."""
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.environ.get("CORE","../../reconstituit-core")+"/montaj")
from miniatura import *
im=lambda:low(base("src/cearta.jpg",0,0,1,.72,1.15),470,.5)
go("ep007_3_n_a_oprit.jpg",im(),[("N-A OPRIT!",30,686,176,RD,"l")])
