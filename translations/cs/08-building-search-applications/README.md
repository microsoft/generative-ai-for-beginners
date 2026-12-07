# Vytvoření vyhledávacích aplikací

[![Úvod do generativní AI a velkých jazykových modelů](../../../translated_images/cs/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Kliknutím na obrázek výše zobrazíte video k této lekci_

LLM toho umí víc než jen chatovat a generovat text. Pomocí embeddingů je možné vytvářet také vyhledávací aplikace. Embeddingy jsou číselná znázornění dat, známá také jako vektory, a lze je použít k sémantickému vyhledávání dat.

V této lekci vytvoříte vyhledávací aplikaci pro náš vzdělávací startup. Náš startup je nezisková organizace, která poskytuje bezplatné vzdělávání studentům v rozvojových zemích. Náš startup má velké množství videí na YouTube, která mohou studenti využít k tomu, aby se dozvěděli o AI. Náš startup chce vytvořit vyhledávací aplikaci, která studentům umožní vyhledat video na YouTube zadáním otázky.

Student může například zadat „Co jsou Jupyter Notebooky?“ nebo „Co je Azure ML?“ a vyhledávací aplikace mu vrátí seznam videí na YouTube, která s otázkou souvisejí. A ještě lépe: vyhledávací aplikace vrátí odkaz na místo ve videu, kde se nachází odpověď na otázku.

## Úvod

V této lekci se budeme věnovat:

- Sémantickému a klíčovému vyhledávání.
- Textovým embeddingům.
- Vytvoření indexu textových embeddingů.
- Vyhledávání v indexu textových embeddingů.

## Cíle učení

Po dokončení této lekce budete umět:

- Rozlišit sémantické a klíčové vyhledávání.
- Vysvětlit, co jsou textové embeddingy.
- Vytvořit aplikaci, která pomocí embeddingů vyhledává data.

## Proč vytvářet vyhledávací aplikaci?

Vytvoření vyhledávací aplikace vám pomůže porozumět tomu, jak pomocí embeddingů vyhledávat data. Naučíte se také vytvářet vyhledávací aplikaci, kterou mohou studenti využívat k rychlému vyhledávání informací.

Tato lekce obsahuje index embeddingů vytvořený z přepisů videí na YouTube na kanálu Microsoftu [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1). AI Show je kanál na YouTube, který vás učí o AI a strojovém učení. Index embeddingů obsahuje embeddingy všech přepisů videí na YouTube až do října 2023. Tento index využijete k vytvoření vyhledávací aplikace pro náš startup. Vyhledávací aplikace vrací odkaz na místo ve videu, kde se nachází odpověď na otázku. Studenti tak mohou rychle najít potřebné informace.

Následuje příklad sémantického dotazu pro otázku „lze používat rstudio s azure ml?“. Podívejte se na URL videa na YouTube: uvidíte, že obsahuje časovou značku, která vás přenese na místo ve videu, kde se nachází odpověď na otázku.

![Sémantický dotaz pro otázku „lze používat rstudio s Azure ML“](../../../translated_images/cs/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Co je sémantické vyhledávání?

Možná vás teď zajímá, co je sémantické vyhledávání. Sémantické vyhledávání je technika vyhledávání, která využívá sémantiku neboli význam slov v dotazu, aby vracela relevantní výsledky.

Tady je příklad sémantického vyhledávání. Představte si, že si chcete koupit auto a hledáte „auto mých snů“. Sémantické vyhledávání chápe, že `dreaming` o autě, ale že si chcete koupit své `ideal` auto. Rozumí vašemu záměru a vrací relevantní výsledky. Alternativou je `keyword search`, které by doslova hledalo sny o autech a často by vracelo nerelevantní výsledky.

## Co jsou textové embeddingy?

[Textové embeddingy](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) jsou technika reprezentace textu používaná při [zpracování přirozeného jazyka](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Textové embeddingy jsou sémantická číselná znázornění textu. Pomocí embeddingů se data reprezentují způsobem, kterému stroj snadno porozumí. Pro vytváření textových embeddingů existuje mnoho modelů; v této lekci se zaměříme na generování embeddingů pomocí modelu OpenAI Embedding.

Tady je příklad: představte si, že následující text pochází z přepisu jedné z epizod na kanálu AI Show na YouTube:

```text
Today we are going to learn about Azure Machine Learning.
```

Text bychom předali rozhraní OpenAI Embedding API a to by vrátilo následující embedding složený z 1536 čísel, tedy vektor. Každé číslo ve vektoru představuje jiný aspekt textu. Pro stručnost uvádíme prvních 10 čísel vektoru.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Jak se vytváří index embeddingů?

Index embeddingů pro tuto lekci byl vytvořen pomocí série skriptů v Pythonu. Skripty a pokyny najdete v souboru [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) ve složce 'scripts` pro tuto lekci. K dokončení lekce nemusíte tyto skripty spouštět, protože index embeddingů je pro vás připraven.

Skripty provádějí následující operace:

1. Stáhne se přepis každého videa na YouTube v seznamu videí [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1).
2. Pomocí [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst) se provede pokus o získání jména řečníka z prvních 3 minut přepisu videa na YouTube. Jméno řečníka pro každé video se uloží do indexu embeddingů s názvem `embedding_index_3m.json`.
3. Text přepisu se pak rozdělí na **textové úseky o délce 3 minut**. Každý úsek obsahuje přibližně 20 slov, která se překrývají s následujícím úsekem, aby se embedding úseku neusekl a aby se zlepšil kontext při vyhledávání.
4. Každý textový úsek se pak předá rozhraní OpenAI Chat API, které text shrne do 60 slov. Shrnutí se také uloží do indexu embeddingů `embedding_index_3m.json`.
5. Nakonec se text úseku předá rozhraní OpenAI Embedding API. Toto rozhraní vrátí vektor o 1536 číslech, který představuje sémantický význam úseku. Úsek spolu s vektorem OpenAI Embedding se uloží do indexu embeddingů `embedding_index_3m.json`.

### Vektorové databáze

Pro zjednodušení lekce je index embeddingů uložen v souboru JSON s názvem `embedding_index_3m.json` a načten do objektu Pandas DataFrame. V produkčním prostředí by se však index embeddingů ukládal do vektorové databáze, například [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst) nebo [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), abychom jmenovali alespoň některé.

## Porozumění kosinové podobnosti

Seznámili jsme se s textovými embeddingy; dalším krokem je naučit se, jak je použít k vyhledávání dat, a zejména jak pomocí kosinové podobnosti najít embeddingy, které jsou nejpodobnější danému dotazu.

### Co je kosinová podobnost?

Kosinová podobnost je míra podobnosti mezi dvěma vektory; můžete se také setkat s označením `nearest neighbor search`. Chcete-li provést vyhledávání pomocí kosinové podobnosti, musíte pomocí rozhraní OpenAI Embedding API vytvořit _vektorizaci_ textu _dotazu_. Poté vypočítejte _kosinovou podobnost_ mezi vektorem dotazu a každým vektorem v indexu embeddingů. Nezapomeňte, že index embeddingů obsahuje vektor pro každý textový úsek přepisu videa na YouTube. Nakonec seřaďte výsledky podle kosinové podobnosti; textové úseky s nejvyšší kosinovou podobností jsou dotazu nejpodobnější.

Z matematického hlediska kosinová podobnost měří kosinus úhlu mezi dvěma vektory promítnutými do vícerozměrného prostoru. Toto měření je užitečné, protože dva dokumenty mohou být kvůli své velikosti daleko od sebe podle euklidovské vzdálenosti, a přesto mezi nimi může být menší úhel, a tedy vyšší kosinová podobnost. Další informace o rovnicích kosinové podobnosti najdete na stránce [Cosine similarity](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Vytvoření první vyhledávací aplikace

Dále se naučíme vytvořit vyhledávací aplikaci pomocí embeddingů. Aplikace umožní studentům vyhledat video zadáním otázky. Vrátí seznam videí, která s otázkou souvisejí. Aplikace také vrátí odkaz na místo ve videu, kde se nachází odpověď na otázku.

Toto řešení bylo vytvořeno a otestováno v systémech Windows 11, macOS a Ubuntu 22.04 s použitím Pythonu 3.10 nebo novějšího. Python si můžete stáhnout z [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst).

## Zadání – vytvoření vyhledávací aplikace pro studenty

Na začátku této lekce jsme představili náš startup. Teď je čas umožnit studentům vytvořit vyhledávací aplikaci, kterou využijí při svých hodnoceních.

V tomto zadání vytvoříte služby Azure OpenAI, které se použijí k vytvoření vyhledávací aplikace. Vytvoříte následující služby Azure OpenAI. K dokončení zadání budete potřebovat předplatné Azure.

### Spuštění Azure Cloud Shellu

1. Přihlaste se k [portálu Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Vyberte ikonu Cloud Shell v pravém horním rohu portálu Azure.
3. Jako typ prostředí vyberte **Bash**.

#### Vytvoření skupiny prostředků

> V těchto pokynech používáme skupinu prostředků s názvem „semantic-video-search“ v oblasti East US.
> Název skupiny prostředků můžete změnit, ale při změně umístění prostředků
> zkontrolujte [tabulku dostupnosti modelů](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Vytvoření prostředku Azure OpenAI Service

V Azure Cloud Shellu spusťte následující příkaz a vytvořte prostředek Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Získání koncového bodu a klíčů pro použití v této aplikaci

V Azure Cloud Shellu spusťte následující příkazy a získejte koncový bod a klíče prostředku Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Nasazení modelu OpenAI Embedding

V Azure Cloud Shellu spusťte následující příkaz a nasaďte model OpenAI Embedding.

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

Otevřete [poznámkový blok s řešením](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) v GitHub Codespaces a postupujte podle pokynů v poznámkovém bloku Jupyter.

Po spuštění poznámkového bloku budete vyzváni k zadání dotazu. Vstupní pole bude vypadat takto:

![Vstupní pole pro zadání dotazu](../../../translated_images/cs/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Skvělá práce! Pokračujte v učení

Po dokončení této lekce navštivte naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále si rozšiřujte své znalosti generativní AI!

Přejděte na lekci 9, kde se podíváme na to, jak [vytvářet aplikace pro generování obrázků](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->