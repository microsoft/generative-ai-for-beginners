# Introduktion till små språkmodeller för generativ AI för nybörjare
Generativ AI är ett fascinerande område inom artificiell intelligens som fokuserar på att skapa system som kan generera nytt innehåll. Innehållet kan vara allt från text och bilder till musik och till och med hela virtuella miljöer. En av de mest spännande tillämpningarna av generativ AI finns inom språkmodeller.

## Vad är små språkmodeller?

En liten språkmodell (SLM) är en nedskalad variant av en stor språkmodell (LLM) som använder många av LLM:ernas arkitekturprinciper och tekniker, men har ett betydligt mindre beräkningsmässigt fotavtryck. 

SLM:er är en delmängd av språkmodeller som utformats för att generera människoliknande text. Till skillnad från sina större motsvarigheter, som GPT-4, är SLM:er mer kompakta och effektiva, vilket gör dem idealiska för tillämpningar där beräkningsresurserna är begränsade. Trots sin mindre storlek kan de fortfarande utföra en mängd olika uppgifter. SLM:er byggs vanligtvis genom att komprimera eller destillera LLM:er, med målet att behålla en stor del av den ursprungliga modellens funktionalitet och språkliga förmågor. Den här minskningen av modellstorleken minskar den övergripande komplexiteten och gör SLM:er effektivare både vad gäller minnesanvändning och beräkningskrav. Trots dessa optimeringar kan SLM:er fortfarande utföra många olika uppgifter inom naturlig språkbehandling (NLP):

- Textgenerering: Skapa sammanhängande meningar eller stycken som är relevanta för sammanhanget.
- Textkomplettering: Förutsäga och komplettera meningar utifrån en given prompt.
- Översättning: Omvandla text från ett språk till ett annat.
- Sammanfattning: Kondensera långa texter till kortare, mer lättillgängliga sammanfattningar.

Även om det innebär vissa avvägningar vad gäller prestanda eller förståelsedjup jämfört med deras större motsvarigheter. 

## Hur fungerar små språkmodeller?
SLM:er tränas på enorma mängder textdata. Under träningen lär de sig språkets mönster och strukturer, vilket gör att de kan generera text som är både grammatiskt korrekt och lämplig i sitt sammanhang. Träningsprocessen omfattar:

- Datainsamling: Samla in stora textdataset från olika källor.
- Förbehandling: Rensa och organisera data så att den lämpar sig för träning.
- Träning: Använda maskininlärningsalgoritmer för att lära modellen att förstå och generera text.
- Finjustering: Justera modellen för att förbättra dess prestanda för specifika uppgifter.

Utvecklingen av SLM:er svarar mot det växande behovet av modeller som kan distribueras i miljöer med begränsade resurser, till exempel mobila enheter eller plattformar för edge computing, där LLM:er i full skala kan vara opraktiska på grund av sina stora resurskrav. Genom att fokusera på effektivitet balanserar SLM:er prestanda med tillgänglighet och möjliggör bredare användning inom olika områden.

