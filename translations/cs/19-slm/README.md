# Úvod do malých jazykových modelů generativní AI pro začátečníky
Generativní AI je fascinující oblast umělé inteligence, která se zaměřuje na vytváření systémů schopných generovat nový obsah. Tento obsah může sahat od textu a obrázků přes hudbu až po celá virtuální prostředí. Jednou z nejzajímavějších aplikací generativní AI je oblast jazykových modelů.

## Co jsou malé jazykové modely?

Malý jazykový model (SLM) představuje zmenšenou variantu velkého jazykového modelu (LLM), která využívá mnoho architektonických principů a technik LLM, přičemž má výrazně nižší výpočetní nároky. 

SLM jsou podmnožinou jazykových modelů navržených ke generování textu podobného lidskému. Na rozdíl od svých větších protějšků, jako je GPT-4, jsou SLM kompaktnější a efektivnější, což z nich činí ideální volbu pro aplikace s omezenými výpočetními zdroji. I přes svou menší velikost stále dokážou plnit různé úkoly. SLM se obvykle vytvářejí kompresí nebo destilací LLM, přičemž cílem je zachovat podstatnou část funkčnosti a jazykových schopností původního modelu. Toto zmenšení modelu snižuje celkovou složitost, díky čemuž jsou SLM efektivnější z hlediska využití paměti i výpočetních požadavků. Navzdory těmto optimalizacím mohou SLM stále plnit širokou škálu úloh zpracování přirozeného jazyka (NLP):

- Generování textu: Tvorba souvislých vět nebo odstavců, které jsou relevantní vzhledem ke kontextu.
- Dokončování textu: Předvídání a dokončování vět na základě zadaného promptu.
- Překlad: Převod textu z jednoho jazyka do jiného.
- Shrnutí: Zkrácení dlouhých textů do kratších a srozumitelnějších shrnutí.

Ačkoli jsou v porovnání s jejich většími protějšky spojeny s určitými kompromisy ve výkonu nebo hloubce porozumění. 

## Jak malé jazykové modely fungují?
SLM se trénují na obrovském množství textových dat. Během trénování se učí vzorce a struktury jazyka, což jim umožňuje generovat text, který je gramaticky správný a vhodný vzhledem ke kontextu. Proces trénování zahrnuje:

- Shromažďování dat: Získávání rozsáhlých datových sad textů z různých zdrojů.
- Předzpracování: Čištění a organizaci dat, aby byla vhodná pro trénování.
- Trénování: Využití algoritmů strojového učení k tomu, aby se model naučil rozumět textu a generovat ho.
- Doladění: Úpravu modelu za účelem zlepšení jeho výkonu při konkrétních úlohách.

Vývoj SLM odpovídá rostoucí potřebě modelů, které lze nasadit v prostředích s omezenými zdroji, například v mobilních zařízeních nebo na platformách edge computingu, kde mohou být plnohodnotné LLM kvůli svým vysokým nárokům na zdroje nepraktické. Díky zaměření na efektivitu vyvažují SLM výkon a dostupnost, což umožňuje jejich širší uplatnění v různých oblastech.

