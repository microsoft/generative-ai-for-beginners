# Vähese koodiga tehisintellektirakenduste loomine

[![Vähese koodiga tehisintellektirakenduste loomine](../../../translated_images/et/10-lesson-banner.a01ac8fe3fd86310.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/1vzq3Nd8GBA?si=h6LHWJXdmqf6mhDg)

> _(Selle õppetunni video vaatamiseks klõpsake ülaloleval pildil)_

## Sissejuhatus

Nüüd, kui oleme õppinud pildigeneratsiooni rakendusi looma, räägime vähesest koodist. Generatiivset tehisintellekti saab kasutada paljudes valdkondades, sealhulgas vähese koodiga arenduses. Aga mis on vähese koodiga arendus ja kuidas saame sellele tehisintellekti lisada?

Rakenduste ja lahenduste loomine on Low Code Development Platformsi abil muutunud lihtsamaks nii traditsioonilistele arendajatele kui ka mittearendajatele. Low Code Development Platforms võimaldavad luua rakendusi ja lahendusi vähese koodi või üldse ilma koodita. Selleks pakutakse visuaalset arenduskeskkonda, kus saab rakenduste ja lahenduste loomiseks komponente pukseerida. Nii saab rakendusi ja lahendusi kiiremini ning vähemate ressurssidega luua. Selles õppetunnis uurime põhjalikult, kuidas kasutada Power Platformi vähese koodiga arenduseks ja kuidas seda tehisintellekti abil täiustada.

Power Platform annab organisatsioonidele võimaluse innustada oma meeskondi looma ise lahendusi intuitiivses vähese koodiga või koodivabas keskkonnas. See keskkond aitab lahenduste loomist lihtsustada. Power Platformi abil saab lahendusi luua päevade või nädalatega, mitte kuude või aastatega. Power Platform koosneb viiest põhitootest: Power Apps, Power Automate, Power BI, Power Pages ja Copilot Studio.

Selles õppetunnis käsitletakse järgmist:

- Generatiivse tehisintellekti tutvustus Power Platformis
- Copiloti tutvustus ja selle kasutamine
- Generatiivse tehisintellekti kasutamine rakenduste ja voogude loomiseks Power Platformis
- Power Platformi tehisintellekti mudelite mõistmine AI Builderi abil
- Arukate agentide loomine Microsoft Copilot Studios

## Õpieesmärgid

Selle õppetunni lõpuks oskate:

- mõista, kuidas Copilot Power Platformis töötab.

- luua meie haridusiduettevõtte jaoks õpilaste ülesannete jälgimise rakenduse.

- luua arvete töötlemise voo, mis kasutab tehisintellekti arvete teabe eraldamiseks.

- rakendada GPT tehisintellekti mudeliga teksti loomisel parimaid tavasid.

- mõista, mis on Microsoft Copilot Studio ja kuidas sellega arukaid agente luua.

Selles õppetunnis kasutatavad tööriistad ja tehnoloogiad on järgmised:

- **Power Apps**, õpilaste ülesannete jälgimise rakenduse jaoks; see pakub vähese koodiga arenduskeskkonda andmete jälgimise, haldamise ja nendega suhtlemise rakenduste loomiseks.

- **Dataverse**, õpilaste ülesannete jälgimise rakenduse andmete salvestamiseks; Dataverse pakub rakenduse andmete salvestamiseks vähese koodiga andmeplatvormi.

- **Power Automate**, arvete töötlemise voo jaoks; see pakub vähese koodiga arenduskeskkonda töövoogude loomiseks, millega arvete töötlemist automatiseerida.

- **AI Builder**, arvete töötlemise tehisintellekti mudeli jaoks; kasutate meie iduettevõtte arvete töötlemiseks valmis tehisintellekti mudeleid.

## Generatiivne tehisintellekt Power Platformis

Vähese koodiga arenduse ja rakenduste täiustamine generatiivse tehisintellektiga on Power Platformi üks põhifookusi. Eesmärk on võimaldada kõigil luua tehisintellektil põhinevaid rakendusi, saite ja armatuurlaudu ning automatiseerida tehisintellekti abil protsesse, _ilma et oleks vaja andmeteaduse alaseid teadmisi_. See eesmärk saavutatakse, lõimides generatiivse tehisintellekti Power Platformi vähese koodiga arenduskogemusse Copiloti ja AI Builderi kujul.

### Kuidas see toimib?

Copilot on tehisintellektil põhinev abiline, mis võimaldab teil Power Platformi lahendusi luua, kirjeldades oma nõudeid loomulikus keeles mitme vestlusliku sammuna. Näiteks võite paluda tehisintellekti abilisel määrata, milliseid välju rakendus kasutab, ning see loob nii rakenduse kui ka selle aluseks oleva andmemudeli. Võite ka täpsustada, kuidas Power Automates voogu seadistada.

Copiloti funktsioone saab kasutada rakenduse ekraanidel, et kasutajad saaksid vestlusliku suhtluse kaudu uusi teadmisi avastada.

AI Builder on Power Platformis saadaval olev vähese koodiga tehisintellekti võimekus, mis võimaldab kasutada tehisintellekti mudeleid protsesside automatiseerimiseks ja tulemuste ennustamiseks. AI Builderi abil saate tuua tehisintellekti oma rakendustesse ja voogudesse, mis ühenduvad teie andmetega Dataverse'is või mitmesugustes pilvandmeallikates, näiteks SharePointis, OneDrive'is või Azure'is.

Copilot on saadaval kõigis Power Platformi toodetes: Power Appsis, Power Automates, Power BIs, Power Pagesis ja Copilot Studios (varem Power Virtual Agents). AI Builder on saadaval Power Appsis ja Power Automates. Selles õppetunnis keskendume sellele, kuidas kasutada Copiloti ja AI Builderit Power Appsis ja Power Automates, et luua lahendus meie haridusiduettevõttele.

### Copilot Power Appsis

Power Platformi osana pakub Power Apps vähese koodiga arenduskeskkonda andmete jälgimise, haldamise ja nendega suhtlemise rakenduste loomiseks. See on rakenduste arendusteenuste komplekt, millel on skaleeritav andmeplatvorm ja võimalus luua ühendusi pilveteenuste ning kohapealsete andmetega. Power Apps võimaldab luua rakendusi, mis töötavad brauserites, tahvelarvutites ja telefonides ning mida saab töökaaslastega jagada. Power Apps muudab lihtsa kasutajaliidese abil rakenduste arendamise kasutajatele hõlpsasti omandatavaks, nii et kohandatud rakendusi saavad luua kõik ärikasutajad ja professionaalsed arendajad. Rakenduste arenduskogemust täiustab ka generatiivne tehisintellekt Copiloti kaudu.

Power Appsi Copiloti tehisintellektil põhinev abiline võimaldab kirjeldada, millist rakendust vajate ja millist teavet soovite rakendusega jälgida, koguda või kuvada. Seejärel loob Copilot teie kirjelduse põhjal kohanduva Canvas-rakenduse. Seejärel saate rakendust oma vajadustele vastavaks kohandada. Tehisintellektil põhinev Copilot loob ja soovitab ka Dataverse'i tabelit koos väljadega, mida vajate jälgitavate andmete salvestamiseks, ning näidisandmetega. Vaatame selles õppetunnis hiljem, mis on Dataverse ja kuidas seda Power Appsis kasutada. Seejärel saate tabelit vestluslike sammude kaudu tehisintellekti abilisel põhineva Copiloti funktsiooni abil oma vajadustele vastavaks kohandada. See funktsioon on kohe saadaval Power Appsi avakuval.

### Copilot Power Automates

Power Platformi osana võimaldab Power Automate kasutajatel luua rakenduste ja teenuste vahel automatiseeritud töövooge. See aitab automatiseerida korduvaid äriprotsesse, näiteks suhtlust, andmete kogumist ja otsuste kinnitamist. Selle lihtsa kasutajaliidese abil saavad tööülesandeid automatiseerida igasuguse tehnilise pädevusega kasutajad, (algajatest kogenud arendajateni) . Töövoogude arenduskogemust täiustab ka generatiivne tehisintellekt Copiloti kaudu.

Power Automate'i Copiloti tehisintellektil põhinev abiline võimaldab kirjeldada, millist voogu vajate ja milliseid toiminguid see tegema peab. Seejärel loob Copilot teie kirjelduse põhjal voo. Seejärel saate voogu oma vajadustele vastavaks kohandada. Tehisintellektil põhinev Copilot loob ja soovitab ka toiminguid, mida vajate automatiseeritava ülesande täitmiseks. Vaatame selles õppetunnis hiljem, mis on vood ja kuidas neid Power Automates kasutada. Seejärel saate toiminguid vestluslike sammude kaudu tehisintellekti abilisel põhineva Copiloti funktsiooni abil oma vajadustele vastavaks kohandada. See funktsioon on kohe saadaval Power Automate'i avakuval.

## Arukate agentide loomine Microsoft Copilot Studio abil

[Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio?WT.mc_id=academic-105485-koreyst) (varem Power Virtual Agents) on Power Platformi vähese koodiga liige, mille abil luua **tehisintellekti agente** — vestluslikke copilote, mis saavad kasutajate nimel küsimustele vastata, toiminguid teha ja ülesandeid automatiseerida. Nii nagu ülejäänud Power Platformi puhul, luuakse ka need agendid visuaalses, loomulikul keelel põhinevas keskkonnas: kirjeldate, mida soovite, et agent teeks, ja Copilot Studio aitab koostada selle juhised, teadmised ja toimingud.

Meie haridusiduettevõtte jaoks võiksite luua agendi, mis vastab õpilaste küsimustele kursuste kohta, kontrollib ülesannete tähtaegu ja saadab isegi õppejõule e-kirju — kõike seda ilma koodi kirjutamata.

Siin on mõned uusimad võimalused, mis muudavad Copilot Studio võimsaks:

- **Teie teadmiste põhjal loodud vastused**. Selle asemel et iga vestlus käsitsi valmis kirjutada, saate ühendada **teadmiste allikad** — avalikud veebisaidid, SharePointi, OneDrive'i, Dataverse'i, üles laaditud failid või konnektorite kaudu kättesaadavad ettevõtteandmed — ja agent koostab nende põhjal allikatele tuginevaid vastuseid.

- **Generatiivne orkestreerimine**. Jäikade käivitusfraaside kasutamise asemel mõistab agent tehisintellekti abil päringut ning otsustab dünaamiliselt, milliseid teadmisi, teemasid ja toiminguid vastuse leidmiseks kombineerida, sealhulgas mitu sammu järjest ühendada.

- **Toimingud ja konnektorid**. Agendid saavad *teha* asju, mitte ainult vestelda. Agendile saab anda toiminguid, mida toetavad enam kui 1500 valmis Power Platformi konnektorit, Power Automate'i vood, kohandatud REST API-d, viibad või **Model Context Protocoli (MCP)** serverid.

- **Autonoomsed agendid**. Agendid ei piirdu vestlusaknas vastamisega. Saate luua **autonoomseid agente** mis käivituvad sündmuste peale — näiteks uue e-kirja, Dataverse'is loodud uue kirje või üles laaditud faili korral — ja tegutsevad seejärel taustal ülesande täitmiseks.

- **Mitme agendi orkestreerimine**. Agendid saavad kutsuda teisi agente. Copilot Studio agent saab suunata ülesande edasi teistele agentidele või lasta neil oma võimalusi täiendada. Nende hulka kuuluvad Microsoft 365 Copilotis avaldatud ja Microsoft Foundrys loodud agendid.

- **Mudeli valimine**. Lisaks sisseehitatud mudelitele saate kasutada Microsoft Foundry mudelikataloogi mudeleid, et kohandada seda, kuidas teie agent arutleb ja vastab.

- **Avaldamine kõikjal**. Pärast loomist saab agendi avaldada mitmes kanalis — Microsoft Teamsis, Microsoft 365 Copilotis, veebisaidil, kohandatud rakenduses ja mujal — ning turvet, autentimist ja analüütikat hallata Power Platformi halduskeskkonnas.

Esimese agendi loomist saate alustada aadressil [copilotstudio.microsoft.com](https://copilotstudio.microsoft.com?WT.mc_id=academic-105485-koreyst) ja lisateavet leiate [Microsoft Copilot Studio dokumentatsioonist](https://learn.microsoft.com/microsoft-copilot-studio/?WT.mc_id=academic-105485-koreyst).

## Ülesanne: hallake meie iduettevõtte õpilaste ülesandeid ja arveid Copiloti abil

Meie iduettevõte pakub õpilastele veebikursusi. Ettevõte on kiiresti kasvanud ja tal on nüüd raskusi kursuste nõudlusega sammu pidamisega. Ettevõte on palganud teid Power Platformi arendajaks, et aitaksite luua vähese koodiga lahenduse õpilaste ülesannete ja arvete haldamiseks. Lahendus peab aitama rakenduse kaudu õpilaste ülesandeid jälgida ja hallata ning töövoo abil arvete töötlemist automatiseerida. Teil paluti lahenduse arendamisel kasutada generatiivset tehisintellekti.

Copiloti kasutamist alustades saate kasutada [Power Platformi Copiloti viipade teeki](https://github.com/pnp/powerplatform-prompts?WT.mc_id=academic-109639-somelezediko) viipade leidmiseks. See teek sisaldab viipade loendit, mida saate kasutada Copilotiga rakenduste ja voogude loomiseks. Samuti saate teegi viipade abil aimu, kuidas oma nõudeid Copilotile kirjeldada.

### Looge meie iduettevõtte jaoks õpilaste ülesannete jälgimise rakendus

Meie iduettevõtte õpetajatel on olnud raskusi õpilaste ülesannete jälgimisega. Nad on kasutanud ülesannete jälgimiseks arvutustabelit, kuid õpilaste arvu kasvades on selle haldamine muutunud keeruliseks. Nad palusid teil luua rakenduse, mis aitaks ülesandeid jälgida ja hallata. Rakendus peab võimaldama uusi ülesandeid lisada, ülesandeid vaadata, muuta ja kustutada. Samuti peab rakendus võimaldama õpetajatel ja õpilastel vaadata, millised ülesanded on hinnatud ja millised mitte.

Loote rakenduse Power Appsi Copiloti abil, järgides alltoodud juhiseid:

1. Minge [Power Appsi](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) avakuvale.

1. Kirjeldage avakuva tekstialal rakendust, mida soovite luua. Näiteks **_Soovin luua rakenduse õpilaste ülesannete jälgimiseks ja haldamiseks_**. Klõpsake nuppu **Saada** et saata viip tehisintellektil põhinevale Copilotile.

![Kirjeldage rakendust, mida soovite luua](../../../translated_images/et/copilot-chat-prompt-powerapps.84250f341d060830.webp?WT.mc_id=academic-105485-koreyst)

1. Tehisintellektil põhinev Copilot soovitab Dataverse'i tabelit koos väljadega, mida vajate jälgitavate andmete salvestamiseks, ning näidisandmetega. Seejärel saate tabelit vestluslike sammude kaudu tehisintellekti abilisel põhineva Copiloti funktsiooni abil oma vajadustele vastavaks kohandada.

   > **Tähtis**: Dataverse on Power Platformi aluseks olev andmeplatvorm. See on vähese koodiga andmeplatvorm rakenduse andmete salvestamiseks. See on täishallatud teenus, mis salvestab andmeid turvaliselt Microsofti pilve ja on ette nähtud teie Power Platformi keskkonnas kasutamiseks. Teenusel on sisseehitatud andmehalduse võimalused, näiteks andmete klassifitseerimine, andmete päritolu jälgimine, üksikasjalik juurdepääsukontroll ja palju muud. Dataverse'i kohta saate lisateavet [siit](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

   ![Uue tabeli soovitatud väljad](../../../translated_images/et/copilot-dataverse-table-powerapps.f4cc07b5d5f9327b.webp?WT.mc_id=academic-105485-koreyst)

1. Õpetajad soovivad saata õpilastele, kes on oma ülesanded esitanud, e-kirju, et hoida neid kursis ülesannete edenemisega. Tabelisse õpilase e-posti aadressi salvestava uue välja lisamiseks saate kasutada Copiloti. Näiteks võite kasutada tabelisse uue välja lisamiseks järgmist viipa: **_Soovin lisada veeru õpilase e-posti aadressi salvestamiseks_**. Klõpsake nuppu **Saada** et saata viip tehisintellektil põhinevale Copilotile.

![Uue välja lisamine](../../../translated_images/et/copilot-new-column.35e15ff21acaf274.webp?WT.mc_id=academic-105485-koreyst)

1. Tehisintellektil põhinev Copilot loob uue välja, mida saate seejärel oma vajadustele vastavaks kohandada.

1. Kui olete tabeliga valmis, klõpsake nuppu **Loo rakendus** rakenduse loomiseks.

1. Tehisintellektil põhinev Copilot loob teie kirjelduse põhjal kohanduva Canvas-rakenduse. Seejärel saate rakendust oma vajadustele vastavaks kohandada.

1. Et õpetajad saaksid õpilastele e-kirju saata, saate Copiloti abil lisada rakendusse uue kuva. Näiteks võite rakendusse uue kuva lisamiseks kasutada järgmist viipa: **_Soovin lisada kuva õpilastele e-kirjade saatmiseks_**. Klõpsake nuppu **Saada** et saata viip tehisintellektil põhinevale Copilotile.

![Uue kuva lisamine viibajuhise abil](../../../translated_images/et/copilot-new-screen.2e0bef7132a17392.webp?WT.mc_id=academic-105485-koreyst)

1. Tehisintellektil põhinev Copilot loob uue kuva, mida saate seejärel oma vajadustele vastavaks kohandada.

1. Kui olete rakendusega valmis, klõpsake **Salvesta** nuppu, et rakendus salvestada.

1. Rakenduse jagamiseks koolitajatega klõpsake **Jaga** nuppu ja seejärel klõpsake uuesti **Jaga** nuppu. Seejärel saate rakendust koolitajatega jagada, sisestades nende meiliaadressid.

> **Kodutöö**: Äsja loodud rakendus on hea algus, kuid seda saab täiustada. Meilifunktsiooni abil saavad koolitajad praegu õpilastele meile saata ainult käsitsi, sisestades nende meiliaadressid. Kas saate Copiloti abil luua automatiseerimise, mis võimaldab koolitajatel õpilastele automaatselt meile saata, kui nad ülesanded esitavad? Vihje: õige viiba abil saate Power Automate'is kasutada Copiloti selle loomiseks.

### Looge meie idufirma jaoks arvete teabetabel

Meie idufirma finantsmeeskonnal on olnud raskusi arvete üle arvestuse pidamisega. Nad on kasutanud arvete jälgimiseks arvutustabelit, kuid arvete arvu suurenedes on selle haldamine muutunud keeruliseks. Nad palusid teil luua tabeli, mis aitaks neil saadud arvete teavet talletada, jälgida ja hallata. Tabelit tuleks kasutada automatiseerimise loomiseks, mis eraldab kogu arveteabe ja salvestab selle tabelisse. Tabel peaks võimaldama finantsmeeskonnal vaadata nii tasutud kui ka tasumata arveid.

Power Platformi aluseks on andmeplatvorm Dataverse, mis võimaldab talletada rakenduste ja lahenduste andmeid. Dataverse pakub vähe koodi nõudvat andmeplatvormi rakenduse andmete talletamiseks. See on täielikult hallatav teenus, mis talletab andmeid turvaliselt Microsofti pilves ja mis on ette nähtud teie Power Platformi keskkonnas. Teenusel on sisseehitatud andmehalduse võimalused, näiteks andmete klassifitseerimine, andmete päritolu jälgimine, üksikasjalik juurdepääsu reguleerimine ja palju muud. Lisateavet [Dataverse'i kohta leiate siit](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

Miks peaksime oma idufirmas Dataverse'i kasutama? Dataverse'i standard- ja kohandatud tabelid pakuvad teie andmete jaoks turvalist pilvepõhist salvestusvõimalust. Tabelites saate talletada erinevat tüüpi andmeid, sarnaselt mitme töölehe kasutamisele ühes Exceli töövihikus. Tabelite abil saate talletada andmeid, mis on seotud teie organisatsiooni või ettevõtte vajadustega. Mõned eelised, mida Dataverse'i kasutamine meie idufirmale pakub, on järgmised:

- **Lihtne hallata**: Nii metaandmed kui ka andmed talletatakse pilves, seega ei pea te muretsema nende talletamise või haldamise üksikasjade pärast. Saate keskenduda rakenduste ja lahenduste loomisele.

- **Turvaline**: Dataverse pakub teie andmete jaoks turvalist pilvepõhist salvestusvõimalust. Saate rollipõhise turbe abil juhtida, kellel on juurdepääs teie tabelite andmetele ja kuidas nad neile juurde pääsevad.

- **Rikkalikud metaandmed**: Andmetüüpe ja seoseid kasutatakse otse Power Appsis

- **Loogika ja valideerimine**: Äriloogika jõustamiseks ja andmete täpsuse säilitamiseks saate kasutada ärireegleid, arvutatud välju ja valideerimisreegleid.

Nüüd, kui teate, mis on Dataverse ja miks seda kasutada, vaatame, kuidas saate Copiloti abil luua Dataverse'is tabeli, mis vastab meie finantsmeeskonna nõuetele.

> **Märkus** : kasutate seda tabelit järgmises jaotises automatiseerimise loomiseks, mis eraldab kogu arveteabe ja salvestab selle tabelisse.

Dataverse'i tabeli loomiseks Copiloti abil järgige alltoodud juhiseid:

1. Minge [Power Appsi](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) avakuvale.

2. Valige vasakpoolselt navigeerimisribalt **Tabelid** ja seejärel klõpsake **Kirjelda uut tabelit**.

![Uue tabeli valimine](../../../translated_images/et/describe-new-table.0792373eb757281e.webp?WT.mc_id=academic-105485-koreyst)

1. Kuval **Kirjelda uut tabelit** kirjeldage tekstialal tabelit, mille soovite luua. Näiteks **_Soovin luua tabeli arveteabe talletamiseks_**. Viiba AI Copilotile saatmiseks klõpsake nuppu **Saada** .

![Tabeli kirjeldamine](../../../translated_images/et/copilot-chat-prompt-dataverse.feb2f81e5872b9d2.webp?WT.mc_id=academic-105485-koreyst)

1. AI Copilot pakub Dataverse'i tabelit väljadega, mida vajate jälgitavate andmete talletamiseks, ning näidisandmetega. Seejärel saate tabelit vastavalt vajadustele kohandada, kasutades AI Copiloti abifunktsiooni vestluspõhiste sammude kaudu.

![Soovitatud Dataverse'i tabel](../../../translated_images/et/copilot-dataverse-table.b3bc936091324d9d.webp?WT.mc_id=academic-105485-koreyst)

1. Finantsmeeskond soovib saata tarnijale meili, et anda talle teada arve hetkeseisust. Copiloti abil saate lisada tabelisse uue välja tarnija meiliaadressi talletamiseks. Näiteks saate välja lisamiseks kasutada järgmist viipa: **_Soovin lisada veeru tarnija meiliaadressi talletamiseks_**. Viiba AI Copilotile saatmiseks klõpsake nuppu **Saada** .

1. AI Copilot loob uue välja, mida saate seejärel vastavalt vajadustele kohandada.

1. Kui olete tabeliga valmis, klõpsake nuppu **Loo** tabeli loomiseks.

## Power Platformi tehisintellekti mudelid AI Builderis

AI Builder on Power Platformis saadaval olev vähe koodi nõudev tehisintellekti võimalus, mis lubab kasutada tehisintellekti mudeleid protsesside automatiseerimiseks ja tulemuste ennustamiseks. AI Builderi abil saate lisada tehisintellekti oma rakendustesse ja voogudesse, mis ühenduvad Dataverse'is või eri pilveandmeallikates (nt SharePointis, OneDrive'is või Azure'is) olevate andmetega.

## Eelehitatud tehisintellekti mudelid ja kohandatud tehisintellekti mudelid

AI Builder pakub kahte tüüpi tehisintellekti mudeleid: eelehitatud tehisintellekti mudeleid ja kohandatud tehisintellekti mudeleid. Eelehitatud tehisintellekti mudelid on Microsofti treenitud ja Power Platformis saadaval olevad kasutusvalmis mudelid. Nende abil saate lisada oma rakendustesse ja voogudesse intelligentsust, ilma et peaksite andmeid koguma ning seejärel ise mudeleid looma, treenima ja avaldama. Saate nende mudelite abil protsesse automatiseerida ja tulemusi ennustada.

Power Platformis saadaolevate eelehitatud tehisintellekti mudelite hulka kuuluvad muu hulgas järgmised:

- **Võtmefraaside eraldamine**: See mudel eraldab tekstist võtmefraasid.
- **Keele tuvastamine**: See mudel tuvastab teksti keele.
- **Tundeanalüüs**: See mudel tuvastab tekstis positiivse, negatiivse, neutraalse või segatunde.
- **Visiitkaardilugeja**: See mudel eraldab visiitkaartidelt teavet.
- **Tekstituvastus**: See mudel eraldab piltidelt teksti.
- **Objektide tuvastamine**: See mudel tuvastab ja eraldab piltidelt objekte.
- **Dokumenditöötlus**: See mudel eraldab vormidelt teavet.
- **Arvete töötlemine**: See mudel eraldab arvetelt teavet.

Kohandatud tehisintellekti mudelite abil saate tuua AI Builderisse oma mudeli, et see toimiks nagu mis tahes AI Builderi kohandatud mudel ja võimaldaks teil mudelit oma andmete abil treenida. Saate nende mudelite abil protsesse automatiseerida ja tulemusi ennustada nii Power Appsis kui ka Power Automate'is. Oma mudeli kasutamisel kehtivad teatud piirangud. Lisateavet nende [piirangute kohta](https://learn.microsoft.com/ai-builder/byo-model#limitations?WT.mc_id=academic-105485-koreyst).

![AI Builderi mudelid](../../../translated_images/et/ai-builder-models.8069423b84cfc47f.webp?WT.mc_id=academic-105485-koreyst)

## Ülesanne #2 – looge meie idufirma jaoks arvete töötlemise voog

Finantsmeeskonnal on olnud raskusi arvete töötlemisega. Nad on kasutanud arvete jälgimiseks arvutustabelit, kuid arvete arvu suurenedes on selle haldamine muutunud keeruliseks. Nad palusid teil luua töövoo, mis aitaks neil tehisintellekti abil arveid töödelda. Töövoog peaks võimaldama arvetelt teavet eraldada ja salvestada selle Dataverse'i tabelisse. Samuti peaks töövoog võimaldama saata finantsmeeskonnale meili eraldatud teabega.

Nüüd, kui teate, mis on AI Builder ja miks seda kasutada, vaatame, kuidas saate kasutada varem käsitletud AI Builderi arvete töötlemise tehisintellekti mudelit töövoo loomiseks, mis aitab finantsmeeskonnal arveid töödelda.

Finantsmeeskonna abistamiseks arvete töötlemisel AI Builderi arvete töötlemise tehisintellekti mudeli abil järgige töövoo loomiseks alltoodud juhiseid:

1. Minge [Power Automate'i](https://make.powerautomate.com?WT.mc_id=academic-105485-koreyst) avakuvale.

2. Kirjeldage avakuva tekstialal töövoogu, mille soovite luua. Näiteks **_Töötle arve, kui see saabub minu postkasti_**. Viiba AI Copilotile saatmiseks klõpsake nuppu **Saada** .

   ![Copilot Power Automate'is](../../../translated_images/et/copilot-chat-prompt-powerautomate.f377e478cc8412de.webp?WT.mc_id=academic-105485-koreyst)

3. AI Copilot soovitab toiminguid, mida peate soovitud ülesande automatiseerimiseks tegema. Järgmiste sammude läbimiseks klõpsake nuppu **Edasi** .

4. Järgmises etapis palub Power Automate teil seadistada voo jaoks vajalikud ühendused. Kui olete valmis, klõpsake nuppu **Loo voog** voo loomiseks.

5. AI Copilot loob voo, mida saate seejärel vastavalt vajadustele kohandada.

6. Värskendage voo päästikut ja määrake **Kaust** kaustaks, kuhu arved salvestatakse. Näiteks saate määrata kaustaks **Sissetulevad**. Klõpsake nuppu **Kuva täpsemad suvandid** ja määrake **Ainult manustega** väärtuseks **Jah**. Nii käivitub voog ainult siis, kui kausta saabub manusega meil.

7. Eemaldage voost järgmised toimingud: **HTML tekstiks**, **Koosta**, **Koosta 2**, **Koosta 3** ja **Koosta 4** sest te ei kasuta neid.

8. Eemaldage voost **Tingimus** toiming, sest te ei kasuta seda. Tulemus peaks välja nägema nagu järgmisel ekraanipildil:

   ![Power Automate, toimingute eemaldamine](../../../translated_images/et/powerautomate-remove-actions.7216392fe684ceba.webp?WT.mc_id=academic-105485-koreyst)

9. Klõpsake nuppu **Lisa toiming** ja otsige **Dataverse'i**. Valige toiming **Lisa uus rida** .

10. Toimingus **Arvetelt teabe eraldamine** värskendage väärtust **Arvefail** nii, et see osutaks meilis oleva **Manuse sisule** . Nii eraldab voog teavet arve manusest.

11. Valige varem loodud **Tabel** . Näiteks saate valida tabeli **Arveteave** . Järgmiste väljade täitmiseks valige eelmisest toimingust dünaamiline sisu:

    - ID
    - Summa
    - Kuupäev
    - Nimi
    - Olek – määrake **Olek** väärtuseks **Ootel**.
    - Tarnija meiliaadress – kasutage **Saatja** dünaamilist sisu päästikust **Uue meili saabumisel** .

    ![Power Automate, rea lisamine](../../../translated_images/et/powerautomate-add-row.5edce45e5dd3d51e.webp?WT.mc_id=academic-105485-koreyst)

12. Kui olete vooga valmis, klõpsake nuppu **Salvesta** voo salvestamiseks. Seejärel saate voogu testida, saates päästikus määratud kausta arvega meili.

> **Kodutöö**: Äsja loodud voog on hea algus. Nüüd mõelge, kuidas luua automatiseerimine, mis võimaldaks meie finantsmeeskonnal saata tarnijale meili, et anda talle teada arve hetkeseisust. Vihje: voog peab käivituma, kui arve olek muutub.

## Kasutage Power Automate'is teksti genereerimise tehisintellekti mudelit

AI Builderi tehisintellekti mudel Loo GPT abil tekst võimaldab viiba põhjal teksti genereerida ning selle toiteallikaks on Microsoft Azure OpenAI Service. Selle võimalusega saate lisada oma rakendustesse ja voogudesse GPT (generatiivse eeltreenitud trafo) tehnoloogia, et luua mitmesuguseid automatiseeritud vooge ja nutikaid rakendusi.

GPT-mudeleid treenitakse põhjalikult suurte andmehulkadega, tänu millele suudavad need viiba põhjal luua teksti, mis sarnaneb väga inimkeelele. Töövoo automatiseerimisega integreerituna saab GPT-laadseid tehisintellekti mudeleid kasutada mitmesuguste ülesannete lihtsustamiseks ja automatiseerimiseks.

Näiteks saate luua vooge, mis genereerivad automaatselt teksti eri kasutusjuhtudeks, näiteks meilide mustandeid, tootekirjeldusi ja muud. Samuti saate mudeli abil genereerida teksti mitmesuguste rakenduste jaoks, näiteks vestlusrobotite ja klienditeeninduse rakenduste jaoks, mis võimaldavad klienditeenindajatel klientide päringutele tõhusalt vastata.

![viiba loomine](../../../translated_images/et/create-prompt-gpt.69d429300c2e870a.webp?WT.mc_id=academic-105485-koreyst)

Selle tehisintellekti mudeli Power Automate'is kasutamise kohta lisateabe saamiseks läbige moodul [Lisage AI Builderi ja GPT abil intelligentsust](https://learn.microsoft.com/training/modules/ai-builder-text-generation/?WT.mc_id=academic-109639-somelezediko) .

## Tubli töö! Jätkake õppimist

Pärast selle õppetüki läbimist tutvuge meie [generatiivse tehisintellekti õpikoguga](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) et oma generatiivse tehisintellekti teadmisi edasi täiendada!

Kas soovite Copiloti kohandada ja sellest rohkem kasu saada? Tutvuge koguga [Äge Copilot](https://github.com/github/awesome-copilot?WT.mc_id=academic-105485-koreyst) — kogukonna loodud juhiste, agentide, oskuste ja konfiguratsioonide kogum, mis aitab teil GitHub Copilotist maksimumi võtta.

Vaadake 11. õppetundi, kus käsitleme, kuidas [integreerida generatiivne tehisintellekt funktsioonide kutsumisega](../11-integrating-with-function-calling/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->