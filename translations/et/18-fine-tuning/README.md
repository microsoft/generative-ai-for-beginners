[![Avatud lähtekoodiga mudelid](../../../translated_images/et/18-lesson-banner.f30176815b1a5074.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/6UAwhL9Q-TQ?si=5jJd8yeQsCfJ97em)

# LLM-i peenhäälestamine

Suurte keelemudelite kasutamine generatiivse tehisintellekti rakenduste loomiseks toob kaasa uusi väljakutseid. Üks oluline küsimus on vastuste kvaliteedi (täpsuse ja asjakohasuse) tagamine mudeli loodud sisus konkreetse kasutajapäringu jaoks. Eelmistes õppetundides käsitlesime selliseid tehnikaid nagu viibakujundus ja otsinguga täiendatud genereerimine, mis püüavad probleemi lahendada _sisendviipa muutes_ olemasoleva mudeli jaoks.

Tänases õppetunnis käsitleme kolmandat tehnikat, **peenhäälestamist**, mis püüab probleemi lahendada _mudelit ennast täiendavalt treenides_ lisaandmetega. Vaatame üksikasju.

## Õpieesmärgid

Selles õppetunnis tutvustatakse eeltreenitud keelemudelite peenhäälestamise mõistet, uuritakse selle lähenemisviisi eeliseid ja probleeme ning antakse juhiseid selle kohta, millal ja kuidas generatiivse tehisintellekti mudelite jõudluse parandamiseks peenhäälestamist kasutada.

Õppetunni lõpuks peaksite oskama vastata järgmistele küsimustele:

- Mis on keelemudelite peenhäälestamine?
- Millal ja miks on peenhäälestamine kasulik?
- Kuidas saan eeltreenitud mudelit peenhäälestada?
- Millised on peenhäälestamise piirangud?

Valmis? Alustame.

## Illustreeritud juhend

Kas soovite enne alustamist saada ülevaate sellest, mida käsitleme? Vaadake seda illustreeritud juhendit, mis tutvustab selle õppetunni õppeteekonda – alates peenhäälestamise põhimõistete ja motivatsiooni tundmaõppimisest kuni peenhäälestamise protsessi ning parimate tavade mõistmiseni. See on põnev teema, mida uurida, seega ärge unustage tutvuda ka [ressursside](./RESOURCES.md?WT.mc_id=academic-105485-koreyst) lehega, kus on lisalingid iseseisva õppimise toetamiseks!

![Keelemudelite peenhäälestamise illustreeritud juhend](../../../translated_images/et/18-fine-tuning-sketchnote.11b21f9ec8a70346.webp?WT.mc_id=academic-105485-koreyst)

## Mis on keelemudelite peenhäälestamine?

Määratluse järgi on suured keelemudelid _eeltreenitud_ suurel hulgal eri allikatest, sealhulgas internetist pärit tekstidel. Nagu eelmistes õppetundides õppisime, vajame tehnikaid nagu _viibakujundus_ ja _otsinguga täiendatud genereerimine_ et parandada mudeli vastuste kvaliteeti kasutaja küsimustele („viibad”).

Levinud viibakujunduse tehnika on anda mudelile rohkem juhiseid selle kohta, millist vastust oodatakse, kas esitades _juhiseid_ (selgesõnalisi juhiseid) või _andes sellele mõned näited_ (kaudseid juhiseid). Seda nimetatakse _väheste näidetega õppimiseks_ kuid sellel on kaks piirangut:

- Mudeli lubatud tokenite arv võib piirata esitatavate näidete hulka ja vähendada meetodi tõhusust.
- Tokenite hind võib muuta näidete lisamise igale viibale kulukaks ja vähendada paindlikkust.

Peenhäälestamine on masinõppes levinud tava, mille puhul võtame eeltreenitud mudeli ja treenime seda uute andmetega uuesti, et parandada selle jõudlust konkreetses ülesandes. Keelemudelite puhul saame eeltreenitud mudelit peenhäälestada _konkreetse ülesande või rakendusvaldkonna jaoks kureeritud näidete kogumiga_ et luua **kohandatud mudeli** mis võib olla selle konkreetse ülesande või valdkonna puhul täpsem ja asjakohasem. Peenhäälestamise lisahüvena võib väheneda väheste näidetega õppimiseks vajalike näidete arv, mis vähendab tokenite kasutust ja sellega seotud kulusid.

## Millal ja miks peaksime mudeleid peenhäälestama?

Selles _kontekstis_ peame peenhäälestamisest rääkides silmas **juhendatud** peenhäälestamist, mille puhul mudelit treenitakse uuesti, **lisades uusi andmeid** mis ei kuulunud algsesse treeningandmestikku. See erineb juhendamata peenhäälestamisest, mille korral mudelit treenitakse uuesti algsetel andmetel, kuid muude hüperparameetritega.

Peamine on meeles pidada, et peenhäälestamine on täiustatud tehnika, mille soovitud tulemuste saavutamiseks on vaja teatud tasemel asjatundlikkust. Valesti tehtuna ei pruugi see oodatud paranemist anda ja võib isegi halvendada mudeli jõudlust sihtvaldkonnas.

Enne kui õpite keelemudeleid peenhäälestama, peate teadma, miks seda teha ja millal peenhäälestamisega alustada. Alustuseks küsige endalt järgmised küsimused:

- **Kasutusjuht**: Mis on teie _kasutusjuht_ peenhäälestamiseks? Millist eeltreenitud mudeli omadust soovite parandada?
- **Alternatiivid**: Kas olete soovitud tulemuse saavutamiseks proovinud _muid tehnikaid_ ? Kasutage neid võrdlusaluse loomiseks.
  - Viibakujundus: proovige näiteks väheste näidetega viipamist, lisades asjakohaste viipade ja vastuste näiteid. Hinnake vastuste kvaliteeti.
  - Otsinguga täiendatud genereerimine: proovige viipasid täiendada teie andmeid otsides leitud päringutulemustega. Hinnake vastuste kvaliteeti.
- **Kulud**: Kas olete peenhäälestamise kulud välja selgitanud?
  - Peenhäälestatavus – kas eeltreenitud mudelit saab peenhäälestada?
  - Töömaht – treeningandmete ettevalmistamiseks ning mudeli hindamiseks ja täiustamiseks.
  - Arvutusressursid – peenhäälestustööde käitamiseks ja peenhäälestatud mudeli juurutamiseks.
  - Andmed – juurdepääs piisava kvaliteediga näidetele peenhäälestuse mõju saavutamiseks.
- **Eelised**: Kas olete peenhäälestamise eelised kinnitanud?
  - Kvaliteet – kas peenhäälestatud mudel edestas võrdlusmudelit?
  - Kulu – kas lihtsamad viibad vähendavad tokenite kasutust?
  - Laiendatavus – kas saate baasmudelit uutes valdkondades uuesti kasutada?

Nendele küsimustele vastates peaksite saama otsustada, kas peenhäälestamine sobib teie kasutusjuhuga. Ideaalis on see lähenemisviis põhjendatud ainult siis, kui eelised kaaluvad üles kulud. Kui olete otsustanud jätkata, on aeg mõelda, _kuidas_ saate eeltreenitud mudelit peenhäälestada.

Kas soovite otsustusprotsessi kohta rohkem teada? Vaadake [Kas peenhäälestada või mitte](https://www.youtube.com/watch?v=0Jo-z-MFxJs)

## Kuidas saame eeltreenitud mudelit peenhäälestada?

Eeltreenitud mudeli peenhäälestamiseks vajate järgmist:

- peenhäälestamiseks sobivat eeltreenitud mudelit
- peenhäälestamiseks kasutatavat andmestikku
- treeningkeskkonda peenhäälestustöö käitamiseks
- majutuskeskkonda peenhäälestatud mudeli juurutamiseks

## Peenhäälestamine Microsoft Foundrys

[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) on koht, kus saate tänapäeval Azure'is kohandatud mudeleid peenhäälestada, juurutada ja hallata (see koondab varasema Azure OpenAI Studio ja Azure AI Studio funktsioonid). Enne töö alustamist tasub mõista Foundry pakutavaid valikuid ja platvormi soovitatud parimaid tavasid. Kapoti all kasutab Foundry **LoRA-t (madala astme kohandamist)** mudelite tõhusaks peenhäälestamiseks, mis muudab treenimise kiiremaks ja taskukohasemaks kui iga kaalu uuesti treenimine.

### 1. samm: valige treeningtehnika

Foundry toetab kolme peenhäälestustehnikat. **Alustage juhendatud peenhäälestamisest (SFT)** – see sobib kõige laiemale valikule kasutusjuhtudele.

| Tehnika | Mida see teeb | Millal kasutada |
| --- | --- | --- |
| **Juhendatud peenhäälestamine (SFT)** | Treenib sisendi ja väljundi/näidispaaridel, et mudel õpiks looma soovitud vastuseid. | Enamiku ülesannete vaikevalik: valdkonnaspetsiifiliseks kohandamiseks, ülesande täitmise parandamiseks, stiili ja tooni kujundamiseks, juhiste järgimiseks ning keele kohandamiseks. |
| **Otsene eelistuste optimeerimine (DPO)** | Õpib _eelistatud ja mitte-eelistatud_ vastuste paaridest, et viia väljundid kooskõlla inimeste eelistustega. | Vastuste kvaliteedi, ohutuse ja kooskõla parandamiseks, kui teil on võrdlev tagasiside. |
| **Tugevdusõppega peenhäälestamine (RFT)** | Kasutab tasusignaale, mille annavad _hindajad_ keerukate käitumisviiside optimeerimiseks tugevdusõppe abil. | Objektiivsed, arutluskäiku nõudvad valdkonnad (matemaatika, keemia, füüsika) selgelt määratletud õigete ja/valede vastustega. Nõuab rohkem masinõppealaseid teadmisi. |

### 2. samm: valige treeningutasand

Foundry võimaldab valida, kuidas ja kus treening käivitatakse:

- **Standardne** – treenib teie ressursi piirkonnas ja tagab andmete asukohapõhisuse. Kasutage seda, kui andmed peavad jääma kindlasse piirkonda.
- **Globaalne** – järjekorda panemine on odavam ja kiirem, sest kasutatakse ka väljaspool teie piirkonda olevat võimsust (andmed ja kaalud kopeeritakse treeningupiirkonda). Hea vaikevalik, kui andmete asukohapõhisus pole nõutav.
- **Arendaja** – kõige odavam valik, mis kasutab jõudeolekus võimsust ilma latentsusaja/SLA-tagatiseta (tööd võidakse katkestada ja hiljem jätkata). Sobib katsetamiseks.

### 3. samm: valige baasmudel

> **Elutsükli takistus (kontrollitud 11. detsembril 2026):** SFT-harjutuse tugi `gpt-4.1-mini` pole kinnitatud kuni **11. juunini 2027**. Azure eristab treeningu kasutuselt kõrvaldamist (mitte varem kui **14. aprillil 2027** olemasolevate klientide jaoks) peenhäälestatud mudeli juurutamise kasutuselt kõrvaldamisest (**14. oktoobril 2027**). OpenAI iseteeninduslik peenhäälestamine suletakse **15. detsembril 2026**. Säilitage SFT õpieesmärk: mudel, mis toetab järelduste tegemist või tugevdusega peenhäälestamist, ei asenda automaatselt SFT-d. Enne töö alustamist kontrollige [pakkuja elutsükli ülevaadet](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) .

Praegune [treeningtoe tabel](https://learn.microsoft.com/azure/foundry/fine-tuning/overview?WT.mc_id=academic-105485-koreyst#supported-models) loetleb mudelipõhise SFT, DPO ja RFT toe. Treeningtugi on tulemi teenindamise toest eraldi: järeldusmudeli kasutuselt kõrvaldamise kuupäev ei taga treeningtoe olemasolu.

OpenAI mudel `gpt-oss-20b` on võimalik SFT-le ülemineku tee, kuid selle asendajaks sobivus pole kinnitatud. Foundry dokumenteerib hallatud treeningu andmetsoonis või globaalse treeningu ning **ainult serverivaba juurutamise Global Standard tasemel**; treeningu GPU-sid pole vaja ise eraldada. Kontrollitud kasutuselt kõrvaldamise ajakava ei kinnita siiski selle mudeli treeningu ja peenhäälestatud mudeli teenindamise kestust kuni kuupäevani **11. juuni 2027**. järeldusteenuse `gpt-oss-120b` pakkumise kuupäev ei kehti `gpt-oss-20b`.

Enne märkmiku üleviimist peab hooldaja kinnitama elutsükli kestuse, sobiva treeningressursi ja piirkonna, juurdepääsu valitud mudelile ning treeningu ja teenindamise eelarve. Juhend [SFT Pythoni juhend](https://learn.microsoft.com/azure/foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) kirjeldab Azure'i v1 üleslaadimis- ja tööde API-t. Üleviimine nõuab enne järelduste tegemist ka selgesõnalist juurutamise sammu; OpenAI peenhäälestatud mudeli ID ei ole Azure'i juurutuse nimi. Jätke olemasolev harjutus blokeerituks, kuni need kontrollid on tehtud, selle asemel et muuta SFT vaikselt RFT-ks.

> Foundry pakub kahte režiimi: **serverivaba** (tarbimispõhine hinnastamine, hallatavat GPU-kvooti pole vaja ning saadaval on OpenAI ja valitud mudelid) ja **hallatud arvutusressursid** (oma virtuaalmasinad Azure Machine Learningi kaudu, mis pakub kõige laiemat mudelivalikut). Enamikul juhtudel tasub alustada serverivaba variandiga.

### Foundry parimad tavad

- **Alustage võrdlusbaasist.** Mõõtke baasmudeli jõudlust viibakujunduse ja RAG-iga _enne_ peenhäälestamist, et saaksite tõestada paranemist.
- **Alustage väikeselt ja suurendage seejärel mahtu.** Alustage lähenemisviisi valideerimiseks 50–100 kvaliteetse näitega, seejärel suurendage tootmiskasutuseks andmestik vähemalt 500 näiteni. Kvaliteet on olulisem kui kogus – eemaldage madala kvaliteediga näited.
- **Vormindage andmed õigesti.** Treeningu- ja valideerimisfailid peavad olema JSONL-vormingus, UTF-8-kodeeringus **koos BOM-iga**, ning väiksemad kui 512 MB ja kasutama vestluse lõpetamise sõnumivormingut. Lisage alati valideerimisfail, et jälgida üleõppimist.
- **Kasutage järelduste tegemisel sama süsteemiviipa.** Kasutage mudelile päringut esitades sama süsteemisõnumit, mida kasutasite treeningul.
- **Hinnake kontrollpunkte – ärge juurutage pimesi viimast.** Foundry säilitab kolm viimast epohhi juurutatavate kontrollpunktidena; valige parima üldistusvõimega kontrollpunkt, jälgides `train_loss` / `valid_loss` ja tokenite täpsust.
- **Mõõtke koos kvaliteediga ka tokenite maksumust** kui võrdlete peenhäälestatud mudelit võrdlusmudeliga.
- **Korrake protsessi pideva peenhäälestamise abil.** Saate juba peenhäälestatud mudelit uutel andmetel edasi peenhäälestada (OpenAI mudelite puhul toetatud).
- **Arvestage majutuskuludega.** Juurutatud kohandatud mudeli eest võetakse tunnitasu ja jõudeolekus juurutus eemaldatakse 15 päeva pärast – kustutage see, mida te enam ei vaja.

Läbige algusest lõpuni juhend [Mudeli kohandamine peenhäälestamise abil](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst)ning tutvuge ka [DPO](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-direct-preference-optimization?WT.mc_id=academic-105485-koreyst) ja [RFT](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/reinforcement-fine-tuning?WT.mc_id=academic-105485-koreyst) juhenditega, kui olete valmis teisi tehnikaid proovima.

## Peenhäälestamine praktikas

Järgmised ressursid tutvustavad peenhäälestamise töövoogu kureeritud andmestike abil. Enne tasulise töö alustamist võrrelge iga juhendi mudelit ja majutusteenust ülaltoodud elutsükli ülevaatega. Teil on vaja vastava teenusepakkuja kontot ning juurdepääsu asjakohasele mudelile ja andmestikele.

| Pakkuja     | Õpetus                                                                                                                                                                       | Kirjeldus                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| OpenAI       | [Vestlusmudelite peenhäälestamine](https://github.com/openai/openai-cookbook/blob/main/examples/How_to_finetune_chat_models.ipynb?WT.mc_id=academic-105485-koreyst)                | Õppige peenhäälestama hiljutist OpenAI vestlusmudelit kindla valdkonna, näiteks (retseptiabilise) jaoks, valmistades ette treeningandmed, käivitades peenhäälestustöö ning kasutades peenhäälestatud mudelit järelduste tegemiseks.                                                                                                                                                                                                                                              |
| Microsoft Foundry | [Mudeli kohandamine peenhäälestamise abil](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | Õppige peenhäälestama praegu toetatud mudelit, näiteks `gpt-4.1-mini` **Azure'is** Microsoft Foundry abil: valmistage ette ja laadige üles treening- ning valideerimisandmed, käivitage peenhäälestustöö ja seejärel juurutage ning kasutage uut mudelit.                                                                                                                                                                                                                                                                 |
| Hugging Face | [LLM-ide peenhäälestamine Hugging Face’iga](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst)                                               | See blogipostitus juhendab sind ühe _avatud LLM-i_ (nt: `CodeLlama 7B`) kasutades [transformers](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) teeki ja [Transformer Reinforcement Learning (TRL)](https://huggingface.co/docs/trl/index?WT.mc_id=academic-105485-koreyst) avatud [andmestikega](https://huggingface.co/docs/datasets/index?WT.mc_id=academic-105485-koreyst) Hugging Face’is. |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🤗 AutoTrain | [LLM-ide peenhäälestamine AutoTrainiga](https://github.com/huggingface/autotrain-advanced/?WT.mc_id=academic-105485-koreyst)                                                         | AutoTrain (või AutoTrain Advanced) on Hugging Face’i arendatud Pythoni teek, mis võimaldab peenhäälestada mudeleid paljude eri ülesannete, sealhulgas LLM-ide jaoks. AutoTrain on koodivaba lahendus ning peenhäälestust saab teha sinu enda pilves, Hugging Face Spacesis või kohalikus arvutis. See toetab veebipõhist graafilist kasutajaliidest, CLI-d ja treenimist yaml-konfiguratsioonifailide abil.                                                                               |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🦥 Unsloth | [LLM-ide peenhäälestamine Unslothiga](https://github.com/unslothai/unsloth?WT.mc_id=academic-105485-koreyst)                                                         | Unsloth on avatud lähtekoodiga raamistik, mis toetab LLM-ide peenhäälestamist ja tugevdamisõpet (RL). Unsloth muudab kohaliku treenimise, hindamise ja juurutamise sujuvamaks, pakkudes kasutusvalmis [märkmikke](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). See toetab ka tekst-kõneks teisendamist (TTS), BERT-i ja multimodaalseid mudeleid. Alustamiseks lugege nende samm-sammulist juhendit [LLM-ide peenhäälestamise juhend](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide).                                                                          |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
## Ülesanne

Vali üks ülaltoodud õpetustest ja järgi seda. _Võime selles repos luua nendest õpetustest Jupyter Notebooksis oma versiooni, mis on mõeldud ainult viitena. Uusimate versioonide saamiseks kasutage otse algallikaid_.

## Suurepärane töö! Jätka õppimist.

Pärast selle õppetüki läbimist vaata meie [generatiivse tehisintellekti õpperessursside kogumikku](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) et oma teadmisi generatiivsest tehisintellektist veelgi täiendada!

Palju õnne!! Oled läbinud selle kursuse v2 seeria viimase õppetüki! Ära lõpeta õppimist ja loomist. \*\*Vaata [RESSURSSIDE](RESOURCES.md?WT.mc_id=academic-105485-koreyst) lehte, kust leiad veel soovitusi just selle teema kohta.

Ka meie õppetükkide v1 seeriat on täiendatud uute ülesannete ja mõistetega. Seega võta hetk, et oma teadmisi värskendada, ja palun [jaga oma küsimusi ja tagasisidet](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst) et aidata meil neid õppetükke kogukonna jaoks paremaks muuta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->