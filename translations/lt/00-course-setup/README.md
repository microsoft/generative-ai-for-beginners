# Pradžia su šiuo kursu

Labai džiaugiamės, kad pradedate šį kursą ir pamatysite, ką įkvėpti sukurti naudojant Generatyviąją AI!

Kad užtikrintume jūsų sėkmę, šiame puslapyje aprašomos diegimo gairės, techniniai reikalavimai ir kur kreiptis pagalbos prireikus.

## Diegimo žingsniai

Norėdami pradėti šį kursą, turite atlikti šiuos žingsnius.

### 1. Padarykite forką šiam repozitoriumui

[Padalinkite visą šį repozitoriją](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) į savo GitHub paskyrą, kad galėtumėte keisti bet kokį kodą ir įvykdyti užduotis. Taip pat galite [pažymėti (🌟) šią repozitoriją](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst), kad ją ir susijusias repozitorijas būtų lengviau rasti.

### 2. Sukurkite codespace'ą

Kad išvengtumėte priklausomybių problemų vykdydami kodą, rekomenduojame kursą vykdyti [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Jūsų forke: **Code -> Codespaces -> New on main**

![Dialogas rodantis mygtukus kuriant codespace](../../../translated_images/lt/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Pridėkite slaptą raktą OpenAI pavyzdžiams

1. ⚙️ Pavaros piktograma -> Komandų paletė -> Codespaces : Valdyti vartotojo slaptą raktą -> Pridėti naują slaptą raktą.
2. Pavadinimas OPENAI_API_KEY, įklijuokite savo raktą, Išsaugoti.

Dėl [17 pamokos](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) praleiskite šį API rakto žingsnį. Jos Python ir .NET pavyzdžiai naudoja Microsoft Entra ID prisijungimą su Foundry projektu. Sekite pamokos priklausomybių ir aplinkos nustatymus, įskaitant Python 3.11+ arba .NET 8 SDK ar naujesnę versiją.

### 3. Kas toliau?

| Noriu…              | Eiti į…                                                                 |
|---------------------|-------------------------------------------------------------------------|
| Pradėti 1 pamoką    | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Dirbti neprisijungus | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Nustatyti LLM teikėją | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Susitikti su kitais mokiniais | [Prisijunkite prie mūsų Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Trikčių šalinimas


| Simptomas                                | Sprendimas                                                     |
|-----------------------------------------|-----------------------------------------------------------------|
| Konstravimo konteineris užstrigo > 10 min | **Codespaces ➜ „Rebuild Container“**                            |
| `python: command not found`                  | Terminalas neprisijungė; spustelėkite **+** ➜ *bash*                    |
| `401 Unauthorized` iš OpenAI         | Neteisingas / pasibaigęs `OPENAI_API_KEY`                                |
| VS Code rodo „Dev container mounting…“   | Atnaujinkite naršyklės skirtuką—Codespaces kartais praranda ryšį   |
| Neapsirūpinamas užrašų knygelės branduolys | Užrašų knygelės meniu ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   UNIX pagrindu veikiančios sistemos:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Redaguokite `.env` failą**: Atidarykite `.env` failą teksto redaktoriuje (pvz., VS Code, Notepad++, arba bet kuriame kitame redaktoriuje). Pridėkite žemiau esančias eilutes į failą, pakeisdami vietas laikiklius savo tikruoju Microsoft Foundry Models galiniu tašku ir raktu (žr. [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) kaip juos gauti):

   > **Pastaba:** Naudokite [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) supritais modeliais. [Pamoka 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) naudoja Microsoft Entra ID vietoje modelio API raktų; sekite tos pamokos lokalų nustatymą.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Išsaugokite failą**: Išsaugokite pakeitimus ir uždarykite teksto redaktorių.

5. **Įdiekite `python-dotenv`**: Jei dar neįdiegėte, turėsite įdiegti paketą `python-dotenv`, kad galėtumėte įkelti aplinkos kintamuosius iš `.env` failo į savo Python programą. Galite jį įdiegti naudodami `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Įkelkite aplinkos kintamuosius į savo Python skriptą**: Savo Python skripte naudokite paketą `python-dotenv`, kad įkeltumėte aplinkos kintamuosius iš `.env` failo:

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

Viskas! Jūs sėkmingai sukūrėte `.env` failą, pridėjote savo Microsoft Foundry Models kredencialus ir įkėlėte juos į savo Python programą.

## Kaip paleisti vietoje savo kompiuteryje

Norėdami paleisti Python pavyzdžius vietoje, [įdiekite Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) ir patikrinkite pamokos reikalavimus. Pamokai 17 reikalingas Python 3.11+ ir jo priklausomybės; .NET alternatyva reikalauja .NET 8 SDK arba naujesnės versijos.

Norėdami naudotis saugykla, turite ją nuklonuoti:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Kai viskas bus paruošta, galite pradėti!

## Pasirenkami žingsniai

### Miniconda diegimas

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) yra lengvas įdiegėjas, skirtas įdiegti [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ir keletą paketų.
Pats Conda yra paketo tvarkyklė, kuri palengvina skirtingų Python [**virtualių aplinkų**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ir paketų nustatymą bei perjungimą. Ji taip pat naudinga diegiant paketus, kurie nėra prieinami per `pip`.

Galite vadovautis [MiniConda diegimo vadovu](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst), kad ją nustatytumėte.

Įdiegę Miniconda, turite nuklonuoti [saugyklą](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (jei to dar nepadarėte)

Tada turite sukurti virtualią aplinką. Norėdami tai padaryti su Conda, sukurkite naują aplinkos failą (_environment.yml_). Jei naudojatės Codespaces, sukurkite jį kataloge `.devcontainer`, t. y. `.devcontainer/environment.yml`.

Užpildykite aplinkos failą žemiau pateiktu pavyzdžiu:

```yml
name: <environment-name>
channels:
  - defaults
  - microsoft
dependencies:
  - python=<python-version>
  - openai
  - python-dotenv
  - pip
  - pip:
      - azure-ai-ml
```

Jei gaunate klaidų naudodami conda, galite rankiniu būdu įdiegti Microsoft AI bibliotekas naudodami šią komandą terminale.

```
conda install -c microsoft azure-ai-ml
```

Aplinkos failas nurodo reikalingas priklausomybes. `<environment-name>` reiškia vardą, kurį norite naudoti savo Conda aplinkai, o `<python-version>` yra Python versija, kurią norite naudoti. 17 pamokai pasirinkite `3.11` arba naujesnę versiją ir įdiekite jos pamokai būdingus reikalavimus vietoje tik šios bendros aplinkos naudojimo.

Baigę, galite sukurti savo Conda aplinką paleisdami žemiau pateiktas komandas savo komandų eilutėje/terminale.

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Jei susiduriate su problemomis, žiūrėkite [Conda aplinkų gidą](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst).

### Visual Studio Code naudojimas su Python palaikymo plėtiniu

Rekomenduojame šiam kursui naudoti [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) redaktorių su įdiegtu [Python palaikymo plėtiniu](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst). Tačiau tai yra tik rekomendacija, o ne privaloma sąlyga.

> **Pastaba**: Atidarius kurso saugyklą VS Code, galite pasirinkti nustatyti projektą konteineryje. Taip yra dėl [specialaus `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) katalogo, esančio kurso saugykloje. Apie tai vėliau.

> **Pastaba**: Kai atsisiųsite ir atidarysite katalogą VS Code, jums automatiškai bus pasiūlyta įdiegti Python palaikymo plėtinį.

> **Pastaba**: Jei VS Code siūlo pakartotinai atidaryti saugyklą konteineryje, atsisakykite šio prašymo, kad galėtumėte naudoti vietoje įdiegtą Python versiją.

### Jupyter naudojimas naršyklėje

Taip pat galite dirbti projekte naudodami [Jupyter aplinką](https://jupyter.org?WT.mc_id=academic-105485-koreyst) tiesiogiai savo naršyklėje. Tiek klasikinis Jupyter, tiek [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) suteikia gana malonią kūrimo aplinką su automatinio užbaigimo, kodo paryškinimo ir kitomis funkcijomis.

Norėdami pradėti Jupyter lokaliai, atidarykite terminalą/komandų eilutę, pereikite į kurso katalogą ir vykdykite:

```bash
jupyter notebook
```

arba

```bash
jupyterhub
```

Tai paleis Jupyter egzempliorių, o jo pasiekimo URL bus parodytas komandinės eilutės lange.

Įvedę URL, turėtumėte matyti kurso struktūrą ir galėsite naršyti bet kurį `*.ipynb` failą. Pavyzdžiui, `08-building-search-applications/python/oai-solution.ipynb`.

### Vykdymas konteineryje

Alternatyva viską nustatyti savo kompiuteryje ar Codespace yra naudoti [konteinerį](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Specialus `.devcontainer` aplankas kurso saugykloje leidžia VS Code įdiegti projektą viduje konteinerio. Už Codespaces ribų tai reikalaus Docker įdiegimo, o iš esmės tai šiek tiek sudėtinga, todėl rekomenduojame tai tik patyrusiems konteinerių naudotojams.

Vienas geriausių būdų saugiai laikyti savo API raktus, naudojant GitHub Codespaces, yra naudoti Codespace Secrets. Dėl išsamesnės informacijos, prašome peržiūrėti [Codespaces slaptųjų duomenų valdymo](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) gaires.


## Pamokos ir techninės reikalavimai

Kurse yra „Mokymosi“ pamokos, kurios paaiškina generatyviosios dirbtinio intelekto sąvokas, ir „Kūrimo“ pamokos su praktiniais kodo pavyzdžiais tiek **Python**, tiek **TypeScript**, kur tai įmanoma.

Koduojamosioms pamokoms naudojame Azure OpenAI Microsoft Foundry aplinkoje. Jums reikės Azure prenumeratos ir API rakto. Prieiga yra atvira – nereikia jokios paraiškos – todėl galite [sukurti Microsoft Foundry resursą ir išdiegti modelį](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst), kad gautumėte savo galutinį tašką ir raktą.

Kiekvienoje kodavimo pamokoje taip pat yra `README.md` failas, kuriame galite peržiūrėti kodą ir rezultatus be jokio vykdymo.

## Kaip pirmą kartą naudotis Azure OpenAI paslauga

Jei tai jūsų pirmas darbas su Azure OpenAI paslauga, sekite šią instrukciją, kaip [sukurti ir paleisti Azure OpenAI Service resursą.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Kaip pirmą kartą naudotis OpenAI API

Jei tai jūsų pirmas darbas su OpenAI API, prašome sekti gaires, kaip [sukurti ir naudoti sąsają.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Susipažinkite su kitais besimokančiaisiais

Mes sukūrėme kanalus mūsų oficialiame [AI bendruomenės Discord serveryje](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst), skirtus susitikti su kitais besimokančiaisiais. Tai puikus būdas užmegzti ryšius su kitais panašiai mąstančiais verslininkais, kūrėjais, studentais ir visais, norinčiais tobulinti žinias generatyviojoje DI srityje.

[![Prisijunkite prie discord kanalo](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Projekto komanda taip pat bus šiame Discord serveryje, kad padėtų visiems besimokantiesiems.

## Prisidėkite

Šios kursų medžiagos iniciatyva yra atviro kodo. Jei matote tobulinimo galimybių ar problemų, prašome sukurti [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) arba užregistruoti [GitHub issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Projekto komanda seks visas indėlius. Prisidėjimas prie atviro kodo yra puikus būdas kurti savo karjerą Generatyvinio DI srityje.

Dauguma indėlių reikalauja, kad sutiktumėte su Bendradarbio licencijos sutartimi (CLA), kuria patvirtinate, jog turite teisę ir faktiškai suteikiate mums teises naudoti jūsų indėlį. Daugiau informacijos rasite [CLA, Bendradarbio licencijos sutarties svetainėje](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Svarbu: verčiant tekstus šiame repozitorijoje prašome nevartoti mašininio vertimo. Vertimus patikrins bendruomenė, tad siūlykite versti tik tais kalbomis, kuriomis esate pakankamai gerai įvaldę.

Kai pateikiate pull request, CLA-botas automatiškai nustatys, ar jums reikia pateikti CLA, ir tinkamai pažymės PR (pvz., etikete, komentarais). Tiesiog sekite boto nurodymus. Tai reikės padaryti tik vieną kartą visuose repozitorijose, kurie naudoja mūsų CLA.

Šis projektas priėmė [Microsoft atviro kodo elgesio kodeksą](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Daugiau informacijos skaitykite elgesio kodekso DUK arba susisiekite su [El. paštu opencode](mailto:opencode@microsoft.com) dėl papildomų klausimų ar komentarų.

## Pradėkime

Kadangi jau atlikote reikalingus veiksmus šiam kursui užbaigti, pradėkime nuo [Generatyviosios dirbtinio intelekto ir LLM įvado](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->