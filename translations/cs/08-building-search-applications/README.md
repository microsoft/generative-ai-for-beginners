# Vytváření vyhledávacích aplikací

[![Úvod do generativní AI a velkých jazykových modelů](../../../translated_images/cs/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Kliknutím na obrázek výše zobrazíte video k této lekci_

Velké jazykové modely toho umí víc než jen chatovat a generovat text. Pomocí embeddingů lze vytvářet také vyhledávací aplikace. Embeddingy jsou číselné reprezentace dat, známé také jako vektory, které lze využít k sémantickému vyhledávání dat.

V této lekci vytvoříte vyhledávací aplikaci pro náš vzdělávací startup. Jde o neziskovou organizaci, která poskytuje bezplatné vzdělání studentům v rozvojových zemích. Náš startup má velké množství videí na YouTube, která mohou studenti využít k učení o AI. Chce vytvořit vyhledávací aplikaci, která studentům umožní najít video na YouTube zadáním otázky.

Student může například zadat „Co jsou Jupyter Notebooks?“ nebo „Co je Azure ML?“ a vyhledávací aplikace vrátí seznam videí na YouTube, která se k otázce vztahují. A co je ještě lepší, aplikace poskytne odkaz na místo ve videu, kde se nachází odpověď na otázku.

## Úvod

V této lekci probereme:

- Sémantické vyhledávání a vyhledávání podle klíčových slov.
- Co jsou textové embeddingy.
- Vytvoření indexu textových embeddingů.
- Vyhledávání v indexu textových embeddingů.

## Cíle výuky

Po dokončení této lekce budete umět:

- Rozlišit sémantické vyhledávání od vyhledávání podle klíčových slov.
- Vysvětlit, co jsou textové embeddingy.
- Vytvořit aplikaci, která pomocí embeddingů vyhledává data.

## Proč vytvářet vyhledávací aplikaci?

Vytvoření vyhledávací aplikace vám pomůže pochopit, jak pomocí embeddingů vyhledávat data. Naučíte se také vytvářet vyhledávací aplikaci, která studentům pomůže rychle najít informace.

Součástí lekce je index embeddingů přepisů videí na YouTube kanálu Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) na YouTube. AI Show je kanál na YouTube, který vás učí o AI a strojovém učení. Index embeddingů obsahuje embeddingy přepisů všech videí na YouTube do října 2023. Pomocí tohoto indexu vytvoříte vyhledávací aplikaci pro náš startup. Aplikace vrací odkaz na místo ve videu, kde se nachází odpověď na otázku. Studenti tak mohou rychle najít potřebné informace.

Následuje příklad sémantického dotazu pro otázku „lze používat rstudio s azure ml?“. Podívejte se na adresu URL YouTube: obsahuje časovou značku, která vás přenese na místo ve videu, kde se nachází odpověď na otázku.

![Sémantický dotaz pro otázku „lze používat rstudio s Azure ML“](../../../translated_images/cs/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Co je sémantické vyhledávání?

Možná vás teď zajímá, co je sémantické vyhledávání. Jde o techniku vyhledávání, která využívá sémantiku neboli význam slov v dotazu a vrací relevantní výsledky.

Tady je příklad sémantického vyhledávání. Představte si, že si chcete koupit auto. Mohli byste hledat „auto mých snů“; sémantické vyhledávání chápe, že `dreaming` nejde o auto, ale spíše si chcete koupit své `ideal` vysněné auto. Sémantické vyhledávání pochopí váš záměr a vrátí relevantní výsledky. Alternativou je `keyword search` vyhledávání, které by doslova hledalo sny o autech a často by vracelo nerelevantní výsledky.

## Co jsou textové embeddingy?

[Textové embeddingy](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) jsou technikou reprezentace textu, která se používá při [zpracování přirozeného jazyka](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Textové embeddingy jsou sémantické číselné reprezentace textu. Pomocí embeddingů lze data reprezentovat způsobem, kterému stroj snadno porozumí. Pro vytváření textových embeddingů existuje mnoho modelů; v této lekci se zaměříme na generování embeddingů pomocí embeddingového modelu OpenAI.

Představte si například, že se následující text nachází v přepisu jedné z epizod kanálu AI Show na YouTube:

```text
Today we are going to learn about Azure Machine Learning.
```

Text bychom předali rozhraní OpenAI Embedding API, které by vrátilo následující embedding sestávající z 1536 čísel, tedy vektor. Každé číslo ve vektoru představuje jiný aspekt textu. Pro stručnost uvádíme prvních 10 čísel vektoru.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Jak se vytváří index embeddingů?

Index embeddingů pro tuto lekci byl vytvořen pomocí řady skriptů v Pythonu. Skripty spolu s pokyny najdete v souboru [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) ve složce „scripts` určené pro tuto lekci. Ke splnění této lekce nemusíte skripty spouštět, protože index embeddingů je pro vás připraven.

Skripty provádějí následující operace:

1. Stáhne se přepis každého videa na YouTube ze seznamu videí [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) .
2. Pomocí [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst)se z prvních 3 minut přepisu videa na YouTube zkusí získat jméno řečníka. Jméno řečníka každého videa se uloží do indexu embeddingů s názvem `embedding_index_3m.json`.
3. Text přepisu se následně rozdělí na úseky po **3 minutách textu**. . Úsek obsahuje přibližně 20 slov z následujícího úseku, aby embedding daného úseku nebyl useknutý a aby měl vyhledávací kontext lepší kvalitu.
4. Každý textový úsek se poté předá rozhraní OpenAI Chat API, které text shrne do 60 slov. Souhrn se také uloží do indexu embeddingů. `embedding_index_3m.json`.
5. Nakonec se text úseku předá rozhraní OpenAI Embedding API. To vrátí vektor 1536 čísel, který reprezentuje sémantický význam úseku. Úsek spolu s vektorem embeddingu OpenAI se uloží do indexu embeddingů. `embedding_index_3m.json`.

### Vektorové databáze

Pro zjednodušení je index embeddingů v této lekci uložen v souboru JSON s názvem `embedding_index_3m.json` a načten do datového rámce Pandas. V produkčním prostředí by však byl uložen ve vektorové databázi, například v [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), abychom uvedli alespoň některé.

## Porozumění kosinové podobnosti

Naučili jsme se o textových embeddinzích; dalším krokem je zjistit, jak je používat k vyhledávání dat, a zejména jak pomocí kosinové podobnosti najít embeddingy nejpodobnější zadanému dotazu.

### Co je kosinová podobnost?

Kosinová podobnost je míra podobnosti mezi dvěma vektory. Setkáte se také s označením `nearest neighbor search`. Chcete-li provést vyhledávání pomocí kosinové podobnosti, musíte _vektorizovat_ text _dotazu_ pomocí OpenAI Embedding API. Pak vypočítáte _kosinovou podobnost_ mezi vektorem dotazu a každým vektorem v indexu embeddingů. Nezapomeňte, že index obsahuje vektor pro každý textový úsek přepisu videa na YouTube. Nakonec výsledky seřadíte podle kosinové podobnosti; textové úseky s nejvyšší kosinovou podobností jsou dotazu nejpodobnější.

Z matematického hlediska měří kosinová podobnost kosinus úhlu mezi dvěma vektory promítnutými do vícerozměrného prostoru. Toto měření je užitečné, protože pokud jsou dva dokumenty kvůli své velikosti daleko od sebe podle euklidovské vzdálenosti, mohou přesto svírat menší úhel, a mít tedy vyšší kosinovou podobnost. Další informace o výpočtech kosinové podobnosti najdete v článku [Kosinová podobnost](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Vytvoření první vyhledávací aplikace

Dále se naučíme vytvářet vyhledávací aplikaci pomocí embeddingů. Studenti budou moci vyhledat video zadáním otázky. Aplikace vrátí seznam videí, která s otázkou souvisejí, a také odkaz na místo ve videu, kde se nachází odpověď.

Pro toto řešení použijte Python 3.12 nebo novější; pro nové prostředí doporučujeme Python 3.14.11. Postupujte podle [průvodce místním nastavením](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) pro Windows, macOS nebo Linux a nainstalujte požadavky této lekce do samostatného prostředí.

## Úkol – vytvoření vyhledávací aplikace, která pomůže studentům

Na začátku této lekce jsme představili náš startup. Nyní je čas umožnit studentům vytvořit vyhledávací aplikaci pro jejich hodnocení.

V tomto úkolu vytvoříte služby Azure OpenAI, které se použijí k vytvoření vyhledávací aplikace. Vytvoříte následující služby Azure OpenAI. K dokončení úkolu budete potřebovat předplatné Azure.

### Spuštění Azure Cloud Shellu

1. Přihlaste se na [portál Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. V pravém horním rohu portálu Azure vyberte ikonu Cloud Shellu.
3. Vyberte **Bash** jako typ prostředí.

#### Vytvoření skupiny prostředků

> V tomto postupu používáme skupinu prostředků s názvem „semantic-video-search“ ve východní části USA.
> Název skupiny prostředků můžete změnit, ale pokud změníte umístění prostředků,
> zkontrolujte [tabulku dostupnosti modelů](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Vytvoření prostředku Azure OpenAI Service

Spuštěním následujícího příkazu v Azure Cloud Shellu vytvořte prostředek Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Získání koncového bodu a klíčů pro použití v této aplikaci

Spuštěním následujících příkazů v Azure Cloud Shellu získejte koncový bod a klíče pro prostředek Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Nasazení embeddingového modelu OpenAI

Spuštěním následujícího příkazu v Azure Cloud Shellu nasaďte embeddingový model OpenAI.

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

## Řešení

Otevřete [notebook s řešením](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) v GitHub Codespaces a postupujte podle pokynů v Jupyter Notebooku.

Po spuštění notebooku budete vyzváni k zadání dotazu. Vstupní pole bude vypadat takto:

![Vstupní pole pro zadání dotazu uživatelem](../../../translated_images/cs/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Skvělá práce! Pokračujte ve studiu

Po dokončení této lekce se podívejte na naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále rozšiřujte své znalosti generativní AI!

Přejděte k lekci 9, kde se podíváme na to, jak [vytvářet aplikace pro generování obrázků](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->