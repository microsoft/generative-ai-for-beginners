# Pradedame šį kursą

Labai džiaugiamės, kad pradėsite šį kursą ir pamatysite, ką jus įkvėps sukurti naudojant generatyvųjį DI!

Kad sėkmingai mokytumėtės, šiame puslapyje pateikiami parengimo veiksmai, techniniai reikalavimai ir informacija, kur kreiptis pagalbos.

## Parengimo veiksmai

Norėdami pradėti šį kursą, atlikite šiuos veiksmus.

### 1. Sukurkite šios saugyklos šaką

[Sukurkite visos šios saugyklos šaką](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) savo GitHub paskyroje, kad galėtumėte keisti kodą ir atlikti užduotis. Taip pat galite [pažymėti žvaigždute (🌟) šią saugyklą](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) kad lengviau rastumėte ją ir susijusias saugyklas.

### 2. Sukurkite codespace

Kad paleidžiant kodą nekiltų priklausomybių problemų, rekomenduojame šį kursą vykdyti naudojant [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Savo šakoje: **Code –> Codespaces –> New on main**

![Dialogo langas su codespace kūrimo mygtukais](../../../translated_images/lt/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Pridėkite OpenAI pavyzdžiams skirtą slaptąjį raktą

1. ⚙️ krumpliaračio piktograma –> Command Palette –> Codespaces: Manage user secret –> Add a new secret.
2. Pavadinimas OPENAI_API_KEY, įklijuokite raktą ir spustelėkite Save.

Jei atliekate [17 pamoką](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), šį API rakto veiksmą praleiskite. Jo Python ir .NET pavyzdžiuose prisijungiama prie Foundry projekto naudojant Microsoft Entra ID. Vadovaukitės pačioje pamokoje pateiktais priklausomybių ir aplinkos parengimo nurodymais, įskaitant Python 3.12 ar naujesnę versiją (rekomenduojama 3.14.11 versija) arba .NET 8 SDK ar naujesnę versiją.

### 3. Kas toliau?

| Noriu…          | Pereiti į…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Pradėti 1 pamoką      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Dirbti neprisijungus        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Parengti LLM teikėją | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Susipažinti su kitais besimokančiaisiais | [Prisijungti prie mūsų Discord serverio](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Problemų sprendimas


| Požymis                                   | Sprendimas                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Konteinerio kūrimas užstrigo > 10 min.            | **Codespaces ➜ „Rebuild Container“”**                            |
| `python: command not found`               | Terminalas neprisijungė; spustelėkite **+** ➜ *bash*                    |
| `401 Unauthorized` iš OpenAI            | Neteisingas / nebegaliojantis `OPENAI_API_KEY`                                |
| VS Code rodo „Dev container mounting…“   | Atnaujinkite naršyklės skirtuką – kartais Codespaces praranda ryšį   |
| Trūksta bloknoto branduolio                   | Bloknoto meniu ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix pagrįstos sistemos:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Redaguokite `.env` failą**: Atidarykite `.env` failą teksto rengyklėje (pavyzdžiui, VS Code, Notepad++ ar bet kurioje kitoje rengyklėje). Į failą įtraukite šias eilutes, vietoj vietaženklių įrašydami tikrąjį Microsoft Foundry Models galinį punktą ir raktą (žr. [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) kaip juos gauti):

   > **Pastaba:** Naudokite [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) priglobtiems modeliams. [17 pamokoje](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) naudojamas Microsoft Entra ID, o ne modelio API raktai; vadovaukitės pamokos parengimo instrukcijomis.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Išsaugokite failą**: Išsaugokite pakeitimus ir uždarykite teksto rengyklę.

5. **Įdiekite `python-dotenv`**: Jei dar to nepadarėte, turėsite įdiegti `python-dotenv` paketą, kad aplinkos kintamuosius iš `.env` failo būtų galima įkelti į Python programą. Jį galite įdiegti naudodami `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Aplinkos kintamųjų įkėlimas Python scenarijuje**: Python scenarijuje naudokite `python-dotenv` paketą, kad aplinkos kintamuosius įkeltumėte iš `.env` failo:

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

Štai ir viskas! Sėkmingai sukūrėte `.env` failą, įtraukėte Microsoft Foundry Models prisijungimo duomenis ir įkėlėte juos į Python programą.

## Kaip paleisti vietiniame kompiuteryje

Norėdami paleisti Python pavyzdžius vietoje, [įdiekite Python 3.14.11](https://www.python.org/downloads/release/python-31411/) ir vadovaukitės [vietinio parengimo instrukcija](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Minimali kursui reikalinga Python versija yra 3.12. 17 pamokai reikia atskirų priklausomybių; jos .NET alternatyvai reikalingas .NET 8 SDK arba naujesnis.

Tada, norėdami naudoti saugyklą, turite ją klonuoti:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Kai viską atsisiųsite, galėsite pradėti!

## Pasirenkami veiksmai

### „Miniconda“ diegimas

[„Miniconda“](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) yra lengvas diegimo įrankis, skirtas įdiegti [„Conda“](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ir kelis paketus.
Pati „Conda“ yra paketų tvarkytuvė, leidžianti lengvai parengti ir perjungti skirtingas Python [**virtualiąsias aplinkas**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ir paketus. Ji taip pat praverčia diegiant paketus, kurių nėra per `pip`.

Galite vadovautis [„MiniConda“ diegimo instrukcija](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ir ją parengti.

Įdiegę „Miniconda“, turite klonuoti [saugyklą](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (jei to dar nepadarėte)

Naudokite pateiktą `.devcontainer/environment.yml` failą. Jame pasirenkama naujausia Python versija
3.14 pataisa, pasiekiama „Conda“ `defaults` kanale:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

„Conda“ leidimai gali vėluoti, palyginti su Python.org. Jei norite naudoti tikslią Python 3.14.11 versiją,
vadovaukitės vietinio Python naudojimo parinktimi, pateikta [vietinio parengimo instrukcijoje](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Jei pamoka turi atskirą reikalavimų failą, sukurkite atskirą aplinką ir
įdiekite tuos reikalavimus, nemaišydami SDK rinkinių.

Tai atlikę, galite sukurti „Conda“ aplinką, komandų eilutėje paleisdami toliau pateiktas komandas/terminale

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Jei kyla problemų, žr. [„Conda“ aplinkų vadovą](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Visual Studio Code naudojimas su Python palaikymo plėtiniu

Rekomenduojame šiame kurse naudoti redaktorių [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) su įdiegtu [Python palaikymo plėtiniu](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) . Tačiau tai tik rekomendacija, o ne privalomas reikalavimas

> **Pastaba**: Atidarę kurso saugyklą VS Code, galite nustatyti projektą konteineryje. Tai įmanoma dėl [specialaus `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) katalogo, esančio kurso saugykloje. Apie tai plačiau vėliau.

> **Pastaba**: Kai klonuosite katalogą ir atidarysite jį VS Code, programa automatiškai pasiūlys įdiegti Python palaikymo plėtinį.

> **Pastaba**: Jei VS Code pasiūlys iš naujo atidaryti saugyklą konteineryje, atsisakykite, kad galėtumėte naudoti vietoje įdiegtą Python versiją.

### Jupyter naudojimas naršyklėje

Taip pat galite dirbti su projektu naudodami [Jupyter aplinką](https://jupyter.org?WT.mc_id=academic-105485-koreyst) tiesiog naršyklėje. Tiek klasikinė Jupyter aplinka, tiek [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) suteikia patogią kūrimo aplinką su tokiomis funkcijomis kaip automatinis užbaigimas, kodo paryškinimas ir kt.

Norėdami paleisti Jupyter vietoje, atidarykite terminalą/komandų eilutėje, pereikite į kurso katalogą ir vykdykite:

```bash
jupyter notebook
```

arba

```bash
jupyterhub
```

Taip paleisite Jupyter egzempliorių; URL adresas, kurį naudodami galėsite jį pasiekti, bus rodomas komandų eilutės lange.

Atidarę URL adresą, turėtumėte matyti kurso turinį ir galėti pereiti prie bet kurio `*.ipynb` failo. Pavyzdžiui, `08-building-search-applications/python/oai-solution.ipynb`.

### Paleidimas konteineryje

Vietoj visko parengimo kompiuteryje arba Codespace galite naudoti [konteinerį](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Specialusis `.devcontainer` katalogas kurso saugykloje leidžia VS Code parengti projektą konteineryje. Jei nenaudojate Codespaces, reikės įdiegti Docker. Atvirai kalbant, tam reikia šiek tiek pastangų, todėl šį būdą rekomenduojame tik turintiems darbo su konteineriais patirties.

Vienas geriausių būdų apsaugoti API raktus naudojant GitHub Codespaces – pasitelkti Codespace slaptuosius duomenis. Daugiau informacijos rasite [Codespaces slaptųjų duomenų valdymo](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) vadove.


## Pamokos ir techniniai reikalavimai

Kurse yra „Learn“ pamokų, kuriose aiškinamos generatyviojo DI sąvokos, ir „Build“ pamokų su praktiniais kodo pavyzdžiais, pateiktais **Python** ir **TypeScript** kalbomis, jei įmanoma.

Programavimo pamokose naudojame Azure OpenAI sistemoje Microsoft Foundry. Jums reikės Azure prenumeratos ir API rakto. Prieiga atvira – prašymo teikti nereikia – todėl galite [sukurti Microsoft Foundry išteklių ir įdiegti modelį](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) kad gautumėte galinį punktą ir raktą.

Kiekvienoje programavimo pamokoje taip pat pateikiamas `README.md` failas, kuriame galite peržiūrėti kodą ir rezultatus nieko nepaleisdami.

## Pirmasis Azure OpenAI paslaugos naudojimas

Jei Azure OpenAI paslaugą naudojate pirmą kartą, vadovaukitės šiuo vadovu, kuriame paaiškinta, kaip [sukurti ir įdiegti Azure OpenAI paslaugos išteklių.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Pirmasis OpenAI API naudojimas

Jei OpenAI API naudojate pirmą kartą, vadovaukitės vadovu, kuriame paaiškinta, kaip [sukurti ir naudoti sąsają.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Susipažinkite su kitais besimokančiaisiais

Sukūrėme kanalus oficialiame [AI Community Discord serveryje](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) skirtus susipažinti su kitais besimokančiaisiais. Tai puikus būdas užmegzti ryšius su bendraminčiais verslininkais, kūrėjais, studentais ir visais, norinčiais pagilinti generatyviojo DI žinias.

[![Prisijungti prie Discord kanalo](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Projekto komanda taip pat bus šiame Discord serveryje ir padės besimokantiesiems.

## Prisidėkite

Šis kursas yra atvirojo kodo projektas. Jei pastebėjote, ką būtų galima patobulinti, arba radote problemų, sukurkite [pakeitimų užklausą](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) arba pateikite [GitHub problemos įrašą](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Projekto komanda stebės visus indėlius. Prisidėjimas prie atvirojo kodo projektų – puikus būdas kurti karjerą generatyviojo DI srityje.

Norint prisidėti, dažniausiai reikia sutikti su Bendraautorio licencine sutartimi (CLA) ir patvirtinti, kad turite teisę suteikti mums teises naudoti savo indėlį ir jas suteikiate. Daugiau informacijos rasite [CLA – Bendraautorio licencinės sutarties svetainėje](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Svarbu: versdami tekstą šioje saugykloje nenaudokite automatinio vertimo. Vertimus tikrins bendruomenė, todėl vertimus siūlykite tik tomis kalbomis, kurias gerai mokate.

Kai pateiksite pakeitimų užklausą, CLA botas automatiškai nustatys, ar turite pateikti CLA, ir atitinkamai pažymės PR (pvz., žyma ar komentaras). Tiesiog vykdykite boto pateiktas instrukcijas. Tai reikės padaryti tik vieną kartą visoms saugykloms, kuriose naudojama mūsų CLA.

Šiame projekte taikomas [„Microsoft“ atvirojo kodo elgesio kodeksas](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Daugiau informacijos rasite elgesio kodekso DUK arba kreipkitės [el. paštu į opencode](mailto:opencode@microsoft.com) jei turite papildomų klausimų ar komentarų.

## Pradėkime

Dabar, kai atlikote reikiamus veiksmus ir esate pasirengę dalyvauti šiame kurse, pradėkime nuo [įvado į generatyvųjį DI ir LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->