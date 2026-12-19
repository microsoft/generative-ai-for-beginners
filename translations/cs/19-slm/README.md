# Úvod do malých jazykových modelů pro generativní AI pro začátečníky
Generativní AI je fascinující oblast umělé inteligence zaměřená na tvorbu systémů schopných vytvářet nový obsah. Tento obsah může zahrnovat texty a obrázky, ale také hudbu nebo dokonce celá virtuální prostředí. Jednou z nejzajímavějších aplikací generativní AI jsou jazykové modely.

## Co jsou malé jazykové modely?

Malý jazykový model (SLM) představuje zmenšenou variantu velkého jazykového modelu (LLM), která využívá mnoho architektonických principů a technik modelů LLM, přičemž vyžaduje výrazně méně výpočetních prostředků. 

SLM jsou podmnožinou jazykových modelů určených ke generování textu podobného lidskému. Na rozdíl od svých větších protějšků, jako je GPT-4, jsou SLM kompaktnější a efektivnější, takže se hodí pro aplikace s omezenými výpočetními prostředky. I přes svou menší velikost dokážou plnit řadu úloh. SLM se obvykle vytvářejí kompresí nebo destilací modelů LLM, přičemž cílem je zachovat podstatnou část funkcí a jazykových schopností původního modelu. Zmenšení modelu snižuje jeho celkovou složitost, a tím zvyšuje efektivitu z hlediska využití paměti i výpočetních nároků. I přes tyto optimalizace dokážou SLM stále zvládat širokou škálu úloh zpracování přirozeného jazyka (NLP) úlohy:

- Generování textu: Tvorba souvislých vět nebo odstavců, které odpovídají kontextu.
- Dokončování textu: Předvídání a dokončování vět na základě zadaného pokynu.
- Překlad: Převod textu z jednoho jazyka do druhého.
- Shrnutí: Zkracování dlouhých textů do stručnějších a přehlednějších shrnutí.

To vše však může znamenat určité kompromisy ve výkonu nebo hloubce porozumění v porovnání s většími modely. 

## Jak malé jazykové modely fungují?
SLM se trénují na rozsáhlých souborech textových dat. Během trénování se učí jazykové vzorce a struktury, což jim umožňuje vytvářet text, který je gramaticky správný a vhodný vzhledem ke kontextu. Trénování zahrnuje:

- Shromažďování dat: Získávání rozsáhlých textových datových sad z různých zdrojů.
- Předzpracování: Čištění a uspořádání dat, aby byla vhodná k trénování.
- Trénování: Použití algoritmů strojového učení k naučení modelu porozumět textu a generovat jej.
- Doladění: Úprava modelu za účelem zlepšení jeho výkonu při konkrétních úlohách.

Vývoj SLM odpovídá rostoucí potřebě modelů, které lze nasadit v prostředích s omezenými prostředky, například v mobilních zařízeních nebo na platformách edge computingu, kde mohou být plnohodnotné modely LLM kvůli vysokým nárokům na prostředky nepraktické. SLM se zaměřují na efektivitu a vyvažují výkon a dostupnost, čímž umožňují širší uplatnění v různých oblastech.

