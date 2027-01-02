# Introduktion til små sprogmodeller til generativ AI for begyndere
Generativ AI er et fascinerende felt inden for kunstig intelligens, der fokuserer på at skabe systemer, som kan generere nyt indhold. Dette indhold kan spænde fra tekst og billeder til musik og endda hele virtuelle miljøer. En af de mest spændende anvendelser af generativ AI er inden for sprogmodeller.

## Hvad er små sprogmodeller?

En lille sprogmodel (SLM) er en nedskaleret variant af en stor sprogmodel (LLM), der udnytter mange af de arkitektoniske principper og teknikker fra LLM'er, samtidig med at den har et markant lavere beregningsmæssigt ressourceforbrug. 

SLM'er er en undergruppe af sprogmodeller, der er designet til at generere menneskelignende tekst. I modsætning til deres større modstykker, såsom GPT-4, er SLM'er mere kompakte og effektive, hvilket gør dem ideelle til anvendelser med begrænsede beregningsressourcer. Trods deres mindre størrelse kan de stadig udføre en række forskellige opgaver. SLM'er konstrueres typisk ved at komprimere eller destillere LLM'er med henblik på at bevare en stor del af den oprindelige models funktionalitet og sproglige evner. Denne reduktion af modellens størrelse mindsker den samlede kompleksitet og gør SLM'er mere effektive med hensyn til både hukommelsesforbrug og beregningskrav. Trods disse optimeringer kan SLM'er stadig udføre en lang række opgaver inden for behandling af naturligt sprog (NLP) opgaver:

- Tekstgenerering: Oprettelse af sammenhængende sætninger eller afsnit, der er relevante i konteksten.
- Tekstfuldførelse: Forudsigelse og fuldførelse af sætninger ud fra en given prompt.
- Oversættelse: Konvertering af tekst fra ét sprog til et andet.
- Opsummering: Forkortelse af lange tekster til kortere, mere overskuelige opsummeringer.

Dog med visse kompromiser med hensyn til ydeevne eller forståelsesdybde sammenlignet med deres større modstykker. 

## Hvordan fungerer små sprogmodeller?
SLM'er trænes på enorme mængder tekstdata. Under træningen lærer de sprogets mønstre og strukturer, så de kan generere tekst, der både er grammatisk korrekt og passende i konteksten. Træningsprocessen omfatter:

- Dataindsamling: Indsamling af store tekstdatasæt fra forskellige kilder.
- Forbehandling: Rensning og organisering af dataene, så de egner sig til træning.
- Træning: Brug af maskinlæringsalgoritmer til at lære modellen at forstå og generere tekst.
- Finjustering: Justering af modellen for at forbedre dens ydeevne på bestemte opgaver.

Udviklingen af SLM'er hænger sammen med det stigende behov for modeller, der kan implementeres i miljøer med begrænsede ressourcer, såsom mobilenheder eller edge computing-platforme, hvor LLM'er i fuld skala kan være upraktiske på grund af deres store ressourcekrav. Ved at fokusere på effektivitet afbalancerer SLM'er ydeevne og tilgængelighed, så de kan anvendes bredere på tværs af forskellige områder.

