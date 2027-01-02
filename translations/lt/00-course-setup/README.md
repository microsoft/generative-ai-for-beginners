# Darbo su šiuo kursu pradžia

Labai džiaugiamės, kad pradedate šį kursą, ir nekantraujame pamatyti, ką įkvėps jus kurti generatyvusis DI!

Kad kursas būtų sėkmingas, šiame puslapyje aprašyti sąrankos veiksmai, techniniai reikalavimai ir vietos, kuriose prireikus galite gauti pagalbos.

## Sąrankos veiksmai

Norėdami pradėti šį kursą, turėsite atlikti šiuos veiksmus.

Pirmiausia pasirinkite, kur veiks jūsų **modelis** veiks. Paleidus Python jūsų nešiojamajame kompiuteryje, pamoka
netampa automatiškai pasiekiama neprisijungus: debesijos pavyzdžiai vis tiek siunčia užklausas
jų sukonfigūruotam teikėjui. Prieš pasirinkdami modelį ar mokėdami už diegimą, peržiūrėkite [teikėjo ir gyvavimo ciklo vadovą](./03-providers.md?WT.mc_id=academic-105485-koreyst)
.

| Jūsų tikslas | Pradžios taškas |
| --- | --- |
| Naudoti Microsoft Foundry debesijos modelius | Vadovaukitės [debesijos teikėjo sąrankos instrukcijomis](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Kiekvienam modeliui reikia diegimo, leidžiamo autentifikavimo metodo ir gyvavimo ciklo patikros. |
| Naudoti Foundry išteklių, kuriame API raktai išjungti | Naudokite [Lesson 06 Python pavyzdį be raktų](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) arba atlikite atskirą Lesson 17 sąranką. Kitus pavyzdžius, kuriems reikalingi raktai, reikia pritaikyti; vien prisijungimas per CLI jų autentifikavimo metodo nepakeičia. |
| Patikrinti atsisiųstą modelį savo įrenginyje | Vadovaukitės [Foundry Local teksto diagnostikos instrukcijomis](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Tai pasirenkama peržiūros patikra, o ne debesijos laboratorinių darbų pakaitalas, patvirtintas šešiems mėnesiams. Paleiskite ją tiesiogiai, ne Codespaces aplinkoje. |

### 1. Sukurkite šio repo atšaką

[Sukurkite viso šio repo atšaką](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) savo GitHub paskyroje, kad galėtumėte keisti bet kokį kodą ir atlikti užduotis. Taip pat galite [pažymėti žvaigždute (🌟) šį repo](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) kad būtų lengviau jį ir susijusius repo rasti.

### 2. Sukurkite codespace

Kad paleidžiant kodą nekiltų priklausomybių problemų, rekomenduojame šį kursą vykdyti [GitHub Codespaces aplinkoje](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Savo atšakoje: **Code –> Codespaces –> New on main**

![Dialogo langas su mygtukais codespace sukurti](../../../translated_images/lt/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Pridėkite OpenAI pavyzdžiams skirtą slaptąją reikšmę

1. ⚙️ krumpliaračio piktograma –> Command Pallete –> Codespaces : Manage user secret –> Pridėti naują slaptąją reikšmę.
2. Pavadinimas OPENAI_API_KEY, įklijuokite raktą ir spustelėkite Save.

Jei naudojate [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), šį API rakto veiksmą praleiskite. Jo Python ir .NET pavyzdžiuose naudojamas prisijungimas per Microsoft Entra ID su Foundry projektu. Atlikite pačioje pamokoje nurodytą priklausomybių ir aplinkos sąranką, įskaitant Python 3.12+ (rekomenduojama 3.14.11 versija) arba .NET 8 SDK ar naujesnę versiją.

### 3. Kas toliau?

| Noriu…          | Eiti į…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Pradėti Lesson 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Dirbti neprisijungus        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Nustatyti LLM teikėją | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Susipažinti su kitais besimokančiaisiais | [Prisijunkite prie mūsų Discord serverio](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Trikčių šalinimas


| Požymis                                   | Sprendimas                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Konteinerio kūrimas užstrigo > 10 min.            | **Codespaces ➜ „Rebuild Container“”**                            |
| `python: command not found`               | Terminalas neprisijungė; spustelėkite **+** ➜ *bash*                    |
| `401 Unauthorized` iš OpenAI            | Neteisingas / nebegaliojantis `OPENAI_API_KEY`                                |
| VS Code rodo „Dev container mounting…“   | Atnaujinkite naršyklės skirtuką – kartais Codespaces praranda ryšį   |
| Trūksta bloknoto branduolio                   | Bloknoto meniu ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix pagrindu veikiančios sistemos:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Redaguokite `.env` failą**: Atidarykite `.env` failą teksto rengyklėje (pvz., VS Code, Notepad++ ar bet kurioje kitoje rengyklėje). Į failą įtraukite šias eilutes ir vietaženklius pakeiskite tikruoju Microsoft Foundry Models galiniu punktu ir raktu (žr. [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) kaip juos gauti):

   > **Pastaba:** Naudokite [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) priglobtiems modeliams. [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) naudojamas Microsoft Entra ID, o ne modelio API raktai; vadovaukitės sąrankos instrukcijomis, pateiktomis pačioje pamokoje.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Išsaugokite failą**: Išsaugokite pakeitimus ir uždarykite teksto rengyklę.

5. **Įdiekite `python-dotenv`**: Jei dar neįdiegėte, turėsite įdiegti `python-dotenv` paketą aplinkos kintamiesiems iš `.env` failo įkelti į Python programą. Jį galite įdiegti naudodami `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Įkelkite aplinkos kintamuosius į Python scenarijų**: Python scenarijuje naudokite `python-dotenv` paketą, kad įkeltumėte aplinkos kintamuosius iš `.env` failo:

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

Štai ir viskas! Sėkmingai sukūrėte `.env` failą, įtraukėte Microsoft Foundry Models kredencialus ir įkėlėte juos į Python programą.

## Kaip paleisti vietiniame kompiuteryje

Norėdami Python pavyzdžius paleisti vietoje, [įdiekite Python 3.14.11](https://www.python.org/downloads/release/python-31411/) ir vadovaukitės [vietinės sąrankos vadovu](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Minimali kurso versija yra Python 3.12. Lesson 17 turi atskiras priklausomybes; alternatyvai su .NET reikia .NET 8 SDK ar naujesnės versijos.

Tada, norėdami naudoti repo, turite jį klonuoti:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Kai viską turėsite, galėsite pradėti!

## Pasirenkami veiksmai

### Miniconda diegimas

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) yra lengvas diegimo įrankis, skirtas įdiegti [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ir kelis paketus.
Pati Conda yra paketų tvarkytuvė, leidžianti lengvai nustatyti ir perjungti skirtingas Python [**virtualiąsias aplinkas**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ir paketus. Ji taip pat praverčia diegiant paketus, kurių nėra per `pip`.

Galite vadovautis [MiniConda diegimo vadovu](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) ir ją nustatyti.

Įdiegę Miniconda, turite klonuoti [repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (jei to dar nepadarėte)

Naudokite pateiktą `.devcontainer/environment.yml` failą. Jame parenkama naujausia Python
3.14 pataisos versija, pasiekiama Conda `defaults` kanale:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda leidimai gali atsilikti nuo Python.org. Norėdami naudoti tikslią Python 3.14.11 versiją,
vadovaukitės vietinės Python versijos parinktimi, pateikta [vietinės sąrankos vadove](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Pamokai, kuriai reikalingas atskiras reikalavimų failas, sukurkite atskirą aplinką ir
įdiekite tuos reikalavimus, nemaišydami SDK rinkinių.

Tai atlikę, galite sukurti Conda aplinką, komandų eilutėje paleisdami toliau pateiktas komandas/terminale

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Jei kyla problemų, žr. [Conda aplinkų vadovą](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Visual Studio Code naudojimas su Python palaikymo plėtiniu

Rekomenduojame šiam kursui naudoti [Visual Studio Code ((VS Code))](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) redaktorių su įdiegtu [Python palaikymo plėtiniu](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) . Tačiau tai tik rekomendacija, o ne būtinas reikalavimas

> **Pastaba**: Atidarę kurso repo VS Code, galėsite nustatyti projektą konteineryje. Tai įmanoma dėl [specialaus `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) katalogo, esančio kurso repo. Apie tai – vėliau.

> **Pastaba**: Kai klonuosite ir atidarysite katalogą VS Code, programa automatiškai pasiūlys įdiegti Python palaikymo plėtinį.

> **Pastaba**: Jei VS Code pasiūlys iš naujo atidaryti repo konteineryje, atsisakykite, kad galėtumėte naudoti vietoje įdiegtą Python versiją.

### Jupyter naudojimas naršyklėje

Taip pat galite dirbti su projektu naudodami [Jupyter aplinką](https://jupyter.org?WT.mc_id=academic-105485-koreyst) tiesiog naršyklėje. Tiek klasikinė Jupyter, tiek [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) suteikia patogią kūrimo aplinką su tokiomis funkcijomis kaip automatinis užbaigimas, kodo paryškinimas ir kt.

Norėdami paleisti Jupyter vietoje, atidarykite terminalą/komandų eilutę, pereikite į kurso katalogą ir paleiskite:

```bash
jupyter notebook
```

arba

```bash
jupyterhub
```

Taip bus paleista Jupyter aplinka, o jos URL bus parodytas komandų eilutės lange.

Atidarę URL, turėtumėte matyti kurso planą ir galėti pereiti prie bet kurio `*.ipynb` failo. Pavyzdžiui, `08-building-search-applications/python/oai-solution.ipynb`.

### Paleidimas konteineryje

Užuot viską nustatę savo kompiuteryje ar Codespace, galite naudoti [konteinerį](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Specialusis `.devcontainer` katalogas kurso repo leidžia VS Code nustatyti projektą konteineryje. Ne Codespaces aplinkoje tam reikės įdiegti Docker, be to, tai gana nemažai darbo, todėl šią parinktį rekomenduojame tik tiems, kurie turi darbo su konteineriais patirties.

Vienas geriausių būdų apsaugoti API raktus naudojant GitHub Codespaces – pasitelkti Codespace slaptąsias reikšmes. Daugiau sužinosite perskaitę [Codespaces slaptųjų reikšmių valdymo](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) vadovą.


## Pamokos ir techniniai reikalavimai

Kurse yra „Learn“ pamokų, kuriose aiškinamos generatyviojo DI sąvokos, ir „Build“ pamokų su praktiniais kodo pavyzdžiais, parašytais **Python** ir **TypeScript** kalbomis, jei įmanoma.

Daugelyje programavimo pamokų naudojama Azure OpenAI paslauga Microsoft Foundry. Jums reikia Azure
prenumeratos, tinkamo modelio diegimo ir autentifikavimo metodo, kurį palaiko
tas pavyzdys. Prieiga prie modelio, regionas, kvota ir gyvavimo ciklas skiriasi. Vadovaukitės
[teikėjo sąrankos instrukcijomis](./03-providers.md?WT.mc_id=academic-105485-koreyst) užuot
darę prielaidą, kad kiekviename ištekliuje leidžiami API raktai arba galima diegti kiekvieną katalogo modelį.

Kiekvienoje programavimo pamokoje taip pat yra `README.md` failas, kuriame galite peržiūrėti kodą ir išvestį nieko nepaleidę.

## Pirmasis darbas su Azure OpenAI paslauga

Jei Azure OpenAI paslaugą naudojate pirmą kartą, vadovaukitės šiuo vadovu, kuriame paaiškinta, kaip [sukurti ir įdiegti Azure OpenAI paslaugos išteklių.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Pirmasis darbas su OpenAI API

Jei OpenAI API naudojate pirmą kartą, vadovaukitės šiuo vadovu, kuriame paaiškinta, kaip [sukurti ir naudoti sąsają.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Susipažinkite su kitais besimokančiaisiais

Sukūrėme kanalus oficialiame [AI Community Discord serveryje](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) skirtus susipažinti su kitais besimokančiaisiais. Tai puikus būdas užmegzti ryšius su bendraminčiais verslininkais, kūrėjais, studentais ir visais, norinčiais tobulėti generatyviojo DI srityje.

[![Prisijunkite prie Discord kanalo](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Projekto komanda taip pat bus šiame Discord serveryje ir padės besimokantiesiems.

## Prisidėkite

Šis kursas yra atvirojo kodo iniciatyva. Jei pastebėjote, ką būtų galima patobulinti, arba radote problemų, sukurkite [pakeitimų užklausą](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) arba pateikite [GitHub problemos ataskaitą](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Projekto komanda stebės visus indėlius. Prisidėjimas prie atvirojo kodo – puikus būdas kurti karjerą generatyviojo DI srityje.

Daugeliui indėlių pateikti reikia sutikti su Bendraautorio licencijos sutartimi ((CLA)) ir patvirtinti, kad turite teisę suteikti ir iš tiesų suteikiate mums teises naudoti jūsų indėlį. Išsamesnės informacijos rasite [CLA – Bendraautorio licencijos sutarties svetainėje](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Svarbu: versdami tekstą šiame repo, nenaudokite mašininio vertimo. Vertimus tikrins bendruomenė, todėl vertimus siūlykite tik tomis kalbomis, kurias mokate gerai.

Kai pateiksite pakeitimų užklausą, CLA robotas automatiškai nustatys, ar turite pateikti CLA, ir atitinkamai pažymės PR (pvz., etikete ar komentaru). Tiesiog vykdykite roboto pateiktas instrukcijas. Tai reikės padaryti tik vieną kartą visuose mūsų CLA naudojančiuose repo.

Šis projektas vadovaujasi [Microsoft atvirojo kodo elgesio kodeksu](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Daugiau informacijos rasite Elgesio kodekso DUK arba susisiekite [el. paštu opencode](mailto:opencode@microsoft.com) jei turite papildomų klausimų ar komentarų.

## Pradėkime

Dabar, kai atlikote reikiamus veiksmus šiam kursui baigti, pradėkime nuo [įvado į generatyvinį dirbtinį intelektą ir didžiuosius kalbos modelius](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->