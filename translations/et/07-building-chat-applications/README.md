# Generatiivsel tehisintellektil põhinevate vestlusrakenduste loomine

[![Generatiivsel tehisintellektil põhinevate vestlusrakenduste loomine](../../../translated_images/et/07-lesson-banner.a279b937f2843833.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/R9V0ZY1BEQo?si=IHuU-fS9YWT8s4sA)

> _(Selle õppetunni video vaatamiseks klõpsake ülaloleval pildil)_

Nüüd, kui oleme näinud, kuidas luua teksti genereerivaid rakendusi, vaatame lähemalt vestlusrakendusi.

Vestlusrakendused on saanud meie igapäevaelu osaks ning pakuvad enamat kui lihtsalt vahendit mitteametlikuks vestluseks. Need on klienditeeninduse, tehnilise toe ja isegi keerukate nõustamissüsteemide lahutamatu osa. Tõenäoliselt olete hiljuti mõnest vestlusrakendusest abi saanud. Kui integreerime nendesse platvormidesse üha arenenumaid tehnoloogiaid, nagu generatiivne tehisintellekt, suureneb keerukus ja kasvavad ka väljakutsed.

Mõned küsimused, millele peame vastused leidma:

- **Rakenduse loomine**. Kuidas saame neid tehisintellektil põhinevaid rakendusi konkreetseteks kasutusjuhtudeks tõhusalt luua ja sujuvalt integreerida?
- **Seire**. Kuidas saame pärast juurutamist jälgida ja tagada, et rakendused toimivad kõrgeimal kvaliteeditasemel nii funktsionaalsuse kui ka järgimise poolest? [vastutustundliku tehisintellekti kuus põhimõtet](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst)?

Automatiseerimise ning sujuva inimese ja masina vahelise suhtluse ajastusse süvenedes muutub oluliseks mõista, kuidas generatiivne tehisintellekt muudab vestlusrakenduste ulatust, sügavust ja kohanemisvõimet. Selles õppetunnis uurime arhitektuuri aspekte, mis toetavad neid keerukaid süsteeme, käsitleme nende peenhäälestamise meetodeid valdkonnapõhiste ülesannete jaoks ning hindame vastutustundliku tehisintellekti juurutamise tagamiseks olulisi mõõdikuid ja kaalutlusi.

## Sissejuhatus

Selles õppetunnis käsitletakse järgmist:

- Võtted vestlusrakenduste tõhusaks loomiseks ja integreerimiseks.
- Kuidas rakendusi kohandada ja peenhäälestada.
- Vestlusrakenduste tõhusa seire strateegiad ja kaalutlused.

## Õpieesmärgid

Selle õppetunni lõpuks oskate:

- Kirjeldada vestlusrakenduste olemasolevatesse süsteemidesse loomise ja integreerimisega seotud kaalutlusi.
- Kohandada vestlusrakendusi konkreetseteks kasutusjuhtudeks.
- Tuvastada tehisintellektil põhinevate vestlusrakenduste kvaliteedi tõhusaks jälgimiseks ja säilitamiseks olulised mõõdikud ning kaalutlused.
- Tagada tehisintellekti vastutustundlik kasutamine vestlusrakendustes.

## Generatiivse tehisintellekti integreerimine vestlusrakendustesse

Vestlusrakenduste täiustamine generatiivse tehisintellektiga ei tähenda üksnes nende nutikamaks muutmist, vaid ka arhitektuuri, jõudluse ja kasutajaliidese optimeerimist, et pakkuda kvaliteetset kasutuskogemust. Selleks tuleb uurida arhitektuuri aluseid, API-integratsioone ja kasutajaliidese kaalutlusi. Selle jaotise eesmärk on pakkuda põhjalikku teekaarti nende keerukate teemade käsitlemiseks, olenemata sellest, kas ühendate rakendused olemasolevate süsteemidega või loote eraldiseisvaid platvorme.

Selle jaotise lõpuks on teil vajalikud teadmised vestlusrakenduste tõhusaks loomiseks ja lõimimiseks.

### Vestlusrobot või vestlusrakendus?

Enne vestlusrakenduste loomise juurde asumist võrdleme vestlusroboteid tehisintellektil põhinevate vestlusrakendustega, mille rollid ja funktsioonid on erinevad. Vestlusroboti peamine eesmärk on automatiseerida konkreetseid vestlusülesandeid, näiteks vastata korduma kippuvatele küsimustele või jälgida paki liikumist. Tavaliselt juhib seda reeglipõhine loogika või keerukad tehisintellekti algoritmid. Seevastu tehisintellektil põhinev vestlusrakendus on palju laiahaardelisem keskkond, mille eesmärk on hõlbustada inimkasutajate vahelist digisuhtlust, näiteks teksti-, hääl- ja videovestlusi. Selle määrav omadus on generatiivse tehisintellekti mudeli integreerimine, mis jäljendab nüansirohkeid inimlikke vestlusi ning loob vastuseid mitmesuguse sisendi ja kontekstuaalsete vihjete põhjal. Generatiivsel tehisintellektil põhinev vestlusrakendus saab osaleda avatud teemadel peetavates aruteludes, kohaneda muutuvate vestluskontekstidega ning luua isegi loomingulist või keerukat dialoogi.

Allolevas tabelis on esitatud peamised erinevused ja sarnasused, mis aitavad mõista nende eri rolle digisuhtluses.

| Vestlusrobot                               | Generatiivsel tehisintellektil põhinev vestlusrakendus |
| ------------------------------------- | -------------------------------------- |
| Ülesandekeskne ja reeglipõhine           | Kontekstitundlik                          |
| Sageli suurematesse süsteemidesse integreeritud  | Võib sisaldada üht või mitut vestlusrobotit      |
| Piirdub programmeeritud funktsioonidega       | Kasutab generatiivse tehisintellekti mudeleid      |
| Spetsialiseeritud ja struktureeritud suhtlus | Võimeline pidama avatud teemadel arutelusid     |

### Eelehitatud funktsioonide kasutamine SDK-de ja API-de abil

Vestlusrakenduse loomisel tasub esmalt hinnata, mis on juba saadaval. SDK-de ja API-de kasutamine vestlusrakenduste loomiseks on mitmel põhjusel kasulik strateegia. Hästi dokumenteeritud SDK-de ja API-de integreerimisega loote oma rakendusele head eeldused pikaajaliseks eduks ning lahendate skaleeritavuse ja hooldusega seotud probleeme.

- **Kiirendab arendusprotsessi ja vähendab lisakulusid**: Eelehitatud funktsioonide kasutamine selle asemel, et läbida nende ise loomise kulukas protsess, võimaldab keskenduda rakenduse muudele, teie jaoks olulisematele aspektidele, näiteks äriloogikale.
- **Parem jõudlus**: Funktsionaalsust algusest peale luues küsite varem või hiljem endalt: „Kuidas see skaleerub? Kas see rakendus suudab toime tulla kasutajate arvu järsu kasvuga?” Hästi hooldatud SDK-del ja API-del on sageli nende probleemide lahendamiseks sisseehitatud lahendused.
- **Lihtsam hooldus**: Uuendusi ja täiustusi on lihtsam hallata, sest enamasti piisab API-de ja SDK-de puhul teegi uuendamisest, kui ilmub selle uus versioon.
- **Juurdepääs tipptasemel tehnoloogiale**: Ulatuslike andmestike põhjal peenhäälestatud ja treenitud mudelite kasutamine annab teie rakendusele loomuliku keele töötlemise võimekuse.

SDK või API funktsioonide kasutamiseks tuleb tavaliselt hankida luba pakutavate teenuste kasutamiseks, enamasti kordumatu võtme või autentimistõendi abil. Vaatame, kuidas see käib, kasutades OpenAI Pythoni teeki. Saate seda ka ise proovida järgmises [OpenAI märkmikus](./python/oai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) või [Azure OpenAI Servicesi märkmikus](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreys) selle õppetunni jaoks.

```python
import os
from openai import OpenAI

API_KEY = os.getenv("OPENAI_API_KEY","")

client = OpenAI(
    api_key=API_KEY
    )

response = client.responses.create(model="gpt-6-luna", input="Suggest two titles for an instructional lesson on chat applications for generative AI.", store=False)
print(response.output_text)
```

Ülaltoodud näites kasutatakse viiba täitmiseks Responses API-ga mudelit GPT-5 mini, kuid pange tähele, et API-võti määratakse enne seda. Kui te võtit ei määraks, kuvataks tõrketeade.

## Kasutajakogemus (UX)

Vestlusrakendustele kehtivad üldised kasutajakogemuse põhimõtted, kuid masinõppe komponentide tõttu tuleb arvestada ka järgmiste aspektidega.

- **Mitmetimõistetavuse lahendamise võimalus**: Generatiivse tehisintellekti mudelid annavad vahel mitmetimõistetavaid vastuseid. Kasulik võib olla funktsioon, mis võimaldab kasutajal paluda selgitust, kui ta sellise probleemiga kokku puutub.
- **Konteksti säilitamine**: Arenenud generatiivse tehisintellekti mudelid suudavad vestluse konteksti meeles pidada, mis võib kasutajakogemuse jaoks vajalik olla. Kui kasutajad saavad konteksti hallata ja selle üle kontrolli omada, paraneb kasutajakogemus, kuid samas tekib oht säilitada tundlikku kasutajateavet. Kaalutlused selle kohta, kui kaua teavet talletatakse, näiteks säilitamispoliitika kehtestamine, aitavad tasakaalustada konteksti vajadust ja privaatsust.
- **Isikupärastamine**: Tänu õppimis- ja kohanemisvõimele pakuvad tehisintellekti mudelid kasutajale individuaalset kogemust. Kasutajakogemuse kohandamine selliste funktsioonidega nagu kasutajaprofiilid ei pane kasutajat üksnes tundma, et teda mõistetakse, vaid aitab tal ka konkreetseid vastuseid leida ning muudab suhtluse tõhusamaks ja rahuldust pakkuvamaks.

Üks isikupärastamise näide on OpenAI ChatGPT seadistus „Kohandatud juhised”. See võimaldab teil jagada teavet enda kohta, mis võib olla teie viipade jaoks oluline kontekst. Siin on näide kohandatud juhisest.

![ChatGPT kohandatud juhiste seaded](../../../translated_images/et/custom-instructions.b96f59aa69356fcf.webp?WT.mc_id=academic-105485-koreyst)

See „profiil” palub ChatGPT-l koostada lingitud loendite kohta tunnikava. Pange tähele, et ChatGPT arvestab sellega, et kasutaja võib oma kogemuse põhjal soovida põhjalikumat tunnikava.

![ChatGPT viip lingitud loendite teemalise tunnikava koostamiseks](../../../translated_images/et/lesson-plan-prompt.cc47c488cf1343df.webp?WT.mc_id=academic-105485-koreyst)

### Microsofti suurte keelemudelite süsteemiviipade raamistik

[Microsoft on andnud juhised](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/system-message#define-the-models-output-format?WT.mc_id=academic-105485-koreyst) tõhusate süsteemiviipade kirjutamiseks, et LLM-id vastuseid genereeriksid; juhised jagunevad neljaks valdkonnaks:

1. Määratlege mudeli sihtrühm ning selle võimalused ja piirangud.
2. Määratlege mudeli väljundvorming.
3. Tooge konkreetseid näiteid, mis kirjeldavad mudeli soovitud käitumist.
4. Lisage käitumist suunavad kaitsemeetmed.

### Juurdepääsetavus

Olenemata sellest, kas kasutajal on nägemis-, kuulmis-, liikumis- või kognitiivne puue, peab hästi kujundatud vestlusrakendus olema kõigile kasutatav. Järgmises loendis kirjeldatakse konkreetseid funktsioone, mis parandavad eri puudega kasutajate juurdepääsetavust.

- **Nägemispuudega kasutajatele mõeldud funktsioonid**: Suure kontrastsusega teemad ja muudetava suurusega tekst, ühilduvus ekraanilugejatega.
- **Kuulmispuudega kasutajatele mõeldud funktsioonid**: Teksti kõneks ja kõne tekstiks teisendamise funktsioonid, heliteavituste visuaalsed märguanded.
- **Liikumispuudega kasutajatele mõeldud funktsioonid**: Klaviatuuriga navigeerimise tugi, häälkäsklused.
- **Kognitiivse puudega kasutajatele mõeldud funktsioonid**: Lihtsustatud keele valikud.

## Valdkonnapõhiste keelemudelite kohandamine ja peenhäälestamine

Kujutage ette vestlusrakendust, mis mõistab teie ettevõtte erialakeelt ja oskab ette näha küsimusi, mida selle kasutajad tavaliselt esitavad. Mainimist väärivad paar lähenemisviisi:

- **DSL-mudelite kasutamine**. DSL tähistab valdkonnapõhist keelt. Võite kasutada konkreetses valdkonnas treenitud DSL-mudelit, et mõista selle valdkonna mõisteid ja olukordi.
- **Peenhäälestamine**. Peenhäälestamine on mudeli täiendav treenimine konkreetsete andmetega.

## Kohandamine: DSL-i kasutamine

Valdkonnapõhiste keelemudelite kasutamine (DSL-mudelid) võivad suurendada kasutajate kaasatust, pakkudes spetsialiseeritud ja kontekstipõhist suhtlust. See on mudel, mis on treenitud või peenhäälestatud mõistma ja looma teksti konkreetse valdkonna, tööstusharu või teema kohta. DSL-mudeli kasutamise võimalused ulatuvad mudeli algusest peale treenimisest kuni olemasolevate mudelite kasutamiseni SDK-de ja API-de kaudu. Teine võimalus on peenhäälestamine, mille käigus kohandatakse olemasolevat eeltreenitud mudelit konkreetse valdkonna jaoks.

## Kohandamine: peenhäälestamine

Peenhäälestamist kaalutakse sageli siis, kui eeltreenitud mudel ei vasta spetsialiseeritud valdkonna või konkreetse ülesande vajadustele.

Näiteks on meditsiinilised päringud keerukad ja nõuavad palju konteksti. Kui meditsiinitöötaja paneb patsiendile diagnoosi, tugineb see mitmesugustele teguritele, näiteks elustiilile või varasematele terviseprobleemidele, ning diagnoosi kinnitamiseks võidakse kasutada ka värskeid meditsiiniajakirju. Sellistes nüansirohketes olukordades ei saa üldotstarbelist tehisintellektil põhinevat vestlusrakendust usaldusväärseks teabeallikaks pidada.

### Stsenaarium: meditsiinirakendus

Vaatleme vestlusrakendust, mis aitab meditsiinitöötajatel leida kiiresti ravijuhiseid, ravimite koostoimeid või hiljutisi uurimistulemusi.

Üldotstarbeline mudel võib sobida lihtsatele meditsiiniküsimustele vastamiseks või üldise nõu andmiseks, kuid järgmiste teemadega võib see hätta jääda:

- **Väga spetsiifilised või keerukad juhtumid**. Näiteks võib neuroloog küsida rakenduselt: „Millised on praegused parimad tavad ravimresistentse epilepsia raviks lastel?”
- **Värskete arengusuundade puudumine**. Üldotstarbelisel mudelil võib olla keeruline anda ajakohast vastust, mis hõlmab neuroloogia ja farmakoloogia viimaseid arengusuundi.

Sellistel juhtudel võib mudeli peenhäälestamine spetsiaalse meditsiinilise andmestikuga oluliselt parandada selle võimet käsitleda neid keerukaid meditsiinilisi päringuid täpsemalt ja usaldusväärsemalt. Selleks on vaja juurdepääsu suurele ja asjakohasele andmestikule, mis kajastab lahendamist vajavaid valdkonnapõhiseid probleeme ja küsimusi.

## Kvaliteetse tehisintellektil põhineva vestluskogemuse kaalutlused

Selles jaotises kirjeldatakse kvaliteetsete vestlusrakenduste kriteeriume, sealhulgas rakendatavate mõõdikute kogumist ja tehisintellekti vastutustundlikku kasutamist toetava raamistiku järgimist.

### Olulised mõõdikud

Rakenduse kvaliteetse toimivuse säilitamiseks on tähtis jälgida olulisi mõõdikuid ja kaalutlusi. Need näitajad aitavad tagada rakenduse funktsionaalsust ning hinnata tehisintellekti mudeli ja kasutajakogemuse kvaliteeti. Allpool on loetletud põhilised tehisintellekti ja kasutajakogemuse mõõdikud, mida tasub arvesse võtta.

| Mõõdik                        | Määratlus                                                                                                             | Vestlusrakenduse arendaja kaalutlused                                         |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Tööaeg**                    | Mõõdab aega, mil rakendus töötab ja on kasutajatele kättesaadav.                                              | Kuidas vähendate seisakuid?                                           |
| **Reageerimisaeg**             | Aeg, mis kulub rakendusel kasutaja päringule vastamiseks.                                                          | Kuidas optimeerida päringute töötlemist, et lühendada reageerimisaega?           |
| **Täpsus**                 | Õigesti positiivsete ennustuste osakaal kõigist positiivsetest ennustustest                                     | Kuidas kontrollite oma mudeli täpsust?                        |
| **Saagis (Tundlikkus)**      | Õigesti positiivsete ennustuste osakaal kõigist tegelikest positiivsetest juhtudest                                               | Kuidas mõõdate ja parandate saagist?                                  |
| **F1-skoor**                  | Täpsuse ja saagise harmooniline keskmine, mis tasakaalustab nende vahelist kompromissi.                                   | Milline on teie siht-F1-skoor? Kuidas tasakaalustate täpsust ja saagist?  |
| **Perpleksus**                | Mõõdab, kui hästi vastab mudeli ennustatud tõenäosusjaotus andmete tegelikule jaotusele. | Kuidas vähendate perpleksust?                                         |
| **Kasutajate rahulolu mõõdikud** | Mõõdavad kasutaja arusaama rakendusest. Sageli kogutakse neid küsitluste kaudu.                                     | Kui sageli kogute kasutajatelt tagasisidet? Kuidas muudate oma tegevust selle põhjal? |
| **Veamäär**                | Määr, millega mudel teeb arusaamisel või väljundite koostamisel vigu.                                                 | Millised strateegiad on teil veamäära vähendamiseks kasutusel?               |
| **Ümberõppetsüklid**         | Sagedus, millega mudelit uute andmete ja teadmiste arvestamiseks uuendatakse.                                    | Kui sageli mudelit ümber treenite? Mis käivitab ümberõppetsükli?   |
| **Anomaaliate tuvastamine**         | Tööriistad ja võtted ebatavaliste mustrite tuvastamiseks, mis ei vasta eeldatavale käitumisele.                        | Kuidas anomaaliatele reageerite?                                        |

### Vastutustundliku tehisintellekti tavade rakendamine vestlusrakendustes

Microsofti vastutustundliku tehisintellekti lähenemisviisis on määratletud kuus põhimõtet, millest tuleks tehisintellekti arendamisel ja kasutamisel lähtuda. Allpool on toodud põhimõtted, nende määratlused ning kaalutlused vestlusrakenduse arendajale ja põhjused, miks neid tõsiselt võtta.

| Põhimõtted             | Microsofti määratlus                                | Vestlusrakenduse arendaja kaalutlused                                      | Miks see oluline on                                                                     |
| ---------------------- | ----------------------------------------------------- | ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Õiglus               | Tehisintellekti süsteemid peaksid kohtlema kõiki inimesi õiglaselt.            | Veenduge, et vestlusrakendus ei diskrimineeriks kasutajaandmete põhjal.  | Kasutajate usalduse ja kaasatuse suurendamiseks ning õiguslike tagajärgede vältimiseks.                |
| Töökindlus ja ohutus | Tehisintellekti süsteemid peaksid toimima töökindlalt ja ohutult.        | Rakendage testimist ja tõrkekaitseid, et minimeerida vigu ja riske.         | See tagab kasutajate rahulolu ja aitab vältida võimalikku kahju.                                 |
| Privaatsus ja turvalisus   | Tehisintellekti süsteemid peaksid olema turvalised ja austama privaatsust.      | Rakendage tugevat krüpteerimist ja andmekaitsemeetmeid.              | Tundlike kasutajaandmete kaitsmiseks ja privaatsusseaduste järgimiseks.                         |
| Kaasavus          | Tehisintellekti süsteemid peaksid andma kõigile võimalusi ja kaasama inimesi. | Kujundage kasutajaliides/ja kasutajakogemus, mis on eri sihtrühmadele juurdepääsetav ja hõlpsasti kasutatav. | See tagab, et rakendust saab tõhusalt kasutada laiem ring inimesi.                   |
| Läbipaistvus           | Tehisintellekti süsteemid peaksid olema arusaadavad.                  | Esitage tehisintellekti vastuste kohta selge dokumentatsioon ja põhjendused.            | Kasutajad usaldavad süsteemi tõenäolisemalt, kui nad mõistavad, kuidas otsuseid tehakse. |
| Vastutus         | Inimesed peaksid vastutama tehisintellekti süsteemide eest.          | Kehtestage selge protsess tehisintellekti otsuste auditeerimiseks ja täiustamiseks.     | See võimaldab pidevat täiustamist ja vigade korral parandusmeetmete rakendamist.               |

## Ülesanne

Vaadake [ülesannet](../../../07-building-chat-applications/python?WT.mc_id=academic-105485-koreyst). See juhatab teid läbi harjutuste seeria: alates esimeste vestlusviipade käivitamisest kuni teksti liigitamise ja kokkuvõtete tegemiseni ning muuni. Pange tähele, et ülesanded on saadaval eri programmeerimiskeeltes!

## Tubli töö! Jätka teekonda

Pärast selle õppetunni läbimist tutvuge meie [generatiivse tehisintellekti õpperessursside koguga](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) et oma generatiivse tehisintellekti alaseid teadmisi edasi arendada!

Minge edasi 8. õppetunni juurde, et näha, kuidas alustada [otsingurakenduste loomist](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->