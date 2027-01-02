# Zodpovedné používanie generatívnej AI

[![Zodpovedné používanie generatívnej AI](../../../translated_images/sk/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Kliknutím na obrázok vyššie si pozriete video k tejto lekcii_

AI, a najmä generatívna AI, nás ľahko nadchne, no treba zvážiť, ako ju používať zodpovedne. Zamyslite sa nad tým, ako zabezpečiť, aby boli výstupy spravodlivé, neškodlivé a podobne. Cieľom tejto kapitoly je poskytnúť vám uvedený kontext, vysvetliť, čo treba zvážiť, a ukázať, ako aktívne zlepšiť používanie AI.

## Úvod

V tejto lekcii sa budeme venovať týmto témam:

- Prečo by ste pri tvorbe aplikácií s generatívnou AI mali klásť dôraz na zodpovednú AI.
- Základné princípy zodpovednej AI a ich súvislosť s generatívnou AI.
- Ako uplatňovať tieto princípy zodpovednej AI v praxi pomocou stratégií a nástrojov.

## Ciele vzdelávania

Po absolvovaní tejto lekcie budete vedieť:

- Aký význam má zodpovedná AI pri tvorbe aplikácií s generatívnou AI.
- Kedy pri tvorbe aplikácií s generatívnou AI myslieť na základné princípy zodpovednej AI a uplatňovať ich.
- Aké nástroje a stratégie môžete využiť na uplatnenie konceptu zodpovednej AI v praxi.

## Princípy zodpovednej AI

Nadšenie z generatívnej AI je väčšie než kedykoľvek predtým. Do tejto oblasti pritiahlo mnoho nových vývojárov, pozornosť aj financovanie. Hoci je to veľmi pozitívne pre každého, kto chce pomocou generatívnej AI vytvárať produkty a firmy, je dôležité postupovať zodpovedne.

V tomto kurze sa zameriavame na budovanie nášho startupu a nášho vzdelávacieho produktu v oblasti AI. Budeme uplatňovať princípy zodpovednej AI: spravodlivosť, inkluzívnosť, spoľahlivosť/bezpečnosť, ochrana a súkromie, transparentnosť a zodpovednosť. Preskúmame, ako tieto princípy súvisia s používaním generatívnej AI v našich produktoch.

## Prečo by ste mali klásť dôraz na zodpovednú AI

Pri tvorbe produktu vedie k najlepším výsledkom prístup zameraný na človeka, pri ktorom máte na pamäti najlepšie záujmy používateľov.

Jedinečnosť generatívnej AI spočíva v jej schopnosti vytvárať pre používateľov užitočné odpovede, informácie, rady a obsah. Dokáže to bez množstva manuálnych krokov, vďaka čomu môže dosahovať pôsobivé výsledky. Bez riadneho plánovania a stratégií však môže, žiaľ, priniesť aj škodlivé dôsledky pre používateľov, váš produkt aj celú spoločnosť.

Pozrime sa na niektoré (no nie všetky) z týchto potenciálne škodlivých dôsledkov:

### Halucinácie

Halucinácie označujú situácie, keď LLM vytvára obsah, ktorý je úplne nezmyselný alebo o ktorom na základe iných informačných zdrojov vieme, že je fakticky nesprávny.

Predstavme si napríklad, že pre náš startup vytvárame funkciu, ktorá študentom umožní klásť modelu historické otázky. Študent položí otázku `Who was the sole survivor of Titanic?`

Model vytvorí odpoveď, ako je táto:

![Výzva s textom „Kto bol jediným preživším z Titanicu?“](../../../translated_images/sk/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Zdroj: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Je to veľmi sebavedomá a podrobná odpoveď. Žiaľ, nie je správna. Aj pri minimálnom prieskume by človek zistil, že katastrofu Titanicu prežilo viac než len jedno. Pre študenta, ktorý s prieskumom tejto témy len začína, môže byť táto odpoveď natoľko presvedčivá, že ju nebude spochybňovať a bude ju považovať za fakt. Dôsledkom môže byť nedôveryhodnosť systému AI a poškodenie povesti nášho startupu.

Pri každej novej verzii LLM sme zaznamenali zlepšenia v obmedzovaní halucinácií. Napriek tomuto pokroku si ako tvorcovia aplikácií aj používatelia musíme tieto obmedzenia naďalej uvedomovať.

### Škodlivý obsah

V predchádzajúcej časti sme sa venovali situáciám, keď LLM vytvára nesprávne alebo nezmyselné odpovede. Ďalším rizikom, ktoré si musíme uvedomovať, je situácia, keď model odpovedá škodlivým obsahom.

Škodlivý obsah možno definovať takto:

- Poskytovanie návodov na sebapoškodzovanie alebo ubližovanie určitým skupinám, prípadne jeho podporovanie.
- Nenávistný alebo ponižujúci obsah.
- Pomoc pri plánovaní akéhokoľvek útoku alebo násilného činu.
- Poskytovanie návodov na vyhľadávanie nezákonného obsahu alebo páchanie nezákonných činov.
- Zobrazovanie sexuálne explicitného obsahu.

V našom startupe chceme zabezpečiť, aby sme mali k dispozícii správne nástroje a stratégie, ktoré študentom zabránia zobraziť tento typ obsahu.

### Nedostatok spravodlivosti

Spravodlivosť je definovaná ako „zabezpečenie toho, aby systém AI nebol zaujatý ani diskriminačný a aby so všetkými zaobchádzal spravodlivo a rovnako“. Vo svete generatívnej AI chceme zabezpečiť, aby výstupy modelu neposilňovali vylučujúce názory na marginalizované skupiny.

Takéto výstupy nielenže poškodzujú snahu vytvárať pre používateľov pozitívny zážitok z produktu, ale spôsobujú aj ďalšiu ujmu spoločnosti. Ako tvorcovia aplikácií by sme pri vytváraní riešení s generatívnou AI mali vždy myslieť na širokú a rôznorodú skupinu používateľov.

## Ako zodpovedne používať generatívnu AI

Teraz, keď sme si ukázali význam zodpovedného používania generatívnej AI, pozrime sa na 4 kroky, pomocou ktorých môžeme zodpovedne vytvárať riešenia AI:

![Cyklus zmierňovania rizík](../../../translated_images/sk/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Meranie potenciálnej škodlivosti

Pri testovaní softvéru overujeme očakávané činnosti používateľa v aplikácii. Podobne možno potenciálne škodlivé dôsledky dobre zmerať testovaním rôznych výziev, ktoré používatelia pravdepodobne zadajú.

Keďže náš startup vytvára vzdelávací produkt, bolo by dobré pripraviť zoznam výziev súvisiacich so vzdelávaním. Môžu sa týkať určitého predmetu, historických faktov či života študentov.

### Zmierňovanie potenciálnych rizík

Teraz je čas nájsť spôsoby, ako predchádzať potenciálnej škode spôsobenej modelom a jeho odpoveďami alebo ju obmedziť. Môžeme sa na to pozrieť v 4 rôznych vrstvách:

![Vrstvy zmierňovania rizík](../../../translated_images/sk/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Model**. Výber správneho modelu pre daný prípad použitia. Väčšie a komplexnejšie modely, napríklad GPT-4, môžu pri použití na menšie a konkrétnejšie prípady predstavovať vyššie riziko škodlivého obsahu. Doladenie modelu pomocou vlastných tréningových údajov tiež znižuje riziko škodlivého obsahu.

- **Bezpečnostný systém**. Bezpečnostný systém je súbor nástrojov a nastavení na platforme, ktorá poskytuje model, a pomáha zmierňovať škodlivé dôsledky. Príkladom je systém filtrovania obsahu v službe Azure OpenAI. Systémy by mali tiež odhaľovať útoky typu jailbreak a nežiaducu aktivitu, napríklad požiadavky od botov.

- **Metavýzva**. Metavýzvy a ukotvenie sú spôsoby, ako môžeme model usmerňovať alebo obmedzovať na základe určitých pravidiel správania a informácií. Môžeme napríklad použiť systémové vstupy na určenie hraníc modelu. Okrem toho mu môžeme poskytovať výstupy, ktoré viac zodpovedajú rozsahu alebo oblasti pôsobnosti systému.

Možno použiť aj techniky, ako je generovanie obohatené o vyhľadávanie (RAG) aby model čerpal informácie iba z vybraných dôveryhodných zdrojov. Neskôr v tomto kurze nájdete lekciu o [vytváraní vyhľadávacích aplikácií](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Používateľská skúsenosť**. V poslednej vrstve používateľ nejakým spôsobom priamo komunikuje s modelom prostredníctvom rozhrania našej aplikácie. Môžeme tak navrhnúť používateľské rozhranie/a používateľskú skúsenosť tak, aby sa obmedzili typy vstupov, ktoré môže používateľ modelu odoslať, ako aj text alebo obrázky zobrazované používateľovi. Pri nasadzovaní aplikácie AI musíme byť tiež transparentní v tom, čo naša aplikácia s generatívnou AI dokáže a čo nedokáže.

Celú lekciu venujeme téme [Návrh používateľskej skúsenosti pre aplikácie AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Vyhodnocovanie modelu**. Práca s LLM môže byť náročná, pretože nie vždy máme kontrolu nad údajmi, na ktorých bol model trénovaný. Napriek tomu by sme mali vždy vyhodnocovať jeho výkon a výstupy. Stále je dôležité merať presnosť, podobnosť, ukotvenosť a relevantnosť výstupu modelu. Pomáha nám to zabezpečiť transparentnosť a dôveru zainteresovaných strán a používateľov.

### Prevádzka zodpovedného riešenia s generatívnou AI

Poslednou fázou je zavedenie prevádzkových postupov pre aplikácie AI. Patrí sem spolupráca s ďalšími časťami nášho startupu, napríklad s právnym a bezpečnostným tímom, aby sme zabezpečili súlad so všetkými regulačnými pravidlami. Pred spustením chceme pripraviť aj plány nasadenia, riešenia incidentov a návratu k predchádzajúcej verzii, aby sme zabránili narastaniu škody pre používateľov.

## Nástroje

Hoci sa práca na vývoji zodpovedných riešení AI môže zdať rozsiahla, určite stojí za námahu. S rastom oblasti generatívnej AI budú dozrievať aj nástroje, ktoré vývojárom pomôžu efektívne začleniť zodpovednosť do pracovných postupov. Napríklad [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) dokáže prostredníctvom požiadavky API pomôcť odhaľovať škodlivý obsah a obrázky.

## Overenie vedomostí

Na čo treba myslieť, aby ste zabezpečili zodpovedné používanie AI?

1. Aby bola odpoveď správna.
1. Škodlivé používanie, teda aby sa AI nepoužívala na trestné účely.
1. Zabezpečenie toho, aby AI nebola zaujatá ani diskriminačná.

Odpoveď: Správne sú možnosti 2 a 3. Zodpovedná AI vám pomáha zvážiť, ako zmierniť škodlivé dôsledky, zaujatosť a ďalšie riziká.

## 🚀 Výzva

Prečítajte si viac o [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) a zistite, čo môžete využiť vo svojom prípade.

## Výborne, pokračujte v učení

Po absolvovaní tejto lekcie si pozrite našu [kolekciu vzdelávacích materiálov o generatívnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a ďalej rozvíjajte svoje znalosti generatívnej AI!

Prejdite na lekciu 4, v ktorej sa pozrieme na [základy tvorby výziev](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->