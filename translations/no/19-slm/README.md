# Introduksjon til små språkmodeller for generativ KI for nybegynnere
Generativ KI er et fascinerende felt innen kunstig intelligens som fokuserer på å lage systemer som kan generere nytt innhold. Dette innholdet kan omfatte alt fra tekst og bilder til musikk og til og med hele virtuelle miljøer. Et av de mest spennende bruksområdene for generativ KI er språkmodeller.

## Hva er små språkmodeller?

En liten språkmodell (SLM) er en nedskalert variant av en stor språkmodell (LLM). Den benytter mange av de arkitektoniske prinsippene og teknikkene fra LLM-er, samtidig som den krever betydelig mindre datakraft.

SLM-er er en undergruppe av språkmodeller som er utviklet for å generere tekst som ligner på menneskelig språk. I motsetning til sine større motstykker, som GPT-4, er SLM-er mer kompakte og effektive, noe som gjør dem ideelle for bruksområder med begrensede dataressurser. Selv om de er mindre, kan de fortsatt utføre en rekke oppgaver. SLM-er bygges vanligvis ved å komprimere eller destillere LLM-er, med mål om å bevare en betydelig del av funksjonaliteten og de språklige egenskapene til den opprinnelige modellen. Denne reduksjonen i modellstørrelse senker den samlede kompleksiteten og gjør SLM-er mer effektive både når det gjelder minnebruk og datakrav. Til tross for disse optimaliseringene kan SLM-er fortsatt utføre en rekke oppgaver innen behandling av naturlig språk (NLP):

- Tekstgenerering: Lage sammenhengende og kontekstuelt relevante setninger eller avsnitt.
- Tekstfullføring: Forutsi og fullføre setninger basert på en gitt ledetekst.
- Oversettelse: Konvertere tekst fra ett språk til et annet.
- Oppsummering: Korte ned lange tekster til kortere og mer lettfattelige sammendrag.

Dette innebærer imidlertid noen avveininger når det gjelder ytelse eller forståelsesdybde sammenlignet med større modeller.

## Hvordan fungerer små språkmodeller?
SLM-er trenes på enorme mengder tekstdata. Under treningen lærer de mønstre og strukturer i språket, slik at de kan generere tekst som er både grammatisk korrekt og kontekstuelt passende. Treningsprosessen består av:

- Datainnsamling: Samle inn store tekstdata sett fra ulike kilder.
- Forhåndsbehandling: Rense og organisere dataene slik at de egner seg til trening.
- Trening: Bruke maskinlæringsalgoritmer til å lære modellen å forstå og generere tekst.
- Finjustering: Justere modellen for å forbedre ytelsen på bestemte oppgaver.

Utviklingen av SLM-er samsvarer med det økende behovet for modeller som kan brukes i miljøer med begrensede ressurser, for eksempel på mobile enheter eller edge-databehandlingsplattformer, der fullskala LLM-er kan være upraktiske på grunn av de store ressurskravene. Ved å prioritere effektivitet balanserer SLM-er ytelse og tilgjengelighet, noe som gjør det mulig å bruke dem i større grad på tvers av ulike områder.

