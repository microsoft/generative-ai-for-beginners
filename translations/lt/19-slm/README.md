# Įvadas į mažuosius kalbos modelius generatyvinio DI pradedantiesiems
Generatyvinis DI – įdomi dirbtinio intelekto sritis, kurioje kuriamos sistemos, gebančios generuoti naują turinį. Tai gali būti tekstai, vaizdai, muzika ar net ištisos virtualios aplinkos. Viena įdomiausių generatyvinio DI taikymo sričių – kalbos modeliai.

## Kas yra mažieji kalbos modeliai?

Mažasis kalbos modelis (SLM) yra sumažinta didžiojo kalbos modelio versija (LLM), kurioje naudojama daug LLM architektūros principų ir metodų, tačiau skaičiavimo išteklių poreikis yra gerokai mažesnis. 

SLM yra kalbos modelių pogrupis, skirtas žmogaus kalbai artimam tekstui generuoti. Skirtingai nuo didesnių analogų, pavyzdžiui, GPT-4, SLM yra kompaktiškesni ir efektyvesni, todėl puikiai tinka programoms, kuriose skaičiavimo ištekliai riboti. Nors jie mažesni, vis tiek gali atlikti įvairias užduotis. Paprastai SLM kuriami suspaudžiant LLM arba iš jų išgaunant žinias, siekiant išsaugoti didelę dalį pradinio modelio funkcionalumo ir kalbinių gebėjimų. Sumažinus modelio dydį, sumažėja jo bendras sudėtingumas, todėl SLM efektyviau naudoja atmintį ir skaičiavimo išteklius. Net ir optimizuoti SLM vis dar gali atlikti daugybę natūraliosios kalbos apdorojimo (NLP) užduočių:

- Teksto generavimas: nuoseklių ir kontekstui tinkamų sakinių ar pastraipų kūrimas.
- Teksto užbaigimas: sakinių tęsinio numatymas pagal pateiktą raginimą.
- Vertimas: teksto vertimas iš vienos kalbos į kitą.
- Apibendrinimas: ilgų tekstų sutrumpinimas iki trumpesnių, lengviau suprantamų santraukų.

Nors, palyginti su didesniais modeliais, gali tekti paaukoti dalį našumo ar supratimo gylio. 

## Kaip veikia mažieji kalbos modeliai?
SLM mokomi naudojant didžiulius kiekius tekstinių duomenų. Mokymo metu jie išmoksta kalbos dėsningumų ir struktūrų, todėl gali generuoti gramatiškai taisyklingą ir kontekstui tinkamą tekstą. Mokymo procesą sudaro:

- Duomenų rinkimas: didelių tekstinių duomenų rinkinių kaupimas iš įvairių šaltinių.
- Išankstinis apdorojimas: duomenų valymas ir tvarkymas, kad jie būtų tinkami mokymui.
- Mokymas: mašininio mokymosi algoritmų naudojimas, kad modelis išmoktų suprasti ir generuoti tekstą.
- Tikslinimas: modelio koregavimas, siekiant pagerinti jo konkrečių užduočių atlikimą.

SLM kūrimą skatina didėjantis poreikis modeliams, kuriuos būtų galima naudoti ribotų išteklių aplinkose, pavyzdžiui, mobiliuosiuose įrenginiuose ar paribio skaičiavimo platformose, kur viso dydžio LLM gali būti nepraktiški dėl didelių išteklių poreikių. Sutelkdami dėmesį į efektyvumą, SLM suderina našumą ir prieinamumą, todėl juos galima plačiau taikyti įvairiose srityse.

