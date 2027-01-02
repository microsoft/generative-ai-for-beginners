# Neuroninių tinklų sistemos

Kaip jau sužinojome, kad galėtume efektyviai mokyti neuroninius tinklus, turime atlikti du dalykus:

* Atlikti operacijas su tensorais, pavyzdžiui, juos dauginti, sudėti ir skaičiuoti tokias funkcijas kaip sigmoidė ar softmax
* Apskaičiuoti visų išraiškų gradientus, kad galėtume optimizuoti gradientinio nusileidimo metodu



Nors `numpy` biblioteka gali atlikti pirmąją dalį, mums reikia tam tikro mechanizmo gradientams apskaičiuoti. Ankstesniame skyriuje sukurtoje sistemoje visas išvestinių funkcijas turėjome programuoti rankiniu būdu, naudodami `backward` metodą, kuris atlieka atgalinį sklidimą. Idealiu atveju sistema turėtų suteikti galimybę apskaičiuoti gradientus *bet kurios išraiškos* kurią galime apibrėžti.

Kitas svarbus dalykas – galimybė atlikti skaičiavimus GPU ar kituose specializuotuose skaičiavimo įrenginiuose, pavyzdžiui, TPU. Giliųjų neuroninių tinklų mokymui reikia *daug* skaičiavimų, todėl labai svarbu juos lygiagrečiai atlikti GPU.

> ✅ Sąvoka „lygiagretinti“ reiškia paskirstyti skaičiavimus keliems įrenginiams.

Šiuo metu dvi populiariausios neuroninių tinklų sistemos yra TensorFlow ir PyTorch. Abi suteikia žemo lygio API, skirtą operacijoms su tensorais atlikti tiek CPU, tiek GPU. Be žemo lygio API, taip pat yra aukštesnio lygio API, atitinkamai vadinamos Keras ir PyTorch Lightning.

Žemo lygio API | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
Aukšto lygio API| Keras| Pytorch

**Žemo lygio API** abiejose sistemose leidžia kurti vadinamuosius **skaičiavimo grafus**. Šis grafas apibrėžia, kaip apskaičiuoti išvestį (paprastai nuostolio funkciją) naudojant nurodytus įvesties parametrus; jei GPU prieinamas, skaičiavimus galima atlikti jame. Yra funkcijų, kurios diferencijuoja šį skaičiavimo grafą ir apskaičiuoja gradientus; juos galima naudoti modelio parametrams optimizuoti.

**Aukšto lygio API** neuroninius tinklus iš esmės laiko **sluoksnių seka**, ir gerokai palengvina daugelio neuroninių tinklų kūrimą. Norint išmokyti modelį, paprastai reikia paruošti duomenis ir tada iškviesti `fit` funkciją, kuri tai atliktų.

Aukšto lygio API leidžia labai greitai kurti tipinius neuroninius tinklus, nesirūpinant daugybe smulkmenų. Tuo pat metu žemo lygio API suteikia daug daugiau mokymo proceso kontrolės, todėl jos plačiai naudojamos moksliniuose tyrimuose, kai dirbama su naujomis neuroninių tinklų architektūromis.

Taip pat svarbu suprasti, kad abi API galima naudoti kartu. Pavyzdžiui, galite sukurti savo tinklo sluoksnių architektūrą naudodami žemo lygio API, o tada panaudoti ją didesniame tinkle, sukurtame ir išmokytame naudojant aukšto lygio API. Arba galite apibrėžti tinklą kaip sluoksnių seką naudodami aukšto lygio API, o tada optimizavimui pasitelkti savo žemo lygio mokymo ciklą. Abi API naudoja tas pačias pagrindines sąvokas ir yra sukurtos taip, kad gerai veiktų kartu.

## Mokymasis

Šiame kurse daugumą medžiagos pateikiame ir apie PyTorch, ir apie TensorFlow. Galite pasirinkti jums tinkamesnę sistemą ir peržiūrėti tik atitinkamus užrašus. Jei nežinote, kurią sistemą pasirinkti, paskaitykite internete pateikiamas diskusijas apie **PyTorch ir TensorFlow palyginimą**. Taip pat galite išbandyti abi sistemas, kad geriau jas suprastumėte.

Kur įmanoma, paprastumo dėlei naudosime aukšto lygio API. Tačiau manome, kad svarbu suprasti, kaip neuroniniai tinklai veikia nuo pagrindų, todėl iš pradžių dirbsime su žemo lygio API ir tensorais. Vis dėlto, jei norite greitai pradėti ir nenorite daug laiko skirti šioms detalėms mokytis, galite šias dalis praleisti ir pereiti tiesiai prie užrašų, kuriuose naudojama aukšto lygio API.

## ✍️ Pratimai: sistemos

Mokykitės toliau naudodami šiuos užrašus:

