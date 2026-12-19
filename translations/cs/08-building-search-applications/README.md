# Vytvoření vyhledávací aplikace

[![Úvod do generativní umělé inteligence a velkých jazykových modelů](../../../translated_images/cs/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Kliknutím na obrázek výše zobrazíte video k této lekci_

Velké jazykové modely toho umí víc než jen chatovat a generovat text. Pomocí embeddingů lze vytvářet také vyhledávací aplikace. Embeddingy jsou číselné reprezentace dat, známé také jako vektory, které lze použít k sémantickému vyhledávání dat.

V této lekci vytvoříte vyhledávací aplikaci pro náš vzdělávací startup. Náš startup je nezisková organizace, která poskytuje bezplatné vzdělávání studentům v rozvojových zemích. Máme velké množství videí na YouTube, která mohou studenti využít k učení o AI. Chceme vytvořit vyhledávací aplikaci, která studentům umožní najít video na YouTube zadáním otázky.

Student může například zadat „Co jsou Jupyter Notebooks?“ nebo „Co je Azure ML?“ a vyhledávací aplikace mu zobrazí seznam videí na YouTube, která se k otázce vztahují. Ještě lépe: aplikace poskytne odkaz na místo ve videu, kde se nachází odpověď na otázku.

## Úvod

V této lekci se budeme věnovat těmto tématům:

- Sémantické vyhledávání a vyhledávání podle klíčových slov.
- Co jsou textové embeddingy.
- Vytvoření indexu textových embeddingů.
- Vyhledávání v indexu textových embeddingů.

## Cíle výuky

Po absolvování této lekce budete umět:

- Rozlišit sémantické vyhledávání od vyhledávání podle klíčových slov.
- Vysvětlit, co jsou textové embeddingy.
- Vytvořit aplikaci, která pomocí embeddingů vyhledává data.

## Proč vytvářet vyhledávací aplikaci?

Vytvoření vyhledávací aplikace vám pomůže pochopit, jak pomocí embeddingů vyhledávat data. Naučíte se také vytvářet aplikaci, kterou studenti mohou využít k rychlému vyhledávání informací.

Součástí lekce je index embeddingů vytvořený z přepisů videí na YouTube kanálu Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) . AI Show je kanál na YouTube, který vás učí o AI a strojovém učení. Index embeddingů obsahuje embeddingy přepisů všech videí na tomto kanálu až do října 2023. Tento index použijete k vytvoření vyhledávací aplikace pro náš startup. Aplikace zobrazí odkaz na místo ve videu, kde se nachází odpověď na otázku. Studenti tak mohou rychle najít potřebné informace.

Níže je příklad sémantického dotazu na otázku „lze používat rstudio s Azure ML?“. Podívejte se na adresu URL videa na YouTube: obsahuje časovou značku, která vás přenese na místo ve videu, kde se nachází odpověď na otázku.

![Sémantický dotaz na otázku „lze používat rstudio s Azure ML“](../../../translated_images/cs/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Co je sémantické vyhledávání?

Možná vás teď zajímá, co je sémantické vyhledávání. Jde o techniku vyhledávání, která při zobrazování relevantních výsledků využívá sémantiku neboli význam slov v dotazu.

Tady je příklad sémantického vyhledávání. Představte si, že si chcete koupit auto. Mohli byste hledat výraz „moje vysněné auto“; sémantické vyhledávání pochopí, že nehledáte `dreaming` auto, ale že si chcete koupit své vysněné `ideal` auto. Sémantické vyhledávání pochopí váš záměr a zobrazí relevantní výsledky. Alternativou je `keyword search` doslovné vyhledávání, které by hledalo sny o autech a často by zobrazilo nerelevantní výsledky.

## Co jsou textové embeddingy?

[Textové embeddingy](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) jsou technikou reprezentace textu používanou při [zpracování přirozeného jazyka](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Textové embeddingy jsou sémantické číselné reprezentace textu. Pomocí embeddingů lze reprezentovat data tak, aby jim počítač snadno porozuměl. Pro vytváření textových embeddingů existuje mnoho modelů; v této lekci se zaměříme na generování embeddingů pomocí modelu OpenAI Embedding Model.

Představte si například, že následující text pochází z přepisu některé epizody kanálu AI Show na YouTube:

```text
Today we are going to learn about Azure Machine Learning.
```

Text bychom předali rozhraní OpenAI Embedding API, které by vrátilo následující embedding tvořený 1536 čísly, tedy vektorem. Každé číslo ve vektoru představuje jiný aspekt textu. Pro stručnost uvádíme prvních 10 čísel vektoru.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Jak se vytváří index embeddingů?

Index embeddingů pro tuto lekci byl vytvořen pomocí několika skriptů v Pythonu. Skripty i pokyny najdete v souboru [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) ve složce „scripts` pro tuto lekci. Ke splnění lekce nemusíte tyto skripty spouštět, protože index embeddingů máte k dispozici.

Skripty provádějí následující operace:

1. Stáhne se přepis každého videa na YouTube ze seznamu videí [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) .
2. Pomocí [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst)se z prvních 3 minut přepisu videa na YouTube zkusí extrahovat jméno řečníka. Jméno řečníka každého videa se uloží do indexu embeddingů nazvaného `embedding_index_3m.json`.
3. Text přepisu se poté rozdělí na **tříminutové textové úseky**. . Každý úsek se překrývá s následujícím přibližně o 20 slov, aby se embedding úseku nepřerušil a aby měl vyhledávací kontext lepší kvalitu.
4. Každý textový úsek se poté předá rozhraní OpenAI Chat API, které text shrne do 60 slov. Shrnutí se také uloží do indexu embeddingů. `embedding_index_3m.json`.
5. Nakonec se text úseku předá rozhraní OpenAI Embedding API. To vrátí vektor o 1536 číslech, která reprezentují sémantický význam úseku. Úsek i vektor OpenAI Embedding se uloží do indexu embeddingů. `embedding_index_3m.json`.

### Vektorové databáze

Pro zjednodušení této lekce je index embeddingů uložen v souboru JSON s názvem `embedding_index_3m.json` a načítá se do datového rámce Pandas. V produkčním prostředí by se však index embeddingů ukládal do vektorové databáze, například [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), abychom uvedli alespoň několik příkladů.

## Porozumění kosinové podobnosti

Už jsme se seznámili s textovými embeddingy. Dalším krokem je naučit se je používat k vyhledávání dat a konkrétně k nalezení embeddingů, které se nejvíce podobají zadanému dotazu. K tomu slouží kosinová podobnost.

### Co je kosinová podobnost?

Kosinová podobnost je míra podobnosti dvou vektorů; můžete se také setkat s označením `nearest neighbor search`. K vyhledávání pomocí kosinové podobnosti potřebujete _vektorizovat_ pomocí rozhraní OpenAI Embedding API _text dotazu_ . Poté vypočítáte _kosinovou podobnost_ mezi vektorem dotazu a každým vektorem v indexu embeddingů. Nezapomeňte, že index embeddingů obsahuje vektor pro každý textový úsek přepisu videa na YouTube. Nakonec výsledky seřadíte podle kosinové podobnosti. Textové úseky s nejvyšší kosinovou podobností jsou dotazu nejpodobnější.

Z matematického hlediska měří kosinová podobnost kosinus úhlu mezi dvěma vektory promítnutými do vícerozměrného prostoru. Toto měření je užitečné, protože dva dokumenty mohou být kvůli své velikosti daleko od sebe podle euklidovské vzdálenosti, a přesto mezi nimi může být menší úhel, a tedy vyšší kosinová podobnost. Další informace o výpočtech kosinové podobnosti najdete v článku [Kosinová podobnost](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Vytvoření první vyhledávací aplikace

Nyní se naučíme vytvořit vyhledávací aplikaci pomocí embeddingů. Studenti budou moci vyhledávat videa zadáním otázky. Aplikace jim zobrazí seznam videí, která se k otázce vztahují. Poskytne také odkaz na místo ve videu, kde se nachází odpověď na otázku.

Pro toto řešení použijte Python 3.12 nebo novější; pro nové prostředí doporučujeme Python 3.14.11. Postupujte podle [pokynů k místnímu nastavení](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) pro Windows, macOS nebo Linux a nainstalujte požadavky této lekce do samostatného prostředí.

## Úkol – vytvoření vyhledávací aplikace pro studenty

Na začátku této lekce jsme představili náš startup. Nyní je čas umožnit studentům vytvořit vyhledávací aplikaci, která jim pomůže s přípravou na hodnocení.

V tomto úkolu vytvoříte služby Azure OpenAI, které se použijí k sestavení vyhledávací aplikace. Budete potřebovat předplatné Azure. Vytvoříte následující služby Azure OpenAI.

### Spuštění Azure Cloud Shellu

1. Přihlaste se k [portálu Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. V pravém horním rohu portálu Azure vyberte ikonu Cloud Shell.
3. Jako typ prostředí vyberte **Bash** .

#### Vytvoření skupiny prostředků

> V tomto návodu používáme skupinu prostředků s názvem „semantic-video-search“ ve východní části USA.
> Název skupiny prostředků můžete změnit. Pokud však změníte umístění prostředků,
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

Otevřete [sešit s řešením](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) v GitHub Codespaces a postupujte podle pokynů v sešitu Jupyter.

Po spuštění sešitu budete vyzváni k zadání dotazu. Vstupní pole bude vypadat takto:

![Vstupní pole pro zadání dotazu uživatelem](../../../translated_images/cs/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Skvělá práce! Pokračujte v učení

Po absolvování této lekce se podívejte na naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále si rozšiřujte znalosti o generativní AI.!

Přejděte k lekci 9, kde se podíváme na to, jak [vytvářet aplikace pro generování obrázků](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->