# Retrieval Augmented Generation (RAG) a vektorové databázy

[![Retrieval Augmented Generation (RAG) a vektorové databázy](../../../translated_images/sk/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

V lekcii o vyhľadávacích aplikáciách sme si stručne ukázali, ako integrovať svoje vlastné údaje do veľkých jazykových modelov (LLMs). V tejto lekcii sa podrobnejšie pozrieme na koncept ukotvenia vašich údajov vo vašej aplikácii s LLM, na mechaniku procesu a metódy ukladania údajov, vrátane embeddingov a textu.

> **Video čoskoro dostupné**

## Úvod

V tejto lekcii sa budeme venovať nasledujúcemu:

- Úvod do RAG, čo to je a prečo sa používa v AI (umelej inteligencii).

- Pochopenie, čo sú vektorové databázy a ako vytvoriť jednu pre našu aplikáciu.

- Praktický príklad, ako integrovať RAG do aplikácie.

## Ciele učenia

Po dokončení tejto lekcie budete schopní:

- Vysvetliť význam RAG v získavaní a spracovaní údajov.

- Nastaviť aplikáciu RAG a ukotviť LLM do vašich údajov.

- Účinne integrovať RAG a vektorové databázy v aplikáciách s LLM.

## Náš scenár: vylepšenie našich LLM pomocou vlastných údajov

Pre túto lekciu chceme pridať vlastné poznámky do edukačného startupu, čo umožní chatbotovi získať viac informácií o rôznych predmetoch. Vďaka poznámkam, ktoré máme, budú študenti schopní lepšie študovať a rozumieť rôznym témam, čo uľahčí prípravu na skúšky. Na vytvorenie nášho scenára použijeme:

- `Azure OpenAI:` LLM, ktorý použijeme na vytvorenie nášho chatbota

- `AI for beginners' lesson on Neural Networks`: toto budú údaje, na ktorých ukotvíme náš LLM

- `Azure AI Search` a `Azure Cosmos DB:` vektorová databáza na ukladanie našich údajov a tvorbu vyhľadávacieho indexu

Používatelia budú môcť vytvárať cvičné kvízy a opakovacie flashkarty z ich poznámok a zhrnúť tieto poznámky do stručných prehľadov. Na začiatok si pozrime, čo je RAG a ako funguje:

## Retrieval Augmented Generation (RAG)

Chatbot poháňaný LLM spracováva otázky používateľov na generovanie odpovedí. Je navrhnutý tak, aby bol interaktívny a zapájal sa s používateľmi na rôzne témy. Jeho odpovede sú však obmedzené na poskytnutý kontext a jeho základné tréningové údaje. Napríklad, vedomostný limit GPT-4 je september 2021, čo znamená, že nemá znalosti o udalostiach po tomto období. Ďalej, údaje použité na trénovanie LLM nezahŕňajú dôverné informácie, ako sú osobné poznámky alebo príručka produktov firmy.

### Ako fungujú RAG (Retrieval Augmented Generation)

![kresba znázorňujúca, ako fungujú RAG](../../../translated_images/sk/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Predpokladajme, že chcete nasadiť chatbota, ktorý vytvára kvízy z vašich poznámok, budete potrebovať pripojenie k znalostnej databáze. Tu prichádza na pomoc RAG. RAG funguje nasledovne:

- **Znalostná databáza:** Pred vyhľadávaním je potrebné tieto dokumenty spracovať a pripraviť, zvyčajne rozbiť veľké dokumenty na menšie časti, previesť ich na textové embeddingy a uložiť ich v databáze.

- **Používateľský dopyt:** používateľ položí otázku

- **Vyhľadávanie:** Keď používateľ položí otázku, embeddingový model vyhľadá relevantné informácie zo znalostnej databázy, aby poskytol viac kontextu, ktorý bude začlenený do otázky.

- **Rozšírená generácia:** LLM vylepšuje svoju odpoveď na základe získaných údajov. Umožňuje tak, aby odpoveď nebola založená len na predtrénovaných údajoch, ale aj na relevantných informáciách z pridaného kontextu. Získané údaje sa používajú na rozšírenie odpovedí LLM. LLM potom vráti odpoveď na otázku používateľa.

![Diagram znázorňujúci architektúru RAG](../../../translated_images/sk/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG kombinuje vyhľadávač a generátor: dopyt je prevedený do vektora, porovnaný s indexom dokumentov na nájdenie relevantných textových častí, ktoré sú následne dodané ako kontext pre LLM, ktorý generuje odpoveď. Vyhľadávač a generátor môžu používať rôzne modely; RAG nevyžaduje encoder-decoder transformer.

Dva prístupy pri implementácii RAG podľa navrhnutého článku: [Retrieval-Augmented Generation for Knowledge intensive NLP (natural language processing software) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) sú:

- **_RAG-Sequence_** používa získané dokumenty na predpovedanie najlepšej možnej odpovede na otázku používateľa

- **RAG-Token** používa dokumenty na generovanie ďalšieho tokenu, potom ich získava na zodpovedanie dopytu používateľa

### Prečo používať RAG?

- **Bohatosť informácií:** zabezpečuje, že textové odpovede sú aktuálne a súčasné. Tým zvyšuje výkonnosť na úlohách špecifických pre doménu prístupom k internej znalostnej databáze.

- Znižuje vytváranie falošných informácií využitím **overiteľných údajov** v znalostnej databáze na poskytnutie kontextu pre používateľské dopyty.

- Je **nákladovo efektívny**, pretože je ekonomickejší v porovnaní s jemným doladením LLM.

## Vytváranie znalostnej databázy

Naša aplikácia je založená na našich osobných údajoch, konkrétne na lekcii o neurónových sieťach z kurzu AI pre začiatočníkov.

### Vektorové databázy

Vektorová databáza je na rozdiel od tradičných databáz špecializovaná databáza navrhnutá na uchovávanie, správu a vyhľadávanie vložených vektorov. Ukladá číselné reprezentácie dokumentov. Rozkladanie údajov na číselné embeddingy uľahčuje nášmu AI systému porozumenie a spracovanie údajov.

Keďže LLM majú obmedzený počet vstupných tokenov, rozdelíme dokumenty na časti pred ich zakódovaním do embeddingov. Keď používateľ položí otázku, embeddingy najviac podobné dopytu identifikujú relevantné textové časti, ktoré sa potom vrátia s promptom. Rozdeľovanie tiež znižuje počet tokenov odovzdaných do LLM, čím sa môžu znížiť náklady.

Medzi populárne vektorové databázy patria Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant a DeepLake. Model Azure Cosmos DB si môžete vytvoriť pomocou Azure CLI príkazom:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Od textu k embeddingom

Pred uložením našich údajov ich budeme musieť previesť na vektorové embeddingy. Ak pracujete s veľkými dokumentmi alebo dlhými textami, môžete ich rozdeliť podľa očakávaných dopytov. Rozdeľovať sa môže na úrovni viet alebo odstavcov. Keďže rozdeľovanie odvádza zmysly z okolitých slov, môžete k časti pridať iný kontext, napríklad názov dokumentu alebo zahrnúť nejaký text pred alebo za časťou. Údaje môžete rozdeliť takto:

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

Po rozdelení môžeme potom zakódovať náš text pomocou rôznych embedding modelov. Niektoré modely, ktoré môžete použiť, sú: word2vec, ada-002 od OpenAI, Azure Computer Vision a mnohé ďalšie. Výber modelu závisí od jazykov, ktoré používate, typu obsahu, ktorý kóduje (text/obrázky/audio), veľkosti vstupu a dĺžky výstupu embeddingu.

Príklad embedded textu pomocou OpenAI modelu `text-embedding-ada-002`:
![embedding slova mačka](../../../translated_images/sk/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Vyhľadávanie a vektorové vyhľadávanie

Keď používateľ položí otázku, vyhľadávač ju transformuje do vektora pomocou query encoderu, potom prehľadáva náš vyhľadávací index dokumentov pre relevantné vektory v dokumente, ktoré súvisia so vstupom. Po dokončení prevádza vstupný vektor aj vektory dokumentu do textu a odovzdáva ich cez LLM.

### Vyhľadávanie

Vyhľadávanie nastáva, keď sa systém snaží rýchlo nájsť dokumenty v indexe, ktoré spĺňajú kritériá vyhľadávania. Cieľom vyhľadávača je získať dokumenty, ktoré budú použité na poskytnutie kontextu a ukotvenie LLM vo vašich údajoch.

Existuje niekoľko spôsobov vyhľadávania v našej databáze, napríklad:

- **Vyhľadávanie pomocou kľúčových slov** - používa sa pri textových vyhľadávaniach

- **Vektorové vyhľadávanie** - prevádza dokumenty z textu do vektorových reprezentácií pomocou embedding modelov, čo umožňuje **semantické vyhľadávanie** využitím významu slov. Vyhľadávanie sa vykonáva dopytovaním dokumentov, ktorých vektorové reprezentácie sú najbližšie otázke používateľa.

- **Hybridné** - kombinácia vyhľadávania podľa kľúčových slov a vektorového vyhľadávania.

Výzvou pri vyhľadávaní je, ak v databáze nie je žiadna podobná odpoveď na dotaz, systém potom vráti najlepšie dostupné informácie, avšak môžete použiť taktiky, ako napríklad nastavenie maximálnej vzdialenosti pre relevantnosť alebo hybridné vyhľadávanie, ktoré kombinuje kľúčové slová a vektorové vyhľadávanie. V tejto lekcii použijeme hybridné vyhľadávanie, kombináciu vektorového a vyhľadávania pomocou kľúčových slov. Uložíme naše údaje do dataframe so stĺpcami obsahujúcimi časti aj embeddingy.

### Vektorová podobnosť

Vyhľadávač prehľadáva databázu znalostí, aby našiel embeddingy, ktoré sú blízko seba – najbližších susedov – pretože predstavujú podobné texty. V tomto scenári, keď používateľ zadá dopyt, najprv sa zakóduje a potom porovná s podobnými embeddingmi. Najbežnejšia metrika na porovnanie vektorovej podobnosti je kosínusová podobnosť, ktorá je založená na uhle medzi dvoma vektormi.

Ďalšie metriky, ktoré môžeme použiť na meranie podobnosti, zahŕňajú Euklidovskú vzdialenosť, ktorá je priamkou medzi koncovými bodmi vektorov, a skalárny súčin, ktorý meria súčet súčinov zodpovedajúcich prvkov v dvoch vektoroch.

### Vyhľadávací index

Pri vyhľadávaní budeme potrebovať vytvoriť vyhľadávací index pre našu znalostnú databázu ešte pred samotným vyhľadávaním. Index ukladá naše embeddingy a umožňuje rýchlo nájsť najpodobnejšie časti aj vo veľkej databáze. Index môžeme vytvoriť lokálne pomocou:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Pretriedenie výsledkov (Re-ranking)

Keď máte dopytované výsledky z databázy, môžete ich potrebovať zoradiť od najrelevantnejších. Reranking LLM využíva strojové učenie na zlepšenie relevancie výsledkov vyhľadávania ich zoradením od najvhodnejších. Pri použití Azure AI Search sa reranking vykonáva automaticky pomocou sémantického pretriediaceho nástroja (rerankera). Príklad fungovania rerankingu pomocou najbližších susedov:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

## Zhrnutie celého procesu

Posledným krokom je zapojenie nášho LLM, aby sme mohli získať odpovede ukotvené v našich údajoch. Môžeme to implementovať nasledovne:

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

## Hodnotenie našej aplikácie

### Metriky hodnotenia

- Kvalita dodaných odpovedí – zabezpečenie, že znejú prirodzene, plynulo a ľudsky

- Ukotvenie údajov: hodnotenie, či odpoveď pochádza zo zdrojových dokumentov

- Relevantnosť: hodnotenie, či odpoveď zodpovedá a súvisí s položenou otázkou

- Plynulosť – či je odpoveď gramaticky zrozumiteľná

## Použitie RAG (Retrieval Augmented Generation) a vektorových databáz

RAG môže vylepšiť vašu aplikáciu v mnohých rôznych prípadoch, ako napríklad:

- Otázky a odpovede: ukotvenie údajov spoločnosti do chatu, ktorý môžu používať zamestnanci na kladenie otázok.

- Doporučovacie systémy: kde môžete vytvoriť systém, ktorý zodpovedá najpodobnejším hodnotám, napríklad filmy, reštaurácie a mnoho ďalšieho.

- Chatbot služby: môžete ukladať históriu chatu a personalizovať rozhovor na základe údajov o používateľovi.

- Vyhľadávanie obrázkov na základe vektorových embeddingov, užitočné pri rozpoznávaní obrázkov a detekcii anomálií.

## Zhrnutie

Táto lekcia pokryla základy RAG, od pridania údajov do vašej aplikácie až po spracovanie dopytu a generovanie odpovede. Frameworky ako Semantic Kernel a LangChain môžu pomôcť zorganizovať pipeline vyhľadávania. Ak vaša aplikácia potrebuje agenta, ktorý sa rozhoduje, kedy získať informácie alebo volať iné nástroje, pokračujte v [Lekcii 17: Budovanie AI agentov](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ktorá používa Microsoft Agent Framework a Microsoft Foundry.

## Zadanie

Na pokračovanie vo vzdelávaní o Retrieval Augmented Generation (RAG) môžete postaviť:

- Front-end pre aplikáciu pomocou frameworku podľa vášho výberu

- Využitie frameworku, buď LangChain alebo Semantic Kernel, a znovu vytvoriť vašu aplikáciu.

Gratulujeme k dokončeniu lekcie 👏.

## Učenie tu nekončí, pokračujte naďalej na ceste

Po dokončení tejto lekcie si prezrite našu [kolekciu vzdelávania o generatívnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a pokračujte v zvyšovaní svojich znalostí o generatívnej AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->