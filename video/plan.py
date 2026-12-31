"""Planul de cadre al ep. 007 (Ceaușescu la autostop). Sintaxa: core/montaj/dsl.py, tl.py. p_* = 3D (blender/planuri7.py). Oamenii reali: numai din spate, mâini, siluete."""
import dsl,re
T="""
a01 | p_camp*0.2; p_singur@22*0.2
a02 | a02_doi~in
a03 | p_trece*1.2
a04 | a04_caciula
a05 | a05_mana; p_patru@L*0.4
a06 | a06_oglinda~in; r7_loc@un~in*1.6
T | p_drum_s*0.2
b01 | b01_lumanari!flick; b01_ghete@fuseseră
b02 | b02_piata; b02_usa@înainte
b03 | p_acop*0.4
b04 | b04_scara; p_urca@două*0.3
b05 | g:locuri; b05_cabina@cu
b06 | p_cade*0.0
b07 | p_cade2; p_umbra@apoi*0.2
b08 | b08_mansa; d01_casca@Vedem~in*2.2
b09 | g:ora1209; b09_gol@pleacă~out
c01 | p_lac*0.2
c02 | c02_receptor; g:judete@sună
c03 | c03_fir~right
c04 | c04_pajiste
c05 | c05_pachet~in; r7_pachet@ce
c06 | c06_televizor!flick; r7_vecini_tv@Dictatorul
d01 | r7_nuca; r7_bord@pilotul
d02 | g:radar
d03 | r7_fir_casca; d03_cabina@alții
d04 | p_sus2
d05 | p_ateriz*0.6; p_praf+4.4
d05b | d05_aerodrom; r7_maneca@ajuns
d06 | p_pleaca*2.0
d07 | p_camp2; d07_pantofi@până!fog
e01 | e01_semn
e02 | e02_mercedes~left*2.2; p_trece2@vine*1.6
e03 | g:minute23
e04 | p_rosie*2.4
e05 | e05_volan; r7_trusa@îl
e06 | e06_portiera; e06_ramas@cealaltă!fog
e07 | e07_perete~in!dust
e08 | p_drum_r*0.3; g:spre_targoviste@vrea
e09 | r7_maini_volan
e10 | p_dreapta*0.3; e10_ac@că#2~in
e11 | g:litri20
e12 | e12_canistra~in
f01 | f01_curte; f01_petrisor@nicolae
f02 | f02_cheie
f03 | p_neagra*0.4; f03_combinat@ceaușescu!fog
f04 | f04_pietre
f05 | p_roata*0.2
f06 | f06_bancheta~in; f06_semne@Și#2
f07 | p_neagra2; f07_sere@la#2!fog
f08 | f08_hol~in; r7_doua_usi@ea
f09 | f09_scaun~in; r7_caciula@pe
g01 | g01_telefon; r7_cabina@L
g02 | g02_chei
g03 | p_alba*0.4; j05_toc@Nu~left*2.6
g04 | g04_bord~in*2.4; r7_doi@Ionenache
g05 | g05_geam; g05_portiere@ei
g06 | g06_palma
g07 | p_urm*0.3
g08 | p_urm2*0.3; p_semafor@Încă
g09 | g09_statie!flick
g10 | g10_usa; g:fuga@așa
g10b | r7_microfon
h01 | p_stuf*0.3; h01_perna@la
h02 | h02_foaie; r7_cutie_arh@Arhiva; g:ani37@abia
h03 | h03_paie~right; g:doua_ceasuri@o
h04 | h04_abur~in
h05 | h05_vulpe; r7_vulpe@se#2
h06 | h06_portiera; h06_camp@milițianul!fog
h07 | p_faruri*0.6
i01 | i01_cioburi; i01_curte@intră
i02 | i02_receptor
i03 | i03_umbra!flick
i04 | i04_poarta; p_aro@într*0.4
i05 | p_aro_d*0.6
i06 | g:sase26; i06_poarta@6~in
j01 | j01_masa; j01_pat@noaptea~in!dust
j01b | j01_camion; j01_tab@Apoi~in
j02 | j02_farfurii; r7_farfurie@slabi
j03 | j03_spate; r7_cearta2@vezi~in
j04 | j04_mana; r7_palma@ca
j05 | r7_paza; r7_ceas_noapte@dacă
j06 | r7_drum_gol
j07 | j07_curte
k01 | g:patru_locuri; g:patru_locuri2@petrișor; r7_stuf@petic
k02 | k02_oglinda~in
k03 | p_final*0.6; p_final2+3.6
Z | g:end2
"""
T=re.sub(r"(?m)^([a-k]\d\db?) \|",r"e7\1 |",T)
S,ORDINE=dsl.citeste(T); ORDINE=[k for k in ORDINE if k not in("T","Z")]
S["T"][0][3]["title"]=("CEAUȘESCU LA AUTOSTOP","22 decembrie 1989")
TITLU_DUPA="e7a06"; P="e7"; CAPITOLE=[P+x for x in("b01","c01","d01","e01","f01","g01","h01","i01","j01","k01")]; GAP=.62; LEAD=.8
PAUSE={P+k:round(v*1.2,2) for k,v in dict(a02=.7,a03=1.0,a04=1.0,a05=.7,b01=.9,b02=.7,b03=.52,b04=.6,b05=.7,b06=.35,b07=1.4,b08=1.0,c02=.42,c03=.8,c05=1.0,d02=.7,d04=1.2,d05=.8,d06=1.8,e01=.7,e03=.9,e04=2.2,e07=1.1,e09=1.2,e11=.6,f02=.9,f04=.7,f05=1.5,f08=.8,g02=.8,g03=.8,g06=.6,g07=.7,g08=1.3,g09=.6,h01=1.0,h04=1.4,h05=1.1,i02=.9,i03=1.0,i05=1.2,d05b=2.4,j01b=.9,j02=1.0,j03=.9,j04=.8,j05=1.0,j06=1.3,k01=1.0,k02=1.2,k03=4.6).items()}
def lab(k,kind,id_): return {} if k in("T","Z") or kind=="g" else {"lab":"RECONSTITUIRE"}
def D(k,i,**o): S[P+k][i][3].update(o)
D("a01",0,date="22 DECEMBRIE 1989 · LÂNGĂ TITU"); D("b03",0,date="BUCUREȘTI, COMITETUL CENTRAL"); D("c01",0,date="SNAGOV"); D("d05",0,date="SĂLCUȚA, DUPĂ ORA 13"); D("e10",0,date="VĂCĂREȘTI, DÂMBOVIȚA"); D("i04",0,date="TÂRGOVIȘTE, 18:30"); D("j07",0,date="25 DECEMBRIE 1989")
D("e05",0,nume="NICOLAE DECĂ",rol="medic, prima mașină"); D("f01",1,nume="NICOLAE PETRIȘOR",rol="protecția plantelor, a doua mașină")
BG=dict(locuri="b05_cabina",ora1209="b09_gol",judete="",radar="",minute23="e02_mercedes",spre_targoviste="",litri20="e10_ac",fuga="",ani37="h02_foaie",doua_ceasuri="h03_paie",sase26="i06_poarta",patru_locuri="",patru_locuri2="",end2="k02_oglinda")
A=lambda k:P+k
MUZICA=[("heist",A("a01"),-.2,"T",4.4,.05,3.,1),("vault_run",A("b03"),-.2,A("b07"),3.8,1.0,2.5,1),("memory_piano",A("d06"),0,A("e01"),1.0,1.5,2.5,0),("heist",A("e04"),-.2,A("e09"),2.4,.8,2.,0),("heist",A("f03"),1.8,A("f05"),3.6,1.,2.,1),("vault_run",A("g06"),-.2,A("g10"),3.0,.5,3.,1),("memory_piano",A("h03"),0,A("h05"),5.0,2.,3.,-1),("heist",A("i04"),-.2,A("i05"),4.4,1.2,2.4,0),("memory_piano",A("j06"),0,"END",0,2.5,4.5,0)]
LOVITURI=[((A("a04"),.1),.28),(("T",.45),.34),((A("b06"),2.2),.34),((A("b09"),.2),.26),((A("e09"),1.9),.28),((A("g06"),.1),.28),((A("i03"),2.4),.28),((A("j07"),.1),.32)]
AMBIANTE=[]; AMB_ID={}
EFECTE=[('elicopter', 'p_cade2', 0, -17),('elicopter', 'p_sus2', 0, -20),('elicopter', 'p_praf', 0, -18),('vant_camp', 'p_camp2', 0, -28),('dacie', 'p_neagra2', 0, -20),('dacie', 'p_semafor', 0, -20),('dacie', 'p_final2', 0, -24),('elicopter_cab', 'r7_nuca', 0, -23),('elicopter_cab', 'r7_bord', 0, -23),('elicopter_cab', 'r7_fir_casca', 0, -24),('dacie', 'e02_mercedes', 0, -21),('dacie_int', 'r7_doi', 0, -26),('dacie_int', 'r7_maini_volan', 0, -27),('dacie_int', 'r7_trusa', 0, -27),('vant_camp', 'r7_maneca', 0, -28),('statie', 'r7_microfon', 0, -27),('vant_camp', 'r7_stuf', 0, -28),('vant_camp', 'r7_vulpe', 0, -28),('vant_camp', 'r7_drum_gol', 0, -30),("dacie","p_trece",0,-19),("multime","b02_piata",0,-26),("elicopter","p_acop",0,-20),("elicopter","p_urca",0,-17),("elicopter_cab","b05_cabina",0,-24),("elicopter","p_cade",0,-16),("elicopter_cab","b08_mansa",0,-23),("elicopter","p_lac",0,-22),("elicopter_cab","c05_pachet",0,-27),("elicopter_cab","d01_casca",0,-23),("elicopter","p_umbra",0,-20),("elicopter","p_ateriz",0,-17),("elicopter_pleaca","p_pleaca",0,-18),("vant_camp","p_singur",0,-28),("dacie","e02_mercedes",0,-18),("dacie","p_trece2",0,-19),("frana","p_rosie",.4,-21),("dacie_int","e05_volan",0,-27),("dacie","p_drum_r",0,-22),("dacie_int","a06_oglinda",0,-28),("dacie","p_neagra",0,-20),("multime","f03_combinat",0,-25),("pietre","f04_pietre",.2,-22),("dacie","p_roata",0,-19),("telefon","g01_telefon",0,-23),("dacie","p_alba",0,-20),("multime","g05_geam",0,-28),("dacie","p_urm",0,-19),("izbituri","p_urm",.4,-21),("dacie","p_urm2",0,-18),("statie","g09_statie",0,-27),("multime","g10_usa",0,-27),("vant_camp","p_stuf",0,-27),("vant_camp","h04_abur",0,-30),("vant_camp","h05_vulpe",0,-27),("telefon","i02_receptor",0,-32),("dacie","p_aro",0,-20),("dacie","p_aro_d",0,-21),("blindat","j01_tab",0,-24),("dacie","p_final",0,-24)]
