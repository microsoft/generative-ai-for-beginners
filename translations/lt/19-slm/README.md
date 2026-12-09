# Įvadas į mažus kalbos modelius generatyviajai dirbtiniam intelektui pradedantiesiems
Generatyvinis dirbtinis intelektas yra įdomi dirbtinio intelekto sritis, kuri sutelkta į sistemų kūrimą, galinčių generuoti naują turinį. Šis turinys gali būti nuo teksto ir vaizdų iki muzikos ir net visų virtualių aplinkų. Viena iš įdomiausių generatyvinio DI taikymo sričių yra kalbos modeliai.

## Kas yra maži kalbos modeliai?

Mažas kalbos modelis (SLM) yra sumažinta didelio kalbos modelio (LLM) versija, naudojanti daug architektūrinių principų ir technikų iš LLM, tačiau turinti gerokai mažesnį skaičiavimo pėdsaką.

SLM yra kalbos modelių pogrupis, skirtas generuoti žmogaus kalbai panašų tekstą. Skirtingai nuo didesnių modelių, tokių kaip GPT-4, SLM yra kompaktiškesni ir efektyvesni, todėl yra idealūs taikymams, kur ribotos skaičiavimo ištekliai. Nepaisant mažesnio dydžio, jie gali atlikti įvairias užduotis. Dažniausiai SLM yra sukurti kompresuojant arba distiliuojant LLM, siekiant išlaikyti didžiąją dalį originalaus modelio funkcionalumo ir lingvistinių galimybių. Modelio dydžio sumažinimas mažina bendrą sudėtingumą, todėl SLM tampa efektyvesni tiek atminties naudojimo, tiek skaičiavimo reikalavimų atžvilgiu. Nepaisant šių optimizacijų, SLM gali atlikti platų natūralios kalbos apdorojimo (NLP) užduočių spektrą:

- Teksto generavimas: kurti nuoseklias ir kontekstualiai tinkamas sakinius ar pastraipas.
- Teksto užbaigimas: prognozuoti ir pabaigti sakinius pagal pateiktą fragmentą.
- Vertimas: keisti tekstą iš vienos kalbos į kitą.
- Santraukų darymas: sutrumpinti ilgus tekstus į trumpesnes, lengviau suvokiamas santraukas.

Nors kartais su kai kuriais kompromisais našumo ar supratimo gilumo atžvilgiu, palyginti su didesniais modeliais.

## Kaip veikia maži kalbos modeliai?
SLM yra apmokomi naudojant didžiulius tekstų kiekius. Mokymo metu jie išmoksta kalbos struktūras ir modelius, leidžiančius generuoti gramatiniu požiūriu taisyklingą ir kontekstualiai tinkamą tekstą. Mokymo procesas apima:

- Duomenų rinkimą: didelių tekstinių duomenų rinkinių surinkimą iš įvairių šaltinių.
- Duomenų paruošimą: duomenų valymą ir organizavimą, kad jie būtų tinkami mokymui.
- Mokymą: mašininio mokymosi algoritmų taikymą, kad modelis išmoktų suprasti ir generuoti tekstą.
- Tikslinimą: modelio parametrų reguliavimą, siekiant pagerinti našumą konkrečiose užduotyse.

SLM kūrimas atitinka augantį poreikį modeliams, kurie gali būti diegiami ribotų išteklių aplinkose, pavyzdžiui, mobiliuosiuose įrenginiuose arba edge kompiuterijos platformose, kur pilno masto LLM gali būti nepraktiški dėl didelių išteklių poreikių. Sutelkdami dėmesį į efektyvumą, SLM subalansuoja našumą ir prieinamumą, leidžiant plačiau taikyti juos įvairiose srityse.