![slm](../../../translated_images/da/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Læringsmål

I denne lektion vil vi præsentere viden om SLM'er og kombinere den med Microsoft Phi-3 for at lære om forskellige scenarier inden for tekstindhold, vision og MoE.

Når lektionen er slut, bør du kunne besvare følgende spørgsmål:

- Hvad er en SLM?
- Hvad er forskellen mellem en SLM og en LLM?
- Hvad er Microsoft Phi-3/3.5-familien?
- Hvordan kører man inferens med Microsoft Phi-3/3.5-familien?

Klar? Lad os komme i gang. Phi-3/3.5-sammenligningerne nedenfor er stadig en del af lektionens
læringsmål. Den [Foundry Local-tekstdianostik](#foundry-local-text-diagnostic)
kontrollerer en separat cachelagret Phi-model; den gennemfører ikke øvelserne i vision eller
mixture of experts.

## Forskellene mellem store sprogmodeller (LLM'er) og små sprogmodeller (SLM'er)

Både LLM'er og SLM'er bygger på grundlæggende principper inden for probabilistisk maskinlæring og følger lignende tilgange i deres arkitektoniske design, træningsmetoder, datagenereringsprocesser og modelvurderingsteknikker. Der er dog flere vigtige faktorer, der adskiller disse to typer modeller.

## Anvendelser af små sprogmodeller

SLM'er har en lang række anvendelser, herunder:

- Chatbots: Yder kundesupport og fører samtaler med brugere.
- Indholdsskabelse: Hjælper skribenter med at udvikle idéer eller endda skrive hele artikler.
- Uddannelse: Hjælper elever med skriveopgaver eller med at lære nye sprog.
- Tilgængelighed: Udvikling af værktøjer til personer med handicap, såsom tekst-til-tale-systemer.

**Størrelse**
  
En væsentlig forskel mellem LLM'er og SLM'er er modellernes størrelse. LLM'er som ChatGPT (GPT-4)kan bestå af anslået 1,76 billioner parametre, mens open source-SLM'er som Mistral 7B er designet med markant færre parametre – cirka 7 milliarder. Denne forskel skyldes primært forskelle i modelarkitektur og træningsprocesser. ChatGPT anvender for eksempel en self-attention-mekanisme i en encoder-decoder-arkitektur, mens Mistral 7B bruger sliding window attention, hvilket muliggør mere effektiv træning i en decoder-only-model. Denne arkitektoniske forskel har store konsekvenser for modellernes kompleksitet og ydeevne.

**Forståelse**

SLM'er er typisk optimeret til ydeevne inden for bestemte områder, hvilket gør dem meget specialiserede, men potentielt begrænsede i deres evne til at skabe en bred kontekstuel forståelse på tværs af flere vidensområder. LLM'er sigter derimod mod at efterligne menneskelignende intelligens på et mere omfattende niveau. LLM'er trænes på enorme, forskelligartede datasæt og er designet til at fungere godt på tværs af en række områder, hvilket giver større alsidighed og tilpasningsevne. Derfor egner LLM'er sig bedre til et bredere udvalg af efterfølgende opgaver, såsom behandling af naturligt sprog og programmering.

**Beregning**

Træning og implementering af LLM'er er ressourcekrævende processer, der ofte kræver omfattende beregningsinfrastruktur, herunder store GPU-klynger. Det kan for eksempel kræve tusindvis af GPU'er over længere tid at træne en model som ChatGPT fra bunden. SLM'er har derimod færre parametre og er derfor mere tilgængelige med hensyn til beregningsressourcer. Modeller som Mistral 7B kan trænes og køres på lokale maskiner med moderate GPU-ressourcer, selvom træningen stadig kræver flere timer på tværs af flere GPU'er.

**Bias**

Bias er et velkendt problem i LLM'er, primært på grund af træningsdataenes karakter. Disse modeller bygger ofte på rå, offentligt tilgængelige data fra internettet, som kan underrepræsentere eller give et misvisende billede af bestemte grupper, indeholde fejlagtig mærkning eller afspejle sproglige skævheder påvirket af dialekt, geografiske forskelle og grammatiske regler. Desuden kan LLM-arkitekturernes kompleksitet utilsigtet forstærke bias, som kan gå ubemærket hen uden omhyggelig finjustering. SLM'er trænes derimod på mere afgrænsede, domænespecifikke datasæt og er derfor i sagens natur mindre udsatte for sådanne skævheder, selvom de ikke er immune over for dem.

**Inferens**

SLM'ernes mindre størrelse giver dem en betydelig fordel med hensyn til inferenshastighed, så de effektivt kan generere resultater på lokal hardware uden behov for omfattende parallel behandling. LLM'er kræver derimod ofte betydelige parallelle beregningsressourcer for at opnå acceptable inferenstider på grund af deres størrelse og kompleksitet. Flere samtidige brugere gør LLM'ernes svartider endnu længere, især når de implementeres i stor skala.

Kort sagt bygger både LLM'er og SLM'er på et fælles grundlag inden for maskinlæring, men de adskiller sig markant med hensyn til modelstørrelse, ressourcekrav, kontekstuel forståelse, modtagelighed for bias og inferenshastighed. Forskellene afspejler, hvor velegnede modellerne er til forskellige anvendelser: LLM'er er mere alsidige, men kræver flere ressourcer, mens SLM'er giver domænespecifik effektivitet med lavere beregningskrav.

***Bemærk: I denne lektion introducerer vi SLM'er med Microsoft Phi-3 / 3.5 som eksempel.***

## Introduktion til Phi-3 / Phi-3.5-familien

Phi-3 / 3.5-familien er primært rettet mod tekst, vision og Agent (MoE) anvendelsesscenarier:

### Phi-3 / 3.5 Instruct

Primært til tekstgenerering, fuldførelse af chat og udtræk af indholdsinformation m.m.

**Phi-3-mini**

Sprogmodellen på 3,8 mia. parametre blev tilbudt på Microsoft Foundry og distribueret via Hugging Face og Ollama. Microsofts hostede tilbud er nu udfaset; downloadbare vægte og lokale runtimes skal kontrolleres særskilt. Phi-3-modeller klarer sig markant bedre end sprogmodeller med samme eller større størrelse på vigtige benchmarks (se benchmarktal nedenfor; højere tal er bedre). Phi-3-mini klarer sig bedre end modeller, der er dobbelt så store, mens Phi-3-small og Phi-3-medium klarer sig bedre end større modeller, herunder GPT-3.5.

**Phi-3-small og medium**

Med kun 7 mia. parametre slår Phi-3-small GPT-3.5T på en række benchmarks inden for sprog, ræsonnement, kodning og matematik.

Phi-3-medium med 14 mia. parametre fortsætter denne tendens og klarer sig bedre end Gemini 1.0 Pro.

**Phi-3.5-mini**

Vi kan betragte den som en opgradering af Phi-3-mini. Antallet af parametre er uændret, men den er blevet bedre til at understøtte flere sprog (understøtter over 20 sprog: arabisk, kinesisk, tjekkisk, dansk, hollandsk, engelsk, finsk, fransk, tysk, hebraisk, ungarsk, italiensk, japansk, koreansk, norsk, polsk, portugisisk, russisk, spansk, svensk, thai, tyrkisk og ukrainsk) ​​og har fået stærkere understøttelse af lange kontekster.

Phi-3.5-mini med 3,8 mia. parametre klarer sig bedre end sprogmodeller af samme størrelse og på niveau med modeller, der er dobbelt så store.

### Phi-3 / 3.5 Vision

Vi kan betragte Instruct-modellen i Phi-3/3.5 som Phis evne til at forstå, mens Vision giver Phi øjne til at forstå verden.


**Phi-3-Vision**

Phi-3-vision har kun 4,2 mia. parametre, men fortsætter denne tendens og klarer sig bedre end større modeller som Claude-3 Haiku og Gemini 1.0 Pro V på generelle opgaver inden for visuel ræsonnering, OCR samt forståelse af tabeller og diagrammer.


**Phi-3.5-Vision**

Phi-3.5-Vision er også en opgradering af Phi-3-Vision og understøtter flere billeder. Man kan betragte den som en forbedring af vision: Nu kan den ikke kun se billeder, men også videoer.

Phi-3.5-vision klarer sig bedre end større modeller som Claude-3.5 Sonnet og Gemini 1.5 Flash på opgaver inden for OCR og forståelse af tabeller og diagrammer, og på niveau med dem på generelle opgaver inden for visuel vidensræsonnering. Understøtter input med flere frames, dvs. ræsonnering på flere inputbilleder


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** gør det muligt at fortræne modeller med langt mindre beregningskraft, hvilket betyder, at du med det samme beregningsbudget som til en tæt model kan øge modellens eller datasættets størrelse markant. En MoE-model bør især kunne opnå samme kvalitet som sin tætte modpart langt hurtigere under fortræningen.

Phi-3.5-MoE består af 16 ekspertmoduler med hver 3,8 mia. parametre. Phi-3.5-MoE opnår med kun 6,6 mia. aktive parametre et tilsvarende niveau inden for ræsonnering, sprogforståelse og matematik som langt større modeller

Vi kan bruge Phi-3/3.5-familiens model til forskellige scenarier. I modsætning til LLM'er kan du implementere Phi-3/3.5-mini eller Phi-3/3.5-Vision på edge-enheder.


## Sådan bruger du Phi-3/3.5-familiens modeller

Vi håber at bruge Phi-3/3.5 i forskellige scenarier. Derefter bruger vi Phi-3/3.5 i forskellige scenarier.

![phi3](../../../translated_images/da/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferens via cloud-API'er

**Microsoft Foundry Models**

> **Bemærk:** GitHub Models blev udfaset ved udgangen af juli 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) er den direkte erstatning.

> **Livscyklusblokering (kontrolleret 11. december 2026):** Phi-3/3.5-tilbuddene med hosting blev udfaset fra Microsoft Foundry. De hostede efterfølgere Phi-4 udfases **17. januar 2027**, og opfylder derfor ikke kursets **11. juni 2027** skæringsdato for gennemgang. Klargør dem ikke som erstatninger for seks måneder. Se [gennemgangen af udbydernes livscyklus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Sammenligningerne nedenfor viser de oprindelige undervisningsscenarier, ikke en aktuel
anbefaling til implementering. Downloadbare vægte, lokale runtimes og hosting fra tredjeparter
har separate licenser og supportpolitikker; ingen af dem er certificeret i forhold til
udfasningsdatoen for et Microsoft-hostet tilbud.

- Demo: Sammenligning af virkningerne af Phi-3-mini og Phi-3.5-mini i kinesiske scenarier

![phi3](../../../translated_images/da/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/da/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Cloudøvelserne med tekst, vision og MoE er fortsat blokeret, indtil en understøttet Phi-hostingløsning
er verificeret for den påkrævede læringsperiode. En model, der kun håndterer tekst,
kan ikke erstatte en visionsmodel, og inferens med en tæt model demonstrerer ikke
MoE. Se [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
for baggrund om implementering; eksemplerne kræver dog også kontroller af livscyklus
og funktioner som nævnt ovenfor.


**NVIDIA NIM**

Ud over det cloudbaserede katalog over Microsoft Foundry Models kan du også bruge [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) til at udføre relaterede kald. Du kan besøge NVIDIA NIM for at udføre API-kaldene for Phi-3/3.5-familien. NVIDIA NIM (NVIDIA Inference Microservices) er et sæt accelererede inferensmikrotjenester, der er udviklet til at hjælpe udviklere med effektiv implementering af AI-modeller i forskellige miljøer, herunder clouds, datacentre og arbejdsstationer.

Her er nogle af de vigtigste funktioner i NVIDIA NIM:

- **Nem implementering:** NIM gør det muligt at implementere AI-modeller med en enkelt kommando, hvilket gør det enkelt at integrere dem i eksisterende arbejdsgange.
- **Optimeret ydeevne:** NIM udnytter NVIDIAs forhåndsoptimerede inferensmotorer, såsom TensorRT og TensorRT-LLM, for at sikre lav latenstid og høj gennemstrømning.
- **Skalerbarhed:** NIM understøtter automatisk skalering på Kubernetes, så løsningen effektivt kan håndtere varierende arbejdsbelastninger.
- **Sikkerhed og kontrol:** Organisationer kan bevare kontrollen over deres data og applikationer ved selv at hoste NIM-mikrotjenester på deres egen administrerede infrastruktur.
- **Standard-API'er:** NIM leverer API'er, der følger branchestandarder, hvilket gør det nemt at bygge og integrere AI-applikationer som chatbots, AI-assistenter og meget mere.

NIM er en del af NVIDIA AI Enterprise, som har til formål at forenkle implementeringen og driftsættelsen af AI-modeller og sikre, at de kører effektivt på NVIDIA GPU'er.

- Demo: Brug NVIDIA NIM til at kalde Phi-3.5-Vision-API  [[Klik på dette link](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Kør Phi-3/3.5 lokalt
Inferens i forbindelse med Phi-3 eller en hvilken som helst sprogmodel som GPT-3 henviser til processen med at generere svar eller forudsigelser ud fra det input, modellen modtager. Når du giver Phi-3 en prompt eller et spørgsmål, bruger modellen sit trænede neurale netværk til at udlede det mest sandsynlige og relevante svar ved at analysere mønstre og sammenhænge i de data, den er trænet på.

**Hugging Face Transformers**
Hugging Face Transformers er et effektivt bibliotek, der er udviklet til behandling af naturligt sprog (NLP) og andre maskinlæringsopgaver. Her er nogle af de vigtigste punkter:

1. **Fortrænede modeller**: Biblioteket indeholder tusindvis af fortrænede modeller, der kan bruges til forskellige opgaver såsom tekstklassificering, genkendelse af navngivne enheder, spørgsmål og svar, opsummering, oversættelse og tekstgenerering.

2. **Kompatibilitet mellem frameworks**: Biblioteket understøtter flere frameworks til deep learning, herunder PyTorch, TensorFlow og JAX. Det gør det muligt at træne en model i ét framework og bruge den i et andet.

3. **Multimodale funktioner**: Ud over NLP understøtter Hugging Face Transformers også opgaver inden for computersyn (f.eks. billedklassificering og objektdetektion) og lydbehandling (f.eks. talegenkendelse og lydklassificering).

4. **Nem at bruge**: Biblioteket tilbyder API'er og værktøjer, der gør det nemt at hente og finjustere modeller, så det er tilgængeligt for både begyndere og eksperter.

5. **Fællesskab og ressourcer**: Hugging Face har et aktivt fællesskab og omfattende dokumentation, vejledninger og guider, der hjælper brugerne med at komme i gang og få mest muligt ud af biblioteket.
[officiel dokumentation](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) eller deres [GitHub-lager](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Dette er den mest anvendte metode, men den kræver også GPU-acceleration. Scenarier som Vision og MoE kræver trods alt mange beregninger, som går meget langsomt på en CPU, hvis de ikke kvantiseres.


- Demo: Brug Transformer til at kalde Phi-3.5-Instruct [Klik på dette link](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Brug Transformer til at kalde Phi-3.5-Vision [Klik på dette link](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Brug Transformer til at kalde Phi-3.5-MoE [Klik på dette link](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) er en platform, der er udviklet til at gøre det nemmere at køre store sprogmodeller (LLM'er) lokalt på din maskine. Den understøtter forskellige modeller, såsom Llama 3.1, Phi 3, Mistral og Gemma 2. Platformen forenkler processen ved at samle modelvægte, konfiguration og data i én pakke, så det bliver nemmere for brugerne at tilpasse og oprette deres egne modeller. Ollama fås til macOS, Linux og Windows. Det er et godt værktøj, hvis du vil eksperimentere med eller implementere LLM'er uden at være afhængig af cloudtjenester. Ollama er den mest direkte løsning; du skal blot køre følgende kommando.


```bash

ollama run phi3.5

```

### Tekstdiagnosticering af Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) kører
inferens på din egen hardware uden et cloudabonnement eller en model-API-nøgle.
Den indledende installation, download af modeller og download af eksekveringsudbydere kræver
en netværksforbindelse og tilstrækkelig diskplads. En **eksekveringsudbyder** er den
runtime-komponent, der kører modellen på en CPU, GPU eller NPU.

Denne valgfri diagnosticering blev kontrolleret med CLI **0.14.0** og den cachelagrede CPU-
variant **`Phi-4-mini-instruct-generic-cpu:5`**. Både CLI- og OpenAI SDK-anmodninger
returnerede tekst. CLI'en [CLI'en](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
og [REST API'en](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
er forhåndsvisninger: Dokumentationen for dem tillader ændringer, der kan medføre brud på kompatibiliteten, uden varsel.
**En supportperiode på seks måneder er ikke bekræftet.** Betragt dette som en aktuel tekst-
diagnosticering, ikke som en fuldførelse af denne lektion eller en erstatning for cloudøvelser.

Installér runtime-miljøet ved hjælp af [installationsvejledningen til Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Kør følgende på din lokale maskine, ikke inde i Codespaces eller en udviklings-
container. I CLI 0.14.0 kan du undersøge den eksisterende server og den valgte model:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Hvis ingen server kører, skal du starte den med `foundry server start`. Hvis den valgte
model ikke er cachelagret, skal du først gennemgå dens licens, downloadstørrelse og understøttede
hardware. Download er en separat, eksplicit handling:

```shell
foundry model download phi-4-mini
```

Når modellen er cachelagret, kan du prøve en kort anmodning. Det tester genereringen, ikke
modellens nøjagtighed eller supportperiode:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Brug derefter kursets Python-miljø med pakken `openai` installeret.
Kør [Python-diagnosticeringsscriptet](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

fra roden af lageret. Scriptet læser serverens aktuelle loopback-adresse og det faktiske model-id,
som CLI'en har valgt. Det downloader ikke en model, starter ikke en server og bruger ikke cloud-
legitimationsoplysninger. Porten kan ændres mellem kørsler, så brug ikke en gammel adresse.
Hvis den valgte model ikke er cachelagret, eller serveren ikke er klar, afsluttes scriptet med en
forklaring.

Foundry Local bruger `/v1/chat/completions` den lokale rute her, ikke cloudruten
`/openai/v1/responses` Pladsholdernøglen er kun påkrævet af OpenAI-
klientgrænsefladen; den er ikke en Azure-hemmelighed. En udskiftning af slutpunktet alene
kan ikke overføre kursets øvelser med Responses-historik, embeddings, billeder, hostede agenter eller
finjustering. Ingen lokal øvelse med vision, MoE eller værktøjsudførelse blev
valideret i denne diagnosticering.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) er en maskinlæringsaccelerator til inferens og træning på tværs af platforme. ONNX Runtime for generativ AI (GENAI) er et effektivt værktøj, der hjælper dig med at køre generative AI-modeller effektivt på tværs af forskellige platforme. 

## Hvad er ONNX Runtime?
ONNX Runtime er et open source-projekt, der muliggør inferens af maskinlæringsmodeller med høj ydeevne. Det understøtter modeller i Open Neural Network Exchange- (ONNX) formatet, som er en standard til repræsentation af maskinlæringsmodeller. Inferens med ONNX Runtime kan give hurtigere kundeoplevelser og lavere omkostninger. Det understøtter modeller fra frameworks til deep learning, såsom PyTorch og TensorFlow,/Keras samt klassiske biblioteker til maskinlæring, såsom scikit-learn, LightGBM, XGBoost osv. ONNX Runtime er kompatibelt med forskellige typer hardware, drivere og operativsystemer og leverer optimal ydeevne ved at udnytte hardwareacceleratorer, hvor det er relevant, samt ved hjælp af optimeringer og transformationer af grafer.

## Hvad er generativ AI?
Generativ AI henviser til AI-systemer, der kan generere nyt indhold, såsom tekst, billeder eller musik, baseret på de data, de er trænet på. Eksempler omfatter sprogmodeller som GPT-3 og billedgenereringsmodeller som Stable Diffusion. Biblioteket ONNX Runtime for GenAI leverer det generative AI-loop til ONNX-modeller, herunder inferens med ONNX Runtime, behandling af logits, søgning og sampling samt håndtering af KV-cache.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI udvider ONNX Runtimes funktioner, så det understøtter generative AI-modeller. Her er nogle af de vigtigste funktioner:

- **Bred platformunderstøttelse:** Det fungerer på forskellige platforme, herunder Windows, Linux, macOS, Android og iOS.
- **Modelunderstøttelse:** Det understøtter mange populære generative AI-modeller, såsom LLaMA, GPT-Neo, BLOOM og flere.
- **Ydeevneoptimering:** Det indeholder optimeringer til forskellige hardwareacceleratorer, såsom NVIDIA GPU'er, AMD GPU'er og flere2.
- **Nem at bruge:** Det leverer API'er, der gør det nemt at integrere løsningen i applikationer, så du kan generere tekst, billeder og andet indhold med minimal kode
- Brugere kan kalde en overordnet generate() metode eller køre hver gentagelse af modellen i et loop, hvor der genereres ét token ad gangen, og eventuelt opdatere genereringsparametrene i loopet.
- ONNX Runtime understøtter også greedy/beam search samt TopP- og TopK-sampling til generering af tokensekvenser og indbygget behandling af logits, såsom gentagelsesstraffe. Du kan også nemt tilføje brugerdefineret scoring.

## Kom godt i gang
Følg disse trin for at komme i gang med ONNX Runtime for GENAI:

### Installér ONNX Runtime:
```Python
pip install onnxruntime
```
### Installér udvidelserne til generativ AI:
```Python
pip install onnxruntime-genai
```

### Kør en model: Her er et enkelt eksempel i Python:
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
### Demo: Brug ONNX Runtime GenAI til at kalde Phi-3.5-Vision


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


**Andet**

Ud over referencemetoderne ONNX Runtime, Ollama og Foundry Local kan vi også færdiggøre referencen for kvantiserede modeller baseret på de modelreferencemetoder, som forskellige producenter tilbyder. For eksempel Apple MLX-frameworket med Apple Metal, Qualcomm QNN med NPU og Intel OpenVINO med CPU/GPU osv. Du kan også finde mere indhold i [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Mere

Vi har lært det grundlæggende om Phi-3/3.5-familien, men hvis vi vil lære mere om SLM, har vi brug for mere viden. Du kan finde svarene i Phi-3 Cookbook. Hvis du vil lære mere, kan du besøge [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->