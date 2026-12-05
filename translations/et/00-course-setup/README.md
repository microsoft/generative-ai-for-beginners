# Selle kursuse alustamine

Meil on väga hea meel, et alustate selle kursusega ja näete, millest teid generatiivse tehisintellektiga loomiseks inspireeritakse!

Teie edu tagamiseks kirjeldab see leht seadistamise samme, tehnilisi nõudeid ja kust vajadusel abi saada.

## Seadistamise sammud

Kursuse alustamiseks peate täitma järgmised sammud.

### 1. Tehke selle hoidla fork

[Forkige see terviklik hoidla](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) oma GitHubi kontole, et saaksite koodi muuta ja väljakutseid lahendada. Saate ka [märgata (🌟) seda hoidlat](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst), et seda ja sellega seotud hoidlaid lihtsamini leida.

### 2. Looge koodiruumi (codespace)

Sõltuvusprobleemide vältimiseks koodi käitamisel soovitame selle kursuse läbimiseks kasutada [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Oma forkis: **Code -> Codespaces -> New on main**

![Dialoog, mis näitab nuppe koodiruumi loomiseks](../../../translated_images/et/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Lisage saladus OpenAI näidiste jaoks

1. ⚙️ Hammasratta ikoon -> Command Pallet -> Codespaces: Manage user secret -> Add a new secret.
2. Nimetage see OPENAI_API_KEY, kleepige oma võti, Salvestage.

Kui töötate [Õppetüki 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) kallal, jätke see API-võtme samm vahele. Selle Pythoni ja .NET näited kasutavad Microsoft Entra ID sisselogimist Foundry projekti kaudu. Järgige õppetüki enda sõltuvuste ja keskkonna seadistamist, sealhulgas Python 3.11+ või .NET 8 SDK või uuemat versiooni.

### 3. Mis edasi saab?

| Ma tahan…           | Mine…                                                                   |
|---------------------|-------------------------------------------------------------------------|
| Alusta 1. õppetundi | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Töötada võrguühenduseta | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Seadista LLM-teenuse pakkuja | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Kohtuda teiste õppijatega | [Liitu meie Discordiga](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Probleemide lahendamine


| Sümptom                                   | Lahendus                                                          |
|-------------------------------------------|------------------------------------------------------------------|
| Konteineri koostamine kinni > 10 min      | **Codespaces ➜ „Rebuild Container“**                             |
| `python: command not found`               | Terminal ei ühendunud; klõpsa **+** ➜ *bash*                     |
| `401 Unauthorized` OpenAI-st                | Vale / aegunud `OPENAI_API_KEY`                                  |
| VS Code kuvab „Dev container mounting…“    | Värskenda brauseri sakk — Codespaces kaotab vahel ühenduse       |
| Märkmiku tuum puudub                        | Märkmiku menüü ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-põhised süsteemid:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Redigeeri `.env` faili**: Ava `.env` fail tekstiredaktoris (nt VS Code, Notepad++ või mõnes muus redaktoris). Lisa faili järgmised read, asendades kohatäited oma tegeliku Microsoft Foundry Models lõpp-punkti ja võtmega (vt [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst), kuidas neid saada):

   > **Märkus:** Kasuta majutatud mudelite jaoks [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Õppetund 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) kasutab mudelite API võtmete asemel Microsoft Entra ID-d; järgi selle õppetunni lokaalseid juhiseid.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Salvesta fail**: Salvesta muudatused ja sulge tekstiredaktor.

5. **Paigalda `python-dotenv`**: Kui sa pole seda veel teinud, pead paigaldama `python-dotenv` paketi, et laadida keskkonnamuutujad `.env` failist oma Python rakendusse. Seda saad teha, kasutades `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Laadi keskkonnamuutujad oma Python skriptis**: Kasuta oma Python skriptis `python-dotenv` paketti, et laadida keskkonnamuutujad `.env` failist:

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

See on kõik! Sa lõid edukalt `.env` faili, lisasid oma Microsoft Foundry Models mandaadid ja laadisid need oma Python rakendusse.

## Kuidas käivitada kohapeal oma arvutis

Python näidete kohalikuks käivitamiseks [paigalda Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) ja kontrolli oma õppetunni nõudeid. Õppetund 17 nõuab Python 3.11+ ja selle enda sõltuvusi; selle .NET alternatiiv nõuab .NET 8 SDK-d või uuemat.

Repo kasutamiseks pead selle kloonima:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Kui kõik on alla laetud, võid alustada!

## Valikulised sammud

### Miniconda paigaldamine

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) on kerge installer [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Pythoni ning mõne paketi paigaldamiseks.
Conda ise on paketihaldur, mis lihtsustab erinevate Python [**virtuaalsete keskkondade**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ja pakettide seadistamist ning vahetamist. See on kasulik ka pakettide paigaldamisel, mida pole saadaval `pip` kaudu.

Järgi [MiniConda paigaldusjuhendit](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst), et selle seadistada.

Miniconda paigaldamisel klooni [repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (kui sa seda veel teinud ei ole)

Järgmine samm on virtuaalse keskkonna loomine. Selleks loo Condaga uus keskkonna fail (_environment.yml_). Kui kasutad Codespaces’i, loo see faili `.devcontainer` kausta, st `.devcontainer/environment.yml`.

Lisa oma keskkonna faili alljärgnev koodilõik:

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

Kui Conda kasutamisel tekib vigu, saad Microsoft AI teekide käsitsi paigaldada alloleva terminalikäsuga.

```
conda install -c microsoft azure-ai-ml
```

Keskkonna fail määrab vajalikud sõltuvused. `<environment-name>` on nimi, mida tahad Conda keskkonnale anda, ja `<python-version>` on Python’i versioon, mida soovid kasutada. Õppetunni 17 puhul vali valikuliselt `3.11` või uuem, ning paigalda selle õppetunni kohalikud nõuded, mitte tugine ainult üldisele keskkonnale.

Kui see on tehtud, loo Conda keskkond käivitades alljärgnevad käsud käsureal/terminalis

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Kui tekib probleeme, vaata [Conda keskkondade juhendit](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst).

### Visual Studio Code kasutamine koos Python toe laiendusega

Soovitame selle kursuse jaoks kasutada [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) redaktorit koos [Python toe laiendusega](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst). See on pigem soovitus, mitte kohustus.

> **Märkus**: Kui avad kursuse repos VS Code’s, on võimalus seadistada projekt konteineris. Seda tänu kursuse repo sees olevale [erilisele `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) kaustale. Rohkem sellest hiljem.

> **Märkus**: Kui kloonid ja avad kausta VS Code’s, soovitab see automaatselt paigaldada Python toe laienduse.

> **Märkus**: Kui VS Code soovitab uuesti avada repo konteineris, keeldudes sellest kasutad lokaalset Python versiooni.

### Jupyteri kasutamine brauseris

Saate projektiga töötada ka [Jupyter keskkonnas](https://jupyter.org?WT.mc_id=academic-105485-koreyst) otse oma brauseris. Nii klassikaline Jupyter kui ka [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) pakuvad üsna meeldivat arenduskeskkonda funktsioonidega nagu automaattäitmine, koodi esiletõstmine jne.

Jupyteri kohalikuks käivitamiseks minge terminali/käsureale, liikuge kursuse kataloogi ja käivitage:

```bash
jupyter notebook
```

või

```bash
jupyterhub
```

See käivitab Jupyteri eksemplari ja selle ligipääsu URL näidatakse käsurea aknas.

Kui pääsete URL-ile ligi, peaksite nägema kursuse ülevaadet ja saama navigeerida mis tahes `*.ipynb` faili juurde. Näiteks `08-building-search-applications/python/oai-solution.ipynb`.

### Käivitamine konteineris

Alternatiiviks kogu seadistamisele arvutis või Codespaces'is on kasutada [konteinerit](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Kursuse repos asuv eriline `.devcontainer` kaust võimaldab VS Code'il projekti konteineris käivitada. Väljaspool Codespaces'i vajab see Docker'i installimist ja ausalt öeldes nõuab veidi tööd, seega soovitame seda ainult neile, kes on konteineritega töötamise kogemusega.

Üks parimaid viise hoida oma API võtmeid turvaliselt GitHub Codespaces'i kasutamisel on Codespace Secrets'ide kasutamine. Palun järgige juhendit [Codespaces'i saladuste haldamine](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst), et sellest rohkem teada saada.


## Õppetunnid ja tehnilised nõuded

Kursusel on "Õpi" õppetunnid, mis selgitavad Generative AI kontseptsioone ning "Ehita" õppetunnid praktiliste koodi näidetega nii **Pythonis** kui **TypeScriptis** võimalusel.

Kooditundide jaoks kasutame Microsoft Foundry Azure OpenAI teenust. Teil on vaja Azure tellimust ja API võtit. Ligipääs on avatud - taotlust pole vaja - seega saate [luua Microsoft Foundry ressursi ning juurutada mudeli](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst), et saada oma lõpp-punkt ja võti.

Iga kooditund sisaldab ka `README.md` faili, kus saate vaadata koodi ja väljundeid ilma midagi käivitamata.

## Azure OpenAI teenuse esimene kasutus

Kui kasutate Azure OpenAI teenust esimest korda, siis järgige seda juhist, kuidas [luua ja juurutada Azure OpenAI teenuse ressurss.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API esimene kasutus

Kui kasutate OpenAI API-d esimest korda, järgige juhist, kuidas [luua ja kasutada liidest.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Tutvuge teiste õppuritega

Oleme loonud kanalid ametlikus [AI kogukonna Discord serveris](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst), kus saate kohtuda teiste õppuritega. See on suurepärane võimalus suhelda teiste samamoodi mõtlevate ettevõtjate, arendajate, tudengite ja kõigiga, kes soovivad Generative AI alal oskusi tõsta.

[![Liitu Discord kanali](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Projektimeeskond viibib samuti selles Discord serveris, et aidata kõiki õppureid.

## Panusta

See kursus on avatud lähtekoodiga algatus. Kui märkate parendusi või probleeme, palun looge [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) või logige [GitHubi probleem](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Projekti meeskond jälgib kõiki panuseid. Panustamine avatud lähtekoodile on suurepärane viis oma karjääri ülesehitamiseks Generatiivse tehisintellekti valdkonnas.

Enamik panuseid nõuab, et nõustuksite panustaja litsentsilepinguga (CLA), kinnitades, et teil on õigus ja te tõepoolest annate meile õigused oma panuse kasutamiseks. Lisateabe saamiseks külastage [CLA, Contributor License Agreement veebisaiti](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Tähtis: selle hoidla tekstide tõlkimisel veenduge, et te ei kasutaks masintõlget. Me kontrollime tõlkeid kogukonna kaudu, nii et palun võtke tõlkimistöödeks vastutusrikkalt ette ainult neis keeltes, mida valdate.

Kui esitate pull requesti, määrab CLA-bot automaatselt, kas peate esitama CLA ja loeb PR ära sobivalt (nt silti, kommentaari). Järgige lihtsalt boti juhiseid. Seda peate tegema ainult üks kord kõigi meie CLA-d kasutavate hoidlate puhul.

See projekt on rakendanud [Microsofti avatud lähtekoodi käitumisreeglite kogumikku](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Lisateabe saamiseks lugege Käitumisreeglite KKK-d või võtke ühendust [e-posti aadressiga opencode](mailto:opencode@microsoft.com) täiendavate küsimuste või kommentaaride korral.

## Alustame

Nüüd, kui olete selle kursuse läbimiseks vajalikud sammud lõpetanud, alustame [sissejuhatusega Generatiivsesse tehisintellekti ja LLM-ide maailma](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->