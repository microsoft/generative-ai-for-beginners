# Vytvorenie vyhľadávacích aplikácií

[![Úvod do generatívnej umelej inteligencie a veľkých jazykových modelov](../../../translated_images/sk/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Kliknutím na obrázok vyššie si pozriete video k tejto lekcii_

LLM ponúkajú viac než len chatboty a generovanie textu. Pomocou embeddingov možno vytvárať aj vyhľadávacie aplikácie. Embeddingy sú číselné reprezentácie údajov, známe aj ako vektory, a možno ich použiť na sémantické vyhľadávanie v údajoch.

V tejto lekcii vytvoríte vyhľadávaciu aplikáciu pre náš vzdelávací startup. Náš startup je nezisková organizácia, ktorá poskytuje bezplatné vzdelávanie študentom v rozvojových krajinách. Máme veľké množstvo videí na YouTube, pomocou ktorých sa študenti môžu učiť o umelej inteligencii. Chceme vytvoriť vyhľadávaciu aplikáciu, ktorá študentom umožní nájsť video na YouTube zadaním otázky.

Študent môže napríklad zadať otázku „Čo sú Jupyter Notebooks?“ alebo „Čo je Azure ML?“ a vyhľadávacia aplikácia vráti zoznam videí na YouTube, ktoré súvisia s otázkou. Ešte lepšie je, že aplikácia vráti odkaz na miesto vo videu, kde sa nachádza odpoveď na otázku.

## Úvod

V tejto lekcii sa budeme venovať týmto témam:

- Sémantické vyhľadávanie a vyhľadávanie podľa kľúčových slov.
- Čo sú textové embeddingy.
- Vytvorenie indexu textových embeddingov.
- Vyhľadávanie v indexe textových embeddingov.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť:

- Rozlíšiť sémantické vyhľadávanie od vyhľadávania podľa kľúčových slov.
- Vysvetliť, čo sú textové embeddingy.
- Vytvoriť aplikáciu, ktorá na vyhľadávanie údajov používa embeddingy.

## Prečo vytvárať vyhľadávaciu aplikáciu?

Vytvorením vyhľadávacej aplikácie lepšie pochopíte, ako používať embeddingy na vyhľadávanie údajov. Naučíte sa tiež vytvoriť vyhľadávaciu aplikáciu, ktorú môžu študenti používať na rýchle vyhľadávanie informácií.

Súčasťou lekcie je index embeddingov pre prepisy videí na YouTube z kanála Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) . AI Show je kanál na YouTube, ktorý vás učí o umelej inteligencii a strojovom učení. Index embeddingov obsahuje embeddingy jednotlivých prepisov videí na YouTube až do októbra 2023. Index embeddingov použijete na vytvorenie vyhľadávacej aplikácie pre náš startup. Aplikácia vráti odkaz na miesto vo videu, kde sa nachádza odpoveď na otázku. Študenti tak môžu rýchlo nájsť potrebné informácie.

Nasleduje príklad sémantického vyhľadávania pre otázku „dá sa používať rstudio s azure ml?“. Pozrite si adresu URL videa na YouTube: obsahuje časovú značku, ktorá vás presmeruje na miesto vo videu, kde sa nachádza odpoveď na otázku.

![Sémantické vyhľadávanie otázky „dá sa používať rstudio s Azure ML“](../../../translated_images/sk/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Čo je sémantické vyhľadávanie?

Možno sa teraz pýtate, čo je sémantické vyhľadávanie. Sémantické vyhľadávanie je technika vyhľadávania, ktorá na vrátenie relevantných výsledkov využíva sémantiku, teda význam slov v zadanom dopyte.

Tu je príklad sémantického vyhľadávania. Predstavte si, že si chcete kúpiť auto. Mohli by ste hľadať výraz „moje vysnívané auto“. Sémantické vyhľadávanie chápe, že `dreaming` nesnívate o aute, ale chcete si kúpiť svoje vysnívané `ideal` auto. Sémantické vyhľadávanie rozumie vášmu zámeru a vracia relevantné výsledky. Alternatívou je `keyword search` ktoré by doslova vyhľadávalo sny o autách a často by vracalo nerelevantné výsledky.

## Čo sú textové embeddingy?

[Textové embeddingy](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) sú technika reprezentácie textu používaná pri [spracovaní prirodzeného jazyka](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Textové embeddingy sú sémantické číselné reprezentácie textu. Používajú sa na reprezentáciu údajov spôsobom, ktorému stroj ľahko porozumie. Na vytváranie textových embeddingov existuje mnoho modelov; v tejto lekcii sa zameriame na generovanie embeddingov pomocou modelu OpenAI Embedding.

Predstavte si napríklad, že nasledujúci text je súčasťou prepisu jednej z epizód kanála AI Show na YouTube:

```text
Today we are going to learn about Azure Machine Learning.
```

Text by sme odovzdali rozhraniu OpenAI Embedding API, ktoré by vrátilo nasledujúci embedding pozostávajúci z 1536 čísel, teda vektor. Každé číslo vo vektore predstavuje inú vlastnosť textu. Pre stručnosť uvádzame prvých 10 čísel vektora.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Ako sa vytvára index embeddingov?

Index embeddingov pre túto lekciu bol vytvorený pomocou série skriptov v jazyku Python. Skripty spolu s pokynmi nájdete v súbore [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) v priečinku „scripts` tejto lekcie. Na dokončenie lekcie tieto skripty nemusíte spúšťať, pretože index embeddingov je už pripravený.

Skripty vykonávajú tieto operácie:

1. Prepis každého videa na YouTube v zozname videí [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) sa stiahne.
2. Pomocou [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst)sa z prvých 3 minút prepisu videa na YouTube skúsi extrahovať meno rečníka. Meno rečníka pre každé video sa uloží do indexu embeddingov s názvom `embedding_index_3m.json`.
3. Text prepisu sa potom rozdelí na **textové úseky v trvaní 3 minút**. Úsek obsahuje približne 20 slov, ktoré sa prekrývajú s nasledujúcim úsekom. Zabezpečí sa tak, že sa embedding úseku nepreruší a zároveň sa zlepší kontext vyhľadávania.
4. Každý textový úsek sa potom odošle do rozhrania OpenAI Chat API, ktoré text zhrnie do 60 slov. Súhrn sa tiež uloží do indexu embeddingov. `embedding_index_3m.json`.
5. Nakoniec sa text úseku odošle do rozhrania OpenAI Embedding API. Toto rozhranie vráti vektor s 1536 číslami, ktoré reprezentujú sémantický význam úseku. Úsek spolu s vektorom OpenAI Embedding sa uloží do indexu embeddingov. `embedding_index_3m.json`.

### Vektorové databázy

Pre zjednodušenie lekcie je index embeddingov uložený v súbore JSON s názvom `embedding_index_3m.json` a načítaný do objektu DataFrame v knižnici Pandas. V produkčnom prostredí by sa však index embeddingov ukladal do vektorovej databázy, napríklad [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), aby sme vymenovali aspoň niektoré.

## Pochopenie kosínusovej podobnosti

Naučili sme sa o textových embeddingoch. Ďalším krokom je naučiť sa používať ich na vyhľadávanie údajov, najmä ako pomocou kosínusovej podobnosti nájsť embeddingy, ktoré sa najviac podobajú zadanému dopytu.

### Čo je kosínusová podobnosť?

Kosínusová podobnosť je miera podobnosti medzi dvoma vektormi. Môžete sa stretnúť aj s označením `nearest neighbor search`. Ak chcete vykonať vyhľadávanie pomocou kosínusovej podobnosti, musíte _vektorizovať_ text _dopytu_ pomocou rozhrania OpenAI Embedding API. Potom vypočítajte _kosínusovú podobnosť_ medzi vektorom dopytu a každým vektorom v indexe embeddingov. Nezabudnite, že index embeddingov obsahuje vektor pre každý textový úsek prepisu videa na YouTube. Nakoniec zoraďte výsledky podľa kosínusovej podobnosti. Textové úseky s najvyššou kosínusovou podobnosťou sa najviac podobajú dopytu.

Z matematického hľadiska kosínusová podobnosť meria kosínus uhla medzi dvoma vektormi premietnutými do viacrozmerného priestoru. Toto meranie je užitočné, pretože aj keď sú dva dokumenty vzdialené podľa euklidovskej vzdialenosti kvôli svojej veľkosti, stále môžu zvierať menší uhol, a teda mať vyššiu kosínusovú podobnosť. Ďalšie informácie o rovniciach kosínusovej podobnosti nájdete v článku [Kosínusová podobnosť](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Vytvorenie prvej vyhľadávacej aplikácie

Ďalej sa naučíme vytvoriť vyhľadávaciu aplikáciu pomocou embeddingov. Študenti budú môcť vyhľadať video zadaním otázky. Aplikácia vráti zoznam videí, ktoré súvisia s otázkou. Vráti tiež odkaz na miesto vo videu, kde sa nachádza odpoveď na otázku.

Pre toto riešenie použite Python 3.12 alebo novší; pre nové prostredie odporúčame Python 3.14.11. Postupujte podľa [príručky na lokálne nastavenie](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) v systéme Windows, macOS alebo Linux a požiadavky tejto lekcie nainštalujte v samostatnom prostredí.

## Zadanie – vytvorenie vyhľadávacej aplikácie pre študentov

Na začiatku tejto lekcie sme predstavili náš startup. Teraz je čas umožniť študentom vytvoriť vyhľadávaciu aplikáciu na prípravu na hodnotenie.

V tomto zadaní vytvoríte služby Azure OpenAI, ktoré sa použijú na vytvorenie vyhľadávacej aplikácie. Vytvoríte nasledujúce služby Azure OpenAI. Na dokončenie zadania potrebujete predplatné Azure.

### Spustenie prostredia Azure Cloud Shell

1. Prihláste sa na [portál Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. V pravom hornom rohu portálu Azure vyberte ikonu Cloud Shell.
3. Ako typ prostredia vyberte **Bash** .

#### Vytvorenie skupiny prostriedkov

> V týchto pokynoch používame skupinu prostriedkov s názvom „semantic-video-search“ v oblasti East US.
> Názov skupiny prostriedkov môžete zmeniť, no pri zmene oblasti pre prostriedky
> si overte [tabuľku dostupnosti modelov](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Vytvorenie prostriedku služby Azure OpenAI

V prostredí Azure Cloud Shell spustite nasledujúci príkaz na vytvorenie prostriedku služby Azure OpenAI.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Získanie koncového bodu a kľúčov na použitie v tejto aplikácii

V prostredí Azure Cloud Shell spustite nasledujúce príkazy na získanie koncového bodu a kľúčov pre prostriedok služby Azure OpenAI.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Nasadenie modelu OpenAI Embedding

V prostredí Azure Cloud Shell spustite nasledujúci príkaz na nasadenie modelu OpenAI Embedding.

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## Riešenie

Otvorte [zošit s riešením](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) v prostredí GitHub Codespaces a postupujte podľa pokynov v zošite Jupyter.

Po spustení zošita sa zobrazí výzva na zadanie dopytu. Vstupné pole bude vyzerať takto:

![Vstupné pole na zadanie dopytu používateľom](../../../translated_images/sk/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Výborne! Pokračujte v učení

Po dokončení tejto lekcie si pozrite našu [kolekciu výučbových materiálov o generatívnej umelej inteligencii](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a ďalej rozširujte svoje znalosti o generatívnej umelej inteligencii!

Prejdite na lekciu 9, v ktorej sa pozrieme na to, ako [vytvárať aplikácie na generovanie obrázkov](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->