# Įvairių LLM tyrinėjimas ir palyginimas

[![Įvairių LLM tyrinėjimas ir palyginimas](../../../translated_images/lt/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Spustelėkite aukščiau esantį vaizdą, kad peržiūrėtumėte šios pamokos vaizdo įrašą_

Ankstesnėje pamokoje matėme, kaip generatyvusis DI keičia technologijų pasaulį, kaip veikia didieji kalbos modeliai (LLM) ir kaip verslas, pavyzdžiui, mūsų startuolis, gali pritaikyti juos savo naudojimo atvejams ir augti! Šiame skyriuje siekiame palyginti skirtingų tipų didžiuosius kalbos modelius (LLM) ir suprasti jų privalumus bei trūkumus.

Kitas mūsų startuolio kelionės žingsnis – tyrinėti dabartinę LLM aplinką ir suprasti, kurie modeliai tinka mūsų naudojimo atvejui.

## Įvadas

Šioje pamokoje aptarsime:

- Įvairius šiuo metu naudojamus LLM tipus.
- Kaip testuoti, tobulinti ir palyginti skirtingus modelius, skirtus jūsų naudojimo atvejui, sistemoje „Azure“.
- Kaip įdiegti LLM.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Pasirinkti tinkamą modelį savo naudojimo atvejui.
- Suprasti, kaip testuoti, tobulinti ir gerinti modelio našumą.
- Žinoti, kaip įmonės diegia modelius.

## Suprasti skirtingus LLM tipus

LLM galima klasifikuoti pagal architektūrą, mokymo duomenis ir naudojimo atvejį. Supratimas apie šiuos skirtumus padės mūsų startuoliui pasirinkti tinkamą modelį konkrečiam scenarijui ir suprasti, kaip jį testuoti, tobulinti bei gerinti našumą.

Yra daug įvairių LLM modelių. Kurį modelį pasirinksite, priklauso nuo to, kam ketinate jį naudoti, kokius duomenis turite, kiek esate pasirengę mokėti ir nuo kitų veiksnių.

Atsižvelgiant į tai, ar ketinate naudoti modelius tekstui, garsui, vaizdo įrašams, vaizdams generuoti ir pan., galite rinktis skirtingų tipų modelius.

- **Garso ir kalbos atpažinimas**. „Whisper“ tipo modeliai vis dar naudingi kaip universalūs kalbos atpažinimo modeliai, tačiau dabar gamybinėms sistemoms galima rinktis ir naujesnius kalbos vertimo į tekstą modelius, pavyzdžiui, `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, taip pat diarizacijos variantus. Įvertinkite, kokias kalbas modelis palaiko, diarizacijos galimybes, veikimą realiuoju laiku, delsą ir kainą, atsižvelgdami į savo scenarijų. Daugiau informacijos rasite [„OpenAI“ kalbos vertimo į tekstą dokumentacijoje](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Vaizdų generavimas**. „DALL-E“ ir „Midjourney“ yra gerai žinomi vaizdų generavimo įrankiai, tačiau dabartinės „OpenAI“ vaizdų API daugiausia naudoja GPT Image modelius, pavyzdžiui, `gpt-image-2`, o „Stable Diffusion“, „Imagen“, „Flux“ ir kitos modelių šeimos taip pat dažnai pasirenkamos. Palyginkite, kaip modeliai laikosi užklausų, kokias redagavimo galimybes suteikia, kaip galima valdyti stilių, taip pat įvertinkite saugos reikalavimus ir licencijavimą. Daugiau informacijos rasite [„OpenAI“ vaizdų generavimo vadove](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) ir šios mokymo programos 9 skyriuje.

- **Teksto generavimas**. Teksto modeliai apima pažangiausius, samprotavimo, mažos delsos ir atviro svorių rinkinio modelius. Dabartiniai pavyzdžiai – „OpenAI“ GPT-5.x modeliai, „Anthropic“ Claude 4.x modeliai, „Google“ Gemini 3.x modeliai, „Meta“ Llama 4 modeliai ir „Mistral“ modeliai. Nesirinkite vien pagal išleidimo datą ar kainą – palyginkite užduočių atlikimo kokybę, delsą, konteksto langą, įrankių naudojimą, saugos elgseną, prieinamumą regionuose ir bendrą kainą. Puiki vieta palyginti modelius yra [„Microsoft Foundry“ modelių katalogas](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) , kuriame pateikiami „Azure“ prieinami modeliai.

- **Multimodalumas**. Daugelis šiuolaikinių modelių gali apdoroti ne tik tekstą. Kai kurie priima vaizdų, garso ar vaizdo įrašų įvestis, kai kurie gali iškviesti įrankius, o specializuoti modeliai gali generuoti vaizdus, garsą ar vaizdo įrašus. Pavyzdžiui, dabartiniai „OpenAI“ modeliai priima tekstą ir vaizdus, „Gemini“ modeliai, priklausomai nuo varianto, gali priimti tekstą, kodą, vaizdus, garsą ir vaizdo įrašus, o „Llama 4 Scout“ ir „Maverick“ yra atviro svorių rinkinio, iš prigimties multimodaliniai modeliai. Prieš kurdami darbo eigą pagal konkretų modelį, visada patikrinkite jo modelio kortelėje nurodytus palaikomus įvesties ir išvesties tipus.

Pasirinkę modelį gaunate tam tikras pagrindines galimybes, tačiau jų gali nepakakti. Dažnai įmonė turi savų duomenų, su kuriais reikia vienaip ar kitaip supažindinti LLM. Tam yra keli skirtingi būdai, apie kuriuos plačiau kalbėsime tolesniuose skyriuose.

### Pamatiniai modeliai ir LLM

Terminą „pamatinis modelis“ [pasiūlė Stenfordo universiteto mokslininkai](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) ir apibrėžė jį kaip DI modelį, atitinkantį tam tikrus kriterijus, pavyzdžiui:

- **Jie apmokomi taikant neprižiūrimąjį arba savarankiškai prižiūrimą mokymąsi,**, tai yra apmokomi naudojant nepažymėtus multimodalinius duomenis, kurių nereikia žymėti ar anotuoti žmogui.
- **Tai labai dideli modeliai,**, pagrįsti itin giliais neuroniniais tinklais, apmokytais naudojant milijardus parametrų.
- **Paprastai jie skirti tapti kitų modelių „pagrindu“,**, t. y. gali būti naudojami kaip atspirties taškas kuriant kitus modelius, pavyzdžiui, juos tikslinant.

![Pamatiniai modeliai ir LLM](../../../translated_images/lt/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Vaizdo šaltinis: [Esminis pamatinių modelių ir didžiųjų kalbos modelių vadovas | autorius Babar M Bhatti | „Medium“
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Kad šį skirtumą paaiškintume dar geriau, kaip istorinį pavyzdį panagrinėkime „ChatGPT“. Ankstyvosiose „ChatGPT“ versijose pamatiniu modeliu buvo naudojamas GPT-3.5. Tada „OpenAI“ pasitelkė pokalbiams skirtus duomenis ir suderinimo metodus, kad sukurtų patobulintą versiją, geriau veikiančią pokalbių scenarijuose, pavyzdžiui, pokalbių robotuose. Šiuolaikinės DI paslaugos dažnai parenka vieną iš kelių modelio variantų, todėl paslaugos pavadinimas ir po ja veikiančio modelio pavadinimas ne visada sutampa.

![Pamatinis modelis](../../../translated_images/lt/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Vaizdo šaltinis: [2108.07258.pdf („arXiv.org“)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Atviro svorių rinkinio/atvirojo kodo ir nuosavybiniai modeliai

Kitas būdas klasifikuoti LLM – pagal tai, ar jų svoriai yra atviri, ar jie yra atvirojo kodo, ar nuosavybiniai.

Atvirojo kodo ir atviro svorių rinkinio modelių artefaktus galima tikrinti, atsisiųsti arba tinkinti, tačiau jų licencijos skiriasi. Kai kurie modeliai yra visiškai atvirojo kodo, o kitų svoriai prieinami, bet jų naudojimas ribojamas. Jie gali būti naudingi, kai įmonei reikia daugiau diegimo, duomenų vietos, kainos ar tinkinimo kontrolės. Tačiau prieš naudodamos juos gamyboje, komandos vis tiek turi peržiūrėti licencijos sąlygas, aptarnavimo kainą, priežiūros reikalavimus, saugos naujinimus ir vertinimo kokybę. Pavyzdžiui, [„Meta Llama 4“](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), kai kurie [„Mistral“ modeliai](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst), taip pat daugelis modelių, prieinamų [„Hugging Face“](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Nuosavybiniai modeliai priklauso tiekėjui, kuris juos ir teikia. Šie modeliai dažnai optimizuojami valdomam naudojimui gamyboje, gali užtikrinti patikimą palaikymą, saugos sistemas, integraciją su įrankiais ir mastelio keitimą. Tačiau klientai paprastai negali patikrinti ar keisti modelio svorių, todėl turi peržiūrėti tiekėjo privatumo, duomenų saugojimo, atitikties ir priimtino naudojimo sąlygas. Pavyzdžiui, [„OpenAI“ modeliai](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [„Google Gemini“](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst), taip pat [„Anthropic Claude“](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Įterpinių, vaizdų, teksto ir kodo generavimas

LLM taip pat galima klasifikuoti pagal jų generuojamą išvestį.

Įterpinių modeliai tekstą paverčia skaitine forma, vadinama įterpiniu, t. y. skaitine įvesties teksto reprezentacija. Įterpiniai leidžia kompiuteriams lengviau suprasti žodžių ar sakinių ryšius, be to, jie gali būti pateikiami kaip įvestis kitiems modeliams, pavyzdžiui, klasifikavimo ar grupavimo modeliams, kurie geriau veikia su skaitiniais duomenimis. Įterpinių modeliai dažnai naudojami perkėlimo mokymuisi: modelis apmokomas atlikti pagalbinę užduotį, kuriai gausu duomenų, o tada modelio svoriai, t. y. įterpiniai, (įterpiniai) pakartotinai naudojami kitoms tolesnėms užduotims. Šios kategorijos pavyzdys – [„OpenAI“ įterpiniai](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Įterpinys](../../../translated_images/lt/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Vaizdų generavimo modeliai generuoja vaizdus. Jie dažnai naudojami vaizdams redaguoti, sintetinti ir transformuoti. Vaizdų generavimo modeliai dažnai apmokomi naudojant didelius vaizdų duomenų rinkinius, pavyzdžiui, [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), ir gali būti naudojami naujiems vaizdams generuoti arba esamiems vaizdams redaguoti taikant užpildymo, didinimo iki itin didelės raiškos ir spalvinimo metodus. Pavyzdžiui, [GPT Image modeliai](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [„Stable Diffusion“ modeliai](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst), taip pat „Imagen“ modeliai.

![Vaizdų generavimas](../../../translated_images/lt/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Teksto ir kodo generavimo modeliai generuoja tekstą arba kodą. Jie dažnai naudojami tekstui apibendrinti, versti ir į klausimus atsakyti. Teksto generavimo modeliai dažnai apmokomi naudojant didelius tekstų duomenų rinkinius, pavyzdžiui, [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), ir gali būti naudojami naujam tekstui generuoti arba į klausimus atsakyti. Kodo generavimo modeliai, pavyzdžiui, [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), dažnai apmokomi naudojant didelius kodo duomenų rinkinius, pavyzdžiui, „GitHub“, ir gali būti naudojami naujam kodui generuoti arba esamo kodo klaidoms taisyti.

![Teksto ir kodo generavimas](../../../translated_images/lt/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Koduotojas–dekoduotojas ir tik dekoduotojas

Norėdami aptarti skirtingas LLM architektūras, pasitelkime analogiją.

Įsivaizduokite, kad vadovas jums pavedė parengti mokiniams skirtą viktoriną. Turite du kolegas: vienas rūpinasi turinio kūrimu, o kitas – jo peržiūra.

Turinio kūrėjas primena tik dekoduotojo modelį: jis gali peržvelgti temą ir tai, ką jau parašėte, o tada, remdamasis tuo kontekstu, toliau kurti turinį. Tokie modeliai puikiai kuria įtraukiantį ir informatyvų turinį, tačiau ne visada yra geriausias pasirinkimas, kai reikia tik klasifikuoti, surasti ar užkoduoti informaciją. Tik dekoduotojo modelių šeimų pavyzdžiai – GPT ir Llama modeliai.

Peržiūrėtojas primena tik koduotojo modelį: jis perskaito parašytą kursą ir atsakymus, pastebi jų ryšius ir supranta kontekstą, tačiau prastai generuoja turinį. Tokio modelio pavyzdys – BERT.

Įsivaizduokite, kad turime ir žmogų, galintį tiek kurti, tiek peržiūrėti viktoriną. Tai būtų koduotojo–dekoduotojo modelis. Pavyzdžiui, BART ir T5.

### Paslauga ir modelis

Dabar aptarkime, kuo skiriasi paslauga ir modelis. Paslauga – tai debesijos paslaugų teikėjo siūlomas produktas, kurį dažnai sudaro modeliai, duomenys ir kiti komponentai. Modelis yra pagrindinis paslaugos komponentas, dažnai pamatinis modelis, pavyzdžiui, LLM.

Paslaugos dažnai optimizuojamos naudojimui gamyboje ir paprastai jomis lengviau naudotis nei modeliais, nes jos turi grafinę naudotojo sąsają. Tačiau paslaugos ne visada nemokamos: už naudojimąsi jomis gali reikėti mokėti arba užsisakyti prenumeratą. Taip pasitelkiama paslaugos savininko įranga ir ištekliai, lengviau optimizuojamos išlaidos ir plečiamas mastelis. Paslaugos pavyzdys – [„Azure OpenAI Service“](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), siūlanti mokėjimo pagal faktinį naudojimą planą, pagal kurį naudotojai moka proporcingai paslaugos naudojimo mastui. Be modelių galimybių, „Azure OpenAI Service“ taip pat užtikrina įmonės lygio saugą ir atsakingo DI sistemą.

Modeliai – tai neuroninių tinklų artefaktai: parametrai, svoriai, architektūra, tokenizatorius ir palaikomoji konfigūracija. Norint paleisti modelį vietoje arba privačioje aplinkoje, reikia tinkamos aparatinės įrangos, aptarnavimo infrastruktūros, stebėsenos ir suderinamos atvirojo kodo/arba atviro svorių rinkinio licencijos arba komercinės licencijos. Atviro svorių rinkinio modelius, pavyzdžiui, „Llama 4“ ar „Mistral“, galima laikyti savo infrastruktūroje, tačiau jiems vis tiek reikia skaičiavimo išteklių ir eksploatavimo patirties.

## Kaip „Azure“ testuoti ir tobulinti skirtingus modelius, siekiant įvertinti jų našumą

Kai komanda ištyrė dabartinę LLM aplinką ir atrinko kelis tinkamus kandidatus savo scenarijams, kitas žingsnis – išbandyti juos su savo duomenimis ir darbo krūviais. Tai iteracinis procesas, vykdomas atliekant eksperimentus ir matavimus.
Daugelį ankstesnėse pastraipose minėtų modelių („OpenAI“ modelius, atviro svorių rinkinio modelius, tokius kaip „Llama 4“ ir „Mistral“, bei „Hugging Face“ modelius) galima rasti [„Microsoft Foundry“ modeliuose](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[„Microsoft Foundry“](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), anksčiau vadintoje „Azure AI Studio“/„Azure AI Foundry“ yra bendra „Azure“ platforma DI programoms ir agentams kurti. Ji padeda kūrėjams valdyti visą gyvavimo ciklą – nuo eksperimentavimo ir vertinimo iki diegimo, stebėsenos ir valdymo. „Microsoft Foundry“ modelių kataloge naudotojai gali:

- Kataloge rasti dominantį pamatinį modelį, įskaitant „Azure“ parduodamus modelius ir partnerių bei bendruomenės teikėjų modelius. Naudotojai gali filtruoti pagal užduotį, teikėją, licenciją, diegimo parinktį arba pavadinimą.

![Modelių katalogas](../../../translated_images/lt/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Peržiūrėti modelio kortelę, kurioje pateikiamas išsamus numatyto naudojimo ir mokymo duomenų aprašas, kodo pavyzdžiai bei vertinimo rezultatai iš vidinės vertinimų bibliotekos.

![Modelio kortelė](../../../translated_images/lt/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Palyginti modelių ir duomenų rinkinių vertinamuosius rodiklius, prieinamus pramonėje, ir įvertinti, kuris modelis atitinka verslo scenarijų, naudojant [Modelių vertinimo rodiklių](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) sritį.

![Modelių vertinimo rodikliai](../../../translated_images/lt/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Tikslinti palaikomus modelius naudojant tinkintus mokymo duomenis, kad pagerėtų modelio našumas konkrečiame darbo krūvyje, pasitelkiant „Microsoft Foundry“ eksperimentavimo ir sekimo galimybes.

![Modelio tikslinimas](../../../translated_images/lt/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Įdiegti pradinį iš anksto apmokytą modelį arba jo patikslintą versiją nuotoliniame realiojo laiko išvadų pateikimo galiniame taške, naudojant valdomuosius skaičiavimo išteklius arba bepserverio diegimo parinktis, kad programos galėtų jį naudoti.

![Modelio diegimas](../../../translated_images/lt/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Ne visi kataloge esantys modeliai šiuo metu pasiekiami modelio tikslinimui ir/arba diegimui mokant už naudojimą. Išsamios informacijos apie modelio galimybes ir apribojimus ieškokite modelio kortelėje.

## LLM rezultatų gerinimas

Kartu su savo pradedančiosios įmonės komanda išbandėme įvairių tipų LLM ir debesijos platformą (Microsoft Foundry) kuri leidžia palyginti skirtingus modelius, įvertinti juos pagal testavimo duomenis, pagerinti našumą ir įdiegti juos išvadų generavimo galiniuose punktuose.

Tačiau kada verta tikslinti modelį, užuot naudojus iš anksto išmokytą modelį? Ar yra kitų būdų pagerinti modelio našumą atliekant konkrečias užduotis?

Įmonės gali taikyti kelis būdus, kad LLM pateiktų reikiamus rezultatus. Diegdami LLM gamybinėje aplinkoje galite rinktis skirtingų tipų modelius, išmokytus skirtingu mastu, kurių sudėtingumas, kaina ir kokybė skiriasi. Štai keli skirtingi būdai:

- **Užklausų formulavimas naudojant kontekstą**. Idėja – pateikti pakankamai konteksto užklausoje, kad gautumėte reikiamus atsakymus.

- **Paieška papildytas generavimas (RAG)**. Pavyzdžiui, jūsų duomenys gali būti duomenų bazėje arba žiniatinklio galiniame punkte. Kad šie duomenys ar jų dalis būtų įtraukti teikiant užklausą, galite gauti reikiamus duomenis ir įtraukti juos į naudotojo užklausą.

- **Tikslintas modelis**. Šiuo atveju modelį papildomai išmokėte naudodami savo duomenis, todėl jis tiksliau ir geriau atliepia jūsų poreikius, tačiau tai gali brangiai kainuoti.

![LLM diegimas](../../../translated_images/lt/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Vaizdo šaltinis: [Keturi būdai, kaip įmonės diegia LLM | „Fiddler AI“ tinklaraštis](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Užklausų formulavimas naudojant kontekstą

Iš anksto išmokyti LLM puikiai atlieka bendro pobūdžio natūraliosios kalbos užduotis net ir tada, kai pateikiama trumpa užklausa, pavyzdžiui, sakinys, kurį reikia užbaigti, arba klausimas – tai vadinamasis mokymasis „be pavyzdžių“ („zero-shot“).

Tačiau kuo išsamiau naudotojas suformuluoja užklausą, pateikdamas išsamų prašymą ir pavyzdžių – kontekstą, – tuo tikslesnis ir naudotojo lūkesčius labiau atitinkantis bus atsakymas. Jei užklausoje pateikiamas tik vienas pavyzdys, tai vadinama mokymusi „su vienu pavyzdžiu“ („one-shot“), o jei pateikiami keli pavyzdžiai – mokymusi „su keliais pavyzdžiais“ („few-shot“).
Užklausų formulavimas naudojant kontekstą yra ekonomiškiausias būdas pradėti.

### Paieška papildytas generavimas (RAG)

LLM trūkumas tas, kad atsakymams generuoti jie gali naudoti tik tuos duomenis, kurie buvo panaudoti juos mokant. Tai reiškia, kad jie nežino nieko apie faktus, įvykusius po mokymo, ir negali pasiekti neviešos informacijos (pavyzdžiui, įmonės duomenų.).
Šią problemą galima išspręsti naudojant RAG – metodą, kuris papildo užklausą išorinių duomenų dokumentų dalimis, atsižvelgiant į užklausos ilgio apribojimus. Tai galima atlikti naudojant vektorių duomenų bazių įrankius, (pavyzdžiui, [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) kurie iš įvairių iš anksto apibrėžtų duomenų šaltinių atrenka naudingas dalis ir įtraukia jas į užklausos kontekstą.

Šis metodas labai naudingas, kai įmonė neturi pakankamai duomenų, laiko ar išteklių LLM tikslinti, bet vis tiek nori pagerinti modelio našumą atliekant konkrečią užduotį ir sumažinti haliucinuotų, pasenusių ar nepagrįstų atsakymų riziką.

### Tikslintas modelis

Tikslinimas – tai procesas, kuriame taikomas perkėlimo mokymasis, kad modelis būtų „pritaikytas“ tolesnei užduočiai arba konkrečiai problemai spręsti. Kitaip nei mokantis iš kelių pavyzdžių ir naudojant RAG, šiuo atveju sukuriamas naujas modelis su atnaujintais svoriais ir poslinkiais. Tam reikia mokymo pavyzdžių rinkinio, kurį sudaro viena įvestis (užklausa) ir su ja susieta išvestis (užbaigimas).
Šį metodą verta rinktis, jei:

- **naudojami mažesni, konkrečiai užduočiai skirti modeliai**. Įmonė nori tikslinti mažesnį modelį siaurai užduočiai, užuot nuolat teikusi užklausas didesniam pažangiausiam modeliui. Taip gaunamas ekonomiškesnis ir greitesnis sprendimas.

- **atsižvelgiama į delsą**. Delsa yra svarbi konkrečiu naudojimo atveju, todėl negalima naudoti labai ilgų užklausų arba pavyzdžių, iš kurių modelis turėtų mokytis, skaičius viršija užklausos ilgio apribojimą.

- **pritaikomas stabilus elgesys**. Įmonė turi daug kokybiškų pavyzdžių ir nori, kad modelis nuosekliai laikytųsi užduoties šablono, išvesties formato, tono ar konkrečiai sričiai būdingo stiliaus. Jei pagrindinė problema yra nauji faktai arba dažnai kintanti privati informacija, vietoj pasikliovimo vien modelio tikslinimu naudokite RAG.

### Išmokytas modelis

LLM mokymas nuo nulio neabejotinai yra sunkiausias ir sudėtingiausias pasirinkimas – jam reikia milžiniško duomenų kiekio, kvalifikuotų specialistų ir tinkamos skaičiavimo galios. Šią galimybę reikėtų svarstyti tik tada, kai įmonė turi konkrečiai sričiai skirtą naudojimo atvejį ir daug tos srities duomenų.

## Žinių patikrinimas

Koks būdas galėtų padėti pagerinti LLM užbaigimo rezultatus?

1. Užklausų formulavimas naudojant kontekstą
1. RAG
1. Tikslintas modelis

A: padėti gali visi trys būdai. Norėdami greitai pagerinti rezultatus, pradėkite nuo užklausų formulavimo ir konteksto, o kai modeliui reikia naujausių faktų arba privačių įmonės duomenų, naudokite RAG. Rinkitės tikslinimą, jei turite pakankamai kokybiškų pavyzdžių ir norite, kad modelis nuosekliai laikytųsi užduoties, formato, tono ar konkrečios srities šablono.

## 🚀 Iššūkis

Sužinokite daugiau, kaip galite [naudoti RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) savo įmonėje.

## Puikiai padirbėta! Tęskite mokymąsi

Baigę šią pamoką, peržiūrėkite mūsų [generatyvinio DI mokymosi rinkinį](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite savo žinias apie generatyvinį DI!

Pereikite prie 3 pamokos, kurioje aptarsime, kaip [atsakingai kurti naudojant generatyvinį DI](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->