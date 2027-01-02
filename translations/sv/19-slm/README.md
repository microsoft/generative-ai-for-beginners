# Introduktion till små språkmodeller för generativ AI för nybörjare
Generativ AI är ett fascinerande område inom artificiell intelligens som fokuserar på att skapa system som kan generera nytt innehåll. Innehållet kan vara allt från text och bilder till musik och hela virtuella miljöer. En av de mest spännande tillämpningarna av generativ AI finns inom språkmodeller.

## Vad är små språkmodeller?

En liten språkmodell (SLM) representerar en nedskalad variant av en stor språkmodell (LLM), som utnyttjar många av de arkitektoniska principerna och teknikerna från LLM:er, samtidigt som den har ett betydligt lägre beräkningsmässigt resursbehov. 

SLM:er är en delmängd av språkmodeller som är utformade för att generera människoliknande text. Till skillnad från sina större motsvarigheter, till exempel GPT-4, är SLM:er mer kompakta och effektiva, vilket gör dem idealiska för tillämpningar där beräkningsresurserna är begränsade. Trots sin mindre storlek kan de fortfarande utföra en mängd olika uppgifter. Vanligtvis skapas SLM:er genom att komprimera eller destillera LLM:er, med målet att bevara en stor del av den ursprungliga modellens funktionalitet och språkliga förmågor. Den minskade modellstorleken minskar den övergripande komplexiteten och gör SLM:er effektivare både vad gäller minnesanvändning och beräkningskrav. Trots dessa optimeringar kan SLM:er fortfarande utföra ett brett spektrum av uppgifter inom naturlig språkbehandling (NLP) uppgifter:

- Textgenerering: Skapa sammanhängande och kontextuellt relevanta meningar eller stycken.
- Textkomplettering: Förutsäga och komplettera meningar utifrån en given prompt.
- Översättning: Översätta text från ett språk till ett annat.
- Sammanfattning: Kondensera långa texter till kortare och mer lättillgängliga sammanfattningar.

Om än med vissa kompromisser vad gäller prestanda eller förståelsedjup jämfört med deras större motsvarigheter. 

## Hur fungerar små språkmodeller?
SLM:er tränas på stora mängder textdata. Under träningen lär de sig språkets mönster och strukturer, vilket gör att de kan generera text som är både grammatiskt korrekt och kontextuellt lämplig. Träningsprocessen omfattar:

- Datainsamling: Samla in stora textdatamängder från olika källor.
- Förbehandling: Rensa och organisera data så att den lämpar sig för träning.
- Träning: Använda maskininlärningsalgoritmer för att lära modellen att förstå och generera text.
- Finjustering: Justera modellen för att förbättra dess prestanda på specifika uppgifter.

Utvecklingen av SLM:er svarar mot det växande behovet av modeller som kan användas i miljöer med begränsade resurser, till exempel mobila enheter eller plattformar för edge computing, där fullskaliga LLM:er kan vara opraktiska på grund av sina höga resurskrav. Genom att fokusera på effektivitet balanserar SLM:er prestanda och tillgänglighet, vilket möjliggör bredare användning inom olika områden.

