# Pregătirea datelor de transcriere

Scripturile de pregătire a datelor de transcriere descarcă transcrierile videoclipurilor de pe YouTube și le pregătesc pentru a fi utilizate cu exemplul Semantic Search with OpenAI Embeddings and Functions.

Scripturile de pregătire a datelor de transcriere au fost testate pe cele mai recente versiuni de Windows 11, macOS Ventura și Ubuntu 22.04 (și versiunile ulterioare).

## Creați resursele necesare pentru Azure OpenAI Service

> [!IMPORTANT]
> Vă recomandăm să actualizați Azure CLI la cea mai recentă versiune pentru a asigura compatibilitatea cu OpenAI
> Consultați [documentația](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Creați un grup de resurse

> [!NOTE]
> Pentru aceste instrucțiuni, folosim grupul de resurse numit „semantic-video-search” din East US.
> Puteți schimba numele grupului de resurse, dar, când schimbați locația resurselor, 
> consultați [tabelul disponibilității modelelor](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Creați o resursă Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Obțineți punctul final și cheile pentru a le utiliza în această aplicație

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Implementați următoarele modele:
   - `text-embedding-3-small` versiunea `1`, cu numele `text-embedding-3-small`
   - `gpt-5-mini` numit `gpt-5-mini`

```console
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --scale-settings-scale-type "Standard"
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name gpt-5-mini \
    --model-name gpt-5-mini \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "Standard"
```

## Software necesar

- [Python 3.12 sau o versiune ulterioară](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); Python 3.14.11 este recomandat pentru un mediu nou.

## Variabile de mediu

Următoarele variabile de mediu sunt necesare pentru a rula scripturile de pregătire a datelor pentru transcrierile de pe YouTube.

### Pe Windows

Se recomandă să adăugați variabilele la `user` variabilele de mediu.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` pentru [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Pe Linux și macOS

Se recomandă să adăugați următoarele comenzi export la `~/.bashrc` sau `~/.zshrc` fișier.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Instalați bibliotecile Python necesare

Scripturile de pregătire a datelor sunt incluse în acest depozit; nu este nevoie să clonați un depozit separat pentru exemplu. Din directorul rădăcină al depozitului, accesați folderul scripts și creați un mediu virtual.

Pe Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pe macOS și Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Rulați scripturile de pregătire a datelor pentru transcrierile de pe YouTube

Rulați comanda pentru sistemul dvs. de operare din `08-building-search-applications/scripts` folder. Scripturile apelează API-ul YouTube Data și Azure OpenAI, ceea ce poate genera costuri.

### Pe Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### Pe macOS și Linux

```bash
./prepare_transcripts_ai_show.sh
```

Indexul de căutare de trei minute este scris în `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->