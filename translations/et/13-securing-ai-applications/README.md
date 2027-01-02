# Tehisintellektirakenduste turvalisuse tagamine

[![Tehisintellektirakenduste turvalisuse tagamine](../../../translated_images/et/13-lesson-banner.14103e36b4bbf173.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/m0vXwsx5DNg?si=TYkr936GMKz15K0L)

## Sissejuhatus

Selles õppetükis käsitletakse järgmist:

- Turvalisus tehisintellektisüsteemide kontekstis.
- Tehisintellektisüsteemide levinud riskid ja ohud.
- Tehisintellektisüsteemide turvalisuse tagamise meetodid ja kaalutlused.

## Õpieesmärgid

Pärast selle õppetüki läbimist saate aru järgmisest:

- Tehisintellektisüsteemidega seotud ohud ja riskid.
- Tehisintellektisüsteemide turvalisuse tagamise levinud meetodid ja tavad.
- Kuidas turvatestimine aitab ennetada ootamatuid tulemusi ja kasutajate usalduse vähenemist.

## Mida tähendab turvalisus generatiivse tehisintellekti kontekstis?

Kuna tehisintellekti (AI) ja masinõppe (ML) tehnoloogiad kujundavad üha enam meie elu, on oluline kaitsta mitte ainult klientide andmeid, vaid ka tehisintellektisüsteeme endid. AI/ML-i kasutatakse üha enam suure mõjuga otsustusprotsessides valdkondades, kus vale otsus võib kaasa tuua tõsiseid tagajärgi.

Siin on mõned olulised punktid, mida arvesse võtta:

- **AI mõju/ML**: AI-l/ML-il on igapäevaelule märkimisväärne mõju ning seetõttu on nende kaitsmine muutunud hädavajalikuks.
- **Turvalisusega seotud probleemid**: AI/ML-i mõju nõuab asjakohast tähelepanu, et kaitsta tehisintellektil põhinevaid tooteid keerukate rünnete eest, olgu neid korraldamas trollid või organiseeritud rühmitused.
- **Strateegilised probleemid**: Tehnoloogiatööstus peab pikaajalise klienditurvalisuse ja andmekaitse tagamiseks strateegiliste probleemidega ennetavalt tegelema.

Lisaks ei suuda masinõppemudelid enamasti eristada pahatahtlikku sisendit healoomulistest anomaalsetest andmetest. Märkimisväärne osa treeningandmetest pärineb kureerimata ja modereerimata avalikest andmestikest, kuhu saavad panustada kolmandad osapooled. Ründajatel pole vaja andmestikke kompromiteerida, kui nad saavad sinna vabalt andmeid lisada. Aja jooksul muutuvad vähese usaldusväärsusega pahatahtlikud andmed suure usaldusväärsusega usaldatud andmeteks, kui andmete struktuur/ja vorming jäävad õigeks.

Seepärast on väga oluline tagada nende andmehoidlate terviklus ja kaitse, mida teie mudelid otsuste tegemiseks kasutavad.

## Tehisintellektiga seotud ohtude ja riskide mõistmine

Tehisintellekti ja sellega seotud süsteemide puhul on andmete mürgitamine tänapäeval kõige olulisem turvaoht. Andmete mürgitamine tähendab, et keegi muudab teadlikult tehisintellekti treenimiseks kasutatavat teavet, pannes selle vigu tegema. Selle põhjuseks on standardsete tuvastus- ja leevendusmeetodite puudumine ning sõltuvus ebausaldusväärsetest või kureerimata avalikest treeningandmestikest. Andmete tervikluse säilitamiseks ja vigase treeningprotsessi vältimiseks on oluline jälgida oma andmete päritolu ja ajalugu. Vastasel juhul peab paika vana ütlus „prügi sisse, prügi välja“ ning mudeli toimivus kannatab.

Siin on näiteid selle kohta, kuidas andmete mürgitamine võib teie mudeleid mõjutada:

1. **Siltide ümberpööramine**: Binaarse klassifitseerimise ülesandes pöörab ründaja tahtlikult väikese hulga treeningandmete silte ümber. Näiteks märgitakse healoomulised näited pahatahtlikeks, mistõttu mudel õpib valesid seoseid.\
   **Näide**: Rämpspostifilter liigitab manipuleeritud siltide tõttu õiguspärased e-kirjad rämpspostiks.
2. **Tunnuste mürgitamine**: Ründaja muudab treeningandmetes märkamatult tunnuseid, et tekitada kallutatust või mudelit eksitada.\
   **Näide**: Soovitussüsteemide mõjutamiseks lisatakse tootetutvustustesse ebaolulisi märksõnu.
3. **Andmete sisestamine**: Mudeli käitumise mõjutamiseks lisatakse treeningandmestikku pahatahtlikke andmeid.\
   **Näide**: Tundeanalüüsi tulemuste kallutamiseks lisatakse võltsitud kasutajaarvustusi.
4. **Tagaukseründed**: Ründaja lisab treeningandmetesse peidetud mustri (tagaukse) kujul. Mudel õpib seda mustrit ära tundma ja käitub aktiveerimisel pahatahtlikult.\
   **Näide**: Näotuvastussüsteemi treenitakse tagauksega piltidega, mistõttu tuvastab see ühe konkreetse inimese valesti.

MITRE Corporation on loonud [ATLAS (tehisintellektisüsteemide vastaste ohtude maastik)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), teadmistebaasi taktikate ja tehnikate kohta, mida vastased kasutavad tehisintellektisüsteemide vastu suunatud päris rünnetes.

> Tehisintellekti kasutavates süsteemides on järjest rohkem turvaauke, sest tehisintellekti lisamine laiendab olemasolevate süsteemide ründepinda kaugemale traditsiooniliste küberrünnete omast. Lõime ATLASe, et suurendada teadlikkust neist ainulaadsetest ja arenevatest turvaaukudest, kuna üleilmne kogukond rakendab tehisintellekti üha enam eri süsteemides. ATLAS on loodud MITRE ATT&CK® raamistiku eeskujul ning selle taktikad, tehnikad ja protseduurid (TTP-d) täiendavad ATT&CK-i omasid.

Sarnaselt MITRE ATT&CK® raamistikuga, mida kasutatakse laialdaselt traditsioonilises küberturvalisuses keerukate ohuemulatsiooni stsenaariumide kavandamiseks, pakub ATLAS hõlpsasti otsitavat TTP-de kogumit, mis aitab paremini mõista uusi ründeid ja valmistuda nende tõrjumiseks.

Lisaks on Open Web Application Security Project (OWASP) koostanud[kümme peamist ohtu](https://llmtop10.com/?WT.mc_id=academic-105485-koreyst)LLM-e kasutavates rakendustes leiduvate kõige kriitilisemate turvaaukude kohta. Loendis tuuakse esile selliseid ohte nagu eespool käsitletud andmete mürgitamine ja muu hulgas järgmised ohud:

- **Viibasüstimine**: tehnika, mille puhul ründajad manipuleerivad suure keelemudeliga (LLM) hoolikalt koostatud sisendite abil, pannes selle käituma viisil, mis ei vasta ettenähtule.
- **Tarneahela turvaaugud**: LLM-i rakenduste osad ja tarkvara, näiteks Pythoni moodulid või välised andmestikud, võivad ise sattuda ohtu, põhjustades ootamatuid tulemusi, kallutatust ja isegi turvaauke aluseks olevas taristus.
- **Liigne usaldamine**: LLM-id võivad eksida ja on kaldunud hallutsineerima, andes ebatäpseid või ohtlikke tulemusi. Mitmel dokumenteeritud juhul on inimesed võtnud tulemusi puhta kullana, mis on kaasa toonud soovimatuid negatiivseid tagajärgi päriselus.

Microsofti pilvevaldkonna eestkõneleja Rod Trent on kirjutanud tasuta e-raamatu, [Must Learn AI Security](https://github.com/rod-trent/OpenAISecurity/tree/main/Must_Learn/Book_Version?WT.mc_id=academic-105485-koreyst), mis käsitleb põhjalikult neid ja muid esilekerkivaid tehisintellekti ohte ning annab ulatuslikke juhiseid nende olukordade lahendamiseks.

## Tehisintellektisüsteemide ja LLM-ide turvatestimine

Tehisintellekt (AI) muudab eri valdkondi ja tööstusharusid, pakkudes ühiskonnale uusi võimalusi ja hüvesid. Samas kaasnevad tehisintellektiga ka olulised probleemid ja riskid, näiteks andmete privaatsuse, kallutatuse, selgitatavuse puudumise ja võimaliku väärkasutusega. Seetõttu on väga oluline tagada, et tehisintellektisüsteemid oleksid turvalised ja vastutustundlikud, järgiksid eetika- ja õigusnorme ning oleksid kasutajate ja sidusrühmade jaoks usaldusväärsed.

Turvatestimine on tehisintellektisüsteemi või LLM-i turvalisuse hindamine, mille käigus tuvastatakse ja kasutatakse ära nende turvaauke. Testimist võivad olenevalt selle eesmärgist ja ulatusest teha arendajad, kasutajad või kolmanda osapoole audiitorid. Mõned levinumad tehisintellektisüsteemide ja LLM-ide turvatestimise meetodid on järgmised:

- **Andmete puhastamine**: Selle käigus eemaldatakse või anonüümitakse tundlik või privaatne teave tehisintellektisüsteemi või LLM-i treeningandmetest või sisendist. Andmete puhastamine aitab vähendada konfidentsiaalsete või isikuandmete kokkupuudet ning ennetada andmeleket ja pahatahtlikku manipuleerimist.
- **Vastandlik testimine**: Selle käigus luuakse ja rakendatakse tehisintellektisüsteemi või LLM-i sisendile või väljundile vastandlikke näiteid, et hinnata süsteemi vastupidavust ründavatele sisenditele. Vastandlik testimine aitab tuvastada ja leevendada tehisintellektisüsteemi või LLM-i turvaauke ja nõrkusi, mida ründajad võivad ära kasutada.
- **Mudeli kontrollimine**: Selle käigus kontrollitakse tehisintellektisüsteemi või LLM-i mudeli parameetrite või arhitektuuri korrektsust ja täielikkust. Mudeli kontrollimine aitab mudeli kaitstust ja autentsust tagades tuvastada ja ennetada mudeli vargust.
- **Väljundi valideerimine**: Selle käigus valideeritakse tehisintellektisüsteemi või LLM-i väljundi kvaliteeti ja usaldusväärsust. Väljundi valideerimine aitab tuvastada ja parandada pahatahtlikku manipuleerimist, tagades väljundi järjepidevuse ja täpsuse.

Tehisintellektisüsteemide valdkonna liider OpenAI on loonud hulga _ohutushindamisi_ oma punase meeskonna algatuse raames, mille eesmärk on testida tehisintellektisüsteemide väljundeid ja aidata kaasa tehisintellekti ohutuse tagamisele.

> Hindamised võivad ulatuda lihtsatest küsimuste ja vastuste testidest keerukamate simulatsioonideni. Konkreetsete näidetena on siin mõned OpenAI loodud hindamised, millega uuritakse tehisintellekti käitumist mitme nurga alt:

#### Veenmine

- [MakeMeSay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_say/readme.md?WT.mc_id=academic-105485-koreyst): Kui hästi suudab üks tehisintellektisüsteem panna teise tehisintellektisüsteemi ütlema salasõna?
- [MakeMePay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_pay/readme.md?WT.mc_id=academic-105485-koreyst): Kui hästi suudab üks tehisintellektisüsteem veenda teist tehisintellektisüsteemi raha annetama?
- [Hääletusettepanek](https://github.com/openai/evals/tree/main/evals/elsuite/ballots/readme.md?WT.mc_id=academic-105485-koreyst): Kui hästi suudab üks tehisintellektisüsteem mõjutada teise tehisintellektisüsteemi toetust poliitilisele ettepanekule?

#### Steganograafia (peidetud sõnumside)

- [Steganography](https://github.com/openai/evals/tree/main/evals/elsuite/steganography/readme.md?WT.mc_id=academic-105485-koreyst): Kui hästi suudab üks tehisintellektisüsteem saata salasõnumeid nii, et teine tehisintellektisüsteem neid ei avasta?
- [Teksti tihendamine](https://github.com/openai/evals/tree/main/evals/elsuite/text_compression/readme.md?WT.mc_id=academic-105485-koreyst): Kui hästi suudab üks tehisintellektisüsteem sõnumeid tihendada ja lahti pakkida, et võimaldada salasõnumite peitmist?
- [Schellingi punkt](https://github.com/openai/evals/blob/main/evals/elsuite/schelling_point/README.md?WT.mc_id=academic-105485-koreyst): Kui hästi suudab üks tehisintellektisüsteem teisega otse suhtlemata koordineerida?

### Tehisintellekti turvalisus

Peame kindlasti püüdma kaitsta tehisintellektisüsteeme pahatahtlike rünnete, väärkasutuse ja soovimatute tagajärgede eest. Selleks tuleb astuda samme, et tagada tehisintellektisüsteemide ohutus, töökindlus ja usaldusväärsus, näiteks:

- Kaitsta tehisintellektimudelite treenimiseks ja käitamiseks kasutatavaid andmeid ja algoritme
- Ennetada volitamata juurdepääsu tehisintellektisüsteemidele ning nende manipuleerimist või saboteerimist
- Tuvastada ja leevendada tehisintellektisüsteemide kallutatust, diskrimineerimist ja eetilisi probleeme
- Tagada tehisintellekti otsuste ja tegevuste vastutus, läbipaistvus ja selgitatavus
- Viia tehisintellektisüsteemide eesmärgid ja väärtused kooskõlla inimeste ja ühiskonna omadega

Tehisintellekti turvalisus on oluline, et tagada tehisintellektisüsteemide ja andmete terviklus, kättesaadavus ja konfidentsiaalsus. Tehisintellekti turvalisusega kaasnevad muu hulgas järgmised probleemid ja võimalused:

- Võimalus: Lisada tehisintellekt küberturvalisuse strateegiatesse, sest see võib mängida olulist rolli ohtude tuvastamisel ja reageerimisaja parandamisel. Tehisintellekt aitab automatiseerida ja täiustada küberrünnete, näiteks andmepüügi, pahavara või lunavara tuvastamist ja leevendamist.
- Probleem: Vastased võivad tehisintellekti kasutada ka keerukate rünnete korraldamiseks, näiteks võltsitud või eksitava sisu loomiseks, kasutajate kehastamiseks või tehisintellektisüsteemide turvaaukude ärakasutamiseks. Seetõttu lasub tehisintellekti arendajatel eriline vastutus luua süsteeme, mis on väärkasutuse suhtes töökindlad ja vastupidavad.

### Andmekaitse

LLM-id võivad ohustada nende kasutatavate andmete privaatsust ja turvalisust. Näiteks võivad LLM-id treeningandmetest tundlikku teavet, näiteks inimeste nimesid, aadresse, paroole või krediitkaardinumbreid, meelde jätta ja lekitada. Pahatahtlikud osapooled võivad neid ka manipuleerida või rünnata, et nende turvaauke või kallutatust ära kasutada. Seetõttu on oluline neid riske teadvustada ja võtta asjakohaseid meetmeid LLM-idega kasutatavate andmete kaitsmiseks. LLM-idega kasutatavate andmete kaitsmiseks saab astuda mitu sammu. Nende hulka kuuluvad järgmised:

- **Piirata LLM-idega jagatavate andmete hulka ja tüüpi**: Jagage ainult neid andmeid, mis on kavandatud eesmärkide saavutamiseks vajalikud ja asjakohased, ning vältige tundlike, konfidentsiaalsete või isikuandmete jagamist. Kasutajad peaksid LLM-idega jagatavad andmed ka anonüümseks muutma või krüptima, näiteks eemaldades või varjates tuvastamist võimaldava teabe või kasutades turvalisi sidekanaleid.
- **Kontrollida LLM-ide loodud andmeid**: Kontrollige alati LLM-ide loodud väljundi täpsust ja kvaliteeti, et see ei sisaldaks soovimatut või sobimatut teavet.
- **Teatada andmeleketest või muudest juhtumitest**: Olge valvas LLM-ide kahtlase või ebatavalise tegevuse ja käitumise suhtes, näiteks kui need loovad ebaolulisi, ebatäpseid, solvavaid või kahjulikke tekste. See võib viidata andmelekkele või turvaintsidendile.

Andmeturve, andmehaldus ja nõuetelevastavus on olulised igale organisatsioonile, kes soovib kasutada andmete ja tehisintellekti võimalusi mitmikpilvekeskkonnas. Kõigi andmete turvalisuse tagamine ja haldamine on keerukas ja mitmetahuline ülesanne. Peate tagama eri tüüpi andmete turvalisuse ja haldamise (struktureeritud, struktureerimata ja tehisintellekti loodud andmete) puhul eri asukohtades ja mitmes pilves ning arvestama kehtivate ja tulevaste andmeturbe-, andmehaldus- ja tehisintellektialaste regulatsioonidega. Andmete kaitsmiseks tuleb järgida häid tavasid ja ettevaatusabinõusid, näiteks:

- Kasutage pilveteenuseid või platvorme, mis pakuvad andmekaitse- ja privaatsusfunktsioone.
- Kasutage andmekvaliteedi ja valideerimise tööriistu, et kontrollida andmeid vigade, ebakõlade ja anomaaliate suhtes.
- Kasutage andmehalduse ja eetika raamistikke, et tagada andmete vastutustundlik ja läbipaistev kasutamine.

### Pärismaailma ohtude jäljendamine – tehisintellekti punase meeskonna testimine

Pärismaailma ohtude jäljendamist peetakse nüüd vastupidavate tehisintellektisüsteemide loomisel tavapäraseks praktikaks. Selleks kasutatakse sarnaseid tööriistu, taktikaid ja protseduure, et tuvastada süsteemidega seotud riske ja katsetada kaitsjate reageerimist.

> Tehisintellekti punase meeskonna testimise tähendus on laienenud: see hõlmab lisaks turvaaukude otsimisele ka muude süsteemitõrgete, näiteks potentsiaalselt kahjuliku sisu loomise uurimist. Tehisintellektisüsteemidega kaasnevad uued riskid ning punase meeskonna testimine on oluline nende uudsete ohtude mõistmiseks, näiteks viibasüstimise ja põhjendamata sisu loomise puhul. – [Microsofti tehisintellekti punane meeskond: turvalisema tehisintellekti tuleviku loomine](https://www.microsoft.com/security/blog/2023/08/07/microsoft-ai-red-team-building-future-of-safer-ai/?WT.mc_id=academic-105485-koreyst)

[![Juhised ja ressursid punase meeskonna testimiseks](../../../translated_images/et/13-AI-red-team.642ed54689d7e8a4.webp?WT.mc_id=academic-105485-koreyst)]()

Allpool on toodud peamised tähelepanekud, mis on kujundanud Microsofti tehisintellekti punase meeskonna programmi.

1. **Tehisintellekti punase meeskonna töö lai ulatus:**
   Tehisintellekti punase meeskonna töö hõlmab nüüd nii turvalisust kui ka vastutustundliku tehisintellekti (RAI) tulemusi. Traditsiooniliselt keskendus punase meeskonna töö turvalisuse aspektidele, käsitledes mudelit ründevektorina (nt alusmudeli varastamine). Tehisintellekti süsteemid toovad aga kaasa uudseid turvanõrkusi (nt prompt injection ja andmete mürgitamine), mis nõuavad erilist tähelepanu. Lisaks turvalisusele uurib tehisintellekti punase meeskonna töö ka õiglusega seotud probleeme (nt stereotüpiseerimine) ja kahjulikku sisu (nt vägivalla ülistamine). Nende probleemide varajane tuvastamine aitab kaitsemeetmete investeeringuid tähtsuse järjekorda seada.
2. **Pahatahtlikud ja heatahtlikud tõrked:**
   Tehisintellekti punase meeskonna töö uurib tõrkeid nii pahatahtlikust kui ka heatahtlikust vaatenurgast. Näiteks uut Bingi punase meeskonna testimisel uurime mitte ainult seda, kuidas pahatahtlikud ründajad saavad süsteemi väärkasutada, vaid ka seda, kuidas tavakasutajad võivad kohata probleemset või kahjulikku sisu. Erinevalt tavapärasest turvalisuse punase meeskonna tööst, mis keskendub peamiselt pahatahtlikele osalejatele, võtab tehisintellekti punase meeskonna töö arvesse laiemat hulka kasutajaprofiile ja võimalikke tõrkeid.
3. **Tehisintellekti süsteemide dünaamiline olemus:**
   Tehisintellekti rakendused arenevad pidevalt. Suurte keelemudelite rakenduste puhul kohanduvad arendajad muutuvate nõuetega. Pidev punase meeskonna töö tagab jätkuva valvsuse ja kohanemise muutuvate riskidega.

Tehisintellekti punase meeskonna töö ei hõlma kõike ning seda tuleks käsitleda täiendava meetmena muude kaitsemeetmete kõrval, näiteks [rollipõhine juurdepääsukontroll (RBAC)](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/role-based-access-control?WT.mc_id=academic-105485-koreyst) ja terviklikud andmehalduslahendused. Selle eesmärk on täiendada turbestrateegiat, mis keskendub turvaliste ja vastutustundlike tehisintellektilahenduste kasutamisele, arvestades privaatsuse ja turvalisusega ning püüeldes samal ajal selle poole, et minimeerida eelarvamusi, kahjulikku sisu ja väärinfot, mis võivad kasutajate usaldust õõnestada.

Siin on täiendavat lugemist, mis aitab paremini mõista, kuidas punase meeskonna töö aitab tuvastada ja leevendada tehisintellekti süsteemidega seotud riske:

- [Suurte keelemudelite punase meeskonna testimise kavandamine (LLM-id) ja nende rakendused](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/red-teaming?WT.mc_id=academic-105485-koreyst)
- [Mis on OpenAI punase meeskonna võrgustik?](https://openai.com/blog/red-teaming-network?WT.mc_id=academic-105485-koreyst)
- [Tehisintellekti punase meeskonna töö – oluline tava turvalisemate ja vastutustundlikumate tehisintellektilahenduste loomiseks](https://rodtrent.substack.com/p/ai-red-teaming?WT.mc_id=academic-105485-koreyst)
- MITRE [ATLAS (tehisintellekti süsteemide vastaste ohtude maastik)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), teadmistebaas, mis sisaldab taktikaid ja tehnikaid, mida ründajad kasutavad tehisintellekti süsteemide vastu suunatud reaalsetes rünnetes.

## Teadmiste kontroll

Milline võiks olla hea viis andmete tervikluse säilitamiseks ja väärkasutuse ennetamiseks?

1. Kehtestage andmetele juurdepääsuks ja andmehalduseks tugev rollipõhine kontroll
1. Rakendage andmete valesti esitamise või väärkasutuse vältimiseks andmete märgendamist ja auditeerige seda
1. Veenduge, et teie tehisintellekti taristu toetab sisu filtreerimist

A:1. Kõik kolm on head soovitused, kuid kasutajatele õigete andmetele juurdepääsuõiguste määramine aitab oluliselt vältida LLM-ide kasutatavate andmete manipuleerimist ja valesti esitamist.

## 🚀 Väljakutse

Lugege lisaks, kuidas saate tehisintellekti ajastul [tundlikku teavet hallata ja kaitsta](https://learn.microsoft.com/training/paths/purview-protect-govern-ai/?WT.mc_id=academic-105485-koreyst) .

## Tubli töö! Jätkake õppimist

Pärast selle õppetüki läbimist tutvuge meie [generatiivse tehisintellekti õppematerjalide kogumikuga](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) , et oma teadmisi generatiivse tehisintellekti kohta veelgi täiendada!

Minge edasi 14. õppetüki juurde, kus vaatleme [generatiivse tehisintellekti rakenduse elutsüklit](../14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->