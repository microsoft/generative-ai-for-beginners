# Introduktion til små sprogmodeller inden for generativ AI for begyndere
Generativ AI er et fascinerende felt inden for kunstig intelligens, der fokuserer på at skabe systemer, som kan generere nyt indhold. Dette indhold kan spænde fra tekst og billeder til musik og endda hele virtuelle miljøer. En af de mest spændende anvendelser af generativ AI findes inden for sprogmodeller.

## Hvad er små sprogmodeller?

En lille sprogmodel (SLM) er en nedskaleret variant af en stor sprogmodel (LLM), der udnytter mange af de arkitektoniske principper og teknikker fra LLM'er, men har et markant lavere beregningsmæssigt ressourcebehov.

SLM'er er en undergruppe af sprogmodeller, der er designet til at generere menneskelignende tekst. I modsætning til deres større modstykker, såsom GPT-4, er SLM'er mere kompakte og effektive, hvilket gør dem ideelle til anvendelser, hvor de beregningsmæssige ressourcer er begrænsede. På trods af deres mindre størrelse kan de stadig udføre en række forskellige opgaver. SLM'er konstrueres typisk ved at komprimere eller destillere LLM'er med det formål at bevare en væsentlig del af den oprindelige models funktionalitet og sproglige evner. Denne reduktion af modellens størrelse mindsker den samlede kompleksitet og gør SLM'er mere effektive med hensyn til både hukommelsesforbrug og beregningskrav. På trods af disse optimeringer kan SLM'er stadig udføre en lang række opgaver inden for naturlig sprogbehandling (NLP):

- Tekstgenerering: Oprettelse af sammenhængende sætninger eller afsnit, der er relevante for konteksten.
- Tekstfuldførelse: Forudsigelse og fuldførelse af sætninger baseret på en given prompt.
- Oversættelse: Konvertering af tekst fra ét sprog til et andet.
- Opsummering: Sammenfatning af lange tekststykker til kortere og mere overskuelige resuméer.

Dog med visse kompromiser, når det gælder ydeevne eller forståelsesdybde sammenlignet med deres større modstykker.

## Hvordan fungerer små sprogmodeller?
SLM'er trænes på enorme mængder tekstdata. Under træningen lærer de sprogets mønstre og strukturer, så de kan generere tekst, der både er grammatisk korrekt og passende i konteksten. Træningsprocessen omfatter:

- Dataindsamling: Indsamling af store tekstdatasæt fra forskellige kilder.
- Forbehandling: Rensning og organisering af dataene, så de egner sig til træning.
- Træning: Brug af maskinlæringsalgoritmer til at lære modellen at forstå og generere tekst.
- Finjustering: Tilpasning af modellen for at forbedre dens ydeevne på specifikke opgaver.

Udviklingen af SLM'er stemmer overens med det stigende behov for modeller, der kan implementeres i miljøer med begrænsede ressourcer, såsom mobile enheder eller edge computing-platforme, hvor LLM'er i fuld skala kan være upraktiske på grund af deres store ressourcekrav. Ved at fokusere på effektivitet skaber SLM'er balance mellem ydeevne og tilgængelighed og muliggør dermed bredere anvendelse på tværs af forskellige områder.

