# Introduksjon til små språkmodeller for generativ KI for nybegynnere
Generativ KI er et fascinerende felt innen kunstig intelligens som handler om å lage systemer som kan generere nytt innhold. Dette innholdet kan være alt fra tekst og bilder til musikk og til og med komplette virtuelle miljøer. En av de mest spennende bruksområdene for generativ KI er språkmodeller.

## Hva er små språkmodeller?

En liten språkmodell (SLM) er en nedskalert variant av en stor språkmodell (LLM), som benytter mange av de arkitektoniske prinsippene og teknikkene fra LLM-er, samtidig som den krever betydelig mindre databehandlingsressurser. 

SLM-er er en delmengde av språkmodeller som er utviklet for å generere tekst som ligner menneskelig tekst. I motsetning til større motparter, som GPT-4, er SLM-er mer kompakte og effektive, noe som gjør dem ideelle for bruksområder der databehandlingsressursene er begrensede. Selv om de er mindre, kan de fortsatt utføre en rekke oppgaver. SLM-er lages vanligvis ved å komprimere eller destillere LLM-er, med mål om å beholde en betydelig del av den opprinnelige modellens funksjonalitet og språklige evner. Når modellen blir mindre, reduseres den samlede kompleksiteten, og SLM-er blir mer effektive både når det gjelder minnebruk og databehandlingskrav. Til tross for disse optimaliseringene kan SLM-er fortsatt utføre et bredt spekter av oppgaver innen naturlig språkbehandling (NLP) -oppgaver:

- Tekstgenerering: Lage sammenhengende setninger eller avsnitt som er relevante i konteksten.
- Tekstfullføring: Forutsi og fullføre setninger basert på en gitt ledetekst.
- Oversettelse: Konvertere tekst fra ett språk til et annet.
- Oppsummering: Korte ned lange tekster til kortere og mer lettfattelige sammendrag.

Riktignok med visse kompromisser når det gjelder ytelse eller dybden i forståelsen sammenlignet med større modeller. 

## Hvordan fungerer små språkmodeller?
SLM-er trenes på store mengder tekstdata. Under treningen lærer de språkets mønstre og strukturer, slik at de kan generere tekst som både er grammatisk korrekt og passende i konteksten. Treningsprosessen omfatter:

- Datainnsamling: Samle store tekstdatasett fra ulike kilder.
- Forbehandling: Rense og organisere dataene slik at de egner seg til trening.
- Trening: Bruke maskinlæringsalgoritmer til å lære modellen å forstå og generere tekst.
- Finjustering: Tilpasse modellen for å forbedre ytelsen på bestemte oppgaver.

Utviklingen av SLM-er samsvarer med det økende behovet for modeller som kan kjøres i miljøer med begrensede ressurser, for eksempel på mobilenheter eller plattformer for kantdatabehandling, der LLM-er i full størrelse kan være upraktiske på grunn av de store ressurskravene. Ved å prioritere effektivitet balanserer SLM-er ytelse og tilgjengelighet, slik at de kan brukes i flere ulike områder.

