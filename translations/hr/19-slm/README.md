# Uvod u male jezične modele za generativnu umjetnu inteligenciju za početnike
Generativna umjetna inteligencija fascinantno je područje umjetne inteligencije usmjereno na stvaranje sustava sposobnih za generiranje novog sadržaja. Taj sadržaj može obuhvaćati tekst i slike, glazbu, pa čak i čitava virtualna okruženja. Jedna od najuzbudljivijih primjena generativne umjetne inteligencije jest u području jezičnih modela.

## Što su mali jezični modeli?

Mali jezični model (SLM) umanjena je inačica velikog jezičnog modela (LLM) koja primjenjuje mnoga arhitektonska načela i tehnike LLM-ova, uz znatno manji računalni otisak. 

SLM-ovi su podskup jezičnih modela osmišljenih za generiranje teksta nalik ljudskom. Za razliku od svojih većih inačica, kao što je GPT-4, SLM-ovi su kompaktniji i učinkovitiji, što ih čini idealnima za primjene u kojima su računalni resursi ograničeni. Unatoč manjoj veličini, i dalje mogu izvršavati različite zadatke. SLM-ovi se obično izrađuju komprimiranjem ili destilacijom LLM-ova, s ciljem zadržavanja znatnog dijela funkcionalnosti i jezičnih sposobnosti izvornog modela. Smanjenjem veličine modela smanjuje se njegova ukupna složenost, čime SLM-ovi postaju učinkovitiji u pogledu upotrebe memorije i računalnih zahtjeva. Unatoč tim optimizacijama, SLM-ovi i dalje mogu izvršavati širok raspon zadataka obrade prirodnog jezika (NLP):

- Generiranje teksta: Stvaranje smislenih rečenica ili odlomaka relevantnih za kontekst.
- Dovršavanje teksta: Predviđanje i dovršavanje rečenica na temelju zadanog upita.
- Prevođenje: Pretvaranje teksta s jednog jezika na drugi.
- Sažimanje: Sažimanje dugih tekstova u kraće i preglednije sažetke.

Premda postoje određeni kompromisi u pogledu performansi ili dubine razumijevanja u usporedbi s njihovim većim inačicama. 

## Kako funkcioniraju mali jezični modeli?
SLM-ovi treniraju se na golemim količinama tekstualnih podataka. Tijekom treniranja uče obrasce i strukture jezika, što im omogućuje generiranje teksta koji je gramatički ispravan i primjeren kontekstu. Proces treniranja uključuje:

- Prikupljanje podataka: Prikupljanje velikih skupova tekstualnih podataka iz različitih izvora.
- Predobrada: Čišćenje i organiziranje podataka kako bi bili prikladni za treniranje.
- Treniranje: Upotreba algoritama strojnog učenja za učenje modela razumijevanju i generiranju teksta.
- Dodatno prilagođavanje: Prilagodba modela radi poboljšanja njegovih performansi u određenim zadacima.

Razvoj SLM-ova u skladu je sa sve većom potrebom za modelima koji se mogu implementirati u okruženjima s ograničenim resursima, kao što su mobilni uređaji ili platforme računalstva na rubu mreže, gdje bi puna verzija LLM-a mogla biti nepraktična zbog velikih zahtjeva za resursima. Usredotočujući se na učinkovitost, SLM-ovi uravnotežuju performanse i dostupnost te omogućuju širu primjenu u različitim područjima.