![slm](../../../translated_images/da/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Læringsmål

I denne lektion håber vi at introducere viden om SLM'er og kombinere den med Microsoft Phi-3 for at lære om forskellige scenarier inden for tekstindhold, vision og MoE.

Når lektionen er slut, bør du kunne besvare følgende spørgsmål:

- Hvad er en SLM?
- Hvad er forskellen mellem en SLM og en LLM?
- Hvad er Microsoft Phi-3/3.5-familien?
- Hvordan kører man inferens med Microsoft Phi-3/3.5-familien?

Er du klar? Lad os komme i gang.

## Forskellene mellem store sprogmodeller (LLM'er) og små sprogmodeller (SLM'er)

Både LLM'er og SLM'er bygger på grundlæggende principper inden for probabilistisk maskinlæring og følger lignende tilgange i deres arkitektoniske design, træningsmetoder, datagenereringsprocesser og teknikker til modelevaluering. Der er dog flere afgørende faktorer, der adskiller disse to typer modeller.

## Anvendelser af små sprogmodeller

SLM'er har en lang række anvendelser, herunder:

- Chatbots: Yder kundesupport og kommunikerer med brugere på en samtalebaseret måde.
- Indholdsoprettelse: Hjælper skribenter ved at generere idéer eller endda skrive hele artikler.
- Uddannelse: Hjælper elever med skriftlige opgaver eller med at lære nye sprog.
- Tilgængelighed: Skaber værktøjer til personer med handicap, såsom tekst-til-tale-systemer.

**Størrelse**
  
En væsentlig forskel mellem LLM'er og SLM'er ligger i modellernes størrelse. LLM'er som ChatGPT (GPT-4) kan anslås at indeholde 1,76 billioner parametre, mens open source-SLM'er som Mistral 7B er designet med betydeligt færre parametre — cirka 7 milliarder. Denne forskel skyldes primært forskelle i modelarkitektur og træningsprocesser. ChatGPT anvender for eksempel en selvopmærksomhedsmekanisme i en encoder-decoder-ramme, mens Mistral 7B bruger opmærksomhed med glidende vindue, hvilket muliggør mere effektiv træning i en model, der kun består af en dekoder. Denne arkitektoniske forskel har stor betydning for modellernes kompleksitet og ydeevne.

**Forståelse**

SLM'er optimeres typisk til ydeevne inden for specifikke fagområder, hvilket gør dem højt specialiserede, men potentielt begrænsede i deres evne til at give en bred kontekstuel forståelse på tværs af flere vidensområder. LLM'er forsøger derimod at simulere menneskelignende intelligens på et mere omfattende niveau. LLM'er er trænet på enorme og forskelligartede datasæt og designet til at klare sig godt på tværs af en række områder, hvilket giver større alsidighed og tilpasningsevne. Derfor egner LLM'er sig bedre til et bredere udvalg af efterfølgende opgaver, såsom naturlig sprogbehandling og programmering.

**Beregning**

Træning og implementering af LLM'er er ressourcekrævende processer, der ofte kræver betydelig beregningsinfrastruktur, herunder GPU-klynger i stor skala. Det kan for eksempel kræve tusindvis af GPU'er over længere tid at træne en model som ChatGPT fra bunden. SLM'er er derimod mere tilgængelige med hensyn til beregningsressourcer, fordi de har færre parametre. Modeller som Mistral 7B kan trænes og køres på lokale maskiner med moderate GPU-ressourcer, selvom træningen stadig kræver flere timer på tværs af flere GPU'er.

**Bias**

Bias er et velkendt problem i LLM'er, primært på grund af træningsdataenes karakter. Disse modeller bygger ofte på rå, offentligt tilgængelige data fra internettet, som kan underrepræsentere eller give et forkert billede af bestemte grupper, indeholde fejlagtig mærkning eller afspejle sproglige skævheder, der påvirkes af dialekt, geografiske variationer og grammatiske regler. Derudover kan kompleksiteten i LLM-arkitekturer utilsigtet forstærke bias, som kan gå ubemærket hen uden omhyggelig finjustering. SLM'er trænes derimod på mere afgrænsede datasæt, der er specifikke for et fagområde, og er derfor i sagens natur mindre modtagelige for sådanne skævheder, selvom de ikke er immune over for dem.

**Inferens**

SLM'ernes mindre størrelse giver dem en betydelig fordel, når det gælder inferenshastighed, så de effektivt kan generere resultater på lokal hardware uden behov for omfattende parallel behandling. LLM'er kræver derimod ofte betydelige parallelle beregningsressourcer for at opnå acceptable inferenstider på grund af deres størrelse og kompleksitet. Flere samtidige brugere sænker yderligere LLM'ernes svartider, især når de implementeres i stor skala.

Kort sagt bygger både LLM'er og SLM'er på et fælles grundlag inden for maskinlæring, men de adskiller sig markant med hensyn til modelstørrelse, ressourcekrav, kontekstuel forståelse, modtagelighed for bias og inferenshastighed. Disse forskelle afspejler, hvor velegnede modellerne er til forskellige anvendelser: LLM'er er mere alsidige, men kræver mange ressourcer, mens SLM'er tilbyder større effektivitet inden for specifikke fagområder med et lavere beregningsmæssigt ressourcebehov.

***Bemærk: I denne lektion introducerer vi SLM'er med Microsoft Phi-3 / 3.5 som eksempel.***

## Introduktion til Phi-3 / Phi-3.5-familien

Phi-3 / 3.5-familien er primært rettet mod anvendelsesscenarier inden for tekst, vision og agenter (MoE):

### Phi-3 / 3.5 Instruct

Primært til tekstgenerering, fuldførelse af chats, udtræk af indholdsinformation osv.

**Phi-3-mini**

Sprogmodellen med 3,8 mia. parametre er tilgængelig på Microsoft Foundry, Hugging Face og Ollama. Phi-3-modellerne klarer sig markant bedre end sprogmodeller af samme og større størrelse på vigtige benchmarks (se benchmarkresultaterne nedenfor; højere tal er bedre). Phi-3-mini klarer sig bedre end modeller, der er dobbelt så store, mens Phi-3-small og Phi-3-medium klarer sig bedre end større modeller, herunder GPT-3.5.

**Phi-3-small & medium**

Med kun 7 mia. parametre slår Phi-3-small GPT-3.5T på en række benchmarks inden for sprog, ræsonnement, kodning og matematik.

Phi-3-medium med 14 mia. parametre fortsætter denne tendens og klarer sig bedre end Gemini 1.0 Pro.

**Phi-3.5-mini**

Man kan betragte den som en opgradering af Phi-3-mini. Antallet af parametre er uændret, men den har fået bedre understøttelse af flere sprog (understøtter over 20 sprog: arabisk, kinesisk, tjekkisk, dansk, nederlandsk, engelsk, finsk, fransk, tysk, hebraisk, ungarsk, italiensk, japansk, koreansk, norsk, polsk, portugisisk, russisk, spansk, svensk, thai, tyrkisk, ukrainsk) ​​og bedre understøttelse af lange kontekster.

Phi-3.5-mini med 3,8 mia. parametre klarer sig bedre end sprogmodeller af samme størrelse og på niveau med modeller, der er dobbelt så store.

### Phi-3 / 3.5 Vision

Man kan betragte Phi-3/3.5 Instruct-modellen som Phi's evne til at forstå, mens Vision giver Phi øjne til at forstå verden.


**Phi-3-Vision**

Phi-3-vision fortsætter denne tendens med kun 4,2 mia. parametre og klarer sig bedre end større modeller som Claude-3 Haiku og Gemini 1.0 Pro V på generelle opgaver inden for visuel ræsonnering, OCR samt forståelse af tabeller og diagrammer.


**Phi-3.5-Vision**

Phi-3.5-Vision er også en opgradering af Phi-3-Vision og tilføjer understøttelse af flere billeder. Man kan betragte det som en forbedring af vision: Modellen kan ikke kun se billeder, men også videoer.

Phi-3.5-vision klarer sig bedre end større modeller som Claude-3.5 Sonnet og Gemini 1.5 Flash inden for OCR og forståelse af tabeller og diagrammer og er på niveau med dem inden for generelle opgaver med visuel vidensræsonnering. Understøtter input med flere billeder, dvs. ræsonnering på flere inputbilleder


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** gør det muligt at fortræne modeller med langt færre beregningsressourcer, hvilket betyder, at du kan øge modellens eller datasættets størrelse markant med det samme beregningsbudget som for en tæt model. En MoE-model bør især kunne opnå samme kvalitet som dens tætte modstykke langt hurtigere under fortræningen.

Phi-3.5-MoE består af 16x3.8B ekspertmoduler. Phi-3.5-MoE opnår med kun 6,6 mia. aktive parametre et tilsvarende niveau inden for ræsonnement, sprogforståelse og matematik som langt større modeller

Vi kan bruge modeller fra Phi-3/3.5-familien til forskellige scenarier. I modsætning til LLM'er kan du implementere Phi-3/3.5-mini eller Phi-3/3.5-Vision på edge-enheder.


## Sådan bruger du modeller fra Phi-3/3.5-familien

Vi håber at bruge Phi-3/3.5 i forskellige scenarier. I det følgende bruger vi Phi-3/3.5 til forskellige scenarier.

![phi3](../../../translated_images/da/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferens via cloud-API'er

**Microsoft Foundry Models**

> **Bemærk:** GitHub Models blev udfaset i slutningen af juli 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) er den direkte erstatning.

> **Bemærk:** Hele Phi-3/3.5-familien (Instruct-, Vision- og MoE-varianterne) blev fjernet fra kataloget over Microsoft Foundry Models den 2025-08-30. Brug i stedet `Phi-4` (Instruct) eller `Phi-4-mini-instruct` dér — Phi-3/3.5-eksemplerne nedenfor fungerer stadig via Hugging Face, Ollama, ONNX Runtime og NVIDIA NIM.

Microsoft Foundry Models tilbyder nu efterfølgerne Phi-4. Brug `Phi-4` eller `Phi-4-mini-instruct` i stedet for de udfasede Phi-3/3.5-modeller, når du følger eksemplerne på cloud-API'er.

- Demo: Sammenligning af resultaterne for Phi-3-mini og Phi-3.5-mini i kinesiske scenarier

![phi3](../../../translated_images/da/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/da/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Hvis du vil bruge visionmodeller (multimodale modeller) i skyen, skal du bruge den aktuelt tilgængelige `Phi-4-multimodal-instruct` via Microsoft Foundry i stedet for de udfasede Phi-3/3.5 Vision-modeller. Til tekstopgaver skal du bruge `Phi-4` eller `Phi-4-mini-instruct`. Phi-3.5 MoE-modellen er blevet udfaset fra Microsoft Foundry, så brug de andre muligheder, der beskrives i denne lektion (for eksempel Hugging Face), hvis du vil eksperimentere med den. Hvis du er interesseret, kan du læse Phi Cookbook for at lære, hvordan du kalder Phi-modeller via Microsoft Foundry [Klik på dette link](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Ud over det cloudbaserede katalog over Microsoft Foundry Models kan du også bruge [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) til at foretage relaterede kald. Du kan besøge NVIDIA NIM for at foretage API-kald til Phi-3/3.5-familien. NVIDIA NIM (NVIDIA Inference Microservices) er en samling accelererede inferensmikrotjenester, der er designet til at hjælpe udviklere med at implementere AI-modeller effektivt i forskellige miljøer, herunder cloudmiljøer, datacentre og arbejdsstationer.

Her er nogle af de vigtigste funktioner i NVIDIA NIM:

- **Nem implementering:** NIM gør det muligt at implementere AI-modeller med én enkelt kommando, hvilket gør det nemt at integrere dem i eksisterende arbejdsgange.
- **Optimeret ydeevne:** Den udnytter NVIDIAs præoptimerede inferensmotorer, såsom TensorRT og TensorRT-LLM, for at sikre lav latenstid og høj gennemstrømning.
- **Skalerbarhed:** NIM understøtter automatisk skalering på Kubernetes, så den effektivt kan håndtere varierende arbejdsbelastninger.
- **Sikkerhed og kontrol:** Organisationer kan bevare kontrollen over deres data og applikationer ved selv at hoste NIM-mikrotjenester på deres egen administrerede infrastruktur.
- **Standard-API'er:** NIM leverer API'er, der følger branchestandarder, og gør det nemt at udvikle og integrere AI-applikationer som chatbots, AI-assistenter med mere.

NIM er en del af NVIDIA AI Enterprise, der har til formål at forenkle implementeringen og driftsættelsen af AI-modeller og sikre, at de kører effektivt på NVIDIA-GPU'er.

- Demo: Brug af NVIDIA NIM til at kalde Phi-3.5-Vision-API  [[Klik på dette link](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Kørsel af Phi-3/3.5 lokalt
Inferens i forbindelse med Phi-3 eller enhver sprogmodel som GPT-3 henviser til processen med at generere svar eller forudsigelser baseret på det input, den modtager. Når du giver Phi-3 en prompt eller et spørgsmål, bruger den sit trænede neurale netværk til at udlede det mest sandsynlige og relevante svar ved at analysere mønstre og sammenhænge i de data, den blev trænet på.

**Hugging Face Transformer**
Hugging Face Transformers er et effektivt bibliotek, der er udviklet til behandling af naturligt sprog (NLP) og andre maskinlæringsopgaver. Her er nogle vigtige punkter om det:

1. **Fortrænede modeller**: Det indeholder tusindvis af fortrænede modeller, der kan bruges til forskellige opgaver såsom tekstklassificering, genkendelse af navngivne entiteter, besvarelse af spørgsmål, opsummering, oversættelse og tekstgenerering.

2. **Interoperabilitet mellem rammeværker**: Biblioteket understøtter flere rammeværker til dyb læring, herunder PyTorch, TensorFlow og JAX. Det gør det muligt at træne en model i ét rammeværk og bruge den i et andet.

3. **Multimodale funktioner**: Ud over NLP understøtter Hugging Face Transformers også opgaver inden for computersyn (f.eks. billedklassificering og objektdetektion) og lydbehandling (f.eks. talegenkendelse og lydklassificering).

4. **Brugervenlighed**: Biblioteket tilbyder API'er og værktøjer, der gør det nemt at downloade og finjustere modeller, så både begyndere og eksperter kan bruge det.

5. **Fællesskab og ressourcer**: Hugging Face har et aktivt fællesskab og omfattende dokumentation, selvstudier og vejledninger, der hjælper brugerne med at komme i gang og få mest muligt ud af biblioteket.
[officiel dokumentation](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) eller deres [GitHub-lager](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Dette er den mest almindeligt anvendte metode, men den kræver også GPU-acceleration. Scenarier som Vision og MoE kræver trods alt mange beregninger, som vil være meget langsomme på en CPU, hvis modellerne ikke kvantiseres.


- Demo: Brug af Transformer til at kalde Phi-3.5-Instruct [Klik på dette link](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Brug af Transformer til at kalde Phi-3.5-Vision [Klik på dette link](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Brug af Transformer til at kalde Phi-3.5-MoE [Klik på dette link](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) er en platform, der er udviklet til at gøre det nemmere at køre store sprogmodeller (LLM'er) lokalt på din maskine. Den understøtter forskellige modeller som Llama 3.1, Phi 3, Mistral og Gemma 2 med flere. Platformen forenkler processen ved at samle modelvægte, konfiguration og data i én pakke, så det bliver nemmere for brugerne at tilpasse og oprette deres egne modeller. Ollama fås til macOS, Linux og Windows. Det er et godt værktøj, hvis du vil eksperimentere med eller implementere LLM'er uden at være afhængig af skytjenester. Ollama er den mest direkte metode; du skal blot udføre følgende kommando.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) er Microsofts offline-runtime til kørsel af modeller som Phi direkte på din egen hardware – intet Azure-abonnement, ingen API-nøgle og ingen netværksforbindelse kræves. Den vælger automatisk den bedst egnede tilgængelige eksekveringsudbyder (NPU, GPU eller CPU) og stiller et OpenAI-kompatibelt slutpunkt til rådighed, så eksisterende kode til `openai`/Azure AI Inference SDK kan bruge den med minimale ændringer. Se [dokumentationen til Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) for at komme i gang.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Eller brug SDK'et direkte i Python:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) er en accelerator til inferens og træning af maskinlæring på tværs af platforme. ONNX Runtime for Generative AI (GENAI) er et effektivt værktøj, der hjælper dig med at køre generative AI-modeller effektivt på forskellige platforme. 

## Hvad er ONNX Runtime?
ONNX Runtime er et open source-projekt, der muliggør højtydende inferens af maskinlæringsmodeller. Det understøtter modeller i formatet Open Neural Network Exchange (ONNX), som er en standard til repræsentation af maskinlæringsmodeller. Inferens med ONNX Runtime kan give kunderne hurtigere oplevelser og lavere omkostninger og understøtter modeller fra rammeværker til dyb læring som PyTorch og TensorFlow/Keras samt klassiske maskinlæringsbiblioteker som scikit-learn, LightGBM, XGBoost osv. ONNX Runtime er kompatibel med forskellig hardware, drivere og operativsystemer og leverer optimal ydeevne ved at udnytte hardwareacceleratorer, hvor det er relevant, sammen med optimeringer og transformationer af grafer.

## Hvad er generativ AI?
Generativ AI henviser til AI-systemer, der kan generere nyt indhold, såsom tekst, billeder eller musik, baseret på de data, de er blevet trænet på. Eksempler omfatter sprogmodeller som GPT-3 og billedgenereringsmodeller som Stable Diffusion. Biblioteket ONNX Runtime for GenAI leverer den generative AI-løkke til ONNX-modeller, herunder inferens med ONNX Runtime, behandling af logits, søgning og sampling samt administration af KV-cache.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI udvider ONNX Runtimes funktioner, så det understøtter generative AI-modeller. Her er nogle af de vigtigste funktioner:

- **Bred platformsunderstøttelse:** Det fungerer på forskellige platforme, herunder Windows, Linux, macOS, Android og iOS.
- **Modelunderstøttelse:** Det understøtter mange populære generative AI-modeller, såsom LLaMA, GPT-Neo, BLOOM med flere.
- **Ydeevneoptimering:** Det omfatter optimeringer til forskellige hardwareacceleratorer såsom NVIDIA-GPU'er, AMD-GPU'er og flere2.
- **Brugervenlighed:** Det indeholder API'er, der gør det nemt at integrere i applikationer, så du kan generere tekst, billeder og andet indhold med minimal mængde kode
- Brugere kan kalde en højniveaumetode generate() eller køre hver gentagelse af modellen i en løkke, hvor der genereres ét token ad gangen, og eventuelt opdatere genereringsparametrene inde i løkken.
- ONNX Runtime understøtter også greedy-/beam-søgning og TopP- og TopK-sampling til generering af tokensekvenser samt indbygget logitbehandling som gentagelsesstraffe. Du kan også nemt tilføje brugerdefineret scoring.

## Kom godt i gang
Følg disse trin for at komme i gang med ONNX Runtime for GENAI:

### Installer ONNX Runtime:
```Python
pip install onnxruntime
```
### Installer udvidelserne til generativ AI:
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
### Demo: Brug af ONNX Runtime GenAI til at kalde Phi-3.5-Vision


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


**Andre**

Ud over referencemetoderne ONNX Runtime, Ollama og Foundry Local kan vi også færdiggøre referencen for kvantiserede modeller baseret på de modelreferencemetoder, som forskellige producenter tilbyder. For eksempel Apple MLX-rammeværket med Apple Metal, Qualcomm QNN med NPU, Intel OpenVINO med CPU/GPU osv. Du kan også finde mere indhold i [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Mere

Vi har lært det grundlæggende om Phi-3/3.5-familien, men hvis vi vil lære mere om SLM, har vi brug for mere viden. Du kan finde svarene i Phi-3 Cookbook. Hvis du vil lære mere, kan du besøge [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->