# Įvadas į neuroninius tinklus. Daugiasluoksnis perceptronas

Ankstesniame skyriuje susipažinote su paprasčiausiu neuroninio tinklo modeliu – vienasluoksniu perceptronu, tiesiniu dvejetainės klasifikacijos modeliu.

Šiame skyriuje išplėsime šį modelį ir sukursime lankstesnę sistemą, kuri leis mums:

* atlikti **daugiaklasę klasifikaciją** papildomai prie dviejų klasių klasifikavimo
* spręsti **regresijos uždavinius** papildomai prie klasifikavimo
* atskirti klases, kurios nėra tiesiškai atskiriamos

Taip pat sukursime savo modulinę sistemą Python kalba, kuri leis konstruoti įvairias neuroninių tinklų architektūras.

## Mašininio mokymosi formalizavimas

Pradėkime nuo mašininio mokymosi uždavinio formalizavimo. Tarkime, turime mokymo duomenų rinkinį **X** su žymomis **Y**, ir turime sukurti modelį *f* kuris pateiktų kuo tikslesnes prognozes. Prognozių kokybė matuojama pagal **nuostolio funkciją** &lagran;. Dažnai naudojamos šios nuostolio funkcijos:

* Regresijos uždaviniui, kai reikia nuspėti skaičių, galime naudoti **absoliutinę paklaidą** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, arba **kvadratinę paklaidą** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Klasifikavimo uždaviniams naudojame **0–1 nuostolį** (kuris iš esmės yra toks pat kaip **tikslumas** modelio), arba **logistinį nuostolį**.

Vienasluoksnio perceptrono atveju funkcija *f* buvo apibrėžta kaip tiesinė funkcija *f(x)=wx+b* (čia *w* yra svorių matrica, *x* yra įvesties požymių vektorius, o *b* yra poslinkių vektorius). Skirtingose neuroninių tinklų architektūrose ši funkcija gali būti sudėtingesnės formos.

> Klasifikavimo atveju dažnai pageidaujama, kad tinklo išvestis būtų atitinkamų klasių tikimybės. Norėdami bet kokius skaičius paversti tikimybėmis (pavyzdžiui, normalizuoti išvestį), dažnai naudojame **softmax** funkciją &sigma;, o funkcija *f* tampa *f(x)=&sigma;(wx+b)*

Apibrėžtyje *f* aukščiau *w* ir *b* vadinami **parametrais** &theta;=⟨*w,b*⟩. Turėdami duomenų rinkinį ⟨**X**,**Y**⟩, galime apskaičiuoti bendrą viso duomenų rinkinio paklaidą kaip parametrų funkciją &theta;.

> ✅ **Neuroninio tinklo mokymo tikslas – keičiant parametrus sumažinti paklaidą &theta;**

## Gradiento nusileidimo optimizavimas

Gerai žinomas funkcijų optimizavimo metodas vadinamas **gradiento nusileidimu**. Jo idėja – apskaičiuoti išvestinę (daugiamatėje situacijoje vadinamą **gradientu**) nuostolio funkcijos parametrų atžvilgiu ir keisti parametrus taip, kad paklaida mažėtų. Tai galima užrašyti taip:

* Inicializuokite parametrus atsitiktinėmis reikšmėmis w<sup>(0)</sup>, b<sup>(0)</sup>
* Daug kartų kartokite šį veiksmą:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Mokymo metu optimizavimo žingsniai turėtų būti apskaičiuojami atsižvelgiant į visą duomenų rinkinį (atminkite, kad nuostolis apskaičiuojamas kaip visų mokymo pavyzdžių suma). Tačiau praktikoje imame nedideles duomenų rinkinio dalis, vadinamas **minipartijomis**, ir apskaičiuojame gradientus pagal duomenų poaibį. Kadangi poaibis kiekvieną kartą parenkamas atsitiktinai, šis metodas vadinamas **stochastiniu gradiento nusileidimu** (SGD).

## Daugiasluoksniai perceptronai ir atgalinis sklidimas

Kaip matėme aukščiau, vienasluoksnis tinklas gali klasifikuoti tiesiškai atskiriamas klases. Norėdami sukurti turtingesnį modelį, galime sujungti kelis tinklo sluoksnius. Matematiškai tai reikštų, kad funkcija *f* būtų sudėtingesnės formos ir būtų apskaičiuojama keliais žingsniais:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Čia &alpha; yra **netiesinė aktyvavimo funkcija**, &sigma; yra softmax funkcija, o parametrai &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Gradiento nusileidimo algoritmas išliktų toks pat, tačiau apskaičiuoti gradientus būtų sudėtingiau. Taikydami grandinės išvestinės skaičiavimo taisyklę, galime apskaičiuoti išvestines taip:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Grandinės išvestinės skaičiavimo taisyklė naudojama nuostolio funkcijos išvestinėms parametrų atžvilgiu apskaičiuoti.

Atkreipkite dėmesį, kad visų šių išraiškų kairioji dalis yra vienoda, todėl galime veiksmingai skaičiuoti išvestines pradėdami nuo nuostolio funkcijos ir „judėdami atgal“ skaičiavimo grafu. Todėl daugiasluoksnio perceptrono mokymo metodas vadinamas **atgaliniu sklidimu**, arba „atgaliniu sklidimu“ (angl. backprop).



> TODO: paveikslėlio nuoroda

> ✅ Atgalinį sklidimą daug išsamiau aptarsime užrašinės pavyzdyje.  

## Išvados

Šioje pamokoje sukūrėme savo neuroninių tinklų biblioteką ir panaudojome ją paprastam dvimačiam klasifikavimo uždaviniui spręsti.

## 🚀 Iššūkis

Pridedamoje užrašinėje įgyvendinsite savo sistemą, skirtą daugiasluoksniams perceptronams kurti ir mokyti. Galėsite išsamiai pamatyti, kaip veikia šiuolaikiniai neuroniniai tinklai.

Atverkite OwnFramework užrašinę ir atlikite joje pateiktas užduotis.



## Apžvalga ir savarankiškas mokymasis

Atgalinis sklidimas yra dažnai dirbtiniame intelekte ir mašininiame mokymesi naudojamas algoritmas, kurį verta išsamiau išstudijuoti

## Užduotis

Šiame praktiniame darbe turėsite panaudoti šioje pamokoje sukurtą sistemą MNIST ranka rašytų skaitmenų klasifikavimo uždaviniui spręsti.

* Instrukcijos
* Užrašinė

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->