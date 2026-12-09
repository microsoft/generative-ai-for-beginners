# Επιλογή & Διαμόρφωση Παρόχου LLM 🔑

Οι εργασίες **μπορεί** επίσης να ρυθμιστούν να λειτουργούν με μία ή περισσότερες αναπτύξεις Μεγάλων Γλωσσικών Μοντέλων (LLM) μέσω ενός υποστηριζόμενου παρόχου υπηρεσιών όπως OpenAI, Azure ή Hugging Face. Αυτοί παρέχουν ένα _φιλοξενούμενο endpoint_ (API) στο οποίο μπορούμε να έχουμε προγραμματισμένη πρόσβαση με τα σωστά διαπιστευτήρια (API key ή token). Σε αυτό το μάθημα, συζητάμε αυτούς τους παρόχους:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) με ποικιλία μοντέλων, συμπεριλαμβανομένης της βασικής σειράς GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) για μοντέλα OpenAI με έμφαση στην ετοιμότητα για επιχειρήσεις
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) για μοντέλα από τις OpenAI, Meta, Mistral, Cohere, Microsoft και άλλες, με έλεγχο ταυτότητας Microsoft Entra ID ή κλειδιού API πόρου, όπως υποστηρίζεται από το τελικό σημείο
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) για μοντέλα ανοιχτού κώδικα και διακομιστή εξαγωγής συμπερασμάτων
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ή [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) αν προτιμάτε να εκτελείτε μοντέλα πλήρως εκτός σύνδεσης στη δική σας συσκευή, χωρίς να απαιτείται συνδρομή στο cloud

**Θα χρειαστεί να χρησιμοποιήσετε τους δικούς σας λογαριασμούς για αυτές τις ασκήσεις**. Οι εργασίες είναι προαιρετικές, οπότε μπορείτε να επιλέξετε να ρυθμίσετε έναν, όλους ή κανέναν από τους παρόχους ανάλογα με τα ενδιαφέροντά σας. Κάποιες οδηγίες για εγγραφή:

| Εγγραφή | Κόστος | Κλειδί API | Περιβάλλον δοκιμών | Σχόλια |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Τιμολόγηση](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Με βάση το έργο](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Χωρίς κώδικα, Ιστός](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Διατίθενται πολλαπλά μοντέλα |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Τιμολόγηση](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Γρήγορη εκκίνηση SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Γρήγορη εκκίνηση Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Απαιτείται προηγούμενη αίτηση για πρόσβαση](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Τιμολόγηση](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Ρύθμιση έργου](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Περιβάλλον δοκιμών Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Απαιτείται συνδρομή Azure· ελέγξτε τις χρεώσεις μοντέλων/εργαλείων, την επιλεξιμότητα για δοκιμή και τα όρια χρήσης |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Τιμολόγηση](https://huggingface.co/pricing) | [Διακριτικά πρόσβασης](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Συνομιλία Hugging](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Η Συνομιλία Hugging διαθέτει περιορισμένο αριθμό μοντέλων](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Δωρεάν (εκτελείται στη συσκευή σας) | Δεν απαιτείται | [Τοπικό CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Πλήρως εκτός σύνδεσης, συμβατό τελικό σημείο OpenAI |
| | | | | |

Ακολουθήστε τις παρακάτω οδηγίες για να _διαμορφώσετε_ αυτό το αποθετήριο για χρήση με διαφορετικούς παρόχους. Οι εργασίες που απαιτούν συγκεκριμένο πάροχο θα έχουν ένα από αυτά τα tags στο όνομα αρχείου:

- `aoai` - απαιτεί τελικό σημείο και κλειδί Azure OpenAI
- `oai` - απαιτεί τελικό σημείο και κλειδί OpenAI
- `hf` - απαιτεί διακριτικό Hugging Face
- `githubmodels` - πρόθεμα παλαιού ονόματος αρχείου· αυτά τα δείγματα που έχουν μετεγκατασταθεί απαιτούν τελικό σημείο και κλειδί Microsoft Foundry Models

Μπορείτε να ρυθμίσετε έναν, κανέναν ή όλους τους παρόχους. Οι σχετικές εργασίες απλά θα εμφανίζουν σφάλμα αν λείπουν τα διαπιστευτήρια.

## Δημιουργία αρχείου `.env`

Υποθέτουμε ότι έχετε ήδη διαβάσει τις παραπάνω οδηγίες, έχετε εγγραφεί στον αντίστοιχο πάροχο και έχετε αποκτήσει τα απαιτούμενα διαπιστευτήρια πιστοποίησης (API_KEY ή token). Στην περίπτωση του Azure OpenAI, υποθέτουμε επίσης ότι έχετε μια έγκυρη ανάπτυξη Azure OpenAI Service (endpoint) με τουλάχιστον ένα μοντέλο GPT αναπτυγμένο για ολοκλήρωση συνομιλίας.

Το επόμενο βήμα είναι να διαμορφώσετε τις **τοπικές μεταβλητές περιβάλλοντος** ως εξής:

1. Αναζητήστε στον φάκελο ρίζας ένα αρχείο `.env.copy` που θα πρέπει να έχει περιεχόμενο όπως το παρακάτω:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Αντιγράψτε αυτό το αρχείο στο `.env` χρησιμοποιώντας την παρακάτω εντολή. Αυτό το αρχείο _αγνοείται από το git_, διατηρώντας τα μυστικά ασφαλή.

   ```bash
   cp .env.copy .env
   ```

3. Συμπληρώστε τις τιμές (αντικαταστήστε τα placeholders στη δεξιά πλευρά του `=`), όπως περιγράφεται στην επόμενη ενότητα.

4. (Προαιρετικό) Αν χρησιμοποιείτε το GitHub Codespaces, μπορείτε να αποθηκεύσετε μεταβλητές περιβάλλοντος ως _μυστικά Codespaces_ που σχετίζονται με αυτό το αποθετήριο. Σε αυτήν την περίπτωση, δεν θα χρειαστεί να ρυθμίσετε ένα τοπικό αρχείο .env. **Ωστόσο, σημειώστε ότι αυτή η επιλογή λειτουργεί μόνο αν χρησιμοποιείτε το GitHub Codespaces.** Θα χρειαστεί και πάλι να ρυθμίσετε το αρχείο .env αν χρησιμοποιείτε το Docker Desktop.

## Συμπλήρωση αρχείου `.env`

Ας ρίξουμε μια γρήγορη ματιά στα ονόματα των μεταβλητών για να κατανοήσουμε τι αντιπροσωπεύουν:

| Μεταβλητή  | Περιγραφή  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Αυτό είναι το διακριτικό πρόσβασης χρήστη που ρυθμίσατε στο προφίλ σας |
| OPENAI_API_KEY | Αυτό είναι το κλειδί εξουσιοδότησης για τη χρήση της υπηρεσίας σε τελικά σημεία OpenAI εκτός Azure |
| AZURE_OPENAI_API_KEY | Αυτό είναι το κλειδί εξουσιοδότησης για τη χρήση αυτής της υπηρεσίας |
| AZURE_OPENAI_ENDPOINT | Αυτό είναι το αναπτυγμένο τελικό σημείο για έναν πόρο Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Αυτό είναι το τελικό σημείο ανάπτυξης του μοντέλου _δημιουργίας κειμένου_ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Αυτό είναι το τελικό σημείο ανάπτυξης του μοντέλου _ενσωματώσεων κειμένου_ |
| AZURE_INFERENCE_ENDPOINT | Αυτό είναι το βασικό τελικό σημείο του πόρου Microsoft Foundry σας (π.χ. `https://<resource-name>.services.ai.azure.com`), το οποίο χρησιμοποιείται για τα Microsoft Foundry Models. Τα δείγματα προσαρτούν σε αυτό το `/openai/v1/` |
| AZURE_INFERENCE_CREDENTIAL | Αυτό είναι το κλειδί API για το έργο Microsoft Foundry σας |
| | |

Σημείωση: Οι δύο τελευταίες μεταβλητές του Azure OpenAI αναφέρονται σε προεπιλεγμένο μοντέλο για ολοκλήρωση συνομιλίας (γεννήτρια κειμένου) και αναζήτηση μέσω διανυσμάτων (ενσωμάτωσης) αντίστοιχα. Οι οδηγίες για τη ρύθμισή τους θα καθοριστούν σε σχετικές εργασίες.

## Διαμόρφωση Azure OpenAI: Από Portal

> **Σημείωση:** Η υπηρεσία Azure OpenAI αποτελεί τώρα μέρος του [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Οι πόροι και οι αναπτύξεις εξακολουθούν να εμφανίζονται στο Azure Portal, αλλά η καθημερινή διαχείριση μοντέλων (αναπτύξεις, playground, παρακολούθηση) γίνεται πλέον μέσω του Foundry portal αντί για το παλιό αυτόνομο "Azure OpenAI Studio".

Οι τιμές του endpoint και του κλειδιού του Azure OpenAI βρίσκονται στο [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst), οπότε ας ξεκινήσουμε από εκεί.

1. Μεταβείτε στο [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Κάντε κλικ στην επιλογή **Keys and Endpoint** στο πλαϊνό μενού (μενού αριστερά).
1. Κάντε κλικ στο **Show Keys** - θα δείτε τα εξής: KEY 1, KEY 2 και Endpoint.
1. Χρησιμοποιήστε την τιμή KEY 1 για το AZURE_OPENAI_API_KEY
1. Χρησιμοποιήστε την τιμή Endpoint για το AZURE_OPENAI_ENDPOINT

Στη συνέχεια, χρειαζόμαστε τα endpoints για τα συγκεκριμένα μοντέλα που έχουμε αναπτύξει.

1. Κάντε κλικ στην επιλογή **Model deployments** στο πλαϊνό μενού (αριστερό μενού) για τον πόρο Azure OpenAI.
1. Στη σελίδα προορισμού, κάντε κλικ στο **Go to Microsoft Foundry portal** (ή **Manage Deployments**, ανάλογα με τον τύπο πόρου σας)

Αυτό θα σας μεταφέρει στο Microsoft Foundry portal, όπου θα βρούμε τις υπόλοιπες τιμές όπως περιγράφεται παρακάτω.

## Διαμόρφωση Azure OpenAI: Από το Microsoft Foundry portal

1. Μεταβείτε στο [Microsoft Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **από τον πόρο σας** όπως περιγράφηκε παραπάνω.
1. Κάντε κλικ στην καρτέλα **Deployments** (πλαϊνό μενού, αριστερά) για να δείτε τα μοντέλα που έχουν αναπτυχθεί.
1. Αν το επιθυμητό μοντέλο δεν είναι αναπτυγμένο, χρησιμοποιήστε το **Deploy model** για να το αναπτύξετε από τον [κατάλογο μοντέλων](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Θα χρειαστείτε ένα μοντέλο _γεννήτριας κειμένου_ - προτείνουμε: **gpt-5-mini**
1. Θα χρειαστείτε ένα μοντέλο _ενσωμάτωσης κειμένου_ - προτείνουμε **text-embedding-3-small**

Τώρα ενημερώστε τις μεταβλητές περιβάλλοντος ώστε να αντανακλούν το όνομα _Deployment_ που χρησιμοποιήθηκε. Αυτό συνήθως είναι ίδιο με το όνομα του μοντέλου εκτός αν το άλλαξατε ρητά. Για παράδειγμα, μπορεί να έχετε:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Μην ξεχάσετε να αποθηκεύσετε το αρχείο .env όταν τελειώσετε**. Μπορείτε πλέον να κλείσετε το αρχείο και να επιστρέψετε στις οδηγίες για την εκτέλεση του notebook.

## Διαμόρφωση OpenAI: Από το Προφίλ

Το κλειδί API του OpenAI μπορείτε να το βρείτε στον [λογαριασμό σας OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Αν δεν έχετε, μπορείτε να εγγραφείτε και να δημιουργήσετε ένα κλειδί API. Μόλις το έχετε, το χρησιμοποιείτε για να συμπληρώσετε τη μεταβλητή `OPENAI_API_KEY` στο αρχείο `.env`.

## Διαμόρφωση Hugging Face: Από το Προφίλ

Το token Hugging Face το βρίσκετε στο προφίλ σας στην ενότητα [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Μην το δημοσιοποιείτε ή μοιράζεστε δημόσια. Αντίθετα, δημιουργήστε ένα νέο token για τη χρήση αυτού του έργου και αντιγράψτε το στο αρχείο `.env` κάτω από τη μεταβλητή `HUGGING_FACE_API_KEY`. _Σημείωση:_ Τεχνικά δεν είναι κλειδί API, αλλά χρησιμοποιείται για αυθεντικοποίηση, οπότε κρατάμε αυτή τη ονομασία για συνέπεια.

## Διαμόρφωση Microsoft Foundry Models: Από Portal

> **Σημείωση:** Το Microsoft Foundry Models προσφέρει έναν κατάλογο μοντέλων από πολλούς παρόχους. Η χρήση δεν είναι απαραίτητα δωρεάν: ελέγξτε τη χρέωση της συνδρομής, τις τιμές των μοντέλων και τα όρια χρήσης. Τα υπάρχοντα παραδείγματα του μαθήματος χρησιμοποιούν το τυπικό OpenAI SDK μέσω του endpoint `/openai/v1/` ενός πόρου.

1. Μεταβείτε στο [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) και δημιουργήστε (ή ανοίξτε) ένα έργο Foundry.
1. Περιηγηθείτε στον [κατάλογο μοντέλων](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) και αναπτύξτε ένα μοντέλο, για παράδειγμα `gpt-5-mini`.
1. Στη σελίδα **Overview** του έργου, αντιγράψτε το **endpoint** και το **API key**.
1. Χρησιμοποιήστε την τιμή του κλειδιού για το `AZURE_INFERENCE_CREDENTIAL` και τη βασική διεύθυνση URL του πόρου για το `AZURE_INFERENCE_ENDPOINT` στο αρχείο `.env` - μόνο το `https://<resource-name>.services.ai.azure.com`, χωρίς επίθημα `/models` ή `/api/projects/...`. Τα δείγματα προσθέτουν το `/openai/v1/` σε αυτό και χρησιμοποιούν το SDK `openai`, επομένως το ίδιο endpoint λειτουργεί για μοντέλα OpenAI (π.χ. `gpt-5-mini`) και άλλα μοντέλα του καταλόγου (π.χ. `Llama-3.3-70B-Instruct`).

### Μάθημα 17: ρύθμιση πράκτορα χωρίς κλειδί

[Μάθημα 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) χρησιμοποιεί το **τελικό σημείο
του έργου**, όχι την παραπάνω βασική διεύθυνση URL του πόρου. Απαιτεί Python 3.11+ (ή το .NET 8
SDK), μια ανάπτυξη μοντέλου και μια ταυτότητα Entra με τον ρόλο **Foundry User**
(προηγουμένως **Azure AI User**) στο
κατάλληλο εύρος. Η δημιουργία πόρου/ανάπτυξης απαιτεί πρόσθετα δικαιώματα.
Ακολουθήστε τον [οδηγό γρήγορης εκκίνησης πόρου Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Εκτελέστε `az login`, επιλέξτε τη συνδρομή σας και, στη συνέχεια, αντιγράψτε το
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) του Μαθήματος 17 στο `.env` στον κατάλογο αυτού του μαθήματος:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Εγκαταστήστε τις καθορισμένες εξαρτήσεις του μαθήματος αντί να προσθέσετε το Agent Framework στο
περιβάλλον ολόκληρου του μαθήματος. Τα παραδείγματα χρησιμοποιούν το `AzureCliCredential` στην Python και
το `DefaultAzureCredential` στο .NET. Για εφαρμογές που έχουν αναπτυχθεί, ρυθμίστε ρητά μια διαχειριζόμενη
ταυτότητα. Δεν απαιτείται κλειδί API μοντέλου ή διαπιστευτήριο GitHub.

## Εκτός σύνδεσης / Τοπικοί Πάροχοι

Αν προτιμάτε να μην χρησιμοποιήσετε καθόλου συνδρομή cloud, μπορείτε να τρέξετε συμβατά ανοιχτά μοντέλα απευθείας στη δική σας συσκευή:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - το runtime της Microsoft στη συσκευή σας. Επιλέγει αυτόματα τον καλύτερο πάροχο εκτέλεσης (NPU, GPU ή CPU) και παρέχει ένα OpenAI-συμβατό endpoint, ώστε να μπορείτε να ξαναχρησιμοποιήσετε τον περισσότερο κώδικα δειγμάτων αυτής της εκπαιδευτικής ενότητας με ελάχιστες αλλαγές. Δείτε την [τεκμηρίωση Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) για να ξεκινήσετε, ή εγκαταστήστε με `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - μια δημοφιλής εναλλακτική για τοπική εκτέλεση ανοιχτών μοντέλων όπως Llama, Phi, Mistral και Gemma.


Δείτε [Μάθημα 19: Δημιουργία με SLMs](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) για πρακτικά παραδείγματα που χρησιμοποιούν και τις δύο επιλογές.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->