![slm](../../../translated_images/sv/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Lärandemål

I den här lektionen vill vi introducera kunskap om SLM och kombinera den med Microsoft Phi-3 för att lära oss om olika användningsområden inom textinnehåll, vision och MoE.

När lektionen är slut bör du kunna svara på följande frågor:

- Vad är SLM?
- Vad är skillnaden mellan SLM och LLM?
- Vad är Microsoft Phi-3/3.5-familjen?
- Hur kör man inferens med Microsoft Phi-3/3.5-familjen?

Redo? Då sätter vi igång.

## Skillnaderna mellan stora språkmodeller (LLM:er) och små språkmodeller (SLM:er)

Både LLM:er och SLM:er bygger på grundläggande principer för probabilistisk maskininlärning och följer liknande metoder för arkitekturdesign, träningsmetodik, datagenereringsprocesser och modellutvärderingstekniker. Det finns dock flera viktiga faktorer som skiljer dessa två typer av modeller åt.

## Tillämpningar av små språkmodeller

SLM:er har många olika tillämpningar, bland annat:

- Chattbotar: Tillhandahålla kundsupport och interagera med användare på ett samtalsliknande sätt.
- Innehållsskapande: Hjälpa skribenter genom att generera idéer eller till och med skriva hela artiklar.
- Utbildning: Hjälpa studenter med skrivuppgifter eller med att lära sig nya språk.
- Tillgänglighet: Skapa verktyg för personer med funktionsnedsättningar, till exempel system för text-till-tal.

**Storlek**
  
En viktig skillnad mellan LLM:er och SLM:er är modellernas storlek. LLM:er som ChatGPT (GPT-4) kan omfatta uppskattningsvis 1,76 biljoner parametrar, medan SLM:er med öppen källkod som Mistral 7B har utformats med betydligt färre parametrar – cirka 7 miljarder. Denna skillnad beror främst på olikheter i modellarkitektur och träningsprocesser. ChatGPT använder till exempel en självuppmärksamhetsmekanism i ett kodar-avkodarramverk, medan Mistral 7B använder uppmärksamhet med glidande fönster, vilket möjliggör effektivare träning i en modell med endast avkodare. Denna arkitektoniska skillnad har stor inverkan på modellernas komplexitet och prestanda.

**Förståelse**

SLM:er optimeras vanligtvis för prestanda inom specifika domäner, vilket gör dem mycket specialiserade men potentiellt begränsade i sin förmåga att ge en bred kontextuell förståelse inom flera kunskapsområden. LLM:er strävar däremot efter att efterlikna mänsklig intelligens på en mer omfattande nivå. LLM:er tränas på enorma, varierade dataset och är utformade för att fungera väl inom en mängd olika områden, vilket ger större mångsidighet och anpassningsförmåga. Därför lämpar sig LLM:er bättre för ett bredare urval av nedströmsuppgifter, till exempel naturlig språkbehandling och programmering.

**Beräkningsresurser**

Träning och distribution av LLM:er kräver stora resurser och ofta en omfattande beräkningsinfrastruktur, inklusive storskaliga GPU-kluster. Att till exempel träna en modell som ChatGPT från grunden kan kräva tusentals GPU:er under långa perioder. SLM:er har däremot färre parametrar och är därför mer tillgängliga vad gäller beräkningsresurser. Modeller som Mistral 7B kan tränas och köras på lokala datorer med måttlig GPU-kapacitet, även om träningen fortfarande kräver flera timmar med flera GPU:er.

**Bias**

Bias är ett välkänt problem med LLM:er, främst på grund av träningsdatans beskaffenhet. Modellerna förlitar sig ofta på rådata som är fritt tillgängliga på internet. Sådana data kan underrepresentera eller felrepresentera vissa grupper, innehålla felaktig märkning eller återspegla språklig bias som påverkas av dialekter, geografiska skillnader och grammatiska regler. LLM-arkitekturernas komplexitet kan dessutom oavsiktligt förstärka bias, som kanske inte upptäcks utan noggrann finjustering. SLM:er tränas å andra sidan på mer begränsade, domänspecifika dataset och är därför mindre mottagliga för sådan bias, även om de inte är immuna mot den.

**Inferens**

SLM:ernas mindre storlek ger dem en betydande fördel vad gäller inferenshastighet och gör att de effektivt kan generera resultat på lokal maskinvara utan omfattande parallell bearbetning. LLM:er kräver däremot, på grund av sin storlek och komplexitet, ofta betydande parallella beräkningsresurser för att uppnå godtagbara inferenstider. Flera samtidiga användare gör dessutom att LLM:ernas svarstider blir längre, särskilt när de används i stor skala.

Sammanfattningsvis bygger både LLM:er och SLM:er på samma grundläggande principer inom maskininlärning, men de skiljer sig betydligt åt vad gäller modellstorlek, resursbehov, kontextuell förståelse, mottaglighet för bias och inferenshastighet. Skillnaderna återspeglar hur väl modellerna lämpar sig för olika användningsområden: LLM:er är mångsidigare men kräver mer resurser, medan SLM:er erbjuder effektivitet inom specifika domäner med lägre beräkningskrav.

***Obs! I den här lektionen introducerar vi SLM med Microsoft Phi-3 / 3.5 som exempel.***

## Introduktion till Phi-3 / Phi-3.5-familjen

Phi-3 / 3.5-familjen är främst inriktad på användningsområden inom text, vision och agenter (MoE):

### Phi-3 / 3.5 Instruct

Främst för textgenerering, komplettering av chattar och extrahering av innehållsinformation med mera.

**Phi-3-mini**

Språkmodellen med 3.8B finns på Microsoft Foundry, Hugging Face och Ollama. Phi-3-modellerna presterar betydligt bättre än språkmodeller av samma och större storlek på viktiga benchmarktester (se benchmarkresultaten nedan; högre värden är bättre). Phi-3-mini presterar bättre än modeller som är dubbelt så stora, medan Phi-3-small och Phi-3-medium presterar bättre än större modeller, däribland GPT-3.5.

**Phi-3-small & medium**

Med bara 7B parametrar slår Phi-3-small GPT-3.5T på en rad olika benchmarktester inom språk, resonemang, kodning och matematik.

Phi-3-medium med 14B parametrar fortsätter den här trenden och presterar bättre än Gemini 1.0 Pro.

**Phi-3.5-mini**

Vi kan se den som en uppgradering av Phi-3-mini. Antalet parametrar är oförändrat, men modellen har fått bättre stöd för flera språk (stöd för fler än 20 språk: arabiska, kinesiska, tjeckiska, danska, nederländska, engelska, finska, franska, tyska, hebreiska, ungerska, italienska, japanska, koreanska, norska, polska, portugisiska, ryska, spanska, svenska, thailändska, turkiska och ukrainska) ​​och bättre stöd för långa kontexter.

Phi-3.5-mini med 3.8B parametrar presterar bättre än språkmodeller av samma storlek och är i nivå med modeller som är dubbelt så stora.

### Phi-3 / 3.5 Vision

Vi kan se Instruct-modellen i Phi-3/3.5 som Phi:s förmåga att förstå, medan Vision ger Phi ögon så att modellen kan förstå världen.


**Phi-3-Vision**

Phi-3-vision har bara 4.2B parametrar, men fortsätter den här trenden och presterar bättre än större modeller som Claude-3 Haiku och Gemini 1.0 Pro V på allmänna uppgifter inom visuellt resonemang, OCR samt förståelse av tabeller och diagram.


**Phi-3.5-Vision**

Phi-3.5-Vision är också en uppgradering av Phi-3-Vision och lägger till stöd för flera bilder. Man kan se det som en förbättring av synförmågan: modellen kan inte bara se bilder, utan även videor.

Phi-3.5-vision presterar bättre än större modeller som Claude-3.5 Sonnet och Gemini 1.5 Flash på uppgifter inom OCR samt förståelse av tabeller och diagram, och är i nivå med dem på uppgifter inom allmänt visuellt kunskapsresonemang. Stöd för indata med flera bildrutor, det vill säga resonemang utifrån flera indatabilder


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** gör det möjligt att förträna modeller med betydligt mindre beräkningskraft, vilket innebär att du kan skala upp modellen eller datasetet rejält med samma beräkningsbudget som för en tät modell. I synnerhet bör en MoE-modell uppnå samma kvalitet som sin täta motsvarighet betydligt snabbare under förträningen.

Phi-3.5-MoE består av 16x3.8B expertmoduler. Phi-3.5-MoE uppnår med bara 6.6B aktiva parametrar en liknande nivå av resonemang, språkförståelse och matematik som betydligt större modeller

Vi kan använda en modell i Phi-3/3.5-familjen utifrån olika användningsområden. Till skillnad från LLM:er kan du distribuera Phi-3/3.5-mini eller Phi-3/3.5-Vision på edge-enheter.


## Så här använder du modeller i Phi-3/3.5-familjen

Vi vill använda Phi-3/3.5 i olika användningsområden. Härnäst använder vi Phi-3/3.5 utifrån olika användningsområden.

![phi3](../../../translated_images/sv/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferens via moln-API:er

**Microsoft Foundry Models**

> **Obs!** GitHub Models pensionerades i slutet av juli 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) är den direkta ersättaren.

> **Obs!** Hela Phi-3/3.5-familjen (varianterna Instruct, Vision och MoE) togs bort från katalogen Microsoft Foundry Models den 2025-08-30. Använd `Phi-4` (Instruct) eller `Phi-4-mini-instruct` där i stället — Phi-3/3.5-exemplen nedan fungerar fortfarande via Hugging Face, Ollama, ONNX Runtime och NVIDIA NIM.

Microsoft Foundry Models tillhandahåller nu efterföljarna Phi-4. Använd `Phi-4` eller `Phi-4-mini-instruct` i stället för de pensionerade Phi-3/3.5-modellerna när du följer exemplen på moln-API:er.

- Demo: Jämförelse av effekterna av Phi-3-mini och Phi-3.5-mini i kinesiska användningsområden

![phi3](../../../translated_images/sv/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/sv/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Om du vill använda visionsmodeller (multimodala modeller) i molnet använder du den tillgängliga `Phi-4-multimodal-instruct` via Microsoft Foundry i stället för de pensionerade Phi-3/3.5 Vision-modellerna. För textuppgifter använder du `Phi-4` eller `Phi-4-mini-instruct`. Phi-3.5 MoE-modellen har pensionerats från Microsoft Foundry, så använd de andra alternativen som beskrivs i den här lektionen (till exempel Hugging Face) om du vill experimentera med den. Om du är intresserad kan du läsa Phi Cookbook för att lära dig hur du anropar Phi-modeller via Microsoft Foundry [Klicka på den här länken](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Förutom katalogen Microsoft Foundry Models, som är molnbaserad, kan du även använda [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) för att utföra relaterade anrop. Du kan gå till NVIDIA NIM för att utföra API-anrop till Phi-3/3.5-familjen. NVIDIA NIM (NVIDIA Inference Microservices) är en uppsättning accelererade inferensmikrotjänster som är utformade för att hjälpa utvecklare att effektivt distribuera AI-modeller i olika miljöer, bland annat moln, datacenter och arbetsstationer.

Här följer några viktiga funktioner i NVIDIA NIM:

- **Enkel distribution:** NIM gör det möjligt att distribuera AI-modeller med ett enda kommando, vilket gör det enkelt att integrera dem i befintliga arbetsflöden.
- **Optimerad prestanda:** Det utnyttjar NVIDIAs föroptimerade inferensmotorer, till exempel TensorRT och TensorRT-LLM, för att säkerställa låg latens och hög genomströmning.
- **Skalbarhet:** NIM stöder automatisk skalning på Kubernetes, vilket gör att det effektivt kan hantera varierande arbetsbelastningar.
- **Säkerhet och kontroll:** Organisationer kan behålla kontrollen över sina data och applikationer genom att själva vara värd för NIM-mikrotjänster på sin egen hanterade infrastruktur.
- **Standardiserade API:er:** NIM tillhandahåller branschstandardiserade API:er, vilket gör det enkelt att skapa och integrera AI-applikationer som chattbotar, AI-assistenter med mera.

NIM är en del av NVIDIA AI Enterprise, som syftar till att förenkla distributionen och driftsättningen av AI-modeller och säkerställa att de körs effektivt på NVIDIA-GPU:er.

- Demo: Använda NVIDIA NIM för att anropa Phi-3.5-Vision-API  [[Klicka på den här länken](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Köra Phi-3/3.5 lokalt
Inferens för Phi-3, eller vilken språkmodell som helst, till exempel GPT-3, avser processen att generera svar eller förutsägelser baserat på den indata modellen får. När du ger Phi-3 en prompt eller fråga använder modellen sitt tränade neurala nätverk för att härleda det mest sannolika och relevanta svaret genom att analysera mönster och samband i data som den tränades på.

**Hugging Face Transformer**
Hugging Face Transformers är ett kraftfullt bibliotek som är utformat för naturlig språkbehandling (NLP) och andra maskininlärningsuppgifter. Här följer några viktiga punkter om det:

1. **Förtränade modeller**: Det tillhandahåller tusentals förtränade modeller som kan användas för olika uppgifter, till exempel textklassificering, namngiven entitetsigenkänning, frågebesvarande, sammanfattning, översättning och textgenerering.

2. **Samverkan mellan ramverk**: Biblioteket stöder flera ramverk för djupinlärning, bland annat PyTorch, TensorFlow och JAX. Det gör att du kan träna en modell i ett ramverk och använda den i ett annat.

3. **Multimodala funktioner**: Utöver NLP stöder Hugging Face Transformers även uppgifter inom datorseende (t.ex. bildklassificering och objektdetektering) och ljudbehandling (t.ex. taligenkänning och ljudklassificering).

4. **Enkel användning**: Biblioteket erbjuder API:er och verktyg för att enkelt ladda ned och finjustera modeller, vilket gör det tillgängligt för både nybörjare och experter.

5. **Community och resurser**: Hugging Face har en aktiv community och omfattande dokumentation, självstudier och guider som hjälper användare att komma igång och få ut mesta möjliga av biblioteket.
[officiell dokumentation](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) eller deras [GitHub-arkiv](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Det här är den vanligaste metoden, men den kräver också GPU-acceleration. När allt kommer omkring kräver scenarier som Vision och MoE många beräkningar, som går mycket långsamt på CPU om modellerna inte är kvantiserade.


- Demo: Använda Transformer för att anropa Phi-3.5-Instruct [Klicka på den här länken](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Använda Transformer för att anropa Phi-3.5-Vision [Klicka på den här länken](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Använda Transformer för att anropa Phi-3.5-MoE [Klicka på den här länken](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) är en plattform som är utformad för att göra det enklare att köra stora språkmodeller (LLM:er) lokalt på din dator. Den stöder olika modeller, som Llama 3.1, Phi 3, Mistral och Gemma 2. Plattformen förenklar processen genom att samla modellvikter, konfiguration och data i ett enda paket, vilket gör det enklare för användare att anpassa och skapa egna modeller. Ollama finns för macOS, Linux och Windows. Det är ett utmärkt verktyg om du vill experimentera med eller distribuera LLM:er utan att förlita dig på molntjänster. Ollama är det mest direkta sättet; du behöver bara köra följande kommando.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) är Microsofts offline-runtime på enheten för att köra modeller som Phi helt på din egen maskinvara – ingen Azure-prenumeration, API-nyckel eller nätverksanslutning krävs. Den väljer automatiskt den bästa tillgängliga körningsleverantören (NPU, GPU eller CPU) och tillhandahåller en OpenAI-kompatibel slutpunkt, så befintlig kod för `openai`/Azure AI Inference SDK kan ansluta till den med minimala ändringar. Läs [dokumentationen för Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) för att komma igång.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Eller använd SDK:t direkt i Python:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime för GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) är en plattformsoberoende accelerator för inferens och träning av maskininlärningsmodeller. ONNX Runtime för generativ AI (GENAI) är ett kraftfullt verktyg som hjälper dig att köra generativa AI-modeller effektivt på olika plattformar.

## Vad är ONNX Runtime?
ONNX Runtime är ett projekt med öppen källkod som möjliggör inferens av maskininlärningsmodeller med hög prestanda. Det stöder modeller i formatet Open Neural Network Exchange (ONNX), som är en standard för att representera maskininlärningsmodeller. ONNX Runtime-inferens kan ge snabbare kundupplevelser och lägre kostnader, och stöder modeller från ramverk för djupinlärning som PyTorch och TensorFlow/Keras samt klassiska maskininlärningsbibliotek som scikit-learn, LightGBM, XGBoost med flera. ONNX Runtime är kompatibelt med olika maskinvaror, drivrutiner och operativsystem och ger optimal prestanda genom att utnyttja maskinvaruacceleratorer där det är lämpligt, tillsammans med grafoptimeringar och transformeringar.

## Vad är generativ AI?
Generativ AI syftar på AI-system som kan skapa nytt innehåll, till exempel text, bilder eller musik, utifrån de data som de har tränats på. Exempel är språkmodeller som GPT-3 och bildgenereringsmodeller som Stable Diffusion. ONNX Runtime for GenAI-biblioteket tillhandahåller den generativa AI-loopen för ONNX-modeller, inklusive inferens med ONNX Runtime, logitbehandling, sökning och sampling samt hantering av KV-cache.

## ONNX Runtime för GENAI
ONNX Runtime för GENAI utökar ONNX Runtimes funktioner för att stödja generativa AI-modeller. Här följer några viktiga funktioner:

- **Brett plattformsstöd:** Det fungerar på olika plattformar, bland annat Windows, Linux, macOS, Android och iOS.
- **Modellstöd:** Det stöder många populära generativa AI-modeller, som LLaMA, GPT-Neo, BLOOM med flera.
- **Prestandaoptimering:** Det innehåller optimeringar för olika maskinvaruacceleratorer, till exempel NVIDIA-GPU:er, AMD-GPU:er med flera2.
- **Enkel användning:** Det tillhandahåller API:er för enkel integrering i applikationer, så att du kan generera text, bilder och annat innehåll med minimal kod
- Användare kan anropa en högnivåmetod generate() eller köra varje iteration av modellen i en loop, generera en token i taget och vid behov uppdatera genereringsparametrarna i loopen.
- ONNX Runtime stöder också greedy-/beam-sökning och TopP- och TopK-sampling för att generera tokensekvenser, samt inbyggd logitbehandling som repetitionsstraff. Du kan också enkelt lägga till anpassad poängsättning.

## Komma igång
Följ de här stegen för att komma igång med ONNX Runtime för GENAI:

### Installera ONNX Runtime:
```Python
pip install onnxruntime
```
### Installera tilläggen för generativ AI:
```Python
pip install onnxruntime-genai
```

### Kör en modell: Här är ett enkelt exempel i Python:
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
### Demo: Använda ONNX Runtime GenAI för att anropa Phi-3.5-Vision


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


**Övrigt**

Utöver referensmetoderna ONNX Runtime, Ollama och Foundry Local kan vi även använda kvantiserade modeller baserat på de modellreferensmetoder som tillhandahålls av olika tillverkare. Till exempel Apple MLX-ramverket med Apple Metal, Qualcomm QNN med NPU, Intel OpenVINO med CPU/GPU med flera. Du hittar mer innehåll i [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Mer

Vi har lärt oss grunderna i Phi-3/3.5-familjen, men för att lära oss mer om SLM behöver vi mer kunskap. Du hittar svaren i Phi-3 Cookbook. Om du vill lära dig mer kan du besöka [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->