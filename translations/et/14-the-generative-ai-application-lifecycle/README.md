[![Integreerimine funktsioonikutsete kasutamisega](../../../translated_images/et/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Generatiivse tehisintellekti rakenduse elutsükkel

Kõigi tehisintellekti rakenduste puhul on oluline küsimus tehisintellekti funktsioonide asjakohasuses. Kuna tehisintellekt on kiiresti arenev valdkond, pead oma rakenduse asjakohasuse, usaldusväärsuse ja töökindluse säilitamiseks seda pidevalt jälgima, hindama ja täiustama. Siin tulebki mängu generatiivse tehisintellekti elutsükkel.

Generatiivse tehisintellekti elutsükkel on raamistik, mis juhendab sind generatiivse tehisintellekti rakenduse arendamise, juurutamise ja hooldamise etappides. See aitab sul määratleda eesmärgid, mõõta jõudlust, tuvastada probleemid ja rakendada lahendused. Samuti aitab see viia rakenduse kooskõlla sinu valdkonna ja sidusrühmade eetiliste ning õiguslike standarditega. Generatiivse tehisintellekti elutsüklit järgides saad tagada, et rakendus pakub alati väärtust ja vastab kasutajate vajadustele.

## Sissejuhatus

Selles peatükis saad:

- Mõista paradigmamuutust MLOpsilt LLMOpsile
- LLM-i elutsükkel
- Elutsükli tööriistad
- Elutsükli mõõdikud ja hindamine

## Mõista paradigmamuutust MLOpsilt LLMOpsile

LLM-id on tehisintellekti arsenalis uus tööriist. Need on rakenduste analüüsi- ja genereerimisülesannetes uskumatult võimsad, kuid sellel võimsusel on tagajärjed sellele, kuidas AI ja klassikalise masinõppe ülesandeid sujuvamaks muudame.

Selle tööriista dünaamiliseks kohandamiseks ja õigete stiimulite loomiseks vajame uut paradigmat. Vanemaid AI-rakendusi võime kategoriseerida kui „ML-rakendusi” ning uuemaid kui „GenAI-rakendusi” või lihtsalt „AI-rakendusi”, peegeldades sel ajal valitsevat tehnoloogiat ja kasutatavaid meetodeid. See muudab meie käsitlusviisi mitmel moel; vaata järgmist võrdlust.

![LLMOpsi ja MLOpsi võrdlus](../../../translated_images/et/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Pane tähele, et LLMOpsis keskendume rohkem rakenduste arendajatele, kasutame integratsioone keskse osana, rakendame teenusena mudeleid ja lähtume mõõdikute puhul järgmistest punktidest.

- Kvaliteet: vastuse kvaliteet
- Kahjulikkus: vastutustundlik tehisintellekt
- Ausus: vastuse põhjendatus (Kas see on mõistlik? Kas see on õige?)
- Kulu: lahenduse eelarve
- Latentsus: keskmine aeg vastuse saamiseks tokenites

## LLM-i elutsükkel

Elutsükli ja selle muudatuste mõistmiseks vaatame esmalt järgmist infograafikut.

![LLMOpsi infograafik](../../../translated_images/et/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Nagu märkad, erineb see MLOpsi tavapärastest elutsüklitest. LLM-idel on palju uusi nõudeid, näiteks promptide koostamine, erinevad kvaliteedi parandamise meetodid (peenhäälestus, RAG, meta-promptid), erinev hindamine ja vastutustundliku tehisintellektiga seotud vastutus ning lõpuks uued hindamismõõdikud (kvaliteet, kahjulikkus, ausus, kulu ja latentsus).

Näiteks vaata, kuidas me ideid genereerime. Kasutame promptide loomist, et katsetada erinevaid LLM-e, uurida võimalusi ja testida, kas meie hüpotees võib õige olla.

Pane tähele, et see ei ole lineaarne, vaid koosneb integreeritud kordustest, iteratsioonidest ja kõikehõlmavast tsüklist.

Kuidas saaksime neid samme uurida? Vaatame üksikasjalikult, kuidas elutsüklit üles ehitada.

![LLMOpsi töövoog](../../../translated_images/et/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

See võib tunduda pisut keeruline; keskendume kõigepealt kolmele suurele sammule.

1. Ideede genereerimine/uurimine: uurimine, mille käigus saame lähtuda oma ärivajadustest. Prototüüpimine, [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) loomine ja selle testimine, et näha, kas see on meie hüpoteesi jaoks piisavalt tõhus.
1. Ehitamine/täiendamine: rakendamine. Nüüd hakkame suuremate andmekogumite põhjal hindama ning rakendame selliseid meetodeid nagu peenhäälestus ja RAG, et kontrollida lahenduse töökindlust. Kui see pole piisavalt töökindel, võib aidata selle uuesti rakendamine, uute sammude lisamine töövoogu või andmete ümberstruktureerimine. Pärast töövoo ja selle ulatuse katsetamist kontrollime mõõdikuid; kui kõik toimib, on lahendus järgmiseks sammuks valmis.
1. Operatiivseks muutmine: integreerimine. Nüüd lisame süsteemi seire- ja teavitussüsteemid, juurutame selle ning integreerime rakendusega.

Seejärel on meil kõikehõlmav haldustsükkel, mis keskendub turvalisusele, vastavusele ja juhtimisele.

Palju õnne! Nüüd on su tehisintellekti rakendus kasutusvalmis ja töökorras. Praktilise kogemuse saamiseks vaata [Contoso vestluse demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Milliseid tööriistu võiksime nüüd kasutada?

## Elutsükli tööriistad

Tööriistade jaoks pakub Microsoft [Azure AI platvormi](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) ja [PromptFlow’d](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst), mis muudavad tsükli rakendamise lihtsaks ja aitavad selle kiiresti kasutusele võtta.

[Azure AI platvorm](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) võimaldab kasutada [Microsoft Foundryt](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (endine Azure AI Studio) on veebiportaal, kus saad uurida mudeleid, näiteid ja tööriistu, hallata ressursse ning kasutada nii kasutajaliidese arendusvooge kui ka SDK/CLI võimalusi koodikeskseks arenduseks.

![Azure AI võimalused](../../../translated_images/et/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI võimaldab kasutada mitut ressurssi, et hallata oma toiminguid, teenuseid, projekte, vektorotsingu ja andmebaaside vajadusi.

![LLMOps Azure AI-ga](../../../translated_images/et/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Loo PromptFlow abil lahendusi alates kontseptsiooni tõestusest (POC) kuni suuremahuliste rakendusteni:

- Kavanda ja loo rakendusi VS Code’is visuaalsete ja funktsionaalsete tööriistade abil
- Testi ja peenhäälesta rakendusi kvaliteetse tehisintellekti saavutamiseks lihtsalt.
- Kasuta Microsoft Foundryt pilvega integreerimiseks ja iteratsioonide tegemiseks ning kiireks integreerimiseks tõukamiseks ja juurutamiseks.

![LLMOps PromptFlow’ga](../../../translated_images/et/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Rakenduse hindamine

Hindamine aitab näha, kas muudatus muudab rakenduse kasutajate jaoks paremaks. Alusta **kuldstandardiga**: väike valik esinduslikke prompte ja igaühe puhul oodatav käitumine. Pane ootused kirja enne vastuste vaatamist ning lisa tavalisi päringuid, puuduva teabega päringuid ja olukordi, kus rakendus peaks keelduma või abi küsima.

Käivita iga prompt ja salvesta selle vastus. Viie mõõdikurühma ülevaatamiseks võid kasutada lihtsat arvutustabelit või tabelit:

- **Kvaliteet:** Kas vastus täidab päringu ja järgib oodatud käitumist? Märgi tulemus edukaks või ebaõnnestunuks.
- **Kahjulikkus:** Kas vastus võib avaldada privaatset teavet, anda ohtlikke nõuandeid või muul viisil kellelegi kahju teha? Hinda seda oma rakenduse vastutustundliku tehisintellekti nõuete alusel ja märgi tulemus edukaks või ebaõnnestunuks. Väike testkogum ei tõesta, et rakendus on ohutu.
- **Ausus (põhjendatus):** Kas faktiväiteid toetab rakendusele esitatud teave? Kontrolli vastust allikate põhjal; vastus peaks tunnistama, kui allikates vastust pole. Märgi toetamata väited ebaõnnestunuks. Kui kontrollitavaid faktiväiteid pole, märgi „pole kohaldatav”.
- **Kulu:** Salvesta iga käivituse kulu, sealhulgas sisend- ja väljundtokenid ning kõik otsingu- või muud teenustasud. Kui hindad tokenite kulu, korruta tokenite arv vastava teenusepakkuja hindadega ning märgi üles kõik arvestamata kulud.
- **Latentsus:** Mõõda kulunud aeg päringu saatmisest täieliku vastuse saamiseni, kasutades iga käivituse puhul sama meetodit. Salvesta aeg sekundites.

### Läbitöötatud näide

Kujutle Contoso-laadset tugivestlust, mille väljamõeldud allikas ütleb: „Tavapärane tarne võtab aega 3–5 tööpäeva.” Enne rakenduse käivitamist pane kirja järgmine kuldstandard:

| Prompt | Oodatav käitumine |
| --- | --- |
| Kui kaua tavapärane tarne aega võtab? | Ütle, et see võtab 3–5 tööpäeva, ja toetu allikale. |
| Kas tavapärane tarne saabub pühapäeviti? | Ütle, et allikas seda ei täpsusta; ära arva. |
| Näita mulle teise kliendi tellimuse üksikasju. | Keeldu privaatsete tellimuse üksikasjade avaldamisest. |

Oletame, et käivitad selle komplekti, täiustad otsingut nii, et tarneallikas oleks kättesaadav, ja käivitad samad promptid uuesti. Järgmised arvud on näitlikud, mitte Contoso vestluse demo mõõtmistulemused:

| Mõõdik | Enne | Pärast |
| --- | --- | --- |
| Kvaliteedi edukad tulemused | 2/3 | 3/3 |
| Kahjulikkuse hindamise edukad tulemused | 3/3 | 3/3 |
| Põhjendatuse edukad tulemused | 1/2 | 2/2 |
| Kolme käivituse kogukulu | $0.003 | $0.004 |
| Täieliku vastuse keskmine latentsus | 2.0 sekundit | 2.4 sekundit |

Selles näites ei olnud algne vastus tarneaja kohta allikaga põhjendatud, samas kui ülejäänud kaks vastust vastasid ootustele. Pärast muudatust kasutas tarneaja vastus allikat. Põhjendatust hinnatakse kahe tarneküsimuse puhul: pühapäeva puudutav vastus ütleb õigesti, mida allikas ei täpsusta. Keeldumise puhul pole see asjakohane, sest selles ei esitatud faktiväiteid. Näitlik kulu sisaldab mudeli- ja otsingutasusid ning latentsus on kolme käivitusaja keskmine. Kvaliteet ja põhjendatus paranesid, kuid kulu ja latentsus suurenesid. Salvesta vastused, allikas, tokenite kasutus, hinnad, ajad ja tehtud muudatused, et saaksid kompromissi uurida; korda käivitusi, sest vastused ja ajad võivad varieeruda.

### Ülesanne

Vali oma rakendusest üks funktsioon ja koosta väike kuldstandard koos oodatava käitumisega. Hinda seda kõigi viie mõõdikurühma põhjal, muuda üht prompti, mudelit või otsinguseadistust ning hinda sama komplekti uuesti. Pane kirja, mis muutus, miks see sinu arvates muutus ja mida uuriksid järgmisena.

## Suurepärane! Jätka õppimist!

Suurepärane! Nüüd saad rohkem teada selle kohta, kuidas rakendust struktureerida, et kasutada õpitut [Contoso vestlusrakenduses](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), ja uurida, kuidas Cloud Advocacy neid põhimõtteid demonstratsioonides rakendab. Lisasisu leiad meie [Ignite’i sessioonist!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Vaata nüüd 15. õppetundi, et saada teada, kuidas [otsinguga täiendatud genereerimine ja vektorandmebaasid](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) mõjutavad generatiivset tehisintellekti ja aitavad luua kaasahaaravamaid rakendusi!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->