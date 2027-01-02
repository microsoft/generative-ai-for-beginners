# Skúmanie a porovnávanie rôznych LLM

[![Skúmanie a porovnávanie rôznych LLM](../../../translated_images/sk/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Kliknutím na obrázok vyššie si pozriete video tejto lekcie_

V predchádzajúcej lekcii sme videli, ako generatívna AI mení technologické prostredie, ako fungujú veľké jazykové modely (LLM) a ako ich môže podnik – napríklad náš startup – využiť vo svojich prípadoch použitia a rásť! V tejto kapitole sa pozrieme na porovnanie rôznych typov veľkých jazykových modelov (LLM) a ich výhody a nevýhody.

Ďalším krokom na ceste nášho startupu je preskúmať súčasnú ponuku LLM a zistiť, ktoré sú vhodné pre náš prípad použitia.

## Úvod

V tejto lekcii sa budeme venovať týmto témam:

- Rôzne typy LLM v súčasnej ponuke.
- Testovanie, iterovanie a porovnávanie rôznych modelov pre váš prípad použitia v Azure.
- Nasadenie LLM.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť:

- Vybrať správny model pre svoj prípad použitia.
- Pochopiť, ako testovať, iterovať a zlepšovať výkon modelu.
- Vedieť, ako podniky nasadzujú modely.

## Pochopenie rôznych typov LLM

LLM možno kategorizovať viacerými spôsobmi podľa ich architektúry, trénovacích dát a prípadov použitia. Pochopenie týchto rozdielov pomôže nášmu startupu vybrať správny model pre daný scenár a porozumieť tomu, ako testovať, iterovať a zlepšovať jeho výkon.

Existuje mnoho rôznych typov LLM; výber modelu závisí od toho, na čo ho chcete používať, aké máte dáta, koľko ste ochotní zaplatiť a od ďalších faktorov.

Ak chcete modely používať na prácu s textom, zvukom, videom, generovanie obrázkov a podobne, môžete si vybrať rôzne typy modelov.

- **Rozpoznávanie zvuku a reči**. Modely typu Whisper sú stále užitočné univerzálne modely na rozpoznávanie reči, no medzi produkčné možnosti dnes patria aj novšie modely na prevod reči na text, napríklad `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, ako aj varianty s diarizáciou. Pre svoj scenár vyhodnoťte jazykové pokrytie, diarizáciu, podporu spracovania v reálnom čase, latenciu a náklady. Viac sa dozviete v [dokumentácii OpenAI k prevodu reči na text](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Generovanie obrázkov**. DALL-E a Midjourney sú známe možnosti na generovanie obrázkov, no súčasné rozhrania API OpenAI na prácu s obrázkami sa zameriavajú na modely GPT Image, napríklad `gpt-image-2`, zatiaľ čo Stable Diffusion, Imagen, Flux a ďalšie rodiny modelov sú tiež bežnou voľbou. Porovnajte dodržiavanie pokynov, podporu úprav, kontrolu štýlu, bezpečnostné požiadavky a licencie. Viac sa dozviete v [príručke OpenAI na generovanie obrázkov](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) a v 9. kapitole tohto kurikula.

- **Generovanie textu**. Textové modely dnes zahŕňajú špičkové modely, modely uvažovania, menšie modely s nízkou latenciou a modely s otvorenými váhami. Medzi aktuálne príklady patria modely OpenAI GPT-5.x, Anthropic Claude 4.x, Google Gemini 3.x, Meta Llama 4 a Mistral. Nevyberajte si model iba podľa dátumu vydania alebo ceny; porovnajte kvalitu pri konkrétnych úlohách, latenciu, veľkosť kontextového okna, používanie nástrojov, bezpečnostné správanie, regionálnu dostupnosť a celkové náklady. Dobrým miestom na porovnávanie modelov dostupných v Azure je [katalóg modelov Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) .

- **Multimodalita**. Mnohé súčasné modely dokážu spracúvať viac než len text. Niektoré prijímajú obrazové, zvukové alebo video vstupy, niektoré dokážu volať nástroje a špecializované modely môžu generovať obrázky, zvuk alebo video. Napríklad súčasné modely OpenAI podporujú textové a obrazové vstupy, modely Gemini môžu podľa variantu podporovať textové, kódové, obrazové, zvukové a video vstupy a modely Llama 4 Scout a Maverick sú multimodálne modely s otvorenými váhami. Pred vytvorením pracovného postupu založeného na konkrétnom modeli si vždy overte v jeho karte, ktoré vstupné a výstupné modality podporuje.

Výberom modelu získate určité základné funkcie, ktoré však nemusia stačiť. Často máte vlastné firemné dáta, o ktorých potrebujete LLM nejako informovať. Existuje niekoľko spôsobov, ako k tomu pristupovať; viac sa o nich dozviete v nasledujúcich častiach.

### Základné modely verzus LLM

Pojem základný model (Foundation Model) [vytvorili výskumníci zo Stanfordu](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) a definovali ho ako model umelej inteligencie, ktorý spĺňa určité kritériá, napríklad:

- **Trénujú sa pomocou nesupervidovaného alebo samo-supervidovaného učenia**, čiže trénujú sa na neoznačených multimodálnych dátach a v procese trénovania nevyžadujú ľudskú anotáciu ani označovanie dát.
- **Sú to veľmi veľké modely**, založené na veľmi hlbokých neurónových sieťach trénovaných s miliardami parametrov.
- **Zvyčajne slúžia ako „základ“ pre ďalšie modely**, to znamená, že ich možno použiť ako východiskový bod na tvorbu ďalších modelov, napríklad doladením.

![Základné modely verzus LLM](../../../translated_images/sk/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Zdroj obrázka: [Základná príručka k základným modelom a veľkým jazykovým modelom | od Babara M. Bhattiho | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Na ďalšie objasnenie tohto rozdielu si uveďme ChatGPT ako historický príklad. Prvé verzie ChatGPT používali GPT-3.5 ako základný model. OpenAI potom využila dáta špecifické pre konverzácie a techniky zosúlaďovania na vytvorenie doladenej verzie, ktorá lepšie fungovala v konverzačných scenároch, napríklad v četovacích robotoch. Moderné služby umelej inteligencie často prepínajú medzi viacerými variantmi modelov, takže názov služby a názov použitého modelu nie sú vždy totožné.

![Základný model](../../../translated_images/sk/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Zdroj obrázka: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Modely s otvorenými váhami/Modely s otvoreným zdrojovým kódom verzus proprietárne modely

Ďalším spôsobom kategorizácie LLM je rozlíšenie medzi modelmi s otvorenými váhami, modelmi s otvoreným zdrojovým kódom a proprietárnymi modelmi.

Modely s otvoreným zdrojovým kódom a modely s otvorenými váhami sprístupňujú artefakty modelu na kontrolu, stiahnutie alebo prispôsobenie, ich licencie sa však líšia. Niektoré sú plne open source, zatiaľ čo iné sú modely s otvorenými váhami, na ktoré sa vzťahujú obmedzenia používania. Môžu byť užitočné, keď podnik potrebuje väčšiu kontrolu nad nasadením, umiestnením dát, nákladmi alebo prispôsobením. Pred ich použitím v produkcii však tímy musia preskúmať licenčné podmienky, náklady na prevádzku, údržbu, bezpečnostné aktualizácie a kvalitu vyhodnotenia. Medzi príklady patria [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), niektoré modely [Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst)a mnohé modely hosťované na [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Proprietárne modely vlastní a hosťuje poskytovateľ. Tieto modely sú často optimalizované na riadené produkčné používanie a môžu ponúkať kvalitnú podporu, bezpečnostné systémy, integráciu nástrojov a škálovateľnosť. Zákazníci však zvyčajne nemôžu kontrolovať ani upravovať váhy modelu a musia si v podmienkach poskytovateľa overiť pravidlá týkajúce sa ochrany súkromia, uchovávania dát, súladu s predpismi a prijateľného používania. Medzi príklady patria [modely OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst)a [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Vkladanie reprezentácií verzus generovanie obrázkov verzus generovanie textu a kódu

LLM možno kategorizovať aj podľa výstupu, ktorý generujú.

Vkladacie modely dokážu previesť text do číselnej podoby nazývanej vkladacia reprezentácia, ktorá je číselným vyjadrením vstupného textu. Vkladacie reprezentácie uľahčujú strojom pochopenie vzťahov medzi slovami alebo vetami a môžu slúžiť ako vstupy pre iné modely, napríklad klasifikačné modely alebo modely zhlukovania, ktoré dosahujú lepšie výsledky pri práci s číselnými dátami. Vkladacie modely sa často používajú na prenosové učenie, pri ktorom sa model vytvorí pre zástupnú úlohu, pre ktorú je k dispozícii veľké množstvo dát, a potom sa váhy modelu (vkladacích reprezentácií) opätovne používajú pri ďalších úlohách. Príkladom tejto kategórie sú [vkladacie modely OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Vkladacie reprezentácie](../../../translated_images/sk/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Modely na generovanie obrázkov vytvárajú obrázky. Často sa používajú na úpravu, syntézu a transformáciu obrázkov. Zvyčajne sa trénujú na rozsiahlych súboroch obrázkov, ako je [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), a možno ich použiť na generovanie nových obrázkov alebo úpravu existujúcich pomocou techník dopĺňania chýbajúcich častí, zvýšenia rozlíšenia a kolorovania. Medzi príklady patria [modely GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [modely Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst)a modely Imagen.

![Generovanie obrázkov](../../../translated_images/sk/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Modely na generovanie textu a kódu vytvárajú text alebo kód. Často sa používajú na sumarizáciu textu, preklad a zodpovedanie otázok. Modely na generovanie textu sa zvyčajne trénujú na rozsiahlych textových súboroch, ako je [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), a možno ich použiť na generovanie nového textu alebo zodpovedanie otázok. Modely na generovanie kódu, ako napríklad [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), sa často trénujú na rozsiahlych súboroch kódu, napríklad z GitHubu, a možno ich použiť na generovanie nového kódu alebo opravu chýb v existujúcom kóde.

![Generovanie textu a kódu](../../../translated_images/sk/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Architektúra enkodér-dekodér verzus architektúra iba s dekodérom

Na vysvetlenie rôznych typov architektúr LLM použijeme prirovnanie.

Predstavte si, že vám vedúci zadal úlohu pripraviť kvíz pre študentov. Máte dvoch kolegov: jeden zodpovedá za tvorbu obsahu a druhý za jeho kontrolu.

Tvorca obsahu pripomína model iba s dekodérom: môže sa pozrieť na tému, zistiť, čo ste už napísali, a potom na základe tohto kontextu pokračovať v tvorbe obsahu. Tieto modely veľmi dobre píšu pútavý a informatívny obsah, no nie vždy sú najvhodnejšou voľbou, ak je úlohou iba klasifikovať, vyhľadávať alebo zakódovať informácie. Medzi príklady rodín modelov iba s dekodérom patria GPT a Llama.

Kontrolór pripomína model iba s enkodérom: pozerá sa na napísaný učebný materiál a odpovede, všíma si ich vzájomné vzťahy a rozumie kontextu, no nevie dobre vytvárať obsah. Príkladom modelu iba s enkodérom je BERT.

Predstavte si, že by sme mali aj niekoho, kto dokáže kvíz vytvoriť aj skontrolovať. Išlo by o model enkodér-dekodér. Príkladmi sú BART a T5.

### Služba verzus model

Teraz si vysvetlime rozdiel medzi službou a modelom. Služba je produkt, ktorý ponúka poskytovateľ cloudových služieb a ktorý často kombinuje modely, dáta a ďalšie komponenty. Model je základnou súčasťou služby a často ide o základný model, napríklad LLM.

Služby sú často optimalizované na produkčné použitie a vďaka grafickému používateľskému rozhraniu sa zvyčajne používajú jednoduchšie než modely. Nie vždy sú však bezplatné a ich používanie môže vyžadovať predplatné alebo platbu. Výmenou za využívanie vybavenia a zdrojov vlastníka služby umožňujú optimalizovať náklady a jednoducho škálovať. Príkladom služby je [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), ktorá ponúka cenový plán s platbou podľa spotreby, takže používatelia platia úmerne tomu, koľko službu využívajú. Azure OpenAI Service okrem možností modelov ponúka aj zabezpečenie na podnikovej úrovni a rámec zodpovednej umelej inteligencie.

Modely sú artefakty neurónových sietí: parametre, váhy, architektúra, tokenizér a podporná konfigurácia. Spustenie modelu lokálne alebo v súkromnom prostredí si vyžaduje vhodný hardvér, infraštruktúru na jeho poskytovanie, monitorovanie a kompatibilnú licenciu s otvoreným zdrojovým kódom/alebo licenciu modelu s otvorenými váhami či komerčnú licenciu. Modely s otvorenými váhami, ako Llama 4 alebo modely Mistral, možno hostiť samostatne, stále však vyžadujú výpočtový výkon a prevádzkové znalosti.

## Ako testovať a iterovať s rôznymi modelmi, aby ste na Azure zistili ich výkonnosť

Keď náš tím preskúma súčasnú ponuku LLM a určí vhodných kandidátov pre svoje scenáre, ďalším krokom je otestovať ich na vlastných dátach a pri vlastnej záťaži. Ide o iteratívny proces založený na experimentoch a meraniach.
Väčšina modelov, ktoré sme spomenuli v predchádzajúcich odsekoch, (modely OpenAI, modely s otvorenými váhami, ako Llama 4 a Mistral, a modely z Hugging Face,) je dostupná v [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), predtým Azure AI Studio/Azure AI Foundry je jednotná platforma Azure na tvorbu aplikácií a agentov umelej inteligencie. Pomáha vývojárom spravovať celý životný cyklus od experimentovania a vyhodnocovania až po nasadenie, monitorovanie a riadenie. Katalóg modelov v Microsoft Foundry umožňuje používateľom:

- Nájsť v katalógu požadovaný základný model vrátane modelov predávaných spoločnosťou Azure a modelov od partnerov a poskytovateľov z komunity. Používatelia môžu filtrovať podľa úlohy, poskytovateľa, licencie, možnosti nasadenia alebo názvu.

![Katalóg modelov](../../../translated_images/sk/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Prezrieť si kartu modelu vrátane podrobného opisu zamýšľaného použitia a trénovacích dát, ukážok kódu a výsledkov vyhodnotenia v internej knižnici hodnotení.

![Karta modelu](../../../translated_images/sk/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Porovnať výsledky referenčných testov modelov a dátových súborov dostupných v odvetví a posúdiť, ktorý model vyhovuje obchodnému scenáru, prostredníctvom panela [Referenčné testy modelov](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) .

![Referenčné testy modelov](../../../translated_images/sk/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Doladiť podporované modely na vlastných trénovacích dátach a zlepšiť tak ich výkon pri konkrétnej záťaži s využitím možností experimentovania a sledovania v Microsoft Foundry.

![Doladenie modelu](../../../translated_images/sk/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Nasadiť pôvodný predtrénovaný model alebo jeho doladenú verziu na vzdialený koncový bod inferencie v reálnom čase, a to pomocou spravovaných výpočtových zdrojov alebo možností bezserverového nasadenia, aby ho mohli využívať aplikácie.

![Nasadenie modelu](../../../translated_images/sk/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Nie všetky modely v katalógu sú momentálne dostupné na dolaďovanie a/ani na nasadenie s platbou podľa spotreby. Podrobnosti o možnostiach a obmedzeniach modelu nájdete na jeho karte.

## Zlepšovanie výsledkov LLM

S naším startupovým tímom sme preskúmali rôzne typy LLM a cloudovú platformu (Microsoft Foundry) ktorá nám umožňuje porovnávať rôzne modely, vyhodnocovať ich na testovacích údajoch, zlepšovať ich výkon a nasadzovať ich na koncové body inferencie.

Kedy by však mali zvážiť doladenie modelu namiesto použitia predtrénovaného modelu? Existujú aj iné prístupy na zlepšenie výkonu modelu pri konkrétnych úlohách?

Podnik môže využiť viacero prístupov, aby dosiahol požadované výsledky pomocou LLM. Pri nasadzovaní LLM v produkčnom prostredí si môžete vybrať rôzne typy modelov s rôznou mierou trénovania, ktoré sa líšia zložitosťou, nákladmi a kvalitou. Tu je niekoľko prístupov:

- **Inžinierstvo promptov s kontextom**. Cieľom je poskytnúť v prompte dostatok kontextu, aby ste získali potrebné odpovede.

- **Generovanie rozšírené o vyhľadávanie (RAG)**. Vaše údaje môžu byť napríklad v databáze alebo na webovom koncovom bode. Ak chcete zabezpečiť, aby sa tieto údaje alebo ich podmnožina zahrnuli do promptu, môžete načítať relevantné údaje a pridať ich do používateľovho promptu.

- **Doladený model**. V tomto prípade ste model ďalej trénovali na vlastných údajoch, vďaka čomu je presnejší a lepšie reaguje na vaše potreby, môže to však byť nákladné.

![Nasadenie LLM](../../../translated_images/sk/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Zdroj obrázka: [Štyri spôsoby nasadenia LLM v podnikoch | Blog Fiddler AI](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Inžinierstvo promptov s kontextom

Predtrénované LLM fungujú veľmi dobre pri všeobecných úlohách spracovania prirodzeného jazyka, a to aj vtedy, keď im zadáte krátky prompt, napríklad vetu na dokončenie alebo otázku – ide o takzvané učenie „zero-shot“.

Čím podrobnejšie používateľ sformuluje svoju požiadavku a uvedie príklady – teda kontext –, tým presnejšia bude odpoveď a tým viac bude zodpovedať jeho očakávaniam. Ak prompt obsahuje iba jeden príklad, hovoríme o učení „one-shot“, a ak ich obsahuje viac, o učení „few-shot“.
Inžinierstvo promptov s kontextom je najúspornejší spôsob, ako začať.

### Generovanie rozšírené o vyhľadávanie (RAG)

LLM majú obmedzenie: pri generovaní odpovede môžu využívať iba údaje, ktoré boli použité počas ich trénovania. To znamená, že nepoznajú skutočnosti, ku ktorým došlo po skončení trénovania, a nemajú prístup k neverejným informáciám (napríklad firemným údajom).
Toto obmedzenie možno prekonať pomocou RAG, techniky, ktorá rozširuje prompt o externé údaje vo forme úryvkov dokumentov, pričom zohľadňuje obmedzenia dĺžky promptu. Túto techniku podporujú nástroje na prácu s vektorovými databázami, (napríklad [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) ktoré načítajú užitočné úryvky z rôznych vopred definovaných zdrojov údajov a pridajú ich do kontextu promptu.

Táto technika je veľmi užitočná, keď podnik nemá dostatok údajov, času ani zdrojov na doladenie LLM, no napriek tomu chce zlepšiť jeho výkon pri konkrétnej úlohe a znížiť riziko halucinovaných, zastaraných alebo nepodložených odpovedí.

### Doladený model

Doladenie je proces, ktorý využíva transferové učenie na „prispôsobenie“ modelu následnej úlohe alebo riešeniu konkrétneho problému. Na rozdiel od učenia few-shot a RAG vedie k vytvoreniu nového modelu s aktualizovanými váhami a skresleniami. Vyžaduje si súbor tréningových príkladov pozostávajúcich z jedného vstupu (promptu) a jeho priradeného výstupu (dokončenia).
Tento prístup je vhodné zvoliť, ak:

- **Používate menšie modely určené na konkrétne úlohy**. Podnik chce doladiť menší model na úzko vymedzenú úlohu namiesto opakovaného zadávania promptov väčšiemu špičkovému modelu, čím získa cenovo výhodnejšie a rýchlejšie riešenie.

- **Zohľadňujete latenciu**. Latencia je pri konkrétnom prípade použitia dôležitá, takže nie je možné používať veľmi dlhé prompty, prípadne sa počet príkladov potrebných na naučenie modelu nezmestí do limitu dĺžky promptu.

- **Prispôsobujete stabilné správanie**. Podnik má veľa kvalitných príkladov a chce, aby model dôsledne dodržiaval určitý vzor úlohy, formát výstupu, tón alebo štýl špecifický pre danú doménu. Ak je hlavným problémom potreba aktuálnych faktov alebo súkromných znalostí, ktoré sa často menia, namiesto spoliehania sa výlučne na doladenie použite RAG.

### Trénovaný model

Trénovať LLM od začiatku je bezpochyby najťažší a najzložitejší prístup. Vyžaduje obrovské množstvo údajov, kvalifikovaných pracovníkov a dostatočný výpočtový výkon. O tejto možnosti by sa malo uvažovať iba vtedy, keď má podnik prípad použitia špecifický pre danú doménu a veľké množstvo doménovo zameraných údajov.

## Overenie vedomostí

Aký prístup môže pomôcť zlepšiť výsledky generovania LLM?

1. Inžinierstvo promptov s kontextom
1. RAG
1. Doladený model

Odpoveď: Pomôcť môžu všetky tri prístupy. Začnite inžinierstvom promptov a kontextom, aby ste dosiahli rýchle zlepšenia, a použite RAG, keď model potrebuje aktuálne fakty alebo súkromné firemné údaje. Doladenie zvoľte vtedy, keď máte dostatok kvalitných príkladov a potrebujete, aby model dôsledne dodržiaval určitú úlohu, formát, tón alebo vzor danej domény.

## 🚀 Výzva

Prečítajte si viac o tom, ako môžete [použiť RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) vo svojom podniku.

## Výborne, pokračujte v učení

Po dokončení tejto lekcie si pozrite našu [kolekciu vzdelávacích materiálov o generatívnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a ďalej si rozširujte svoje znalosti o generatívnej AI!

Prejdite na lekciu 3, kde sa pozrieme na to, ako [zodpovedne vytvárať riešenia pomocou generatívnej AI](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->