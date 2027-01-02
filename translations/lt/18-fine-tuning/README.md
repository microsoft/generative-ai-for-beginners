[![Atvirojo kodo modeliai](../../../translated_images/lt/18-lesson-banner.f30176815b1a5074.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/6UAwhL9Q-TQ?si=5jJd8yeQsCfJ97em)

# LLM tikslinimas

Naudojant didelius kalbos modelius generatyvinio DI programoms kurti, kyla naujų iššūkių. Vienas svarbiausių – užtikrinti atsakymų kokybę (tikslumą ir aktualumą) modelio generuojamame turinyje, atsižvelgiant į konkrečią naudotojo užklausą. Ankstesnėse pamokose aptarėme tokius metodus kaip užklausų inžinerija ir paieška papildytas generavimas, kuriais bandoma spręsti šią problemą _keičiant įvesties užklausą_ esamam modeliui.

Šiandienos pamokoje aptarsime trečią metodą – **tikslinimą**, kuriuo problemą bandoma spręsti _iš naujo mokant patį modelį_ naudojant papildomus duomenis. Panagrinėkime tai išsamiau.

## Mokymosi tikslai

Šioje pamokoje pristatoma iš anksto apmokytų kalbos modelių tikslinimo sąvoka, aptariami šio metodo privalumai ir iššūkiai bei pateikiama rekomendacijų, kada ir kaip tikslinti modelius, kad pagerėtų jūsų generatyvinio DI modelių našumas.

Baigę šią pamoką turėtumėte gebėti atsakyti į šiuos klausimus:

- Kas yra kalbos modelių tikslinimas?
- Kada ir kodėl verta tikslinti modelį?
- Kaip galiu tikslinti iš anksto apmokytą modelį?
- Kokie yra modelio tikslinimo apribojimai?

Pasiruošę? Pradėkime.

## Iliustruotas vadovas

Norite susidaryti bendrą vaizdą apie tai, ką aptarsime, prieš pradėdami? Peržiūrėkite šį iliustruotą vadovą, kuriame pavaizduotas šios pamokos mokymosi kelias – nuo pagrindinių tikslinimo sąvokų ir motyvų supratimo iki paties proceso ir geriausios tikslinimo užduoties vykdymo praktikos. Tai išties įdomi tema, todėl nepamirškite peržiūrėti ir [išteklių](./RESOURCES.md?WT.mc_id=academic-105485-koreyst) puslapio, kuriame rasite papildomų nuorodų savarankiško mokymosi kelionei!

![Iliustruotas kalbos modelių tikslinimo vadovas](../../../translated_images/lt/18-fine-tuning-sketchnote.11b21f9ec8a70346.webp?WT.mc_id=academic-105485-koreyst)

## Kas yra kalbos modelių tikslinimas?

Pagal apibrėžimą didieji kalbos modeliai yra _iš anksto apmokomi_ naudojant didelius įvairių šaltinių, įskaitant internetą, tekstų kiekius. Kaip sužinojome ankstesnėse pamokose, modelio atsakymų į naudotojų klausimus, arba _užklausų_ kokybei pagerinti reikia tokių metodų kaip _paieška papildytas generavimas_ ir („užklausomis“).

Populiarus užklausų inžinerijos metodas – pateikti modeliui daugiau nurodymų, kokio atsakymo tikimasi: galima pateikti _instrukcijas_ (aiškius nurodymus) arba _kelis pavyzdžius_ (numanomus nurodymus). Tai vadinama _mokymusi iš kelių pavyzdžių_ , tačiau šis metodas turi du apribojimus:

- Modelio žetonų limitai gali apriboti pateikiamų pavyzdžių skaičių ir sumažinti metodo veiksmingumą.
- Dėl žetonų kainos kiekvienos užklausos papildymas pavyzdžiais gali brangiai kainuoti ir sumažinti lankstumą.

Mašininio mokymosi sistemose dažnai imamas iš anksto apmokytas modelis ir jis iš naujo apmokomas naujais duomenimis, kad geriau atliktų konkrečią užduotį. Kalbos modelių atveju iš anksto apmokytą modelį galima tikslinti _naudojant kruopščiai atrinktų konkrečios užduoties ar taikymo srities pavyzdžių rinkinį_ ir sukurti **pritaikytą modelį** kuris gali tiksliau ir aktualiau atlikti konkrečią užduotį ar veikti konkrečioje srityje. Papildomas tikslinimo privalumas – gali sumažėti kelių pavyzdžių mokymuisi reikalingų pavyzdžių skaičius, taigi ir žetonų naudojimas bei susijusios išlaidos.

## Kada ir kodėl reikėtų tikslinti modelius?

Šiame _kontekste_ kalbėdami apie tikslinimą, turime omenyje **prižiūrimąjį** tikslinimą, kai modelis iš naujo apmokomas **pridedant naujų duomenų** kurių nebuvo pradiniame mokymo duomenų rinkinyje. Tai skiriasi nuo neprižiūrimojo tikslinimo, kai modelis iš naujo apmokomas naudojant pradinius duomenis, bet kitus hiperparametrus.

Svarbiausia atminti, kad tikslinimas yra pažangus metodas, kuriam norint pasiekti norimų rezultatų reikia tam tikros kompetencijos. Netinkamai atliktas tikslinimas gali neduoti laukiamo pagerėjimo ir netgi pabloginti modelio našumą jūsų tikslinėje srityje.

Taigi, prieš mokydamiesi, „kaip“ tikslinti kalbos modelius, turite žinoti, „kodėl“ verta rinktis šį metodą ir „kada“ pradėti tikslinimo procesą. Pirmiausia užduokite sau šiuos klausimus:

- **Pritaikymo atvejis**: Koks yra jūsų _pritaikymo atvejis_ tikslinant modelį? Kokią dabartinio iš anksto apmokyto modelio savybę norite pagerinti?
- **Alternatyvos**: Ar bandėte _kitus metodus_ norimam rezultatui pasiekti? Naudokite juos kaip atskaitos tašką palyginimui.
  - Užklausų inžinerija: išbandykite tokius metodus kaip užklausų papildymas aktualių atsakymų pavyzdžiais. Įvertinkite atsakymų kokybę.
  - Paieška papildytas generavimas: papildykite užklausas savo duomenyse atliktos paieškos rezultatais. Įvertinkite atsakymų kokybę.
- **Išlaidos**: Ar nustatėte tikslinimo išlaidas?
  - Galimybė tikslinti – ar iš anksto apmokytą modelį galima tikslinti?
  - Pastangos – mokymo duomenims paruošti, modeliui įvertinti ir tobulinti.
  - Skaičiavimo ištekliai – tikslinimo užduotims vykdyti ir patikslintam modeliui diegti.
  - Duomenys – ar yra pakankamai kokybiškų pavyzdžių, kad tikslinimas duotų naudos?
- **Privalumai**: Ar patvirtinote tikslinimo naudą?
  - Kokybė – ar patikslintas modelis pranoko atskaitos modelį?
  - Kaina – ar supaprastinus užklausas sumažėja žetonų naudojimas?
  - Pritaikomumas – ar galima pritaikyti bazinį modelį naujoms sritims?

Atsakę į šiuos klausimus turėtumėte galėti nuspręsti, ar tikslinimas tinka jūsų pritaikymo atvejui. Idealiu atveju šį metodą verta rinktis tik tada, kai nauda viršija išlaidas. Nusprendus tęsti, metas pagalvoti, _kaip_ galite tikslinti iš anksto apmokytą modelį.

Norite sužinoti daugiau apie sprendimo priėmimo procesą? Peržiūrėkite vaizdo įrašą [Tikslinti ar netikslinti](https://www.youtube.com/watch?v=0Jo-z-MFxJs)

## Kaip galima tikslinti iš anksto apmokytą modelį?

Norint tikslinti iš anksto apmokytą modelį, reikia turėti:

- iš anksto apmokytą modelį, kurį norite tikslinti
- duomenų rinkinį tikslinimui
- mokymo aplinką, kurioje vykdysite tikslinimo užduotį
- aplinką, kurioje galėsite įdiegti patikslintą modelį

## Tikslinimas naudojant Microsoft Foundry

[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) šiuo metu yra vieta, kurioje Azure platformoje galite tikslinti, diegti ir valdyti pritaikytus modelius (joje sujungtos anksčiau naudotos Azure OpenAI Studio ir Azure AI Studio). Prieš paleidžiant užduotį verta suprasti, kokias parinktis siūlo Foundry ir kokią geriausią praktiką rekomenduoja platforma. Viduje Foundry naudoja **LoRA (žemo rango adaptaciją)** efektyviam modelių tikslinimui, todėl mokymas vyksta greičiau ir kainuoja mažiau nei iš naujo apmokant visus svorius.

### 1 žingsnis: pasirinkite mokymo metodą

Foundry palaiko tris tikslinimo metodus. **Pradėkite nuo SFT** – jis tinka plačiausiam scenarijų spektrui.

| Metodas | Veikimo principas | Kada naudoti |
| --- | --- | --- |
| **Prižiūrimasis tikslinimas (SFT)** | Mokoma naudojant įvesties ir/išvesties pavyzdžių poras, kad modelis išmoktų pateikti norimus atsakymus. | Numatytasis pasirinkimas daugumai užduočių: specializacijai konkrečioje srityje, užduočių atlikimui, stiliui ir tonui, instrukcijų vykdymui bei kalbos pritaikymui. |
| **Tiesioginis preferencijų optimizavimas (DPO)** | Mokosi iš _pageidaujamų ir nepageidaujamų_ atsakymų porų, kad rezultatai atitiktų žmonių pageidavimus. | Atsakymų kokybei, saugai ir suderinamumui gerinti, kai turite lyginamąjį grįžtamąjį ryšį. |
| **Pastiprinamasis tikslinimas (RFT)** | Naudoja vertinimo signalus, gaunamus iš _vertintojų_ sudėtingam elgesiui optimizuoti pasitelkiant pastiprinamąjį mokymąsi. | Objektyviose srityse, kuriose reikia daug samprotauti (matematikoje, chemijoje, fizikoje) ir aiškiai atskirti teisingus/bei neteisingus atsakymus. Reikia daugiau mašininio mokymosi patirties. |

### 2 žingsnis: pasirinkite mokymo lygį

Foundry leidžia pasirinkti, kaip ir kur vyks mokymas:

- **Standartinis** – mokoma jūsų ištekliaus regione ir užtikrinama duomenų rezidavimo vieta. Rinkitės, kai duomenys turi likti konkrečiame regione.
- **Globalusis** – užduotys į eilę įtraukiamos pigiau ir greičiau, pasitelkiant jūsų regiono ribas peržengiančius išteklius (duomenys ir svoriai nukopijuojami į mokymo regioną). Tinkamas numatytasis pasirinkimas, kai duomenų rezidavimo vieta nėra reikalavimas.
- **Kūrėjams** – mažiausia kaina, naudojant laisvus išteklius, be delsos/SLA garantijų (užduotys gali būti sustabdytos ir vėliau tęsiamos). Puikiai tinka eksperimentams.

### 3 žingsnis: pasirinkite bazinį modelį

> **Gyvavimo ciklo kliūtis (patikrinta 2026 m. gruodžio 11 d.):** Tikslinimo SFT užduotis nėra sertifikuota iki `gpt-4.1-mini` 2027 m. birželio 11 d. **Azure atskirai nurodo mokymo nutraukimo datą**. ne anksčiau kaip (2027 m. balandžio 14 d. **esamiems klientams** ir patikslinto modelio diegimo nutraukimo datą –) 2027 m. spalio 14 d. (**. Tiesioginio OpenAI savitarnos tikslinimo paslauga nutraukiama**)2026 m. gruodžio 15 d. **Išlaikykite SFT mokymosi tikslą: modelis, palaikantis išvadų generavimą ar pastiprinamąjį tikslinimą, automatiškai nėra SFT pakaitalas. Prieš paleisdami užduotį patikrinkite**. teikėjo gyvavimo ciklo apžvalgą [.](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) Dabartinėje mokymo palaikymo lentelėje

pateikiama konkrečių modelių SFT, DPO ir RFT palaikymo informacija. Mokymo palaikymas skiriasi nuo jau apmokyto modelio naudojimo palaikymo: išvadų generavimo modelio nutraukimo data negarantuoja mokymo palaikymo. [OpenAI](https://learn.microsoft.com/azure/foundry/fine-tuning/overview?WT.mc_id=academic-105485-koreyst#supported-models) yra galimas SFT perkėlimo būdas, bet ne patvirtintas pakaitalas. Foundry dokumentacijoje aprašytas valdomasis mokymas naudojant duomenų zoną arba globalųjį mokymą ir

tik Global Standard serverless diegimas `gpt-oss-20b` ; mokymo GPU išteklių paruošti nereikia. Tačiau patikrintame nutraukimo grafike nenurodyta, kad šio modelio mokymas ir patikslinto modelio naudojimas būtų palaikomi iki **2027 m. birželio 11 d.**; Išvadų generavimo pasiūlymo data netaikoma **Prieš perkeldamas bloknotą, prižiūrėtojas turi patvirtinti palaikymo laikotarpį, tinkamą mokymo išteklių ir regioną, prieigą prie pasirinkto modelio bei mokymo ir naudojimo biudžetą. Vadove**. SFT su Python `gpt-oss-120b` aprašoma Azure v1 įkėlimo ir užduočių API. Perkėlimui taip pat reikia aiškaus diegimo veiksmo prieš išvadų generavimą; tiesioginis OpenAI patikslinto modelio ID nėra Azure diegimo pavadinimas. Kol šie patikrinimai neatlikti, palikite esamą užduotį pažymėtą kaip blokuojamą, o ne tyliai pakeiskite SFT į RFT. `gpt-oss-20b`.

Foundry siūlo du veikimo režimus: [serverless](https://learn.microsoft.com/azure/foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) – mokama už naudojimą, nereikia valdyti GPU kvotos, palaikomi OpenAI ir pasirinkti modeliai

> ir **valdomieji skaičiavimo ištekliai** (– nuosavos virtualiosios mašinos per Azure Machine Learning, palaikančios plačiausią modelių spektrą) . Daugumai naudotojų verta pradėti nuo serverless. **Geriausia Foundry praktika** (Pirmiausia nustatykite atskaitos tašką)Prieš tikslindami modelį įvertinkite bazinį modelį naudodami užklausų inžineriją ir RAG

### kad galėtumėte įrodyti pagerėjimą.

- **Pradėkite nuo mažo masto, tada plėskite.** Pradėkite nuo 50–100 aukštos kokybės pavyzdžių, kad patikrintumėte metodą, tada padidinkite jų skaičių iki 500 ar daugiau, kai ruošiatės naudoti gamyboje. Kokybė svarbiau už kiekį – pašalinkite nekokybiškus pavyzdžius. _Tinkamai suformatuokite duomenis_ Mokymo ir validavimo failai turi būti JSONL formato, UTF-8 koduotės
- **su BOM.** ir ne didesni nei 512 MB; naudokite pokalbių užbaigimo pranešimų formatą. Visada pateikite validavimo failą, kad galėtumėte stebėti persimokymą.
- **Išsaugokite mokymo sistemos raginimą išvadų generavimui.** Kreipdamiesi į modelį naudokite tą patį sistemos pranešimą, kurį naudojote jį mokydami. **Įvertinkite kontrolinius taškus – aklai nediekite paskutinio**, Foundry išsaugo paskutinių trijų epochų diegiamus kontrolinius taškus; stebėdami
- **ir žetonų tikslumą.** pasirinkite geriausiai apibendrinantį modelį.
- **Vertindami patikslintą modelį, kartu su kokybe įvertinkite ir žetonų kainą.** palygindami jį su atskaitos modeliu. `train_loss` / `valid_loss` Nuolat tobulinkite modelį
- **Galite tikslinti jau patikslintą modelį naudodami naujus duomenis** ši galimybė palaikoma OpenAI modeliuose
- **Atsižvelkite į prieglobos išlaidas.** Už pritaikytą įdiegtą modelį mokama kas valandą, o nenaudojamas diegimas pašalinamas po 15 dienų – išvalykite tai, ko nereikia. (Atlikite visą nuo pradžios iki pabaigos aprašytą darbą vadove).
- **Modelio pritaikymas tikslinant.** ; kai būsite pasiruošę išbandyti kitus metodus, peržiūrėkite

DPO [ir](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst)RFT [vadovus.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-direct-preference-optimization?WT.mc_id=academic-105485-koreyst) Tikslinimas praktiškai [Toliau pateikti ištekliai parodo tikslinimo darbo eigą naudojant kruopščiai atrinktus duomenų rinkinius. Prieš pradėdami mokamą užduotį, pagal pirmiau pateiktą gyvavimo ciklo apžvalgą patikrinkite kiekvieno vadovo modelį ir prieglobos paslaugą. Jums reikės paskyros pas konkrečią teikėją ir prieigos prie atitinkamo modelio bei duomenų rinkinių.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/reinforcement-fine-tuning?WT.mc_id=academic-105485-koreyst) Teikėjas

## Vadovas

Aprašas

| OpenAI     | Kaip tikslinti pokalbių modelius                                                                                                                                                                       | Sužinokite, kaip tikslinti naujausią OpenAI pokalbių modelį konkrečiai sričiai, pavyzdžiui,                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| „receptų asistentui“       | [paruošiant mokymo duomenis, vykdant tikslinimo užduotį ir naudojant patikslintą modelį išvadoms generuoti.](https://github.com/openai/openai-cookbook/blob/main/examples/How_to_finetune_chat_models.ipynb?WT.mc_id=academic-105485-koreyst)                | Microsoft Foundry (Modelio pritaikymas tikslinant) Sužinokite, kaip tikslinti šiuo metu palaikomą modelį, pavyzdžiui,                                                                                                                                                                                                                                              |
| Azure | [platformoje](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | naudojant Microsoft Foundry: paruoškite ir įkelkite mokymo bei validavimo duomenis, vykdykite tikslinimo užduotį, tada įdiekite ir naudokite naująjį modelį. `gpt-4.1-mini` **Su Microsoft Foundry** pasirinkus palaikomą modelį                                                                                                                                                                                                                                                                 |
| Hugging Face | [LLM tikslinimas naudojant Hugging Face](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst)                                               | Šiame tinklaraščio įraše žingsnis po žingsnio parodoma, kaip tikslinti _atvirąjį LLM_ (pvz.: `CodeLlama 7B`) naudojant [transformers](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) biblioteką ir [Transformerių pastiprinamąjį mokymąsi (TRL)](https://huggingface.co/docs/trl/index?WT.mc_id=academic-105485-koreyst) su atvirais [duomenų rinkiniais](https://huggingface.co/docs/datasets/index?WT.mc_id=academic-105485-koreyst) Hugging Face platformoje. |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🤗 AutoTrain | [LLM tikslinimas naudojant AutoTrain](https://github.com/huggingface/autotrain-advanced/?WT.mc_id=academic-105485-koreyst)                                                         | AutoTrain (arba AutoTrain Advanced) yra Hugging Face sukurta Python biblioteka, leidžianti tikslinti modelius atliekant daugybę skirtingų užduočių, įskaitant LLM tikslinimą. AutoTrain yra sprendimas be kodo, o modelius galima tikslinti savo debesijos aplinkoje, Hugging Face Spaces arba vietoje. Jis palaiko žiniatinklio GUI, CLI ir mokymą naudojant yaml konfigūracijos failus.                                                                               |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🦥 Unsloth | [LLM tikslinimas naudojant Unsloth](https://github.com/unslothai/unsloth?WT.mc_id=academic-105485-koreyst)                                                         | Unsloth yra atvirojo kodo sistema, palaikanti LLM tikslinimą ir pastiprinamąjį mokymąsi (RL). Unsloth supaprastina vietinį mokymą, vertinimą ir diegimą, pasitelkiant paruoštas naudoti [užrašų knygeles](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). Ji taip pat palaiko teksto vertimą į kalbą (TTS), BERT ir multimodalinius modelius. Norėdami pradėti, perskaitykite jų nuoseklų [LLM tikslinimo vadovą](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide).                                                                          |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
## Užduotis

Pasirinkite vieną iš anksčiau pateiktų vadovėlių ir atlikite jame nurodytus veiksmus. _Galime šiame repo pateikti šių vadovėlių versiją Jupyter Notebooks formatu, tačiau tik kaip nuorodą. Norėdami gauti naujausias versijas, naudokitės tiesiogiai originaliais šaltiniais._.

## Puikus darbas! Tęskite mokymąsi.

Baigę šią pamoką, peržiūrėkite mūsų [generatyvinio DI mokymosi rinkinį](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite savo generatyvinio DI žinias!

Sveikiname!! Baigėte paskutinę šio kurso v2 serijos pamoką! Nustokite mokytis ir kurti? Jokiu būdu. \*\*Peržiūrėkite [IŠTEKLIŲ](RESOURCES.md?WT.mc_id=academic-105485-koreyst) puslapį, kuriame rasite papildomų pasiūlymų būtent šia tema.

Mūsų v1 pamokų serija taip pat atnaujinta – joje pateikiama daugiau užduočių ir sąvokų. Tad skirkite minutę žinioms atnaujinti ir [pasidalykite klausimais bei atsiliepimais](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst) – taip padėsite mums tobulinti šias pamokas visai bendruomenei.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->