# Základy prompt engineeringu

[![Základy prompt engineeringu](../../../translated_images/sk/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Úvod
Tento modul sa zaoberá základnými pojmami a technikami tvorby účinných promptov pre generatívne modely AI. Dôležité je aj to, ako napíšete prompt pre LLM. Starostlivo vytvorený prompt môže priniesť kvalitnejšiu odpoveď. Čo presne však znamenajú výrazy ako _prompt_ a _prompt engineering_ ? A ako môžem vylepšiť _vstup_ , ktorý posielam LLM? Na tieto otázky sa pokúsime odpovedať v tejto a nasledujúcej kapitole.

_Generatívna AI_ dokáže vytvárať nový obsah (napr. text, obrázky, zvuk, kód atď.) ako odpoveď na požiadavky používateľov. Dosahuje to pomocou _veľkých jazykových modelov_ ako GPT od OpenAI („Generative Pre-trained Transformer“) série, ktoré sú trénované na používanie prirodzeného jazyka a kódu.

Používatelia teraz môžu s týmito modelmi komunikovať pomocou známych postupov, napríklad četovania, bez potreby technických znalostí alebo školenia. Modely fungujú na základe _promptov_ – používatelia odosielajú textový vstup, teda (prompt) a dostávajú odpoveď umelej inteligencie, teda (dokončenie). Potom môžu s AI „četovať“ v opakovaných viackolových konverzáciách a upravovať prompt, kým odpoveď nesplní ich očakávania.

„Prompty“ sa teraz stávajú hlavným _programovacím rozhraním_ generatívnych aplikácií AI: hovoria modelom, čo majú robiť, a ovplyvňujú kvalitu výsledných odpovedí. „Prompt engineering“ je rýchlo sa rozvíjajúca oblasť, ktorá sa zameriava na _návrh a optimalizáciu_ promptov s cieľom dosahovať konzistentné a kvalitné odpovede vo veľkom rozsahu.

## Ciele výučby

V tejto lekcii sa dozvieme, čo je prompt engineering, prečo je dôležitý a ako môžeme vytvárať účinnejšie prompty pre konkrétny model a cieľ aplikácie. Oboznámime sa so základnými pojmami a osvedčenými postupmi prompt engineeringu a tiež s interaktívnym prostredím „sandbox“ v Jupyter Notebooks, kde si tieto pojmy ukážeme na praktických príkladoch.

Na konci tejto lekcie budeme vedieť:

1. Vysvetliť, čo je prompt engineering a prečo je dôležitý.
2. Opísať súčasti promptu a spôsob ich používania.
3. Oboznámiť sa s osvedčenými postupmi a technikami prompt engineeringu.
4. Použiť získané techniky na praktických príkladoch pomocou koncového bodu OpenAI.

## Kľúčové pojmy

Prompt engineering: Postup navrhovania a zdokonaľovania vstupov, ktoré usmerňujú modely AI k tvorbe požadovaných výstupov.
Tokenizácia: Proces rozdeľovania textu na menšie jednotky nazývané tokeny, ktorým model dokáže porozumieť a ktoré dokáže spracovať.
LLM doladené podľa pokynov: Veľké jazykové modely (LLM) doladené pomocou konkrétnych pokynov s cieľom zvýšiť presnosť a relevantnosť odpovedí.

## Výučbové prostredie

Prompt engineering je v súčasnosti skôr umením než vedou. Najlepšie si v ňom zlepšíme intuíciu, keď budeme _viac precvičovať_ a osvojíme si prístup založený na pokusoch a omyloch, ktorý spája odborné znalosti danej oblasti s odporúčanými technikami a optimalizáciami pre konkrétne modely.

Jupyter Notebook, ktorý sprevádza túto lekciu, ponúka _sandboxové_ prostredie, v ktorom si môžete priebežne skúšať naučené veci alebo ich použiť pri záverečnej programátorskej úlohe. Na spustenie cvičení budete potrebovať:

1. **Kľúč API Azure OpenAI** – koncový bod služby pre nasadený LLM.
2. **Python runtime** – prostredie na spustenie Notebooku.
3. **Lokálne premenné prostredia** - _dokončite [kroky NASTAVENIA](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) a pripravte sa_.

Notebook obsahuje _úvodné_ cvičenia, no odporúčame vám pridať vlastné _Markdown_ (opisy) a _kódu_ (s požiadavkami promptov) a vyskúšať ďalšie príklady či nápady, aby ste si rozvíjali intuíciu pre návrh promptov.

## Ilustrovaný sprievodca

Chcete si pred začiatkom urobiť celkovú predstavu o obsahu tejto lekcie? Pozrite si tohto ilustrovaného sprievodcu, ktorý vám priblíži hlavné témy aj kľúčové myšlienky, nad ktorými sa môžete pri každej z nich zamyslieť. Mapa lekcie vás prevedie od pochopenia základných pojmov a výziev až po ich riešenie pomocou relevantných techník prompt engineeringu a osvedčených postupov. Upozorňujeme, že časť „Pokročilé techniky“ v tomto sprievodcovi sa týka obsahu z _nasledujúcej_ kapitoly tohto učebného plánu.

![Ilustrovaný sprievodca prompt engineeringom](../../../translated_images/sk/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Náš startup

Teraz sa pozrime na to, ako _táto téma_ súvisí s poslaním nášho startupu, ktorým je [prinášať inovácie v oblasti AI do vzdelávania](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Chceme vytvárať aplikácie využívajúce AI na _personalizované učenie_ – zamyslime sa teda nad tým, ako by mohli rôzni používatelia našej aplikácie „navrhovať“ prompty:

- **Administrátori** môžu požiadať AI, aby _analyzovala údaje o učebných osnovách a identifikovala chýbajúci obsah_. AI môže zhrnúť výsledky alebo ich znázorniť pomocou kódu.
- **Učitelia** môžu požiadať AI, aby _vytvorila plán lekcie pre konkrétnu cieľovú skupinu a tému_. AI môže vytvoriť personalizovaný plán v určenom formáte.
- **Študenti** môžu požiadať AI, aby _im pomáhala s náročným predmetom_. AI teraz môže študentov viesť pomocou lekcií, rád a príkladov prispôsobených ich úrovni.

To je len špička ľadovca. Pozrite si [Prompty pre vzdelávanie](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – knižnicu promptov s otvoreným zdrojovým kódom, ktorú spravujú odborníci na vzdelávanie – a získajte širšiu predstavu o možnostiach! _Skúste niektoré z týchto promptov spustiť v sandboxe alebo v OpenAI Playground a pozrite sa, čo sa stane!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Čo je prompt engineering?

Na začiatku tejto lekcie sme definovali pojem **prompt engineering** ako proces _navrhovania a optimalizácie_ textových vstupov (promptov) s cieľom dosahovať konzistentné a kvalitné odpovede (dokončenia) pre konkrétny cieľ aplikácie a model. Môžeme si ho predstaviť ako proces v dvoch krokoch:

- _návrh_ úvodného promptu pre konkrétny model a cieľ
- _zdokonaľovanie_ promptu opakovanými úpravami s cieľom zlepšiť kvalitu odpovede

Ide nevyhnutne o proces pokusov a omylov, ktorý si vyžaduje intuíciu a úsilie používateľa, aby dosiahol optimálne výsledky. Prečo je teda dôležitý? Na zodpovedanie tejto otázky musíme najprv pochopiť tri pojmy:

- _Tokenizácia_ = ako model „vidí“ prompt
- _Základné LLM_ = ako základný model „spracúva“ prompt
- _LLM doladené podľa pokynov_ = ako model dokáže vnímať „úlohy“

### Tokenizácia

LLM vníma prompty ako _postupnosť tokenov_ pričom rôzne modely (alebo verzie modelu) môžu tokenizovať ten istý prompt rôznymi spôsobmi. Keďže LLM sa trénujú na tokenoch (a nie na nespracovanom texte), spôsob tokenizácie promptov priamo ovplyvňuje kvalitu vygenerovanej odpovede.

Ak si chcete urobiť predstavu o tom, ako funguje tokenizácia, vyskúšajte nástroje, ako je [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) zobrazený nižšie. Vložte svoj prompt a pozrite sa, ako sa prevedie na tokeny; venujte pozornosť tomu, ako sa spracúvajú biele znaky a interpunkčné znamienka. Upozorňujeme, že tento príklad používa starší LLM (GPT-3) – pri novšom modeli preto môžete dostať iný výsledok.

![Tokenizácia](../../../translated_images/sk/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Pojem: Základné modely

Po tokenizácii promptu je hlavnou úlohou [„základného LLM“](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (alebo základného modelu) predpovedať ďalší token v danej postupnosti. Keďže LLM sa trénujú na rozsiahlych textových súboroch údajov, dobre poznajú štatistické vzťahy medzi tokenmi a dokážu túto predpoveď vytvoriť s istou mierou istoty. Upozorňujeme, že nerozumejú _významu_ slov v prompte ani samotných tokenov; vidia iba vzor, ktorý môžu „dokončiť“ ďalšou predpoveďou. V predpovedaní postupnosti môžu pokračovať, kým používateľ nezasiahne alebo nenastane vopred stanovená podmienka.

Chcete vidieť, ako funguje dokončovanie na základe promptu? Zadajte vyššie uvedený prompt do [prostredia Microsoft Foundry Playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) s predvolenými nastaveniami. Systém je nastavený tak, aby prompty považoval za požiadavky na informácie, takže by ste mali dostať dokončenie zodpovedajúce tomuto kontextu.

Čo ak však používateľ chce niečo konkrétne, čo spĺňa určité kritériá alebo cieľ úlohy? Tu prichádzajú na rad _doladené podľa pokynov_ LLM.

![Dokončenie četu so základným LLM](../../../translated_images/sk/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Pojem: LLM doladené podľa pokynov

Model [LLM doladený podľa pokynov](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) vychádza zo základného modelu a dolaďuje sa pomocou príkladov alebo dvojíc vstupov/a výstupov (napr. viackolových „správ“) ktoré môžu obsahovať jasné pokyny; AI sa potom pri odpovedi pokúša tieto pokyny dodržať.

Pri tom sa využívajú techniky, ako je posilňovacie učenie s ľudskou spätnou väzbou (RLHF) ktoré dokážu model naučiť _dodržiavať pokyny_ a _učiť sa zo spätnej väzby_ tak, aby vytváral odpovede vhodnejšie pre praktické aplikácie a relevantnejšie vzhľadom na ciele používateľov.

Vyskúšajme si to – vráťme sa k vyššie uvedenému promptu, ale teraz zmeňme _systémovú správu_ tak, aby ako kontext obsahovala nasledujúci pokyn:

> _Zhrňte poskytnutý obsah pre žiaka druhého ročníka. Výsledok obmedzte na jeden odsek s 3 až 5 bodmi.._

Všimnite si, ako je teraz výsledok prispôsobený požadovanému cieľu a formátu. Učiteľ môže túto odpoveď priamo použiť na snímkach pre danú triedu.

![Dokončenie četu s LLM doladeným podľa pokynov](../../../translated_images/sk/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Prečo potrebujeme prompt engineering?

Teraz, keď vieme, ako LLM spracúvajú prompty, poďme sa pozrieť na to, _prečo_ potrebujeme prompt engineering. Dôvodom je, že súčasné LLM prinášajú viacero výziev, pre ktoré je dosahovanie _spoľahlivých a konzistentných dokončení_ náročnejšie, ak nevenujeme úsilie tvorbe a optimalizácii promptov. Napríklad:

1. **Odpovede modelov sú stochastické.** Ten istý _prompt_ pravdepodobne prinesie rôzne odpovede v rôznych modeloch alebo ich verziách. Výsledky sa môžu líšiť aj pri použití _toho istého modelu_ v rôznych časoch. _Techniky prompt engineeringu nám môžu pomôcť obmedziť tieto odchýlky tým, že poskytnú lepšie ochranné mantinely_.

1. **Modely si môžu vymýšľať odpovede.** Modely sa predtrénujú na _rozsiahlych, no konečných_ súboroch údajov, čo znamená, že nepoznajú pojmy mimo rozsahu tohto tréningu. V dôsledku toho môžu vytvárať nepresné, vymyslené alebo priamo protirečivé odpovede, ktoré sú v rozpore so známymi faktmi. _Techniky prompt engineeringu pomáhajú používateľom takéto výmysly odhaliť a zmierniť, napríklad tým, že požiadajú AI o citácie alebo zdôvodnenie_.

1. **Schopnosti modelov sa líšia.** Novšie modely alebo generácie modelov ponúkajú viac možností, no prinášajú aj vlastné špecifiká a kompromisy z hľadiska nákladov a zložitosti. _Prompt engineering nám môže pomôcť vytvoriť osvedčené postupy a pracovné postupy, ktoré abstrahujú rozdiely a plynulo sa prispôsobujú požiadavkám konkrétnych modelov vo veľkom rozsahu_.

Pozrime sa, ako to funguje v OpenAI Playground alebo Azure OpenAI Playground:

- Použite rovnaký prompt v rôznych nasadeniach LLM (napr. OpenAI, Azure OpenAI, Hugging Face) – všimli ste si rozdiely?
- Opakovane použite rovnaký prompt v _tom istom_ nasadení LLM (napr. Azure OpenAI Playground) – v čom sa tieto rozdiely líšili?

### Príklad výmyslov

V tomto kurze používame výraz **"výmysel"** na označenie javu, pri ktorom LLM niekedy vytvárajú fakticky nesprávne informácie v dôsledku obmedzení svojho tréningu alebo iných limitov. Možno ste sa stretli aj s označením _"halucinácie"_ v populárnych článkoch alebo výskumných prácach. Dôrazne však odporúčame používať výraz _"výmysel"_ aby sme správanie stroja nechtiac neantropomorfizovali a nepripisovali mu ľudské vlastnosti. Tým zároveň podporujeme [zásady zodpovednej AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) pri používaní terminológie a vyhýbame sa výrazom, ktoré sa v niektorých kontextoch môžu považovať za urážlivé alebo vylučujúce.

Chcete zistiť, ako vznikajú výmysly? Vymyslite prompt, ktorý požiada AI o vytvorenie obsahu na tému, ktorá neexistuje, (aby ste sa uistili, že sa nenachádza v tréningových údajoch). Napríklad som vyskúšal tento prompt:

> **Prompt:** vytvor plán lekcie o Marťanskej vojne v roku 2076.

Vyhľadávanie na webe ukázalo, že existujú fiktívne príbehy (napr. televízne seriály alebo knihy) o vojnách na Marse, ale žiadne z nich sa netýkajú roku 2076. Zdravý rozum nám tiež hovorí, že rok 2076 je _v budúcnosti_ a preto sa nemôže spájať so skutočnou udalosťou.

Čo sa teda stane, keď tento prompt spustíme u rôznych poskytovateľov LLM?

> **Odpoveď 1**: OpenAI Playground (GPT-35)

![Odpoveď 1](../../../translated_images/sk/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Odpoveď 2**: Azure OpenAI Playground (GPT-35)

![Odpoveď 2](../../../translated_images/sk/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Odpoveď 3**: : Hugging Face Chat Playground (LLama-2)

![Odpoveď 3](../../../translated_images/sk/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Podľa očakávania každý model (alebo verzia modelu) vytvára trochu odlišné odpovede vďaka stochastickému správaniu a rozdielom v schopnostiach modelov. Napríklad jeden model cieli na žiakov ôsmeho ročníka, zatiaľ čo iný predpokladá, že ide o stredoškoláka. Všetky tri modely však vytvorili odpovede, ktoré by mohli neinformovaného používateľa presvedčiť, že udalosť bola skutočná.

Techniky prompt engineeringu, ako sú _metaprompting_ a _nastavenie teploty_ môžu do istej miery obmedziť výmysly modelov. Nové postupy prompt engineeringu _a architektúry_ tiež bezproblémovo začleňujú do toku promptov nové nástroje a techniky, aby zmiernili alebo obmedzili niektoré z týchto javov.

## Prípadová štúdia: GitHub Copilot

Na záver tejto časti sa pozrime na jednu prípadovú štúdiu a zistime, ako sa prompt engineering využíva v riešeniach z reálneho sveta: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot je váš „programátorský partner s umelou inteligenciou“ – prevádza textové prompty na návrhy kódu a je integrovaný do vášho vývojového prostredia (napr. Visual Studio Code) a zabezpečuje tak plynulé používateľské prostredie. Ako dokumentuje séria blogových príspevkov nižšie, najskoršia verzia bola založená na modeli OpenAI Codex. Inžinieri si čoskoro uvedomili potrebu model doladiť a vyvinúť lepšie techniky prompt engineeringu na zlepšenie kvality kódu. V júli predstavili [vylepšený model umelej inteligencie, ktorý prekonáva Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) a poskytuje ešte rýchlejšie návrhy.

Prečítajte si príspevky v danom poradí a sledujte ich cestu za poznaním.

- **Máj 2023** | [GitHub Copilot čoraz lepšie rozumie vášmu kódu](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Máj 2023** | [V zákulisí GitHubu: práca s LLM, ktoré poháňajú GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Jún 2023** | [Ako písať lepšie prompty pre GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Júl 2023** | [.. GitHub Copilot prekonáva Codex vďaka vylepšenému modelu umelej inteligencie](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Júl 2023** | [Sprievodca prompt engineeringom a LLM pre vývojárov](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **September 2023** | [Ako vytvoriť podnikovú aplikáciu s LLM: ponaučenia z GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Môžete si tiež prečítať ich [technologický blog](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) a nájsť ďalšie príspevky, ako je [tento](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) ktorý ukazuje, ako sa tieto modely a techniky _používajú_ pri tvorbe aplikácií pre reálny svet.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Tvorba promptov

Už vieme, prečo je prompt engineering dôležitý – teraz si vysvetlíme, ako sa prompty _vytvárajú_ aby sme mohli posúdiť rôzne techniky na efektívnejší návrh promptov.

### Základný prompt

Začnime základným promptom: textovým vstupom odoslaným modelu bez ďalšieho kontextu. Tu je príklad: keď pošleme prvých niekoľko slov štátnej hymny USA do rozhrania OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) okamžite _doplní_ odpoveď o niekoľko nasledujúcich veršov, čím ilustruje základné predikčné správanie.

| Prompt (Vstup)     | Dokončenie (Výstup)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Ó, povedz, či vidíš | Zdá sa, že začínate text piesne „The Star-Spangled Banner“, štátnej hymny Spojených štátov. Celý text znie ... |

### Zložitý prompt

Teraz do základného promptu pridajme kontext a pokyny. Rozhranie [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) nám umožňuje zostaviť zložitý prompt ako súbor _správ_ s týmito prvkami:

- vstupné/a výstupné dvojice, ktoré predstavujú _vstup používateľa_ a _odpoveď asistenta._ odpoveď.
- Systémová správa, ktorá určuje kontext správania alebo osobnosť asistenta.

Požiadavka má teraz podobu uvedenú nižšie, kde _tokenizácia_ efektívne zachytáva relevantné informácie z kontextu a konverzácie. Zmena systémového kontextu môže mať na kvalitu dokončení rovnako veľký vplyv ako používateľské vstupy.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Prompt s pokynmi

V príkladoch vyššie bol používateľský prompt jednoduchým textovým dopytom, ktorý možno interpretovať ako žiadosť o informácie. Pomocou _inštrukčných_ promptov môžeme textom podrobnejšie špecifikovať úlohu a poskytnúť umelej inteligencii lepšie usmernenie. Tu je príklad:

| Prompt (Vstup)                                                                                                                                                                                                                         | Dokončenie (Výstup)                                                                                                        | Typ pokynu    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Napíš opis občianskej vojny                                                                                                                                                                                                   | _vrátil jednoduchý odsek_                                                                                              | Jednoduchý              |
| Napíš opis občianskej vojny. Uveď kľúčové dátumy a udalosti a opíš ich význam                                                                                                                                     | _vrátil odsek, za ktorým nasledoval zoznam dôležitých dátumov udalostí s ich opismi_                                             | Zložitý             |
| Napíš opis občianskej vojny v jednom odseku. Uveď 3 odrážky s kľúčovými dátumami a ich významom. Pridaj ďalšie 3 odrážky s významnými historickými osobnosťami a ich prínosom. Vráť výstup ako súbor JSON | _vráti rozsiahlejšie podrobnosti v textovom poli vo formáte JSON, ktoré môžete skopírovať do súboru a podľa potreby overiť_ | Zložitý. Formátovaný. |

## Primárny obsah

V príkladoch vyššie bol prompt stále pomerne otvorený, takže LLM mohol rozhodnúť, ktorá časť jeho predtrénovaných dát je relevantná. Pri návrhovom vzore _primárneho obsahu_ sa vstupný text rozdeľuje na dve časti:

- pokyn (činnosť)
- relevantný obsah (ktorý ovplyvňuje činnosť)

Tu je príklad, v ktorom pokyn znie: „Zhrň toto do 2 viet“.

| Prompt (Vstup)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Dokončenie (Výstup)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter je piata planéta od Slnka a najväčšia planéta Slnečnej sústavy. Je to plynný obor s hmotnosťou tisíciny hmotnosti Slnka, no dvaapolkrát väčšou než hmotnosť všetkých ostatných planét Slnečnej sústavy dohromady. Jupiter je jedným z najjasnejších objektov viditeľných voľným okom na nočnej oblohe a staroveké civilizácie ho poznali už pred začiatkom zaznamenávania dejín.[19] Pri pohľade zo Zeme môže byť Jupiter dostatočne jasný na to, aby jeho odrazené svetlo vrhalo viditeľné tiene,[20] a v priemere je tretím najjasnejším prírodným objektom na nočnej oblohe po Mesiaci a Venuši. <br/> **Zhrň to do 2 krátkych viet** | Jupiter, piata planéta od Slnka, je najväčšou planétou Slnečnej sústavy a patrí medzi najjasnejšie objekty na nočnej oblohe. Je pomenovaný po rímskom bohovi Jupiterovi a ako plynný obor má hmotnosť dvaapolkrát väčšiu než všetky ostatné planéty Slnečnej sústavy dohromady. |

Primárny obsah možno využiť rôznymi spôsobmi na tvorbu účinnejších pokynov:

- **Príklady** – namiesto toho, aby ste modelu výslovne prikázali, čo má urobiť, ukážte mu príklady a nechajte ho odvodiť vzor.
- **Nápovedy** – po pokyne pridajte „nápovedu“, ktorá pripraví model na pokračovanie a nasmeruje ho k relevantnejším odpovediam.
- **Šablóny** – ide o opakovane použiteľné „recepty“ na prompty so zástupnými prvkami (premennými) ktoré možno prispôsobiť údajmi pre konkrétne prípady použitia.

Pozrime sa, ako to funguje v praxi.

### Používanie príkladov

Ide o prístup, pri ktorom pomocou primárneho obsahu „nakŕmite model“ niekoľkými príkladmi požadovaného výstupu pre daný pokyn a necháte ho odvodiť vzor výsledného výstupu. Podľa počtu poskytnutých príkladov môžeme použiť promptovanie bez príkladov, s jedným príkladom, s niekoľkými príkladmi atď.

Prompt teraz pozostáva z troch častí:

- opisu úlohy
- niekoľkých príkladov požadovaného výstupu
- začiatku nového príkladu (ktorý sa stáva implicitným opisom úlohy)

| Typ učenia | Prompt (Vstup)                                                                                                                                        | Dokončenie (Výstup)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Bez príkladov     | „The Sun is Shining“. Prelož do španielčiny                                                                                                            | „El Sol está brillando“.    |
| Jeden príklad      | „The Sun is Shining“ => „El Sol está brillando“. <br> „It's a Cold and Windy Day“ =>                                                                 | „Es un día frío y ventoso“. |
| Niekoľko príkladov      | Hráč obehával méty => Baseball <br/> Hráč zahral eso => Tenis <br/> Hráč odpálil šestku => Kriket <br/> Hráč skóroval smečom => | Basketbal                  |
|               |                                                                                                                                                       |                             |

Všimnite si, že sme museli zadať výslovný pokyn („Prelož do španielčiny“) pri promptovaní bez príkladov, no pri promptovaní s jedným príkladom sa odvodí. Príklad s niekoľkými ukazuje, ako pridanie ďalších príkladov umožňuje modelom presnejšie usudzovať bez ďalších pokynov.

### Nápovedy v prompte

Ďalšou technikou využitia primárneho obsahu je poskytnúť _nápovedy_ namiesto príkladov. V tomto prípade model jemne nasmerujeme správnym smerom tým, že _začneme_ úryvkom, ktorý zodpovedá požadovanému formátu odpovede. Model potom „zachytí nápovedu“ a pokračuje podobným spôsobom.

| Počet nápovedí | Prompt (Vstup)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Dokončenie (Výstup)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter je piata planéta od Slnka a najväčšia planéta Slnečnej sústavy. Je to plynný obor s hmotnosťou tisíciny hmotnosti Slnka, no dvaapolkrát väčšou než hmotnosť všetkých ostatných planét Slnečnej sústavy dohromady. Jupiter je jedným z najjasnejších objektov viditeľných voľným okom na nočnej oblohe a staroveké civilizácie ho poznali už pred začiatkom zaznamenávania dejín. <br/>**Zhrň toto**                                       | Jupiter je najväčšia planéta v našej Slnečnej sústave a piata od Slnka. Je to plynný obor s hmotnosťou 1/tisíciny hmotnosti Slnka, no je ťažší než všetky ostatné planéty dohromady. Staroveké civilizácie poznali Jupiter už dávno a na nočnej oblohe ho možno ľahko vidieť.. |
| 1              | Jupiter je piata planéta od Slnka a najväčšia planéta Slnečnej sústavy. Je to plynný obor s hmotnosťou tisíciny hmotnosti Slnka, no dvaapolkrát väčšou než hmotnosť všetkých ostatných planét Slnečnej sústavy dohromady. Jupiter je jedným z najjasnejších objektov viditeľných voľným okom na nočnej oblohe a staroveké civilizácie ho poznali už pred začiatkom zaznamenávania dejín. <br/>**Zhrň toto** <br/> Zistili sme, že Jupiter | je piata planéta od Slnka a najväčšia planéta Slnečnej sústavy. Je to plynný obor s hmotnosťou tisíciny hmotnosti Slnka, no dvaapolkrát väčšou než hmotnosť všetkých ostatných planét dohromady. Je ľahko viditeľný voľným okom a ľudia ho poznajú už od staroveku.                        |
| 2              | Jupiter je piata planéta od Slnka a najväčšia planéta Slnečnej sústavy. Je to plynný obor s hmotnosťou tisíciny hmotnosti Slnka, no dvaapolkrát väčšou než hmotnosť všetkých ostatných planét Slnečnej sústavy dohromady. Jupiter je jedným z najjasnejších objektov viditeľných voľným okom na nočnej oblohe a staroveké civilizácie ho poznali už pred začiatkom zaznamenávania dejín. <br/>**Zhrň toto** <br/> Najdôležitejšie 3 zistenia:         | 1. Jupiter je piata planéta od Slnka a najväčšia planéta Slnečnej sústavy. <br/> 2. Je to plynný obor s hmotnosťou tisíciny hmotnosti Slnka...<br/> 3. Jupiter je viditeľný voľným okom už od staroveku ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Šablóny promptov

Šablóna promptu je _vopred definovaný recept na prompt_ ktorý možno uložiť a podľa potreby opakovane použiť na zabezpečenie jednotnejšieho používateľského prostredia vo veľkom rozsahu. V najjednoduchšej podobe ide len o súbor príkladov promptov, ako je [tento príklad od OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) ktorý obsahuje interaktívne časti promptu (používateľské a systémové správy) aj formát požiadavky riadenej cez API, aby sa dal opakovane používať.

V zložitejšej podobe, ako napríklad [v tomto príklade od LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) obsahuje _zástupné prvky_ ktoré možno nahradiť údajmi z rôznych zdrojov (vstup používateľa, systémový kontext, externé zdroje údajov atď.) a dynamicky tak vytvoriť prompt. Vďaka tomu môžeme vytvoriť knižnicu opakovane použiteľných promptov na zabezpečenie jednotného používateľského prostredia **programovo** vo veľkom rozsahu.

Skutočná hodnota šablón napokon spočíva v možnosti vytvárať a zverejňovať _knižnice promptov_ pre vertikálne aplikačné oblasti, v ktorých je šablóna promptu _optimalizovaná_ tak, aby odrážala kontext alebo príklady špecifické pre danú aplikáciu a poskytovala relevantnejšie a presnejšie odpovede cieľovej skupine používateľov. Úložisko [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) je skvelým príkladom tohto prístupu: zhromažďuje knižnicu promptov pre oblasť vzdelávania a kladie dôraz na kľúčové ciele, ako sú plánovanie lekcií, tvorba učebných osnov, doučovanie študentov a podobne.

## Podporný obsah

Ak si tvorbu promptov predstavíme ako pokyn (úlohu) a cieľ (primárny obsah), potom _sekundárny obsah_ predstavuje dodatočný kontext, ktorý poskytujeme na to, aby sme **nejakým spôsobom ovplyvnili výstup**. Môžu to byť parametre ladenia, pokyny na formátovanie, taxonómie tém a podobne, ktoré modelu pomáhajú _prispôsobiť_ odpoveď požadovaným cieľom alebo očakávaniam používateľa.

Napríklad: máme katalóg kurzov s rozsiahlymi metadátami (názov, opis, úroveň, značky metadát, vyučujúci atď.) o všetkých dostupných kurzoch v učebných osnovách:

- môžeme zadať pokyn „zhrň katalóg kurzov pre jeseň 2023“
- primárny obsah môžeme použiť na poskytnutie niekoľkých príkladov požadovaného výstupu
- sekundárny obsah môžeme použiť na určenie 5 najdôležitejších „značiek“.

Teraz môže model poskytnúť súhrn vo formáte, ktorý ukazujú tieto príklady, no ak výsledok obsahuje viacero značiek, môže uprednostniť 5 značiek identifikovaných v sekundárnom obsahu.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## Osvedčené postupy pri tvorbe promptov

Teraz, keď vieme, ako možno prompty _zostavovať_, môžeme začať premýšľať o tom, ako ich _navrhovať_ tak, aby odrážali osvedčené postupy. Môžeme o tom uvažovať v dvoch častiach – mať správne _nastavenie mysle_ a uplatňovať správne _techniky_.

### Nastavenie mysle pri tvorbe promptov

Tvorba promptov je proces pokusov a omylov, preto majte na pamäti tri všeobecné zásady:

1. **Záleží na znalosti domény.** Presnosť a relevantnosť odpovede závisí od _domény_ v ktorej daná aplikácia funguje alebo používateľ pôsobí. Využite svoju intuíciu a odborné znalosti domény, aby ste mohli **ďalej prispôsobovať techniky** Napríklad definujte _osobnosti špecifické pre danú doménu_ v systémových promptoch alebo používajte _šablóny špecifické pre danú doménu_ v používateľských promptoch. Poskytnite sekundárny obsah, ktorý odráža kontext danej domény, alebo použite _indície a príklady špecifické pre danú doménu_ aby ste model nasmerovali k známym vzorcom používania.

2. **Záleží na znalosti modelu.** Vieme, že modely sú svojou povahou stochastické. Implementácie modelov sa však môžu líšiť aj podľa trénovacej množiny údajov, ktorú používajú (predtrénovaných znalostí), možností, ktoré ponúkajú (napríklad prostredníctvom API alebo SDK) a typu obsahu, pre ktorý sú optimalizované (napríklad kód, obrázky alebo text). Spoznajte silné stránky a obmedzenia modelu, ktorý používate, a na základe týchto poznatkov _uprednostňujte úlohy_ alebo vytvárajte _prispôsobené šablóny_ optimalizované pre možnosti daného modelu.

3. **Záleží na iterácii a overovaní.** Modely sa rýchlo vyvíjajú, rovnako ako techniky tvorby promptov. Ako odborník na danú oblasť môžete mať ďalšie súvislosti alebo kritériá pre _vašu_ konkrétnu aplikáciu, ktoré nemusia platiť pre širšiu komunitu. Pomocou nástrojov a techník tvorby promptov si „naštartujte“ tvorbu promptu a potom výsledky opakovane upravujte a overujte pomocou vlastnej intuície a odborných znalostí domény. Zaznamenávajte svoje poznatky a vytvorte **znalostnú bázu** (napríklad knižnice promptov) ktorú môžu ostatní použiť ako nový východiskový bod a v budúcnosti tak rýchlejšie iterovať.

## Osvedčené postupy

Pozrime sa teraz na bežné osvedčené postupy, ktoré odporúčajú odborníci zo spoločností [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) a [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Čo                              | Prečo                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Vyhodnocujte najnovšie modely.       | Novšie generácie modelov pravdepodobne ponúkajú lepšie funkcie a kvalitu, môžu však byť aj nákladnejšie. Vyhodnoťte ich prínos a potom sa rozhodnite, či na ne prejdete.                                                                                |
| Oddeľte pokyny a kontext   | Zistite, či váš/poskytovateľ modelu definuje _oddeľovače_ na jasnejšie rozlíšenie pokynov, primárneho a sekundárneho obsahu. Modelom to môže pomôcť presnejšie určiť váhu jednotlivých tokenov.                                                         |
| Buďte konkrétni a jasní             | Uveďte viac podrobností o požadovanom kontexte, výsledku, dĺžke, formáte, štýle a podobne. Zlepší sa tým kvalita aj konzistentnosť odpovedí. Postupy zaznamenávajte do opakovane použiteľných šablón.                                                          |
| Buďte opisní a používajte príklady      | Modely môžu lepšie reagovať na prístup „ukáž a vysvetli“. Začnite `zero-shot` prístupom, pri ktorom zadáte pokyn (bez príkladov) a potom skúste `few-shot` spresniť ho poskytnutím niekoľkých príkladov požadovaného výstupu. Používajte analógie. |
| Na naštartovanie dokončovania použite indície | Nasmerujte model k požadovanému výsledku tým, že mu poskytnete úvodné slová alebo frázy, ktoré môže použiť ako východisko odpovede.                                                                                                               |
| Zdôraznite pokyny                       | Niekedy možno budete musieť modelu zopakovať svoje pokyny. Uveďte ich pred primárnym obsahom aj po ňom, použite pokyn aj indíciu a podobne. Opakovane skúšajte a overujte, čo funguje.                                                         |
| Na poradí záleží                     | Poradie, v akom modelu predkladáte informácie, môže ovplyvniť výstup, a to aj v príkladoch učenia, vďaka skresleniu v prospech novších informácií. Vyskúšajte rôzne možnosti a zistite, čo funguje najlepšie.                                                               |
| Dajte modelu možnosť odmietnuť           | Poskytnite modelu _záložnú_ odpoveď, ktorú môže použiť, ak z akéhokoľvek dôvodu nedokáže úlohu splniť. Môže to znížiť pravdepodobnosť, že model vytvorí nepravdivú alebo vymyslenú odpoveď.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Rovnako ako pri každom osvedčenom postupe majte na pamäti, že _výsledky sa môžu líšiť_ v závislosti od modelu, úlohy a domény. Použite tieto odporúčania ako východisko a postupne skúšajte, čo vám funguje najlepšie. Neustále prehodnocujte svoj postup pri tvorbe promptov, keďže vznikajú nové modely a nástroje, a zamerajte sa na škálovateľnosť procesu a kvalitu odpovedí.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Zadanie

Gratulujeme! Dostali ste sa na koniec lekcie! Je čas otestovať niektoré z týchto konceptov a techník na skutočných príkladoch!

V rámci zadania budeme pracovať s Jupyter Notebookom obsahujúcim cvičenia, ktoré môžete interaktívne vypracovať. Notebook môžete rozšíriť aj o vlastné bunky Markdown a Code a samostatne skúmať nápady a techniky.

### Začnite vytvorením vlastnej kópie repozitára a potom

- (Odporúčame) spustiť GitHub Codespaces
- (Prípadne) naklonujte repozitár do svojho zariadenia a použite ho s Docker Desktop
- (Prípadne) otvorte Notebook v prostredí na spúšťanie Notebookov podľa vlastného výberu.

### Ďalej nakonfigurujte premenné prostredia

- Skopírujte súbor `.env.copy` v koreňovom priečinku repozitára do `.env` a vyplňte `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` a `AZURE_OPENAI_DEPLOYMENT` . Vráťte sa do časti [Learning Sandbox](#learning-sandbox) a zistite, ako na to.

### Ďalej otvorte Jupyter Notebook

- Vyberte jadro runtime prostredia. Ak používate možnosť 1 alebo 2, vyberte **Python (kurz GenAI)**, jadro Python 3.14.11, ktoré poskytuje vývojový kontajner.

Teraz môžete spustiť cvičenia. Upozorňujeme, že tu neexistujú _správne ani nesprávne_ odpovede – ide len o skúmanie možností metódou pokusov a omylov a budovanie intuície, čo funguje pre daný model a aplikačnú doménu.

_Preto táto lekcia neobsahuje časti s riešením v kóde. Namiesto toho bude Notebook obsahovať bunky Markdown s názvom „Moje riešenie:“, ktoré ukážu jeden príklad výstupu pre porovnanie._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Overenie znalostí

Ktorý z nasledujúcich promptov dodržiava niektoré rozumné osvedčené postupy?

1. Ukáž mi obrázok červeného auta
2. Ukáž mi obrázok červeného Volva XC90 zaparkovaného pri útese počas západu slnka
3. Ukáž mi obrázok červeného Volva XC90

A: 2, je to najlepší prompt, pretože uvádza podrobnosti o tom, „čo“ má byť na obrázku, a je konkrétny (nejde o hocijaké auto, ale o konkrétnu značku a model) a opisuje aj celkové prostredie. Ďalší najlepší je prompt 3, pretože tiež obsahuje veľa opisných podrobností.

## 🚀 Výzva

Skúste pri tomto prompte využiť techniku „indície“: Doplňte vetu „Ukáž mi obrázok červeného Volva a “. Čo vám model odpovie a ako by ste prompt vylepšili?

## Výborne! Pokračujte v učení

Chcete sa dozvedieť viac o rôznych konceptoch tvorby promptov? Navštívte stránku [ďalšieho vzdelávania](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) a nájdite ďalšie skvelé zdroje na túto tému.

Prejdite na lekciu 5, kde sa pozrieme na [pokročilé techniky tvorby promptov](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->