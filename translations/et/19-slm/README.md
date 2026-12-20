# Sissejuhatus väikestesse keelemudelitesse generatiivse tehisintellekti algajatele
Generatiivne tehisintellekt on tehisintellekti põnev valdkond, mis keskendub uue sisu loomise võimeliste süsteemide arendamisele. See sisu võib ulatuda tekstidest ja piltidest muusika ning isegi tervete virtuaalkeskkondadeni. Generatiivse tehisintellekti üks põnevamaid rakendusi on keelemudelite valdkonnas.

## Mis on väikesed keelemudelid?

Väike keelemudel (SLM) on suure keelemudeli väiksem variant (LLM), mis kasutab paljusid LLM-ide arhitektuurilisi põhimõtteid ja tehnikaid, kuid nõuab märkimisväärselt vähem arvutusressursse. 

SLM-id on keelemudelite alamhulk, mis on loodud inimsarnase teksti genereerimiseks. Erinevalt suurematest mudelitest, näiteks GPT-4-st, on SLM-id kompaktsemad ja tõhusamad ning sobivad seetõttu hästi rakendustesse, kus arvutusressursid on piiratud. Vaatamata väiksemale suurusele suudavad need siiski täita mitmesuguseid ülesandeid. Tavaliselt luuakse SLM-id LLM-e tihendades või destilleerides, eesmärgiga säilitada suur osa algse mudeli funktsionaalsusest ja keelelistest võimetest. Mudeli väiksem suurus vähendab selle üldist keerukust ning muudab SLM-id tõhusamaks nii mälukasutuse kui ka arvutusnõuete poolest. Nende optimeeringute kiuste suudavad SLM-id endiselt täita mitmesuguseid loomuliku keele töötlemise (NLP) ülesandeid:

- Teksti genereerimine: sidusate ja konteksti sobivate lausete või lõikude loomine.
- Teksti lõpetamine: lausete ennustamine ja lõpetamine etteantud viiba põhjal.
- Tõlkimine: teksti teisendamine ühest keelest teise.
- Kokkuvõtte tegemine: pikkade tekstide tihendamine lühemateks ja hõlpsamini loetavateks kokkuvõteteks.

Ehkki võrreldes suuremate mudelitega kaasnevad sellega mõningad kompromissid jõudluses või arusaamise sügavuses. 

## Kuidas väikesed keelemudelid töötavad?
SLM-e treenitakse tohutute tekstihulkade põhjal. Treenimise käigus õpivad need tundma keele mustreid ja struktuure, mis võimaldab neil luua nii grammatiliselt korrektset kui ka konteksti sobivat teksti. Treenimisprotsess hõlmab järgmist:

- Andmete kogumine: suurte tekstikogumite hankimine eri allikatest.
- Eeltöötlus: andmete puhastamine ja korraldamine, et need sobiksid treenimiseks.
- Treenimine: masinõppe algoritmide kasutamine mudelile teksti mõistmise ja genereerimise õpetamiseks.
- Peenhäälestus: mudeli kohandamine selle jõudluse parandamiseks konkreetsete ülesannete täitmisel.

SLM-ide arendamine vastab kasvavale vajadusele mudelite järele, mida saab kasutada piiratud ressurssidega keskkondades, näiteks mobiilseadmetes või servtöötluse platvormidel, kus täismahus LLM-id võivad oma suure ressursivajaduse tõttu olla ebaotstarbekad. Tõhususele keskendudes tasakaalustavad SLM-id jõudluse ja kättesaadavuse ning võimaldavad neid laiemalt kasutada eri valdkondades.

