# Generovanie rozšírené o vyhľadávanie (RAG) a vektorové databázy

[![Generovanie rozšírené o vyhľadávanie (RAG) a vektorové databázy](../../../translated_images/sk/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

V lekcii o vyhľadávacích aplikáciách sme sa stručne naučili, ako integrovať vlastné údaje do veľkých jazykových modelov (LLM). V tejto lekcii sa podrobnejšie pozrieme na koncept ukotvenia údajov v aplikácii LLM, fungovanie tohto procesu a metódy ukladania údajov vrátane vektorových reprezentácií aj textu.

> **Video bude čoskoro k dispozícii**

## Úvod

V tejto lekcii sa budeme venovať týmto témam:

- Úvod do RAG, čo to je a prečo sa používa v umelej inteligencii (umelej inteligencie).

- Pochopenie vektorových databáz a vytvorenie databázy pre našu aplikáciu.

- Praktický príklad integrácie RAG do aplikácie.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť:

- Vysvetliť význam RAG pri získavaní a spracúvaní údajov.

- Nastaviť aplikáciu RAG a ukotviť LLM vo vlastných údajoch

- Efektívne integrovať RAG a vektorové databázy do aplikácií LLM.

## Náš scenár: rozšírenie našich LLM o vlastné údaje

V tejto lekcii chceme pridať vlastné poznámky do vzdelávacej startupovej aplikácie, aby chatbot získal viac informácií o rôznych predmetoch. Vďaka týmto poznámkam sa budú môcť študenti lepšie učiť a porozumieť jednotlivým témam, čo im uľahčí prípravu na skúšky. Na vytvorenie nášho scenára použijeme:

- `Azure OpenAI:` LLM, ktorý použijeme na vytvorenie chatbota

- `AI for beginners' lesson on Neural Networks`: práve tieto údaje budú slúžiť na ukotvenie nášho LLM

- `Azure AI Search` a `Azure Cosmos DB:` vektorovú databázu na ukladanie našich údajov a vytvorenie vyhľadávacieho indexu

Používatelia budú môcť z poznámok vytvárať cvičné kvízy a kartičky na opakovanie učiva a tiež ich zhrnúť do stručných prehľadov. Na začiatok sa pozrime, čo je RAG a ako funguje:

## Generovanie rozšírené o vyhľadávanie (RAG)

Chatbot využívajúci LLM spracúva výzvy používateľov a generuje odpovede. Je navrhnutý tak, aby umožňoval interakciu a zapájal sa s používateľmi do rozhovorov o širokej škále tém. Jeho odpovede sú však obmedzené kontextom a údajmi, na ktorých bol pôvodne natrénovaný. Napríklad znalosti modelu GPT-4 končia v septembri 2021, takže nepozná udalosti, ku ktorým došlo po tomto dátume. Okrem toho údaje použité na trénovanie LLM nezahŕňajú dôverné informácie, ako sú osobné poznámky alebo produktová príručka spoločnosti.

### Ako funguje (generovanie rozšírené o vyhľadávanie) (RAG)

![nákres znázorňujúci fungovanie RAG](../../../translated_images/sk/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Predstavte si, že chcete nasadiť chatbota, ktorý vytvára kvízy z vašich poznámok. Budete potrebovať pripojenie k znalostnej báze. Tu prichádza na pomoc RAG. RAG funguje takto:

- **Znalostná báza:** Pred vyhľadávaním je potrebné tieto dokumenty načítať a predspracovať. Zvyčajne sa veľké dokumenty rozdelia na menšie časti, prevedú sa na textové vektorové reprezentácie a uložia do databázy.

- **Dopyt používateľa:** používateľ položí otázku

- **Vyhľadávanie:** Keď používateľ položí otázku, model vektorových reprezentácií vyhľadá v našej znalostnej báze relevantné informácie, ktoré poskytnú ďalší kontext na zahrnutie do výzvy.

- **Generovanie rozšírenej odpovede:** LLM vylepší svoju odpoveď na základe získaných údajov. Vďaka tomu môže odpoveď vychádzať nielen z predtrénovaných údajov, ale aj z relevantných informácií v dodatočnom kontexte. Získané údaje rozširujú odpovede LLM. LLM potom vráti odpoveď na otázku používateľa.

![Diagram znázorňujúci architektúru RAG](../../../translated_images/sk/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG spája vyhľadávací modul s generátorom: dopyt sa prevedie na vektor, porovná sa s indexom dokumentov a nájdu sa relevantné textové úseky. Tieto úseky sa potom poskytnú LLM ako kontext, na základe ktorého vygeneruje odpoveď. Vyhľadávací modul a generátor môžu používať rôzne modely; RAG nevyžaduje transformátor typu enkodér-dekodér.

Podľa navrhovanej štúdie existujú pri implementácii RAG dva prístupy: [Generovanie odpovedí pomocou vyhľadávania pre úlohy NLP náročné na znalosti (spracovanie prirodzeného jazyka) úlohy](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) sú:

- **_RAG-Sequence_** použitie získaných dokumentov na predpovedanie najlepšej možnej odpovede na dopyt používateľa

- **RAG-Token** použitie dokumentov na generovanie nasledujúceho tokenu a následné vyhľadanie dokumentov na zodpovedanie dopytu používateľa

### Prečo používať RAG? 

- **Bohatstvo informácií:** zabezpečuje, že textové odpovede sú aktuálne. Zlepšuje tak výkon pri úlohách špecifických pre danú oblasť tým, že čerpá z internej znalostnej bázy.

- Obmedzuje vymýšľanie faktov využitím **overiteľných údajov** v znalostnej báze, ktoré poskytujú kontext pre dopyty používateľov.

- Je **nákladovo efektívny** pretože je ekonomickejší než dolaďovanie LLM

## Vytvorenie znalostnej bázy

Naša aplikácia vychádza z našich osobných údajov, konkrétne z lekcie o neurónových sieťach v učebnom pláne AI for Beginners.

### Vektorové databázy

Na rozdiel od tradičných databáz je vektorová databáza špecializovaná databáza určená na ukladanie, správu a vyhľadávanie vektorových reprezentácií. Ukladá číselné reprezentácie dokumentov. Prevod údajov na číselné vektorové reprezentácie uľahčuje našim systémom umelej inteligencie ich pochopenie a spracovanie.

Keďže počet vstupných tokenov pre LLM je obmedzený, pred vytvorením vektorových reprezentácií rozdeľujeme dokumenty na menšie časti. Keď používateľ položí otázku, vektorové reprezentácie najpodobnejšie dopytu pomôžu nájsť relevantné textové úseky, ktoré sa vrátia spolu s výzvou. Rozdelením sa tiež zníži počet tokenov odovzdávaných LLM, a tým sa môžu znížiť náklady.

Medzi obľúbené vektorové databázy patria Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant a DeepLake. Model Azure Cosmos DB môžete vytvoriť pomocou Azure CLI nasledujúcim príkazom:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Od textu k vektorovým reprezentáciám

Pred uložením údajov ich musíme previesť na vektorové reprezentácie. Pri práci s veľkými dokumentmi alebo dlhými textami ich môžete rozdeliť na menšie časti podľa dopytov, ktoré očakávate. Časti možno vytvárať na úrovni viet alebo odsekov. Keďže význam jednotlivých častí závisí od okolitých slov, môžete k nim pridať ďalší kontext, napríklad názov dokumentu alebo text pred danou časťou či za ňou. Údaje môžete rozdeliť takto:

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

Po rozdelení môžeme text previesť na vektorové reprezentácie pomocou rôznych modelov. Môžete použiť napríklad word2vec, ada-002 od OpenAI, Azure Computer Vision a mnohé ďalšie. Výber modelu závisí od používaných jazykov, typu kódovaného obsahu (textu/obrázkov/zvuku), veľkosti vstupu, ktorý dokáže zakódovať, a dĺžky výstupnej vektorovej reprezentácie.

Príklad vektorovej reprezentácie textu vytvorenej pomocou modelu `text-embedding-ada-002` od OpenAI:
![vektorová reprezentácia slova cat](../../../translated_images/sk/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Vyhľadávanie a vektorové vyhľadávanie

Keď používateľ položí otázku, vyhľadávací modul ju pomocou enkodéra dopytov prevedie na vektor a potom v indexe vyhľadávania dokumentov hľadá relevantné vektory súvisiace so vstupom. Následne prevedie vstupný vektor aj vektory dokumentov na text a odovzdá ich LLM.

### Vyhľadávanie

Vyhľadávanie prebieha vtedy, keď sa systém pokúša rýchlo nájsť v indexe dokumenty, ktoré spĺňajú kritériá vyhľadávania. Cieľom vyhľadávacieho modulu je získať dokumenty, ktoré poskytnú kontext a ukotvia LLM vo vašich údajoch.

V našej databáze môžeme vyhľadávať viacerými spôsobmi, napríklad:

- **Vyhľadávanie podľa kľúčových slov** – používa sa na vyhľadávanie textu

- **Vektorové vyhľadávanie** – prevádza dokumenty z textu na vektorové reprezentácie pomocou modelov na vytváranie vektorových reprezentácií, čo umožňuje **sémantické vyhľadávanie** založené na význame slov. Vyhľadávanie sa vykoná dopytovaním dokumentov, ktorých vektorové reprezentácie sú najbližšie k otázke používateľa.

- **Hybridné vyhľadávanie** – kombinácia vyhľadávania podľa kľúčových slov a vektorového vyhľadávania.

Problém pri vyhľadávaní nastáva vtedy, keď databáza neobsahuje podobnú odpoveď na dopyt. Systém potom vráti najlepšie dostupné informácie. Môžete však použiť postupy, ako je nastavenie maximálnej vzdialenosti pre relevanciu alebo hybridné vyhľadávanie, ktoré kombinuje vyhľadávanie podľa kľúčových slov a vektorové vyhľadávanie. V tejto lekcii použijeme hybridné vyhľadávanie, ktoré kombinuje oba spôsoby. Údaje uložíme do dátového rámca so stĺpcami obsahujúcimi jednotlivé časti a ich vektorové reprezentácie.

### Vektorová podobnosť

Vyhľadávací modul prehľadá znalostnú databázu a nájde blízke vektorové reprezentácie – najbližších susedov –, pretože predstavujú podobné texty. V tomto scenári sa dopyt používateľa najprv prevedie na vektorovú reprezentáciu a potom sa porovná s podobnými reprezentáciami. Najbežnejšou mierou na porovnávanie vektorovej podobnosti je kosínusová podobnosť, ktorá vychádza z uhla medzi dvoma vektormi.

Na meranie podobnosti môžeme použiť aj ďalšie metriky, napríklad euklidovskú vzdialenosť, ktorá predstavuje priamu vzdialenosť medzi koncovými bodmi vektorov, a skalárny súčin, ktorý meria súčet súčinov zodpovedajúcich prvkov dvoch vektorov.

### Vyhľadávací index

Pred vyhľadávaním musíme pre našu znalostnú bázu vytvoriť vyhľadávací index. Index bude uchovávať naše vektorové reprezentácie a umožní rýchlo načítať najpodobnejšie časti aj z veľkej databázy. Index môžeme vytvoriť lokálne pomocou:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Opätovné zoradenie

Po vyhľadaní v databáze možno bude potrebné zoradiť výsledky od najrelevantnejších. Model LLM na opätovné zoradenie využíva strojové učenie na zvýšenie relevancie výsledkov vyhľadávania tým, že ich zoradí podľa relevantnosti. V službe Azure AI Search sa výsledky automaticky opätovne zoraďujú pomocou sémantického modelu na opätovné zoradenie. Príklad fungovania opätovného zoradenia pomocou najbližších susedov:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Voliteľné cvičenie: odmietanie otázok bez podporných pasáží

Vyššie uvedený index používa predvolenú euklidovskú vzdialenosť: **menšie vzdialenosti sú lepšie**. `kneighbors` stále však vráti najbližšie pasáže, aj keď žiadna z nich neodpovedá na otázku. Skúste pred použitím pasáží nastaviť maximálnu vzdialenosť:

1. Vytvorte označenú kalibračnú množinu s niekoľkými otázkami, na ktoré odpovedajú údaje z lekcie, napríklad „Aký typ klasifikácie vykonáva perceptrón?“ a „Ktoré rámce neurónových sietí sa v lekcii spomínajú?“, a s niekoľkými otázkami, na ktoré tieto údaje zámerne neodpovedajú, napríklad „Aké je hlavné mesto Japonska?“ a „Ako upiecť kváskový chlieb?“. Skontrolujte zdrojové pasáže a overte označenia.
2. Preveďte každú otázku na vektorovú reprezentáciu pomocou `create_embeddings`, použite ju ako dopyt `nbrs.kneighbors([query_vector])`a zaznamenajte najbližšiu vzdialenosť (`distances[0][0]`) spolu s jej označením. Porovnajte vzdialenosti a na základe týchto označených príkladov vyberte maximálnu hodnotu; výsledky sa môžu prekrývať, preto zohľadnite aj otázky s podpornými údajmi, ktoré boli odmietnuté, aj otázky bez podpory, ktoré boli prijaté.
3. Otestujte zvolenú maximálnu hodnotu na samostatných otázkach s podporou aj bez nej, ktoré sa nepoužili pri kalibrácii. Skontrolujte získané pasáže a porovnajte rozhodnutia s označeniami. Ak sú výsledky slabé, upravte kalibračnú množinu a znova vyhodnoťte nové odložené otázky.
4. Ako rozšírenie nižšie uvedeného chatbota priraďte každú vrátenú vzdialenosť k jej indexu a zahrňte iba časti, ktorých vzdialenosť je **menšia alebo rovná** zvolenej maximálnej hodnote. Ak túto podmienku nespĺňa žiadna časť, pred zavolaním modelu vráťte napríklad správu „V poskytnutých dokumentoch nie je dostatok dôkazov na zodpovedanie tejto otázky.“ V opačnom prípade použite ako kontext iba vyhovujúce časti.

Vzdialenosť je heuristika, nie dôkaz, že pasáž odpovedá na otázku. Ak sa zmení korpus alebo vektorové reprezentácie, maximálnu hodnotu znova kalibrujte; nepoužívajte prahovú hodnotu z inej metriky vzdialenosti alebo podobnosti.

## Spojenie všetkých častí

Posledným krokom je pridať do riešenia náš LLM, aby sme získali odpovede ukotvené v našich údajoch. Môžeme to implementovať takto:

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

## Vyhodnotenie našej aplikácie

### Metriky vyhodnotenia

- Kvalita poskytnutých odpovedí – či znejú prirodzene, plynulo a ľudsky

- Ukotvenie v údajoch: posúdenie, či odpoveď vychádza z poskytnutých dokumentov

- Relevantnosť: posúdenie, či odpoveď zodpovedá položenej otázke a súvisí s ňou

- Plynulosť – či je odpoveď gramaticky zmysluplná

## Prípady použitia RAG (Generovanie rozšírené o vyhľadávanie) a vektorové databázy

Existuje mnoho prípadov použitia, v ktorých môže RAG vylepšiť vašu aplikáciu, napríklad:

- Otázky a odpovede: ukotvenie chatu vo firemných údajoch, aby ho zamestnanci mohli využívať na kladenie otázok.

- Odporúčacie systémy: vytvorenie systému, ktorý vyhľadáva najpodobnejšie položky, napríklad filmy, reštaurácie a mnoho ďalšieho.

- Chatboty: môžete ukladať históriu chatu a prispôsobovať konverzáciu na základe údajov používateľa.

- Vyhľadávanie obrázkov na základe vektorových reprezentácií, užitočné pri rozpoznávaní obrázkov a detekcii anomálií.

## Zhrnutie

V tejto lekcii sme prebrali základy RAG – od pridávania údajov do aplikácie až po spracovanie dopytu a generovanie odpovede. Rámce ako Semantic Kernel a LangChain vám môžu pomôcť usporiadať procesy vyhľadávania. Ak vaša aplikácia potrebuje agenta, ktorý rozhoduje, kedy vyhľadávať informácie alebo volať ďalšie nástroje, pokračujte lekciou [Lekcia 17: Vytváranie agentov umelej inteligencie](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), v ktorej sa používajú Microsoft Agent Framework a Microsoft Foundry.

## Zadanie

Ak chcete pokračovať v štúdiu generovania rozšíreného o vyhľadávanie (RAG) môžete vytvoriť:

- Vytvorte front-end aplikácie pomocou rámca podľa vlastného výberu

- Použite rámec LangChain alebo Semantic Kernel a vytvorte vlastnú verziu aplikácie.

Gratulujeme k absolvovaniu lekcie 👏.

## Učenie sa tu nekončí, pokračujte ďalej

Po absolvovaní tejto lekcie si pozrite našu kolekciu [Vzdelávacia kolekcia o generatívnej umelej inteligencii](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a pokračujte v rozširovaní svojich znalostí o generatívnej umelej inteligencii!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->