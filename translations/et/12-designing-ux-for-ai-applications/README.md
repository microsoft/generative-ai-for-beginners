# Tehisintellekti rakenduste UX-i kujundamine

[![Tehisintellekti rakenduste UX-i kujundamine](../../../translated_images/et/12-lesson-banner.c53c3c7c802e8f56.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/VKbCejSICA8?si=MKj7GQYHfXRZyWW6)

> _(Klõpsake ülaloleval pildil, et vaadata selle õppetunni videot)_

Kasutajakogemus on rakenduste loomisel väga oluline. Kasutajad peavad saama teie rakendust tõhusalt kasutada, et ülesandeid täita. Tõhusus on üks asi, kuid rakendused tuleb kujundada ka nii, et neid saaksid kasutada kõik, muutes need _ligipääsetavaks_. Selles peatükis keskendume sellele valdkonnale, et saaksite loodetavasti kujundada rakenduse, mida inimesed saavad ja tahavad kasutada.

## Sissejuhatus

Kasutajakogemus näitab, kuidas kasutaja konkreetse toote või teenusega – olgu selleks süsteem, tööriist või kujundus – suhtleb ja seda kasutab. Tehisintellekti rakenduste arendamisel keskenduvad arendajad lisaks kasutajakogemuse tõhususele ka selle eetilisusele. Selles õppetunnis käsitleme, kuidas luua tehisintellekti (AI) rakendusi, mis vastavad kasutajate vajadustele.

Õppetund käsitleb järgmisi teemasid:

- Kasutajakogemuse tutvustus ja kasutajate vajaduste mõistmine
- Usaldust ja läbipaistvust toetavate tehisintellekti rakenduste kujundamine
- Koostööd ja tagasisidet toetavate tehisintellekti rakenduste kujundamine

## Õpieesmärgid

Pärast seda õppetundi oskate:

- mõista, kuidas luua kasutajate vajadustele vastavaid tehisintellekti rakendusi.
- kujundada tehisintellekti rakendusi, mis toetavad usaldust ja koostööd.

### Eelteadmised

Lugege veidi lähemalt teemal [kasutajakogemus ja disainmõtlemine.](https://learn.microsoft.com/training/modules/ux-design?WT.mc_id=academic-105485-koreyst)

## Kasutajakogemuse tutvustus ja kasutajate vajaduste mõistmine

Meie väljamõeldud haridusiduettevõttel on kaks peamist kasutajarühma: õpetajad ja õpilased. Mõlemal rühmal on ainulaadsed vajadused. Kasutajakeskne disain seab esikohale kasutaja, tagades, et tooted on asjakohased ja kasulikud neile, kellele need on mõeldud.

Rakendus peaks olema **kasulik, töökindel, ligipääsetav ja meeldiv** et pakkuda head kasutajakogemust.

### Kasutatavus

Kasulikkus tähendab, et rakenduse funktsioonid vastavad selle eesmärgile, näiteks hindamisprotsessi automatiseerimisele või kordamiseks mõeldud õppekaartide loomisele. Hindeid automaatselt määrav rakendus peaks suutma õpilaste töid eelnevalt määratletud kriteeriumide alusel täpselt ja tõhusalt hinnata. Samamoodi peaks kordamiseks õppekaarte loov rakendus suutma luua oma andmete põhjal asjakohaseid ja mitmekesiseid küsimusi.

### Töökindlus

Töökindlus tähendab, et rakendus suudab oma ülesannet järjepidevalt ja vigadeta täita. Tehisintellekt pole aga täiuslik, nagu inimesedki, ning võib eksida. Rakendustes võib tekkida tõrkeid või ootamatuid olukordi, mis nõuavad inimese sekkumist või parandusi. Kuidas tõrgetega toime tulla? Selle õppetunni viimases osas käsitleme, kuidas tehisintellekti süsteeme ja rakendusi koostööks ning tagasiside saamiseks kujundatakse.

### Ligipääsetavus

Ligipääsetavus tähendab kasutajakogemuse laiendamist erinevate võimetega kasutajatele, sealhulgas puuetega inimestele, et keegi ei jääks kõrvale. Ligipääsetavuse suuniseid ja põhimõtteid järgides muutuvad tehisintellekti lahendused kaasavamaks, kasutatavamaks ja kõigile kasulikumaks.

### Meeldivus

Meeldivus tähendab, et rakendust on tore kasutada. Ahvatlev kasutajakogemus võib kasutajale positiivselt mõjuda, julgustades teda rakenduse juurde tagasi pöörduma ja suurendades ettevõtte tulu.

![pilt, mis illustreerib tehisintellekti rakenduste UX-i kaalutlusi](../../../translated_images/et/uxinai.d5b4ed690f5cefff.webp?WT.mc_id=academic-105485-koreyst)

Iga probleemi ei saa tehisintellekti abil lahendada. Tehisintellekt täiendab kasutajakogemust, näiteks automatiseerides käsitsi tehtavaid ülesandeid või isikupärastades kasutajakogemusi.

## Usaldust ja läbipaistvust toetavate tehisintellekti rakenduste kujundamine

Usalduse loomine on tehisintellekti rakenduste kujundamisel kriitilise tähtsusega. Usaldus annab kasutajale kindluse, et rakendus saab tööga hakkama, annab järjepidevalt tulemusi ning et need tulemused vastavad kasutaja vajadustele. Selle valdkonna ohuks on umbusaldus ja liigne usaldus. Umbusaldus tekib siis, kui kasutaja usaldab tehisintellekti süsteemi vähe või üldse mitte, mistõttu ta võib teie rakenduse tagasi lükata. Liigne usaldus tekib siis, kui kasutaja hindab tehisintellekti süsteemi võimeid üle ja usaldab seda liiga palju. Näiteks võib õpetaja automaatse hindamissüsteemi liigse usaldamise korral jätta osa töid üle vaatamata, et veenduda süsteemi korrektses toimimises. See võib põhjustada õpilastele ebaõiglasi või ebatäpseid hindeid või jätta kasutamata võimalused tagasiside andmiseks ja edasijõudmiseks.

Usalduse kujundamisel kesksele kohale seadmiseks on kaks võimalust: selgitatavus ja kontroll.

### Selgitatavus

Kui tehisintellekt aitab langetada otsuseid, näiteks jagada teadmisi tulevastele põlvkondadele, on oluline, et õpetajad ja lapsevanemad mõistaksid, kuidas tehisintellekti otsused sünnivad. Seda nimetatakse selgitatavuseks – arusaamiseks, kuidas tehisintellekti rakendused otsuseid langetavad. Selgitatavust toetav kujundus hõlmab üksikasjade lisamist, mis näitavad, kuidas tehisintellekt tulemuseni jõudis. Kasutajad peavad teadma, et tulemuse on loonud tehisintellekt, mitte inimene. Näiteks öelge „Alusta kohe oma juhendajaga vestlemist” asemel „Kasuta tehisintellekti juhendajat, kes kohandub sinu vajadustega ja aitab sul õppida omas tempos.”

![rakenduse avaleht, mis illustreerib selgelt tehisintellekti rakenduste selgitatavust](../../../translated_images/et/explanability-in-ai.134426a96b498fbf.webp?WT.mc_id=academic-105485-koreyst)

Teine näide on see, kuidas tehisintellekt kasutab kasutajate isikuandmeid. Näiteks võib õpilase kasutajapersoonale vastaval kasutajal olla sellest tulenevaid piiranguid. Tehisintellekt ei pruugi küsimustele vastuseid avaldada, kuid võib suunata kasutajat mõtlema, kuidas ta saaks probleemi lahendada.

![tehisintellekti vastused küsimustele kasutajapersooni põhjal](../../../translated_images/et/solving-questions.b7dea1604de0cbd2.webp?WT.mc_id=academic-105485-koreyst)

Selgitatavuse viimane oluline osa on selgituste lihtsustamine. Õpilased ja õpetajad ei pruugi olla tehisintellekti eksperdid, seega tuleks rakenduse võimaluste ja piirangute selgitused muuta lihtsaks ja arusaadavaks.

![lihtsustatud selgitused tehisintellekti võimaluste kohta](../../../translated_images/et/simplified-explanations.4679508a406c3621.webp?WT.mc_id=academic-105485-koreyst)

### Kontroll

Generatiivne tehisintellekt loob tehisintellekti ja kasutaja vahel koostöösuhte, kus kasutaja saab näiteks eri tulemuste saamiseks viipasid muuta. Lisaks peaksid kasutajad saama pärast tulemuse loomist seda muuta, et neil oleks kontrolli tunne. Näiteks Microsoft Copiloti kasutamisel (varem Bing Chat)saate viipa kohandada vormingu, tooni ja pikkuse järgi. Samuti saate tulemust täiendada ja muuta, nagu allpool näidatud:

![Bingi otsingutulemused koos viiba ja tulemuse muutmise võimalustega](../../../translated_images/et/bing1.293ae8527dbe2789.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

Microsoft Copiloti teine funktsioon, mis annab kasutajale rakenduse üle kontrolli, võimaldab tehisintellekti kasutatavate andmete kasutamise lubada või keelata. Koolirakenduse puhul võib õpilane soovida kasutada kordamismaterjalina nii oma märkmeid kui ka õpetajate õppematerjale.

![Bingi otsingutulemused koos viiba ja tulemuse muutmise võimalustega](../../../translated_images/et/bing2.309f4845528a88c2.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

> Tehisintellekti rakenduste kujundamisel on oluline teadlikult tagada, et kasutajad ei usaldaks neid liiga palju ega seaks nende võimetele ebarealistlikke ootusi. Üks viis selle saavutamiseks on tekitada viipade ja tulemuste vahele väike tõrge. Tuletage kasutajale meelde, et tegemist on tehisintellekti, mitte kaasinimesega

## Koostööd ja tagasisidet toetavate tehisintellekti rakenduste kujundamine

Nagu eespool mainitud, loob generatiivne tehisintellekt kasutaja ja tehisintellekti vahel koostöösuhte. Enamasti sisestab kasutaja viiba ning tehisintellekt loob tulemuse. Mis saab siis, kui tulemus on vale? Kuidas rakendus tõrgetega toime tuleb? Kas tehisintellekt süüdistab kasutajat või võtab aega, et viga selgitada?

Tehisintellekti rakendused tuleks luua nii, et need saaksid tagasisidet vastu võtta ja seda anda. See aitab tehisintellekti süsteemil paraneda ning kasvatab ka kasutajate usaldust. Kujundusse tuleks lisada tagasisideahel, näiteks lihtne pöidla üles- või allapoole suunamise võimalus tulemuse juures.

Teine võimalus sellega toime tulla on anda süsteemi võimalustest ja piirangutest selgelt teada. Kui kasutaja palub midagi, mis ületab tehisintellekti võimeid, peaks ka sellise olukorraga saama toime tulla, nagu allpool näidatud.

![tagasiside andmine ja tõrgetega tegelemine](../../../translated_images/et/feedback-loops.7955c134429a9466.webp?WT.mc_id=academic-105485-koreyst)

Süsteemitõrked on rakendustes tavalised. Kasutaja võib vajada abi tehisintellekti või rakenduse haardeulatusest väljapoole jääva teabega või võib rakendus piirata küsimuste/või teemade arvu, mille põhjal saab kasutaja kokkuvõtteid koostada. Näiteks ei pruugi piiratud teemade (nt ajaloo ja matemaatika) andmetel treenitud tehisintellekti rakendus geograafiaalaste küsimustega toime tulla. Selle vältimiseks võib tehisintellekti süsteem vastata näiteks nii: „Vabandust, meie toodet on treenitud järgmiste teemade andmetel: ….. Ma ei saa teie küsimusele vastata.”

Tehisintellekti rakendused pole täiuslikud ja teevad paratamatult vigu. Rakenduste kujundamisel tuleks kasutajate tagasiside ja tõrgete lahendamine läbi mõelda nii, et see oleks lihtne ja hõlpsasti selgitatav.

## Ülesanne

Valige mõni seni loodud tehisintellekti rakendus ja kaaluge järgmiste sammude rakendamist:

- **Meeldivus:** Mõelge, kuidas muuta rakendus meeldivamaks. Kas lisate igale poole selgitusi? Kas julgustate kasutajat avastama? Kuidas sõnastate veateateid?

- **Kasutatavus:** Veebirakenduse loomisel veenduge, et rakenduses saaks liikuda nii hiire kui ka klaviatuuriga.

- **Usaldus ja läbipaistvus:** Ärge usaldage tehisintellekti ega selle väljundit täielikult. Mõelge, kuidas kaasata protsessi inimene, kes väljundi üle kontrolliks. Kaaluge ja rakendage ka muid võimalusi usalduse ja läbipaistvuse saavutamiseks.

- **Kontroll:** Andke kasutajale kontroll rakendusele esitatavate andmete üle. Lisage tehisintellekti rakendusele võimalus andmete kogumisega nõustuda ja sellest keelduda.

<!-- ## [Post-lecture quiz](../../../12-designing-ux-for-ai-applications/quiz-url) -->

## Jätkake õppimist!

Pärast selle õppetunni läbimist vaadake meie [generatiivse tehisintellekti õppematerjalide kogumikku](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) et oma teadmisi generatiivsest tehisintellektist edasi arendada!

Liikuge edasi 13. õppetunni juurde, kus vaatame, kuidas [tehisintellekti rakendusi turvata](../13-securing-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->