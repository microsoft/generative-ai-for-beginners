# Uvod u neuronske mreže. Višeslojni perceptron

U prethodnom odjeljku upoznali ste najjednostavniji model neuronske mreže – jednoslojni perceptron, linearni model za klasifikaciju u dvije klase.

U ovom ćemo odjeljku proširiti taj model u fleksibilniji okvir koji nam omogućuje da:

* provodimo **višeklasnu klasifikaciju** uz klasifikaciju u dvije klase
* rješavamo **regresijske probleme** uz klasifikaciju
* razdvajamo klase koje nisu linearno odvojive

Razvit ćemo i vlastiti modularni okvir u Pythonu koji će nam omogućiti izradu različitih arhitektura neuronskih mreža.

## Formalizacija strojnog učenja

Započnimo formalizacijom problema strojnog učenja. Pretpostavimo da imamo skup podataka za učenje **X** s oznakama **Y**, i trebamo izgraditi model *f* koji će davati što točnija predviđanja. Kvaliteta predviđanja mjeri se pomoću **funkcije gubitka** &lagran;. Često se koriste sljedeće funkcije gubitka:

* Za regresijski problem, kada trebamo predvidjeti broj, možemo koristiti **apsolutnu pogrešku** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, ili **kvadratnu pogrešku** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Za klasifikaciju koristimo **pogrešku 0-1** (koja je u biti isto što i **točnost** modela), ili **logističku funkciju gubitka**.

Kod jednoslojnog perceptrona funkcija *f* bila je definirana kao linearna funkcija *f(x)=wx+b* (ovdje *w* je matrica težina, *x* je vektor ulaznih značajki, a *b* je vektor pomaka). Za različite arhitekture neuronskih mreža ova funkcija može imati složeniji oblik.

> U slučaju klasifikacije često je poželjno da mreža kao izlaz daje vjerojatnosti pripadnosti odgovarajućim klasama. Za pretvaranje proizvoljnih brojeva u vjerojatnosti (npr. za normalizaciju izlaza), često koristimo funkciju **softmax** funkciju &sigma;, a funkcija *f* postaje *f(x)=&sigma;(wx+b)*

U definiciji funkcije *f* iznad, *w* i *b* nazivaju se **parametrima** &theta;=⟨*w,b*⟩. S obzirom na skup podataka ⟨**X**,**Y**⟩, možemo izračunati ukupnu pogrešku na cijelom skupu podataka kao funkciju parametara &theta;.

> ✅ **✅ Cilj treniranja neuronske mreže jest minimizirati pogrešku mijenjanjem parametara &theta;**

## Optimizacija gradijentnim spustom

Poznata metoda optimizacije funkcije naziva se **gradijentni spust**. Ideja je da možemo izračunati derivaciju (koja se u višedimenzionalnom slučaju naziva **gradijent**) funkcije gubitka s obzirom na parametre te mijenjati parametre tako da se pogreška smanjuje. To se može formalizirati na sljedeći način:

* Inicijalizirajte parametre nekim nasumičnim vrijednostima w<sup>(0)</sup>, b<sup>(0)</sup>
* Mnogo puta ponovite sljedeći korak:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Tijekom treniranja optimizacijske korake treba izračunavati uzimajući u obzir cijeli skup podataka ((imajte na umu da se gubitak izračunava kao zbroj preko svih uzoraka za treniranje)). Međutim, u praksi uzimamo male dijelove skupa podataka koji se nazivaju **mini-grupama**, i izračunavamo gradijente na temelju podskupa podataka. Budući da se podskup svaki put odabire nasumično, takva se metoda naziva **stohastički gradijentni spust** (SGD).

## Višeslojni perceptroni i povratno prostiranje

Jednoslojna mreža, kao što smo vidjeli gore, može klasificirati linearno odvojive klase. Da bismo izgradili bogatiji model, možemo kombinirati nekoliko slojeva mreže. Matematički bi to značilo da funkcija *f* ima složeniji oblik i računa se u nekoliko koraka:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Ovdje, &alpha; je **nelinearna aktivacijska funkcija**, &sigma; je softmax funkcija, a parametri &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritam gradijentnog spusta ostaje isti, ali gradijente će biti teže izračunati. Primjenom pravila ulančavanja derivacija možemo izračunati derivacije na sljedeći način:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Pravilo ulančavanja koristi se za izračunavanje derivacija funkcije gubitka s obzirom na parametre.

Imajte na umu da je krajnji lijevi dio svih tih izraza isti pa možemo učinkovito izračunati derivacije počevši od funkcije gubitka i krećući se „unatrag” kroz računalni graf. Stoga se metoda treniranja višeslojnog perceptrona naziva **povratno prostiranje**, ili „backprop”.



> TODO: citat slike

> ✅ Povratno prostiranje detaljnije ćemo obraditi u primjeru u našoj bilježnici.  

## Zaključak

U ovoj smo lekciji izradili vlastitu biblioteku neuronskih mreža i upotrijebili je za jednostavan dvodimenzionalni zadatak klasifikacije.

## 🚀 Izazov

U priloženoj bilježnici implementirat ćete vlastiti okvir za izradu i treniranje višeslojnih perceptrona. Moći ćete detaljno vidjeti kako funkcioniraju suvremene neuronske mreže.

Prijeđite na bilježnicu OwnFramework i prođite kroz njezin sadržaj.



## Ponavljanje i samostalno učenje

Povratno prostiranje čest je algoritam koji se upotrebljava u umjetnoj inteligenciji i strojnom učenju, a vrijedi ga detaljnije proučiti

## Zadatak

U ovoj vježbi trebate upotrijebiti okvir koji ste izradili u ovoj lekciji za rješavanje klasifikacije rukom pisanih znamenki iz skupa podataka MNIST.

* Upute
* Bilježnica

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->