# Uvod v majhne jezikovne modele za generativno umetno inteligenco za začetnike
Generativna umetna inteligenca je fascinantno področje umetne inteligence, ki se osredotoča na ustvarjanje sistemov, zmožnih ustvarjati novo vsebino. Ta vsebina je lahko vse od besedil in slik do glasbe ter celo celotnih virtualnih okolij. Ena najzanimivejših uporab generativne umetne inteligence je na področju jezikovnih modelov.

## Kaj so majhni jezikovni modeli?

Majhen jezikovni model (SLM) je pomanjšana različica velikega jezikovnega modela (LLM), ki uporablja številna arhitekturna načela in tehnike LLM-jev, vendar ima bistveno manjši računski odtis. 

SLM-ji so podskupina jezikovnih modelov, zasnovanih za ustvarjanje človeku podobnih besedil. V nasprotju z večjimi modeli, kot je GPT-4, so SLM-ji kompaktnejši in učinkovitejši, zato so idealni za aplikacije z omejenimi računskimi viri. Kljub manjši velikosti lahko še vedno opravljajo različne naloge. SLM-ji so običajno zgrajeni s stiskanjem ali destilacijo LLM-jev, pri čemer želijo ohraniti znaten del funkcionalnosti in jezikovnih zmožnosti izvirnega modela. Zmanjšanje velikosti modela zmanjša njegovo splošno kompleksnost, zato so SLM-ji učinkovitejši tako glede porabe pomnilnika kot računskih zahtev. Kljub tem optimizacijam lahko SLM-ji še vedno opravljajo številne naloge obdelave naravnega jezika (NLP):

- Ustvarjanje besedila: Ustvarjanje smiselnih in kontekstualno ustreznih stavkov ali odstavkov.
- Dopolnjevanje besedila: Napovedovanje in dokončevanje stavkov na podlagi podane iztočnice.
- Prevajanje: Pretvarjanje besedila iz enega jezika v drugega.
- Povzemanje: Strnjevanje dolgih besedil v krajše, lažje berljive povzetke.

Čeprav pri tem v primerjavi z večjimi modeli pride do določenih kompromisov glede zmogljivosti ali globine razumevanja. 

## Kako delujejo majhni jezikovni modeli?
SLM-ji se učijo na ogromnih količinah besedilnih podatkov. Med učenjem se naučijo vzorcev in struktur jezika, kar jim omogoča ustvarjanje besedila, ki je slovnično pravilno in kontekstualno ustrezno. Postopek učenja vključuje:

- Zbiranje podatkov: Zbiranje velikih naborov besedilnih podatkov iz različnih virov.
- Predobdelava: Čiščenje in urejanje podatkov, da postanejo primerni za učenje.
- Učenje: Uporaba algoritmov strojnega učenja za učenje modela razumevanja in ustvarjanja besedila.
- Dodatno prilagajanje: Prilagajanje modela za izboljšanje njegove zmogljivosti pri določenih nalogah.

Razvoj SLM-jev je skladen z naraščajočo potrebo po modelih, ki jih je mogoče namestiti v okoljih z omejenimi viri, kot so mobilne naprave ali platforme za robno računalništvo, kjer je uporaba LLM-jev polne velikosti zaradi njihovih velikih zahtev po virih morda nepraktična. SLM-ji se osredotočajo na učinkovitost in uravnotežujejo zmogljivost ter dostopnost, s čimer omogočajo širšo uporabo na različnih področjih.

