# Okviri za neuronske mreže

Kao što smo već naučili, za učinkovito treniranje neuronskih mreža trebamo učiniti dvije stvari:

* Operirati nad tenzorima, npr. množiti ih, zbrajati i izračunavati neke funkcije kao što su sigmoid ili softmax
* Izračunati gradijente svih izraza kako bismo mogli provesti optimizaciju gradijentnim spustom



Iako `numpy` biblioteka može obaviti prvi dio, potreban nam je neki mehanizam za izračun gradijenata. U okviru koji smo razvili u prethodnom odjeljku morali smo ručno programirati sve funkcije derivacija unutar `backward` metode koja izvodi propagaciju unatrag. U idealnom slučaju, okvir bi nam trebao omogućiti izračun gradijenata *bilo kojeg izraza* koji možemo definirati.

Još je jedna važna stvar mogućnost izvođenja izračuna na GPU-u ili nekoj drugoj specijaliziranoj računalnoj jedinici, kao što je TPU. Treniranje dubokih neuronskih mreža zahtijeva *mnogo* izračuna, a mogućnost paralelizacije tih izračuna na GPU-ima vrlo je važna.

> ✅ Pojam „paralelizirati” znači raspodijeliti izračune na više uređaja.

Trenutačno su dva najpopularnija okvira za neuronske mreže TensorFlow i PyTorch. Oba nude niskorazinski API za rad s tenzorima na CPU-u i GPU-u. Uz niskorazinski API postoji i API više razine, koji se nazivaju Keras, odnosno PyTorch Lightning.

Niskorazinski API | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
API više razine| Keras| Pytorch

**Niskorazinski API-ji** u oba okvira omogućuju izradu takozvanih **računalnih grafova**. Taj graf definira način izračuna izlaza (obično funkcije gubitka) za zadane ulazne parametre, a može se proslijediti na izračun GPU-u, ako je dostupan. Postoje funkcije za diferenciranje tog računalnog grafa i izračun gradijenata, koji se zatim mogu upotrijebiti za optimizaciju parametara modela.

**API-ji više razine** neuronske mreže uglavnom promatraju kao **niz slojeva**, i znatno olakšavaju sastavljanje većine neuronskih mreža. Treniranje modela obično zahtijeva pripremu podataka, a zatim pozivanje `fit` funkcije koja će obaviti posao.

API više razine omogućuje vam vrlo brzu izradu uobičajenih neuronskih mreža bez brige o mnoštvu detalja. Istodobno, niskorazinski API pruža mnogo veću kontrolu nad postupkom treniranja pa se često upotrebljava u istraživanjima, kada radite s novim arhitekturama neuronskih mreža.

Važno je i razumjeti da oba API-ja možete upotrebljavati zajedno: primjerice, možete razviti vlastitu arhitekturu sloja mreže niskorazinskim API-jem, a zatim je upotrijebiti unutar veće mreže izrađene i trenirane API-jem više razine. Ili možete definirati mrežu API-jem više razine kao niz slojeva, a zatim za optimizaciju upotrijebiti vlastitu niskorazinsku petlju treniranja. Oba API-ja upotrebljavaju iste osnovne koncepte i osmišljena su tako da dobro surađuju.

## Učenje

U ovom tečaju većinu sadržaja nudimo i za PyTorch i za TensorFlow. Možete odabrati okvir koji vam najviše odgovara i proučiti samo odgovarajuće bilježnice. Ako niste sigurni koji okvir odabrati, pročitajte rasprave na internetu o temi **PyTorch u odnosu na TensorFlow**. Možete proučiti i oba okvira kako biste ih bolje razumjeli.

Kad god je to moguće, radi jednostavnosti ćemo upotrebljavati API-je više razine. Međutim, smatramo da je važno razumjeti kako neuronske mreže funkcioniraju od samih temelja, stoga ćemo na početku raditi s niskorazinskim API-jem i tenzorima. No ako želite brzo početi i ne želite potrošiti mnogo vremena na učenje tih pojedinosti, možete ih preskočiti i prijeći izravno na bilježnice s API-jem više razine.

## ✍️ Vježbe: okviri

Nastavite učiti u sljedećim bilježnicama:

Niskorazinski API | Bilježnica za TensorFlow+Keras | PyTorch
--------------|-------------------------------------|--------------------------------
API više razine| Keras | *PyTorch Lightning*