![slm](../../../translated_images/sv/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Lärandemål

I den här lektionen vill vi introducera kunskap om SLM:er och kombinera den med Microsoft Phi-3 för att lära oss om olika scenarier inom textinnehåll, syn och MoE.

När lektionen är slut bör du kunna besvara följande frågor:

- Vad är en SLM?
- Vad är skillnaden mellan SLM och LLM?
- Vad är Microsoft Phi-3/3.5-familjen?
- Hur kör man inferens med Microsoft Phi-3/3.5-familjen?

Redo? Då sätter vi igång. Phi-3/3.5-jämförelserna nedan är fortfarande lektionens
lärandemål. Den [textdiagnostik för Foundry Local](#foundry-local-text-diagnostic)
kontrollerar en separat cachelagrad Phi-modell; den genomför inte övningarna för syn eller
expertsammansättning.

## Skillnaderna mellan stora språkmodeller (LLM:er) och små språkmodeller (SLM:er)

Både LLM:er och SLM:er bygger på grundläggande principer inom probabilistisk maskininlärning och följer liknande metoder för arkitekturdesign, träningsmetodik, datagenerering och modellutvärdering. Det finns dock flera viktiga faktorer som skiljer dessa två typer av modeller åt.

## Tillämpningar av små språkmodeller

SLM:er har många olika tillämpningar, bland annat:

- Chattbotar: Ger kundsupport och kommunicerar med användare på ett samtalsliknande sätt.
- Innehållsskapande: Hjälper skribenter genom att generera idéer eller till och med skriva hela artiklar.
- Utbildning: Hjälper elever och studenter med skrivuppgifter eller med att lära sig nya språk.
- Tillgänglighet: Skapar verktyg för personer med funktionsnedsättning, till exempel text-till-tal-system.

**Storlek**
  
En viktig skillnad mellan LLM:er och SLM:er är modellernas storlek. LLM:er, till exempel ChatGPT (GPT-4), kan enligt uppskattningar ha 1,76 biljoner parametrar, medan SLM:er med öppen källkod, som Mistral 7B, är utformade med betydligt färre parametrar – cirka 7 miljarder. Skillnaden beror främst på olikheter i modellarkitektur och träningsprocesser. ChatGPT använder till exempel en självuppmärksamhetsmekanism i en kodar-avkodar-arkitektur, medan Mistral 7B använder glidande fönsterbaserad uppmärksamhet, vilket möjliggör effektivare träning i en modell med enbart avkodare. Denna arkitektoniska skillnad får stora konsekvenser för modellernas komplexitet och prestanda.

**Förståelse**

SLM:er optimeras vanligtvis för prestanda inom specifika områden, vilket gör dem högspecialiserade men potentiellt begränsade när det gäller att ge en bred kontextuell förståelse inom flera kunskapsområden. LLM:er strävar däremot efter att efterlikna mänsklig intelligens på en mer övergripande nivå. LLM:er tränas på omfattande och varierade datamängder och utformas för att fungera väl inom en rad olika områden, vilket ger större mångsidighet och anpassningsförmåga. Därför passar LLM:er bättre för ett bredare urval av efterföljande uppgifter, till exempel bearbetning av naturligt språk och programmering.

**Beräkningsresurser**

Träning och driftsättning av LLM:er kräver mycket resurser och ofta en omfattande beräkningsinfrastruktur, däribland storskaliga GPU-kluster. Att träna en modell som ChatGPT från grunden kan till exempel kräva tusentals GPU:er under långa perioder. SLM:er har däremot färre parametrar och är därför mer tillgängliga vad gäller beräkningsresurser. Modeller som Mistral 7B kan tränas och köras på lokala datorer med måttlig GPU-kapacitet, även om träningen fortfarande kräver flera timmar på flera GPU:er.

**Bias**

Bias är ett känt problem med LLM:er, främst på grund av träningsdatans karaktär. Dessa modeller använder ofta rådata som är fritt tillgängliga på internet. Sådana data kan ge en ofullständig eller missvisande bild av vissa grupper, innehålla felaktig märkning eller återspegla språklig bias som påverkas av dialekter, geografiska variationer och grammatiska regler. Dessutom kan LLM-arkitekturernas komplexitet oavsiktligt förstärka bias, som kan förbli oupptäckt utan noggrann finjustering. SLM:er tränas däremot på mer begränsade, domänspecifika datamängder och är därför mindre benägna att uppvisa sådan bias, även om de inte är immuna mot den.

**Inferens**

SLM:ernas mindre storlek ger dem en betydande fördel vad gäller inferenshastighet, eftersom de kan generera resultat effektivt på lokal hårdvara utan omfattande parallell bearbetning. LLM:er kräver däremot ofta stora parallella beräkningsresurser för att uppnå godtagbara inferenstider på grund av sin storlek och komplexitet. Flera samtidiga användare gör dessutom att LLM:er svarar långsammare, särskilt när de används i stor skala.

Sammanfattningsvis bygger både LLM:er och SLM:er på maskininlärningens grundprinciper, men de skiljer sig markant åt vad gäller modellstorlek, resurskrav, kontextuell förståelse, känslighet för bias och inferenshastighet. Skillnaderna speglar hur väl de passar för olika användningsområden: LLM:er är mer mångsidiga men kräver stora resurser, medan SLM:er erbjuder effektivitet inom mer specifika domäner och har lägre beräkningskrav.

***Obs! I den här lektionen presenterar vi SLM med Microsoft Phi-3 / 3.5 som exempel.***

## Introduktion till Phi-3 / Phi-3.5-familjen

Phi-3 / 3.5-familjen riktar sig främst till scenarier för text, syn och agentbaserade (MoE) tillämpningar:

### Phi-3 / 3.5 Instruct

Främst för textgenerering, slutförande av chatt och extrahering av innehållsinformation med mera.

**Phi-3-mini**

Språkmodellen med 3.8B parametrar erbjöds på Microsoft Foundry och distribuerades via Hugging Face och Ollama. Erbjudandet som Microsoft stod värd för har nu upphört; nedladdningsbara vikter och lokala körmiljöer behöver kontrolleras separat. Phi-3-modellerna presterar betydligt bättre än språkmodeller av samma och större storlek på viktiga riktmärken (se riktmärkesresultaten nedan; högre värden är bättre). Phi-3-mini presterar bättre än modeller som är dubbelt så stora, medan Phi-3-small och Phi-3-medium presterar bättre än större modeller, däribland GPT-3.5.

**Phi-3-small och medium**

Med bara 7B parametrar överträffar Phi-3-small GPT-3.5T på flera olika riktmärken för språk, resonemang, kodning och matematik.

Phi-3-medium med 14B parametrar fortsätter den här trenden och presterar bättre än Gemini 1.0 Pro.

**Phi-3.5-mini**

Vi kan se den som en uppgradering av Phi-3-mini. Antalet parametrar är oförändrat, men modellen har bättre stöd för flera språk (stöd för fler än 20 språk: arabiska, kinesiska, tjeckiska, danska, nederländska, engelska, finska, franska, tyska, hebreiska, ungerska, italienska, japanska, koreanska, norska, polska, portugisiska, ryska, spanska, svenska, thailändska, turkiska och ukrainska) ​​och ger bättre stöd för långa kontexter.

Phi-3.5-mini med 3.8B parametrar presterar bättre än språkmodeller av samma storlek och i nivå med modeller som är dubbelt så stora.

### Phi-3 / 3.5 Vision

Vi kan se Instruct-modellen i Phi-3/3.5 som Phis förmåga att förstå, och Vision är det som ger Phi ögon att förstå världen med.


**Phi-3-Vision**

Phi-3-vision har bara 4.2B parametrar, men fortsätter ändå den här trenden och presterar bättre än större modeller som Claude-3 Haiku och Gemini 1.0 Pro V på allmänna uppgifter inom visuellt resonemang, OCR samt förståelse av tabeller och diagram.


**Phi-3.5-Vision**

Phi-3.5-Vision är också en uppgradering av Phi-3-Vision och lägger till stöd för flera bilder. Man kan se den som en förbättring av synförmågan: modellen kan inte bara se bilder, utan också videor.

Phi-3.5-vision presterar bättre än större modeller som Claude-3.5 Sonnet och Gemini 1.5 Flash på uppgifter för OCR samt förståelse av tabeller och diagram, och är i nivå med dem på uppgifter för allmänt visuellt kunskapsresonemang. Stöd för indata med flera bildrutor, det vill säga resonemang baserat på flera indatabilder


### Phi-3.5-MoE

***Blandning av experter(MoE)*** gör det möjligt att förträna modeller med mycket mindre beräkningskraft, vilket innebär att du med samma beräkningsbudget som för en tät modell kan öka modellens eller datamängdens storlek avsevärt. En MoE-modell bör i synnerhet kunna uppnå samma kvalitet som sin täta motsvarighet mycket snabbare under förträningen.

Phi-3.5-MoE består av 16 expertmoduler med 3.8B parametrar vardera. Phi-3.5-MoE uppnår med endast 6.6B aktiva parametrar en liknande nivå av resonemang, språkförståelse och matematisk förmåga som betydligt större modeller

Vi kan använda Phi-3/3.5-familjens modell utifrån olika scenarier. Till skillnad från LLM:er kan du distribuera Phi-3/3.5-mini eller Phi-3/3.5-Vision på edge-enheter.


## Så använder du Phi-3/3.5-familjens modeller

Vi vill använda Phi-3/3.5 i olika scenarier. Därefter använder vi Phi-3/3.5 utifrån olika scenarier.

![phi3](../../../translated_images/sv/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferens via moln-API:er

**Microsoft Foundry Models**

> **Obs:** GitHub Models upphörde i slutet av juli 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) är den direkta ersättaren.

> **Hinder kopplat till livscykeln (kontrollerat 11 december 2026):** Phi-3/3.5-erbjudandena med drift hos Microsoft har tagits bort från Microsoft Foundry. De Phi-4-efterföljare som driftas där upphör **17 januari 2027**, och uppfyller därför inte kursens **11 juni 2027** granskningsdatum. Tillhandahåll dem inte som ersättare för sex månader. Se [granskningen av leverantörernas livscykler](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Jämförelserna nedan visar de ursprungliga undervisningsscenarierna, inte en aktuell
rekommendation för driftsättning. Nedladdningsbara vikter, lokala körmiljöer och drift hos tredje part
har separata licenser och supportvillkor; inget av detta certifieras av
datumet då ett erbjudande med drift hos Microsoft upphör.

- Demo: Jämförelse av effekterna av Phi-3-mini och Phi-3.5-mini i kinesiska scenarier

![phi3](../../../translated_images/sv/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/sv/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Molnövningarna för text, syn och MoE är fortfarande blockerade tills en Phi-väg för
drift med stöd har verifierats för den inlärningsperiod som krävs. En modell som bara hanterar text
kan inte ersätta en synmodell, och inferens med en tät modell demonstrerar inte
MoE. Den [Phi-kokboken](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
ger bakgrund om implementering, men dess exempel behöver också kontrolleras mot livscykeln
och funktionerna ovan.


**NVIDIA NIM**

Utöver molnkatalogen Microsoft Foundry Models kan du också använda [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) för att utföra relaterade anrop. Du kan besöka NVIDIA NIM för att utföra API-anrop för Phi-3/3.5-familjen. NVIDIA NIM (NVIDIA Inference Microservices) är en uppsättning accelererade inferensmikrotjänster som är utformade för att hjälpa utvecklare att effektivt distribuera AI-modeller i olika miljöer, däribland moln, datacenter och arbetsstationer.

Här är några viktiga funktioner i NVIDIA NIM:

- **Enkel driftsättning:** NIM gör det möjligt att driftsätta AI-modeller med ett enda kommando, vilket gör det enkelt att integrera dem i befintliga arbetsflöden.
- **Optimerad prestanda:** NIM använder NVIDIAs föroptimerade inferensmotorer, till exempel TensorRT och TensorRT-LLM, för att säkerställa låg latens och hög genomströmning.
- **Skalbarhet:** NIM stöder automatisk skalning i Kubernetes, vilket gör att tjänsten effektivt kan hantera varierande arbetsbelastning.
- **Säkerhet och kontroll:** Organisationer kan behålla kontrollen över sina data och applikationer genom att själva vara värd för NIM-mikrotjänster på sin egen hanterade infrastruktur.
- **Standardiserade API:er:** NIM tillhandahåller API:er enligt branschstandard, vilket gör det enkelt att bygga och integrera AI-applikationer som chattbotar, AI-assistenter och mycket mer.

NIM ingår i NVIDIA AI Enterprise, som syftar till att förenkla driftsättning och produktionssättning av AI-modeller och säkerställa att de körs effektivt på NVIDIA-GPU:er.

- Demo: Använda NVIDIA NIM för att anropa Phi-3.5-Vision-API  [[Klicka på den här länken](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Köra Phi-3/3.5 lokalt
Inferens för Phi-3 eller valfri språkmodell som GPT-3 avser processen att generera svar eller förutsägelser utifrån den indata modellen får. När du ger Phi-3 en prompt eller fråga använder modellen sitt tränade neurala nätverk för att dra slutsatser om det mest sannolika och relevanta svaret genom att analysera mönster och samband i träningsdata.

**Hugging Face Transformers**
Hugging Face Transformers är ett kraftfullt bibliotek utformat för naturlig språkbehandling (NLP) och andra maskininlärningsuppgifter. Här är några viktiga punkter om biblioteket:

1. **Förtränade modeller**: Det tillhandahåller tusentals förtränade modeller som kan användas för olika uppgifter, till exempel textklassificering, namngiven entitetsigenkänning, frågesvar, sammanfattning, översättning och textgenerering.

2. **Samverkan mellan ramverk**: Biblioteket stöder flera ramverk för djupinlärning, däribland PyTorch, TensorFlow och JAX. Det gör att du kan träna en modell i ett ramverk och använda den i ett annat.

3. **Multimodala funktioner**: Utöver NLP stöder Hugging Face Transformers även uppgifter inom datorseende (t.ex. bildklassificering och objektdetektering) och ljudbearbetning (t.ex. taligenkänning och ljudklassificering).

4. **Enkel användning**: Biblioteket erbjuder API:er och verktyg för att enkelt hämta och finjustera modeller, vilket gör det tillgängligt för både nybörjare och experter.

5. **Community och resurser**: Hugging Face har en aktiv community och omfattande dokumentation, handledningar och guider som hjälper användare att komma igång och få ut mesta möjliga av biblioteket.
[officiell dokumentation](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) eller deras [GitHub-arkiv](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Det här är den vanligaste metoden, men den kräver också GPU-acceleration. Scenarier som Vision och MoE kräver trots allt många beräkningar, vilket går mycket långsamt på CPU om de inte kvantiseras.


- Demo: Använda Transformer för att anropa Phi-3.5-Instruct [Klicka på den här länken](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Använda Transformer för att anropa Phi-3.5-Vision [Klicka på den här länken](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Använda Transformer för att anropa Phi-3.5-MoE [Klicka på den här länken](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) är en plattform som är utformad för att göra det enklare att köra stora språkmodeller (LLM:er) lokalt på din dator. Den stöder olika modeller, till exempel Llama 3.1, Phi 3, Mistral och Gemma 2. Plattformen förenklar processen genom att paketera modellvikter, konfiguration och data i ett enda paket, vilket gör det enklare för användare att anpassa och skapa egna modeller. Ollama finns för macOS, Linux och Windows. Det är ett utmärkt verktyg om du vill experimentera med eller driftsätta LLM:er utan att förlita dig på molntjänster. Ollama är det enklaste sättet; du behöver bara köra följande kommando.


```bash

ollama run phi3.5

```

### Textdiagnostik för Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) kör
inferens på din egen maskinvara utan molnprenumeration eller modell-API-nyckel.
Den första installationen, modellnedladdningar och nedladdningar av körningsmiljöer kräver
en nätverksanslutning och tillräckligt med diskutrymme. En **körningsmiljö** är den
körningskomponent som kör modellen på en CPU, GPU eller NPU.

Den här valfria diagnostiken testades med CLI **0.14.0** och den cachade CPU-
varianten **`Phi-4-mini-instruct-generic-cpu:5`**. Förfrågningar via både CLI och OpenAI SDK
returnerade text. CLI:t [och](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
REST-API:et [är förhandsversioner: dokumentationen tillåter ändringar som kan bryta kompatibiliteten utan föregående meddelande.](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
En supportperiod på sex månader har inte verifierats
**Betrakta detta som en aktuell text.** diagnostik, inte som att den här lektionen är slutförd eller som en ersättning för molnlabb.
Installera körningsmiljön med hjälp av

installationsguiden för Foundry Local [Kör följande på din vanliga dator, inte i Codespaces eller en utvecklings-](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
container. I CLI 0.14.0 kontrollerar du den befintliga servern och den valda modellen:
Om ingen server körs startar du den med

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

. Om den valda `foundry server start`modellen inte finns i cachen granskar du först dess licens, nedladdningsstorlek och maskinvarustöd.
Nedladdning är en separat, uttrycklig åtgärd:
När modellen har cachats provar du en kort förfrågan. Det här kontrollerar genereringen, inte modellens

```shell
foundry model download phi-4-mini
```

precision eller supportperiod:
Använd därefter kursens Python-miljö med

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

paketet installerat. `openai` Kör
Python-diagnostiken [från arkivets rotkatalog:](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Skriptet läser serverns aktuella loopback-adress och det faktiska modell-ID som CLI:t har valt.
Det laddar inte ned någon modell, startar ingen server och använder inga molnuppgifter.
Porten kan ändras mellan körningar, så använd inte en gammal adress.
Om den valda modellen inte finns i cachen eller servern inte är redo avslutas körningen med en
förklaring.

Foundry Local använder `/v1/chat/completions` här, inte molnvägen.
`/openai/v1/responses` Platshållarnyckeln krävs bara av OpenAI-
klientgränssnittet; den är inte en Azure-hemlighet. Att bara byta slutpunkt
gör det inte möjligt att överföra kursens Responses-historik, inbäddningar, bilder, värdbaserade agenter eller
finjusteringsövningar. Ingen lokal övning med vision, MoE eller verktygskörning
validerades i den här diagnostiken.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) är en plattformsoberoende accelerator för inferens och träning inom maskininlärning. ONNX Runtime for Generative AI (GENAI) är ett kraftfullt verktyg som hjälper dig att köra generativa AI-modeller effektivt på olika plattformar. 

## Vad är ONNX Runtime?
ONNX Runtime är ett projekt med öppen källkod som möjliggör inferens med hög prestanda för maskininlärningsmodeller. Det stöder modeller i formatet Open Neural Network Exchange (ONNX) , som är en standard för att representera maskininlärningsmodeller. Inferens med ONNX Runtime kan ge snabbare kundupplevelser och lägre kostnader, och stöder modeller från ramverk för djupinlärning som PyTorch och TensorFlow/Keras samt traditionella maskininlärningsbibliotek som scikit-learn, LightGBM, XGBoost med flera. ONNX Runtime är kompatibelt med olika typer av maskinvara, drivrutiner och operativsystem och ger optimal prestanda genom att använda maskinvaruacceleratorer där det är lämpligt, tillsammans med grafoptimeringar och transformeringar.

## Vad är generativ AI?
Generativ AI syftar på AI-system som kan skapa nytt innehåll, till exempel text, bilder eller musik, utifrån de data de har tränats på. Exempel är språkmodeller som GPT-3 och bildgenereringsmodeller som Stable Diffusion. Biblioteket ONNX Runtime for GenAI tillhandahåller den generativa AI-loopen för ONNX-modeller, inklusive inferens med ONNX Runtime, logitbearbetning, sökning och sampling samt hantering av KV-cache.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI utökar ONNX Runtimes funktioner så att det stöder generativa AI-modeller. Här är några viktiga funktioner:

- **Brett plattformsstöd:** Det fungerar på flera plattformar, däribland Windows, Linux, macOS, Android och iOS.
- **Modellstöd:** Det stöder många populära generativa AI-modeller, till exempel LLaMA, GPT-Neo, BLOOM med flera.
- **Prestandaoptimering:** Det innehåller optimeringar för olika maskinvaruacceleratorer, till exempel NVIDIA-GPU:er, AMD-GPU:er med flera2.
- **Enkel användning:** Det tillhandahåller API:er för enkel integrering i applikationer och gör det möjligt att generera text, bilder och annat innehåll med minimal kod
- Användare kan anropa en högnivåfunktion för generering() eller köra varje modelliteration i en loop och generera en token i taget, med möjlighet att uppdatera genereringsparametrarna inuti loopen.
- ONNX Runtime stöder även girig/strålsökning och TopP- och TopK-sampling för att generera tokensekvenser, samt inbyggd logitbearbetning som repetitionsstraff. Du kan också enkelt lägga till anpassad poängsättning.

## Kom igång
Följ de här stegen för att komma igång med ONNX Runtime for GENAI:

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

Utöver referensmetoderna ONNX Runtime, Ollama och Foundry Local kan vi även skapa referenser för kvantiserade modeller utifrån de modellreferensmetoder som olika tillverkare tillhandahåller, till exempel Apples MLX-ramverk med Apple Metal, Qualcomm QNN med NPU och Intel OpenVINO med CPU/och GPU med mera. Du hittar även mer innehåll i [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Mer

Vi har gått igenom grunderna i Phi-3/3.5-familjen, men för att lära oss mer om SLM behöver vi ytterligare kunskap. Du hittar svaren i Phi-3 Cookbook. Besök följande sida om du vill lära dig mer: [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->