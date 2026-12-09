# Paieškos programų kūrimas

[![Įvadas į generatyvinį DI ir didžiuosius kalbos modelius](../../../translated_images/lt/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Spustelėkite aukščiau esantį vaizdą, kad peržiūrėtumėte šios pamokos vaizdo įrašą_

LLM galimybės neapsiriboja pokalbių robotais ir teksto generavimu. Naudojant įterpinius taip pat galima kurti paieškos programas. Įterpiniai – tai skaitinės duomenų reprezentacijos, dar vadinamos vektoriais. Juos galima naudoti semantinei duomenų paieškai.

Šioje pamokoje kursite paieškos programą mūsų švietimo startuoliui. Mūsų startuolis yra ne pelno organizacija, teikianti nemokamą išsilavinimą besivystančių šalių mokiniams. Startuolis turi daug „YouTube“ vaizdo įrašų, kuriuos mokiniai gali naudoti norėdami sužinoti apie DI. Startuolis nori sukurti paieškos programą, leidžiančią mokiniams rasti „YouTube“ vaizdo įrašą įvedus klausimą.

Pavyzdžiui, mokinys gali įvesti „Kas yra Jupyter Notebooks?“ arba „Kas yra Azure ML?“, o paieškos programa pateiks su klausimu susijusių „YouTube“ vaizdo įrašų sąrašą. Dar geriau – paieškos programa pateiks nuorodą į vaizdo įrašo vietą, kurioje atsakoma į klausimą.

## Įvadas

Šioje pamokoje aptarsime:

- Semantinės ir paieškos pagal raktinius žodžius skirtumus.
- Kas yra tekstiniai įterpiniai.
- Tekstinių įterpinių indekso kūrimą.
- Tekstinių įterpinių indekso paiešką.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Paaiškinti semantinės paieškos ir paieškos pagal raktinius žodžius skirtumą.
- Paaiškinti, kas yra tekstiniai įterpiniai.
- Sukurti duomenų paieškos programą, naudojančią įterpinius.

## Kodėl verta kurti paieškos programą?

Kurdami paieškos programą suprasite, kaip naudoti įterpinius duomenų paieškai. Taip pat išmoksite kurti paieškos programą, kuri padės mokiniams greitai rasti informaciją.

Pamokoje naudojamas įterpinių indeksas, sudarytas iš „Microsoft“ [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) „YouTube“ kanalo vaizdo įrašų transkripcijų. AI Show – tai „YouTube“ kanalas, kuriame mokoma apie DI ir mašininį mokymąsi. Įterpinių indekse saugomi kiekvienos „YouTube“ transkripcijos įterpiniai iki 2023 m. spalio mėn. Naudodami įterpinių indeksą sukursite paieškos programą mūsų startuoliui. Paieškos programa pateikia nuorodą į vaizdo įrašo vietą, kurioje atsakoma į klausimą. Tai puikus būdas mokiniams greitai rasti reikiamą informaciją.

Toliau pateikiamas semantinės paieškos užklausos pavyzdys, kai klausiama „ar galima naudoti rstudio su azure ml?“. Peržiūrėkite „YouTube“ URL – jame esanti laiko žyma nukreipia į vaizdo įrašo vietą, kurioje atsakoma į klausimą.

![Semantinė užklausa „ar galima naudoti rstudio su Azure ML“](../../../translated_images/lt/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Kas yra semantinė paieška?

Galbūt dabar svarstote, kas yra semantinė paieška. Semantinė paieška – tai paieškos metodas, kuris, pateikdamas aktualius rezultatus, atsižvelgia į užklausos žodžių semantiką arba reikšmę.

Štai semantinės paieškos pavyzdys. Tarkime, norite nusipirkti automobilį. Galite ieškoti „mano svajonių automobilis“; semantinė paieška supranta, kad jūs ne `dreaming` svajojate apie automobilį, o norite nusipirkti savo `ideal` automobilį. Semantinė paieška supranta jūsų ketinimą ir pateikia aktualius rezultatus. Alternatyva yra `keyword search` paieška pagal raktinius žodžius, kuri tiesiogine prasme ieškotų svajonių apie automobilius ir dažnai pateiktų nereikšmingus rezultatus.

## Kas yra tekstiniai įterpiniai?

[Tekstiniai įterpiniai](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) yra tekstui vaizduoti skirtas metodas, naudojamas [natūraliosios kalbos apdorojime](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Tekstiniai įterpiniai – tai semantinės skaitinės teksto reprezentacijos. Įterpiniai naudojami duomenims atvaizduoti taip, kad mašina galėtų juos lengvai suprasti. Tekstiniams įterpiniams kurti yra daug modelių; šioje pamokoje daugiausia dėmesio skirsime įterpinių generavimui naudojant „OpenAI Embedding Model“.

Pavyzdžiui, įsivaizduokite, kad vieno iš AI Show „YouTube“ kanalo epizodų transkripcijoje yra toks tekstas:

```text
Today we are going to learn about Azure Machine Learning.
```

Perduotume tekstą „OpenAI Embedding API“, o ši grąžintų toliau pateiktą įterpinį, kurį sudaro 1536 skaičiai, kitaip tariant, vektorių. Kiekvienas vektoriaus skaičius atspindi skirtingą teksto aspektą. Kad būtų trumpiau, pateikiame pirmuosius 10 vektoriaus skaičių.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Kaip sukuriamas įterpinių indeksas?

Šios pamokos įterpinių indeksas buvo sukurtas naudojant „Python“ scenarijų rinkinį. Scenarijus ir instrukcijas rasite [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) šios pamokos aplanke „scripts` . Norint užbaigti šią pamoką, šių scenarijų paleisti nereikia, nes įterpinių indeksas jau pateiktas.

Scenarijai atlieka šias operacijas:

1. Atsisiunčiama kiekvieno „YouTube“ vaizdo įrašo iš [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) grojaraščio transkripcija.
2. Naudojant [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), bandoma iš pirmųjų 3 „YouTube“ transkripcijos minučių nustatyti kalbėtojo vardą. Kiekvieno vaizdo įrašo kalbėtojo vardas išsaugomas įterpinių indekse, pavadintame `embedding_index_3m.json`.
3. Tada transkripcijos tekstas suskaidomas į **3 minučių teksto atkarpas**. Atkarpa maždaug 20 žodžių sutampa su kita atkarpa, kad jos įterpinys nebūtų nukirstas ir paieškai būtų pateikiamas geresnis kontekstas.
4. Tada kiekviena teksto atkarpa perduodama „OpenAI Chat API“, kad tekstas būtų apibendrintas 60 žodžių. Santrauka taip pat išsaugoma įterpinių indekse `embedding_index_3m.json`.
5. Galiausiai atkarpos tekstas perduodamas „OpenAI Embedding API“. „Embedding API“ grąžina 1536 skaičių vektorių, atspindintį atkarpos semantinę reikšmę. Atkarpa ir „OpenAI Embedding“ vektorius išsaugomi įterpinių indekse `embedding_index_3m.json`.

### Vektorių duomenų bazės

Kad pamoka būtų paprastesnė, įterpinių indeksas saugomas JSON faile, pavadintame `embedding_index_3m.json` ir įkeliamas į Pandas DataFrame. Tačiau gamybinėje aplinkoje įterpinių indeksas būtų saugomas vektorių duomenų bazėje, pavyzdžiui, [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst)– tai tik keletas pavyzdžių.

## Kosinusinio panašumo supratimas

Sužinojome apie tekstinius įterpinius; kitas žingsnis – išmokti juos naudoti duomenų paieškai ir, konkrečiau, kosinusinio panašumo metodu rasti labiausiai į užklausą panašius įterpinius.

### Kas yra kosinusinis panašumas?

Kosinusinis panašumas – tai dviejų vektorių panašumo matas; taip pat galite išgirsti, kad jis vadinamas `nearest neighbor search`. Norint atlikti kosinusinio panašumo paiešką, reikia _vektorizuoti_ naudojant „OpenAI Embedding API“ _užklausos_ tekstą. Tada apskaičiuoti _kosinusinį panašumą_ tarp užklausos vektoriaus ir kiekvieno vektoriaus įterpinių indekse. Atminkite, kad įterpinių indekse kiekvienai „YouTube“ transkripcijos teksto atkarpai yra po vektorių. Galiausiai surikiuokite rezultatus pagal kosinusinį panašumą – didžiausią kosinusinį panašumą turinčios teksto atkarpos yra panašiausios į užklausą.

Matematiniu požiūriu kosinusinis panašumas matuoja kampo tarp dviejų daugiamatėje erdvėje projektuojamų vektorių kosinusą. Šis matas naudingas, nes net jei dėl dydžio du dokumentai yra toli vienas nuo kito pagal Euklido atstumą, kampas tarp jų vis tiek gali būti mažas, o kosinusinis panašumas – didelis. Daugiau informacijos apie kosinusinio panašumo lygtis rasite čia: [Kosinusinis panašumas](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Pirmosios paieškos programos kūrimas

Toliau mokysimės kurti paieškos programą naudojant įterpinius. Paieškos programa leis mokiniams rasti vaizdo įrašą įvedus klausimą. Ji pateiks su klausimu susijusių vaizdo įrašų sąrašą. Taip pat bus pateikta nuoroda į vaizdo įrašo vietą, kurioje atsakoma į klausimą.

Šis sprendimas buvo sukurtas ir išbandytas naudojant „Windows 11“, „macOS“ ir „Ubuntu 22.04“ bei „Python 3.10“ ar naujesnę versiją. „Python“ galite atsisiųsti iš [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst).

## Užduotis – paieškos programos kūrimas, kad mokiniai galėtų

Pamokos pradžioje pristatėme savo startuolį. Dabar mokiniams reikia suteikti galimybę kurti paieškos programą savo atsiskaitymams.

Atlikdami šią užduotį sukursite „Azure OpenAI Services“ išteklius, kurie bus naudojami paieškos programai kurti. Reikės sukurti toliau nurodytus „Azure OpenAI Services“ išteklius. Norint atlikti šią užduotį, reikės „Azure“ prenumeratos.

### Paleiskite Azure Cloud Shell

1. Prisijunkite prie [Azure portalo](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Viršutiniame dešiniajame Azure portalo kampe pasirinkite Cloud Shell piktogramą.
3. Pasirinkite **Bash** kaip aplinkos tipą.

#### Sukurkite išteklių grupę

> Šiose instrukcijose naudojame išteklių grupę „semantic-video-search“, esančią East US regione.
> Galite pakeisti išteklių grupės pavadinimą, tačiau keisdami išteklių vietą,
> patikrinkite [modelių pasiekiamumo lentelę](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Sukurkite Azure OpenAI Service išteklių

Azure Cloud Shell paleiskite šią komandą, kad sukurtumėte Azure OpenAI Service išteklių.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Gaukite šiai programai reikalingą galinį punktą ir raktus

Azure Cloud Shell paleiskite šias komandas, kad gautumėte Azure OpenAI Service ištekliaus galinį punktą ir raktus.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Įdiekite OpenAI įterpinių modelį

Azure Cloud Shell paleiskite šią komandą, kad įdiegtumėte OpenAI įterpinių modelį.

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

Paleidus bloknotą bus paprašyta įvesti užklausą. Įvesties laukelis atrodys taip:

![Įvesties laukelis, į kurį naudotojas įveda užklausą](../../../translated_images/lt/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Puikiai padirbėjote! Tęskite mokymąsi

Baigę šią pamoką, peržiūrėkite mūsų [generatyvinio DI mokymosi rinkinį](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ir toliau gilinkite generatyvinio DI žinias!

Pereikite prie 9 pamokos, kurioje aptarsime, kaip [kurti vaizdų generavimo programas](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->