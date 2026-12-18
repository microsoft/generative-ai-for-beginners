# Navrhovanie používateľského zážitku pre aplikácie umelej inteligencie

[![Navrhovanie používateľského zážitku pre aplikácie umelej inteligencie](../../../translated_images/sk/12-lesson-banner.c53c3c7c802e8f56.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/VKbCejSICA8?si=MKj7GQYHfXRZyWW6)

> _(Kliknutím na obrázok vyššie si pozrite video tejto lekcie)_

Používateľský zážitok je veľmi dôležitým aspektom tvorby aplikácií. Používatelia musia vedieť aplikáciu efektívne používať na vykonávanie úloh. Efektivita je jedna vec, no aplikácie treba navrhovať aj tak, aby ich mohol používať každý, a aby boli _prístupné_. Táto kapitola sa zameria na túto oblasť, aby ste, dúfajme, navrhli aplikáciu, ktorú ľudia môžu a chcú používať.

## Úvod

Používateľský zážitok vyjadruje, ako používateľ komunikuje s konkrétnym produktom alebo službou a ako ich používa, či už ide o systém, nástroj alebo dizajn. Pri vývoji aplikácií umelej inteligencie sa vývojári zameriavajú nielen na zabezpečenie efektívneho používateľského zážitku, ale aj na etiku. V tejto lekcii sa venujeme tomu, ako vytvárať aplikácie umelej inteligencie (AI) ktoré zohľadňujú potreby používateľov.

Lekcia sa bude venovať týmto oblastiam:

- Úvod do používateľského zážitku a porozumenie potrebám používateľov
- Navrhovanie aplikácií umelej inteligencie s dôrazom na dôveru a transparentnosť
- Navrhovanie aplikácií umelej inteligencie s dôrazom na spoluprácu a spätnú väzbu

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť:

- Pochopiť, ako vytvárať aplikácie umelej inteligencie, ktoré napĺňajú potreby používateľov.
- Navrhovať aplikácie umelej inteligencie, ktoré podporujú dôveru a spoluprácu.

### Predpoklady

Nájdite si čas a prečítajte si viac o téme [používateľského zážitku a dizajnového myslenia.](https://learn.microsoft.com/training/modules/ux-design?WT.mc_id=academic-105485-koreyst)

## Úvod do používateľského zážitku a porozumenie potrebám používateľov

V našom fiktívnom vzdelávacom startupe máme dve hlavné skupiny používateľov: učiteľov a študentov. Každá z nich má jedinečné potreby. Dizajn zameraný na používateľa dáva používateľovi prednosť a zabezpečuje, aby boli produkty relevantné a užitočné pre tých, pre ktorých sú určené.

Aplikácia by mala byť **užitočná, spoľahlivá, prístupná a príjemná** aby poskytovala dobrý používateľský zážitok.

### Použiteľnosť

Užitočnosť znamená, že aplikácia ponúka funkcie zodpovedajúce jej zamýšľanému účelu, napríklad automatizáciu známkovania alebo vytváranie kartičiek na opakovanie. Aplikácia, ktorá automatizuje známkovanie, by mala vedieť presne a efektívne prideľovať body za prácu študentov podľa vopred stanovených kritérií. Podobne by aplikácia na vytváranie kartičiek na opakovanie mala na základe svojich údajov vytvárať relevantné a rozmanité otázky.

### Spoľahlivosť

Spoľahlivosť znamená, že aplikácia dokáže svoju úlohu vykonávať konzistentne a bez chýb. Umelá inteligencia však, podobne ako ľudia, nie je dokonalá a môže robiť chyby. Aplikácie sa môžu stretnúť s chybami alebo neočakávanými situáciami, ktoré si vyžadujú zásah alebo opravu človekom. Ako riešite chyby? V poslednej časti tejto lekcie sa budeme venovať tomu, ako sa systémy a aplikácie umelej inteligencie navrhujú s ohľadom na spoluprácu a spätnú väzbu.

### Prístupnosť

Prístupnosť znamená sprístupniť používateľský zážitok používateľom s rôznymi schopnosťami vrátane ľudí so zdravotným postihnutím a zabezpečiť, aby nikto nezostal bokom. Dodržiavaním pravidiel a zásad prístupnosti sa riešenia umelej inteligencie stávajú inkluzívnejšími, použiteľnejšími a užitočnejšími pre všetkých používateľov.

### Príjemnosť

Príjemnosť znamená, že používanie aplikácie je potešením. Príťažlivý používateľský zážitok môže používateľa pozitívne ovplyvniť, motivovať ho k návratu do aplikácie a zvýšiť príjmy firmy.

![obrázok znázorňujúci aspekty UX pri umelej inteligencii](../../../translated_images/sk/uxinai.d5b4ed690f5cefff.webp?WT.mc_id=academic-105485-koreyst)

Nie každú výzvu možno vyriešiť umelou inteligenciou. Umelá inteligencia dopĺňa používateľský zážitok, napríklad automatizáciou manuálnych úloh alebo prispôsobením používateľského zážitku na mieru.

## Navrhovanie aplikácií umelej inteligencie s dôrazom na dôveru a transparentnosť

Dôvera je pri navrhovaní aplikácií umelej inteligencie kľúčová. Vďaka dôvere si používateľ môže byť istý, že aplikácia splní úlohu, bude konzistentne poskytovať výsledky a že tieto výsledky zodpovedajú jeho potrebám. V tejto oblasti hrozí nedôvera aj nadmerná dôvera. Nedôvera vzniká, keď používateľ systému umelej inteligencie dôveruje len málo alebo vôbec; v dôsledku toho môže vašu aplikáciu odmietnuť. Nadmerná dôvera vzniká, keď používateľ preceňuje schopnosti systému umelej inteligencie a dôveruje mu až príliš. Napríklad pri nadmernej dôvere v automatizovaný systém známkovania môže učiteľ prestať kontrolovať niektoré práce a overovať, či systém známkuje správne. Študenti tak môžu dostať nespravodlivé alebo nepresné známky, prípadne prísť o príležitosť získať spätnú väzbu a zlepšiť sa.

Dva spôsoby, ako zabezpečiť, aby dôvera bola ústredným prvkom návrhu, sú vysvetliteľnosť a kontrola.

### Vysvetliteľnosť

Keď umelá inteligencia pomáha pri rozhodnutiach, napríklad pri odovzdávaní poznatkov budúcim generáciám, učitelia a rodičia musia rozumieť tomu, ako sa rozhodnutia umelej inteligencie vytvárajú. To je vysvetliteľnosť – porozumenie tomu, ako aplikácie umelej inteligencie rozhodujú. Navrhovanie s ohľadom na vysvetliteľnosť zahŕňa doplnenie podrobností, ktoré objasňujú, ako umelá inteligencia dospela k výsledku. Používatelia musia vedieť, že výsledok vytvorila umelá inteligencia, nie človek. Namiesto „Začnite sa teraz rozprávať so svojím lektorom“ napríklad povedzte „Využite lektora s umelou inteligenciou, ktorý sa prispôsobí vašim potrebám a pomôže vám učiť sa vlastným tempom.“

![úvodná stránka aplikácie s jasnou ukážkou vysvetliteľnosti v aplikáciách umelej inteligencie](../../../translated_images/sk/explanability-in-ai.134426a96b498fbf.webp?WT.mc_id=academic-105485-koreyst)

Ďalším príkladom je spôsob, akým umelá inteligencia využíva údaje používateľov a osobné údaje. Napríklad používateľ s profilom študenta môže mať obmedzenia vyplývajúce z tohto profilu. Umelá inteligencia mu nemusí prezradiť odpovede na otázky, ale môže ho nasmerovať k premýšľaniu o tom, ako problém vyriešiť.

![umelá inteligencia odpovedá na otázky na základe profilu používateľa](../../../translated_images/sk/solving-questions.b7dea1604de0cbd2.webp?WT.mc_id=academic-105485-koreyst)

Posledným dôležitým prvkom vysvetliteľnosti je zjednodušenie vysvetlení. Študenti a učitelia nemusia byť odborníkmi na umelú inteligenciu, preto by vysvetlenia toho, čo aplikácia dokáže alebo nedokáže, mali byť jednoduché a ľahko pochopiteľné.

![zjednodušené vysvetlenia možností umelej inteligencie](../../../translated_images/sk/simplified-explanations.4679508a406c3621.webp?WT.mc_id=academic-105485-koreyst)

### Kontrola

Generatívna umelá inteligencia umožňuje spoluprácu medzi umelou inteligenciou a používateľom. Používateľ môže napríklad upravovať výzvy a dosahovať tak rôzne výsledky. Po vygenerovaní výstupu by navyše používatelia mali mať možnosť upraviť ho, aby mali pocit kontroly. Napríklad pri používaní služby Microsoft Copilot (predtým Bing Chat)môžete prispôsobiť výzvu podľa formátu, tónu a dĺžky. Výstup môžete tiež doplniť o zmeny a upraviť ho, ako je znázornené nižšie:

![výsledky vyhľadávania Bing s možnosťami úpravy výzvy a výstupu](../../../translated_images/sk/bing1.293ae8527dbe2789.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

Ďalšou funkciou služby Microsoft Copilot, ktorá používateľovi umožňuje ovládať aplikáciu, je možnosť povoliť alebo zakázať používanie údajov umelou inteligenciou. V školskej aplikácii môže študent chcieť pri opakovaní učiva využívať svoje poznámky aj materiály od učiteľov.

![výsledky vyhľadávania Bing s možnosťami úpravy výzvy a výstupu](../../../translated_images/sk/bing2.309f4845528a88c2.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

> Pri navrhovaní aplikácií umelej inteligencie je dôležité postupovať zámerne, aby používatelia systému príliš nedôverovali a nevytvárali si nerealistické očakávania o jeho schopnostiach. Jedným zo spôsobov je vytvoriť určitú bariéru medzi výzvami a výsledkami. Používateľovi tým pripomenieme, že ide o umelú inteligenciu, nie o človeka

## Navrhovanie aplikácií umelej inteligencie s dôrazom na spoluprácu a spätnú väzbu

Ako už bolo spomenuté, generatívna umelá inteligencia umožňuje spoluprácu medzi používateľom a umelou inteligenciou. Väčšina interakcií spočíva v tom, že používateľ zadá výzvu a umelá inteligencia vygeneruje výstup. Čo ak je výstup nesprávny? Ako aplikácia rieši prípadné chyby? Obviňuje umelá inteligencia používateľa, alebo si nájde čas na vysvetlenie chyby?

Aplikácie umelej inteligencie by mali byť navrhnuté tak, aby prijímali aj poskytovali spätnú väzbu. Pomáha to nielen zlepšovať systém umelej inteligencie, ale aj budovať dôveru používateľov. Súčasťou návrhu by mal byť cyklus spätnej väzby; príkladom môže byť jednoduché označenie výstupu palcom nahor alebo nadol.

Ďalším spôsobom riešenia tejto situácie je jasne komunikovať možnosti a obmedzenia systému. Ak používateľ požiada o niečo, čo presahuje možnosti umelej inteligencie, mala by existovať možnosť, ako takúto chybu ošetriť, ako je znázornené nižšie.

![poskytovanie spätnej väzby a riešenie chýb](../../../translated_images/sk/feedback-loops.7955c134429a9466.webp?WT.mc_id=academic-105485-koreyst)

Systémové chyby sú v aplikáciách bežné. Používateľ môže potrebovať pomoc s informáciami mimo rozsahu umelej inteligencie alebo aplikácia môže obmedzovať počet otázok či/tém, pre ktoré môže používateľ vytvárať súhrny. Napríklad aplikácia umelej inteligencie trénovaná na údajoch z obmedzeného počtu oblastí, napríklad z dejepisu a matematiky, nemusí vedieť odpovedať na otázky z geografie. Tomu sa dá predísť tak, že systém umelej inteligencie odpovie napríklad: „Ľutujeme, náš produkt bol trénovaný na údajoch z týchto oblastí: ...... Na vašu otázku nedokážem odpovedať.“

Aplikácie umelej inteligencie nie sú dokonalé, a preto sa v nich môžu vyskytnúť chyby. Pri navrhovaní aplikácií by ste mali vytvoriť priestor na spätnú väzbu od používateľov a zabezpečiť riešenie chýb jednoduchým a ľahko vysvetliteľným spôsobom.

## Zadanie

Zvážte, či do niektorej z aplikácií umelej inteligencie, ktoré ste doteraz vytvorili, nezavediete tieto kroky:

- **Príjemnosť:** Zvážte, ako môžete aplikáciu spríjemniť. Pridávate všade vysvetlenia? Podporujete používateľa v objavovaní? Ako formulujete chybové hlásenia?

- **Použiteľnosť:** Vytvorte webovú aplikáciu. Zabezpečte, aby sa v nej dalo pohybovať pomocou myši aj klávesnice.

- **Dôvera a transparentnosť:** Nedôverujte umelej inteligencii a jej výstupu úplne. Zvážte, ako by ste do procesu zapojili človeka, ktorý by výstup overil. Zvážte a zaveďte aj ďalšie spôsoby budovania dôvery a transparentnosti.

- **Kontrola:** Umožnite používateľovi kontrolovať údaje, ktoré poskytuje aplikácii. V aplikácii umelej inteligencie zaveďte možnosť povoliť alebo zakázať zhromažďovanie údajov.

<!-- ## [Post-lecture quiz](../../../12-designing-ux-for-ai-applications/quiz-url) -->

## Pokračujte v učení!

Po absolvovaní tejto lekcie si pozrite našu kolekciu [vzdelávacích materiálov o generatívnej umelej inteligencii](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a ďalej rozširujte svoje vedomosti o generatívnej umelej inteligencii!

Prejdite na 13. lekciu, v ktorej sa pozrieme na to, ako [zabezpečovať aplikácie umelej inteligencie](../13-securing-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->