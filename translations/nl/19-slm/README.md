# Inleiding tot kleine taalmodellen voor generatieve AI voor beginners
Generatieve AI is een fascinerend vakgebied binnen de kunstmatige intelligentie dat zich richt op het creëren van systemen die nieuwe inhoud kunnen genereren. Deze inhoud kan variëren van tekst en afbeeldingen tot muziek en zelfs complete virtuele omgevingen. Een van de spannendste toepassingen van generatieve AI is op het gebied van taalmodellen.

## Wat zijn kleine taalmodellen?

Een klein taalmodel (SLM) is een verkleinde variant van een groot taalmodel (LLM). Het maakt gebruik van veel van dezelfde architectuurprincipes en technieken als LLM's, maar heeft een aanzienlijk kleinere rekenvoetafdruk. 

SLM's zijn een subset van taalmodellen die zijn ontworpen om mensachtige tekst te genereren. In tegenstelling tot hun grotere tegenhangers, zoals GPT-4, zijn SLM's compacter en efficiënter, waardoor ze ideaal zijn voor toepassingen met beperkte rekenkracht. Ondanks hun kleinere omvang kunnen ze nog steeds allerlei taken uitvoeren. SLM's worden doorgaans gemaakt door LLM's te comprimeren of te distilleren, met als doel een aanzienlijk deel van de functionaliteit en taalkundige mogelijkheden van het oorspronkelijke model te behouden. Deze verkleining vermindert de algehele complexiteit van het model, waardoor SLM's efficiënter zijn in zowel geheugengebruik als rekenkrachtvereisten. Ondanks deze optimalisaties kunnen SLM's nog steeds een breed scala aan taken voor natuurlijke taalverwerking (NLP) uitvoeren:

- Tekstgeneratie: Samenhangende en contextueel relevante zinnen of alinea's maken.
- Tekstaanvulling: Zinnen voorspellen en aanvullen op basis van een gegeven prompt.
- Vertaling: Tekst omzetten van de ene taal naar de andere.
- Samenvatting: Lange teksten inkorten tot kortere, beter behapbare samenvattingen.

Wel gaat dit gepaard met enkele compromissen op het gebied van prestaties of diepgang van begrip ten opzichte van hun grotere tegenhangers. 

## Hoe werken kleine taalmodellen?
SLM's worden getraind met enorme hoeveelheden tekstgegevens. Tijdens de training leren ze de patronen en structuren van taal, zodat ze tekst kunnen genereren die grammaticaal correct en contextueel passend is. Het trainingsproces omvat:

- Gegevens verzamelen: Grote tekstdatasets uit verschillende bronnen verzamelen.
- Voorbewerking: De gegevens opschonen en ordenen, zodat ze geschikt zijn voor training.
- Training: Machinelearningalgoritmen gebruiken om het model te leren tekst te begrijpen en te genereren.
- Fijnafstemming: Het model aanpassen om de prestaties voor specifieke taken te verbeteren.

De ontwikkeling van SLM's sluit aan bij de groeiende behoefte aan modellen die kunnen worden ingezet in omgevingen met beperkte middelen, zoals mobiele apparaten of edge computing-platforms, waar LLM's op volledige schaal vanwege hun grote behoefte aan middelen mogelijk onpraktisch zijn. Door de nadruk te leggen op efficiëntie, brengen SLM's prestaties en toegankelijkheid in balans en maken ze een bredere toepassing in verschillende domeinen mogelijk.

