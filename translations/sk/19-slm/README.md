# Úvod do malých jazykových modelov pre generatívnu umelú inteligenciu pre začiatočníkov
Generatívna umelá inteligencia je fascinujúca oblasť umelej inteligencie, ktorá sa zameriava na vytváranie systémov schopných generovať nový obsah. Tento obsah môže siahať od textu a obrázkov až po hudbu či dokonca celé virtuálne prostredia. Jednou z najzaujímavejších aplikácií generatívnej umelej inteligencie sú jazykové modely.

## Čo sú malé jazykové modely?

Malý jazykový model (SLM) predstavuje zmenšenú verziu veľkého jazykového modelu (LLM), ktorá využíva mnohé architektonické princípy a techniky modelov LLM, no zároveň má výrazne nižšie nároky na výpočtové zdroje. 

SLM sú podmnožinou jazykových modelov navrhnutých na generovanie textu podobného ľudskému. Na rozdiel od svojich väčších náprotivkov, ako je GPT-4, sú SLM kompaktnejšie a efektívnejšie, vďaka čomu sú ideálne pre aplikácie s obmedzenými výpočtovými zdrojmi. Napriek svojej menšej veľkosti dokážu stále vykonávať rôzne úlohy. SLM sa zvyčajne vytvárajú kompresiou alebo destiláciou modelov LLM s cieľom zachovať podstatnú časť funkčnosti a jazykových schopností pôvodného modelu. Zmenšením modelu sa znižuje jeho celková zložitosť, vďaka čomu sú SLM efektívnejšie z hľadiska využitia pamäte aj výpočtových nárokov. Napriek týmto optimalizáciám dokážu SLM stále vykonávať širokú škálu úloh spracovania prirodzeného jazyka (NLP) úlohy:

- Generovanie textu: tvorba súvislých viet alebo odsekov, ktoré zodpovedajú kontextu.
- Dokončovanie textu: predpovedanie a dopĺňanie viet na základe zadaného podnetu.
- Preklad: prevod textu z jedného jazyka do druhého.
- Zhrnutie: skrátenie dlhých textov na kratšie a ľahšie stráviteľné súhrny.

Hoci v porovnaní s väčšími náprotivkami dochádza k určitým kompromisom vo výkone alebo hĺbke porozumenia. 

## Ako fungujú malé jazykové modely?
SLM sa trénujú na veľkom množstve textových údajov. Počas tréningu sa učia vzory a štruktúru jazyka, vďaka čomu dokážu generovať text, ktorý je gramaticky správny a vhodný vzhľadom na kontext. Proces tréningu zahŕňa:

- Zber údajov: zhromažďovanie rozsiahlych textových súborov z rôznych zdrojov.
- Predspracovanie: čistenie a usporiadanie údajov, aby boli vhodné na tréning.
- Tréning: využitie algoritmov strojového učenia na to, aby sa model naučil rozumieť textu a generovať ho.
- Doladenie: úprava modelu s cieľom zlepšiť jeho výkon pri konkrétnych úlohách.

Vývoj SLM zodpovedá rastúcej potrebe modelov, ktoré možno nasadiť v prostrediach s obmedzenými zdrojmi, napríklad v mobilných zariadeniach alebo na platformách edge computingu, kde môžu byť plnohodnotné modely LLM pre vysoké nároky na zdroje nepraktické. SLM sa zameriavajú na efektívnosť a vyvažujú výkon s dostupnosťou, čím umožňujú širšie využitie v rôznych oblastiach.

