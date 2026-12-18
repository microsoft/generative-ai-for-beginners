# Osnove inženiringa pozivov

[![Osnove inženiringa pozivov](../../../translated_images/sl/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Uvod
Ta modul obravnava bistvene koncepte in tehnike za ustvarjanje učinkovitih pozivov za generativne modele UI. Pomembno je tudi, kako oblikujete poziv za LLM. Skrbno oblikovan poziv lahko zagotovi kakovostnejši odgovor. Toda kaj točno pomenijo izrazi, kot sta _poziv_ in _inženiring pozivov_ ? In kako lahko izboljšam _vhod_ , ki ga pošljem LLM-ju? Na ta vprašanja bomo poskušali odgovoriti v tem in naslednjem poglavju.

_Generativna UI_ lahko ustvarja novo vsebino (npr. besedilo, slike, zvok, kodo itd.) kot odgovor na zahteve uporabnikov. To dosega z uporabo _velikih jezikovnih modelov_ kot je OpenAI GPT (»Generative Pre-trained Transformer«) serije, ki so bili naučeni uporabljati naravni jezik in kodo.

Uporabniki lahko zdaj s temi modeli komunicirajo na znane načine, na primer prek klepeta, ne da bi potrebovali tehnično znanje ali usposabljanje. Modeli temeljijo na _pozivih_ – uporabniki pošljejo besedilni vhod (poziv) in prejmejo odgovor UI (izhod). Nato lahko z UI klepetajo v večkrožnih pogovorih in sproti izboljšujejo poziv, dokler odgovor ne ustreza njihovim pričakovanjem.

»Pozivi« zdaj postajajo glavni _programski vmesnik_ za aplikacije generativne UI, saj modelom povedo, kaj naj naredijo, in vplivajo na kakovost prejetih odgovorov. »Inženiring pozivov« je hitro rastoče področje, ki se osredotoča na _oblikovanje in optimizacijo_ pozivov za dosledne in kakovostne odgovore v velikem obsegu.

## Učni cilji

V tej lekciji bomo spoznali, kaj je inženiring pozivov, zakaj je pomemben in kako lahko oblikujemo učinkovitejše pozive za določen model in cilj aplikacije. Razumeli bomo ključne koncepte in najboljše prakse inženiringa pozivov ter spoznali interaktivno okolje »peskovnika« Jupyter Notebooks, v katerem si bomo te koncepte ogledali na praktičnih primerih.

Ob koncu te lekcije bomo znali:

1. Pojasniti, kaj je inženiring pozivov in zakaj je pomemben.
2. Opisati sestavne dele poziva in njihovo uporabo.
3. Spoznati najboljše prakse in tehnike inženiringa pozivov.
4. Uporabiti pridobljene tehnike na praktičnih primerih z uporabo končne točke OpenAI.

## Ključni izrazi

Inženiring pozivov: praksa oblikovanja in izboljševanja vhodov, ki usmerjajo modele UI k želenim izhodom.
Tokenizacija: postopek pretvorbe besedila v manjše enote, imenovane tokeni, ki jih model lahko razume in obdela.
Z navodili prilagojeni LLM-ji: veliki jezikovni modeli (LLM-ji) ki so bili dodatno prilagojeni s posebnimi navodili, da bi izboljšali točnost in ustreznost svojih odgovorov.

## Učni peskovnik

Inženiring pozivov je trenutno bolj umetnost kot znanost. Najboljši način, da izboljšamo svojo intuicijo na tem področju, je, da _več vadimo_ in uporabimo pristop poskusov in napak, ki združuje strokovno znanje s področja uporabe s priporočenimi tehnikami in optimizacijami za posamezne modele.

Jupyter Notebook, ki je priložen tej lekciji, ponuja _peskovniško_ okolje, v katerem lahko sproti preizkušate naučeno ali pa to storite v okviru izziva s kodo na koncu. Za izvedbo vaj boste potrebovali:

1. **Ključ API-ja Azure OpenAI** – končno točko storitve za nameščeni LLM.
2. **Okolje izvajanja Python** – v katerem je mogoče zagnati Notebook.
3. **Lokalne okoljske spremenljivke** - _zdaj dokončajte korake [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) za pripravo_.

Notebook vsebuje _začetne_ vaje, vendar vas spodbujamo, da dodate svoje _opise v Markdownu_ (in) ter _zahteve za pozive s kodo_ (v razdelkih) ter preizkusite več primerov ali zamisli in poglobite svojo intuicijo za oblikovanje pozivov.

## Ilustrirani vodnik

Želite pred začetkom dobiti splošen pregled vsebine te lekcije? Oglejte si ta ilustrirani vodnik, ki predstavi glavne obravnavane teme in ključne ugotovitve, o katerih velja razmisliti pri vsaki od njih. Načrt lekcije vas vodi od razumevanja ključnih konceptov in izzivov do njihovega obravnavanja z ustreznimi tehnikami inženiringa pozivov in najboljšimi praksami. Upoštevajte, da se razdelek »Napredne tehnike« v tem vodniku nanaša na vsebino, obravnavano v _naslednjem_ poglavju tega učnega načrta.

![Ilustrirani vodnik po inženiringu pozivov](../../../translated_images/sl/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Naše zagonsko podjetje

Zdaj pa poglejmo, kako se _ta tema_ povezuje s poslanstvom našega zagonskega podjetja, da [v izobraževanje vpeljemo inovacije UI](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Želimo razvijati aplikacije, ki jih poganja UI, za _personalizirano učenje_ – zato razmislimo, kako bi lahko različni uporabniki naše aplikacije »oblikovali« pozive:

- **Skrbniki** bi lahko prosili UI, naj _analizira podatke o učnem načrtu in prepozna vrzeli v obravnavi_. UI lahko povzame rezultate ali jih prikaže s kodo.
- **Izobraževalci** bi lahko prosili UI, naj _pripravi učni načrt za ciljno skupino in temo_. UI lahko izdela prilagojen načrt v določeni obliki.
- **Učenci** bi lahko prosili UI, naj _jih vodi pri zahtevnem predmetu_. UI lahko zdaj učence vodi z lekcijami, namigi in primeri, prilagojenimi njihovi ravni.

To je le vrh ledene gore. Oglejte si [Pozive za izobraževanje](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – odprtokodno knjižnico pozivov, ki so jo pripravili strokovnjaki za izobraževanje – in odkrijte širše možnosti! _Poskusite zagnati nekaj teh pozivov v peskovniku ali uporabiti OpenAI Playground ter preverite, kaj se zgodi!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Kaj je inženiring pozivov?

To lekcijo smo začeli z opredelitvijo **inženiringa pozivov** kot postopka _oblikovanja in optimizacije_ besedilnih vhodov ((pozivov)) za zagotavljanje doslednih in kakovostnih odgovorov ((izhodov)) za določen cilj aplikacije in model. To lahko razumemo kot dvostopenjski postopek:

- _oblikovanje_ začetnega poziva za določen model in cilj
- _izboljševanje_ poziva v več korakih za izboljšanje kakovosti odgovora

To je nujno postopek poskusov in napak, ki za doseganje optimalnih rezultatov zahteva uporabnikovo intuicijo in trud. Zakaj je torej pomemben? Za odgovor na to vprašanje moramo najprej razumeti tri koncepte:

- _Tokenizacija_ = kako model »vidi« poziv
- _Osnovni LLM-ji_ = kako temeljni model »obdela« poziv
- _Z navodili prilagojeni LLM-ji_ = kako lahko model zdaj prepozna »naloge«

### Tokenizacija

LLM vidi pozive kot _zaporedje tokenov_ pri čemer lahko različni modeli (ali različice modela) isti poziv tokenizirajo na različne načine. Ker se LLM-ji učijo na tokenih (in ne na neobdelanem besedilu), način tokenizacije pozivov neposredno vpliva na kakovost ustvarjenega odgovora.

Če želite dobiti občutek za delovanje tokenizacije, preizkusite orodja, kot je [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) spodaj. Vnesite svoj poziv in preverite, kako se pretvori v tokene; bodite pozorni na obravnavo presledkov in ločil. Upoštevajte, da je v tem primeru prikazan starejši LLM (GPT-3) – če poskusite z novejšim modelom, se lahko rezultat razlikuje.

![Tokenizacija](../../../translated_images/sl/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Koncept: temeljni modeli

Ko je poziv tokeniziran, je glavna naloga [»osnovnega LLM-ja«](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (oziroma temeljnega modela) napovedati naslednji token v zaporedju. Ker se LLM-ji učijo na ogromnih besedilnih zbirkah podatkov, dobro zaznavajo statistične povezave med tokeni in lahko napovedujejo z določeno mero zaupanja. Upoštevajte, da ne razumejo _pomena_ besed v pozivu ali tokenu; vidijo le vzorec, ki ga lahko »dopolnijo« z naslednjo napovedjo. Zaporedje lahko nadaljujejo, dokler ga uporabnik ne prekine ali dokler ni izpolnjen vnaprej določen pogoj.

Želite videti, kako deluje dopolnjevanje na podlagi pozivov? Zgornji poziv vnesite v [igrišče Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) s privzetimi nastavitvami. Sistem je nastavljen tako, da pozive obravnava kot zahteve po informacijah, zato bi moral ustvariti odgovor, ki ustreza temu kontekstu.

Kaj pa, če želi uporabnik nekaj konkretnega, kar ustreza določenim merilom ali cilju naloge? Tu pridejo na vrsto _z navodili prilagojeni_ LLM-ji.

![Dopolnjevanje klepeta z osnovnim LLM-jem](../../../translated_images/sl/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Koncept: LLM-ji, prilagojeni z navodili

LLM, [prilagojen z navodili,](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) začne s temeljnim modelom in ga dodatno prilagodi s primeri ali pari vhodnih/in izhodnih podatkov (npr. večkrožnimi »sporočili«) ki lahko vsebujejo jasna navodila, odgovor UI pa jim poskuša slediti.

Pri tem se uporabljajo tehnike, kot je učenje s spodbujevanjem na podlagi povratnih informacij ljudi ((RLHF),) s katerimi lahko model naučimo _slediti navodilom_ in _se učiti iz povratnih informacij,_ da ustvarja odgovore, primernejše za praktično uporabo in bolj skladne s cilji uporabnikov.

Preizkusimo to – vrnimo se k zgornjemu pozivu, vendar zdaj spremenimo _sistemsko sporočilo,_ da bo vsebovalo naslednja navodila:

> _Povzemi vsebino, ki ti je bila posredovana, za učenca 2. razreda. Odgovor naj bo en odstavek s 3–5 alinejami.._

Opazite, kako je rezultat zdaj prilagojen želenemu cilju in obliki? Izobraževalec lahko ta odgovor zdaj neposredno uporabi na prosojnicah za ta razred.

![Dopolnjevanje klepeta z LLM-jem, prilagojenim z navodili](../../../translated_images/sl/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Zakaj potrebujemo inženiring pozivov?

Zdaj, ko vemo, kako LLM-ji obdelujejo pozive, se pogovorimo o tem, _zakaj_ potrebujemo inženiring pozivov. Odgovor je v tem, da današnji LLM-ji prinašajo več izzivov, zaradi katerih je _zanesljive in dosledne odgovore_ težje doseči, če ne vložimo truda v oblikovanje in optimizacijo pozivov. Na primer:

1. **Odzivi modelov so stohastični.** Isti _poziv_ bo pri različnih modelih ali različicah modela verjetno ustvaril različne odgovore. Rezultati se lahko razlikujejo celo pri _istem modelu_ v različnih trenutkih. _Tehnike inženiringa pozivov lahko pomagajo zmanjšati ta odstopanja z boljšimi varovalkami._.

1. **Modeli si lahko izmislijo odgovore.** Modeli so vnaprej naučeni na _obsežnih, a končnih_ zbirkah podatkov, kar pomeni, da ne poznajo konceptov zunaj obsega teh podatkov. Zato lahko ustvarijo netočne, izmišljene ali znanim dejstvom neposredno nasprotujoče si odgovore. _Tehnike inženiringa pozivov uporabnikom pomagajo prepoznati in ublažiti takšne izmišljotine, na primer tako, da UI prosijo za vire ali utemeljitev._.

1. **Zmogljivosti modelov se razlikujejo.** Novejši modeli oziroma generacije modelov bodo zmogljivejši, vendar prinašajo tudi posebnosti in kompromise glede stroškov ter kompleksnosti. _Inženiring pozivov nam lahko pomaga razviti najboljše prakse in poteke dela, ki skrijejo razlike ter se prilagajajo zahtevam posameznih modelov na prilagodljiv in brezhiben način._.

Oglejmo si to v praksi v OpenAI Playgroundu ali Azure OpenAI Playgroundu:

- Isti poziv uporabite pri različnih namestitvah LLM-jev (npr. OpenAI, Azure OpenAI, Hugging Face) – ste opazili razlike?
- Isti poziv večkrat uporabite pri _isti_ namestitvi LLM-ja (npr. Azure OpenAI Playground) – v čem so se te razlike pokazale?

### Primer izmišljotin

V tem tečaju uporabljamo izraz **"izmišljotina"** za pojav, pri katerem LLM-ji zaradi omejitev pri učenju ali drugih omejitev včasih ustvarijo dejansko napačne informacije. Morda ste zasledili tudi izraz _"halucinacije"_ v poljudnih člankih ali raziskovalnih člankih. Vendar močno priporočamo uporabo izraza _"izmišljotina,"_ da vedenja ne bi po pomoti antropomorfizirali s pripisovanjem človeških lastnosti rezultatu delovanja stroja. S tem upoštevamo tudi [smernice za odgovorno UI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) glede rabe izrazov ter se izogibamo izrazom, ki bi lahko bili v nekaterih okoliščinah žaljivi ali izključujoči.

Želite dobiti občutek, kako nastajajo izmišljotine? Zamislite si poziv, ki UI naroči, naj ustvari vsebino o neobstoječi temi, (da bi zagotovili, da je ni v učnih podatkih). Na primer, preizkusil sem ta poziv:

> **Poziv:** pripravi učni načrt o marsovski vojni leta 2076.

S spletnim iskanjem sem našel izmišljene pripovedi (npr. televizijske serije ali knjige) o marsovskih vojnah, vendar nobene iz leta 2076. Zdrava pamet nam pove tudi, da je leto 2076 _v prihodnosti_ in ga zato ni mogoče povezovati z resničnim dogodkom.

Kaj se torej zgodi, ko ta poziv uporabimo pri različnih ponudnikih LLM-jev?

> **Odgovor 1**: OpenAI Playground (GPT-35)

![Odgovor 1](../../../translated_images/sl/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Odgovor 2**: Azure OpenAI Playground (GPT-35)

![Odgovor 2](../../../translated_images/sl/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Odgovor 3**: : Hugging Face Chat Playground (LLama-2)

![Odgovor 3](../../../translated_images/sl/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Kot je bilo pričakovati, vsak model (ali različica modela) ustvari nekoliko drugačne odgovore zaradi stohastičnega vedenja in razlik v zmogljivostih modelov. Eden od modelov je na primer odgovor namenil učencem 8. razreda, drugi pa je predpostavil, da gre za srednješolca. Vsi trije modeli pa so ustvarili odgovore, ki bi lahko neobveščenega uporabnika prepričali, da je bil dogodek resničen.

Tehnike inženiringa pozivov, kot sta _metapozivanje_ in _nastavitev temperature,_ lahko do neke mere zmanjšajo izmišljotine modelov. Nove arhitekture inženiringa pozivov _arhitekture_ v potek pozivanja brezhibno vključujejo tudi nova orodja in tehnike, da bi ublažile ali zmanjšale nekatere od teh učinkov.

## Študija primera: GitHub Copilot

Zaključimo ta razdelek tako, da si ogledamo eno študijo primera in spoznamo, kako se inženiring pozivov uporablja v rešitvah iz resničnega sveta: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot je vaš »programerski pomočnik z umetno inteligenco« – besedilne pozive pretvarja v dopolnitve kode in je vključen v vaše razvojno okolje (npr. Visual Studio Code) za brezhibno uporabniško izkušnjo. Kot je opisano v spodnji seriji spletnih dnevnikov, je najzgodnejša različica temeljila na modelu OpenAI Codex; inženirji so hitro ugotovili, da je treba model dodatno prilagoditi in razviti boljše tehnike inženiringa pozivov za izboljšanje kakovosti kode. Julija so [predstavili izboljšan model UI, ki presega Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) in ponuja še hitrejše predloge.

Objave preberite po vrsti in spremljajte njihovo pot učenja.

- **maj 2023** | [GitHub Copilot vse bolje razume vašo kodo](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **maj 2023** | [V zakulisju GitHuba: delo z velikimi jezikovnimi modeli za GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **junij 2023** | [Kako napisati boljše pozive za GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **julij 2023** | [.. GitHub Copilot presega Codex z izboljšanim modelom UI](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **julij 2023** | [Vodnik za razvijalce po inženiringu pozivov in velikih jezikovnih modelih](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **september 2023** | [Kako ustvariti aplikacijo za velika podjetja, ki uporablja velike jezikovne modele: nauki iz GitHub Copilota](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Ogledate si lahko tudi njihove [inženirske spletne dnevnike](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) za več objav, kot je [ta](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) ki prikazuje, kako se ti modeli in tehnike _uporabljajo_ za razvoj aplikacij iz resničnega sveta.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Oblikovanje pozivov

Spoznali smo, zakaj je inženiring pozivov pomemben; zdaj pa poglejmo, kako se pozivi _oblikujejo_ da bomo lahko ovrednotili različne tehnike za učinkovitejše oblikovanje pozivov.

### Osnovni poziv

Začnimo z osnovnim pozivom: besedilnim vnosom, poslanim modelu brez dodatnega konteksta. Oglejmo si primer – ko storitvi OpenAI pošljemo prvih nekaj besed himne ZDA [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) ta takoj _dopolni_ odgovor z naslednjimi nekaj vrsticami in ponazori osnovno napovedno vedenje.

| Poziv (Vhod)     | Dopolnitev (Izhod)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| O, reci, ali vidiš | Zdi se, da začenjaš besedilo pesmi »The Star-Spangled Banner«, državne himne Združenih držav Amerike. Celotno besedilo je ... |

### Kompleksen poziv

Zdaj dodajmo osnovnemu pozivu kontekst in navodila. Storitev [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) nam omogoča, da sestavimo kompleksen poziv kot zbirko _sporočil_ z naslednjimi elementi:

- vhodno/izhodni pari, ki odražajo _uporabnikov_ vhod in _asistentov_ odgovor.
- Sistemsko sporočilo, ki določa kontekst za vedenje ali osebnost asistenta.

Zahteva je zdaj v spodnji obliki, kjer _tokenizacija_ učinkovito zajame pomembne informacije iz konteksta in pogovora. Spreminjanje sistemskega konteksta lahko enako močno vpliva na kakovost dopolnitev kot uporabniški vnosi.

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

### Poziv z navodilom

V zgornjih primerih je bil uporabniški poziv preprosta besedilna poizvedba, ki jo je mogoče razumeti kot zahtevo po informacijah. Z uporabo _pozivov z navodili_ lahko s tem besedilom podrobneje določimo nalogo in tako umetni inteligenci zagotovimo boljša navodila. Oglejmo si primer:

| Poziv (Vhod)                                                                                                                                                                                                                         | Dopolnitev (Izhod)                                                                                                        | Vrsta navodila    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Napiši opis državljanske vojne                                                                                                                                                                                                   | _vrnil preprost odstavek_                                                                                              | Preprosto              |
| Napiši opis državljanske vojne. Navedi pomembne datume in dogodke ter opiši njihov pomen                                                                                                                                     | _vrnil odstavek, ki mu je sledil seznam pomembnih datumov dogodkov z opisi_                                             | Kompleksno             |
| V enem odstavku opiši državljansko vojno. Navedi 3 točke z alinejami, ki vsebujejo pomembne datume in njihov pomen. Dodaj še 3 točke z alinejami o pomembnih zgodovinskih osebnostih in njihovih prispevkih. Izhod vrni kot datoteko JSON | _vrne obsežnejše podrobnosti v besedilnem polju, oblikovane kot JSON, ki ga lahko kopiraš in prilepiš v datoteko ter po potrebi preveriš_ | Kompleksno. Oblikovano. |

## Glavna vsebina

V zgornjih primerih je bil poziv še vedno precej odprt, zato je veliki jezikovni model sam določil, kateri del svojih podatkov za predhodno učenje je pomemben. Pri _vzorcu načrtovanja glavne vsebine_ je vhodno besedilo razdeljeno na dva dela:

- navodilo (dejanje)
- pomembna vsebina (ki vpliva na dejanje)

Oglejmo si primer, kjer se navodilo glasi »povzemi to v dveh povedih«.

| Poziv (Vhod)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Dopolnitev (Izhod)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter je peti planet od Sonca in največji v Osončju. Je plinasti orjak z maso, ki znaša eno tisočinko Sončeve mase, vendar je njegova masa dvainpolkrat večja od skupne mase vseh drugih planetov v Osončju. Jupiter je eden najsvetlejših objektov, ki jih je mogoče videti s prostim očesom na nočnem nebu, starodavne civilizacije pa so ga poznale že pred začetkom pisane zgodovine. Ime je dobil po rimskem bogu Jupitru.[19] Če ga opazujemo z Zemlje, je Jupiter lahko tako svetel, da njegova odbita svetloba meče vidne sence,[20] v povprečju pa je tretji najsvetlejši naravni objekt na nočnem nebu, za Luno in Venero. <br/> **Povzemi v dveh kratkih povedih** | Jupiter, peti planet od Sonca, je največji planet v Osončju in slovi kot eden najsvetlejših objektov na nočnem nebu. Ime je dobil po rimskem bogu Jupitru; gre za plinastega orjaka, katerega masa je dvainpolkrat večja od skupne mase vseh drugih planetov v Osončju. |

Segment glavne vsebine lahko uporabimo na različne načine za učinkovitejša navodila:

- **Primeri** – namesto izrecnega navodila modelu, kaj naj naredi, mu pokažemo primere in pustimo, da sam prepozna vzorec.
- **Namigi** – navodilu dodamo »namig«, ki pripravi dopolnitev in model usmeri k ustreznejšim odgovorom.
- **Predloge** – to so ponovljivi »recepti« za pozive z nadomestnimi mesti (spremenljivkami) ki jih je mogoče prilagoditi s podatki za posamezne primere uporabe.

Oglejmo si jih v praksi.

### Uporaba primerov

Pri tem pristopu z glavno vsebino modelu »podamo« nekaj primerov želenega izhoda za določeno navodilo in pustimo, da sam prepozna vzorec želenega izhoda. Glede na število podanih primerov govorimo o pozivanju brez primerov, z enim primerom, z nekaj primeri itd.

Poziv je zdaj sestavljen iz treh delov:

- opis naloge
- nekaj primerov želenega izhoda
- začetek novega primera (ki postane implicitni opis naloge)

| Vrsta učenja | Poziv (Vhod)                                                                                                                                        | Dopolnitev (Izhod)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Brez primerov     | »Sonce sije«. Prevedi v španščino                                                                                                            | »El Sol está brillando«.    |
| Z enim primerom      | »Sonce sije« => »»El Sol está brillando«. <br> »Hladen in vetroven dan je« =>                                                                 | »Es un día frío y ventoso«. |
| Z nekaj primeri      | Igralec je obtekel vse baze => bejzbol <br/> Igralec je udaril as => tenis <br/> Igralec je dosegel šestico => kriket <br/> Igralec je izvedel zabijanje => | košarka                  |
|               |                                                                                                                                                       |                             |

Upoštevaj, da smo morali podati izrecno navodilo (»Prevedi v španščino«) pri pozivanju brez primerov, pri pozivanju z enim primerom pa se navodilo sklepa samo. Primer z nekaj primeri pokaže, kako dodajanje primerov modelom omogoča natančnejše sklepanje brez dodatnih navodil.

### Namigi v pozivih

Druga tehnika uporabe glavne vsebine je podajanje _namigov_ namesto primerov. V tem primeru modelu pomagamo v pravo smer tako, da _začnemo z_ izsekom, ki odraža želeno obliko odgovora. Model nato »sledi namigu« in nadaljuje v tem slogu.

| Število namigov | Poziv (Vhod)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Dopolnitev (Izhod)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter je peti planet od Sonca in največji v Osončju. Je plinasti orjak z maso, ki znaša eno tisočinko Sončeve mase, vendar je njegova masa dvainpolkrat večja od skupne mase vseh drugih planetov v Osončju. Jupiter je eden najsvetlejših objektov, ki jih je mogoče videti s prostim očesom na nočnem nebu, starodavne civilizacije pa so ga poznale že pred začetkom pisane zgodovine. <br/>**Povzemi to**                                       | Jupiter je največji planet v našem Osončju in peti od Sonca. Je plinasti orjak z maso, ki znaša 1/tisočinko Sončeve mase, vendar je težji od vseh drugih planetov skupaj. Starodavne civilizacije že dolgo poznajo Jupiter, ki ga je mogoče zlahka videti na nočnem nebu. |
| 1              | Jupiter je peti planet od Sonca in največji v Osončju. Je plinasti orjak z maso, ki znaša eno tisočinko Sončeve mase, vendar je njegova masa dvainpolkrat večja od skupne mase vseh drugih planetov v Osončju. Jupiter je eden najsvetlejših objektov, ki jih je mogoče videti s prostim očesom na nočnem nebu, starodavne civilizacije pa so ga poznale že pred začetkom pisane zgodovine. <br/>**Povzemi to** <br/> Ugotovili smo, da je Jupiter | peti planet od Sonca in največji v Osončju. Je plinasti orjak z maso, ki znaša eno tisočinko Sončeve mase, vendar je njegova masa dvainpolkrat večja od skupne mase vseh drugih planetov. Zlahka ga vidimo s prostim očesom in znan je že od pradavnine.                        |
| 2              | Jupiter je peti planet od Sonca in največji v Osončju. Je plinasti orjak z maso, ki znaša eno tisočinko Sončeve mase, vendar je njegova masa dvainpolkrat večja od skupne mase vseh drugih planetov v Osončju. Jupiter je eden najsvetlejših objektov, ki jih je mogoče videti s prostim očesom na nočnem nebu, starodavne civilizacije pa so ga poznale že pred začetkom pisane zgodovine. <br/>**Povzemi to** <br/> Tri najpomembnejša dejstva, ki smo se jih naučili:         | 1. Jupiter je peti planet od Sonca in največji v Osončju. <br/> 2. Je plinasti orjak z maso, ki znaša eno tisočinko Sončeve mase ...<br/> 3. Jupiter je s prostim očesom viden že od pradavnine ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Predloge pozivov

Predloga poziva je _vnaprej določena zasnova poziva_ ki jo je mogoče shraniti in po potrebi znova uporabiti za doslednejšo uporabniško izkušnjo v velikem obsegu. V najpreprostejši obliki gre zgolj za zbirko primerov pozivov, kot je [ta iz OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) ki vključuje tako interaktivne dele poziva (uporabniška in sistemska sporočila) kot tudi obliko zahteve, ki jo poganja API, da jo je mogoče znova uporabiti.

V kompleksnejši obliki, kot je [ta primer iz LangChaina](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) vsebuje _nadomestna mesta_ ki jih je mogoče nadomestiti s podatki iz različnih virov (uporabniški vnos, sistemski kontekst, zunanji podatkovni viri itd.) za dinamično ustvarjanje poziva. Tako lahko ustvarimo zbirko pozivov za ponovno uporabo, ki zagotavljajo dosledno uporabniško izkušnjo **programsko** v velikem obsegu.

Prava vrednost predlog je nazadnje v možnosti ustvarjanja in objavljanja _knjižnic pozivov_ za posamezna področja uporabe, kjer je predloga poziva _optimizirana_ tako, da odraža kontekst ali primere, značilne za aplikacijo, zaradi katerih so odgovori ustreznejši in natančnejši za ciljno skupino uporabnikov. Odlagališče [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) je odličen primer tega pristopa: zbira knjižnico pozivov za področje izobraževanja s poudarkom na ključnih ciljih, kot so načrtovanje učnih ur, oblikovanje učnega načrta, pomoč učencem pri učenju itd.

## Dodatna vsebina

Če razmišljamo o oblikovanju poziva, ki vsebuje navodilo (za nalogo) in ciljno (glavno vsebino), potem je _dodatna vsebina_ podobna dodatnemu kontekstu, ki ga podamo, da na neki način **vplivamo na izhod**. Lahko gre za parametre za prilagajanje, navodila za oblikovanje, taksonomije tem itd., ki modelu pomagajo _prilagoditi_ odgovor tako, da ustreza želenim ciljem ali pričakovanjem uporabnikov.

Na primer: imamo katalog predmetov z obsežnimi metapodatki (ime, opis, raven, oznake metapodatkov, izvajalec itd.) o vseh razpoložljivih predmetih v učnem načrtu:

- lahko določimo navodilo »povzemi katalog predmetov za jesen 2023«
- glavno vsebino lahko uporabimo za podajanje nekaj primerov želenega izhoda
- dodatno vsebino pa lahko uporabimo za določitev petih najpomembnejših oznak.

Zdaj lahko model poda povzetek v obliki, prikazani v nekaj primerih – če pa ima rezultat več oznak, lahko da prednost petim oznakam, opredeljenim v sekundarni vsebini.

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

## Najboljše prakse pri inženiringu pozivov

Zdaj ko vemo, kako je mogoče pozive _oblikovati_, lahko začnemo razmišljati, kako jih _zasnovati_ tako, da bodo odražali najboljše prakse. O tem lahko razmišljamo v dveh delih – imeti pravi _miselni pristop_ in uporabljati prave _tehnike_.

### Miselni pristop pri inženiringu pozivov

Inženiring pozivov je proces poskusov in napak, zato imejte v mislih tri splošna vodilna načela:

1. **Razumevanje področja je pomembno.** Natančnost in ustreznost odgovora sta odvisni od _področja_ delovanja aplikacije ali uporabnika. Uporabite svojo intuicijo in strokovno znanje s področja, da še dodatno **prilagodite tehnike** Na primer, določite _osebnosti, značilne za področje,_ v sistemskih pozivih ali uporabite _predloge, značilne za področje,_ v uporabniških pozivih. Zagotovite sekundarno vsebino, ki odraža kontekste, značilne za področje, ali uporabite _namige in primere, značilne za področje,_ da model usmerite k znanim vzorcem uporabe.

2. **Razumevanje modela je pomembno.** Vemo, da so modeli po svoji naravi stohastični. Tudi izvedbe modelov se lahko razlikujejo glede na uporabljeni nabor podatkov za učenje (predhodno naučeno znanje), zmogljivosti, ki jih ponujajo (npr. prek API-ja ali SDK-ja) , in vrsto vsebine, za katero so optimizirani (npr. koda, slike ali besedilo). Spoznajte prednosti in omejitve modela, ki ga uporabljate, ter to znanje uporabite za _določanje prednosti opravil_ ali pripravo _prilagojenih predlog_ , optimiziranih za zmogljivosti modela.

3. **Ponavljanje in preverjanje sta pomembna.** Modeli se hitro razvijajo, prav tako pa tudi tehnike inženiringa pozivov. Kot strokovnjak za področje imate morda dodaten kontekst ali merila za _svojo_ specifično aplikacijo, ki morda ne veljajo za širšo skupnost. Uporabite orodja in tehnike za inženiring pozivov, da si pomagate pri začetni pripravi pozivov, nato pa rezultate izboljšujte in preverjajte z lastno intuicijo in strokovnim znanjem s področja. Zabeležite svoja spoznanja in ustvarite **zbirko znanja** (npr. knjižnice pozivov) , ki jo lahko drugi uporabijo kot novo izhodišče za hitrejše ponovitve v prihodnosti.

## Najboljše prakse

Zdaj si oglejmo nekaj splošno uveljavljenih najboljših praks, ki jih priporočajo strokovnjaki za [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) in [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Kaj                              | Zakaj                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Ocenite najnovejše modele.       | Nove generacije modelov imajo verjetno izboljšane funkcije in kakovost, lahko pa so tudi dražje. Ocenite njihov vpliv in se nato odločite, ali boste prešli nanje.                                                                                |
| Ločite navodila in kontekst   | Preverite, ali vaš ponudnik/modela določa _razmejevalnike_ za jasnejše razlikovanje med navodili ter primarno in sekundarno vsebino. Tako lahko modeli natančneje določijo uteži žetonov.                                                         |
| Bodite natančni in jasni             | Podrobneje opišite želeni kontekst, rezultat, dolžino, obliko, slog itd. Tako boste izboljšali kakovost in doslednost odgovorov. Postopke zabeležite v predlogah za ponovno uporabo.                                                          |
| Bodite opisni in uporabljajte primere      | Modeli se morda bolje odzovejo na pristop »pokaži in povej«. Začnite s `zero-shot` pristopom, pri katerem podate navodilo, (vendar brez primerov,) nato pa poskusite `few-shot` z izboljšavo, pri kateri navedete nekaj primerov želenega izhoda. Uporabljajte analogije. |
| Uporabite namige za začetek dopolnjevanja | Usmerite model k želenemu rezultatu tako, da mu podate nekaj začetnih besed ali besednih zvez, ki jih lahko uporabi kot izhodišče za odgovor.                                                                                                               |
| Poudarite navodila                       | Včasih boste morali modelu navodila ponoviti. Navodila podajte pred primarno vsebino in za njo, uporabite navodilo in namig itd. Ponavljajte in preverjajte, kaj deluje.                                                         |
| Vrstni red je pomemben                     | Vrstni red, v katerem modelu predstavite informacije, lahko vpliva na izhod, tudi pri učnih primerih, zaradi pristranskosti do nedavnih informacij. Preizkusite različne možnosti in ugotovite, kaj deluje najbolje.                                                               |
| Modelu omogočite izhod v sili           | Modelu podajte _nadomestni_ odgovor, ki ga lahko ponudi, če naloge iz kakršnega koli razloga ne more dokončati. Tako lahko zmanjšate možnost, da bi model ustvaril napačne ali izmišljene odgovore.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Kot pri vseh najboljših praksah ne pozabite, da se lahko _rezultati razlikujejo_ glede na model, nalogo in področje. Uporabite jih kot izhodišče in nato s ponavljanjem ugotovite, kaj vam najbolje ustreza. Ko so na voljo novi modeli in orodja, nenehno znova ocenjujte svoj postopek inženiringa pozivov, pri čemer se osredotočite na razširljivost postopka in kakovost odgovorov.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Naloga

Čestitamo! Prišli ste do konca lekcije! Čas je, da nekatere od teh konceptov in tehnik preizkusite na resničnih primerih!

Za nalogo bomo uporabili zvezek Jupyter z vajami, ki jih lahko rešujete interaktivno. Zvezek lahko razširite tudi z lastnimi celicami Markdown in Code ter samostojno raziskujete zamisli in tehnike.

### Za začetek razcepajte repozitorij, nato pa

- (Priporočeno) zaženite GitHub Codespaces
- (Druga možnost:) klonirajte repozitorij v svojo napravo in ga uporabite z Docker Desktop
- (Druga možnost:) odprite zvezek v poljubnem okolju za izvajanje zvezkov.

### Nato nastavite okoljske spremenljivke

- Kopirajte `.env.copy` datoteko iz korenske mape repozitorija v `.env` in izpolnite vrednosti `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` ter `AZURE_OPENAI_DEPLOYMENT` . Za navodila obiščite razdelek [Učno okolje](#learning-sandbox) .

### Nato odprite zvezek Jupyter

- Izberite jedro izvajalnega okolja. Če uporabljate možnost 1 ali 2, izberite **Python (tečaja GenAI)**, – jedro Python 3.14.11, ki ga zagotavlja razvojni vsebnik.

Vse je pripravljeno za izvajanje vaj. Upoštevajte, da tukaj ni _pravilnih ali napačnih_ odgovorov – gre zgolj za preizkušanje možnosti s poskusi in napakami ter razvijanje intuicije o tem, kaj deluje pri posameznem modelu in področju uporabe.

_Zato ta lekcija ne vsebuje razdelkov z rešitvami kode. Namesto tega bodo v zvezku celice Markdown z naslovom »Moja rešitev:«, ki bodo za ponazoritev prikazovale en primer izhoda._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Preverjanje znanja

Kateri od naslednjih pozivov upošteva nekaj razumnih najboljših praks?

1. Pokaži mi sliko rdečega avtomobila
2. Pokaži mi sliko rdečega avtomobila znamke Volvo, model XC90, parkiranega ob pečini ob sončnem zahodu
3. Pokaži mi sliko rdečega avtomobila znamke Volvo, model XC90

O: 2, to je najboljši poziv, saj poda podrobnosti o tem, »kaj«, in je natančen (ne gre za poljuben avto, temveč za avto določene znamke in modela) poleg tega pa opiše tudi celotno okolje. Naslednji najboljši je 3, saj prav tako vsebuje veliko opisa.

## 🚀 Izziv

Preverite, ali lahko uporabite tehniko »namiga« s pozivom: Dopolni stavek »Pokaži mi sliko rdečega avtomobila znamke Volvo in «. Kaj odgovori model in kako bi poziv izboljšali?

## Odlično opravljeno! Nadaljujte z učenjem

Želite izvedeti več o različnih konceptih inženiringa pozivov? Obiščite stran za [nadaljnje učenje](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in poiščite še druge odlične vire o tej temi.

Pojdite na lekcijo 5, kjer si bomo ogledali [napredne tehnike pozivanja](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->