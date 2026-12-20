# Kom igång med kursen

Vi ser verkligen fram emot att du börjar den här kursen och får inspiration till vad du kan skapa med generativ AI!

För att du ska lyckas beskriver den här sidan installationssteg, tekniska krav och vart du kan vända dig för att få hjälp vid behov.

## Installationssteg

För att börja gå kursen behöver du slutföra följande steg.

Välj först var din **modell** ska köras. Att köra Python på din bärbara dator gör inte automatiskt en lektion tillgänglig offline: exempel i molnet skickar fortfarande förfrågningar till
sin konfigurerade leverantör. Läs igenom
guiden om [leverantörer och livscykler](./03-providers.md?WT.mc_id=academic-105485-koreyst)
innan du väljer modell eller betalar för en distribution.

| Ditt mål | Utgångspunkt |
| --- | --- |
| Använd Microsoft Foundry-molnmodeller | Följ [konfigurationsguiden för molnleverantörer](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Varje modell behöver en distribution, en tillåten autentiseringsmetod och en livscykelkontroll. |
| Använd en Foundry-resurs med inaktiverade API-nycklar | Använd [det nyckellösa Python-exemplet i lektion 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) eller lektion 17:s egen konfiguration. Andra exempel som använder nycklar behöver anpassas; en CLI-inloggning ändrar inte i sig deras autentisering. |
| Granska en nedladdad modell på din egen enhet | Följ [textdiagnostiken för Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Det är en valfri förhandskontroll, inte en ersättning för molnlaborationerna som godkänts för sex månader. Kör den lokalt, utanför Codespaces. |

### 1. Skapa en fork av det här repot

[Skapa en fork av hela det här repot](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) till ditt eget GitHub-konto så att du kan ändra kod och genomföra utmaningarna. Du kan också [stjärnmarkera (🌟) det här repot](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) så blir det enklare att hitta det och relaterade repos.

### 2. Skapa en codespace

För att undvika beroendeproblem när du kör koden rekommenderar vi att du går kursen i en [GitHub Codespaces-miljö](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

I din fork: **Code -> Codespaces -> New on main**

![Dialogruta med knappar för att skapa en codespace](../../../translated_images/sv/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Lägg till en hemlighet för OpenAI-exempel

1. ⚙️ Kugghjulsikon -> Kommandopalett-> Codespaces : Hantera användarhemlighet -> Lägg till en ny hemlighet.
2. Namn OPENAI_API_KEY, klistra in din nyckel och välj Spara.

För [lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), hoppa över det här steget med API-nyckeln. Python- och .NET-exemplen använder Microsoft Entra ID-inloggning med ett Foundry-projekt. Följ lektionens egna instruktioner för beroenden och miljökonfiguration, inklusive Python 3.12+ (3.14.11 rekommenderas) eller .NET 8 SDK eller senare.

### 3. Vad händer sedan?

| Jag vill…          | Gå till…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Börja lektion 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Arbeta offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Konfigurera en LLM-leverantör | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Träffa andra kursdeltagare | [Gå med i vår Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Felsökning


| Symtom                                   | Åtgärd                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Bygget av containern har fastnat > 10 min            | **Codespaces ➜ ”Återskapa container”**                            |
| `python: command not found`               | Terminalen anslöt inte; klicka på **+** ➜ *bash*                    |
| `401 Unauthorized` från OpenAI            | Fel / har gått ut `OPENAI_API_KEY`                                |
| VS Code visar ”Dev container monteras…”   | Uppdatera webbläsarfliken – Codespaces tappar ibland anslutningen   |
| Anteckningsbokens kärna saknas                   | Menyn för anteckningsboken ➜ **Kärna ▸ Välj kärna ▸ Python 3**           |

   Unix-baserade system:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Redigera `.env` filen**: Öppna `.env` filen i en textredigerare (t.ex. VS Code, Notepad++ eller någon annan redigerare). Lägg till följande rader i filen och ersätt platshållarna med din faktiska slutpunkt och nyckel för Microsoft Foundry Models (se [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) hur du hämtar dessa):

   > **Obs!:** Använd [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) för värdbaserade modeller. [Lektion 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) använder Microsoft Entra ID i stället för modellens API-nycklar; följ konfigurationsanvisningarna i lektionen.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Spara filen**: Spara ändringarna och stäng textredigeraren.

5. **Installera `python-dotenv`**: Om du inte redan har gjort det behöver du installera `python-dotenv` paketet för att läsa in miljövariabler från `.env` filen i ditt Python-program. Du kan installera det med `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Läs in miljövariabler i ditt Python-skript**: Använd i ditt Python-skript `python-dotenv` paketet för att läsa in miljövariablerna från `.env` filen:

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

## Så kör du lokalt på datorn

Om du vill köra Python-exempel lokalt [installerar du Python 3.14.11](https://www.python.org/downloads/release/python-31411/) och följer [installationsguiden för lokal körning](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 är den lägsta versionen som stöds i kursen. Lektion 17 har egna beroenden; .NET-alternativet kräver .NET 8 SDK eller senare.

Klona sedan repot för att använda det:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

När du har hämtat allt kan du komma igång!

## Valfria steg

### Installera Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) är ett lättviktigt installationsprogram för [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python och några paket.
Conda är en pakethanterare som gör det enkelt att konfigurera och växla mellan olika Python- [**virtuella miljöer**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) och paket. Den är också användbar när du ska installera paket som inte finns via `pip`.

Du kan följa [installationsguiden för Miniconda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) för att konfigurera det.

När Miniconda är installerat behöver du klona [repot](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (om du inte redan har gjort det)

Använd den medföljande `.devcontainer/environment.yml` filen. Den väljer den senaste Python-versionen
3.14-patch som finns i Condas `defaults` kanal:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda-versioner kan släpa efter Python.org. Om du vill använda exakt Python 3.14.11
följer du alternativet för inbyggd Python i [installationsguiden för lokal körning](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
För en lektion med en egen kravfil skapar du en separat miljö och
installerar de kraven i stället för att blanda SDK-staplar.

När det är klart kan du skapa din Conda-miljö genom att köra kommandona nedan i kommandoradens/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Se [guiden om Conda-miljöer](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) om du stöter på problem.

### Använd Visual Studio Code med tillägget för Python-stöd

Vi rekommenderar att du använder redigeraren [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) med tillägget [Python support](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) installerat för den här kursen. Det är dock bara en rekommendation, inget krav.

> **Obs!**: När du öppnar kursens repo i VS Code kan du välja att konfigurera projektet i en container. Det beror på den [särskilda `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) katalogen i kursens repo. Mer om detta senare.

> **Obs!**: När du klonar och öppnar katalogen i VS Code föreslår programmet automatiskt att du installerar ett tillägg för Python-stöd.

> **Obs!**: Om VS Code föreslår att du öppnar repot på nytt i en container tackar du nej om du vill använda den lokalt installerade Python-versionen.

### Använd Jupyter i webbläsaren

Du kan också arbeta med projektet i [Jupyter-miljön](https://jupyter.org?WT.mc_id=academic-105485-koreyst) direkt i webbläsaren. Både klassiska Jupyter och [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) erbjuder en trevlig utvecklingsmiljö med funktioner som automatisk komplettering, kodmarkering med mera.

Om du vill starta Jupyter lokalt öppnar du terminalen/i kommandoraden, går till kurskatalogen och kör:

```bash
jupyter notebook
```

eller

```bash
jupyterhub
```

Detta startar en Jupyter-instans och URL:en för att komma åt den visas i kommandoradsfönstret.

När du öppnar URL:en bör du se kursöversikten och kunna gå till valfri `*.ipynb` fil. Till exempel, `08-building-search-applications/python/oai-solution.ipynb`.

### Körning i en container

Ett alternativ till att konfigurera allt på datorn eller i Codespace är att använda en [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Den särskilda `.devcontainer` mappen i kursens repo gör det möjligt för VS Code att konfigurera projektet i en container. Utanför Codespaces behöver du installera Docker och, helt ärligt, innebär det en del arbete. Därför rekommenderar vi det bara för dig som har erfarenhet av att arbeta med containrar.

Ett av de bästa sätten att skydda dina API-nycklar när du använder GitHub Codespaces är att använda Codespace-hemligheter. Följ [guiden för hantering av Codespaces-hemligheter](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) om du vill veta mer.


## Lektioner och tekniska krav

Kursen innehåller lektioner av typen ”Lär dig”, som förklarar begrepp inom generativ AI, och lektioner av typen ”Bygg”, med praktiska kodexempel i både **Python** och **TypeScript** där det är möjligt.

Många kodlektioner använder Azure OpenAI i Microsoft Foundry. Du behöver en Azure-
prenumeration, en kvalificerad modelldistribution och den autentiseringsmetod som stöds
av exemplet. Modelltillgång, region, kvot och livscykel varierar. Följ
[konfigurationsguiden för leverantörer](./03-providers.md?WT.mc_id=academic-105485-koreyst) i stället för att
anta att alla resurser tillåter API-nycklar eller att alla modeller i katalogen kan distribueras.

Varje kodlektion innehåller också en `README.md` fil där du kan visa koden och utdata utan att köra något.

## Använd Azure OpenAI-tjänsten för första gången

Om det här är första gången du arbetar med Azure OpenAI-tjänsten följer du den här guiden för att [skapa och distribuera en Azure OpenAI-tjänstresurs.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Använd OpenAI API för första gången

Om det här är första gången du arbetar med OpenAI API följer du guiden för hur du [skapar och använder gränssnittet.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Träffa andra kursdeltagare

Vi har skapat kanaler på vår officiella [Discord-server för AI-gemenskapen](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) där du kan träffa andra kursdeltagare. Det här är ett utmärkt sätt att nätverka med likasinnade entreprenörer, utvecklare, studenter och alla som vill utvecklas inom generativ AI.

[![Gå med i Discord-kanalen](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Projektteamet finns också på den här Discord-servern för att hjälpa kursdeltagare.

## Bidra

Den här kursen är ett initiativ med öppen källkod. Om du ser något som kan förbättras eller ett problem kan du skapa en [pull-begäran](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) eller rapportera ett [GitHub-ärende](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Projektteamet följer alla bidrag. Att bidra till öppen källkod är ett fantastiskt sätt att bygga din karriär inom generativ AI.

För de flesta bidrag behöver du godkänna ett licensavtal för bidragsgivare (CLA) där du intygar att du har rätt att bevilja oss rättigheterna att använda ditt bidrag och faktiskt gör det. Mer information finns på [webbplatsen för CLA, licensavtal för bidragsgivare](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Viktigt: när du översätter text i det här repot ska du inte använda maskinöversättning. Vi granskar översättningarna tillsammans med gemenskapen, så anmäl dig bara för att översätta till språk som du behärskar.

När du skickar in en pull-begäran avgör en CLA-bot automatiskt om du behöver lämna in en CLA och märker upp PR:en på lämpligt sätt (t.ex. med en etikett eller kommentar). Följ bara instruktionerna från boten. Du behöver bara göra detta en gång för alla repos som använder vår CLA.

Det här projektet har antagit [Microsofts uppförandekod för öppen källkod](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Mer information finns i vanliga frågor om uppförandekoden. Du kan också kontakta [E-post till opencode](mailto:opencode@microsoft.com) om du har fler frågor eller kommentarer.

## Då sätter vi igång

Nu när du har slutfört de steg som krävs för att slutföra den här kursen börjar vi med en [introduktion till generativ AI och LLM:er](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->