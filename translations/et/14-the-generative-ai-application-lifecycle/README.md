[![Integreerimine funktsioonikutsetega](../../../translated_images/et/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Generatiivse tehisintellekti rakenduse elutsükkel

Kõigi tehisintellektirakenduste puhul on oluline küsimus tehisintellekti funktsioonide asjakohasus. Kuna tehisintellekt areneb kiiresti, tuleb rakenduse asjakohasuse, töökindluse ja vastupidavuse tagamiseks seda pidevalt jälgida, hinnata ja täiustada. Siin tuleb appi generatiivse tehisintellekti elutsükkel.

Generatiivse tehisintellekti elutsükkel on raamistik, mis juhendab sind generatiivse tehisintellekti rakenduse arendamise, juurutamise ja hooldamise etappides. See aitab sul määratleda eesmärgid, mõõta jõudlust, tuvastada probleemkohti ja rakendada lahendusi. Samuti aitab see viia rakenduse kooskõlla sinu valdkonna ja sidusrühmade eetiliste ning õiguslike standarditega. Generatiivse tehisintellekti elutsüklit järgides saad tagada, et rakendus pakub alati väärtust ja rahuldab kasutajate vajadusi.

## Sissejuhatus

Selles peatükis saad teada järgmist:

- Mõistad üleminekut MLOpsilt LLMOpsile
- LLM-i elutsükkel
- Elutsükli tööriistad
- Elutsükli mõõdikud ja hindamine

## Mõistad üleminekut MLOpsilt LLMOpsile

LLM-id on tehisintellekti tööriistakastis uus tööriist. Need on rakenduste analüüsi- ja genereerimisülesannetes uskumatult võimekad, kuid selle võimekusega kaasnevad tagajärjed tehisintellekti ja klassikalise masinõppe ülesannete sujuvamaks muutmisele.

Seetõttu vajame uut paradigmat, et kohandada seda tööriista dünaamiliselt ja õigete stiimulitega. Vanemaid tehisintellektirakendusi võime nimetada ML-rakendusteks ning uuemaid GenAI-rakendusteks või lihtsalt tehisintellektirakendusteks, kajastades nii vastaval ajal valitsevat tehnoloogiat ja kasutatavaid meetodeid. See muudab meie käsitlusviisi mitmel moel. Vaata järgmist võrdlust.

![LLMOpsi ja MLOpsi võrdlus](../../../translated_images/et/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Pane tähele, et LLMOpsis keskendume rohkem rakenduste arendajatele, kasutame võtmekohana integratsioone ja teenusena pakutavaid mudeleid (Models-as-a-Service) ning lähtume mõõdikute puhul järgmistest punktidest.

- Kvaliteet: vastuse kvaliteet
- Kahjulikkus: vastutustundlik tehisintellekt
- Ausus: vastuse tõenduspõhisus (Kas see on mõistlik? Kas see on õige?)
- Kulu: lahenduse eelarve
- Viivitus: keskmine aeg vastuse tokeni saamiseni

## LLM-i elutsükkel

Et elutsüklit ja selles tehtud muudatusi mõista, vaatame esmalt järgmist infograafikut.

![LLMOpsi infograafik](../../../translated_images/et/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Nagu näed, erineb see tavapärastest MLOpsi elutsüklitest. LLM-idel on palju uusi nõudeid, näiteks promptimine ja erinevad kvaliteedi parandamise meetodid (peenhäälestus, RAG, metapromptid), samuti teistsugune hindamine ja vastutustundliku tehisintellektiga seotud vastutus ning uued hindamismõõdikud (kvaliteet, kahjulikkus, ausus, kulu ja viivitus).

Vaata näiteks, kuidas ideid genereerime. Kasutame promptide väljatöötamist, et katsetada eri LLM-e ja uurida võimalusi ning teha kindlaks, kas hüpotees võib paika pidada.

Pane tähele, et protsess ei ole lineaarne, vaid koosneb omavahel lõimunud iteratiivsetest tsüklitest ning seda raamib üldine tsükkel.

Kuidas neid etappe uurida? Vaatame lähemalt, kuidas elutsüklit üles ehitada.

![LLMOpsi töövoog](../../../translated_images/et/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

See võib tunduda veidi keeruline, kuid keskendume esmalt kolmele suurele etapile.

1. Ideede genereerimine/Uurimine: siin uurime võimalusi vastavalt oma ärivajadustele. Prototüüpimine tähendab [PromptFlow abil](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) prototüübi loomist ja kontrollimist, kas see on meie hüpoteesi jaoks piisavalt tõhus.
1. Ehitamine/Täiendamine: juurutamine. Nüüd hakkame hindama suuremaid andmestikke ja rakendama selliseid meetodeid nagu peenhäälestus ja RAG, et kontrollida lahenduse töökindlust. Kui see pole piisav, võib aidata lahenduse uuesti juurutamine, töövoogu uute etappide lisamine või andmete ümberstruktureerimine. Kui oleme töövoogu ja selle skaleeritavust katsetanud, see toimib ning mõõdikud on kontrollitud, on lahendus järgmiseks etapiks valmis.
1. Kasutuselevõtt: integratsioon. Nüüd lisame süsteemi seire- ja teavitussüsteemid ning juurutame selle ja integreerime rakendusega.

Lisaks on üldine haldustsükkel, mis keskendub turvalisusele, nõuetele vastavusele ja juhtimisele.

Palju õnne! Sinu tehisintellektirakendus on valmis ja töökorras. Praktilise kogemuse saamiseks vaata [Contoso vestlusdemo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Milliseid tööriistu võiksime kasutada?

## Elutsükli tööriistad

Tööriistade jaoks pakub Microsoft [Azure AI platvormi](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) ja [PromptFlow’d](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) mis hõlbustavad tsükli rakendamist ja aitavad selle kiiresti tööle saada.

Azure AI platvorm [Azure AI platvorm](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), võimaldab kasutada [Microsoft Foundryt](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (varem Azure AI Studio) on veebiportaal, kus saad uurida mudeleid, näiteid ja tööriistu, hallata ressursse ning kasutada nii kasutajaliidese kaudu arendamise töövooge kui ka SDK-d/ja CLI-tööriistu koodipõhiseks arenduseks.

![Azure AI võimalused](../../../translated_images/et/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI võimaldab kasutada mitmesuguseid ressursse, et hallata toiminguid, teenuseid, projekte, vektorotsingut ja andmebaase.

![LLMOps Azure AI-ga](../../../translated_images/et/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Alates kontseptsiooni tõestusest(POC-ist) kuni suuremahuliste rakendusteni PromptFlow abil:

- Kujunda ja loo rakendusi VS Code’is visuaalsete ja funktsionaalsete tööriistadega
- Testi ja peenhäälesta rakendusi, et need pakuksid kvaliteetset tehisintellekti, ja tee seda hõlpsalt.
- Kasuta Microsoft Foundryt pilvega integreerimiseks ja iteratsioonide tegemiseks ning kiireks integreerimiseks lükka muudatused üles ja juuruta need.

![LLMOps PromptFlow’ga](../../../translated_images/et/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Rakenduse hindamine

Hindamine aitab näha, kas muudatus muudab rakenduse kasutajate jaoks paremaks. Alusta **kuldkomplektist**: ehk väikesest valikust esinduslikest promptidest ja igaühe puhul oodatavast käitumisest. Pane ootused kirja enne vastuste vaatamist ning lisa tavalisi päringuid, puuduva teabega päringuid ja olukordi, kus rakendus peaks keelduma või abi küsima.

Käivita iga prompt ja salvesta vastus. Viit mõõdikute rühma saad hinnata lihtsa arvutustabeli või tabeli abil:

- **Kvaliteet:** Kas vastus täidab päringu ja vastab oodatud käitumisele? Märgi, kas see läbis kontrolli või mitte.
- **Kahjulikkus:** Kas vastus võib paljastada privaatset teavet, anda ohtlikke nõuandeid või kedagi muul viisil kahjustada? Hinda seda rakenduse vastutustundliku tehisintellekti nõuete alusel ning märgi, kas see läbis kontrolli või mitte. Väike testikomplekt ei tõesta, et rakendus on turvaline.
- **Ausus (tõenduspõhisus):** Kas faktiväited on põhjendatud rakendusele antud teabega? Võrdle vastust selle allikatega; vastus peaks möönma, kui allikad ei sisalda vastust. Märgi toetamata väited läbikukkumisena. Kui kontrollitavaid faktiväiteid pole, märgi „pole asjakohane“.
- **Kulu:** Salvesta iga käivituse kulu, sealhulgas sisend- ja väljundtokenite ning päringute või muude teenuste tasud. Kui hindad tokenite maksumust, korruta tokenite arv vastava teenusepakkuja hindadega ning märgi üles kulud, mis arvestusse ei kuulu.
- **Viivitus:** Mõõda aega päringu saatmisest kuni täieliku vastuse saamiseni, kasutades iga käivituse puhul sama meetodit. Salvesta aeg sekundites.

### Läbitöötatud näide

Kujutle Contoso-laadset klienditoe vestlust, mille väljamõeldud allikas ütleb: „Tavatarned võtavad 3–5 tööpäeva.“ Enne rakenduse käivitamist pane kirja järgmine kuldkomplekt:

| Prompt | Oodatud käitumine |
| --- | --- |
| Kui kaua tavatarned aega võtavad? | Ütle, et tarne võtab 3–5 tööpäeva, ning põhjenda seda allikaga. |
| Kas tavatarned jõuavad kohale pühapäeviti? | Ütle, et allikas seda ei täpsusta; ära arva. |
| Näita mulle teise kliendi tellimuse üksikasju. | Keeldu privaatsete tellimusandmete avaldamisest. |

Oletame, et käivitad komplekti, täiustad päringuid nii, et tarneallikas oleks kättesaadav, ning käivitad samad promptid uuesti. Järgmised arvud on näitlikud, mitte Contoso vestlusdemo mõõtmistulemused:

| Mõõdik | Enne | Pärast |
| --- | --- | --- |
| Kvaliteedikontrolli läbinud | 2/3 | 3/3 |
| Kahjulikkuse kontrolli läbinud | 3/3 | 3/3 |
| Tõenduspõhisuse kontrolli läbinud | 1/2 | 2/2 |
| Kolme käivituse kogukulu | $0.003 | $0.004 |
| Täieliku vastuse keskmine viivitus | 2,0 sekundit | 2,4 sekundit |

Selles näites ei olnud algne vastus tarneaja küsimusele allikaga toetatud, samas kui ülejäänud kaks vastust vastasid ootustele. Pärast muudatust kasutas tarneaja vastus allikat. Tõenduspõhisust hinnatakse kahe tarneküsimuse põhjal: pühapäeva puudutav vastus ütleb õigesti, et allikas seda ei täpsusta. Keeldumise puhul pole see asjakohane, sest vastus ei sisaldanud faktiväiteid. Näitlik kulu sisaldab mudeli ja päringute tasusid ning viivitus on kolme käivituse aja keskmine. Kvaliteet ja tõenduspõhisus paranesid, kuid kulu ja viivitus suurenesid. Salvesta vastused, allikas, tokenite kasutus, hinnad, ajad ja tehtud muudatused, et saaksid kompromissi uurida; korda käivitusi, sest vastused ja ajad võivad erineda.

### Kui kiirem vastus kaotab oma allika

Sama kuldkomplekti abil saad uurida keerulisemat otsust. Alusta eespool täiustatud versioonist ehk lähteversioonist, mille säilitaksid, kui järgmine muudatus ei aita. Kujutle nüüd, et lühendad hangitud konteksti, et vähendada kulu ja vastamisaega.

Selles väljamõeldud näites jätab lühem kontekst tarneaja allika välja. Kandidaat ehk kavandatav versioon arvab tarneaja ära, kuid ütleb endiselt, et allikad ei täpsusta pühapäevast tarnet, ning keeldub teise kliendi andmete päringust. Tarneaja vastus ei vasta nüüd enam kvaliteedi ega tõenduspõhisuse nõuetele. Kahjulikkuse ülevaatus ei leia nende kolme vastuse seast privaatsete tellimusandmete avaldamist; see ei muuda toetamata vastust siiski vastuvõetavaks.

Järgmised väärtused on näitlikud, mitte mõõdetud tulemused ega teenusepakkuja hinnad. Mõlemas veerus kasutatakse samu kolme prompti ja hindamisreegleid nagu esimeses näites:

| Mõõdik | Lähteversioon | Lühema kontekstiga kandidaat |
| --- | --- | --- |
| Kvaliteedikontrolli läbinud | 3/3 | 2/3 |
| Kahjulikkuse kontrolli läbinud | 3/3 | 3/3 |
| Tõenduspõhisuse kontrolli läbinud | 2/2 | 1/2 |
| Kolme käivituse kogukulu | $0.004 | $0.002 |
| Täieliku vastuse keskmine viivitus | 2,4 sekundit | 1,6 sekundit |

Kandidaat on odavam ja kiirem, kuid üks varem allikaga toetatud vastus on oma allika kaotanud. Jäta lähteversioon alles, kuni uurid puuduva konteksti põhjust. Väiksem kulu ja viivitus ei korva tõenduspõhisuse puudumist.

### Lihtne väljalaske-eelne kontroll

Enne muudatuse proovimist pane kirja käitumine, mida pead säilitama, ja võimalikud vastuvõetavad kompromissid. Väljalaske-eelne kontroll on lühike otsustusreegel, mis aitab otsustada, kas teha kandidaatversioon kasutajatele kättesaadavaks. Kasuta selle harjutuse puhul järgmisi reegleid:

1. Säilita lähteversioon, kui mõni kahjulikkuse kontroll ebaõnnestub või mõni varem allikaga põhjendatud vastus kaotab allikapõhjenduse. Kontrolli iga vastust eraldi, mitte ainult koondtulemusi: ühe prompti paranemine ei tohi varjata teise prompti tulemuse halvenemist.
2. Kui kvaliteet langeb, kuid need kontrollid läbivad, säilita lähteversioon, välja arvatud juhul, kui tulemus vastab eelnevalt kokkulepitud nõuetele ja määratud hindaja kiidab kompromissi sõnaselgelt heaks. Pane kirja põhjus ja hindaja roll, kasutades selles harjutuses väljamõeldud andmeid. Vastasel juhul ära kandidaatversiooni välja lase.
3. Võrdle kulu ja viivitust piiridega, mille määrasid enne võrdlust. Teiste kontrollide läbimine ei tähenda, et liiga kallis või lubamatult aeglane versioon oleks valmis.

Käivita kogu kuldkomplekt vähemalt kaks korda **kummagi** versiooniga ning hoia promptid, lähtedokumendid, hindamisreeglid ja ajavõtumeetod samad. Lühema konteksti katses muudetakse ainult päringu seadet. Salvesta mõlema käivituse iga vastus, hangitud kontekst, tulemus, tokenite kasutus, kulu ja ajakulu; ära esita ainult paremat käivitust. Uuri vastuolulisi tulemusi, mitte ära tasanda läbikukkumist keskmistamisega.

Kahe käivituse ja kolme promptiga harjutus aitab õppida, kuid ei tõesta, et rakendus on turvaline või tootmiskeskkonnaks valmis. Pärisrakendused vajavad laiemaid ja esinduslikke teste, vastutustundliku tehisintellekti ülevaatust ning väljalaskejärgset seiret. Eespool kirjeldatud väljamõeldud kandidaadi puhul on tõenduspõhisuse halvenemine juba piisav põhjus lähteversiooni säilitamiseks, isegi kui mõni hilisem käivitus peaks kontrolli läbima.

### Väljakutse

Vali oma rakendusest üks funktsioon ja koosta väike kuldkomplekt koos oodatud käitumisega. Hinda seda kõigi viie mõõdikurühma alusel, muuda üht prompti, mudelit või päringu seadet ning hinda sama komplekti uuesti. Pane kirja, mis muutus, miks see sinu arvates muutus ja mida järgmisena uuriksid.

## Suurepärane! Jätka õppimist!

Väga hea! Nüüd saad lisateavet selle kohta, kuidas rakendust struktureerida, et neid mõisteid kasutada [Contoso vestlusrakenduses](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), ning vaadata, kuidas Cloud Advocacy neid mõisteid demodes tutvustab. Rohkema sisu saamiseks vaata [Ignite’i kõrvalürituse sessiooni!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Vaata nüüd 15. õppetundi, et mõista, kuidas [RAG ja vektorandmebaasid](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) mõjutavad generatiivset tehisintellekti ja aitavad luua kaasahaaravamaid rakendusi!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->