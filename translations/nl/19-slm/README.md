# Inleiding tot kleine taalmodellen voor generatieve AI voor beginners
Generatieve AI is een fascinerend vakgebied binnen de kunstmatige intelligentie dat zich richt op het maken van systemen die nieuwe inhoud kunnen genereren. Die inhoud kan variëren van tekst en afbeeldingen tot muziek en zelfs complete virtuele omgevingen. Een van de meest veelbelovende toepassingen van generatieve AI is op het gebied van taalmodellen.

## Wat zijn kleine taalmodellen?

Een klein taalmodel (SLM) is een afgeslankte variant van een groot taalmodel (LLM), die veel architectuurprincipes en technieken van LLM's gebruikt, maar aanzienlijk minder rekenkracht vereist. 

SLM's zijn een subgroep van taalmodellen die ontworpen zijn om mensachtige tekst te genereren. In tegenstelling tot hun grotere tegenhangers, zoals GPT-4, zijn SLM's compacter en efficiënter, waardoor ze ideaal zijn voor toepassingen met beperkte rekenbronnen. Ondanks hun kleinere formaat kunnen ze nog steeds allerlei taken uitvoeren. SLM's worden doorgaans gemaakt door LLM's te comprimeren of te distilleren, met als doel een aanzienlijk deel van de functionaliteit en taalkundige mogelijkheden van het oorspronkelijke model te behouden. Door deze verkleining neemt de algehele complexiteit van het model af, waardoor SLM's efficiënter zijn in zowel geheugengebruik als rekenvereisten. Ondanks deze optimalisaties kunnen SLM's nog steeds een breed scala aan taken op het gebied van natuurlijke taalverwerking uitvoeren (NLP) taken:

- Tekstgeneratie: samenhangende en contextueel relevante zinnen of alinea's maken.
- Tekstaanvulling: zinnen voorspellen en aanvullen op basis van een gegeven prompt.
- Vertaling: tekst omzetten van de ene taal naar de andere.
- Samenvatting: lange teksten inkorten tot kortere, beter behapbare samenvattingen.

Al gaat dit soms ten koste van prestaties of een diepgaand begrip, vergeleken met grotere tegenhangers. 

## Hoe werken kleine taalmodellen?
SLM's worden getraind met grote hoeveelheden tekstgegevens. Tijdens de training leren ze taalpatronen en -structuren, waardoor ze tekst kunnen genereren die zowel grammaticaal correct als passend bij de context is. Het trainingsproces omvat:

- Gegevens verzamelen: grote tekstdatasets uit verschillende bronnen bijeenbrengen.
- Voorbewerking: de gegevens opschonen en ordenen zodat ze geschikt zijn voor training.
- Training: machinelearningalgoritmen gebruiken om het model te leren tekst te begrijpen en te genereren.
- Fijnafstemming: het model aanpassen om de prestaties voor specifieke taken te verbeteren.

De ontwikkeling van SLM's sluit aan bij de groeiende behoefte aan modellen die kunnen worden ingezet in omgevingen met beperkte middelen, zoals mobiele apparaten of edgecomputingplatforms. Daar zijn LLM's op volledige schaal mogelijk onpraktisch vanwege hun grote behoefte aan rekenkracht. Door de nadruk op efficiëntie combineren SLM's prestaties met toegankelijkheid, waardoor ze breder inzetbaar zijn in uiteenlopende domeinen.

