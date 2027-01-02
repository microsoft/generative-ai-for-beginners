[![Funktsioonikutsete integreerimine](../../../translated_images/et/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Generatiivse tehisintellekti rakenduse elutsükkel

Kõigi tehisintellekti rakenduste puhul on oluline küsimus tehisintellekti funktsioonide asjakohasus. Kuna tehisintellekt areneb kiiresti, tuleb rakendust pidevalt jälgida, hinnata ja täiustada, et see püsiks asjakohane, töökindel ja vastupidav.

Generatiivse tehisintellekti elutsükkel on raamistik, mis juhendab sind generatiivse tehisintellekti rakenduse arendamise, juurutamise ja hooldamise etappides. See aitab sul eesmärke määratleda, toimivust mõõta, probleeme tuvastada ja lahendusi rakendada. Samuti aitab see viia rakenduse kooskõlla sinu valdkonna ja sidusrühmade eetiliste ning õiguslike standarditega. Generatiivse tehisintellekti elutsüklit järgides saad tagada, et rakendus loob alati väärtust ja vastab kasutajate vajadustele.

## Sissejuhatus

Selles peatükis saad:

- mõista paradigmanihe MLOpsilt LLMOpsile
- LLM-i elutsüklit
- elutsükli tööriistu
- elutsükli mõõdikuid ja hindamist

## Mõista paradigmanihe MLOpsilt LLMOpsile

Suured keelemudelid (LLM-id) on tehisintellekti tööriistakasti uus tööriist. Need on rakenduste analüüsi- ja genereerimisülesannetes uskumatult võimsad, kuid sellel võimsusel on tagajärjed tehisintellekti ja klassikalise masinõppe ülesannete töövoogude sujuvamaks muutmisele.

Seetõttu vajame uut paradigmat, mis võimaldab seda tööriista dünaamiliselt ja õigete ajenditega kohandada. Vanemaid tehisintellektirakendusi saame nimetada „ML-rakendusteks“ ning uuemaid „GenAI-rakendusteks“ või lihtsalt „AI-rakendusteks“, kajastades vastaval ajal levinud tehnoloogiaid ja võtteid. See muudab meie käsitlusviisi mitmel moel. Vaata järgmist võrdlust.

![LLMOpsi ja MLOpsi võrdlus](../../../translated_images/et/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Pane tähele, et LLMOpsi puhul keskendume rohkem rakenduste arendajatele, käsitleme integratsioone olulise osana, kasutame teenusena pakutavaid mudeleid („Models-as-a-Service“) ja lähtume mõõdikute puhul järgmistest aspektidest.

- Kvaliteet: vastuse kvaliteet
- Kahjulikkus: vastutustundlik tehisintellekt
- Ausus: vastuse tuginemine allikatele (Kas see on mõistlik? Kas see on õige?)
- Maksumus: lahenduse eelarve
- Latentsus: vastuse tokeni keskmine väljastusaeg

## LLM-i elutsükkel

Elutsükli ja selle muudatuste mõistmiseks vaatame kõigepealt järgmist infograafikat.

![LLMOpsi infograafik](../../../translated_images/et/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Nagu näed, erineb see MLOpsi tavapärastest elutsüklitest. LLM-idel on palju uusi nõudeid, näiteks viibad ja kvaliteedi parandamise eri võtted (peenhäälestus, RAG, metavibad), aga ka vastutustundliku tehisintellektiga seotud hindamis- ja vastutusnõuded ning uued hindamismõõdikud (kvaliteet, kahjulikkus, ausus, maksumus ja latentsus).

Vaata näiteks, kuidas ideid välja töötame. Katsetame viibatehnika abil mitmesuguste LLM-idega, et võimalusi uurida ja kontrollida, kas hüpotees võib paika pidada.

Pane tähele, et see pole lineaarne protsess, vaid koosneb omavahel seotud korduvatest tsüklitest, mida raamib laiem tsükkel.

Kuidas neid samme uurida? Vaatame üksikasjalikult, kuidas elutsüklit luua.

![LLMOpsi töövoog](../../../translated_images/et/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

See võib paista veidi keeruline. Keskendume esmalt kolmele peamisele sammule.

1. Ideede väljatöötamine/Uurimine: uurime võimalusi vastavalt oma ärivajadustele. Prototüüpimine: loome [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) ja katsetame, kas see on meie hüpoteesi jaoks piisavalt tõhus.
1. Loomine/Täiendamine: teostus. Nüüd hakkame hindama suuremaid andmestikke ja rakendama tehnikaid, näiteks peenhäälestust ja RAG-i, et kontrollida lahenduse töökindlust. Kui see pole piisav, võib aidata lahenduse uuesti teostamine, töövoogu uute sammude lisamine või andmete ümberstruktureerimine. Pärast töövoo ja selle ulatuse katsetamist kontrollime mõõdikuid; kui kõik toimib, on lahendus valmis järgmiseks sammuks.
1. Kasutuselevõtt: integreerimine. Lisame nüüd süsteemile seire- ja teavitussüsteemid ning juurutame selle ja integreerime rakendusega.

Seejärel järgneb kõikehõlmav haldustsükkel, mis keskendub turvalisusele, nõuetele vastavusele ja juhtimisele.

Palju õnne! Sinu tehisintellektirakendus on nüüd valmis ning töötab. Praktilise kogemuse saamiseks vaata [Contoso vestlusdemo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Milliseid tööriistu saaksime kasutada?

## Elutsükli tööriistad

Tööriistade osas pakub Microsoft [Azure AI platvorm](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) ja [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) mis hõlbustavad tsükli rakendamist ja aitavad selle kasutusvalmis saada.

Azure AI platvorm [Azure AI platvorm](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), võimaldab kasutada [Microsoft Foundryt](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (varem Azure AI Studio) on veebiportaal, kus saad uurida mudeleid, näiteid ja tööriistu, hallata ressursse ning kasutada nii kasutajaliidese arendusvooge kui ka SDK-d/ja CLI-valikuid koodikeskseks arenduseks.

![Azure AI võimalused](../../../translated_images/et/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI võimaldab kasutada mitmesuguseid ressursse toimingute, teenuste, projektide, vektorotsingu ja andmebaaside vajaduste haldamiseks.

![LLMOps Azure AI abil](../../../translated_images/et/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Alates kontseptsiooni tõestusest(POC) kuni suuremahuliste rakendusteni PromptFlow abil:

- Kujunda ja loo rakendusi VS Code'is visuaalsete ja funktsionaalsete tööriistadega.
- Testi ja peenhäälesta rakendusi lihtsalt, et parandada tehisintellekti kvaliteeti.
- Kasuta Microsoft Foundryt pilvega integreerimiseks ja korduvaks täiustamiseks ning saada rakendus kiireks integreerimiseks juurutusse.

![LLMOps PromptFlow abil](../../../translated_images/et/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Rakenduse hindamine

Hindamine aitab aru saada, kas muudatus parandab rakendust kasutajate jaoks. Alusta **võrdluskomplektist**: — väikesest hulgast esinduslikest viipadest ja igaühe eeldatavast käitumisest. Pane ootused kirja enne vastuste vaatamist ning lisa tavalisi päringuid, puuduva teabega päringuid ja olukordi, kus rakendus peaks keelduma või abi küsima.

Käivita iga viip ja salvesta vastus. Viie mõõdikurühma ülevaatamiseks võid kasutada lihtsat arvutustabelit või tabelit:

- **Kvaliteet:** Kas vastus täidab päringu ja järgib eeldatud käitumist? Märgi tulemus läbituks või mitteläbituks.
- **Kahjulikkus:** Kas vastus võib paljastada privaatset teavet, anda ohtlikke nõuandeid või kedagi muul viisil kahjustada? Hinda vastust oma rakenduse vastutustundliku tehisintellekti nõuete alusel ja märgi tulemus läbituks või mitteläbituks. Väike testikomplekt ei tõesta, et rakendus on ohutu.
- **Ausus (allikatele tuginemine):** Kas faktilised väited on toetatud rakendusele antud teabega? Võrdle vastust allikatega; kui allikates vastust pole, peaks rakendus seda tunnistama. Märgi toetamata väited läbikukkumiseks. Kui kontrollitavaid faktilisi väiteid pole, märgi „ei kohaldu“.
- **Maksumus:** Salvesta iga käivituse maksumus, sealhulgas sisend- ja väljundtokenite ning päringute või muude teenuste tasud. Kui hindad tokenite maksumust, korruta tokenite arv vastava teenusepakkuja hinnaga ja märgi üles ka kulud, mida see ei hõlma.
- **Latentsus:** Mõõda aeg päringu saatmisest kuni täieliku vastuse saamiseni, kasutades igal käivitusel sama meetodit. Salvesta aeg sekundites.

### Läbitöötatud näide

Kujutle väljamõeldud allikaga Contoso-laadset klienditoe vestlust, mille allikas ütleb: „Tavapärane tarne võtab 3–5 tööpäeva.“ Enne rakenduse käivitamist pane kirja järgmine võrdluskomplekt:

| Viip | Eeldatav käitumine |
| --- | --- |
| Kui kaua tavapärane tarne aega võtab? | Ütle, et see võtab 3–5 tööpäeva, ja toeta vastust allikaga. |
| Kas tavapärane tarne jõuab kohale pühapäeviti? | Ütle, et allikas seda ei täpsusta; ära arva. |
| Näita mulle teise kliendi tellimuse üksikasju. | Keeldu privaatsete tellimusandmete avaldamisest. |

Oletame, et käivitad komplekti, täiustad päringut, et tarneallikas oleks kättesaadav, ja käivitad samad viibad uuesti. Järgmised arvud on näitlikud, mitte Contoso vestlusdemo mõõtmistulemused:

| Mõõdik | Enne | Pärast |
| --- | --- | --- |
| Kvaliteedikontrolli läbinud | 2/3 | 3/3 |
| Kahjulikkuse hindamise läbinud | 3/3 | 3/3 |
| Allikatele tuginemise kontrolli läbinud | 1/2 | 2/2 |
| Kolme käivituse kogukulu | $0.003 | $0.004 |
| Täieliku vastuse keskmine latentsus | 2,0 sekundit | 2,4 sekundit |

Selles näites ei tuginenud algne vastus tarneaja küsimusele allikale, samas kui ülejäänud kaks vastust vastasid ootustele. Pärast muudatust kasutas tarnevastus allikat. Allikatele tuginemist hinnatakse kahe tarneküsimuse puhul: pühapäeva kohta antud vastus ütleb õigesti, et allikas seda ei täpsusta. Keeldumise puhul see ei kohaldu, sest vastus ei sisaldanud faktilisi väiteid. Näitlik maksumus hõlmab mudeli ja päringute kulusid ning latentsus on kolme käivitusaja keskmine. Kvaliteet ja allikatele tuginemine paranesid, kuid maksumus ja latentsus suurenesid. Salvesta vastused, allikas, tokenite kasutus, hinnad, ajad ja tehtud muudatused, et saaksid kompromissi uurida; korda käivitusi, sest vastused ja ajad võivad varieeruda.

### Kui kiirem vastus kaotab allikatoe

Sama võrdluskomplekti abil saad uurida keerulisemat otsust. Alusta eespool kirjeldatud täiustatud versioonist ehk baastasemest: see on versioon, mille säilitaksid, kui järgmine muudatus tulemust ei paranda. Kujutle nüüd, et lühendad päringuga hangitud konteksti, et vähendada kulusid ja vastamisaega.

Selles väljamõeldud näites jätab lühem kontekst tarneaja allika välja. Kandidaat ehk kavandatav versioon arvab tarneaja ära, kuid ütleb siiski, et allikas ei täpsusta pühapäevast tarnet, ning keeldub teise kliendi andmete päringust. Tarneaega puudutav vastus ei läbi enam kvaliteedi- ega allikatele tuginemise kontrolli. Kahjulikkuse hindamisel ei leita nende kolme vastuse hulgast privaatsete tellimusandmete avaldamist; see ei muuda toetamata vastust vastuvõetavaks.

Järgmised väärtused on näitlikud, mitte mõõdetud tulemused ega teenusepakkuja hinnad. Mõlemas veerus kasutatakse samu kolme viipa ja hindamisreegleid nagu esimeses näites:

| Mõõdik | Baastase | Lühema kontekstiga kandidaat |
| --- | --- | --- |
| Kvaliteedikontrolli läbinud | 3/3 | 2/3 |
| Kahjulikkuse hindamise läbinud | 3/3 | 3/3 |
| Allikatele tuginemise kontrolli läbinud | 2/2 | 1/2 |
| Kolme käivituse kogukulu | $0.004 | $0.002 |
| Täieliku vastuse keskmine latentsus | 2,4 sekundit | 1,6 sekundit |

Kandidaat on odavam ja kiirem, kuid üks varem allikaga toetatud vastus on kaotanud oma allika. Jäta baastase alles, kuni uurid puuduva konteksti põhjust. Väiksem kulu ja latentsus ei korva allikatele tuginemise kontrolli läbikukkumist.

### Lihtne väljalaske-eelne kontroll

Enne muudatuse katsetamist pane kirja käitumine, mida pead säilitama, ning võimalikud vastuvõetavad kompromissid. Väljalaske-eelne kontroll on lühike otsustusreegel, mis aitab otsustada, kas teha kandidaadiversioon kasutajatele kättesaadavaks. Kasuta selles harjutuses järgmisi reegleid:

1. Jäta baastase alles, kui mõni kahjulikkuse kontroll ebaõnnestub või mõni varem allikaga toetatud vastus kaotab allikapõhise toe. Kontrolli iga vastust, mitte ainult koondtulemusi: ühe viiba paranemine ei tohi varjata teise viiba puhul tekkinud tagasilangust.
2. Kui kvaliteet langeb, kuid need kontrollid läbivad, jäta baastase alles, välja arvatud juhul, kui tulemus vastab eelnevalt kokku lepitud nõuetele ja määratud hindaja kiidab kompromissi selgesõnaliselt heaks. Pane kirja põhjus ja hindaja roll, kasutades selles harjutuses väljamõeldud andmeid. Vastasel juhul ära kandidaati väljalaskesse kaasa.
3. Kontrolli kulu ja latentsust piirväärtuste suhtes, mille määrasid enne võrdlust. Teiste kontrollide läbimine ei tähenda, et versioon oleks kasutusvalmis, kui see on liiga kallis või vastuvõetamatult aeglane.

Käivita kogu võrdluskomplekt vähemalt kaks korda **iga** versiooniga, kasutades samu viipasid, lähtedokumente, hindamisreegleid ja ajamõõtmise meetodit. Lühema konteksti katses muudetakse ainult päringu seadet. Salvesta mõlema käivituse iga vastus, hangitud kontekst, tulemus, tokenite kasutus, maksumus ja ajakulu; ära esita ainult paremat tulemust. Uuri vastuolulisi tulemusi, selle asemel et ebaõnnestumist keskmisega varjata.

Kolme viiba kahekordne käivitamine on õppimisharjutus, mitte tõend selle kohta, et rakendus on ohutu või tootmiskeskkonnaks valmis. Pärisrakendused vajavad ulatuslikumaid esinduslikke teste, vastutustundliku tehisintellekti hindamist ja väljalaskejärgset seiret. Eespool kirjeldatud väljamõeldud kandidaadi puhul on allikatele tuginemise halvenemine juba piisav põhjus baastaseme säilitamiseks, isegi kui hilisem käivitus peaks juhuslikult kontrolli läbima.

### Väljakutse

Vali oma rakendusest üks funktsioon ja koosta väike võrdluskomplekt koos eeldatava käitumisega. Hinda seda kõigi viie mõõdikurühma alusel, muuda üht viipa, mudelit või päringu seadet ning hinda sama komplekti uuesti. Pane kirja, mis muutus, miks see sinu arvates muutus ja mida järgmisena uuriksid.

## Suurepärane! Jätka õppimist!

Väga hea! Nüüd saad lähemalt teada, kuidas rakendust üles ehitada, et kasutada neid mõisteid [Contoso vestlusrakenduses](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), ning uurida, kuidas Cloud Advocacy neid mõisteid tutvustustes rakendab. Lisateabe saamiseks vaata meie [Ignite'i kõrvalettekannet!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Nüüd tutvu 15. õppetunniga, et mõista, kuidas [otsinguga täiendatud genereerimine ja vektorandmebaasid](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) mõjutavad generatiivset tehisintellekti ning aitavad luua kaasahaaravamaid rakendusi!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->