# Uvod v majhne jezikovne modele za generativno umetno inteligenco za začetnike
Generativna umetna inteligenca je fascinantno področje umetne inteligence, ki se osredotoča na ustvarjanje sistemov, zmožnih ustvarjanja nove vsebine. Ta vsebina lahko sega od besedila in slik do glasbe in celo celotnih navideznih okolij. Ena najzanimivejših uporab generativne umetne inteligence so jezikovni modeli.

## Kaj so majhni jezikovni modeli?

Majhen jezikovni model (SLM) je pomanjšana različica velikega jezikovnega modela (LLM), ki uporablja številna arhitekturna načela in tehnike modelov LLM, vendar zahteva bistveno manj računskih virov. 

SLM-ji so podmnožica jezikovnih modelov, zasnovanih za tvorjenje besedila, podobnega človeškemu. V nasprotju z večjimi modeli, kot je GPT-4, so SLM-ji kompaktnejši in učinkovitejši, zato so idealni za uporabo, pri kateri so računski viri omejeni. Kljub manjši velikosti lahko še vedno opravljajo različne naloge. SLM-ji so običajno izdelani s stiskanjem ali destilacijo modelov LLM, da bi ohranili velik del funkcionalnosti in jezikovnih zmogljivosti izvirnega modela. Zmanjšanje velikosti modela zmanjša njegovo splošno kompleksnost, zaradi česar so SLM-ji učinkovitejši tako glede porabe pomnilnika kot računskih zahtev. Kljub tem optimizacijam lahko SLM-ji še vedno opravljajo širok nabor nalog obdelave naravnega jezika (NLP) :

- Ustvarjanje besedila: tvorjenje smiselnih in kontekstualno ustreznih stavkov ali odstavkov.
- Dopolnjevanje besedila: napovedovanje in dopolnjevanje stavkov na podlagi danega poziva.
- Prevajanje: pretvarjanje besedila iz enega jezika v drugega.
- Povzemanje: skrajševanje dolgih besedil v krajše in lažje razumljive povzetke.

Čeprav je to povezano z nekaterimi kompromisi glede zmogljivosti ali globine razumevanja v primerjavi z večjimi modeli. 

## Kako delujejo majhni jezikovni modeli?
SLM-ji se učijo na velikih količinah besedilnih podatkov. Med učenjem spoznavajo vzorce in strukture jezika, kar jim omogoča tvorjenje slovnično pravilnega in kontekstualno ustreznega besedila. Učenje vključuje:

- Zbiranje podatkov: zbiranje velikih naborov besedil iz različnih virov.
- Predobdelava: čiščenje in urejanje podatkov, da so primerni za učenje.
- Učenje: uporaba algoritmov strojnega učenja za učenje modela razumevanja in tvorjenja besedila.
- Dodatno prilagajanje: prilagajanje modela za izboljšanje njegove zmogljivosti pri določenih nalogah.

Razvoj SLM-jev je skladen z vse večjo potrebo po modelih, ki jih je mogoče uporabljati v okoljih z omejenimi viri, kot so mobilne naprave ali platforme robnega računalništva, kjer so obsežni modeli LLM zaradi velikih zahtev po virih lahko nepraktični. SLM-ji se osredotočajo na učinkovitost in tako uravnotežijo zmogljivost ter dostopnost, kar omogoča širšo uporabo na različnih področjih.