![slm](../../../translated_images/et/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Õpieesmärgid

Selles õppetunnis tutvustame SLM-e ja kasutame Microsoft Phi-3 mudelit, et õppida tundma erinevaid tekstisisu, visiooni ja MoE stsenaariume.

Õppetunni lõpuks peaksite suutma vastata järgmistele küsimustele:

- Mis on SLM?
- Mille poolest erinevad SLM ja LLM?
- Mis on Microsoft Phi-3/3.5 mudeliperekond?
- Kuidas käitada Microsoft Phi-3/3.5 mudeliperekonna mudelitega järeldamist?

Valmis? Alustame. Phi-3/3.5 alltoodud võrdlused jäävad selle õppetunni
õpieesmärkideks. The [Foundry Locali tekstidiagnostika](#foundry-local-text-diagnostic)
kontrollib eraldi vahemällu salvestatud Phi mudelit; see ei täida visiooni ega
ekspertide segu harjutusi.

## Suurte keelemudelite (LLM-ide) ja väikeste keelemudelite (SLM-ide)

aluseks on nii LLM-idel kui ka SLM-idel tõenäosusliku masinõppe põhiprintsiibid ning nende arhitektuuri kavandamisel, treenimismeetodites, andmete genereerimise protsessides ja mudelite hindamise tehnikates järgitakse sarnaseid lähenemisviise. Nende kahe mudelitüübi vahel on siiski mitu olulist erinevust.

## Väikeste keelemudelite rakendused

SLM-idel on palju rakendusi, näiteks:

- Vestlusrobotid: klienditoe pakkumine ja kasutajatega vestluslik suhtlus.
- Sisu loomine: kirjutajate abistamine ideede genereerimisel või tervete artiklite koostamisel.
- Haridus: õpilaste abistamine kirjutamisülesannete tegemisel või uute keelte õppimisel.
- Ligipääsetavus: puuetega inimestele mõeldud tööriistade, näiteks teksti kõneks teisendamise süsteemide loomine.

**Suurus**
  
Üks peamisi erinevusi LLM-ide ja SLM-ide vahel on mudelite suurus. LLM-idel, näiteks ChatGPT-l (GPT-4), võib hinnanguliselt olla 1,76 triljonit parameetrit, samas kui avatud lähtekoodiga SLM-id, näiteks Mistral 7B, on loodud oluliselt väiksema arvu – ligikaudu 7 miljardi – parameetritega. See erinevus tuleneb peamiselt mudelite arhitektuuri ja treenimisprotsesside erinevustest. Näiteks kasutab ChatGPT kodeerija-dekodeerija raamistikus enesetähelepanu mehhanismi, Mistral 7B aga libiseva akna tähelepanu, mis võimaldab dekooderipõhist mudelit tõhusamalt treenida. See arhitektuuriline erinevus mõjutab oluliselt mudelite keerukust ja jõudlust.

**Arusaamine**

SLM-id on tavaliselt optimeeritud konkreetsetes valdkondades toimimiseks, mistõttu on need väga spetsialiseerunud, kuid nende võime pakkuda laialdast kontekstilist arusaamist eri teadmusvaldkondades võib olla piiratud. Seevastu püüavad LLM-id jäljendada inimlaadset intelligentsust terviklikumal tasemel. Tohutute ja mitmekesiste andmekogumite põhjal treenituna on LLM-id loodud toimima hästi mitmesugustes valdkondades ning pakkuma suuremat mitmekülgsust ja kohanemisvõimet. Seetõttu sobivad LLM-id paremini laiemaks hulgaks järgnevateks ülesanneteks, näiteks loomuliku keele töötlemiseks ja programmeerimiseks.

**Arvutusressursid**

LLM-ide treenimine ja kasutuselevõtt nõuab palju ressursse ning sageli ka märkimisväärset arvutustaristut, sealhulgas suuri GPU-klastreid. Näiteks võib sellise mudeli nagu ChatGPT nullist treenimine nõuda pikema aja jooksul tuhandeid GPU-sid. Seevastu on väiksema parameetrite arvuga SLM-id arvutusressursside poolest kättesaadavamad. Mistral 7B sarnaseid mudeleid saab treenida ja käitada mõõduka GPU-võimekusega kohalikes arvutites, ehkki treenimine nõuab siiski mitmel GPU-l mitu tundi.

**Kallutatus**

Kallutatus on LLM-ide puhul teadaolev probleem, mis tuleneb peamiselt treeningandmete olemusest. Need mudelid toetuvad sageli internetis avalikult kättesaadavatele töötlemata andmetele, mis võivad mõnda rühma alaesindada või valesti kujutada, sisaldada ekslikke märgendeid või peegeldada murde, geograafiliste erinevuste ja grammatikareeglite mõjutatud keelelisi kallutatusi. Lisaks võib LLM-i arhitektuuri keerukus kallutatust tahtmatult võimendada ning hoolika peenhäälestuseta võib see jääda märkamatuks. SLM-e treenitakse seevastu piiratumate ja valdkonnapõhiste andmekogumite põhjal, mistõttu on need sellise kallutatuse suhtes olemuslikult vähem vastuvõtlikud, kuid mitte selle eest kaitstud.

**Järeldamine**

SLM-ide väiksem suurus annab neile järeldamiskiiruse osas olulise eelise: nad suudavad kohalikus riistvaras väljundeid tõhusalt genereerida, ilma et oleks vaja ulatuslikku paralleeltöötlust. Seevastu vajavad LLM-id oma suuruse ja keerukuse tõttu sageli vastuvõetava järeldamiskiiruse saavutamiseks märkimisväärseid paralleelseid arvutusressursse. Mitme kasutaja samaaegne päring aeglustab LLM-ide vastuseid veelgi, eriti suuremahulise kasutuselevõtu korral.

Kokkuvõtteks: kuigi nii LLM-id kui ka SLM-id põhinevad masinõppe põhimõtetel, erinevad need oluliselt mudeli suuruse, ressursivajaduse, kontekstilise arusaamise, kallutatuse suhtes vastuvõtlikkuse ja järeldamiskiiruse poolest. Need erinevused määravad, milliste kasutusjuhtude jaoks mudelid sobivad: LLM-id on mitmekülgsemad, kuid nõuavad palju ressursse, samas kui SLM-id pakuvad väiksema arvutusvajadusega valdkonnapõhist tõhusust.

***Märkus. Selles õppetunnis tutvustame SLM-i, kasutades Microsoft Phi-3 / 3.5 näitena.***

## Tutvume Phi-3 / Phi-3.5 mudeliperekonnaga

Phi-3 / 3.5 mudeliperekond on suunatud peamiselt teksti, visiooni ja agendi (MoE) rakendusstsenaariumidele:

### Phi-3 / 3.5 Instruct

Peamiselt teksti genereerimiseks, vestluse jätkamiseks ja sisuteabe eraldamiseks jne.

**Phi-3-mini**

3,8B parameetriga keelemudel oli saadaval Microsoft Foundrys ning seda levitati Hugging Face'i ja Ollama kaudu. Microsofti majutatud pakkumine on nüüdseks kasutuselt kõrvaldatud; allalaaditavate kaalude ja kohalike käituskeskkondade saadavust tuleb eraldi kontrollida. Phi-3 mudelid ületavad peamistel võrdlustestidel märkimisväärselt sama suuri ja suuremaid keelemudeleid (vaata allpool võrdlustestide tulemusi; suurem tulemus on parem). Phi-3-mini ületab endast kaks korda suuremaid mudeleid, Phi-3-small ja Phi-3-medium aga ka suuremaid mudeleid, sealhulgas GPT-3.5-t.

**Phi-3-small ja medium**

Vaid 7B parameetriga Phi-3-small edestab GPT-3.5T-d mitmesugustes keele-, arutlus-, programmeerimis- ja matemaatika võrdlustestides.

14B parameetriga Phi-3-medium jätkab seda suundumust ja edestab Gemini 1.0 Pro-d.

**Phi-3.5-mini**

Võime mõelda sellest kui Phi-3-mini täiendatud versioonist. Parameetrite arv ei muutu, kuid mudel toetab paremini mitut keelt (toetatud on üle 20 keele: araabia, hiina, tšehhi, taani, hollandi, inglise, soome, prantsuse, saksa, heebrea, ungari, itaalia, jaapani, korea, norra, poola, portugali, vene, hispaania, rootsi, tai, türgi ja ukraina) ning lisandunud on parem tugi pikale kontekstile.

3,8B parameetriga Phi-3.5-mini ületab sama suurusega keelemudeleid ja on võrreldav endast kaks korda suuremate mudelitega.

### Phi-3 / 3.5 Vision

Võime mõelda Phi-3/3.5 Instructi mudelist kui Phi mõistmisvõimest, Vision aga annab Phi-le silmad, et maailma mõista.


**Phi-3-Vision**

Vaid 4,2B parameetriga Phi-3-vision jätkab seda suundumust ja edestab üldiste visuaalse arutluse, OCR-i ning tabelite ja diagrammide mõistmise ülesannetes suuremaid mudeleid, näiteks Claude-3 Haiku ja Gemini 1.0 Pro V-d.


**Phi-3.5-Vision**

Phi-3.5-Vision on samuti Phi-3-Visioni täiendatud versioon, millele on lisatud mitme pildi tugi. Seda võib pidada nägemisvõime paranduseks: mudel ei suuda ainult pilte näha, vaid ka videoid.

Phi-3.5-vision edestab OCR-i ning tabelite ja graafikute mõistmise ülesannetes suuremaid mudeleid, näiteks Claude-3.5 Sonnetit ja Gemini 1.5 Flashi, ning on üldiste visuaalsete teadmiste põhjal arutlemisel nendega samal tasemel. Toetab mitme kaadri sisendit, st arutlemist mitme sisendpildi põhjal


### Phi-3.5-MoE

***Ekspertide segu(MoE)*** võimaldab mudeleid eeltreenida palju väiksema arvutusvõimsusega, mis tähendab, et sama arvutuseelarve juures saab mudelit või andmestikku märkimisväärselt suurendada võrreldes tiheda mudeliga. Eelkõige peaks MoE-mudel eeltreeningu ajal saavutama tiheda mudeliga sama kvaliteedi palju kiiremini.

Phi-3.5-MoE koosneb 16-st 3,8B parameetriga eksperdimoodulist. Vaid 6,6B aktiivse parameetriga Phi-3.5-MoE saavutab arutlusoskuses, keele mõistmises ja matemaatikas sarnase taseme palju suuremate mudelitega

Saame kasutada Phi-3/3.5 mudeliperekonna mudeleid eri stsenaariumides. Erinevalt LLM-idest saab Phi-3/3.5-mini või Phi-3/3.5-Visioni juurutada servseadmetes.


## Kuidas kasutada Phi-3/3.5 mudeliperekonna mudeleid

Soovime kasutada Phi-3/3.5 mudelit eri stsenaariumides. Järgmisena kasutame Phi-3/3.5 mudelit eri stsenaariumide jaoks.

![phi3](../../../translated_images/et/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Järeldamine pilve API-de kaudu

**Microsoft Foundry mudelid**

> **Märkus:** GitHub Models suleti 2026. aasta juuli lõpus. [Microsoft Foundry mudelid](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) on selle otsene asendus.

> **Elutsükli takistus (kontrollitud 11. detsembril 2026):** Phi-3/3.5 majutatud pakkumised eemaldati Microsoft Foundryst. Majutatud Phi-4 järglaste kasutus lõpeb **17. jaanuaril 2027**, ega vasta seetõttu kursuse **11. juuni 2027** ülevaatuse tähtajale. Ärge seadistage neid kuuekuulisteks asendusteks. Vaadake [teenusepakkuja elutsükli ülevaadet](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Alltoodud võrdlused kujutavad algseid õppetöö stsenaariume, mitte praegust
juurutussoovitust. Allalaaditavatel kaaludel, kohalikel käituskeskkondadel ja kolmandate osapoolte
majutusteenustel on eraldi litsentsid ja tugieeskirjad; ükski neist ei ole Microsofti majutatud pakkumise
kasutuselt kõrvaldamise kuupäevaga sertifitseeritud.

- Demonstratsioon: Phi-3-mini ja Phi-3.5-mini mõju võrdlus hiinakeelsetes stsenaariumides

![phi3](../../../translated_images/et/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/et/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Pilvepõhised teksti-, visiooni- ja MoE-harjutused jäävad blokeerituks, kuni on kontrollitud, et toetatud Phi
majutuslahendus on nõutava õppeperioodi jooksul saadaval. Ainult teksti töötlev mudel
ei saa asendada visioonimudelit ning tiheda mudeliga järeldamine ei näita
MoE-d. [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
annab teavet juurutuse kohta, kuid ka selle näidete puhul tuleb teha ülaltoodud elutsükli-
ja võimekusekontrollid.


**NVIDIA NIM**

Lisaks pilvepõhisele Microsoft Foundry mudelite kataloogile saate kasutada ka [NVIDIA NIM-i](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) seotud päringute tegemiseks. Phi-3/3.5 mudeliperekonna API-päringute tegemiseks saate külastada NVIDIA NIM-i. NVIDIA NIM (NVIDIA Inference Microservices) on kiirendatud järeldamisteenuste kogum, mis aitab arendajatel AI-mudeleid tõhusalt juurutada mitmesugustes keskkondades, sealhulgas pilvedes, andmekeskustes ja tööjaamades.

Siin on mõned NVIDIA NIM-i põhifunktsioonid:

- **Lihtne juurutamine:** NIM võimaldab AI-mudeleid juurutada ühe käsuga, muutes nende olemasolevatesse töövoogudesse integreerimise lihtsaks.
- **Optimeeritud jõudlus:** See kasutab NVIDIA eeloptimeeritud järeldusmootoreid, nagu TensorRT ja TensorRT-LLM, et tagada väike latentsus ja suur läbilaskevõime.
- **Skaleeritavus:** NIM toetab Kuberneteses automaatset skaleerimist, võimaldades tõhusalt toime tulla muutuva töökoormusega.
- **Turvalisus ja kontroll:** Organisatsioonid saavad säilitada kontrolli oma andmete ja rakenduste üle, majutades NIM-i mikroteenuseid ise hallatavas taristus.
- **Standardiseeritud API-d:** NIM pakub valdkonna standarditele vastavaid API-sid, mille abil on lihtne luua ja integreerida AI-rakendusi, näiteks vestlusroboteid, AI-assistente ja muud.

NIM kuulub NVIDIA AI Enterprise'i, mille eesmärk on lihtsustada AI-mudelite juurutamist ja käitamist ning tagada nende tõhus toimimine NVIDIA GPU-del.

- Demonstratsioon: NVIDIA NIM-i kasutamine Phi-3.5-Vision-API kutsumiseks  [[Klõpsake seda linki](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Phi-3/3.5 käitamine kohapeal
Phi-3 või mõne muu keelemudeli, näiteks GPT-3, puhul tähendab järeldamine vastuste või ennustuste genereerimist saadud sisendi põhjal. Kui annate Phi-3-le viiba või küsimuse, kasutab see treenitud närvivõrku, et andmetes õpitud mustreid ja seoseid analüüsides järeldada kõige tõenäolisem ja asjakohasem vastus.

**Hugging Face Transformers**
Hugging Face Transformers on võimas teek, mis on loodud loomuliku keele töötlemiseks (NLP) ja muudeks masinõppe ülesanneteks. Siin on mõned selle põhiaspektid:

1. **Eeltreenitud mudelid**: See pakub tuhandeid eeltreenitud mudeleid mitmesugusteks ülesanneteks, näiteks teksti klassifitseerimiseks, nimega üksuste tuvastamiseks, küsimustele vastamiseks, kokkuvõtete tegemiseks, tõlkimiseks ja teksti genereerimiseks.

2. **Raamistike koostalitlusvõime**: Teek toetab mitut süvaõppe raamistikku, sealhulgas PyTorchi, TensorFlow'd ja JAX-i. See võimaldab mudelit ühes raamistikus treenida ja teises kasutada.

3. **Multimodaalsed võimalused**: Lisaks NLP-le toetab Hugging Face Transformers ka arvutinägemise ülesandeid (nt piltide klassifitseerimine ja objektide tuvastamine) ning heli töötlemist (nt kõnetuvastus ja heli klassifitseerimine).

4. **Kasutuslihtsus**: Teek pakub API-sid ja tööriistu mudelite hõlpsaks allalaadimiseks ja peenhäälestuseks, muutes selle kättesaadavaks nii algajatele kui ka ekspertidele.

5. **Kogukond ja ressursid**: Hugging Face'il on elav kogukond ning põhjalik dokumentatsioon, õpetused ja juhendid, mis aitavad kasutajatel alustada ja teegist maksimumi võtta.
[ametlik dokumentatsioon](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) või nende [GitHubi hoidla](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

See on kõige sagedamini kasutatav meetod, kuid selleks on vaja ka GPU-kiirendust. Lõppude lõpuks nõuavad sellised stsenaariumid nagu Vision ja MoE palju arvutusi, mis on kvantiseerimata kujul protsessoril väga aeglased.


- Demonstratsioon: Transformeri kasutamine Phi-3.5-Instructi kutsumiseks [Klõpsake seda linki](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstratsioon: Transformeri kasutamine Phi-3.5-Visioni kutsumiseks [Klõpsake seda linki](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstratsioon: Transformeri kasutamine Phi-3.5-MoE kutsumiseks [Klõpsake seda linki](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) on platvorm, mille eesmärk on muuta suurte keelemudelite käitamine lihtsamaks (LLM-id) kohapeal teie arvutis. See toetab muu hulgas mitmesuguseid mudeleid, näiteks Llama 3.1, Phi 3, Mistral ja Gemma 2. Platvorm lihtsustab protsessi, koondades mudeli kaalud, konfiguratsiooni ja andmed ühte paketti, mis muudab mudelite kohandamise ja oma mudelite loomise kasutajatele hõlpsamaks. Ollama on saadaval macOS-i, Linuxi ja Windowsi jaoks. See on suurepärane tööriist, kui soovite LLM-idega katsetada või neid juurutada pilveteenustele toetumata. Ollama on kõige otsem viis: peate lihtsalt käivitama järgmise käsu.


```bash

ollama run phi3.5

```

### Foundry Locali teksti diagnostika

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) teostab
järeldamist teie enda riistvaral, ilma pilvetellimuse või mudeli API-võtmeta.
Esmane paigaldamine, mudelite allalaadimine ja käituspakkuja allalaadimine nõuavad
võrguühendust ja piisavalt kettaruumi. **käituspakkuja** on
käituskeskkonna komponent, mis käitab mudelit CPU-l, GPU-l või NPU-l.

Seda valikulist diagnostikat kontrolliti CLI versiooniga **0.14.0** ja vahemällu salvestatud CPU
variandiga **`Phi-4-mini-instruct-generic-cpu:5`**. Nii CLI- kui ka OpenAI SDK päringud
tagastasid teksti. [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
ja [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
on eelvaateversioonis: nende dokumentatsioon lubab ette teatamata teha tagasiühildumatuid muudatusi.
**Kuuekuulise toe kestust pole kinnitatud.** Käsitle seda praeguse teksti
diagnostikana, mitte selle õppetunni lõpetamisena ega pilvelaborite asendusena.

Paigaldage käituskeskkond, kasutades [Foundry Locali häälestusjuhendit](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Käivitage järgmine toiming oma masinas, mitte Codespacesis ega arenduskeskkonna
konteineris. CLI versioonis 0.14.0 vaadake üle olemasolev server ja valitud mudel:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Kui ükski server ei tööta, käivitage see käsuga `foundry server start`. Kui valitud
mudel pole vahemällu salvestatud, vaadake kõigepealt üle selle litsents, allalaaditava faili suurus ja toetatud
riistvara. Allalaadimine on eraldi, selgesõnaline toiming:

```shell
foundry model download phi-4-mini
```

Kui mudel on vahemällu salvestatud, proovige üht lühikest päringut. See kontrollib genereerimist, mitte mudeli
täpsust ega toe kestust:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Järgmisena kasutage kursuse Pythoni keskkonda, kuhu on paigaldatud `openai` pakett.
Käivitage hoidla juurkaustast [Pythoni diagnostika:](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Skript loeb serveri praeguse loopback-aadressi ja CLI valitud tegeliku mudeli ID
väärtuse. See ei laadi mudelit alla, ei käivita serverit ega kasuta pilveteenuse
mandaate. Port võib käivituste vahel muutuda, seega ärge kasutage vana aadressi.
Kui valitud mudel pole vahemällu salvestatud või server pole valmis, katkestatakse töö koos
selgitusega.

Foundry Local kasutab `/v1/chat/completions` siin, mitte pilve
`/openai/v1/responses` teed. Kohatäitja võti on vajalik ainult OpenAI
kliendiliidese jaoks; see pole Azure'i saladus. Ainult lõpp-punkti asendamine ei
võimalda kursuse Responsesi ajalugu, põimvektoreid, pilte, majutatud agente ega
peenhäälestuse harjutusi üle tuua. Selles diagnostikas ei kontrollitud kohalikku nägemist, MoE-d ega tööriistade
käivitamise harjutusi.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) on platvormideülene masinõppe kiirendi järeldamiseks ja treenimiseks. ONNX Runtime for Generative AI (GENAI) on võimas tööriist, mis aitab generatiivse AI mudeleid tõhusalt käitada eri platvormidel. 

## Mis on ONNX Runtime?
ONNX Runtime on avatud lähtekoodiga projekt, mis võimaldab masinõppemudeleid suure jõudlusega käitada. See toetab mudeleid Open Neural Network Exchange'i (ONNX) vormingus, mis on masinõppemudelite esitamise standard. ONNX Runtime'i abil saab järeldamist kiirendada ja klientidele kulusid vähendada. See toetab nii süvaõppe raamistike, nagu PyTorch ja TensorFlow, mudeleid/ja Kerasit kui ka klassikalisi masinõppe teeke, nagu scikit-learn, LightGBM, XGBoost jne. ONNX Runtime ühildub eri riistvara, draiverite ja operatsioonisüsteemidega ning tagab optimaalse jõudluse, kasutades võimaluse korral riistvarakiirendeid koos graafikute optimeerimise ja teisendustega.

## Mis on generatiivne AI?
Generatiivne AI tähendab AI-süsteeme, mis suudavad treenimiseks kasutatud andmete põhjal uut sisu, näiteks teksti, pilte või muusikat luua. Näiteks keelemudelid, nagu GPT-3, ja piltide genereerimise mudelid, nagu Stable Diffusion. Teek ONNX Runtime for GenAI pakub ONNX-mudelite jaoks generatiivse AI töötsüklit, mis hõlmab ONNX Runtime'iga järeldamist, logits-väärtuste töötlemist, otsingut ja valimist ning KV-vahemälu haldamist.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI laiendab ONNX Runtime'i võimalusi, et toetada generatiivse AI mudeleid. Siin on mõned põhifunktsioonid:

- **Lai platvormitugi:** See töötab mitmel platvormil, sealhulgas Windowsis, Linuxis, macOS-is, Androidis ja iOS-is.
- **Mudelite tugi:** See toetab paljusid populaarseid generatiivse AI mudeleid, näiteks LLaMA, GPT-Neo, BLOOM ja teisi.
- **Jõudluse optimeerimine:** See sisaldab optimeeringuid eri riistvarakiirenditele, näiteks NVIDIA GPU-dele, AMD GPU-dele ja teistele2.
- **Kasutuslihtsus:** See pakub API-sid rakendustega hõlpsaks integreerimiseks, võimaldades minimaalse koodiga genereerida teksti, pilte ja muud sisu
- Kasutajad saavad kutsuda kõrgtaseme genereerimis() meetodit või käitada mudelit tsüklis iteratsioonide kaupa, genereerides korraga ühe tokeni ja soovi korral värskendades tsükli sees genereerimisparameetreid.
- ONNX Runtime toetab ka ahnet/beam search'i ning TopP- ja TopK-valimit, et genereerida tokenijadasid, ja sisaldab logits-väärtuste töötlemise funktsioone, näiteks korduste karistamist. Samuti saate hõlpsasti lisada kohandatud hindamise.

## Alustamine
ONNX Runtime for GENAI kasutamise alustamiseks järgige järgmisi samme:

### ONNX Runtime'i paigaldamine:
```Python
pip install onnxruntime
```
### Generatiivse AI laienduste paigaldamine:
```Python
pip install onnxruntime-genai
```

### Mudeliga käivitamine: siin on lihtne Pythoni näide:
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### Demonstratsioon: ONNX Runtime GenAI kasutamine Phi-3.5-Visioni kutsumiseks


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


**Muu**

Lisaks ONNX Runtime'i, Ollama ja Foundry Locali võrdlusmeetoditele saame kasutada ka erinevate tootjate mudeliviidete põhjal kvantiseeritud mudeleid. Näiteks Apple'i MLX-raamistikku koos Apple Metaliga, Qualcomm QNN-i koos NPU-ga ja Intel OpenVINO-t koos CPU-ga/ja GPU-ga jne. Lisateavet leiate [Phi-3 Cookbookist](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Lisateave

Oleme õppinud Phi-3/3.5 perekonna põhitõdesid, kuid SLM-i kohta rohkem teada saamiseks vajame lisateadmisi. Vastused leiate Phi-3 Cookbookist. Lisateabe saamiseks külastage [Phi-3 Cookbooki](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->