# Alustame selle kursusega

Meil on väga hea meel, et alustate seda kursust, ja tahame näha, mida generatiivne tehisintellekt teid looma inspireerib!

Et teil läheks hästi, kirjeldame sellel lehel seadistamise samme, tehnilisi nõudeid ja seda, kust vajaduse korral abi saada.

## Seadistamise sammud

Selle kursusega alustamiseks peate tegema järgmised sammud.

Kõigepealt valige, kus teie **mudel** töötab. Pythoni käivitamine sülearvutis ei
tähenda automaatselt, et õppetund töötab võrguühenduseta: pilvenäidised saadavad endiselt päringuid
nende seadistatud teenusepakkujale. Enne mudeli valimist või juurutuse eest tasumist tutvuge [teenusepakkuja ja elutsükli juhendiga](./03-providers.md?WT.mc_id=academic-105485-koreyst)
.

| Eesmärk | Lähtekoht |
| --- | --- |
| Kasuta Microsoft Foundry pilvemudeleid | Järgige [pilveteenusepakkuja seadistamise juhendit](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Iga mudel vajab juurutust, lubatud autentimismeetodit ja elutsükli kontrolli. |
| Kasuta ressurssi, kus Foundry API-võtmed on keelatud | Kasutage [võtmeta Lesson 06 Pythoni näidist](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) või Lesson 17 enda seadistust. Teised võtmepõhised näidised vajavad kohandamist; üksnes CLI-sse sisselogimine ei muuda nende autentimist. |
| Kontrolli allalaaditud mudelit oma seadmes | Järgige [Foundry Locali teksti diagnostikat](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). See on valikuline eelkontroll, mitte pilvelaborite heakskiidetud asendus kuueks kuuks. Käivitage see seadmes, väljaspool Codespacesi. |

### 1. Tee sellest hoidlast fork

[Tee kogu sellest hoidlast fork](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) oma GitHubi kontole, et saaksite koodi muuta ja ülesanded lahendada. Samuti saate [panna sellele tärni (🌟) sellele hoidlale](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) , et seda ja seotud hoidlaid oleks lihtsam leida.

### 2. Loo codespace

Koodi käivitamisel sõltuvusprobleemide vältimiseks soovitame seda kursust kasutada [GitHub Codespacesis](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Oma forkis: **Kood –> Codespaces –> Uus harust main**

![Dialoogiboks, kus kuvatakse codespace'i loomise nupud](../../../translated_images/et/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Lisa OpenAI näidete jaoks salajane väärtus

1. ⚙️ hammasrattaikoon –> Käsupalett –> Codespaces: halda kasutaja salajasi väärtusi –> Lisa uus salajane väärtus.
2. Nimi OPENAI_API_KEY, kleebi võti ja salvesta.

Lesson 17 [jaoks](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)jäta see API-võtme etapp vahele. Selle Pythoni ja .NET-i näidised kasutavad Foundry projektis Microsoft Entra ID-ga sisselogimist. Järgi õppetunni enda sõltuvuste ja keskkonna seadistamise juhiseid, sealhulgas Python 3.12+ (soovitatavalt 3.14.11) või .NET 8 SDK-d või uuemat.

### 3. Mis edasi?

| Soovin…          | Mine…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Alusta 1. õppetunniga      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Tööta võrguühenduseta        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Seadista LLM-i teenusepakkuja | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Tutvu teiste õppijatega | [Liitu meie Discordi kanaliga](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Tõrkeotsing


| Tõrge                                   | Lahendus                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Konteineri järk on kinni > 10 min            | **Codespaces ➜ „Rebuild Container”**                            |
| `python: command not found`               | Terminal ei ühendu; klõpsake **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI-st            | Vale / aegunud `OPENAI_API_KEY`                                |
| VS Code kuvab „Dev container mounting…”   | Värskenda brauseri vahekaarti — Codespaces kaotab mõnikord ühenduse   |
| Märkmiku kernel puudub                   | Märkmiku menüü ➜ **Kernel ▸ Vali kernel ▸ Python 3**           |

   Unix-põhised süsteemid:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Muuda `.env` faili**: Ava `.env` fail tekstiredaktoris (nt VS Code'is, Notepad++-is või mõnes muus redaktoris). Lisa faili järgmised read ja asenda kohatäited oma Microsoft Foundry Modelsi tegeliku lõpp-punkti ja võtmega (vaata [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) kuidas need hankida):

   > **Märkus:** Kasuta [Microsoft Foundry Modelsi](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) majutatud mudelite jaoks. [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) kasutab mudeli API-võtmete asemel Microsoft Entra ID-d; järgi õppetunni enda seadistusjuhiseid.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salvesta fail**: Salvesta muudatused ja sulge tekstiredaktor.

5. **Installi `python-dotenv`**: Kui sa pole seda juba teinud, pead installima `python-dotenv` paketi keskkonnamuutujate laadimiseks `.env` failist oma Pythoni rakendusse. Selle saad installida käsuga `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Laadi keskkonnamuutujad Pythoni skriptis**: Kasuta oma Pythoni skriptis `python-dotenv` paketti keskkonnamuutujate laadimiseks `.env` failist:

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

Ongi kõik! Oled edukalt loonud `.env` faili, lisanud oma Microsoft Foundry Modelsi identimisteabe ja laadinud selle Pythoni rakendusse.

## Kuidas arvutis kohapeal käivitada

Pythoni näidiste kohapeal käivitamiseks [installi Python 3.14.11](https://www.python.org/downloads/release/python-31411/) ja järgi [kohapealse seadistamise juhendit](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Kursuse miinimumnõue on Python 3.12. Lesson 17-l on oma sõltuvused; selle .NET-i alternatiiv nõuab .NET 8 SDK-d või uuemat.

Seejärel pead hoidla kasutamiseks selle kloonima:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Kui kõik on välja võetud, võid alustada!

## Valikulised sammud

### Miniconda installimine

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) on kerge installer [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythoni ja mõne paketi installimiseks.
Conda ise on paketihaldur, mis muudab eri Pythoni [**virtuaalkeskkondade**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ja pakettide seadistamise ning nende vahel vahetamise lihtsaks. See on kasulik ka selliste pakettide installimiseks, mis pole saadaval `pip`.

Võid järgida [MiniConda installijuhendit](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) selle seadistamiseks.

Kui Miniconda on installitud, pead kloonima [hoidla](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (, kui sa pole seda juba teinud)

Kasuta kaasasolevat `.devcontainer/environment.yml` faili. See valib Conda uusima saadaoleva Pythoni versiooni
3.14 paiga `defaults` kanalis:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda väljalasked võivad Python.org-ist maha jääda. Täpse Python 3.14.11 väljalaske kasutamiseks
järgi [kohapealse seadistamise juhendis olevat](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Õppetunni jaoks, millel on oma nõuete fail, loo eraldi keskkond ja
installi need nõuded selle asemel, et SDK-komplekte segada.

Kui see on tehtud, saad luua Conda keskkonna, käivitades alltoodud käsud käsurea/terminalis

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Probleemide korral vaata [Conda keskkondade juhendit](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### Visual Studio Code'i kasutamine Pythoni tugilaiendiga

Soovitame kasutada [Visual Studio Code'i (VS Code'i)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) redaktorit, kuhu on installitud [Pythoni tugilaiend](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) . See on siiski pigem soovitus, mitte kindel nõue

> **Märkus**: Kursuse hoidla VS Code'is avades saad projekti seadistada konteineris. Seda võimaldab [spetsiaalne `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) kataloog kursuse hoidlas. Sellest lähemalt hiljem.

> **Märkus**: Kui kloonid kataloogi ja avad selle VS Code'is, soovitab see automaatselt installida Pythoni tugilaiendi.

> **Märkus**: Kui VS Code soovitab hoidla konteineris uuesti avada, keeldu sellest, et kasutada kohapeal installitud Pythoni versiooni.

### Jupyteri kasutamine brauseris

Projekti saad kasutada ka [Jupyteri keskkonnas](https://jupyter.org?WT.mc_id=academic-105485-koreyst) otse brauseris. Nii klassikaline Jupyter kui ka [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) pakuvad üsna meeldivat arenduskeskkonda, kus on näiteks automaatne lõpetamine, koodi esiletõstmine jne.

Jupyteri kohapeal käivitamiseks ava terminal/käsurida, liigu kursuse kataloogi ja käivita:

```bash
jupyter notebook
```

või

```bash
jupyterhub
```

See käivitab Jupyteri eksemplari ning sellele juurdepääsu URL kuvatakse käsureaaknas.

URL-i avades peaksid nägema kursuse ülevaadet ja saama liikuda mis tahes `*.ipynb` faili juurde. Näiteks `08-building-search-applications/python/oai-solution.ipynb`.

### Käivitamine konteineris

Alternatiivina kõige arvutis või Codespace'is seadistamisele saad kasutada [konteinerit](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Spetsiaalne `.devcontainer` kaust kursuse hoidlas võimaldab VS Code'il seadistada projekti konteineris. Väljaspool Codespacesi tuleb installida Docker ja ausalt öeldes nõuab see veidi tööd, seega soovitame seda ainult neile, kellel on konteineritega töötamise kogemus.

Üks parimaid viise API-võtmete kaitsmiseks GitHub Codespacesi kasutamisel on Codespace'i salajaste väärtuste kasutamine. Lisateabe saamiseks järgi [Codespacesi salajaste väärtuste haldamise](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) juhendit.


## Õppetunnid ja tehnilised nõuded

Kursusel on „Learn“-õppetunnid, mis selgitavad generatiivse tehisintellekti mõisteid, ning praktiliste koodinäidetega „Build“-õppetunnid nii **Pythonis** kui ka **TypeScriptis** , kui võimalik.

Paljudes kodeerimisõppetundides kasutatakse Azure OpenAI-t Microsoft Foundrys. Sul on vaja Azure'i
tellimust, sobivat mudeli juurutust ja selle näidise toetatud autentimismeetodit
. Mudelile juurdepääs, regioon, kvoot ja elutsükkel on erinevad. Järgi
[teenusepakkuja seadistusjuhendit](./03-providers.md?WT.mc_id=academic-105485-koreyst) selle asemel et
eeldada, et iga ressurss lubab API-võtmeid või et kataloogi kõiki mudeleid saab juurutada.

Iga kodeerimisõppetund sisaldab ka `README.md` faili, kus saad koodi ja väljundeid vaadata ilma midagi käivitamata.

## Azure OpenAI teenuse esmakordne kasutamine

Kui kasutad Azure OpenAI teenust esimest korda, järgi juhendit, kus selgitatakse, kuidas [luua ja juurutada Azure OpenAI teenuse ressurss.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API esmakordne kasutamine

Kui kasutad OpenAI API-t esimest korda, järgi juhendit, kus selgitatakse, kuidas [liidest luua ja kasutada.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Tutvu teiste õppijatega

Oleme loonud kanalid meie ametlikus [AI Community Discordi serveris](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) teiste õppijatega tutvumiseks. See on suurepärane võimalus suhelda teiste sarnaste huvidega ettevõtjate, loojate, õppurite ja kõigiga, kes soovivad generatiivse tehisintellekti alal edasi jõuda.

[![Liitu Discordi kanaliga](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Projekti meeskond on samuti selles Discordi serveris, et õppijaid aidata.

## Panusta

See kursus on avatud lähtekoodiga algatus. Kui märkad parendusvõimalusi või probleeme, loo [tõmbetaotlus](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) või registreeri [GitHubi probleem](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Projekti meeskond jälgib kõiki panuseid. Avatud lähtekoodiga projektidesse panustamine on suurepärane viis oma karjääri edendamiseks generatiivse tehisintellekti valdkonnas.

Enamiku panuste puhul pead nõustuma panustaja litsentsilepinguga (CLA) millega kinnitad, et sul on õigus anda meile oma panuse kasutamise õigused ja et sa seda ka teed. Lisateavet leiad veebisaidilt [CLA ehk panustaja litsentsilepingu veebisait](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Tähtis: seda hoidlat tõlkides ära kasuta masintõlget. Kontrollime tõlkeid kogukonna abiga, seega osale tõlkimisel ainult keeltesse, mida valdad.

Tõmbetaotluse esitamisel teeb CLA-bot automaatselt kindlaks, kas pead esitama CLA, ja lisab PR-ile vastava märgistuse (nt silt või kommentaar). Järgi lihtsalt roboti antud juhiseid. Seda tuleb teha ainult üks kord kõigis meie CLA-d kasutavates hoidlates.

See projekt on kasutusele võtnud [Microsofti avatud lähtekoodi käitumisjuhendi](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Lisateavet leiad käitumisjuhendi KKK-st või võta ühendust [opencode'i e-postiga](mailto:opencode@microsoft.com) lisaküsimuste või kommentaaride korral.

## Alustame

Nüüd, kui olete selle kursuse läbimiseks vajalikud sammud lõpetanud, alustame [generatiivse tehisintellekti ja LLM-ide tutvustusega](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->