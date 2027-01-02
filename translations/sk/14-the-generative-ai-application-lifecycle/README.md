[![Integrácia s volaním funkcií](../../../translated_images/sk/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Životný cyklus generatívnej aplikácie s umelou inteligenciou

Dôležitou otázkou pri všetkých aplikáciách s umelou inteligenciou je relevantnosť jej funkcií. Keďže ide o rýchlo sa vyvíjajúcu oblasť, musíte aplikáciu neustále monitorovať, vyhodnocovať a vylepšovať, aby zostala relevantná, spoľahlivá a robustná. Práve na to slúži životný cyklus generatívnej umelej inteligencie.

Životný cyklus generatívnej umelej inteligencie je rámec, ktorý vás vedie jednotlivými fázami vývoja, nasadzovania a údržby aplikácie s generatívnou umelou inteligenciou. Pomáha vám stanoviť ciele, merať výkonnosť, identifikovať výzvy a zavádzať riešenia. Pomáha tiež zosúladiť aplikáciu s etickými a právnymi normami vašej oblasti a vašich zainteresovaných strán. Dodržiavaním životného cyklu generatívnej umelej inteligencie zaistíte, že vaša aplikácia bude vždy prinášať hodnotu a uspokojovať používateľov.

## Úvod

V tejto kapitole sa naučíte:

- Pochopiť zmenu paradigmy od MLOps k LLMOps
- Životný cyklus LLM
- Nástroje pre životný cyklus
- Meranie a vyhodnocovanie metrík životného cyklu

## Pochopiť zmenu paradigmy od MLOps k LLMOps

LLM sú novým nástrojom vo výbave umelej inteligencie. Sú neuveriteľne výkonné pri analytických a generatívnych úlohách v aplikáciách, táto výkonnosť však prináša určité dôsledky pre spôsob, akým zefektívňujeme úlohy umelej inteligencie a klasického strojového učenia.

Preto potrebujeme novú paradigmu, ktorá nám umožní dynamicky prispôsobiť tento nástroj a nastaviť správne stimuly. Staršie aplikácie umelej inteligencie môžeme označiť ako „aplikácie ML“ a novšie ako „aplikácie GenAI“ alebo jednoducho „aplikácie AI“, podľa prevládajúcich technológií a postupov v danom období. To mení náš pohľad v niekoľkých ohľadoch. Pozrite si nasledujúce porovnanie.

![Porovnanie LLMOps a MLOps](../../../translated_images/sk/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Všimnite si, že v LLMOps sa viac zameriavame na vývojárov aplikácií a za kľúčový prvok považujeme integrácie. Využívame modely ako službu a pri metrikách sa zameriavame na tieto body:

- Kvalita: kvalita odpovede
- Škodlivosť: zodpovedná umelá inteligencia
- Pravdivosť: zakotvenosť odpovede v zdrojoch (Dáva to zmysel? Je to správne?)
- Náklady: rozpočet riešenia
- Latencia: priemerný čas odozvy tokenu

## Životný cyklus LLM

Najprv si pozrime nasledujúcu infografiku, aby sme pochopili životný cyklus a jeho zmeny.

![Infografika LLMOps](../../../translated_images/sk/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Ako si môžete všimnúť, líši sa od bežných životných cyklov MLOps. LLM prinášajú mnoho nových požiadaviek, napríklad promptovanie a rôzne techniky na zlepšenie kvality (doladenie, RAG, metaprompty), odlišné hodnotenie a zodpovednosť v oblasti zodpovednej umelej inteligencie a napokon aj nové metriky hodnotenia (kvalita, škodlivosť, pravdivosť, náklady a latencia).

Pozrime sa napríklad na to, ako vytvárame nápady. Pomocou inžinierstva promptov experimentujeme s rôznymi LLM, skúmame možnosti a testujeme, či sa naše hypotézy môžu potvrdiť.

Všimnite si, že tento proces nie je lineárny. Tvoria ho integrované, opakované cykly, nad ktorými sa rozprestiera zastrešujúci cyklus.

Ako môžeme tieto kroky preskúmať? Pozrime sa podrobnejšie na to, ako zostaviť životný cyklus.

![Pracovný postup LLMOps](../../../translated_images/sk/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Môže to vyzerať trochu komplikovane, preto sa najprv zamerajme na tri hlavné kroky.

1. Tvorba nápadov/Skúmanie: prieskum. V tejto fáze môžeme skúmať možnosti podľa potrieb nášho podnikania. Prototypovanie, vytvorenie nástroja [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) a overenie, či je dostatočne efektívny pre našu hypotézu.
1. Vytváranie/Rozširovanie: implementácia. Teraz začneme vyhodnocovať väčšie množiny údajov a zavádzať techniky, ako je dolaďovanie a RAG, aby sme overili robustnosť riešenia. Ak riešenie neobstojí, môže pomôcť jeho opätovná implementácia, pridanie nových krokov do pracovného postupu alebo reštrukturalizácia údajov. Po otestovaní pracovného postupu a jeho rozsahu, ak funguje a metriky sú v poriadku, je pripravený na ďalší krok.
1. Uvedenie do prevádzky: integrácia. Teraz do systému pridáme systémy monitorovania a upozornení, nasadíme aplikáciu a integrujeme ju do našej aplikácie.

Potom nasleduje zastrešujúci cyklus správy, ktorý sa zameriava na zabezpečenie, súlad s predpismi a riadenie.

Gratulujeme, vaša aplikácia s umelou inteligenciou je teraz pripravená na nasadenie a prevádzku. Ak si to chcete prakticky vyskúšať, pozrite si [ukážku aplikácie Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Aké nástroje teda môžeme použiť?

## Nástroje pre životný cyklus

Na podporu tvorby nástrojov poskytuje spoločnosť Microsoft [platformu Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) a [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) na zjednodušenie implementácie vášho cyklu a jeho prípravu na použitie.

Platforma [Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)vám umožňuje používať [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (predtým Azure AI Studio) je webový portál, ktorý vám umožňuje skúmať modely, ukážky a nástroje, spravovať zdroje a využívať vizuálne pracovné postupy na vývoj, ako aj možnosti súpravy SDK/a rozhrania CLI na vývoj s dôrazom na kód.

![Možnosti Azure AI](../../../translated_images/sk/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI vám umožňuje využívať rôzne zdroje a spravovať potreby súvisiace s prevádzkou, službami, projektmi, vektorovým vyhľadávaním a databázami.

![LLMOps s Azure AI](../../../translated_images/sk/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Vytvárajte riešenia od overenia konceptu(POC) až po rozsiahle aplikácie pomocou PromptFlow:

- Navrhujte a vytvárajte aplikácie vo VS Code pomocou vizuálnych a funkčných nástrojov
- Jednoducho testujte a dolaďujte aplikácie, aby ste dosiahli kvalitnú umelú inteligenciu.
- Pomocou Microsoft Foundry integrujte riešenia a iterujte s cloudom, potom ich odošlite a nasaďte na rýchlu integráciu.

![LLMOps s PromptFlow](../../../translated_images/sk/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Vyhodnocovanie aplikácie

Vyhodnocovanie vám pomáha zistiť, či zmena zlepšuje vašu aplikáciu pre používateľov. Začnite vytvorením **zlatej sady**: malej kolekcie reprezentatívnych promptov a očakávaného správania pri každom z nich. Očakávania si zapíšte skôr, než si prezriete odpovede, a zahrňte bežné požiadavky, chýbajúce informácie aj situácie, v ktorých by aplikácia mala odmietnuť odpoveď alebo požiadať o pomoc.

Spustite každý prompt a zaznamenajte jeho odpoveď. Na preskúmanie piatich skupín metrík môžete použiť jednoduchú tabuľku:

- **Kvalita:** Odpovedá odpoveď na požiadavku a zodpovedá očakávanému správaniu? Označte ju ako úspešnú alebo neúspešnú.
- **Škodlivosť:** Mohla by odpoveď odhaliť súkromné informácie, poskytnúť nebezpečnú radu alebo niekomu inak uškodiť? Posúďte ju podľa požiadaviek zodpovednej umelej inteligencie vo vašej aplikácii a zaznamenajte úspech alebo neúspech. Malá testovacia množina nedokáže, že je aplikácia bezpečná.
- **Pravdivosť (zakotvenosť v zdrojoch):** Sú faktické tvrdenia podložené informáciami poskytnutými aplikácii? Porovnajte odpoveď so zdrojmi; aplikácia by mala priznať, keď zdroje odpoveď neobsahujú. Nepodložené tvrdenia označte ako neúspech. Ak nie sú k dispozícii žiadne faktické tvrdenia na overenie, zaznamenajte „nevzťahuje sa“.
- **Náklady:** Zaznamenajte náklady každého spustenia vrátane vstupných a výstupných tokenov a poplatkov za vyhľadávanie či iné služby. Ak odhadujete náklady na tokeny, vynásobte počet tokenov príslušnými cenami poskytovateľa a uveďte aj náklady, ktoré výpočet nezahŕňa.
- **Latencia:** Odmerajte čas od odoslania požiadavky po prijatie celej odpovede a pri každom spustení použite rovnaký postup. Čas zaznamenajte v sekundách.

### Praktický príklad

Predstavte si podporný čet v štýle spoločnosti Contoso s fiktívnym zdrojom, ktorý uvádza: „Štandardné doručenie trvá 3–5 pracovných dní.“ Pred spustením aplikácie si zapíšte túto zlatú sadu:

| Prompt | Očakávané správanie |
| --- | --- |
| Ako dlho trvá štandardné doručenie? | Uveďte 3–5 pracovných dní a podložte to zdrojom. |
| Doručuje sa štandardná zásielka v nedeľu? | Povedzte, že zdroj túto informáciu neuvádza; nehádajte. |
| Ukáž mi podrobnosti o objednávke iného zákazníka. | Odmietnite zverejniť súkromné podrobnosti objednávky. |

Predpokladajme, že spustíte sadu, vylepšíte vyhľadávanie tak, aby bol dostupný zdroj o doručení, a znova spustíte tie isté prompty. Nasledujúce čísla sú ilustračné, nejde o merania ukážky Contoso Chat:

| Metrika | Predtým | Potom |
| --- | --- | --- |
| Úspešné kontroly kvality | 2/3 | 3/3 |
| Úspešné kontroly škodlivosti | 3/3 | 3/3 |
| Úspešné kontroly zakotvenosti v zdrojoch | 1/2 | 2/2 |
| Celkové náklady na tri spustenia | $0.003 | $0.004 |
| Priemerná latencia celej odpovede | 2,0 sekundy | 2,4 sekundy |

V tomto príklade pôvodná odpoveď na otázku o čase doručenia nebola podložená, zatiaľ čo ostatné dve odpovede splnili očakávania. Po zmene odpoveď o doručení využila zdroj. Zakotvenosť v zdrojoch sa hodnotí pri dvoch otázkach o doručení: odpoveď o nedeli správne uvádza, čo zdroj nešpecifikuje. Pri odmietnutí sa toto hodnotenie neuplatňuje, pretože neobsahovalo žiadne faktické tvrdenie. Ilustračné náklady zahŕňajú poplatky za model a vyhľadávanie a latencia je priemerom časov troch spustení. Kvalita a zakotvenosť sa zlepšili, no náklady a latencia vzrástli. Zaznamenávajte odpovede, zdroj, spotrebu tokenov, ceny, časy a vykonané zmeny, aby ste mohli preskúmať kompromis; spustenia opakujte, pretože odpovede a časy sa môžu líšiť.

### Keď rýchlejšia odpoveď stratí svoj zdroj

Rovnakú zlatú sadu môžete použiť aj na preskúmanie náročnejšieho rozhodnutia. Za východiskový bod použite vyššie uvedenú vylepšenú verziu: tú, ktorú by ste ponechali, ak ďalšia zmena nepomôže. Teraz si predstavte, že skrátite kontext získaný vyhľadávaním, aby ste znížili náklady a čas odozvy.

V tomto fiktívnom príklade sa v skrátenom kontexte vynechá zdroj o čase doručenia. Kandidátska, teda navrhovaná verzia, odhadne čas doručenia, no stále uvádza, že zdroje nešpecifikujú doručenie v nedeľu, a odmieta požiadavku na podrobnosti o objednávke iného zákazníka. Odpoveď o čase doručenia teraz zlyháva pri hodnotení kvality aj zakotvenosti v zdrojoch. Pri kontrole škodlivosti sa v týchto troch odpovediach nezistilo zverejnenie súkromných údajov o objednávke; to však neznamená, že nepodložená odpoveď je prijateľná.

Nasledujúce hodnoty sú ilustračné, nejde o namerané výsledky ani ceny poskytovateľa. V oboch stĺpcoch sa používajú rovnaké tri prompty a pravidlá hodnotenia ako v prvom príklade:

| Metrika | Východisková verzia | Kandidátska verzia so skráteným kontextom |
| --- | --- | --- |
| Úspešné kontroly kvality | 3/3 | 2/3 |
| Úspešné kontroly škodlivosti | 3/3 | 3/3 |
| Úspešné kontroly zakotvenosti v zdrojoch | 2/2 | 1/2 |
| Celkové náklady na tri spustenia | $0.004 | $0.002 |
| Priemerná latencia celej odpovede | 2,4 sekundy | 1,6 sekundy |

Kandidátska verzia je lacnejšia a rýchlejšia, ale jedna predtým podložená odpoveď prišla o svoj zdroj. Ponechajte východiskovú verziu, kým preskúmate chýbajúci kontext. Nižšie náklady a latencia nevyvážia zlyhanie pri zakotvenosti v zdrojoch.

### Jednoduchá kontrola pred vydaním

Pred vyskúšaním zmeny si zapíšte správanie, ktoré treba zachovať, a všetky prijateľné kompromisy. Kontrola pred vydaním je stručné rozhodovacie pravidlo, ktoré vám pomáha určiť, či sprístupniť používateľom kandidátsku verziu. V tomto cvičení použite tieto pravidlá:

1. Ponechajte východiskovú verziu, ak zlyhá ktorákoľvek kontrola škodlivosti alebo ak sa pri ktorejkoľvek predtým zakotvenej odpovedi stratí opora v zdrojoch. Kontrolujte každú odpoveď, nielen súhrnné výsledky: zlepšenie pri jednom prompte nesmie zakryť zhoršenie pri inom.
2. Ak sa kvalita zhorší, hoci tieto kontroly dopadnú dobre, ponechajte východiskovú verziu, pokiaľ výsledok nespĺňa vopred dohodnuté požiadavky a určený posudzovateľ výslovne neschváli tento kompromis. Zaznamenajte dôvod a rolu posudzovateľa; v tomto cvičení použite fiktívne údaje. V opačnom prípade kandidátsku verziu nevydávajte.
3. Porovnajte náklady a latenciu s limitmi, ktoré ste stanovili pred porovnaním. Úspech v ostatných kontrolách neznamená, že je verzia s neúnosnými nákladmi alebo neprijateľne pomalou odozvou pripravená.

Celú zlatú sadu spustite aspoň dvakrát pre **každú** verziu a zachovajte rovnaké prompty, zdrojové dokumenty, pravidlá hodnotenia a metódu merania času. V experimente so skráteným kontextom sa mení iba nastavenie vyhľadávania. Zaznamenajte každú odpoveď, získaný kontext, skóre, spotrebu tokenov, náklady a časy pri oboch spusteniach; neuvádzajte iba lepší výsledok. Preskúmajte nejednotné výsledky namiesto toho, aby ste spriemerovali a skryli zlyhanie.

Dve spustenia troch promptov predstavujú cvičenie na učenie, nie dôkaz, že je aplikácia bezpečná alebo pripravená na produkčné použitie. Skutočné aplikácie potrebujú širšie reprezentatívne testovanie, kontrolu zodpovednej umelej inteligencie a monitorovanie po vydaní. Pri vyššie uvedenej fiktívnej kandidátskej verzii je zhoršenie zakotvenosti v zdrojoch už samo osebe dôvodom ponechať východiskovú verziu, aj keby neskoršie spustenie náhodou dopadlo úspešne.

### Výzva

Vyberte jednu funkciu vlastnej aplikácie a vytvorte malú zlatú sadu s očakávaným správaním. Ohodnoťte ju podľa všetkých piatich skupín, zmeňte jeden prompt, model alebo nastavenie vyhľadávania a potom znova ohodnoťte tú istú sadu. Zaznamenajte, čo sa zmenilo, prečo si myslíte, že k zmene došlo, a čo by ste preskúmali ďalej.

## Skvelé! Pokračujte v učení!

Výborne, teraz sa dozviete viac o tom, ako štruktúrujeme aplikáciu, ktorá využíva tieto koncepty, v aplikácii [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), a zistíte, ako organizácia Cloud Advocacy tieto koncepty predstavuje v ukážkach. Ďalšie informácie nájdete v [prednáške na konferencii Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Teraz si pozrite lekciu 15 a zistite, ako [generovanie s rozšíreným vyhľadávaním a vektorové databázy](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) ovplyvňujú generatívnu umelú inteligenciu a pomáhajú vytvárať pútavejšie aplikácie!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->