![slm](../../../translated_images/hr/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Ciljevi učenja

U ovoj lekciji želimo predstaviti znanje o SLM-ovima i povezati ga s Microsoft Phi-3 kako bismo istražili različite scenarije koji uključuju tekstualni sadržaj, vid i MoE.

Na kraju ove lekcije trebali biste moći odgovoriti na sljedeća pitanja:

- Što je SLM?
- Koja je razlika između SLM-a i LLM-a?
- Što je obitelj Microsoft Phi-3/3.5?
- Kako pokrenuti zaključivanje pomoću obitelji Microsoft Phi-3/3.5?

Spremni? Počnimo.

## Razlike između velikih jezičnih modela (LLM-ova) i malih jezičnih modela (SLM-ova)

I LLM-ovi i SLM-ovi temelje se na osnovnim načelima probabilističkog strojnog učenja te primjenjuju slične pristupe u arhitektonskom dizajnu, metodama treniranja, procesima generiranja podataka i tehnikama evaluacije modela. Međutim, nekoliko ključnih čimbenika razlikuje te dvije vrste modela.

## Primjene malih jezičnih modela

SLM-ovi imaju širok raspon primjena, uključujući:

- Četbotovi: Pružanje korisničke podrške i interakcija s korisnicima na razgovoran način.
- Stvaranje sadržaja: Pomaganje autorima generiranjem ideja ili čak pisanjem cijelih članaka.
- Obrazovanje: Pomaganje učenicima i studentima u pisanju zadaća ili učenju novih jezika.
- Pristupačnost: Stvaranje alata za osobe s invaliditetom, kao što su sustavi za pretvaranje teksta u govor.

**Veličina**
  
Glavna razlika između LLM-ova i SLM-ova jest u veličini modela. LLM-ovi, kao što je ChatGPT (GPT-4), mogu sadržavati procijenjenih 1,76 bilijuna parametara, dok su SLM-ovi otvorenog koda, kao što je Mistral 7B, osmišljeni s mnogo manje parametara — približno 7 milijardi. Ta razlika prvenstveno proizlazi iz razlika u arhitekturi modela i procesima treniranja. Primjerice, ChatGPT upotrebljava mehanizam samopozornosti u okviru kodera i dekodera, dok Mistral 7B upotrebljava pozornost s kliznim prozorom, što omogućuje učinkovitije treniranje u modelu koji sadrži samo dekoder. Ta arhitektonska razlika značajno utječe na složenost i performanse tih modela.

**Razumijevanje**

SLM-ovi su obično optimizirani za performanse u određenim područjima, što ih čini vrlo specijaliziranima, ali potencijalno ograničava njihovu sposobnost širokog razumijevanja konteksta u više područja znanja. Nasuprot tome, LLM-ovi nastoje simulirati ljudsku inteligenciju na sveobuhvatnijoj razini. Budući da su trenirani na velikim i raznolikim skupovima podataka, LLM-ovi su osmišljeni tako da dobro funkcioniraju u različitim područjima te nude veću svestranost i prilagodljivost. Zbog toga su LLM-ovi prikladniji za širi raspon daljnjih zadataka, kao što su obrada prirodnog jezika i programiranje.

**Računalni resursi**

Treniranje i implementacija LLM-ova zahtjevni su za resurse te često zahtijevaju značajnu računalnu infrastrukturu, uključujući velike klastere GPU-ova. Primjerice, treniranje modela kao što je ChatGPT od nule može zahtijevati tisuće GPU-ova tijekom duljeg razdoblja. Nasuprot tome, SLM-ovi su zbog manjeg broja parametara dostupniji u pogledu računalnih resursa. Modeli kao što je Mistral 7B mogu se trenirati i pokretati na lokalnim računalima s umjereno snažnim GPU-ovima, iako treniranje i dalje traje nekoliko sati na više GPU-ova.

**Pristranost**

Pristranost je poznat problem kod LLM-ova, prvenstveno zbog prirode podataka za treniranje. Ti se modeli često oslanjaju na sirove, javno dostupne podatke s interneta, koji mogu nedovoljno predstavljati ili pogrešno prikazivati određene skupine, sadržavati pogrešne oznake ili odražavati jezične pristranosti pod utjecajem dijalekta, zemljopisnih razlika i gramatičkih pravila. Osim toga, složenost arhitektura LLM-ova može nenamjerno pojačati pristranost, koja može proći nezapaženo bez pažljivog dodatnog prilagođavanja. S druge strane, budući da se SLM-ovi treniraju na ograničenijim skupovima podataka specifičnima za pojedina područja, prirodno su manje podložni takvim pristranostima, iako nisu imuni na njih.

**Zaključivanje**

Manja veličina SLM-ova donosi im značajnu prednost u brzini zaključivanja, što im omogućuje učinkovito generiranje izlaznih rezultata na lokalnom hardveru bez potrebe za opsežnom paralelnom obradom. Nasuprot tome, LLM-ovi zbog svoje veličine i složenosti često zahtijevaju znatne paralelne računalne resurse kako bi postigli prihvatljivo vrijeme zaključivanja. Istodobna prisutnost više korisnika dodatno usporava vrijeme odgovora LLM-ova, osobito pri njihovoj implementaciji u velikom opsegu.

Ukratko, iako se LLM-ovi i SLM-ovi temelje na strojnome učenju, znatno se razlikuju po veličini modela, zahtjevima za resursima, razumijevanju konteksta, podložnosti pristranosti i brzini zaključivanja. Te razlike odražavaju njihovu prikladnost za različite slučajeve upotrebe: LLM-ovi su svestraniji, ali zahtjevniji za resurse, dok SLM-ovi nude veću učinkovitost u određenim područjima uz manje računalne zahtjeve.

***Napomena: U ovoj lekciji predstavit ćemo SLM koristeći Microsoft Phi-3 / 3.5 kao primjer.***

## Predstavljanje obitelji Phi-3 / Phi-3.5

Obitelj Phi-3 / 3.5 prvenstveno je namijenjena scenarijima primjene koji obuhvaćaju tekst, vid i agente (MoE):

### Phi-3 / 3.5 Instruct

Prvenstveno za generiranje teksta, dovršavanje razgovora i izdvajanje informacija iz sadržaja itd.

**Phi-3-mini**

Jezični model s 3.8B parametara dostupan je na platformama Microsoft Foundry, Hugging Face i Ollama. Modeli Phi-3 na ključnim referentnim testovima znatno nadmašuju jezične modele jednake i veće veličine (rezultati testova navedeni su u nastavku; veći rezultati su bolji). Phi-3-mini nadmašuje modele dvostruko veće od sebe, dok Phi-3-small i Phi-3-medium nadmašuju veće modele, uključujući GPT-3.5.

**Phi-3-small i medium**

Sa samo 7B parametara, Phi-3-small nadmašuje GPT-3.5T na raznim testovima jezika, zaključivanja, programiranja i matematike.

Phi-3-medium sa 14B parametara nastavlja taj trend i nadmašuje Gemini 1.0 Pro.

**Phi-3.5-mini**

Možemo ga smatrati nadograđenom inačicom Phi-3-mini. Broj parametara ostaje nepromijenjen, ali model bolje podržava više jezika (podržava više od 20 jezika: arapski, kineski, češki, danski, nizozemski, engleski, finski, francuski, njemački, hebrejski, mađarski, talijanski, japanski, korejski, norveški, poljski, portugalski, ruski, španjolski, švedski, tajlandski, turski, ukrajinski) ​​i pruža snažniju podršku za dugi kontekst.

Phi-3.5-mini s 3.8B parametara nadmašuje jezične modele iste veličine i postiže rezultate usporedive s modelima dvostruko veće veličine.

### Phi-3 / 3.5 Vision

Model Instruct u obitelji Phi-3/3.5 možemo smatrati sposobnošću modela Phi da razumije, a Vision mu daje oči kojima razumije svijet.


**Phi-3-Vision**

Phi-3-vision, sa samo 4.2B parametara, nastavlja taj trend i nadmašuje veće modele kao što su Claude-3 Haiku i Gemini 1.0 Pro V u općim zadacima vizualnog zaključivanja, OCR-u te razumijevanju tablica i dijagrama.


**Phi-3.5-Vision**

Phi-3.5-Vision također je nadograđena inačica modela Phi-3-Vision i dodaje podršku za više slika. Možete ga smatrati poboljšanjem vida: ne samo da možete vidjeti slike nego i videozapise.

Phi-3.5-vision nadmašuje veće modele kao što su Claude-3.5 Sonnet i Gemini 1.5 Flash u zadacima OCR-a te razumijevanja tablica i grafikona, a postiže rezultate usporedive s njima u zadacima općeg vizualnog znanja i zaključivanja. Podržava unos više kadrova, odnosno zaključivanje na temelju više ulaznih slika


### Phi-3.5-MoE

***Mješavina stručnjaka (MoE)*** omogućuje prettreniranje modela uz mnogo manje računalnih resursa, što znači da možete znatno povećati veličinu modela ili skupa podataka uz isti računalni proračun kao za gusti model. MoE model bi osobito tijekom prettreniranja trebao postići jednaku kvalitetu kao njegov gusti ekvivalent mnogo brže.

Phi-3.5-MoE sastoji se od 16 stručnih modula s po 3.8B parametara. Phi-3.5-MoE sa samo 6.6B aktivnih parametara postiže razinu zaključivanja, jezičnog razumijevanja i matematike usporedivu s mnogo većim modelima

Model iz obitelji Phi-3/3.5 možemo odabrati ovisno o scenariju. Za razliku od LLM-ova, Phi-3/3.5-mini ili Phi-3/3.5-Vision možete implementirati na rubnim uređajima.


## Kako koristiti modele iz obitelji Phi-3/3.5

Želimo koristiti Phi-3/3.5 u različitim scenarijima. Zatim ćemo koristiti Phi-3/3.5 ovisno o scenariju.

![phi3](../../../translated_images/hr/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Zaključivanje putem API-ja u oblaku

**Modeli Microsoft Foundry**

> **Napomena:** GitHub Models povučen je iz upotrebe krajem srpnja 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) njegova je izravna zamjena.

> **Napomena:** Cijela obitelj Phi-3/3.5 (inačice Instruct, Vision i MoE) povučena je iz kataloga Microsoft Foundry Models 2025-08-30. Umjesto njih ondje koristite `Phi-4` (Instruct) ili `Phi-4-mini-instruct` — primjeri za Phi-3/3.5 u nastavku i dalje rade putem platformi Hugging Face, Ollama, ONNX Runtime i NVIDIA NIM.

Microsoft Foundry Models sada nudi nasljednike Phi-4. Umjesto povučenih modela Phi-3/3.5, pri praćenju primjera za API u oblaku koristite `Phi-4` ili `Phi-4-mini-instruct`.

- Demo: Usporedba učinaka modela Phi-3-mini i Phi-3.5-mini u scenarijima na kineskom jeziku

![phi3](../../../translated_images/hr/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/hr/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Ako želite upotrebljavati modele vida (multimodalne modele) u oblaku, umjesto povučenih modela Phi-3/3.5 Vision upotrijebite trenutačno dostupan `Phi-4-multimodal-instruct` putem Microsoft Foundryja; za tekstualne zadatke upotrijebite `Phi-4` ili `Phi-4-mini-instruct`. Model Phi-3.5 MoE povučen je iz Microsoft Foundryja pa, ako želite eksperimentirati s njim, upotrijebite druge mogućnosti opisane u ovoj lekciji (na primjer Hugging Face). Ako vas zanima, pročitajte Phi Cookbook da biste saznali kako pozivati modele Phi putem Microsoft Foundryja [Kliknite ovu poveznicu](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Osim kataloga Microsoft Foundry Models koji se temelji na oblaku, za izvođenje povezanih poziva možete upotrijebiti i [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst). Posjetite NVIDIA NIM da biste izvršili API pozive za obitelj Phi-3/3.5. NVIDIA NIM (NVIDIA Inference Microservices) skup je ubrzanih mikrousluga za zaključivanje osmišljenih kako bi razvojnim inženjerima pomogle učinkovito implementirati modele umjetne inteligencije u različitim okruženjima, uključujući oblake, podatkovne centre i radne stanice.

Ovo su neke od ključnih značajki usluge NVIDIA NIM:

- **Jednostavnost implementacije:** NIM omogućuje implementaciju AI modela jednom naredbom, što olakšava integraciju u postojeće tijekove rada.
- **Optimizirane performanse:** Koristi NVIDIA-in unaprijed optimizirane mehanizme za inferenciju, kao što su TensorRT i TensorRT-LLM, kako bi se osigurala niska latencija i velika propusnost.
- **Skalabilnost:** NIM podržava automatsko skaliranje na Kubernetesu, što mu omogućuje učinkovito rukovanje različitim radnim opterećenjima.
- **Sigurnost i kontrola:** Organizacije mogu zadržati kontrolu nad svojim podacima i aplikacijama tako što će sami hostati NIM mikrousluge na vlastitoj infrastrukturi kojom upravljaju.
- **Standardni API-ji:** NIM pruža API-je koji su standardni u industriji, što olakšava izradu i integraciju AI aplikacija kao što su chatbotovi, AI asistenti i drugo.

NIM je dio paketa NVIDIA AI Enterprise, čiji je cilj pojednostavniti implementaciju i operativno upravljanje AI modelima te osigurati njihov učinkovit rad na NVIDIA GPU-ovima.

- Demo: Korištenje NVIDIA NIM-a za pozivanje Phi-3.5-Vision-API-ja  [[Kliknite ovu poveznicu](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Pokretanje Phi-3/3.5 lokalno
Inferencija u kontekstu modela Phi-3 ili bilo kojeg jezičnog modela poput GPT-3 odnosi se na postupak generiranja odgovora ili predviđanja na temelju primljenog ulaza. Kada modelu Phi-3 zadate upit ili pitanje, on koristi svoju istreniranu neuronsku mrežu kako bi zaključio koji je odgovor najvjerojatniji i najrelevantniji, analizirajući obrasce i odnose u podacima na kojima je treniran.

**Hugging Face Transformer**
Hugging Face Transformers moćna je biblioteka osmišljena za obradu prirodnog jezika (NLP) i druge zadatke strojnog učenja. U nastavku su navedene neke ključne informacije o njoj:

1. **Predtrenirani modeli**: Nudi tisuće predtreniranih modela koji se mogu koristiti za razne zadatke kao što su klasifikacija teksta, prepoznavanje imenovanih entiteta, odgovaranje na pitanja, sažimanje, prevođenje i generiranje teksta.

2. **Interoperabilnost okvira**: Biblioteka podržava više okvira za duboko učenje, uključujući PyTorch, TensorFlow i JAX. To vam omogućuje da istrenirate model u jednom okviru i koristite ga u drugom.

3. **Multimodalne mogućnosti**: Osim NLP-a, Hugging Face Transformers podržava i zadatke računalnog vida (npr. klasifikaciju slika, detekciju objekata) i obrade zvuka (npr. prepoznavanje govora, klasifikaciju zvuka).

4. **Jednostavnost upotrebe**: Biblioteka nudi API-je i alate za jednostavno preuzimanje i fino podešavanje modela, pa je pristupačna i početnicima i stručnjacima.

5. **Zajednica i resursi**: Hugging Face ima aktivnu zajednicu i opsežnu dokumentaciju, vodiče i upute koji korisnicima pomažu da počnu i što bolje iskoriste biblioteku.
[službena dokumentacija](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) ili njihovo [spremište na GitHubu](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Ovo je najčešće korištena metoda, ali zahtijeva i GPU ubrzanje. Naposljetku, scenariji kao što su Vision i MoE zahtijevaju mnogo izračuna, koji će se na CPU-u izvoditi vrlo sporo ako modeli nisu kvantizirani.


- Demo: Korištenje Transformera za pozivanje Phi-3.5-Instruct [Kliknite ovu poveznicu](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Korištenje Transformera za pozivanje Phi-3.5-Vision [Kliknite ovu poveznicu](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Korištenje Transformera za pozivanje Phi-3.5-MoE [Kliknite ovu poveznicu](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) platforma je osmišljena kako bi olakšala lokalno pokretanje velikih jezičnih modela (LLM-ova) na vašem računalu. Podržava razne modele, među kojima su Llama 3.1, Phi 3, Mistral i Gemma 2. Platforma pojednostavljuje postupak objedinjavanjem težina modela, konfiguracije i podataka u jedan paket, čime korisnicima olakšava prilagodbu i izradu vlastitih modela. Ollama je dostupna za macOS, Linux i Windows. Odličan je alat ako želite eksperimentirati s LLM-ovima ili ih implementirati bez oslanjanja na usluge u oblaku. Ollama je najizravniji način; samo trebate izvršiti sljedeću naredbu.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) Microsoftovo je izvanmrežno okruženje za izvođenje modela na uređaju, koje omogućuje pokretanje modela kao što je Phi u potpunosti na vlastitom hardveru – bez pretplate na Azure, API ključa ili mrežne veze. Automatski odabire najboljeg dostupnog pružatelja izvršavanja (NPU, GPU ili CPU) i izlaže krajnju točku kompatibilnu s OpenAI-jem, pa se postojeći kod `openai`/Azure AI Inference SDK može povezati s njim uz minimalne izmjene. Za početak pogledajte [dokumentaciju za Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Ili izravno upotrijebite SDK u Pythonu:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime za GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) višeplatformski je akcelerator za inferenciju i treniranje modela strojnog učenja. ONNX Runtime za generativni AI (GENAI) moćan je alat koji omogućuje učinkovito pokretanje generativnih AI modela na raznim platformama. 

## Što je ONNX Runtime?
ONNX Runtime projekt je otvorenog koda koji omogućuje visokoučinkovitu inferenciju modela strojnog učenja. Podržava modele u formatu Open Neural Network Exchange (ONNX), koji je standard za predstavljanje modela strojnog učenja. Inferencija uz ONNX Runtime može omogućiti bolje korisničko iskustvo i niže troškove, a podržava modele iz okvira za duboko učenje kao što su PyTorch i TensorFlow/Keras, kao i klasične biblioteke strojnog učenja kao što su scikit-learn, LightGBM, XGBoost itd. ONNX Runtime kompatibilan je s različitim hardverom, upravljačkim programima i operacijskim sustavima te pruža optimalne performanse korištenjem hardverskih akceleratora gdje je to primjenjivo, uz optimizacije i transformacije grafova.

## Što je generativni AI?
Generativni AI odnosi se na AI sustave koji mogu stvarati novi sadržaj, poput teksta, slika ili glazbe, na temelju podataka na kojima su trenirani. Primjeri uključuju jezične modele poput GPT-3 i modele za generiranje slika poput Stable Diffusiona. Biblioteka ONNX Runtime za GenAI pruža petlju generiranja za ONNX modele, uključujući inferenciju uz ONNX Runtime, obradu logita, pretraživanje i uzorkovanje te upravljanje predmemorijom KV.

## ONNX Runtime za GENAI
ONNX Runtime za GENAI proširuje mogućnosti ONNX Runtimea kako bi podržao generativne AI modele. U nastavku su navedene neke ključne značajke:

- **Široka podrška za platforme:** Radi na raznim platformama, uključujući Windows, Linux, macOS, Android i iOS.
- **Podrška za modele:** Podržava mnoge popularne generativne AI modele, kao što su LLaMA, GPT-Neo, BLOOM i drugi.
- **Optimizacija performansi:** Uključuje optimizacije za različite hardverske akceleratore, kao što su NVIDIA GPU-ovi, AMD GPU-ovi i drugi2.
- **Jednostavnost upotrebe:** Pruža API-je za jednostavnu integraciju u aplikacije, što vam omogućuje generiranje teksta, slika i drugog sadržaja uz minimalnu količinu koda
- Korisnici mogu pozvati metodu visoke razine generate() ili pokretati svaku iteraciju modela u petlji, generirajući jedan token odjednom i po želji ažurirajući parametre generiranja unutar petlje.
- ONNX Runtime podržava i pohlepno pretraživanje/pretraživanje snopom te uzorkovanje TopP i TopK za generiranje nizova tokena, kao i ugrađenu obradu logita poput kazni za ponavljanje. Možete jednostavno dodati i prilagođeno bodovanje.

## Početak rada
Za početak rada s ONNX Runtimeom za GENAI možete slijediti ove korake:

### Instalirajte ONNX Runtime:
```Python
pip install onnxruntime
```
### Instalirajte proširenja za generativni AI:
```Python
pip install onnxruntime-genai
```

### Pokrenite model: Evo jednostavnog primjera u Pythonu:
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
### Demo: Korištenje ONNX Runtime GenAI-ja za pozivanje Phi-3.5-Visiona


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


**Ostalo**

Osim referentnih metoda za ONNX Runtime, Ollama i Foundry Local, možemo dovršiti i referentnu implementaciju kvantiziranih modela na temelju referentnih metoda za modele koje pružaju različiti proizvođači. Primjeri uključuju Appleov okvir MLX s Apple Metalom, Qualcomm QNN s NPU-om, Intel OpenVINO s CPU-om/GPU-om itd. Više sadržaja možete pronaći i u [kuharici Phi-3](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Više

Naučili smo osnove obitelji Phi-3/3.5, no za bolje razumijevanje SLM-ova potrebno nam je još znanja. Odgovore možete pronaći u kuharici Phi-3. Ako želite saznati više, posjetite [kuharicu Phi-3](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->