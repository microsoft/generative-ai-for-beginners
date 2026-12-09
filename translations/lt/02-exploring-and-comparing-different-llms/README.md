# Tyrinėjame ir lyginame skirtingus LLM modelius

[![Tyrinėjame ir lyginame skirtingus LLM modelius](../../../translated_images/lt/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Spustelėkite aukščiau esančią nuotrauką, kad peržiūrėtumėte šios pamokos vaizdo įrašą_

Ankstesnėje pamokoje matėme, kaip Generatyvioji DI keičia technologijų kraštovaizdį, kaip veikia dideli kalbos modeliai (LLM) ir kaip verslas – mūsų startuolis – gali juos pritaikyti savo atvejams ir augti! Šiame skyriuje lyginsime ir palyginsime skirtingų tipų didelius kalbos modelius (LLM), kad suprastume jų privalumus ir trūkumus.

Kitas žingsnis mūsų startuolio kelionėje yra pažvelgti į dabartinį LLM kraštovaizdį ir suprasti, kurie iš jų yra tinkami mūsų naudojimo atvejui.

## Įvadas

Šioje pamokoje aptarsime:

- Skirtingus LLM tipus dabartiniame kraštovaizdyje.
- Kaip testuoti, iteruoti ir lyginti skirtingus modelius jūsų naudojimo atvejui Azure aplinkoje.
- Kaip diegti LLM.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Pasirinkti tinkamą modelį savo naudojimo atvejui.
- Suprasti, kaip testuoti, iteruoti ir tobulinti modelio veikimą.
- Žinoti, kaip verslai diegia modelius.

## Suprasti skirtingus LLM tipus

LLM gali būti skirtingai klasifikuojami pagal jų architektūrą, mokymo duomenis ir naudojimo atvejį. Šių skirtumų supratimas padės mūsų startuoliui pasirinkti tinkamą modelį konkrečiai situacijai ir suprasti, kaip testuoti, iteruoti ir tobulinti našumą.

Yra daug skirtingų LLM modelių tipų, o jūsų modelio pasirinkimas priklauso nuo to, kam juos planuojate naudoti, jūsų duomenų, kiek esate pasirengę mokėti ir pan.

Priklausomai nuo to, ar norite naudoti modelius tekstui, garsui, vaizdo įrašams, vaizdų generavimui ir pan., galite pasirinkti skirtingo tipo modelį.

- **Garsas ir kalbos atpažinimas**. Whisper tipo modeliai vis dar yra naudingi bendrai paskirčiai skirti kalbos atpažinimo modeliai, tačiau gamyboje dabar taip pat naudojami naujesni kalbos į tekstą modeliai, tokie kaip `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, ir diarizacijos variantai. Įvertinkite kalbų aprėptį, diarizaciją, realaus laiko palaikymą, delsą ir kainą jūsų scenarijui. Daugiau sužinokite [OpenAI kalbos į tekstą dokumentacijoje](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Vaizdų generavimas**. DALL-E ir Midjourney yra gerai žinomi vaizdų generavimo variantai, tačiau dabartinės OpenAI vaizdų API labiausiai orientuojasi į GPT vaizdų modelius, tokius kaip `gpt-image-2`, o taip pat dažnai naudojamos Stable Diffusion, Imagen, Flux ir kitos modelių šeimos. Palyginkite užklausų laikymąsi, redagavimo palaikymą, stiliaus valdymą, saugumo reikalavimus ir licencijavimą. Daugiau informacijos rasite [OpenAI vaizdų generavimo gairėse](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) ir 9 skyriuje.

- **Teksto generavimas**. Teksto modeliai dabar apima pažangius, samprotavimo, mažos delsos ir atviro svorio modelius. Dabartiniai pavyzdžiai yra OpenAI GPT-5.x modeliai, Anthropic Claude 4.x modeliai, Google Gemini 3.x modeliai, Meta Llama 4 modeliai ir Mistral modeliai. Nerenkite tik pagal išleidimo datą ar kainą; palyginkite užduoties kokybę, delsą, konteksto langą, įrankių naudojimą, saugumo elgesį, regioninę prieinamumą ir bendrą kainą. [Microsoft Foundry modelių katalogas](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) yra gera vieta lyginti Azure prieinamus modelius.

- **Daugiapoliškumas**. Daugelis dabartinių modelių gali apdoroti ne tik tekstą. Kai kurie priima vaizdo, garso ar vaizdo įrašų įėjimus; kai kurie gali kviesti įrankius; specializuoti modeliai gali generuoti vaizdus, garsą ar vaizdo įrašus. Pavyzdžiui, dabartiniai OpenAI modeliai palaiko tekstą ir vaizdų įvestį, Gemini modeliai gali palaikyti tekstą, kodą, vaizdą, garsą ir vaizdo įrašą priklausomai nuo varianto, o Llama 4 Scout ir Maverick yra atviro svorio natūraliai daugiamodaliniai modeliai. Visada patikrinkite kiekvieno modelio kortelę dėl palaikomų įėjimo ir išėjimo modalių prieš naudodami jį darbo procese.

Pasirinkdami modelį gaunate kai kurias pagrindines galimybes, tačiau jos gali nepakakti. Dažnai turite įmonės specifinius duomenis, apie kuriuos kažkaip reikia pranešti LLM. Yra keletas skirtingų būdų tai padaryti, apie kuriuos daugiau sužinosite būsimuose skyriuose.

### Pagrindiniai modeliai prieš LLM

Terminas Pagrindinis Modelis buvo [įvestas Stanfordo tyrėjų](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) ir apibrėžiamas kaip DI modelis, atitinkantis tam tikrus kriterijus, tokius kaip:

- **Jie mokomi nenurodytuoju arba savarankišku mokymusi**, tai reiškia, kad jie mokomi nepažymėtais daugiamodaliais duomenimis ir nereikalauja žmogaus anotacijų ar žymėjimo mokymosi procese.
- **Tai labai dideli modeliai**, pagrįsti labai giliais neuroniniais tinklais, mokytais naudojant milijardus parametrų.
- **Paprastai skirti tarnauti kaip „pagrindas“ kitiems modeliams**, reiškiantys, kad juos galima naudoti kaip pradinį tašką kitiems modeliui kurti, pritaikant (fine-tuning).

![Pagrindiniai modeliai prieš LLM](../../../translated_images/lt/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Paveikslėlio šaltinis: [Essential Guide to Foundation Models and Large Language Models | by Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Kad dar labiau paaiškintume šį skirtumą, pasižiūrėkime į ChatGPT kaip istorijinį pavyzdį. Ankstesnės ChatGPT versijos naudojo GPT-3.5 kaip pagrindinį modelį. OpenAI tada naudojo su pokalbiais susijusius duomenis ir suderinimo technikas, kad sukurtų pritaikytą versiją, kuri geriau veikė pokalbių scenarijuose, tokiuose kaip chatbotai. Šiuolaikinės DI paslaugos dažnai perjungia kelių modelių variantus, todėl paslaugos pavadinimas ir pagrindinio modelio pavadinimas ne visada sutampa.

![Pagrindinis modelis](../../../translated_images/lt/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Paveikslėlio šaltinis: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Atviro svorio / atviro kodo prieš savininkinius modelius

Kitas būdas kategorizuoti LLM yra pagal tai, ar jie yra atviro svorio, atviro kodo ar savininkiniai.

Atviro kodo ir atviro svorio modeliai leidžia modelio artefaktus peržiūrėti, atsisiųsti ar pritaikyti, tačiau jų licencijos skiriasi. Kai kurie yra visiškai atviro kodo, kiti yra atviro svorio modeliai su naudojimo apribojimais. Jie naudingi, kai verslui reikia daugiau kontrolės diegimo, duomenų lokalumo, kainos ar pritaikymo srityse. Tačiau komandos vis tiek turi peržiūrėti licencijos sąlygas, aptarnavimo išlaidas, priežiūrą, saugumo atnaujinimus bei vertinimo kokybę prieš naudodamosi gamyboje. Pavyzdžiai – [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), kai kurie [Mistral modeliai](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst) ir daug modelių, talpinamų [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Savininkiniai modeliai priklauso ir yra talpinami paslaugų tiekėjo. Šie modeliai dažnai optimizuoti valdomam gamybiniam naudojimui ir gali pasiūlyti stiprią pagalbą, saugumo sistemas, įrankių integraciją ir mastelį. Tačiau klientai paprastai negali tikrinti ar modifikuoti modelio svorių ir turi peržiūrėti paslaugų teikėjo sąlygas dėl privatumo, duomenų išlaikymo, atitikimo reikalavimams ir priimtino naudojimo. Pavyzdžiai apima [OpenAI modelius](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst) ir [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Įdėinių prieš vaizdų generavimą prieš teksto ir kodo generavimą

LLM taip pat galima klasifikuoti pagal generuojamą išvestį.

Įdėjiniai yra modelių rinkinys, galintis paversti tekstą į skaitmeninę formą, vadinamą įdėtiniu, kuri yra skaitmeninė įvesto teksto reprezentacija. Įdėjiniai palengvina mašinoms suprasti žodžių ar sakinių tarpusavio ryšius ir gali būti naudojami kaip įėjimai kitiems modeliams, pavyzdžiui, klasifikavimo ar klasterizavimo modeliams, kurie geriau veikia su skaitmeniniais duomenimis. Įdėjiniai dažnai naudojami perdavimo mokyme, kai modelis kuriamas tarpinei užduočiai, kuriose yra daug duomenų, o modelio svoriai (įdėjiniai) vėliau pakartotinai naudojami kitoms užduotims. Šios kategorijos pavyzdys yra [OpenAI įdėjiniai](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Įdėjinys](../../../translated_images/lt/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Vaizdų generavimo modeliai generuoja vaizdus. Šie modeliai dažnai naudojami vaizdų redagavimui, sintezei ir vertimui. Jie dažnai apmokyti dideliuose vaizdų duomenų rinkiniuose, tokiuose kaip [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), ir gali generuoti naujus vaizdus arba redaguoti esamus vaizdus naudojant įkrentinį piešimą, super-riskią ir spalvų pritaikymą. Pavyzdžiai yra [GPT vaizdų modeliai](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [Stable Diffusion modeliai](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst) ir Imagen modeliai.

![Vaizdų generavimas](../../../translated_images/lt/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Teksto ir kodo generavimo modeliai generuoja tekstą arba kodą. Jie dažnai naudojami teksto santraukai, vertimui ir atsakymams į klausimus. Teksto generavimo modeliai dažnai mokomi dideliuose tekstiniuose duomenų rinkiniuose, tokiuose kaip [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), ir gali generuoti naują tekstą arba atsakyti į klausimus. Kodo generavimo modeliai, tokie kaip [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), dažnai mokomi dideliuose kodų duomenų rinkiniuose, pavyzdžiui, iš GitHub, ir gali generuoti naują kodą arba taisyti esamus klaidas.

![Teksto ir kodo generavimas](../../../translated_images/lt/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Encoder-Decoder prieš tik Decoder

Kalbant apie skirtingų LLM architektūrų tipus, naudokime analogiją.

Įsivaizduokite, kad jūsų vadovas pavedė jums sukurti testą studentams. Turite du kolegas: vienas kuria turinį, kitas jį peržiūri.

Turinį kuriantis kolega yra kaip tik decoder modelis: jis gali pažiūrėti į temą, matyti, ką jau parašėte, ir toliau generuoti turinį remdamasis kontekstu. Jie labai geri rašantys patrauklų ir informatyvų turinį, bet ne visada yra geriausias pasirinkimas, kai užduotis yra tik klasifikuoti, rasti ar koduoti informaciją. Decoder modelių šeima apima GPT ir Llama modelius.

Peržiūrintis kolega yra kaip encoder modelis, jis žiūri į parašytą kursą ir atsakymus, pastebi santykius ir supranta kontekstą, bet nėra geras generuoti turinį. Encoder modelio pavyzdys būtų BERT.

Įsivaizduokite, kad turime asmenį, kuris gali kurti ir peržiūrėti testą – tai yra Encoder-Decoder modelis. Pavyzdžiai būtų BART ir T5.

### Paslauga prieš Modelį

Dabar pakalbėkime apie skirtumą tarp paslaugos ir modelio. Paslauga yra produktas, siūlomas debesų paslaugų teikėjo, dažnai sudarytas iš modelių, duomenų ir kitų komponentų. Modelis yra paslaugos pagrindas, dažniausiai pagrindinis modelis, pavyzdžiui, LLM.

Paslaugos dažnai optimizuotos gamybiniam naudojimui ir yra lengviau naudojamos nei modeliai, per grafinę vartotojo sąsają. Tačiau paslaugos ne visada yra nemokamos ir gali reikalauti prenumeratos arba mokėjimo mainais už paslaugos savininko įrangos ir išteklių naudojimą, išlaidų optimizavimą ir lengvą mastelį. Paslaugos pavyzdys yra [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), kuri siūlo mokėjimą pagal naudojimą, t. y. vartotojai mokami proporcingai naudoto paslaugos kiekiui. Azure OpenAI Service taip pat suteikia įmonių klasės saugumą ir atsakingos DI sistemą, kurios viršuje yra modelių galimybės.

Modeliai yra neuroninių tinklų artefaktai: parametrai, svoriai, architektūra, tokenizatorius ir palaikanti konfigūracija. Modelio paleidimas vietoje arba privačioje aplinkoje reikalauja tinkamos aparatūros, aptarnavimo infrastruktūros, stebėjimo bei suderinamos atviro kodo/atviro svorio licencijos arba komercinės licencijos. Atviro svorio modelius, tokius kaip Llama 4 arba Mistral modelius, galima diegti savarankiškai, bet vis tiek reikia skaičiavimo galios ir veiklos ekspertizės.

## Kaip testuoti ir iteruoti su skirtingais modeliais, kad suprasti našumą Azure

Kai mūsų komanda ištirs dabartinį LLM kraštovaizdį ir išrinks kelis gerus kandidatus savo scenarijams, kitas žingsnis yra juos išbandyti savo duomenyse ir darbo krūvyje. Tai iteracinis procesas, atliekamas eksperimento ir matavimo būdu.
Dauguma modelių, kuriuos minėjome ankstesniuose paragrafuose (OpenAI modeliai, atviro svorio modeliai, tokie kaip Llama 4 ir Mistral, ir Hugging Face modeliai) yra prieinami [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), anksčiau žinomas kaip Azure AI Studio/Azure AI Foundry, yra bendra Azure platforma DI programų ir agentų kūrimui. Ji padeda kūrėjams valdyti gyvenimo ciklą nuo eksperimentavimo ir vertinimo iki diegimo, stebėjimo ir valdymo. Microsoft Foundry modelių katalogas leidžia naudotojui:

- Rasti dominančius pagrindinius modelius kataloge, įskaitant Azure siūlomus ir partnerių bei bendruomenės modelius. Galite filtruoti pagal užduotį, tiekėją, licenciją, diegimo parinktį ar pavadinimą.

![Modelių katalogas](../../../translated_images/lt/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Peržiūrėti modelio kortelę, įskaitant išsamią paskirtys aprašymą ir mokymosi duomenis, kodo pavyzdžius ir vertinimo rezultatus vidinėje vertinimo bibliotekoje.

![Modelio kortelė](../../../translated_images/lt/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Palyginti etaloninius rezultatus tarp modelių ir pramonėje prieinamų duomenų rinkinių, kad įvertintumėte, kuris geriausiai atitinka verslo scenarijų, per [Model Benchmarks](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) skiltį.

![Modelių etalonai](../../../translated_images/lt/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Pritaikyti palaikomus modelius pagal savo mokymo duomenis, kad pagerintumėte modelio našumą specifinėje darbo apkrovoje, pasinaudodami Microsoft Foundry eksperimentavimo ir sekimo galimybėmis.

![Modelio pritaikymas](../../../translated_images/lt/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Diegti originalų iš anksto apmokytą modelį arba pritaikytą versiją į nuotolinį realaus laiko prognozavimo tašką, naudojant valdomą skaičiavimą arba serverless diegimo parinktis, kad programos galėtų jį naudoti.

![Modelio diegimas](../../../translated_images/lt/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Ne visi kataloge esantys modeliai šiuo metu yra prieinami fine-tuninimui ir/ar mokėjimui už naudojimą. Išsamiau apie modelio galimybes ir apribojimus žr. modelio kortelėje.

## LLM rezultatų gerinimas

Mūsų startuolio komanda išbandė įvairius LLM tipus ir debesų platformą (Microsoft Foundry), kuri leidžia mums palyginti skirtingus modelius, įvertinti juos testiniuose duomenyse, pagerinti našumą ir paskirstyti juos sprendimų taškuose.

Bet kada verta svarstyti modelio fine-tuninimą vietoje naudoti jau iš anksto apmokytą modelį? Ar yra kitų būdų patobulinti modelio našumą specifinėse užduotyse?

Verslas gali naudoti keletą skirtingų metodų, kad gautų reikiamus rezultatus iš LLM. Diegiant LLM gamyboje galima pasirinkti skirtingus modelius su skirtingu apmokymo laipsniu, skirtingu sudėtingumo, sąnaudų ir kokybės lygiu. Štai keletas skirtingų požiūrių:

- **Prašymo inžinerija su kontekstu**. Idėja – pateikti pakankamai konteksto prašyme, kad gautumėte reikiamus atsakymus.

- **Ištraukomasi paremta generacija (RAG)**. Jūsų duomenys gali būti duomenų bazėje ar žiniatinklio taške, pvz., kad užtikrintumėte, kad šie duomenys ar jų dalis yra įtraukti prašymo metu, galite paimti atitinkamus duomenis ir įtraukti juos į naudotojo prašymą.

- **Fine-tunintas modelis**. Čia modelis yra toliau apmokytas jūsų duomenimis, todėl jis tampa tikslesnis ir jautresnis jūsų poreikiams, bet gali būti brangus.

![LLM diegimas](../../../translated_images/lt/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Nuotraukos šaltinis: [Four Ways that Enterprises Deploy LLMs | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Prašymo inžinerija su kontekstu

Iš anksto apmokyti LLM puikiai veikia bendrose natūralios kalbos užduotyse, net ir naudojant trumpą prašymą, pavyzdžiui, pabaigti sakinį ar užduoti klausimą – taip vadinamą „zero-shot“ mokymą.

Tačiau kuo daugiau naudotojas gali sukonkretinti savo užklausą, pateikdamas detalų prašymą ir pavyzdžius – Kontekstą – tuo tikslesnis ir arčiau naudotojo lūkesčių bus atsakymas. Tokiu atveju kalbame apie „one-shot“ mokymą, jei prašymas turi tik vieną pavyzdį, arba „few-shot“ mokymą, jei pavyzdžių yra keli.
Prašymo inžinerija su kontekstu yra ekonomiškiausias būdas pradėti.

### Ištraukomasi paremta generacija (RAG)

LLM turi ribotumą – jie gali naudoti tik tuos duomenis, kurie buvo naudojami mokymui, generuodami atsakymus. Tai reiškia, kad jie nežino apie faktus, įvykusius po jų mokymo proceso, ir negali pasiekti ne viešos informacijos (pvz., įmonės duomenų).
Tai galima išspręsti naudojant RAG – techniką, kuri papildomai įtraukia išorinius duomenis kaip dokumentų fragmentus, atsižvelgiant į prašymo ilgio ribas. Šią funkciją palaiko Vektorinės duomenų bazės įrankiai (pvz., [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)), kurie surenka naudingus fragmentus iš įvairių iš anksto nustatytų duomenų šaltinių ir prideda juos prie prašymo konteksto.

Ši technika yra labai naudinga, kai verslas neturi pakankamai duomenų, laiko ar išteklių fine-tuninti LLM, bet vis tiek nori pagerinti našumą konkrečiam uždaviniui ir sumažinti hallucinuotų, pasenusių ar nepagrįstų atsakymų riziką.

### Fine-tunintas modelis

Fine-tuninimas yra procesas, kuris pasinaudoja perkeliamuoju mokymu adaptuoti modelį specifinei užduočiai arba problemai spręsti. Skirtingai nuo few-shot mokymo ir RAG, tai sukuria naują modelį su atnaujintais svoriais ir posvoriais. Tam reikalingas rinkinys mokymo pavyzdžių, sudarytas iš vieno įvesties elemento (prašo) ir jam priskirto išėjimo (užbaigimo).
Tai būtų pageidaujamas būdas, jei:

- **Naudojate mažesnius, užduočiai skirtus modelius**. Verslas norėtų fine-tuninti mažesnį modelį siaurai užduočiai vietoje nuolat naudoti didesnį modelį, gaunant ekonomiškesnį ir greitesnį sprendimą.

- **Svarstote vėlavimo laiką**. Vėlavimas yra svarbus konkrečiam panaudojimui, todėl negalima naudoti labai ilgų prašymų arba pavyzdžių kiekis, kurį modelis turėtų išmokti, neatitinka prašymo ilgio ribos.

- **Adaptuojate nuoseklų elgesį**. Verslas turi daug aukštos kokybės pavyzdžių ir nori, kad modelis nuosekliai sektų užduoties modelį, išvesties formatą, toną ar domenui būdingą stilių. Jei pagrindinė problema yra švieži faktai arba dažnai kintanti privataus pobūdžio informacija, vietoje vien tik fine-tuningo naudokite RAG.

### Apmokytas modelis

LLM apmokymas nuo nulio yra be abejo pats sudėtingiausias ir sudėtingiausias būdas, reikalaujantis milžiniškų duomenų kiekių, kvalifikuotų išteklių ir tinkamos skaičiavimo galios. Ši parinktis turėtų būti svarstoma tik tada, kai verslas turi domenui būdingą panaudojimo atvejį ir didelį domeno duomenų kiekį.

## Žinių patikra

Koks galėtų būti geras būdas pagerinti LLM užbaigimo rezultatus?

1. Prašymo inžinerija su kontekstu
1. RAG
1. Fine-tunintas modelis

A: Visi trys gali padėti. Pradėkite nuo prašymo inžinerijos ir konteksto greitiems patobulinimams, o RAG naudokite, kai modeliui reikalingi dabartiniai faktai ar privatūs verslo duomenys. Pasirinkite fine-tuning, kai turite pakankamai aukštos kokybės pavyzdžių ir reikia, kad modelis nuosekliai sektų užduotį, formatą, toną ar domeno modelį.

## 🚀 Iššūkis

Sužinokite daugiau, kaip galite [naudoti RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) savo verslui.

## Puikus darbas, tęsiate mokymąsi

Baigę šią pamoką, peržiūrėkite mūsų [Generatyvios AI mokymosi rinkinį](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst), kad toliau gerintumėte savo žinias apie Generatyvų AI!

Pereikite į 3 pamoką, kur aptarsime, kaip [atsakingai kurti su Generatyvios AI](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->