![slm](../../../translated_images/cs/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Cíle výuky

V této lekci chceme představit poznatky o SLM a propojit je s Microsoft Phi-3, abychom se naučili různé scénáře použití v textovém obsahu, oblasti vidění a MoE.

Na konci této lekce byste měli být schopni odpovědět na následující otázky:

- Co je SLM?
- Jaký je rozdíl mezi SLM a LLM?
- Co je řada Microsoft Phi-3/3.5?
- Jak spouštět inferenci s řadou Microsoft Phi-3/3.5?

Připraveni? Pusťme se do toho.

## Rozdíly mezi velkými jazykovými modely (LLM) a malými jazykovými modely (SLM)

LLM i SLM vycházejí ze základních principů pravděpodobnostního strojového učení a používají podobné přístupy k návrhu architektury, metodám trénování, procesům generování dat i technikám vyhodnocování modelů. Tyto dva typy modelů se však liší v několika klíčových aspektech.

## Aplikace malých jazykových modelů

SLM mají širokou škálu využití, včetně:

- Chatboti: Poskytování zákaznické podpory a komunikace s uživateli konverzačním způsobem.
- Tvorba obsahu: Pomoc autorům při generování nápadů nebo dokonce při tvorbě celých článků.
- Vzdělávání: Pomoc studentům s písemnými úkoly nebo učením nových jazyků.
- Přístupnost: Tvorba nástrojů pro osoby se zdravotním postižením, například systémů převodu textu na řeč.

**Velikost**
  
Zásadní rozdíl mezi LLM a SLM spočívá ve velikosti modelů. LLM, jako je ChatGPT (GPT-4), mohou obsahovat odhadem 1,76 bilionu parametrů, zatímco open source SLM, jako je Mistral 7B, jsou navrženy s výrazně menším počtem parametrů – přibližně 7 miliardami. Tento rozdíl je způsoben především odlišnou architekturou modelů a procesy trénování. ChatGPT například používá mechanismus self-attention v rámci architektury encoder-decoder, zatímco Mistral 7B používá pozornost s posuvným oknem, která umožňuje efektivnější trénování v modelu založeném pouze na dekodéru. Tyto architektonické rozdíly mají zásadní dopad na složitost a výkon těchto modelů.

**Porozumění**

SLM jsou obvykle optimalizovány pro výkon v konkrétních oblastech, díky čemuž jsou vysoce specializované, ale jejich schopnost poskytovat široké kontextové porozumění napříč více obory znalostí může být omezená. Naproti tomu LLM se snaží napodobovat lidskou inteligenci na komplexnější úrovni. LLM jsou trénovány na rozsáhlých a rozmanitých datových sadách a jsou navrženy tak, aby dobře fungovaly v různých oblastech, čímž nabízejí větší všestrannost a přizpůsobivost. Proto se LLM lépe hodí pro širší škálu navazujících úloh, jako je zpracování přirozeného jazyka a programování.

**Výpočetní nároky**

Trénování a nasazení LLM jsou procesy náročné na zdroje, které často vyžadují značnou výpočetní infrastrukturu včetně rozsáhlých clusterů GPU. Například trénování modelu, jako je ChatGPT, od začátku může vyžadovat tisíce GPU po delší dobu. Naproti tomu SLM s menším počtem parametrů jsou z hlediska výpočetních zdrojů dostupnější. Modely jako Mistral 7B lze trénovat a spouštět na místních počítačích se středně výkonnými GPU, i když samotné trénování stále vyžaduje několik hodin a více GPU.

**Zkreslení**

Zkreslení je u LLM známým problémem, který vyplývá především z povahy trénovacích dat. Tyto modely často spoléhají na nezpracovaná, veřejně dostupná data z internetu, která mohou některé skupiny nedostatečně zastupovat nebo zkreslovat, obsahovat chybné označení nebo odrážet jazykové předsudky ovlivněné nářečím, geografickými odlišnostmi a gramatickými pravidly. Složitost architektur LLM navíc může zkreslení neúmyslně zhoršit, pokud není odhaleno pečlivým doladěním. SLM jsou naproti tomu trénovány na omezenějších, oborově specifických datových sadách, a proto jsou vůči takovému zkreslení ze své podstaty méně náchylné, i když vůči němu nejsou imunní.

**Inference**

Menší velikost SLM jim poskytuje značnou výhodu v rychlosti inference a umožňuje jim efektivně generovat výstupy na místním hardwaru bez nutnosti rozsáhlého paralelního zpracování. LLM naproti tomu kvůli své velikosti a složitosti často vyžadují značné paralelní výpočetní zdroje, aby dosáhly přijatelné rychlosti inference. Přítomnost více souběžných uživatelů dále zpomaluje odezvu LLM, zejména při rozsáhlém nasazení.

Stručně řečeno, ačkoli LLM i SLM vycházejí ze základů strojového učení, výrazně se liší velikostí modelu, požadavky na zdroje, kontextovým porozuměním, náchylností ke zkreslení a rychlostí inference. Tyto rozdíly odrážejí jejich vhodnost pro různá použití: LLM jsou všestrannější, ale náročnější na zdroje, zatímco SLM nabízejí vyšší efektivitu v konkrétních oblastech a nižší výpočetní nároky.

***Poznámka: V této lekci si SLM představíme na příkladu Microsoft Phi-3 / 3.5.***

## Představení řady Phi-3 / Phi-3.5

Řada Phi-3 / 3.5 je určena především pro scénáře použití v oblasti textu, vidění a agentů (MoE):

### Phi-3 / 3.5 Instruct

Především pro generování textu, dokončování konverzací a extrakci informací z obsahu atd.

**Phi-3-mini**

Jazykový model s 3,8 miliardy parametrů je dostupný na Microsoft Foundry, Hugging Face a Ollama. Modely Phi-3 výrazně překonávají jazykové modely stejné i větší velikosti v klíčových benchmarcích (viz níže uvedené výsledky benchmarků; vyšší hodnoty jsou lepší). Phi-3-mini překonává modely, které jsou dvakrát větší, zatímco Phi-3-small a Phi-3-medium překonávají větší modely včetně GPT-3.5.

**Phi-3-small & medium**

Phi-3-small se 7 miliardami parametrů překonává GPT-3.5T v řadě jazykových, logických, programátorských a matematických benchmarků.

Phi-3-medium se 14 miliardami parametrů v tomto trendu pokračuje a překonává Gemini 1.0 Pro.

**Phi-3.5-mini**

Můžeme ho považovat za vylepšenou verzi Phi-3-mini. Počet parametrů zůstává stejný, ale model lépe podporuje více jazyků (podporuje více než 20 jazyků: arabštinu, čínštinu, češtinu, dánštinu, nizozemštinu, angličtinu, finštinu, francouzštinu, němčinu, hebrejštinu, maďarštinu, italštinu, japonštinu, korejštinu, norštinu, polštinu, portugalštinu, ruštinu, španělštinu, švédštinu, thajštinu, turečtinu a ukrajinštinu) ​​a nabízí lepší podporu dlouhého kontextu.

Phi-3.5-mini se 3,8 miliardy parametrů překonává jazykové modely stejné velikosti a výkonnostně se vyrovná modelům, které jsou dvakrát větší.

### Phi-3 / 3.5 Vision

Model Instruct řady Phi-3/3.5 můžeme chápat jako schopnost Phi rozumět, zatímco Vision dává Phi oči, aby mohlo rozumět světu.


**Phi-3-Vision**

Phi-3-vision s pouhými 4,2 miliardy parametrů v tomto trendu pokračuje a v úlohách obecného vizuálního uvažování, OCR a porozumění tabulkám a diagramům překonává větší modely, jako jsou Claude-3 Haiku a Gemini 1.0 Pro V.


**Phi-3.5-Vision**

Phi-3.5-Vision je také vylepšením Phi-3-Vision a přidává podporu více obrázků. Můžete ho chápat jako vylepšení ve vidění: dokáže nejen vidět obrázky, ale i videa.

Phi-3.5-vision překonává větší modely, jako jsou Claude-3.5 Sonnet a Gemini 1.5 Flash, v úlohách OCR a porozumění tabulkám a grafům a ve výkonnosti se jim vyrovná v úlohách obecného vizuálního uvažování. Podporuje vstup více snímků, tedy uvažování nad několika vstupními obrázky


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** umožňuje předtrénovat modely s mnohem nižšími výpočetními nároky, což znamená, že se při stejném výpočetním rozpočtu jako u hustého modelu může výrazně zvětšit model nebo datová sada. Zejména by model MoE měl během předtrénování dosáhnout stejné kvality jako jeho hustý protějšek mnohem rychleji.

Phi-3.5-MoE se skládá ze 16 expertních modulů po 3,8 miliardy parametrů. Phi-3.5-MoE s pouhými 6,6 miliardy aktivních parametrů dosahuje podobné úrovně uvažování, jazykového porozumění a matematiky jako mnohem větší modely

Model z řady Phi-3/3.5 můžeme používat podle různých scénářů. Na rozdíl od LLM lze Phi-3/3.5-mini nebo Phi-3/3.5-Vision nasadit na okrajových zařízeních.


## Jak používat modely řady Phi-3/3.5

Chceme používat Phi-3/3.5 v různých scénářích. Dále si ukážeme použití Phi-3/3.5 v různých scénářích.

![phi3](../../../translated_images/cs/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inference prostřednictvím cloudových API

**Modely Microsoft Foundry**

> **Poznámka:** GitHub Models byl vyřazen na konci července 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) je jeho přímou náhradou.

> **Poznámka:** Celá řada Phi-3/3.5 (varianty Instruct, Vision a MoE) byla dne 2025-08-30 vyřazena z katalogu Microsoft Foundry Models. Místo toho použijte `Phi-4` (Instruct) nebo `Phi-4-mini-instruct` — níže uvedené příklady s Phi-3/3.5 nadále fungují prostřednictvím Hugging Face, Ollama, ONNX Runtime a NVIDIA NIM.

Microsoft Foundry Models nyní nabízí nástupnické modely Phi-4. Při práci s příklady cloudových API použijte místo vyřazených modelů Phi-3/3.5 model `Phi-4` nebo `Phi-4-mini-instruct`.

- Ukázka: Porovnání výsledků modelů Phi-3-mini a Phi-3.5-mini v čínských scénářích

![phi3](../../../translated_images/cs/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/cs/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Pokud chcete v cloudu používat modely vidění (multimodální modely), použijte místo vyřazených modelů Phi-3/3.5 Vision aktuálně dostupný model `Phi-4-multimodal-instruct` prostřednictvím Microsoft Foundry; pro textové úlohy použijte `Phi-4` nebo `Phi-4-mini-instruct`. Model Phi-3.5 MoE byl z Microsoft Foundry vyřazen, takže pokud s ním chcete experimentovat, použijte některou z dalších možností popsaných v této lekci (například Hugging Face). Pokud vás to zajímá, přečtěte si Phi Cookbook, kde se dozvíte, jak volat modely Phi prostřednictvím Microsoft Foundry [Klikněte na tento odkaz](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Kromě cloudového katalogu Microsoft Foundry Models můžete k provádění souvisejících volání použít také [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst). Prostřednictvím NVIDIA NIM můžete provádět volání API řady Phi-3/3.5. NVIDIA NIM (NVIDIA Inference Microservices) je sada akcelerovaných inferenčních mikroslužeb navržených tak, aby vývojářům pomohly efektivně nasazovat modely AI v různých prostředích včetně cloudů, datových center a pracovních stanic.

Zde jsou některé klíčové funkce NVIDIA NIM:

- **Snadné nasazení:** NIM umožňuje nasazovat modely AI jediným příkazem, což usnadňuje jejich integraci do stávajících pracovních postupů.
- **Optimalizovaný výkon:** Využívá předem optimalizované inferenční enginy NVIDIA, například TensorRT a TensorRT-LLM, které zajišťují nízkou latenci a vysokou propustnost.
- **Škálovatelnost:** NIM podporuje automatické škálování v Kubernetes, což mu umožňuje efektivně zvládat různou zátěž.
- **Zabezpečení a kontrola:** Organizace si mohou zachovat kontrolu nad svými daty a aplikacemi tím, že budou mikroslužby NIM hostovat samy ve vlastní spravované infrastruktuře.
- **Standardní rozhraní API:** NIM poskytuje rozhraní API podle oborových standardů, což usnadňuje vytváření a integraci aplikací AI, jako jsou chatboti, asistenti AI a další.

NIM je součástí NVIDIA AI Enterprise, jejímž cílem je zjednodušit nasazování a provozování modelů AI a zajistit jejich efektivní běh na GPU NVIDIA.

- Ukázka: Použití NVIDIA NIM k volání Phi-3.5-Vision-API  [[Klikněte na tento odkaz](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Lokální spuštění Phi-3/3.5
Inference v souvislosti s Phi-3 nebo jakýmkoli jazykovým modelem, jako je GPT-3, označuje proces generování odpovědí nebo předpovědí na základě vstupu, který model obdrží. Když modelu Phi-3 zadáte výzvu nebo otázku, pomocí naučené neuronové sítě odvodí nejpravděpodobnější a nejrelevantnější odpověď tím, že analyzuje vzory a souvislosti v datech, na nichž byl trénován.

**Hugging Face Transformer**
Hugging Face Transformers je výkonná knihovna určená pro zpracování přirozeného jazyka (NLP) a další úlohy strojového učení. Zde je několik důležitých informací:

1. **Předtrénované modely**: Nabízí tisíce předtrénovaných modelů, které lze použít pro různé úlohy, jako je klasifikace textu, rozpoznávání pojmenovaných entit, zodpovídání otázek, sumarizace, překlad a generování textu.

2. **Vzájemná kompatibilita frameworků**: Knihovna podporuje několik frameworků pro hluboké učení, včetně PyTorch, TensorFlow a JAX. Díky tomu můžete model trénovat v jednom frameworku a používat ho v jiném.

3. **Multimodální funkce**: Kromě NLP podporuje Hugging Face Transformers také úlohy počítačového vidění (např. klasifikaci obrázků a detekci objektů) a zpracování zvuku (např. rozpoznávání řeči a klasifikaci zvuku).

4. **Snadné použití**: Knihovna nabízí rozhraní API a nástroje pro snadné stahování a dolaďování modelů, takže je přístupná začátečníkům i odborníkům.

5. **Komunita a zdroje**: Hugging Face má živou komunitu a rozsáhlou dokumentaci, výukové materiály a průvodce, které uživatelům pomáhají začít a co nejlépe knihovnu využít.
[oficiální dokumentace](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) nebo jejich [úložiště GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Toto je nejčastěji používaná metoda, ale vyžaduje také akceleraci GPU. Scénáře, jako je Vision a MoE, totiž vyžadují velké množství výpočtů, které by na CPU probíhaly velmi pomalu, pokud by modely nebyly kvantizované.


- Ukázka: Použití Transformer k volání Phi-3.5-Instruct [Klikněte na tento odkaz](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Ukázka: Použití Transformer k volání Phi-3.5-Vision [Klikněte na tento odkaz](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Ukázka: Použití Transformer k volání Phi-3.5-MoE [Klikněte na tento odkaz](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) je platforma navržená tak, aby usnadnila lokální spouštění velkých jazykových modelů (LLM) na vašem počítači. Podporuje různé modely, například Llama 3.1, Phi 3, Mistral a Gemma 2. Platforma tento proces zjednodušuje tím, že váhy modelu, konfiguraci a data sdružuje do jediného balíčku, takže uživatelé mohou snadněji přizpůsobovat a vytvářet vlastní modely. Ollama je dostupná pro macOS, Linux a Windows. Je to skvělý nástroj, pokud chcete experimentovat s LLM nebo je nasazovat bez závislosti na cloudových službách. Ollama je nejpřímočařejší způsob; stačí spustit následující příkaz.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) je offline běhové prostředí společnosti Microsoft určené ke spouštění modelů, jako je Phi, přímo ve vašem zařízení a na vašem hardwaru – bez předplatného Azure, klíče API nebo síťového připojení. Automaticky vybere nejlepší dostupný poskytovatel výpočtů (NPU, GPU nebo CPU) a zpřístupní koncový bod kompatibilní s OpenAI, takže stávající kód `openai`/Azure AI Inference SDK ho může používat s minimálními úpravami. Začněte podle [dokumentace Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Nebo použijte SDK přímo v Pythonu:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) je multiplatformní akcelerátor pro inferenci a trénování modelů strojového učení. ONNX Runtime for Generative AI (GENAI) je výkonný nástroj, který vám pomáhá efektivně spouštět modely generativní AI na různých platformách.

## Co je ONNX Runtime?
ONNX Runtime je open-source projekt, který umožňuje vysoce výkonnou inferenci modelů strojového učení. Podporuje modely ve formátu Open Neural Network Exchange (ONNX), což je standard pro reprezentaci modelů strojového učení. ONNX Runtime může zrychlit uživatelské prostředí a snížit náklady; podporuje modely z frameworků pro hluboké učení, jako jsou PyTorch a TensorFlow/Keras, i z klasických knihoven strojového učení, jako jsou scikit-learn, LightGBM, XGBoost atd. ONNX Runtime je kompatibilní s různým hardwarem, ovladači a operačními systémy a poskytuje optimální výkon využíváním hardwarových akcelerátorů tam, kde jsou k dispozici, spolu s optimalizacemi a transformacemi grafů.

## Co je generativní AI?
Generativní AI označuje systémy AI, které dokážou na základě dat, na nichž byly trénovány, vytvářet nový obsah, například text, obrázky nebo hudbu. Příkladem jsou jazykové modely jako GPT-3 a modely pro generování obrázků, jako je Stable Diffusion. Knihovna ONNX Runtime for GenAI poskytuje generativní smyčku AI pro modely ONNX, včetně inference pomocí ONNX Runtime, zpracování logits, vyhledávání a vzorkování a správy mezipaměti KV.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI rozšiřuje možnosti ONNX Runtime o podporu modelů generativní AI. Zde jsou některé z jeho klíčových funkcí:

- **Široká podpora platforem:** Funguje na různých platformách, včetně Windows, Linuxu, macOS, Androidu a iOS.
- **Podpora modelů:** Podporuje mnoho oblíbených modelů generativní AI, například LLaMA, GPT-Neo, BLOOM a další.
- **Optimalizace výkonu:** Obsahuje optimalizace pro různé hardwarové akcelerátory, jako jsou GPU NVIDIA, GPU AMD a další2.
- **Snadné použití:** Poskytuje rozhraní API pro snadnou integraci do aplikací, díky nimž můžete s minimálním množstvím kódu generovat text, obrázky a další obsah
- Uživatelé mohou volat vysokoúrovňovou metodu generate() nebo spouštět jednotlivé iterace modelu ve smyčce, generovat vždy jeden token a případně v rámci smyčky aktualizovat parametry generování.
- ONNX Runtime také podporuje vyhledávání greedy/beam a vzorkování TopP a TopK pro generování sekvencí tokenů a vestavěné zpracování logits, například penalizace opakování. Můžete také snadno přidat vlastní hodnocení.

## Začínáme
Chcete-li začít s ONNX Runtime for GENAI, postupujte takto:

### Instalace ONNX Runtime:
```Python
pip install onnxruntime
```
### Instalace rozšíření Generative AI:
```Python
pip install onnxruntime-genai
```

### Spuštění modelu: Zde je jednoduchý příklad v Pythonu:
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
### Ukázka: Použití ONNX Runtime GenAI k volání Phi-3.5-Vision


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


**Další možnosti**

Kromě referenčních metod ONNX Runtime, Ollama a Foundry Local můžeme také připravit referenční implementace kvantizovaných modelů na základě referenčních metod pro modely, které poskytují různí výrobci. Například framework Apple MLX s Apple Metal, Qualcomm QNN s NPU, Intel OpenVINO s CPU/GPU atd. Další informace najdete v [kuchařce Phi-3](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Další informace

Naučili jsme se základy rodiny Phi-3/3.5, ale k dalšímu poznávání SLM potřebujeme více znalostí. Odpovědi najdete v kuchařce Phi-3. Chcete-li se dozvědět více, navštivte [kuchařku Phi-3](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->