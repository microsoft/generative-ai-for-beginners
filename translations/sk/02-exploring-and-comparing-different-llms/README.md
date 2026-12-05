# Preskúmanie a porovnanie rôznych LLM

[![Preskúmanie a porovnanie rôznych LLM](../../../translated_images/sk/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Kliknite na obrázok vyššie pre zobrazenie videa z tejto lekcie_

V predchádzajúcej lekcii sme videli, ako Generatívna AI mení technologickú krajinu, ako fungujú veľké jazykové modely (LLM) a ako ich môže firma – ako náš startup – aplikovať na svoje prípadové použitie a rásť! V tejto kapitole sa snažíme porovnať a kontrastovať rôzne typy veľkých jazykových modelov (LLM), aby sme pochopili ich klady a zápory.

Ďalším krokom na ceste nášho startupu je preskúmať aktuálnu krajinu LLM a pochopiť, ktoré sú vhodné pre náš prípad použitia.

## Úvod

Táto lekcia pokryje:

- Rôzne typy LLM v súčasnej krajine.
- Testovanie, iterovanie a porovnávanie rôznych modelov pre váš prípad použitia v Azure.
- Ako nasadiť LLM.

## Ciele učenia

Po dokončení tejto lekcie budete schopní:

- Vybrať správny model pre váš prípad použitia.
- Pochopiť, ako testovať, iterovať a zlepšovať výkon vášho modelu.
- Vedieť, ako firmy nasadzujú modely.

## Pochopiť rôzne typy LLM

LLM môžu mať viacero kategorizácií založených na ich architektúre, trénovacích dátach a prípadov použitia. Pochopenie týchto rozdielov pomôže nášmu startupu vybrať správny model pre daný scenár a pochopiť, ako model testovať, iterovať a zlepšovať jeho výkon.

Existuje veľa rôznych typov LLM modelov, váš výber modelu závisí od toho, na čo ich chcete použiť, vaše dáta, koľko ste ochotní zaplatiť a ďalšie faktory.

Podľa toho, či chcete modely použiť na text, zvuk, video, generovanie obrázkov a podobne, môžete si zvoliť iný typ modelu.

- **Rozpoznávanie zvuku a reči**. Modely štýlu Whisper sú stále užitočné všeobecné modely rozpoznávania reči, ale v produkcii sa teraz používajú aj novšie modely pre reč na text ako `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` a varianty diarizácie. Pre váš scenár vyhodnoťte jazykové pokrytie, diarizáciu, podporu v reálnom čase, latenciu a náklady. Viac sa dozviete v [dokumentácii OpenAI na reč na text](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Generovanie obrázkov**. DALL-E a Midjourney sú dobre známe možnosti generovania obrázkov, ale súčasné OpenAI obrázkové API sú zamerané na GPT Image modely ako `gpt-image-2`, zatiaľ čo Stable Diffusion, Imagen, Flux a ďalšie rodiny modelov sú tiež bežné voľby. Porovnajte dodržiavanie promptov, podporu editácie, kontrolu štýlu, bezpečnostné požiadavky a licencovanie. Viac sa dozviete v [sprievodcovi generovaním obrázkov OpenAI](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) a v kapitole 9 tohto kurikula.

- **Generovanie textu**. Textové modely teraz zahŕňajú špičkové modely, modely na uvažovanie, menšie modely s nízkou latenciou a modely s otvorenými váhami. Aktuálne príklady zahŕňajú OpenAI GPT-5.x modely, Anthropic Claude 4.x modely, Google Gemini 3.x modely, Meta Llama 4 modely a Mistral modely. Nevychádzajte len z dátumu vydania alebo ceny; porovnajte kvalitu úloh, latenciu, kontextové okno, používanie nástrojov, bezpečnostné správanie, regionálnu dostupnosť a celkové náklady. [Katalóg modelov Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) je dobrým miestom na porovnanie modelov dostupných v Azure.

- **Multimodalita**. Mnohé súčasné modely dokážu spracovať viac než len text. Niektoré prijímajú obraz, zvuk alebo video vstupy; niektoré môžu volať nástroje; a špecializované modely môžu generovať obrázky, zvuk alebo video. Napríklad súčasné OpenAI modely podporujú text aj obrazové vstupy, Gemini modely môžu podporovať text, kód, obraz, zvuk a video vstupy v závislosti od variantu, a Llama 4 Scout a Maverick sú natívne multimodálne modely s otvorenými váhami. Pred vytváraním pracovného procesu vždy skontrolujte kartu modelu pre podporované vstupné a výstupné modalit.

Výber modelu znamená, že získate základné schopnosti, ktoré však nemusia byť postačujúce. Často máte dáta špecifické pre vašu firmu, o ktorých musíte LLM nejako informovať. Existuje niekoľko možností, ako to pristúpiť, viac v nasledujúcich sekciách.

### Základné modely verzus LLM

Termín Základný model bol [ukončený vedcami zo Stanfordu](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) a definovaný ako AI model, ktorý spĺňa určité kritériá, ako napríklad:

- **Trénujú sa pomocou neoznačeného učenia alebo samo-učenia**, teda na neoznačených multimodálnych dátach, a nevyžadujú ľudské anotovanie alebo označovanie dát počas tréningu.
- **Sú to veľmi veľké modely**, založené na veľmi hlbokých neurónových sieťach trénovaných na miliardách parametrov.
- **Normálne slúžia ako ‘základ’ pre iné modely**, čo znamená, že môžu byť použité ako východiskový bod pre iné modely, ktoré sa na ne potom doladia.

![Základné modely verzus LLM](../../../translated_images/sk/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Zdroj obrázka: [Essential Guide to Foundation Models and Large Language Models | od Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Pre ďalšie objasnenie tohto rozlíšenia, vezmime ChatGPT ako historický príklad. Skoré verzie ChatGPT používali GPT-3.5 ako základný model. OpenAI potom použilo chat-špecifické dáta a zarovnávacie techniky na vytvorenie doladeného modelu, ktorý fungoval lepšie v konverzačných situáciách, ako sú chatboty. Moderné AI služby často prepínajú medzi viacerými variantami modelov, takže názov služby a názov základného modelu nie sú vždy totožné.

![Základný model](../../../translated_images/sk/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Zdroj obrázka: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Otvorené váhy/Otvorený zdroj verzus Vlastnícke modely

Ďalší spôsob kategorizácie LLM je, či majú otvorené váhy, sú open-source alebo vlastnícke.

Open-source a open-weight modely sprístupňujú modelové artefakty na kontrolu, stiahnutie alebo prispôsobenie, ale ich licencie sa líšia. Niektoré sú plne otvorené, iné sú open-weight modely s obmedzeniami používania. Sú užitočné, keď firma potrebuje väčšiu kontrolu nad nasadením, lokalitu dát, náklady alebo prispôsobenie. Tímy však musia stále skontrolovať licenčné podmienky, náklady na servovanie, údržbu, bezpečnostné aktualizácie a kvalitu hodnotenia pred použitím v produkcii. Príklady zahŕňajú [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), niektoré [Mistral modely](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst) a mnohé modely hosťované na [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Vlastnícke modely sú vo vlastníctve a hostované poskytovateľom. Tieto modely sú často optimalizované pre spravované produkčné použitie a môžu ponúkať silnú podporu, bezpečnostné systémy, integráciu nástrojov a škálovanie. Avšak zákazníci zvyčajne nemôžu skontrolovať alebo meniť váhy modelu a musia posúdiť podmienky poskytovateľa týkajúce sa súkromia, uchovávania dát, súladu a prijateľného použitia. Príklady zahŕňajú [OpenAI modely](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst) a [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Embedding verzus generovanie obrázkov verzus generovanie textu a kódu

LLM je možné kategorizovať aj podľa výstupu, ktorý generujú.

Embedding sú súbor modelov, ktoré dokážu premeniť text do číselnej formy, nazývanej embedding, čo je číselná reprezentácia vstupného textu. Embeddingy uľahčujú strojom porozumieť vzťahom medzi slovami alebo vetami a môžu byť používané ako vstupy inými modelmi, ako sú klasifikačné modely alebo shlukovacie modely, ktoré majú lepší výkon na číselných dátach. Embedding modely sa často používajú na transfer learning, kde je model vybudovaný pre náhradnú úlohu, pre ktorú je veľké množstvo dát, a potom sa váhy modelu (embeddingy) znovu používajú pre iné nasledujúce úlohy. Príkladom tejto kategórie sú [OpenAI embeddingy](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Embedding](../../../translated_images/sk/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Modely na generovanie obrázkov sú také, ktoré generujú obrázky. Tieto modely sa často používajú na úpravu obrázkov, syntézu obrázkov a preklad obrázkov. Modely generovania obrázkov sa často trénujú na veľkých datasetoch obrázkov, ako je [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), a môžu sa použiť na generovanie nových obrázkov alebo na úpravu existujúcich obrázkov pomocou techník ako inpainting, super-resolution a kolorovanie. Príklady zahŕňajú [GPT Image modely](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [Stable Diffusion modely](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst) a Imagen modely.

![Generovanie obrázkov](../../../translated_images/sk/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Modely pre generovanie textu a kódu sú modely, ktoré generujú text alebo kód. Tieto modely sa často používajú na sumarizáciu textu, preklad a odpovede na otázky. Modely generovania textu sa často trénujú na veľkých datasetoch textu, ako je [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), a môžu sa použiť na generovanie nového textu alebo na odpovedanie na otázky. Modely generovania kódu, ako napríklad [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), sa často trénujú na veľkých datasetoch kódu, ako je GitHub, a môžu sa použiť na generovanie nového kódu alebo na opravu chýb v existujúcom kóde.

![Generovanie textu a kódu](../../../translated_images/sk/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Encoder-Decoder verzus len Decoder

Aby sme hovorili o rôznych typoch architektúr LLM, použijme analógiu.

Predstavte si, že váš manažér vám zadal úlohu napísať kvíz pre študentov. Máte dvoch kolegov; jeden dohliada na tvorbu obsahu a druhý na jeho kontrolu.

Tvorca obsahu je ako len decoder model: môže sa pozrieť na tému, vidieť, čo ste už napísali, a potom pokračovať v generovaní obsahu na základe toho kontextu. Sú veľmi dobrí v písaní zaujímavého a informatívneho obsahu, ale nie sú vždy najlepšou voľbou, keď je úlohou iba klasifikovať, vyhľadávať alebo kódovať informácie. Príkladmi modelov len decoder sú GPT a Llama modely.

Kontrolór je ako encoder-only model, ktorý sa pozerá na napísaný kurz a odpovede, všimne si vzťah medzi nimi a rozumie kontextu, ale nie je dobrý v generovaní obsahu. Príkladom encoder-only modelu je BERT.

Predstavte si, že máme niekoho, kto by mohol zároveň tvoriť aj kontrolovať kvíz, to je encoder-decoder model. Niektorými príkladmi sú BART a T5.

### Služba verzus Model

Teraz si povedzme rozdiel medzi službou a modelom. Služba je produkt ponúkaný poskytovateľom cloudových služieb a často predstavuje kombináciu modelov, dát a iných komponentov. Model je jadro služby a často je to základný model, ako napríklad LLM.

Služby sú často optimalizované pre produkčné použitie a sú často ľahšie použiteľné než modely cez grafické rozhranie. Služby však nie sú vždy bezplatné a môžu vyžadovať predplatné alebo platbu za používanie na oplátku za využívanie vybavenia a zdrojov vlastníka služby, optimalizovanie nákladov a jednoduché škálovanie. Príkladom služby je [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), ktorá ponúka plán platby podľa použitia, čo znamená, že používatelia platia úmerne tomu, koľko službu využijú. Azure OpenAI Service tiež poskytuje bezpečnosť na úrovni podnikov a rámec zodpovednej AI nad schopnosťami modelov.

Modely sú artefakty neurónovej siete: parametre, váhy, architektúra, tokenizér a podporná konfigurácia. Běh modelu lokálne alebo v súkromnom prostredí vyžaduje vhodný hardvér, infraštruktúru servovania, monitorovanie a buď kompatibilnú open-source/open-weight licenciu, alebo komerčnú licenciu. Open-weight modely ako Llama 4 alebo Mistral modely môžu byť self-hosted, ale stále vyžadujú výpočtový výkon a prevádzkovú expertízu.

## Ako testovať a iterovať s rôznymi modelmi pre pochopenie výkonu na Azure

Keď náš tím preskúma súčasný stav LLM a identifikuje niekoľko dobrých kandidátov pre svoje scenáre, ďalším krokom je testovanie na vlastných dátach a pracovnej záťaži. Je to iteratívny proces založený na experimentoch a meraniach.
Väčšina modelov, ktoré sme spomenuli v predchádzajúcich odstavcoch (OpenAI modely, open-weight modely ako Llama 4 a Mistral a modely Hugging Face) sú dostupné v [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), predtým Azure AI Studio/Azure AI Foundry, je jednotná platforma Azure pre tvorbu AI aplikácií a agentov. Pomáha vývojárom spravovať životný cyklus od experimentovania a hodnotenia až po nasadenie, monitorovanie a správu. Katalóg modelov v Microsoft Foundry umožňuje používateľom:

- Nájsť zaujímavý základný model v katalógu, vrátane modelov predávaných Azure a modelov od partnerov a komunity. Používatelia môžu filtrovať podľa úlohy, poskytovateľa, licencie, možnosti nasadenia alebo mena.

![Katalóg modelov](../../../translated_images/sk/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Prezrieť kartu modelu vrátane detailného popisu zamýšľaného použitia a trénovacích dát, ukážok kódu a výsledkov hodnotenia v rámci internej knižnice hodnotení.

![Karta modelu](../../../translated_images/sk/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Porovnať benchmarky naprieč modelmi a datasetmi z dostupného priemyslu, aby sa zistilo, ktorý model najlepšie vyhovuje obchodnému scenáru, cez panel [Model Benchmarks](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst).

![Benchmarky modelov](../../../translated_images/sk/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Doladiť podporované modely na vlastných tréningových dátach na zlepšenie výkonu modelu v konkrétnej záťaži, využívajúc experimentovanie a možnosti sledovania v Microsoft Foundry.

![Ladenie modelov](../../../translated_images/sk/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Nasadiť originálny predtrénovaný model alebo doladenú verziu na vzdialený endpoint pre inferenciu v reálnom čase, využívajúc spravované výpočty alebo serverless možnosti nasadenia, aby aplikácie mohli model spotrebovávať.

![Nasadenie modelu](../../../translated_images/sk/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Nie všetky modely v katalógu sú momentálne dostupné na doladenie a/alebo nasadenie podľa platby za použitie. Skontrolujte kartu modelu pre podrobnosti o schopnostiach a obmedzeniach modelu.

## Zlepšenie výsledkov LLM

Náš startup tím skúmal rôzne typy LLM a cloudovú platformu (Microsoft Foundry), ktorá nám umožňuje porovnávať rôzne modely, hodnotiť ich na testovacích dátach, zlepšovať výkon a nasadzovať ich na inference endpointy.

Kedy by však mali zvážiť doladenie modelu namiesto použitia predtrénovaného? Existujú aj iné prístupy na zlepšenie výkonu modelu na špecifických úlohách?

Existuje niekoľko prístupov, ktoré podnik môže využiť, aby získal požadované výsledky z LLM. Pri nasadení LLM do produkcie môžete vybrať rôzne typy modelov s rôznou mierou trénovanosti, pričom odlišná je aj zložitosť, cena a kvalita. Tu sú rôzne prístupy:

- **Prompt engineering s kontextom**. Myšlienkou je poskytnúť dostatok kontextu pri promptovaní, aby ste získali požadované odpovede.

- **Retrieval Augmented Generation, RAG**. Vaše dáta môžu byť napríklad v databáze alebo webovom endpointe, aby sa zabezpečilo, že tieto dáta alebo ich podmnožina sú zahrnuté pri promptovaní, môžete načítať relevantné dáta a pridať ich do promptu používateľa.

- **Doladený model**. Tu ste ďalej trénovali model na svojich vlastných dátach, čo viedlo k presnejšiemu a citlivejšiemu modelu na vaše potreby, no môže byť nákladné.

![LLMs deployment](../../../translated_images/sk/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Zdroj obrázka: [Four Ways that Enterprises Deploy LLMs | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Prompt Engineering s kontextom

Predtrénované LLM veľmi dobre fungujú na všeobecných úlohách spracovania prirodzeného jazyka, dokonca aj s krátkym promptom, ako je veta na doplnenie alebo otázka – takzvané „zero-shot“ učenie.

Čím viac používateľ dokáže svoj dotaz rámcovať podrobným požiadavkom a príkladmi – kontextom – tým presnejšia a bližšia očakávaniam používateľa bude odpoveď. Hovoríme o „one-shot“ učení, ak prompt obsahuje iba jeden príklad a o „few shot“ učení, ak obsahuje viac príkladov.
Prompt engineering s kontextom je najnákladovo efektívnejší prístup na začiatok.

### Retrieval Augmented Generation (RAG)

LLM majú obmedzenie, že môžu použiť len dáta, ktoré boli použité počas ich trénovania na generovanie odpovede. To znamená, že nepoznajú fakty, ktoré sa udiali po ich trénovaní, a nedokážu pristupovať k neverejným informáciám (ako napríklad firemné dáta).
Toto sa dá prekonať pomocou RAG, techniky, ktorá dopĺňa prompt o externé dáta vo forme častí dokumentov, pričom sa rešpektujú limity dĺžky promptu. Toto podporujú nástroje vector databáz (ako napríklad [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)), ktoré vyhľadávajú užitočné časti z rôznych preddefinovaných dátových zdrojov a pridávajú ich do kontextu promptu.

Táto technika je veľmi užitočná, keď podnik nemá dostatok dát, času alebo zdrojov na doladenie LLM, ale stále chce zlepšiť výkon na špecifickej úlohe a znížiť riziká zmyšlených, zastaraných alebo nepodložených odpovedí.

### Doladený model

Doladenie je proces, ktorý využíva transfer learning na „prispôsobenie“ modelu konkrétnej úlohe alebo riešeniu špecifického problému. Na rozdiel od few-shot učenia a RAG vedie k vytvoreniu nového modelu s aktualizovanými váhami a biasmi. Vyžaduje si súbor tréningových príkladov pozostávajúcich z jedného vstupu (prompt) a jeho pridruženého výstupu (dokončenia).
Tento prístup je ideálny, ak:

- **Používate menšie modely špecifické pre úlohu**. Podnik chce doladiť menší model na úzku úlohu namiesto opakovaného promptovania väčšieho modelu, čo je nákladovo efektívnejšie a rýchlejšie riešenie.

- **Zohľadňujete latenciu**. Latencia je kľúčová pri konkrétnom použití, takže nie je možné použiť veľmi dlhé prompty alebo počet príkladov, z ktorých by sa mal model učiť, nezapadá do limitu dĺžky promptu.

- **Prispôsobovanie stabilnému správaniu**. Podnik má mnoho kvalitných príkladov a chce, aby model konzistentne dodržiaval vzor úlohy, formát výstupu, tón alebo doménovo špecifický štýl. Ak je hlavným problémom čerstvosť faktov alebo súkromné znalosti, ktoré sa často menia, použite RAG namiesto spoliehania sa iba na doladenie.

### Trénovaný model

Trénovanie LLM od začiatku je bezpochyby najnáročnejší a najzložitejší prístup, vyžadujúci obrovské množstvo dát, skúsených odborníkov a dostatočnú výpočtovú kapacitu. Túto možnosť by ste mali zvážiť len v prípade, že podnik má doménovo špecifické použitie a veľké množstvo doménovo zameraných dát.

## Overenie vedomostí

Aký by mohol byť dobrý prístup na zlepšenie výsledkov dokončenia LLM?

1. Prompt engineering s kontextom
1. RAG
1. Doladený model

A: Všetky tri môžu pomôcť. Začnite s prompt engineeringom a kontextom pre rýchle zlepšenia a použite RAG, keď model potrebuje aktuálne fakty alebo súkromné biznesové dáta. Vyberte doladenie, ak máte dostatok kvalitných príkladov a potrebujete, aby model konzistentne dodržiaval vzor úlohy, formát, tón alebo doménu.

## 🚀 Výzva

Prečítajte si viac o tom, ako môžete [použiť RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) pre váš podnik.

## Skvelá práca, pokračujte vo svojom učení

Po dokončení tejto lekcie si pozrite našu [kolekciu Generative AI Learning](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), aby ste pokračovali vo zdokonaľovaní svojich znalostí o generatívnej AI!

Prejdite do lekcie 3, kde sa pozrieme, ako [stavať s generatívnou AI zodpovedne](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->