![slm](../../../translated_images/lt/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Mokymosi tikslai

Šioje pamokoje tikimės supažindinti su SLM žiniomis ir suderinti jas su Microsoft Phi-3, kad galėtume išmokti skirtingų scenarijų teksto turiniu, vaizdais ir MoE.

Pamokos pabaigoje turėtumėte sugebėti atsakyti į šiuos klausimus:

- Kas yra SLM?
- Kuo skiriasi SLM nuo LLM?
- Kas yra Microsoft Phi-3/3.5 šeima?
- Kaip vykdyti spėjimą su Microsoft Phi-3/3.5 šeima?

Pasiruošę? Pradėkime.

## Skirtumai tarp didelių kalbos modelių (LLM) ir mažų kalbos modelių (SLM)

Tiek LLM, tiek SLM remiasi pagrindiniais tikimybinio mašininio mokymosi principais, sekdami panašius architektūros projektavimo, mokymo metodų, duomenų generavimo procesų ir modelio vertinimo būdus. Tačiau keletas svarbių veiksnių skiria šiuos du modelių tipus.

## Mažų kalbos modelių taikymai

SLM turi plačią taikymo sritį, įskaitant:

- Pokalbių robotai: klientų aptarnavimui ir vartotojų įtraukimui pokalbių forma.
- Turinys kūrimas: rašytojams padedant generuoti idėjas ar net rašyti visus straipsnius.
- Švietimas: padedant mokiniams rašymo užduotyse arba mokantis naujų kalbų.
- Prieinamumas: įrankių kūrimas žmonėms su negalia, pavyzdžiui, teksto į kalbą sistemai.

**Dydis**
  
Pagrindinis skirtumas tarp LLM ir SLM yra modelių mastas. LLM, pavyzdžiui, ChatGPT (GPT-4), gali turėti apie 1,76 trilijono parametrų, o atviro kodo SLM kaip Mistral 7B sukurti su ženkliai mažesniu parametrų skaičiumi – apie 7 milijardus. Šis skirtumas kyla daugiausia dėl architektūros ir mokymo procesų skirtumų. Pavyzdžiui, ChatGPT naudoja savidėmes mechanizmą enkoderio-dekoderio struktūroje, o Mistral 7B – slystantį lango dėmesį, kas leidžia efektyviau mokytis vien dekoderio modelyje. Ši architektūrinė variacija turi didelės įtakos modelių sudėtingumui ir našumui.

**Supratimas**

SLM dažnai optimizuojami efektyvumui specifinėse srityse, todėl jie yra labai specializuoti, bet galbūt riboti savo gebėjime suteikti platų kontekstinį supratimą įvairiose žinių srityse. Priešingai, LLM siekia imituoti žmogaus intelektą plačiame lygmenyje. Apmokyti su dideliais, įvairiais duomenų rinkiniais, LLM sukurti gerai veikti įvairiose srityse, siūlydami didesnį universalumą ir prisitaikymą. Todėl LLM labiau tinka plačiam užduočių spektrui, tokiam kaip natūralios kalbos apdorojimas ir programavimas.

**Skaičiavimas**

LLM mokymas ir diegimas reikalauja daug išteklių, dažnai būtinas didžiulis skaičiavimo infrastruktūros, įskaitant didelės apimties GPU klasterius, kiekis. Pavyzdžiui, modelio kaip ChatGPT mokymai nuo nulio gali reikalauti tūkstančių GPU išteklių ilgą laiką. Priešingai, SLM, turintys mažesnį parametrų skaičių, yra lengviau pasiekiami skaičiavimo išteklių požiūriu. Modeliai kaip Mistral 7B gali būti apmokyti ir paleisti vietiniuose įrenginiuose su vidutinėmis GPU galimybėmis, nors mokymas vis dar reikalauja kelių valandų keliuose GPU.

**Šališkumas**

Šališkumas yra žinomas LLM problema, daugiausia dėl mokymo duomenų pobūdžio. Šie modeliai dažnai naudoja žalius, viešai prieinamus internetu duomenis, kurie gali nepakankamai atspindėti ar klaidingai reprezentuoti tam tikras grupes, įvesti klaidingus žymėjimus arba atspindėti kalbinius šališkumus, paveiktus dialekto, geografinių skirtumų ir gramatikos taisyklių. Be to, sudėtinga LLM architektūra gali netyčia sustiprinti šališkumą, kuris gali likti nepastebėtas be kruopštaus tikslinimo. Kita vertus, SLM, mokomi labiau ribotuose, domeno specifiniuose duomenų rinkiniuose, yra mažiau linkę į tokius šališkumus, nors ir nėra nuo jų visiškai apsaugoti.

**Spėjimas**

SLM mažesnis dydis suteikia jiems didelį pranašumą spėjimo greičio atžvilgiu, leidžiant efektyviai generuoti išvestį vietinėje įrangoje be didelio lygiagrečios skaičiavimo apimties poreikio. Priešingai, LLM dėl jų dydžio ir sudėtingumo dažnai reikalauja didelių lygiagrečių skaičiavimo išteklių, kad pasiektų priimtiną spėjimo laiką. Daug vartotojų vienu metu padidina LLM atsakymo laikų sulėtėjimą, ypač diegiant juos dideliame mastelyje.

Apibendrinant, nors tiek LLM, tiek SLM remiasi mašininio mokymosi pagrindais, jie ženkliai skiriasi pagal modelio dydį, išteklių reikalavimus, kontekstinį supratimą, jautrumą šališkumams ir spėjimo greitį. Šie skirtumai nurodo jų tinkamumą skirtingoms taikymo sritims: LLM yra universalesni, bet reikalauja daug išteklių, o SLM suteikia domeno specifinį efektyvumą su sumažintais skaičiavimo poreikiais.

***Pastaba: šioje pamokoje SLM pristatysime naudodami Microsoft Phi-3 / 3.5 pavyzdį.***

## Supažindinimas su Phi-3 / Phi-3.5 šeima

Phi-3 / 3.5 šeima daugiausia skirta teksto, vaizdų ir Agentų (MoE) taikymų scenarijams:

### Phi-3 / 3.5 Instruct

Pagrindinis skirtas teksto generavimui, pokalbių užbaigimui ir informacijos ištraukimo iš turinio, ir kt.

**Phi-3-mini**

3,8 mlrd. parametrų kalbos modelis prieinamas Microsoft Foundry, Hugging Face ir Ollama platformose. Phi-3 modeliai reikšmingai pranoksta tokio pat dydžio ir didesnius kalbos modelius pagrindiniuose testuose (žr. žemiau pateiktus šių testų rezultatus, daugiau taškų yra geriau). Phi-3-mini pranoksta modelius, dukart didesnius už jį, o Phi-3-small ir Phi-3-medium pranoksta didesnius modelius, įskaitant GPT-3.5.

**Phi-3-small & medium**

Su tik 7 mlrd. parametrų Phi-3-small pranoksta GPT-3.5T keliose kalbos, samprotavimo, kodavimo ir matematikos užduotyse.

Phi-3-medium su 14 mlrd. parametru tęsia šią tendenciją ir pranoksta Gemini 1.0 Pro.

**Phi-3.5-mini**

Galime jį laikyti Phi-3-mini atnaujinimu. Nors parametrų skaičius nepasikeitė, pagerėjo gebėjimas palaikyti kelias kalbas (palaikoma daugiau nei 20 kalbų: arabų, kinų, čekų, danų, olandų, anglų, suomių, prancūzų, vokiečių, hebrajų, vengrų, italų, japonų, korėjiečių, norvegų, lenkų, portugalų, rusų, ispanų, švedų, tajų, turkų, ukrainiečių) ​​ir sustiprintas ilgo konteksto palaikymas.

Phi-3.5-mini su 3,8 mlrd. parametru pranoksta tokio pat dydžio kalbos modelius ir prilygsta modeliams, kurių dydis yra dvigubas.

### Phi-3 / 3.5 Vision

Galime galvoti, kad Phi-3/3.5 Instruct modelis yra Phi gebėjimas suprasti, o Vision suteikia Phi akis matyti ir suprasti pasaulį.


**Phi-3-Vision**

Phi-3-vision, turintis tik 4,2 mlrd. parametrų, tęsia šią tendenciją ir pranoksta didesnius modelius, tokius kaip Claude-3 Haiku ir Gemini 1.0 Pro V bendrose vizualinio samprotavimo užduotyse, OCR, lentelių ir diagramų supratimo užduotyse.


**Phi-3.5-Vision**

Phi-3.5-Vision taip pat yra Phi-3-Vision atnaujinimas, pridėjęs kelių vaizdų palaikymą. Galite įsivaizduoti jį kaip patobulinimą regėjime: ne tik matote nuotraukas, bet ir vaizdo įrašus.

Phi-3.5-vision pranoksta didesnius modelius, tokius kaip Claude-3.5 Sonnet ir Gemini 1.5 Flash OCR, lentelių ir diagramų supratimo užduotyse ir yra lygiavertis bendrose vaizdinės žinios samprotavimo užduotyse. Palaiko daugiakadrį įvestį – t.y. samprotavimą apie kelis įvesties vaizdus.


### Phi-3.5-MoE

***Ekspertų mišinys (Mixture of Experts, MoE)*** leidžia modeliams būti išankstinai apmokytiems su gerokai mažesnėmis skaičiavimo sąnaudomis, o tai reiškia, kad galite žymiai padidinti modelio ar duomenų rinkinio dydį su ta pačia skaičiavimo biudžetu kaip tankus modelis. Ypač MoE modelis turi pasiekti tokį pat kokybės lygį kaip jo tankus atitikmuo gerokai greičiau per išankstinį mokymą.

Phi-3.5-MoE sudaro 16x3,8 mlrd. ekspertų modulių. Phi-3.5-MoE su vos 6,6 mlrd. aktyvių parametrų pasiekia panašaus lygio samprotavimą, kalbos supratimą ir matematiką kaip gerokai didesni modeliai.

Galime naudoti Phi-3/3.5 šeimos modelius, pritaikytus įvairioms scenarijoms. Skirtingai nuo LLM, galite diegti Phi-3/3.5-mini arba Phi-3/3.5-Vision edge įrenginiuose.


## Kaip naudoti Phi-3/3.5 šeimos modelius

Norime naudoti Phi-3/3.5 įvairiose scenarijose. Toliau naudosime Phi-3/3.5 pagal skirtingus scenarijus.

![phi3](../../../translated_images/lt/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Spėjimas per debesų API

**Microsoft Foundry modeliai**

> **Pastaba:** GitHub modeliai buvo nutraukti 2026 m. liepos pabaigoje. [Microsoft Foundry modeliai](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) yra tiesioginis pakaitalas.

> **Pastaba:** Visa Phi-3/3.5 šeima (Instruct, Vision ir MoE variantai) buvo pašalinta iš Microsoft Foundry modelių katalogo 2025-08-30. Vietoje jos naudokite `Phi-4` (Instruct) arba `Phi-4-mini-instruct` — žemiau pateikti Phi-3/3.5 pavyzdžiai vis dar veikia per Hugging Face, Ollama, ONNX Runtime ir NVIDIA NIM.

Microsoft Foundry modeliai dabar teikia Phi-4 įpėdinį. Naudokite `Phi-4` arba `Phi-4-mini-instruct` vietoj nutrauktų Phi-3/3.5 modelių, sekdami debesų API pavyzdžius.

- Demonstravimas: Phi-3-mini ir Phi-3.5-mini poveikio palyginimas kinų scenarijuose

![phi3](../../../translated_images/lt/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/lt/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Jei norite naudoti regėjimo (multimodalinius) modelius debesyje, naudokite šiuo metu pasiekiamus `Phi-4-multimodal-instruct` per Microsoft Foundry vietoje nutrauktų Phi-3/3.5 Vision modelių; tekstinėms užduotims naudokite `Phi-4` arba `Phi-4-mini-instruct`. Phi-3.5 MoE modelis Microsoft Foundry buvo nutrauktas, tad jei norite su juo eksperimentuoti, naudokitės kitomis šiame pamokoje aprašytomis galimybėmis (pvz., Hugging Face). Jei domina, galite perskaityti Phi receptų knygą, kaip kviesti Phi modelius per Microsoft Foundry [Paspauskite šią nuorodą](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Be debesų Microsoft Foundry modelių katalogo, galite naudotis ir [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) API iškvietimams atlikti. Galite aplankyti NVIDIA NIM, kad atliktumėte Phi-3/3.5 šeimos API iškvietimus. NVIDIA NIM (NVIDIA Inference Microservices) yra spartintų išvadų mikroservisų rinkinys, sukurtas padėti kūrėjams efektyviai diegti DI modelius įvairiose aplinkose, įskaitant debesis, duomenų centrus ir darbo stotis.

Čia pateikiamos pagrindinės NVIDIA NIM savybės:

- **Diegimo paprastumas:** NIM leidžia diegti DI modelius naudojant vieną komandą, todėl lengva integruoti į esamus darbo procesus.
- **Optimizuotas našumas:** Jis išnaudoja NVIDIA iš anksto optimizuotus spėjimo variklius, tokius kaip TensorRT ir TensorRT-LLM, užtikrinant mažą latentą ir didelį pralaidumą.
- **Mastelio keitimas:** NIM palaiko automatinį mastelio keitimą Kubernetes, leidžiantį efektyviai tvarkyti kintamas apkrovas.
- **Saugumas ir kontrolė:** Organizacijos gali išlaikyti kontrolę savo duomenims ir programoms, talpindamos NIM mikroservisus savo valdomoje infrastruktūroje.
- **Standartiniai API:** NIM teikia pramonės standartinius API, todėl lengva kurti ir integruoti DI programas, tokias kaip pokalbių robotai, DI asistentai ir kt.

NIM yra NVIDIA AI Enterprise dalis, kurios tikslas – supaprastinti DI modelių diegimą ir eksploatavimą, užtikrinant jų efektyvų veikimą NVIDIA GPU.

- Demonstracija: naudojant NVIDIA NIM kvieskite Phi-3.5-Vision-API  [[Spustelėkite šią nuorodą](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Phi-3/3.5 vietinis paleidimas
Spėjimas, susijęs su Phi-3 arba bet kuriuo kalbos modeliu, tokiu kaip GPT-3, reiškia atsakymų arba prognozių generavimo procesą pagal gaunamą įvestį. Kai pateikiate užklausą ar klausimą Phi-3, jis naudoja savo apmokytą neuroninį tinklą, kad nuspėtų tikėtiniausią ir aktualiausią atsakymą, analizdamas modelio mokymosi duomenų dėsningumus ir ryšius.

**Hugging Face Transformer**
Hugging Face Transformers yra galinga biblioteka, skirta natūralios kalbos apdorojimui (NLP) ir kitiems mašininio mokymosi uždaviniams. Štai keletas pagrindinių jos bruožų:

1. **Iš anksto apmokyti modeliai**: Ji siūlo tūkstančius iš anksto apmokytų modelių, skirtų įvairioms užduotims, tokioms kaip teksto klasifikavimas, vardų atpažinimas, klausimų atsakymas, santraukos kūrimas, vertimas ir teksto generavimas.

2. **Sistemų tarpusavio suderinamumas**: Biblioteka palaiko kelių giluminio mokymosi sistemų naudojimą, įskaitant PyTorch, TensorFlow ir JAX. Tai leidžia treniruoti modelį vienoje sistemoje ir naudoti kitoje.

3. **Daugiakanalės galimybės**: Be NLP, Hugging Face Transformers remia užduotis kompiuterinėje regoje (pvz., vaizdų klasifikavimas, objektų aptikimas) ir garso apdorojime (pvz., kalbos atpažinimas, garso klasifikavimas).

4. **Lengvas naudojimas**: Biblioteka suteikia API ir įrankius, leidžiančius lengvai atsisiųsti ir detaliau apmokyti modelius, todėl ji prieinama tiek pradedantiesiems, tiek profesionalams.

5. **Bendruomenė ir ištekliai**: Hugging Face turi aktyvią bendruomenę ir išsamią dokumentaciją, mokomuosius vadovus bei gidus, padedančius naudotojams pradėti darbą ir maksimaliai išnaudoti biblioteką.
[oficiali dokumentacija](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) arba jų [GitHub saugykla](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Tai yra dažniausiai naudojamas metodas, tačiau jis taip pat reikalauja GPU greitintuvo. Galiausiai scenarijai, tokie kaip Vision ir MoE, reikalauja daug skaičiavimų, kurie be kiekybinimo labai lėtai veiktų CPU.


- Demonstracija: naudojant Transformer kvieskite Phi-3.5-Instruct [Spustelėkite šią nuorodą](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstracija: naudojant Transformer kvieskite Phi-3.5-Vision [Spustelėkite šią nuorodą](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demonstracija: naudojant Transformer kvieskite Phi-3.5-MoE [Spustelėkite šią nuorodą](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) yra platforma, skirta palengvinti didelių kalbos modelių (LLM) lokalų paleidimą jūsų kompiuteryje. Ji palaiko įvairius modelius, tokius kaip Llama 3.1, Phi 3, Mistral ir Gemma 2 bei kitus. Platforma paprasto proceso dėka sujungia modelio svorius, konfigūraciją ir duomenis į vieną paketą, todėl vartotojams lengviau pritaikyti ir kurti savo modelius. Ollama yra prieinama macOS, Linux ir Windows sistemoms. Tai puikus įrankis, jei norite eksperimentuoti ar diegti LLM, nepasisakant į debesies paslaugas. Ollama yra pats tiesiausias kelias, tereikia įvykdyti šią komandą.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) yra Microsoft neprisijungus veikianti įrenginio vykdymo aplinka modeliams, tokiems kaip Phi, paleisti visiškai jūsų pačių aparatinėje įrangoje – nereikia Azure prenumeratos, API rakto ar tinklo ryšio. Ji automatiškai parenka geriausią vykdymo teikėją (NPU, GPU arba CPU) ir suteikia OpenAI suderinamą sąsają, tad esamas `openai`/Azure AI Inference SDK kodas gali būti naudotas beveik be pakeitimų. Peržiūrėkite [Foundry Local dokumentaciją](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst), norėdami pradėti.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Arba naudokite SDK tiesiogiai Python kalboje:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) yra tarpplatforminis spėjimo ir mokymo mašininio mokymosi greitintuvas. ONNX Runtime for Generative AI (GENAI) yra galingas įrankis, padedantis efektyviai paleisti generuojančius DI modelius įvairiose platformose.

## Kas yra ONNX Runtime?
ONNX Runtime yra atvirojo kodo projektas, leidžiantis aukšto našumo mašininio mokymosi modelių spėjimą. Jis palaiko modelius Open Neural Network Exchange (ONNX) formatu, kuris yra standartas mašininio mokymosi modelių atvaizdavimui. ONNX Runtime spėjimas gali užtikrinti spartesnę vartotojų patirtį ir mažesnes išlaidas, palaikydamas modelius iš giluminio mokymosi sistemų, tokių kaip PyTorch ir TensorFlow/Keras, taip pat klasikinių mašininio mokymosi bibliotekų, tokių kaip scikit-learn, LightGBM, XGBoost ir kt. ONNX Runtime suderinamas su įvairia aparatūra, tvarkyklėmis ir operacinėmis sistemomis, užtikrindamas optimalų veikimą, išnaudodamas aparatinės įrangos pagreitintuvus, grafų optimizacijas ir transformacijas.

## Kas yra generatyvioji DI?
Generatyvioji DI reiškia DI sistemas, kurios gali generuoti naują turinį, pavyzdžiui, tekstą, vaizdus ar muziką, remdamiesi apmokytais duomenimis. Pavyzdžiai yra kalbos modeliai kaip GPT-3 ir vaizdų generavimo modeliai kaip Stable Diffusion. ONNX Runtime for GenAI biblioteka teikia generatyviosios DI ciklą ONNX modeliams, įskaitant spėjimą su ONNX Runtime, logitų apdorojimą, paiešką ir atranką bei KV talpyklos valdymą.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI plečia ONNX Runtime galimybes, kad palaikytų generatyviuosius DI modelius. Štai keletas pagrindinių savybių:

- **Plati platformų palaikymas:** Veikia įvairiose platformose, įskaitant Windows, Linux, macOS, Android ir iOS.
- **Modelo palaikymas:** Palaiko daugelį populiarių generatyviųjų DI modelių, tokių kaip LLaMA, GPT-Neo, BLOOM ir kt.
- **Veikimo optimizavimas:** Apima optimizacijas įvairiems aparatinės įrangos pagreitintojams, tokiems kaip NVIDIA GPU, AMD GPU ir kt.
- **Lengvas naudojimas:** Suteikia API lengvai integracijai į programas, leidžiančias generuoti tekstą, vaizdus ir kitą turinį su minimaliais kodo pakeitimais.
- Vartotojai gali kviesti aukšto lygio generate() metodą arba vykdyti kiekvieną modelio iteraciją cikle, generuodami po vieną žetoną ir pasirinktinai atnaujindami generavimo parametrus ciklo viduje.
- ONNX Runtime taip pat palaiko godžius/spindulio paieškas bei TopP, TopK atranką žetonų sekų generavimui ir turi integruotą logitų apdorojimą, pvz., pasikartojimų bausmes. Taip pat lengva pridėti individualų vertinimą.

## Pradžia
Norėdami pradėti naudoti ONNX Runtime for GENAI, atlikite šiuos veiksmus:

### Įdiekite ONNX Runtime:
```Python
pip install onnxruntime
```
### Įdiekite Generatyviosios DI plėtinius:
```Python
pip install onnxruntime-genai
```

### Paleiskite modelį: štai paprastas pavyzdys Python kalba:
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
### Demonstracija: naudojant ONNX Runtime GenAI kvieskite Phi-3.5-Vision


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


**Kiti**

Be ONNX Runtime, Ollama ir Foundry Local nuorodinių metodų, galime ir toliau papildyti kiekybinių modelių pavyzdžius, remdamiesi skirtingų gamintojų pateiktais modelių nuorodų metodais. Pavyzdžiui, Apple MLX su Apple Metal, Qualcomm QNN su NPU, Intel OpenVINO su CPU/GPU ir kt. Detalesnį turinį galite rasti [Phi-3 vadove](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Daugiau

Išmokome Phi-3/3.5 šeimos pagrindus, tačiau norint sužinoti daugiau apie SLM, reikia papildomų žinių. Atsakymus rasite Phi-3 vadove. Jei norite sužinoti daugiau, apsilankykite [Phi-3 vadove](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->