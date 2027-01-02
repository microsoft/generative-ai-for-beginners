# Uvod u male jezične modele za generativnu umjetnu inteligenciju za početnike
Generativna umjetna inteligencija fascinantno je područje umjetne inteligencije usmjereno na stvaranje sustava sposobnih za generiranje novog sadržaja. Taj sadržaj može obuhvaćati tekst i slike, glazbu pa čak i cijela virtualna okruženja. Jedna od najuzbudljivijih primjena generativne umjetne inteligencije jest u području jezičnih modela.

## Što su mali jezični modeli?

Mali jezični model (SLM) predstavlja smanjenu inačicu velikog jezičnog modela (LLM), koja se oslanja na mnoga arhitektonska načela i tehnike LLM-ova, uz znatno manji računalni otisak. 

SLM-ovi su podskup jezičnih modela osmišljenih za generiranje teksta nalik ljudskom. Za razliku od svojih većih pandana, kao što je GPT-4, SLM-ovi su kompaktniji i učinkovitiji, što ih čini idealnima za primjene u kojima su računalni resursi ograničeni. Unatoč manjoj veličini, i dalje mogu obavljati razne zadatke. SLM-ovi se obično izrađuju komprimiranjem ili destilacijom LLM-ova, s ciljem zadržavanja znatnog dijela funkcionalnosti i jezičnih sposobnosti izvornog modela. Smanjenje veličine modela smanjuje ukupnu složenost, pa su SLM-ovi učinkovitiji i po pitanju upotrebe memorije i po pitanju računalnih zahtjeva. Unatoč tim optimizacijama, SLM-ovi i dalje mogu obavljati širok raspon zadataka obrade prirodnog jezika (NLP) kao što su:

- Generiranje teksta: stvaranje smislenih rečenica ili odlomaka relevantnih u danom kontekstu.
- Dovršavanje teksta: predviđanje i dovršavanje rečenica na temelju zadanog upita.
- Prevođenje: pretvaranje teksta iz jednog jezika u drugi.
- Sažimanje: skraćivanje dugih tekstova u kraće, lakše probavljive sažetke.

Premda to podrazumijeva određene kompromise u pogledu performansi ili dubine razumijevanja u usporedbi s većim pandanima. 

## Kako rade mali jezični modeli?
SLM-ovi se treniraju na velikim količinama tekstualnih podataka. Tijekom treniranja uče obrasce i strukture jezika, što im omogućuje generiranje teksta koji je gramatički ispravan i kontekstualno primjeren. Postupak treniranja obuhvaća:

- Prikupljanje podataka: prikupljanje velikih skupova tekstualnih podataka iz različitih izvora.
- Predobrada: čišćenje i organiziranje podataka kako bi bili prikladni za treniranje.
- Treniranje: upotreba algoritama strojnog učenja za podučavanje modela razumijevanju i generiranju teksta.
- Fino podešavanje: prilagođavanje modela radi poboljšanja njegovih performansi na određenim zadacima.

Razvoj SLM-ova odgovara sve većoj potrebi za modelima koji se mogu implementirati u okruženjima s ograničenim resursima, kao što su mobilni uređaji ili platforme rubnog računalstva, gdje bi potpuni LLM-ovi mogli biti nepraktični zbog velikih zahtjeva za resursima. Usredotočujući se na učinkovitost, SLM-ovi usklađuju performanse i dostupnost te omogućuju širu primjenu u različitim područjima.

