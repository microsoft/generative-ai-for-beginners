# Vytváranie aplikácií s umelou inteligenciou s nízkym množstvom kódu

[![Vytváranie aplikácií s umelou inteligenciou s nízkym množstvom kódu](../../../translated_images/sk/10-lesson-banner.a01ac8fe3fd86310.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/1vzq3Nd8GBA?si=h6LHWJXdmqf6mhDg)

> _(Kliknutím na obrázok vyššie zobrazíte video tejto lekcie)_

## Úvod

Teraz, keď sme sa naučili vytvárať aplikácie na generovanie obrázkov, porozprávajme sa o vývoji s nízkym množstvom kódu. Generatívnu umelú inteligenciu možno využiť v rôznych oblastiach vrátane vývoja s nízkym množstvom kódu. Čo to však znamená a ako doň môžeme pridať umelú inteligenciu?

Vďaka platformám na vývoj s nízkym množstvom kódu sa vytváranie aplikácií a riešení zjednodušilo pre tradičných vývojárov aj ľudí bez programátorských skúseností. Tieto platformy umožňujú vytvárať aplikácie a riešenia s minimom kódu alebo úplne bez neho. Dosahujú to pomocou vizuálneho vývojového prostredia, v ktorom môžete komponenty presúvať myšou a vytvárať tak aplikácie a riešenia. Vďaka tomu ich vytvoríte rýchlejšie a s menším množstvom zdrojov. V tejto lekcii sa podrobne pozrieme na používanie vývoja s nízkym množstvom kódu a na jeho rozšírenie o umelú inteligenciu pomocou Power Platform.

Power Platform umožňuje organizáciám podporiť tímy v tvorbe vlastných riešení v intuitívnom prostredí s nízkym množstvom kódu alebo úplne bez kódu. Toto prostredie zjednodušuje proces vytvárania riešení. Vďaka Power Platform možno riešenia vytvoriť za dni alebo týždne namiesto mesiacov či rokov. Power Platform pozostáva z piatich kľúčových produktov: Power Apps, Power Automate, Power BI, Power Pages a Copilot Studio.

Táto lekcia sa venuje týmto témam:

- Úvod do generatívnej umelej inteligencie v Power Platform
- Úvod do Copilota a jeho používanie
- Používanie generatívnej umelej inteligencie na vytváranie aplikácií a tokov v Power Platform
- Zoznámenie sa s modelmi umelej inteligencie v Power Platform pomocou AI Builder
- Vytváranie inteligentných agentov pomocou Microsoft Copilot Studio

## Ciele vzdelávania

Na konci tejto lekcie budete vedieť:

- Pochopiť, ako Copilot funguje v Power Platform.

- Vytvoriť aplikáciu na sledovanie študentských zadaní pre náš vzdelávací startup.

- Vytvoriť tok na spracovanie faktúr, ktorý pomocou umelej inteligencie extrahuje informácie z faktúr.

- Uplatňovať osvedčené postupy pri používaní modelu AI Create Text with GPT.

- Pochopiť, čo je Microsoft Copilot Studio a ako v ňom vytvárať inteligentných agentov.

V tejto lekcii budete používať tieto nástroje a technológie:

- **Power Apps**, na vytvorenie aplikácie na sledovanie študentských zadaní, ktorá poskytuje vývojové prostredie s nízkym množstvom kódu na tvorbu aplikácií na sledovanie, správu a používanie údajov.

- **Dataverse**, na ukladanie údajov aplikácie na sledovanie študentských zadaní. Dataverse poskytuje dátovú platformu s nízkym množstvom kódu na ukladanie údajov aplikácie.

- **Power Automate**, na vytvorenie toku na spracovanie faktúr, pričom budete mať k dispozícii vývojové prostredie s nízkym množstvom kódu na tvorbu pracovných postupov, ktoré automatizujú spracovanie faktúr.

- **AI Builder**, na vytvorenie modelu umelej inteligencie na spracovanie faktúr, v ktorom využijete vopred vytvorené modely umelej inteligencie na spracovanie faktúr nášho startupu.

## Generatívna umelá inteligencia v Power Platform

Rozširovanie vývoja s nízkym množstvom kódu a tvorby aplikácií pomocou generatívnej umelej inteligencie je pre Power Platform kľúčovou oblasťou. Cieľom je umožniť každému vytvárať aplikácie, lokality a tabule využívajúce umelú inteligenciu a automatizovať procesy pomocou umelej inteligencie, _bez potreby odborných znalostí v oblasti dátovej vedy_. Tento cieľ sa dosahuje integráciou generatívnej umelej inteligencie do prostredia vývoja s nízkym množstvom kódu v Power Platform, a to prostredníctvom nástrojov Copilot a AI Builder.

### Ako to funguje?

Copilot je asistent umelej inteligencie, ktorý vám umožňuje vytvárať riešenia Power Platform tak, že svoje požiadavky opíšete v niekoľkých konverzačných krokoch prirodzeným jazykom. Asistentovi umelej inteligencie môžete napríklad povedať, ktoré polia bude vaša aplikácia používať, a on vytvorí aplikáciu aj podkladový dátový model. Môžete tiež opísať, ako nastaviť tok v Power Automate.

Funkcie založené na Copilotovi môžete použiť priamo na obrazovkách aplikácie a umožniť tak používateľom získavať poznatky prostredníctvom konverzácie.

AI Builder je funkcia umelej inteligencie s nízkym množstvom kódu dostupná v Power Platform, ktorá umožňuje používať modely umelej inteligencie na automatizáciu procesov a predpovedanie výsledkov. Pomocou AI Builder môžete do aplikácií a tokov pripojených k údajom v Dataverse alebo v rôznych cloudových zdrojoch údajov, ako sú SharePoint, OneDrive či Azure, začleniť umelú inteligenciu.

Copilot je dostupný vo všetkých produktoch Power Platform: Power Apps, Power Automate, Power BI, Power Pages a Copilot Studio (predtým Power Virtual Agents). AI Builder je dostupný v Power Apps a Power Automate. V tejto lekcii sa zameriame na používanie nástrojov Copilot a AI Builder v Power Apps a Power Automate pri tvorbe riešenia pre náš vzdelávací startup.

### Copilot v Power Apps

Power Apps ako súčasť Power Platform poskytuje vývojové prostredie s nízkym množstvom kódu na vytváranie aplikácií na sledovanie, správu a používanie údajov. Ide o súbor služieb na vývoj aplikácií so škálovateľnou dátovou platformou a možnosťou pripojenia ku cloudovým službám aj lokálnym údajom. Power Apps umožňuje vytvárať aplikácie spúšťané v prehliadačoch, tabletoch a telefónoch a zdieľať ich so spolupracovníkmi. Vďaka jednoduchému rozhraniu Power Apps uľahčuje používateľom vývoj aplikácií, takže vlastné aplikácie môže vytvárať každý firemný používateľ aj profesionálny vývojár. Prostredie na vývoj aplikácií navyše vylepšuje generatívna umelá inteligencia prostredníctvom Copilota.

Funkcia asistenta umelej inteligencie Copilot v Power Apps vám umožňuje opísať, aký typ aplikácie potrebujete a aké informácie má aplikácia sledovať, zhromažďovať alebo zobrazovať. Copilot potom na základe vášho opisu vytvorí responzívnu aplikáciu typu Canvas. Následne si ju môžete prispôsobiť podľa svojich potrieb. Copilot s umelou inteligenciou tiež vytvorí a navrhne tabuľku Dataverse s potrebnými poľami na uloženie údajov, ktoré chcete sledovať, a s ukážkovými údajmi. Neskôr v tejto lekcii sa pozrieme na to, čo je Dataverse a ako ho možno používať v Power Apps. Tabuľku si potom môžete prispôsobiť pomocou asistenta Copilot s umelou inteligenciou v niekoľkých konverzačných krokoch. Táto funkcia je dostupná priamo na domovskej obrazovke Power Apps.

### Copilot v Power Automate

Power Automate ako súčasť Power Platform umožňuje používateľom vytvárať automatizované pracovné postupy medzi aplikáciami a službami. Pomáha automatizovať opakujúce sa podnikové procesy, ako sú komunikácia, zhromažďovanie údajov a schvaľovanie rozhodnutí. Jeho jednoduché rozhranie umožňuje používateľom na všetkých úrovniach technických zručností (od začiatočníkov až po skúsených vývojárov) automatizovať pracovné úlohy. Prostredie na tvorbu pracovných postupov navyše vylepšuje generatívna umelá inteligencia prostredníctvom Copilota.

Funkcia asistenta umelej inteligencie Copilot v Power Automate vám umožňuje opísať, aký tok potrebujete a aké akcie má vykonávať. Copilot potom na základe vášho opisu vytvorí tok, ktorý si môžete prispôsobiť podľa svojich potrieb. Copilot s umelou inteligenciou tiež vytvorí a navrhne akcie potrebné na vykonanie úlohy, ktorú chcete automatizovať. Neskôr v tejto lekcii sa pozrieme na to, čo sú toky a ako ich možno používať v Power Automate. Akcie si potom môžete prispôsobiť pomocou asistenta Copilot s umelou inteligenciou v niekoľkých konverzačných krokoch. Táto funkcia je dostupná priamo na domovskej obrazovke Power Automate.

## Vytváranie inteligentných agentov pomocou Microsoft Copilot Studio

[Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio?WT.mc_id=academic-105485-koreyst) (predtým Power Virtual Agents) je nízkokódovou súčasťou Power Platform na vytváranie **agentov umelej inteligencie** — konverzačných kopilotov, ktorí môžu odpovedať na otázky, vykonávať akcie a automatizovať úlohy v mene používateľov. Podobne ako v ostatných častiach Power Platform vytvárate týchto agentov vo vizuálnom prostredí, ktoré uprednostňuje prirodzený jazyk: opíšete, čo má agent robiť, a Copilot Studio vám pomôže pripraviť jeho pokyny, znalosti a akcie.

Pre náš vzdelávací startup by ste mohli vytvoriť agenta, ktorý odpovedá na otázky študentov o kurzoch, kontroluje termíny zadaní a dokonca posiela e-maily vyučujúcim — a to všetko bez písania kódu.

Tu sú niektoré z najnovších funkcií, vďaka ktorým je Copilot Studio výkonným nástrojom:

- **Generatívne odpovede z vašich zdrojov znalostí**. Namiesto ručného vytvárania každej konverzácie môžete pripojiť **zdroje znalostí** — verejné webové lokality, SharePoint, OneDrive, Dataverse, nahraté súbory alebo podnikové údaje prostredníctvom konektorov — a agent z nich vytvára odpovede podložené týmito zdrojmi.

- **Generatívna orchestrácia**. Namiesto spoliehania sa na pevne stanovené spúšťacie frázy agent pomocou umelej inteligencie porozumie požiadavke a dynamicky rozhodne, ktoré znalosti, témy a akcie skombinuje, aby ju splnil, a môže pritom spojiť viacero krokov.

- **Akcie a konektory**. Agenti môžu *konať* nielen chatovať. Agentovi môžete prideliť akcie založené na viac než 1 500 vopred vytvorených konektoroch Power Platform, tokoch Power Automate, vlastných rozhraniach REST API, výzvach alebo serveroch **Model Context Protocol (MCP)** .

- **Autonómni agenti**. Agenti nemusia iba odpovedať v okne chatu. Môžete vytvárať **autonómnych agentov** spúšťaných udalosťami — napríklad novým e-mailom, novým záznamom v Dataverse alebo nahratím súboru —, ktorí potom na pozadí vykonajú úlohu.

- **Orchestrácia viacerých agentov**. Agenti môžu volať iných agentov. Agent Copilot Studio môže odovzdať úlohu iným agentom alebo sa o ich funkcie rozšíriť. Môže ísť aj o agentov publikovaných do Microsoft 365 Copilot a agentov vytvorených v Microsoft Foundry.

- **Výber modelu**. Okrem vstavaných modelov môžete použiť aj modely z katalógu modelov Microsoft Foundry a prispôsobiť tak spôsob, akým agent uvažuje a odpovedá.

- **Publikovanie na ľubovoľné miesto**. Po vytvorení možno agenta publikovať do viacerých kanálov — napríklad Microsoft Teams, Microsoft 365 Copilot, na webovú lokalitu či do vlastnej aplikácie. Zabezpečenie, overovanie a analýzy sa spravujú v prostredí správy Power Platform.

S vytváraním prvého agenta môžete začať na stránke [copilotstudio.microsoft.com](https://copilotstudio.microsoft.com?WT.mc_id=academic-105485-koreyst) a viac sa dozviete v [dokumentácii k Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/?WT.mc_id=academic-105485-koreyst).

## Zadanie: Pomocou Copilota spravujte študentské zadania a faktúry nášho startupu

Náš startup poskytuje študentom online kurzy. Rýchlo sa rozrástol a teraz má problém uspokojiť dopyt po svojich kurzoch. Startup vás prijal ako vývojára Power Platform, aby ste mu pomohli vytvoriť riešenie s nízkym množstvom kódu na správu študentských zadaní a faktúr. Riešenie by malo pomôcť sledovať a spravovať študentské zadania prostredníctvom aplikácie a automatizovať spracovanie faktúr pomocou pracovného postupu. Vašou úlohou je využiť generatívnu umelú inteligenciu na vytvorenie tohto riešenia.

Ak s Copilotom ešte len začínate, môžete využiť [knižnicu výziev Copilota pre Power Platform](https://github.com/pnp/powerplatform-prompts?WT.mc_id=academic-109639-somelezediko) a inšpirovať sa v nej. Táto knižnica obsahuje zoznam výziev, pomocou ktorých môžete vytvárať aplikácie a toky s Copilotom. Môžete v nej tiež nájsť príklady, ako opísať svoje požiadavky Copilotovi.

### Vytvorte aplikáciu na sledovanie študentských zadaní pre náš startup

Vyučujúci v našom startupe majú problém sledovať študentské zadania. Doteraz ich evidovali v tabuľkovom hárku, no s rastúcim počtom študentov je jeho správa čoraz náročnejšia. Požiadali vás o vytvorenie aplikácie, ktorá im pomôže zadania sledovať a spravovať. Aplikácia by im mala umožniť pridávať nové zadania, zobrazovať ich, aktualizovať a odstraňovať. Vyučujúcim aj študentom by tiež mala umožniť zobrazovať zadania, ktoré už boli ohodnotené, aj tie, ktoré ešte ohodnotené neboli.

Aplikáciu vytvoríte pomocou Copilota v Power Apps podľa nasledujúcich krokov:

1. Prejdite na [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) domovskú obrazovku.

1. Do textového poľa na domovskej obrazovke opíšte aplikáciu, ktorú chcete vytvoriť. Napríklad: **_Chcem vytvoriť aplikáciu na sledovanie a správu študentských zadaní_**. Kliknutím na tlačidlo **Odoslať** odošlite výzvu Copilotovi s umelou inteligenciou.

![Opíšte aplikáciu, ktorú chcete vytvoriť](../../../translated_images/sk/copilot-chat-prompt-powerapps.84250f341d060830.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot s umelou inteligenciou navrhne tabuľku Dataverse s potrebnými poľami na uloženie údajov, ktoré chcete sledovať, a s ukážkovými údajmi. Tabuľku si potom môžete prispôsobiť podľa svojich potrieb pomocou asistenta Copilot s umelou inteligenciou v niekoľkých konverzačných krokoch.

   > **Dôležité**: Dataverse je podkladová dátová platforma pre Power Platform. Ide o dátovú platformu s nízkym množstvom kódu na ukladanie údajov aplikácie. Je to plne spravovaná služba, ktorá bezpečne ukladá údaje v cloude Microsoft a poskytuje sa v rámci vášho prostredia Power Platform. Obsahuje vstavané funkcie správy údajov, ako je klasifikácia údajov, sledovanie ich pôvodu, podrobné riadenie prístupu a ďalšie. Viac informácií o Dataverse nájdete [tu](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

   ![Navrhované polia v novej tabuľke](../../../translated_images/sk/copilot-dataverse-table-powerapps.f4cc07b5d5f9327b.webp?WT.mc_id=academic-105485-koreyst)

1. Vyučujúci chcú posielať e-maily študentom, ktorí odovzdali svoje zadania, aby ich informovali o priebehu ich hodnotenia. Pomocou Copilota môžete do tabuľky pridať nové pole na ukladanie e-mailových adries študentov. Môžete napríklad použiť túto výzvu: **_Chcem pridať stĺpec na ukladanie e-mailových adries študentov_**. Kliknutím na tlačidlo **Odoslať** odošlite výzvu Copilotovi s umelou inteligenciou.

![Pridanie nového poľa](../../../translated_images/sk/copilot-new-column.35e15ff21acaf274.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot s umelou inteligenciou vytvorí nové pole, ktoré si potom môžete prispôsobiť podľa svojich potrieb.

1. Po dokončení úprav tabuľky kliknite na tlačidlo **Vytvoriť aplikáciu** a vytvorte aplikáciu.

1. Copilot s umelou inteligenciou vytvorí responzívnu aplikáciu typu Canvas na základe vášho opisu. Následne si ju môžete prispôsobiť podľa svojich potrieb.

1. Vyučujúci môžu na posielanie e-mailov študentom použiť Copilota a pridať do aplikácie novú obrazovku. Môžete napríklad použiť túto výzvu: **_Chcem pridať obrazovku na posielanie e-mailov študentom_**. Kliknutím na tlačidlo **Odoslať** odošlite výzvu Copilotovi s umelou inteligenciou.

![Pridanie novej obrazovky pomocou pokynu vo výzve](../../../translated_images/sk/copilot-new-screen.2e0bef7132a17392.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot s umelou inteligenciou vytvorí novú obrazovku, ktorú si potom môžete prispôsobiť podľa svojich potrieb.

1. Keď skončíte s aplikáciou, kliknite na **Uložiť** a aplikáciu uložte.

1. Ak chcete aplikáciu zdieľať s pedagógmi, kliknite na tlačidlo **Zdieľať** a potom znova kliknite na tlačidlo **Zdieľať** . Aplikáciu potom môžete zdieľať s pedagógmi zadaním ich e-mailových adries.

> **Domáca úloha**: Aplikácia, ktorú ste práve vytvorili, je dobrým začiatkom, ale dá sa vylepšiť. Pomocou e-mailovej funkcie môžu pedagógovia posielať študentom e-maily iba manuálne, pričom musia zadávať ich e-mailové adresy. Dokážete pomocou Copilota vytvoriť automatizáciu, ktorá pedagógom umožní automaticky posielať študentom e-maily po odovzdaní ich úloh? Nápoveda: pomocou správneho zadania môžete využiť Copilot v Power Automate.

### Vytvorenie tabuľky s informáciami o faktúrach pre náš startup

Finančný tím nášho startupu má problém sledovať faktúry. Na ich evidenciu používa tabuľku, no so zvyšujúcim sa počtom faktúr je jej správa čoraz náročnejšia. Požiadali vás o vytvorenie tabuľky, ktorá im pomôže ukladať, sledovať a spravovať informácie o prijatých faktúrach. Tabuľka sa má použiť pri vytváraní automatizácie, ktorá získa všetky informácie o faktúre a uloží ich do tabuľky. Finančnému tímu má tiež umožniť zobraziť faktúry, ktoré boli zaplatené, aj tie, ktoré zaplatené neboli.

Power Platform využíva podkladovú dátovú platformu s názvom Dataverse, ktorá umožňuje ukladať údaje pre vaše aplikácie a riešenia. Dataverse poskytuje nízkokódovú dátovú platformu na ukladanie údajov aplikácií. Ide o plne spravovanú službu, ktorá bezpečne ukladá údaje v cloude Microsoft a je zriadená vo vašom prostredí Power Platform. Obsahuje vstavané funkcie správy údajov, ako je klasifikácia údajov, pôvod údajov, podrobné riadenie prístupu a ďalšie. Ďalšie informácie nájdete [o službe Dataverse tu](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

Prečo by sme mali v našom startupe používať Dataverse? Štandardné a vlastné tabuľky v službe Dataverse poskytujú bezpečnú cloudovú možnosť ukladania údajov. Tabuľky umožňujú ukladať rôzne typy údajov podobne, ako môžete používať viacero hárkov v jednom excelovom zošite. Môžete ich využiť na ukladanie údajov špecifických pre vašu organizáciu alebo obchodné potreby. Medzi výhody, ktoré nášmu startupu prinesie používanie služby Dataverse, patria okrem iného:

- **Jednoduchá správa**: Metadáta aj údaje sa ukladajú v cloude, takže sa nemusíte starať o podrobnosti ich ukladania ani správy. Môžete sa sústrediť na vytváranie aplikácií a riešení.

- **Zabezpečenie**: Dataverse poskytuje bezpečnú cloudovú možnosť ukladania údajov. Pomocou zabezpečenia na základe rolí môžete riadiť, kto má prístup k údajom v tabuľkách a ako k nim môže pristupovať.

- **Rozsiahle metadáta**: Typy údajov a vzťahy možno používať priamo v Power Apps

- **Logika a overovanie**: Pomocou obchodných pravidiel, vypočítavaných polí a pravidiel overovania môžete vynucovať obchodnú logiku a zachovať presnosť údajov.

Teraz, keď už viete, čo je Dataverse a prečo by ste ho mali používať, pozrime sa, ako pomocou Copilota vytvoriť tabuľku v službe Dataverse podľa požiadaviek nášho finančného tímu.

> **Poznámka** : Túto tabuľku použijete v nasledujúcej časti pri vytváraní automatizácie, ktorá získa všetky informácie o faktúre a uloží ich do tabuľky.

Ak chcete vytvoriť tabuľku v službe Dataverse pomocou Copilota, postupujte takto:

1. Prejdite na [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) domovskú obrazovku.

2. Na ľavom navigačnom paneli vyberte položku **Tabuľky** a potom kliknite na položku **Popísať novú tabuľku**.

![Vyberte položku Nová tabuľka](../../../translated_images/sk/describe-new-table.0792373eb757281e.webp?WT.mc_id=academic-105485-koreyst)

1. Na obrazovke **Popísať novú tabuľku** opíšte v textovom poli tabuľku, ktorú chcete vytvoriť. Napríklad: **_Chcem vytvoriť tabuľku na ukladanie informácií o faktúrach_**. Kliknutím na tlačidlo **Odoslať** odošlite zadanie do AI Copilota.

![Opíšte tabuľku](../../../translated_images/sk/copilot-chat-prompt-dataverse.feb2f81e5872b9d2.webp?WT.mc_id=academic-105485-koreyst)

1. AI Copilot navrhne tabuľku Dataverse s poľami potrebnými na ukladanie údajov, ktoré chcete sledovať, a s ukážkovými údajmi. Tabuľku potom môžete prispôsobiť svojim potrebám pomocou asistenta AI Copilot v rámci konverzácie.

![Navrhnutá tabuľka Dataverse](../../../translated_images/sk/copilot-dataverse-table.b3bc936091324d9d.webp?WT.mc_id=academic-105485-koreyst)

1. Finančný tím chce dodávateľovi poslať e-mail s aktuálnym stavom jeho faktúry. Pomocou Copilota môžete do tabuľky pridať nové pole na uloženie e-mailovej adresy dodávateľa. Na pridanie nového poľa do tabuľky môžete napríklad použiť toto zadanie: **_Chcem pridať stĺpec na uloženie e-mailovej adresy dodávateľa_**. Kliknutím na tlačidlo **Odoslať** odošlite zadanie do AI Copilota.

1. AI Copilot vytvorí nové pole, ktoré potom môžete prispôsobiť svojim potrebám.

1. Po dokončení tabuľky kliknite na tlačidlo **Vytvoriť** a vytvorte tabuľku.

## Modely AI v Power Platform s AI Builderom

AI Builder je nízkokódová funkcia umelej inteligencie dostupná v Power Platform, ktorá umožňuje používať modely AI na automatizáciu procesov a predpovedanie výsledkov. Pomocou AI Buildera môžete priniesť AI do aplikácií a tokov, ktoré sa pripájajú k údajom v službe Dataverse alebo v rôznych cloudových zdrojoch údajov, napríklad SharePoint, OneDrive alebo Azure.

## Vopred vytvorené modely AI a vlastné modely AI

AI Builder ponúka dva typy modelov AI: vopred vytvorené modely AI a vlastné modely AI. Vopred vytvorené modely AI sú pripravené na použitie, vyškolil ich Microsoft a sú dostupné v Power Platform. Umožňujú pridať do aplikácií a tokov inteligentné funkcie bez toho, aby ste museli zhromažďovať údaje a následne vytvárať, trénovať a publikovať vlastné modely. Pomocou týchto modelov môžete automatizovať procesy a predpovedať výsledky.

Medzi vopred vytvorené modely AI dostupné v Power Platform patria:

- **Extrahovanie kľúčových fráz**: Tento model extrahuje z textu kľúčové frázy.
- **Detekcia jazyka**: Tento model zisťuje jazyk textu.
- **Analýza sentimentu**: Tento model zisťuje, či je sentiment v texte pozitívny, negatívny, neutrálny alebo zmiešaný.
- **Čítačka vizitiek**: Tento model extrahuje informácie z vizitiek.
- **Rozpoznávanie textu**: Tento model extrahuje text z obrázkov.
- **Detekcia objektov**: Tento model zisťuje a extrahuje objekty z obrázkov.
- **Spracovanie dokumentov**: Tento model extrahuje informácie z formulárov.
- **Spracovanie faktúr**: Tento model extrahuje informácie z faktúr.

Pomocou vlastných modelov AI môžete do AI Buildera priniesť vlastný model, ktorý bude fungovať ako každý vlastný model AI Buildera a umožní vám trénovať ho pomocou vlastných údajov. Tieto modely môžete použiť na automatizáciu procesov a predpovedanie výsledkov v Power Apps aj Power Automate. Pri používaní vlastného modelu sa uplatňujú určité obmedzenia. Ďalšie informácie o týchto [obmedzeniach](https://learn.microsoft.com/ai-builder/byo-model#limitations?WT.mc_id=academic-105485-koreyst).

![Modely AI Buildera](../../../translated_images/sk/ai-builder-models.8069423b84cfc47f.webp?WT.mc_id=academic-105485-koreyst)

## Zadanie #2 – Vytvorenie toku na spracovanie faktúr pre náš startup

Finančný tím má problém so spracovaním faktúr. Na ich evidenciu používa tabuľku, no so zvyšujúcim sa počtom faktúr je jej správa čoraz náročnejšia. Požiadali vás o vytvorenie pracovného postupu, ktorý im pomôže spracovávať faktúry pomocou AI. Tento postup má umožniť extrahovať informácie z faktúr a ukladať ich do tabuľky Dataverse. Má tiež umožniť odoslať finančnému tímu e-mail s extrahovanými informáciami.

Teraz, keď už viete, čo je AI Builder a prečo by ste ho mali používať, pozrime sa, ako pomocou modelu AI na spracovanie faktúr v AI Builderi, o ktorom sme hovorili predtým, vytvoriť pracovný postup, ktorý finančnému tímu pomôže spracúvať faktúry.

Ak chcete vytvoriť pracovný postup, ktorý finančnému tímu pomôže spracúvať faktúry pomocou modelu AI na spracovanie faktúr v AI Builderi, postupujte takto:

1. Prejdite na [Power Automate](https://make.powerautomate.com?WT.mc_id=academic-105485-koreyst) domovskú obrazovku.

2. V textovom poli na domovskej obrazovke opíšte pracovný postup, ktorý chcete vytvoriť. Napríklad: **_Spracovať faktúru po jej doručení do mojej poštovej schránky_**. Kliknutím na tlačidlo **Odoslať** odošlite zadanie do AI Copilota.

   ![Copilot v Power Automate](../../../translated_images/sk/copilot-chat-prompt-powerautomate.f377e478cc8412de.webp?WT.mc_id=academic-105485-koreyst)

3. AI Copilot navrhne akcie potrebné na vykonanie úlohy, ktorú chcete automatizovať. Kliknutím na tlačidlo **Ďalej** prejdite na ďalšie kroky.

4. V ďalšom kroku vás Power Automate vyzve, aby ste nastavili pripojenia potrebné pre tok. Po dokončení kliknite na tlačidlo **Vytvoriť tok** a vytvorte tok.

5. AI Copilot vygeneruje tok, ktorý potom môžete prispôsobiť svojim potrebám.

6. Aktualizujte spúšťač toku a nastavte pole **Priečinok** na priečinok, v ktorom budú uložené faktúry. Môžete ho napríklad nastaviť na priečinok **Doručená pošta**. Kliknite na položku **Zobraziť rozšírené možnosti** a nastavte možnosť **Iba s prílohami** na hodnotu **Áno**. Takto zabezpečíte, že sa tok spustí iba vtedy, keď do priečinka príde e-mail s prílohou.

7. Z toku odstráňte tieto akcie: **HTML to text**, **Compose**, **Compose 2**, **Compose 3** a **Compose 4** , pretože ich nebudete používať.

8. Odstráňte akciu **Condition** z toku, pretože ju nebudete používať. Tok by mal vyzerať ako na nasledujúcej snímke obrazovky:

   ![Power Automate, odstránenie akcií](../../../translated_images/sk/powerautomate-remove-actions.7216392fe684ceba.webp?WT.mc_id=academic-105485-koreyst)

9. Kliknite na tlačidlo **Pridať akciu** a vyhľadajte **Dataverse**. Vyberte akciu **Add a new row** .

10. V akcii **Extract Information from invoices** aktualizujte pole **Invoice File** tak, aby odkazovalo na položku **Attachment Content** z e-mailu. Tým zabezpečíte, že tok extrahuje informácie z prílohy faktúry.

11. Vyberte **tabuľku** vytvorenú skôr. Môžete napríklad vybrať tabuľku **Invoice Information** . Pomocou dynamického obsahu z predchádzajúcej akcie vyplňte tieto polia:

    - ID
    - Suma
    - Dátum
    - Názov
    - Stav – nastavte hodnotu poľa **Stav** na **Čaká na spracovanie**.
    - E-mail dodávateľa – použite dynamický obsah **Od** z aktivačnej udalosti **When a new email arrives** .

    ![Power Automate, pridanie riadka](../../../translated_images/sk/powerautomate-add-row.5edce45e5dd3d51e.webp?WT.mc_id=academic-105485-koreyst)

12. Po dokončení toku kliknite na tlačidlo **Uložiť** a uložte tok. Potom ho môžete otestovať odoslaním e-mailu s faktúrou do priečinka zadaného v spúšťači.

> **Domáca úloha**: Práve vytvorený tok je dobrým začiatkom. Teraz sa zamyslite, ako vytvoriť automatizáciu, ktorá finančnému tímu umožní poslať dodávateľovi e-mail s aktuálnym stavom jeho faktúry. Nápoveda: tok sa musí spustiť pri zmene stavu faktúry.

## Použitie modelu AI na generovanie textu v Power Automate

Model AI Create Text with GPT v AI Builderi umožňuje generovať text na základe zadania a využíva službu Microsoft Azure OpenAI Service. Vďaka tejto funkcii môžete do aplikácií a tokov začleniť technológiu GPT (Generative Pre-Trained Transformer) a vytvárať tak rôzne automatizované toky a užitočné aplikácie.

Modely GPT sa rozsiahlo trénujú na veľkom množstve údajov, čo im po zadaní podnetu umožňuje vytvárať text veľmi podobný ľudskej reči. Po začlenení do automatizácie pracovných postupov možno modely AI, ako je GPT, využiť na zjednodušenie a automatizáciu širokej škály úloh.

Môžete napríklad vytvárať toky, ktoré automaticky generujú text na rôzne účely, napríklad návrhy e-mailov, opisy produktov a ďalšie. Model môžete použiť aj na generovanie textu pre rôzne aplikácie, napríklad chatboty a aplikácie zákazníckej podpory, ktoré jej pracovníkom umožňujú účinne a efektívne odpovedať na otázky zákazníkov.

![vytvoriť zadanie](../../../translated_images/sk/create-prompt-gpt.69d429300c2e870a.webp?WT.mc_id=academic-105485-koreyst)

Ak sa chcete dozvedieť, ako používať tento model AI v Power Automate, prejdite si modul [Pridanie inteligencie pomocou AI Buildera a GPT](https://learn.microsoft.com/training/modules/ai-builder-text-generation/?WT.mc_id=academic-109639-somelezediko) .

## Výborne! Pokračujte v učení

Po dokončení tejto lekcie si pozrite našu kolekciu [Vzdelávacie materiály o generatívnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a pokračujte v rozširovaní svojich znalostí o generatívnej AI!

Chcete si Copilota prispôsobiť a vyťažiť z neho viac? Pozrite si [Awesome Copilot](https://github.com/github/awesome-copilot?WT.mc_id=academic-105485-koreyst) — kolekciu pokynov, agentov, zručností a konfigurácií, ku ktorej prispieva komunita a ktorá vám pomôže naplno využiť GitHub Copilot.

Prejdite na lekciu 11, v ktorej sa pozrieme na to, ako [integrovať generatívnu AI s volaním funkcií](../11-integrating-with-function-calling/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->