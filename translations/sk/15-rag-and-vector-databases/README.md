# Generovanie rozšírené o vyhľadávanie (RAG) a vektorové databázy

[![Generovanie rozšírené o vyhľadávanie (RAG) a vektorové databázy](../../../translated_images/sk/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

V lekcii o vyhľadávacích aplikáciách sme sa stručne naučili, ako integrovať vlastné údaje do veľkých jazykových modelov (LLM). V tejto lekcii sa podrobnejšie pozrieme na koncepty ukotvenia vašich údajov vo vašej aplikácii LLM, mechaniku tohto procesu a metódy ukladania údajov vrátane vektorových reprezentácií aj textu.

> **Video bude čoskoro k dispozícii**

## Úvod

V tejto lekcii sa budeme venovať:

- úvodu do RAG, tomu, čo to je a prečo sa používa v AI (umelej inteligencii).

- pochopeniu vektorových databáz a vytvoreniu jednej pre našu aplikáciu.

- praktickému príkladu integrácie RAG do aplikácie.

## Ciele vzdelávania

Po dokončení tejto lekcie budete vedieť:

- vysvetliť význam RAG pri vyhľadávaní a spracovaní údajov.

- nastaviť aplikáciu RAG a ukotviť LLM pomocou vlastných údajov

- efektívne integrovať RAG a vektorové databázy do aplikácií LLM.

## Náš scenár: vylepšenie našich LLM pomocou vlastných údajov

V tejto lekcii chceme do vzdelávacieho startupu pridať vlastné poznámky, aby chatbot získal viac informácií o rôznych predmetoch. Pomocou našich poznámok sa budú môcť študenti lepšie učiť a porozumieť rôznym témam, čo im uľahčí opakovanie pred skúškami. Na vytvorenie nášho scenára použijeme:

- `Azure OpenAI:` LLM, ktorý použijeme na vytvorenie chatbota

- `AI for beginners' lesson on Neural Networks`: údaje, pomocou ktorých ukotvíme náš LLM

- vektorovú databázu `Azure AI Search` a `Azure Cosmos DB:` na ukladanie našich údajov a vytvorenie vyhľadávacieho indexu

Používatelia budú môcť zo svojich poznámok vytvárať cvičné kvízy a kartičky na opakovanie a zhrnúť ich do stručných prehľadov. Začnime tým, že sa pozrieme na to, čo je RAG a ako funguje:

## Generovanie rozšírené o vyhľadávanie (RAG)

Chatbot využívajúci LLM spracúva podnety používateľov a generuje odpovede. Je navrhnutý tak, aby bol interaktívny a zapájal sa do konverzácie s používateľmi o širokej škále tém. Jeho odpovede sú však obmedzené kontextom, ktorý dostane, a jeho základnými tréningovými údajmi. Napríklad znalosti GPT-4 končia v septembri 2021, čo znamená, že nemá informácie o udalostiach, ktoré nastali po tomto období. Okrem toho údaje použité na trénovanie LLM nezahŕňajú dôverné informácie, ako sú osobné poznámky alebo produktová príručka spoločnosti.

### Ako funguje RAG (generovanie rozšírené o vyhľadávanie)

![znázornenie fungovania RAG](../../../translated_images/sk/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Predstavte si, že chcete nasadiť chatbota, ktorý vytvára kvízy z vašich poznámok. Budete potrebovať pripojenie k znalostnej báze. Tu prichádza na pomoc RAG. RAG funguje takto:

- **Znalostná báza:** Pred vyhľadávaním je potrebné tieto dokumenty načítať a predspracovať. Zvyčajne sa rozsiahle dokumenty rozdelia na menšie časti, prevedú sa na textové vektorové reprezentácie a uložia do databázy.

- **Dopyt používateľa:** používateľ položí otázku

- **Vyhľadávanie:** Keď používateľ položí otázku, model vektorových reprezentácií vyhľadá relevantné informácie v našej znalostnej báze, aby poskytol ďalší kontext, ktorý sa zahrnie do podnetu.

- **Rozšírené generovanie:** LLM vylepší svoju odpoveď na základe získaných údajov. Vďaka tomu sa odpoveď zakladá nielen na predtrénovaných údajoch, ale aj na relevantných informáciách z pridaného kontextu. Získané údaje rozširujú odpovede LLM. LLM potom odpovie na otázku používateľa.

![Diagram zobrazujúci architektúru RAG](../../../translated_images/sk/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG kombinuje vyhľadávací modul a generátor: dopyt sa prevedie na vektor, porovná sa s indexom dokumentov, aby sa našli relevantné textové časti, a tieto časti sa poskytnú ako kontext LLM, ktorý vygeneruje odpoveď. Vyhľadávací modul a generátor môžu používať rôzne modely; RAG nevyžaduje transformačnú architektúru enkodér-dekodér.

Podľa navrhovanej práce [Retrieval-Augmented Generation for Knowledge intensive NLP (natural language processing software) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) existujú pri implementácii RAG dva prístupy:

- **_RAG-Sequence_** využíva získané dokumenty na predpovedanie čo najlepšej odpovede na dopyt používateľa

- **RAG-Token** využíva dokumenty na vygenerovanie nasledujúceho tokenu a potom ich vyhľadá, aby odpovedal na dopyt používateľa

### Prečo používať RAG?

- **Bohatstvo informácií:** zabezpečuje, že textové odpovede sú aktuálne. Zlepšuje tak výkon pri úlohách špecifických pre danú doménu tým, že umožňuje prístup k internej znalostnej báze.

- Obmedzuje vymýšľanie informácií využívaním **overiteľných údajov** v znalostnej báze, ktoré poskytujú kontext pre dopyty používateľov.

- Je **nákladovo efektívny**, pretože je ekonomickejší než dolaďovanie LLM

## Vytvorenie znalostnej bázy

Naša aplikácia vychádza z našich osobných údajov, konkrétne z lekcie o neurónových sieťach z učebných osnov AI for Beginners.

### Vektorové databázy

Vektorová databáza je na rozdiel od tradičných databáz špecializovaná databáza určená na ukladanie, správu a vyhľadávanie vektorových reprezentácií. Ukladá číselné reprezentácie dokumentov. Prevod údajov na číselné vektorové reprezentácie uľahčuje našim systémom AI porozumieť údajom a spracovať ich.

Keďže LLM majú obmedzený počet vstupných tokenov, pred vytvorením vektorových reprezentácií rozdeľujeme dokumenty na časti. Ak pracujete s rozsiahlymi dokumentmi alebo dlhými textami, môžete ich rozdeliť podľa dopytov, ktoré očakávate. Rozdeľovanie možno vykonať na úrovni viet alebo odsekov. Keďže významy jednotlivých slov vyplývajú z ich okolia, môžete do časti pridať ďalší kontext, napríklad názov dokumentu alebo text pred ňou či za ňou. Údaje môžete rozdeliť takto:

Medzi obľúbené vektorové databázy patria Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant a DeepLake. Model Azure Cosmos DB môžete vytvoriť pomocou Azure CLI týmto príkazom:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Od textu k vektorovým reprezentáciám

Pred uložením údajov ich musíme previesť na vektorové reprezentácie. Ak pracujete s rozsiahlymi dokumentmi alebo dlhými textami, môžete ich rozdeliť podľa dopytov, ktoré očakávate. Rozdeľovanie možno vykonať na úrovni viet alebo odsekov. Keďže významy jednotlivých slov vyplývajú z ich okolia, môžete do časti pridať ďalší kontext, napríklad názov dokumentu alebo text pred ňou či za ňou. Údaje môžete rozdeliť takto:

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

Po rozdelení môžeme text previesť na vektorové reprezentácie pomocou rôznych modelov. Môžete použiť napríklad word2vec, ada-002 od OpenAI, Azure Computer Vision a mnohé ďalšie. Výber modelu závisí od používaných jazykov, typu kódovaného obsahu (text/obrázky/zvuk), veľkosti vstupu, ktorý dokáže zakódovať, a dĺžky výstupnej vektorovej reprezentácie.

Príklad vektorovej reprezentácie textu vytvorenej pomocou modelu OpenAI `text-embedding-ada-002`:
![vektorová reprezentácia slova cat](../../../translated_images/sk/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Vyhľadávanie a vektorové vyhľadávanie

Keď používateľ položí otázku, vyhľadávací modul ju pomocou kodéra dopytu prevedie na vektor a potom vo vyhľadávacom indexe dokumentov vyhľadá relevantné vektory v dokumente, ktoré súvisia so vstupom. Po dokončení prevedie vstupný vektor aj vektory dokumentov na text a odovzdá ich LLM.

### Vyhľadávanie

K vyhľadávaniu dochádza vtedy, keď sa systém pokúša rýchlo nájsť v indexe dokumenty, ktoré spĺňajú kritériá vyhľadávania. Cieľom vyhľadávacieho modulu je získať dokumenty, ktoré poslúžia ako kontext a ukotvia LLM vo vašich údajoch.

V našej databáze môžeme vyhľadávať viacerými spôsobmi, napríklad:

- **Vyhľadávanie podľa kľúčových slov** – používa sa na vyhľadávanie textu

- **Vektorové vyhľadávanie** – prevádza dokumenty z textu na vektorové reprezentácie pomocou modelov na tvorbu vektorových reprezentácií, čo umožňuje **sémantické vyhľadávanie** na základe významu slov. Vyhľadávanie prebieha v dokumentoch, ktorých vektorové reprezentácie sú najbližšie k otázke používateľa.

- **Kombinované vyhľadávanie** – kombinácia vyhľadávania podľa kľúčových slov a vektorového vyhľadávania.

Problém pri vyhľadávaní nastáva vtedy, keď v databáze nie je žiadna odpoveď podobná dopytu. Systém potom vráti najlepšie informácie, ktoré dokáže nájsť. Môžete však použiť postupy, ako je nastavenie maximálnej vzdialenosti na určenie relevantnosti alebo kombinované vyhľadávanie, ktoré spája vyhľadávanie podľa kľúčových slov a vektorové vyhľadávanie. V tejto lekcii použijeme kombinované vyhľadávanie, ktoré spája vektorové vyhľadávanie a vyhľadávanie podľa kľúčových slov. Údaje uložíme do dátového rámca so stĺpcami obsahujúcimi časti textu aj ich vektorové reprezentácie.

### Vektorová podobnosť

Vyhľadávací modul vyhľadá v znalostnej databáze vektorové reprezentácie, ktoré sú blízko pri sebe – najbližších susedov –, pretože predstavujú podobné texty. V tomto scenári sa dopyt používateľa najprv prevedie na vektorovú reprezentáciu a potom sa porovná s podobnými vektorovými reprezentáciami. Najbežnejšou metrikou na porovnávanie vektorovej podobnosti je kosínusová podobnosť, ktorá vychádza z uhla medzi dvoma vektormi.

Medzi ďalšie metriky na meranie podobnosti patrí euklidovská vzdialenosť, ktorá predstavuje priamu vzdialenosť medzi koncovými bodmi vektorov, a skalárny súčin, ktorý meria súčet súčinov zodpovedajúcich prvkov dvoch vektorov.

### Vyhľadávací index

Pred vyhľadávaním musíme pre našu znalostnú bázu vytvoriť vyhľadávací index. Index bude uchovávať naše vektorové reprezentácie a dokáže rýchlo získať najpodobnejšie časti textu aj z rozsiahlej databázy. Index môžeme vytvoriť lokálne pomocou:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Zmena poradia výsledkov

Po vyhľadaní v databáze možno budete musieť výsledky zoradiť podľa relevantnosti. LLM na zmenu poradia využíva strojové učenie na zlepšenie relevantnosti výsledkov vyhľadávania tým, že ich zoradí od najrelevantnejších. V Azure AI Search sa poradie mení automaticky pomocou sémantického modulu na zmenu poradia. Príklad fungovania zmeny poradia pomocou najbližších susedov:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Voliteľné cvičenie: odmietnutie otázok bez podporných pasáží

Vyššie uvedený index používa predvolenú euklidovskú vzdialenosť: **menšie vzdialenosti sú lepšie**. `kneighbors` stále vracia najbližšie pasáže, aj keď žiadna z nich neodpovedá na otázku. Skúste pred použitím týchto pasáží nastaviť maximálnu vzdialenosť:

1. Vytvorte označenú kalibračnú množinu s niekoľkými otázkami, na ktoré odpovedajú údaje z lekcie, napríklad „Aký typ klasifikácie vykonáva perceptrón?“ a „O ktorých frameworkoch neurónových sietí sa hovorí?“, a s niekoľkými otázkami, na ktoré zámerne nemožno nájsť odpoveď, napríklad „Aké je hlavné mesto Japonska?“ a „Ako upiecť kváskový chlieb?“. Skontrolujte zdrojové pasáže a potvrďte označenia.
2. Vytvorte vektorovú reprezentáciu každej otázky pomocou `create_embeddings`, vykonajte dopyt v `nbrs.kneighbors([query_vector])` a zaznamenajte najbližšiu vzdialenosť (`distances[0][0]`) spolu s jej označením. Porovnajte vzdialenosti a vyberte maximálnu hodnotu z týchto označených príkladov; hodnoty sa môžu prekrývať, preto zvážte otázky s podporou, ktoré boli odmietnuté, aj otázky bez podpory, ktoré boli prijaté.
3. Otestujte zvolenú maximálnu hodnotu na samostatných otázkach s podporou aj bez podpory, ktoré sa nepoužili pri kalibrácii. Skontrolujte získané pasáže a porovnajte rozhodnutia s označeniami. Ak sú výsledky slabé, upravte kalibračnú množinu a znova vyhodnoťte nové odložené otázky.
4. Ako rozšírenie nižšie uvedeného chatbota priraďte každú vrátenú vzdialenosť k jej indexu a zahrňte iba časti, ktorých vzdialenosť je **menšia alebo rovná** maximálnej hodnote. Ak žiadna časť podmienku nespĺňa, pred zavolaním modelu vráťte správu, napríklad „V poskytnutých dokumentoch nie je dostatok dôkazov na zodpovedanie tejto otázky.“ V opačnom prípade použite ako kontext iba časti, ktoré podmienku spĺňajú.

Vzdialenosť je heuristika, nie dôkaz, že pasáž odpovedá na otázku. Ak sa zmení korpus alebo vektorové reprezentácie, maximálnu hodnotu znova kalibrujte; nepoužívajte prahovú hodnotu z inej metriky vzdialenosti alebo podobnosti.

## Spojenie všetkých častí

Posledným krokom je pridať do tejto kombinácie náš LLM, aby sme získali odpovede ukotvené v našich údajoch. Môžeme to implementovať takto:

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

## Vyhodnotenie našej aplikácie

### Metriky vyhodnotenia

- Kvalita poskytnutých odpovedí: overenie, či znejú prirodzene, plynulo a ľudsky

- Ukotvenie v údajoch: vyhodnotenie, či odpoveď vychádza z poskytnutých dokumentov

- Relevantnosť: vyhodnotenie, či odpoveď zodpovedá položenej otázke a súvisí s ňou

- Plynulosť – či je odpoveď gramaticky správna

## Prípady použitia RAG (generovania rozšíreného o vyhľadávanie) a vektorových databáz

Existuje mnoho rôznych prípadov použitia, v ktorých môže RAG vylepšiť vašu aplikáciu, napríklad:

- Otázky a odpovede: ukotvenie údajov spoločnosti v chate, ktorý môžu zamestnanci používať na kladenie otázok.

- Odporúčacie systémy: vytvorenie systému, ktorý vyhľadáva najpodobnejšie položky, napr. filmy, reštaurácie a mnohé ďalšie.

- Chatboty: ukladanie histórie chatu a prispôsobenie konverzácie na základe údajov používateľa.

- Vyhľadávanie obrázkov na základe vektorových reprezentácií, užitočné pri rozpoznávaní obrázkov a detekcii anomálií.

## Zhrnutie

V tejto lekcii sme prebrali základy RAG, od pridávania údajov do aplikácie až po spracovanie dopytu a generovanie odpovede. Frameworky ako Semantic Kernel a LangChain môžu pomôcť s organizáciou procesov vyhľadávania. Ak vaša aplikácia potrebuje agenta, ktorý rozhodne, kedy vyhľadávať informácie alebo volať iné nástroje, pokračujte lekciou [Lekcia 17: Tvorba agentov AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), ktorá využíva Microsoft Agent Framework a Microsoft Foundry.

## Zadanie

Ak chcete pokračovať v štúdiu generovania rozšíreného o vyhľadávanie (RAG), môžete vytvoriť:

- používateľské rozhranie aplikácie pomocou frameworku podľa vlastného výberu

- aplikáciu nanovo pomocou frameworku LangChain alebo Semantic Kernel.

Gratulujeme k dokončeniu lekcie 👏.

## Učenie sa nekončí tu – pokračujte ďalej

Po dokončení tejto lekcie si pozrite našu [kolekciu vzdelávacích materiálov o generatívnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a pokračujte v prehlbovaní svojich znalostí generatívnej AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->