![slm](../../../translated_images/lt/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Mokymosi tikslai

Šioje pamokoje supažindinsime su SLM sąvoka ir, pasitelkę Microsoft Phi-3, nagrinėsime įvairius tekstinio turinio, regos ir MoE scenarijus.

Baigę šią pamoką turėtumėte gebėti atsakyti į šiuos klausimus:

- Kas yra SLM?
- Kuo skiriasi SLM ir LLM?
- Kas yra Microsoft Phi-3/3.5 šeima?
- Kaip atlikti išvadas naudojant Microsoft Phi-3/3.5 šeimą?

Pasiruošę? Pradėkime. Toliau pateikti Phi-3/3.5 palyginimai išlieka šios pamokos
mokymosi tikslais. Įrankis [Foundry Local teksto diagnostika](#foundry-local-text-diagnostic)
tikrina atskirą talpykloje esantį Phi modelį; jis neatlieka regos ar
mišriųjų ekspertų užduočių.

## Didžiųjų kalbos modelių (LLM) ir mažųjų kalbos modelių (SLM)

skirtumai

## Mažųjų kalbos modelių taikymas

SLM galima taikyti įvairiose srityse, įskaitant:

- Pokalbių robotai: pagalbos klientams teikimas ir bendravimas su naudotojais pokalbio forma.
- Turinio kūrimas: pagalba rašytojams generuojant idėjas ar net rengiant ištisus straipsnius.
- Švietimas: pagalba mokiniams atliekant rašymo užduotis ar mokantis naujų kalbų.
- Prieinamumas: įrankių kūrimas žmonėms su negalia, pavyzdžiui, teksto vertimo į kalbą sistemų.

**Dydis**
  
Vienas pagrindinių LLM ir SLM skirtumų yra modelių dydis. LLM, pavyzdžiui, ChatGPT (GPT-4), gali turėti apytikriai 1,76 trilijono parametrų, o atvirojo kodo SLM, tokie kaip Mistral 7B, sukurti naudojant gerokai mažiau parametrų – maždaug 7 milijardus. Šį skirtumą daugiausia lemia modelių architektūros ir mokymo procesų skirtumai. Pavyzdžiui, ChatGPT naudoja savidėmesio mechanizmą koduotuvo ir dekoderio struktūroje, o Mistral 7B taiko slankiojo lango dėmesio mechanizmą, kuris leidžia efektyviau mokyti tik dekoderį turintį modelį. Šie architektūros skirtumai daro didelę įtaką modelių sudėtingumui ir našumui.

**Supratimas**

SLM paprastai optimizuojami konkrečių sričių užduotims atlikti, todėl yra labai specializuoti, tačiau jų gebėjimas plačiai suprasti kontekstą įvairiose žinių srityse gali būti ribotas. O LLM siekia visapusiškiau imituoti žmogaus intelektą. Išmokyti naudojant didžiulius ir įvairius duomenų rinkinius, LLM skirti gerai veikti įvairiose srityse, todėl yra universalesni ir lengviau pritaikomi. Todėl LLM geriau tinka įvairesnėms paskesnėms užduotims, tokioms kaip natūraliosios kalbos apdorojimas ir programavimas.

**Skaičiavimas**

LLM mokymas ir diegimas reikalauja daug išteklių, dažnai būtina didelė skaičiavimo infrastruktūra, įskaitant didelius GPU klasterius. Pavyzdžiui, norint mokyti tokį modelį kaip ChatGPT nuo pradžių, gali prireikti tūkstančių GPU ilgą laiką. SLM, turintys mažiau parametrų, skaičiavimo išteklių požiūriu yra prieinamesni. Tokius modelius kaip Mistral 7B galima mokyti ir vykdyti vietiniuose kompiuteriuose su vidutinio pajėgumo GPU, nors mokymas vis tiek trunka kelias valandas ir naudoja kelis GPU.

**Šališkumas**

Šališkumas yra žinoma LLM problema, kurią daugiausia lemia mokymo duomenų pobūdis. Šie modeliai dažnai naudoja neapdorotus, viešai internete prieinamus duomenis, kuriuose kai kurios grupės gali būti nepakankamai atstovaujamos ar vaizduojamos klaidingai, gali būti neteisingai pažymėtų duomenų arba kalbinio šališkumo, susijusio su tarmėmis, geografiniais skirtumais ir gramatikos taisyklėmis. Be to, sudėtinga LLM architektūra gali netyčia sustiprinti šališkumą, kuris gali likti nepastebėtas, jei modelis kruopščiai nenutikslinamas. Kita vertus, SLM mokomi naudojant labiau apribotus, konkrečiai sričiai skirtus duomenų rinkinius, todėl iš prigimties yra mažiau linkę į tokį šališkumą, nors nuo jo nėra apsaugoti.

**Išvadų atlikimas**

Dėl mažesnio dydžio SLM pasižymi dideliu išvadų atlikimo spartos pranašumu: jie gali efektyviai generuoti rezultatus vietinėje aparatinėje įrangoje, nereikalaudami didelio masto lygiagrečiojo apdorojimo. O LLM dėl savo dydžio ir sudėtingumo dažnai reikia didelių lygiagrečiųjų skaičiavimo išteklių, kad išvados būtų atliekamos priimtinu greičiu. Vienu metu veikiant keliems naudotojams, LLM atsakymai dar labiau sulėtėja, ypač kai modeliai diegiami dideliu mastu.

Apibendrinant, nors LLM ir SLM remiasi tais pačiais mašininio mokymosi pagrindais, jie gerokai skiriasi modelio dydžiu, išteklių poreikiais, konteksto supratimu, polinkiu į šališkumą ir išvadų atlikimo sparta. Šie skirtumai lemia jų tinkamumą skirtingiems naudojimo atvejams: LLM yra universalesni, bet reikalauja daug išteklių, o SLM efektyviau pritaikomi konkrečioms sritims ir reikalauja mažiau skaičiavimo išteklių.

***Pastaba. Šioje pamokoje SLM pristatysime naudodami Microsoft Phi-3 / 3.5 kaip pavyzdį.***

## Pristatome Phi-3 / Phi-3.5 šeimą

Phi-3 / 3.5 šeima daugiausia skirta teksto, regos ir agentų (MoE) taikymo scenarijams:

### Phi-3 / 3.5 Instruct

Daugiausia skirta teksto generavimui, pokalbio užbaigimui, turinio informacijos išgavimui ir kt.

**Phi-3-mini**

3,8 mlrd. parametrų kalbos modelis buvo siūlomas Microsoft Foundry ir platinamas per Hugging Face bei Ollama. Microsoft teikiamas pasiūlymas dabar nutrauktas; atsisiunčiamus svorius ir vietines vykdymo aplinkas reikia tikrinti atskirai. Pagrindiniuose etalonuose Phi-3 modeliai gerokai lenkia tokio paties ir didesnio dydžio kalbos modelius (žr. toliau pateiktus etalonų rezultatus; didesni skaičiai yra geresni). Phi-3-mini lenkia dvigubai didesnius modelius, o Phi-3-small ir Phi-3-medium lenkia didesnius modelius, įskaitant GPT-3.5.

**Phi-3-small ir medium**

Turėdamas vos 7 mlrd. parametrų, Phi-3-small įvairiuose kalbos, samprotavimo, programavimo ir matematikos etalonuose lenkia GPT-3.5T.

14 mlrd. parametrų Phi-3-medium tęsia šią tendenciją ir lenkia Gemini 1.0 Pro.

**Phi-3.5-mini**

Jį galima laikyti Phi-3-mini patobulinimu. Nors parametrų skaičius nepakito, modelis geriau palaiko kelias kalbas (palaiko daugiau nei 20 kalbų: arabų, kinų, čekų, danų, olandų, anglų, suomių, prancūzų, vokiečių, hebrajų, vengrų, italų, japonų, korėjiečių, norvegų, lenkų, portugalų, rusų, ispanų, švedų, tajų, turkų, ukrainiečių) ​​ir geriau apdoroja ilgą kontekstą.

3,8 mlrd. parametrų Phi-3.5-mini lenkia tokio pat dydžio kalbos modelius ir prilygsta dvigubai didesniems modeliams.

### Phi-3 / 3.5 Vision

Phi-3/3.5 Instruct modelį galima laikyti Phi gebėjimu suprasti, o Vision suteikia Phi akis, kuriomis jis gali pažinti pasaulį.


**Phi-3-Vision**

Vos 4,2 mlrd. parametrų turintis Phi-3-vision tęsia šią tendenciją ir bendrojo vaizdinio samprotavimo, OCR, lentelių bei diagramų supratimo užduotyse lenkia didesnius modelius, pavyzdžiui, Claude-3 Haiku ir Gemini 1.0 Pro V.


**Phi-3.5-Vision**

Phi-3.5-Vision taip pat yra Phi-3-Vision patobulinimas, papildytas kelių vaizdų palaikymu. Galima sakyti, kad patobulėjo rega: modelis gali ne tik matyti paveikslėlius, bet ir vaizdo įrašus.

OCR, lentelių ir diagramų supratimo užduotyse Phi-3.5-vision lenkia didesnius modelius, pavyzdžiui, Claude-3.5 Sonnet ir Gemini 1.5 Flash, o bendrojo vaizdinio žinojimo ir samprotavimo užduotyse jiems prilygsta. Palaikoma kelių kadrų įvestis, t. y. galima samprotauti remiantis keliais įvesties vaizdais


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** leidžia iš anksto apmokyti modelius naudojant gerokai mažiau skaičiavimo išteklių, todėl su tokiu pačiu išteklių biudžetu kaip tankiojo modelio atveju galima smarkiai padidinti modelį arba duomenų rinkinį. Visų pirma, MoE modelis turėtų pasiekti tokią pačią kokybę kaip atitinkamas tankusis modelis, tačiau išankstinio mokymo metu tai padaryti gerokai greičiau.

Phi-3.5-MoE sudaro 16 ekspertų modulių po 3,8 mlrd. parametrų. Vos 6,6 mlrd. aktyvių parametrų turintis Phi-3.5-MoE pasiekia panašų samprotavimo, kalbos supratimo ir matematikos lygį kaip gerokai didesni modeliai

Galime naudoti Phi-3/3.5 šeimos modelį pagal skirtingus scenarijus. Skirtingai nei LLM, Phi-3/3.5-mini arba Phi-3/3.5-Vision galima diegti paribio įrenginiuose.


## Kaip naudoti Phi-3/3.5 šeimos modelius

Tikimės naudoti Phi-3/3.5 įvairiuose scenarijuose. Toliau naudosime Phi-3/3.5 skirtinguose scenarijuose.

![phi3](../../../translated_images/lt/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Išvadų atlikimas naudojant debesijos API

**Microsoft Foundry modeliai**

> **Pastaba:** GitHub Models veikla nutraukta 2026 m. liepos pabaigoje. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) yra tiesioginis pakaitalas.

> **Gyvavimo ciklo kliūtis (patikrinta 2026 m. gruodžio 11 d.):** Phi-3/3.5 prieglobos pasiūlymai Microsoft Foundry platformoje nutraukti. Prieglobos Phi-4 įpėdinių teikimas nutraukiamas **2027 m. sausio 17 d.**, todėl jie neatitinka kurso **2027 m. birželio 11 d.** peržiūros galutinio termino. Nenumatykite jų kaip šešių mėnesių pakaitalų. Žr. [teikėjo gyvavimo ciklo peržiūrą](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Toliau pateikti palyginimai rodo pirminius mokomuosius scenarijus, o ne dabartinę
diegimo rekomendaciją. Atsisiunčiamiems svoriams, vietinėms vykdymo aplinkoms ir trečiųjų šalių
prieglobai taikomos atskiros licencijos ir palaikymo nuostatos; nė viena iš jų nėra sertifikuota pagal
Microsoft teikiamo pasiūlymo nutraukimo datą.

- Demonstracija: Phi-3-mini ir Phi-3.5-mini poveikio palyginimas kinų kalbos scenarijuose

![phi3](../../../translated_images/lt/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/lt/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Debesijos tekstiniai, regos ir MoE pratimai lieka neprieinami, kol nepatvirtintas palaikomas Phi
prieglobos būdas, tinkamas reikiamam mokymosi laikotarpiui. Tik tekstą apdorojantis modelis
negali pakeisti regos modelio, o tankiojo modelio išvadų atlikimas neparodo
MoE. Šioje [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
pateikiama įgyvendinimo konteksto informacija, tačiau jos pavyzdžiams taip pat būtina atlikti pirmiau nurodytus gyvavimo ciklo
ir galimybių patikrinimus.


**NVIDIA NIM**

Be debesijos Microsoft Foundry Models katalogo, taip pat galite naudoti [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) susijusiems kreipiniams atlikti. Apsilankykite NVIDIA NIM ir atlikite Phi-3/3.5 šeimos API kreipinius. NVIDIA NIM (NVIDIA Inference Microservices) yra spartinamosios išvadų atlikimo mikropaslaugos, skirtos padėti kūrėjams efektyviai diegti DI modelius įvairiose aplinkose, įskaitant debesis, duomenų centrus ir darbo stotis.

Štai kelios pagrindinės NVIDIA NIM funkcijos:

- **Lengvas diegimas:** NIM leidžia įdiegti DI modelius viena komanda, todėl juos paprasta integruoti į esamas darbo eigas.
- **Optimizuotas našumas:** NIM naudoja iš anksto optimizuotus NVIDIA išvadų variklius, tokius kaip TensorRT ir TensorRT-LLM, kad užtikrintų mažą delsą ir didelį pralaidumą.
- **Mastelio keitimas:** NIM palaiko automatinį mastelio keitimą sistemoje Kubernetes, todėl gali veiksmingai apdoroti kintančias apkrovas.
- **Saugumas ir kontrolė:** Organizacijos gali kontroliuoti savo duomenis ir programas, pačios talpindamos NIM mikropaslaugas savo valdomoje infrastruktūroje.
- **Standartinės API:** NIM teikia pramonės standartus atitinkančias API, todėl lengva kurti ir integruoti DI programas, pvz., pokalbių robotus, DI asistentus ir kt.

NIM yra NVIDIA AI Enterprise dalis. Šio sprendimo tikslas – supaprastinti DI modelių diegimą ir eksploatavimą bei užtikrinti, kad jie efektyviai veiktų NVIDIA GPU.

- Demonstracija: Phi-3.5-Vision-API iškvietimas naudojant NVIDIA NIM  [[Spustelėkite šią nuorodą](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Phi-3 vykdymas/3.5 lokaliai
Išvadų generavimas Phi-3 ar bet kurio kito kalbos modelio, pvz., GPT-3, atveju – tai atsakymų ar prognozių generavimo procesas pagal gautą įvestį. Pateikus Phi-3 raginimą arba klausimą, modelis, analizuodamas mokymo duomenyse išmoktus šablonus ir sąryšius, pasitelkia išmokytą neuroninį tinklą, kad nustatytų tikėtiniausią ir tinkamiausią atsakymą.

**Hugging Face Transformer**
Hugging Face Transformers – tai galinga biblioteka, skirta natūraliosios kalbos apdorojimui (NLP) ir kitoms mašininio mokymosi užduotims. Štai keli svarbiausi dalykai apie ją:

1. **Iš anksto parengti modeliai**: Joje pateikiama tūkstančiai iš anksto parengtų modelių, kuriuos galima naudoti įvairioms užduotims, pvz., tekstų klasifikavimui, vardinių esybių atpažinimui, klausimų atsakymui, apibendrinimui, vertimui ir teksto generavimui.

2. **Suderinamumas su sistemomis**: Biblioteka palaiko kelias giluminio mokymosi sistemas, įskaitant PyTorch, TensorFlow ir JAX. Taip modelį galima apmokyti vienoje sistemoje, o naudoti kitoje.

3. **Daugiarūšės galimybės**: Be NLP, Hugging Face Transformers taip pat palaiko kompiuterinės regos užduotis (pvz., vaizdų klasifikavimą ir objektų aptikimą) ir garso apdorojimą (pvz., kalbos atpažinimą ir garso klasifikavimą).

4. **Lengva naudoti**: Bibliotekoje yra API ir įrankių, leidžiančių lengvai atsisiųsti ir tikslinti modelius, todėl ja gali naudotis ir pradedantieji, ir ekspertai.

5. **Bendruomenė ir ištekliai**: Hugging Face turi aktyvią bendruomenę, išsamią dokumentaciją, mokymo priemones ir vadovus, kurie padeda naudotojams pradėti darbą ir kuo geriau išnaudoti biblioteką.
[oficialią dokumentaciją](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) arba jų [„GitHub“ saugyklą](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Tai dažniausiai naudojamas metodas, tačiau jam taip pat reikalingas GPU spartinimas. Juk tokiems scenarijams kaip Vision ir MoE reikia daug skaičiavimų, todėl CPU jie veiks labai lėtai, jei modeliai nebus kvantuoti.


- Demonstracija: Phi-3.5-Instruct iškvietimas naudojant Transformer [Spustelėkite šią nuorodą](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstracija: Phi-3.5-Vision iškvietimas naudojant Transformer [Spustelėkite šią nuorodą](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstracija: Phi-3.5-MoE iškvietimas naudojant Transformer [Spustelėkite šią nuorodą](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) yra platforma, sukurta tam, kad būtų lengviau vykdyti didelius kalbos modelius (LLM) lokaliai jūsų kompiuteryje. Ji palaiko įvairius modelius, pvz., Llama 3.1, Phi 3, Mistral ir Gemma 2. Platforma supaprastina procesą, sujungdama modelio svorius, konfigūraciją ir duomenis į vieną paketą, todėl naudotojams lengviau tinkinti ir kurti savo modelius. Ollama galima naudoti „macOS“, „Linux“ ir „Windows“ sistemose. Tai puikus įrankis, jei norite išbandyti ar diegti LLM nesinaudodami debesijos paslaugomis. Ollama yra tiesiausias būdas – tereikia įvykdyti šią komandą.


```bash

ollama run phi3.5

```

### Foundry Local teksto diagnostika

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) atlieka
išvadų generavimą jūsų aparatinėje įrangoje, nereikalaujant debesijos prenumeratos ar modelio API rakto.
Pradiniam diegimui, modelių ir vykdymo teikėjų atsisiuntimui reikalingas
tinklo ryšys ir pakankamai vietos diske. **Vykdymo teikėjas** yra
vykdymo aplinkos komponentas, kuris paleidžia modelį CPU, GPU arba NPU.

Ši pasirenkama diagnostika buvo patikrinta naudojant CLI versiją **0.14.0** ir talpykloje saugomą CPU
variantą **`Phi-4-mini-instruct-generic-cpu:5`**. Tiek CLI, tiek OpenAI SDK užklausos
grąžino tekstą. [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
ir [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
yra peržiūros versijos: jų dokumentacijoje leidžiama be įspėjimo atlikti nesuderinamus pakeitimus.
**Šešių mėnesių palaikymo laikotarpis nėra patvirtintas.** Laikykite tai dabartine teksto
diagnostika, o ne šios pamokos užbaigimu ar debesijos laboratorinių darbų pakaitalu.

Įdiekite vykdymo aplinką vadovaudamiesi [Foundry Local diegimo vadovu](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Toliau nurodytas komandas vykdykite savo kompiuteryje, o ne Codespaces ar kūrimo
konteineryje. CLI 0.14.0 versijoje patikrinkite esamą serverį ir pasirinktą modelį:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Jei serveris neveikia, paleiskite jį naudodami `foundry server start`. Jei pasirinktas
modelis nėra talpykloje, pirmiausia peržiūrėkite jo licenciją, atsisiuntimo dydį ir palaikomą
aparatinę įrangą. Atsisiuntimas yra atskira, aiškiai nurodoma operacija:

```shell
foundry model download phi-4-mini
```

Kai modelis bus talpykloje, išbandykite trumpą užklausą. Taip patikrinsite generavimą, o ne
modelio tikslumą ar palaikymo trukmę:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Toliau naudokite kurso Python aplinką, kurioje įdiegtas `openai` paketas.
Iš saugyklos šakninio katalogo paleiskite [Python diagnostiką](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Scenarijus nuskaito dabartinį serverio vietinio ciklinio ryšio adresą ir tikrąjį CLI pasirinktą
modelio ID. Jis neatsisiunčia modelio, nepaleidžia serverio ir nenaudoja debesijos
prisijungimo duomenų. Prievadas gali keistis kiekvieną kartą paleidus programą, todėl nekopijuokite seno adreso.
Jei pasirinkto modelio nėra talpykloje arba serveris dar neparuoštas, procesas sustabdomas ir pateikiamas
paaiškinimas.

Foundry Local naudoja `/v1/chat/completions` čia, o ne debesijos
`/openai/v1/responses` būdą. Vietos rezervavimo raktas reikalingas tik OpenAI
kliento sąsajai; tai nėra „Azure“ slaptasis raktas. Vien pakeitus galinį tašką negalima perkelti kurso Responses istorijos, įterpinių, vaizdų, debesijoje talpinamų agentų ar
tikslinimo pratimų. Šioje diagnostikoje nebuvo patikrinti vietinės regos, MoE ar įrankių vykdymo pratimai.
Šioje diagnostikoje nebuvo patikrinti vietinės regos, MoE ar įrankių vykdymo pratimai.
Šioje diagnostikoje nebuvo patikrinti vietinės regos, MoE ar įrankių vykdymo pratimai.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) yra įvairiose platformose veikiantis mašininio mokymosi spartintuvas, skirtas išvadų generavimui ir mokymui. ONNX Runtime for Generative AI (GENAI) yra galingas įrankis, padedantis efektyviai vykdyti generatyvinio DI modelius įvairiose platformose. 

## Kas yra ONNX Runtime?
ONNX Runtime yra atvirojo kodo projektas, leidžiantis sparčiai generuoti išvadas naudojant mašininio mokymosi modelius. Jis palaiko „Open Neural Network Exchange“ (ONNX) formatu, kuris yra mašininio mokymosi modelių pateikimo standartas. ONNX Runtime išvadų generavimas gali padėti greičiau aptarnauti klientus ir sumažinti sąnaudas. Palaikomi modeliai iš tokių giluminio mokymosi sistemų kaip PyTorch ir TensorFlow/Keras, taip pat iš klasikinių mašininio mokymosi bibliotekų, pvz., scikit-learn, LightGBM, XGBoost ir kt. ONNX Runtime suderinamas su įvairia aparatine įranga, tvarkyklėmis ir operacinėmis sistemomis. Jis užtikrina optimalų našumą, kai įmanoma pasitelkdamas aparatinės įrangos spartintuvus, grafų optimizavimą ir transformacijas.

## Kas yra generatyvinis DI?
Generatyvinis DI – tai DI sistemos, kurios pagal mokymo duomenis gali generuoti naują turinį, pvz., tekstą, vaizdus ar muziką. Pavyzdžiai: kalbos modeliai, tokie kaip GPT-3, ir vaizdų generavimo modeliai, tokie kaip Stable Diffusion. ONNX Runtime for GenAI biblioteka teikia ONNX modeliams skirtą generatyvinio DI ciklą, įskaitant išvadų generavimą naudojant ONNX Runtime, logitų apdorojimą, paiešką ir atranką bei KV talpyklos valdymą.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI išplečia ONNX Runtime galimybes, kad būtų palaikomi generatyvinio DI modeliai. Štai kelios pagrindinės funkcijos:

- **Platus platformų palaikymas:** Jis veikia įvairiose platformose, įskaitant „Windows“, „Linux“, „macOS“, „Android“ ir „iOS“.
- **Modelių palaikymas:** Jis palaiko daug populiarių generatyvinio DI modelių, pvz., LLaMA, GPT-Neo, BLOOM ir kitus.
- **Našumo optimizavimas:** Jame yra optimizacijų įvairiems aparatinės įrangos spartintuvams, pvz., NVIDIA GPU, AMD GPU ir kt.
- **Lengva naudoti:** Jame pateikiamos API, kurias lengva integruoti į programas, leidžiančios generuoti tekstą, vaizdus ir kitą turinį naudojant minimalų kodo kiekį
- Naudotojai gali iškviesti aukšto lygio generavimo() metodą arba vykdyti kiekvieną modelio iteraciją cikle, generuodami po vieną žetoną ir, pasirinktinai, atnaujindami generavimo parametrus ciklo viduje.
- ONNX Runtime taip pat palaiko godųjį/spindulio paieškos ir TopP, TopK atrankos metodus žetonų sekoms generuoti, taip pat turi integruotą logitų apdorojimą, pvz., pasikartojimų baudas. Taip pat galima lengvai pridėti tinkintą vertinimą.

## Darbo pradžia
Norėdami pradėti naudoti ONNX Runtime for GENAI, atlikite šiuos veiksmus:

### Įdiekite ONNX Runtime:
```Python
pip install onnxruntime
```
### Įdiekite generatyvinio DI plėtinius:
```Python
pip install onnxruntime-genai
```

### Paleiskite modelį: štai paprastas pavyzdys naudojant Python:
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
### Demonstracija: Phi-3.5-Vision iškvietimas naudojant ONNX Runtime GenAI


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


**Kita**

Be ONNX Runtime, Ollama ir Foundry Local pavyzdinių metodų, taip pat galime pademonstruoti kvantizuotus modelius, naudodami skirtingų gamintojų pateiktus modelių vykdymo metodus. Pavyzdžiui, Apple MLX sistemą su Apple Metal, Qualcomm QNN su NPU, Intel OpenVINO su CPU/GPU ir kt. Daugiau turinio taip pat rasite [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Daugiau

Susipažinome su Phi-3 pagrindais/3.5 šeima, tačiau norint daugiau sužinoti apie SLM reikia daugiau žinių. Atsakymus rasite Phi-3 Cookbook. Jei norite sužinoti daugiau, apsilankykite [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->