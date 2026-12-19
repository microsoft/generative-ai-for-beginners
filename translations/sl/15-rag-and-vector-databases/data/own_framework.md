# Uvod v nevronske mreže: večplastni perceptron

V prejšnjem razdelku ste spoznali najpreprostejši model nevronske mreže – enoplastni perceptron, linearni model za klasifikacijo v dva razreda.

V tem razdelku bomo ta model razširili v prožnejši okvir, ki nam bo omogočal:

* izvajati **večrazredno klasifikacijo** poleg klasifikacije v dva razreda
* reševati **regresijske probleme** poleg klasifikacijskih
* ločevati razrede, ki niso linearno ločljivi

Razvili bomo tudi lasten modularni okvir v Pythonu, ki nam bo omogočal sestavljanje različnih arhitektur nevronskih mrež.

## Formalizacija strojnega učenja

Začnimo s formalizacijo problema strojnega učenja. Predpostavimo, da imamo učni nabor podatkov **X** z oznakami **Y**, in moramo zgraditi model *f* ki bo dajal čim natančnejše napovedi. Kakovost napovedi merimo s **funkcijo izgube** &lagran;. Pogosto uporabljamo naslednje funkcije izgube:

* Pri regresijskem problemu, ko moramo napovedati število, lahko uporabimo **absolutno napako** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, ali **kvadratno napako** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Za klasifikacijo uporabljamo **izgubo 0–1** (ki je v bistvu enaka **točnosti** modela), ali **logistično izgubo**.

Pri enoplastnem perceptronu je bila funkcija *f* določena kot linearna funkcija *f(x)=wx+b* (pri čemer *w* predstavlja matriko uteži, *x* vektor vhodnih značilk, *b* pa vektor odmikov). Pri različnih arhitekturah nevronskih mrež ima lahko ta funkcija bolj zapleteno obliko.

> Pri klasifikaciji je pogosto zaželeno, da nevronska mreža kot izhod podaja verjetnosti pripadnosti posameznim razredom. Poljubna števila pretvorimo v verjetnosti (npr. tako, da normaliziramo izhod), pri čemer pogosto uporabimo funkcijo **softmax** , funkcija &sigma;, funkcija *f* pa postane *f(x)=&sigma;(wx+b)*

V definiciji funkcije *f* zgoraj *w* in *b* imenujemo **parametra** &theta;=⟨*w,b*⟩. Na podlagi nabora podatkov ⟨**X**,**Y**⟩, lahko izračunamo skupno napako na celotnem naboru kot funkcijo parametrov &theta;.

> ✅ **Cilj učenja nevronske mreže je zmanjšati napako s spreminjanjem parametrov &theta;**

## Optimizacija z gradientnim spustom

Obstaja dobro znana metoda za optimizacijo funkcij, imenovana **gradientni spust**. Ideja je, da lahko izračunamo odvod (v večdimenzionalnem primeru imenovan **gradient**) funkcije izgube glede na parametre in jih spreminjamo tako, da se napaka zmanjšuje. To lahko formaliziramo takole:

* Parametre inicializiramo z naključnimi vrednostmi w<sup>(0)</sup>, b<sup>(0)</sup>
* Naslednji korak večkrat ponovimo:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Med učenjem naj bi se koraki optimizacije izračunavali ob upoštevanju celotnega nabora podatkov (ne pozabite, da se izguba izračuna kot vsota po vseh učnih primerih). V praksi pa uporabimo manjše dele nabora podatkov, imenovane **mini paketi**, in izračunamo gradiente na podlagi podmnožice podatkov. Ker vsakič naključno izberemo drugo podmnožico, se ta metoda imenuje **stohastični gradientni spust** (SGD).

## Večplastni perceptroni in povratno širjenje

Kot smo videli zgoraj, lahko enoplastna mreža klasificira linearno ločljive razrede. Za izgradnjo zmogljivejšega modela lahko združimo več plasti mreže. Matematično to pomeni, da bo funkcija *f* imela bolj zapleteno obliko in se bo izračunavala v več korakih:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Pri tem &alpha; je **nelinearna aktivacijska funkcija**, &sigma; je funkcija softmax, parametri &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritem gradientnega spusta ostane enak, vendar je gradiente težje izračunati. Z uporabo pravila verižnega odvajanja lahko izračunamo odvode takole:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Pravilo verižnega odvajanja uporabimo za izračun odvodov funkcije izgube glede na parametre.

Upoštevajte, da je skrajno levi del vseh teh izrazov enak, zato lahko odvode učinkovito izračunamo tako, da začnemo pri funkciji izgube in se pomikamo »nazaj« po računskem grafu. Zato se metoda učenja večplastnega perceptrona imenuje **povratno širjenje**, ali »backprop«.



> TODO: navedba vira slike

> ✅ Povratno širjenje bomo podrobneje obravnavali v primeru v našem zvezku.  

## Zaključek

V tej lekciji smo izdelali lastno knjižnico za nevronske mreže in jo uporabili za preprosto dvodimenzionalno klasifikacijsko nalogo.

## 🚀 Izziv

V priloženem zvezku boste implementirali lasten okvir za izdelavo in učenje večplastnih perceptronov. Podrobno boste lahko videli, kako delujejo sodobne nevronske mreže.

Odprite zvezek OwnFramework in ga predelajte.



## Pregled in samostojni študij

Povratno širjenje je pogost algoritem, ki se uporablja na področjih UI in strojnega učenja; vredno ga je podrobneje preučiti

## Naloga

V tej laboratorijski vaji uporabite okvir, ki ste ga izdelali v tej lekciji, za klasifikacijo ročno napisanih števk iz nabora MNIST.

* Navodila
* Zvezek

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->