Žemo lygio API | TensorFlow+Keras užrašai | PyTorch
--------------|-------------------------------------|--------------------------------
Aukšto lygio API| Keras | *PyTorch Lightning*

Įvaldę šias sistemas, prisiminkime persimokymo sąvoką.

# Persimokymas

Persimokymas yra itin svarbi mašininio mokymosi sąvoka, todėl labai svarbu ją gerai suprasti!

Apsvarstykime šią problemą: apytiksliai aprašyti 5 taškus (pavaizduotus `x` toliau pateiktuose grafikuose):

!tiesinis | persimokymas
-------------------------|--------------------------
**Tiesinis modelis, 2 parametrai** | **Netiesinis modelis, 7 parametrai**
Mokymo paklaida = 5.3 | Mokymo paklaida = 0
Validavimo paklaida = 5.1 | Validavimo paklaida = 20

* Kairėje matome gerą aproksimaciją tiesia linija. Kadangi parametrų skaičius tinkamas, modelis teisingai perpranta taškų pasiskirstymą.
* Dešinėje modelis yra pernelyg sudėtingas. Kadangi turime tik 5 taškus, o modelis turi 7 parametrus, jis gali prisitaikyti taip, kad eitų per visus taškus, ir dėl to mokymo paklaida tampa lygi 0. Tačiau tai neleidžia modeliui perprasti tikrosios duomenų struktūros, todėl validavimo paklaida yra labai didelė.

Labai svarbu rasti tinkamą pusiausvyrą tarp modelio sudėtingumo ((parametrų skaičiaus)) ir mokymo pavyzdžių skaičiaus.

## Kodėl įvyksta persimokymas

  * Nepakanka mokymo duomenų
  * Pernelyg sudėtingas modelis
  * Per daug triukšmo įvesties duomenyse

## Kaip aptikti persimokymą

Kaip matyti iš pirmiau pateikto grafiko, persimokymą galima atpažinti iš labai mažos mokymo paklaidos ir didelės validavimo paklaidos. Paprastai mokymo metu matysime, kad tiek mokymo, tiek validavimo paklaidos iš pradžių mažėja, tačiau tam tikru momentu validavimo paklaida gali nustoti mažėti ir pradėti didėti. Tai bus persimokymo požymis ir ženklas, kad tikriausiai turėtume tuo metu sustabdyti mokymą ((arba bent jau išsaugoti modelio momentinę kopiją)).

persimokymas

## Kaip išvengti persimokymo

Jei matote, kad vyksta persimokymas, galite atlikti vieną iš šių veiksmų:

 * Padidinti mokymo duomenų kiekį
 * Sumažinti modelio sudėtingumą
 * Taikyti kokį nors reguliavimo metodą, pavyzdžiui, Dropout, kurį aptarsime vėliau.

## Persimokymas ir šališkumo bei dispersijos kompromisas

Persimokymas iš tiesų yra bendresnės statistikos problemos, vadinamos šališkumo ir dispersijos kompromisu, atvejis. Jei apsvarstysime galimus mūsų modelio paklaidų šaltinius, pamatysime dviejų tipų paklaidas:

* **Šališkumo paklaidos** atsiranda, kai mūsų algoritmas nesugeba tinkamai užfiksuoti ryšio mokymo duomenyse. Taip gali nutikti dėl to, kad mūsų modelis nėra pakankamai galingas (**nepakankamas pritaikymas**).
* **Dispersijos paklaidos**, atsiranda, kai modelis aproksimuoja įvesties duomenų triukšmą, o ne prasmingą ryšį (**persimokymas**).

Mokymo metu šališkumo paklaida mažėja (modeliui mokantis aproksimuoti duomenis), o dispersijos paklaida didėja. Svarbu sustabdyti mokymą – arba rankiniu būdu (pastebėjus persimokymą) arba automatiškai (įvedant reguliavimą) – kad būtų išvengta persimokymo.

## Išvada

Šioje pamokoje sužinojote apie dviejų populiariausių dirbtinio intelekto sistemų – TensorFlow ir PyTorch – skirtingų API skirtumus. Be to, susipažinote su labai svarbia tema – persimokymu.

## 🚀 Iššūkis

Pridedamuose užrašuose apačioje rasite „užduotis“; atlikite jas, pereidami užrašus.

## Kartojimas ir savarankiškas mokymasis

Pasidomėkite šiomis temomis:

- TensorFlow
- PyTorch
- Persimokymas

Užduokite sau šiuos klausimus:

- Kuo skiriasi TensorFlow ir PyTorch?
- Kuo skiriasi persimokymas ir nepakankamas pritaikymas?

## Užduotis

Šiame praktiniame darbe turite išspręsti dvi klasifikavimo problemas, naudodami vieno ir kelių sluoksnių visiškai sujungtus tinklus su PyTorch arba TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->