![slm](../../../translated_images/hr/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Ciljevi učenja

U ovoj lekciji želimo predstaviti znanja o SLM-ovima i povezati ih s Microsoft Phi-3 modelom kako bismo naučili o različitim scenarijima u tekstualnom sadržaju, računalnom vidu i MoE-u.

Na kraju ove lekcije trebali biste moći odgovoriti na sljedeća pitanja:

- Što je SLM?
- Po čemu se SLM razlikuje od LLM-a?
- Što je obitelj Microsoft Phi-3/3.5?
- Kako pokrenuti zaključivanje pomoću obitelji Microsoft Phi-3/3.5?

Spremni? Krenimo. Usporedbe modela Phi-3/3.5 u nastavku ostaju ciljevi učenja ove lekcije.
Alat [Foundry Local text diagnostic](#foundry-local-text-diagnostic)
provjerava zaseban predmemorirani Phi model; njime se ne dovršavaju vježbe za računalni vid ni
mješavinu stručnjaka.

## Razlike između velikih jezičnih modela (LLM-ova) i malih jezičnih modela (SLM-ova)

LLM-ovi i SLM-ovi temelje se na načelima probabilističkog strojnog učenja te primjenjuju slične pristupe u arhitektonskom dizajnu, metodama treniranja, procesima generiranja podataka i tehnikama evaluacije modela. Međutim, nekoliko ključnih čimbenika razlikuje te dvije vrste modela.

## Primjene malih jezičnih modela

SLM-ovi imaju širok raspon primjena, uključujući:

- Korisnički chatbotovi: pružanje korisničke podrške i razgovor s korisnicima.
- Stvaranje sadržaja: pomaganje piscima generiranjem ideja ili čak sastavljanjem cijelih članaka.
- Obrazovanje: pomaganje učenicima pri pisanju zadaća ili učenju novih jezika.
- Pristupačnost: stvaranje alata za osobe s invaliditetom, kao što su sustavi za pretvaranje teksta u govor.

**Veličina**
  
Jedna od glavnih razlika između LLM-ova i SLM-ova jest veličina modela. LLM-ovi, kao što je ChatGPT (GPT-4), mogu imati procijenjenih 1,76 bilijuna parametara, dok su SLM-ovi otvorenog koda poput Mistral 7B osmišljeni s mnogo manje parametara — približno 7 milijardi. Ta razlika ponajprije proizlazi iz razlika u arhitekturi modela i postupcima treniranja. Primjerice, ChatGPT upotrebljava mehanizam samopažnje u okviru kodera i dekodera, dok Mistral 7B upotrebljava pažnju s kliznim prozorom, što omogućuje učinkovitije treniranje u modelu koji se sastoji samo od dekodera. Ta arhitektonska razlika znatno utječe na složenost i performanse tih modela.

**Razumijevanje**

SLM-ovi se obično optimiziraju za rad u određenim domenama, zbog čega su vrlo specijalizirani, ali mogu imati ograničenu sposobnost šireg kontekstualnog razumijevanja u više područja znanja. Nasuprot tome, LLM-ovi nastoje simulirati ljudsku inteligenciju na sveobuhvatnijoj razini. Trenirani na velikim i raznolikim skupovima podataka, LLM-ovi su osmišljeni tako da dobro rade u raznim domenama te nude veću svestranost i prilagodljivost. Stoga su LLM-ovi prikladniji za širi raspon daljnjih zadataka, kao što su obrada prirodnog jezika i programiranje.

**Računalni resursi**

Treniranje i implementacija LLM-ova zahtijevaju mnogo resursa te često traže znatnu računalnu infrastrukturu, uključujući velike klastere GPU-ova. Primjerice, treniranje modela poput ChatGPT-a od početka može zahtijevati tisuće GPU-ova tijekom duljeg razdoblja. Nasuprot tome, SLM-ovi su zbog manjeg broja parametara dostupniji u pogledu računalnih resursa. Modeli poput Mistral 7B mogu se trenirati i pokretati na lokalnim računalima sa srednje snažnim GPU-ovima, premda treniranje i dalje zahtijeva nekoliko sati rada na više GPU-ova.

**Pristranost**

Pristranost je poznat problem kod LLM-ova, prvenstveno zbog prirode podataka za treniranje. Ti se modeli često oslanjaju na sirove, javno dostupne podatke s interneta, koji mogu nedovoljno zastupati ili pogrešno prikazivati određene skupine, sadržavati pogrešne oznake ili odražavati jezične pristranosti pod utjecajem dijalekata, geografskih razlika i gramatičkih pravila. Osim toga, složenost arhitekture LLM-ova može nenamjerno pojačati pristranost, koja može proći nezapaženo bez pažljivog finog podešavanja. S druge strane, SLM-ovi se treniraju na ograničenijim skupovima podataka specifičnima za određenu domenu pa su po svojoj prirodi manje podložni takvim pristranostima, iako nisu imuni na njih.

**Zaključivanje**

Manja veličina SLM-ova donosi im znatnu prednost u brzini zaključivanja i omogućuje učinkovito generiranje izlaza na lokalnom hardveru bez potrebe za opsežnom paralelnom obradom. Nasuprot tome, LLM-ovi zbog svoje veličine i složenosti često zahtijevaju znatne paralelne računalne resurse kako bi postigli prihvatljivo vrijeme zaključivanja. Istodobno prisustvo više korisnika dodatno usporava vrijeme odgovora LLM-ova, osobito pri implementaciji u velikom opsegu.

Ukratko, premda LLM-ovi i SLM-ovi dijele temeljna načela strojnog učenja, znatno se razlikuju po veličini modela, zahtjevima za resursima, kontekstualnom razumijevanju, podložnosti pristranosti i brzini zaključivanja. Te razlike odražavaju njihovu prikladnost za različite slučajeve upotrebe: LLM-ovi su svestraniji, ali zahtijevaju mnogo resursa, dok SLM-ovi nude učinkovitost specifičnu za određenu domenu uz manje računalne zahtjeve.

***Napomena: U ovoj ćemo lekciji predstaviti SLM-ove na primjeru modela Microsoft Phi-3 / 3.5.***

## Predstavljanje obitelji / Phi-3.5

Obitelj Phi-3 / 3.5 ponajprije je namijenjena tekstualnim, vizualnim i agentskim (MoE) scenarijima primjene:

### Phi-3 / 3.5 Instruct

Ponajprije za generiranje teksta, dovršavanje razgovora, izdvajanje informacija iz sadržaja i slično.

**Phi-3-mini**

Jezični model s 3,8 milijardi parametara bio je dostupan na Microsoft Foundryju te se distribuirao putem Hugging Facea i Ollame. Njegova ponuda koju je udomljavao Microsoft sada je povučena; težine koje je moguće preuzeti i lokalna okruženja za izvođenje zahtijevaju zasebnu provjeru. Phi-3 modeli znatno nadmašuju jezične modele jednake ili veće veličine na ključnim mjerilima (pogledajte rezultate mjerila u nastavku; veći brojevi su bolji). Phi-3-mini nadmašuje modele dvostruko veće veličine, dok Phi-3-small i Phi-3-medium nadmašuju veće modele, uključujući GPT-3.5.

**Phi-3-small i medium**

Sa samo 7 milijardi parametara, Phi-3-small nadmašuje GPT-3.5T na različitim mjerilima za jezik, zaključivanje, programiranje i matematiku.

Phi-3-medium s 14 milijardi parametara nastavlja taj trend i nadmašuje Gemini 1.0 Pro.

**Phi-3.5-mini**

Možemo ga smatrati nadogradnjom modela Phi-3-mini. Broj parametara ostao je isti, ali poboljšana je podrška za više jezika (podržava više od 20 jezika: arapski, kineski, češki, danski, nizozemski, engleski, finski, francuski, njemački, hebrejski, mađarski, talijanski, japanski, korejski, norveški, poljski, portugalski, ruski, španjolski, švedski, tajlandski, turski i ukrajinski) te je dodana bolja podrška za dugi kontekst.

Phi-3.5-mini s 3,8 milijardi parametara nadmašuje jezične modele iste veličine i izjednačen je s modelima dvostruko veće veličine.

### Phi-3 / 3.5 Vision

Model Phi-3/3.5 Instruct možemo smatrati sposobnošću modela Phi da razumije, a Visionom on dobiva oči kojima može razumjeti svijet.


**Phi-3-Vision**

Phi-3-vision sa samo 4,2 milijarde parametara nastavlja taj trend i nadmašuje veće modele kao što su Claude-3 Haiku i Gemini 1.0 Pro V u općim zadacima vizualnog zaključivanja, OCR-u te razumijevanju tablica i dijagrama.


**Phi-3.5-Vision**

Phi-3.5-Vision također je nadogradnja modela Phi-3-Vision, uz dodanu podršku za više slika. Možete ga smatrati poboljšanjem vida: ne samo da može vidjeti slike nego i videozapise.

Phi-3.5-vision nadmašuje veće modele kao što su Claude-3.5 Sonnet i Gemini 1.5 Flash u zadacima OCR-a te razumijevanja tablica i grafikona, a izjednačen je s njima u zadacima općeg vizualnog zaključivanja. Podržava unos više sličica, odnosno zaključivanje na temelju više ulaznih slika


### Phi-3.5-MoE

***Mješavina stručnjaka(MoE)*** omogućuje predtreniranje modela uz mnogo manje računalnih resursa, što znači da se veličina modela ili skupa podataka može znatno povećati uz isti računalni proračun kao i za gusti model. Konkretno, MoE model trebao bi tijekom predtreniranja postići istu kvalitetu kao njegov gusti pandan znatno brže.

Phi-3.5-MoE sastoji se od 16 stručnih modula veličine 3,8 milijardi parametara. Phi-3.5-MoE sa samo 6,6 milijardi aktivnih parametara postiže razinu zaključivanja, jezičnog razumijevanja i matematike sličnu mnogo većim modelima

Možemo upotrijebiti model iz obitelji Phi-3/3.5 za različite scenarije. Za razliku od LLM-a, Phi-3/3.5-mini ili Phi-3/3.5-Vision možete implementirati na rubnim uređajima.


## Kako upotrebljavati modele iz obitelji/Phi-3.5

Želimo upotrebljavati Phi-3/3.5 u različitim scenarijima. Zatim ćemo upotrijebiti Phi-3/3.5 za različite scenarije.

![phi3](../../../translated_images/hr/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Zaključivanje putem API-ja u oblaku

**Modeli Microsoft Foundry**

> **Napomena:** GitHub Models povučen je krajem srpnja 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) izravna je zamjena.

> **Prepreka povezana sa životnim ciklusom (provjereno 11. prosinca 2026.):** Udomljene ponude modela Phi-3/3.5 povučene su iz Microsoft Foundryja. Udomljene nasljednike Phi-4 povlače **17. siječnja 2027.**, pa ne zadovoljavaju rok za reviziju tečaja **11. lipnja 2027.** Nemojte ih postavljati kao zamjenu na šest mjeseci. Pogledajte [pregled životnog ciklusa pružatelja](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Usporedbe u nastavku prikazuju izvorne scenarije podučavanja, a ne aktualnu
preporuku za implementaciju. Težine koje se mogu preuzeti, lokalna okruženja za izvođenje i usluge
trećih strana za udomljavanje podliježu zasebnim licencama i pravilima podrške; ništa od toga nije certificirano datumom
povlačenja Microsoftove udomljene ponude.

- Demo: usporedba učinaka modela Phi-3-mini i Phi-3.5-mini u scenarijima na kineskom jeziku

![phi3](../../../translated_images/hr/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/hr/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Vježbe u oblaku za tekst, računalni vid i MoE i dalje su blokirane dok se ne provjeri podržani način udomljavanja Phi modela
za potrebno razdoblje učenja. Model koji obrađuje samo tekst
ne može zamijeniti model za računalni vid, a zaključivanje gustim modelom ne demonstrira
MoE. Priručnik [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
sadrži pozadinske informacije o implementaciji, no primjeri zahtijevaju i prethodno navedene provjere životnog ciklusa
i mogućnosti.


**NVIDIA NIM**

Uz katalog modela Microsoft Foundry za upotrebu u oblaku možete upotrijebiti i [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) za izvršavanje povezanih poziva. Možete posjetiti NVIDIA NIM kako biste izvršili API pozive za obitelj Phi-3/3.5. NVIDIA NIM (mikrousluge zaključivanja NVIDIA) skup su ubrzanih mikrousluga za zaključivanje osmišljenih kako bi pomogle razvojnim inženjerima da učinkovito implementiraju modele umjetne inteligencije u različitim okruženjima, uključujući oblake, podatkovne centre i radne stanice.

Evo nekih ključnih značajki platforme NVIDIA NIM:

- **Jednostavnost implementacije:** NIM omogućuje implementaciju modela umjetne inteligencije jednom naredbom, što olakšava njihovu integraciju u postojeće radne procese.
- **Optimizirane performanse:** Koristi unaprijed optimizirane NVIDIA-ine mehanizme za inferenciju, kao što su TensorRT i TensorRT-LLM, kako bi osigurao malu latenciju i visoku propusnost.
- **Skalabilnost:** NIM podržava automatsko skaliranje na platformi Kubernetes, što mu omogućuje učinkovitu obradu promjenjivih radnih opterećenja.
- **Sigurnost i kontrola:** Organizacije mogu zadržati kontrolu nad svojim podacima i aplikacijama tako da same ugošćuju NIM mikrousluge na infrastrukturi kojom upravljaju.
- **Standardni API-ji:** NIM pruža API-je usklađene s industrijskim standardima, što olakšava izradu i integraciju aplikacija umjetne inteligencije kao što su chatbotovi, AI asistenti i druge.

NIM je dio paketa NVIDIA AI Enterprise, čiji je cilj pojednostavniti implementaciju i operativnu primjenu modela umjetne inteligencije te osigurati njihov učinkovit rad na NVIDIA-inim GPU-ovima.

- Demonstracija: korištenje platforme NVIDIA NIM za pozivanje Phi-3.5-Vision-API  [[Kliknite ovu poveznicu](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Pokretanje Phi-3/3.5 lokalno
Inferencija u kontekstu Phi-3 ili bilo kojeg jezičnog modela poput GPT-3 odnosi se na postupak generiranja odgovora ili predviđanja na temelju primljenog ulaza. Kada modelu Phi-3 zadate upit ili pitanje, on koristi svoju istreniranu neuronsku mrežu kako bi zaključio koji je odgovor najvjerojatniji i najrelevantniji, analizirajući obrasce i odnose u podacima na kojima je treniran.

**Hugging Face Transformer**
Hugging Face Transformers moćna je biblioteka namijenjena obradi prirodnog jezika (NLP) i drugim zadacima strojnog učenja. Evo nekoliko njezinih ključnih značajki:

1. **Unaprijed trenirani modeli**: Pruža tisuće unaprijed treniranih modela koji se mogu koristiti za različite zadatke, kao što su klasifikacija teksta, prepoznavanje imenovanih entiteta, odgovaranje na pitanja, sažimanje, prevođenje i generiranje teksta.

2. **Interoperabilnost okvira**: Biblioteka podržava više okvira za duboko učenje, uključujući PyTorch, TensorFlow i JAX. To omogućuje treniranje modela u jednom okviru i njegovu upotrebu u drugom.

3. **Multimodalne mogućnosti**: Osim NLP-a, Hugging Face Transformers podržava i zadatke računalnog vida (npr. klasifikaciju slika i detekciju objekata) te obrade zvuka (npr. prepoznavanje govora i klasifikaciju zvuka).

4. **Jednostavnost upotrebe**: Biblioteka nudi API-je i alate za jednostavno preuzimanje i fino podešavanje modela, što je čini pristupačnom i početnicima i stručnjacima.

5. **Zajednica i resursi**: Hugging Face ima aktivnu zajednicu te opsežnu dokumentaciju, tutorijale i vodiče koji korisnicima pomažu da započnu i iskoriste sve mogućnosti biblioteke.
[službena dokumentacija](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) ili njihov [GitHub repozitorij](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Ovo je najčešće korištena metoda, ali zahtijeva i GPU ubrzanje. Primjene poput Vision i MoE zahtijevaju mnogo izračuna, koji će na CPU-u biti vrlo spori ako modeli nisu kvantizirani.


- Demonstracija: korištenje Transformer za pozivanje Phi-3.5-Instruct [Kliknite ovu poveznicu](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstracija: korištenje Transformer za pozivanje Phi-3.5-Vision [Kliknite ovu poveznicu](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstracija: korištenje Transformer za pozivanje Phi-3.5-MoE [Kliknite ovu poveznicu](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) je platforma osmišljena za lakše pokretanje velikih jezičnih modela (LLM-ova) lokalno na vašem računalu. Podržava različite modele, među kojima su Llama 3.1, Phi 3, Mistral i Gemma 2. Platforma pojednostavnjuje postupak objedinjavanjem težina modela, konfiguracije i podataka u jedan paket, čime korisnicima olakšava prilagodbu i izradu vlastitih modela. Ollama je dostupna za macOS, Linux i Windows. Koristan je alat ako želite eksperimentirati s LLM-ovima ili ih implementirati bez oslanjanja na usluge u oblaku. Ollama je najizravniji način: potrebno je samo izvršiti sljedeću naredbu.


```bash

ollama run phi3.5

```

### Dijagnostika teksta za Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) izvršava
inferenciju na vašem hardveru bez pretplate na oblak ili API ključa za model.
Za početnu instalaciju, preuzimanje modela i pružatelja izvršavanja potrebni su
mrežna veza i dovoljno prostora na disku. **Pružatelj izvršavanja** je
komponenta izvršnog okruženja koja pokreće model na CPU-u, GPU-u ili NPU-u.

Ova neobavezna dijagnostika provjerena je pomoću CLI-ja verzije **0.14.0** i predmemorirane CPU
varijante **`Phi-4-mini-instruct-generic-cpu:5`**. Zahtjevi poslani putem CLI-ja i OpenAI SDK-a
vratili su tekst. [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
i [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
u pretpreglednoj su fazi: njihova dokumentacija dopušta nekompatibilne promjene bez najave.
**Razdoblje podrške od šest mjeseci nije potvrđeno.** Ovo smatrajte trenutačnom
dijagnostikom teksta, a ne dovršetkom ove lekcije ili zamjenom za laboratorijske vježbe u oblaku.

Instalirajte izvršno okruženje pomoću [vodiča za postavljanje Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Sljedeće naredbe pokrenite izravno na svom računalu, a ne unutar Codespacesa ili razvojnog
kontejnera. U CLI-ju 0.14.0 provjerite postojeći poslužitelj i odabrani model:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Ako nijedan poslužitelj nije pokrenut, pokrenite ga naredbom `foundry server start`. Ako odabrani
model nije u predmemoriji, najprije provjerite njegovu licencu, veličinu preuzimanja i podržani
hardver. Preuzimanje je zasebna, izričita radnja:

```shell
foundry model download phi-4-mini
```

Nakon što je model u predmemoriji, isprobajte jedan kratak zahtjev. Time se provjerava generiranje, a ne
točnost modela ili trajanje njegove podrške:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Zatim upotrijebite Python okruženje tečaja s instaliranim paketom `openai` .
Iz korijenskog direktorija repozitorija pokrenite [Python dijagnostiku](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Skripta čita trenutačnu adresu povratne petlje poslužitelja i stvarni ID modela
koji je odabran putem CLI-ja. Ne preuzima model, ne pokreće poslužitelj i ne koristi
vjerodajnice za oblak. Priključak se može promijeniti između pokretanja, stoga nemojte kopirati staru adresu.
Ako odabrani model nije u predmemoriji ili poslužitelj nije spreman, skripta se zaustavlja uz
objašnjenje.

Foundry Local ovdje koristi `/v1/chat/completions` , a ne rutu u oblaku
`/openai/v1/responses` . Zamjenski ključ potreban je samo za
sučelje OpenAI klijenta; nije riječ o tajnom ključu za Azure. Sama zamjena krajnje točke
ne može prenijeti vježbe tečaja koje uključuju povijest Responses, ugradbene vektore, slike, ugošćene agente ili
fino podešavanje. U ovoj dijagnostici nije provjerena nijedna lokalna vježba za Vision, MoE ili izvršavanje
alata.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) je višeplatformski akcelerator za inferenciju i treniranje modela strojnog učenja. ONNX Runtime for Generative AI (GENAI) moćan je alat koji pomaže u učinkovitom pokretanju generativnih AI modela na različitim platformama. 

## Što je ONNX Runtime?
ONNX Runtime projekt je otvorenog koda koji omogućuje inferenciju modela strojnog učenja visokih performansi. Podržava modele u formatu Open Neural Network Exchange (ONNX) , koji je standard za prikaz modela strojnog učenja. Inferencija pomoću ONNX Runtime može omogućiti brže korisničko iskustvo i niže troškove, uz podršku za modele iz okvira za duboko učenje kao što su PyTorch i TensorFlow/Keras, kao i klasičnih biblioteka za strojno učenje kao što su scikit-learn, LightGBM, XGBoost itd. ONNX Runtime kompatibilan je s različitim hardverom, upravljačkim programima i operativnim sustavima te pruža optimalne performanse koristeći hardverske akceleratore gdje je to primjenjivo, uz optimizacije i transformacije grafova.

## Što je generativna umjetna inteligencija?
Generativna umjetna inteligencija odnosi se na AI sustave koji mogu generirati novi sadržaj, poput teksta, slika ili glazbe, na temelju podataka na kojima su trenirani. Primjeri uključuju jezične modele poput GPT-3 i modele za generiranje slika poput Stable Diffusion. Biblioteka ONNX Runtime for GenAI pruža petlju generativne umjetne inteligencije za ONNX modele, uključujući inferenciju pomoću ONNX Runtime, obradu logita, pretraživanje i uzorkovanje te upravljanje KV predmemorijom.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI proširuje mogućnosti ONNX Runtime kako bi podržao generativne AI modele. Evo nekih ključnih značajki:

- **Široka podrška za platforme:** Radi na različitim platformama, uključujući Windows, Linux, macOS, Android i iOS.
- **Podrška za modele:** Podržava mnoge popularne generativne AI modele, kao što su LLaMA, GPT-Neo, BLOOM i drugi.
- **Optimizacija performansi:** Uključuje optimizacije za različite hardverske akceleratore, kao što su NVIDIA GPU-ovi, AMD GPU-ovi i drugi2.
- **Jednostavnost upotrebe:** Pruža API-je za jednostavnu integraciju u aplikacije, omogućujući generiranje teksta, slika i drugog sadržaja uz minimalnu količinu koda
- Korisnici mogu pozvati metodu visoke razine generate() ili izvršavati svaku iteraciju modela u petlji, generirajući jedan token po koraku i po želji ažurirajući parametre generiranja unutar petlje.
- ONNX runtime također podržava pohlepno/pretraživanje snopom i uzorkovanje TopP, TopK za generiranje nizova tokena te ugrađenu obradu logita, kao što su penalizacije ponavljanja. Također možete jednostavno dodati prilagođeno bodovanje.

## Prvi koraci
Za početak rada s ONNX Runtime for GENAI možete slijediti ove korake:

### Instalirajte ONNX Runtime:
```Python
pip install onnxruntime
```
### Instalirajte proširenja za generativnu umjetnu inteligenciju:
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
### Demonstracija: korištenje ONNX Runtime GenAI za pozivanje Phi-3.5-Vision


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

Osim referentnih metoda ONNX Runtime, Ollama i Foundry Local, možemo koristiti i kvantizirane modele putem referentnih metoda koje nude različiti proizvođači. Primjeri uključuju okvir Apple MLX s Apple Metal, Qualcomm QNN s NPU-om, Intel OpenVINO s CPU-om/GPU-om itd. Više sadržaja možete pronaći u [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Više

Naučili smo osnove obitelji Phi-3/3.5, ali za bolje razumijevanje SLM-ova potrebno nam je više znanja. Odgovore možete pronaći u Phi-3 Cookbook. Ako želite saznati više, posjetite [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->