![slm](../../../translated_images/nl/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Leerdoelen

In deze les willen we kennismaken met SLM's en deze combineren met Microsoft Phi-3 om verschillende scenario's voor tekst, beeld en MoE te verkennen.

Na afloop van deze les moet je de volgende vragen kunnen beantwoorden:

- Wat is een SLM?
- Wat is het verschil tussen een SLM en een LLM?
- Wat is de Microsoft Phi-3/3.5-familie?
- Hoe voer je inferentie uit met de Microsoft Phi-3/3.5-familie?

Klaar? Laten we beginnen. De Phi-3/3.5-vergelijkingen hieronder blijven de
leerdoelen van de les. De [tekstd diagnose van Foundry Local](#foundry-local-text-diagnostic)
controleert een afzonderlijk gecachet Phi-model; deze behandelt niet de oefeningen met beeld of
mixture-of-experts.

## De verschillen tussen grote taalmodellen (LLM's) en kleine taalmodellen (SLM's)

Zowel LLM's als SLM's zijn gebaseerd op de grondbeginselen van probabilistisch machinaal leren en hanteren vergelijkbare benaderingen voor hun architectuur, trainingsmethoden, gegevensgeneratie en modelevaluatie. Toch zijn er enkele belangrijke factoren die deze twee soorten modellen van elkaar onderscheiden.

## Toepassingen van kleine taalmodellen

SLM's hebben uiteenlopende toepassingsmogelijkheden, waaronder:

- Chatbots: klantenondersteuning bieden en op een conversatiegerichte manier met gebruikers communiceren.
- Contentcreatie: schrijvers helpen door ideeën te genereren of zelfs complete artikelen op te stellen.
- Onderwijs: leerlingen helpen met schrijfopdrachten of bij het leren van nieuwe talen.
- Toegankelijkheid: hulpmiddelen maken voor mensen met een beperking, zoals tekst-naar-spraaksystemen.

**Omvang**
  
Een belangrijk verschil tussen LLM's en SLM's is de omvang van de modellen. LLM's, zoals ChatGPT (GPT-4), kunnen naar schatting 1,76 biljoen parameters bevatten, terwijl opensource-SLM's zoals Mistral 7B zijn ontworpen met aanzienlijk minder parameters, ongeveer 7 miljard. Dit verschil komt voornamelijk door verschillen in modelarchitectuur en trainingsprocessen. ChatGPT gebruikt bijvoorbeeld een zelfaandachtsmechanisme binnen een encoder-decoderraamwerk, terwijl Mistral 7B gebruikmaakt van sliding-window-aandacht, waarmee efficiënter kan worden getraind met een model dat alleen een decoder heeft. Dit architectuurverschil heeft grote gevolgen voor de complexiteit en prestaties van deze modellen.

**Begripsvermogen**

SLM's zijn doorgaans geoptimaliseerd voor prestaties binnen specifieke domeinen. Daardoor zijn ze sterk gespecialiseerd, maar mogelijk beperkt in hun vermogen om een breed contextueel begrip te bieden binnen meerdere kennisgebieden. LLM's proberen daarentegen menselijke intelligentie op een uitgebreider niveau na te bootsen. LLM's zijn getraind met grote, diverse datasets en ontworpen om goed te presteren in uiteenlopende domeinen, wat ze veelzijdiger en aanpasbaarder maakt. Daardoor zijn LLM's geschikter voor een breder scala aan vervolgtaaktoepassingen, zoals natuurlijke taalverwerking en programmeren.

**Rekenkracht**

Het trainen en implementeren van LLM's vergt veel middelen en vereist vaak aanzienlijke rekeninfrastructuur, waaronder grootschalige GPU-clusters. Voor het vanaf nul trainen van een model als ChatGPT kunnen bijvoorbeeld duizenden GPU's gedurende langere tijd nodig zijn. SLM's zijn dankzij hun kleinere aantal parameters toegankelijker wat betreft rekenmiddelen. Modellen zoals Mistral 7B kunnen worden getraind en uitgevoerd op lokale machines met middelmatige GPU-capaciteit, al vergt training nog steeds meerdere uren op meerdere GPU's.

**Vooringenomenheid**

Vooringenomenheid is een bekend probleem bij LLM's, voornamelijk vanwege de aard van de trainingsgegevens. Deze modellen zijn vaak afhankelijk van onbewerkte, openbaar beschikbare internetgegevens. Bepaalde groepen kunnen daarin ondervertegenwoordigd of onjuist weergegeven zijn, labels kunnen onjuist zijn en er kunnen taalkundige vooroordelen in voorkomen die samenhangen met dialecten, geografische verschillen en grammaticaregels. Bovendien kan de complexiteit van LLM-architecturen vooroordelen onbedoeld versterken, die zonder zorgvuldige fijnafstemming mogelijk onopgemerkt blijven. SLM's worden daarentegen getraind met beperktere, domeinspecifieke datasets en zijn daardoor van nature minder gevoelig voor dergelijke vooroordelen, al zijn ze er niet immuun voor.

**Inferentie**

Door hun kleinere omvang hebben SLM's een aanzienlijk voordeel op het gebied van inferentiesnelheid: ze kunnen efficiënt uitvoer genereren op lokale hardware, zonder uitgebreide parallelle verwerking. LLM's hebben vanwege hun omvang en complexiteit vaak aanzienlijke parallelle rekenkracht nodig om acceptabele inferentietijden te bereiken. Meerdere gelijktijdige gebruikers vertragen de responstijd van LLM's nog verder, vooral wanneer ze op grote schaal worden ingezet.

Samengevat: hoewel LLM's en SLM's allebei op machinaal leren zijn gebaseerd, verschillen ze aanzienlijk in modelomvang, benodigde middelen, contextueel begrip, gevoeligheid voor vooroordelen en inferentiesnelheid. Deze verschillen bepalen voor welke toepassingen ze geschikt zijn: LLM's zijn veelzijdiger, maar vergen meer middelen, terwijl SLM's efficiënter zijn binnen specifieke domeinen en minder rekenkracht nodig hebben.

***Opmerking: in deze les maken we kennis met SLM's aan de hand van Microsoft Phi-3 / 3.5 als voorbeeld.***

## Kennismaken met Phi-3 / Phi-3.5-familie

De Phi-3 / 3.5-familie is vooral gericht op toepassingen voor tekst, beeld en agents (MoE) :

### Phi-3 / 3.5 Instruct

Voornamelijk bedoeld voor tekstgeneratie, het aanvullen van gesprekken en het extraheren van inhoudelijke informatie, enzovoort.

**Phi-3-mini**

Het taalmodel van 3,8B werd aangeboden op Microsoft Foundry en verspreid via Hugging Face en Ollama. Het aanbod dat door Microsoft werd gehost, is inmiddels beëindigd; beschikbare downloadbare gewichten en lokale runtimes moeten afzonderlijk worden gecontroleerd. Phi-3-modellen presteren op belangrijke benchmarks aanzienlijk beter dan taalmodellen van dezelfde of grotere omvang (zie de benchmarkcijfers hieronder; hogere cijfers zijn beter). Phi-3-mini presteert beter dan modellen die twee keer zo groot zijn, terwijl Phi-3-small en Phi-3-medium beter presteren dan grotere modellen, waaronder GPT-3.5.

**Phi-3-small en -medium**

Met slechts 7B parameters verslaat Phi-3-small GPT-3.5T op verschillende benchmarks voor taal, redeneren, programmeren en wiskunde.

Phi-3-medium zet deze trend voort met 14B parameters en presteert beter dan Gemini 1.0 Pro.

**Phi-3.5-mini**

Je kunt dit zien als een upgrade van Phi-3-mini. Het aantal parameters blijft hetzelfde, maar de ondersteuning voor meerdere talen is verbeterd (ondersteunt meer dan 20 talen: Arabisch, Chinees, Tsjechisch, Deens, Nederlands, Engels, Fins, Frans, Duits, Hebreeuws, Hongaars, Italiaans, Japans, Koreaans, Noors, Pools, Portugees, Russisch, Spaans, Zweeds, Thai, Turks en Oekraïens) en biedt betere ondersteuning voor lange contexten.

Phi-3.5-mini heeft 3,8B parameters, presteert beter dan taalmodellen van dezelfde omvang en komt overeen met modellen die twee keer zo groot zijn.

### Phi-3 / 3.5 Vision

Je kunt het Instruct-model van Phi-3/3.5 zien als Phi's vermogen om te begrijpen; Vision geeft Phi de ogen om de wereld te begrijpen.


**Phi-3-Vision**

Phi-3-vision zet met slechts 4,2B parameters deze trend voort en presteert bij algemene visuele redeneertaken, OCR en het begrijpen van tabellen en diagrammen beter dan grotere modellen zoals Claude-3 Haiku en Gemini 1.0 Pro V.


**Phi-3.5-Vision**

Phi-3.5-Vision is ook een upgrade van Phi-3-Vision en voegt ondersteuning voor meerdere afbeeldingen toe. Je kunt dit zien als een verbetering van het zicht: je kunt niet alleen afbeeldingen bekijken, maar ook video's.

Phi-3.5-vision presteert bij OCR en het begrijpen van tabellen en grafieken beter dan grotere modellen zoals Claude-3.5 Sonnet en Gemini 1.5 Flash, en even goed bij algemene visuele kennis- en redeneertaken. Het ondersteunt invoer met meerdere frames, zodat je kunt redeneren op basis van meerdere invoerafbeeldingen


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** maakt het mogelijk modellen voor te trainen met veel minder rekenkracht. Daardoor kun je met hetzelfde rekenbudget als voor een dicht model de omvang van het model of de dataset aanzienlijk vergroten. Een MoE-model zou met name tijdens de voortraining veel sneller dezelfde kwaliteit moeten bereiken als zijn dichte tegenhanger.

Phi-3.5-MoE bestaat uit 16 expertmodules van 3,8B. Met slechts 6,6B actieve parameters bereikt Phi-3.5-MoE een vergelijkbaar niveau van redeneervermogen, taalbegrip en rekenvaardigheid als veel grotere modellen

We kunnen het Phi-3/3.5-familiemodel gebruiken voor verschillende scenario's. In tegenstelling tot LLM's kun je Phi-3/3.5-mini of Phi-3/3.5-Vision implementeren op edge-apparaten.


## Phi-3 gebruiken/3.5-familiemodellen

We willen Phi-3/3.5 in verschillende scenario's gebruiken. Vervolgens gebruiken we Phi-3/3.5 voor uiteenlopende scenario's.

![phi3](../../../translated_images/nl/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferentie via cloud-API's

**Microsoft Foundry-modellen**

> **Opmerking:** GitHub Models is eind juli 2026 beëindigd. [Microsoft Foundry-modellen](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) is de rechtstreekse vervanging.

> **Blokkade vanwege de levenscyclus (gecontroleerd op 11 december 2026):** De gehoste aanbiedingen voor Phi-3/3.5 zijn beëindigd op Microsoft Foundry. De gehoste opvolgers van Phi-4 worden beëindigd op **17 januari 2027**, en voldoen dus niet aan de beoordelingsdeadline van de cursus: **11 juni 2027** . Gebruik ze niet als vervanging voor zes maanden. Zie de [beoordeling van de levenscyclus van providers](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

De onderstaande vergelijkingen tonen de oorspronkelijke scenario's uit het lesmateriaal, geen actuele
aanbeveling voor implementatie. Downloadbare gewichten, lokale runtimes en hosting door derden
hebben afzonderlijke licenties en ondersteuningsvoorwaarden; voor geen daarvan geldt de
beëindigingsdatum van een door Microsoft gehost aanbod.

- Demo: vergelijking van de effecten van Phi-3-mini en Phi-3.5-mini in Chinese scenario's

![phi3](../../../translated_images/nl/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/nl/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

De cloudgebaseerde oefeningen voor tekst, beeld en MoE blijven geblokkeerd totdat een ondersteunde Phi-hostingmethode
voor de vereiste leerperiode is geverifieerd. Een uitsluitend tekstmodel
kan een beeldmodel niet vervangen, en inferentie met een dicht model is geen demonstratie van
MoE. De [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
biedt achtergrondinformatie over de implementatie, maar ook de voorbeelden daarin moeten worden gecontroleerd op de levenscyclus
en de mogelijkheden die hierboven zijn beschreven.


**NVIDIA NIM**

Naast de cloudgebaseerde catalogus met Microsoft Foundry-modellen kun je ook [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) gebruiken om verwante aanroepen uit te voeren. Je kunt NVIDIA NIM gebruiken om de API-aanroepen voor de Phi-3/3.5-familie uit te voeren. NVIDIA NIM (NVIDIA Inference Microservices) is een verzameling versnelde inferentiemicroservices die ontwikkelaars helpt AI-modellen efficiënt te implementeren in verschillende omgevingen, waaronder clouds, datacenters en werkstations.

Hier zijn enkele belangrijke functies van NVIDIA NIM:

- **Eenvoudige implementatie:** Met NIM kunnen AI-modellen met één opdracht worden geïmplementeerd, waardoor ze eenvoudig in bestaande workflows kunnen worden geïntegreerd.
- **Geoptimaliseerde prestaties:** NIM maakt gebruik van vooraf geoptimaliseerde inferentie-engines van NVIDIA, zoals TensorRT en TensorRT-LLM, voor lage latentie en hoge doorvoer.
- **Schaalbaarheid:** NIM ondersteunt automatisch schalen op Kubernetes, zodat het efficiënt met wisselende workloads kan omgaan.
- **Beveiliging en controle:** Organisaties kunnen de controle over hun gegevens en applicaties behouden door NIM-microservices zelf te hosten op hun eigen beheerde infrastructuur.
- **Standaard-API's:** NIM biedt API's volgens industriestandaarden, waardoor het eenvoudig is om AI-toepassingen zoals chatbots, AI-assistenten en meer te bouwen en te integreren.

NIM maakt deel uit van NVIDIA AI Enterprise, dat de implementatie en operationele inzet van AI-modellen wil vereenvoudigen en ervoor wil zorgen dat ze efficiënt op NVIDIA-GPU's draaien.

- Demo: NVIDIA NIM gebruiken om Phi-3.5-Vision-API aan te roepen  [[Klik op deze link](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Phi-3 uitvoeren/3.5 lokaal
Inferentie met betrekking tot Phi-3, of een taalmodel zoals GPT-3, is het proces waarbij antwoorden of voorspellingen worden gegenereerd op basis van de invoer die het model ontvangt. Wanneer je Phi-3 een prompt of vraag geeft, gebruikt het zijn getrainde neurale netwerk om het meest waarschijnlijke en relevante antwoord af te leiden door patronen en verbanden te analyseren in de gegevens waarop het is getraind.

**Hugging Face Transformers**
Hugging Face Transformers is een krachtige bibliotheek voor natuurlijke-taalverwerking (NLP) en andere machinelearningtaken. Hier volgen enkele belangrijke punten:

1. **Voorgetrainde modellen**: De bibliotheek biedt duizenden voorgetrainde modellen voor uiteenlopende taken, zoals tekstclassificatie, herkenning van benoemde entiteiten, vraagbeantwoording, samenvatting, vertaling en tekstgeneratie.

2. **Interoperabiliteit tussen frameworks**: De bibliotheek ondersteunt meerdere deep-learningframeworks, waaronder PyTorch, TensorFlow en JAX. Zo kun je een model in het ene framework trainen en het in een ander framework gebruiken.

3. **Multimodale mogelijkheden**: Naast NLP ondersteunt Hugging Face Transformers ook taken op het gebied van computervisie (bijvoorbeeld beeldclassificatie en objectdetectie) en audioverwerking (bijvoorbeeld spraakherkenning en audioclassificatie).

4. **Gebruiksgemak**: De bibliotheek biedt API's en tools om modellen eenvoudig te downloaden en fijn af te stemmen, zodat deze toegankelijk is voor zowel beginners als experts.

5. **Community en bronnen**: Hugging Face heeft een levendige community en uitgebreide documentatie, tutorials en handleidingen om gebruikers op weg te helpen en de bibliotheek optimaal te benutten.
[officiële documentatie](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) of hun [GitHub-repository](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Dit is de meest gebruikte methode, maar hiervoor is ook GPU-versnelling nodig. Scenario's zoals Vision en MoE vereisen immers veel berekeningen, die op een CPU erg langzaam verlopen als de modellen niet zijn gekwantiseerd.


- Demo: Transformer gebruiken om Phi-3.5-Instruct aan te roepen [Klik op deze link](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Transformer gebruiken om Phi-3.5-Vision aan te roepen [Klik op deze link](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Transformer gebruiken om Phi-3.5-MoE aan te roepen [Klik op deze link](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) is een platform dat het uitvoeren van grote taalmodellen gemakkelijker maakt (LLM's) lokaal op je computer. Het ondersteunt verschillende modellen, zoals Llama 3.1, Phi 3, Mistral en Gemma 2. Het platform vereenvoudigt dit proces door modelgewichten, configuratie en gegevens in één pakket te bundelen, zodat gebruikers modellen makkelijker kunnen aanpassen en hun eigen modellen kunnen maken. Ollama is beschikbaar voor macOS, Linux en Windows. Het is een handig hulpmiddel als je met LLM's wilt experimenteren of deze wilt implementeren zonder afhankelijk te zijn van clouddiensten. Ollama is de meest directe manier: je hoeft alleen de volgende opdracht uit te voeren.


```bash

ollama run phi3.5

```

### Tekstdiagnose van Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) voert
inferentie uit op je eigen hardware, zonder cloudabonnement of modelsleutel voor een API.
Voor de eerste installatie, het downloaden van modellen en het downloaden van execution providers is
een netwerkverbinding en voldoende schijfruimte nodig. Een **execution provider** is de
runtimecomponent die het model uitvoert op een CPU, GPU of NPU.

Deze optionele diagnose is getest met CLI **0.14.0** en de gecachete CPU-
variant **`Phi-4-mini-instruct-generic-cpu:5`**. Zowel aanvragen via CLI als via de OpenAI SDK
leverden tekst op. De [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
en [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
zijn previewversies: volgens hun documentatie kunnen er zonder kennisgeving breaking changes optreden.
**Een ondersteuningsperiode van zes maanden is niet geverifieerd.** Beschouw dit als een actuele tekst-
diagnose, niet als voltooiing van deze les of als vervanging van cloudlabs.

Installeer de runtime met behulp van de [installatiehandleiding van Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Voer het volgende uit op je eigen computer, niet in Codespaces of een dev-
container. Controleer in CLI 0.14.0 de bestaande server en het geselecteerde model:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Als er geen server actief is, start je deze met `foundry server start`. Als het geselecteerde
model niet in de cache staat, controleer dan eerst de licentie, de downloadgrootte en de ondersteunde
hardware. Downloaden is een afzonderlijke, expliciete handeling:

```shell
foundry model download phi-4-mini
```

Zodra het model in de cache staat, probeer je één korte aanvraag. Hiermee controleer je de generatie, niet de
nauwkeurigheid van het model of de ondersteuningsduur:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Gebruik vervolgens de Python-omgeving van de cursus met het `openai` pakket geïnstalleerd.
Voer vanuit de hoofdmap van de repository de [Python-diagnose](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Het script leest het huidige loopback-adres van de server en de daadwerkelijke model-ID die door de CLI is
geselecteerd. Het downloadt geen model, start geen server en gebruikt geen cloudreferenties. De poort kan tussen uitvoeringen veranderen, dus gebruik geen oud adres.
De poort kan tussen uitvoeringen veranderen, dus gebruik geen oud adres.
Als het geselecteerde model niet in de cache staat of de server niet gereed is, wordt het proces gestopt met een
toelichting.

Foundry Local gebruikt `/v1/chat/completions` hier, niet de cloud-
`/openai/v1/responses` route. De tijdelijke sleutel is alleen vereist door de OpenAI-
clientinterface; het is geen Azure-geheim. Alleen het endpoint vervangen
is niet voldoende om de Responses-geschiedenis, embeddings, afbeeldingen, gehoste agents of
fine-tuning-oefeningen van de cursus over te zetten. In deze diagnose is geen lokale vision-, MoE- of tooluitvoeringsoefening
gevalideerd.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) is een platformonafhankelijke accelerator voor inferentie en training van machinelearningmodellen. ONNX Runtime for Generative AI (GENAI) is een krachtig hulpmiddel waarmee je generatieve AI-modellen efficiënt op verschillende platforms kunt uitvoeren. 

## Wat is ONNX Runtime?
ONNX Runtime is een opensourceproject dat hoogwaardige inferentie van machinelearningmodellen mogelijk maakt. Het ondersteunt modellen in de Open Neural Network Exchange (ONNX) -indeling, een standaard voor de representatie van machinelearningmodellen. Inferentie met ONNX Runtime kan zorgen voor snellere klantervaringen en lagere kosten, en ondersteunt modellen uit deep-learningframeworks zoals PyTorch en TensorFlow/Keras, evenals klassieke machinelearningbibliotheken zoals scikit-learn, LightGBM, XGBoost enzovoort. ONNX Runtime is compatibel met verschillende hardware, stuurprogramma's en besturingssystemen. Het levert optimale prestaties door waar van toepassing hardwareversnellers te benutten, naast grafiekoptimalisaties en -transformaties.

## Wat is generatieve AI?
Generatieve AI verwijst naar AI-systemen die nieuwe inhoud kunnen genereren, zoals tekst, afbeeldingen of muziek, op basis van de gegevens waarop ze zijn getraind. Voorbeelden zijn taalmodellen zoals GPT-3 en beeldgeneratiemodellen zoals Stable Diffusion. De ONNX Runtime for GenAI-bibliotheek biedt de generatieve AI-lus voor ONNX-modellen, waaronder inferentie met ONNX Runtime, verwerking van logits, zoeken en sampling, en beheer van de KV-cache.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI breidt de mogelijkheden van ONNX Runtime uit met ondersteuning voor generatieve AI-modellen. Hier zijn enkele belangrijke functies:

- **Brede platformondersteuning:** Het werkt op verschillende platforms, waaronder Windows, Linux, macOS, Android en iOS.
- **Modelondersteuning:** Het ondersteunt veel populaire generatieve AI-modellen, zoals LLaMA, GPT-Neo, BLOOM en meer.
- **Prestatieoptimalisatie:** Het bevat optimalisaties voor verschillende hardwareversnellers, zoals NVIDIA-GPU's, AMD-GPU's en meer2.
- **Gebruiksgemak:** Het biedt API's voor eenvoudige integratie in applicaties, zodat je met minimale code tekst, afbeeldingen en andere inhoud kunt genereren
- Gebruikers kunnen een generate-methode op hoog niveau() aanroepen, of elke iteratie van het model in een lus uitvoeren, waarbij telkens één token wordt gegenereerd en generatieparameters desgewenst binnen de lus worden bijgewerkt.
- ONNX Runtime ondersteunt ook greedy/beam search en TopP- en TopK-sampling om tokenreeksen te genereren, plus ingebouwde logitverwerking, zoals herhalingsstraffen. Je kunt ook eenvoudig aangepaste scores toevoegen.

## Aan de slag
Volg deze stappen om aan de slag te gaan met ONNX Runtime for GENAI:

### ONNX Runtime installeren:
```Python
pip install onnxruntime
```
### De Generative AI Extensions installeren:
```Python
pip install onnxruntime-genai
```

### Een model uitvoeren: hier volgt een eenvoudig voorbeeld in Python:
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
### Demo: ONNX Runtime GenAI gebruiken om Phi-3.5-Vision aan te roepen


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


**Overige**

Naast de referentiemethoden voor ONNX Runtime, Ollama en Foundry Local kunnen we ook de referentie voor gekwantiseerde modellen voltooien op basis van de modelreferentiemethoden van verschillende fabrikanten. Bijvoorbeeld het Apple MLX-framework met Apple Metal, Qualcomm QNN met NPU, Intel OpenVINO met CPU/GPU enzovoort. Je kunt ook meer informatie vinden in het [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Meer

We hebben de basisbeginselen van de Phi-3/3.5-familie geleerd, maar om meer te leren over SLM hebben we meer kennis nodig. Je vindt de antwoorden in het Phi-3 Cookbook. Ga voor meer informatie naar het [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->