[![Atvirojo kodo modeliai](../../../translated_images/lt/16-lesson-banner.6b56555e8404fda1.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/CuICgfuHFSg?si=x8SpFRUsIxM9dohN)

## Įvadas

Atvirojo kodo LLM pasaulis yra jaudinantis ir nuolat kinta. Šioje pamokoje siekiama išsamiai apžvelgti atvirojo kodo modelius. Jei ieškote informacijos apie tai, kuo patentuoti modeliai skiriasi nuo atvirojo kodo modelių, pereikite prie [pamokos „Įvairių LLM tyrinėjimas ir palyginimas“](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst). Šioje pamokoje taip pat aptarsime tikslinimą, tačiau išsamesnį paaiškinimą rasite [pamokoje „LLM tikslinimas“](../18-fine-tuning/README.md?WT.mc_id=academic-105485-koreyst).

## Mokymosi tikslai

- Suprasti atvirojo kodo modelius
- Suprasti darbo su atvirojo kodo modeliais privalumus
- Susipažinti su atvirais modeliais, prieinamais Hugging Face ir Microsoft Foundry modelių kataloge

## Kas yra atvirojo kodo modeliai?

Atvirojo kodo programinė įranga atliko itin svarbų vaidmenį technologijų plėtroje įvairiose srityse. Atvirojo kodo iniciatyva (OSI) apibrėžė [10 programinės įrangos kriterijų](https://web.archive.org/web/20241126001143/https://opensource.org/osd?WT.mc_id=academic-105485-koreyst) kad programinė įranga būtų priskiriama atvirojo kodo programinei įrangai. Pirminis kodas turi būti viešai prieinamas pagal OSI patvirtintą licenciją.

Nors LLM kūrimas turi panašumų su programinės įrangos kūrimu, šie procesai nėra visiškai vienodi. Dėl to bendruomenėje daug diskutuojama apie atvirojo kodo apibrėžimą LLM kontekste. Kad modelis atitiktų tradicinį atvirojo kodo apibrėžimą, viešai turėtų būti prieinama ši informacija:

- Modeliui mokyti naudoti duomenų rinkiniai.
- Visi mokymo metu naudoti modelio svoriai.
- Vertinimo kodas.
- Tikslinimo kodas.
- Visi modelio svoriai ir mokymo metrikos.

Šiuo metu šiuos kriterijus atitinka tik keli modeliai. Vienas jų – [Allen Institute for Artificial Intelligence sukurtas OLMo modelis (AllenAI)](https://huggingface.co/allenai/OLMo-7B?WT.mc_id=academic-105485-koreyst) kuris priklauso šiai kategorijai.

Toliau šioje pamokoje modelius vadinsime „atvirais modeliais“, nes rašymo metu jie gali neatitikti pirmiau išvardytų kriterijų.

## Atvirų modelių privalumai

**Labai lengvai pritaikomi** – Kadangi atviri modeliai pateikiami su išsamia informacija apie jų mokymą, tyrėjai ir kūrėjai gali keisti vidinę modelio struktūrą. Taip galima kurti labai specializuotus modelius, tikslintus konkrečiai užduočiai ar studijų sričiai. Pavyzdžiui, kodui generuoti, matematiniams veiksmams atlikti ar biologijai.

**Kaina** – Šių modelių naudojimo ir diegimo vieno žetono kaina yra mažesnė nei patentuotų modelių. Kuriant generatyvinio DI programas, verta įvertinti šių modelių našumo ir kainos santykį jūsų naudojimo atveju.

![Modelių kaina](../../../translated_images/lt/model-price.3f5a3e4d32ae00b4.webp?WT.mc_id=academic-105485-koreyst)
Šaltinis: Artificial Analysis

**Lankstumas** – Dirbant su atvirais modeliais galima lanksčiai rinktis skirtingus modelius arba juos derinti. Pavyzdžiui, [HuggingChat Assistants ](https://huggingface.co/chat?WT.mc_id=academic-105485-koreyst) leidžia naudotojui pasirinkti naudojamą modelį tiesiogiai naudotojo sąsajoje:

![Pasirinkti modelį](../../../translated_images/lt/choose-model.f095d15bbac92214.webp?WT.mc_id=academic-105485-koreyst)

## Susipažinkime su įvairiais atvirais modeliais

### Llama 2

[LLama2](https://huggingface.co/meta-llama?WT.mc_id=academic-105485-koreyst), Meta sukurtas atviras modelis, optimizuotas pokalbiais grįstoms programoms. Taip yra dėl jo tikslinimo metodo, kuriam pasitelktas didelis kiekis dialogų ir žmonių atsiliepimų. Taikant šį metodą, modelis pateikia daugiau rezultatų, atitinkančių žmonių lūkesčius, todėl naudotojų patirtis yra geresnė.

Keletas patikslintų Llama versijų pavyzdžių: [Japanese Llama](https://huggingface.co/elyza/ELYZA-japanese-Llama-2-7b?WT.mc_id=academic-105485-koreyst), specializuojasi japonų kalboje, o [Llama Pro](https://huggingface.co/TencentARC/LLaMA-Pro-8B?WT.mc_id=academic-105485-koreyst)yra patobulinta bazinio modelio versija.

### Mistral

[Mistral](https://huggingface.co/mistralai?WT.mc_id=academic-105485-koreyst) yra atviras modelis, kuriame daug dėmesio skiriama dideliam našumui ir efektyvumui. Jame taikomas ekspertų mišinio metodas, kai į vieną sistemą sujungiama grupė specializuotų ekspertinių modelių, o pagal įvestį parenkami tam tikri modeliai. Taip skaičiavimai atliekami efektyviau, nes modeliai apdoroja tik tas įvestis, kurioms yra specializuoti.

Keletas patikslintų Mistral versijų pavyzdžių: [BioMistral](https://huggingface.co/BioMistral/BioMistral-7B?text=Mon+nom+est+Thomas+et+mon+principal?WT.mc_id=academic-105485-koreyst), skirtas medicinos sričiai, ir [OpenMath Mistral](https://huggingface.co/nvidia/OpenMath-Mistral-7B-v0.1-hf?WT.mc_id=academic-105485-koreyst), atliekantis matematinius skaičiavimus.

### Falcon

[Falcon](https://huggingface.co/tiiuae?WT.mc_id=academic-105485-koreyst) yra Technology Innovation Institute sukurtas LLM (**TII**). Falcon-40B buvo mokytas naudojant 40 milijardų parametrų ir, kaip įrodyta, veikia geriau nei GPT-3, sunaudodamas mažiau skaičiavimo išteklių. Taip yra dėl naudojamų FlashAttention algoritmo ir kelių užklausų dėmesio mechanizmo, kurie leidžia sumažinti atminties poreikį išvadų generavimo metu. Dėl trumpesnio išvadų generavimo laiko Falcon-40B tinka pokalbių programoms.

Keletas patikslintų Falcon versijų pavyzdžių: [OpenAssistant](https://huggingface.co/OpenAssistant/falcon-40b-sft-top1-560?WT.mc_id=academic-105485-koreyst), atvirais modeliais paremtas asistentas, ir [GPT4ALL](https://huggingface.co/nomic-ai/gpt4all-falcon?WT.mc_id=academic-105485-koreyst), kurio našumas didesnis nei bazinio modelio.

## Kaip pasirinkti

Nėra vieno teisingo atsakymo, kokį atvirą modelį pasirinkti. Pradėti galima nuo Microsoft Foundry modelių katalogo filtravimo pagal užduotį funkcijos. Ji padės suprasti, kokioms užduotims modelis buvo mokytas. Hugging Face taip pat tvarko LLM lyderių lentelę, kurioje pagal tam tikras metrikas pateikiami geriausius rezultatus rodantys modeliai.

Norint palyginti skirtingų tipų LLM, [Artificial Analysis](https://artificialanalysis.ai/?WT.mc_id=academic-105485-koreyst) taip pat yra puikus šaltinis:

![Modelių kokybė](../../../translated_images/lt/model-quality.aaae1c22e00f7ee1.webp?WT.mc_id=academic-105485-koreyst)
Šaltinis: Artificial Analysis

Jei dirbate su konkrečiu naudojimo atveju, gali būti naudinga ieškoti patikslintų versijų, skirtų tai pačiai sričiai. Taip pat verta išbandyti kelis atvirus modelius ir įvertinti, ar jų veikimas atitinka jūsų ir naudotojų lūkesčius

## Tolesni žingsniai

Geriausia atvirų modelių savybė – su jais galima pradėti dirbti gana greitai. Peržiūrėkite [Microsoft Foundry modelių katalogą](https://ai.azure.com?WT.mc_id=academic-105485-koreyst), kuriame yra speciali Hugging Face kolekcija su čia aptartais modeliais.

## Mokymasis čia nesibaigia – tęskite kelionę

Baigę šią pamoką, peržiūrėkite mūsų [generatyvinio DI mokymosi kolekciją](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite savo generatyvinio DI žinias!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->