![slm](../../../translated_images/sk/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Ciele vzdelávania

V tejto lekcii vám chceme predstaviť poznatky o SLM a spojiť ich s modelom Microsoft Phi-3, aby sme preskúmali rôzne scenáre práce s textovým obsahom, obrazom a MoE.

Na konci tejto lekcie by ste mali vedieť odpovedať na tieto otázky:

- Čo je SLM?
- Aký je rozdiel medzi SLM a LLM?
- Čo je rodina Microsoft Phi-3/3.5?
- Ako spustiť inferenciu s rodinou Microsoft Phi-3/3.5?

Ste pripravení? Začnime. Porovnania Phi-3/3.5 uvedené nižšie zostávajú vzdelávacími
cieľmi lekcie. Textová diagnostika [Foundry Local](#foundry-local-text-diagnostic)
kontroluje samostatný model Phi uložený vo vyrovnávacej pamäti; nevykonáva cvičenia zamerané na obraz ani
na zmes expertov.

## Rozdiely medzi veľkými jazykovými modelmi (LLM) a malými jazykovými modelmi (SLM)

Modely LLM aj SLM vychádzajú zo základných princípov pravdepodobnostného strojového učenia a využívajú podobné prístupy pri návrhu architektúry, metodikách tréningu, procesoch generovania údajov aj technikách vyhodnocovania modelov. Tieto dva typy modelov sa však líšia v niekoľkých kľúčových aspektoch.

## Aplikácie malých jazykových modelov

SLM majú široké uplatnenie, napríklad:

- Chatboty: poskytovanie zákazníckej podpory a konverzačná komunikácia s používateľmi.
- Tvorba obsahu: pomoc autorom pri vytváraní nápadov alebo dokonca pri písaní celých článkov.
- Vzdelávanie: pomoc študentom s písomnými úlohami alebo pri učení sa nových jazykov.
- Prístupnosť: tvorba nástrojov pre ľudí so zdravotným postihnutím, napríklad systémov prevodu textu na reč.

**Veľkosť**
  
Základným rozdielom medzi LLM a SLM je veľkosť modelov. Modely LLM, ako napríklad ChatGPT (GPT-4), môžu obsahovať odhadom 1,76 bilióna parametrov, zatiaľ čo modely SLM s otvoreným zdrojovým kódom, ako je Mistral 7B, sú navrhnuté s podstatne menším počtom parametrov — približne 7 miliardami. Tento rozdiel je spôsobený predovšetkým odlišnosťami v architektúre modelov a procesoch ich tréningu. ChatGPT napríklad používa mechanizmus self-attention v rámci architektúry enkodéra a dekodéra, zatiaľ čo Mistral 7B využíva pozornosť s posuvným oknom, ktorá umožňuje efektívnejší tréning v modeli pozostávajúcom iba z dekodéra. Tieto architektonické rozdiely výrazne ovplyvňujú zložitosť a výkon modelov.

**Porozumenie**

SLM sa zvyčajne optimalizujú na výkon v konkrétnych oblastiach, vďaka čomu sú vysoko špecializované, no ich schopnosť poskytovať široké kontextové porozumenie naprieč viacerými oblasťami poznania môže byť obmedzená. Modely LLM sa naopak snažia simulovať ľudskú inteligenciu v širšom rozsahu. Trénujú sa na rozsiahlych a rozmanitých súboroch údajov a sú navrhnuté tak, aby dobre fungovali v rôznych oblastiach, pričom ponúkajú väčšiu všestrannosť a prispôsobivosť. Modely LLM sú preto vhodnejšie pre širšiu škálu nadväzujúcich úloh, napríklad spracovanie prirodzeného jazyka a programovanie.

**Výpočtové nároky**

Tréning a nasadenie modelov LLM si vyžadujú veľa zdrojov a často aj rozsiahlu výpočtovú infraštruktúru vrátane veľkých klastrov GPU. Tréning modelu, ako je ChatGPT, od začiatku môže napríklad vyžadovať tisíce GPU počas dlhšieho obdobia. Modely SLM majú vďaka menšiemu počtu parametrov dostupnejšie výpočtové nároky. Modely ako Mistral 7B možno trénovať a spúšťať na lokálnych počítačoch s dostatočne výkonnými GPU, hoci samotný tréning si aj tak vyžaduje niekoľko hodín na viacerých GPU.

**Skreslenie**

Skreslenie je známym problémom modelov LLM, ktorý súvisí najmä s povahou tréningových údajov. Tieto modely často využívajú nespracované a voľne dostupné údaje z internetu, v ktorých môžu byť niektoré skupiny nedostatočne zastúpené alebo nesprávne vykreslené, môžu sa v nich objaviť chybné označenia alebo jazykové skreslenia ovplyvnené nárečiami, geografickými odlišnosťami a gramatickými pravidlami. Zložitosť architektúr LLM môže skreslenie navyše neúmyselne zosilniť, pričom bez dôkladného doladenia môže zostať nepovšimnuté. SLM sa naopak trénujú na užšie vymedzených súboroch údajov špecifických pre danú oblasť, a preto sú vo svojej podstate menej náchylné na takéto skreslenia, hoci ani voči nim nie sú imúnne.

**Inferencia**

Menšia veľkosť SLM im poskytuje výraznú výhodu z hľadiska rýchlosti inferencie, pretože dokážu efektívne generovať výstupy na lokálnom hardvéri bez potreby rozsiahleho paralelného spracovania. Modely LLM naopak pre svoju veľkosť a zložitosť často vyžadujú značné paralelné výpočtové zdroje, aby dosiahli prijateľný čas inferencie. Viac súbežných používateľov navyše ešte viac spomaľuje odozvu modelov LLM, najmä pri nasadení vo veľkom rozsahu.

Zhrnuté, modely LLM aj SLM majú spoločný základ v strojovom učení, no výrazne sa líšia veľkosťou, nárokmi na zdroje, kontextovým porozumením, náchylnosťou na skreslenie a rýchlosťou inferencie. Tieto rozdiely určujú ich vhodnosť pre rôzne prípady použitia: LLM sú všestrannejšie, no náročnejšie na zdroje, zatiaľ čo SLM ponúkajú efektívnosť špecifickú pre danú oblasť a vyžadujú menej výpočtových zdrojov.

***Poznámka: V tejto lekcii predstavíme SLM na príklade modelu Microsoft Phi-3 / 3.5.***

## Predstavenie Phi-3 / rodiny Phi-3.5

Rodina Phi-3 / 3.5 sa zameriava najmä na scenáre aplikácií pre text, obraz a agentov (MoE) :

### Phi-3 / 3.5 Instruct

Predovšetkým na generovanie textu, dokončovanie konverzácií a extrakciu informácií z obsahu a podobne.

**Phi-3-mini**

Jazykový model s 3,8 miliardy parametrov bol ponúkaný v službe Microsoft Foundry a distribuovaný prostredníctvom Hugging Face a Ollama. Jeho ponuka hostovaná spoločnosťou Microsoft je teraz ukončená; dostupnosť stiahnuteľných váh a lokálnych prostredí treba overiť osobitne. Modely Phi-3 výrazne prekonávajú jazykové modely rovnakej aj väčšej veľkosti v kľúčových benchmarkoch (pozrite si nižšie uvedené výsledky benchmarkov; vyššie hodnoty sú lepšie). Phi-3-mini prekonáva modely s dvojnásobným počtom parametrov a Phi-3-small aj Phi-3-medium prekonávajú väčšie modely vrátane GPT-3.5.

**Phi-3-small a medium**

Phi-3-small so 7 miliardami parametrov prekonáva GPT-3.5T v rôznych benchmarkoch jazykových schopností, uvažovania, programovania a matematiky.

Phi-3-medium so 14 miliardami parametrov nadväzuje na tento trend a prekonáva Gemini 1.0 Pro.

**Phi-3.5-mini**

Možno ho považovať za vylepšenú verziu Phi-3-mini. Počet parametrov zostal nezmenený, no zlepšila sa podpora viacerých jazykov (podporuje viac ako 20 jazykov: arabčinu, čínštinu, češtinu, dánčinu, holandčinu, angličtinu, fínčinu, francúzštinu, nemčinu, hebrejčinu, maďarčinu, taliančinu, japončinu, kórejčinu, nórčinu, poľštinu, portugalčinu, ruštinu, španielčinu, švédčinu, thajčinu, turečtinu a ukrajinčinu) ​​a pribudla lepšia podpora dlhého kontextu.

Phi-3.5-mini s 3,8 miliardy parametrov prekonáva jazykové modely rovnakej veľkosti a dosahuje porovnateľné výsledky ako modely s dvojnásobným počtom parametrov.

### Phi-3 / 3.5 Vision

Model Instruct Phi-3/3.5 možno považovať za schopnosť modelu Phi porozumieť; Vision mu dáva oči, aby dokázal porozumieť svetu.


**Phi-3-Vision**

Phi-3-vision má len 4,2 miliardy parametrov, no nadväzuje na tento trend a pri všeobecných úlohách vizuálneho uvažovania, OCR a porozumenia tabuľkám a diagramom prekonáva väčšie modely, ako sú Claude-3 Haiku a Gemini 1.0 Pro V.


**Phi-3.5-Vision**

Phi-3.5-Vision je tiež vylepšenou verziou Phi-3-Vision a pridáva podporu viacerých obrázkov. Možno ho vnímať ako zdokonalenie vizuálnych schopností: model dokáže nielen vidieť obrázky, ale aj videá.

Phi-3.5-vision prekonáva väčšie modely, ako sú Claude-3.5 Sonnet a Gemini 1.5 Flash, pri úlohách OCR a porozumenia tabuľkám a grafom a dosahuje porovnateľné výsledky pri úlohách všeobecného vizuálneho uvažovania. Podporuje vstup viacerých snímok, t. j. uvažovanie nad viacerými vstupnými obrázkami


### Phi-3.5-MoE

***zmes expertov(MoE)*** umožňuje predtrénovať modely s oveľa menšími výpočtovými nárokmi, čo znamená, že pri rovnakom výpočtovom rozpočte ako pri hustom modeli možno výrazne zväčšiť model alebo súbor údajov. Model MoE by mal najmä počas predtréningu dosiahnuť rovnakú kvalitu ako jeho hustý náprotivok oveľa rýchlejšie.

Phi-3.5-MoE obsahuje 16 expertných modulov s 3,8 miliardy parametrov. Phi-3.5-MoE dosahuje iba so 6,6 miliardy aktívnych parametrov podobnú úroveň uvažovania, porozumenia jazyku a matematiky ako oveľa väčšie modely.

Môžeme použiť model rodiny Phi-3/3.5 pre rôzne scenáre. Na rozdiel od LLM možno Phi-3/3.5-mini alebo Phi-3/3.5-Vision nasadiť na okrajových zariadeniach.


## Ako používať modely rodiny Phi-3/3.5

Chceme používať Phi-3/3.5 v rôznych scenároch. Ďalej použijeme Phi-3/3.5 v rôznych scenároch.

![phi3](../../../translated_images/sk/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferencia prostredníctvom cloudových API

**Modely Microsoft Foundry**

> **Poznámka:** GitHub Models bol ukončený koncom júla 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) je jeho priamou náhradou.

> **Blokujúci problém životného cyklu (overené 11. decembra 2026):** Modely Phi-3/3.5 hostované v službe Microsoft Foundry boli vyradené. Hostované nástupnícke modely Phi-4 budú vyradené **17. januára 2027**, preto nespĺňajú termín revízie kurzu **11. júna 2027** . Nenasadzujte ich ako náhradu na šesť mesiacov. Pozrite si [revíziu životného cyklu poskytovateľa](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Nasledujúce porovnania predstavujú pôvodné výučbové scenáre, nie aktuálne
odporúčanie na nasadenie. Stiahnuteľné váhy, lokálne prostredia a hosting tretích strán
majú samostatné licencie a pravidlá podpory; žiadne z nich nie je certifikované
dátumom ukončenia ponuky hostovanej spoločnosťou Microsoft.

- Ukážka: Porovnanie účinkov modelov Phi-3-mini a Phi-3.5-mini v scenároch v čínštine

![phi3](../../../translated_images/sk/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/sk/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Cloudové cvičenia zamerané na text, obraz a MoE zostávajú zablokované, kým sa neoverí podporovaná cesta hostingu modelu Phi
pre požadované obdobie vzdelávania. Model určený iba na text
nemôže nahradiť model na prácu s obrazom a inferencia hustého modelu nepreukazuje
MoE. Kniha [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
poskytuje kontext k implementácii, no aj jej príklady si vyžadujú vyššie uvedené kontroly životného cyklu
a schopností.


**NVIDIA NIM**

Okrem cloudového katalógu modelov Microsoft Foundry môžete použiť aj [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) na vykonanie súvisiacich volaní. Prostredníctvom NVIDIA NIM môžete vykonávať volania API rodiny Phi-3/3.5. NVIDIA NIM (mikroslužby NVIDIA Inference) je súbor akcelerovaných mikroslužieb inferencie navrhnutých tak, aby vývojárom pomáhali efektívne nasadzovať modely umelej inteligencie v rôznych prostrediach vrátane cloudov, dátových centier a pracovných staníc.

Tu sú niektoré kľúčové funkcie NVIDIA NIM:

- **Jednoduché nasadenie:** NIM umožňuje nasadiť modely AI jediným príkazom, čo uľahčuje integráciu do existujúcich pracovných postupov.
- **Optimalizovaný výkon:** Využíva vopred optimalizované inferenčné nástroje NVIDIA, ako sú TensorRT a TensorRT-LLM, aby zabezpečil nízku latenciu a vysokú priepustnosť.
- **Škálovateľnosť:** NIM podporuje automatické škálovanie v Kubernetes, vďaka čomu dokáže efektívne zvládať meniace sa pracovné zaťaženie.
- **Bezpečnosť a kontrola:** Organizácie si môžu zachovať kontrolu nad svojimi údajmi a aplikáciami tým, že mikroslužby NIM prevádzkujú na vlastnej spravovanej infraštruktúre.
- **Štandardné API:** NIM poskytuje priemyselne štandardné API, ktoré uľahčujú tvorbu a integráciu aplikácií AI, ako sú chatboty, asistenti AI a ďalšie.

NIM je súčasťou NVIDIA AI Enterprise, ktorá má za cieľ zjednodušiť nasadenie a prevádzku modelov AI a zabezpečiť ich efektívne fungovanie na GPU NVIDIA.

- Ukážka: Použitie NVIDIA NIM na volanie Phi-3.5-Vision-API  [[Kliknite na tento odkaz](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Lokálne spustenie Phi-3/3.5
Inferencia v súvislosti s Phi-3 alebo akýmkoľvek jazykovým modelom, ako je GPT-3, označuje proces generovania odpovedí alebo predpovedí na základe prijatého vstupu. Keď modelu Phi-3 zadáte výzvu alebo otázku, použije svoju natrénovanú neurónovú sieť na odvodenie najpravdepodobnejšej a najrelevantnejšej odpovede analýzou vzorcov a súvislostí v údajoch, na ktorých bol trénovaný.

**Hugging Face Transformer**
Hugging Face Transformers je výkonná knižnica určená na spracovanie prirodzeného jazyka (NLP) a ďalšie úlohy strojového učenia. Tu sú jej hlavné vlastnosti:

1. **Predtrénované modely**: Poskytuje tisíce predtrénovaných modelov, ktoré možno použiť na rôzne úlohy, ako sú klasifikácia textu, rozpoznávanie pomenovaných entít, odpovedanie na otázky, sumarizácia, preklad a generovanie textu.

2. **Interoperabilita frameworkov**: Knižnica podporuje viacero frameworkov hlbokého učenia vrátane PyTorch, TensorFlow a JAX. Vďaka tomu môžete model natrénovať v jednom frameworku a použiť ho v inom.

3. **Multimodálne schopnosti**: Okrem NLP podporuje Hugging Face Transformers aj úlohy počítačového videnia (napr. klasifikáciu obrázkov a detekciu objektov) a spracovania zvuku (napr. rozpoznávanie reči a klasifikáciu zvuku).

4. **Jednoduché používanie**: Knižnica ponúka API a nástroje na jednoduché sťahovanie a dolaďovanie modelov, vďaka čomu je prístupná začiatočníkom aj odborníkom.

5. **Komunita a zdroje**: Hugging Face má aktívnu komunitu a rozsiahlu dokumentáciu, tutoriály a príručky, ktoré používateľom pomáhajú začať a naplno využiť knižnicu.
[oficiálna dokumentácia](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) alebo ich [repozitár na GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Toto je najčastejšie používaná metóda, vyžaduje však aj akceleráciu pomocou GPU. Scenáre ako Vision a MoE totiž vyžadujú veľa výpočtov, ktoré budú na CPU veľmi pomalé, ak nie sú kvantované.


- Ukážka: Použitie Transformer na volanie Phi-3.5-Instruct [Kliknite na tento odkaz](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Ukážka: Použitie Transformer na volanie Phi-3.5-Vision [Kliknite na tento odkaz](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Ukážka: Použitie Transformer na volanie Phi-3.5-MoE [Kliknite na tento odkaz](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) je platforma navrhnutá na jednoduchšie spúšťanie veľkých jazykových modelov (LLM) lokálne na vašom počítači. Podporuje rôzne modely, napríklad Llama 3.1, Phi 3, Mistral a Gemma 2. Platforma zjednodušuje tento proces tým, že váhy modelu, konfiguráciu a údaje zlučuje do jedného balíka, čo používateľom uľahčuje prispôsobovanie a vytváranie vlastných modelov. Ollama je dostupná pre macOS, Linux a Windows. Je to užitočný nástroj, ak chcete experimentovať s LLM alebo ich nasadzovať bez závislosti od cloudových služieb. Ollama predstavuje najpriamejší spôsob; stačí vykonať nasledujúci príkaz.


```bash

ollama run phi3.5

```

### Diagnostika generovania textu vo Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) vykonáva
inferenciu na vašom vlastnom hardvéri bez cloudového predplatného alebo kľúča API pre model.
Počiatočná inštalácia, sťahovanie modelov a poskytovateľov vykonávania vyžadujú
sieťové pripojenie a dostatok miesta na disku. **Poskytovateľ vykonávania** je
súčasť behového prostredia, ktorá spúšťa model na CPU, GPU alebo NPU.

Táto voliteľná diagnostika bola overená pomocou CLI **0.14.0** a uloženej CPU
verzie **`Phi-4-mini-instruct-generic-cpu:5`**. Požiadavky cez CLI aj OpenAI SDK
vrátili text. Rozhrania [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
a [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
sú v ukážkovej verzii: ich dokumentácia pripúšťa zásadné zmeny bez upozornenia.
**Šesťmesačné obdobie podpory nie je overené.** Túto diagnostiku generovania textu berte
ako aktuálnu pomôcku, nie ako dokončenie tejto lekcie ani náhradu cloudových laboratórií.

Nainštalujte behové prostredie podľa [príručky na nastavenie Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Nasledujúce príkazy spustite priamo na svojom počítači, nie v Codespaces ani vo vývojovom
kontajneri. V CLI 0.14.0 skontrolujte existujúci server a vybraný model:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Ak nie je spustený žiadny server, spustite ho pomocou `foundry server start`. Ak vybraný
model nie je uložený v lokálnej vyrovnávacej pamäti, najprv si overte jeho licenciu, veľkosť sťahovania a podporovaný
hardvér. Sťahovanie je samostatná, explicitná operácia:

```shell
foundry model download phi-4-mini
```

Keď je model uložený lokálne, vyskúšajte jednu krátku požiadavku. Tým overíte generovanie, nie
presnosť modelu ani dĺžku jeho podpory:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Potom použite prostredie Python z kurzu s nainštalovaným balíkom `openai` .
V koreňovom adresári repozitára spustite [diagnostiku Python](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Skript načíta aktuálnu adresu loopback servera a skutočné ID modelu
vybraného v CLI. Nesťahuje model, nespúšťa server ani nepoužíva cloudové
prihlasovacie údaje. Port sa môže medzi spusteniami meniť, preto nekopírujte starú adresu.
Ak vybraný model nie je uložený lokálne alebo server nie je pripravený, skript sa zastaví
a zobrazí vysvetlenie.

Foundry Local tu používa `/v1/chat/completions` , nie cloudovú
`/openai/v1/responses` cestu. Zástupný kľúč vyžaduje iba klientske
rozhranie OpenAI; nejde o tajný kľúč Azure. Samotná zmena koncového bodu
neumožní preniesť cvičenia kurzu týkajúce sa histórie Responses, embeddingov, obrázkov, hostovaných agentov ani
dolaďovania. V rámci tejto diagnostiky nebolo overené žiadne lokálne cvičenie zamerané na Vision, MoE ani vykonávanie nástrojov.
Diagnostika tieto cvičenia neoverovala.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) je multiplatformový akcelerátor strojového učenia na inferenciu a trénovanie. ONNX Runtime for Generative AI (GENAI) je výkonný nástroj, ktorý pomáha efektívne spúšťať generatívne modely AI na rôznych platformách. 

## Čo je ONNX Runtime?
ONNX Runtime je open-source projekt, ktorý umožňuje vysoko výkonnú inferenciu modelov strojového učenia. Podporuje modely vo formáte Open Neural Network Exchange (ONNX) , ktorý je štandardom na reprezentáciu modelov strojového učenia. Inferencia pomocou ONNX Runtime môže urýchliť služby pre zákazníkov a znížiť náklady. Podporuje modely z frameworkov hlbokého učenia, ako sú PyTorch a TensorFlow/Keras, ako aj z klasických knižníc strojového učenia, ako sú scikit-learn, LightGBM, XGBoost a ďalšie. ONNX Runtime je kompatibilný s rôznym hardvérom, ovládačmi a operačnými systémami a optimálny výkon dosahuje využívaním hardvérových akcelerátorov tam, kde sú vhodné, spolu s optimalizáciami a transformáciami grafu.

## Čo je generatívna AI?
Generatívna AI označuje systémy AI, ktoré dokážu vytvárať nový obsah, napríklad text, obrázky alebo hudbu, na základe údajov, na ktorých boli natrénované. Príkladmi sú jazykové modely ako GPT-3 a modely na generovanie obrázkov ako Stable Diffusion. Knižnica ONNX Runtime for GenAI poskytuje generatívnu slučku AI pre modely ONNX vrátane inferencie pomocou ONNX Runtime, spracovania logitov, vyhľadávania a vzorkovania a správy vyrovnávacej pamäte KV.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI rozširuje možnosti ONNX Runtime o podporu generatívnych modelov AI. Tu sú niektoré kľúčové funkcie:

- **Široká podpora platforiem:** Funguje na rôznych platformách vrátane Windows, Linux, macOS, Android a iOS.
- **Podpora modelov:** Podporuje mnoho populárnych generatívnych modelov AI, ako sú LLaMA, GPT-Neo, BLOOM a ďalšie.
- **Optimalizácia výkonu:** Zahŕňa optimalizácie pre rôzne hardvérové akcelerátory, ako sú GPU NVIDIA, GPU AMD a ďalšie.
- **Jednoduché používanie:** Poskytuje API na jednoduchú integráciu do aplikácií, čo umožňuje generovať text, obrázky a ďalší obsah s minimom kódu
- Používatelia môžu zavolať vysokoúrovňovú metódu generate() alebo spustiť každú iteráciu modelu v slučke, generovať po jednom tokene a prípadne v rámci slučky aktualizovať parametre generovania.
- ONNX Runtime tiež podporuje greedy/beam search a vzorkovanie TopP, TopK na generovanie sekvencií tokenov, ako aj vstavané spracovanie logitov, napríklad penalizáciu opakovaní. Jednoducho môžete pridať aj vlastné skórovanie.

## Začíname
Ak chcete začať s ONNX Runtime for GENAI, postupujte podľa týchto krokov:

### Nainštalujte ONNX Runtime:
```Python
pip install onnxruntime
```
### Nainštalujte rozšírenia pre generatívnu AI:
```Python
pip install onnxruntime-genai
```

### Spustite model: Tu je jednoduchý príklad v Pythone:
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
### Ukážka: Použitie ONNX Runtime GenAI na volanie Phi-3.5-Vision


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


**Ďalšie možnosti**

Okrem uvedených postupov s ONNX Runtime, Ollama a Foundry Local môžeme použiť aj kvantované modely pomocou postupov poskytovaných rôznymi výrobcami. Napríklad framework Apple MLX s Apple Metal, Qualcomm QNN s NPU alebo Intel OpenVINO s CPU/GPU a podobne. Viac informácií nájdete aj v [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Viac informácií

Naučili sme sa základy rodiny Phi-3/3.5, ale na hlbšie pochopenie SLM potrebujeme ďalšie znalosti. Odpovede nájdete v Phi-3 Cookbook. Ak sa chcete dozvedieť viac, navštívte [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->