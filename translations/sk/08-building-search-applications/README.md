# Vytvorenie vyhľadávacích aplikácií

[![Úvod do generatívnej AI a veľkých jazykových modelov](../../../translated_images/sk/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Kliknutím na obrázok vyššie si pozriete video tejto lekcie_

LLM dokážu viac než len chatovať a generovať text. Pomocou embeddingov je možné vytvárať aj vyhľadávacie aplikácie. Embeddingy sú číselné reprezentácie údajov, známe aj ako vektory, a možno ich použiť na sémantické vyhľadávanie v údajoch.

V tejto lekcii vytvoríte vyhľadávaciu aplikáciu pre náš vzdelávací startup. Náš startup je nezisková organizácia, ktorá poskytuje bezplatné vzdelávanie študentom v rozvojových krajinách. Máme veľké množstvo videí na YouTube, pomocou ktorých sa študenti môžu učiť o AI. Chceme vytvoriť vyhľadávaciu aplikáciu, ktorá študentom umožní nájsť video na YouTube zadaním otázky.

Študent môže napríklad zadať otázku „Čo sú Jupyter Notebooks?“ alebo „Čo je Azure ML?“ a vyhľadávacia aplikácia vráti zoznam videí na YouTube, ktoré sa k otázke vzťahujú. Ešte lepšie je, že aplikácia vráti odkaz na miesto vo videu, kde sa nachádza odpoveď na otázku.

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
- Vytvoriť aplikáciu, ktorá pomocou embeddingov vyhľadáva údaje.

## Prečo vytvárať vyhľadávaciu aplikáciu?

Vytvorením vyhľadávacej aplikácie lepšie pochopíte, ako pomocou embeddingov vyhľadávať údaje. Naučíte sa tiež vytvoriť aplikáciu, ktorú môžu študenti používať na rýchle vyhľadávanie informácií.

Súčasťou lekcie je index embeddingov s prepismi videí na YouTube z kanála Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) . AI Show je kanál na YouTube, ktorý vás učí o AI a strojovom učení. Index embeddingov obsahuje embeddingy všetkých prepisov videí na YouTube až do októbra 2023. Pomocou tohto indexu vytvoríte vyhľadávaciu aplikáciu pre náš startup. Aplikácia vráti odkaz na miesto vo videu, kde sa nachádza odpoveď na otázku. Študenti tak môžu rýchlo nájsť potrebné informácie.

Nasleduje príklad sémantického vyhľadávania otázky „dá sa používať rstudio s azure ml?“. Pozrite sa na adresu URL YouTube: obsahuje časovú značku, ktorá vás presmeruje na miesto vo videu, kde sa nachádza odpoveď na otázku.

![Sémantické vyhľadávanie otázky „dá sa používať rstudio s Azure ML“](../../../translated_images/sk/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Čo je sémantické vyhľadávanie?

Možno sa teraz pýtate, čo je sémantické vyhľadávanie. Sémantické vyhľadávanie je technika vyhľadávania, ktorá na získanie relevantných výsledkov využíva sémantiku, čiže význam slov v dotaze.

Tu je príklad sémantického vyhľadávania. Predstavte si, že si chcete kúpiť auto. Mohli by ste hľadať výraz „moje vysnívané auto“; sémantické vyhľadávanie chápe, že nehľadáte `dreaming` auto, ale skôr si chcete kúpiť svoje `ideal` auto. Sémantické vyhľadávanie rozumie vášmu zámeru a vracia relevantné výsledky. Alternatívou je `keyword search` ktoré by doslova vyhľadávalo sny o autách a často vracalo irelevantné výsledky.

## Čo sú textové embeddingy?

[Textové embeddingy](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) sú technikou reprezentácie textu, ktorá sa používa pri [spracovaní prirodzeného jazyka](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Textové embeddingy sú sémantické číselné reprezentácie textu. Pomocou embeddingov možno reprezentovať údaje tak, aby im stroj ľahko porozumel. Existuje mnoho modelov na vytváranie textových embeddingov; v tejto lekcii sa zameriame na generovanie embeddingov pomocou modelu OpenAI Embedding Model.

Predstavte si napríklad, že nasledujúci text je súčasťou prepisu jednej z epizód kanála AI Show na YouTube:

```text
Today we are going to learn about Azure Machine Learning.
```

Text by sme odoslali do rozhrania OpenAI Embedding API, ktoré by vrátilo nasledujúci embedding pozostávajúci z 1536 čísel, čiže vektor. Každé číslo vo vektore predstavuje inú vlastnosť textu. Pre stručnosť uvádzame prvých 10 čísel vektora.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Ako sa vytvára index embeddingov?

Index embeddingov pre túto lekciu bol vytvorený pomocou série skriptov v Pythone. Skripty a pokyny nájdete v priečinku [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) v priečinku „scripts` pre túto lekciu. Na absolvovanie lekcie nemusíte tieto skripty spúšťať, pretože index embeddingov je už pripravený.

Skripty vykonávajú tieto operácie:

1. Stiahne sa prepis každého videa na YouTube v zozname videí [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) .
2. Pomocou [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst)sa v prvých 3 minútach prepisu videa na YouTube pokúsime zistiť meno rečníka. Meno rečníka každého videa sa uloží do indexu embeddingov s názvom `embedding_index_3m.json`.
3. Text prepisu sa potom rozdelí na **3-minútové textové úseky**. Každý úsek obsahuje približne 20 slov z nasledujúceho úseku, aby sa embedding daného úseku neprerušil a aby sa zlepšil kontext vyhľadávania.
4. Každý textový úsek sa potom odošle do OpenAI Chat API, ktoré text zhrnie do 60 slov. Súhrn sa tiež uloží do indexu embeddingov. `embedding_index_3m.json`.
5. Napokon sa text úseku odošle do OpenAI Embedding API. Rozhranie Embedding API vráti vektor s 1536 číslami, ktoré reprezentujú sémantický význam úseku. Úsek spolu s vektorom embeddingu OpenAI sa uloží do indexu embeddingov. `embedding_index_3m.json`.

### Vektorové databázy

Kvôli jednoduchosti je index embeddingov v tejto lekcii uložený v súbore JSON s názvom `embedding_index_3m.json` a načítava sa do dátového rámca Pandas. V produkčnom prostredí by sa však index embeddingov ukladal do vektorovej databázy, napríklad do [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), aby sme vymenovali aspoň niektoré.

## Pochopenie kosínusovej podobnosti

Už vieme, čo sú textové embeddingy. Ďalším krokom je naučiť sa, ako pomocou nich vyhľadávať údaje, a najmä ako pomocou kosínusovej podobnosti nájsť embeddingy, ktoré sa najviac podobajú zadanému dotazu.

### Čo je kosínusová podobnosť?

Kosínusová podobnosť je miera podobnosti dvoch vektorov; stretnete sa aj s označením `nearest neighbor search`. Na vyhľadávanie pomocou kosínusovej podobnosti treba _vektorizovať_ text _dotazu_ pomocou OpenAI Embedding API. Potom vypočítajte _kosínusovú podobnosť_ medzi vektorom dotazu a každým vektorom v indexe embeddingov. Nezabudnite, že index embeddingov obsahuje vektor pre každý textový úsek prepisu videa na YouTube. Nakoniec zoraďte výsledky podľa kosínusovej podobnosti. Textové úseky s najvyššou kosínusovou podobnosťou sa dotazu podobajú najviac.

Z matematického hľadiska kosínusová podobnosť meria kosínus uhla medzi dvoma vektormi premietnutými do viacrozmerného priestoru. Toto meranie je užitočné, pretože aj keď sú dva dokumenty vzhľadom na svoju veľkosť vzdialené podľa euklidovskej vzdialenosti, stále môžu zvierať menší uhol, a teda mať vyššiu kosínusovú podobnosť. Ďalšie informácie o vzorcoch kosínusovej podobnosti nájdete v článku [Kosínusová podobnosť](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Vytvorenie prvej vyhľadávacej aplikácie

Teraz sa naučíme vytvoriť vyhľadávaciu aplikáciu pomocou embeddingov. Študenti budú môcť vyhľadávať videá zadaním otázky. Aplikácia vráti zoznam videí, ktoré sa k otázke vzťahujú. Zároveň vráti odkaz na miesto vo videu, kde sa nachádza odpoveď na otázku.

Pre toto riešenie použite Python 3.12 alebo novší; pri vytváraní nového prostredia odporúčame Python 3.14.11. Postupujte podľa pokynov v [príručke na lokálne nastavenie](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) pre Windows, macOS alebo Linux a nainštalujte požiadavky tejto lekcie v samostatnom prostredí.

## Zadanie – vytvorenie vyhľadávacej aplikácie pre študentov

Na začiatku tejto lekcie sme predstavili náš startup. Teraz je čas pomôcť študentom vytvoriť vyhľadávaciu aplikáciu na prípravu na hodnotenia.

V tomto zadaní vytvoríte služby Azure OpenAI, ktoré sa použijú pri vytváraní vyhľadávacej aplikácie. Vytvoríte nasledujúce služby Azure OpenAI. Na splnenie zadania budete potrebovať predplatné Azure.

### Spustenie prostredia Azure Cloud Shell

1. Prihláste sa na [portál Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. V pravom hornom rohu portálu Azure vyberte ikonu Cloud Shell.
3. Ako typ prostredia vyberte **Bash** .

#### Vytvorenie skupiny prostriedkov

> V tomto návode používame skupinu prostriedkov s názvom „semantic-video-search“ v oblasti East US.
> Názov skupiny prostriedkov môžete zmeniť, ale pri zmene umiestnenia prostriedkov
> skontrolujte [tabuľku dostupnosti modelov](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Vytvorenie prostriedku Azure OpenAI Service

V prostredí Azure Cloud Shell spustite nasledujúci príkaz na vytvorenie prostriedku Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Získanie koncového bodu a kľúčov pre túto aplikáciu

V prostredí Azure Cloud Shell spustite nasledujúce príkazy na získanie koncového bodu a kľúčov pre prostriedok Azure OpenAI Service.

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

Otvorte [zošit s riešením](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) v GitHub Codespaces a postupujte podľa pokynov v zošite Jupyter.

Pri spustení zošita sa zobrazí výzva na zadanie dotazu. Vstupné pole bude vyzerať takto:

![Vstupné pole na zadanie dotazu používateľom](../../../translated_images/sk/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Výborne! Pokračujte v učení

Po absolvovaní tejto lekcie si pozrite našu [kolekciu materiálov na učenie sa generatívnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a ďalej si rozširujte svoje znalosti generatívnej AI!

Prejdite na lekciu 9, v ktorej sa pozrieme na to, ako [vytvárať aplikácie na generovanie obrázkov](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->