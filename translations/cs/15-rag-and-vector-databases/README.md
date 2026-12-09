# Retrieval Augmented Generation (RAG) a vektorové databáze

[![Retrieval Augmented Generation (RAG) a vektorové databáze](../../../translated_images/cs/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

V lekci o vyhledávacích aplikacích jsme se krátce naučili, jak integrovat vlastní data do velkých jazykových modelů (LLM). V této lekci se podrobněji podíváme na koncept ukotvení dat ve vaší aplikaci LLM, na mechanismy tohoto procesu a na metody ukládání dat, včetně vektorových reprezentací i textu.

> **Video bude brzy k dispozici**

## Úvod

V této lekci se budeme věnovat následujícím tématům:

- Úvod do RAG, jeho významu a důvodů, proč se používá v AI (umělé inteligenci).

- Pochopení toho, co jsou vektorové databáze, a vytvoření jedné pro naši aplikaci.

- Praktický příklad integrace RAG do aplikace.

## Cíle výuky

Po dokončení této lekce budete schopni:

- Vysvětlit význam RAG při vyhledávání a zpracování dat.

- Nastavit aplikaci RAG a ukotvit LLM pomocí vlastních dat

- Efektivně integrovat RAG a vektorové databáze do aplikací LLM.

## Náš scénář: vylepšení našich LLM pomocí vlastních dat

V této lekci chceme do vzdělávacího startupu přidat vlastní poznámky, aby chatbot získal více informací o různých předmětech. Díky těmto poznámkám se budou studenti moci lépe učit a porozumět různým tématům, což jim usnadní přípravu na zkoušky. Pro vytvoření našeho scénáře použijeme:

- `Azure OpenAI:` LLM, který použijeme k vytvoření chatbota

- `AI for beginners' lesson on Neural Networks`: data, na jejichž základě ukotvíme naše LLM

- `Azure AI Search` a vektorovou databázi `Azure Cosmos DB:` k ukládání našich dat a vytvoření vyhledávacího indexu

Uživatelé budou moci ze svých poznámek vytvářet cvičné kvízy a kartičky k opakování a shrnovat tyto poznámky do stručných přehledů. Začněme tím, že se podíváme, co je RAG a jak funguje:

## Retrieval Augmented Generation (RAG)

Chatbot využívající LLM zpracovává uživatelské prompty a vytváří odpovědi. Je navržen tak, aby byl interaktivní a zapojoval se s uživateli do konverzací o široké škále témat. Jeho odpovědi jsou však omezeny poskytnutým kontextem a daty, na kterých byl původně natrénován. Například znalosti GPT-4 končí v září 2021, což znamená, že nezná události, ke kterým došlo po tomto datu. Data používaná k trénování LLM navíc neobsahují důvěrné informace, jako jsou osobní poznámky nebo produktová příručka společnosti.

### Jak funguje RAG (Retrieval Augmented Generation)

![nákres znázorňující fungování RAG](../../../translated_images/cs/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Představte si, že chcete nasadit chatbota, který vytváří kvízy z vašich poznámek. Budete potřebovat připojení ke znalostní bázi. Právě zde přichází na pomoc RAG. RAG funguje následovně:

- **Znalostní báze:** Před vyhledáváním je třeba tyto dokumenty načíst a předzpracovat. Obvykle se velké dokumenty rozdělí na menší části, převedou na textové vektorové reprezentace a uloží do databáze.

- **Dotaz uživatele:** uživatel položí otázku

- **Vyhledávání:** Když uživatel položí otázku, model pro tvorbu vektorových reprezentací vyhledá v naší znalostní bázi relevantní informace, které poskytnou další kontext začleněný do promptu.

- **Rozšířené generování:** LLM vylepší svou odpověď na základě vyhledaných dat. Díky tomu může být vygenerovaná odpověď založena nejen na předem natrénovaných datech, ale také na relevantních informacích z přidaného kontextu. Vyhledaná data slouží k rozšíření odpovědí LLM. LLM poté odpoví na otázku uživatele.

![Diagram znázorňující architekturu RAG](../../../translated_images/cs/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG kombinuje vyhledávač s generátorem: dotaz se převede na vektor, porovná se s indexem dokumentů, aby se našly relevantní textové části, a tyto části se předají jako kontext LLM, které vygeneruje odpověď. Vyhledávač a generátor mohou používat různé modely; RAG nevyžaduje transformátor typu encoder-decoder.

Podle navrhovaného článku [Retrieval-Augmented Generation for Knowledge intensive NLP (software pro zpracování přirozeného jazyka) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) existují při implementaci RAG dva přístupy:

- **_RAG-Sequence_** – využití vyhledaných dokumentů k předpovědi co nejlepší odpovědi na uživatelský dotaz

- **RAG-Token** – využití dokumentů ke generování dalšího tokenu a následné vyhledání dokumentů pro zodpovězení uživatelského dotazu

### Proč používat RAG?

- **Bohatší informace:** zajišťuje, že textové odpovědi jsou aktuální. Zlepšuje tak výkon u úloh specifických pro danou oblast tím, že zpřístupňuje interní znalostní bázi.

- Omezuje vymýšlení informací tím, že využívá **ověřitelná data** ve znalostní bázi a poskytuje jimi kontext k uživatelským dotazům.

- Je **nákladově efektivní**, protože je ekonomičtější než dolaďování LLM

## Vytvoření znalostní báze

Naše aplikace vychází z našich osobních dat, konkrétně z lekce o neuronových sítích v kurikulu AI for Beginners.

### Vektorové databáze

Vektorová databáze je na rozdíl od tradičních databází specializovaná databáze určená k ukládání, správě a vyhledávání vektorových reprezentací. Ukládá číselné reprezentace dokumentů. Převod dat na číselné vektorové reprezentace usnadňuje našemu systému AI jejich pochopení a zpracování.

Protože počet vstupních tokenů pro LLM je omezený, před převodem na vektorové reprezentace dokumenty rozdělíme na části. Pokud pracujete s velkými dokumenty nebo dlouhými texty, můžete je rozdělit podle očekávaných dotazů. Rozdělení lze provést na úrovni vět nebo odstavců. Protože význam částí závisí na okolních slovech, můžete k části přidat další kontext, například název dokumentu nebo text před ní či za ní. Data můžete rozdělit takto:

Mezi oblíbené vektorové databáze patří Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant a DeepLake. Model Azure Cosmos DB můžete vytvořit pomocí Azure CLI tímto příkazem:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Od textu k vektorovým reprezentacím

Než data uložíme, musíme je převést na vektorové reprezentace a teprve potom je uložit do databáze. Pokud pracujete s velkými dokumenty nebo dlouhými texty, můžete je rozdělit podle dotazů, které očekáváte. Rozdělení lze provést na úrovni vět nebo odstavců. Protože význam částí vychází ze slov v jejich okolí, můžete k části přidat další kontext, například název dokumentu nebo text před ní či za ní. Data můžete rozdělit například takto:

```python
def split_text(text, max_length, min_length):
    words = text.split()
    chunks = []
    current_chunk = []

    for word in words:
        current_chunk.append(word)
        if len(' '.join(current_chunk)) < max_length and len(' '.join(current_chunk)) > min_length:
            chunks.append(' '.join(current_chunk))
            current_chunk = []

    # If the last chunk didn't reach the minimum length, add it anyway
    if current_chunk:
        chunks.append(' '.join(current_chunk))

    return chunks
```

Po rozdělení můžeme text převést na vektorové reprezentace pomocí různých modelů. Můžete použít například word2vec, ada-002 od OpenAI, Azure Computer Vision a mnoho dalších. Výběr modelu závisí na používaných jazycích, typu kódovaného obsahu (text/obrázky/zvuk), velikosti vstupu, který dokáže zakódovat, a délce výstupní vektorové reprezentace.

Příklad textu převedeného na vektorovou reprezentaci pomocí modelu `text-embedding-ada-002` od OpenAI:
![vektorová reprezentace slova cat](../../../translated_images/cs/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Vyhledávání a vektorové vyhledávání

Když uživatel položí otázku, vyhledávač ji pomocí kodéru dotazů převede na vektor a poté v našem indexu vyhledávání dokumentů hledá relevantní vektory v dokumentech, které souvisejí se vstupem. Následně převede vstupní vektor i vektory dokumentů na text a předá je LLM.

### Vyhledávání

K vyhledávání dochází, když se systém snaží rychle najít v indexu dokumenty, které splňují kritéria vyhledávání. Cílem vyhledávače je získat dokumenty, které poslouží jako kontext a ukotví LLM ve vašich datech.

V naší databázi lze vyhledávat několika způsoby, například:

- **Vyhledávání podle klíčových slov** – používá se k hledání textu

- **Vektorové vyhledávání** – převádí dokumenty z textu na vektorové reprezentace pomocí modelů pro tvorbu vektorových reprezentací, což umožňuje **sémantické vyhledávání** na základě významu slov. Vyhledávání probíhá dotazováním na dokumenty, jejichž vektorové reprezentace jsou nejblíže uživatelské otázce.

- **Hybridní vyhledávání** – kombinace vyhledávání podle klíčových slov a vektorového vyhledávání.

Problém při vyhledávání nastává, když databáze neobsahuje odpověď podobnou dotazu. Systém pak vrátí nejlepší informace, které dokáže najít. Můžete však použít postupy, jako je nastavení maximální vzdálenosti pro relevanci nebo hybridní vyhledávání, které kombinuje klíčová slova a vektorové vyhledávání. V této lekci použijeme hybridní vyhledávání, tedy kombinaci vektorového vyhledávání a vyhledávání podle klíčových slov. Data uložíme do datového rámce se sloupci obsahujícími části textu i jejich vektorové reprezentace.

### Vektorová podobnost

Vyhledávač prohledá znalostní databázi a najde vektorové reprezentace, které jsou blízko u sebe – tedy nejbližší sousedy –, protože představují podobné texty. V tomto scénáři se po odeslání dotazu uživatelem nejprve vytvoří jeho vektorová reprezentace a ta se následně porovná s podobnými reprezentacemi. Nejčastěji používanou metrikou pro porovnání vektorové podobnosti je kosinová podobnost, která vychází z úhlu mezi dvěma vektory.

K měření podobnosti lze použít i další metriky, například eukleidovskou vzdálenost, což je přímá vzdálenost mezi koncovými body vektorů, a skalární součin, který měří součet součinů odpovídajících prvků ve dvou vektorech.

### Vyhledávací index

Před vyhledáváním musíme pro naši znalostní bázi vytvořit vyhledávací index. Index bude uchovávat naše vektorové reprezentace a umožní rychle vyhledat nejpodobnější části i ve velké databázi. Index můžeme vytvořit lokálně pomocí:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Změna pořadí výsledků

Po dotazování databáze bude možná potřeba seřadit výsledky od nejrelevantnějších. LLM pro změnu pořadí využívá strojové učení ke zlepšení relevance výsledků vyhledávání tím, že je seřadí od nejrelevantnějších. Při použití Azure AI Search se o změnu pořadí automaticky postará sémantický přerovnávač. Příklad fungování změny pořadí pomocí nejbližších sousedů:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Volitelné cvičení: odmítání otázek bez podpůrných pasáží

Výše uvedený index používá výchozí eukleidovskou vzdálenost: **čím menší vzdálenost, tím lépe**. `kneighbors` stále vrací nejbližší pasáže, i když žádná z nich neodpovídá na otázku. Zkuste před použitím těchto pasáží nastavit maximální vzdálenost:

1. Vytvořte označenou kalibrační sadu s několika otázkami, na které lze odpovědět pomocí dat z lekce, například „Jaký typ klasifikace provádí perceptron?“ a „O kterých rámcích neuronových sítí se v lekci hovoří?“, a několika záměrně nepodloženými otázkami, například „Jaké je hlavní město Japonska?“ a „Jak upéct kváskový chléb?“. Zkontrolujte zdrojové pasáže a ověřte označení.
2. Vytvořte vektorovou reprezentaci každé otázky pomocí `create_embeddings`, dotazujte `nbrs.kneighbors([query_vector])` a zaznamenejte nejbližší vzdálenost (`distances[0][0]`) spolu s jejím označením. Porovnejte vzdálenosti a z těchto označených příkladů vyberte maximální hodnotu; hodnoty se mohou překrývat, proto zvažte případy, kdy jsou odmítnuty podložené otázky nebo přijaty nepodložené otázky.
3. Otestujte zvolenou maximální hodnotu na samostatných podložených a nepodložených otázkách, které nebyly použity ke kalibraci. Prohlédněte si vyhledané pasáže a porovnejte rozhodnutí s označeními. Pokud jsou výsledky špatné, upravte kalibrační sadu a znovu proveďte vyhodnocení na nových odložených otázkách.
4. Jako rozšíření níže uvedeného chatbota spárujte každou vrácenou vzdálenost s jejím indexem a zahrňte pouze části, jejichž vzdálenost je **menší nebo rovna** vaší maximální hodnotě. Pokud žádná část podmínku nesplňuje, před voláním modelu vraťte zprávu, například „V poskytnutých dokumentech není dostatek důkazů k zodpovězení této otázky.“ Jinak použijte jako kontext pouze části splňující podmínku.

Vzdálenost je heuristika, nikoli důkaz, že pasáž odpovídá na otázku. Pokud se změní korpus nebo vektorové reprezentace, znovu stanovte maximální hodnotu; nepoužívejte práh z jiné metriky vzdálenosti či podobnosti.

## Propojení všech částí

Posledním krokem je zapojit do procesu naše LLM, abychom získali odpovědi ukotvené v našich datech. Můžeme to implementovat následovně:

```python
user_input = "what is a perceptron?"

def chatbot(user_input):
    # Convert the question to a query vector
    query_vector = create_embeddings(user_input)

    # Find the most similar documents
    distances, indices = nbrs.kneighbors([query_vector])

    # add documents to query  to provide context
    history = []
    for index in indices[0]:
        history.append(flattened_df['chunks'].iloc[index])

    # combine the history and the user input
    history.append(user_input)

    # create a message object
    messages=[
        {"role": "system", "content": "You are an AI assistant that helps with AI questions."},
        {"role": "user", "content": "\n\n".join(history) }
    ]

    # use the Responses API to generate a response
    response = client.responses.create(
        model="gpt-5-mini",
        max_output_tokens=800,
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Vyhodnocení naší aplikace

### Metriky vyhodnocení

- Kvalita poskytovaných odpovědí – ověřte, zda zní přirozeně, plynule a lidsky

- Ukotvenost v datech: vyhodnoťte, zda odpověď vychází z poskytnutých dokumentů

- Relevance: vyhodnoťte, zda odpověď odpovídá položené otázce a souvisí s ní

- Plynulost – zda je odpověď gramaticky smysluplná

## Případy použití RAG (Retrieval Augmented Generation) a vektorových databází

RAG může vylepšit vaši aplikaci v mnoha různých případech použití, například:

- Otázky a odpovědi: ukotvení chatu ve firemních datech, aby jej zaměstnanci mohli využívat k pokládání otázek.

- Doporučovací systémy: můžete vytvořit systém, který vyhledává nejpodobnější položky, například filmy, restaurace a mnoho dalšího.

- Chatboty: můžete ukládat historii chatu a přizpůsobovat konverzaci podle uživatelských dat.

- Vyhledávání obrázků na základě vektorových reprezentací, užitečné při rozpoznávání obrázků a detekci anomálií.

## Shrnutí

V této lekci jsme probrali základy RAG, od přidávání dat do aplikace přes zpracování dotazu až po generování odpovědi. Rámce, jako jsou Semantic Kernel a LangChain, mohou pomoci s organizací procesů vyhledávání. Pokud vaše aplikace potřebuje agenta, který rozhoduje, kdy vyhledat informace nebo zavolat jiné nástroje, pokračujte lekcí [Lekce 17: Vytváření agentů AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), která využívá Microsoft Agent Framework a Microsoft Foundry.

## Zadání

Ve studiu tématu Retrieval Augmented Generation (RAG) můžete pokračovat vytvořením:

- Frontendu aplikace pomocí frameworku dle vlastního výběru

- Využijte framework LangChain nebo Semantic Kernel a vytvořte svou aplikaci znovu.

Gratulujeme k dokončení lekce 👏.

## Učení zde nekončí, pokračujte dál

Po dokončení této lekce se podívejte na naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a pokračujte v rozšiřování svých znalostí generativní AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->