![slm](../../../translated_images/no/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Læringsmål

I denne leksjonen ønsker vi å introdusere kunnskap om SLM-er og kombinere den med Microsoft Phi-3 for å lære om ulike bruksområder innen tekstinnhold, syn og MoE.

Når du er ferdig med denne leksjonen, skal du kunne svare på følgende spørsmål:

- Hva er en SLM?
- Hva er forskjellen mellom en SLM og en LLM?
- Hva er Microsoft Phi-3/3.5-familien?
- Hvordan kjører man inferens med Microsoft Phi-3/3.5-familien?

Klar? Da setter vi i gang.

## Forskjellene mellom store språkmodeller (LLM-er) og små språkmodeller (SLM-er)

Både LLM-er og SLM-er bygger på grunnleggende prinsipper innen sannsynlighetsbasert maskinlæring, og følger lignende tilnærminger når det gjelder arkitektonisk utforming, treningsmetoder, datagenereringsprosesser og evalueringsteknikker. Flere viktige faktorer skiller imidlertid disse to modelltypene fra hverandre.

## Bruksområder for små språkmodeller

SLM-er har en rekke bruksområder, blant annet:

- Chatboter: Gi kundestøtte og kommunisere med brukere på en samtalebasert måte.
- Innholdsproduksjon: Hjelpe skribenter med å generere ideer eller til og med skrive hele artikler.
- Utdanning: Hjelpe studenter med skriveoppgaver eller med å lære nye språk.
- Tilgjengelighet: Lage verktøy for personer med funksjonsnedsettelser, for eksempel tekst-til-tale-systemer.

**Størrelse**
  
En viktig forskjell mellom LLM-er og SLM-er er størrelsen på modellene. LLM-er som ChatGPT (GPT-4) kan ha anslagsvis 1,76 billioner parametere, mens SLM-er med åpen kildekode, som Mistral 7B, er utviklet med betydelig færre parametere – omtrent 7 milliarder. Denne forskjellen skyldes hovedsakelig ulikheter i modellarkitektur og treningsprosesser. ChatGPT bruker for eksempel en selvoppmerksomhetsmekanisme i et koder-dekoder-rammeverk, mens Mistral 7B bruker oppmerksomhet med glidende vindu, noe som muliggjør mer effektiv trening i en modell med bare en dekoder. Denne arkitektoniske forskjellen har store konsekvenser for modellenes kompleksitet og ytelse.

**Forståelse**

SLM-er er vanligvis optimalisert for ytelse innen bestemte fagområder. Dette gjør dem svært spesialiserte, men kan begrense evnen deres til å gi en bred kontekstuell forståelse på tvers av flere kunnskapsområder. LLM-er har derimot som mål å etterligne menneskelig intelligens på et mer omfattende nivå. LLM-er trenes på store og varierte datasett og er utviklet for å fungere godt på tvers av mange områder, noe som gir større allsidighet og tilpasningsevne. Derfor egner LLM-er seg bedre til et bredere spekter av nedstrømsoppgaver, som behandling av naturlig språk og programmering.

**Databehandling**

Trening og bruk av LLM-er krever mye ressurser og ofte betydelig datainfrastruktur, blant annet store GPU-klynger. Det kan for eksempel være nødvendig med tusenvis av GPU-er over lengre tid for å trene en modell som ChatGPT fra grunnen av. SLM-er har derimot færre parametere og krever dermed mindre datakraft. Modeller som Mistral 7B kan trenes og kjøres på lokale maskiner med moderat GPU-kapasitet, selv om treningen fortsatt krever flere timer med flere GPU-er.

**Skjevheter**

Skjevheter er et kjent problem i LLM-er, hovedsakelig på grunn av egenskapene ved treningsdataene. Disse modellene baserer seg ofte på rå, fritt tilgjengelige data fra internett. Slike data kan underrepresentere eller feilrepresentere enkelte grupper, inneholde feilaktige etiketter eller gjenspeile språklige skjevheter som påvirkes av dialekt, geografiske variasjoner og grammatikkregler. I tillegg kan kompleksiteten i LLM-arkitekturer utilsiktet forsterke skjevheter, som kan gå ubemerket hen uten grundig finjustering. SLM-er trenes derimot på mer avgrensede datasett som er tilpasset bestemte fagområder, og er derfor i utgangspunktet mindre utsatt for slike skjevheter, selv om de ikke er immune mot dem.

**Inferens**

Den mindre størrelsen gir SLM-er en betydelig fordel når det gjelder inferenshastighet. De kan generere resultater effektivt på lokal maskinvare uten omfattende parallellprosessering. LLM-er krever derimot ofte betydelige parallelle dataressurser for å oppnå akseptable inferenstider, på grunn av størrelsen og kompleksiteten. Flere samtidige brukere gjør dessuten LLM-ene tregere til å svare, særlig når de brukes i stor skala.

Oppsummert bygger både LLM-er og SLM-er på grunnleggende prinsipper innen maskinlæring, men de skiller seg betydelig fra hverandre når det gjelder modellstørrelse, ressursbehov, kontekstuell forståelse, sårbarhet for skjevheter og inferenshastighet. Forskjellene gjenspeiler hvor godt de egner seg til ulike bruksområder: LLM-er er mer allsidige, men krever mye ressurser, mens SLM-er tilbyr mer effektivitet innen bestemte fagområder og krever mindre datakraft.

***Merk: I denne leksjonen introduserer vi SLM ved å bruke Microsoft Phi-3 / 3.5 som eksempel.***

## Introduksjon til Phi-3 / Phi-3.5-familien

Phi-3 / 3.5-familien retter seg hovedsakelig mot bruksområder innen tekst, syn og agenter (MoE):

### Phi-3 / 3.5 Instruct

Hovedsakelig for tekstgenerering, fullføring av samtaler og uttrekking av innholdsinformasjon med mer.

**Phi-3-mini**

Språkmodellen på 3,8B er tilgjengelig på Microsoft Foundry, Hugging Face og Ollama. Phi-3-modellene gjør det betydelig bedre enn språkmodeller av samme og større størrelse på viktige referansetester (se tallene nedenfor – høyere tall er bedre). Phi-3-mini gjør det bedre enn modeller som er dobbelt så store, mens Phi-3-small og Phi-3-medium gjør det bedre enn større modeller, inkludert GPT-3.5.

**Phi-3-small og medium**

Med bare 7B parametere slår Phi-3-small GPT-3.5T i en rekke referansetester innen språk, resonnering, koding og matematikk.

Phi-3-medium med 14B parametere fortsetter denne trenden og gjør det bedre enn Gemini 1.0 Pro.

**Phi-3.5-mini**

Vi kan se på den som en oppgradering av Phi-3-mini. Antallet parametere er uendret, men modellen har bedre støtte for flere språk (støtter over 20 språk: arabisk, kinesisk, tsjekkisk, dansk, nederlandsk, engelsk, finsk, fransk, tysk, hebraisk, ungarsk, italiensk, japansk, koreansk, norsk, polsk, portugisisk, russisk, spansk, svensk, thai, tyrkisk, ukrainsk) og bedre støtte for lange kontekster.

Phi-3.5-mini med 3,8B parametere gjør det bedre enn språkmodeller av samme størrelse og er på nivå med modeller som er dobbelt så store.

### Phi-3 / 3.5 Vision

Vi kan se på Phi-3/3.5 Instruct som Phis evne til å forstå, mens Vision gir Phi øyne til å forstå verden.


**Phi-3-Vision**

Phi-3-vision har bare 4,2B parametere, men fortsetter denne trenden og gjør det bedre enn større modeller som Claude-3 Haiku og Gemini 1.0 Pro V på generelle oppgaver innen visuell resonnering, OCR, tabellforståelse og diagramforståelse.


**Phi-3.5-Vision**

Phi-3.5-Vision er også en oppgradering av Phi-3-Vision, med støtte for flere bilder. Du kan se på den som en forbedring av synsevnen: Den kan ikke bare se bilder, men også videoer.

Phi-3.5-vision gjør det bedre enn større modeller som Claude-3.5 Sonnet og Gemini 1.5 Flash på oppgaver innen OCR, tabellforståelse og diagramforståelse, og er på nivå med dem på oppgaver innen generell visuell kunnskapsresonnering. Modellen støtter inndata med flere bilderammer, det vil si resonnering på flere inndatabilder.


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** gjør det mulig å forhåndstrene modeller med langt mindre datakraft. Det betyr at du kan øke størrelsen på modellen eller datasettet betydelig med samme datakraftbudsjett som en tett modell. En MoE-modell bør særlig kunne oppnå samme kvalitet som den tilsvarende tette modellen mye raskere under forhåndstrening.

Phi-3.5-MoE består av 16 ekspertmoduler på 3,8B hver. Med bare 6,6B aktive parametere oppnår Phi-3.5-MoE et tilsvarende nivå innen resonnering, språkforståelse og matematikk som mye større modeller.

Vi kan bruke modeller fra Phi-3/3.5-familien i ulike bruksområder. I motsetning til LLM-er kan du distribuere Phi-3/3.5-mini eller Phi-3/3.5-Vision på kantenheter.


## Slik bruker du modeller fra Phi-3/3.5-familien

Vi ønsker å bruke Phi-3/3.5 i ulike bruksområder. Deretter skal vi bruke Phi-3/3.5 i ulike bruksområder.

![phi3](../../../translated_images/no/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferens via sky-API-er

**Microsoft Foundry Models**

> **Merk:** GitHub Models ble avviklet i slutten av juli 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) er den direkte erstatningen.

> **Merk:** Hele Phi-3/3.5-familien (Instruct-, Vision- og MoE-variantene) ble fjernet fra Microsoft Foundry Models-katalogen 2025-08-30. Bruk `Phi-4` (Instruct) eller `Phi-4-mini-instruct` der i stedet — Phi-3/3.5-eksemplene nedenfor fungerer fortsatt via Hugging Face, Ollama, ONNX Runtime og NVIDIA NIM.

Microsoft Foundry Models tilbyr nå etterfølgerne Phi-4. Bruk `Phi-4` eller `Phi-4-mini-instruct` i stedet for de avviklede Phi-3/3.5-modellene når du følger eksemplene på bruk av sky-API-er.

- Demo: Sammenligning av resultatene for Phi-3-mini og Phi-3.5-mini i kinesiske bruksområder

![phi3](../../../translated_images/no/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/no/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Hvis du vil bruke synsmodeller (multimodale modeller) i skyen, kan du bruke den nå tilgjengelige `Phi-4-multimodal-instruct` via Microsoft Foundry i stedet for de avviklede Phi-3/3.5 Vision-modellene. Bruk `Phi-4` eller `Phi-4-mini-instruct` til tekstoppgaver. Phi-3.5 MoE-modellen er avviklet i Microsoft Foundry, så bruk de andre alternativene som beskrives i denne leksjonen (for eksempel Hugging Face) hvis du vil prøve den. Hvis du er interessert, kan du lese Phi Cookbook for å lære hvordan du kaller Phi-modeller via Microsoft Foundry [Klikk på denne lenken](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

I tillegg til den skybaserte Microsoft Foundry Models-katalogen kan du også bruke [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) til å utføre relaterte kall. Du kan gå til NVIDIA NIM for å utføre API-kall for Phi-3/3.5-familien. NVIDIA NIM (NVIDIA Inference Microservices) er et sett med akselererte inferensmikrotjenester som er utviklet for å hjelpe utviklere med å distribuere KI-modeller effektivt i ulike miljøer, blant annet i skyer, datasentre og arbeidsstasjoner.

Her er noen viktige funksjoner i NVIDIA NIM:

- **Enkel utrulling:** NIM gjør det mulig å distribuere AI-modeller med én enkelt kommando, noe som gjør det enkelt å integrere dem i eksisterende arbeidsflyter.
- **Optimalisert ytelse:** Den benytter NVIDIAs forhåndsoptimaliserte inferensmotorer, for eksempel TensorRT og TensorRT-LLM, for å sikre lav ventetid og høy gjennomstrømning.
- **Skalerbarhet:** NIM støtter automatisk skalering på Kubernetes, slik at den effektivt kan håndtere varierende arbeidsbelastninger.
- **Sikkerhet og kontroll:** Organisasjoner kan beholde kontrollen over dataene og applikasjonene sine ved å være vert for NIM-mikrotjenester på egen administrert infrastruktur.
- **Standard-API-er:** NIM tilbyr bransjestandard-API-er, noe som gjør det enkelt å bygge og integrere AI-applikasjoner som chatboter, AI-assistenter og mer.

NIM er en del av NVIDIA AI Enterprise, som har som mål å forenkle distribusjon og operasjonalisering av AI-modeller og sikre at de kjører effektivt på NVIDIA GPU-er.

- Demo: Bruke NVIDIA NIM til å kalle Phi-3.5-Vision-API  [[Klikk på denne lenken](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Kjøre Phi-3/3.5 lokalt
Inferens i forbindelse med Phi-3, eller en hvilken som helst språkmodell som GPT-3, viser til prosessen med å generere svar eller prediksjoner basert på inndataene modellen mottar. Når du gir Phi-3 en ledetekst eller et spørsmål, bruker den det trente nevrale nettverket sitt til å utlede det mest sannsynlige og relevante svaret ved å analysere mønstre og sammenhenger i dataene den ble trent på.

**Hugging Face Transformer**
Hugging Face Transformers er et kraftig bibliotek utviklet for naturlig språkbehandling (NLP) og andre maskinlæringsoppgaver. Her er noen viktige punkter om det:

1. **Forhåndstrente modeller**: Det tilbyr tusenvis av forhåndstrente modeller som kan brukes til ulike oppgaver, for eksempel tekstklassifisering, gjenkjenning av navngitte entiteter, spørsmålssvar, oppsummering, oversettelse og tekstgenerering.

2. **Samvirke mellom rammeverk**: Biblioteket støtter flere rammeverk for dyp læring, inkludert PyTorch, TensorFlow og JAX. Dette gjør at du kan trene en modell i ett rammeverk og bruke den i et annet.

3. **Multimodale funksjoner**: I tillegg til NLP støtter Hugging Face Transformers også oppgaver innen datasyn (f.eks. bildeklassifisering, objektdeteksjon) og lydbehandling (f.eks. talegjenkjenning, lydklassifisering).

4. **Enkel å bruke**: Biblioteket tilbyr API-er og verktøy for enkelt å laste ned og finjustere modeller, slik at det er tilgjengelig for både nybegynnere og eksperter.

5. **Fellesskap og ressurser**: Hugging Face har et aktivt fellesskap og omfattende dokumentasjon, veiledninger og guider som hjelper brukerne med å komme i gang og få mest mulig ut av biblioteket.
[offisiell dokumentasjon](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) eller [GitHub-repositoriet deres](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Dette er den mest brukte metoden, men den krever også GPU-akselerasjon. Scenarier som Vision og MoE krever tross alt mange beregninger, og kjøringen vil gå svært sakte på CPU hvis de ikke kvantiseres.


- Demo: Bruke Transformer til å kalle Phi-3.5-Instruct [Klikk på denne lenken](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Bruke Transformer til å kalle Phi-3.5-Vision [Klikk på denne lenken](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Bruke Transformer til å kalle Phi-3.5-MoE [Klikk på denne lenken](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) er en plattform utviklet for å gjøre det enklere å kjøre store språkmodeller (LLM-er) lokalt på maskinen din. Den støtter ulike modeller som Llama 3.1, Phi 3, Mistral og Gemma 2, blant andre. Plattformen forenkler prosessen ved å samle modellvekter, konfigurasjon og data i én pakke, slik at det blir enklere for brukere å tilpasse og lage sine egne modeller. Ollama er tilgjengelig for macOS, Linux og Windows. Det er et flott verktøy hvis du vil eksperimentere med eller distribuere LLM-er uten å være avhengig av skytjenester. Ollama er den enkleste måten; du trenger bare å kjøre følgende kommando.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) er Microsofts frakoblede kjøretidsmiljø på enheten for å kjøre modeller som Phi helt på din egen maskinvare – du trenger verken Azure-abonnement, API-nøkkel eller nettverkstilkobling. Det velger automatisk den beste tilgjengelige kjøringsleverandøren (NPU, GPU eller CPU) og eksponerer et OpenAI-kompatibelt endepunkt, slik at eksisterende `openai`/Azure AI Inference SDK-kode kan peke mot det med minimale endringer. Se [dokumentasjonen for Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) for å komme i gang.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Eller bruk SDK-et direkte i Python:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) er en plattformuavhengig akselerator for inferens og trening av maskinlæringsmodeller. ONNX Runtime for Generative AI (GENAI) er et kraftig verktøy som hjelper deg med å kjøre generative AI-modeller effektivt på ulike plattformer.

## Hva er ONNX Runtime?
ONNX Runtime er et åpen kildekode-prosjekt som muliggjør inferens med høy ytelse for maskinlæringsmodeller. Det støtter modeller i formatet Open Neural Network Exchange (ONNX), som er en standard for å representere maskinlæringsmodeller. Inferens med ONNX Runtime kan gi raskere kundeopplevelser og lavere kostnader. Det støtter modeller fra rammeverk for dyp læring som PyTorch og TensorFlow/Keras, samt klassiske maskinlæringsbiblioteker som scikit-learn, LightGBM, XGBoost osv. ONNX Runtime er kompatibelt med ulike typer maskinvare, drivere og operativsystemer, og gir optimal ytelse ved å utnytte maskinvareakseleratorer der det er mulig, sammen med grafoptimaliseringer og transformasjoner.

## Hva er generativ AI?
Generativ AI viser til AI-systemer som kan generere nytt innhold, som tekst, bilder eller musikk, basert på dataene de er trent på. Eksempler inkluderer språkmodeller som GPT-3 og bildegenereringsmodeller som Stable Diffusion. Biblioteket ONNX Runtime for GenAI tilbyr den generative AI-løkken for ONNX-modeller, inkludert inferens med ONNX Runtime, behandling av logits, søk og sampling samt administrasjon av KV-hurtigbuffer.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI utvider funksjonene i ONNX Runtime for å støtte generative AI-modeller. Her er noen viktige funksjoner:

- **Bred plattformstøtte:** Det fungerer på ulike plattformer, inkludert Windows, Linux, macOS, Android og iOS.
- **Modellstøtte:** Det støtter mange populære generative AI-modeller, som LLaMA, GPT-Neo, BLOOM og flere.
- **Ytelsesoptimalisering:** Det inkluderer optimaliseringer for ulike maskinvareakseleratorer som NVIDIA GPU-er, AMD GPU-er og flere2.
- **Enkel å bruke:** Det tilbyr API-er for enkel integrering i applikasjoner, slik at du kan generere tekst, bilder og annet innhold med minimal kode
- Brukere kan kalle en generere() metode på høyt nivå eller kjøre hver iterasjon av modellen i en løkke, generere ett token om gangen og eventuelt oppdatere genereringsparametere i løkken.
- ONNX Runtime støtter også grådig søk/søk med stråler og TopP- og TopK-sampling for å generere token-sekvenser, samt innebygd behandling av logits, for eksempel straffer for repetisjon. Du kan også enkelt legge til egendefinert poengsetting.

## Komme i gang
Følg disse trinnene for å komme i gang med ONNX Runtime for GENAI:

### Installer ONNX Runtime:
```Python
pip install onnxruntime
```
### Installer utvidelsene for generativ AI:
```Python
pip install onnxruntime-genai
```

### Kjør en modell: Her er et enkelt eksempel i Python:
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
### Demo: Bruke ONNX Runtime GenAI til å kalle Phi-3.5-Vision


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

I tillegg til referansemetodene ONNX Runtime, Ollama og Foundry Local kan vi også fullføre referansen for kvantiserte modeller basert på modellreferansemetodene fra ulike produsenter. Eksempler er Apple MLX-rammeverket med Apple Metal, Qualcomm QNN med NPU, Intel OpenVINO med CPU/GPU osv. Du kan også finne mer innhold i [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Mer

Vi har lært det grunnleggende om Phi-3/3.5-familien, men for å lære mer om SLM trenger vi mer kunnskap. Du finner svarene i Phi-3 Cookbook. Hvis du vil lære mer, kan du besøke [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->