![slm](../../../translated_images/sl/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Učni cilji

V tej lekciji želimo predstaviti znanje o SLM-jih ter ga povezati z Microsoft Phi-3, da bi spoznali različne primere uporabe pri besedilnih vsebinah, vidu in MoE.

Ob koncu te lekcije boste znali odgovoriti na naslednja vprašanja:

- Kaj je SLM?
- Kakšna je razlika med SLM in LLM?
- Kaj je družina Microsoft Phi-3/3.5?
- Kako izvesti sklepanje z družino Microsoft Phi-3/3.5?

Ste pripravljeni? Začnimo.

## Razlike med velikimi jezikovnimi modeli (LLM) in majhnimi jezikovnimi modeli (SLM)

Tako LLM-ji kot SLM-ji temeljijo na temeljnih načelih verjetnostnega strojnega učenja ter uporabljajo podobne pristope pri arhitekturni zasnovi, metodah učenja, postopkih ustvarjanja podatkov in tehnikah vrednotenja modelov. Vendar ti dve vrsti modelov razlikuje več ključnih dejavnikov.

## Uporaba majhnih jezikovnih modelov

SLM-ji se uporabljajo na številnih področjih, med drugim za:

- Klepetalne robote: Zagotavljanje podpore strankam in pogovorno komuniciranje z uporabniki.
- Ustvarjanje vsebine: Pomoč piscem z ustvarjanjem zamisli ali celo osnutkov celotnih člankov.
- Izobraževanje: Pomoč učencem in študentom pri pisnih nalogah ali učenju novih jezikov.
- Dostopnost: Ustvarjanje orodij za osebe z oviranostmi, kot so sistemi za pretvorbo besedila v govor.

**Velikost**
  
Ena glavnih razlik med LLM-ji in SLM-ji je velikost modelov. LLM-ji, kot je ChatGPT (GPT-4), lahko vsebujejo po ocenah 1,76 bilijona parametrov, medtem ko so odprtokodni SLM-ji, kot je Mistral 7B, zasnovani z bistveno manj parametri — približno 7 milijardami. To neskladje je predvsem posledica razlik v arhitekturi modelov in postopkih učenja. ChatGPT na primer uporablja mehanizem samopozornosti v okviru kodirniško-dekodirne arhitekture, medtem ko Mistral 7B uporablja pozornost z drsečim oknom, ki omogoča učinkovitejše učenje v modelu, ki uporablja samo dekoder. Ta arhitekturna razlika močno vpliva na kompleksnost in zmogljivost teh modelov.

**Razumevanje**

SLM-ji so običajno optimizirani za zmogljivost na določenih področjih, zato so zelo specializirani, vendar so lahko omejeni pri zagotavljanju širokega kontekstualnega razumevanja na več področjih znanja. Nasprotno pa si LLM-ji prizadevajo posnemati človeku podobno inteligenco na širši ravni. Učijo se na obsežnih in raznolikih naborih podatkov ter so zasnovani tako, da dobro delujejo na različnih področjih, kar jim zagotavlja večjo vsestranskost in prilagodljivost. Zato so LLM-ji primernejši za širši nabor nadaljnjih nalog, kot sta obdelava naravnega jezika in programiranje.

**Računske zmogljivosti**

Učenje in uvajanje LLM-jev zahtevata veliko virov, pogosto tudi znatno računsko infrastrukturo, vključno z velikimi gruči grafičnih procesorjev. Učenje modela, kot je ChatGPT, od začetka lahko na primer zahteva na tisoče grafičnih procesorjev v daljšem časovnem obdobju. Nasprotno so SLM-ji zaradi manjšega števila parametrov dostopnejši z vidika računskih virov. Modele, kot je Mistral 7B, je mogoče učiti in izvajati na lokalnih računalnikih z zmogljivostmi grafičnega procesorja srednjega razreda, čeprav učenje na več grafičnih procesorjih še vedno traja več ur.

**Pristranskost**

Pristranskost je znana težava pri LLM-jih, predvsem zaradi narave učnih podatkov. Ti modeli se pogosto zanašajo na surove, javno dostopne podatke z interneta, ki lahko nekatere skupine premalo zastopajo ali napačno prikazujejo, vključujejo napačno označevanje ali odražajo jezikovne pristranskosti, na katere vplivajo narečja, geografske razlike in slovnična pravila. Poleg tega lahko kompleksnost arhitektur LLM-jev nehote še poveča pristranskost, ki lahko ostane neopažena brez skrbnega dodatnega prilagajanja. SLM-ji pa so zaradi učenja na bolj omejenih, za posamezna področja značilnih naborih podatkov sami po sebi manj dovzetni za takšne pristranskosti, čeprav nanje niso imuni.

**Sklepanje**

Manjša velikost SLM-jev jim daje veliko prednost pri hitrosti sklepanja, saj lahko učinkovito ustvarjajo rezultate na lokalni strojni opremi brez potrebe po obsežni vzporedni obdelavi. Nasprotno pa LLM-ji zaradi svoje velikosti in kompleksnosti za doseganje sprejemljivega časa sklepanja pogosto potrebujejo znatne vzporedne računske vire. Sočasna uporaba s strani več uporabnikov dodatno upočasni odzivni čas LLM-jev, zlasti pri uporabi v velikem obsegu.

Če povzamemo, tako LLM-ji kot SLM-ji temeljijo na strojnem učenju, vendar se bistveno razlikujejo po velikosti modela, zahtevah glede virov, kontekstualnem razumevanju, dovzetnosti za pristranskost in hitrosti sklepanja. Te razlike odražajo njihovo primernost za različne primere uporabe: LLM-ji so bolj vsestranski, vendar zahtevajo veliko virov, medtem ko SLM-ji zagotavljajo učinkovitejše delovanje na določenih področjih in zahtevajo manj računskih virov.

***Opomba: V tej lekciji bomo SLM predstavili na primeru Microsoft Phi-3 / 3.5.***

## Predstavitev družine Phi-3 / Phi-3.5

Družina Phi-3 / 3.5 je namenjena predvsem besedilnim, vidnim in agentskim (MoE) primerom uporabe:

### Phi-3 / 3.5 Instruct

Namenjen je predvsem ustvarjanju besedila, dopolnjevanju pogovorov in pridobivanju informacij iz vsebine itd.

**Phi-3-mini**

Jezikovni model s 3,8 milijarde parametrov je na voljo na Microsoft Foundry, Hugging Face in Ollama. Modeli Phi-3 na ključnih primerjalnih testih bistveno prekašajo jezikovne modele z enakim ali večjim številom parametrov (glejte spodnje rezultate primerjalnih testov; višje vrednosti so boljše). Phi-3-mini prekaša modele, ki so dvakrat večji od njega, Phi-3-small in Phi-3-medium pa prekašata večje modele, vključno z GPT-3.5.

**Phi-3-small in medium**

Phi-3-small s samo 7 milijardami parametrov prekaša GPT-3.5T pri različnih primerjalnih testih s področja jezika, sklepanja, programiranja in matematike.

Phi-3-medium s 14 milijardami parametrov nadaljuje ta trend in prekaša Gemini 1.0 Pro.

**Phi-3.5-mini**

Lahko si ga predstavljamo kot nadgradnjo Phi-3-mini. Število parametrov ostaja nespremenjeno, vendar podpira več jezikov (več kot 20 jezikov: arabščino, kitajščino, češčino, danščino, nizozemščino, angleščino, finščino, francoščino, nemščino, hebrejščino, madžarščino, italijanščino, japonščino, korejščino, norveščino, poljščino, portugalščino, ruščino, španščino, švedščino, tajščino, turščino in ukrajinščino) ​​ter zagotavlja boljšo podporo za dolgi kontekst.

Phi-3.5-mini s 3,8 milijarde parametrov prekaša jezikovne modele enake velikosti in dosega primerljive rezultate z modeli, ki so dvakrat večji.

### Phi-3 / 3.5 Vision

Model Instruct iz družine Phi-3/3.5 si lahko predstavljamo kot zmožnost razumevanja pri modelu Phi, Vision pa je tisto, kar modelu Phi omogoča, da vidi in razume svet.


**Phi-3-Vision**

Phi-3-vision s samo 4,2 milijarde parametrov nadaljuje ta trend in pri splošnih nalogah vizualnega sklepanja, OCR ter razumevanju tabel in diagramov prekaša večje modele, kot sta Claude-3 Haiku in Gemini 1.0 Pro V.


**Phi-3.5-Vision**

Phi-3.5-Vision je prav tako nadgradnja modela Phi-3-Vision in dodaja podporo za več slik. Predstavljamo si ga lahko kot izboljšavo vidnih zmožnosti: ne omogoča le ogledovanja slik, temveč tudi videoposnetkov.

Phi-3.5-vision pri nalogah OCR ter razumevanju tabel in grafikonov prekaša večje modele, kot sta Claude-3.5 Sonnet in Gemini 1.5 Flash, pri nalogah splošnega vizualnega sklepanja na podlagi znanja pa dosega primerljive rezultate. Podpira vnos več sličic, tj. sklepanje na podlagi več vhodnih slik


### Phi-3.5-MoE

***Mešanica strokovnjakov (MoE)*** omogoča predhodno učenje modelov z veliko manj računskimi viri, kar pomeni, da lahko z enakim računskim proračunom kot pri gostem modelu bistveno povečate velikost modela ali nabora podatkov. Zlasti naj bi model MoE med predhodnim učenjem dosegel enako kakovost kot njegov gosti ustreznik, vendar precej hitreje.

Phi-3.5-MoE sestavlja 16 strokovnih modulov s po 3,8 milijarde parametrov. Phi-3.5-MoE z le 6,6 milijarde aktivnih parametrov dosega podobno raven sklepanja, jezikovnega razumevanja in matematičnih sposobnosti kot precej večji modeli

Model iz družine Phi-3/3.5 lahko izberemo glede na različne primere uporabe. V nasprotju z LLM-ji lahko Phi-3/3.5-mini ali Phi-3/3.5-Vision namestite v robne naprave.


## Kako uporabljati modele iz družine Phi-3/3.5

Phi-3/3.5 želimo uporabljati v različnih primerih uporabe. V nadaljevanju bomo Phi-3/3.5 uporabili glede na različne primere uporabe.

![phi3](../../../translated_images/sl/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Sklepanje prek API-jev v oblaku

**Microsoft Foundry Models**

> **Opomba:** GitHub Models je bil ukinjen konec julija 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) je neposredna zamenjava.

> **Opomba:** Celotna družina Phi-3/3.5 (različice Instruct, Vision in MoE) je bila 30. 8. 2025 umaknjena iz kataloga Microsoft Foundry Models. Namesto nje uporabite `Phi-4` (Instruct) ali `Phi-4-mini-instruct` — spodnji primeri za Phi-3/3.5 še vedno delujejo prek Hugging Face, Ollama, ONNX Runtime in NVIDIA NIM.

Microsoft Foundry Models zdaj ponuja naslednike Phi-4. Pri primerih uporabe API-jev v oblaku namesto umaknjenih modelov Phi-3/3.5 uporabite `Phi-4` ali `Phi-4-mini-instruct`.

- Predstavitev: Primerjava učinkov modelov Phi-3-mini in Phi-3.5-mini v primerih uporabe v kitajščini

![phi3](../../../translated_images/sl/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/sl/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Če želite v oblaku uporabljati vidne (večmodalne) modele, namesto umaknjenih modelov Phi-3/3.5 Vision prek Microsoft Foundry uporabite trenutno razpoložljivi `Phi-4-multimodal-instruct`; za besedilne naloge uporabite `Phi-4` ali `Phi-4-mini-instruct`. Model Phi-3.5 MoE je bil umaknjen iz Microsoft Foundry, zato uporabite druge možnosti, opisane v tej lekciji (na primer Hugging Face), če želite z njim eksperimentirati. Če vas zanima, si lahko v Phi Cookbook preberete, kako kličete modele Phi prek Microsoft Foundry [Kliknite to povezavo](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Poleg kataloga Microsoft Foundry Models, ki temelji na oblaku, lahko za izvedbo povezanih klicev uporabite tudi [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst). Obiščete lahko NVIDIA NIM in izvedete klice API-ja za družino Phi-3/3.5. NVIDIA NIM (NVIDIA Inference Microservices) je zbirka pospešenih mikrostoritev za sklepanje, zasnovana tako, da razvijalcem pomaga učinkovito uvajati modele umetne inteligence v različnih okoljih, vključno z oblaki, podatkovnimi centri in delovnimi postajami.

Nekatere ključne funkcije NVIDIA NIM:

- **Enostavnost uvajanja:** NIM omogoča uvajanje modelov AI z enim samim ukazom, zato jih je preprosto vključiti v obstoječe poteke dela.
- **Optimizirana zmogljivost:** Uporablja vnaprej optimizirane inferenčne mehanizme NVIDIA, kot sta TensorRT in TensorRT-LLM, za zagotavljanje majhne zakasnitve in velike prepustnosti.
- **Razširljivost:** NIM podpira samodejno prilagajanje obsega v Kubernetesu, kar mu omogoča učinkovito obvladovanje različnih delovnih obremenitev.
- **Varnost in nadzor:** Organizacije lahko ohranijo nadzor nad svojimi podatki in aplikacijami tako, da mikroservise NIM gostijo same v lastni upravljani infrastrukturi.
- **Standardni API-ji:** NIM zagotavlja API-je, skladne z industrijskimi standardi, zato je preprosto ustvariti in integrirati aplikacije AI, kot so klepetalni roboti, pomočniki AI in druge.

NIM je del platforme NVIDIA AI Enterprise, katere cilj je poenostaviti uvajanje in operativno uporabo modelov AI ter zagotoviti njihovo učinkovito delovanje na grafičnih procesorjih NVIDIA.

- Predstavitev: uporaba NVIDIA NIM za klic Phi-3.5-Vision-API  [[Kliknite to povezavo](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Lokalno izvajanje Phi-3/3.5
Inferenca pri modelu Phi-3 ali katerem koli jezikovnem modelu, kot je GPT-3, pomeni proces ustvarjanja odgovorov ali napovedi na podlagi prejetega vnosa. Ko modelu Phi-3 posredujete poziv ali vprašanje, uporabi svojo naučeno nevronsko mrežo, da na podlagi analize vzorcev in povezav v podatkih, na katerih se je učil, sklepa o najverjetnejšem in najprimernejšem odgovoru.

**Hugging Face Transformer**
Hugging Face Transformers je zmogljiva knjižnica, namenjena obdelavi naravnega jezika (NLP) in drugim nalogam strojnega učenja. Tukaj je nekaj ključnih informacij o njej:

1. **Vnaprej naučeni modeli**: Ponuja na tisoče vnaprej naučenih modelov, ki jih je mogoče uporabiti za različne naloge, kot so razvrščanje besedil, prepoznavanje poimenovanih entitet, odgovarjanje na vprašanja, povzemanje, prevajanje in ustvarjanje besedil.

2. **Interoperabilnost ogrodij**: Knjižnica podpira več ogrodij za poglobljeno učenje, vključno s PyTorch, TensorFlow in JAX. Tako lahko model učite v enem ogrodju in ga uporabite v drugem.

3. **Večmodalne zmožnosti**: Poleg NLP Hugging Face Transformers podpira tudi naloge računalniškega vida (npr. razvrščanje slik, zaznavanje predmetov) in obdelave zvoka (npr. prepoznavanje govora, razvrščanje zvoka).

4. **Enostavna uporaba**: Knjižnica ponuja API-je in orodja za preprosto prenašanje in dodatno učenje modelov, zato je dostopna tako začetnikom kot strokovnjakom.

5. **Skupnost in viri**: Hugging Face ima živahno skupnost ter obsežno dokumentacijo, vadnice in vodnike, ki uporabnikom pomagajo začeti in čim bolje izkoristiti knjižnico.
[uradna dokumentacija](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) ali njihov [repozitorij GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

To je najpogosteje uporabljena metoda, vendar zahteva tudi pospeševanje z grafičnim procesorjem. Scenariji, kot sta Vision in MoE, namreč zahtevajo veliko izračunov, ki bi se na procesorju izvajali zelo počasi, če modelov ne bi kvantizirali.


- Predstavitev: uporaba Transformerja za klic Phi-3.5-Instruct [Kliknite to povezavo](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Predstavitev: uporaba Transformerja za klic Phi-3.5-Vision [Kliknite to povezavo](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Predstavitev: uporaba Transformerja za klic Phi-3.5-MoE [Kliknite to povezavo](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) je platforma, zasnovana za preprostejše lokalno izvajanje velikih jezikovnih modelov (LLM) v vašem računalniku. Podpira različne modele, med drugim Llama 3.1, Phi 3, Mistral in Gemma 2. Platforma poenostavi postopek tako, da uteži modela, konfiguracijo in podatke združi v en sam paket, zaradi česar lahko uporabniki lažje prilagajajo in ustvarjajo lastne modele. Ollama je na voljo za macOS, Linux in Windows. Je odlično orodje, če želite preizkušati ali uvajati LLM-je, ne da bi se zanašali na storitve v oblaku. Ollama je najbolj neposredna možnost; preprosto izvedite naslednji ukaz.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) je Microsoftovo okolje za izvajanje modelov brez povezave in neposredno v napravi, ki omogoča izvajanje modelov, kot je Phi, v celoti na vaši strojni opremi – brez naročnine na Azure, ključa API ali omrežne povezave. Samodejno izbere najboljšega razpoložljivega ponudnika izvajanja (NPU, GPU ali CPU) in omogoča dostop prek končne točke, združljive z OpenAI, zato lahko obstoječa koda `openai`/Azure AI Inference SDK z minimalnimi spremembami uporablja to okolje. Za začetek si oglejte [dokumentacijo za Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Lahko pa SDK uporabite neposredno v Pythonu:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime za GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) je večplatformni pospeševalnik za inferenco in učenje strojnega učenja. ONNX Runtime za generativno AI (GENAI) je zmogljivo orodje, ki omogoča učinkovito izvajanje modelov generativne AI na različnih platformah.

## Kaj je ONNX Runtime?
ONNX Runtime je odprtokodni projekt, ki omogoča visokozmogljivo inferenco modelov strojnega učenja. Podpira modele v formatu Open Neural Network Exchange (ONNX), ki je standard za predstavitev modelov strojnega učenja. Inferenca z ONNX Runtime lahko omogoči hitrejšo uporabniško izkušnjo in nižje stroške ter podpira modele iz ogrodij za poglobljeno učenje, kot sta PyTorch in TensorFlow/Keras, pa tudi iz klasičnih knjižnic za strojno učenje, kot so scikit-learn, LightGBM, XGBoost itd. ONNX Runtime je združljiv z različno strojno opremo, gonilniki in operacijskimi sistemi ter zagotavlja optimalno zmogljivost z uporabo strojnih pospeševalnikov, kjer so na voljo, ter optimizacij in transformacij grafov.

## Kaj je generativna AI?
Generativna AI označuje sisteme AI, ki lahko na podlagi podatkov, na katerih so se učili, ustvarjajo novo vsebino, kot so besedilo, slike ali glasba. Primera sta jezikovni model GPT-3 in model za ustvarjanje slik Stable Diffusion. Knjižnica ONNX Runtime za GenAI zagotavlja zanko generativne AI za modele ONNX, vključno z inferenco z ONNX Runtime, obdelavo logitov, iskanjem in vzorčenjem ter upravljanjem predpomnilnika KV.

## ONNX Runtime za GENAI
ONNX Runtime za GENAI razširja zmožnosti ONNX Runtime za podporo modelom generativne AI. Tukaj je nekaj ključnih funkcij:

- **Široka podpora platformam:** Deluje na različnih platformah, vključno z Windows, Linux, macOS, Android in iOS.
- **Podpora modelom:** Podpira številne priljubljene modele generativne AI, kot so LLaMA, GPT-Neo, BLOOM in drugi.
- **Optimizacija zmogljivosti:** Vključuje optimizacije za različne strojne pospeševalnike, kot so grafični procesorji NVIDIA in AMD ter drugi2.
- **Enostavna uporaba:** Ponuja API-je za preprosto integracijo v aplikacije, ki omogočajo ustvarjanje besedila, slik in druge vsebine z minimalno količino kode
- Uporabniki lahko pokličejo visokonivojsko metodo generate() ali pa v zanki izvedejo vsako ponovitev modela, pri čemer ustvarijo po en žeton naenkrat in po želji posodabljajo parametre generiranja znotraj zanke.
- ONNX Runtime podpira tudi požrešno iskanje, iskanje z žarki ter vzorčenje TopP in TopK za ustvarjanje zaporedij žetonov, pa tudi vgrajeno obdelavo logitov, kot so kazni za ponavljanje. Preprosto lahko dodate tudi točkovanje po meri.

## Začetek
Za začetek uporabe ONNX Runtime za GENAI lahko sledite tem korakom:

### Namestitev ONNX Runtime:
```Python
pip install onnxruntime
```
### Namestitev razširitev za generativno AI:
```Python
pip install onnxruntime-genai
```

### Zagon modela: Tukaj je preprost primer v Pythonu:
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

Poleg referenčnih metod za ONNX Runtime, Ollama in Foundry Local lahko kvantizirane modele uporabimo tudi na podlagi referenčnih metod za modele, ki jih ponujajo različni proizvajalci. Mednje sodijo ogrodje Apple MLX z Apple Metal, Qualcomm QNN z NPU, Intel OpenVINO s CPU/GPU itd. Več vsebine najdete tudi v [kuharski knjigi Phi-3](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Več

Spoznali smo osnove družine Phi-3/3.5, za več znanja o SLM pa potrebujemo še več informacij. Odgovore lahko najdete v kuharski knjigi Phi-3. Če želite izvedeti več, obiščite [kuharsko knjigo Phi-3](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->