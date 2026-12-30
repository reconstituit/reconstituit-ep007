"""Sursa unică a scenariului ep. 007 (Ceaușescu la autostop, 22 decembrie 1989): capitol | vorbitor | text | ce se mișcă. N narator; fără dialoguri inventate.
python3 scripts/scenariu.py -> voice/lines.json, plans/scenariu.md, ../reconstituit-core/voices/ep007/lines.json"""
import json,pathlib
C={"a":"Doi bătrâni la șosea","b":"Acoperișul","c":"Balta mică","d":"Lanul de orz","e":"Dacia roșie","f":"Dacia neagră","g":"Crizantema 783","h":"Stuful","i":"A patra mașină","j":"Pe dreapta"}
S="""
a|N|Un câmp de orz, lângă Titu. Douăzeci și doi decembrie, o mie nouă sute optzeci și nouă.|3D: câmpul, de sus, șoseaua
a|N|La marginea șoselei, doi bătrâni încearcă să oprească o mașină.|din spate, el cu căciulă, ea în palton
a|N|O mașină trece. Încă una trece.|3D: mașini care nu opresc
a|N|Cu o oră în urmă, oamenii ăștia conduceau România.|căciula, aproape
a|N|În ziua aceea, Nicolae Ceaușescu a făcut autostopul. L-au luat, pe rând, patru mașini.|3D: patru mașini pe un fundal negru
a|N|Și fiecare șofer a căutat același lucru: un loc unde să-l lase.|un ochi în oglinda retrovizoare; TITLU
b|N|Cu o noapte înainte, în București au fost împușcați zeci de oameni.|lumânări pe caldarâm
b|N|Dimineața, piața din fața Comitetului Central e plină. Înainte de prânz, mulțimea intră în clădire.|arhivă; uși care cedează
b|N|Pe acoperiș așteaptă un elicopter alb. Elicea se învârte deja.|3D: acoperișul, Dauphin
b|N|Urcă el și Elena. Doi oameni de partid. Două gărzi. Trei oameni din echipaj.|3D: siluete spre ușă
b|N|Nouă oameni. E prea încărcat. Se ridică greu și se leagănă.|3D: decolarea
b|N|Jos, lumea arată cu degetul spre cer.|mâini ridicate
b|N|E douăsprezece și nouă minute. După douăzeci și patru de ani la putere, pleacă de pe un acoperiș.|grafic: 12:09
c|N|Prima oprire e la Snagov, la palatul de pe lac.|3D: harta, drumul; lacul
c|N|Pune mâna pe telefon. Sună în județe. Dolj. Constanța. Cluj. Argeș.|harta; o mână pe receptor
c|N|Nu întreabă ce e în țară. Caută un loc unde să mai fie ascultat.|firul telefonului
c|N|Când pleacă, cei doi oameni de partid rămân jos. Nu mai e loc pentru ei.|două siluete în pajiște
c|N|Pentru un pachet alb, mare, este. Ce era în el nu s-a aflat nici azi.|pachetul, de aproape
c|N|La douăsprezece patruzeci și șapte, elicopterul o ia spre Pitești.|3D: decolare peste lac
d|N|La manșă e Vasile Maluțan, pilotul lui. Și pilotul vrea să scape de el.|mâini pe manșă
d|N|Îi spune că i-a văzut radarul. Că pot fi doborâți în orice clipă.|3D: ecranul radar
d|N|Unii povestesc că a fost un șiretlic. Alții, că avertismentul chiar i se auzea în căști.|casca, aproape
d|N|Ceaușescu alege pământul.|umbra elicopterului pe câmp
d|N|La unu și nouă minute, coboară într-un lan de orz, lângă Sălcuța.|3D: aterizarea
d|N|Elicopterul pleacă fără ei.|3D: se depărtează; siluete mici
d|N|Pe câmp rămân patru oameni. Și o șosea.|3D: de sus
e|N|Una dintre gărzi iese în drum și face semn cu mâna.|o mână ridicată
e|N|Se apropie un Mercedes alb. Nu pleacă cu el. Vine o Dacie cu patru oameni. Nu mai e loc.|3D: șoseaua
e|N|Trec douăzeci și trei de minute.|grafic: 23 de minute
e|N|Apoi oprește o Dacie roșie.|3D: Dacia roșie
e|N|La volan e un medic care face naveta. Îl cheamă Nicolae Decă.|mâini pe volan
e|N|Îi stă în spate omul din toate tablourile.|un cui și urma unui tablou pe perete
e|N|Televiziunea a anunțat deja că dictatorul a fugit. El vorbește despre rezistență. Vrea s-o organizeze la Târgoviște.|un televizor alb-negru; 3D: Dacia pe drum
e|N|Medicul are altă problemă. Cum scapă de el.|ochii în oglindă
e|N|La Văcărești, trage pe dreapta. Spune că mașina nu mai merge. Că nu mai are benzină.|acul pe zero
e|N|Benzina era la rație. Douăzeci de litri pe lună.|grafic: 20 de litri
e|N|În România lui Ceaușescu, era cea mai bună scuză din lume.|o canistră goală
f|N|În sat, un om are o Dacie neagră. Nicolae Petrișor. Lucrează la protecția plantelor.|3D: Dacia neagră în curte
f|N|Garda îi cere s-o ia din loc. Acum.|cheia în contact
f|N|Merg la combinatul de oțeluri din Târgoviște. Ceaușescu vrea să le vorbească muncitorilor.|3D: harta; coșurile
f|N|Muncitorii îl huiduie. Apoi iau pietre.|mâini, pietre
f|N|Petrișor calcă accelerația.|3D: roata, praful
f|N|Pe drum dispare și ultima gardă. Au rămas doar ei doi. Și un om care se pricepe la plante.|un loc gol pe banchetă
f|N|El îi duce unde știe: la centrul unde lucrează, la marginea orașului.|clădirea joasă, sere
f|N|La două și douăzeci și șase, conducătorul statului așteaptă într-o cameră de lângă hol.|un scaun, o căciulă pe masă
f|N|Cineva de acolo sună la Miliție.|un disc de telefon
g|N|Vine o Dacie albă, cu aparat radar. Doi subofițeri de la circulație. Constantin Paise, treizeci și trei de ani. Ion Enache, douăzeci și șase.|3D: Dacia albă
g|N|Le spun că au ordin să-i apere. Cei doi urcă.|două portiere
g|N|La intersecția de lângă combinat, cineva îi recunoaște.|o față în geam, din spate
g|N|Mașinile se iau după ei. Îi lovesc din toate părțile.|3D: urmărirea, de sus
g|N|Miliția de la circulație trece pe roșu.|un semafor
g|N|În stație, mașina are un nume: Crizantema șapte sute optzeci și trei.|stația radio
g|N|Vor să ajungă la sediu. Dar sediul e plin de oameni care îi caută pe ei.|o ușă spartă
g|N|Așa că ies din oraș. Și opresc într-un stufăriș.|3D: stuful
h|N|Acoperă mașina cu paie și cu stuf. La geamuri pun fețe de pernă.|3D: mașina dispare sub stuf
h|N|Detaliile astea le știm dintr-o notă scrisă de unul dintre milițieni. Arhiva a publicat-o abia luna asta.|foaia
h|N|Prin stație, dau locuri greșite, ca să nu-i găsească nimeni.|grafic: puncte care se mută pe hartă
h|N|Cât stau acolo? Într-o mărturie, o oră și jumătate. În alta, patru ore.|grafic: două ceasuri
h|N|Frica nu se uită la ceas.|răsuflare pe geam
h|N|La un moment dat, lângă mașină se oprește o vulpe. Stă câteva minute. Se uită.|vulpea
h|N|Ceaușescu cere voie să iasă puțin. Cere voie.|o portieră întredeschisă
h|N|Când se lasă seara, vine ordinul: înapoi.|farurile se aprind sub stuf
i|N|Ajung la Miliție înainte de șase. Geamurile sunt sparte.|cioburi
i|N|Când vede poarta unității militare, strigă că a fost trădat.|poarta
i|N|La șase și jumătate, pleacă pe ușa din spate, într-un ARO. A patra mașină.|3D: ARO
i|N|Drumul durează cinci minute.|3D: farurile, strada
i|N|De pe acoperiș până la poarta asta au trecut șase ore și douăzeci și șase de minute.|grafic: 6 h 26
i|N|Urmează trei zile în cazarmă. O felie de brânză. Un ceai. Focuri de armă noaptea.|o cană de tablă
i|N|Milițianul scrie că i s-au oferit cinci milioane de lei, ca să-i scoată de acolo.|o mână care nu ia nimic
i|N|N-a mai venit nicio mașină.|poarta închisă, ninge
j|N|În ziua de Crăciun au fost judecați și împușcați.|curtea goală
j|N|Pilotul găsise un câmp. Medicul, un rezervor gol. Petrișor, o cameră de lângă hol. Milițienii, un stufăriș.|3D: cele patru locuri
j|N|Niciunul nu l-a înfruntat. Niciunul nu l-a salvat.|oglinda, goală
j|N|Au tras pe dreapta. Și l-au lăsat să coboare.|3D: Dacia roșie pleacă, șoseaua goală
"""
def rows():
    n={}
    for r in S.strip().split("\n"):
        c,v,t,m=r.split("|"); n[c[0]]=n.get(c[0],0)+(len(c)==1); yield dict(id=f"e7{c[0]}{n[c]:02d}" if len(c)==1 else "e7"+c,cap=C[c[0]],cine=v,text=t,misca=m)
V={}
if __name__=="__main__":
    L=list(rows()); r=pathlib.Path(__file__).resolve().parents[1]; (r/"voice").mkdir(exist_ok=True); (r/"plans").mkdir(exist_ok=True); (r/"voice/lines.json").write_text(json.dumps(L,ensure_ascii=False,indent=1)); o=["# Dacia pe șine: scenariul (generat din scripts/scenariu.py)"]; p=None
    for l in L:
        if l["cap"]!=p: p=l["cap"]; o.append(f"\n## {p}")
        o.append(f"- `{l['id']}` {l['text']}\n  _{l['misca']}_")
    (r/"plans/scenariu.md").write_text("\n".join(o)+"\n"); q=r.parent/"reconstituit-core/voices/ep007"; q.mkdir(exist_ok=True); (q/"lines.json").write_text(json.dumps([dict(id=l["id"],text=l["text"],**({"voice":V[l["cine"]]} if l["cine"] in V else {})) for l in L],ensure_ascii=False,indent=1))
    print(len(L),"replici",sum(len(l["text"].split()) for l in L),"cuvinte",sum(len(l["text"]) for l in L),"caractere")
