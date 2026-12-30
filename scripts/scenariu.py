"""Sursa unică a scenariului ep. 007 (Ceaușescu la autostop, 22 decembrie 1989): capitol | vorbitor | text | ce se mișcă. N narator; fără dialoguri inventate.
python3 scripts/scenariu.py -> voice/lines.json, plans/scenariu.md, ../reconstituit-core/voices/ep007/lines.json"""
import json,pathlib
C={"a":"Doi bătrâni la șosea","b":"Acoperișul","c":"Balta mică","d":"Lanul de orz","e":"Dacia roșie","f":"Dacia neagră","g":"Crizantema 783","h":"Stuful","i":"A patra mașină","j":"Trei zile","k":"Pe dreapta"}
S="""
a|N|Un câmp de orz, lângă Titu. Douăzeci și doi decembrie, o mie nouă sute optzeci și nouă.|3D: câmpul, de sus, șoseaua
a|N|La marginea șoselei, doi bătrâni încearcă să oprească o mașină.|din spate, el cu căciulă, ea în palton
a|N|O mașină trece. Încă una trece.|3D: mașini care nu îi iau
a|N|Cu o oră în urmă, oamenii ăștia conduceau România.|căciula, aproape
a|N|În ziua aceea, Nicolae Ceaușescu a făcut autostopul. L-au luat, pe rând, patru mașini.|3D: patru mașini
a|N|Și fiecare șofer a căutat același lucru: un loc unde să-l lase.|un ochi în oglinda retrovizoare; TITLU
b|N|Cu o noapte înainte, în București au murit zeci de oameni. Fuseseră în stradă, împotriva lui.|lumânări pe caldarâm
b|N|Dimineața, piața din fața Comitetului Central e plină. Înainte de prânz, mulțimea intră în clădire.|arhivă; uși care cedează
b|N|Pe acoperiș așteaptă un elicopter alb. Elicea se învârte deja.|3D: acoperișul, Dauphin
b|N|Urcă el și Elena. Doi oameni din conducerea partidului. Două gărzi. Trei oameni din echipaj.|siluete spre ușă
b|N|Nouă oameni, în șapte locuri. Cu rezervorul plin.|3D: cabina; grafic 9 / 7
b|N|Pilotul se desprinde de acoperiș. Și elicopterul cade.|3D: marginea acoperișului
b|N|Zece, poate doisprezece metri, în gol. Apoi prinde viteză.|3D: căderea și redresarea
b|N|„De data asta am scăpat”, ar fi spus pilotul. „Vedem de acum încolo.”|mâini pe manșă
b|N|E douăsprezece și nouă minute. După douăzeci și patru de ani la putere, pleacă de pe un acoperiș.|grafic: 12:09
c|N|Prima oprire e la Snagov, la palatul de pe lac.|3D: harta; lacul
c|N|Pune mâna pe telefon. Sună în județe. Dolj. Constanța. Cluj. Argeș.|harta; o mână pe receptor
c|N|Caută un loc unde să mai fie ascultat.|firul telefonului
c|N|Când pleacă, cei doi oameni din conducerea partidului rămân jos.|două siluete în pajiște
c|N|În elicopter urcă, în schimb, un pachet alb, mare. Ce era în el nu se știe nici azi.|pachetul, de aproape
c|N|Iar televiziunea a anunțat deja toată țara: dictatorul a fugit.|un televizor alb-negru
d|N|La manșă e Vasile Maluțan, pilotul lui. Și pilotul vrea să scape de el.|casca, din spate
d|N|Îi spune că i-a văzut radarul. Că pot fi doborâți în orice clipă.|3D: ecranul radar
d|N|Unii povestesc că a fost un șiretlic. Alții, că avertismentul chiar i se auzea în căști.|casca, aproape
d|N|Ceaușescu alege pământul.|umbra elicopterului pe câmp
d|N|Puțin după ora unu, coboară într-un lan de orz, lângă Sălcuța. La două sute de metri de șosea.|3D: aterizarea
d|N|Elicopterul pleacă fără ei.|3D: se depărtează; siluete mici
d|N|Pe câmp rămân patru oameni. Până la șosea, conducătorul României merge pe jos.|pantofi în noroi
e|N|O gardă iese în drum și face semn cu mâna.|o mână ridicată
e|N|Se apropie un Mercedes alb. Pleacă fără ei. Vine o Dacie cu patru oameni. Nu are loc.|3D: șoseaua
e|N|După o relatare, trec douăzeci și trei de minute.|grafic: 23 de minute
e|N|Apoi oprește o Dacie roșie.|3D: Dacia roșie
e|N|La volan e un medic care se întoarce de la serviciu. Îl cheamă Nicolae Decă.|mâini pe volan
e|N|Urcă soții Ceaușescu și o singură gardă. Cealaltă rămâne pe marginea drumului.|3D: portierele; silueta rămasă
e|N|Medicul îl are în spate pe omul din toate tablourile.|un cui și urma unui tablou pe perete
e|N|Omul din tablou vorbește despre rezistență. Vrea s-o organizeze la Târgoviște.|3D: harta; Dacia pe drum
e|N|Medicul are altă problemă. Cum scapă de el.|ochii în oglindă
e|N|La Văcărești, trage pe dreapta. Spune că mașina s-a stricat. Că nu mai are benzină.|acul pe zero
e|N|Benzina era la rație. Douăzeci de litri pe lună.|grafic: 20 de litri
e|N|În România lui Ceaușescu, era cea mai bună scuză din lume.|o canistră goală
f|N|În sat, un om are o Dacie neagră. Nicolae Petrișor. Lucrează la protecția plantelor.|3D: Dacia neagră în curte
f|N|A doua mașină. Al doilea șofer care nu l-a chemat.|cheia în contact
f|N|Merg la combinatul de oțeluri din Târgoviște. Ceaușescu crede că muncitorii sunt cu el.|3D: harta; coșurile
f|N|Muncitorii îl huiduie. Apoi iau pietre.|mâini, pietre
f|N|Dacia neagră o ia din loc, cu pietrele după ea.|3D: roata, praful
f|N|Pe drum dispare și ultima gardă. Rămân ei doi. Și un om care se pricepe la plante.|un loc gol pe banchetă
f|N|Petrișor îi duce unde știe el: la un centru pentru plante și semințe, la marginea orașului.|clădirea joasă, sere
f|N|Îi pun în două camere. El, într-una, lângă hol. Ea, în alta, alături.|două uși, un hol
f|N|Omul care hotăra totul în țară așteaptă pe un scaun, să vină cineva.|un scaun, o căciulă pe masă
g|N|La Miliția din Târgoviște sună telefonul. O voce care nu-și spune numele: l-am văzut.|un disc de telefon
g|N|Șefii ezită. Un subofițer spune: „Eu mă duc să-l prind.”|cheile luate de pe birou
g|N|Ia un șofer și o Dacie albă, cu aparat radar. Nu iau nicio armă.|3D: Dacia albă
g|N|Constantin Paise are treizeci și trei de ani. Ion Enache, douăzeci și șase.|două caschete pe bord
g|N|La centru, le spun celor doi că vine mulțimea și că trebuie să plece imediat. Ei urcă.|două portiere
g|N|La podul de lângă combinat, cineva îi recunoaște.|o palmă lipită de geam
g|N|Trei sau patru mașini se iau după ei. Îi lovesc din toate părțile.|3D: urmărirea, de sus
g|N|Mașina Miliției trece pe roșu. O dată. Încă o dată.|un semafor
g|N|În stație, o cheamă Crizantema șapte sute optzeci și trei.|stația radio
g|N|Sediul e plin de oameni care îi caută chiar pe ei. Așa că ies din oraș.|o ușă spartă; 3D: harta
h|N|Se opresc pe un câmp. Acoperă mașina cu paie și cu stuf. La geamuri pun fețe de pernă.|3D: mașina dispare sub stuf
h|N|Detaliile astea vin dintr-o notă scrisă de milițian. Arhiva a publicat-o abia acum, după treizeci și șapte de ani.|foaia
h|N|Cât stau acolo? După o mărturie, o oră și jumătate. După notă, patru ore.|grafic: două ceasuri
h|N|Frica nu se uită la ceas.|răsuflare pe geam
h|N|La trei metri de mașină se oprește un vulpoi. Stă câteva minute. Se uită la ei. Apoi pleacă.|vulpoiul
h|N|Ceaușescu trebuie să iasă puțin. Cere voie. Milițianul îl însoțește câțiva metri.|o portieră întredeschisă
h|N|Se lasă seara. În stuf se aprind două faruri.|farurile se aprind sub stuf
i|N|Ajung la Miliție înainte de șase. Clădirea e devastată. Intră prin curtea din spate.|cioburi; 3D: curtea
i|N|Un subofițer sună la armată: „Obiectivul zero e la noi.”|receptorul
i|N|Când înțelege unde a ajuns, Ceaușescu strigă că a fost trădat.|umbra pe perete
i|N|La șase și jumătate, pleacă pe poarta din spate, într-un ARO. A patra mașină.|3D: ARO
i|N|Drumul durează cinci minute. La capăt e o cazarmă.|3D: farurile, poarta
i|N|De pe acoperiș până la poarta asta au trecut șase ore și douăzeci și șase de minute.|grafic: 6 h 26
j|N|Urmează trei zile. O felie de brânză. Un ceai. Noaptea, focuri de armă. Cei doi se ascund sub paturi.|o cană de tablă; patul
j|N|Elena îl întreabă pe milițian dacă a văzut vreodată oameni slabi, sau morți de foame.|două farfurii goale
j|N|Se ceartă. El îi spune: „Vezi dacă m-am luat după voi, iată unde am ajuns.”|două siluete, spate în spate
j|N|Într-o noapte, îi oferă milițianului cinci milioane de lei, ca să-i scoată de acolo.|o mână care nu ia nimic
j|N|Milițianul avea alt ordin. Dacă lucrurile scăpau de sub control, trebuia să-i omoare.|un toc de pistol pe masă
j|N|N-a mai fost nevoie. Și n-a mai venit nicio mașină.|poarta închisă
j|N|În ziua de Crăciun au fost judecați și împușcați.|curtea goală
k|N|Pilotul găsise un câmp. Medicul, un rezervor gol. Petrișor, o cameră de lângă hol. Milițienii, un petic de stuf.|3D: cele patru locuri
k|N|Niciunul nu l-a înfruntat. Niciunul nu l-a salvat.|oglinda, goală
k|N|Au tras pe dreapta. Și l-au lăsat să coboare.|3D: Dacia roșie pleacă, șoseaua goală
"""
def rows():
    n={}
    for r in S.strip().split("\n"):
        c,v,t,m=r.split("|"); n[c[0]]=n.get(c[0],0)+(len(c)==1); yield dict(id=f"e7{c[0]}{n[c]:02d}" if len(c)==1 else "e7"+c,cap=C[c[0]],cine=v,text=t,misca=m)
V={}
if __name__=="__main__":
    L=list(rows()); r=pathlib.Path(__file__).resolve().parents[1]; (r/"voice").mkdir(exist_ok=True); (r/"plans").mkdir(exist_ok=True); (r/"voice/lines.json").write_text(json.dumps(L,ensure_ascii=False,indent=1)); o=["# Ceaușescu la autostop: scenariul (generat din scripts/scenariu.py)"]; p=None
    for l in L:
        if l["cap"]!=p: p=l["cap"]; o.append(f"\n## {p}")
        o.append(f"- `{l['id']}` {l['text']}\n  _{l['misca']}_")
    (r/"plans/scenariu.md").write_text("\n".join(o)+"\n"); q=r.parent/"reconstituit-core/voices/ep007"; q.mkdir(exist_ok=True); (q/"lines.json").write_text(json.dumps([dict(id=l["id"],text=l["text"],**({"voice":V[l["cine"]]} if l["cine"] in V else {})) for l in L],ensure_ascii=False,indent=1))
    print(len(L),"replici",sum(len(l["text"].split()) for l in L),"cuvinte",sum(len(l["text"]) for l in L),"caractere")