![slm](../../../translated_images/nl/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Leerdoelen

In deze les willen we kennis over SLM's introduceren en deze combineren met Microsoft Phi-3 om verschillende scenario's met tekstinhoud, visie en MoE te leren kennen.

Aan het einde van deze les moet je de volgende vragen kunnen beantwoorden:

- Wat is een SLM?
- Wat is het verschil tussen een SLM en een LLM?
- Wat is de Microsoft Phi-3/3.5-familie?
- Hoe voer je inferentie uit met de Microsoft Phi-3/3.5-familie?

Klaar? Laten we beginnen.

## De verschillen tussen grote taalmodellen (LLM's) en kleine taalmodellen (SLM's)

Zowel LLM's als SLM's zijn gebaseerd op fundamentele principes van probabilistisch machine learning en volgen vergelijkbare benaderingen voor hun architectuurontwerp, trainingsmethoden, gegevensgeneratieprocessen en modelevaluatietechnieken. Toch zijn er verschillende belangrijke factoren die deze twee soorten modellen van elkaar onderscheiden.

## Toepassingen van kleine taalmodellen

SLM's hebben een breed scala aan toepassingen, waaronder:

- Chatbots: Klantenondersteuning bieden en op een converserende manier met gebruikers communiceren.
- Inhoud creëren: Schrijvers helpen door ideeën te genereren of zelfs complete artikelen op te stellen.
- Onderwijs: Leerlingen helpen met schrijfopdrachten of het leren van nieuwe talen.
- Toegankelijkheid: Hulpmiddelen maken voor mensen met een beperking, zoals tekst-naar-spraaksystemen.

**Omvang**
  
Een belangrijk verschil tussen LLM's en SLM's is de schaal van de modellen. LLM's zoals ChatGPT (GPT-4) kunnen naar schatting 1,76 biljoen parameters bevatten, terwijl opensource-SLM's zoals Mistral 7B zijn ontworpen met aanzienlijk minder parameters—ongeveer 7 miljard. Dit verschil is voornamelijk te wijten aan verschillen in modelarchitectuur en trainingsprocessen. ChatGPT gebruikt bijvoorbeeld een zelfaandachtsmechanisme binnen een encoder-decoderframework, terwijl Mistral 7B gebruikmaakt van aandacht met een schuivend venster, waardoor efficiënter trainen binnen een model met alleen een decoder mogelijk is. Deze architecturale verschillen hebben grote gevolgen voor de complexiteit en prestaties van deze modellen.

**Begrip**

SLM's zijn doorgaans geoptimaliseerd voor prestaties binnen specifieke domeinen, waardoor ze sterk gespecialiseerd zijn, maar mogelijk minder goed in staat zijn om een breed contextueel begrip te bieden binnen meerdere kennisgebieden. LLM's proberen daarentegen menselijke intelligentie op een uitgebreider niveau na te bootsen. LLM's zijn getraind op enorme, diverse datasets en ontworpen om goed te presteren in verschillende domeinen, met meer veelzijdigheid en aanpassingsvermogen. Daardoor zijn LLM's geschikter voor een breder scala aan downstreamtaken, zoals natuurlijke taalverwerking en programmeren.

**Rekenkracht**

Het trainen en inzetten van LLM's vergt veel middelen en vereist vaak aanzienlijke rekeninfrastructuur, waaronder grootschalige GPU-clusters. Het trainen van een model zoals ChatGPT vanaf nul kan bijvoorbeeld duizenden GPU's gedurende langere tijd vereisen. SLM's zijn dankzij hun kleinere aantal parameters toegankelijker wat betreft rekenkracht. Modellen zoals Mistral 7B kunnen worden getraind en uitgevoerd op lokale machines met middelmatige GPU-capaciteiten, hoewel de training nog steeds meerdere uren op meerdere GPU's vereist.

**Vooringenomenheid**

Vooringenomenheid is een bekend probleem bij LLM's, voornamelijk vanwege de aard van de trainingsgegevens. Deze modellen zijn vaak afhankelijk van ruwe, vrij beschikbare gegevens van het internet, waarin bepaalde groepen mogelijk ondervertegenwoordigd of verkeerd weergegeven worden, onjuiste labels kunnen voorkomen of taalkundige vooroordelen kunnen doorklinken die zijn beïnvloed door dialect, geografische verschillen en grammaticaregels. Bovendien kan de complexiteit van LLM-architecturen vooroordelen onbedoeld versterken. Zonder zorgvuldige fijnafstemming kan dit onopgemerkt blijven. SLM's worden daarentegen getraind op beperktere, domeinspecifieke datasets en zijn daardoor van nature minder vatbaar voor dergelijke vooroordelen, al zijn ze er niet immuun voor.

**Inferentie**

Door hun kleinere omvang hebben SLM's een aanzienlijk voordeel wat betreft inferentiesnelheid: ze kunnen efficiënt uitvoer genereren op lokale hardware zonder uitgebreide parallelle verwerking. LLM's hebben vanwege hun omvang en complexiteit daarentegen vaak aanzienlijke parallelle rekenkracht nodig om acceptabele inferentietijden te bereiken. Meerdere gelijktijdige gebruikers vertragen de responstijden van LLM's nog verder, vooral wanneer ze op grote schaal worden ingezet.

Samenvattend: hoewel LLM's en SLM's beide op een fundamentele basis in machine learning berusten, verschillen ze aanzienlijk in modelgrootte, vereiste middelen, contextueel begrip, vatbaarheid voor vooringenomenheid en inferentiesnelheid. Deze verschillen bepalen hoe geschikt ze zijn voor uiteenlopende toepassingen: LLM's zijn veelzijdiger, maar vergen veel middelen, terwijl SLM's meer domeinspecifieke efficiëntie bieden met een kleinere rekenbehoefte.

***Opmerking: In deze les introduceren we SLM's aan de hand van Microsoft Phi-3 / 3.5 als voorbeeld.***

## Kennismaken met de Phi-3 / Phi-3.5-familie

De Phi-3 / 3.5-familie is voornamelijk gericht op toepassingsscenario's voor tekst, visie en Agent (MoE):

### Phi-3 / 3.5 Instruct

Voornamelijk bedoeld voor tekstgeneratie, het aanvullen van gesprekken en het extraheren van inhoudelijke informatie, enzovoort.

**Phi-3-mini**

Het taalmodel van 3.8B is beschikbaar op Microsoft Foundry, Hugging Face en Ollama. Phi-3-modellen presteren aanzienlijk beter dan taalmodellen van gelijke en grotere omvang op belangrijke benchmarks (zie de benchmarkcijfers hieronder; hogere cijfers zijn beter). Phi-3-mini presteert beter dan modellen die twee keer zo groot zijn, terwijl Phi-3-small en Phi-3-medium beter presteren dan grotere modellen, waaronder GPT-3.5.

**Phi-3-small & medium**

Met slechts 7B parameters presteert Phi-3-small beter dan GPT-3.5T op diverse benchmarks voor taal, redeneren, coderen en wiskunde.

Phi-3-medium met 14B parameters zet deze trend voort en presteert beter dan Gemini 1.0 Pro.

**Phi-3.5-mini**

Je kunt het zien als een upgrade van Phi-3-mini. Het aantal parameters blijft gelijk, maar het model biedt betere ondersteuning voor meerdere talen (ondersteunt meer dan 20 talen: Arabisch, Chinees, Tsjechisch, Deens, Nederlands, Engels, Fins, Frans, Duits, Hebreeuws, Hongaars, Italiaans, Japans, Koreaans, Noors, Pools, Portugees, Russisch, Spaans, Zweeds, Thai, Turks, Oekraïens) ​​en biedt betere ondersteuning voor lange contexten.

Phi-3.5-mini met 3.8B parameters presteert beter dan taalmodellen van dezelfde omvang en evenaart modellen die twee keer zo groot zijn.

### Phi-3 / 3.5 Vision

Je kunt het Instruct-model van Phi-3/3.5 zien als Phi's vermogen om te begrijpen, en Vision geeft Phi ogen om de wereld te begrijpen.


**Phi-3-Vision**

Phi-3-vision zet met slechts 4.2B parameters deze trend voort en presteert beter dan grotere modellen zoals Claude-3 Haiku en Gemini 1.0 Pro V op algemene visuele redeneertaken, OCR en taken voor het begrijpen van tabellen en diagrammen.


**Phi-3.5-Vision**

Phi-3.5-Vision is ook een upgrade van Phi-3-Vision en voegt ondersteuning voor meerdere afbeeldingen toe. Je kunt het zien als een verbetering van het zicht: het model kan niet alleen afbeeldingen, maar ook video's bekijken.

Phi-3.5-vision presteert beter dan grotere modellen zoals Claude-3.5 Sonnet en Gemini 1.5 Flash op taken voor OCR en het begrijpen van tabellen en grafieken, en evenaart ze op taken voor algemene visuele kennis en redeneren. Ondersteunt invoer van meerdere frames, oftewel redeneren op basis van meerdere invoerafbeeldingen


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** maakt het mogelijk modellen met veel minder rekenkracht vooraf te trainen, wat betekent dat je de model- of datasetgrootte aanzienlijk kunt opschalen met hetzelfde rekenbudget als voor een dicht model. Een MoE-model zou met name tijdens de voorafgaande training veel sneller dezelfde kwaliteit moeten bereiken als zijn dichte tegenhanger.

Phi-3.5-MoE bestaat uit 16x3.8B expertenmodules. Phi-3.5-MoE bereikt met slechts 6.6B actieve parameters een vergelijkbaar niveau van redeneren, taalbegrip en wiskunde als veel grotere modellen

We kunnen het model uit de Phi-3/3.5-familie gebruiken voor verschillende scenario's. In tegenstelling tot LLM's kun je Phi-3/3.5-mini of Phi-3/3.5-Vision op edge-apparaten inzetten.


## Modellen uit de Phi-3/3.5-familie gebruiken

We willen Phi-3/3.5 in verschillende scenario's gebruiken. Vervolgens gebruiken we Phi-3/3.5 voor verschillende scenario's.

![phi3](../../../translated_images/nl/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferentie via cloud-API's

**Microsoft Foundry Models**

> **Opmerking:** GitHub Models is eind juli 2026 buiten gebruik gesteld. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) is de directe vervanger.

> **Opmerking:** De volledige Phi-3/3.5-familie (Instruct-, Vision- en MoE-varianten) is op 2025-08-30 uit de catalogus van Microsoft Foundry Models verwijderd. Gebruik daar in plaats daarvan `Phi-4` (Instruct) of `Phi-4-mini-instruct` — de Phi-3/3.5-voorbeelden hieronder werken nog steeds via Hugging Face, Ollama, ONNX Runtime en NVIDIA NIM.

Microsoft Foundry Models biedt nu de opvolgers uit de Phi-4-familie. Gebruik `Phi-4` of `Phi-4-mini-instruct` in plaats van de verwijderde Phi-3/3.5-modellen wanneer je de voorbeelden met cloud-API's volgt.

- Demo: Vergelijking van de resultaten van Phi-3-mini en Phi-3.5-mini in Chinese scenario's

![phi3](../../../translated_images/nl/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/nl/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Als je cloudmodellen met visie (multimodaal) wilt gebruiken, gebruik dan de momenteel beschikbare `Phi-4-multimodal-instruct` via Microsoft Foundry in plaats van de verwijderde Phi-3/3.5 Vision-modellen; gebruik voor teksttaken `Phi-4` of `Phi-4-mini-instruct`. Het Phi-3.5 MoE-model is verwijderd uit Microsoft Foundry, dus gebruik de andere opties die in deze les worden beschreven (bijvoorbeeld Hugging Face) als je ermee wilt experimenteren. Als je geïnteresseerd bent, kun je het Phi Cookbook lezen om te leren hoe je Phi-modellen via Microsoft Foundry aanroept [Klik op deze link](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Naast de cloudcatalogus Microsoft Foundry Models kun je ook [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) gebruiken om verwante aanroepen uit te voeren. Je kunt NVIDIA NIM bezoeken om de API-aanroepen voor de Phi-3/3.5-familie uit te voeren. NVIDIA NIM (NVIDIA Inference Microservices) is een verzameling versnelde inferentiemicroservices die is ontworpen om ontwikkelaars te helpen AI-modellen efficiënt in te zetten in uiteenlopende omgevingen, waaronder clouds, datacenters en werkstations.

Dit zijn enkele belangrijke functies van NVIDIA NIM:

- **Eenvoudige implementatie:** NIM maakt het mogelijk AI-modellen met één opdracht te implementeren, waardoor ze eenvoudig in bestaande workflows kunnen worden geïntegreerd.
- **Geoptimaliseerde prestaties:** Het maakt gebruik van vooraf door NVIDIA geoptimaliseerde inferentie-engines, zoals TensorRT en TensorRT-LLM, om een lage latentie en hoge doorvoer te garanderen.
- **Schaalbaarheid:** NIM ondersteunt automatisch schalen op Kubernetes, zodat het effectief wisselende workloads kan verwerken.
- **Beveiliging en controle:** Organisaties kunnen de controle over hun gegevens en toepassingen behouden door NIM-microservices zelf te hosten op hun eigen beheerde infrastructuur.
- **Standaard-API's:** NIM biedt API's die voldoen aan industriestandaarden, zodat AI-toepassingen zoals chatbots, AI-assistenten en meer eenvoudig kunnen worden gebouwd en geïntegreerd.

NIM maakt deel uit van NVIDIA AI Enterprise, dat de implementatie en operationalisering van AI-modellen wil vereenvoudigen en ervoor wil zorgen dat ze efficiënt op NVIDIA-GPU's draaien.

- Demo: NVIDIA NIM gebruiken om Phi-3.5-Vision-API aan te roepen  [[Klik op deze link](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Phi-3/3.5 lokaal uitvoeren
Inferentie met betrekking tot Phi-3, of een ander taalmodel zoals GPT-3, verwijst naar het proces waarbij antwoorden of voorspellingen worden gegenereerd op basis van de invoer die het ontvangt. Wanneer je Phi-3 een prompt of vraag geeft, gebruikt het zijn getrainde neurale netwerk om het meest waarschijnlijke en relevante antwoord af te leiden door patronen en relaties te analyseren in de gegevens waarop het is getraind.

**Hugging Face Transformer**
Hugging Face Transformers is een krachtige bibliotheek die is ontworpen voor natuurlijke-taalverwerking (NLP) en andere machine learning-taken. Hier volgen enkele belangrijke punten:

1. **Vooraf getrainde modellen**: De bibliotheek biedt duizenden vooraf getrainde modellen die kunnen worden gebruikt voor uiteenlopende taken, zoals tekstclassificatie, herkenning van benoemde entiteiten, vraagbeantwoording, samenvatting, vertaling en tekstgeneratie.

2. **Interoperabiliteit tussen frameworks**: De bibliotheek ondersteunt meerdere deep learning-frameworks, waaronder PyTorch, TensorFlow en JAX. Hierdoor kun je een model in het ene framework trainen en het in een ander framework gebruiken.

3. **Multimodale mogelijkheden**: Naast NLP ondersteunt Hugging Face Transformers ook taken op het gebied van computervisie (bijv. beeldclassificatie en objectdetectie) en audioverwerking (bijv. spraakherkenning en audioclassificatie).

4. **Gebruiksgemak**: De bibliotheek biedt API's en hulpmiddelen om eenvoudig modellen te downloaden en fijn af te stellen, zodat de bibliotheek toegankelijk is voor zowel beginners als experts.

5. **Community en hulpmiddelen**: Hugging Face heeft een levendige community en uitgebreide documentatie, tutorials en handleidingen om gebruikers op weg te helpen en optimaal gebruik te laten maken van de bibliotheek.
[officiële documentatie](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) of hun [GitHub-repository](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Dit is de meest gebruikte methode, maar hiervoor is ook GPU-versnelling nodig. Scenario's zoals Vision en MoE vereisen immers veel berekeningen, die op een CPU erg langzaam verlopen als de modellen niet zijn gekwantiseerd.


- Demo: Transformer gebruiken om Phi-3.5-Instruct aan te roepen [Klik op deze link](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Transformer gebruiken om Phi-3.5-Vision aan te roepen [Klik op deze link](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Transformer gebruiken om Phi-3.5-MoE aan te roepen [Klik op deze link](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) is een platform dat het eenvoudiger maakt om grote taalmodellen (LLM's) lokaal op je computer uit te voeren. Het ondersteunt verschillende modellen, waaronder Llama 3.1, Phi 3, Mistral en Gemma 2. Het platform vereenvoudigt het proces door modelgewichten, configuratie en gegevens in één pakket te bundelen, zodat gebruikers gemakkelijker hun eigen modellen kunnen aanpassen en maken. Ollama is beschikbaar voor macOS, Linux en Windows. Het is een uitstekend hulpmiddel als je wilt experimenteren met LLM's of ze wilt implementeren zonder afhankelijk te zijn van clouddiensten. Ollama is de meest directe manier; je hoeft alleen de volgende opdracht uit te voeren.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) is de offline runtime van Microsoft die op het apparaat draait en waarmee je modellen zoals Phi volledig op je eigen hardware kunt uitvoeren - er zijn geen Azure-abonnement, API-sleutel of netwerkverbinding nodig. De runtime kiest automatisch de beste beschikbare uitvoeringsprovider (NPU, GPU of CPU) en stelt een OpenAI-compatibel eindpunt beschikbaar, zodat bestaande code met de `openai`/Azure AI Inference SDK er met minimale aanpassingen naar kan verwijzen. Raadpleeg de [documentatie van Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) om aan de slag te gaan.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Of gebruik de SDK rechtstreeks in Python:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) is een platformonafhankelijke versneller voor inferentie en training van machine learning-modellen. ONNX Runtime for Generative AI (GENAI) is een krachtig hulpmiddel waarmee je generatieve AI-modellen efficiënt op verschillende platforms kunt uitvoeren. 

## Wat is ONNX Runtime?
ONNX Runtime is een open-sourceproject waarmee machine learning-modellen met hoge prestaties kunnen worden uitgevoerd voor inferentie. Het ondersteunt modellen in de indeling Open Neural Network Exchange (ONNX), een standaard voor het weergeven van machine learning-modellen. Inferentie met ONNX Runtime kan de klantervaring versnellen en de kosten verlagen. Het ondersteunt modellen uit deep learning-frameworks zoals PyTorch en TensorFlow/Keras, maar ook klassieke machine learning-bibliotheken zoals scikit-learn, LightGBM, XGBoost, enz. ONNX Runtime is compatibel met verschillende hardware, stuurprogramma's en besturingssystemen en biedt optimale prestaties door waar mogelijk hardwareversnellers te benutten, naast optimalisaties en transformaties van de grafiek.

## Wat is generatieve AI?
Generatieve AI verwijst naar AI-systemen die nieuwe inhoud kunnen genereren, zoals tekst, afbeeldingen of muziek, op basis van de gegevens waarop ze zijn getraind. Voorbeelden zijn taalmodellen zoals GPT-3 en modellen voor het genereren van afbeeldingen zoals Stable Diffusion. De ONNX Runtime for GenAI-bibliotheek biedt de generatieve AI-lus voor ONNX-modellen, met onder meer inferentie met ONNX Runtime, verwerking van logits, zoeken en sampling, en beheer van de KV-cache.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI breidt de mogelijkheden van ONNX Runtime uit om generatieve AI-modellen te ondersteunen. Hier volgen enkele belangrijke functies:

- **Brede platformondersteuning:** Het werkt op verschillende platforms, waaronder Windows, Linux, macOS, Android en iOS.
- **Modelondersteuning:** Het ondersteunt veel populaire generatieve AI-modellen, zoals LLaMA, GPT-Neo, BLOOM en meer.
- **Prestatieoptimalisatie:** Het bevat optimalisaties voor verschillende hardwareversnellers, zoals NVIDIA-GPU's, AMD-GPU's en meer2.
- **Gebruiksgemak:** Het biedt API's voor eenvoudige integratie in toepassingen, zodat je met minimale code tekst, afbeeldingen en andere inhoud kunt genereren
- Gebruikers kunnen een generate()-methode op hoog niveau aanroepen of elke iteratie van het model in een lus uitvoeren, waarbij telkens één token wordt gegenereerd en eventueel de generatieparameters binnen de lus worden bijgewerkt.
- ONNX Runtime ondersteunt ook greedy- en beam search en TopP- en TopK-sampling om tokenreeksen te genereren, evenals ingebouwde verwerking van logits, zoals herhalingsstraffen. Je kunt ook eenvoudig aangepaste scores toevoegen.

## Aan de slag
Volg deze stappen om aan de slag te gaan met ONNX Runtime for GENAI:

### ONNX Runtime installeren:
```Python
pip install onnxruntime
```
### De Generative AI-extensies installeren:
```Python
pip install onnxruntime-genai
```

### Een model uitvoeren: Hier volgt een eenvoudig voorbeeld in Python:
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

Naast de referentiemethoden van ONNX Runtime, Ollama en Foundry Local kunnen we ook gekwantiseerde modellen gebruiken op basis van de referentiemethoden die door verschillende fabrikanten worden aangeboden. Denk bijvoorbeeld aan het Apple MLX-framework met Apple Metal, Qualcomm QNN met een NPU, Intel OpenVINO met een CPU/GPU, enz. Je vindt meer informatie in het [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Meer

We hebben de basisbeginselen van de Phi-3/3.5-familie geleerd, maar om meer te leren over SLM's hebben we meer kennis nodig. Je vindt de antwoorden in het Phi-3 Cookbook. Ga naar het [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst) als je meer wilt leren.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->