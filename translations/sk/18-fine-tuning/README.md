[![Modely s otvoreným zdrojovým kódom](../../../translated_images/sk/18-lesson-banner.f30176815b1a5074.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/6UAwhL9Q-TQ?si=5jJd8yeQsCfJ97em)

# Doladenie vášho LLM

Používanie veľkých jazykových modelov na vytváranie aplikácií generatívnej AI prináša nové výzvy. Jednou z kľúčových otázok je zabezpečenie kvality odpovedí (presnosti a relevantnosti) obsahu, ktorý model vygeneruje na základe konkrétnej požiadavky používateľa. V predchádzajúcich lekciách sme hovorili o technikách, ako sú prompt engineering a generovanie rozšírené o vyhľadávanie, ktoré sa snažia problém vyriešiť _úpravou vstupného promptu_ pre existujúci model.

V dnešnej lekcii sa budeme venovať tretej technike, **doladeniu**, ktoré sa snaží riešiť túto výzvu _opätovným trénovaním samotného modelu_ pomocou dodatočných údajov. Pozrime sa na podrobnosti.

## Ciele vzdelávania

V tejto lekcii sa predstaví koncept dolaďovania vopred natrénovaných jazykových modelov, preskúmajú sa výhody a výzvy tohto prístupu a poskytnú sa odporúčania, kedy a ako použiť dolaďovanie na zlepšenie výkonu vašich modelov generatívnej AI.

Na konci tejto lekcie by ste mali vedieť odpovedať na tieto otázky:

- Čo znamená dolaďovanie jazykových modelov?
- Kedy a prečo je dolaďovanie užitočné?
- Ako môžem doladiť vopred natrénovaný model?
- Aké sú obmedzenia dolaďovania?

Ste pripravení? Začnime.

## Ilustrovaný sprievodca

Chcete si pred začiatkom urobiť celkový prehľad o tom, čomu sa budeme venovať? Pozrite si tohto ilustrovaného sprievodcu, ktorý opisuje vzdelávaciu cestu v tejto lekcii – od osvojenia základných konceptov a dôvodov dolaďovania až po pochopenie procesu a osvedčených postupov pri vykonávaní dolaďovania. Je to fascinujúca téma na preskúmanie, preto si nezabudnite pozrieť aj stránku [Zdroje](./RESOURCES.md?WT.mc_id=academic-105485-koreyst) s ďalšími odkazmi, ktoré vám pomôžu pri samostatnom vzdelávaní!

![Ilustrovaný sprievodca dolaďovaním jazykových modelov](../../../translated_images/sk/18-fine-tuning-sketchnote.11b21f9ec8a70346.webp?WT.mc_id=academic-105485-koreyst)

## Čo je dolaďovanie jazykových modelov?

Veľké jazykové modely sú podľa definície _vopred natrénované_ na veľkom množstve textov z rôznych zdrojov vrátane internetu. Ako sme sa dozvedeli v predchádzajúcich lekciách, na zlepšenie kvality odpovedí modelu na otázky používateľov potrebujeme techniky, ako sú _prompt engineering_ a _generovanie rozšírené o vyhľadávanie_ na otázky používateľov, teda ich („promptov“).

Obľúbená technika prompt engineeringu spočíva v tom, že modelu poskytneme viac usmernení o očakávanej odpovedi, a to buď tak, že mu dáme _pokyny_ (výslovné usmernenie) alebo _niekoľko príkladov_ (implicitné usmernenie). Tento prístup sa nazýva _učenie s niekoľkými príkladmi_ má však dve obmedzenia:

- Limity počtu tokenov modelu môžu obmedziť počet príkladov, ktoré mu môžete poskytnúť, a znížiť tak účinnosť.
- Náklady na tokeny modelu môžu predražiť pridávanie príkladov do každého promptu a obmedziť flexibilitu.

Dolaďovanie je bežný postup v systémoch strojového učenia, pri ktorom vezmeme vopred natrénovaný model a opätovne ho natrénujeme pomocou nových údajov, aby sme zlepšili jeho výkon pri konkrétnej úlohe. V prípade jazykových modelov môžeme vopred natrénovaný model doladiť _pomocou vybranej sady príkladov pre konkrétnu úlohu alebo oblasť použitia_ a vytvoriť tak **vlastný model** ktorý môže byť pri danej úlohe alebo v danej oblasti presnejší a relevantnejší. Ďalšou výhodou dolaďovania je, že môže znížiť počet príkladov potrebných na učenie s niekoľkými príkladmi, čím sa zníži spotreba tokenov a súvisiace náklady.

## Kedy a prečo by sme mali modely dolaďovať?

V _tomto_ kontexte sa pod dolaďovaním rozumie **riadené** dolaďovanie, pri ktorom sa model opätovne trénuje **pridaním nových údajov** ktoré neboli súčasťou pôvodnej trénovacej množiny. To sa líši od neriadeného dolaďovania, pri ktorom sa model opätovne trénuje na pôvodných údajoch, ale s inými hyperparametrami.

Dôležité je pamätať na to, že dolaďovanie je pokročilá technika, ktorá si na dosiahnutie požadovaných výsledkov vyžaduje určitú úroveň odborných znalostí. Ak sa vykoná nesprávne, nemusí priniesť očakávané zlepšenie a môže dokonca zhoršiť výkon modelu v cieľovej oblasti.

Skôr než sa naučíte, „ako“ dolaďovať jazykové modely, musíte vedieť, „prečo“ by ste mali zvoliť tento postup a „kedy“ s dolaďovaním začať. Najprv si položte tieto otázky:

- **Prípad použitia**: Aký je váš _prípad použitia_ dolaďovania? Ktorý aspekt súčasného vopred natrénovaného modelu chcete zlepšiť?
- **Alternatívy**: Vyskúšali ste _iné techniky_ na dosiahnutie požadovaných výsledkov? Použite ich na vytvorenie východiskového bodu na porovnanie.
  - Prompt engineering: Vyskúšajte techniky, ako je prompting s niekoľkými príkladmi relevantných odpovedí na prompty. Vyhodnoťte kvalitu odpovedí.
  - Generovanie rozšírené o vyhľadávanie: Skúste rozšíriť prompty o výsledky vyhľadávania vo vašich údajoch. Vyhodnoťte kvalitu odpovedí.
- **Náklady**: Identifikovali ste náklady na dolaďovanie?
  - Možnosť dolaďovania – je vopred natrénovaný model dostupný na dolaďovanie?
  - Náročnosť – príprava trénovacích údajov, vyhodnocovanie a zdokonaľovanie modelu.
  - Výpočtové zdroje – spúšťanie úloh dolaďovania a nasadzovanie doladeného modelu
  - Údaje – prístup k dostatočne kvalitným príkladom, ktoré ovplyvnia výsledky dolaďovania
- **Výhody**: Overili ste si výhody dolaďovania?
  - Kvalita – dosiahol doladený model lepšie výsledky než východiskový model?
  - Náklady – zníži sa spotreba tokenov zjednodušením promptov?
  - Rozšíriteľnosť – môžete základný model znova využiť v nových oblastiach?

Odpovede na tieto otázky by vám mali pomôcť rozhodnúť sa, či je dolaďovanie pre váš prípad použitia správnym prístupom. V ideálnom prípade je tento prístup opodstatnený iba vtedy, ak výhody prevážia nad nákladmi. Keď sa rozhodnete pokračovať, je čas premyslieť si, _ako_ môžete doladiť vopred natrénovaný model.

Chcete sa dozvedieť viac o rozhodovacom procese? Pozrite si video [Doladiť či nedoladiť](https://www.youtube.com/watch?v=0Jo-z-MFxJs)

## Ako môžeme doladiť vopred natrénovaný model?

Na doladenie vopred natrénovaného modelu potrebujete:

- vopred natrénovaný model, ktorý chcete doladiť
- množinu údajov na dolaďovanie
- trénovacie prostredie na spustenie úlohy dolaďovania
- hostiteľské prostredie na nasadenie doladeného modelu

## Dolaďovanie v Microsoft Foundry

[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) je dnes prostredie, v ktorom dolaďujete, nasadzujete a spravujete vlastné modely v Azure (spája funkcie, ktoré boli predtým súčasťou Azure OpenAI Studio a Azure AI Studio). Pred spustením úlohy je užitočné porozumieť možnostiam, ktoré Foundry ponúka, a osvedčeným postupom odporúčaným platformou. Foundry v pozadí používa **LoRA (adaptáciu s nízkym poradím)** na efektívne dolaďovanie modelov, vďaka čomu je trénovanie rýchlejšie a cenovo dostupnejšie než opätovné trénovanie každej váhy.

### Krok 1: Vyberte techniku trénovania

Foundry podporuje tri techniky dolaďovania. **Začnite s SFT** – pokrýva najširšiu škálu scenárov.

| Technika | Čo robí | Kedy ju použiť |
| --- | --- | --- |
| **Riadené dolaďovanie (SFT)** | Trénuje sa na dvojiciach/vstupno-výstupných príkladov, aby sa model naučil vytvárať požadované odpovede. | Predvolená voľba pre väčšinu úloh: špecializácia na konkrétnu oblasť, výkon pri úlohách, štýl a tón, dodržiavanie pokynov a prispôsobenie jazyka. |
| **Priama optimalizácia preferencií (DPO)** | Učí sa z dvojíc _preferovaných a nepreferovaných_ odpovedí, aby zosúladil výstupy s ľudskými preferenciami. | Zlepšovanie kvality, bezpečnosti a zosúladenia odpovedí, keď máte k dispozícii porovnávaciu spätnú väzbu. |
| **Dolaďovanie posilňovaním (RFT)** | Na optimalizáciu komplexného správania pomocou posilňovaného učenia využíva signály odmeňovania od _hodnotiteľov_ . | Oblasti s objektívnymi úlohami náročnými na uvažovanie (matematika, chémia, fyzika) s jednoznačne správnymi/a nesprávnymi odpoveďami. Vyžaduje si viac odborných znalostí strojového učenia. |

### Krok 2: Vyberte úroveň trénovania

Vo Foundry si môžete vybrať, ako a kde bude trénovanie prebiehať:

- **Štandardná** – trénuje sa v oblasti vášho prostriedku a je zaručené, že údaje zostanú v danej oblasti. Použite ju, keď údaje musia zostať v konkrétnej oblasti.
- **Globálna** – lacnejšie a rýchlejšie zaradenie do frontu vďaka využitiu kapacity mimo vašej oblasti (údaje a váhy sa skopírujú do oblasti trénovania). Dobrá predvolená voľba, ak umiestnenie údajov v konkrétnej oblasti nie je požiadavkou.
- **Pre vývojárov** – najnižšie náklady, využíva nevyužitú kapacitu bez záruk/SLA (úlohy môžu byť prerušené a následne obnovené). Ideálne na experimentovanie.

### Krok 3: Vyberte základný model

> **Obmedzenie životného cyklu (overené 11. decembra 2026):** Cvičenie `gpt-4.1-mini` SFT nemá certifikovanú podporu po **11. júni 2027**. Azure oddeľuje ukončenie trénovania, ktoré nenastane (skôr ako **14. apríla 2027** pre existujúcich zákazníkov,) od ukončenia nasadzovania doladených modelov (**14. októbra 2027**). Možnosť samoobslužného dolaďovania v OpenAI sa ukončí **15. decembra 2026**. Zachovajte vzdelávací cieľ SFT: model podporujúci inferenciu alebo dolaďovanie posilňovaním nie je automaticky náhradou za SFT. Pred spustením úlohy si overte [prehľad životného cyklu poskytovateľa](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) .

V [aktuálnej tabuľke podpory trénovania](https://learn.microsoft.com/azure/foundry/fine-tuning/overview?WT.mc_id=academic-105485-koreyst#supported-models) sú uvedené modelovo špecifické informácie o podpore SFT, DPO a RFT. Podpora trénovania je oddelená od podpory poskytovania výsledného modelu: dátum ukončenia používania inferenčného modelu nie je zárukou podpory trénovania.

Model `gpt-oss-20b` od OpenAI je možnou cestou migrácie SFT, nie však potvrdenou náhradou. Foundry dokumentuje spravované trénovanie s údajmi v zóne alebo globálne trénovanie a **nasadzovanie serverless Global Standard בלבד**; na trénovanie nemusíte poskytovať GPU. Overený harmonogram ukončenia podpory však nepotvrdzuje životný cyklus trénovania a poskytovania doladeného modelu až do **11. júna 2027**. Dátum ponuky `gpt-oss-120b` na inferenciu sa nevzťahuje na `gpt-oss-20b`.

Pred migráciou zápisníka musí jeho správca potvrdiť časový rámec podpory, oprávnený trénovací prostriedok a oblasť, prístup k vybranému modelu a rozpočet na trénovanie a poskytovanie modelu. Sprievodca [SFT v Pythone](https://learn.microsoft.com/azure/foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) dokumentuje nahrávanie a rozhranie API úloh Azure v1. Migrácia si vyžaduje aj samostatný krok nasadenia pred inferenciou; ID doladeného modelu OpenAI nie je názvom nasadenia v Azure. Kým sa tieto skutočnosti neoveria, ponechajte existujúce cvičenie označené ako blokované namiesto toho, aby ste SFT potichu zmenili na RFT.

> Foundry ponúka dva typy nasadenia: **serverless** (s cenami založenými na spotrebe, bez potreby spravovať kvótu GPU a s podporou modelov OpenAI a vybraných modelov) a **spravované výpočtové prostredie** (s vlastnými virtuálnymi počítačmi cez Azure Machine Learning a najširším výberom modelov). Väčšina používateľov by mala začať so serverless.

### Osvedčené postupy pre Foundry

- **Najprv vytvorte východiskový bod.** Zmerajte výkon základného modelu pomocou prompt engineeringu a RAG _predtým, než_ začnete s dolaďovaním, aby ste mohli preukázať zlepšenie.
- **Začnite v malom a potom rozsah zväčšujte.** Začnite s 50 – 100 kvalitnými príkladmi, aby ste overili prístup, a potom ich počet pre produkčné použitie zvýšte na 500 a viac. Kvalita je dôležitejšia než množstvo – odstráňte nekvalitné príklady.
- **Správne naformátujte údaje.** Súbory na trénovanie a validáciu musia byť vo formáte JSONL, v kódovaní UTF-8 **s BOM**, a nesmú presiahnuť 512 MB. Musia používať formát správ pre chat completions. Vždy zahrňte validačný súbor, aby ste mohli sledovať preučenie.
- **Pri inferencii zachovajte systémový prompt z trénovania.** Pri volaní modelu použite rovnakú systémovú správu, akú ste použili pri trénovaní.
- **Vyhodnocujte kontrolné body – nenasadzujte naslepo ten posledný.** Foundry uchováva posledné tri epochy ako nasaditeľné kontrolné body. Vyberte ten, ktorý najlepšie zovšeobecňuje, a sledujte `train_loss` / `valid_loss` a presnosť tokenov.
- **Pri porovnávaní doladeného modelu s východiskovým modelom** sledujte popri kvalite aj náklady na tokeny.
- **Opakujte dolaďovanie priebežne.** Už doladený model môžete ďalej dolaďovať na nových údajoch (podporované pre modely OpenAI).
- **Nezabúdajte na náklady na hosťovanie.** Za nasadený vlastný model sa účtuje hodinová sadzba a neaktívne nasadenie sa po 15 dňoch odstráni – odstráňte všetko, čo nepotrebujete.

Prejdite si komplexný postup od začiatku do konca v sprievodcovi [Prispôsobenie modelu pomocou dolaďovania](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst)a pozrite si sprievodcov pre [DPO](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-direct-preference-optimization?WT.mc_id=academic-105485-koreyst) a [RFT](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/reinforcement-fine-tuning?WT.mc_id=academic-105485-koreyst) keď budete pripravení vyskúšať ďalšie techniky.

## Dolaďovanie v praxi

Nasledujúce zdroje ilustrujú pracovný postup dolaďovania pomocou vybraných množín údajov. Pred spustením platenej úlohy si v prehľade životného cyklu vyššie overte model a hostiteľskú službu v každom návode. Budete potrebovať účet u konkrétneho poskytovateľa a prístup k príslušnému modelu a množinám údajov.

| Poskytovateľ     | Návod                                                                                                                                                                       | Opis                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| OpenAI       | [Ako doladiť chatovacie modely](https://github.com/openai/openai-cookbook/blob/main/examples/How_to_finetune_chat_models.ipynb?WT.mc_id=academic-105485-koreyst)                | Naučte sa doladiť aktuálny chatovací model OpenAI pre konkrétnu oblasť („asistent pre recepty“) prípravou trénovacích údajov, spustením úlohy dolaďovania a použitím doladeného modelu na inferenciu.                                                                                                                                                                                                                                              |
| Microsoft Foundry | [Prispôsobenie modelu pomocou dolaďovania](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | Naučte sa doladiť aktuálne podporovaný model, napríklad `gpt-4.1-mini` **v Azure** pomocou Microsoft Foundry: pripravte a nahrajte trénovacie a validačné údaje, spustite úlohu dolaďovania a potom nasaďte a používajte nový model.                                                                                                                                                                                                                                                                 |
| Hugging Face | [Doladenie LLM pomocou Hugging Face](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst)                                               | Tento blogový príspevok vás prevedie doladením _otvoreného LLM_ (napr.: `CodeLlama 7B`) s knižnicou [transformers](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) a [Posilňovacie učenie s transformermi (TRL)](https://huggingface.co/docs/trl/index?WT.mc_id=academic-105485-koreyst) s otvorenými [súbormi dát](https://huggingface.co/docs/datasets/index?WT.mc_id=academic-105485-koreyst) na Hugging Face. |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🤗 AutoTrain | [Doladenie LLM pomocou AutoTrain](https://github.com/huggingface/autotrain-advanced/?WT.mc_id=academic-105485-koreyst)                                                         | AutoTrain (alebo AutoTrain Advanced) je knižnica Pythonu vyvinutá spoločnosťou Hugging Face, ktorá umožňuje doladenie pre mnohé rôzne úlohy vrátane dolaďovania LLM. AutoTrain je riešenie bez programovania a dolaďovanie možno vykonávať vo vlastnom cloude, v Hugging Face Spaces alebo lokálne. Podporuje webové grafické rozhranie, CLI aj trénovanie pomocou konfiguračných súborov YAML.                                                                               |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🦥 Unsloth | [Doladenie LLM pomocou Unsloth](https://github.com/unslothai/unsloth?WT.mc_id=academic-105485-koreyst)                                                         | Unsloth je open source framework, ktorý podporuje dolaďovanie LLM a posilňovacie učenie (RL). Unsloth zjednodušuje lokálne trénovanie, vyhodnocovanie a nasadzovanie pomocou hotových [notebookov](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). Podporuje aj prevod textu na reč (TTS), modely BERT a multimodálne modely. Začnite tým, že si prečítate ich podrobný návod krok za krokom: [Sprievodca dolaďovaním LLM](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide).                                                                          |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
## Zadanie

Vyberte si jeden z vyššie uvedených návodov a postupujte podľa neho. _V tomto repozitári môžeme na referenčné účely vytvoriť vlastnú verziu týchto návodov v Jupyter Notebookoch. Ak chcete získať najnovšie verzie, používajte priamo pôvodné zdroje._.

## Výborne! Pokračujte v učení.

Po dokončení tejto lekcie si pozrite našu [kolekciu vzdelávacích materiálov o generatívnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a ďalej si rozširujte svoje znalosti o generatívnej AI!

Blahoželáme!! Dokončili ste poslednú lekciu série v2 v tomto kurze! Neprestávajte sa učiť a tvoriť. \*\*Pozrite si stránku [ZDROJE](RESOURCES.md?WT.mc_id=academic-105485-koreyst) so zoznamom ďalších odporúčaní práve k tejto téme.

Naša séria lekcií v1 bola tiež aktualizovaná o ďalšie zadania a koncepty. Venujte preto chvíľu osvieženiu svojich znalostí – a nezabudnite [zdieľať svoje otázky a spätnú väzbu](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst) a pomôcť nám tak zlepšovať tieto lekcie pre komunitu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->