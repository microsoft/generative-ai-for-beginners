# Sissejuhatus närvivõrkudesse. Mitmekihiline perceptron

Eelmises jaotises õppisite tundma lihtsaimat närvivõrgu mudelit – ühekihilist perceptroni, lineaarset kahe klassi klassifitseerimise mudelit.

Selles jaotises laiendame seda mudelit paindlikumaks raamistikuks, mis võimaldab meil:

* teostada **mitmeklassilist klassifitseerimist** lisaks kaheklassilisele
* lahendada **regressiooniülesandeid** lisaks klassifitseerimisele
* eraldada klasse, mis ei ole lineaarselt eraldatavad

Loome ka Pythonis oma modulaarse raamistiku, mis võimaldab meil luua erinevaid närvivõrgu arhitektuure.

## Masinõppe formaliseerimine

Alustame Masinõppe probleemi formaliseerimisest. Oletame, et meil on treeningandmestik **X** koos siltidega **Y**, ning peame looma mudeli *f* mis teeb võimalikult täpseid ennustusi. Ennustuste kvaliteeti mõõdab **kaofunktsioon** &lagran;. Sageli kasutatakse järgmisi kaofunktsioone:

* Regressiooniülesande korral, kui peame ennustama arvu, võime kasutada **absoluutviga** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, või **ruutviga** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Klassifitseerimisel kasutame **0-1 kadu** (mis on sisuliselt sama mis **täpsus** mudeli), või **logistiline kadu**.

Ühekihilise perceptroni korral defineeriti funktsioon *f* lineaarfunktsioonina *f(x)=wx+b* (siin *w* on kaalumaatriks, *x* on sisendtunnuste vektor ja *b* on nihkevektor). Erinevate närvivõrgu arhitektuuride korral võib see funktsioon olla keerukama kujuga.

> Klassifitseerimise korral on sageli soovitav, et võrgu väljundiks oleksid vastavate klasside tõenäosused. Suvaliste arvude tõenäosusteks teisendamiseks (nt väljundi normaliseerimiseks), kasutame sageli **softmax** funktsiooni &sigma;, ja funktsioon *f* muutub *f(x)=&sigma;(wx+b)*

Funktsiooni *f* ülal, *w* ja *b* nimetatakse **parameetriteks** &theta;=⟨*w,b*⟩. Antud andmestiku ⟨**X**,**Y**⟩, saame kogu andmestiku üldise vea arvutada parameetrite funktsioonina &theta;.

> ✅ **Närvivõrgu treenimise eesmärk on vähendada viga parameetreid muutes &theta;**

## Gradientlaskumise optimeerimine

On tuntud funktsiooni optimeerimise meetod, mida nimetatakse **gradientlaskumiseks**. Idee seisneb selles, et saame arvutada tuletise (mitmemõõtmelisel juhul nimetatakse seda **gradiendiks**) kaofunktsiooni parameetrite järgi ning muuta parameetreid nii, et viga väheneks. Seda saab vormistada järgmiselt:

* Initsialiseeri parameetrid juhuslike väärtustega w<sup>(0)</sup>, b<sup>(0)</sup>
* Korda järgmist sammu mitu korda:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Treenimise ajal tuleks optimeerimissammud arvutada kogu andmestikku arvestades (pea meeles, et kadu arvutatakse kõigi treeningnäidete summana). Praktikas võtame siiski andmestikust väikesed osad, mida nimetatakse **minipakkideks**, ja arvutame gradiendid andmete alamhulga põhjal. Kuna alamhulk valitakse iga kord juhuslikult, nimetatakse seda meetodit **stohhastiliseks gradientlaskumiseks** (SGD).

## Mitmekihilised perceptronid ja tagasilev

Nagu eespool nägime, suudab ühekihiline võrk klassifitseerida lineaarselt eraldatavaid klasse. Rikkalikuma mudeli loomiseks võime ühendada mitu võrgukihti. Matemaatiliselt tähendab see, et funktsioon *f* oleks keerukama kujuga ja arvutataks mitmes etapis:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Siin, &alpha; on **mittelineaarne aktiveerimisfunktsioon**, &sigma; on softmax-funktsioon ning parameetrid &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Gradientlaskumise algoritm jääb samaks, kuid gradientide arvutamine on keerulisem. Ahela diferentseerimise reegli põhjal saame tuletised arvutada järgmiselt:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Ahela diferentseerimise reeglit kasutatakse kaofunktsiooni parameetrite järgi tuletiste arvutamiseks.

Pange tähele, et kõigi nende avaldiste vasakpoolseim osa on sama, seega saame tuletisi tõhusalt arvutada, alustades kaofunktsioonist ja liikudes arvutusgraafikus „tagasi”. Seetõttu nimetatakse mitmekihilise perceptroni treenimise meetodit **tagasileviks**, või „backpropiks”.



> TODO: pildi viide

> ✅ Käsitleme tagasilevi oma märkmiku näites palju üksikasjalikumalt.  

## Kokkuvõte

Selles õppetunnis lõime oma närvivõrguteegi ning kasutasime seda lihtsa kahemõõtmelise klassifitseerimisülesande lahendamiseks.

## 🚀 Väljakutse

Kaasasolevas märkmikus rakendate ise raamistiku mitmekihiliste perceptronite loomiseks ja treenimiseks. Näete üksikasjalikult, kuidas tänapäevased närvivõrgud töötavad.

Jätkake märkmikuga OwnFramework ja töötage see läbi.



## Kordamine ja iseseisev õppimine

Tagasilevi on tehisintellektis ja masinõppes levinud algoritm, mida tasub põhjalikumalt uurida

## Ülesanne

Selles laboris palutakse teil kasutada selles õppetunnis loodud raamistikku käsitsi kirjutatud MNIST-numbrite klassifitseerimiseks.

* Juhised
* Märkmik

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->