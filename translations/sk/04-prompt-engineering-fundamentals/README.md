# Základy prompt engineeringu

[![Základy prompt engineeringu](../../../translated_images/sk/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Úvod
Tento modul sa venuje základným konceptom a technikám tvorby účinných promptov pre generatívne modely AI. Dôležité je aj to, ako napíšete prompt pre LLM. Starostlivo vytvorený prompt môže priniesť kvalitnejšiu odpoveď. Čo však presne znamenajú pojmy ako _prompt_ a _prompt engineering_ ? A ako môžem zlepšiť vstupný _prompt_ , ktorý posielam LLM? Na tieto otázky sa pokúsime odpovedať v tejto a nasledujúcej kapitole.

_Generatívna AI_ dokáže vytvárať nový obsah (napríklad text, obrázky, zvuk, kód atď.) ako odpoveď na požiadavky používateľov. Dosahuje to pomocou _veľkých jazykových modelov_ ako je GPT od OpenAI, („Generative Pre-trained Transformer“) ktoré sú trénované na používanie prirodzeného jazyka a kódu.

Používatelia môžu s týmito modelmi teraz pracovať pomocou známych spôsobov, ako je chat, bez potreby technických znalostí či školenia. Modely fungujú na základe _promptov_ – používatelia odošlú textový vstup, (prompt,) a dostanú odpoveď umelej inteligencie, (výstup). Potom môžu s AI chatovať v opakovaných viacnásobných konverzáciách a dolaďovať prompt, kým odpoveď nesplní ich očakávania.

„Prompty“ sa teraz stávajú hlavným _programovacím rozhraním_ aplikácií generatívnej AI: hovoria modelom, čo majú robiť, a ovplyvňujú kvalitu výsledných odpovedí. „Prompt engineering“ je rýchlo sa rozvíjajúca oblasť, ktorá sa zameriava na _návrh a optimalizáciu_ promptov, aby sa vo veľkom rozsahu dosahovali konzistentné a kvalitné odpovede.

## Ciele vzdelávania

V tejto lekcii sa dozvieme, čo je prompt engineering, prečo je dôležitý a ako môžeme vytvárať účinnejšie prompty pre konkrétny model a cieľ aplikácie. Oboznámime sa so základnými konceptmi a osvedčenými postupmi prompt engineeringu a spoznáme interaktívne prostredie „sandbox“ v Jupyter Notebooks, kde si tieto koncepty ukážeme na praktických príkladoch.

Na konci tejto lekcie budeme vedieť:

1. Vysvetliť, čo je prompt engineering a prečo je dôležitý.
2. Opísať súčasti promptu a spôsob ich použitia.
3. Osvojiť si osvedčené postupy a techniky prompt engineeringu.
4. Použiť osvojené techniky na praktických príkladoch pomocou koncového bodu OpenAI.

## Kľúčové pojmy

Prompt engineering: prax navrhovania a dolaďovania vstupov, ktoré vedú modely AI k vytváraniu požadovaných výstupov.
Tokenizácia: proces rozdelenia textu na menšie jednotky, nazývané tokeny, ktorým model dokáže porozumieť a ktoré dokáže spracovať.
LLM doladené pomocou inštrukcií: veľké jazykové modely (LLM,) ktoré boli dodatočne doladené pomocou konkrétnych inštrukcií s cieľom zvýšiť presnosť a relevantnosť odpovedí.

## Praktické prostredie

Prompt engineering je v súčasnosti skôr umenie než veda. Najlepšie si v ňom zlepšíme intuíciu tak, že budeme _viac precvičovať_ a osvojíme si prístup pokus–omyl, ktorý spája odborné znalosti danej oblasti s odporúčanými technikami a optimalizáciou pre konkrétny model.

Jupyter Notebook, ktorý je súčasťou tejto lekcie, poskytuje _praktické_ prostredie, v ktorom si môžete priebežne vyskúšať to, čo sa naučíte, alebo to využiť pri kódovacej úlohe na konci. Na vykonávanie cvičení budete potrebovať:

1. **Kľúč rozhrania API Azure OpenAI** – koncový bod služby pre nasadený LLM.
2. **Python runtime** – v ktorom možno spustiť Notebook.
3. **Lokálne premenné prostredia** - _vykonajte teraz kroky [NASTAVENIA](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) a pripravte sa_.

Notebook obsahuje _úvodné_ cvičenia, no odporúčame vám doplniť vlastné sekcie _Markdown_ (s opisom) a _kódu_ (s požiadavkami v promptoch,) aby ste vyskúšali ďalšie príklady či nápady a rozvíjali svoju intuíciu pre návrh promptov.

## Ilustrovaný sprievodca

Chcete si pred začiatkom urobiť celkový obraz o obsahu tejto lekcie? Pozrite si tohto ilustrovaného sprievodcu, ktorý vám priblíži hlavné témy a kľúčové poznatky, nad ktorými sa môžete pri každej z nich zamyslieť. Plán lekcie vás prevedie od pochopenia základných konceptov a výziev až po ich riešenie pomocou relevantných techník prompt engineeringu a osvedčených postupov. Upozorňujeme, že časť „Pokročilé techniky“ v tomto sprievodcovi odkazuje na obsah, ktorému sa venuje _nasledujúca_ kapitola tohto učebného programu.

![Ilustrovaný sprievodca prompt engineeringom](../../../translated_images/sk/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Náš startup

Teraz sa pozrime na to, ako _táto téma_ súvisí s poslaním nášho startupu, ktorým je [prinášať inovácie v oblasti vzdelávania pomocou AI](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Chceme vytvárať aplikácie s AI na _personalizované vzdelávanie_ – zamyslime sa teda nad tým, ako by rôzni používatelia našej aplikácie mohli „navrhovať“ prompty:

- **Správcovia** môžu požiadať AI, aby _analyzovala údaje o učebných osnovách a identifikovala nedostatky v pokrytí tém_. AI môže zhrnúť výsledky alebo ich vizualizovať pomocou kódu.
- **Učitelia** môžu požiadať AI, aby _vytvorila plán hodiny pre konkrétnu cieľovú skupinu a tému_. AI môže vytvoriť personalizovaný plán v určenom formáte.
- **Študenti** môžu požiadať AI, aby _im pomáhala s náročným predmetom_. AI teraz môže študentov viesť pomocou lekcií, rád a príkladov prispôsobených ich úrovni.

To je len špička ľadovca. Pozrite si [Prompty pre vzdelávanie](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – knižnicu promptov s otvoreným zdrojovým kódom, ktorú zostavili odborníci na vzdelávanie – a získajte širšiu predstavu o možnostiach! _Skúste niektoré z týchto promptov spustiť v praktickom prostredí alebo v OpenAI Playground a pozrite sa, čo sa stane!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Čo je prompt engineering?

Túto lekciu sme začali definíciou pojmu **prompt engineering** ako procesu _navrhovania a optimalizácie_ textových vstupov (promptov) s cieľom dosahovať konzistentné a kvalitné odpovede (výstupy) pre konkrétny cieľ aplikácie a model. Môžeme to chápať ako proces pozostávajúci z dvoch krokov:

- _návrh_ počiatočného promptu pre konkrétny model a cieľ
- _dolaďovanie_ promptu opakovanými úpravami s cieľom zlepšiť kvalitu odpovede

Ide nevyhnutne o proces pokusov a omylov, ktorý si vyžaduje intuíciu a úsilie používateľa, aby priniesol optimálne výsledky. Prečo je teda dôležitý? Aby sme na túto otázku odpovedali, musíme najprv pochopiť tri pojmy:

- _Tokenizácia_ = ako model „vidí“ prompt
- _Základné LLM_ = ako základný model „spracúva“ prompt
- _LLM doladené pomocou inštrukcií_ = ako teraz model dokáže rozpoznávať „úlohy“

### Tokenizácia

LLM vníma prompty ako _postupnosť tokenov,_ pričom rôzne modely (alebo verzie modelu) môžu ten istý prompt tokenizovať rôznymi spôsobmi. Keďže LLM sa trénujú na tokenoch (a nie na nespracovanom texte,)spôsob tokenizácie promptov priamo ovplyvňuje kvalitu generovanej odpovede.

Ak si chcete vytvoriť predstavu o tom, ako funguje tokenizácia, vyskúšajte nástroje, ako je [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) zobrazený nižšie. Vložte svoj prompt a pozrite sa, ako sa prevedie na tokeny; všímajte si, ako sa spracúvajú medzery a interpunkčné znamienka. Upozorňujeme, že tento príklad používa starší LLM (GPT-3) – pri vyskúšaní s novším modelom sa preto výsledok môže líšiť.

![Tokenizácia](../../../translated_images/sk/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Koncept: základné modely

Po tokenizácii promptu [základný LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) predpovedá, ktorý token môže nasledovať. Počas **predtrénovania**, sa učí vzory z rozsiahlych zbierok textov. Potom tieto vzory využíva na pokračovanie promptu, vždy po jednom tokene, až kým nedosiahne podmienku ukončenia. Toto trénovanie vytvára základ pre ďalšie úlohy, samo osebe však model nenaučí spoľahlivo nasledovať inštrukcie.

Chcete vidieť, ako funguje dopĺňanie na základe promptu? Zadajte vyššie uvedený prompt do [prostredia Microsoft Foundry Playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) s predvolenými nastaveniami. Systém je nastavený tak, aby považoval prompty za žiadosti o informácie, takže by ste mali dostať výstup zodpovedajúci tomuto kontextu.

Čo ak však používateľ chcel niečo konkrétne, čo spĺňa určité kritériá alebo cieľ úlohy? Vtedy prichádzajú na rad _LLM doladené pomocou_ inštrukcií.

![Dokončenie chatu základným LLM](../../../translated_images/sk/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Koncept: LLM doladené pomocou inštrukcií

Model [LLM doladený pomocou inštrukcií](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) vychádza zo základného modelu a ďalej sa trénuje na príkladoch inštrukcií a užitočných odpovedí. Tento krok, nazývaný **doladenie pod dohľadom,**, pomáha modelu naučiť sa odpovedať na požiadavku, namiesto toho, aby iba pokračoval v texte.

Pri ďalšom trénovaní možno použiť aj **posilňovacie učenie na základe spätnej väzby od ľudí ((RLHF),)**, pri ktorom sa na usmernenie modelu k užitočnejším odpovediam využívajú porovnania odpovedí ľuďmi. Tieto kroky trénovania zlepšujú schopnosť nasledovať inštrukcie, nezaručujú však správnosť každej odpovede.

Vyskúšajme si to – vráťte sa k vyššie uvedenému promptu, ale teraz zmeňte _systémovú správu_ a do kontextu zadajte nasledujúcu inštrukciu:

> _Zhrň poskytnutý obsah pre žiaka druhého ročníka. Výsledok obmedz na jeden odsek s 3 až 5 odrážkami.._

Vidíte, ako je teraz výsledok prispôsobený požadovanému cieľu a formátu? Učiteľ môže túto odpoveď rovno použiť na snímkach pre danú triedu.

![Dokončenie chatu s LLM doladeným pomocou inštrukcií](../../../translated_images/sk/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Prečo potrebujeme prompt engineering?

Teraz, keď vieme, ako LLM spracúvajú prompty, porozprávajme sa o tom, _prečo_ potrebujeme prompt engineering. Odpoveď spočíva v tom, že súčasné LLM prinášajú viaceré výzvy, pre ktoré je dosahovanie _spoľahlivých a konzistentných výstupov_ bez úsilia pri tvorbe a optimalizácii promptov náročnejšie. Napríklad:

1. **Odpovede modelov sú stochastické.** Ten istý _prompt_ pravdepodobne vytvorí rôzne odpovede v rôznych modeloch alebo verziách modelu. Dokonca môže priniesť odlišné výsledky aj v _tom istom modeli_ v rôznych časoch. _Techniky prompt engineeringu nám môžu pomôcť minimalizovať tieto odchýlky tým, že poskytnú lepšie ochranné mantinely._.

1. **Modely si môžu odpovede vymýšľať.** Modely sa predtrénujú na _rozsiahlych, no konečných_ súboroch údajov, čo znamená, že nemajú vedomosti o konceptoch mimo rozsahu trénovania. V dôsledku toho môžu vytvárať nepresné, vymyslené alebo priamo protirečivé výstupy. _Techniky prompt engineeringu pomáhajú používateľom takéto vymyslené odpovede rozpoznať a obmedziť, napríklad tým, že požiadajú AI o citácie alebo zdôvodnenie._.

1. **Schopnosti modelov sa líšia.** Novšie modely alebo generácie modelov ponúkajú rozšírené schopnosti, prinášajú však aj jedinečné zvláštnosti a kompromisy v oblasti nákladov a zložitosti. _Prompt engineering nám môže pomôcť vytvoriť osvedčené postupy a pracovné procesy, ktoré abstrahujú rozdiely a škálovateľným, bezproblémovým spôsobom sa prispôsobujú požiadavkám konkrétnych modelov._.

Pozrime sa, ako to funguje, v OpenAI Playground alebo Azure OpenAI Playground:

- Použite rovnaký prompt v rôznych nasadeniach LLM (napríklad OpenAI, Azure OpenAI, Hugging Face) – všimli ste si rozdiely?
- Použite rovnaký prompt opakovane v tom istom _istom_ nasadení LLM (napríklad v Azure OpenAI Playground) – v čom sa tieto rozdiely líšili?

### Príklad vymyslených odpovedí

V tomto kurze používame pojem **"vymyslená odpoveď"** na označenie javu, pri ktorom LLM niekedy generujú fakticky nesprávne informácie v dôsledku obmedzení pri trénovaní alebo iných limitov. Možno ste sa stretli aj s označením _"halucinácie,"_ ktoré sa používa v populárnych článkoch alebo odborných prácach. Dôrazne však odporúčame používať pojem _"vymyslená odpoveď,"_ aby sme správanie stroja neprirovnávali k ľudským vlastnostiam. Pomáha to tiež dodržiavať [zásady zodpovednej AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) pri používaní terminológie a odstraňovať výrazy, ktoré sa v niektorých kontextoch môžu považovať za urážlivé alebo nevhodné.

Chcete zistiť, ako vznikajú vymyslené odpovede? Vymyslite prompt, ktorý inštruuje AI vytvoriť obsah o neexistujúcej téme, (aby sa zabezpečilo, že sa nenachádza v trénovacích údajoch). Vyskúšal som napríklad tento prompt:

> **Prompt:** vytvor plán hodiny o Marťanskej vojne v roku 2076.

Vyhľadávanie na webe ukázalo, že existujú fiktívne príbehy (napríklad v televíznych seriáloch alebo knihách) o vojnách na Marse, ale žiadne sa netýkali roku 2076. Zdravý rozum nám tiež hovorí, že rok 2076 je _v budúcnosti,_ a preto ho nemožno spájať so skutočnou udalosťou.

Čo sa teda stane, keď tento prompt spustíme v rôznych LLM od rôznych poskytovateľov?

> **Odpoveď 1**: OpenAI Playground (GPT-35)

![Odpoveď 1](../../../translated_images/sk/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Odpoveď 2**: Azure OpenAI Playground (GPT-35)

![Odpoveď 2](../../../translated_images/sk/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Odpoveď 3**: : Hugging Face Chat Playground (LLama-2)

![Odpoveď 3](../../../translated_images/sk/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Podľa očakávania každý model (alebo verzia modelu) vytvorí mierne odlišnú odpoveď v dôsledku stochastického správania a rozdielov v schopnostiach modelov. Jeden model napríklad mieri na žiakov ôsmeho ročníka, zatiaľ čo druhý predpokladá, že ide o stredoškoláka. Všetky tri modely však vytvorili odpovede, ktoré by mohli neinformovaného používateľa presvedčiť, že daná udalosť bola skutočná.

Techniky prompt engineeringu, ako sú _meta-prompty_ a _nastavenie teploty,_ môžu do istej miery obmedziť vymýšľanie odpovedí modelmi. Nové prístupy k prompt engineeringu _architektúry_ tiež plynulo začleňujú do toku promptov nové nástroje a techniky, ktoré zmierňujú alebo obmedzujú niektoré z týchto javov.

## Prípadová štúdia: GitHub Copilot

Na záver tejto časti sa pozrime na to, ako sa prompt engineering používa v praktických riešeniach, a to na jednej prípadovej štúdii: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot je váš „AI programátorský partner“ – prevádza textové výzvy na návrhy kódu a je integrovaný do vášho vývojového prostredia (napr. Visual Studio Code) pre bezproblémové používateľské prostredie. Ako je zdokumentované v sérii blogových príspevkov nižšie, najstaršia verzia vychádzala z modelu OpenAI Codex – inžinieri si pritom rýchlo uvedomili, že na zlepšenie kvality kódu je potrebné model doladiť a vyvinúť lepšie techniky tvorby výziev. V júli predstavili [vylepšený model umelej inteligencie, ktorý prekonáva Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) a poskytuje ešte rýchlejšie návrhy.

Prečítajte si príspevky v danom poradí a sledujte ich cestu učenia.

- **máj 2023** | [GitHub Copilot čoraz lepšie rozumie vášmu kódu](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **máj 2023** | [V zákulisí GitHubu: práca s LLM, ktoré poháňajú GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **jún 2023** | [Ako písať lepšie výzvy pre GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **júl 2023** | [.. GitHub Copilot prekonáva Codex vďaka vylepšenému modelu umelej inteligencie](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **júl 2023** | [Sprievodca tvorbou výziev a LLM pre vývojárov](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **september 2023** | [Ako vytvoriť podnikovú aplikáciu s LLM: ponaučenia z GitHub Copilotu](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Môžete si tiež prečítať ich [technický blog](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) a nájsť ďalšie príspevky, ako je [tento](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) ktorý ukazuje, ako sa tieto modely a techniky _používajú_ pri tvorbe aplikácií pre reálny svet.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Tvorba výziev

Už vieme, prečo je tvorba výziev dôležitá – teraz sa pozrime na to, ako sa výzvy _konštruujú_ aby sme mohli vyhodnotiť rôzne techniky na efektívnejší návrh výziev.

### Základná výzva

Začnime základnou výzvou: textovým vstupom odoslaným modelu bez ďalšieho kontextu. Tu je príklad – keď službe OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) odošleme prvých niekoľko slov štátnej hymny USA, okamžite _doplní_ odpoveď o niekoľko nasledujúcich veršov, čím ilustruje základné správanie pri predikcii.

| Výzva (Vstup)     | Dokončenie (Výstup)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Ach, povedz, či vidíš | Zdá sa, že začínate text hymny „The Star-Spangled Banner“, štátnej hymny Spojených štátov. Celý text znie ... |

### Zložitá výzva

Teraz do tejto základnej výzvy pridajme kontext a pokyny. Služba [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) nám umožňuje zostaviť zložitú výzvu ako súbor _správ_ obsahujúcich:

- dvojice vstupov/a výstupov, ktoré predstavujú _používateľský_ vstup a _asistentovu_ odpoveď.
- Systémovú správu, ktorá určuje kontext správania alebo osobnosť asistenta.

Požiadavka má teraz podobu uvedenú nižšie, v ktorej _tokenizácia_ účinne zachytáva relevantné informácie z kontextu a konverzácie. Zmena systémového kontextu tak môže mať na kvalitu dokončení rovnako veľký vplyv ako používateľské vstupy.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Výzva s pokynmi

V predchádzajúcich príkladoch bola používateľská výzva jednoduchým textovým dotazom, ktorý možno chápať ako žiadosť o informácie. Pomocou _pokynových_ výziev môžeme týmto textom podrobnejšie určiť úlohu a poskytnúť umelej inteligencii lepšie usmernenie. Tu je príklad:

| Výzva (Vstup)                                                                                                                                                                                                                         | Dokončenie (Výstup)                                                                                                        | Typ pokynu    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Napíš opis občianskej vojny                                                                                                                                                                                                   | _vrátil jednoduchý odsek_                                                                                              | Jednoduchý              |
| Napíš opis občianskej vojny. Uveď dôležité dátumy a udalosti a opíš ich význam                                                                                                                                     | _vrátil odsek, za ktorým nasledoval zoznam dôležitých dátumov udalostí s opismi_                                             | Zložitý             |
| Opíš občiansku vojnu v jednom odseku. Uveď 3 odrážky s dôležitými dátumami a ich významom. Uveď ďalšie 3 odrážky s významnými historickými osobnosťami a ich prínosom. Vráť výstup vo forme súboru JSON | _vracia podrobnejšie informácie v textovom poli vo formáte JSON, ktorý môžete skopírovať do súboru a podľa potreby overiť_ | Zložitý. Formátovaný. |

## Hlavný obsah

V predchádzajúcich príkladoch bola výzva stále pomerne otvorená a LLM mohol rozhodnúť, ktorá časť jeho predtrénovaných údajov je relevantná. Pri návrhovom vzore _hlavného obsahu_ sa vstupný text rozdeľuje na dve časti:

- pokyn (s činnosťou)
- relevantný obsah (ovplyvňujúci činnosť)

Tu je príklad, v ktorom pokynom je „zhrň toto do 2 viet“.

| Výzva (Vstup)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Dokončenie (Výstup)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter je piata planéta od Slnka a najväčšia planéta Slnečnej sústavy. Je to plynný obor s hmotnosťou tisíciny hmotnosti Slnka, no dvaapolnásobnou hmotnosťou všetkých ostatných planét Slnečnej sústavy dohromady. Jupiter je jedným z najjasnejších objektov viditeľných voľným okom na nočnej oblohe a staroveké civilizácie ho poznali už pred začiatkom zaznamenávania dejín. Je pomenovaný po rímskom bohu Jupiterovi.[19] Pri pohľade zo Zeme môže byť Jupiter natoľko jasný, že jeho odrazené svetlo vrhá viditeľné tiene,[20] a v priemere je po Mesiaci a Venuši tretím najjasnejším prírodným objektom na nočnej oblohe. <br/> **Zhrň to do 2 krátkych viet** | Jupiter, piata planéta od Slnka, je najväčšou planétou Slnečnej sústavy a je známy ako jeden z najjasnejších objektov na nočnej oblohe. Je pomenovaný po rímskom bohovi Jupiterovi a je to plynný obor s hmotnosťou dvaapolkrát väčšou než hmotnosť všetkých ostatných planét Slnečnej sústavy dohromady. |

Segment hlavného obsahu možno využiť rôznymi spôsobmi na tvorbu efektívnejších pokynov:

- **Príklady** – namiesto toho, aby ste modelu výslovne povedali, čo má robiť, ukážte mu príklady a nechajte ho odvodiť vzor.
- **Náznaky** – za pokyn pridajte „náznak“, ktorý pripraví model na dokončenie a nasmeruje ho k relevantnejším odpovediam.
- **Šablóny** – ide o opakovateľné „recepty“ na výzvy s rezervovanými miestami (premenné) ktoré možno prispôsobiť údajmi pre konkrétne prípady použitia.

Pozrime sa, ako to funguje v praxi.

### Používanie príkladov

Pri tomto prístupe použijete hlavný obsah na „nakŕmenie modelu“ príkladmi požadovaného výstupu pre daný pokyn a necháte ho odvodiť vzor výstupu. Podľa počtu poskytnutých príkladov môžeme použiť výzvy bez príkladov, s jedným príkladom, s niekoľkými príkladmi atď.

Výzva teraz pozostáva z troch častí:

- Opis úlohy
- Niekoľko príkladov požadovaného výstupu
- Začiatok nového príkladu (ktorý sa stáva implicitným opisom úlohy)

| Typ učenia | Výzva (Vstup)                                                                                                                                        | Dokončenie (Výstup)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Bez príkladov     | „Slnko svieti“. Prelož do španielčiny                                                                                                            | „El Sol está brillando“.    |
| Jeden príklad      | „Slnko svieti“ => „El Sol está brillando“. <br> „Je chladný a veterný deň“ =>                                                                 | „Es un día frío y ventoso“. |
| Niekoľko príkladov      | Hráč obehne métu => Baseball <br/> Hráč zahral eso => Tenis <br/> Hráč odpálil šestku => Kriket <br/> Hráč zaznamenal smeč => | Basketbal                  |
|               |                                                                                                                                                       |                             |

Všimnite si, že sme museli uviesť výslovný pokyn („Prelož do španielčiny“) pri výzve bez príkladov, no pri príklade s jedným príkladom sa odvodí sám. Príklad s niekoľkými príkladmi ukazuje, ako viac príkladov umožňuje modelom presnejšie odvodzovať bez ďalších pokynov.

### Náznaky vo výzvach

Ďalšou technikou využitia hlavného obsahu je poskytnúť _náznaky_ namiesto príkladov. V tomto prípade model jemne nasmerujeme správnym smerom tým, že _začneme_ úryvkom, ktorý predstavuje požadovaný formát odpovede. Model potom „zachytí náznak“ a pokračuje v rovnakom duchu.

| Počet náznakov | Výzva (Vstup)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Dokončenie (Výstup)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter je piata planéta od Slnka a najväčšia planéta Slnečnej sústavy. Je to plynný obor s hmotnosťou tisíciny hmotnosti Slnka, no dvaapolnásobnou hmotnosťou všetkých ostatných planét Slnečnej sústavy dohromady. Jupiter je jedným z najjasnejších objektov viditeľných voľným okom na nočnej oblohe a staroveké civilizácie ho poznali už pred začiatkom zaznamenávania dejín. <br/>**Zhrň to**                                       | Jupiter je najväčšia planéta našej Slnečnej sústavy a piata od Slnka. Je to plynný obor s hmotnosťou 1/tisíciny hmotnosti Slnka, no je ťažší než všetky ostatné planéty dohromady. Staroveké civilizácie poznali Jupiter už dávno a na nočnej oblohe ho možno ľahko vidieť.. |
| 1              | Jupiter je piata planéta od Slnka a najväčšia planéta Slnečnej sústavy. Je to plynný obor s hmotnosťou tisíciny hmotnosti Slnka, no dvaapolnásobnou hmotnosťou všetkých ostatných planét Slnečnej sústavy dohromady. Jupiter je jedným z najjasnejších objektov viditeľných voľným okom na nočnej oblohe a staroveké civilizácie ho poznali už pred začiatkom zaznamenávania dejín. <br/>**Zhrň to** <br/> Zistili sme, že Jupiter | je piata planéta od Slnka a najväčšia planéta Slnečnej sústavy. Je to plynný obor s hmotnosťou tisíciny hmotnosti Slnka, no dvaapolnásobnou hmotnosťou všetkých ostatných planét dohromady. Je ľahko viditeľný voľným okom a ľudia ho poznajú už od staroveku.                        |
| 2              | Jupiter je piata planéta od Slnka a najväčšia planéta Slnečnej sústavy. Je to plynný obor s hmotnosťou tisíciny hmotnosti Slnka, no dvaapolnásobnou hmotnosťou všetkých ostatných planét Slnečnej sústavy dohromady. Jupiter je jedným z najjasnejších objektov viditeľných voľným okom na nočnej oblohe a staroveké civilizácie ho poznali už pred začiatkom zaznamenávania dejín. <br/>**Zhrň to** <br/> 3 hlavné zistenia:         | 1. Jupiter je piata planéta od Slnka a najväčšia planéta Slnečnej sústavy. <br/> 2. Je to plynný obor s hmotnosťou tisíciny hmotnosti Slnka...<br/> 3. Jupiter je viditeľný voľným okom už od staroveku ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Šablóny výziev

Šablóna výzvy je _vopred definovaný recept na výzvu_ ktorý možno uložiť a podľa potreby opakovane použiť na zabezpečenie konzistentnejšieho používateľského prostredia vo veľkom meradle. V najjednoduchšej podobe ide o súbor príkladov výziev, ako je [tento príklad od OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) ktorý obsahuje interaktívne časti výzvy (používateľské a systémové správy) aj formát požiadavky riadený cez API, aby sa dal opakovane používať.

V zložitejšej podobe, ako je [tento príklad z LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) obsahuje _rezervované miesta_ ktoré možno nahradiť údajmi z rôznych zdrojov (ako sú používateľský vstup, systémový kontext, externé zdroje údajov a podobne,) a tak dynamicky vytvoriť výzvu. Vďaka tomu môžeme vytvoriť knižnicu opakovane použiteľných výziev, ktoré zabezpečujú konzistentné používateľské prostredie **programovo** vo veľkom meradle.

Skutočná hodnota šablón napokon spočíva v možnosti vytvárať a zverejňovať _knižnice výziev_ pre konkrétne aplikačné oblasti, v ktorých je šablóna výzvy _optimalizovaná_ tak, aby zohľadňovala kontext alebo príklady špecifické pre danú aplikáciu a poskytovala relevantnejšie a presnejšie odpovede cieľovej skupine používateľov. Úložisko [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) je skvelým príkladom tohto prístupu: zhromažďuje knižnicu výziev pre oblasť vzdelávania so zameraním na dôležité ciele, ako je plánovanie vyučovacích hodín, tvorba učebných osnov, doučovanie študentov a podobne.

## Podporný obsah

Ak tvorbu výzvy chápeme ako pokyn (na úlohu) a cieľový (hlavný obsah), potom _sekundárny obsah_ predstavuje dodatočný kontext, ktorý poskytujeme na **ovplyvnenie výstupu**. Môže ísť o parametre ladenia, pokyny na formátovanie, taxonómie tém a podobne, ktoré modelu pomáhajú _prispôsobiť_ odpoveď požadovaným cieľom alebo očakávaniam používateľa.

Napríklad: máme katalóg kurzov s rozsiahlymi metadátami (ako sú názov, opis, úroveň, značky metadát, lektor a podobne,) o všetkých kurzoch dostupných v učebných osnovách:

- môžeme zadať pokyn „zhrň katalóg kurzov na jeseň 2023“
- hlavný obsah môžeme použiť na uvedenie niekoľkých príkladov požadovaného výstupu
- sekundárny obsah môžeme použiť na určenie 5 najdôležitejších „značiek“.

Model teraz môže vytvoriť zhrnutie vo formáte podľa uvedených príkladov; ak však má výsledok viacero značiek, môže uprednostniť 5 značiek určených v sekundárnom obsahu.

---

<!--
LESSON TEMPLATE:
Táto lekcia by mala pokrývať základný koncept #1.
Upevnenie konceptu pomocou príkladov a odkazov.

KONCEPT #3:
Techniky promptovania.
Aké sú základné techniky promptovania?
Ilustrujte ich niekoľkými cvičeniami.
-->

## Osvedčené postupy pri tvorbe promptov

Teraz, keď vieme, ako možno prompty _vytvárať_, môžeme začať premýšľať o tom, ako ich _navrhovať_ tak, aby odrážali osvedčené postupy. Môžeme o tom uvažovať v dvoch častiach – mať správne _nastavenie mysle_ a uplatňovať správne _techniky._.

### Nastavenie mysle pri tvorbe promptov

Tvorba promptov je proces založený na metóde pokusov a omylov, preto majte na pamäti tri všeobecné zásady:

1. **Znalosť domény je dôležitá.** Presnosť a relevantnosť odpovede závisia od _domény_ v ktorej daná aplikácia alebo používateľ pôsobí. Uplatnite svoju intuíciu a odborné znalosti z danej oblasti na **prispôsobenie techník** na mieru. Napríklad v systémových promptoch definujte _osobnosti špecifické pre danú doménu_ alebo v používateľských promptoch použite _šablóny špecifické pre danú doménu_ Poskytnite doplnkový obsah, ktorý odráža kontext danej domény, alebo použite _podnety a príklady špecifické pre danú doménu_ ktoré model nasmerujú k známym vzorcom používania.

2. **Znalosť modelu je dôležitá.** Vieme, že modely sú svojou povahou stochastické. Implementácie modelov sa však môžu líšiť aj z hľadiska tréningovej množiny, ktorú používajú (predtrénovaných znalostí)schopností, ktoré poskytujú (napr. prostredníctvom API alebo SDK) a typu obsahu, na ktorý sú optimalizované (napr. kód, obrázky alebo text). Spoznajte silné stránky a obmedzenia používaného modelu a využite tieto znalosti na _uprednostňovanie úloh_ alebo vytváranie _prispôsobených šablón_ optimalizovaných pre možnosti daného modelu.

3. **Na iterácii a validácii záleží.** Modely sa rýchlo vyvíjajú, rovnako ako techniky prompt engineeringu. Ako odborník na danú oblasť môžete mať ďalší kontext alebo kritériá pre _vašu_ konkrétnu aplikáciu, ktoré nemusia platiť pre širšiu komunitu. Pomocou nástrojov a techník prompt engineeringu urýchlite tvorbu promptov a potom výsledky opakovane dolaďujte a overujte s využitím vlastnej intuície a odborných znalostí. Zaznamenávajte svoje poznatky a vytvorte **znalostnú bázu** (napr. knižnice promptov) ktorú môžu ostatní použiť ako nový východiskový bod na rýchlejšie opakovanie v budúcnosti.

## Osvedčené postupy

Pozrime sa teraz na bežné osvedčené postupy, ktoré odporúčajú odborníci z [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) a [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Čo                              | Prečo                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Vyhodnocujte najnovšie modely.       | Nové generácie modelov pravdepodobne prinášajú vylepšené funkcie a vyššiu kvalitu, môžu však byť aj drahšie. Vyhodnoťte ich prínos a potom sa rozhodnite, či na ne prejdete.                                                                                |
| Oddeľujte pokyny a kontext   | Skontrolujte, či váš/poskytovateľ modelu definuje _oddeľovače_ na jasnejšie rozlíšenie pokynov, primárneho a sekundárneho obsahu. Modely tak môžu presnejšie priraďovať váhu jednotlivým tokenom.                                                         |
| Buďte konkrétni a jasní             | Uveďte viac podrobností o požadovanom kontexte, výsledku, dĺžke, formáte, štýle a podobne. Zlepší sa tým kvalita aj konzistentnosť odpovedí. Užitočné postupy zaznamenajte do opakovane použiteľných šablón.                                                          |
| Buďte opisní a používajte príklady      | Modely môžu lepšie reagovať na prístup „ukáž a vysvetli“. Začnite `zero-shot` prístupom, pri ktorom zadáte pokyn (bez príkladov) a potom skúste `few-shot` ako spresnenie uviesť niekoľko príkladov požadovaného výstupu. Používajte analógie. |
| Používajte podnety na naštartovanie dokončovania | Nasmerujte model k požadovanému výsledku tým, že mu poskytnete úvodné slová alebo frázy, ktoré môže použiť ako začiatok odpovede.                                                                                                               |
| Opakujte                       | Niekedy možno budete musieť modelu pokyn zopakovať. Pokyny uveďte pred primárnym obsahom aj po ňom, použite pokyn spolu s podnetom a podobne. Skúšajte a overujte, čo funguje.                                                         |
| Na poradí záleží                     | Poradie, v akom modelu predkladáte informácie, môže ovplyvniť výstup, a to aj vďaka skresleniu v prospech novších informácií, ktoré sa prejavuje aj v učebných príkladoch. Vyskúšajte rôzne možnosti a zistite, ktorá funguje najlepšie.                                                               |
| Dajte modelu „východisko“           | Dajte modelu _záložnú_ odpoveď, ktorú môže poskytnúť, ak z akéhokoľvek dôvodu nedokáže úlohu dokončiť. Zníži sa tak pravdepodobnosť, že model vytvorí nepravdivú alebo vymyslenú odpoveď.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Rovnako ako pri každom osvedčenom postupe majte na pamäti, že _výsledky sa môžu líšiť_ v závislosti od modelu, úlohy a domény. Berte tieto odporúčania ako východiskový bod a skúšaním nájdite to, čo vám najviac vyhovuje. Keďže pribúdajú nové modely a nástroje, priebežne prehodnocujte svoj proces tvorby promptov a zamerajte sa na škálovateľnosť procesu a kvalitu odpovedí.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Zadanie

Blahoželáme! Dostali ste sa na koniec lekcie! Je čas otestovať niektoré z týchto konceptov a techník na skutočných príkladoch!

V zadaní budeme používať Jupyter Notebook s cvičeniami, ktoré môžete vypracovať interaktívne. Notebook môžete rozšíriť aj o vlastné bunky Markdown a Code a samostatne skúmať nápady a techniky.

### Ak chcete začať, vytvorte fork repozitára a potom

- (Odporúčané) Spustite GitHub Codespaces
- (Prípadne) Naklonujte repozitár do lokálneho zariadenia a použite ho s Docker Desktop
- (Prípadne) Otvorte Notebook vo svojom obľúbenom prostredí na spúšťanie Notebookov.

### Ďalej nakonfigurujte premenné prostredia

- Skopírujte `.env.copy` súbor v koreňovom adresári repozitára do `.env` a vyplňte `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` a `AZURE_OPENAI_DEPLOYMENT` hodnoty. Vráťte sa do časti [Learning Sandbox](#learning-sandbox) a zistite, ako na to.

### Ďalej otvorte Jupyter Notebook

- Vyberte runtime kernel. Ak používate možnosť 1 alebo 2, vyberte **Python (kurz GenAI)**, kernel Python 3.14.11, ktorý poskytuje vývojový kontajner.

Teraz môžete spustiť cvičenia. Upozorňujeme, že tu neexistujú _správne ani nesprávne_ odpovede – ide len o skúmanie možností metódou pokusov a omylov a budovanie intuície, čo funguje pre daný model a oblasť aplikácie.

_Preto táto lekcia neobsahuje časti s riešeniami kódu. Namiesto toho bude Notebook obsahovať bunky Markdown s názvom „Moje riešenie:“, ktoré pre predstavu ukazujú jeden príklad výstupu._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Overenie znalostí

Ktorý z nasledujúcich promptov dodržiava primerané osvedčené postupy?

1. Ukáž mi obrázok červeného auta
2. Ukáž mi obrázok červeného auta značky Volvo, model XC90, zaparkovaného pri útese pri západe slnka
3. Ukáž mi obrázok červeného auta značky Volvo, model XC90

A: 2, je to najlepší prompt, pretože uvádza podrobnosti o tom, „čo“ má zobraziť, a je konkrétny (nejde len o hocijaké auto, ale o konkrétnu značku a model) a opisuje aj celkové prostredie. Ďalšou najlepšou možnosťou je 3, pretože aj tá obsahuje veľa opisných detailov.

## 🚀 Výzva

Zistite, či dokážete využiť techniku „podnetu“ v prompte: Dokončite vetu „Ukáž mi obrázok červeného auta značky Volvo a “. Ako odpovie model a ako by ste prompt vylepšili?

## Výborne! Pokračujte v učení

Chcete sa dozvedieť viac o rôznych konceptoch prompt engineeringu? Prejdite na [stránku s ďalšími materiálmi na učenie](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a nájdete tam ďalšie skvelé zdroje k tejto téme.

Prejdite na lekciu 5, kde sa pozrieme na [pokročilé techniky promptovania](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->