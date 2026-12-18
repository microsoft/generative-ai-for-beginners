# Paieškos programų kūrimas

[![Įvadas į generatyvinį DI ir didžiuosius kalbos modelius](../../../translated_images/lt/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Spustelėkite aukščiau esantį vaizdą, kad peržiūrėtumėte šios pamokos vaizdo įrašą_

Didieji kalbos modeliai (LLM) naudojami ne tik pokalbių robotams ir tekstui generuoti. Naudojant įterpinius taip pat galima kurti paieškos programas. Įterpiniai – tai skaitinės duomenų reprezentacijos, dar vadinamos vektoriais, kurias galima naudoti semantinei duomenų paieškai.

Šioje pamokoje sukursite paieškos programą mūsų švietimo startuoliui. Tai ne pelno siekianti organizacija, teikianti nemokamą išsilavinimą besivystančių šalių mokiniams. Mūsų startuolis turi daug „YouTube“ vaizdo įrašų, kuriuos mokiniai gali naudoti norėdami mokytis apie DI. Norime sukurti paieškos programą, kuri leistų mokiniams rasti „YouTube“ vaizdo įrašą įvedus klausimą.

Pavyzdžiui, mokinys galėtų įvesti „Kas yra Jupyter Notebooks?“ arba „Kas yra Azure ML?“, o paieškos programa pateiktų su klausimu susijusių „YouTube“ vaizdo įrašų sąrašą. Dar geriau – programa pateiktų nuorodą į tą vaizdo įrašo vietą, kurioje atsakoma į klausimą.

## Įvadas

Šioje pamokoje aptarsime:

- Semantinę ir raktažodžių paiešką.
- Kas yra teksto įterpiniai.
- Teksto įterpinių indekso kūrimą.
- Paiešką teksto įterpinių indekse.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Atskirti semantinę paiešką nuo raktažodžių paieškos.
- Paaiškinti, kas yra teksto įterpiniai.
- Sukurti programą, kuri naudodama įterpinius ieško duomenų.

## Kodėl verta kurti paieškos programą?

Kurdami paieškos programą suprasite, kaip naudoti įterpinius duomenų paieškai. Taip pat išmoksite kurti paieškos programą, kuria mokiniai galės greitai rasti informaciją.

Pamokoje naudojamas „YouTube“ kanalo „Microsoft [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) “ vaizdo įrašų transkripcijų įterpinių indeksas. „AI Show“ – „YouTube“ kanalas, kuriame mokoma apie DI ir mašininį mokymąsi. Įterpinių indekse yra kiekvienos „YouTube“ transkripcijos įterpiniai, sukurti iki 2023 m. spalio mėn. Šį indeksą naudosite kurdami paieškos programą mūsų startuoliui. Paieškos programa pateikia nuorodą į tą vaizdo įrašo vietą, kurioje atsakoma į klausimą. Taip mokiniai gali greitai rasti jiems reikalingą informaciją.

Toliau pateiktas semantinės užklausos „ar galima naudoti rstudio su azure ml?“ pavyzdys. Peržiūrėkite „YouTube“ URL – jame yra laiko žyma, nukreipianti į vaizdo įrašo vietą, kurioje atsakoma į klausimą.

![Semantinė užklausa „ar galima naudoti rstudio su Azure ML“](../../../translated_images/lt/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Kas yra semantinė paieška?

Galbūt dabar svarstote, kas yra semantinė paieška. Semantinė paieška – tai paieškos būdas, kuriuo naudojama užklausos žodžių semantika arba reikšmė, kad būtų pateikti aktualūs rezultatai.

Štai semantinės paieškos pavyzdys. Tarkime, norite nusipirkti automobilį ir ieškote „mano svajonių automobilis“ – semantinė paieška supranta, kad jūs ne `dreaming` apie automobilį, o norite nusipirkti savo `ideal` automobilį. Semantinė paieška supranta jūsų ketinimą ir pateikia aktualius rezultatus. Alternatyva – `keyword search` paieška, kuri tiesiogine prasme ieškotų svajonių apie automobilius ir dažnai pateiktų nesusijusius rezultatus.

## Kas yra teksto įterpiniai?

[Teksto įterpiniai](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) yra teksto reprezentavimo būdas, naudojamas [natūralios kalbos apdorojime](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Teksto įterpiniai – tai semantinės skaitinės teksto reprezentacijos. Įterpiniai naudojami duomenims pateikti taip, kad mašinai būtų lengva juos suprasti. Teksto įterpiniams kurti yra daug modelių; šioje pamokoje daugiausia dėmesio skirsime įterpinių generavimui naudojant „OpenAI Embedding Model“.

Štai pavyzdys. Įsivaizduokite, kad toliau pateiktas tekstas yra vieno iš „AI Show“ „YouTube“ kanalo epizodų transkripcijoje:

```text
Today we are going to learn about Azure Machine Learning.
```

Tekstą perduotume „OpenAI Embedding API“, kuri grąžintų toliau pateiktą įterpinį, sudarytą iš 1536 skaičių, dar vadinamą vektoriumi. Kiekvienas vektoriaus skaičius atspindi skirtingą teksto aspektą. Kad būtų trumpiau, pateikiame pirmuosius 10 vektoriaus skaičių.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Kaip sukuriamas įterpinių indeksas?

Šios pamokos įterpinių indeksas sukurtas naudojant kelis Python scenarijus. Scenarijus ir instrukcijas rasite [README faile](./scripts/README.md?WT.mc_id=academic-105485-koreyst) šios pamokos aplanke „scripts` “. Kad užbaigtumėte pamoką, šių scenarijų vykdyti nereikia, nes įterpinių indeksas jums jau pateiktas.

Scenarijai atlieka šias operacijas:

1. Atsisiunčiama kiekvieno „YouTube“ vaizdo įrašo iš [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) grojaraščio transkripcija.
2. Naudojant [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst)bandoma iš pirmųjų 3 „YouTube“ transkripcijos minučių išskirti kalbėtojo vardą. Kiekvieno vaizdo įrašo kalbėtojo vardas įrašomas į įterpinių indeksą, vadinamą `embedding_index_3m.json`.
3. Tada transkripcijos tekstas suskaidomas į **3 minučių teksto segmentus**. Segmentas apima maždaug 20 žodžių iš kito segmento, kad segmento įterpinys nebūtų nukirstas ir būtų pateikiamas geresnis paieškos kontekstas.
4. Tada kiekvienas teksto segmentas perduodamas „OpenAI Chat API“, kad tekstas būtų sutrumpintas iki 60 žodžių. Santrauka taip pat įrašoma į įterpinių indeksą `embedding_index_3m.json`.
5. Galiausiai segmento tekstas perduodamas „OpenAI Embedding API“. Ši API grąžina 1536 skaičių vektorių, atspindintį segmento semantinę reikšmę. Segmentas ir „OpenAI“ įterpinio vektorius įrašomi į įterpinių indeksą `embedding_index_3m.json`.

### Vektorių duomenų bazės

Kad pamoka būtų paprastesnė, įterpinių indeksas saugomas JSON faile, pavadintame `embedding_index_3m.json` ir įkeliamas į „Pandas DataFrame“. Tačiau produkcinėje aplinkoje įterpinių indeksas būtų saugomas vektorių duomenų bazėje, pavyzdžiui, [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst)– tai tik keli pavyzdžiai.

## Kosinuso panašumo supratimas

Sužinojome apie teksto įterpinius. Kitas žingsnis – išmokti juos naudoti duomenų paieškai, o konkrečiai – rasti panašiausius įterpinius pagal pateiktą užklausą, naudojant kosinuso panašumą.

### Kas yra kosinuso panašumas?

Kosinuso panašumas – tai dviejų vektorių panašumo matas, dar vadinamas `nearest neighbor search`. Norint atlikti kosinuso panašumo paiešką, reikia _vektorizuoti_ pateiktos _užklausos_ tekstą naudojant „OpenAI Embedding API“. Tada apskaičiuoti _kosinuso panašumą_ tarp užklausos vektoriaus ir kiekvieno vektoriaus įterpinių indekse. Atminkite, kad indekse yra po vektorių kiekvienam „YouTube“ transkripcijos teksto segmentui. Galiausiai surūšiuokite rezultatus pagal kosinuso panašumą – labiausiai su užklausa panašūs yra tie teksto segmentai, kurių kosinuso panašumas didžiausias.

Matematiniu požiūriu kosinuso panašumas matuoja kampo tarp dviejų vektorių, projektuojamų daugiamatėje erdvėje, kosinusą. Šis matas naudingas, nes net jei dėl dokumentų dydžio juos skiria didelis Euklido atstumas, kampas tarp jų vis tiek gali būti mažesnis, o kosinuso panašumas – didesnis. Daugiau informacijos apie kosinuso panašumo lygtis rasite [Kosinuso panašumas](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Pirmosios paieškos programos kūrimas

Toliau išmoksime kurti paieškos programą naudojant įterpinius. Programa leis mokiniams rasti vaizdo įrašą įvedus klausimą. Ji pateiks su klausimu susijusių vaizdo įrašų sąrašą ir nuorodą į tą vaizdo įrašo vietą, kurioje atsakoma į klausimą.

Šiam sprendimui naudokite Python 3.12 arba naujesnę versiją; naujoje aplinkoje rekomenduojama Python 3.14.11. Vadovaukitės [vietinės aplinkos sąrankos vadovu](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) sistemoje „Windows“, „macOS“ arba „Linux“ ir įdiekite šios pamokos priklausomybes atskiroje aplinkoje.

## Užduotis – paieškos programos kūrimas, kad mokiniai galėtų

Pamokos pradžioje pristatėme savo startuolį. Dabar metas padėti mokiniams sukurti paieškos programą, skirtą jų vertinimo užduotims.

Atlikdami šią užduotį sukursite „Azure OpenAI Services“, kurios bus naudojamos paieškos programai kurti. Sukursite toliau nurodytas „Azure OpenAI Services“. Užduočiai atlikti reikės „Azure“ prenumeratos.

### Paleiskite „Azure Cloud Shell“

1. Prisijunkite prie [Azure portalo](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Viršutiniame dešiniajame „Azure“ portalo kampe pasirinkite „Cloud Shell“ piktogramą.
3. Pasirinkite **Bash** kaip aplinkos tipą.

#### Sukurkite išteklių grupę

> Šiose instrukcijose naudojama išteklių grupė „semantic-video-search“, esanti „East US“ regione.
> Galite pakeisti išteklių grupės pavadinimą, tačiau keisdami išteklių vietą
> patikrinkite [modelių pasiekiamumo lentelę](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Sukurkite „Azure OpenAI Service“ išteklių

„Azure Cloud Shell“ paleiskite šią komandą, kad sukurtumėte „Azure OpenAI Service“ išteklių.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Gaukite šiai programai reikalingą galinį punktą ir raktus

„Azure Cloud Shell“ paleiskite šias komandas, kad gautumėte „Azure OpenAI Service“ ištekliaus galinį punktą ir raktus.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Įdiekite „OpenAI Embedding“ modelį

„Azure Cloud Shell“ paleiskite šią komandą, kad įdiegtumėte „OpenAI Embedding“ modelį.

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## Sprendimas

Atidarykite [sprendimo bloknotą](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) „GitHub Codespaces“ ir vykdykite „Jupyter Notebook“ pateiktas instrukcijas.

Paleidus bloknotą būsite paraginti įvesti užklausą. Įvesties laukas atrodys taip:

![Įvesties laukas, į kurį naudotojas įveda užklausą](../../../translated_images/lt/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Puikus darbas! Tęskite mokymąsi

Baigę šią pamoką, peržiūrėkite mūsų [generatyvinio DI mokymosi rinkinį](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite žinias apie generatyvinį DI!

Pereikite prie 9 pamokos, kurioje aptarsime, kaip [kurti vaizdų generavimo programas](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->