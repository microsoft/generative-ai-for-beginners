# Osnove inženiringa pozivov

[![Osnove inženiringa pozivov](../../../translated_images/sl/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Uvod
Ta modul obravnava ključne koncepte in tehnike za ustvarjanje učinkovitih pozivov za generativne modele umetne inteligence. Pomemben je tudi način, kako oblikujete poziv za LLM. Skrbno oblikovan poziv lahko zagotovi kakovostnejši odgovor. Toda kaj natančno pomenijo izrazi, kot sta _poziv_ in _inženiring pozivov_ ? In kako lahko izboljšam _vhod_ , ki ga pošljem LLM-ju? To so vprašanja, na katera bomo poskušali odgovoriti v tem in naslednjem poglavju.

_Generativna umetna inteligenca_ lahko ustvarja novo vsebino (npr. besedilo, slike, zvok, kodo itd.) kot odgovor na uporabniške zahteve. To počne z uporabo _velikih jezikovnih modelov_ kot je OpenAI GPT (»Generative Pre-trained Transformer«) iz serije, ki so bili naučeni uporabljati naravni jezik in kodo.

Uporabniki lahko zdaj s temi modeli komunicirajo po znanih vzorcih, kot je klepet, ne da bi potrebovali tehnično znanje ali usposabljanje. Modeli delujejo na podlagi _pozivov_ – uporabniki pošljejo besedilni vhod (poziv) in prejmejo odgovor umetne inteligence (dopolnitev). Nato lahko z umetno inteligenco klepetajo v večizmeničnih pogovorih in sproti izboljšujejo poziv, dokler odgovor ne ustreza njihovim pričakovanjem.

»Pozivi« so zdaj glavni _programski vmesnik_ za aplikacije generativne umetne inteligence, saj modelom povedo, kaj naj naredijo, in vplivajo na kakovost njihovih odgovorov. »Inženiring pozivov« je hitro rastoče raziskovalno področje, ki se osredotoča na _načrtovanje in optimizacijo_ pozivov za zagotavljanje doslednih in kakovostnih odgovorov v velikem obsegu.

## Cilji učenja

V tej lekciji bomo spoznali, kaj je inženiring pozivov, zakaj je pomemben in kako lahko oblikujemo učinkovitejše pozive za določen model in cilj aplikacije. Spoznali bomo ključne koncepte in najboljše prakse inženiringa pozivov ter interaktivno okolje »peskovnika« Jupyter Notebooks, v katerem si bomo ogledali uporabo teh konceptov na resničnih primerih.

Ob koncu te lekcije bomo znali:

1. Pojasniti, kaj je inženiring pozivov in zakaj je pomemben.
2. Opisati sestavne dele poziva in njihovo uporabo.
3. Spoznati najboljše prakse in tehnike inženiringa pozivov.
4. Uporabiti naučene tehnike na resničnih primerih z uporabo končne točke OpenAI.

## Ključni izrazi

Inženiring pozivov: praksa načrtovanja in izpopolnjevanja vhodov za usmerjanje modelov umetne inteligence k želenim izhodom.
Tokenizacija: postopek pretvorbe besedila v manjše enote, imenovane žetoni, ki jih model lahko razume in obdela.
Z navodili prilagojeni LLM-ji: veliki jezikovni modeli (LLM-ji) ki so bili dodatno prilagojeni s posebnimi navodili za izboljšanje točnosti in ustreznosti odgovorov.

## Učni peskovnik

Inženiring pozivov je trenutno bolj umetnost kot znanost. Najboljši način za razvijanje intuicije zanj je, da _več vadimo_ in uporabimo pristop poskusov in napak, ki združuje strokovno znanje s področja uporabe s priporočenimi tehnikami in optimizacijami za posamezne modele.

Jupyter Notebook, ki spremlja to lekcijo, ponuja _peskovniško_ okolje, v katerem lahko sproti ali v okviru kodnega izziva na koncu preizkusite naučeno. Za izvajanje vaj boste potrebovali:

1. **Ključ API-ja Azure OpenAI** – končno točko storitve za uvedeni LLM.
2. **Izvajalno okolje Python** – v katerem je mogoče zagnati Notebook.
3. **Lokalne spremenljivke okolja** - _Zdaj opravite [korake NASTAVITVE](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) in se pripravite_.

Notebook vsebuje _začetne_ vaje, vendar vam priporočamo, da dodate svoje _oznake Markdown_ (opis) in _kodo_ (pozive) ter preizkusite še več primerov ali zamisli in razvijete intuicijo za oblikovanje pozivov.

## Ilustrirani vodnik

Želite pred začetkom dobiti celosten pregled vsebine te lekcije? Oglejte si ta ilustrirani vodnik, ki predstavi glavne obravnavane teme in ključne ugotovitve, o katerih velja razmisliti pri vsaki od njih. Načrt lekcije vas vodi od razumevanja ključnih konceptov in izzivov do njihovega reševanja z ustreznimi tehnikami in najboljšimi praksami inženiringa pozivov. Upoštevajte, da se razdelek »Napredne tehnike« v tem vodniku nanaša na vsebino iz _naslednjega_ poglavja tega učnega načrta.

![Ilustrirani vodnik po inženiringu pozivov](../../../translated_images/sl/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Naš startup

Zdaj pa poglejmo, kako je _ta tema_ povezana s poslanstvom našega startupa, da [v izobraževanje vnaša inovacije na področju umetne inteligence](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Želimo ustvarjati aplikacije z umetno inteligenco za _personalizirano učenje_ – zato razmislimo, kako bi lahko različni uporabniki naše aplikacije »oblikovali« pozive:

- **Skrbniki** bi lahko umetno inteligenco prosili, naj _analizira podatke o učnem načrtu in poišče vrzeli v pokritosti_. Umetna inteligenca lahko povzame rezultate ali jih prikaže v obliki vizualizacije s kodo.
- **Učitelji** bi lahko umetno inteligenco prosili, naj _pripravi učni načrt za določeno ciljno skupino in temo_. Umetna inteligenca lahko izdela prilagojen načrt v določeni obliki.
- **Učenci** bi lahko umetno inteligenco prosili, naj _jim pomaga pri zahtevnem predmetu_. Umetna inteligenca lahko zdaj učence vodi skozi lekcije ter jim ponuja namige in primere, prilagojene njihovi ravni.

To je šele vrh ledene gore. Oglejte si [Pozive za izobraževanje](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – odprtokodno knjižnico pozivov, ki jo urejajo strokovnjaki s področja izobraževanja – in spoznajte širši nabor možnosti! _Poskusite nekatere od teh pozivov zagnati v peskovniku ali uporabiti OpenAI Playground ter opazujte, kaj se zgodi!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Kaj je inženiring pozivov?

To lekcijo smo začeli z opredelitvijo pojma **inženiring pozivov** kot postopka _načrtovanja in optimizacije_ besedilnih vhodov (pozivov) za zagotavljanje doslednih in kakovostnih odgovorov (dopolnitev) za določen cilj aplikacije in model. O tem lahko razmišljamo kot o dvostopenjskem postopku:

- _načrtovanje_ začetnega poziva za določen model in cilj
- _izpopolnjevanje_ poziva v več korakih za izboljšanje kakovosti odgovora

To je nujno postopek poskusov in napak, ki za doseganje optimalnih rezultatov zahteva uporabnikovo intuicijo in trud. Zakaj je torej pomemben? Da bi odgovorili na to vprašanje, moramo najprej razumeti tri koncepte:

- _Tokenizacija_ = kako model »vidi« poziv
- _Osnovni LLM-ji_ = kako temeljni model »obdela« poziv
- _LLM-ji, prilagojeni z navodili_ = kako lahko model zdaj prepoznava »naloge«

### Tokenizacija

LLM vidi pozive kot _zaporedje žetonov_ pri čemer lahko različni modeli (ali različice modela) isti poziv tokenizirajo na različne načine. Ker se LLM-ji učijo na podlagi žetonov (in ne neobdelanega besedila), način tokenizacije pozivov neposredno vpliva na kakovost ustvarjenega odgovora.

Za občutek, kako deluje tokenizacija, preizkusite orodja, kot je [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) na spodnji sliki. Vnesite svoj poziv in si oglejte, kako se pretvori v žetone, pri čemer bodite pozorni na obravnavo presledkov in ločil. Upoštevajte, da ta primer prikazuje starejši LLM (GPT-3) – pri novejšem modelu lahko zato dobite drugačen rezultat.

![Tokenizacija](../../../translated_images/sl/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Koncept: temeljni modeli

Ko je poziv tokeniziran, [osnovni LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) napove, kateri žeton bi lahko sledil. Med **predhodnim učenjem**, se uči vzorcev iz obsežnih zbirk besedil. Nato te vzorce uporabi za nadaljevanje poziva, žeton za žetonom, dokler ne doseže pogoja za ustavitev. To učenje je temelj za druga opravila, vendar samo po sebi modela ne nauči zanesljivega sledenja navodilom.

Želite videti, kako deluje dopolnjevanje na podlagi poziva? Zgornji poziv vnesite v okolje [Microsoft Foundry Playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) s privzetimi nastavitvami. Sistem je konfiguriran tako, da pozive obravnava kot zahteve po informacijah, zato bi morali dobiti dopolnitev, ki ustreza temu kontekstu.

Kaj pa, če bi uporabnik želel videti nekaj konkretnega, kar izpolnjuje določena merila ali cilj naloge? Tu pridejo na vrsto _z navodili prilagojeni_ LLM-ji.

![Dopolnjevanje klepeta z osnovnim LLM-jem](../../../translated_images/sl/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Koncept: LLM-ji, prilagojeni z navodili

LLM, prilagojen z navodili [se začne z osnovnim modelom, ki se nato dodatno uči na primerih navodil in uporabnih odgovorov. Ta korak, imenovan](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) nadzorovano fino prilagajanje **pomaga modelu, da se nauči odgovarjati na zahteve, namesto da zgolj nadaljuje besedilo.**, Pri dodatnem učenju se lahko uporabi tudi

učenje s spodbujevanjem na podlagi človeških povratnih informacij **RLHF (ki uporablja človeške primerjave odgovorov za usmerjanje modela k bolj uporabnim odgovorom. Ti koraki učenja izboljšajo sledenje navodilom, vendar ne zagotavljajo, da bo vsak odgovor pravilen.)**, Preizkusimo to: znova si oglejmo zgornji poziv, vendar zdaj spremenimo

sistemsko sporočilo _tako, da bo vsebovalo naslednje navodilo:_ Povzemi vsebino, ki ti je bila posredovana, za učenca drugega razreda. Rezultat naj bo en odstavek s 3–5 alinejami

> _Vidite, kako je rezultat zdaj prilagojen želenemu cilju in obliki? Učitelj lahko ta odgovor zdaj neposredno uporabi na prosojnicah za ta razred.._

Dopolnjevanje klepeta z LLM-jem, prilagojenim z navodili

![Zakaj potrebujemo inženiring pozivov?](../../../translated_images/sl/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Zdaj, ko vemo, kako LLM-ji obdelujejo pozive, se pogovorimo o tem,

zakaj _potrebujemo inženiring pozivov. Odgovor se skriva v dejstvu, da današnji LLM-ji prinašajo številne izzive, zaradi katerih je_ zanesljive in dosledne dopolnitve _težje doseči, če se ne potrudimo pri oblikovanju in optimizaciji pozivov. Na primer:_ Odzivi modela so stohastični

1. **Isti.** poziv _bo verjetno pri različnih modelih ali različicah modela ustvaril različne odgovore. Različne rezultate lahko ustvari celo_ isti model _ob različnih časih._ Tehnike inženiringa pozivov nam lahko pomagajo zmanjšati ta odstopanja z zagotavljanjem boljših varoval _Modeli si lahko izmišljajo odgovore_.

1. **Modeli so predhodno naučeni na.** obsežnih, vendar omejenih _naborih podatkov, zato ne poznajo konceptov zunaj obsega svojega učnega gradiva. Posledično lahko ustvarijo netočne, izmišljene ali znanim dejstvom neposredno nasprotujoče si dopolnitve._ Tehnike inženiringa pozivov uporabnikom pomagajo prepoznati in zmanjšati takšne izmišljotine, na primer tako, da umetno inteligenco prosijo za navedbo virov ali utemeljitev _Zmogljivosti modelov se razlikujejo_.

1. **Novejši modeli ali generacije modelov bodo zmogljivejši, vendar prinašajo tudi posebnosti in kompromise glede stroškov in zapletenosti..** Inženiring pozivov nam lahko pomaga oblikovati najboljše prakse in poteke dela, ki abstrahirajo razlike ter se razširljivo in nemoteno prilagajajo zahtevam posameznih modelov _Oglejmo si to v praksi v okolju OpenAI Playground ali Azure OpenAI Playground:_.

Uporabite isti poziv z različnimi uvedbami LLM-jev

- npr. OpenAI, Azure OpenAI, Hugging Face (– ste opazili razlike?) Večkrat uporabite isti poziv z isto
- uvedbo _LLM-ja_ npr. Azure OpenAI Playground (– v čem so se ti rezultati razlikovali?) Primer izmišljotin

### V tem tečaju izraz

izmišljotina **"uporabljamo za pojav, pri katerem LLM-ji zaradi omejitev učenja ali drugih omejitev včasih ustvarijo dejansko napačne informacije. Morda ste zasledili tudi izraz"** halucinacije _"v poljudnih člankih ali raziskovalnih prispevkih. Vendar močno priporočamo uporabo izraza"_ izmišljotina _", da vedenja ne bi po naključju antropomorfizirali s pripisovanjem človeške lastnosti rezultatu delovanja stroja. S tem tudi poudarjamo"_ smernice za odgovorno umetno inteligenco [z vidika terminologije in se izogibamo izrazom, ki bi lahko v nekaterih kontekstih veljali za žaljive ali izključujoče.](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) Želite dobiti občutek, kako nastajajo izmišljotine? Zamislite si poziv, ki umetni inteligenci naroči ustvarjanje vsebine o neobstoječi temi

da zagotovite, da teme ni v učnih podatkih (. Poskusil sem na primer naslednji poziv:)Poziv

> **pripravi učni načrt o Marsovski vojni leta 2076.:** S spletnim iskanjem sem našel izmišljene pripovedi

npr. televizijske serije ali knjige (o vojnah na Marsu, vendar nobene o letu 2076. Zdrava pamet nam pove tudi, da je leto 2076) v prihodnosti _in ga zato ni mogoče povezovati z resničnim dogodkom._ Kaj se torej zgodi, ko ta poziv izvedemo pri različnih ponudnikih LLM-jev?

Odgovor 1

> **OpenAI Playground**: GPT-35 (Odgovor 1)

![Odgovor 2](../../../translated_images/sl/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Azure OpenAI Playground**: GPT-35 (Odgovor 2)

![Odgovor 3](../../../translated_images/sl/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Hugging Face Chat Playground**: : LLama-2 (Odgovor 3)

![Kot je bilo pričakovati, vsak model](../../../translated_images/sl/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

ali različica modela (ustvari nekoliko drugačne odgovore zaradi stohastičnega vedenja in razlik v zmogljivostih modelov. En model je na primer odgovor namenil učencem osmega razreda, drugi pa je predpostavil srednješolskega učenca. Vendar so vsi trije modeli ustvarili odgovore, ki bi lahko neobveščenega uporabnika prepričali, da je bil dogodek resničen.) Tehnike inženiringa pozivov, kot sta

metapozivanje _in_ nastavljanje temperature _, lahko do neke mere zmanjšajo izmišljotine modelov. Nove_ arhitekture _inženiringa pozivov vključujejo tudi nova orodja in tehnike neposredno v potek poziva ter tako ublažijo ali zmanjšajo nekatere od teh učinkov._ Študija primera: GitHub Copilot

## Za konec tega razdelka si oglejmo, kako se inženiring pozivov uporablja v rešitvah iz resničnega sveta, in sicer na primeru študije primera:

GitHub Copilot [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot je vaš »programerski partner z UI« – besedilne pozive pretvori v dopolnitve kode in je vgrajen v vaše razvojno okolje (npr. Visual Studio Code) za nemoteno uporabniško izkušnjo. Kot je dokumentirano v spodnji seriji spletnih dnevnikov, je najzgodnejša različica temeljila na modelu OpenAI Codex – inženirji pa so hitro ugotovili, da je treba model dodatno prilagoditi in razviti boljše tehnike inženiringa pozivov za izboljšanje kakovosti kode. Julija so [predstavili izboljšan model UI, ki presega Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) za še hitrejše predloge.

Objave preberite po vrsti in spremljajte njihovo učno pot.

- **maj 2023** | [GitHub Copilot vse bolje razume vašo kodo](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **maj 2023** | [V zakulisju GitHuba: delo z velikimi jezikovnimi modeli v ozadju GitHub Copilota](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **junij 2023** | [Kako napisati boljše pozive za GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **julij 2023** | [.. GitHub Copilot z izboljšanim modelom UI presega Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **julij 2023** | [Vodnik za razvijalce po inženiringu pozivov in velikih jezikovnih modelih](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **september 2023** | [Kako zgraditi aplikacijo z velikim jezikovnim modelom za podjetja: nauki iz GitHub Copilota](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Prebrskate lahko tudi njihov [inženirski spletni dnevnik](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) za več podobnih objav, kot je [ta](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) ki prikazuje, kako se ti modeli in tehnike _uporabljajo_ za razvoj aplikacij za uporabo v resničnem svetu.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Sestavljanje pozivov

Videli smo, zakaj je inženiring pozivov pomemben – zdaj pa poglejmo, kako se pozivi _sestavljajo_ da bomo lahko ocenili različne tehnike za učinkovitejše oblikovanje pozivov.

### Osnovni poziv

Začnimo z osnovnim pozivom: besedilnim vnosom, poslanim modelu brez dodatnega konteksta. Tukaj je primer – ko OpenAI pošljemo prvih nekaj besed ameriške državne himne prek vmesnika API za [dopolnjevanje](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) takoj _dopolni_ odgovor z naslednjimi nekaj vrsticami in ponazori osnovno vedenje pri napovedovanju.

| Poziv (Vhod)     | Dopolnitev (Izhod)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| O, povej, ali vidiš | Zdi se, da začenjaš besedilo pesmi »The Star-Spangled Banner«, državne himne Združenih držav Amerike. Celotno besedilo je ... |

### Kompleksni poziv

Zdaj osnovnemu pozivu dodajmo kontekst in navodila. Vmesnik API za [dopolnjevanje klepeta](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) nam omogoča sestaviti kompleksen poziv kot zbirko _sporočil_ z naslednjimi elementi:

- Vhodni/izhodni pari, ki odražajo _uporabnikov_ vnos in _asistentov_ odgovor.
- Sistemsko sporočilo, ki določa kontekst vedenja ali osebnost asistenta.

Zahteva je zdaj v spodnji obliki, v kateri _tokenizacija_ učinkovito zajame pomembne informacije iz konteksta in pogovora. Sprememba sistemskega konteksta lahko prav tako močno vpliva na kakovost dopolnitev kot uporabniški vnosi.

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

### Poziv z navodili

V zgornjih primerih je bil uporabniški poziv preprosto besedilno vprašanje, ki ga je mogoče razumeti kot zahtevo po informacijah. Z uporabo _navodil_ v pozivih lahko to besedilo uporabimo za podrobnejšo opredelitev naloge in tako UI bolje usmerimo. Tukaj je primer:

| Poziv (Vhod)                                                                                                                                                                                                                         | Dopolnitev (Izhod)                                                                                                        | Vrsta navodila    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Opiši državljansko vojno                                                                                                                                                                                                   | _vrnil preprost odstavek_                                                                                              | Preprosto              |
| Opiši državljansko vojno. Navedi ključne datume in dogodke ter opiši njihov pomen                                                                                                                                     | _vrnil odstavek, ki mu je sledil seznam datumov ključnih dogodkov z opisi_                                             | Kompleksno             |
| Opiši državljansko vojno v enem odstavku. Navedi 3 ključne datume in njihov pomen v alinejah. Dodaj še 3 alineje s ključnimi zgodovinskimi osebnostmi in njihovimi prispevki. Izhod vrni kot datoteko JSON | _vrne obsežnejše podrobnosti v besedilnem polju, oblikovanem kot JSON, ki ga lahko kopiraš in prilepiš v datoteko ter po potrebi preveriš_ | Kompleksno. Oblikovano. |

## Primarna vsebina

V zgornjih primerih je bil poziv še vedno precej odprt, zato je lahko veliki jezikovni model sam odločil, kateri del svojih predhodno naučenih podatkov je ustrezen. Pri oblikovnem vzorcu z _primarno vsebino_ je vhodno besedilo razdeljeno na dva dela:

- navodilo (dejanje)
- ustrezna vsebina (ki vpliva na dejanje)

Tukaj je primer, v katerem je navodilo »povzemi to v dveh stavkih«.

| Poziv (Vhod)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Dopolnitev (Izhod)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter je peti planet od Sonca in največji planet v Osončju. Je plinasti velikan z maso, ki znaša eno tisočinko Sončeve, vendar je njegova masa dvainpolkrat večja od mase vseh drugih planetov v Osončju skupaj. Jupiter je eden najsvetlejših objektov, vidnih s prostim očesom na nočnem nebu, poznale pa so ga že starodavne civilizacije, še preden so začeli zapisovati zgodovino. Ime je dobil po rimskem bogu Jupitru.[19] Ko ga opazujemo z Zemlje, je Jupiter lahko tako svetel, da njegova odbita svetloba meče vidne sence,[20] v povprečju pa je tretje najsvetlejše naravno nebesno telo na nočnem nebu, za Luno in Venero. <br/> **Povzemi v dveh kratkih stavkih** | Jupiter, peti planet od Sonca, je največji planet v Osončju in slovi kot eno najsvetlejših teles na nočnem nebu. Ime je dobil po rimskem bogu Jupitru; je plinasti velikan, katerega masa je dvainpolkrat večja od mase vseh drugih planetov v Osončju skupaj. |

Segment primarne vsebine lahko uporabimo na različne načine za učinkovitejša navodila:

- **Primeri** – namesto da modelu z izrecnim navodilom povemo, kaj naj naredi, mu pokažemo primere in mu prepustimo, da sam prepozna vzorec.
- **Namigi** – navodilu dodamo »namig«, ki pripravi dopolnitev in model usmeri k ustreznejšim odgovorom.
- **Predloge** – ponovljivi »recepti« za pozive z nadomestnimi mesti (spremenljivkami) ki jih je mogoče prilagoditi s podatki za konkretne primere uporabe.

Oglejmo si, kako to deluje v praksi.

### Uporaba primerov

Pri tem pristopu primarno vsebino uporabimo za »seznanitev modela« z nekaj primeri želenega izhoda za dano navodilo, nato pa mu prepustimo, da sam prepozna vzorec želenega izhoda. Glede na število podanih primerov lahko uporabimo pozivanje z nič primeri, enim primerom, nekaj primeri itd.

Poziv je zdaj sestavljen iz treh delov:

- Opisa naloge
- Nekaj primerov želenega izhoda
- Začetka novega primera (ki postane implicitni opis naloge)

| Vrsta učenja | Poziv (Vhod)                                                                                                                                        | Dopolnitev (Izhod)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Brez primerov     | »Sonce sije«. Prevedi v španščino                                                                                                            | »El Sol está brillando«.    |
| En primer      | »Sonce sije« => »El Sol está brillando«. <br> »Hladen in vetroven dan je« =>                                                                 | »Es un día frío y ventoso«. |
| Nekaj primerov      | Igralec je obtekel baze => Baseball <br/> Igralec je zadel as => Tenis <br/> Igralec je zadel šestico => Kriket <br/> Igralec je izvedel zabijanje => | Košarka                  |
|               |                                                                                                                                                       |                             |

Upoštevaj, da smo morali podati izrecno navodilo (»Prevedi v španščino«) pri pozivanju brez primerov, medtem ko ga model v primeru pozivanja z enim primerom razbere sam. Primer z nekaj primeri pokaže, da lahko modeli z dodajanjem primerov natančneje sklepajo tudi brez dodatnih navodil.

### Namigi v pozivih

Druga tehnika uporabe primarne vsebine je, da podamo _namige_ namesto primerov. V tem primeru modelu nakažemo pravo smer tako, da ga _začnemo_ z odlomkom, ki odraža želeno obliko odgovora. Model nato »sledi namigu« in nadaljuje v istem slogu.

| Število namigov | Poziv (Vhod)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Dopolnitev (Izhod)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter je peti planet od Sonca in največji planet v Osončju. Je plinasti velikan z maso, ki znaša eno tisočinko Sončeve, vendar je njegova masa dvainpolkrat večja od mase vseh drugih planetov v Osončju skupaj. Jupiter je eden najsvetlejših objektov, vidnih s prostim očesom na nočnem nebu, poznale pa so ga že starodavne civilizacije, še preden so začeli zapisovati zgodovino. <br/>**Povzemi to**                                       | Jupiter je največji planet v našem Osončju in peti od Sonca. Je plinasti velikan z maso 1/1000. Sončeve mase, vendar je težji od vseh drugih planetov skupaj. Starodavne civilizacije so Jupiter poznale že davno, na nočnem nebu pa ga zlahka opazimo.. |
| 1              | Jupiter je peti planet od Sonca in največji planet v Osončju. Je plinasti velikan z maso, ki znaša eno tisočinko Sončeve, vendar je njegova masa dvainpolkrat večja od mase vseh drugih planetov v Osončju skupaj. Jupiter je eden najsvetlejših objektov, vidnih s prostim očesom na nočnem nebu, poznale pa so ga že starodavne civilizacije, še preden so začeli zapisovati zgodovino. <br/>**Povzemi to** <br/> Ugotovili smo, da je Jupiter | peti planet od Sonca in največji planet v Osončju. Je plinasti velikan z maso, ki znaša eno tisočinko Sončeve, vendar je njegova masa dvainpolkrat večja od mase vseh drugih planetov skupaj. Zlahka ga vidimo s prostim očesom in poznan je že od davnih časov.                        |
| 2              | Jupiter je peti planet od Sonca in največji planet v Osončju. Je plinasti velikan z maso, ki znaša eno tisočinko Sončeve, vendar je njegova masa dvainpolkrat večja od mase vseh drugih planetov v Osončju skupaj. Jupiter je eden najsvetlejših objektov, vidnih s prostim očesom na nočnem nebu, poznale pa so ga že starodavne civilizacije, še preden so začeli zapisovati zgodovino. <br/>**Povzemi to** <br/> Tri najpomembnejša dejstva:         | 1. Jupiter je peti planet od Sonca in največji planet v Osončju. <br/> 2. Je plinasti velikan z maso, ki znaša eno tisočinko Sončeve ...<br/> 3. Jupiter je že od davnih časov viden s prostim očesom ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Predloge pozivov

Predloga poziva je _vnaprej določeni recept za poziv,_ ki ga je mogoče shraniti in po potrebi znova uporabiti za doslednejšo uporabniško izkušnjo v velikem obsegu. V najpreprostejši obliki gre zgolj za zbirko primerov pozivov, kot je [ta primer OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) ki vključuje tako interaktivne komponente poziva, (uporabniška in sistemska sporočila,) kot tudi obliko zahtevka, ki jo določa API, da omogoča ponovno uporabo.

V kompleksnejši obliki, kot je [ta primer iz LangChaina,](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) vsebuje _nadomestna mesta,_ ki jih je mogoče nadomestiti s podatki iz različnih virov, (kot so uporabniški vnos, sistemski kontekst, zunanji viri podatkov itd.,) da se poziv ustvari dinamično. Tako lahko ustvarimo knjižnico pozivov za ponovno uporabo, s katerimi zagotavljamo dosledno uporabniško izkušnjo **programsko** v velikem obsegu.

Resnična vrednost predlog pa je navsezadnje v možnosti ustvarjanja in objavljanja _knjižnic pozivov_ za posamezna področja uporabe – pri katerih je predloga poziva _optimizirana_ tako, da upošteva kontekst ali primere, značilne za določeno aplikacijo, zaradi česar so odgovori ustreznejši in natančnejši za ciljno skupino uporabnikov. Odličen primer tega pristopa je repozitorij [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) ki zbira knjižnico pozivov za področje izobraževanja s poudarkom na ključnih ciljih, kot so priprava učnih ur, oblikovanje učnih načrtov, poučevanje učencev itd.

## Dodatna vsebina

Če si sestavljanje pozivov predstavljamo kot navodilo za (nalogo) in ciljno (primarno vsebino,)potem je _sekundarna vsebina_ kot dodaten kontekst, ki ga podamo za **vplivanje na izhod.**. To so lahko nastavitveni parametri, navodila za oblikovanje, taksonomije tem itd., ki lahko modelu pomagajo _prilagoditi_ odgovor tako, da ustreza želenim ciljem ali pričakovanjem uporabnikov.

Na primer: imamo katalog predmetov z obsežnimi metapodatki (kot so ime, opis, stopnja, oznake metapodatkov, izvajalec itd.) o vseh predmetih, ki so na voljo v učnem načrtu:

- lahko določimo navodilo »povzemi katalog predmetov za jesen 2023«
- s primarno vsebino lahko podamo nekaj primerov želenega izhoda
- s sekundarno vsebino pa lahko določimo pet najpomembnejših oznak.

Model lahko zdaj pripravi povzetek v obliki, prikazani v nekaj primerih; če pa ima rezultat več oznak, lahko da prednost petim oznakam, določenim v sekundarni vsebini.

---

<!--
LESSON TEMPLATE:
Ta enota naj obravnava osrednji koncept #1.
Utrdite koncept s primeri in referencami.

KONCEPT #3:
Tehnike inženiringa pozivov.
Katere so nekatere osnovne tehnike inženiringa pozivov?
Ponazorite jih z nekaj vajami.
-->

## Najboljše prakse pri oblikovanju pozivov

Zdaj, ko vemo, kako je mogoče pozive _sestaviti_, lahko začnemo razmišljati, kako jih _oblikovati_ tako, da upoštevajo najboljše prakse. O tem lahko razmišljamo z dveh vidikov – imeti pravo _miselnost_ in uporabljati prave _tehnike_.

### Miselnost pri inženiringu pozivov

Inženiring pozivov je proces poskusov in napak, zato imejte v mislih tri splošna vodila:

1. **Pomembno je poznavanje področja.** Natančnost in ustreznost odgovorov sta odvisni od _področja_ na katerem deluje aplikacija ali uporabnik. Uporabite svojo intuicijo in strokovno znanje s področja, da **še dodatno prilagodite tehnike** Nadalje. Na primer določite _osebnosti, prilagojene posameznim področjem_ v sistemskih pozivih ali uporabite _predloge, prilagojene posameznim področjem_ v uporabniških pozivih. Dodajte dodatno vsebino, ki odraža kontekste posameznih področij, ali uporabite _namige in primere, značilne za posamezna področja_ da model usmerite k znanim vzorcem uporabe.

2. **Pomembno je poznavanje modela.** Vemo, da so modeli po naravi stohastični. Vendar se lahko izvedbe modelov razlikujejo tudi glede na nabor podatkov za učenje, ki ga uporabljajo (vnaprej naučeno znanje), zmogljivosti, ki jih ponujajo (npr. prek API-ja ali SDK-ja) in vrsto vsebine, za katero so optimizirani (npr. koda, slike ali besedilo). Spoznajte prednosti in omejitve modela, ki ga uporabljate, in to znanje uporabite za _določanje prednosti nalog_ ali pripravo _prilagojenih predlog_ optimiziranih za zmogljivosti modela.

3. **Pomembna sta iterativno izboljševanje in preverjanje.** Modeli se hitro razvijajo, prav tako pa tudi tehnike inženiringa pozivov. Kot strokovnjak za področje imate morda dodaten kontekst ali merila _za vašo_ specifično aplikacijo, ki morda ne veljajo za širšo skupnost. Uporabite orodja in tehnike inženiringa pozivov za hiter začetek sestavljanja pozivov, nato pa rezultate iterativno izboljšujte in preverjajte z lastno intuicijo ter strokovnim znanjem s področja. Zabeležite svoja spoznanja in ustvarite **bazo znanja** (npr. knjižnice pozivov) ki jo lahko drugi uporabijo kot novo izhodišče za hitrejše prihodnje iteracije.

## Najboljše prakse

Zdaj si oglejmo običajne najboljše prakse, ki jih priporočajo strokovnjaki iz organizacij [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) in [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Kaj                              | Zakaj                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Ocenite najnovejše modele.       | Nove generacije modelov bodo verjetno zmogljivejše in kakovostnejše, vendar lahko povzročijo tudi višje stroške. Ocenite njihov vpliv in se nato odločite o prehodu.                                                                                |
| Ločite navodila in kontekst   | Preverite, ali vaš ponudnik/modela določa _ločila_ za jasnejše razlikovanje med navodili ter primarno in sekundarno vsebino. Tako lahko modeli natančneje določijo uteži žetonov.                                                         |
| Bodite natančni in jasni             | Podrobneje opišite želeni kontekst, rezultat, dolžino, obliko, slog itd. Tako boste izboljšali kakovost in doslednost odgovorov. Postopke zapišite v predloge za ponovno uporabo.                                                          |
| Bodite opisni in uporabite primere      | Modeli se lahko bolje odzovejo na pristop »pokaži in povej«. Začnite s `zero-shot` pristopom, pri katerem podate navodilo (vendar ne navedete primerov) nato pa poskusite `few-shot` z izboljšavo: navedite nekaj primerov želenega izhoda. Uporabite analogije. |
| Uporabite namige za začetek dokončanja | Usmerite model k želenemu rezultatu tako, da mu podate začetne besede ali besedne zveze, ki jih lahko uporabi kot izhodišče za odgovor.                                                                                                               |
| Poudarite bistveno                       | Včasih boste morali modelu isto stvar ponoviti. Navodila podajte pred primarno vsebino in za njo, uporabite navodilo in namig itd. Z iterativnim izboljševanjem in preverjanjem ugotovite, kaj deluje.                                                         |
| Vrstni red je pomemben                     | Vrstni red, v katerem modelu predstavite informacije, lahko vpliva na izhod, tudi pri učnih primerih, zaradi pristranskosti do novejših informacij. Preizkusite različne možnosti in ugotovite, kaj najbolje deluje.                                                               |
| Modelu ponudite izhod v sili           | Modelu podajte _rezervni_ odgovor, ki ga lahko poda, če naloge iz kakršnega koli razloga ne more dokončati. Tako lahko zmanjšate možnost, da bi model ustvaril lažne ali izmišljene odgovore.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Tako kot pri vseh najboljših praksah ne pozabite, da _se lahko rezultati razlikujejo_ glede na model, nalogo in področje. Uporabite jih kot izhodišče in nato z iterativnim izboljševanjem poiščite najboljšo rešitev zase. Ko bodo na voljo novi modeli in orodja, redno znova ocenjujte svoj proces inženiringa pozivov, pri čemer se osredotočite na razširljivost procesa in kakovost odgovorov.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Naloga

Čestitamo! Prišli ste do konca lekcije! Čas je, da nekatere od teh konceptov in tehnik preizkusite na konkretnih primerih!

Za nalogo bomo uporabili zvezek Jupyter Notebook z vajami, ki jih lahko rešujete interaktivno. Zvezek lahko razširite tudi z lastnimi celicami Markdown in Code ter sami raziskujete zamisli in tehnike.

### Za začetek ustvarite razcep repozitorija, nato pa

- (Priporočeno) zaženite GitHub Codespaces
- (Druga možnost) je, da klonirate repozitorij v svojo napravo in ga uporabite z Docker Desktop
- (Druga možnost) je, da zvezek odprete v okolju za izvajanje zvezkov po svoji izbiri.

### Nato nastavite spremenljivke okolja

- Kopirajte datoteko `.env.copy` v korenski mapi repozitorija v `.env` in izpolnite `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` ter `AZURE_OPENAI_DEPLOYMENT` vrednosti. Vrnite se v [razdelek Learning Sandbox](#learning-sandbox) za navodila.

### Nato odprite zvezek Jupyter Notebook

- Izberite jedro izvajalnega okolja. Če uporabljate možnosti 1 ali 2, izberite **Python (tečaj GenAI)**, jedro Python 3.14.11, ki ga zagotavlja razvojni vsebnik.

Zdaj lahko začnete reševati vaje. Upoštevajte, da tukaj ni _pravilnih in napačnih_ odgovorov – preizkušate različne možnosti s poskusi in napakami ter razvijate intuicijo o tem, kaj deluje za določen model in področje uporabe.

_Zato ta lekcija ne vsebuje odsekov z rešitvami kode. Namesto tega bo zvezek vseboval celice Markdown z naslovom »My Solution:«, ki prikazujejo primer izhoda.._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Preverjanje znanja

Kateri od naslednjih pozivov sledi nekaterim razumnim najboljšim praksam?

1. Pokaži mi sliko rdečega avtomobila
2. Pokaži mi sliko rdečega avtomobila znamke Volvo in modela XC90, parkiranega ob pečini ob sončnem zahodu
3. Pokaži mi sliko rdečega avtomobila znamke Volvo in modela XC90

A: 2, to je najboljši poziv, saj vsebuje podrobnosti o tem »kaj« in je zelo konkreten (ne gre le za poljuben avtomobil, temveč za avtomobil določene znamke in modela) opisuje pa tudi celotno okolje. Naslednji najboljši je poziv 3, saj vsebuje tudi veliko opisa.

## 🚀 Izziv

Poskusite uporabiti tehniko »namiga« pri pozivu: Dopolnite stavek »Pokaži mi sliko rdečega avtomobila znamke Volvo in «. S čim se odzove model in kako bi poziv izboljšali?

## Odlično opravljeno! Nadaljujte z učenjem

Želite izvedeti več o različnih konceptih inženiringa pozivov? Obiščite stran za [nadaljnje učenje](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in poiščite druge odlične vire o tej temi.

Pojdite na lekcijo 5, kjer si bomo ogledali [napredne tehnike oblikovanja pozivov](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->