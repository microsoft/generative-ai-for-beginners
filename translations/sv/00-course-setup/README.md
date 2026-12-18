# Kom igång med kursen

Vi är mycket glada över att du ska börja den här kursen och se vad du blir inspirerad att bygga med generativ AI!

För att hjälpa dig lyckas beskriver den här sidan installationssteg, tekniska krav och var du kan få hjälp om du behöver det.

## Installationssteg

För att börja gå kursen behöver du slutföra följande steg.

### 1. Skapa en fork av det här repot

[Skapa en fork av hela det här repot](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) till ditt eget GitHub-konto så att du kan ändra kod och slutföra utmaningarna. Du kan också [stjärnmärka (🌟) det här repot](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) så att det och relaterade repo:n blir lättare att hitta.

### 2. Skapa en codespace

För att undvika beroendeproblem när du kör koden rekommenderar vi att du går kursen i en [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

I din fork: **Kod -> Codespaces -> Ny på main**

![Dialogruta som visar knappar för att skapa en codespace](../../../translated_images/sv/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Lägg till en hemlighet för OpenAI-exempel

1. ⚙️ Kugghjulsikon -> Kommandopalett -> Codespaces: Hantera användarhemlighet -> Lägg till en ny hemlighet.
2. Namn OPENAI_API_KEY, klistra in nyckeln och klicka på Spara.

För [lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), hoppa över det här steget med API-nyckeln. Exemplen i Python och .NET använder inloggning med Microsoft Entra ID och ett Foundry-projekt. Följ lektionens egna instruktioner för beroenden och miljökonfiguration, inklusive Python 3.12+ (3.14.11 rekommenderas) eller .NET 8 SDK eller senare.

### 3. Vad händer sedan?

| Jag vill…          | Gå till…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Börja lektion 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Arbeta offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Konfigurera en LLM-leverantör | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Träffa andra deltagare | [Gå med i vår Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Felsökning


| Symtom                                   | Åtgärd                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Bygget av containern har fastnat > 10 min            | **Codespaces ➜ ”Återskapa container”**                            |
| `python: command not found`               | Terminalen anslöts inte; klicka på **+** ➜ *bash*                    |
| `401 Unauthorized` från OpenAI            | Fel / har upphört att gälla `OPENAI_API_KEY`                                |
| VS Code visar ”Dev container mounting…”   | Uppdatera webbläsarfliken – Codespaces tappar ibland anslutningen   |
| Notebook-kärna saknas                   | Notebook-menyn ➜ **Kärna ▸ Välj kärna ▸ Python 3**           |

   Unix-baserade system:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Redigera `.env` filen**: Öppna `.env` filen i en textredigerare (t.ex. VS Code, Notepad++ eller någon annan redigerare). Lägg till följande rader i filen och ersätt platshållarna med den faktiska slutpunkten och nyckeln för Microsoft Foundry Models (se [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) hur du hämtar dessa):

   > **Obs:** Använd [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) för värdbaserade modeller. [Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) använder Microsoft Entra ID i stället för modell-API-nycklar; följ installationsanvisningarna för den lektionen.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Spara filen**: Spara ändringarna och stäng textredigeraren.

5. **Installera `python-dotenv`**: Om du inte redan har gjort det behöver du installera `python-dotenv` paketet för att läsa in miljövariabler från `.env` filen i ditt Python-program. Du kan installera det med `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Läs in miljövariabler i ditt Python-skript**: Använd `python-dotenv` paketet i ditt Python-skript för att läsa in miljövariablerna från `.env` filen:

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

Klart! Du har skapat en `.env` fil, lagt till dina autentiseringsuppgifter för Microsoft Foundry Models och läst in dem i ditt Python-program.

## Så här kör du lokalt på datorn

Om du vill köra Python-exemplen lokalt [installerar du Python 3.14.11](https://www.python.org/downloads/release/python-31411/) och följer [installationsguiden för lokal körning](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 är kursens minimiversion. Lektion 17 har egna beroenden; .NET-alternativet kräver .NET 8 SDK eller senare.

Därefter behöver du klona repot för att använda det:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

När du har hämtat allt kan du sätta igång!

## Valfria steg

### Installera Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) är ett lättviktigt installationsprogram för [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python och några paket.
Conda är en pakethanterare som gör det enkelt att konfigurera och växla mellan olika Python- [**virtuella miljöer**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) och paket. Den är också praktisk för att installera paket som inte är tillgängliga via `pip`.

Du kan följa [installationsguiden för Miniconda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) för att konfigurera det.

När Miniconda är installerat behöver du klona [repot](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (om du inte redan har gjort det)

Använd den medföljande `.devcontainer/environment.yml` filen. Den väljer den senaste Python-versionen
i Condas kanal `defaults` som finns som en 3.14-version:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda-versioner kan släpa efter Python.org. Om du vill använda exakt Python 3.14.11-versionen
följer du alternativet för inbyggd Python i [installationsguiden för lokal körning](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Om en lektion har en egen kravfil skapar du en separat miljö och
installerar de kraven i stället för att blanda SDK-stacken.

När det är klart kan du skapa Conda-miljön genom att köra kommandona nedan i kommandoradens/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Se guiden om [Conda-miljöer](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) om du stöter på problem.

### Använda Visual Studio Code med tillägget för Python-stöd

Vi rekommenderar att du använder [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) redigeraren med tillägget för [Python-stöd](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) installerat för den här kursen. Det är dock en rekommendation, inte ett absolut krav

> **Obs**: När du öppnar kursens repo i VS Code kan du välja att konfigurera projektet i en container. Det beror på [den särskilda `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) katalogen som finns i kursens repo. Mer om detta senare.

> **Obs**: När du klonar och öppnar katalogen i VS Code kommer programmet automatiskt att föreslå att du installerar ett tillägg för Python-stöd.

> **Obs**: Om VS Code föreslår att du öppnar repot igen i en container tackar du nej för att använda den lokalt installerade versionen av Python.

### Använda Jupyter i webbläsaren

Du kan också arbeta med projektet i [Jupyter-miljön](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direkt i webbläsaren. Både klassiska Jupyter och [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) erbjuder en trevlig utvecklingsmiljö med funktioner som automatisk komplettering, kodmarkering med mera.

Om du vill starta Jupyter lokalt öppnar du terminalen/och går till kurskatalogen från kommandoraden. Kör sedan:

```bash
jupyter notebook
```

eller

```bash
jupyterhub
```

Detta startar en Jupyter-instans och webbadressen som du ska använda visas i kommandoradsfönstret.

När du öppnar webbadressen bör du se kursöversikten och kunna gå till valfri `*.ipynb` fil. Till exempel `08-building-search-applications/python/oai-solution.ipynb`.

### Köra i en container

Ett alternativ till att konfigurera allt på datorn eller i Codespace är att använda en [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Den särskilda `.devcontainer` mappen i kursens repo gör det möjligt för VS Code att konfigurera projektet i en container. Utanför Codespaces kräver detta att Docker installeras och innebär, ärligt talat, en del arbete. Därför rekommenderar vi det bara för dig som har erfarenhet av att arbeta med containrar.

Ett av de bästa sätten att skydda dina API-nycklar när du använder GitHub Codespaces är att använda Codespace Secrets. Följ gärna [guiden för hantering av Codespaces-hemligheter](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) om du vill veta mer.


## Lektioner och tekniska krav

Kursen innehåller lektioner av typen ”Learn” som förklarar koncept inom generativ AI och lektioner av typen ”Build” med praktiska kodexempel i både **Python** och **TypeScript** där det är möjligt.

I kodlektionerna använder vi Azure OpenAI i Microsoft Foundry. Du behöver en Azure-prenumeration och en API-nyckel. Åtkomst är öppen – ingen ansökan krävs – så du kan [skapa en Microsoft Foundry-resurs och distribuera en modell](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) för att få din slutpunkt och nyckel.

Varje kodlektion innehåller också en `README.md` fil där du kan se koden och utdata utan att köra något.

## Använda Azure OpenAI-tjänsten för första gången

Om det är första gången du arbetar med Azure OpenAI-tjänsten följer du den här guiden för att [skapa och distribuera en Azure OpenAI-tjänstresurs.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Använda OpenAI API för första gången

Om det är första gången du arbetar med OpenAI API följer du guiden för hur du [skapar och använder gränssnittet.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Träffa andra deltagare

Vi har skapat kanaler på vår officiella [AI Community Discord-server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) där du kan träffa andra deltagare. Det är ett utmärkt sätt att knyta kontakter med likasinnade entreprenörer, byggare, studenter och alla som vill utvecklas inom generativ AI.

[![Gå med i Discord-kanalen](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Projektteamet finns också på den här Discord-servern för att hjälpa deltagare.

## Bidra

Kursen är ett initiativ med öppen källkod. Om du ser något som kan förbättras eller upptäcker problem kan du skapa en [pull-begäran](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) eller rapportera ett [GitHub-ärende](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Projektteamet följer alla bidrag. Att bidra till öppen källkod är ett fantastiskt sätt att bygga din karriär inom generativ AI.

De flesta bidrag kräver att du godkänner ett licensavtal för bidragsgivare (CLA) där du intygar att du har rätt att ge oss rättigheterna att använda ditt bidrag och att du faktiskt gör det. Mer information finns på [webbplatsen för CLA, licensavtal för bidragsgivare](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Viktigt: när du översätter text i det här repot ska du inte använda maskinöversättning. Vi kommer att kontrollera översättningarna med hjälp av communityn, så anmäl dig bara för att översätta till språk som du behärskar.

När du skickar in en pull-begäran avgör en CLA-bot automatiskt om du behöver lämna in ett CLA-avtal och märker PR:en på lämpligt sätt (t.ex. etikett eller kommentar). Följ bara instruktionerna från boten. Du behöver bara göra detta en gång för alla repo:n som använder vårt CLA.

Projektet har antagit [Microsofts uppförandekod för öppen källkod](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Mer information finns i vanliga frågor om uppförandekoden. Du kan också kontakta [E-post till opencode](mailto:opencode@microsoft.com) om du har ytterligare frågor eller kommentarer.

## Då sätter vi igång

Nu när du har slutfört de steg som krävs för att gå kursen kan vi sätta igång med en [introduktion till generativ AI och LLM:er](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->