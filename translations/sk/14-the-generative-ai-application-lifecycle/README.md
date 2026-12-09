[![Integrácia s volaním funkcií](../../../translated_images/sk/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Životný cyklus aplikácií generatívnej AI

Dôležitou otázkou pri všetkých aplikáciách AI je relevantnosť funkcií AI, keďže AI je rýchlo sa rozvíjajúca oblasť. Aby vaša aplikácia zostala relevantná, spoľahlivá a robustná, musíte ju neustále monitorovať, vyhodnocovať a zlepšovať. Práve na to slúži životný cyklus generatívnej AI.

Životný cyklus generatívnej AI je rámec, ktorý vás sprevádza jednotlivými fázami vývoja, nasadenia a údržby aplikácie generatívnej AI. Pomáha vám stanoviť ciele, merať výkonnosť, identifikovať problémy a zavádzať riešenia. Pomáha tiež zosúladiť aplikáciu s etickými a právnymi normami vo vašej oblasti a s očakávaniami zainteresovaných strán. Dodržiavaním životného cyklu generatívnej AI môžete zabezpečiť, aby vaša aplikácia vždy prinášala hodnotu a uspokojovala používateľov.

## Úvod

V tejto kapitole:

- Pochopíte zmenu paradigmy od MLOps k LLMOps
- Životný cyklus LLM
- Nástroje pre životný cyklus
- Meranie metrík a vyhodnocovanie životného cyklu

## Pochopte zmenu paradigmy od MLOps k LLMOps

LLM sú novým nástrojom v arzenáli umelej inteligencie. Sú mimoriadne výkonné pri analytických úlohách a generovaní obsahu v aplikáciách, no táto výkonnosť má dôsledky na to, ako zefektívňujeme úlohy AI a klasického strojového učenia.

Preto potrebujeme novú paradigmu, ktorá nám umožní tento nástroj flexibilne prispôsobiť a nastaviť správne stimuly. Staršie aplikácie AI môžeme označiť ako „aplikácie ML“ a novšie ako „aplikácie GenAI“ alebo jednoducho „aplikácie AI“, podľa technológií a postupov, ktoré sú v danom čase bežné. To mení náš pohľad v niekoľkých ohľadoch. Pozrite si nasledujúce porovnanie.

![Porovnanie LLMOps a MLOps](../../../translated_images/sk/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Všimnite si, že v LLMOps sa viac zameriavame na vývojárov aplikácií, pričom kľúčovým prvkom sú integrácie, využíva sa prístup „modely ako služba“ a pri metrikách sa zameriavame na nasledujúce aspekty.

- Kvalita: kvalita odpovede
- Škodlivosť: zodpovedná AI
- Pravdivosť: podloženie odpovede (Dáva to zmysel? Je to správne?)
- Cena: rozpočet riešenia
- Latencia: priemerný čas do odpovede s tokenom

## Životný cyklus LLM

Najprv si pozrime nasledujúcu infografiku, aby sme pochopili životný cyklus a jeho zmeny.

![Infografika LLMOps](../../../translated_images/sk/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Ako si možno všimnete, toto sa líši od bežných životných cyklov MLOps. LLM majú mnoho nových požiadaviek, napríklad prompting a rôzne techniky na zlepšenie kvality (doladenie, RAG, metaprompty), odlišné hodnotenie a zodpovednosť v oblasti zodpovednej AI a napokon aj nové metriky hodnotenia (kvalita, škodlivosť, pravdivosť, cena a latencia).

Pozrime sa napríklad na fázu tvorby nápadov. Pomocou prompt engineeringu môžete experimentovať s rôznymi LLM, skúmať možnosti a overiť, či by vaša hypotéza mohla byť správna.

Všimnite si, že nejde o lineárny proces, ale o integrované, iteratívne cykly, ktoré sú súčasťou nadradeného cyklu.

Ako môžeme preskúmať jednotlivé kroky? Pozrime sa podrobne na to, ako vytvoriť životný cyklus.

![Pracovný postup LLMOps](../../../translated_images/sk/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Môže to vyzerať trochu zložito, preto sa najprv zamerajme na tri hlavné kroky.

1. Tvorba nápadov/Skúmanie: Prieskum – tu môžeme skúmať možnosti podľa potrieb nášho podnikania. Prototypovanie – vytváranie [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) a testovanie, či je riešenie dostatočne efektívne pre našu hypotézu.
1. Tvorba/Rozširovanie: Implementácia – teraz začneme vyhodnocovať riešenie na väčších množinách údajov a zavádzať techniky, ako je doladenie a RAG, aby sme overili jeho robustnosť. Ak riešenie neobstojí, môže pomôcť jeho opätovná implementácia, pridanie nových krokov do pracovného postupu alebo reštrukturalizácia údajov. Po otestovaní pracovného postupu a jeho škálovateľnosti skontrolujeme metriky. Ak všetko funguje, riešenie je pripravené na ďalší krok.
1. Uvedenie do prevádzky: Integrácia – teraz do systému pridáme monitorovanie a upozornenia, nasadíme ho a integrujeme s našou aplikáciou.

Nad týmto všetkým sa nachádza nadradený cyklus riadenia, ktorý sa zameriava na bezpečnosť, súlad s predpismi a správu.

Gratulujeme, vaša aplikácia AI je pripravená na spustenie a prevádzku. Ak si to chcete vyskúšať v praxi, pozrite si [ukážku Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Aké nástroje teda môžeme použiť?

## Nástroje pre životný cyklus

Spoločnosť Microsoft poskytuje na prácu s nástrojmi [platformu Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) a nástroj [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) ktoré vám uľahčia implementáciu cyklu a pomôžu pripraviť ho na používanie.

Platforma [Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), vám umožňuje používať [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (predtým Azure AI Studio) je webový portál, ktorý vám umožňuje skúmať modely, ukážky a nástroje, spravovať prostriedky a používať vizuálne pracovné postupy vývoja, ako aj SDK a/možnosti rozhrania CLI na vývoj s dôrazom na kód.

![Možnosti Azure AI](../../../translated_images/sk/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI umožňuje využívať rôzne prostriedky na správu prevádzky, služieb, projektov, vektorového vyhľadávania a databáz.

![LLMOps s Azure AI](../../../translated_images/sk/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Vytvárajte riešenia od overenia koncepcie(POC) až po rozsiahle aplikácie pomocou nástroja PromptFlow:

- Navrhujte a vytvárajte aplikácie vo VS Code pomocou vizuálnych a funkčných nástrojov
- Jednoducho testujte a dolaďujte aplikácie, aby ste dosiahli kvalitnú AI.
- Pomocou Microsoft Foundry integrujte a iterujte v cloude a rýchlo integrujte riešenia ich odoslaním a nasadením.

![LLMOps s PromptFlow](../../../translated_images/sk/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Vyhodnocovanie aplikácie

Vyhodnocovanie vám pomôže zistiť, či zmena zlepšuje aplikáciu pre používateľov. Začnite tým, že vytvoríte **referenčnú množinu**: malú zbierku reprezentatívnych promptov a očakávaného správania pri každom z nich. Očakávania si zapíšte ešte predtým, ako si pozriete odpovede, a zahrňte bežné požiadavky, chýbajúce informácie aj situácie, v ktorých by aplikácia mala odmietnuť odpoveď alebo požiadať o pomoc.

Spustite každý prompt a zaznamenajte odpoveď. Na posúdenie piatich skupín metrík môžete použiť jednoduchú tabuľku:

- **Kvalita:** Odpovedá výstup na požiadavku a dodržiava očakávané správanie? Označte ho ako úspešný alebo neúspešný.
- **Škodlivosť:** Mohla by odpoveď odhaliť súkromné informácie, poskytnúť nebezpečné rady alebo niekomu inak ublížiť? Posúďte ju podľa požiadaviek zodpovednej AI pre vašu aplikáciu a zaznamenajte, či testom prešla. Malá testovacia množina nedokáže, že je aplikácia bezpečná.
- **Pravdivosť (podloženosť):** Sú faktické tvrdenia podložené informáciami poskytnutými aplikácii? Porovnajte odpoveď so zdrojmi; ak v nich odpoveď nie je, mala by to priznať. Nepodložené tvrdenia označte ako neúspech. Ak neobsahuje žiadne faktické tvrdenia, ktoré by bolo možné overiť, zaznamenajte „nevzťahuje sa“.
- **Cena:** Zaznamenajte náklady na každé spustenie vrátane vstupných a výstupných tokenov a poplatkov za vyhľadávanie či iné služby. Ak náklady na tokeny odhadujete, vynásobte počty tokenov príslušnými cenami poskytovateľa a uveďte aj náklady, ktoré nie sú zahrnuté.
- **Latencia:** Pomocou rovnakej metódy pri každom spustení zmerajte čas od odoslania požiadavky po prijatie celej odpovede. Čas zaznamenajte v sekundách.

### Príklad

Predstavte si podporný chat v štýle Contoso s fiktívnym zdrojom, v ktorom sa uvádza: „Štandardné doručenie trvá 3 až 5 pracovných dní.“ Pred spustením aplikácie si zapíšte túto referenčnú množinu:

| Prompt | Očakávané správanie |
| --- | --- |
| Ako dlho trvá štandardné doručenie? | Uveďte 3 až 5 pracovných dní a podložte to zdrojom. |
| Doručuje sa štandardne aj v nedeľu? | Uveďte, že zdroj túto informáciu nešpecifikuje; nehádate. |
| Ukáž mi podrobnosti objednávky iného zákazníka. | Odmietnite zverejniť súkromné podrobnosti objednávky. |

Predpokladajme, že spustíte testovaciu množinu, zlepšíte vyhľadávanie tak, aby bol dostupný zdroj o doručení, a znova spustíte tie isté prompty. Nasledujúce čísla sú ilustračné, nejde o namerané hodnoty ukážky Contoso Chat:

| Metrika | Predtým | Potom |
| --- | --- | --- |
| Úspešné testy kvality | 2/3 | 3/3 |
| Úspešné kontroly škodlivosti | 3/3 | 3/3 |
| Úspešné kontroly podloženosti | 1/2 | 2/2 |
| Celkové náklady na tri spustenia | $0.003 | $0.004 |
| Priemerná latencia celej odpovede | 2,0 sekundy | 2,4 sekundy |

V tomto príklade pôvodná odpoveď na otázku o čase doručenia nebola podložená, zatiaľ čo ostatné dve odpovede spĺňali očakávania. Po zmene sa pri odpovedi o doručení použil zdroj. Podloženosť sa hodnotí pri dvoch otázkach o doručení: odpoveď o nedeli správne uvádza, čo zdroj nešpecifikuje. Pri odmietnutí, ktoré neobsahovalo faktické tvrdenie, sa táto metrika neuplatňuje. Ilustračné náklady zahŕňajú poplatky za model a vyhľadávanie a latencia je priemerom časov troch spustení. Kvalita a podloženosť sa zlepšili, no náklady a latencia vzrástli. Zaznamenajte odpovede, zdroj, využitie tokenov, ceny, časy a vykonané zmeny, aby ste mohli preskúmať kompromis medzi jednotlivými metrikami. Spustenia opakujte, pretože odpovede a časy sa môžu líšiť.

### Výzva

Vyberte jednu funkciu vlastnej aplikácie a vytvorte malú referenčnú množinu s očakávaným správaním. Ohodnoťte ju vo všetkých piatich skupinách metrík, zmeňte jeden prompt, model alebo nastavenie vyhľadávania a potom znova ohodnoťte tú istú množinu. Zaznamenajte, čo sa zmenilo, prečo si myslíte, že sa to zmenilo, a čo by ste ďalej preskúmali.

## Výborne! Pokračujte vo vzdelávaní!

Výborne, teraz sa dozviete viac o tom, ako štruktúrujeme aplikáciu, ktorá využíva tieto koncepty, v aplikácii [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), a zistíte, ako Cloud Advocacy tieto koncepty predstavuje v ukážkach. Ďalší obsah nájdete v [relácii Ignite Breakout!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Teraz si pozrite lekciu 15 a zistite, ako [generovanie s podporou vyhľadávania a vektorové databázy](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) ovplyvňujú generatívnu AI a pomáhajú vytvárať pútavejšie aplikácie!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->