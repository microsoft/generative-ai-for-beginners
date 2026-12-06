# Vývoj vyhľadávacích aplikácií

[![Úvod do generatívnej AI a veľkých jazykových modelov](../../../translated_images/sk/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Kliknite na obrázok vyššie pre zobrazenie videa k tejto lekcii_

Veľké jazykové modely (LLM) nie sú len o chatbotov a generovaní textu. Je tiež možné vytvárať vyhľadávacie aplikácie pomocou Embeddings (vkladov). Embeddings sú numerické reprezentácie údajov, známe aj ako vektory, a môžu sa používať na sémantické vyhľadávanie údajov.

V tejto lekcii vytvoríte vyhľadávaciu aplikáciu pre náš vzdelávací startup. Náš startup je nezisková organizácia, ktorá poskytuje bezplatné vzdelávanie študentom v rozvojových krajinách. Náš startup má veľké množstvo videí na YouTube, ktoré študenti môžu využiť na učenie o umelej inteligencii. Náš startup chce vytvoriť vyhľadávaciu aplikáciu, ktorá umožní študentom vyhľadávať videá na YouTube zadaním otázky.

Napríklad študent môže zadať otázku 'Čo sú Jupyter Notebooky?' alebo 'Čo je Azure ML' a vyhľadávacia aplikácia vráti zoznam videí na YouTube relevantných k otázke, a ešte lepšie, vyhľadávacia aplikácia vráti odkaz na čas videa, kde je odpoveď na otázku.

## Úvod

V tejto lekcii pokryjeme:

- Sémantické vs kľúčové slovo vyhľadávanie.
- Čo sú Textové embeddings.
- Vytváranie indexu textových embeddings.
- Vyhľadávanie v indexe textových embeddings.

## Ciele učenia

Po dokončení tejto lekcie budete schopní:

- Rozlíšiť rozdiel medzi sémantickým a kľúčovým slovným vyhľadávaním.
- Vysvetliť, čo sú textové embeddings.
- Vytvoriť aplikáciu používajúcu embeddings na vyhľadávanie údajov.

## Prečo vytvárať vyhľadávaciu aplikáciu?

Vytvorenie vyhľadávacej aplikácie vám pomôže pochopiť, ako používať embeddings na vyhľadávanie údajov. Naučíte sa tiež, ako vytvoriť vyhľadávaciu aplikáciu, ktorá môže študentom pomôcť rýchlo nájsť informácie.

Lekcia obsahuje embedding index pre prepisy z YouTube kanála Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1). AI Show je YouTube kanál, ktorý učí o umelej inteligencii a strojovom učení. Embedding index obsahuje embeddings pre každý prepis videí až do októbra 2023. Použijete embedding index na vytvorenie vyhľadávacej aplikácie pre náš startup. Vyhľadávacia aplikácia vracia odkaz na miesto vo videu, kde sa nachádza odpoveď na otázku. Je to skvelý spôsob, ako študenti môžu rýchlo nájsť potrebné informácie.

Nasleduje príklad sémantickej otázky 'môžete použiť rstudio s azure ml?'. Pozrite si URL YouTube, obsahuje časovú pečiatku, ktorá vás zavedie priamo na čas vo videu, kde je odpoveď na otázku.

![Sémantická otázka "môžete použiť rstudio s Azure ML"](../../../translated_images/sk/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Čo je sémantické vyhľadávanie?

Možno sa pýtate, čo je sémantické vyhľadávanie? Sémantické vyhľadávanie je technika vyhľadávania, ktorá využíva sémantiku, teda význam slov v dopyte na získanie relevantných výsledkov.

Tu je príklad sémantického vyhľadávania. Predstavte si, že hľadáte auto, mohli by ste vyhľadávať 'moje vysnívané auto'. Sémantické vyhľadávanie chápe, že nehľadáte `dreaming` o aute, ale že chcete kúpiť svoje `ideal` auto. Sémantické vyhľadávanie chápe váš zámer a vracia relevantné výsledky. Alternatívou je `keyword search`, ktorý by doslovne vyhľadával sny o autách a často by vracal nerelevantné výsledky.

## Čo sú Textové embeddings?

[Textové embeddings](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) sú technika reprezentácie textu používaná v [spracovaní prirodzeného jazyka](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Textové embeddings sú sémantické numerické reprezentácie textu. Embeddings sa používajú na reprezentáciu údajov spôsobom, ktorý je pre stroj ľahko pochopiteľný. Existuje mnoho modelov na tvorbu textových embeddings, v tejto lekcii sa zameriame na generovanie embeddings pomocou OpenAI Embedding Modelu.

Tu je príklad, predstavte si, že nasledujúci text je z prepisu jednej epizódy na YouTube kanáli AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Text by sme poslali cez OpenAI Embedding API a dostali by sme nasledujúci embedding pozostávajúci z 1536 čísel, teda vektora. Každé číslo vo vektore predstavuje iný aspekt textu. Pre stručnosť, tu sú prvých 10 čísel vo vektore.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Ako sa vytvára embedding index?

Embedding index pre túto lekciu bol vytvorený pomocou série Python skriptov. Skripty spolu s inštrukciami nájdete v [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) v priečinku 'scripts' pre túto lekciu. Tieto skripty nemusíte spúšťať, pretože embedding index je vám poskytnutý.

Skripty vykonávajú nasledujúce operácie:

1. Prepis každého YouTube videa v playlistu [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) sa stiahne.
2. Pomocou [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst) sa pokúsi extrahovať meno rečníka z prvých 3 minút prepisu videa. Meno rečníka pre každé video sa uloží v embedding indexe s názvom `embedding_index_3m.json`.
3. Text prepisu sa potom rozdelí do **3-minútových textových segmentov**. Segment zahŕňa približne 20 slov prekrývajúcich sa s nasledujúcim segmentom, aby sa zabezpečilo, že embedding segmentu nebude prerušený a poskytne sa lepší kontext pre vyhľadávanie.
4. Každý textový segment sa následne pošle do OpenAI Chat API, ktoré text zhrnie do 60 slov. Zhrnutie sa tiež uloží do embedding indexu `embedding_index_3m.json`.
5. Na záver sa text segmentu odošle do OpenAI Embedding API. Embedding API vráti vektor zložený z 1536 čísel, ktoré reprezentujú sémantický význam segmentu. Segment spolu s OpenAI embedding vektorom sa uloží do embedding indexu `embedding_index_3m.json`.

### Vektorové databázy

Pre jednoduchosť lekcie je embedding index uložený v JSON súbore s názvom `embedding_index_3m.json` a načítaný do Pandas DataFrame. Avšak v produkcii by bol embedding index uložený vo vektorovej databáze ako napríklad [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst) a ďalších.

## Pochopenie kosínovej podobnosti

Dozvedeli sme sa o textových embeddings, ďalším krokom je naučiť sa, ako používať textové embeddings na vyhľadávanie údajov a konkrétne nájsť najviac podobné embeddings vzhľadom na dotaz pomocou kosínovej podobnosti.

### Čo je kosínová podobnosť?

Kosínová podobnosť je mierou podobnosti medzi dvoma vektormi, často sa mu tiež hovorí `nearest neighbor search`. Na vykonanie vyhľadávania na základe kosínovej podobnosti je potrebné _vektorovať_ text _dotazu_ pomocou OpenAI Embedding API. Potom vypočítať _kosínovú podobnosť_ medzi vektorom dotazu a každým vektorom v embedding indexe. Nezabudnite, embedding index obsahuje vektor pre každý textový segment z prepisu videa na YouTube. Nakoniec výsledky zoradíme podľa kosínovej podobnosti a textové segmenty s najvyššou kosínovou podobnosťou sú najviac podobné dopytu.

Z matematického hľadiska kosínová podobnosť meria kosínus uhla medzi dvomi vektormi premietnutými do viacrozmerného priestoru. Toto meranie je výhodné, pretože ak sú dva dokumenty vzdialené veľkou Euklidovskou vzdialenosťou kvôli veľkosti, môžu mať stále menší uhol medzi nimi a teda vyššiu kosínovú podobnosť. Pre viac informácií o rovnicach kosínovej podobnosti pozrite si [Kosínová podobnosť](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Vytvorenie vašej prvej vyhľadávacej aplikácie

Ďalej sa naučíme, ako vytvoriť vyhľadávaciu aplikáciu pomocou embeddings. Vyhľadávacia aplikácia umožní študentom vyhľadávať video zadaním otázky. Aplikácia vráti zoznam videí relevantných k otázke. Aplikácia tiež vráti odkaz na miesto vo videu, kde je odpoveď na otázku.

Toto riešenie bolo vytvorené a testované na Windows 11, macOS a Ubuntu 22.04 s použitím Python 3.10 alebo novšieho. Python si môžete stiahnuť z [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst).

## Zadanie - vytvorenie vyhľadávacej aplikácie pre študentov

Na začiatku lekcie sme predstavili náš startup. Teraz nastal čas umožniť študentom vytvoriť vyhľadávaciu aplikáciu pre ich hodnotenia.

V tomto zadaní vytvoríte Azure OpenAI služby, ktoré sa použijú na vybudovanie vyhľadávacej aplikácie. Vytvoríte nasledujúce Azure OpenAI služby. Na dokončenie zadania budete potrebovať predplatné Azure.

### Spustenie Azure Cloud Shell

1. Prihláste sa do [Azure portálu](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Kliknite na ikonu Cloud Shell v pravom hornom rohu Azure portálu.
3. Vyberte **Bash** ako typ prostredia.

#### Vytvorenie skupiny prostriedkov

> Pre tieto inštrukcie používame skupinu prostriedkov s názvom "semantic-video-search" na východnom USA.
> Môžete zmeniť názov skupiny prostriedkov, ale pri zmene umiestnenia zdrojov,
> skontrolujte [tabuľku dostupnosti modelov](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Vytvorenie zdroja Azure OpenAI Service

V Azure Cloud Shell spustite nasledujúci príkaz na vytvorenie Azure OpenAI služobného zdroja.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Získanie endpointu a kľúčov pre použitie v tejto aplikácii

V Azure Cloud Shell spustite nasledujúce príkazy na získanie endpointu a kľúčov pre Azure OpenAI služobný zdroj.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Nasadenie OpenAI Embedding modelu

V Azure Cloud Shell spustite nasledujúci príkaz na nasadenie OpenAI Embedding modelu.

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

Otvorte [riešenie v notebooku](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) v GitHub Codespaces a postupujte podľa pokynov v Jupyter Notebooku.

Keď spustíte notebook, budete vyzvaní na zadanie dopytu. Vstupné pole bude vyzerať takto:

![Vstupné pole pre zadanie dopytu používateľom](../../../translated_images/sk/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Skvelá práca! Pokračujte v učení

Po dokončení tejto lekcie si pozrite našu [kolekciu učenia o generatívnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), aby ste ďalej zlepšovali svoje znalosti o generatívnej AI!

Prejdite na Lekciu 9, kde sa pozrieme, ako [vytvárať aplikácie na generovanie obrázkov](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->