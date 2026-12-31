"""Miniatura „MAI AU 3 ZILE” / „CINE I-A TRĂDAT?” (textul nu descrie ce se vede: cerut 23:28) (proprietarul, 31 dec 2026, 23:15): el și soția se ceartă, mașina trece. Din spate, fără chip."""
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,os.environ.get("CORE","../../reconstituit-core")+"/montaj")
from miniatura import *
im=lambda:low(base("src/cearta.jpg",0,0,1,.72,1.15),470,.5)
go("ep007_5_mai_au_3_zile.jpg",im(),[("MAI AU",34,506,112,I,"l"),("3 ZILE",30,690,196,RD,"l")])
go("ep007_6_tradat.jpg",im(),[("CINE I-A",34,484,100,I,"l"),("TRĂDAT?",30,690,186,RD,"l")])