![slm](../../../translated_images/cs/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Cíle výuky

V této lekci vám chceme představit znalosti o SLM a propojit je s Microsoft Phi-3, abyste se seznámili s různými scénáři práce s textovým obsahem, obrazem a MoE.

Na konci této lekce byste měli být schopni odpovědět na následující otázky:

- Co je SLM?
- Jaký je rozdíl mezi SLM a LLM?
- Co je řada Microsoft Phi-3/3.5?
- Jak spouštět inferenci s řadou Microsoft Phi-3/3.5?

Připraveni? Pojďme začít. Níže uvedená srovnání Phi-3/3.5 zůstávají součástí výukových cílů této lekce.
Diagnostika textu pomocí Foundry Local [diagnostika textu pomocí Foundry Local](#foundry-local-text-diagnostic)
kontroluje samostatný model Phi uložený v mezipaměti; nenahrazuje úlohy zaměřené na obraz ani na
směs expertů.

## Rozdíly mezi velkými jazykovými modely (LLM) a malými jazykovými modely (SLM)

Modely LLM i SLM vycházejí ze základních principů pravděpodobnostního strojového učení a uplatňují podobné přístupy při návrhu architektury, metodách trénování, procesech generování dat i technikách vyhodnocování modelů. Tyto dva typy modelů se však liší v několika zásadních ohledech.

## Využití malých jazykových modelů

SLM mají široké možnosti využití, například:

- Chatboti: Poskytování zákaznické podpory a konverzační komunikace s uživateli.
- Tvorba obsahu: Pomoc autorům při hledání nápadů nebo dokonce při psaní celých článků.
- Vzdělávání: Pomoc studentům s písemnými úkoly nebo s učením nových jazyků.
- Přístupnost: Tvorba nástrojů pro osoby se zdravotním postižením, například systémů převodu textu na řeč.

**Velikost**
  
Zásadní rozdíl mezi LLM a SLM spočívá ve velikosti modelů. Modely LLM, například ChatGPT (GPT-4), mohou podle odhadů obsahovat 1,76 bilionu parametrů, zatímco modely SLM s otevřeným zdrojovým kódem, jako je Mistral 7B, jsou navrženy s výrazně menším počtem parametrů – přibližně 7 miliardami. Tento rozdíl je způsoben především odlišnostmi v architektuře modelů a procesech trénování. ChatGPT například využívá mechanismus self-attention v rámci architektury encoder-decoder, zatímco Mistral 7B používá pozornost s posuvným oknem, která umožňuje efektivnější trénování v modelu typu decoder-only. Tyto architektonické rozdíly mají zásadní vliv na složitost a výkon modelů.

**Porozumění**

SLM jsou obvykle optimalizovány pro výkon v konkrétních oblastech, díky čemuž jsou vysoce specializované, ale jejich schopnost poskytovat široké kontextové porozumění napříč různými obory může být omezená. Naproti tomu LLM se snaží napodobit lidskou inteligenci v komplexnějším měřítku. Trénují se na rozsáhlých a rozmanitých datových sadách a jsou navrženy tak, aby dobře fungovaly v různých oblastech, a nabízejí tak větší všestrannost a přizpůsobivost. LLM se proto lépe hodí pro širší škálu navazujících úloh, jako je zpracování přirozeného jazyka a programování.

**Výpočetní prostředky**

Trénování a nasazení LLM jsou procesy náročné na prostředky a často vyžadují značnou výpočetní infrastrukturu včetně rozsáhlých clusterů GPU. Například trénování modelu, jako je ChatGPT, od základu může vyžadovat tisíce GPU po dlouhou dobu. SLM mají díky menšímu počtu parametrů dostupnější výpočetní nároky. Modely jako Mistral 7B lze trénovat a spouštět na místních počítačích s běžně výkonnými GPU, i když samotné trénování stále vyžaduje několik hodin práce na více GPU.

**Zaujatost**

Zaujatost je u LLM známým problémem, který souvisí především s povahou trénovacích dat. Tyto modely často využívají neupravená, veřejně dostupná data z internetu, v nichž mohou být některé skupiny nedostatečně nebo nesprávně zastoupeny, mohou obsahovat chybné označení nebo odrážet jazykové předsudky ovlivněné nářečími, zeměpisnými odlišnostmi a gramatickými pravidly. Složitost architektur LLM navíc může zaujatost neúmyslně zesilovat, a pokud model není pečlivě doladěn, může to zůstat bez povšimnutí. SLM se naproti tomu trénují na užších, pro konkrétní oblast určených datových sadách, a proto jsou k takové zaujatosti ze své podstaty méně náchylné, nejsou vůči ní však zcela imunní.

**Inference**

Menší velikost SLM jim poskytuje značnou výhodu v rychlosti inference a umožňuje jim efektivně generovat výstupy na místním hardwaru bez nutnosti rozsáhlého paralelního zpracování. LLM naopak kvůli své velikosti a složitosti často potřebují značné paralelní výpočetní prostředky, aby dosáhly přijatelné rychlosti inference. Při současném přístupu více uživatelů se navíc odezva LLM dále zpomaluje, zejména při rozsáhlém nasazení.

Shrnuto, LLM i SLM mají společný základ ve strojovém učení, ale výrazně se liší velikostí modelu, nároky na prostředky, kontextovým porozuměním, náchylností k zaujatosti a rychlostí inference. Tyto rozdíly určují jejich vhodnost pro různé případy použití: LLM jsou všestrannější, ale náročnější na prostředky, zatímco SLM nabízejí efektivitu zaměřenou na konkrétní oblast a nižší výpočetní nároky.

***Poznámka: V této lekci představíme SLM na příkladu Microsoft Phi-3 / 3.5.***

## Představení Phi-3 / řady Phi-3.5

Řada Phi-3 / 3.5 je zaměřena především na text, obraz a scénáře využití agentů (MoE) :

### Phi-3 / 3.5 Instruct

Především pro generování textu, dokončování konverzací, extrakci informací z obsahu a další úlohy.

**Phi-3-mini**

Jazykový model s 3,8B parametry byl nabízen v Microsoft Foundry a distribuován prostřednictvím Hugging Face a Ollama. Nabídka hostovaná společností Microsoft je nyní ukončena; dostupnost vah ke stažení a místních běhových prostředí je třeba ověřit samostatně. Modely Phi-3 výrazně překonávají jazykové modely stejné i větší velikosti v klíčových srovnávacích testech (viz čísla ve srovnávacích testech níže; vyšší hodnoty jsou lepší). Phi-3-mini překonává modely dvojnásobné velikosti, zatímco Phi-3-small a Phi-3-medium překonávají větší modely včetně GPT-3.5.

**Phi-3-small a medium**

Phi-3-small se 7B parametry překonává GPT-3.5T v řadě jazykových, logických, programátorských a matematických srovnávacích testů.

Model Phi-3-medium se 14B parametry v tomto trendu pokračuje a překonává Gemini 1.0 Pro.

**Phi-3.5-mini**

Můžeme jej považovat za vylepšenou verzi Phi-3-mini. Počet parametrů zůstává stejný, ale zlepšila se podpora více jazyků (podpora více než 20 jazyků: arabštiny, čínštiny, češtiny, dánštiny, nizozemštiny, angličtiny, finštiny, francouzštiny, němčiny, hebrejštiny, maďarštiny, italštiny, japonštiny, korejštiny, norštiny, polštiny, portugalštiny, ruštiny, španělštiny, švédštiny, thajštiny, turečtiny a ukrajinštiny) a přibyla také lepší podpora dlouhého kontextu.

Phi-3.5-mini s 3,8B parametry překonává jazykové modely stejné velikosti a dosahuje srovnatelné úrovně jako modely dvojnásobné velikosti.

### Phi-3 / 3.5 Vision

Model Instruct řady Phi-3/3.5 můžeme chápat jako schopnost Phi porozumět; Vision pak Phi poskytuje oči, kterými může porozumět světu.


**Phi-3-Vision**

Phi-3-vision se pouhými 4,2B parametry pokračuje v tomto trendu a při obecných úlohách vizuálního uvažování, OCR a porozumění tabulkám a diagramům překonává větší modely, jako jsou Claude-3 Haiku a Gemini 1.0 Pro V.


**Phi-3.5-Vision**

Phi-3.5-Vision je také vylepšením Phi-3-Vision a přidává podporu více obrázků. Můžete si ji představit jako zdokonalení vizuálních schopností: model dokáže nejen vidět obrázky, ale také videa.

Phi-3.5-vision překonává větší modely, jako jsou Claude-3.5 Sonnet a Gemini 1.5 Flash, v úlohách OCR a porozumění tabulkám a grafům a v úlohách obecného vizuálního uvažování dosahuje srovnatelných výsledků. Podporuje vstup s více snímky, tedy uvažování nad několika vstupními obrázky.


### Phi-3.5-MoE

***Směs expertů(MoE)*** umožňuje předtrénovat modely s mnohem menším výpočetním výkonem, takže při stejném rozpočtu na výpočty jako u hustého modelu můžete výrazně zvětšit model nebo datovou sadu. Model MoE by měl zejména během předtrénování dosáhnout stejné kvality jako jeho hustý protějšek podstatně rychleji.

Phi-3.5-MoE obsahuje 16 expertních modulů po 3,8B. Phi-3.5-MoE dosahuje s pouhými 6,6B aktivními parametry podobné úrovně uvažování, jazykového porozumění a matematiky jako mnohem větší modely.

Modely řady Phi-3/3.5 můžeme používat podle různých scénářů. Na rozdíl od LLM lze Phi-3/3.5-mini nebo Phi-3/3.5-Vision nasadit na edge zařízeních.


## Jak používat modely/řady Phi-3.5

Chceme používat Phi-3/3.5 v různých scénářích. Dále použijeme Phi-3/3.5 v různých scénářích.

![phi3](../../../translated_images/cs/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inference prostřednictvím cloudových API

**Modely Microsoft Foundry**

> **Poznámka:** Služba GitHub Models byla na konci července 2026 ukončena. [Modely Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) jsou její přímou náhradou.

> **Překážka životního cyklu (ověřeno 11. prosince 2026):** Hostované nabídky Phi-3/3.5 byly z Microsoft Foundry vyřazeny. Hostované nástupnické modely Phi-4 budou vyřazeny **17. ledna 2027**, a nesplňují tak termín kontroly kurzu: **11. června 2027** . Nezřizujte je jako náhradu na šest měsíců. Viz [přehled životního cyklu poskytovatele](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Následující srovnání zachycují původní výukové scénáře, nikoli aktuální doporučení pro
nasazení. Stažitelné váhy, místní běhová prostředí a hosting třetích stran mají samostatné
licence a zásady podpory; žádná z těchto možností není certifikována datem ukončení
nabídky hostované společností Microsoft.

- Ukázka: Porovnání účinků Phi-3-mini a Phi-3.5-mini ve scénářích v čínštině

![phi3](../../../translated_images/cs/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/cs/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Cloudové úlohy s textem, obrazem a MoE zůstávají blokované, dokud nebude ověřena podporovaná cesta hostingu Phi
pro požadované období výuky. Model určený pouze pro text
nemůže nahradit obrazový model a inference hustého modelu nepředvádí
MoE. Kuchařka [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
poskytuje informace o implementaci, ale u jejích příkladů je také třeba provést výše uvedené kontroly životního cyklu
a schopností.


**NVIDIA NIM**

Kromě katalogu cloudových modelů Microsoft Foundry můžete k provádění [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) souvisejících volání použít také NVIDIA NIM. Můžete navštívit NVIDIA NIM a provádět volání API pro řadu Phi-3/3.5. NVIDIA NIM (NVIDIA Inference Microservices) je sada akcelerovaných mikroslužeb pro inferenci, které vývojářům pomáhají efektivně nasazovat modely AI v různých prostředích, včetně cloudů, datových center a pracovních stanic.

Zde jsou některé klíčové funkce NVIDIA NIM:

- **Snadné nasazení:** NIM umožňuje nasazovat modely AI jediným příkazem, takže je lze snadno začlenit do stávajících pracovních postupů.
- **Optimalizovaný výkon:** Využívá předem optimalizované inferenční enginy NVIDIA, například TensorRT a TensorRT-LLM, které zajišťují nízkou latenci a vysokou propustnost.
- **Škálovatelnost:** NIM podporuje automatické škálování v Kubernetes, díky čemuž dokáže efektivně zpracovávat různě velkou zátěž.
- **Zabezpečení a kontrola:** Organizace mohou mít svá data a aplikace pod kontrolou tím, že budou mikroslužby NIM provozovat samy na vlastní spravované infrastruktuře.
- **Standardní rozhraní API:** NIM poskytuje rozhraní API odpovídající průmyslovým standardům, což usnadňuje vytváření a integraci aplikací AI, jako jsou chatboti, asistenti AI a další.

NIM je součástí NVIDIA AI Enterprise, jejímž cílem je zjednodušit nasazování a provozování modelů AI a zajistit jejich efektivní běh na GPU NVIDIA.

- Ukázka: Použití NVIDIA NIM k volání Phi-3.5-Vision-API  [[Klikněte na tento odkaz](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Spuštění Phi-3/3.5 lokálně
Inference v souvislosti s Phi-3 nebo jakýmkoli jazykovým modelem, například GPT-3, označuje proces generování odpovědí nebo předpovědí na základě přijatého vstupu. Když modelu Phi-3 zadáte pokyn nebo otázku, využije svou natrénovanou neuronovou síť k odvození nejpravděpodobnější a nejrelevantnější odpovědi analýzou vzorců a vztahů v datech, na kterých byl natrénován.

**Hugging Face Transformers**
Hugging Face Transformers je výkonná knihovna určená pro zpracování přirozeného jazyka (NLP) a další úlohy strojového učení. Zde je několik jejích klíčových vlastností:

1. **Předtrénované modely**: Poskytuje tisíce předtrénovaných modelů, které lze použít k různým úlohám, jako je klasifikace textu, rozpoznávání pojmenovaných entit, zodpovídání otázek, sumarizace, překlad a generování textu.

2. **Kompatibilita frameworků**: Knihovna podporuje několik frameworků pro hluboké učení, včetně PyTorch, TensorFlow a JAX. Díky tomu můžete model natrénovat v jednom frameworku a použít ho v jiném.

3. **Multimodální možnosti**: Kromě NLP podporuje Hugging Face Transformers také úlohy počítačového vidění (např. klasifikaci obrázků a detekci objektů) a zpracování zvuku (např. rozpoznávání řeči a klasifikaci zvuku).

4. **Snadné použití**: Knihovna nabízí rozhraní API a nástroje pro snadné stahování a dolaďování modelů, takže je přístupná začátečníkům i odborníkům.

5. **Komunita a zdroje**: Hugging Face má aktivní komunitu a rozsáhlou dokumentaci, výukové materiály a průvodce, které uživatelům pomohou začít a využít knihovnu naplno.
[oficiální dokumentaci](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) nebo jejich [úložiště GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Toto je nejběžněji používaný způsob, vyžaduje však také akceleraci GPU. Scénáře, jako jsou Vision a MoE, totiž vyžadují velké množství výpočtů, které by na CPU bez kvantizace probíhaly velmi pomalu.


- Ukázka: Použití Transformeru k volání Phi-3.5-Instruct [Klikněte na tento odkaz](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Ukázka: Použití Transformeru k volání Phi-3.5-Vision [Klikněte na tento odkaz](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Ukázka: Použití Transformeru k volání Phi-3.5-MoE [Klikněte na tento odkaz](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) je platforma navržená tak, aby usnadnila spouštění velkých jazykových modelů (LLM) lokálně na vašem zařízení. Podporuje různé modely, mimo jiné Llama 3.1, Phi 3, Mistral a Gemma 2. Platforma celý proces zjednodušuje tím, že váhy modelu, konfiguraci a data sdružuje do jediného balíčku, takže si uživatelé mohou snadněji přizpůsobovat a vytvářet vlastní modely. Ollama je dostupná pro macOS, Linux a Windows. Je to skvělý nástroj, pokud chcete experimentovat s LLM nebo je nasazovat bez závislosti na cloudových službách. Ollama je nejpřímější cesta: stačí spustit následující příkaz.


```bash

ollama run phi3.5

```

### Textová diagnostika Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) provádí
inference na vašem vlastním hardwaru, bez cloudového předplatného nebo klíče API modelu.
Počáteční instalace, stahování modelů a stahování poskytovatelů provádění vyžadují
připojení k síti a dostatek místa na disku. Poskytovatel **provádění** je
součást běhového prostředí, která spouští model na CPU, GPU nebo NPU.

Tato volitelná diagnostika byla ověřena pomocí CLI **0.14.0** a uložené varianty CPU
varianty **`Phi-4-mini-instruct-generic-cpu:5`**. Požadavky z CLI i sady OpenAI SDK
vrátily text. Rozhraní [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
a [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
jsou ve verzi Preview: jejich dokumentace umožňuje provádět neohlášené změny, které mohou narušit kompatibilitu.
**Šestiměsíční období podpory není ověřeno.** Považujte to za aktuální textovou
diagnostiku, nikoli za dokončení této lekce nebo náhradu cloudových cvičení.

Nainstalujte běhové prostředí podle [průvodce nastavením Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Následující kroky proveďte na svém počítači, nikoli v prostředí Codespaces nebo v kontejneru
pro vývojáře. V CLI 0.14.0 zkontrolujte stávající server a vybraný model:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Pokud neběží žádný server, spusťte jej pomocí `foundry server start`. Pokud vybraný model není uložen v mezipaměti, nejprve si ověřte jeho licenci, velikost ke stažení a podporovaný hardware. Stahování je samostatná výslovná operace:
není uložen v mezipaměti, nejprve si ověřte jeho licenci, velikost ke stažení a podporovaný
hardware. Stahování je samostatná výslovná operace:

```shell
foundry model download phi-4-mini
```

Jakmile je model uložen v mezipaměti, zkuste jeden krátký požadavek. Tím ověříte generování, nikoli přesnost modelu ani dobu jeho podpory:
modelu ani dobu jeho podpory:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Dále použijte prostředí Pythonu z kurzu s nainstalovaným balíčkem `openai` balíčkem.
V kořenovém adresáři úložiště spusťte [diagnostický skript Pythonu](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Skript načte aktuální adresu loopback serveru a skutečné ID modelu
vybraného v CLI. Nestahuje model, nespouští server ani nepoužívá cloudové
přihlašovací údaje. Port se může mezi spuštěními změnit, proto nekopírujte starou adresu.
Pokud vybraný model není uložen v mezipaměti nebo server není připraven, skript skončí s
vysvětlením.

Foundry Local zde používá `/v1/chat/completions` místní, nikoli cloudovou
`/openai/v1/responses` cestu. Zástupný klíč je vyžadován pouze rozhraním klienta OpenAI; nejde o tajný údaj Azure. Samotná změna koncového bodu
nedokáže přenést práci s historií Responses, vkládáními, obrázky, hostovanými agenty ani cvičeními na dolaďování modelů z kurzu. V této diagnostice nebylo
ověřeno žádné místní cvičení s viděním, MoE ani spouštěním nástrojů.
ověřeno žádné místní cvičení s viděním, MoE ani spouštěním nástrojů.
v této diagnostice.

**ONNX Runtime pro GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) je multiplatformní akcelerátor pro inferenci a trénování modelů strojového učení. ONNX Runtime pro generativní AI (GENAI) je výkonný nástroj, který vám pomůže efektivně spouštět modely generativní AI na různých platformách. 

## Co je ONNX Runtime?
ONNX Runtime je projekt s otevřeným zdrojovým kódem, který umožňuje vysoce výkonnou inferenci modelů strojového učení. Podporuje modely ve formátu Open Neural Network Exchange (ONNX) formátu, který je standardem pro reprezentaci modelů strojového učení. Inference v ONNX Runtime může přispět k rychlejšímu prostředí pro zákazníky a nižším nákladům. Podporuje modely z frameworků pro hluboké učení, jako jsou PyTorch a TensorFlow,/Keras, i z klasických knihoven strojového učení, jako jsou scikit-learn, LightGBM, XGBoost atd. ONNX Runtime je kompatibilní s různým hardwarem, ovladači a operačními systémy a zajišťuje optimální výkon díky využití hardwarových akcelerátorů, jsou-li k dispozici, a také optimalizacím a transformacím grafů.

## Co je generativní AI?
Generativní AI označuje systémy AI, které dokážou vytvářet nový obsah, například text, obrázky nebo hudbu, na základě dat, na kterých byly natrénovány. Patří sem například jazykové modely jako GPT-3 a modely pro generování obrázků, jako je Stable Diffusion. Knihovna ONNX Runtime for GenAI poskytuje generativní smyčku pro modely ONNX, včetně inference pomocí ONNX Runtime, zpracování logits, vyhledávání a vzorkování a správy mezipaměti KV.

## ONNX Runtime pro GENAI
ONNX Runtime pro GENAI rozšiřuje možnosti ONNX Runtime o podporu modelů generativní AI. Zde jsou některé klíčové funkce:

- **Široká podpora platforem:** Funguje na různých platformách, včetně Windows, Linuxu, macOS, Androidu a iOS.
- **Podpora modelů:** Podporuje mnoho oblíbených modelů generativní AI, například LLaMA, GPT-Neo, BLOOM a další.
- **Optimalizace výkonu:** Obsahuje optimalizace pro různé hardwarové akcelerátory, například GPU NVIDIA, GPU AMD a další2.
- **Snadné použití:** Poskytuje rozhraní API pro snadnou integraci do aplikací, která umožňují generovat text, obrázky a další obsah s minimem kódu
- Uživatelé mohou volat vysokoúrovňovou metodu generate() nebo spouštět každou iteraci modelu ve smyčce, generovat vždy jeden token a případně v průběhu smyčky aktualizovat parametry generování.
- ONNX Runtime podporuje také greedy/vyhledávání beam search a vzorkování TopP a TopK pro generování sekvencí tokenů i vestavěné zpracování logits, například penalizaci opakování. Můžete také snadno přidat vlastní skórování.

## Začínáme
Začít s ONNX Runtime pro GENAI můžete podle následujících kroků:

### Nainstalujte ONNX Runtime:
```Python
pip install onnxruntime
```
### Nainstalujte rozšíření pro generativní AI:
```Python
pip install onnxruntime-genai
```

### Spusťte model: Zde je jednoduchý příklad v Pythonu:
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


**Ostatní**

Kromě referenčních metod ONNX Runtime, Ollama a Foundry Local můžeme také vytvořit referenční implementaci kvantizovaných modelů na základě referenčních metod poskytovaných různými výrobci. Například framework Apple MLX s Apple Metal, Qualcomm QNN s NPU nebo Intel OpenVINO s CPU/GPU atd. Další informace najdete také v [kuchařce Phi-3](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Další informace

Seznámili jsme se se základy rodiny Phi-3/3.5, ale k tomu, abychom se dozvěděli více o SLM, potřebujeme další znalosti. Odpovědi najdete v kuchařce Phi-3. Pokud se chcete dozvědět více, navštivte [kuchařku Phi-3](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->