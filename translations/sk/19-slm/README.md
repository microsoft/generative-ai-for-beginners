# Úvod do malých jazykových modelov pre generatívnu AI pre začiatočníkov
Generatívna AI je fascinujúca oblasť umelej inteligencie, ktorá sa zameriava na vytváranie systémov schopných generovať nový obsah. Tento obsah môže byť text, obrázky, hudba, a dokonca celé virtuálne prostredia. Jednou z najzaujímavejších aplikácií generatívnej AI sú jazykové modely.

## Čo sú malé jazykové modely?

Malý jazykový model (SLM) predstavuje zmenšenú variantu veľkého jazykového modelu (LLM), ktorý využíva mnoho architektonických princípov a techník väčších modelov, pričom má výrazne nižšiu výpočtovú náročnosť.

SLM sú podmnožinou jazykových modelov navrhnutých na generovanie textu podobného ľudskému. Na rozdiel od ich väčších prototypov, ako je GPT-4, sú SLM kompaktnejšie a efektívnejšie, čo ich robí ideálnymi pre aplikácie s obmedzenými výpočtovými zdrojmi. Napriek malej veľkosti dokážu vykonávať rôzne úlohy. Zvyčajne sa SLM vytvárajú kompresiou alebo destiláciou LLM, pričom sa snažia zachovať podstatnú časť pôvodných funkcií a jazykových schopností modelu. Táto redukcia veľkosti modelu znižuje celkovú zložitosť, čím robí SLM efektívnejšími v použití pamäte aj výpočtových požiadaviek. Napriek týmto optimalizáciám môžu SLM vykonávať širokú škálu úloh spracovania prirodzeného jazyka (NLP):

- Generovanie textu: Vytváranie zrozumiteľných a kontextuálne relevantných viet alebo odstavcov.
- Dokončenie textu: Predpovedanie a dopĺňanie viet na základe zadanej podnetu.
- Preklad: Prevod textu z jedného jazyka do druhého.
- Zhrnutie: Skracovanie dlhých textov do kratších, ľahšie stráviteľných súhrnov.

Hoci s určitými kompromismi vo výkonnosti alebo hĺbke porozumenia v porovnaní s väčšími modelmi.

## Ako malé jazykové modely fungujú?
SLM sa trénujú na obrovských množstvách textových dát. Počas tréningu sa učia vzory a štruktúry jazyka, čo im umožňuje generovať text, ktorý je gramaticky správny a kontextuálne vhodný. Tréningový proces zahŕňa:

- Zber dát: Zhromažďovanie veľkých datasetov textu z rôznych zdrojov.
- Predspracovanie: Čistenie a organizovanie dát, aby boli vhodné na tréning.
- Tréning: Použitie algoritmov strojového učenia na naučenie modelu rozumieť a generovať text.
- Doladenie: Úprava modelu pre zlepšenie jeho výkonu na špecifických úlohách.

Vývoj SLM korešponduje so zvyšujúcou sa potrebou modelov nasaditeľných v prostrediach s obmedzenými zdrojmi, ako sú mobilné zariadenia alebo edge computing platformy, kde by plnohodnotné LLM nemuseli byť praktické kvôli ich veľkej náročnosti na zdroje. SLM sa zameriavajú na efektívnosť, čím vyvažujú výkon a dostupnosť a umožňujú širšie uplatnenie v rôznych oblastiach.

