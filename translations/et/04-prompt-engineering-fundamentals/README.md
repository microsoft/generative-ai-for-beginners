# Viipade koostamise alused

[![Viipade koostamise alused](../../../translated_images/et/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Sissejuhatus
Selles moodulis käsitleme generatiivse tehisintellekti mudelite jaoks tõhusate viipade loomise põhimõisteid ja tehnikaid. Tähtis on ka see, kuidas sa LLM-ile viiba kirjutad. Hoolikalt koostatud viibaga võib saada kvaliteetsema vastuse. Aga mida täpselt tähendavad sellised mõisted nagu _viip_ ja _viipade koostamine_ ? Ja kuidas parandada viiba _sisendit_ , mille LLM-ile saadan? Neile küsimustele püüame vastata selles ja järgmises peatükis.

_Generatiivne tehisintellekt_ suudab kasutaja päringutele vastuseks luua uut sisu (nt teksti, pilte, heli, koodi jne) Selleks kasutab see _suuri keelemudeleid_ nagu OpenAI GPT ((„Generative Pre-trained Transformer“ ehk generatiivne eeltreenitud transformaator)) seeriat, mis on treenitud töötlema loomulikku keelt ja koodi.

Kasutajad saavad nüüd nende mudelitega tuttaval viisil, näiteks vestluse kaudu suhelda, ilma tehniliste teadmisteta või koolituseta. Mudelid on _viibapõhised_ – kasutajad saadavad tekstisisendi ehk (viiba) ja saavad vastuseks tehisintellekti loodud vastuse ehk (täienduse). Seejärel saavad nad tehisintellektiga korduvalt mitmevoorulises vestluses suhelda ja viipa täpsustada, kuni vastus vastab nende ootustele.

Viipadest saavad nüüd generatiivse tehisintellekti rakenduste peamised _programmeerimisliidesed_ , mis annavad mudelitele juhiseid ja mõjutavad saadud vastuste kvaliteeti. „Viipade koostamine“ on kiiresti kasvav uurimisvaldkond, mis keskendub viipade _kujundamisele ja optimeerimisele_ et tagada järjepidevad ja kvaliteetsed vastused suures mahus.

## Õpieesmärgid

Selles õppetunnis saame teada, mis on viipade koostamine, miks see on oluline ning kuidas koostada tõhusamaid viipasid konkreetse mudeli ja rakenduse eesmärgi jaoks. Õpime tundma viipade koostamise põhimõisteid ja häid tavasid ning uurime interaktiivset Jupyter Notebooks „liivakasti“ keskkonda, kus näeme nende rakendamist päris näidete abil.

Selle õppetunni lõpuks oskame:

1. selgitada, mis on viipade koostamine ja miks see on oluline;
2. kirjeldada viiba komponente ja nende kasutamist;
3. õppida viipade koostamise häid tavasid ja tehnikaid;
4. rakendada õpitud tehnikaid päris näidetele OpenAI lõpp-punkti abil.

## Põhimõisted

Viipade koostamine: sisendite kavandamine ja täiustamine, et suunata tehisintellekti mudeleid soovitud väljundite loomisele.
Tokeniseerimine: teksti teisendamine väiksemateks ühikuteks ehk tokeniteks, mida mudel suudab mõista ja töödelda.
Juhiste järgi häälestatud LLM-id: suured keelemudelid ((LLM-id)) , mida on vastuste täpsuse ja asjakohasuse parandamiseks täiendavalt konkreetsete juhiste järgi häälestatud.

## Õppekeskkond

Praegu on viipade koostamine pigem kunst kui teadus. Parim viis selles valdkonnas vaistu arendamiseks on _rohkem harjutada_ ning kasutada katse-eksituse meetodit, ühendades valdkonna teadmised soovitatud tehnikate ja konkreetse mudeli jaoks kohandatud optimeerimisega.

Selle õppetunniga kaasas olev Jupyter Notebook pakub _liivakasti_ keskkonda, kus saad õpitut kohe katsetada või teha seda õppetunni lõpus oleva koodiülesande osana. Harjutuste käivitamiseks läheb vaja järgmist:

1. **Azure OpenAI API võtit** – juurutatud LLM-i teenuse lõpp-punkti.
2. **Pythoni käituskeskkonda** – milles Notebooki käivitada.
3. **Kohalikke keskkonnamuutujaid** - _Tee nüüd [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) toimingud, et ette valmistuda_.

Notebook sisaldab _algaja_ harjutusi, kuid soovitame lisada ka enda _Markdowni_ (kirjeldusi) ja _koodi_ (viibapäringute) jaotisi, et katsetada rohkem näiteid ja ideid ning arendada oma viipade kujundamise vaistu.

## Illustreeritud juhend

Kas soovid enne süvenemist saada ülevaate sellest, mida see õppetund hõlmab? Vaata illustreeritud juhendit, mis annab ülevaate käsitletavatest põhiteemadest ja iga teema olulisematest mõtetest. Õppetunni teekonnal tutvud esmalt põhimõistete ja probleemidega ning seejärel asjakohaste viipade koostamise tehnikate ja heade tavadega. Pane tähele, et juhendi jaotis „Täiustatud tehnikad“ käsitleb selle õppekava _järgmises_ peatükis leiduvat sisu.

![Illustreeritud juhend viipade koostamise kohta](../../../translated_images/et/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Meie idufirma

Räägime nüüd sellest, kuidas _see teema_ seostub meie idufirma eesmärgiga [tuua haridusse tehisintellekti uuendusi](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Soovime luua tehisintellektil põhinevaid rakendusi _isikupärastatud õppimiseks_ – mõtleme seega, kuidas meie rakenduse eri kasutajad võiksid viipasid „kujundada“:

- **Administraatorid** võivad paluda tehisintellektil _õppekava andmeid analüüsida, et leida lüngad käsitluses_. Tehisintellekt saab tulemused kokku võtta või neid koodi abil visualiseerida.
- **Õpetajad** võivad paluda tehisintellektil _koostada tunnikava kindlale sihtrühmale ja teemal_. Tehisintellekt saab koostada kohandatud kava määratud vormingus.
- **Õpilased** võivad paluda tehisintellektil _juhendada neid keerulises õppeaines_. Tehisintellekt saab nüüd õpilasi juhendada tundide, vihjete ja näidetega, mis on kohandatud nende tasemele.

See on vaid jäämäe tipp. Vaata [hariduse viipasid](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – haridusvaldkonna ekspertide koostatud avatud lähtekoodiga viipade kogu –, et saada võimalustest laiem ülevaade! _Proovi mõnda neist viipadest liivakastis või OpenAI Playgroundis, et näha, mis juhtub!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Mis on viipade koostamine?

Alustasime seda õppetundi määratlusega, mille järgi on **viipade koostamine** protsess, mille käigus _kujundatakse ja optimeeritakse_ tekstisisendeid ehk (viipasid) järjepidevate ja kvaliteetsete vastuste ehk (täienduste) saamiseks konkreetse rakenduse eesmärgi ja mudeli jaoks. Seda võib vaadelda kaheetapilise protsessina:

- _kujundatakse_ esialgne viip kindla mudeli ja eesmärgi jaoks
- _täiustatakse_ viipa järk-järgult, et parandada vastuse kvaliteeti

See on paratamatult katse-eksituse protsess, mis nõuab kasutajalt vaistu ja pingutust, et saada parimaid tulemusi. Miks see siis oluline on? Sellele küsimusele vastamiseks peame esmalt mõistma kolme mõistet:

- _Tokeniseerimine_ = kuidas mudel viipa „näeb“
- _Põhi-LLM-id_ = kuidas baasmudel viipa „töötleb“
- _Juhiste järgi häälestatud LLM-id_ = kuidas mudel oskab nüüd „ülesandeid“ näha

### Tokeniseerimine

LLM näeb viipasid kui _tokenite jada_ mille puhul eri mudelid (või sama mudeli eri versioonid) võivad sama viiba erinevalt tokeniseerida. Kuna LLM-e treenitakse tokenitega (mitte töötlemata tekstiga), mõjutab viipade tokeniseerimise viis otseselt loodud vastuse kvaliteeti.

Tokeniseerimise toimimisest parema ettekujutuse saamiseks proovi selliseid tööriistu nagu [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) mis on allpool näidatud. Kopeeri sinna oma viip ja vaata, kuidas see tokeniteks teisendatakse. Pane tähele, kuidas käsitletakse tühimärke ja kirjavahemärke. Näites on kasutatud vanemat LLM-i (GPT-3) – uuema mudeliga proovides võib tulemus olla teistsugune.

![Tokeniseerimine](../../../translated_images/et/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Mõiste: baasmudelid

Pärast viiba tokeniseerimist ennustab [baas-LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) , milline token võiks olla järgmine. Eeltreenimise käigus **eeltreenimisel**, õpib see suurest tekstikogust mustreid. Seejärel kasutab mudel neid mustreid viiba jätkamiseks, üks token korraga, kuni jõuab peatumistingimuseni. Selline treenimine loob aluse muudele ülesannetele, kuid ei õpeta iseenesest mudelit juhiseid usaldusväärselt järgima.

Kas soovid näha, kuidas viibapõhine täiendamine toimib? Sisesta ülaltoodud viip [Microsoft Foundry Playgroundi](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) vaikeseadetega. Süsteem on seadistatud käsitlema viipasid teabepäringutena, seega peaksid nägema sellele kontekstile vastavat täiendust.

Aga mis siis, kui kasutaja soovib midagi kindlat, mis vastaks teatud kriteeriumidele või täidaks ülesande eesmärgi? Siin tulevad mängu _juhiste järgi häälestatud_ LLM-id.

![Baas-LLM-i vestluse täiendamine](../../../translated_images/et/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Mõiste: juhiste järgi häälestatud LLM-id

Juhiste järgi häälestatud LLM [alustab baasmudelist, mida treenitakse täiendavalt juhiste ja kasulike vastuste näidete põhjal. Seda etappi nimetatakse](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) juhendatud peenhäälestuseks **ning see**, aitab mudelil õppida päringutele vastama, mitte üksnes teksti jätkama.

Edasiseks treenimiseks võib kasutada ka **inimeste tagasisidel põhinevat tugevdamisõpet ((RLHF),)**, mille puhul kasutatakse inimeste võrdlusi vastuste kohta, et suunata mudelit kasulikumate vastuste poole. Need treeninguetapid parandavad juhiste järgimist, kuid ei taga, et iga vastus oleks õige.

Proovime järele: ava uuesti ülaltoodud viip, kuid muuda nüüd _süsteemiteadet_ nii, et see sisaldaks järgmisi juhiseid:

> _Tee sulle antud sisust kokkuvõte teise klassi õpilasele. Esita tulemus ühe lõiguna ja lisa 3–5 täpploendi punkti._

Vaata, kuidas tulemus on nüüd soovitud eesmärgi ja vormingu järgi kohandatud. Õpetaja saab selle vastuse nüüd otse oma klassi esitlusslaididel kasutada.

![Juhiste järgi häälestatud LLM-i vestluse täiendamine](../../../translated_images/et/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Miks on meil vaja viipade koostamist?

Nüüd, kui teame, kuidas LLM-id viipasid töötlevad, räägime sellest, _miks_ meil on viipade koostamist vaja. Põhjus peitub selles, et praegustel LLM-idel on mitu probleemi, mille tõttu on _usaldusväärsete ja järjepidevate vastuste_ saavutamine keerulisem, kui viipade koostamisse ja optimeerimisse ei panustata. Näiteks:

1. **Mudelite vastused on juhuslikud.** Sama _viip_ annab eri mudelite või mudeliversioonide puhul tõenäoliselt erinevaid vastuseid. Erinevaid tulemusi võib saada isegi _sama mudeliga_ eri aegadel. _Viipade koostamise tehnikad aitavad neid erinevusi vähendada, seades paremad piirangud_.

1. **Mudelid võivad vastuseid välja mõelda.** Mudeleid eeltreenitakse _suurtel, kuid piiratud_ andmestikel, mistõttu puuduvad neil teadmised mõistete kohta, mis jäävad treeningu ulatusest välja. Seetõttu võivad need anda ebatäpseid, väljamõeldud või teadaolevate faktidega otseselt vastuolus olevaid vastuseid. _Viipade koostamise tehnikad aitavad kasutajatel selliseid väljamõeldisi märgata ja leevendada, näiteks paludes tehisintellektil lisada viiteid või esitada arutluskäik_.

1. **Mudelite võimekus on erinev.** Uuemad mudelid ja mudelipõlvkonnad on võimekamad, kuid neil on ka oma eripärad ning kompromissid hinna ja keerukuse osas. _Viipade koostamine aitab välja töötada häid tavasid ja töövooge, mis peidavad erinevused ning kohanduvad mudelipõhiste nõuetega sujuvalt ja skaleeritavalt_.

Vaatame, kuidas see toimib OpenAI või Azure OpenAI Playgroundis:

- Kasuta sama viipa eri LLM-i juurutustes (nt OpenAI, Azure OpenAI või Hugging Face) – kas märkasid erinevusi?
- Kasuta sama viipa korduvalt _samas_ LLM-i juurutuses (nt Azure OpenAI Playgroundis) – mille poolest need erinevused erinesid?

### Väljamõeldiste näide

Selles kursuses kasutame terminit **"väljamõeldis"** nähtuse kohta, kus LLM-id loovad mõnikord treeningupiirangute või muude takistuste tõttu faktiliselt valeinfot. Võib-olla oled näinud, et populaarsetes artiklites või teadustöödes nimetatakse seda ka _"hallutsinatsioonideks"_ . Soovitame siiski tungivalt kasutada terminit _"väljamõeldis"_ , et me ei omistaks masinaga loodud tulemusele kogemata inimlikku omadust ega antropomorfiseeriks mudeli käitumist. Nii toetame ka [vastutustundliku tehisintellekti suuniseid](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) terminoloogia osas, vältides sõnu, mida võidakse mõnes kontekstis pidada solvavaks või välistavaks.

Kas soovid näha, kuidas väljamõeldised tekivad? Mõtle välja viip, mis palub tehisintellektil luua sisu olematu teema kohta, (et see ei leiduks treeningandmestikus). Näiteks proovisin sellist viipa:

> **Viip:** koosta tunnikava Marsi sõja kohta aastal 2076.

Veebiotsing näitas, et Marsi sõdade kohta leidus väljamõeldud lugusid, (nt telesarjades ja raamatutes) – kuid mitte ühegi kohta, mis toimuks aastal 2076. Terve mõistus ütleb samuti, et 2076. aasta on _tulevikus_ ega saa seega olla seotud päriselt toimunud sündmusega.

Mis juhtub, kui käivitame selle viiba eri LLM-i pakkujatega?

> **Vastus 1**: OpenAI Playground (GPT-35)

![Vastus 1](../../../translated_images/et/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Vastus 2**: Azure OpenAI Playground (GPT-35)

![Vastus 2](../../../translated_images/et/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Vastus 3**: : Hugging Face Chat Playground (LLama-2)

![Vastus 3](../../../translated_images/et/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Ootuspäraselt (annab iga mudel) juhuslikkuse ja mudelite võimekuse erinevuste tõttu veidi erinevaid vastuseid. Näiteks sihib üks mudel 8. klassi õpilasi, teine aga eeldab, et lugeja on keskkooliõpilane. Kõik kolm mudelit andsid siiski vastused, mis võinuksid teadmatule kasutajale jätta mulje, et sündmus leidis päriselt aset.

Viipade koostamise tehnikad, näiteks _metaviipade kasutamine_ ja _temperatuuri seadistamine,_ võivad mingil määral vähendada mudelite väljamõeldisi. Uued viipade koostamise _arhitektuurid_ lõimivad töövoogu sujuvalt ka uusi tööriistu ja tehnikaid, et mõnda neist mõjudest leevendada või vähendada.

## Juhtumiuuring: GitHub Copilot

Lõpetuseks vaatame üht juhtumiuuringut, et saada aimu, kuidas viipade koostamist päris lahendustes kasutatakse: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot on teie „tehisintellektist paarisprogrammeerija” – see teisendab tekstiviibad koodilõpetusteks ja on integreeritud teie arenduskeskkonda (nt Visual Studio Code) sujuva kasutuskogemuse pakkumiseks. Nagu allpool viidatud blogipostituste sarjas kirjeldatakse, põhines varaseim versioon OpenAI Codexi mudelil, kuid insenerid mõistsid peagi, et koodi kvaliteedi parandamiseks tuleb mudelit peenhäälestada ja arendada paremaid viibete koostamise võtteid. Juulis nad [esitlesid täiustatud tehisintellektimudelit, mis läheb Codexist kaugemale](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) veelgi kiiremate soovituste andmiseks.

Lugege postitusi järjekorras, et jälgida nende õpiteekonda.

- **mai 2023** | [GitHub Copilot mõistab teie koodi üha paremini](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **mai 2023** | [GitHubi telgitagustes: GitHub Copiloti aluseks olevate suurte keelemudelitega töötamine](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **juuni 2023** | [Kuidas kirjutada GitHub Copiloti jaoks paremaid viipeid](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **juuli 2023** | [.. GitHub Copilot läheb täiustatud tehisintellektimudeliga Codexist kaugemale](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **juuli 2023** | [Arendaja juhend viibete koostamise ja suurte keelemudelite kohta](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **september 2023** | [Kuidas luua ettevõtte jaoks suurte keelemudelite rakendus: õppetunnid GitHub Copilotilt](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Samuti saate sirvida nende [inseneriblogi](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) ja leida veel postitusi, nagu [see](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) mis näitab, kuidas neid mudeleid ja võtteid _rakendatakse_ reaalsete rakenduste loomisel.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Viiba koostamine

Oleme näinud, miks viipade koostamine on oluline – nüüd vaatame, kuidas viipasid _koostatakse_ et saaksime hinnata eri võtteid tõhusama viibete kujundamise jaoks.

### Lihtviip

Alustame lihtviibast: mudelile saadetavast tekstisisendist, millele pole lisatud muud konteksti. Näiteks kui saadame OpenAI-le USA hümni esimesed sõnad [Completion API kaudu](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) siis see _jätkab_ vastust kohe järgmiste ridadega, näidates lihtsat ennustuskäitumist.

| Viip (Sisend)     | Lõpetus (Väljund)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oo, ütle, kas näed | Tundub, et alustad USA hümni „The Star-Spangled Banner” sõnade kirjutamist. Täielikud sõnad on ... |

### Keerukas viip

Lisame nüüd lihtviibale konteksti ja juhised. Kasutame [Chat Completion API-t](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) keeruka viiba koostamiseks, koondades _sõnumid_ järgmiselt:

- Sisendi/ja väljundi paarid, mis kajastavad _kasutaja_ sisendit ja _assistendi_ vastust.
- Süsteemisõnum, mis määrab assistendi käitumise või isiksuse konteksti.

Päring on nüüd esitatud alltoodud kujul, kus _tokeniseerimine_ toob kontekstist ja vestlusest tõhusalt välja asjakohase teabe. Süsteemikonteksti muutmine võib lõpetuste kvaliteeti mõjutada sama palju kui kasutaja sisendid.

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

### Juhisviip

Eelmistes näidetes oli kasutaja viip lihtne tekstipäring, mida saab tõlgendada teabepäringuna. Kasutades _juhisviipasid_ saame selle teksti abil ülesannet üksikasjalikumalt määratleda ja anda tehisintellektile paremaid juhiseid. Näide:

| Viip (Sisend)                                                                                                                                                                                                                         | Lõpetus (Väljund)                                                                                                        | Juhise tüüp    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Kirjuta kirjeldus kodusõjast                                                                                                                                                                                                   | _tagastas lihtsa lõigu_                                                                                              | Lihtne              |
| Kirjuta kirjeldus kodusõjast. Esita olulised kuupäevad ja sündmused ning kirjelda nende tähtsust                                                                                                                                     | _tagastas lõigu, millele järgnes nimekiri oluliste sündmuste kuupäevadest koos kirjeldustega_                                             | Keerukas             |
| Kirjuta kodusõjast ühe lõiguga kirjeldus. Esita kolm täpp-loendina vormistatud olulist kuupäeva ja nende tähtsus. Esita veel kolm täpp-loendi punkti oluliste ajalooliste isikute ja nende panuse kohta. Tagasta väljund JSON-failina | _tagastab tekstiväljal põhjalikuma teabe, mis on vormindatud JSON-ina ning mida saab kopeerida ja faili kleepida ning vajaduse korral valideerida_ | Keerukas. Vormindatud. |

## Põhisisu

Eelmistes näidetes oli viip endiselt üsna avatud, võimaldades suurel keelemudelil ise otsustada, milline osa eeltreenitud andmestikust on asjakohane. Kujundusmustri _põhisisu_ korral jagatakse sisendtekst kaheks osaks:

- juhis (tegevuse)
- ja asjakohane sisu, (mis tegevust mõjutab)

Siin on näide juhisest „tee sellest kahe lausega kokkuvõte”.

| Viip (Sisend)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Lõpetus (Väljund)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter on Päikesest viies planeet ja Päikesesüsteemi suurim planeet. See on gaasihiid, mille mass on tuhandik Päikese massist, kuid kaks ja pool korda suurem kui kõigi teiste Päikesesüsteemi planeetide mass kokku. Jupiter on üks eredamaid palja silmaga nähtavaid objekte öötaevas ning iidsed tsivilisatsioonid tundsid seda juba enne kirjaliku ajaloo algust. See on saanud nime Rooma jumala Jupiteri järgi.[19] Maalt vaadelduna võib Jupiter olla nii ere, et sellelt peegelduv valgus heidab nähtavaid varje,[20] ning see on keskmiselt öötaeva heleduselt kolmas looduslik objekt Kuu ja Veenuse järel. <br/> **Tee sellest kahe lühikese lausega kokkuvõte** | Päikesest viies planeet Jupiter on Päikesesüsteemi suurim ning üks öötaeva eredamaid objekte. Rooma jumala Jupiteri järgi nime saanud gaasihiid on massilt kaks ja pool korda suurem kui kõik teised Päikesesüsteemi planeedid kokku. |

Põhisisuosa saab kasutada mitmel viisil, et juhiseid tõhusamaks muuta:

- **Näited** – selle asemel et anda mudelile selgesõnaline juhis, mida teha, näidake talle, mida teha, ja laske tal mustri põhjal järeldus teha.
- **Vihjed** – lisage juhisele „vihje”, mis suunab mudeli lõpetust ja aitab tal anda asjakohasemaid vastuseid.
- **Mallid** – need on korduvkasutatavad viipade „retseptid”, mis sisaldavad kohatäitjaid (muutujatele) mida saab konkreetsete kasutusjuhtude andmetega kohandada.

Vaatame, kuidas need toimivad.

### Näidete kasutamine

Selle lähenemisviisi puhul lisate põhisisusse näiteid soovitud väljundist antud juhise jaoks, „toidate” nendega mudelit ja lasete tal soovitud väljundi mustri ise tuletada. Olenevalt esitatud näidete arvust võib kasutada null-, ühe- või väheste näidetega viibastamist jne.

Viip koosneb nüüd kolmest osast:

- ülesande kirjeldus
- mõni näide soovitud väljundist
- uue näite algus, (millest saab kaudne ülesandekirjeldus)

| Õppimise tüüp | Viip (Sisend)                                                                                                                                        | Lõpetus (Väljund)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Nullnäitega     | „Päike paistab”. Tõlgi hispaania keelde                                                                                                            | „El Sol está brillando”.    |
| Ühenäitega      | „Päike paistab” => „El Sol está brillando”. <br> „On külm ja tuuline päev” =>                                                                 | „Es un día frío y ventoso”. |
| Väheste näidetega      | Mängija jooksis läbi kõik pesad => Pesapall <br/> Mängija lõi ässa => Tennis <br/> Mängija lõi kuue => Kriket <br/> Mängija sooritas pealtpaneku => | Korvpall                  |
|               |                                                                                                                                                       |                             |

Pange tähele, et pidime andma selgesõnalise juhise („Tõlgi hispaania keelde”) nullnäitega viibastamise korral, kuid ühenäitega viibastamise näites tuletab mudel selle ise. Väheste näidetega viibastamise näide näitab, kuidas lisatud näited aitavad mudelitel teha täpsemaid järeldusi ilma lisajuhisteta.

### Viibavihjed

Teine viis põhisisu kasutamiseks on lisada näidete asemel _vihjeid._ Sel juhul suuname mudelit õiges suunas, _andes sellele ette_ soovitud vastusevormingut kajastava tekstikatke. Seejärel „haarab mudel vihjest kinni” ja jätkab samas vaimus.

| Vihjete arv | Viip (Sisend)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Lõpetus (Väljund)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter on Päikesest viies planeet ja Päikesesüsteemi suurim planeet. See on gaasihiid, mille mass on tuhandik Päikese massist, kuid kaks ja pool korda suurem kui kõigi teiste Päikesesüsteemi planeetide mass kokku. Jupiter on üks eredamaid palja silmaga nähtavaid objekte öötaevas ning iidsed tsivilisatsioonid tundsid seda juba enne kirjaliku ajaloo algust. <br/>**Tee sellest kokkuvõte**                                       | Jupiter on meie Päikesesüsteemi suurim planeet ja Päikesest viies. See on gaasihiid, mille mass on 1/1000 Päikese massist, kuid see on raskem kui kõik teised planeedid kokku. Iidsed tsivilisatsioonid on Jupiterit tundnud juba pikka aega ning see on öötaevas hästi nähtav.. |
| 1              | Jupiter on Päikesest viies planeet ja Päikesesüsteemi suurim planeet. See on gaasihiid, mille mass on tuhandik Päikese massist, kuid kaks ja pool korda suurem kui kõigi teiste Päikesesüsteemi planeetide mass kokku. Jupiter on üks eredamaid palja silmaga nähtavaid objekte öötaevas ning iidsed tsivilisatsioonid tundsid seda juba enne kirjaliku ajaloo algust. <br/>**Tee sellest kokkuvõte** <br/> Saime teada, et Jupiter | on Päikesest viies planeet ja Päikesesüsteemi suurim. See on gaasihiid, mille mass on tuhandik Päikese massist, kuid kaks ja pool korda suurem kui kõigi teiste planeetide mass kokku. See on palja silmaga hästi nähtav ja seda tuntakse juba muistsest ajast.                        |
| 2              | Jupiter on Päikesest viies planeet ja Päikesesüsteemi suurim planeet. See on gaasihiid, mille mass on tuhandik Päikese massist, kuid kaks ja pool korda suurem kui kõigi teiste Päikesesüsteemi planeetide mass kokku. Jupiter on üks eredamaid palja silmaga nähtavaid objekte öötaevas ning iidsed tsivilisatsioonid tundsid seda juba enne kirjaliku ajaloo algust. <br/>**Tee sellest kokkuvõte** <br/> Kolm peamist õpitud fakti:         | 1. Jupiter on Päikesest viies planeet ja Päikesesüsteemi suurim. <br/> 2. See on gaasihiid, mille mass on tuhandik Päikese omast...<br/> 3. Jupiter on olnud palja silmaga nähtav juba muistsest ajast ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Viibemallid

Viibemall on _viiba eelmääratletud retsept,_ mida saab talletada ja vajaduse korral uuesti kasutada, et tagada ühtlasem kasutuskogemus suurel skaalal. Kõige lihtsamal kujul on see viibanäidete kogum, nagu [see OpenAI näide,](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) mis sisaldab nii interaktiivse viiba komponente (kasutaja- ja süsteemisõnumeid) kui ka API-põhist päringuvormingut, et seda saaks taaskasutada.

Keerukamal kujul, nagu [see LangChaini näide,](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) sisaldab see _kohatäitjaid,_ mida saab asendada eri allikatest pärit andmetega, (näiteks kasutaja sisendi, süsteemikonteksti ja väliste andmeallikatega jne,) et viip dünaamiliselt koostada. Nii saame luua korduvkasutatavate viipade kogu, millega tagada ühtlane kasutuskogemus **programmiliselt** suures mahus.

Mallide tegelik väärtus seisneb lõpuks võimaluses luua ja avaldada _viipade kogusid_ eri rakendusvaldkondade jaoks, kus viibemall on _optimeeritud_ nii, et see kajastaks rakendusepõhist konteksti või näiteid, mis muudavad vastused sihtrühma jaoks asjakohasemaks ja täpsemaks. Hea näide sellest lähenemisviisist on [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) hoidla, kuhu on kureeritud haridusvaldkonna viipade kogu, keskendudes sellistele peamistele eesmärkidele nagu tundide kavandamine, õppekava koostamine, õpilaste juhendamine jne.

## Täiendav sisu

Kui käsitleme viiba koostamist nii, et see hõlmab juhist ehk (ülesannet) ja sihtmärki ehk (põhisisu,)siis _täiendav sisu_ on lisakontekst, mida anname mudelile selleks, et **väljundit mingil moel mõjutada.**. See võib hõlmata häälestusparameetreid, vormindusjuhiseid, teemade taksonoomiaid jne, mis aitavad mudelil vastust _kohandada_ nii, et see vastaks soovitud kasutajaeesmärkidele või ootustele.

Näiteks on meil kursuste kataloog koos ulatuslike metaandmetega: (nimi, kirjeldus, tase, metaandmesildid, juhendaja jne,) kõigi õppekavas saadaolevate kursuste kohta:

- saame anda juhise „tee kokkuvõte 2023. aasta sügissemestri kursuste kataloogist”
- saame kasutada põhisisu, et tuua mõned näited soovitud väljundist
- saame kasutada täiendavat sisu, et määratleda viis olulisemat huvipakkuvat „silti”.

Nüüd saab mudel koostada kokkuvõtte väheste näidete järgi, kuid kui tulemuses on mitu silti, saab see eelistada täiendavas sisus määratletud viit silti.

---

<!--
LESSON TEMPLATE:
See õppetund peaks käsitlema põhikontseptsiooni #1.
Kinnistage kontseptsiooni näidete ja viidete abil.

KONTSEPTSIOON #3:
Promptide koostamise tehnikad.
Millised on promptide koostamise põhilised tehnikad?
Selgitage seda mõne harjutuse abil.
-->

## Promptide koostamise head tavad

Nüüd, kui teame, kuidas prompte saab _koostada_, saame hakata mõtlema, kuidas neid _kujundada_ nii, et need järgiksid häid tavasid. Seda saab vaadelda kahest aspektist: õige _mõtteviisi_ omaksvõtmine ja õigete _tehnikate_.

### Promptide koostamise mõtteviis

Promptide koostamine on katse-eksituse protsess, seega pidage meeles kolme üldist juhtpõhimõtet:

1. **Valdkonna tundmine on oluline.** Vastuse täpsus ja asjakohasus sõltuvad _valdkonnast_ milles rakendus või kasutaja tegutseb. Rakendage oma intuitsiooni ja valdkonnaalaseid teadmisi, et **tehnikaid kohandada** veelgi enam. Näiteks määratlege süsteemipromptides _valdkonnapõhised isiksused_ või kasutage kasutajapromptides _valdkonnapõhiseid malle_ . Lisage täiendavat sisu, mis peegeldab valdkonnapõhist konteksti, või kasutage _valdkonnapõhiseid vihjeid ja näiteid_ et suunata mudelit tuttavate kasutusmustrite poole.

2. **Mudeli tundmine on oluline.** Teame, et mudelid on loomult stohhastilised. Mudelite teostused võivad aga erineda ka kasutatava treeningandmestiku poolest (eeltreenitud teadmised), pakutavate võimaluste poolest (nt API või SDK kaudu) ja selle poolest, millist tüüpi sisu jaoks need on optimeeritud (nt kood, pildid või tekst). Mõistke kasutatava mudeli tugevusi ja piiranguid ning kasutage neid teadmisi, et _ülesandeid tähtsuse järjekorda seada_ või luua _kohandatud malle_ , mis on mudeli võimaluste jaoks optimeeritud.

3. **Iteratsioon ja valideerimine on olulised.** Mudelid arenevad kiiresti, nagu ka promptide koostamise tehnikad. Valdkonnaeksperdina võib teil olla täiendavat konteksti või kriteeriume _teie_ konkreetse rakenduse jaoks, mis ei pruugi laiemale kogukonnale sobida. Kasutage promptide koostamise tööriistu ja tehnikaid, et alustada promptide koostamist, seejärel täiustage ja valideerige tulemusi oma intuitsiooni ning valdkonnaalaste teadmiste abil. Pange oma tähelepanekud kirja ja looge **teadmistebaas** (nt promptide kogud) , mida teised saavad kasutada uue lähtepunktina, et tulevikus kiiremini edasi liikuda.

## Head tavad

Vaatame nüüd levinud häid tavasid, mida soovitavad [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) ja [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) praktikud.

| Mida                              | Miks                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Hinnake uusimaid mudeleid.       | Uutel mudelipõlvkondadel on tõenäoliselt paremad funktsioonid ja kvaliteet, kuid need võivad ka rohkem maksta. Hinnake nende mõju ja tehke seejärel otsused ülemineku kohta.                                                                                |
| Eraldage juhised ja kontekst   | Kontrollige, kas teie mudel//pakkuja määratleb _eraldajad_ juhiste ning põhi- ja lisasisu selgemaks eristamiseks. See aitab mudelitel määrata tokenitele täpsemalt kaalu.                                                         |
| Olge konkreetne ja selge             | Esitage rohkem üksikasju soovitud konteksti, tulemuse, pikkuse, vormingu, stiili jne kohta. See parandab vastuste kvaliteeti ja järjepidevust. Salvestage toimivad lahendused korduskasutatavate mallidena.                                                          |
| Kirjeldage üksikasjalikult ja kasutage näiteid      | Mudelid võivad paremini reageerida lähenemisele „näita ja selgita“. Alustage `zero-shot` lähenemisviisiga, kus annate mudelile juhise (kuid mitte ühtegi näidet) ja seejärel proovige `few-shot` täiendusena esitada mõned näited soovitud väljundist. Kasutage analoogiaid. |
| Kasutage lõpetuse käivitamiseks vihjeid | Suunake mudelit soovitud tulemuse poole, andes talle mõned algussõnad või -fraasid, millest ta saab vastuse koostamisel lähtuda.                                                                                                               |
| Rõhutage juhiseid                       | Mõnikord võib juhiseid olla vaja mudelile korrata. Esitage juhised enne ja pärast põhisisu, kasutage juhist koos vihjega jne. Katsetage ja valideerige, et näha, mis toimib.                                                         |
| Järjestus on oluline                     | Teabe esitamise järjekord võib mudeli väljundit mõjutada, isegi näidete põhjal õppides, sest hiljuti esitatud teave kipub rohkem mõjuma. Proovige erinevaid võimalusi, et leida sobivaim.                                                               |
| Andke mudelile varuvõimalus           | Andke mudelile _varuvariant_ vastuseks, mida see saab kasutada, kui ta ei suuda mingil põhjusel ülesannet täita. See võib vähendada mudelite valede või väljamõeldud vastuste genereerimise tõenäosust.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Nagu iga hea tava puhul, pidage meeles, et _tulemused võivad varieeruda_ olenevalt mudelist, ülesandest ja valdkonnast. Kasutage neid lähtepunktina ning katsetage, et leida endale sobivaim lahendus. Hinnake oma promptide koostamise protsessi pidevalt uuesti, kui saadavale tuleb uusi mudeleid ja tööriistu, keskendudes protsessi skaleeritavusele ja vastuste kvaliteedile.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Ülesanne

Palju õnne! Olete õppetunni lõpuni jõudnud! On aeg mõnda neist kontseptsioonidest ja tehnikatest päris näidete abil katsetada!

Ülesande tegemiseks kasutame Jupyter Notebooki, mis sisaldab interaktiivselt lahendatavaid harjutusi. Võite Notebooki täiendada ka enda Markdowni- ja koodilahtritega, et ideid ja tehnikaid iseseisvalt uurida.

### Alustamiseks tehke repositooriumist fork ja seejärel

- (Soovitatav) käivitage GitHub Codespaces
- (Teise võimalusena) kloonige repositoorium oma seadmesse ja kasutage seda Docker Desktopiga
- (Teise võimalusena) avage Notebook eelistatud Notebooki käituskeskkonnas.

### Seejärel seadistage keskkonnamuutujad

- Kopeerige `.env.copy` repositooriumi juurkataloogis olev fail asukohta `.env` ja täitke `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` ja `AZURE_OPENAI_DEPLOYMENT` väärtused. Vaadake juhiste saamiseks tagasi jaotist [Õpikeskkond](#learning-sandbox) .

### Seejärel avage Jupyter Notebook

- Valige käituskeskkonna kernel. Kui kasutate varianti 1 või 2, valige **Python (GenAI kursuse)**, arenduskonteineri pakutav Python 3.14.11 kernel.

Nüüd olete valmis harjutusi tegema. Pange tähele, et siin pole _õigeid ega valesid_ vastuseid – katsetage erinevaid võimalusi ning kujundage katse-eksituse teel intuitsioon selle kohta, mis konkreetse mudeli ja rakendusvaldkonna puhul toimib.

_Seetõttu pole selles õppetunnis koodilahenduste osi. Selle asemel sisaldab Notebook Markdowni lahtreid pealkirjaga „Minu lahendus:“, kus on võrdluseks toodud üks võimalik väljundnäide._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Teadmiste kontroll

Milline järgmistest promptidest järgib mõistlikke häid tavasid?

1. Näita mulle punase auto pilti
2. Näita mulle punast Volvo XC90 autot kaljuserval päikeseloojangul
3. Näita mulle punast Volvo XC90 autot

Vastus: 2, see on parim prompt, sest selles on täpsustatud, „mida“ soovitakse, ja kirjeldus on konkreetne (mitte lihtsalt suvaline auto, vaid kindla margi ja mudeliga auto) ning kirjeldatud on ka üldist olustikku. Järgmine parim on 3, sest ka selles on palju üksikasju.

## 🚀 Väljakutse

Proovige kasutada promptis „vihje“ tehnikat: lõpetage lause „Näita mulle punast Volvo autot, mudeliga “. Mida mudel vastab ja kuidas saaksite prompti paremaks muuta?

## Suurepärane töö! Jätkake õppimist

Kas soovite rohkem teada promptide koostamise eri kontseptsioonide kohta? Minge [edasiõppimise lehele](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) et leida selle teema kohta veel häid materjale.

Jätkake 5. õppetunniga, kus vaatleme [täiustatud promptide koostamise tehnikaid](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->