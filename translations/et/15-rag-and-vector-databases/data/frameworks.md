# Närvivõrkude raamistikud

Nagu oleme juba õppinud, peame närvivõrkude tõhusaks treenimiseks tegema kahte asja:

* Teisendama tensoreid, näiteks korrutama ja liitma ning arvutama funktsioone, nagu sigmoid või softmax
* Arvutama kõigi avaldiste gradiendid, et teha gradientlaskumisega optimeerimist



Kuigi `numpy` teek suudab teha esimese osa, vajame gradientide arvutamiseks mingit mehhanismi. Eelmises jaotises loodud raamistikus pidime kõik tuletisfunktsioonid käsitsi programmeerima meetodisse `backward` meetod, mis teeb tagasilevi. Ideaalis peaks raamistik võimaldama arvutada gradienti *suvalise avaldise* jaoks, mida saame defineerida.

Teine oluline asi on arvutuste tegemine GPU-l või mõnel muul spetsiaalsel arvutusüksusel, näiteks TPU-l. Sügavate närvivõrkude treenimine nõuab *palju* arvutusi ning nende arvutuste paralleelimine GPU-del on väga oluline.

> ✅ Mõiste „paralleelima” tähendab arvutuste jaotamist mitme seadme vahel.

Praegu on kaks kõige populaarsemat närvivõrkude raamistikku TensorFlow ja PyTorch. Mõlemad pakuvad madala taseme API-t tensoritega töötamiseks nii protsessoril kui ka GPU-l. Madala taseme API kõrval on olemas ka kõrgema taseme API, mida nimetatakse vastavalt Keras ja PyTorch Lightning.

Madala taseme API | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
Kõrge taseme API| Keras| Pytorch

**Madala taseme API-d** mõlemas raamistikus võimaldavad luua niinimetatud **arvutusgraafe**. See graaf määratleb, kuidas arvutada väljundit (tavaliselt kadufunktsiooni) etteantud sisendparameetrite korral, ning selle saab arvutamiseks GPU-le saata, kui see on saadaval. Arvutusgraafi tuletamiseks ja gradientide arvutamiseks on olemas funktsioonid, mida saab seejärel kasutada mudeli parameetrite optimeerimiseks.

**Kõrge taseme API-d** käsitlevad närvivõrke üsna lihtsalt kui **kihtide jada**, ning muudavad enamiku närvivõrkude koostamise palju lihtsamaks. Mudeli treenimiseks tuleb tavaliselt andmed ette valmistada ja seejärel kutsuda välja `fit` funktsioon, mis teeb töö ära.

Kõrge taseme API võimaldab tüüpilisi närvivõrke väga kiiresti luua, muretsemata paljude üksikasjade pärast. Samal ajal pakub madala taseme API treeninguprotsessi üle palju rohkem kontrolli, mistõttu kasutatakse seda sageli teadustöös, kui tegeletakse uute närvivõrguarhitektuuridega.

Samuti on oluline mõista, et mõlemat API-t saab koos kasutada. Näiteks saab madala taseme API abil arendada oma võrgukihi arhitektuuri ning seejärel kasutada seda kõrge taseme API-ga loodud ja treenitud suuremas võrgus. Või saab võrgu määratleda kõrge taseme API abil kihtide jadana ning seejärel kasutada optimeerimiseks oma madala taseme treeningutsüklit. Mõlemad API-d kasutavad samu põhilisi aluskontseptsioone ning on loodud nii, et need töötaksid hästi koos.

## Õppimine

Sellel kursusel pakume suurema osa sisust nii PyTorchi kui ka TensorFlow jaoks. Saate valida endale sobiva raamistiku ja läbida ainult sellele vastavad märkmikud. Kui te pole kindel, millist raamistikku valida, lugege internetist arutelusid teemal **PyTorch vs. TensorFlow**. Parema ülevaate saamiseks võite tutvuda ka mõlema raamistikuga.

Võimaluse korral kasutame lihtsuse huvides kõrge taseme API-sid. Peame aga oluliseks mõista, kuidas närvivõrgud algusest peale töötavad, seetõttu alustame madala taseme API ja tensoritega. Kui soovite aga kiiresti alustada ega taha kulutada palju aega nende üksikasjade õppimisele, võite need vahele jätta ja minna otse kõrge taseme API märkmike juurde.

## ✍️ Harjutused: raamistikud

Jätkake õppimist järgmistes märkmikes:

Madala taseme API | TensorFlow+Keras märkmik | PyTorch
--------------|-------------------------------------|--------------------------------
Kõrge taseme API| Keras | *PyTorch Lightning*

Pärast raamistike tundmaõppimist tuletame meelde üleõppimise mõiste.

# Üleõppimine

Üleõppimine on masinõppes äärmiselt oluline mõiste ning selle õige mõistmine on väga tähtis!

Vaatleme järgmist ülesannet: lähendada 5 punkti (mis on esitatud kujul `x` allolevatel graafikutel):

!lineaarne | üleõppinud
-------------------------|--------------------------
**Lineaarne mudel, 2 parameetrit** | **Mittelineaarne mudel, 7 parameetrit**
Treeninguviga = 5,3 | Treeninguviga = 0
Valideerimisviga = 5,1 | Valideerimisviga = 20

* Vasakul näeme head sirgjoonelist lähendust. Kuna parameetrite arv on sobiv, tabab mudel punktide jaotuse olemuse õigesti.
* Paremal on mudel liiga võimas. Kuna meil on ainult 5 punkti ja mudelil 7 parameetrit, saab see kohanduda nii, et läbib kõiki punkte, mistõttu treeninguviga on 0. See aga takistab mudelil andmete taga peituvat õiget mustrit mõistmast, mistõttu on valideerimisviga väga suur.

Väga oluline on leida õige tasakaal mudeli keerukuse (parameetrite arvu) ja treeningnäidete arvu vahel.

## Miks üleõppimine tekib

  * Treeningandmeid pole piisavalt
  * Mudel on liiga võimas
  * Sisendandmetes on liiga palju müra

## Kuidas üleõppimist tuvastada

Nagu ülaltoodud graafikult näha, saab üleõppimist tuvastada väga väikese treeninguvea ja suure valideerimisvea järgi. Tavaliselt hakkavad treeningu ajal nii treeningu- kui ka valideerimisviga vähenema, kuid mingil hetkel võib valideerimisviga vähenemise lõpetada ja uuesti suurenema hakata. See viitab üleõppimisele ning annab märku, et tõenäoliselt peaksime treeningu selles punktis peatama (või vähemalt tegema mudelist hetktõmmise).

üleõppimise

## Kuidas üleõppimist vältida

Kui märkate üleõppimist, saate teha üht järgmistest:

 * Suurendage treeningandmete hulka
 * Vähendage mudeli keerukust
 * Kasutage mõnda regulariseerimistehnikat, näiteks Dropout’i, mida käsitleme hiljem.

## Üleõppimine ja nihe-variatsioon kompromiss

Üleõppimine on tegelikult üldisema statistikaülesande üks juhtum, mida nimetatakse nihke-variatsiooni kompromissiks. Kui vaatleme oma mudeli võimalikke veaallikaid, näeme kahte tüüpi vigu:

* **Nihkevead** tekivad siis, kui meie algoritm ei suuda treeningandmete seost õigesti tabada. Selle põhjuseks võib olla, et meie mudel pole piisavalt võimas (**alatreenimine**).
* **Variatsioonivead**, tekivad siis, kui mudel lähendab sisendandmete müra tähendusliku seose asemel (**üleõppimine**).

Treenimise ajal nihkeviga väheneb (kui mudel õpib andmeid lähendama), variatsiooniviga aga suureneb. Oluline on treenimine peatada — kas käsitsi (kui tuvastame üleõppimise) või automaatselt (regulariseerimise kasutuselevõtuga) — et vältida üleõppimist.

## Kokkuvõte

Selles õppetükis õppisite tundma kahe populaarseima tehisintellekti raamistiku, TensorFlow ja PyTorchi, erinevate API-de erinevusi. Lisaks õppisite väga olulist teemat: üleõppimist.

## 🚀 Väljakutse

Kaasasolevate märkmike lõpust leiate ülesanded; töötage märkmikud läbi ja lahendage ülesanded.

## Kordamine ja iseseisev õppimine

Uurige järgmisi teemasid:

- TensorFlow
- PyTorch
- Üleõppimine

Esitage endale järgmised küsimused:

- Mis vahe on TensorFlow’l ja PyTorchil?
- Mis vahe on üleõppimisel ja alatreenimisel?

## Ülesanne

Selles laboris tuleb teil lahendada kaks klassifitseerimisülesannet, kasutades PyTorchi või TensorFlow’ga ühe- ja mitmekihilisi täisühendusega võrke.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->