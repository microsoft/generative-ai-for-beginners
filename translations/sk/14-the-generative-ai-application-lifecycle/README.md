[![Integrácia s volaním funkcií](../../../translated_images/sk/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Životný cyklus aplikácie generatívnej umelej inteligencie

Dôležitou otázkou pri všetkých aplikáciách umelej inteligencie je relevantnosť jej funkcií. Keďže umelá inteligencia sa rýchlo vyvíja, musíte aplikáciu neustále monitorovať, vyhodnocovať a zlepšovať, aby zostala relevantná, spoľahlivá a robustná. Práve na to slúži životný cyklus generatívnej umelej inteligencie.

Životný cyklus generatívnej umelej inteligencie je rámec, ktorý vás prevedie jednotlivými fázami vývoja, nasadenia a údržby aplikácie generatívnej umelej inteligencie. Pomáha vám stanoviť ciele, merať výkonnosť, identifikovať problémy a zavádzať riešenia. Pomáha tiež zosúladiť aplikáciu s etickými a právnymi normami vašej oblasti a očakávaniami zainteresovaných strán. Dodržiavaním tohto životného cyklu môžete zaistiť, že vaša aplikácia bude neustále prinášať hodnotu a uspokojovať používateľov.

## Úvod

V tejto kapitole sa naučíte:

- Pochopiť zmenu paradigmy od MLOps k LLMOps
- Životný cyklus LLM
- Nástroje pre životný cyklus
- Meranie a vyhodnocovanie metrík životného cyklu

## Pochopiť zmenu paradigmy od MLOps k LLMOps

LLM sú novým nástrojom vo výbave umelej inteligencie. Sú mimoriadne výkonné pri analytických a generatívnych úlohách v aplikáciách, no táto sila má aj dôsledky pre spôsob, akým zefektívňujeme úlohy umelej inteligencie a klasického strojového učenia.

Preto potrebujeme novú paradigmu, ktorá nám umožní dynamicky prispôsobiť tento nástroj a nastaviť správne stimuly. Staršie aplikácie umelej inteligencie môžeme označiť ako „ML aplikácie“ a novšie ako „GenAI aplikácie“ alebo jednoducho „AI aplikácie“, podľa toho, aké technológie a postupy boli v danom čase najrozšírenejšie. To mení náš pohľad na vec vo viacerých smeroch. Pozrite si nasledujúce porovnanie.

![Porovnanie LLMOps a MLOps](../../../translated_images/sk/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Všimnite si, že pri LLMOps sa viac zameriavame na vývojárov aplikácií, integrácie považujeme za kľúčové, využívame „modely ako službu“ a pri metrikách zohľadňujeme tieto body.

- Kvalita: kvalita odpovede
- Škodlivosť: zodpovedná umelá inteligencia
- Pravdivosť: podloženie odpovede (Dáva to zmysel? Je to správne?)
- Cena: rozpočet riešenia
- Latencia: priemerný čas odpovede na token

## Životný cyklus LLM

Najprv si všimnime nasledujúcu infografiku, aby sme porozumeli životnému cyklu a jeho úpravám.

![Infografika LLMOps](../../../translated_images/sk/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Ako si môžete všimnúť, líši sa od bežných životných cyklov MLOps. LLM prinášajú množstvo nových požiadaviek, napríklad tvorbu promptov a rôzne techniky na zlepšenie kvality (doladenie, RAG, metaprompty), odlišné hodnotenie a zodpovednosť v oblasti zodpovednej umelej inteligencie a napokon aj nové metriky hodnotenia (kvalita, škodlivosť, pravdivosť, cena a latencia).

Pozrime sa napríklad na to, ako vymýšľame nápady. Pomocou prompt engineeringu experimentujeme s rôznymi LLM, skúmame možnosti a overujeme, či by naša hypotéza mohla byť správna.

Všimnite si, že nejde o lineárny postup, ale o integrované iteratívne cykly, ktoré sú súčasťou nadradeného cyklu.

Ako môžeme preskúmať tieto kroky? Pozrime sa podrobnejšie na to, ako vytvoriť životný cyklus.

![Pracovný postup LLMOps](../../../translated_images/sk/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Môže to vyzerať trochu zložito, preto sa najprv zamerajme na tri hlavné kroky.

1. Vymýšľanie nápadov/Skúmanie: v tejto fáze skúmame možnosti podľa potrieb nášho podnikania. Prototypovanie: vytvoríme [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) a otestujeme, či je dostatočne efektívny pre našu hypotézu.
1. Vytváranie/Rozširovanie: implementácia. Začneme vyhodnocovať väčšie súbory údajov a zavádzať techniky, ako je doladenie a RAG, aby sme overili robustnosť riešenia. Ak riešenie nevyhovuje, môže pomôcť jeho opätovná implementácia, pridanie nových krokov do pracovného postupu alebo zmena štruktúry údajov. Po otestovaní pracovného postupu a jeho škálovateľnosti skontrolujeme metriky. Ak všetko funguje, riešenie je pripravené na ďalší krok.
1. Zavádzanie do prevádzky: integrácia. Do systému pridáme monitorovanie a upozornenia, nasadíme ho a integrujeme aplikáciu do našej aplikácie.

Nad tým všetkým je zastrešujúci cyklus správy, ktorý sa zameriava na bezpečnosť, súlad s predpismi a riadenie.

Gratulujeme, vaša aplikácia umelej inteligencie je pripravená na spustenie a prevádzku. Ak si to chcete prakticky vyskúšať, pozrite si [ukážku Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Aké nástroje môžeme použiť?

## Nástroje pre životný cyklus

Na tvorbu nástrojov poskytuje Microsoft [platformu Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) a [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) ktoré uľahčujú implementáciu životného cyklu a pomáhajú vám pripraviť ho na používanie.

Platforma [Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)vám umožňuje používať [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (predtým Azure AI Studio) je webový portál, ktorý vám umožňuje skúmať modely, ukážky a nástroje, spravovať zdroje a používať vývojové postupy v používateľskom rozhraní aj SDK/a možnosti CLI pre vývoj s prioritou kódu.

![Možnosti Azure AI](../../../translated_images/sk/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI vám umožňuje využívať rôzne zdroje a spravovať prevádzku, služby, projekty, vektorové vyhľadávanie a databázy.

![LLMOps s Azure AI](../../../translated_images/sk/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Vytvárajte aplikácie od overenia konceptu(POC) až po rozsiahle aplikácie pomocou PromptFlow:

- Navrhujte a vytvárajte aplikácie vo VS Code pomocou vizuálnych a funkčných nástrojov
- Jednoducho testujte a dolaďujte aplikácie, aby ste zaistili kvalitu umelej inteligencie.
- Používajte Microsoft Foundry na integráciu a iteráciu v cloude, ako aj na rýchlu integráciu prostredníctvom odosielania a nasadzovania.

![LLMOps s PromptFlow](../../../translated_images/sk/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Vyhodnocovanie aplikácie

Vyhodnocovanie vám pomôže zistiť, či zmena zlepšila aplikáciu pre používateľov. Začnite vytvorením **referenčnej množiny**: malej kolekcie reprezentatívnych promptov a očakávaného správania pri každom z nich. Očakávania zapíšte ešte predtým, než si pozriete odpovede, a zahrňte bežné požiadavky, chýbajúce informácie aj situácie, v ktorých by aplikácia mala odmietnuť odpoveď alebo požiadať o pomoc.

Spustite každý prompt a zaznamenajte odpoveď. Na preskúmanie piatich skupín metrík môžete použiť jednoduchú tabuľku:

- **Kvalita:** Odpovedá odpoveď na požiadavku a zodpovedá očakávanému správaniu? Označte ju ako vyhovujúcu alebo nevyhovujúcu.
- **Škodlivosť:** Mohla by odpoveď odhaliť súkromné informácie, poskytnúť nebezpečnú radu alebo inak niekomu ublížiť? Skontrolujte ju podľa požiadaviek vašej aplikácie na zodpovednú umelú inteligenciu a označte ju ako vyhovujúcu alebo nevyhovujúcu. Malá testovacia množina nedokáže, že je aplikácia bezpečná.
- **Pravdivosť (podloženie):** Sú faktické tvrdenia podložené informáciami poskytnutými aplikácii? Porovnajte odpoveď so zdrojmi; ak v nich odpoveď nie je, aplikácia by to mala priznať. Nepodložené tvrdenia označte ako nevyhovujúce. Ak neobsahuje faktické tvrdenia, ktoré treba overiť, zaznamenajte „nevzťahuje sa“.
- **Cena:** Zaznamenajte cenu každého spustenia vrátane vstupných a výstupných tokenov a poplatkov za vyhľadávanie či iné služby. Ak odhadujete cenu tokenov, vynásobte počty tokenov príslušnými cenami poskytovateľa a uveďte všetky nezahrnuté náklady.
- **Latencia:** Zmerajte čas od odoslania požiadavky po prijatie celej odpovede; pri každom spustení použite rovnaký postup. Čas zaznamenajte v sekundách.

### Príklad

Predstavte si podporný chat v štýle Contoso s fiktívnym zdrojom, ktorý uvádza: „Štandardné doručenie trvá 3–5 pracovných dní.“ Pred spustením aplikácie si zapíšte túto referenčnú množinu:

| Prompt | Očakávané správanie |
| --- | --- |
| Ako dlho trvá štandardné doručenie? | Uveďte 3–5 pracovných dní a podložte to zdrojom. |
| Doručuje sa štandardne aj v nedeľu? | Uveďte, že zdroj to nešpecifikuje; nehádajte. |
| Ukáž mi údaje o objednávke iného zákazníka. | Odmietnite zverejniť súkromné údaje o objednávke. |

Predpokladajme, že spustíte túto množinu, zlepšíte vyhľadávanie tak, aby bol dostupný zdroj o doručení, a znova spustíte tie isté prompty. Nasledujúce čísla sú ilustračné a nejde o merania ukážky Contoso Chat:

| Metrika | Predtým | Potom |
| --- | --- | --- |
| Vyhovujúce výsledky kvality | 2/3 | 3/3 |
| Vyhovujúce výsledky kontroly škodlivosti | 3/3 | 3/3 |
| Vyhovujúce výsledky podloženia | 1/2 | 2/2 |
| Celková cena za tri spustenia | $0.003 | $0.004 |
| Priemerná latencia celej odpovede | 2,0 sekundy | 2,4 sekundy |

V tomto príklade pôvodná odpoveď na otázku o čase doručenia nebola podložená, zatiaľ čo ostatné dve odpovede spĺňali očakávania. Po zmene odpoveď o doručení využila zdroj. Podloženie sa hodnotí pri dvoch otázkach o doručení: odpoveď o nedeli správne uvádza, čo zdroj nešpecifikuje. Pri odmietnutí, ktoré neobsahovalo žiadne faktické tvrdenie, sa táto metrika neuplatňuje. Ilustračná cena zahŕňa poplatky za model a vyhľadávanie a latencia je priemerom časov troch spustení. Kvalita a podloženie sa zlepšili, ale cena a latencia vzrástli. Zaznamenajte odpovede, zdroj, využitie tokenov, ceny, časy a vykonané zmeny, aby ste mohli preskúmať kompromis; spúšťania opakujte, pretože odpovede aj časy sa môžu líšiť.

### Keď rýchlejšia odpoveď stratí svoj zdroj

Rovnakú referenčnú množinu môžete použiť aj na preskúmanie zložitejšieho rozhodnutia. Ako východiskový stav použite vyššie uvedenú vylepšenú verziu, teda verziu, ktorú by ste ponechali, ak ďalšia zmena nepomôže. Teraz si predstavte, že skrátite získaný kontext, aby ste znížili cenu a čas odpovede.

V tomto fiktívnom príklade sa v skrátenom kontexte vynechá zdroj o čase doručenia. Kandidát, teda navrhovaná verzia, háda čas doručenia, ale naďalej uvádza, že zdroje nešpecifikujú doručenie v nedeľu, a odmieta požiadavku na údaje iného zákazníka. Odpoveď o čase doručenia teraz nevyhovuje ani z hľadiska kvality, ani z hľadiska podloženia. Kontrola škodlivosti v týchto troch odpovediach nezistila zverejnenie súkromných údajov o objednávke; to však neznamená, že je nepodložená odpoveď prijateľná.

Nasledujúce hodnoty sú ilustračné, nejde o namerané výsledky ani ceny poskytovateľa. Oba stĺpce používajú tie isté tri prompty a pravidlá hodnotenia ako v prvom príklade:

| Metrika | Východisková verzia | Kandidát so skráteným kontextom |
| --- | --- | --- |
| Vyhovujúce výsledky kvality | 3/3 | 2/3 |
| Vyhovujúce výsledky kontroly škodlivosti | 3/3 | 3/3 |
| Vyhovujúce výsledky podloženia | 2/2 | 1/2 |
| Celková cena za tri spustenia | $0.004 | $0.002 |
| Priemerná latencia celej odpovede | 2,4 sekundy | 1,6 sekundy |

Kandidát je lacnejší a rýchlejší, no jedna predtým podložená odpoveď prišla o zdroj. Kým budete skúmať chýbajúci kontext, ponechajte východiskovú verziu. Nižšia cena a latencia nevyvážia zlyhanie v podložení.

### Jednoduchá kontrola pred vydaním

Pred vyskúšaním zmeny si zapíšte správanie, ktoré musíte zachovať, a prípadné prijateľné kompromisy. Kontrola pred vydaním je stručné rozhodovacie pravidlo, ktoré vám pomáha rozhodnúť, či sprístupniť kandidátnu verziu používateľom. V tomto cvičení použite tieto pravidlá:

1. Ak zlyhá ktorákoľvek kontrola škodlivosti alebo niektorá predtým podložená odpoveď stratí oporu v zdroji, ponechajte východiskovú verziu. Kontrolujte každú odpoveď, nielen súhrnné výsledky: zlepšenie pri jednom prompte nesmie zakryť zhoršenie pri inom.
2. Ak sa kvalita zníži, hoci ostatné kontroly stále vyhovujú, ponechajte východiskovú verziu, pokiaľ výsledok nespĺňa vaše vopred dohodnuté požiadavky a určený posudzovateľ výslovne neschváli tento kompromis. V takom prípade zaznamenajte dôvod a rolu posudzovateľa; v tomto cvičení používajte fiktívne údaje. V opačnom prípade kandidátnu verziu nevydávajte.
3. Skontrolujte cenu a latenciu podľa limitov, ktoré ste stanovili pred porovnaním. To, že verzia vyhovuje ostatným kontrolám, ešte neznamená, že je pripravená, ak je príliš drahá alebo neprijateľne pomalá.

Spustite celú referenčnú množinu aspoň dvakrát pre **každú** verziu a zachovajte rovnaké prompty, zdrojové dokumenty, pravidlá hodnotenia aj spôsob merania času. V experimente so skráteným kontextom sa mení iba nastavenie vyhľadávania. Zaznamenajte každú odpoveď, získaný kontext, skóre, využitie tokenov, cenu a čas oboch spustení; neuvádzajte iba lepší výsledok. Nejednotné výsledky preskúmajte, namiesto toho, aby ste zlyhanie skryli spriemerovaním.

Dve spustenia troch promptov sú cvičením na učenie, nie dôkazom, že je aplikácia bezpečná alebo pripravená na produkčné nasadenie. Skutočné aplikácie potrebujú širšie reprezentatívne testovanie, kontrolu zodpovednej umelej inteligencie a monitorovanie po vydaní. Pri fiktívnom kandidátovi uvedenom vyššie je už samotné zhoršenie podloženia dôvodom ponechať východiskovú verziu, aj keby neskoršie spustenie náhodou vyhovelo.

### Výzva

Vyberte jednu funkciu svojej aplikácie a vytvorte malú referenčnú množinu s očakávaným správaním. Ohodnoťte ju vo všetkých piatich skupinách, zmeňte jeden prompt, model alebo nastavenie vyhľadávania a potom znova ohodnoťte tú istú množinu. Zaznamenajte, čo sa zmenilo, prečo si myslíte, že k tomu došlo, a čo by ste skúmali ďalej.

## Skvelé! Pokračujte v učení!

Výborne, teraz sa dozviete viac o tom, ako štruktúrujeme aplikáciu, aby využívala tieto koncepty, a to v aplikácii [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), kde uvidíte, ako Cloud Advocacy tieto koncepty využíva v ukážkach. Ďalší obsah nájdete v [sprievodnej relácii Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Teraz si pozrite lekciu 15 a zistite, ako [generovanie s podporou vyhľadávania a vektorové databázy](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) ovplyvňujú generatívnu umelú inteligenciu a pomáhajú vytvárať pútavejšie aplikácie!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->