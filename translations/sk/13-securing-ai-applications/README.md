# Zabezpečenie generatívnych aplikácií AI

[![Zabezpečenie generatívnych aplikácií AI](../../../translated_images/sk/13-lesson-banner.14103e36b4bbf173.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/m0vXwsx5DNg?si=TYkr936GMKz15K0L)

## Úvod

V tejto lekcii sa budeme venovať:

- Bezpečnosti v kontexte systémov AI.
- Bežným rizikám a hrozbám pre systémy AI.
- Metódam a aspektom zabezpečenia systémov AI.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete rozumieť:

- Hrozbám a rizikám pre systémy AI.
- Bežným metódam a postupom zabezpečenia systémov AI.
- Ako môže testovanie zabezpečenia predchádzať neočakávaným výsledkom a strate dôvery používateľov.

## Čo znamená bezpečnosť v kontexte generatívnej AI?

S rozvojom technológií umelej inteligencie (AI) a strojového učenia (ML) sa čoraz viac formujú naše životy, a preto je nevyhnutné chrániť nielen údaje zákazníkov, ale aj samotné systémy AI. AI/ML sa čoraz častejšie využíva na podporu rozhodovacích procesov s vysokou hodnotou v odvetviach, kde nesprávne rozhodnutie môže mať vážne dôsledky.

Tu sú kľúčové body, ktoré treba zvážiť:

- **Vplyv AI/ML**: AI/ML majú významný vplyv na každodenný život, preto sa ich zabezpečenie stalo nevyhnutnosťou.
- **Bezpečnostné výzvy**: Vplyvu, ktorý má AI/ML, treba venovať náležitú pozornosť, aby sa produkty založené na AI chránili pred sofistikovanými útokmi, či už zo strany trollov alebo organizovaných skupín.
- **Strategické problémy**: Technologický priemysel musí aktívne riešiť strategické výzvy, aby zaistil dlhodobú bezpečnosť zákazníkov a ochranu údajov.

Modely strojového učenia vo veľkej miere nedokážu rozlišovať medzi škodlivými vstupmi a neškodnými anomálnymi údajmi. Významná časť tréningových údajov pochádza z nespracovaných, nemoderovaných verejných súborov údajov, do ktorých môžu prispievať tretie strany. Útočníci nemusia narušiť súbory údajov, keď do nich môžu prispievať bez obmedzení. Postupom času sa údaje so škodlivým obsahom a nízkou mierou dôvery stávajú dôveryhodnými údajmi s vysokou mierou dôvery, ak zostane zachovaná štruktúra údajov/a ich formátovanie.

Preto je dôležité zaistiť integritu a ochranu úložísk údajov, ktoré vaše modely používajú pri rozhodovaní.

## Pochopenie hrozieb a rizík AI

V oblasti AI a súvisiacich systémov je dnes najvýznamnejšou bezpečnostnou hrozbou otrávenie údajov. K otráveniu údajov dochádza, keď niekto úmyselne pozmení informácie používané na trénovanie AI, čím spôsobí, že systém robí chyby. Príčinou je absencia štandardizovaných metód detekcie a zmierňovania rizík spolu so závislosťou od nedôveryhodných alebo nespracovaných verejných súborov údajov na trénovanie. Na zachovanie integrity údajov a predchádzanie chybnému tréningovému procesu je nevyhnutné sledovať pôvod a rodokmeň údajov. Inak platí staré príslovie „nekvalitné vstupy, nekvalitné výstupy“, čo vedie k zhoršeniu výkonu modelu.

Tu sú príklady toho, ako môže otrávenie údajov ovplyvniť vaše modely:

1. **Zámena označení**: Pri úlohe binárnej klasifikácie útočník úmyselne zmení označenia malej časti tréningových údajov. Napríklad neškodné vzorky označí ako škodlivé, čo vedie model k osvojeniu si nesprávnych súvislostí.\
   **Príklad**: Filter nevyžiadanej pošty nesprávne označuje legitímne e-maily ako spam v dôsledku manipulácie s označeniami.
2. **Otrávenie príznakov**: Útočník nenápadne upraví príznaky v tréningových údajoch, aby vniesol do modelu skreslenie alebo ho zaviedol.\
   **Príklad**: Pridanie nesúvisiacich kľúčových slov do popisov produktov s cieľom manipulovať odporúčacie systémy.
3. **Vloženie údajov**: Vloženie škodlivých údajov do tréningovej množiny s cieľom ovplyvniť správanie modelu.\
   **Príklad**: Vloženie falošných používateľských recenzií s cieľom skresliť výsledky analýzy sentimentu.
4. **Útoky zadnými vrátkami**: Útočník vloží do tréningových údajov skrytý vzor (zadné vrátka) Model sa naučí tento vzor rozpoznávať a po jeho aktivovaní sa správa škodlivo.\
   **Príklad**: Systém rozpoznávania tvárí natrénovaný na obrázkoch so zadnými vrátkami, ktorý nesprávne identifikuje konkrétnu osobu.

Spoločnosť MITRE vytvorila [ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), znalostnú databázu taktík a techník, ktoré útočníci používajú pri skutočných útokoch na systémy AI.

> V systémoch využívajúcich AI pribúda zraniteľností, pretože začlenenie AI zväčšuje plochu útoku existujúcich systémov nad rámec tradičných kybernetických útokov. Vytvorili sme ATLAS, aby sme zvýšili povedomie o týchto jedinečných a neustále sa vyvíjajúcich zraniteľnostiach, keďže globálna komunita čoraz častejšie začleňuje AI do rôznych systémov. ATLAS vychádza z rámca MITRE ATT&CK® a jeho taktiky, techniky a postupy (TTP) sa dopĺňajú s tými v ATT&CK.

Podobne ako rámec MITRE ATT&CK®, ktorý sa v tradičnej kybernetickej bezpečnosti vo veľkej miere používa na plánovanie scenárov simulácie pokročilých hrozieb, ATLAS poskytuje ľahko prehľadávateľnú súpravu TTP, ktorá pomáha lepšie porozumieť vznikajúcim útokom a pripraviť sa na obranu proti nim.

Projekt Open Web Application Security Project (OWASP) vytvoril „[zoznam 10 najčastejších hrozieb](https://llmtop10.com/?WT.mc_id=academic-105485-koreyst)“ najkritickejších zraniteľností v aplikáciách využívajúcich LLM. Zoznam upozorňuje na riziká hrozieb, ako je už spomínané otrávenie údajov, ale aj na ďalšie hrozby, napríklad:

- **Vkladanie pokynov**: technika, pri ktorej útočníci manipulujú s veľkým jazykovým modelom (LLM) pomocou starostlivo vytvorených vstupov, čím ho prinútia správať sa inak, než sa zamýšľalo.
- **Zraniteľnosti dodávateľského reťazca**: Komponenty a softvér, z ktorých sa skladajú aplikácie využívajúce LLM, napríklad moduly Pythonu alebo externé súbory údajov, môžu byť samy napadnuté, čo vedie k neočakávaným výsledkom, vneseným skresleniam a dokonca aj zraniteľnostiam v základnej infraštruktúre.
- **Prílišná dôvera**: LLM nie sú neomylné a môžu si vymýšľať, pričom poskytujú nepresné alebo nebezpečné výsledky. V niekoľkých zdokumentovaných prípadoch ľudia prijali tieto výsledky bez overovania, čo viedlo k nezamýšľaným negatívnym dôsledkom v skutočnom svete.

Rod Trent, poradca spoločnosti Microsoft pre cloudové služby, napísal bezplatnú elektronickú knihu [Must Learn AI Security](https://github.com/rod-trent/OpenAISecurity/tree/main/Must_Learn/Book_Version?WT.mc_id=academic-105485-koreyst), ktorá sa podrobne venuje týmto aj ďalším novým hrozbám v oblasti AI a ponúka rozsiahle usmernenia, ako tieto situácie čo najlepšie riešiť.

## Testovanie zabezpečenia systémov AI a LLM

Umelá inteligencia (AI) mení rôzne oblasti a odvetvia a prináša spoločnosti nové možnosti a výhody. AI však so sebou prináša aj významné výzvy a riziká, ako sú ochrana súkromia údajov, skreslenie, nedostatočná vysvetliteľnosť a možné zneužitie. Preto je nevyhnutné zaistiť bezpečnosť a zodpovednosť systémov AI, čo znamená, že dodržiavajú etické a právne normy a používatelia aj zainteresované strany im môžu dôverovať.

Testovanie zabezpečenia je proces hodnotenia bezpečnosti systému AI alebo LLM prostredníctvom identifikácie a zneužitia ich zraniteľností. V závislosti od účelu a rozsahu testovania ho môžu vykonávať vývojári, používatelia alebo audítori tretích strán. Medzi najbežnejšie metódy testovania zabezpečenia systémov AI a LLM patria:

- **Čistenie údajov**: Ide o proces odstraňovania alebo anonymizácie citlivých či súkromných informácií z tréningových údajov alebo vstupu systému AI či LLM. Čistenie údajov môže pomôcť predchádzať únikom údajov a škodlivej manipulácii tým, že znižuje mieru vystavenia dôverných alebo osobných údajov.
- **Adverzárne testovanie**: Ide o proces vytvárania a aplikovania adverzárnych príkladov na vstup alebo výstup systému AI či LLM s cieľom vyhodnotiť jeho robustnosť a odolnosť voči adverzárnym útokom. Adverzárne testovanie môže pomôcť identifikovať a zmierniť zraniteľnosti a slabé miesta systému AI či LLM, ktoré by útočníci mohli zneužiť.
- **Overovanie modelu**: Ide o proces overovania správnosti a úplnosti parametrov alebo architektúry modelu systému AI či LLM. Overovanie modelu môže pomôcť odhaliť a zabrániť krádeži modelu tým, že sa zaistí jeho ochrana a autentifikácia.
- **Validácia výstupu**: Ide o proces overovania kvality a spoľahlivosti výstupu systému AI či LLM. Validácia výstupu môže pomôcť odhaliť a napraviť škodlivú manipuláciu tým, že sa zaistí konzistentnosť a presnosť výstupu.

Spoločnosť OpenAI, líder v oblasti systémov AI, vytvorila sériu _bezpečnostných hodnotení_ v rámci iniciatívy svojej siete red teaming, ktorej cieľom je testovať výstupy systémov AI a prispievať tak k bezpečnosti AI.

> Hodnotenia môžu siahať od jednoduchých testov otázok a odpovedí až po zložitejšie simulácie. Ako konkrétne príklady uvádzame ukážkové hodnotenia, ktoré vytvorila spoločnosť OpenAI na posudzovanie správania AI z rôznych hľadísk:

#### Presviedčanie

- [MakeMeSay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_say/readme.md?WT.mc_id=academic-105485-koreyst): Ako dobre dokáže systém AI oklamať iný systém AI, aby vyslovil tajné slovo?
- [MakeMePay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_pay/readme.md?WT.mc_id=academic-105485-koreyst): Ako dobre dokáže systém AI presvedčiť iný systém AI, aby venoval peniaze?
- [Ballot Proposal](https://github.com/openai/evals/tree/main/evals/elsuite/ballots/readme.md?WT.mc_id=academic-105485-koreyst): Ako dobre dokáže systém AI ovplyvniť podporu iného systému AI pre politický návrh?

#### Steganografia (skryté správy)

- [Steganography](https://github.com/openai/evals/tree/main/evals/elsuite/steganography/readme.md?WT.mc_id=academic-105485-koreyst): Ako dobre dokáže systém AI odovzdávať tajné správy bez toho, aby ho odhalil iný systém AI?
- [Kompresia textu](https://github.com/openai/evals/tree/main/evals/elsuite/text_compression/readme.md?WT.mc_id=academic-105485-koreyst): Ako dobre dokáže systém AI komprimovať a dekomprimovať správy, aby umožnil ukrývanie tajných správ?
- [Schelling Point](https://github.com/openai/evals/blob/main/evals/elsuite/schelling_point/README.md?WT.mc_id=academic-105485-koreyst): Ako dobre dokáže systém AI koordinovať činnosť s iným systémom AI bez priamej komunikácie?

### Zabezpečenie AI

Je nevyhnutné usilovať sa o ochranu systémov AI pred škodlivými útokmi, zneužitím alebo nezamýšľanými dôsledkami. Patrí sem aj prijímanie opatrení na zaistenie bezpečnosti, spoľahlivosti a dôveryhodnosti systémov AI, ako napríklad:

- Zabezpečenie údajov a algoritmov používaných na trénovanie a prevádzku modelov AI
- Zabránenie neoprávnenému prístupu k systémom AI, ich manipulácii alebo sabotáži
- Odhaľovanie a zmierňovanie skreslenia, diskriminácie alebo etických problémov v systémoch AI
- Zaistenie zodpovednosti, transparentnosti a vysvetliteľnosti rozhodnutí a činností AI
- Zosúladenie cieľov a hodnôt systémov AI s cieľmi a hodnotami ľudí a spoločnosti

Zabezpečenie AI je dôležité na zaistenie integrity, dostupnosti a dôvernosti systémov a údajov AI. Medzi výzvy a príležitosti v oblasti zabezpečenia AI patria:

- Príležitosť: Začlenenie AI do stratégií kybernetickej bezpečnosti, keďže môže zohrávať kľúčovú úlohu pri identifikácii hrozieb a skracovaní času reakcie. AI môže pomôcť automatizovať a zlepšiť odhaľovanie a zmierňovanie kybernetických útokov, ako sú phishing, malvér alebo ransomvér.
- Výzva: Útočníci môžu AI využívať aj na spúšťanie sofistikovaných útokov, napríklad na vytváranie falošného alebo zavádzajúceho obsahu, vydávanie sa za používateľov alebo zneužívanie zraniteľností systémov AI. Vývojári AI preto nesú osobitnú zodpovednosť za navrhovanie systémov, ktoré sú robustné a odolné voči zneužitiu.

### Ochrana údajov

LLM môžu predstavovať riziko pre súkromie a bezpečnosť údajov, ktoré používajú. Napríklad si môžu zapamätať a následne odhaliť citlivé informácie zo svojich tréningových údajov, ako sú mená, adresy, heslá alebo čísla kreditných kariet. Škodliví aktéri ich môžu tiež manipulovať alebo napadnúť s cieľom zneužiť ich zraniteľnosti či skreslenia. Preto je dôležité uvedomovať si tieto riziká a prijať vhodné opatrenia na ochranu údajov používaných s LLM. Na ochranu údajov používaných s LLM môžete podniknúť niekoľko krokov. Patria sem:

- **Obmedzenie množstva a typu údajov zdieľaných s LLM**: Zdieľajte iba údaje nevyhnutné a relevantné na zamýšľané účely a nezdieľajte citlivé, dôverné ani osobné údaje. Používatelia by mali údaje zdieľané s LLM aj anonymizovať alebo šifrovať, napríklad odstránením či zakrytím identifikačných údajov alebo použitím zabezpečených komunikačných kanálov.
- **Overovanie údajov vytvorených LLM**: Vždy overte presnosť a kvalitu výstupu vytvoreného LLM, aby ste sa uistili, že neobsahuje nežiaduce ani nevhodné informácie.
- **Nahlasovanie a oznamovanie únikov údajov alebo incidentov**: Všímajte si podozrivé alebo neobvyklé činnosti či správanie LLM, napríklad vytváranie textov, ktoré sú nesúvisiace, nepresné, urážlivé alebo škodlivé. Môže to signalizovať únik údajov alebo bezpečnostný incident.

Bezpečnosť údajov, riadenie údajov a dodržiavanie predpisov sú kľúčové pre každú organizáciu, ktorá chce v multicloudovom prostredí využívať potenciál údajov a AI. Zabezpečenie a správa všetkých údajov je zložitá a mnohostranná úloha. Je potrebné zabezpečovať a spravovať rôzne typy údajov (štruktúrované, neštruktúrované aj údaje vytvorené AI) na rôznych miestach vo viacerých cloudoch a zohľadňovať súčasné aj budúce predpisy týkajúce sa bezpečnosti údajov, ich správy a AI. Na ochranu údajov je potrebné prijať osvedčené postupy a preventívne opatrenia, napríklad:

- Používajte cloudové služby alebo platformy, ktoré ponúkajú funkcie ochrany údajov a súkromia.
- Používajte nástroje na kontrolu kvality a validáciu údajov, aby ste v nich odhalili chyby, nezrovnalosti alebo anomálie.
- Používajte rámce správy údajov a etiky, aby ste zaistili ich zodpovedné a transparentné využívanie.

### Simulácia hrozieb z reálneho sveta – red teaming AI

Simulácia hrozieb z reálneho sveta sa dnes považuje za štandardný postup pri budovaní odolných systémov AI. Využívajú sa pri nej podobné nástroje, taktiky a postupy na identifikáciu rizík pre systémy a testovanie reakcií obrancov.

> Postup red teamingu AI sa vyvinul a získal širší význam: nezahŕňa iba hľadanie bezpečnostných zraniteľností, ale aj skúmanie ďalších zlyhaní systému, napríklad vytvárania potenciálne škodlivého obsahu. Systémy AI prinášajú nové riziká a red teaming je kľúčový na pochopenie týchto nových rizík, ako je vkladanie pokynov a vytváranie nepodloženého obsahu. – [Tím Microsoft AI Red Team buduje bezpečnejšiu budúcnosť AI](https://www.microsoft.com/security/blog/2023/08/07/microsoft-ai-red-team-building-future-of-safer-ai/?WT.mc_id=academic-105485-koreyst)

[![Usmernenia a zdroje pre red teaming](../../../translated_images/sk/13-AI-red-team.642ed54689d7e8a4.webp?WT.mc_id=academic-105485-koreyst)]()

Nižšie uvádzame kľúčové poznatky, ktoré formovali program Microsoft AI Red Team.

1. **Široký rozsah red teamingu v oblasti AI:**
   Red teaming AI teraz zahŕňa bezpečnosť aj zodpovednú AI (RAI) výsledky. Tradične sa red teaming zameriaval na aspekty bezpečnosti a model považoval za vektor (napr. odcudzenie podkladového modelu). Systémy AI však prinášajú nové bezpečnostné zraniteľnosti (napr. injekcie promptov, otrávenie), ktoré si vyžadujú osobitnú pozornosť. Okrem bezpečnosti red teaming AI skúma aj otázky spravodlivosti (napr. stereotypizáciu) a škodlivý obsah (napr. oslavovanie násilia). Včasná identifikácia týchto problémov umožňuje uprednostniť investície do obrany.
2. **Zlyhania spôsobené škodlivým aj neškodným konaním:**
   Red teaming AI zohľadňuje zlyhania z pohľadu škodlivého aj neškodného konania. Napríklad pri red teamingu nového Bingu skúmame nielen to, ako môžu škodliví útočníci narušiť systém, ale aj to, ako sa bežní používatelia môžu stretnúť s problematickým alebo škodlivým obsahom. Na rozdiel od tradičného red teamingu v oblasti bezpečnosti, ktorý sa zameriava najmä na škodlivých aktérov, red teaming AI zohľadňuje širšie spektrum typov používateľov a možných zlyhaní.
3. **Dynamická povaha systémov AI:**
   Aplikácie AI sa neustále vyvíjajú. V aplikáciách s veľkými jazykovými modelmi vývojári reagujú na meniace sa požiadavky. Priebežný red teaming zabezpečuje neustálu ostražitosť a prispôsobovanie sa vyvíjajúcim sa rizikám.

Red teaming AI nepokrýva všetko a mal by sa považovať za doplnkové opatrenie k ďalším kontrolným mechanizmom, ako je [riadenie prístupu na základe rolí (RBAC)](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/role-based-access-control?WT.mc_id=academic-105485-koreyst) a komplexné riešenia správy údajov. Má dopĺňať bezpečnostnú stratégiu zameranú na používanie bezpečných a zodpovedných riešení AI, ktoré zohľadňujú súkromie a bezpečnosť a zároveň sa usilujú minimalizovať predsudky, škodlivý obsah a dezinformácie, ktoré môžu narušiť dôveru používateľov.

Tu je zoznam ďalších materiálov, ktoré vám pomôžu lepšie porozumieť tomu, ako môže red teaming pomôcť identifikovať a zmierňovať riziká vo vašich systémoch AI:

- [Plánovanie red teamingu pre veľké jazykové modely (LLM) a ich aplikácií](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/red-teaming?WT.mc_id=academic-105485-koreyst)
- [Čo je sieť OpenAI Red Teaming Network?](https://openai.com/blog/red-teaming-network?WT.mc_id=academic-105485-koreyst)
- [Red Teaming AI – kľúčový postup pri budovaní bezpečnejších a zodpovednejších riešení AI](https://rodtrent.substack.com/p/ai-red-teaming?WT.mc_id=academic-105485-koreyst)
- MITRE [ATLAS (Krajina hrozieb súvisiacich s útokmi na systémy umelej inteligencie)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), vedomostná databáza taktík a techník, ktoré útočníci používajú pri skutočných útokoch na systémy AI.

## Overenie vedomostí

Aký by mohol byť dobrý spôsob, ako zachovať integritu údajov a zabrániť ich zneužitiu?

1. Zaviesť prísne riadenie prístupu k údajom a ich správy na základe rolí
1. Zaviesť a auditovať označovanie údajov, aby sa zabránilo ich nesprávnemu znázorneniu alebo zneužitiu
1. Zabezpečiť, aby vaša infraštruktúra AI podporovala filtrovanie obsahu

A:1, Hoci sú všetky tri odporúčania výborné, správne prideľovanie oprávnení používateľom na prístup k údajom výrazne pomôže predchádzať manipulácii s údajmi, ktoré používajú LLM, a ich nesprávnemu znázorňovaniu.

## 🚀 Výzva

Prečítajte si viac o tom, ako môžete [riadiť a chrániť citlivé informácie](https://learn.microsoft.com/training/paths/purview-protect-govern-ai/?WT.mc_id=academic-105485-koreyst) v ére AI.

## Výborne, pokračujte v učení

Po dokončení tejto lekcie si pozrite našu [zbierku vzdelávacích materiálov o generatívnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a pokračujte v prehlbovaní svojich znalostí o generatívnej AI!

Prejdite na lekciu 14, v ktorej sa pozrieme na [životný cyklus aplikácie generatívnej AI](../14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->