Nakon što savladamo okvire, ponovimo pojam prenaučenosti.

# Prenaučenost

Prenaučenost je iznimno važan pojam u strojnom učenju i vrlo je važno dobro ga razumjeti!

Razmotrimo sljedeći problem aproksimacije pet točaka (prikazanih pomoću `x` na grafovima u nastavku):

!linearni | prenaučeni
-------------------------|--------------------------
**Linearni model, 2 parametra** | **Nelinearni model, 7 parametara**
Pogreška na skupu za treniranje = 5.3 | Pogreška na skupu za treniranje = 0
Pogreška na skupu za validaciju = 5.1 | Pogreška na skupu za validaciju = 20

* Lijevo vidimo dobru aproksimaciju ravnom crtom. Budući da je broj parametara primjeren, model ispravno shvaća raspored točaka.
* Desno je model previše moćan. Budući da imamo samo 5 točaka, a model 7 parametara, može se prilagoditi tako da prolazi kroz sve točke, čime se pogreška na skupu za treniranje svodi na 0. Međutim, to modelu onemogućuje da razumije ispravan obrazac u podacima pa je pogreška na skupu za validaciju vrlo velika.

Vrlo je važno uspostaviti pravu ravnotežu između složenosti modela (broja parametara) i broja primjera za treniranje.

## Zašto dolazi do prenaučenosti

  * Premalo podataka za treniranje
  * Previše moćan model
  * Previše šuma u ulaznim podacima

## Kako prepoznati prenaučenost

Kao što možete vidjeti na gornjem grafu, prenaučenost se može prepoznati po vrlo maloj pogrešci na skupu za treniranje i velikoj pogrešci na skupu za validaciju. Tijekom treniranja obično ćemo vidjeti kako se obje pogreške počinju smanjivati, a zatim se u nekom trenutku pogreška na skupu za validaciju može prestati smanjivati i početi rasti. To je znak prenaučenosti i pokazatelj da bismo vjerojatno u tom trenutku trebali zaustaviti treniranje (ili barem snimiti trenutačno stanje modela).

prenaučenost

## Kako spriječiti prenaučenost

Ako primijetite da dolazi do prenaučenosti, možete učiniti nešto od sljedećeg:

 * Povećati količinu podataka za treniranje
 * Smanjiti složenost modela
 * Upotrijebiti neku tehniku regularizacije, kao što je Dropout, koju ćemo razmotriti kasnije.

## Prenaučenost i kompromis pristranosti i varijance

Prenaučenost je zapravo primjer općenitijeg problema u statistici koji se naziva kompromis pristranosti i varijance. Ako razmotrimo moguće izvore pogreške u našem modelu, možemo uočiti dvije vrste pogrešaka:

* **Pogreške pristranosti** nastaju zato što naš algoritam ne može ispravno obuhvatiti odnos između podataka za treniranje. Do njih može doći zato što naš model nije dovoljno moćan (**nedovoljno prilagođavanje**).
* **Pogreške varijance**, nastaju kada model aproksimira šum u ulaznim podacima umjesto smislenog odnosa (**prenaučenost**).

Tijekom treniranja pogreška pristranosti se smanjuje (dok naš model uči aproksimirati podatke), a pogreška varijance raste. Važno je zaustaviti treniranje, bilo ručno (kada uočimo prenaučenost) ili automatski (uvođenjem regularizacije) kako bi se spriječila prenaučenost.

## Zaključak

U ovoj ste lekciji naučili o razlikama između različitih API-ja dvaju najpopularnijih okvira umjetne inteligencije, TensorFlow i PyTorch. Osim toga, naučili ste o vrlo važnoj temi, prenaučenosti.

## 🚀 Izazov

U priloženim bilježnicama na dnu ćete pronaći „zadatke”; prođite kroz bilježnice i riješite ih.

## Ponavljanje i samostalno učenje

Istražite sljedeće teme:

- TensorFlow
- PyTorch
- Prenaučenost

Postavite si sljedeća pitanja:

- Koja je razlika između TensorFlowa i PyTorcha?
- Koja je razlika između prenaučenosti i nedovoljnog prilagođavanja?

## Zadatak

U ovoj laboratorijskoj vježbi trebate riješiti dva klasifikacijska problema koristeći potpuno povezane mreže s jednim i više slojeva, uz PyTorch ili TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->