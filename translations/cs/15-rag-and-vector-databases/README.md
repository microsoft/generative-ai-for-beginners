# Generování rozšířené o vyhledávání (RAG) a vektorové databáze

[![Generování rozšířené o vyhledávání (RAG) a vektorové databáze](../../../translated_images/cs/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

V lekci o vyhledávacích aplikacích jsme se krátce naučili, jak integrovat vlastní data do velkých jazykových modelů (LLM). V této lekci se podrobněji zaměříme na koncept ukotvení vašich dat v aplikaci LLM, na fungování tohoto procesu a na metody ukládání dat, včetně vektorových reprezentací a textu.

> **Video bude brzy k dispozici**

## Úvod

V této lekci se budeme věnovat následujícím tématům:

- Úvod do RAG, co to je a proč se používá v AI (umělé inteligenci).

- Pochopení toho, co jsou vektorové databáze, a vytvoření jedné pro naši aplikaci.

- Praktický příklad integrace RAG do aplikace.

## Cíle učení

Po dokončení této lekce budete schopni:

- Vysvětlit význam RAG při vyhledávání a zpracování dat.

- Nastavit aplikaci RAG a ukotvit LLM pomocí vlastních dat

- Efektivně integrovat RAG a vektorové databáze do aplikací LLM.

## Náš scénář: vylepšení našich LLM pomocí vlastních dat

V této lekci chceme do vzdělávacího startupu přidat vlastní poznámky, aby chatbot získal více informací o různých předmětech. Díky těmto poznámkám budou studenti moci lépe studovat a porozumět různým tématům, což jim usnadní přípravu na zkoušky. Pro vytvoření našeho scénáře použijeme:

- `Azure OpenAI:` LLM, který použijeme k vytvoření chatbota

- `AI for beginners' lesson on Neural Networks`: tato data použijeme k ukotvení našeho LLM

- `Azure AI Search` a `Azure Cosmos DB:` vektorovou databázi pro ukládání našich dat a vytvoření vyhledávacího indexu

Uživatelé budou moci ze svých poznámek vytvářet cvičné kvízy a kartičky k opakování a shrnout si poznámky do stručných přehledů. Začněme tím, že se podíváme, co je RAG a jak funguje:

## Generování rozšířené o vyhledávání (RAG)

Chatbot využívající LLM zpracovává uživatelské pokyny a generuje odpovědi. Je navržen tak, aby byl interaktivní a komunikoval s uživateli o široké škále témat. Jeho odpovědi jsou však omezeny poskytnutým kontextem a daty, na kterých byl původně natrénován. Například znalosti GPT-4 končí v září 2021, což znamená, že nezná události, ke kterým došlo po tomto období. Data použitá k trénování LLM navíc neobsahují důvěrné informace, jako jsou osobní poznámky nebo produktová příručka společnosti.

### Jak funguje RAG (generování rozšířené o vyhledávání)

![nákres znázorňující fungování RAG](../../../translated_images/cs/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Představte si, že chcete nasadit chatbota, který vytváří kvízy z vašich poznámek. Budete potřebovat připojení ke znalostní bázi. Právě zde přichází na pomoc RAG. RAG funguje následovně:

- **Znalostní báze:** Před vyhledáváním je třeba tyto dokumenty načíst a předzpracovat. Obvykle se rozsáhlé dokumenty rozdělí na menší části, převedou na textové vektorové reprezentace a uloží do databáze.

- **Uživatelský dotaz:** uživatel položí otázku

- **Vyhledávání:** Když uživatel položí otázku, model vektorových reprezentací vyhledá v naší znalostní bázi relevantní informace, které poskytnou další kontext zahrnutý do pokynu.

- **Rozšířené generování:** LLM vylepší svou odpověď na základě vyhledaných dat. Díky tomu může být vygenerovaná odpověď založena nejen na předtrénovaných datech, ale také na relevantních informacích z přidaného kontextu. Vyhledaná data se používají k rozšíření odpovědí LLM. LLM poté odpoví na otázku uživatele.

![Diagram znázorňující architekturu RAG](../../../translated_images/cs/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG kombinuje vyhledávač s generátorem: dotaz se převede na vektor, porovná s indexem dokumentů, aby se našly relevantní textové části, a tyto části se předají jako kontext LLM, který vygeneruje odpověď. Vyhledávač a generátor mohou používat různé modely; RAG nevyžaduje transformátor typu kodér-dekodér.

Dva přístupy k implementaci RAG podle navrhované práce [Retrieval-Augmented Generation for Knowledge intensive NLP (software pro zpracování přirozeného jazyka) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) jsou:

- **_RAG-Sequence_** používá vyhledané dokumenty k předpovědi nejlepší možné odpovědi na uživatelský dotaz

- **RAG-Token** používá dokumenty k vygenerování dalšího tokenu a poté je znovu vyhledá, aby odpověděl na uživatelský dotaz

### Proč používat RAG?

- **Bohaté informace:** zajišťuje, že jsou textové odpovědi aktuální. Díky přístupu k interní znalostní bázi tak zlepšuje výkon při úlohách specifických pro danou oblast.

- Omezuje vytváření nepravdivých informací tím, že k poskytnutí kontextu pro uživatelské dotazy využívá **ověřitelná data** ve znalostní bázi.

- Je **nákladově efektivní**, protože je ekonomičtější než dolaďování LLM

## Vytvoření znalostní báze

Naše aplikace vychází z našich osobních dat, konkrétně z lekce o neuronových sítích v osnovách AI pro začátečníky.

### Vektorové databáze

Vektorová databáze je na rozdíl od tradičních databází specializovaná databáze určená k ukládání, správě a vyhledávání vektorových reprezentací. Ukládá číselné reprezentace dokumentů. Převod dat na číselné vektorové reprezentace usnadňuje našemu systému AI jejich pochopení a zpracování.

Protože počet vstupních tokenů pro LLM je omezený, rozdělujeme dokumenty před převodem na vektorové reprezentace na části. Pokud pracujete s rozsáhlými dokumenty nebo dlouhými texty, můžete je rozdělit podle očekávaných dotazů. Dělení lze provádět na úrovni vět nebo odstavců. Protože významy částí vycházejí z okolních slov, můžete k části přidat další kontext, například název dokumentu nebo text před ní či za ní. Data můžete rozdělit následovně:

Mezi oblíbené vektorové databáze patří Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant a DeepLake. Model Azure Cosmos DB můžete vytvořit pomocí Azure CLI následujícím příkazem:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Od textu k vektorovým reprezentacím

Než data uložíme, musíme je převést na vektorové reprezentace, které se následně uloží do databáze. Pokud pracujete s rozsáhlými dokumenty nebo dlouhými texty, můžete je rozdělit na části podle dotazů, které očekáváte. Dělení lze provádět na úrovni vět nebo odstavců. Protože významy částí vycházejí z okolních slov, můžete k části přidat další kontext, například název dokumentu nebo text před ní či za ní. Data můžete rozdělit následovně:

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

Po rozdělení můžeme text převést na vektorové reprezentace pomocí různých modelů. Můžete použít například word2vec, ada-002 od OpenAI, Azure Computer Vision a mnoho dalších. Výběr modelu závisí na jazycích, které používáte, typu kódovaného obsahu (text/obrázky/zvuk), velikosti vstupu, který dokáže zakódovat, a délce výstupní vektorové reprezentace.

Příklad textu převedeného na vektorovou reprezentaci pomocí modelu OpenAI `text-embedding-ada-002`:
![vektorová reprezentace slova cat](../../../translated_images/cs/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Vyhledávání a vyhledávání ve vektorech

Když uživatel položí otázku, vyhledávač ji pomocí kodéru dotazu převede na vektor a poté prohledá náš index dokumentů a najde v něm relevantní vektory související se vstupem. Následně převede vstupní vektor i vektory dokumentů na text a předá je LLM.

### Vyhledávání

K vyhledávání dochází, když se systém pokouší rychle najít v indexu dokumenty odpovídající kritériím vyhledávání. Cílem vyhledávače je získat dokumenty, které poslouží jako kontext a ukotví LLM ve vašich datech.

V naší databázi lze vyhledávat několika způsoby, například:

- **Vyhledávání podle klíčových slov** – používá se pro vyhledávání textu

- **Vektorové vyhledávání** – převádí dokumenty z textu na vektorové reprezentace pomocí modelů vektorových reprezentací a umožňuje **sémantické vyhledávání** založené na významu slov. Vyhledávání probíhá dotazováním na dokumenty, jejichž vektorové reprezentace jsou nejblíže uživatelské otázce.

- **Hybridní vyhledávání** – kombinace vyhledávání podle klíčových slov a vektorového vyhledávání.

K problémům při vyhledávání dochází, když v databázi není žádná odpověď podobná dotazu. Systém pak vrátí nejlepší informace, které dokáže najít. Můžete však využít například nastavení maximální vzdálenosti pro určení relevance nebo hybridní vyhledávání, které kombinuje vyhledávání podle klíčových slov a vektorové vyhledávání. V této lekci použijeme hybridní vyhledávání, které kombinuje vyhledávání podle klíčových slov a vektorové vyhledávání. Data uložíme do datového rámce se sloupci obsahujícími části textu a jejich vektorové reprezentace.

### Podobnost vektorů

Vyhledávač prohledá znalostní databázi a najde blízké vektorové reprezentace – nejbližší sousedy –, které představují podobné texty. V tomto scénáři se dotaz uživatele nejprve převede na vektorovou reprezentaci a poté se porovná s podobnými vektorovými reprezentacemi. Nejběžnější metrikou pro porovnávání podobnosti vektorů je kosinová podobnost, která vychází z úhlu mezi dvěma vektory.

Mezi další metriky, kterými lze měřit podobnost, patří eukleidovská vzdálenost, což je přímá vzdálenost mezi koncovými body vektorů, a skalární součin, který měří součet součinů odpovídajících prvků ve dvou vektorech.

### Vyhledávací index

Před vyhledáváním musíme pro naši znalostní bázi vytvořit vyhledávací index. Index ukládá naše vektorové reprezentace a dokáže rychle vyhledat nejpodobnější části i ve velké databázi. Index můžeme vytvořit lokálně pomocí:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Změna pořadí výsledků

Po vyhledání v databázi může být potřeba seřadit výsledky podle relevance. Model LLM pro změnu pořadí výsledků využívá strojové učení ke zvýšení relevance výsledků vyhledávání tím, že je seřadí od nejrelevantnějších. V Azure AI Search probíhá změna pořadí automaticky pomocí sémantického řadicího modelu. Příklad fungování změny pořadí pomocí nejbližších sousedů:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

## Spojení všeho dohromady

Posledním krokem je přidání našeho LLM, abychom mohli získávat odpovědi ukotvené v našich datech. Můžeme to implementovat následovně:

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

- Kvalita poskytovaných odpovědí – zda znějí přirozeně, plynule a lidsky

- Ukotvení v datech: vyhodnocení, zda odpověď vycházela z poskytnutých dokumentů

- Relevance: vyhodnocení, zda odpověď odpovídá položené otázce a souvisí s ní

- Plynulost – zda je odpověď gramaticky správná

## Případy použití RAG (generování rozšířeného o vyhledávání) a vektorových databází

RAG může vylepšit vaši aplikaci v mnoha různých případech použití, například:

- Otázky a odpovědi: ukotvení chatu ve firemních datech, aby jej zaměstnanci mohli používat k pokládání otázek.

- Doporučovací systémy: můžete vytvořit systém, který vyhledává nejpodobnější položky, například filmy, restaurace a mnoho dalšího.

- Chatboty: můžete ukládat historii chatu a přizpůsobovat konverzaci na základě uživatelských dat.

- Vyhledávání obrázků na základě vektorových reprezentací, užitečné při rozpoznávání obrázků a detekci anomálií.

## Shrnutí

Tato lekce se věnovala základům RAG, od přidávání dat do aplikace přes zpracování dotazu až po generování odpovědi. Frameworky jako Semantic Kernel a LangChain mohou pomoci s organizací vyhledávacích procesů. Pokud vaše aplikace potřebuje agenta, který rozhoduje, kdy vyhledat informace nebo zavolat jiné nástroje, pokračujte lekcí [Lekce 17: Vytváření agentů AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), která využívá Microsoft Agent Framework a Microsoft Foundry.

## Zadání

Chcete-li pokračovat ve studiu generování rozšířeného o vyhledávání (RAG), můžete vytvořit:

- Vytvořte front-end aplikace pomocí frameworku podle vlastního výběru

- Použijte framework LangChain nebo Semantic Kernel a vytvořte znovu svou aplikaci.

Gratulujeme k dokončení lekce 👏.

## Učení zde nekončí, pokračujte na své cestě

Po dokončení této lekce navštivte naši [kolekci výukových materiálů o generativní AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a pokračujte v prohlubování svých znalostí generativní AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->