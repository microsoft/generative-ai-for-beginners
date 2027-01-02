# Προετοιμασία δεδομένων απομαγνητοφώνησης

Τα σενάρια προετοιμασίας δεδομένων απομαγνητοφώνησης κατεβάζουν τις απομαγνητοφωνήσεις βίντεο από το YouTube και τις προετοιμάζουν για χρήση με το δείγμα Semantic Search with OpenAI Embeddings and Functions.

Τα σενάρια προετοιμασίας δεδομένων απομαγνητοφώνησης έχουν δοκιμαστεί στις πιο πρόσφατες εκδόσεις των Windows 11, macOS Ventura και Ubuntu 22.04 (και νεότερες).

## Δημιουργία των απαιτούμενων πόρων Azure OpenAI Service

> [!IMPORTANT]
> Συνιστούμε να ενημερώσετε το Azure CLI στην πιο πρόσφατη έκδοση, ώστε να διασφαλίσετε τη συμβατότητα με το OpenAI
> Ανατρέξτε στην [τεκμηρίωση](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Δημιουργήστε μια ομάδα πόρων

> [!NOTE]
> Για αυτές τις οδηγίες χρησιμοποιούμε την ομάδα πόρων με το όνομα "semantic-video-search" στην περιοχή East US.
> Μπορείτε να αλλάξετε το όνομα της ομάδας πόρων, αλλά αν αλλάξετε την τοποθεσία των πόρων, 
> ελέγξτε τον [πίνακα διαθεσιμότητας μοντέλων](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Δημιουργήστε έναν πόρο Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Λάβετε το τελικό σημείο και τα κλειδιά για χρήση σε αυτήν την εφαρμογή

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Αναπτύξτε τα ακόλουθα μοντέλα:
   - `text-embedding-3-small` έκδοσης `1`, με όνομα `text-embedding-3-small`
   - `gpt-6-luna` έκδοσης `2026-09-22`, με όνομα `gpt-6-luna`· ελέγξτε πρώτα την [ανασκόπηση κύκλου ζωής του παρόχου](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) και τη διαθεσιμότητα στην περιοχή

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
    --deployment-name gpt-6-luna \
    --model-name gpt-6-luna \
    --model-version "2026-09-22" \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "GlobalStandard"
```

## Απαιτούμενο λογισμικό

- [Python 3.12 ή νεότερη έκδοση](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst)· συνιστάται η Python 3.14.11 για ένα νέο περιβάλλον.

## Μεταβλητές περιβάλλοντος

Για την εκτέλεση των σεναρίων προετοιμασίας δεδομένων απομαγνητοφώνησης από το YouTube απαιτούνται οι ακόλουθες μεταβλητές περιβάλλοντος.

### Στα Windows

Συνιστάται να προσθέσετε τις μεταβλητές στις `user` μεταβλητές περιβάλλοντος.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` για [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Σε Linux και macOS

Συνιστάται να προσθέσετε τις ακόλουθες εντολές export στο αρχείο `~/.bashrc` ή στο `~/.zshrc` .

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Εγκατάσταση των απαιτούμενων βιβλιοθηκών Python

Τα σενάρια προετοιμασίας δεδομένων περιλαμβάνονται σε αυτό το αποθετήριο· δεν χρειάζεται να κλωνοποιήσετε ξεχωριστό αποθετήριο δείγματος. Από τη ρίζα του αποθετηρίου, μεταβείτε στον φάκελο scripts και δημιουργήστε ένα εικονικό περιβάλλον.

Στα Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Σε macOS και Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Εκτέλεση των σεναρίων προετοιμασίας δεδομένων απομαγνητοφώνησης από το YouTube

Εκτελέστε την εντολή για το λειτουργικό σας σύστημα από τον φάκελο `08-building-search-applications/scripts` . Τα σενάρια καλούν το YouTube Data API και το Azure OpenAI, κάτι που ενδέχεται να επιφέρει χρεώσεις.

### Στα Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### Σε macOS και Linux

```bash
./prepare_transcripts_ai_show.sh
```

Το ευρετήριο αναζήτησης τριών λεπτών αποθηκεύεται στο `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->