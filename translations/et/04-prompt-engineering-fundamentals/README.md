# Viipade kujundamise alused

[![Viipade kujundamise alused](../../../translated_images/et/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Sissejuhatus
Selles moodulis käsitleme põhimõisteid ja võtteid, mille abil luua generatiivse tehisintellekti mudelitele tõhusaid viipasid. Tähtis on ka see, kuidas sõnastate oma viipa LLM-ile. Hoolikalt koostatud viip võib anda kvaliteetsema vastuse. Aga mida täpselt tähendavad sellised mõisted nagu _viip_ ja _viipade kujundamine_ ? Ja kuidas täiustada LLM-ile saadetavat viiba _sisendit_ ? Püüame neile küsimustele vastata selles ja järgmises peatükis.

_Generatiivne tehisintellekt_ suudab luua uut sisu (nt teksti, pilte, heli, koodi jne) vastuseks kasutajate päringutele. Selleks kasutab see _suuri keelemudeleid_ nagu OpenAI GPT ((„Generative Pre-trained Transformer“ ehk generatiivne eeltreenitud transformer)) seeria mudeleid, mis on treenitud kasutama loomulikku keelt ja koodi.

Kasutajad saavad nüüd nende mudelitega suhelda tuttaval viisil, näiteks vestluse kaudu, ilma et neil oleks vaja tehnilisi teadmisi või väljaõpet. Mudelid on _viibapõhised_ – kasutajad saadavad tekstisisendi ehk (viiba) ja saavad vastuseks tehisintellekti loodud väljundi ehk (täienduse). Seejärel saavad nad tehisintellektiga vestelda mitme vooruga vestluses, täiustades viipa seni, kuni vastus vastab nende ootustele.

Viipadest on saanud generatiivse tehisintellekti rakenduste peamine _programmeerimisliides_ : nende abil antakse mudelitele juhiseid ja mõjutatakse saadud vastuste kvaliteeti. „Viipade kujundamine“ on kiiresti arenev uurimisvaldkond, mis keskendub viipade _kavandamisele ja optimeerimisele_ eesmärgiga tagada järjepidevad ja kvaliteetsed vastused suures mahus.

## Õpieesmärgid

Selles õppetunnis saame teada, mis on viipade kujundamine, miks see on oluline ning kuidas koostada tõhusamaid viipasid konkreetse mudeli ja rakenduse eesmärgi jaoks. Õpime tundma viipade kujundamise põhimõisteid ja häid tavasid ning interaktiivset Jupyter Notebooks „liivakastikeskkonda“, kus saame näha nende rakendamist päris näidete põhjal.

Õppetunni lõpuks oskame:

1. selgitada, mis on viipade kujundamine ja miks see on oluline;
2. kirjeldada viiba osi ja nende kasutusviise;
3. tunda viipade kujundamise häid tavasid ja võtteid;
4. rakendada õpitud võtteid päris näidete puhul, kasutades OpenAI lõpp-punkti.

## Põhimõisted

Viipade kujundamine: viipade kavandamine ja täiustamine, et suunata tehisintellekti mudeleid soovitud väljundeid looma.
Tokeniseerimine: teksti teisendamine väiksemateks üksusteks ehk tokeniteks, mida mudel suudab mõista ja töödelda.
Juhistega häälestatud LLM-id: suured keelemudelid (LLM-id) mida on vastuste täpsuse ja asjakohasuse parandamiseks konkreetsete juhiste põhjal täiendavalt treenitud.

## Õppimise liivakast

Viipade kujundamine on praegu pigem kunst kui teadus. Parim viis sellekohase vaistu arendamiseks on _rohkem harjutada_ ning kasutada katse-eksituse meetodit, ühendades valdkonnateadmised soovitatud võtete ja mudelipõhiste optimeerimistega.

Selle õppetunniga kaasas olev Jupyter Notebook pakub _liivakasti_ keskkonda, kus saate õpitut proovida jooksvalt või õppetunni lõpus oleva koodiülesande raames. Harjutuste käivitamiseks vajate järgmist:

1. **Azure OpenAI API võtit** – juurutatud LLM-i teenuse lõpp-punkti.
2. **Pythoni käituskeskkonda** – milles saab Notebooki käivitada.
3. **Kohalikke keskkonnamuutujaid** - _tehke nüüd [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) juhised läbi, et valmistuda_.

Notebook sisaldab _alustavaid_ harjutusi, kuid soovitame lisada ka enda omi _Markdowni_ (kirjeldus) ja _koodi_ (viibapäringute) jaotisi, et proovida rohkem näiteid või ideid ning arendada viipade kavandamise vaistu.

## Illustreeritud juhend

Kas soovite enne süvenemist saada ülevaadet sellest, mida see õppetund käsitleb? Vaadake illustreeritud juhendit, mis tutvustab põhiteemasid ja peamisi mõtteid, millele iga teema juures mõelda. Õppetunni tegevuskava viib teid põhimõistete ja probleemide mõistmisest nende lahendamiseni asjakohaste viipade kujundamise võtete ja heade tavade abil. Pange tähele, et juhendi jaotis „Täiustatud võtted“ viitab selle õppekava _järgmises_ peatükis käsitletavale sisule.

![Illustreeritud juhend viipade kujundamise kohta](../../../translated_images/et/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Meie idufirma

Räägime nüüd sellest, kuidas _see teema_ seostub meie idufirma missiooniga [tuua haridusse tehisintellekti uuendusi](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Soovime luua tehisintellektil põhinevaid rakendusi _isikupärastatud õppe jaoks_ – mõelgem, kuidas meie rakenduse eri kasutajad võiksid viipasid „kujundada“:

- **Haldurid** võivad paluda tehisintellektil _analüüsida õppekava andmeid, et tuvastada teemade käsitluses lünki_. Tehisintellekt saab tulemused kokku võtta või neid koodi abil visualiseerida.
- **Õpetajad** võivad paluda tehisintellektil _koostada tunnikava kindlale sihtrühmale ja teemale_. Tehisintellekt saab koostada isikupärastatud kava määratud vormingus.
- **Õpilased** võivad paluda tehisintellektil _juhendada neid keerulises õppeaines_. Tehisintellekt saab nüüd õpilasi juhendada nende tasemele kohandatud õppetundide, vihjete ja näidetega.

See on alles jäämäe tipp. Tutvuge teabega [Hariduse viibad](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – haridusvaldkonna ekspertide koostatud avatud lähtekoodiga viipade koguga –, et saada võimalustest laiem ülevaade! _Proovige mõnda neist viipadest liivakastis või OpenAI Playgroundis, et näha, mis juhtub!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Mis on viipade kujundamine?

Alustasime seda õppetundi, määratledes **viipade kujundamise** kui protsessi, mille käigus _kavandatakse ja optimeeritakse_ tekstisisendeid (ehk viipasid) järjepidevate ja kvaliteetsete vastuste (ehk täienduste) saamiseks konkreetse rakenduse eesmärgi ja mudeli puhul. Seda võib käsitleda kaheetapilise protsessina:

- _kavandame_ konkreetse mudeli ja eesmärgi jaoks esmase viiba
- _täiustame_ viipa järk-järgult, et vastuse kvaliteeti parandada

See on paratamatult katse-eksituse protsess, mis nõuab kasutajalt vaistu ja pingutust, et saavutada parimad tulemused. Miks on see siis oluline? Sellele küsimusele vastamiseks peame esmalt mõistma kolme mõistet:

- _Tokeniseerimine_ = kuidas mudel viipa „näeb“
- _Baasmudelid ehk LLM-id_ = kuidas baasmudel viipa „töötleb“
- _Juhistega häälestatud LLM-id_ = kuidas mudel suudab nüüd „ülesandeid“ ära tunda

### Tokeniseerimine

LLM näeb viipasid kui _tokenite jada_ ning eri mudelid (või mudeli versioonid) võivad sama viipa tokeniseerida erinevalt. Kuna LLM-e treenitakse tokenitel (mitte toortekstil), mõjutab viipade tokeniseerimise viis otseselt loodud vastuse kvaliteeti.

Tokeniseerimise toimimisest parema ettekujutuse saamiseks proovige selliseid tööriistu nagu [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) (vt allpool). Kopeerige sinna oma viip ja vaadake, kuidas see tokeniteks teisendatakse, pöörates tähelepanu tühimärkide ja kirjavahemärkide käsitlemisele. Pange tähele, et see näide kasutab vanemat LLM-i (GPT-3) – uuema mudeli puhul võib tulemus olla teistsugune.

![Tokeniseerimine](../../../translated_images/et/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Mõiste: baasmudelid

Kui viip on tokeniseeritud, on [baas-LLM-i](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (ehk baasmudeli) põhiülesanne ennustada jadas järgmist tokenit. Kuna LLM-e treenitakse tohututel tekstiandmestikel, tunnevad need hästi tokenite statistilisi seoseid ja suudavad järgmist tokenit üsna kindlalt ennustada. Pange tähele, et nad ei mõista viibas või tokenis olevate sõnade _tähendust_ ; nad näevad vaid mustrit, mida saab järgmise ennustusega „jätkata“. Nad võivad jada ennustamist jätkata, kuni kasutaja sekkub või täitub mõni eelnevalt määratud tingimus.

Kas soovite näha, kuidas viibapõhine täiendamine toimib? Sisestage ülaltoodud viip [Microsoft Foundry Playgroundi](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) vaikesätetega. Süsteem on seadistatud käsitlema viipasid teabenõuetena, seega peaksite saama seda konteksti arvestava täienduse.

Aga mis siis, kui kasutaja soovib midagi konkreetset, mis vastaks teatud kriteeriumidele või ülesande eesmärgile? Siin tulevad mängu _juhistega häälestatud_ LLM-id.

![Baasmudeli vestluse täiendus](../../../translated_images/et/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Mõiste: juhistega häälestatud LLM-id

Juhistega häälestatud LLM [algab baasmudelist ning seda täiendavalt treenitakse näidete või sisendi](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) ja väljundi paaridega/(näiteks mitme vooruga sõnumitega) (mis võivad sisaldada selgeid juhiseid; tehisintellekti vastus püüab neid juhiseid järgida.) Selleks kasutatakse näiteks inimtagasisidega tugevdatud õppimist

(RLHF) (mille abil saab mudelit treenida) juhiseid järgima _ning_ tagasisidest õppima _et see annaks praktiliste rakenduste jaoks sobivamaid ja kasutaja eesmärkidega paremini kooskõlas olevaid vastuseid._ Proovime seda: vaadake ülaltoodud viip uuesti üle, kuid muutke nüüd

süsteemiteadet _nii, et see annaks kontekstiks järgmise juhise:_ Võta esitatud sisu kokku teise klassi õpilase jaoks. Esita tulemus ühe lõiguna, milles on 3–5 punktloendi punkti

> _Vaadake, kuidas tulemus on nüüd kohandatud soovitud eesmärgi ja vorminguga. Õpetaja saab seda vastust nüüd otse oma klassi esitlusslaididel kasutada.._

Juhistega häälestatud LLM-i vestluse täiendus

![Miks on viipade kujundamine vajalik?](../../../translated_images/et/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Nüüd, kui teame, kuidas LLM-id viipasid töötlevad, räägime sellest,

miks _meil viipade kujundamist vaja on. Põhjus peitub selles, et praeguste LLM-idega kaasneb mitu probleemi, mille tõttu on_ usaldusväärsete ja järjepidevate täienduste _saamine keerulisem, kui viipade koostamisse ja optimeerimisse ei panustata. Näiteks:_ Mudelite vastused on juhuslikud

1. **Sama.** viip _annab eri mudelite või mudeliversioonide puhul tõenäoliselt erinevaid vastuseid. Erinevaid tulemusi võib saada isegi_ sama mudeliga _eri aegadel._ Viipade kujundamise võtted aitavad neid erinevusi vähendada, pakkudes paremaid kaitsepiire _Mudelid võivad vastuseid välja mõelda_.

1. **Mudeleid eeltreenitakse.** suurte, kuid piiratud _andmestike põhjal, mistõttu puuduvad neil teadmised mõistete kohta, mis jäävad treeningandmete ulatusest välja. Seetõttu võivad nende loodud vastused olla ebatäpsed, väljamõeldud või tuntud faktidega otseses vastuolus._ Viipade kujundamise võtted aitavad kasutajatel selliseid väljamõeldisi tuvastada ja leevendada, näiteks paludes tehisintellektil esitada viiteid või põhjendusi _Mudelite võimekus on erinev_.

1. **Uuemad mudelid ja mudelipõlvkonnad on võimekamad, kuid nendega kaasnevad ka ainulaadsed eripärad ning kompromissid hinna ja keerukuse osas..** Viipade kujundamine aitab välja töötada häid tavasid ja töövooge, mis varjavad mudelite erinevusi ning kohanduvad mudelipõhiste nõuetega sujuvalt ja skaleeritavalt _Vaatame, kuidas see toimib OpenAI või Azure OpenAI Playgroundis:_.

Kasutage sama viipa eri LLM-i juurutustes

- nt OpenAI, Azure OpenAI, Hugging Face (– kas märkasite erinevusi?) Kasutage sama viipa korduvalt sama
- LLM-i _juurutusega_ nt Azure OpenAI Playgroundis (– kuidas need erinevused avaldusid?) Näide väljamõeldistest

### Selles kursuses kasutame terminit

väljamõeldis **"nähtuse kohta, kus LLM-id loovad mõnikord treeningupiirangute või muude kitsenduste tõttu faktivigadega teavet. Võib-olla olete näinud selle kohta ka terminit"** hallutsinatsioonid _"populaarsetes artiklites või teadustöödes. Soovitame siiski tungivalt kasutada terminit"_ väljamõeldis _", et me ei omistaks ekslikult masinapõhisele tulemusele inimlikke omadusi. See on kooskõlas ka"_ vastutustundliku tehisintellekti juhistega [terminoloogia seisukohast, sest nii välditakse sõnu, mida võidakse mõnes kontekstis pidada solvavaks või välistavaks.](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) Kas soovite mõista, kuidas väljamõeldised tekivad? Mõelge viibale, mis palub tehisintellektil luua sisu olematu teema kohta

tagamaks, et seda treeningandmestikust ei leia (. Näiteks proovisin järgmist viipa:)Viip

> **koosta tunnikava 2076. aasta Marsi sõja kohta.:** Veebiotsing näitas, et Marsi sõdade kohta leidus väljamõeldud lugusid

nt telesarjades või raamatutes (– kuid mitte 2076. aasta kohta. Ka terve mõistus ütleb, et 2076. aasta on) tulevikus _ja seega ei saa see olla seotud päriselt toimunud sündmusega._ Mis juhtub siis, kui kasutame seda viipa eri LLM-i pakkujatega?

Vastus 1

> **OpenAI Playground**: GPT-35 (Vastus 1)

![Vastus 2](../../../translated_images/et/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Azure OpenAI Playground**: GPT-35 (Vastus 2)

![Vastus 3](../../../translated_images/et/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Hugging Face Chat Playground**: : LLama-2 (Vastus 3)

![Ootuspäraselt](../../../translated_images/et/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

annab iga mudel (või mudeliversioon) juhusliku käitumise ja mudelite võimekuse erinevuste tõttu veidi erineva vastuse. Näiteks sihib üks mudel 8. klassi õpilasi, teine aga eeldab keskkooliõpilast. Kõik kolm mudelit andsid siiski vastuse, mis võiks panna teadmisteta kasutaja uskuma, et kõnealune sündmus oli päriselt aset leidnud.

Viipade kujundamise võtted, näiteks _metaviibastamine_ ja _temperatuuri seadistamine_ võivad mudelite väljamõeldisi mingil määral vähendada. Uued viipade kujundamise _arhitektuurid_ lõimivad viibavoogu sujuvalt ka uusi tööriistu ja võtteid, et osa neist mõjudest leevendada või vähendada.

## Juhtumiuuring: GitHub Copilot

Lõpetuseks vaatame üht juhtumiuuringut, et saada aimu, kuidas viipade kujundamist päriselulahendustes kasutatakse: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot on sinu „tehisintellektist paarisprogrammeerija” – see muudab tekstiviibad koodijätkudeks ja on integreeritud sinu arenduskeskkonda (nt Visual Studio Code) sujuva kasutuskogemuse tagamiseks. Nagu allolevas blogipostituste sarjas kirjeldatakse, põhines varaseim versioon OpenAI Codexi mudelil. Insenerid taipasid peagi, et koodi kvaliteedi parandamiseks tuleb mudelit peenhäälestada ja arendada paremaid viipade kujundamise võtteid. Juulis [tutvustasid nad täiustatud tehisintellektimudelit, mis läheb Codexist kaugemale](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) et pakkuda veelgi kiiremaid soovitusi.

Loe postitusi järjekorras, et jälgida nende õpiteekonda.

- **mai 2023** | [GitHub Copilot mõistab sinu koodi järjest paremini](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **mai 2023** | [GitHubi telgitagustes: GitHub Copiloti aluseks olevate suurte keelemudelitega töötamine](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **juuni 2023** | [Kuidas kirjutada GitHub Copiloti jaoks paremaid viipasid](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **juuli 2023** | [.. GitHub Copilot läheb täiustatud tehisintellektimudeliga Codexist kaugemale](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **juuli 2023** | [Arendaja juhend viipade kujundamiseks ja suurte keelemudelite kasutamiseks](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **september 2023** | [Kuidas luua ettevõtte jaoks suurte keelemudelite rakendust: õppetunnid GitHub Copilotilt](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Samuti saad sirvida nende [tehnoloogiablogi](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) ja lugeda veel postitusi, näiteks [see](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) mis näitab, kuidas neid mudeleid ja võtteid _rakendatakse_ päriselurakenduste loomiseks.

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

Oleme näinud, miks viipade kujundamine on oluline – nüüd mõistame, kuidas viipasid _koostatakse_ et saaksime hinnata eri võtteid tõhusamate viipade kujundamiseks.

### Lihtviip

Alustame lihtviibast: see on mudelile saadetav tekstisisend, millele ei lisata muud konteksti. Siin on üks näide: kui saadame OpenAI-le USA hümni esimesed sõnad [Completion API kaudu](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) siis see _jätkab_ vastust kohe järgmiste ridadega, näidates lihtsat ennustuskäitumist.

| Viip (Sisend)     | Jätk (Väljund)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oo, ütle, kas sa näed | Paistab, et alustad USA hümni „The Star-Spangled Banner” sõnade kirjutamist. Hümni täielikud sõnad on ... |

### Keerukas viip

Lisame nüüd lihtviibale konteksti ja juhised. Meile võimaldab [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) koostada keeruka viiba sõnumikogumina, mis sisaldab _sõnumeid_ järgmisega:

- Sisendi/ja väljundi paarid, mis kajastavad _kasutaja_ sisendit ja _assistendi_ vastust.
- Süsteemisõnum, mis määrab assistendi käitumise või isiksuse konteksti.

Päring on nüüd alltoodud kujul, kus _tokeniseerimine_ toob konteksti ja vestluse olulise teabe tõhusalt esile. Süsteemikonteksti muutmine võib lõpetuste kvaliteeti sama palju mõjutada kui kasutaja sisendid.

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

### Juhistega viip

Eelnevates näidetes oli kasutaja viip lihtne tekstipäring, mida saab tõlgendada teabepäringuna. Kasutades _juhistega_ viipasid, saame selle teksti abil ülesannet üksikasjalikumalt määratleda ja tehisintellektile paremaid juhiseid anda. Siin on näide:

| Viip (Sisend)                                                                                                                                                                                                                         | Jätk (Väljund)                                                                                                        | Juhise tüüp    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Kirjelda Ameerika kodusõda                                                                                                                                                                                                   | _tagastas lihtsa lõigu_                                                                                              | Lihtne              |
| Kirjelda Ameerika kodusõda. Esita olulisemad kuupäevad ja sündmused ning selgita nende tähtsust                                                                                                                                     | _tagastas lõigu, millele järgnes loend oluliste sündmuste kuupäevade ja kirjeldustega_                                             | Keerukas             |
| Kirjelda Ameerika kodusõda ühes lõigus. Esita kolm täpploendi punkti oluliste kuupäevade ja nende tähtsusega. Esita veel kolm täpploendi punkti tähtsate ajalooliste tegelaste ja nende panusega. Tagasta väljund JSON-failina | _tagastab tekstikastis põhjalikuma teabe, mis on vormindatud JSON-ina ning mida saad vajaduse korral faili kopeerida ja kleepida ning valideerida_ | Keerukas. Vormindatud. |

## Põhisisu

Eelnevates näidetes oli viip endiselt üsna avatud, nii et suur keelemudel sai ise otsustada, milline osa tema eeltreenitud andmestikust on asjakohane. Kasutades _põhisisu_ kujundusmustrit, jaotatakse sisendtekst kaheks osaks:

- juhis (tegevus)
- asjakohane sisu (mis mõjutab tegevust)

Siin on näide, kus juhis on „võta see kahe lausega kokku”.

| Viip (Sisend)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Jätk (Väljund)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter on Päikesest viies planeet ja Päikesesüsteemi suurim planeet. See on gaasihiid, mille mass on tuhandik Päikese massist, kuid kaks ja pool korda suurem kui kõigi teiste Päikesesüsteemi planeetide mass kokku. Jupiter on üks eredamaid palja silmaga öötaevas nähtavaid objekte ning antiiktsivilisatsioonid tundsid seda juba enne kirjalike ajalooallikate tekkimist.[19] Maalt vaadates võib Jupiter olla nii ere, et selle peegeldunud valgus heidab nähtavaid varje,[20] ning keskmiselt on see Kuu ja Veenuse järel öötaeva heleduselt kolmas looduslik objekt. <br/> **Võta see kahe lühikese lausega kokku** | Jupiter, Päikesest viies planeet, on Päikesesüsteemi suurim ning üks öötaeva eredamaid objekte. Rooma jumala Jupiteri järgi nime saanud gaasihiid on massilt kaks ja pool korda suurem kui kõik teised Päikesesüsteemi planeedid kokku. |

Põhisisu osa saab kasutada mitmel moel, et anda tõhusamaid juhiseid:

- **Näited** – selle asemel, et öelda mudelile selgesõnalise juhisega, mida teha, anna talle näiteid soovitud tegevusest ja lase tal muster tuletada.
- **Vihjed** – lisa juhisele „vihje”, mis suunab mudelit sobivamate vastuste poole.
- **Mallid** – need on korduvkasutatavad viipade „retseptid”, milles on kohatäited (muutujad) mida saab konkreetsete kasutusjuhtude jaoks andmetega kohandada.

Vaatame neid lähemalt.

### Näidete kasutamine

Selle lähenemisviisi puhul antakse põhisisu kaudu mudelile ette mõned näited soovitud väljundist konkreetse juhise korral ning lastakse tal soovitud väljundi muster tuletada. Olenevalt esitatud näidete arvust saab kasutada nullnäitega, ühenäitega või väheste näidetega viipamist jne.

Viip koosneb nüüd kolmest osast:

- ülesande kirjeldus
- mõned näited soovitud väljundist
- uue näite algus (millest saab kaudne ülesandekirjeldus)

| Õppimise tüüp | Viip (Sisend)                                                                                                                                        | Jätk (Väljund)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Nullnäitega     | „The Sun is Shining”. Tõlgi hispaania keelde                                                                                                            | „El Sol está brillando”.    |
| Ühenäitega      | „The Sun is Shining” => „El Sol está brillando”. <br> „It's a Cold and Windy Day” =>                                                                 | „Es un día frío y ventoso”. |
| Väheste näidetega      | Mängija jooksis läbi kõik pesad => pesapall <br/> Mängija lõi ässa => tennis <br/> Mängija lõi kuue => kriket <br/> Mängija sooritas pealtpaneku => | korvpall                  |
|               |                                                                                                                                                       |                             |

Pane tähele, et pidime esitama selgesõnalise juhise („Tõlgi hispaania keelde”) nullnäitega viipamisel, kuid ühenäitega viipamise näites tuletatakse see ise. Väheste näidetega viipamise näide näitab, kuidas lisanduvad näited võimaldavad mudelil teha täpsemaid järeldusi ilma lisajuhisteta.

### Viibavihjed

Teine viis põhisisu kasutamiseks on näidete asemel anda _vihjeid_ Nii anname mudelile tõuke õiges suunas, _alustades_ katkendiga, mis kajastab soovitud vastuse vormingut. Seejärel võtab mudel vihjest kinni ja jätkab samas laadis.

| Vihjete arv | Viip (Sisend)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Jätk (Väljund)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter on Päikesest viies planeet ja Päikesesüsteemi suurim planeet. See on gaasihiid, mille mass on tuhandik Päikese massist, kuid kaks ja pool korda suurem kui kõigi teiste Päikesesüsteemi planeetide mass kokku. Jupiter on üks eredamaid palja silmaga öötaevas nähtavaid objekte ning antiiktsivilisatsioonid tundsid seda juba enne kirjalike ajalooallikate tekkimist. <br/>**Võta see kokku**                                       | Jupiter on meie Päikesesüsteemi suurim planeet ja Päikesest viies. See on gaasihiid, mille mass on 1/1000-ndik Päikese massist, kuid ta on raskem kui kõik teised planeedid kokku. Antiiktsivilisatsioonid tundsid Jupiterit juba ammu ning see on öötaevas kergesti nähtav.. |
| 1              | Jupiter on Päikesest viies planeet ja Päikesesüsteemi suurim planeet. See on gaasihiid, mille mass on tuhandik Päikese massist, kuid kaks ja pool korda suurem kui kõigi teiste Päikesesüsteemi planeetide mass kokku. Jupiter on üks eredamaid palja silmaga öötaevas nähtavaid objekte ning antiiktsivilisatsioonid tundsid seda juba enne kirjalike ajalooallikate tekkimist. <br/>**Võta see kokku** <br/> Saime teada, et Jupiter | on Päikesest viies planeet ja Päikesesüsteemi suurim. See on gaasihiid, mille mass on tuhandik Päikese massist, kuid kaks ja pool korda suurem kui kõigi teiste planeetide mass kokku. See on palja silmaga kergesti nähtav ja tuntud juba iidsetest aegadest.                        |
| 2              | Jupiter on Päikesest viies planeet ja Päikesesüsteemi suurim planeet. See on gaasihiid, mille mass on tuhandik Päikese massist, kuid kaks ja pool korda suurem kui kõigi teiste Päikesesüsteemi planeetide mass kokku. Jupiter on üks eredamaid palja silmaga öötaevas nähtavaid objekte ning antiiktsivilisatsioonid tundsid seda juba enne kirjalike ajalooallikate tekkimist. <br/>**Võta see kokku** <br/> Kolm peamist õpitut:         | 1. Jupiter on Päikesest viies planeet ja Päikesesüsteemi suurim planeet. <br/> 2. See on gaasihiid, mille mass on tuhandik Päikese massist...<br/> 3. Jupiter on olnud palja silmaga nähtav juba iidsetest aegadest ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Viibamallid

Viibamall on _ette määratletud viibaretsept_ mida saab salvestada ja vajaduse korral uuesti kasutada, et tagada järjepidevam kasutuskogemus ka suures mahus. Lihtsaimal kujul on see lihtsalt viibanäidete kogum, näiteks [see OpenAI näide](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) mis sisaldab nii interaktiivseid viibaosi (kasutaja- ja süsteemisõnumeid) kui ka API-põhist päringuvormingut, et seda saaks uuesti kasutada.

Keerukam näide, näiteks [see LangChaini näide](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) sisaldab _kohatäiteid_ mida saab asendada eri allikatest pärinevate andmetega (näiteks kasutaja sisendi, süsteemikonteksti või väliste andmeallikatega) et viip dünaamiliselt luua. Nii saame luua korduvkasutatavate viipade teegi, mille abil tagada järjepidev kasutuskogemus **programmiliselt** suures mahus.

Lõppkokkuvõttes seisneb mallide tegelik väärtus võimaluses luua ja avaldada _viipade teeke_ konkreetsete rakendusvaldkondade jaoks – sellisel juhul on viibamall _optimeeritud_ nii, et see kajastaks rakendusepõhist konteksti või näiteid, mis muudavad vastused sihtrühma jaoks asjakohasemaks ja täpsemaks. Hea näide sellest lähenemisest on [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) hoidla, mis koondab haridusvaldkonna viipade teeki ning keskendub olulistele eesmärkidele, nagu tunnikavade koostamine, õppekava kujundamine ja õpilaste juhendamine.

## Täiendav sisu

Kui käsitleme viiba koostamist nii, et see sisaldab juhist (ülesande) ja sihtmärki (põhisisu), siis _täiendav sisu_ on lisakontekst, mida anname selleks, et **väljundit mingil moel mõjutada**. Selleks võivad olla häälestusparameetrid, vormindusjuhised, teemade taksonoomiad jms, mis aitavad mudelil _kohandada_ oma vastust nii, et see vastaks kasutaja soovitud eesmärkidele või ootustele.

Näiteks kui meil on ulatuslike metaandmetega kursuste kataloog (kursuse nimi, kirjeldus, tase, metaandmesildid, juhendaja jne) kõigi õppekavas saadaolevate kursuste kohta:

- saame määrata juhise „tee 2023. aasta sügissemestri kursuste kataloogist kokkuvõte”
- saame soovitud väljundist mõne näite esitamiseks kasutada põhisisu
- saame kasutada täiendavat sisu, et leida viis kõige olulisemat huvipakkuvat „silti”.

Nüüd saab mudel esitada kokkuvõtte mõne näite põhjal näidatud vormingus, kuid kui tulemusel on mitu silti, saab see eelistada viit teisese sisu põhjal tuvastatud silti.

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

## Promptide koostamise parimad tavad

Nüüd, kui teame, kuidas prompte saab _koostada_, saame hakata mõtlema, kuidas neid _kujundada_ nii, et need järgiksid parimaid tavasid. Võime käsitleda seda kahes osas: õige _mõtteviisi_ omaksvõtmine ja õigete _tehnikate_.

### Promptide koostamise mõtteviis

Promptide koostamine on katse-eksituse protsess, seega pidage meeles kolme üldist juhtpõhimõtet:

1. **Valdkonna tundmine on oluline.** Vastuse täpsus ja asjakohasus sõltuvad _valdkonnast_ milles rakendus või kasutaja tegutseb. Kasutage oma intuitsiooni ja valdkonnateadmisi, et **tehnikaid veelgi kohandada** . Näiteks määratlege süsteemipromptides _valdkonnaspetsiifilised isiksused_ või kasutage kasutajapromptides _valdkonnaspetsiifilisi malle_ . Lisage teisest sisu, mis kajastab valdkonnaspetsiifilist konteksti, või kasutage _valdkonnaspetsiifilisi vihjeid ja näiteid_ et suunata mudelit tuttavate kasutusmustrite poole.

2. **Mudeli tundmine on oluline.** Teame, et mudelid on oma olemuselt stohhastilised. Kuid mudeli teostused võivad erineda ka kasutatava treeningandmestiku (eeltreenitud teadmiste), pakutavate võimaluste (nt API või SDK kaudu) ning optimeeritud sisutüübi (nt koodi, piltide või teksti)poolest. Tehke endale selgeks kasutatava mudeli tugevused ja piirangud ning kasutage neid teadmisi, et _ülesandeid tähtsuse järjekorda seada_ või luua _kohandatud malle_ , mis on optimeeritud mudeli võimaluste jaoks.

3. **Iteratsioon ja valideerimine on olulised.** Mudelid arenevad kiiresti, nagu ka promptide koostamise tehnikad. Valdkonnaeksperdina võib teil olla täiendavat konteksti või kriteeriume _teie_ konkreetse rakenduse jaoks, mis ei pruugi laiemale kogukonnale sobida. Kasutage promptide koostamise tööriistu ja tehnikaid, et alustada promptide loomist, ning seejärel täiustage ja valideerige tulemusi oma intuitsiooni ja valdkonnateadmiste abil. Pange oma tähelepanekud kirja ja looge **teadmistebaas** (nt promptide teekide) kujul, mida teised saavad kasutada uue lähtepunktina, et tulevikus kiiremini iteratsioone teha.

## Parimad tavad

Vaatame nüüd levinud parimaid tavasid, mida soovitavad [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) ja [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) praktikud.

| Mida teha                              | Miks                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Hinnake uusimaid mudeleid.       | Uuematel mudelipõlvkondadel on tõenäoliselt paremad funktsioonid ja kvaliteet, kuid nende kasutamine võib olla ka kulukam. Hinnake nende mõju ja otsustage seejärel, kas üle minna.                                                                                |
| Eraldage juhised ja kontekst   | Kontrollige, kas teie mudeli/pakkuja määratleb _eraldajad_ juhiste ning esmase ja teisese sisu selgemaks eristamiseks. See aitab mudelitel tokenitele täpsemaid kaale omistada.                                                         |
| Olge konkreetne ja selge             | Kirjeldage täpsemalt soovitud konteksti, tulemust, pikkust, vormingut, stiili jne. See parandab nii vastuste kvaliteeti kui ka järjepidevust. Koguge toimivad retseptid taaskasutatavatesse mallidesse.                                                          |
| Kirjeldage üksikasjalikult ja kasutage näiteid      | Mudelid võivad reageerida paremini lähenemisviisile „näita ja selgita“. Alustage `zero-shot` viisiga, kus annate mudelile juhise (ilma näideteta) ja proovige seejärel `few-shot` täiendusena lisada mõned näited soovitud väljundist. Kasutage analoogiaid. |
| Kasutage vastuse alustamiseks vihjeid | Suunake mudelit soovitud tulemuse poole, andes sellele alustuseks mõned juhtsõnad või fraasid, mida vastuses kasutada.                                                                                                               |
| Rõhutage mitu korda                       | Mõnikord tuleb juhiseid mudelile korrata. Andke juhised enne ja pärast esmast sisu, kasutage nii juhist kui ka vihjet jne. Katsetage ja valideerige, et näha, mis toimib.                                                         |
| Järjekord on oluline                     | Mudeli jaoks esitatud teabe järjekord võib väljundit mõjutada, isegi õppenäidete puhul, kuna värskuskalduvus paneb hiljem esitatud teavet eelistama. Proovige eri variante, et leida parim.                                                               |
| Andke mudelile väljapääs           | Andke mudelile _varuvariant_ vastuseks, mida see saab esitada, kui tal pole mingil põhjusel võimalik ülesannet täita. See võib vähendada tõenäosust, et mudel genereerib valesid või väljamõeldud vastuseid.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Nagu iga parima tava puhul, pidage meeles, et _tulemused võivad varieeruda_ olenevalt mudelist, ülesandest ja valdkonnast. Kasutage neid lähtepunktina ning katsetage, et leida, mis teile kõige paremini sobib. Hinnake promptide koostamise protsessi pidevalt uuesti, kui saadavale tuleb uusi mudeleid ja tööriistu, keskendudes protsessi skaleeritavusele ja vastuste kvaliteedile.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Ülesanne

Palju õnne! Olete jõudnud tunni lõppu! On aeg katsetada mõnda neist mõistetest ja tehnikatest päris näidetega!

Ülesande tegemiseks kasutame Jupyter Notebooki, mis sisaldab interaktiivselt lahendatavaid harjutusi. Võite Notebooki täiendada ka oma Markdowni- ja koodilahtritega, et ideid ja tehnikaid omal käel uurida.

### Alustamiseks tehke repost fork ja seejärel

- (Soovitatav) käivitage GitHub Codespaces
- (Teine võimalus) kloonige repo oma seadmesse ja kasutage seda Docker Desktopiga
- (Teine võimalus) avage Notebook oma eelistatud Notebooki käituskeskkonnas.

### Seejärel seadistage keskkonnamuutujad

- Kopeerige `.env.copy` repo juurkaustas olev fail nimega `.env` ja täitke `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` ning `AZURE_OPENAI_DEPLOYMENT` väärtused. Vaadake tagasi jaotisse [Õpikeskkond](#learning-sandbox) et teada saada, kuidas seda teha.

### Seejärel avage Jupyter Notebook

- Valige käituskeskkonna kernel. Kui kasutate varianti 1 või 2, valige **Python (GenAI kursuse)**, arenduskonteineri pakutav Python 3.14.11 kernel.

Nüüd olete valmis harjutusi tegema. Pange tähele, et siin pole _õigeid ega valesid_ vastuseid – katsetage eri võimalusi ning kujundage arusaam sellest, mis konkreetse mudeli ja rakendusvaldkonna puhul toimib.

_Seetõttu pole selles tunnis koodilahenduste osi. Selle asemel sisaldab Notebook Markdowni lahtreid pealkirjaga „Minu lahendus:“, kus on näitena esitatud üks võimalik väljund._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Teadmiste kontroll

Milline järgmistest promptidest järgib mõistlikke parimaid tavasid?

1. Näita mulle punase auto pilti
2. Näita mulle punast Volvo XC90-t, mis on pargitud kaljuserval loojuva päikese taustal
3. Näita mulle punast Volvo XC90-t

Vastus: 2, see on parim prompt, sest kirjeldab „mida“ ning sisaldab täpseid üksikasju (mitte lihtsalt suvalist autot, vaid kindlat marki ja mudelit) ning kirjeldab ka üldist olustikku. Järgmine parim on 3, sest ka selles on palju kirjeldavat teavet.

## 🚀 Väljakutse

Proovige kasutada „vihje“ tehnikat selle promptiga: täiendage lauset „Näita mulle punast Volvo mudeli XC90 autot ja “. Mida mudel vastab ja kuidas seda vastust täiustaksite?

## Suurepärane töö! Jätkake õppimist

Kas soovite rohkem teada saada promptide koostamise eri mõistete kohta? Minge lehele [Edasiõppimine](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) et leida selle teema kohta veel häid õppematerjale.

Minge 5. õppetunni juurde, kus vaatleme [täiustatud promptide koostamise tehnikaid](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->