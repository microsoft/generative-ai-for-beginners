# Selle kursuse alustamine

Meil on väga hea meel, et alustad seda kursust ja näed, mida generatiivne tehisintellekt sind looma innustab!

Sinu edu tagamiseks kirjeldatakse sellel lehel seadistamise etappe, tehnilisi nõudeid ja seda, kust vajaduse korral abi saada.

## Seadistamise etapid

Kursuse alustamiseks pead läbima järgmised etapid.

### 1. Tee sellest repost fork

[Forki kogu see repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) enda GitHubi kontole, et saaksid koodi muuta ja ülesanded lahendada. Võid ka [lisada tärni (🌟) sellele repole](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) et selle ja seotud repode leidmine oleks lihtsam.

### 2. Loo Codespace

Koodi käivitamisel sõltuvustega seotud probleemide vältimiseks soovitame kursust läbida [GitHub Codespacesis](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Oma forkis: **Code -> Codespaces -> New on main**

![Dialoog, kus kuvatakse nupud Codespace’i loomiseks](../../../translated_images/et/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Lisa OpenAI näidete jaoks salajane võti

1. ⚙️ Hammasrattaikoon -> Command Pallete-> Codespaces : Manage user secret -> Lisa uus salajane võti.
2. Nimi OPENAI_API_KEY, kleebi oma võti ja salvesta.

Tunni [17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)jaoks jäta see API-võtme lisamise etapp vahele. Selle Python- ja .NET-näidetes kasutatakse Foundry projektiga sisselogimiseks Microsoft Entra ID-d. Järgi tunnis esitatud sõltuvuste ja keskkonna seadistamise juhiseid, sealhulgas Python 3.12 või uuema versiooni nõuet ((soovitatav on 3.14.11)) või .NET 8 SDK-d või uuemat.

### 3. Mis edasi?

| Soovin…          | Minna…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Alusta 1. tunniga      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Töötada võrguühenduseta        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Seadistada LLM-i pakkuja | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Tutvuda teiste õppijatega | [Liitu meie Discordi serveriga](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Tõrkeotsing


| Probleem                                   | Lahendus                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Konteineri koostamine takerdus > 10 min            | **Codespaces ➜ „Rebuild Container”**                            |
| `python: command not found`               | Terminal ei ühendanud; klõpsa **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI-st            | Vale / aegunud `OPENAI_API_KEY`                                |
| VS Code kuvab „Dev container mounting…”   | Värskenda brauseri vahekaarti — Codespaces kaotab mõnikord ühenduse   |
| Märkmiku kernel puudub                   | Märkmiku menüü ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unixil põhinevad süsteemid:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Muuda `.env` faili**: Ava `.env` fail tekstiredaktoris (nt VS Code’is, Notepad++-is või mõnes muus redaktoris). Lisa faili järgmised read, asendades kohatäited oma Microsoft Foundry Modelsi lõpp-punkti ja võtmega (vaata [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) kust neid saada):

   > **Märkus:** Kasuta [Microsoft Foundry Modelsi](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) hostitud mudelite jaoks. [17. tund](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) kasutab mudeli API-võtmete asemel Microsoft Entra ID-d; järgi tunnis esitatud seadistusjuhiseid.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salvesta fail**: Salvesta muudatused ja sulge tekstiredaktor.

5. **Installi `python-dotenv`**: Kui sa pole seda veel teinud, pead installima `python-dotenv` paketi, et laadida keskkonnamuutujad `.env` failist oma Pythoni rakendusse. Saad selle installida käsuga `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Laadi Pythoni skriptis keskkonnamuutujad**: Kasuta Pythoni skriptis `python-dotenv` paketti, et laadida keskkonnamuutujad `.env` failist:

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

Valmis! Oled edukalt loonud `.env` faili, lisanud sinna oma Microsoft Foundry Modelsi mandaadid ja laadinud need Pythoni rakendusse.

## Kuidas arvutis kohapeal käivitada

Pythoni näidete kohapeal käivitamiseks [installi Python 3.14.11](https://www.python.org/downloads/release/python-31411/) ja järgi [kohapealse seadistamise juhendit](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 on kursuse miinimumnõue. Tunnil 17 on oma sõltuvused; selle .NET-i alternatiiv nõuab .NET 8 SDK-d või uuemat.

Seejärel tuleb repo kasutamiseks see kloonida:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Kui kõik on alla laaditud, saad alustada!

## Valikulised etapid

### Miniconda installimine

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) on kergekaaluline installer [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)ja Pythoni ning mõne paketi installimiseks.
Conda ise on paketihaldur, mille abil on lihtne seadistada ja vahetada erinevaid Pythoni [**virtuaalkeskkondi**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ja pakette. See on kasulik ka selliste pakettide installimiseks, mida ei saa hankida `pip`.

Saad järgida [MiniConda installimise juhendit](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) selle seadistamiseks.

Kui Miniconda on installitud, pead kloonima [repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (kui sa pole seda juba teinud)

Kasuta kaasasolevat `.devcontainer/environment.yml` faili. See valib Conda
kanalis saadaoleva uusima Pythoni 3.14 `defaults` :

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda väljalasked võivad Python.org-i omadest maha jääda. Python 3.14.11 täpse versiooni kasutamiseks
järgi juhendi [kohapealse seadistamise juhendis toodud Pythoni natiivset paigaldusviisi](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Kui tunnil on oma nõuete fail, loo eraldi keskkond ja
installi need nõuded, selle asemel et SDK-pinu kokku segada.

Kui see on tehtud, saad luua Conda keskkonna, käivitades käsureal alltoodud käsud/terminalis

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Vaata [Conda keskkondade juhendit](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) kui sul tekib probleeme.

### Visual Studio Code’i kasutamine Pythoni laiendusega

Soovitame selle kursuse jaoks kasutada [Visual Studio Code’i (VS Code’i)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) redaktorit koos installitud [Pythoni laiendusega](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) . See on siiski vaid soovitus, mitte kohustuslik nõue

> **Märkus**: Kui avad kursuse repo VS Code’is, saad projekti seadistada konteineris. See on võimalik tänu [spetsiaalsele `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) kaustale kursuse repos. Sellest lähemalt hiljem.

> **Märkus**: Kui kloonid kataloogi ja avad selle VS Code’is, soovitatakse sul automaatselt installida Pythoni laiendus.

> **Märkus**: Kui VS Code soovitab repo konteineris uuesti avada, keeldu sellest, et kasutada kohapeal installitud Pythoni versiooni.

### Jupyteri kasutamine brauseris

Projekti kallal saab töötada ka [Jupyteri keskkonnas](https://jupyter.org?WT.mc_id=academic-105485-koreyst) otse brauseris. Nii klassikaline Jupyter kui ka [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) pakuvad üsna mugavat arenduskeskkonda, kus on näiteks automaatne koodi täiendamine, koodi esiletõstmine jms.

Jupyteri kohapeal käivitamiseks ava terminal/ja käsurida, liigu kursuse kataloogi ning käivita:

```bash
jupyter notebook
```

või

```bash
jupyterhub
```

See käivitab Jupyteri eksemplari ja selle kasutamiseks vajalik URL kuvatakse käsurea aknas.

Kui avad URL-i, peaksid nägema kursuse sisukorda ja saama liikuda mis tahes `*.ipynb` faili juurde. Näiteks `08-building-search-applications/python/oai-solution.ipynb`.

### Konteineris käivitamine

Arvutis või Codespace’is kõige seadistamise asemel saab kasutada ka [konteinerit](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Kursuse repos olev spetsiaalne `.devcontainer` kaust võimaldab VS Code’il projekti konteineris seadistada. Väljaspool Codespacesi eeldab see Dockeri installimist ja, ausalt öeldes, nõuab üsna palju tööd, seega soovitame seda vaid neile, kel on konteineritega töötamise kogemus.

Üks parimaid viise API-võtmete kaitsmiseks GitHub Codespacesi kasutamisel on Codespace’i saladuste kasutamine. Lisateabe saamiseks järgi [Codespacesi saladuste haldamise](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) juhendit.


## Õppetunnid ja tehnilised nõuded

Kursusel on generatiivse tehisintellekti mõisteid selgitavad „Õpi“-tunnid ja praktiliste koodinäidetega „Ehita“-tunnid nii **Pythonis** kui ka **TypeScriptis** kui võimalik.

Kooditundides kasutame Microsoft Foundry keskkonnas Azure OpenAI-d. Sul on vaja Azure’i tellimust ja API-võtit. Juurdepääs on avatud — taotlust pole vaja esitada — nii et saad [luua Microsoft Foundry ressursi ja juurutada mudeli](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) et saada oma lõpp-punkt ja võti.

Iga kooditunni juurde kuulub ka `README.md` fail, kus saad koodi ja väljundeid vaadata ilma midagi käivitamata.

## Azure OpenAI teenuse esmakordne kasutamine

Kui kasutad Azure OpenAI teenust esimest korda, järgi seda juhendit, kus selgitatakse, kuidas [luua ja juurutada Azure OpenAI teenuse ressurss.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API esmakordne kasutamine

Kui kasutad OpenAI API-t esimest korda, järgi juhendit, kus selgitatakse, kuidas [liidest luua ja kasutada.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Tutvu teiste õppijatega

Oleme loonud kanalid meie ametlikus [AI Community Discordi serveris](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) teiste õppijatega tutvumiseks. See on suurepärane võimalus luua kontakte teiste sarnaste huvidega ettevõtjate, arendajate, õpilaste ja kõigiga, kes soovivad generatiivse tehisintellekti alal edasi areneda.

[![Liitu Discordi kanaliga](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Projektimeeskond aitab õppijaid ka selles Discordi serveris.

## Panusta

See kursus on avatud lähtekoodiga algatus. Kui märkad parandamist vajavaid kohti või probleeme, loo palun [pull request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) või esita [GitHubi probleem](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Projektimeeskond jälgib kõiki panuseid. Avatud lähtekoodiga projektidesse panustamine on suurepärane viis oma karjääri edendamiseks generatiivse tehisintellekti valdkonnas.

Enamiku panuste tegemiseks tuleb nõustuda panustaja litsentsilepinguga (CLA-ga) millega kinnitad, et sul on õigus anda ja sa tegelikult annad meile õiguse oma panust kasutada. Üksikasjad leiad veebisaidilt [CLA ehk panustaja litsentsilepingu veebisait](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Tähtis: selle repo teksti tõlkides ära kasuta masintõlget. Kontrollime tõlkeid kogukonna abiga, seega võta tõlkimine ette vaid keeltesse, mida valdad.

Pull request’i esitamisel teeb CLA-bot automaatselt kindlaks, kas pead esitama CLA, ja lisab PR-ile vastava teabe (nt sildi või kommentaari). Järgi lihtsalt roboti antud juhiseid. Seda pead tegema ainult ühe korra kõigis meie CLA-d kasutavates repodes.

See projekt järgib [Microsofti avatud lähtekoodi käitumiskoodeksit](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Lisateavet leiad käitumiskoodeksi KKK-st või võta ühendust: [Saada opencode’ile e-kiri](mailto:opencode@microsoft.com) kui sul on veel küsimusi või kommentaare.

## Alustame

Nüüd, kui oled kursuse läbimiseks vajalikud etapid läbinud, alustame [generatiivse tehisintellekti ja LLM-ide tutvustusega](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->