![slm](../../../translated_images/sl/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Učni cilji

V tej lekciji želimo predstaviti znanje o SLM-jih in ga povezati z Microsoft Phi-3, da bi spoznali različne scenarije za besedilno vsebino, vid in MoE.

Ob koncu te lekcije boste znali odgovoriti na naslednja vprašanja:

- Kaj je SLM?
- Kakšna je razlika med SLM in LLM?
- Kaj je družina Microsoft Phi-3/3.5?
- Kako izvajati sklepanje z družino Microsoft Phi-3/3.5?

Ste pripravljeni? Začnimo. Spodnje primerjave Phi-3/3.5 ostajajo učni cilji lekcije.
Učni cilji. Orodje [Foundry Local za diagnostiko besedila](#foundry-local-text-diagnostic)
preverja ločen predpomnjeni model Phi; ne izvaja vaj za vid ali
mešanico strokovnjakov.

## Razlike med velikimi jezikovnimi modeli (LLM-ji) in majhnimi jezikovnimi modeli (SLM-ji)

Tako LLM-ji kot SLM-ji temeljijo na temeljnih načelih verjetnostnega strojnega učenja ter uporabljajo podobne pristope pri arhitekturni zasnovi, metodah učenja, procesih ustvarjanja podatkov in tehnikah vrednotenja modelov. Vendar se ti dve vrsti modelov razlikujeta po več ključnih dejavnikih.

## Uporaba majhnih jezikovnih modelov

SLM-ji imajo širok nabor načinov uporabe, med drugim:

- Klepetalni roboti: zagotavljanje podpore strankam in pogovorno sodelovanje z uporabniki.
- Ustvarjanje vsebine: pomoč piscem z ustvarjanjem zamisli ali celo osnutkov celotnih člankov.
- Izobraževanje: pomoč učencem in študentom pri pisnih nalogah ali učenju novih jezikov.
- Dostopnost: ustvarjanje orodij za osebe z oviranostmi, kot so sistemi za pretvorbo besedila v govor.

**Velikost**
  
Ena glavnih razlik med LLM-ji in SLM-ji je velikost modelov. LLM-ji, kot je ChatGPT (GPT-4), lahko vsebujejo po ocenah 1,76 bilijona parametrov, medtem ko imajo odprtokodni SLM-ji, kot je Mistral 7B, bistveno manj parametrov — približno 7 milijard. To neskladje je predvsem posledica razlik v arhitekturi modelov in postopkih učenja. ChatGPT na primer uporablja mehanizem samopozornosti v okviru kodirnika in dekodirnika, Mistral 7B pa pozornost z drsečim oknom, ki omogoča učinkovitejše učenje v modelu samo z dekodirnikom. Ta arhitekturna razlika močno vpliva na kompleksnost in zmogljivost teh modelov.

**Razumevanje**

SLM-ji so običajno optimizirani za delovanje na določenih področjih, zato so zelo specializirani, vendar je njihova zmožnost širokega kontekstualnega razumevanja na več področjih znanja lahko omejena. LLM-ji si nasprotno prizadevajo za celovitejše posnemanje človeške inteligence. Učijo se na obsežnih in raznolikih naborih podatkov ter so zasnovani tako, da dobro delujejo na različnih področjih, kar jim zagotavlja večjo vsestranskost in prilagodljivost. Zato so LLM-ji primernejši za širši nabor nadaljnjih nalog, kot sta obdelava naravnega jezika in programiranje.

**Računski viri**

Učenje in uvajanje LLM-jev zahtevata veliko virov in pogosto obsežno računsko infrastrukturo, vključno z velikimi gruči grafičnih procesorjev. Za učenje modela, kot je ChatGPT, od začetka bi bilo na primer morda potrebnih na tisoče grafičnih procesorjev, ki bi delovali dalj časa. Nasprotno so SLM-ji zaradi manjšega števila parametrov dostopnejši glede potrebnih računskih virov. Modele, kot je Mistral 7B, je mogoče učiti in izvajati na lokalnih računalnikih z zmernimi zmogljivostmi grafičnih procesorjev, čeprav učenje še vedno zahteva več ur delovanja več grafičnih procesorjev.

**Pristranskost**

Pristranskost je znana težava pri LLM-jih, predvsem zaradi narave učnih podatkov. Ti modeli se pogosto zanašajo na neobdelane, javno dostopne podatke z interneta, ki lahko nekatere skupine premalo zastopajo ali napačno prikazujejo, vključujejo napačno označevanje ali odražajo jezikovno pristranskost zaradi narečij, geografskih razlik in slovničnih pravil. Poleg tega lahko kompleksna arhitektura LLM-jev pristranskost nehote še poveča, ne da bi jo opazili, če modela skrbno dodatno ne prilagodimo. SLM-ji se učijo na bolj omejenih naborih podatkov, specifičnih za posamezno področje, zato so takšni pristranskosti po naravi manj podvrženi, čeprav niso imuni nanjo.

**Sklepanje**

Manjša velikost SLM-jev jim daje pomembno prednost pri hitrosti sklepanja, saj lahko učinkovito ustvarjajo rezultate na lokalni strojni opremi brez obsežne vzporedne obdelave. LLM-ji zaradi svoje velikosti in kompleksnosti pogosto zahtevajo precejšnje vzporedne računske vire, da dosežejo sprejemljiv čas sklepanja. Več sočasnih uporabnikov dodatno upočasni odzivni čas LLM-jev, zlasti pri uvajanju v velikem obsegu.

Če povzamemo: LLM-ji in SLM-ji sicer temeljijo na strojnem učenju, vendar se močno razlikujejo po velikosti modela, potrebnih virih, kontekstualnem razumevanju, dovzetnosti za pristranskost in hitrosti sklepanja. Te razlike določajo njihovo primernost za različne primere uporabe: LLM-ji so vsestranskejši, a zahtevajo več virov, SLM-ji pa so učinkovitejši na specifičnih področjih in potrebujejo manj računskih virov.

***Opomba: V tej lekciji bomo SLM predstavili na primeru Microsoft Phi-3 / 3.5.***

## Predstavitev modelov Phi-3 / družina Phi-3.5

Družina Phi-3 / 3.5 je namenjena predvsem scenarijem uporabe besedila, vida in agentov (MoE) :

### Phi-3 / 3.5 Instruct

Predvsem za ustvarjanje besedila, dopolnjevanje klepeta, pridobivanje informacij iz vsebine in podobno.

**Phi-3-mini**

Jezikovni model z 3,8 milijarde parametrov je bil na voljo v Microsoft Foundry ter distribuiran prek Hugging Face in Ollama. Ponudba, ki jo je gostil Microsoft, je zdaj ukinjena; razpoložljivost prenosljivih uteži in lokalnih izvajalnih okolij je treba preveriti ločeno. Modeli Phi-3 na ključnih primerjalnih preizkusih močno prekašajo jezikovne modele enake in večje velikosti (glejte spodnje rezultate primerjalnih preizkusov; višje vrednosti so boljše). Phi-3-mini prekaša modele, ki so dvakrat večji od njega, Phi-3-small in Phi-3-medium pa prekašata večje modele, vključno z GPT-3.5.

**Phi-3-small in medium**

Phi-3-small s samo 7 milijardami parametrov prekaša GPT-3.5T pri različnih primerjalnih preizkusih jezika, sklepanja, programiranja in matematike.

Phi-3-medium s 14 milijardami parametrov nadaljuje ta trend in prekaša Gemini 1.0 Pro.

**Phi-3.5-mini**

Lahko si ga predstavljamo kot nadgradnjo modela Phi-3-mini. Število parametrov ostaja nespremenjeno, izboljšana pa je podpora za več jezikov (podpora za več kot 20 jezikov: arabščino, kitajščino, češčino, danščino, nizozemščino, angleščino, finščino, francoščino, nemščino, hebrejščino, madžarščino, italijanščino, japonščino, korejščino, norveščino, poljščino, portugalščino, ruščino, španščino, švedščino, tajščino, turščino in ukrajinščino) ​​ter dodana izboljšana podpora za dolg kontekst.

Phi-3.5-mini s 3,8 milijarde parametrov prekaša jezikovne modele enake velikosti in dosega rezultate, primerljive z modeli, ki so dvakrat večji.

### Phi-3 / 3.5 Vision

Model Phi-3/3.5 Instruct si lahko predstavljamo kot zmožnost Phi za razumevanje, Vision pa Phi-ju daje oči za razumevanje sveta.


**Phi-3-Vision**

Phi-3-vision s samo 4,2 milijarde parametrov nadaljuje ta trend in pri splošnih nalogah vizualnega sklepanja, OCR ter razumevanju tabel in diagramov prekaša večje modele, kot sta Claude-3 Haiku in Gemini 1.0 Pro V.


**Phi-3.5-Vision**

Tudi Phi-3.5-Vision je nadgradnja modela Phi-3-Vision, ki dodaja podporo za več slik. Lahko si ga predstavljate kot izboljšavo vida: model ne vidi samo slik, temveč tudi videoposnetke.

Phi-3.5-vision pri nalogah OCR ter razumevanju tabel in grafikonov prekaša večje modele, kot sta Claude-3.5 Sonnet in Gemini 1.5 Flash, pri splošnih nalogah vizualnega sklepanja pa dosega primerljive rezultate. Podpira večslični vhod, tj. sklepanje na podlagi več vhodnih slik


### Phi-3.5-MoE

***mešanica strokovnjakov(MoE)*** omogoča predhodno učenje modelov z veliko manj računske moči, kar pomeni, da lahko z enakim proračunom računskih virov kot pri gostem modelu močno povečate velikost modela ali nabora podatkov. Model MoE bi moral zlasti med predhodnim učenjem doseči enako kakovost kot njegov gosti ustreznik precej hitreje.

Phi-3.5-MoE sestavlja 16 strokovnih modulov s po 3,8 milijarde parametrov. Phi-3.5-MoE z le 6,6 milijarde aktivnih parametrov dosega raven sklepanja, jezikovnega razumevanja in matematike, primerljivo z veliko večjimi modeli

Model družine Phi-3/3.5 lahko uporabljamo glede na različne scenarije. V nasprotju z LLM lahko Phi-3/3.5-mini ali Phi-3/3.5-Vision uvedete v robnih napravah.


## Kako uporabljati modele družine Phi-3/3.5

Modele Phi-3 želimo uporabljati/3.5 v različnih scenarijih. Nato bomo uporabili Phi-3/3.5 glede na različne scenarije.

![phi3](../../../translated_images/sl/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Sklepanje prek API-jev v oblaku

**Modeli Microsoft Foundry**

> **Opomba:** GitHub Models je bil ukinjen konec julija 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) je njegova neposredna zamenjava.

> **Ovira zaradi življenjskega cikla (preverjeno 11. decembra 2026):** Gostovane ponudbe Phi-3/3.5 v Microsoft Foundry so bile ukinjene. Gostovane ponudbe naslednikov Phi-4 bodo ukinjene **17. januarja 2027,**, zato ne ustrezajo roku pregleda predmeta, ki je **11. junija 2027. Ne uvajajte jih kot zamenjav za šest mesecev. Oglejte si** pregled življenjskega cikla ponudnika [življenjskega cikla ponudnika](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Spodnje primerjave prikazujejo prvotne učne scenarije, ne pa aktualnega
priporočila za uvajanje. Prenosljive uteži, lokalna izvajalna okolja in gostovanje
tretjih ponudnikov imajo ločene licence in pravilnike podpore; nobeno od tega ni potrjeno z
datumom ukinitve ponudbe, ki jo je gostil Microsoft.

- Predstavitev: primerjava učinkov Phi-3-mini in Phi-3.5-mini v kitajskih scenarijih

![phi3](../../../translated_images/sl/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/sl/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Vaje v oblaku za besedilo, vid in MoE ostajajo onemogočene, dokler ni preverjena podprta pot gostovanja Phi
za zahtevano obdobje učenja. Model, ki podpira samo besedilo, ne more nadomestiti modela za vid, sklepanje z gostim modelom pa ne prikazuje
MoE. Kuharica
za Phi [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
vsebuje informacije o implementaciji, vendar je treba tudi pri njenih primerih preveriti
zgoraj navedeni življenjski cikel in zmogljivosti.


**NVIDIA NIM**

Poleg kataloga modelov Microsoft Foundry, ki temelji na oblaku, lahko uporabite tudi [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) za izvedbo povezanih klicev. Obiščete lahko NVIDIA NIM in izvedete klice API za družino Phi-3/3.5. NVIDIA NIM (mikrostoritve za sklepanje NVIDIA) je zbirka pospešenih mikrostoritev za sklepanje, ki razvijalcem pomaga učinkovito uvajati modele umetne inteligence v različnih okoljih, vključno z oblaki, podatkovnimi centri in delovnimi postajami.

Tukaj je nekaj ključnih funkcij NVIDIA NIM:

- **Preprosta uvedba:** NIM omogoča uvedbo modelov umetne inteligence z enim samim ukazom, zato jih je preprosto vključiti v obstoječe poteke dela.
- **Optimizirana zmogljivost:** Za nizko zakasnitev in visoko prepustnost uporablja vnaprej optimizirane mehanizme za sklepanje NVIDIA, kot sta TensorRT in TensorRT-LLM.
- **Prilagodljivost:** NIM podpira samodejno prilagajanje velikosti v Kubernetesu, zato lahko učinkovito obravnava različne delovne obremenitve.
- **Varnost in nadzor:** Organizacije lahko ohranijo nadzor nad svojimi podatki in aplikacijami tako, da mikrostoritve NIM gostijo same na lastni upravljani infrastrukturi.
- **Standardni API-ji:** NIM ponuja API-je, ki so standardni v panogi, zato je preprosto ustvarjati in povezovati aplikacije umetne inteligence, kot so klepetalni roboti, pomočniki umetne inteligence in druge.

NIM je del zbirke NVIDIA AI Enterprise, katere cilj je poenostaviti uvedbo in operativno uporabo modelov umetne inteligence ter zagotoviti njihovo učinkovito delovanje na grafičnih procesorjih NVIDIA.

- Predstavitev: uporaba NVIDIA NIM za klic Phi-3.5-Vision-API  [[Kliknite to povezavo](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Lokalno izvajanje/Phi-3.5
Sklepanje v povezavi s Phi-3 ali katerim koli jezikovnim modelom, kot je GPT-3, pomeni ustvarjanje odgovorov ali napovedi na podlagi prejetega vhoda. Ko modelu Phi-3 posredujete poziv ali vprašanje, uporabi naučeno nevronsko mrežo za sklepanje o najverjetnejšem in najustreznejšem odgovoru, tako da analizira vzorce in odnose v podatkih, na katerih se je učil.

**Hugging Face Transformers**
Hugging Face Transformers je zmogljiva knjižnica, zasnovana za obdelavo naravnega jezika (NLP) in druge naloge strojnega učenja. Tukaj je nekaj ključnih informacij o njej:

1. **Vnaprej naučeni modeli**: Ponuja na tisoče vnaprej naučenih modelov za različne naloge, kot so razvrščanje besedil, prepoznavanje poimenovanih entitet, odgovarjanje na vprašanja, povzemanje, prevajanje in ustvarjanje besedil.

2. **Sodelovanje z ogrodji**: Knjižnica podpira več ogrodij globokega učenja, vključno s PyTorch, TensorFlow in JAX. Tako lahko model naučite v enem ogrodju in ga uporabite v drugem.

3. **Večmodalne zmogljivosti**: Poleg NLP Hugging Face Transformers podpira tudi naloge računalniškega vida (npr. razvrščanje slik in zaznavanje predmetov) ter obdelavo zvoka (npr. prepoznavanje govora in razvrščanje zvoka).

4. **Preprosta uporaba**: Knjižnica ponuja API-je in orodja za preprosto prenašanje in dodatno učenje modelov, zato je dostopna tako začetnikom kot strokovnjakom.

5. **Skupnost in viri**: Hugging Face ima živahno skupnost ter obsežno dokumentacijo, vadnice in vodnike, ki uporabnikom pomagajo začeti in čim bolje izkoristiti knjižnico.
[uradna dokumentacija](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) ali njihovem [skladišču GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

To je najpogosteje uporabljena metoda, vendar zahteva tudi pospeševanje z grafičnim procesorjem. Scenariji, kot sta Vision in MoE, namreč zahtevajo veliko izračunov, ki bi se na osrednjem procesorju izvajali zelo počasi, če modeli ne bi bili kvantizirani.


- Predstavitev: uporaba Transformerja za klic Phi-3.5-Instruct [Kliknite to povezavo](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Predstavitev: uporaba Transformerja za klic Phi-3.5-Vision [Kliknite to povezavo](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Predstavitev: uporaba Transformerja za klic Phi-3.5-MoE [Kliknite to povezavo](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) je platforma, zasnovana za lažje lokalno izvajanje velikih jezikovnih modelov (LLM-ji) v vašem računalniku. Podpira različne modele, med drugim Llama 3.1, Phi 3, Mistral in Gemma 2. Platforma poenostavi postopek tako, da uteži modela, konfiguracijo in podatke združi v en sam paket, kar uporabnikom olajša prilagajanje in ustvarjanje lastnih modelov. Ollama je na voljo za macOS, Linux in Windows. Je odlično orodje, če želite preizkušati ali uvesti LLM-je, ne da bi se zanašali na storitve v oblaku. Ollama je najbolj neposredna možnost; zagnati morate le naslednji ukaz.


```bash

ollama run phi3.5

```

### Besedilna diagnostika Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) izvaja
sklepanje na vaši lastni strojni opremi, brez naročnine na oblak ali ključa API za model.
Začetna namestitev, prenos modelov in prenos izvajalnikov zahtevajo
omrežno povezavo in dovolj prostora na disku. Izvajalnik **za izvajanje** je
komponenta izvajalnega okolja, ki zažene model na osrednjem procesorju, grafičnem procesorju ali NPU.

Ta neobvezna diagnostika je bila preverjena z vmesnikom CLI **0.14.0** in predpomnjeno različico za osrednji procesor
različico **`Phi-4-mini-instruct-generic-cpu:5`**. Zahteve prek vmesnikov CLI in OpenAI SDK
so vrnile besedilo. Vmesnika [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
in [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
sta v predogledni različici: njuna dokumentacija dovoljuje spremembe, ki lahko povzročijo nezdružljivost, brez predhodnega obvestila.
**Šestmesečno obdobje podpore ni preverjeno.** To obravnavajte kot trenutno besedilno
diagnostiko, ne pa kot zaključek te lekcije ali nadomestilo za laboratorijske vaje v oblaku.

Namestite izvajalno okolje po navodilih v [vodniku za nastavitev Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Naslednje korake izvedite na svojem računalniku, ne v okolju Codespaces ali
razvojnem vsebniku. V CLI 0.14.0 preverite obstoječi strežnik in izbrani model:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Če se ne izvaja noben strežnik, ga zaženite z ukazom `foundry server start`. Če izbrani
model ni v predpomnilniku, najprej preverite njegovo licenco, velikost prenosa in podprto
strojno opremo. Prenos je ločeno, izrecno dejanje:

```shell
foundry model download phi-4-mini
```

Ko je model v predpomnilniku, poskusite poslati kratko zahtevo. S tem preverite ustvarjanje, ne pa
natančnosti modela ali trajanja podpore:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Nato uporabite okolje Python v okviru tečaja, v katerem je nameščen `openai` paket.
V korenskem imeniku skladišča zaženite [diagnostični program Python](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Skript prebere trenutni povratni naslov strežnika in dejanski ID modela,
ki ga je izbral CLI. Ne prenaša modela, ne zažene strežnika in ne uporablja poverilnic za oblak.
Vrata se lahko med zagoni spremenijo, zato ne kopirajte starega naslova.
Če izbrani model ni v predpomnilniku ali strežnik še ni pripravljen, se izvajanje ustavi z
obrazložitvijo.

Foundry Local uporablja `/v1/chat/completions` lokalni način, ne oblačnega
`/openai/v1/responses` načina. Nadomestni ključ je potreben samo za vmesnik odjemalca OpenAI; ne gre za skrivnost Azure. Sama zamenjava končne točke
ne omogoča prenosa vaj iz tečaja, ki vključujejo zgodovino Responses, vdelave, slike, gostovane agente ali
dodatno učenje. V tej diagnostiki ni bilo preverjeno nobeno lokalno izvajanje vida, MoE ali
orodij.
«

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) je večplatformni pospeševalnik strojnega učenja za sklepanje in učenje. ONNX Runtime for Generative AI (GENAI) je zmogljivo orodje, ki omogoča učinkovito izvajanje generativnih modelov umetne inteligence na različnih platformah. 

## Kaj je ONNX Runtime?
ONNX Runtime je odprtokodni projekt, ki omogoča visoko zmogljivo sklepanje z modeli strojnega učenja. Podpira modele v formatu Open Neural Network Exchange (ONNX) ki je standard za predstavitev modelov strojnega učenja. Sklepanje z ONNX Runtime lahko izboljša uporabniško izkušnjo in zniža stroške. Podpira modele iz ogrodij globokega učenja, kot sta PyTorch in TensorFlow,/Keras, pa tudi iz klasičnih knjižnic strojnega učenja, kot so scikit-learn, LightGBM, XGBoost itd. ONNX Runtime je združljiv z različno strojno opremo, gonilniki in operacijskimi sistemi ter zagotavlja optimalno zmogljivost z uporabo strojnih pospeševalnikov, kjer so na voljo, in z optimizacijami ter pretvorbami grafov.

## Kaj je generativna umetna inteligenca?
Generativna umetna inteligenca se nanaša na sisteme umetne inteligence, ki lahko na podlagi podatkov, na katerih so bili naučeni, ustvarjajo novo vsebino, kot so besedila, slike ali glasba. Primeri so jezikovni modeli, kot je GPT-3, in modeli za ustvarjanje slik, kot je Stable Diffusion. Knjižnica ONNX Runtime for GenAI zagotavlja zanko generativne umetne inteligence za modele ONNX, vključno s sklepanjem z ONNX Runtime, obdelavo logitov, iskanjem in vzorčenjem ter upravljanjem predpomnilnika KV.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI razširja zmogljivosti ONNX Runtime za podporo generativnim modelom umetne inteligence. Tukaj je nekaj ključnih funkcij:

- **Široka podpora platformam:** Deluje na različnih platformah, vključno z Windows, Linux, macOS, Android in iOS.
- **Podpora za modele:** Podpira številne priljubljene generativne modele umetne inteligence, kot so LLaMA, GPT-Neo, BLOOM in drugi.
- **Optimizacija zmogljivosti:** Vključuje optimizacije za različne strojne pospeševalnike, kot so grafični procesorji NVIDIA, grafični procesorji AMD in drugi2.
- **Preprosta uporaba:** Ponuja API-je za preprosto vključitev v aplikacije, kar omogoča ustvarjanje besedil, slik in druge vsebine z minimalno količino kode
- Uporabniki lahko pokličejo visokoravensko metodo() generate ali izvajajo vsako iteracijo modela v zanki, pri čemer ustvarijo en žeton naenkrat in po želji znotraj zanke posodabljajo parametre generiranja.
- ONNX Runtime podpira tudi požrešno iskanje/z žarkom ter vzorčenje TopP in TopK za ustvarjanje zaporedij žetonov, poleg tega pa ima vgrajeno obdelavo logitov, kot so kazni za ponavljanje. Preprosto lahko dodate tudi lastno točkovanje.

## Uvod
Za začetek uporabe ONNX Runtime for GENAI sledite tem korakom:

### Namestite ONNX Runtime:
```Python
pip install onnxruntime
```
### Namestite razširitve Generative AI:
```Python
pip install onnxruntime-genai
```

### Zaženite model: tukaj je preprost primer v Pythonu:
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### Predstavitev: uporaba ONNX Runtime GenAI za klic Phi-3.5-Vision


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


**Drugo**

Poleg referenčnih načinov ONNX Runtime, Ollama in Foundry Local lahko pripravimo tudi referenčno izvedbo kvantiziranih modelov na podlagi načinov, ki jih ponujajo različni proizvajalci. Na primer z ogrodjem Apple MLX in Apple Metal, Qualcomm QNN z NPU, Intel OpenVINO z osrednjim procesorjem/ali grafičnim procesorjem itd. Več vsebine najdete tudi v [kuharski knjigi Phi-3](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Več

Spoznali smo osnove družine Phi-3/3.5, za poglobljeno znanje o SLM pa potrebujemo še več znanja. Odgovore lahko najdete v kuharski knjigi Phi-3. Če želite izvedeti več, obiščite [kuharsko knjigo Phi-3](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->