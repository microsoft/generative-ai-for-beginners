# Generování rozšířené o vyhledávání (RAG) a vektorové databáze

[![Generování rozšířené o vyhledávání (RAG) a vektorové databáze](../../../translated_images/cs/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

V lekci o vyhledávacích aplikacích jsme se krátce naučili, jak integrovat vlastní data do velkých jazykových modelů (LLM). V této lekci se podrobněji zaměříme na koncept ukotvení dat v aplikaci LLM, na průběh tohoto procesu a na metody ukládání dat, včetně vektorových reprezentací i textu.

> **Video bude brzy k dispozici**

## Úvod

V této lekci probereme následující témata:

- Úvod do RAG, jeho význam a důvody, proč se používá v AI (umělé inteligenci).

- Pochopíte, co jsou vektorové databáze, a vytvoříte jednu pro naši aplikaci.

- Praktický příklad integrace RAG do aplikace.

## Cíle výuky

Po dokončení této lekce budete umět:

- Vysvětlit význam RAG při získávání a zpracování dat.

- Nastavit aplikaci RAG a ukotvit LLM ve vlastních datech

- Efektivně integrovat RAG a vektorové databáze do aplikací LLM.

## Náš scénář: rozšíření našich LLM o vlastní data

V této lekci chceme do vzdělávacího startupu přidat vlastní poznámky, aby chatbot získal více informací o různých předmětech. Díky těmto poznámkám se studenti budou moci lépe učit a porozumět různým tématům, což jim usnadní přípravu na zkoušky. Pro náš scénář použijeme:

- `Azure OpenAI:` LLM, který použijeme k vytvoření chatbota

- `AI for beginners' lesson on Neural Networks`: budou to data, na která ukotvíme náš LLM

- `Azure AI Search` a `Azure Cosmos DB:` vektorovou databázi pro ukládání dat a vytvoření vyhledávacího indexu

Uživatelé budou moci ze svých poznámek vytvářet cvičné kvízy a kartičky k opakování a shrnout si je do stručných přehledů. Začněme tím, co je RAG a jak funguje:

## Generování rozšířené o vyhledávání (RAG)

Chatbot využívající LLM zpracovává uživatelské výzvy a generuje odpovědi. Je navržen tak, aby s uživateli interaktivně komunikoval o široké škále témat. Jeho odpovědi jsou však omezené kontextem, který má k dispozici, a daty, na nichž byl původně natrénován. Například znalosti GPT-4 končí v září 2021, takže nezná události, které nastaly později. Trénovací data LLM navíc neobsahují důvěrné informace, jako jsou osobní poznámky nebo produktová příručka společnosti.

### Jak funguje RAG (generování rozšířené o vyhledávání) ?

![nákres znázorňující fungování RAG](../../../translated_images/cs/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Představte si, že chcete nasadit chatbota, který vytváří kvízy z vašich poznámek. Budete ho proto muset propojit se znalostní bází. Tady přichází na pomoc RAG. Funguje následovně:

- **Znalostní báze:** Před vyhledáváním je třeba tyto dokumenty načíst a předzpracovat. Obvykle se velké dokumenty rozdělí na menší části, převedou na textové vektorové reprezentace a uloží do databáze.

- **Uživatelský dotaz:** uživatel položí otázku

- **Vyhledávání:** Když uživatel položí otázku, model pro tvorbu vektorových reprezentací vyhledá v naší znalostní bázi relevantní informace, které poskytnou další kontext pro výzvu.

- **Generování rozšířené o kontext:** LLM vylepší svou odpověď na základě získaných dat. Díky tomu může odpověď vycházet nejen z předtrénovacích dat, ale také z relevantních informací v doplněném kontextu. Získaná data rozšiřují odpovědi LLM. LLM pak odpoví na uživatelovu otázku.

![Diagram znázorňující architekturu RAG](../../../translated_images/cs/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG kombinuje vyhledávací modul s generátorem: dotaz se převede na vektor, porovná se s indexem dokumentů, aby se našly relevantní textové části, a ty se předají LLM jako kontext pro vytvoření odpovědi. Vyhledávací modul a generátor mohou používat různé modely; RAG nevyžaduje transformátor typu enkodér-dekodér.

Dva přístupy k implementaci RAG podle navrhované studie: [Generování rozšířené o vyhledávání pro úlohy zpracování přirozeného jazyka náročné na znalosti (software pro zpracování přirozeného jazyka) úlohy](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) jsou:

- **_RAG-Sequence_** využívá získané dokumenty k předpovědi co nejlepší odpovědi na uživatelský dotaz

- **RAG-Token** využívá dokumenty ke generování dalšího tokenu a poté je znovu vyhledá, aby odpověděl na uživatelský dotaz

### Proč používat RAG? 

- **Bohatství informací:** zajišťuje, že jsou textové odpovědi aktuální. Zlepšuje tak výkon při úlohách specifických pro danou oblast, protože využívá interní znalostní bázi.

- Omezuje vymýšlení informací tím, že využívá **ověřitelná data** ve znalostní bázi, která poskytují kontext pro uživatelské dotazy.

- Je **cenově výhodný** protože je úspornější než doladění LLM

## Vytvoření znalostní báze

Naše aplikace vychází z našich osobních dat, konkrétně z lekce o neuronových sítích v kurikulu AI for Beginners.

### Vektorové databáze

Vektorová databáze je na rozdíl od tradičních databází specializovaná databáze určená k ukládání, správě a vyhledávání vektorových reprezentací. Uchovává číselné reprezentace dokumentů. Převedení dat na číselné vektorové reprezentace usnadňuje našemu systému AI jejich pochopení a zpracování.

Protože počet vstupních tokenů pro LLM je omezený, před převedením dokumentů na vektorové reprezentace je rozdělíme na části. Když uživatel položí otázku, nejpodobnější vektorové reprezentace pomohou najít relevantní části textu, které se vrátí spolu s výzvou. Dělení na části také snižuje počet tokenů předávaných LLM, a může tak omezit náklady.

Mezi oblíbené vektorové databáze patří Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant a DeepLake. Model Azure Cosmos DB můžete vytvořit pomocí Azure CLI tímto příkazem:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Od textu k vektorovým reprezentacím

Než data uložíme, musíme je převést na vektorové reprezentace. Pokud pracujete s velkými dokumenty nebo dlouhými texty, můžete je rozdělit na části podle očekávaných dotazů. Dělení lze provést na úrovni vět nebo odstavců. Protože význam části vychází i ze slov v jejím okolí, můžete k ní přidat další kontext, například název dokumentu nebo text před ní či za ní. Data můžete rozdělit takto:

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

Po rozdělení můžeme text převést na vektorové reprezentace pomocí různých modelů. Použít můžete například word2vec, ada-002 od OpenAI, Azure Computer Vision a mnoho dalších. Výběr modelu závisí na používaných jazycích, typu kódovaného obsahu (textu/obrázků/zvuku), velikosti vstupu, který dokáže zakódovat, a délce výstupní vektorové reprezentace.

Příklad textu převedeného na vektorovou reprezentaci pomocí modelu `text-embedding-ada-002` od OpenAI:
![vektorová reprezentace slova cat](../../../translated_images/cs/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Vyhledávání a vektorové prohledávání

Když uživatel položí otázku, vyhledávací modul ji pomocí kodéru dotazu převede na vektor a poté v indexu vyhledávání dokumentů hledá relevantní vektory související se vstupem. Následně převede vstupní vektor i vektory dokumentů na text a předá je LLM.

### Vyhledávání

K vyhledávání dochází, když se systém pokouší rychle najít v indexu dokumenty, které splňují kritéria vyhledávání. Cílem vyhledávacího modulu je získat dokumenty, které poskytnou kontext a ukotví LLM ve vašich datech.

V naší databázi lze vyhledávat několika způsoby, například:

- **Vyhledávání podle klíčových slov** – používá se k vyhledávání textu

- **Vektorové vyhledávání** – převádí dokumenty z textu na vektorové reprezentace pomocí modelů pro tvorbu vektorových reprezentací, což umožňuje **sémantické vyhledávání** založené na významu slov. Vyhledávání probíhá mezi dokumenty, jejichž vektorové reprezentace jsou nejblíže otázce uživatele.

- **Hybridní vyhledávání** – kombinace vyhledávání podle klíčových slov a vektorového vyhledávání.

Problém s vyhledáváním nastává, když v databázi není odpověď podobná dotazu. Systém pak vrátí nejlepší dostupné informace. Můžete však nastavit maximální vzdálenost pro relevanci nebo použít hybridní vyhledávání, které kombinuje vyhledávání podle klíčových slov a vektorové vyhledávání. V této lekci použijeme hybridní vyhledávání, tedy kombinaci vektorového vyhledávání a vyhledávání podle klíčových slov. Data uložíme do datového rámce se sloupci obsahujícími jednotlivé části textu a jejich vektorové reprezentace.

### Vektorová podobnost

Vyhledávací modul prohledá znalostní databázi a najde blízké vektorové reprezentace, tedy nejbližší sousedy, které odpovídají podobným textům. V tomto scénáři se dotaz uživatele nejprve převede na vektorovou reprezentaci a poté porovná s podobnými reprezentacemi. K porovnání vektorové podobnosti se nejčastěji používá kosinová podobnost, která vychází z úhlu mezi dvěma vektory.

K měření podobnosti lze použít také euklidovskou vzdálenost, což je přímá vzdálenost mezi koncovými body vektorů, a skalární součin, který měří součet součinů odpovídajících prvků dvou vektorů.

### Index vyhledávání

Před vyhledáváním musíme pro naši znalostní bázi vytvořit index vyhledávání. Index ukládá vektorové reprezentace a umožňuje rychle získat nejpodobnější části textu i z rozsáhlé databáze. Index můžeme vytvořit lokálně pomocí:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Změna pořadí výsledků

Po vyhledání v databázi může být potřeba seřadit výsledky podle relevance. LLM pro změnu pořadí výsledků využívá strojové učení ke zlepšení relevance výsledků vyhledávání tím, že je seřadí od nejrelevantnějších. Azure AI Search to provádí automaticky pomocí sémantického řazení. Příklad fungování změny pořadí výsledků pomocí nejbližších sousedů:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Volitelné cvičení: odmítnutí otázek bez podpůrných pasáží

Výše uvedený index používá výchozí euklidovskou vzdálenost: **menší vzdálenosti jsou lepší**. `kneighbors` i přesto vrací nejbližší pasáže, když žádná z nich neodpovídá na otázku. Zkuste před použitím těchto pasáží nastavit maximální vzdálenost:

1. Vytvořte označenou kalibrační sadu s několika otázkami, na které lze odpovědět pomocí dat lekce, například „Jaký druh klasifikace provádí perceptron?“ a „O kterých frameworkách pro neuronové sítě se zde mluví?“, a s několika záměrně nepodporovanými otázkami, například „Jaké je hlavní město Japonska?“ a „Jak upéct kváskový chléb?“. Projděte zdrojové pasáže a ověřte označení.
2. Převeďte každou otázku na vektorovou reprezentaci pomocí `create_embeddings`, zadejte dotaz `nbrs.kneighbors([query_vector])`a zaznamenejte nejbližší vzdálenost (`distances[0][0]`) spolu s jejím označením. Porovnejte vzdálenosti a zvolte maximální hodnotu na základě těchto označených příkladů. Výsledky se mohou překrývat, proto zohledněte jak podporované otázky, které byly odmítnuty, tak nepodporované otázky, které byly přijaty.
3. Otestujte zvolenou maximální hodnotu na samostatných podporovaných a nepodporovaných otázkách, které nebyly použity ke kalibraci. Prohlédněte si získané pasáže a porovnejte rozhodnutí s označeními. Pokud jsou výsledky slabé, upravte kalibrační sadu a proveďte nové vyhodnocení na dalších otázkách, které nebyly použity při kalibraci.
4. Jako rozšíření níže uvedeného chatbota spárujte každou vrácenou vzdálenost s jejím indexem a zahrňte pouze části textu, jejichž vzdálenost je **menší nebo rovna** vaší maximální hodnotě. Pokud touto podmínkou neprojde žádná část, před voláním modelu vraťte například zprávu „V poskytnutých dokumentech není dostatek důkazů pro zodpovězení této otázky.“ V opačném případě použijte jako kontext pouze vyhovující části.

Vzdálenost je pouze heuristika, nikoli důkaz, že pasáž odpovídá na otázku. Pokud se změní korpus nebo vektorové reprezentace, maximální hodnotu znovu kalibrujte; nepoužívejte práh z jiné metriky vzdálenosti či podobnosti.

## Vše spojíme dohromady

Posledním krokem je zapojení našeho LLM, aby poskytoval odpovědi ukotvené v našich datech. Můžeme to implementovat takto:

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
        model="gpt-6-luna",
        max_output_tokens=800,
        reasoning={"effort": "none"},
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Vyhodnocení naší aplikace

### Metriky vyhodnocení

- Kvalita odpovědí: ověřte, zda znějí přirozeně, plynule a lidsky

- Ukotvení v datech: vyhodnoťte, zda odpověď vychází z poskytnutých dokumentů

- Relevance: vyhodnoťte, zda odpověď odpovídá položené otázce a souvisí s ní

- Plynulost – zda je odpověď gramaticky správná

## Případy použití RAG (generování rozšířeného o vyhledávání) a vektorových databází

Existuje mnoho různých případů použití, ve kterých může RAG vylepšit vaši aplikaci, například:

- Otázky a odpovědi: ukotvení chatu v datech vaší společnosti, aby se zaměstnanci mohli ptát.

- Doporučovací systémy: můžete vytvořit systém, který vyhledává nejpodobnější položky, například filmy, restaurace a mnoho dalšího.

- Chatboty: můžete ukládat historii chatu a přizpůsobovat konverzaci podle uživatelských dat.

- Vyhledávání obrázků na základě vektorových reprezentací, užitečné při rozpoznávání obrázků a detekci anomálií.

## Shrnutí

V této lekci jsme probrali základy RAG, od přidávání dat do aplikace přes zpracování dotazu až po generování odpovědi. Frameworky jako Semantic Kernel a LangChain mohou pomoci s uspořádáním vyhledávacích procesů. Pokud vaše aplikace potřebuje agenta, který rozhoduje, kdy vyhledat informace nebo zavolat jiné nástroje, pokračujte lekcí [Lekce 17: Tvorba agentů AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), která používá Microsoft Agent Framework a Microsoft Foundry.

## Zadání

Chcete-li pokračovat v učení o generování rozšířeném o vyhledávání (RAG) můžete vytvořit:

- Vytvořte pro aplikaci front-end pomocí frameworku podle vlastního výběru

- Použijte framework LangChain nebo Semantic Kernel a vytvořte svou aplikaci znovu.

Gratulujeme k dokončení lekce 👏.

## Učení tím nekončí, pokračujte dál

Po dokončení této lekce si prohlédněte naši kolekci [výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a dále rozšiřujte své znalosti generativní AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->