![slm](../../../translated_images/sk/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Ciele učenia

V tejto lekcii chceme predstaviť vedomosti o SLM a spojiť ich s Microsoft Phi-3, aby sme sa naučili rôzne scenáre v textovom obsahu, vizuálnej oblasti a MoE.

Na konci tejto lekcie by ste mali vedieť odpovedať na nasledujúce otázky:

- Čo je SLM?
- Aký je rozdiel medzi SLM a LLM?
- Čo je Microsoft Phi-3/3.5 rodina?
- Ako spustiť inferenciu s Microsoft Phi-3/3.5 rodinou?

Pripravení? Poďme na to.

## Rozdiely medzi veľkými jazykovými modelmi (LLM) a malými jazykovými modelmi (SLM)

Oba modely, LLM aj SLM, sú postavené na základných princípoch pravdepodobnostného strojového učenia, používajú podobné prístupy v architektúre, metodológiách tréningu, procesoch generovania dát a hodnotenia modelov. Avšak, niekoľko kľúčových faktorov tieto dva typy modelov odlišuje.

## Aplikácie malých jazykových modelov

SLM majú široké spektrum aplikácií, vrátane:

- Chatboti: Poskytovanie zákazníckej podpory a interakcia s užívateľmi v konverzačnej forme.
- Tvorba obsahu: Pomoc spisovateľom generovaním nápadov alebo dokonca písaním celých článkov.
- Vzdelávanie: Pomoc študentom pri písaní úloh alebo učení sa nových jazykov.
- Prístupnosť: Vytváranie nástrojov pre osoby so zdravotným postihnutím, ako sú systémy text-na-reč.

**Veľkosť**
  
Hlavný rozdiel medzi LLM a SLM spočíva v mierke modelov. LLM, ako ChatGPT (GPT-4), môže obsahovať približne 1,76 bilióna parametrov, zatiaľ čo open-source SLM, ako Mistral 7B, obsahujú výrazne menej parametrov - približne 7 miliárd. Tento rozdiel je spôsobený najmä rozdielmi v architektúre a tréningových procesoch. Napríklad ChatGPT používa mechanizmus self-attention v rámci encoder-decoder architektúry, zatiaľ čo Mistral 7B využíva sliding window attention, čo umožňuje efektívnejší tréning v rámci decoder-only modelu. Táto architektonická odlišnosť má zásadný vplyv na zložitosť a výkon týchto modelov.

**Porozumenie**

SLM sú typicky optimalizované pre výkon v špecifických oblastiach, čo ich robí vysoko špecializovanými, ale potenciálne obmedzenými v schopnosti poskytovať široké kontextuálne porozumenie naprieč viacerými oblasťami poznania. Naproti tomu LLM sa snažia simulovať ľudskú inteligenciu na komplexnejšej úrovni. Trénované na obrovských, rozmanitých datasetoch sú navrhnuté tak, aby dobre fungovali v rôznych oblastiach, ponúkajú väčšiu všestrannosť a prispôsobivosť. Preto sú LLM vhodnejšie pre širší rozsah následných úloh, ako je spracovanie prirodzeného jazyka alebo programovanie.

**Výpočty**

Tréning a nasadenie LLM sú náročné na zdroje, často vyžadujú rozsiahlu výpočtovú infraštruktúru vrátane veľkých klastrov GPU. Napríklad tréning modelu ako ChatGPT od základu môže potrebovať tisíce GPU počas dlhých období. Naopak, SLM, vzhľadom na svoj menší počet parametrov, sú dostupnejšie z hľadiska výpočtových zdrojov. Modely ako Mistral 7B sa dajú trénovať a prevádzkovať na miestnych strojoch s mierne výkonnými GPU, hoci samotný tréning stále vyžaduje niekoľko hodín na viacerých GPU.

**Bias**

Bias je známy problém v LLM, primárne kvôli povahy tréningových dát. Tieto modely často využívajú surové, verejne dostupné dáta z internetu, ktoré môžu nedostatočne alebo nesprávne reprezentovať určité skupiny, zavádzať chybné označenia alebo odrážať jazykové predsudky ovplyvnené dialektmi, geografickými odchýlkami a gramatickými pravidlami. Okrem toho komplexnosť architektúry LLM môže neúmyselne zhoršiť bias, ktorý bez dôkladného doladenia môže zostať nepovšimnutý. Na druhej strane, SLM, trénované na obmedzených, doménovo špecifických datasetoch, sú inherentne menej náchylné na tieto predsudky, hoci nie sú imúnne.

**Inferencia**

Zmenšená veľkosť SLM im poskytuje značnú výhodu z hľadiska rýchlosti inferencie, čo im umožňuje efektívne generovať výstupy na lokálnom hardvéri bez potreby rozsiahleho paralelného spracovania. Naopak, LLM kvôli svojej veľkosti a komplexnosti často vyžadujú významné paralelné výpočtové zdroje, aby dosiahli prijateľné časy inferencie. Prítomnosť viacerých súbežných užívateľov ešte viac spomaľuje reakčné časy LLM, najmä pri nasadení vo väčšom rozsahu.

Stručne povedané, hoci LLM aj SLM sú založené na rovnakých princípoch strojového učenia, významne sa líšia veľkosťou modelu, požiadavkami na zdroje, kontextuálnym porozumením, náchylnosťou na predsudky a rýchlosťou inferencie. Tieto rozdiely odrážajú ich vhodnosť pre rôzne použitia, pričom LLM sú univerzálnejšie, ale náročné na zdroje, a SLM ponúkajú efektívnosť špecifickú pre danú doménu s nižšími výpočtovými nárokmi.

***Poznámka: V tejto lekcii predstavíme SLM na príklade Microsoft Phi-3 / 3.5.***

## Predstavenie rodiny Phi-3 / Phi-3.5

Rodina Phi-3 / 3.5 sa zameriava hlavne na textové, vizuálne a Agent (MoE) aplikačné scénare:

### Phi-3 / 3.5 Instruct

Hlavne pre generovanie textu, dokončenie chatov a extrakciu obsahu informácií a pod.

**Phi-3-mini**

Jazykový model s 3,8 miliardami parametrov je dostupný na Microsoft Foundry, Hugging Face a Ollama. Modely Phi-3 výrazne prekonávajú jazykové modely rovnakej alebo väčšej veľkosti v kľúčových benchmarkoch (pozri čísla benchmarkov nižšie, vyššie čísla sú lepšie). Phi-3-mini prekonáva modely dvojnásobnej veľkosti, zatiaľ čo Phi-3-small a Phi-3-medium prekonávajú väčšie modely, vrátane GPT-3.5.

**Phi-3-small a medium**

S iba 7 miliardami parametrov Phi-3-small prekonáva GPT-3.5T v rôznych benchmarkoch pre jazyk, uvažovanie, kódovanie a matematiku.

Phi-3-medium s 14 miliardami parametrov pokračuje v tomto trende a prekonáva Gemini 1.0 Pro.

**Phi-3.5-mini**

Môžeme ho považovať za vylepšenú verziu Phi-3-mini. Parametre ostávajú nezmenené, ale zlepšuje schopnosť podporovať viacero jazykov (podpora viac než 20 jazykov: arabčina, čínština, čeština, dánčina, holandčina, angličtina, fínčina, francúzština, nemčina, hebrejčina, maďarčina, taliančina, japončina, kórejčina, norčina, poľština, portugalčina, ruština, španielčina, švédčina, thajčina, turečtina, ukrajinčina) a pridáva silnejšiu podporu pre dlhý kontext.

Phi-3.5-mini s 3,8 miliardami parametrov prekonáva jazykové modely rovnakej veľkosti a je porovnateľný s modelmi dvojnásobnej veľkosti.

### Phi-3 / 3.5 Vision

Môžeme model Instruct Phi-3/3.5 považovať za schopnosť Phi rozumieť a Vision je to, čo dáva Phi oči na pochopenie sveta.


**Phi-3-Vision**

Phi-3-vision s iba 4,2 miliardami parametrov pokračuje v tomto trende a prekonáva väčšie modely, ako sú Claude-3 Haiku a Gemini 1.0 Pro V v úlohách všeobecného vizuálneho uvažovania, OCR a porozumenia tabuliek a diagramov.


**Phi-3.5-Vision**

Phi-3.5-Vision je tiež vylepšená verzia Phi-3-Vision, pridávajúca podporu viacerých obrázkov. Môžete to brať ako zlepšenie vo videní – nie len dokáže vidieť obrázky, ale aj videá.

Phi-3.5-vision prekonáva väčšie modely ako Claude-3.5 Sonnet a Gemini 1.5 Flash v úlohách OCR, porozumení tabuliek a grafov a dosahuje podobné výsledky v úlohách všeobecného vizuálneho uvažovania. Podporuje vstup viacerých snímok, teda vykonáva uvažovanie nad viacerými vstupnými obrázkami.


### Phi-3.5-MoE

***Mixture of Experts (MoE)*** umožňuje, aby sa modely predtrénovali s oveľa menším výpočtovým zaťažením, čo znamená, že môžete výrazne zväčšiť veľkosť modelu alebo datasetu so zachovaním rovnakého výpočtového rozpočtu ako hustý model. Konkrétne, MoE model by mal dosiahnuť rovnakú kvalitu ako jeho hustý náprotivok omnoho rýchlejšie počas predtrénovania.

Phi-3.5-MoE obsahuje 16x3,8B expertných modulov. Phi-3.5-MoE s iba 6,6 miliardami aktívnych parametrov dosahuje podobnú úroveň uvažovania, porozumenia jazyka a matematiky ako oveľa väčšie modely.

Modely z rodiny Phi-3/3.5 môžeme používať podľa rôznych scenárov. Na rozdiel od LLM môžete nasadiť Phi-3/3.5-mini alebo Phi-3/3.5-Vision na edge zariadeniach.


## Ako používať modely rodiny Phi-3/3.5

Chceme používať Phi-3/3.5 v rôznych scenároch. Ďalej použijeme Phi-3/3.5 podľa rôznych scenárov.

![phi3](../../../translated_images/sk/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferencia cez cloudové API

**Microsoft Foundry Models**

> **Poznámka:** GitHub Models bol ukončený na konci júla 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) je priamou náhradou.

> **Poznámka:** Celá rodina Phi-3/3.5 (Instruct, Vision a MoE verzie) bola ukončená v katalógu Microsoft Foundry Models ku dňu 30.08.2025. Miesto toho použite tam `Phi-4` (Instruct) alebo `Phi-4-mini-instruct` — príklady Phi-3/3.5 nižšie však stále fungujú cez Hugging Face, Ollama, ONNX Runtime a NVIDIA NIM.

Microsoft Foundry Models teraz poskytuje nástupcov Phi-4. Používajte `Phi-4` alebo `Phi-4-mini-instruct` namiesto ukončených modelov Phi-3/3.5 pri používaní príkladov cloudových API.

- Demo: Porovnanie efektov Phi-3-mini a Phi-3.5-mini v čínskych scenároch

![phi3](../../../translated_images/sk/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/sk/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Ak chcete používať vizuálne (multimodálne) modely v cloude, použite aktuálne dostupné `Phi-4-multimodal-instruct` cez Microsoft Foundry namiesto ukončených modelov Phi-3/3.5 Vision; pre textové úlohy používajte `Phi-4` alebo `Phi-4-mini-instruct`. Model Phi-3.5 MoE bol z Microsoft Foundry ukončený, takže ak ho chcete skúšať, použite iné možnosti popísané v tejto lekcii (napríklad Hugging Face). Ak máte záujem, môžete si prečítať Phi Cookbook, ako volať Phi modely cez Microsoft Foundry [Kliknite na tento odkaz](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Okrem cloudového katalógu Microsoft Foundry Models môžete tiež použiť [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) na dokončenie súvisiacich volaní. Navštívte NVIDIA NIM pre vykonanie API volaní pre rodinu Phi-3/3.5. NVIDIA NIM (NVIDIA Inference Microservices) je súbor zrýchlených mikroslužieb pre inferenciu navrhnutých na efektívne nasadenie AI modelov v rôznych prostrediach, vrátane cloudov, dátových centier a pracovných staníc.

Tu sú niektoré kľúčové funkcie NVIDIA NIM:

- **Jednoduchosť nasadenia:** NIM umožňuje nasadenie AI modelov jedným príkazom, čo zjednodušuje integráciu do existujúcich pracovných postupov.
- **Optimalizovaný výkon:** Využíva predoptimalizované inference engine od NVIDIA, ako sú TensorRT a TensorRT-LLM, aby zabezpečil nízku latenciu a vysokú priepustnosť.
- **Škálovateľnosť:** NIM podporuje autoskalovanie na Kubernetes, čo mu umožňuje efektívne zvládať rôzne pracovné záťaže.
- **Bezpečnosť a kontrola:** Organizácie môžu udržiavať kontrolu nad svojimi údajmi a aplikáciami tým, že si samostatne hosťujú NIM mikroslužby na vlastnej spravovanej infraštruktúre.
- **Štandardné API:** NIM poskytuje priemyselné štandardné API, ktoré uľahčujú tvorbu a integráciu AI aplikácií, ako sú chatboty, AI asistenti a ďalšie.

NIM je súčasťou NVIDIA AI Enterprise, ktorý má za cieľ zjednodušiť nasadenie a prevádzkovanie AI modelov, zabezpečiť ich efektívny beh na GPU od NVIDIA.

- Demo: Použitie NVIDIA NIM na volanie Phi-3.5-Vision-API [[Kliknite na tento odkaz](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Spustenie Phi-3/3.5 lokálne
Inferencia v súvislosti s Phi-3, alebo akýmkoľvek jazykovým modelom ako GPT-3, znamená proces generovania odpovedí alebo predpovedí na základe prijatého vstupu. Keď poskytnete prompt alebo otázku Phi-3, používa svoj trénovaný neurónový model na odvodenie najpravdepodobnejšej a relevantnej odpovede analýzou vzorov a vzťahov v dátach, na ktorých bol trénovaný.

**Hugging Face Transformer**
Hugging Face Transformers je výkonná knižnica určená na spracovanie prirodzeného jazyka (NLP) a ďalšie úlohy strojového učenia. Tu sú niektoré kľúčové body:

1. **Predtrénované modely:** Poskytuje tisíce predtrénovaných modelov, ktoré je možné použiť na rôzne úlohy, ako sú klasifikácia textu, rozpoznávanie pomenovaných entít, odpovedanie na otázky, zhrnutie, preklad a generovanie textu.

2. **Interoperabilita rámcov:** Knižnica podporuje viaceré frameworky hlbokého učenia, vrátane PyTorch, TensorFlow a JAX. To umožňuje trénovať model v jednom frameworku a používať ho v inom.

3. **Multimodálne schopnosti:** Okrem NLP podporuje Hugging Face Transformers aj úlohy v oblasti počítačového videnia (napr. klasifikácia obrazov, detekcia objektov) a spracovania zvuku (napr. rozpoznávanie reči, klasifikácia zvuku).

4. **Jednoduchosť použitia:** Knižnica ponúka API a nástroje na jednoduché sťahovanie a doladenie modelov, čo ju robí prístupnou pre začiatočníkov aj odborníkov.

5. **Komunita a zdroje:** Hugging Face má živú komunitu a rozsiahlu dokumentáciu, tutoriály a návody, ktoré pomáhajú používateľom začať a maximálne využiť knižnicu.
[oficiálna dokumentácia](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) alebo ich [GitHub repozitár](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Toto je najbežnejšie používaná metóda, ale vyžaduje tiež GPU akceleráciu. Scenáre ako Vision a MoE totiž vyžadujú veľa výpočtov, ktoré budú na CPU veľmi pomalé, ak nie sú kvantizované.


- Demo: Použitie Transformer na volanie Phi-3.5-Instruct [Kliknite na tento odkaz](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Použitie Transformer na volanie Phi-3.5-Vision [Kliknite na tento odkaz](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Použitie Transformer na volanie Phi-3.5-MoE [Kliknite na tento odkaz](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) je platforma navrhnutá na jednoduchšie spúšťanie veľkých jazykových modelov (LLM) lokálne na vašom zariadení. Podporuje rôzne modely, ako sú Llama 3.1, Phi 3, Mistral a Gemma 2, medzi inými. Platforma zjednodušuje proces tým, že kombinuje váhy modelu, konfiguráciu a dáta do jedného balíka, čo uľahčuje používateľom prispôsobovať a vytvárať vlastné modely. Ollama je dostupná pre macOS, Linux a Windows. Je to skvelý nástroj, ak chcete experimentovať s LLM alebo ich nasadiť bez nutnosti spoliehať sa na cloudové služby. Ollama je najpriamejšia cesta, stačí spustiť nasledujúci príkaz.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) je offline runtime na zariadení od Microsoftu na spúšťanie modelov ako Phi výhradne na vašom vlastnom hardvéri – nie je potrebné predplatné Azure, API kľúč ani sieťové pripojenie. Automaticky zvolí najlepší dostupný vykonávací provider (NPU, GPU alebo CPU) a poskytuje OpenAI-kompatibilný endpoint, takže existujúci kód `openai`/Azure AI Inference SDK môže naň smerovať s minimálnymi zmenami. Viac informácií nájdete v [Foundry Local dokumentácii](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Alebo použite SDK priamo v Pythone:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime pre GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) je multiplatformový akcelerátor pre inferenciu a trénovanie strojového učenia. ONNX Runtime pre Generatívnu AI (GENAI) je výkonný nástroj, ktorý vám pomáha efektívne spúšťať generatívne AI modely na rôznych platformách.

## Čo je ONNX Runtime?
ONNX Runtime je open-source projekt umožňujúci vysoko výkonnú inferenciu modelov strojového učenia. Podporuje modely vo formáte Open Neural Network Exchange (ONNX), ktorý je štandardom pre reprezentáciu ML modelov. Inferenciu pomocou ONNX Runtime môžu umožniť rýchlejšie zákaznícke skúsenosti a nižšie náklady, podporuje modely z frameworkov ako PyTorch a TensorFlow/Keras, ako aj klasické ML knižnice ako scikit-learn, LightGBM, XGBoost a pod. ONNX Runtime je kompatibilný s rôznym hardvérom, ovládačmi a operačnými systémami a poskytuje optimálny výkon vďaka využitiu hardvérových akcelerátorov, ako aj optimalizáciám a transformáciám grafu.

## Čo je Generatívna AI?
Generatívna AI označuje systémy AI, ktoré dokážu generovať nový obsah, ako sú text, obrázky alebo hudba, na základe dát, na ktorých boli trénované. Príklady zahŕňajú jazykové modely ako GPT-3 a modely generovania obrázkov ako Stable Diffusion. Knižnica ONNX Runtime pre GenAI poskytuje generatívnu AI slučku pre ONNX modely, vrátane inference pomocou ONNX Runtime, spracovania logitov, vyhľadávania a vzorkovania, ako aj správy cache kľúč-hodnota.

## ONNX Runtime pre GENAI
ONNX Runtime pre GENAI rozširuje schopnosti ONNX Runtime na podporu generatívnych AI modelov. Tu sú niektoré kľúčové vlastnosti:

- **Široká podpora platforiem:** Funguje na rôznych platformách, vrátane Windows, Linux, macOS, Android a iOS.
- **Podpora modelov:** Podporuje mnoho populárnych generatívnych AI modelov, ako sú LLaMA, GPT-Neo, BLOOM a ďalšie.
- **Optimalizácia výkonu:** Obsahuje optimalizácie pre rôzne hardvérové akcelerátory ako NVIDIA GPU, AMD GPU a ďalšie2.
- **Jednoduchosť použitia:** Poskytuje API na jednoduchú integráciu do aplikácií, čo umožňuje generovať text, obrázky a iný obsah s minimálnym kódom.
- Používatelia môžu volať vysokú úroveň metódy generate(), alebo spúšťať každú iteráciu modelu v cykle, generujúc jednu token naraz, a voliteľne meniť parametre generovania počas cyklu.
- ONNX Runtime tiež podporuje greedy/beam search a vzorkovanie TopP, TopK na generovanie sekvencií tokenov a vstavané spracovanie logitov ako penalizácie opakovania. Ľahko môžete pridať aj vlastné hodnotenia.

## Začíname
Ak chcete začať používať ONNX Runtime pre GENAI, môžete postupovať podľa týchto krokov:

### Inštalácia ONNX Runtime:
```Python
pip install onnxruntime
```
### Inštalácia generatívnych AI rozšírení:
```Python
pip install onnxruntime-genai
```

### Spustenie modelu: Tu je jednoduchý príklad v Pythone:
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
### Demo: Použitie ONNX Runtime GenAI na volanie Phi-3.5-Vision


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


**Ostatné**

Okrem ONNX Runtime, Ollama a Foundry Local referenčných metód môžeme taktiež doplniť referenciu kvantitatívnych modelov založených na referenčných metódach modelov poskytovaných rôznymi výrobcami. Napríklad Apple MLX framework s Apple Metal, Qualcomm QNN s NPU, Intel OpenVINO s CPU/GPU a pod. Viac obsahu nájdete v [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Viac

Naučili sme sa základy rodiny Phi-3/3.5, ale na získanie väčších znalostí o SLM potrebujeme viac vedomostí. Odpovede nájdete v Phi-3 Cookbook. Ak chcete vedieť viac, navštívte prosím [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->