![slm](../../../translated_images/no/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Læringsmål

I denne leksjonen ønsker vi å introdusere kunnskap om SLM-er og kombinere den med Microsoft Phi-3, slik at vi kan lære om ulike scenarioer innen tekstinnhold, visjon og MoE.

Når du er ferdig med denne leksjonen, skal du kunne svare på følgende spørsmål:

- Hva er en SLM?
- Hva er forskjellen mellom en SLM og en LLM?
- Hva er Microsoft Phi-3/3.5-familien?
- Hvordan kjører man inferens med Microsoft Phi-3/3.5-familien?

Klar? La oss sette i gang. Phi-3/3.5-sammenligningene nedenfor utgjør fortsatt leksjonens
læringsmål. Den [tekstdiagnostikken i Foundry Local](#foundry-local-text-diagnostic)
kontrollerer en separat, bufret Phi-modell; den fullfører ikke øvelsene for visjon eller
blanding av eksperter.

## Forskjellene mellom store språkmodeller (LLM-er) og små språkmodeller (SLM-er)

Både LLM-er og SLM-er bygger på grunnleggende prinsipper fra sannsynlighetsbasert maskinlæring og følger lignende tilnærminger i arkitektur, treningsmetoder, datagenerering og evaluering av modeller. Flere viktige faktorer skiller likevel disse to typene modeller fra hverandre.

## Bruksområder for små språkmodeller

SLM-er har et bredt spekter av bruksområder, blant annet:

- Chatboter: Gi kundestøtte og kommunisere med brukere på en samtalebasert måte.
- Innholdsproduksjon: Hjelpe skribenter med å generere ideer eller til og med skrive utkast til hele artikler.
- Utdanning: Hjelpe elever og studenter med skriveoppgaver eller med å lære nye språk.
- Tilgjengelighet: Lage verktøy for personer med funksjonsnedsettelser, for eksempel systemer for tekst-til-tale.

**Størrelse**
  
En viktig forskjell mellom LLM-er og SLM-er er størrelsen på modellene. LLM-er som ChatGPT (GPT-4), kan ha anslagsvis 1,76 billioner parametere, mens åpen kildekode-SLM-er som Mistral 7B er utformet med betydelig færre parametere – omtrent 7 milliarder. Denne forskjellen skyldes hovedsakelig forskjeller i modellarkitektur og treningsprosesser. ChatGPT bruker for eksempel en selvoppmerksomhetsmekanisme i et koder–dekoder-rammeverk, mens Mistral 7B bruker oppmerksomhet med glidende vindu, som muliggjør mer effektiv trening i en modell med bare dekoder. Denne arkitektoniske variasjonen har store konsekvenser for modellenes kompleksitet og ytelse.

**Forståelse**

SLM-er er vanligvis optimalisert for ytelse innen bestemte fagområder. De er derfor svært spesialiserte, men kan ha begrenset evne til å forstå bred kontekst på tvers av flere kunnskapsområder. LLM-er har derimot som mål å etterligne menneskelig intelligens på et mer omfattende nivå. LLM-er trenes på store og varierte datasett og utformes for å fungere godt på tvers av ulike fagområder, noe som gir større allsidighet og tilpasningsevne. Derfor egner LLM-er seg bedre til et bredere utvalg av nedstrømsoppgaver, som naturlig språkbehandling og programmering.

**Databehandling**

Trening og distribusjon av LLM-er krever mye ressurser og ofte betydelig databehandlingsinfrastruktur, blant annet store GPU-klynger. Det kan for eksempel kreve tusenvis av GPU-er over lengre tid å trene en modell som ChatGPT fra grunnen av. SLM-er har færre parametere og er derfor mer tilgjengelige når det gjelder databehandlingsressurser. Modeller som Mistral 7B kan trenes og kjøres på lokale maskiner med middels kraftige GPU-er, selv om treningen fortsatt krever flere timer på tvers av flere GPU-er.

**Skjevhet**

Skjevhet er et kjent problem med LLM-er, hovedsakelig på grunn av treningsdataenes natur. Disse modellene baserer seg ofte på rå, åpent tilgjengelige data fra internett, som kan underrepresentere eller feilrepresentere enkelte grupper, inneholde feilaktig merking eller gjenspeile språklige skjevheter påvirket av dialekt, geografiske variasjoner og grammatikkregler. I tillegg kan kompleksiteten i LLM-arkitekturer utilsiktet forsterke skjevheter, som kanskje ikke oppdages uten grundig finjustering. SLM-er trenes derimot på mer avgrensede datasett som gjelder bestemte fagområder, og er derfor i utgangspunktet mindre utsatt for slike skjevheter, selv om de ikke er immune mot dem.

**Inferens**

Den reduserte størrelsen gir SLM-er en betydelig fordel når det gjelder inferenshastighet, slik at de kan generere resultater effektivt på lokal maskinvare uten omfattende parallellbehandling. LLM-er trenger derimot ofte betydelige parallelle databehandlingsressurser for å oppnå akseptable inferenstider, på grunn av størrelsen og kompleksiteten. Flere samtidige brukere gjør responstidene til LLM-er enda lengre, særlig når de distribueres i stor skala.

Kort sagt bygger både LLM-er og SLM-er på de samme grunnleggende prinsippene innen maskinlæring, men de skiller seg betydelig fra hverandre når det gjelder modellstørrelse, ressursbehov, kontekstforståelse, sårbarhet for skjevheter og inferenshastighet. Forskjellene gjenspeiler hvor godt de egner seg til ulike bruksområder: LLM-er er mer allsidige, men krever mye ressurser, mens SLM-er gir mer effektivitet innen bestemte fagområder og har lavere databehandlingskrav.

***Merk: I denne leksjonen introduserer vi SLM-er med Microsoft Phi-3 / 3.5 som eksempel.***

## Introduksjon til Phi-3 / Phi-3.5-familien

Phi-3 / 3.5-familien er hovedsakelig rettet mot bruksområder innen tekst, visjon og Agent (MoE) :

### Phi-3 / 3.5 Instruct

Hovedsakelig for tekstgenerering, fullføring av samtaler, uttrekk av informasjon fra innhold og lignende.

**Phi-3-mini**

Språkmodellen på 3,8B ble tilbudt på Microsoft Foundry og distribuert gjennom Hugging Face og Ollama. Tilbudet som driftes av Microsoft, er nå avviklet; nedlastbare vekter og lokale kjøremiljøer må kontrolleres separat. Phi-3-modellene utkonkurrerer språkmodeller av tilsvarende og større størrelse på viktige referansetester (se referansetallene nedenfor – høyere tall er bedre). Phi-3-mini utkonkurrerer modeller som er dobbelt så store, mens Phi-3-small og Phi-3-medium utkonkurrerer større modeller, inkludert GPT-3.5.

**Phi-3-small og medium**

Med bare 7B parametere slår Phi-3-small GPT-3.5T på en rekke referansetester innen språk, resonnering, koding og matematikk.

Phi-3-medium har 14B parametere og følger den samme trenden; den utkonkurrerer Gemini 1.0 Pro.

**Phi-3.5-mini**

Vi kan se på den som en oppgradering av Phi-3-mini. Antallet parametere er uendret, men evnen til å støtte flere språk er forbedret (støtter over 20 språk: arabisk, kinesisk, tsjekkisk, dansk, nederlandsk, engelsk, finsk, fransk, tysk, hebraisk, ungarsk, italiensk, japansk, koreansk, norsk, polsk, portugisisk, russisk, spansk, svensk, thai, tyrkisk og ukrainsk) ​​og gir bedre støtte for lange kontekster.

Phi-3.5-mini har 3,8B parametere og utkonkurrerer språkmodeller av samme størrelse; den er på nivå med modeller som er dobbelt så store.

### Phi-3 / 3.5 Vision

Vi kan se på Instruct-modellen i Phi-3/3.5 som Phis evne til å forstå, og Vision som det som gir Phi øyne til å forstå verden.


**Phi-3-Vision**

Phi-3-vision har bare 4,2B parametere, men følger den samme trenden og utkonkurrerer større modeller som Claude-3 Haiku og Gemini 1.0 Pro V på generelle oppgaver innen visuell resonnering, OCR og forståelse av tabeller og diagrammer.


**Phi-3.5-Vision**

Phi-3.5-Vision er også en oppgradering av Phi-3-Vision, med støtte for flere bilder. Du kan se på den som en forbedring av synsevnen: Den kan ikke bare se bilder, men også videoer.

Phi-3.5-vision utkonkurrerer større modeller som Claude-3.5 Sonnet og Gemini 1.5 Flash på oppgaver innen OCR, forståelse av tabeller og diagrammer, og er på nivå med dem på oppgaver innen generell visuell kunnskapsresonnering. Støtter inndata med flere bilderammer, det vil si resonnering basert på flere inndatabilder


### Phi-3.5-MoE

***Ekspertblanding(MoE)*** gjør det mulig å forhåndstrene modeller med langt mindre databehandlingskraft, noe som betyr at du kan øke modell- eller datasettstørrelsen betydelig med samme databehandlingsbudsjett som for en tett modell. En MoE-modell bør særlig kunne oppnå samme kvalitet som den tilsvarende tette modellen mye raskere under forhåndstrening.

Phi-3.5-MoE består av 16 ekspertmoduler på 3,8B hver. Med bare 6,6B aktive parametere oppnår Phi-3.5-MoE et lignende nivå innen resonnering, språkforståelse og matematikk som langt større modeller.

Vi kan bruke Phi-3/3.5-familiemodellen ut fra ulike scenarioer. I motsetning til LLM-er kan du distribuere Phi-3/3.5-mini eller Phi-3/3.5-Vision på kantenheter.


## Slik bruker du Phi-3/3.5-familiemodeller

Vi ønsker å bruke Phi-3/3.5 i ulike scenarioer. Deretter bruker vi Phi-3/3.5 i ulike scenarioer.

![phi3](../../../translated_images/no/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferens via sky-API-er

**Microsoft Foundry Models**

> **Merk:** GitHub Models ble avviklet ved utgangen av juli 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) er den direkte erstatningen.

> **Livssyklusforbehold (kontrollert 11. desember 2026):** Phi-3/3.5-tilbudene som ble driftet i Microsoft Foundry, er avviklet. De driftede etterfølgerne Phi-4 avvikles **17. januar 2027**, og oppfyller derfor ikke kursets **11. juni 2027** frist for gjennomgang. Ikke sett dem opp som erstatninger for seks måneder. Se [gjennomgangen av leverandørenes livssyklus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Sammenligningene nedenfor viser de opprinnelige undervisningsscenarioene, ikke en gjeldende
anbefaling for distribusjon. Nedlastbare vekter, lokale kjøremiljøer og tredjeparts
hosting har egne lisenser og retningslinjer for støtte; ingen av dem er sertifisert av
datoen da et tilbud som driftes av Microsoft, avvikles.

- Demo: Sammenligning av effektene av Phi-3-mini og Phi-3.5-mini i kinesiske scenarioer

![phi3](../../../translated_images/no/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/no/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Skyøvelsene for tekst, visjon og MoE er fortsatt blokkert til en støttet Phi-
hostingsløsning er bekreftet for den nødvendige læringsperioden. En ren tekstmodell
kan ikke erstatte en visjonsmodell, og inferens med en tett modell demonstrerer ikke
MoE. [Phi-kokeboken](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
gir bakgrunn om implementering, men eksemplene må også gjennomgå livssyklus-
og funksjonskontrollene ovenfor.


**NVIDIA NIM**

I tillegg til den skybaserte katalogen Microsoft Foundry Models kan du også bruke [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) til å gjennomføre relaterte kall. Du kan gå til NVIDIA NIM for å utføre API-kallene for Phi-3/3.5-familien. NVIDIA NIM (NVIDIA Inference Microservices) er et sett med akselererte inferenstjenester som skal hjelpe utviklere med å distribuere KI-modeller effektivt i ulike miljøer, inkludert skyer, datasentre og arbeidsstasjoner.

Her er noen av de viktigste funksjonene i NVIDIA NIM:

- **Enkel distribusjon:** NIM gjør det mulig å distribuere AI-modeller med én enkelt kommando, noe som gjør det enkelt å integrere dem i eksisterende arbeidsflyter.
- **Optimalisert ytelse:** NIM benytter NVIDIAs forhåndsoptimaliserte inferensmotorer, som TensorRT og TensorRT-LLM, for å sikre lav ventetid og høy gjennomstrømning.
- **Skalerbarhet:** NIM støtter automatisk skalering på Kubernetes, slik at det effektivt kan håndtere varierende arbeidsbelastninger.
- **Sikkerhet og kontroll:** Organisasjoner kan beholde kontrollen over dataene og programmene sine ved å drifte NIM-mikrotjenester selv på sin egen administrerte infrastruktur.
- **Standard-API-er:** NIM tilbyr bransjestandardiserte API-er, noe som gjør det enkelt å utvikle og integrere AI-programmer som chatboter, AI-assistenter og mer.

NIM er en del av NVIDIA AI Enterprise, som har som mål å forenkle distribusjon og operasjonalisering av AI-modeller og sikre at de kjører effektivt på NVIDIA-GPU-er.

- Demo: Bruk av NVIDIA NIM til å kalle Phi-3.5-Vision-API  [[Klikk på denne lenken](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Kjøring av Phi-3/3.5 lokalt
Inferens for Phi-3, eller en hvilken som helst språkmodell som GPT-3, er prosessen med å generere svar eller prediksjoner basert på inndataene modellen mottar. Når du gir Phi-3 en ledetekst eller et spørsmål, bruker modellen det trente nevrale nettverket sitt til å utlede det mest sannsynlige og relevante svaret ved å analysere mønstre og sammenhenger i dataene den ble trent på.

**Hugging Face Transformers**
Hugging Face Transformers er et kraftig bibliotek utviklet for naturlig språkbehandling (NLP) og andre maskinlæringsoppgaver. Her er noen viktige punkter om det:

1. **Forhåndstrente modeller**: Det tilbyr tusenvis av forhåndstrente modeller som kan brukes til ulike oppgaver, for eksempel tekstklassifisering, gjenkjenning av navngitte entiteter, spørsmål og svar, oppsummering, oversettelse og tekstgenerering.

2. **Samspill mellom rammeverk**: Biblioteket støtter flere rammeverk for dyp læring, blant annet PyTorch, TensorFlow og JAX. Dette gjør det mulig å trene en modell i ett rammeverk og bruke den i et annet.

3. **Multimodale funksjoner**: I tillegg til NLP støtter Hugging Face Transformers også oppgaver innen datasyn (f.eks. bildeklassifisering og objektdeteksjon) og lydbehandling (f.eks. talegjenkjenning og lydklassifisering).

4. **Enkel å bruke**: Biblioteket tilbyr API-er og verktøy som gjør det enkelt å laste ned og finjustere modeller, slik at det er tilgjengelig for både nybegynnere og eksperter.

5. **Fellesskap og ressurser**: Hugging Face har et aktivt fellesskap og omfattende dokumentasjon, opplæringsmateriell og veiledninger som hjelper brukerne med å komme i gang og få mest mulig ut av biblioteket.
[offisiell dokumentasjon](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) eller deres [GitHub-repositorium](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Dette er den mest brukte metoden, men den krever også GPU-akselerasjon. Scenarier som Vision og MoE krever tross alt mange beregninger, og kjøringen vil gå svært sakte på CPU hvis modellene ikke kvantiseres.


- Demo: Bruk av Transformer til å kalle Phi-3.5-Instruct [Klikk på denne lenken](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Bruk av Transformer til å kalle Phi-3.5-Vision [Klikk på denne lenken](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Bruk av Transformer til å kalle Phi-3.5-MoE [Klikk på denne lenken](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) er en plattform utviklet for å gjøre det enklere å kjøre store språkmodeller (LLM-er) lokalt på maskinen din. Plattformen støtter ulike modeller, blant annet Llama 3.1, Phi 3, Mistral og Gemma 2. Den forenkler prosessen ved å samle modellvekter, konfigurasjon og data i én pakke, slik at det blir enklere for brukerne å tilpasse og lage sine egne modeller. Ollama er tilgjengelig for macOS, Linux og Windows. Det er et utmerket verktøy hvis du vil eksperimentere med eller distribuere LLM-er uten å være avhengig av skytjenester. Ollama er den mest direkte metoden; du trenger bare å kjøre følgende kommando.


```bash

ollama run phi3.5

```

### Tekstdiagnostikk for Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) kjører
inferens på din egen maskinvare, uten skyabonnement eller modell-API-nøkkel.
Første installasjon, nedlasting av modeller og nedlasting av kjøringsleverandører krever
en nettverkstilkobling og nok diskplass. En **kjøringsleverandør** er
kjøretidskomponenten som kjører modellen på en CPU, GPU eller NPU.

Denne valgfrie diagnostikken ble kontrollert med CLI **0.14.0** 0.14.0 og den bufrede CPU
varianten **`Phi-4-mini-instruct-generic-cpu:5`**. Forespørsler via både CLI og OpenAI SDK
returnerte tekst. Både [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
og [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
er forhåndsversjoner: dokumentasjonen deres tillater endringer som bryter kompatibiliteten, uten varsel.
**En støtteperiode på seks måneder er ikke bekreftet.** Se på dette som en aktuell tekstdiagnostikk
ikke som en fullføring av denne leksjonen eller en erstatning for skylaboratorier.

Installer kjøretidsmiljøet ved hjelp av [installasjonsveiledningen for Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Kjør følgende på den opprinnelige maskinen din, ikke i Codespaces eller en utviklings
beholder. I CLI 0.14.0 kan du undersøke den eksisterende serveren og den valgte modellen:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Hvis ingen server kjører, starter du den med `foundry server start`. Hvis den valgte
modellen ikke er bufret, bør du først undersøke lisensen, nedlastingsstørrelsen og hvilken maskinvare som støttes.
Nedlasting er en separat, eksplisitt operasjon:

```shell
foundry model download phi-4-mini
```

Når modellen er bufret, kan du prøve en kort forespørsel. Dette kontrollerer genereringen, ikke modellens
nøyaktighet eller støtteperiode:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Deretter bruker du Python-miljøet for kurset med pakken `openai` installert.
Kjør [Python-diagnostikken](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

fra rotkatalogen i repositoriet. Skriptet leser serverens gjeldende loopback-adresse og den faktiske modell-ID-en
som er valgt av CLI. Det laster ikke ned en modell, starter ikke en server og bruker ikke skylegitimasjon.
Porten kan endres mellom kjøringer, så ikke kopier en gammel adresse.
Hvis den valgte modellen ikke er bufret, eller serveren ikke er klar, stopper skriptet med en
forklaring.

Foundry Local bruker `/v1/chat/completions` her, ikke den skybaserte
`/openai/v1/responses` ruten. Plassholdernøkkelen er bare nødvendig for OpenAI-klientgrensesnittet; den er ingen Azure-hemmelighet.
Det er ikke nok å bytte ut endepunktet for å overføre kursets øvelser med Responses-historikk, innebygginger, bilder, vertsbaserte agenter eller
finjustering.
Ingen lokale øvelser med datasyn, MoE eller verktøyutførelse ble
validert i denne diagnostikken.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) er en plattformuavhengig akselerator for inferens og trening av maskinlæringsmodeller. ONNX Runtime for generativ AI (GENAI) er et kraftig verktøy som hjelper deg med å kjøre generative AI-modeller effektivt på ulike plattformer. 

## Hva er ONNX Runtime?
ONNX Runtime er et åpen kildekode-prosjekt som muliggjør inferens med høy ytelse for maskinlæringsmodeller. Det støtter modeller i Open Neural Network Exchange (ONNX) -formatet, som er en standard for representasjon av maskinlæringsmodeller. Inferens med ONNX Runtime kan gi bedre kundeopplevelser og lavere kostnader, og støtter modeller fra rammeverk for dyp læring som PyTorch, TensorFlow/og Keras, samt klassiske maskinlæringsbiblioteker som scikit-learn, LightGBM, XGBoost osv. ONNX Runtime er kompatibelt med ulik maskinvare, drivere og operativsystemer og gir optimal ytelse ved å utnytte maskinvareakseleratorer der det er relevant, i tillegg til grafoptimaliseringer og transformasjoner.

## Hva er generativ AI?
Generativ AI viser til AI-systemer som kan generere nytt innhold, for eksempel tekst, bilder eller musikk, basert på dataene de er trent på. Eksempler er språkmodeller som GPT-3 og modeller for bildegenerering som Stable Diffusion. Biblioteket ONNX Runtime for GenAI tilbyr den generative AI-løkken for ONNX-modeller, inkludert inferens med ONNX Runtime, behandling av logits, søk og sampling samt administrasjon av KV-bufferen.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI utvider funksjonene i ONNX Runtime slik at det støtter generative AI-modeller. Her er noen viktige funksjoner:

- **Bred plattformstøtte:** Det fungerer på ulike plattformer, blant annet Windows, Linux, macOS, Android og iOS.
- **Modellstøtte:** Det støtter mange populære generative AI-modeller, som LLaMA, GPT-Neo, BLOOM og flere.
- **Ytelsesoptimalisering:** Det inkluderer optimaliseringer for ulike maskinvareakseleratorer, som NVIDIA-GPU-er, AMD-GPU-er og flere.2
- **Enkel å bruke:** Det tilbyr API-er som gjør det enkelt å integrere i programmer, slik at du kan generere tekst, bilder og annet innhold med svært lite kode
- Brukere kan kalle en høynivåfunksjon for generering() eller kjøre hver iterasjon av modellen i en løkke, generere ett token om gangen og eventuelt oppdatere genereringsparametere inne i løkken.
- ONNX Runtime støtter også grådig søk/strålesøk og TopP- og TopK-sampling for å generere token-sekvenser, samt innebygd behandling av logits, for eksempel repetisjonsstraffer. Du kan også enkelt legge til egendefinert poengberegning.

## Kom i gang
Slik kommer du i gang med ONNX Runtime for GENAI:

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
### Demo: Bruk av ONNX Runtime GenAI til å kalle Phi-3.5-Vision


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


**Annet**

I tillegg til referansemetodene for ONNX Runtime, Ollama og Foundry Local kan vi også lage en referanse for kvantiserte modeller basert på referansemetodene som tilbys av ulike produsenter. For eksempel Apple MLX-rammeverket med Apple Metal, Qualcomm QNN med NPU eller Intel OpenVINO med CPU/GPU osv. Du finner også mer innhold i [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Mer

Vi har lært det grunnleggende om Phi-3/3.5-familien, men for å lære mer om SLM trenger vi mer kunnskap. Du finner svarene i Phi-3 Cookbook. Hvis du vil lære mer, kan du besøke [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->