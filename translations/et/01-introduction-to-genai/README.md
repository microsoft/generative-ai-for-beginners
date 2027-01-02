# Generatiivse tehisintellekti ja suurte keelemudelite tutvustus

[![Generatiivse tehisintellekti ja suurte keelemudelite tutvustus](../../../translated_images/et/01-lesson-banner.2424cfd092f43366.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/lFXQkBvEe0o?si=6ZBcQTwLJJDpnX0K)

_(Selle õppetunni video vaatamiseks klõpsake ülaloleval pildil)_

Generatiivne tehisintellekt on tehisintellekt, mis suudab luua teksti, pilte ja muud tüüpi sisu. See tehnoloogia on suurepärane, sest muudab tehisintellekti kõigile kättesaadavaks: igaüks saab seda kasutada, sisestades kasvõi lihtsa tekstilise juhise ehk loomulikus keeles kirjutatud lause. Millegi kasuliku tegemiseks pole vaja õppida sellist keelt nagu Java või SQL — piisab, kui kasutate oma keelt ja ütlete, mida soovite, ning tehisintellekti mudel pakub teile midagi välja. Selle rakendused ja mõju on tohutud: saate kirjutada või mõista aruandeid, luua rakendusi ja teha palju muud — kõike seda sekunditega.

Selles õppekavas uurime, kuidas meie idufirma kasutab generatiivset tehisintellekti uute võimaluste avamiseks haridusvaldkonnas ning kuidas tegeleme selle rakendamisega kaasnevate vältimatute ühiskondlike mõjude ja tehnoloogiliste piirangutega.

## Sissejuhatus

Selles õppetunnis käsitleme järgmist:

- Sissejuhatus äristsenaariumisse: meie idufirma idee ja missioon.
- Generatiivne tehisintellekt ning see, kuidas jõudsime praeguse tehnoloogilise maastikuni.
- Suure keelemudeli sisemine tööpõhimõte.
- Suurte keelemudelite peamised võimalused ja praktilised kasutusjuhtumid.

## Õpieesmärgid

Pärast selle õppetunni läbimist saate aru järgmisest:

- Mis on generatiivne tehisintellekt ja kuidas töötavad suured keelemudelid.
- Kuidas kasutada suuri keelemudeleid eri kasutusjuhtumites, keskendudes haridusvaldkonna olukordadele.

## Stsenaarium: meie haridusvaldkonna idufirma

Generatiivne tehisintellekt (AI) on tehisintellekti tehnoloogia tipp, mis nihutab kunagi võimatuks peetut piire. Generatiivse tehisintellekti mudelitel on mitmesuguseid võimalusi ja rakendusi, kuid selles õppekavas uurime, kuidas see muudab haridust väljamõeldud idufirma kaudu. Nimetame seda idufirmat _meie idufirmaks_. Meie idufirma tegutseb haridusvaldkonnas ning selle ambitsioonikas missioon on

> _õppimise kättesaadavuse parandamine kogu maailmas, tagades võrdse juurdepääsu haridusele ja pakkudes igale õppijale tema vajadustele vastavaid isikupärastatud õpikogemusi_.

Meie idufirma meeskond teab, et seda eesmärki pole võimalik saavutada, kasutamata üht nüüdisaja võimsaimat tööriista — suuri keelemudeleid (LLM-e).

Generatiivne tehisintellekt muudab eeldatavasti revolutsiooniliselt seda, kuidas me tänapäeval õpime ja õpetame: õpilastel on ööpäev läbi kasutada virtuaalõpetajad, kes pakuvad rohkelt teavet ja näiteid, ning õpetajad saavad kasutada uuenduslikke tööriistu õpilaste hindamiseks ja tagasiside andmiseks.

![Viis noort õpilast monitori vaatamas – pildi autor DALLE2](../../../translated_images/et/students-by-DALLE2.b70fddaced1042ee.webp?WT.mc_id=academic-105485-koreyst)

Alustuseks määratleme mõned põhimõisted ja terminid, mida selles õppekavas kasutame.

## Kuidas jõudsime generatiivse tehisintellektini?

Hoolimata erakordsest _kõmu_ mille on viimasel ajal tekitanud generatiivse tehisintellekti mudelite väljakuulutamine, on seda tehnoloogiat arendatud aastakümneid ning esimesed teadusuuringud pärinevad juba 1960. aastatest. Praeguseks on tehisintellekt jõudnud inimese kognitiivsete võimeteni, näiteks vestlusoskuseni, mida näitavad sellised teenused nagu [OpenAI ChatGPT](https://openai.com/chatgpt) ja [Microsoft Copilot](https://copilot.microsoft.com/?WT.mc_id=academic-105485-koreyst), mis kasutab vestlusliku veebiotsingu võimaluse pakkumiseks samuti GPT-mudelit.

Astume veidi ajas tagasi: esimesed tehisintellekti prototüübid olid trükitud tekstil põhinevad vestlusrobotid, mis kasutasid ekspertide rühma loodud teadmistebaasi, mis salvestati arvutisse. Teadmistebaasis olevad vastused käivitati sisendtekstis esinevate märksõnade põhjal.
Peagi sai aga selgeks, et selline trükitud tekstil põhinevate vestlusrobotite lähenemine ei skaleeru hästi.

### Statistiline lähenemine tehisintellektile: masinõpe

Pöördepunkt saabus 1990. aastatel, kui tekstianalüüsis hakati kasutama statistilist lähenemist. Selle tulemusena töötati välja uued algoritmid — masinõppe algoritmid — mis suudavad andmete põhjal mustreid õppida, ilma et neid oleks selgesõnaliselt programmeeritud. See lähenemine võimaldab masinatel jäljendada inimese keele mõistmist: statistilist mudelit treenitakse teksti ja siltide paaridega, nii et mudel saab liigitada tundmatu sisendteksti etteantud sildi alla, mis tähistab sõnumi kavatsust.

### Närvivõrgud ja tänapäevased virtuaalassistendid

Viimastel aastatel on riistvara tehnoloogiline areng, mis võimaldab töödelda suuremaid andmehulki ja teha keerukamaid arvutusi, hoogustanud tehisintellekti teadusuuringuid. Selle tulemusena on välja töötatud täiustatud masinõppe algoritmid, mida nimetatakse närvivõrkudeks ehk süvaõppe algoritmideks.

Närvivõrgud (ja eelkõige korduvad närvivõrgud ehk RNN-id) parandasid märkimisväärselt loomuliku keele töötlemist, võimaldades teksti tähendust esitada sisukamalt ning võtta arvesse sõna konteksti lauses.

See tehnoloogia oli aluseks uue sajandi esimesel kümnendil loodud virtuaalassistentidele, mis oskasid väga hästi inimkeelt tõlgendada, vajadust tuvastada ja selle rahuldamiseks midagi teha — näiteks vastata etteantud skripti järgi või kasutada kolmanda osapoole teenust.

### Generatiivne tehisintellekt tänapäeval

Nii jõudsimegi tänapäeva generatiivse tehisintellektini, mida võib pidada süvaõppe alamhulgaks.

![AI, ML, DL ja generatiivne tehisintellekt](../../../translated_images/et/AI-diagram.c391fa518451a40d.webp?WT.mc_id=academic-105485-koreyst)

Pärast aastakümneid kestnud tehisintellektiuuringuid ületas uus mudeliarhitektuur, mida nimetatakse _Transformer_ — RNN-ide piirangud, võimaldades sisendina kasutada palju pikemaid tekstijadasid. Transformerid põhinevad tähelepanumehhanismil, mis võimaldab mudelil anda saadud sisenditele erineva kaalu ja pöörata rohkem tähelepanu kohtadele, kuhu on koondunud kõige asjakohasem teave, olenemata selle asukohast tekstijadas.

Enamik uuemaid generatiivse tehisintellekti mudeleid, mida nimetatakse ka suurteks keelemudeliteks (LLM-ideks), kuna need töötlevad teksti sisendina ja väljastavad teksti, põhinebki sellel arhitektuuril. Huvitav on see, et need mudelid, mida on treenitud tohutu hulga eri allikatest pärit märgendamata andmetega, näiteks raamatute, artiklite ja veebisaitidega, saab kohandada väga erinevate ülesannete jaoks ning need suudavad luua grammatiliselt korrektset teksti, milles on aimata loovust. Seega ei parandanud need üksnes märkimisväärselt masina võimet sisendteksti „mõista“, vaid andsid sellele ka võime luua inimkeeles originaalseid vastuseid.

## Kuidas suured keelemudelid töötavad?

Järgmises peatükis uurime generatiivse tehisintellekti eri tüüpi mudeleid, kuid praegu vaatame, kuidas suured keelemudelid töötavad, keskendudes OpenAI GPT (eeltreenitud generatiivse transformer’i) mudelitele.

- **Tekstist arvudeks: tokeniseerija**: Suured keelemudelid saavad sisendiks teksti ja väljastavad teksti. Kuna tegemist on statistiliste mudelitega, töötlevad need tekstijadade asemel palju paremini arve. Seetõttu töötleb tokeniseerija iga sisendi enne selle põhimudelisse saatmist. Token on tekstilõik, mis koosneb erinevast arvust märkidest, ning tokeniseerija peamine ülesanne on jagada sisend tokenite massiiviks. Seejärel seostatakse iga token tokeniindeksiga, mis on algse tekstilõigu täisarvuline kodeering.

![Näide tokeniseerimisest](../../../translated_images/et/tokenizer-example.80a5c151ee7d1bd4.webp?WT.mc_id=academic-105485-koreyst)

- **Väljundtokenite ennustamine**: Kui sisendiks on n tokenit (kus maksimaalne n erineb mudeliti), suudab mudel väljundina ennustada ühe tokeni. Seejärel lisatakse token järgmise korduse sisendile, kasutades laieneva akna põhimõtet, mis muudab kasutuskogemuse paremaks, sest vastusena saadakse üks (või mitu) lauset. See selgitab, miks olete ChatGPT-ga suheldes võib-olla märganud, et vahel tundub, nagu see katkestaks vastuse poole lause pealt.

- **Valikuprotsess ja tõenäosusjaotus**: Mudel valib väljundtokeni selle põhjal, kui tõenäoline on selle esinemine praeguse tekstijada järel. Seda seetõttu, et mudel ennustab kõigi võimalike „järgmiste tokenite“ tõenäosusjaotust, mis arvutatakse treeninguandmete põhjal. Saadud jaotuse kõige suurema tõenäosusega tokenit ei valita aga alati. Valikusse lisatakse teatav juhuslikkus, nii et mudel toimib mittedeterministlikult — sama sisendi korral ei saa me iga kord täpselt sama väljundit. Juhuslikkus jäljendab loovat mõtlemist ning selle määra saab reguleerida mudeli parameetriga, mida nimetatakse temperatuuriks.

## Kuidas saab meie idufirma suuri keelemudeleid kasutada?

Nüüd, kui mõistame paremini suure keelemudeli sisemist tööpõhimõtet, vaatame mõnda praktilist näidet levinud ülesannetest, millega need hästi hakkama saavad, pidades silmas meie äristsenaariumi.
Ütlesime, et suure keelemudeli peamine võimekus on _teksti loomine nullist, alustades loomulikus keeles kirjutatud tekstilisest sisendist_.

Kuid milline võib see tekstiline sisend ja väljund olla?
Suure keelemudeli sisendit nimetatakse viibaks ja väljundit lõpetuseks. See nimetus viitab mudeli tööpõhimõttele, mille kohaselt genereeritakse järgmine token praeguse sisendi lõpetamiseks. Uurime põhjalikult, mis on viip ja kuidas seda koostada, et mudelist võimalikult palju kasu saada. Esialgu piisab teadmisest, et viip võib sisaldada järgmist:

- Mingi **juhis** mis määrab mudelilt oodatava väljundi tüübi. Juhis võib mõnikord sisaldada näiteid või lisaandmeid.

  1. Artikli, raamatu, tootearvustuste ja muu kokkuvõtte tegemine ning struktureerimata andmetest ülevaadete väljavõtmine.
    
    ![Kokkuvõtte näide](../../../translated_images/et/summarization-example.7b7ff97147b3d790.webp?WT.mc_id=academic-105485-koreyst)
  
  2. Loov ideede genereerimine ja artikli, essee, ülesande või muu teksti kavandamine.
      
     ![Loovkirjutamise näide](../../../translated_images/et/creative-writing-example.e24a685b5a543ad1.webp?WT.mc_id=academic-105485-koreyst)

- Mingi **küsimus**, mis esitatakse agendiga peetava vestluse vormis.
  
  ![Vestluse näide](../../../translated_images/et/conversation-example.60c2afc0f595fa59.webp?WT.mc_id=academic-105485-koreyst)

- Teksti **lõpetatav lõik**, mis tähendab kaudselt abipalvet kirjutamisel.
  
  ![Teksti lõpetamise näide](../../../translated_images/et/text-completion-example.cbb0f28403d42752.webp?WT.mc_id=academic-105485-koreyst)

- Koodi **lõik** koos palvega seda selgitada ja dokumenteerida või kommentaariga, milles palutakse luua konkreetset ülesannet täitev koodijupp.
  
  ![Kodeerimise näide](../../../translated_images/et/coding-example.50ebabe8a6afff20.webp?WT.mc_id=academic-105485-koreyst)

Ülaltoodud näited on üsna lihtsad ega püüa ammendavalt kirjeldada suurte keelemudelite võimalusi. Nende eesmärk on näidata generatiivse tehisintellekti kasutamise potentsiaali, eelkõige, kuid mitte ainult, haridusvaldkonnas.

Generatiivse tehisintellekti mudeli väljund pole täiuslik ning mõnikord võib mudeli loovus sellele hoopis kahjuks tulla: tulemuseks võib olla sõnade kombinatsioon, mida inimene tõlgendab tegelikkuse moonutamisena, või midagi solvavat. Generatiivne tehisintellekt pole intelligentne — vähemalt mitte intelligentsuse laiemas tähenduses, mis hõlmab kriitilist ja loovat arutlusvõimet või emotsionaalset intelligentsust. See pole deterministlik ega usaldusväärne, sest õigete andmete sekka võivad sattuda väljamõeldised, näiteks valed viited, sisu ja väited, mida esitatakse veenvalt ja enesekindlalt. Järgmistes õppetundides käsitleme kõiki neid piiranguid ja uurime, mida saame nende leevendamiseks teha.

## Ülesanne

Sinu ülesanne on uurida lähemalt [generatiivset tehisintellekti](https://en.wikipedia.org/wiki/Generative_artificial_intelligence?WT.mc_id=academic-105485-koreyst) ja leida valdkond, kuhu lisaksid tänapäeval generatiivse tehisintellekti, kui seda seal veel pole. Mille poolest erineks selle mõju vanast viisist? Kas saaksid teha midagi, mida varem ei saanud, või teha seda kiiremini? Kirjuta 300-sõnaline kokkuvõte sellest, milline võiks olla sinu unistuste tehisintellekti idufirma, ning lisa pealkirjad „Probleem“, „Kuidas ma tehisintellekti kasutaksin“, „Mõju“ ja soovi korral ka äriplaan.

Kui selle ülesande ära tegid, võid olla valmis kandideerima isegi Microsofti inkubaatorisse, [Microsoft for Startups Founders Hubi](https://www.microsoft.com/startups?WT.mc_id=academic-105485-koreyst) — pakume Azure’i ja OpenAI krediiti, mentorlust ning palju muud; tutvu sellega!

## Teadmiste kontroll

Milline väide suurte keelemudelite kohta on tõene?

1. Saad iga kord täpselt sama vastuse.
1. See teeb kõike täiuslikult: liidab hästi arve, toodab töötavat koodi jne.
1. Vastus võib muutuda isegi siis, kui kasutad sama viipa. Samuti on see hea millegi, olgu teksti või koodi, esimese versiooni koostamisel. Tulemust tuleb aga täiustada.

Vastus: 3. LLM on mittedeterministlik ja vastus varieerub, kuid varieeruvust saab temperatuuri seade abil juhtida. Samuti ei tasu eeldada, et see teeb kõike täiuslikult. Selle eesmärk on teha ära suurem osa tööst, mis tähendab sageli seda, et saad hea esimese katse, mida pead tasapisi paremaks muutma.

## Tubli töö! Jätka teekonda

Pärast selle õppetunni läbimist tutvu meie [generatiivse tehisintellekti õppematerjalide koguga](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) et oma teadmisi generatiivsest tehisintellektist edasi arendada!

Liigu edasi teise õppetunni juurde, kus vaatame, kuidas [eri tüüpi LLM-e uurida ja võrrelda](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->