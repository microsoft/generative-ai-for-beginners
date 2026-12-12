# Επιλογή και διαμόρφωση παρόχου LLM 🔑

Οι εργασίες **μπορούν** επίσης να ρυθμιστούν ώστε να λειτουργούν με μία ή περισσότερες αναπτύξεις Μεγάλων Γλωσσικών Μοντέλων (LLM) μέσω ενός υποστηριζόμενου παρόχου υπηρεσιών, όπως οι OpenAI, Azure ή Hugging Face. Αυτοί παρέχουν ένα _φιλοξενούμενο τελικό σημείο_ (API) στο οποίο μπορούμε να έχουμε προγραμματιστική πρόσβαση με τα κατάλληλα διαπιστευτήρια (κλειδί ή διακριτικό API). Σε αυτό το μάθημα, συζητάμε τους εξής παρόχους:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) με ποικιλία μοντέλων, συμπεριλαμβανομένης της βασικής σειράς GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) για μοντέλα OpenAI, με έμφαση στην ετοιμότητα για επιχειρήσεις
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) για μοντέλα από τις OpenAI, Meta, Mistral, Cohere, Microsoft και άλλες, με έλεγχο ταυτότητας μέσω Microsoft Entra ID ή κλειδιού API πόρου, ανάλογα με το τι υποστηρίζει το τελικό σημείο
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) για μοντέλα ανοιχτού κώδικα και διακομιστές συμπερασμού
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ή [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) αν προτιμάτε να εκτελείτε τα μοντέλα εξ ολοκλήρου εκτός σύνδεσης στη συσκευή σας, χωρίς να απαιτείται συνδρομή στο cloud

**Για αυτές τις ασκήσεις θα χρειαστεί να χρησιμοποιήσετε τους δικούς σας λογαριασμούς**. Οι εργασίες είναι προαιρετικές, επομένως μπορείτε να επιλέξετε να ρυθμίσετε έναν, όλους ή κανέναν από τους παρόχους, ανάλογα με τα ενδιαφέροντά σας. Ορισμένες οδηγίες για την εγγραφή:

| Εγγραφή | Κόστος | Κλειδί API | Περιβάλλον δοκιμής | Σχόλια |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Τιμολόγηση](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Με βάση έργο](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Χωρίς κώδικα, στον ιστό](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Διαθέσιμα πολλά μοντέλα |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Τιμολόγηση](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Γρήγορη εκκίνηση SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Γρήγορη εκκίνηση Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Απαιτείται αίτηση πρόσβασης εκ των προτέρων](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Τιμολόγηση](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Ρύθμιση έργου](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Περιβάλλον δοκιμής Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Απαιτείται συνδρομή Azure· ελέγξτε τις χρεώσεις του μοντέλου/εργαλείο, την επιλεξιμότητα για δοκιμαστική χρήση και τα όρια |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Τιμολόγηση](https://huggingface.co/pricing) | [Διακριτικά πρόσβασης](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Το Hugging Chat διαθέτει περιορισμένο αριθμό μοντέλων](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Δωρεάν (εκτελείται στη συσκευή σας) | Δεν απαιτείται | [Τοπικό CLI/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Πλήρως εκτός σύνδεσης, τελικό σημείο συμβατό με OpenAI |
| | | | | |

Ακολουθήστε τις παρακάτω οδηγίες για να _διαμορφώσετε_ αυτό το αποθετήριο για χρήση με διαφορετικούς παρόχους. Οι εργασίες που απαιτούν συγκεκριμένο πάροχο θα έχουν ένα από τα εξής προθέματα στο όνομα αρχείου τους:

- `aoai` - απαιτεί τελικό σημείο και κλειδί Azure OpenAI
- `oai` - απαιτεί τελικό σημείο και κλειδί OpenAI
- `hf` - απαιτεί διακριτικό Hugging Face
- `githubmodels` - πρόθεμα παλαιού ονόματος αρχείου· αυτά τα μεταφερμένα παραδείγματα απαιτούν τελικό σημείο και κλειδί Microsoft Foundry Models

Μπορείτε να διαμορφώσετε έναν, κανέναν ή όλους τους παρόχους. Οι σχετικές εργασίες απλώς θα εμφανίσουν σφάλμα αν λείπουν διαπιστευτήρια.

## Δημιουργία `.env` αρχείου

Υποθέτουμε ότι έχετε ήδη διαβάσει τις παραπάνω οδηγίες, έχετε εγγραφεί στον αντίστοιχο πάροχο και έχετε αποκτήσει τα απαιτούμενα διαπιστευτήρια ελέγχου ταυτότητας (API_KEY ή διακριτικό). Στην περίπτωση του Azure OpenAI, υποθέτουμε επίσης ότι διαθέτετε έγκυρη ανάπτυξη μιας υπηρεσίας Azure OpenAI (τελικού σημείου) με αναπτυγμένο τουλάχιστον ένα μοντέλο GPT για ολοκλήρωση συνομιλίας.

Το επόμενο βήμα είναι να διαμορφώσετε τις **μεταβλητές περιβάλλοντος στον τοπικό σας υπολογιστή** ως εξής:

1. Αναζητήστε στον ριζικό φάκελο ένα `.env.copy` αρχείο με περιεχόμενο παρόμοιο με το εξής:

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

2. Αντιγράψτε αυτό το αρχείο στο `.env` χρησιμοποιώντας την παρακάτω εντολή. Αυτό το αρχείο _εξαιρείται από το Git_, για την ασφαλή φύλαξη των μυστικών.

   ```bash
   cp .env.copy .env
   ```

3. Συμπληρώστε τις τιμές (αντικαθιστώντας τα σύμβολα κράτησης θέσης στη δεξιά πλευρά του `=`) όπως περιγράφεται στην επόμενη ενότητα.

4. (Εναλλακτικά) Αν χρησιμοποιείτε το GitHub Codespaces, μπορείτε να αποθηκεύσετε τις μεταβλητές περιβάλλοντος ως _μυστικά του Codespaces_ που σχετίζονται με αυτό το αποθετήριο. Σε αυτή την περίπτωση, δεν θα χρειαστεί να ρυθμίσετε τοπικό αρχείο .env. **Ωστόσο, σημειώστε ότι αυτή η επιλογή λειτουργεί μόνο αν χρησιμοποιείτε το GitHub Codespaces.** Αν χρησιμοποιείτε το Docker Desktop, θα πρέπει και πάλι να ρυθμίσετε το αρχείο .env.

## Συμπλήρωση `.env` αρχείου

Ας ρίξουμε μια γρήγορη ματιά στα ονόματα των μεταβλητών για να καταλάβουμε τι αντιπροσωπεύουν:

| Μεταβλητή  | Περιγραφή  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Αυτό είναι το διακριτικό πρόσβασης χρήστη που ρυθμίσατε στο προφίλ σας |
| OPENAI_API_KEY | Αυτό είναι το κλειδί εξουσιοδότησης για τη χρήση της υπηρεσίας σε τελικά σημεία OpenAI εκτός Azure |
| AZURE_OPENAI_API_KEY | Αυτό είναι το κλειδί εξουσιοδότησης για τη χρήση αυτής της υπηρεσίας |
| AZURE_OPENAI_ENDPOINT | Αυτό είναι το αναπτυγμένο τελικό σημείο για έναν πόρο Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Αυτή είναι η ανάπτυξη μοντέλου _δημιουργίας κειμένου_ του τελικού σημείου |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Αυτή είναι η ανάπτυξη μοντέλου _διανυσμάτων κειμένου_ του τελικού σημείου |
| AZURE_INFERENCE_ENDPOINT | Αυτό είναι το βασικό τελικό σημείο του πόρου σας στο Microsoft Foundry (π.χ. `https://<resource-name>.services.ai.azure.com`), που χρησιμοποιείται για τα Microsoft Foundry Models. Τα παραδείγματα προσθέτουν `/openai/v1/` σε αυτό |
| AZURE_INFERENCE_CREDENTIAL | Αυτό είναι το κλειδί API για το έργο σας στο Microsoft Foundry |
| | |

Σημείωση: Οι δύο τελευταίες μεταβλητές Azure OpenAI αντιστοιχούν σε ένα προεπιλεγμένο μοντέλο για την ολοκλήρωση συνομιλίας (δημιουργία κειμένου) και την αναζήτηση διανυσμάτων (ενσωματώσεις) αντίστοιχα. Οι οδηγίες για τη ρύθμισή τους θα περιλαμβάνονται στις σχετικές εργασίες.

## Ρύθμιση του Azure OpenAI: Από την πύλη

> **Σημείωση:** Το Azure OpenAI Service αποτελεί πλέον μέρος του [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Οι πόροι και οι αναπτύξεις εξακολουθούν να εμφανίζονται στην πύλη Azure, αλλά η καθημερινή διαχείριση μοντέλων (αναπτύξεις, περιβάλλον δοκιμής, παρακολούθηση) γίνεται πλέον στην πύλη Foundry και όχι στο παλιό αυτόνομο «Azure OpenAI Studio».

Οι τιμές τελικού σημείου και κλειδιού του Azure OpenAI βρίσκονται στην [Πύλη Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) οπότε ας ξεκινήσουμε από εκεί.

1. Μεταβείτε στην [Πύλη Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Κάντε κλικ στην επιλογή **Κλειδιά και τελικό σημείο** στην πλευρική γραμμή (του μενού στα αριστερά).
1. Κάντε κλικ στην επιλογή **Εμφάνιση κλειδιών** — θα πρέπει να δείτε τα εξής: KEY 1, KEY 2 και Endpoint.
1. Χρησιμοποιήστε την τιμή KEY 1 για το AZURE_OPENAI_API_KEY
1. Χρησιμοποιήστε την τιμή Endpoint για το AZURE_OPENAI_ENDPOINT

Στη συνέχεια, χρειαζόμαστε τα τελικά σημεία για τα συγκεκριμένα μοντέλα που έχουμε αναπτύξει.

1. Κάντε κλικ στην επιλογή **Αναπτύξεις μοντέλων** στην πλευρική γραμμή (του μενού στα αριστερά) για τον πόρο Azure OpenAI.
1. Στη σελίδα προορισμού, κάντε κλικ στην επιλογή **Μετάβαση στην πύλη Microsoft Foundry** (ή **Διαχείριση αναπτύξεων**, ανάλογα με τον τύπο του πόρου σας)

Έτσι θα μεταβείτε στην πύλη Microsoft Foundry, όπου θα βρούμε τις υπόλοιπες τιμές, όπως περιγράφεται παρακάτω.

## Ρύθμιση του Azure OpenAI: Από την πύλη Microsoft Foundry

1. Μεταβείτε στην [πύλη Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **από τον πόρο σας** όπως περιγράφεται παραπάνω.
1. Κάντε κλικ στην καρτέλα **Αναπτύξεις** στην (πλευρική γραμμή, αριστερά) για να δείτε τα μοντέλα που είναι ήδη αναπτυγμένα.
1. Αν το μοντέλο που θέλετε δεν έχει αναπτυχθεί, χρησιμοποιήστε την επιλογή **Ανάπτυξη μοντέλου** για να το αναπτύξετε από τον [κατάλογο μοντέλων](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Θα χρειαστείτε ένα μοντέλο _δημιουργίας κειμένου_ — προτείνουμε το: **gpt-5-mini**
1. Θα χρειαστείτε ένα μοντέλο _ενσωμάτωσης κειμένου_ — προτείνουμε το **text-embedding-3-small**

Τώρα ενημερώστε τις μεταβλητές περιβάλλοντος ώστε να αντιστοιχούν στο _όνομα ανάπτυξης_ που χρησιμοποιήθηκε. Συνήθως είναι ίδιο με το όνομα του μοντέλου, εκτός αν το αλλάξατε ρητά. Για παράδειγμα, μπορεί να έχετε:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Μην ξεχάσετε να αποθηκεύσετε το αρχείο .env μόλις τελειώσετε**. Τώρα μπορείτε να κλείσετε το αρχείο και να επιστρέψετε στις οδηγίες εκτέλεσης του σημειωματαρίου.

## Ρύθμιση του OpenAI: Από το προφίλ

Το κλειδί API του OpenAI βρίσκεται στον [λογαριασμό σας OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Αν δεν έχετε λογαριασμό, μπορείτε να εγγραφείτε και να δημιουργήσετε ένα κλειδί API. Μόλις αποκτήσετε το κλειδί, μπορείτε να το χρησιμοποιήσετε για να συμπληρώσετε τη `OPENAI_API_KEY` μεταβλητή στο `.env` αρχείο.

## Ρύθμιση του Hugging Face: Από το προφίλ

Το διακριτικό Hugging Face βρίσκεται στο προφίλ σας, στην ενότητα [Διακριτικά πρόσβασης](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Μην τα δημοσιεύετε και μην τα κοινοποιείτε δημόσια. Αντί γι’ αυτό, δημιουργήστε ένα νέο διακριτικό για αυτό το έργο και αντιγράψτε το στο `.env` αρχείο, στη μεταβλητή `HUGGING_FACE_API_KEY` . _Σημείωση:_ Τεχνικά, αυτό δεν είναι κλειδί API, αλλά χρησιμοποιείται για τον έλεγχο ταυτότητας, γι’ αυτό διατηρούμε αυτή την ονομασία για λόγους συνέπειας.

## Ρύθμιση του Microsoft Foundry Models: Από την πύλη

> **Σημείωση:** Το Microsoft Foundry Models προσφέρει έναν κατάλογο μοντέλων από πολλούς παρόχους. Η χρήση δεν είναι απαραίτητα δωρεάν: ελέγξτε τη χρέωση της συνδρομής, τις τιμές των μοντέλων και τα όρια. Τα υπάρχοντα παραδείγματα του μαθήματος χρησιμοποιούν το τυπικό OpenAI SDK μέσω ενός πόρου `/openai/v1/` τελικού σημείου.

1. Μεταβείτε στο [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) και δημιουργήστε (ή ανοίξτε) ένα έργο Foundry.
1. Περιηγηθείτε στον [κατάλογο μοντέλων](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) και αναπτύξτε ένα μοντέλο, για παράδειγμα `gpt-5-mini`.
1. Στη σελίδα **Επισκόπηση** του έργου, αντιγράψτε το **τελικό σημείο** και το **κλειδί API**.
1. Χρησιμοποιήστε την τιμή του κλειδιού για το `AZURE_INFERENCE_CREDENTIAL` και τη βασική διεύθυνση URL του πόρου για το `AZURE_INFERENCE_ENDPOINT` στο `.env` αρχείο σας — απλώς `https://<resource-name>.services.ai.azure.com`χωρίς κανένα επίθημα `/models` ή `/api/projects/...` . Τα παραδείγματα προσθέτουν `/openai/v1/` σε αυτό και χρησιμοποιούν το `openai` SDK, οπότε το ίδιο τελικό σημείο λειτουργεί για μοντέλα OpenAI (π.χ. `gpt-5-mini`) και για άλλα μοντέλα του καταλόγου (π.χ. `Llama-3.3-70B-Instruct`).

### Μάθημα 17: Ρύθμιση πράκτορα χωρίς κλειδί

[Μάθημα 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) χρησιμοποιεί το τελικό σημείο **του έργου
και όχι το βασικό URL του πόρου που αναφέρθηκε παραπάνω. Απαιτεί Python 3.12+**, ή το .NET 8 (SDK
, ανάπτυξη μοντέλου και ταυτότητα Entra με τον ρόλο)Foundry User **— παλαιότερα** Azure AI User
(— στο **κατάλληλο εύρος. Για τη δημιουργία ανάπτυξης πόρου**) απαιτούνται επιπλέον δικαιώματα.
Ακολουθήστε τον/γρήγορο οδηγό πόρου Foundry
. [Εκτελέστε](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

, επιλέξτε τη συνδρομή σας και, στη συνέχεια, αντιγράψτε το `az login`του Μαθήματος 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) στο `.env` στον κατάλογο αυτού του μαθήματος:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Εγκαταστήστε τις εκδόσεις εξαρτήσεων που ορίζει το μάθημα αντί να προσθέσετε το Agent Framework στο
περιβάλλον του συνόλου του μαθήματος. Τα παραδείγματα χρησιμοποιούν το `AzureCliCredential` στην Python και το
`DefaultAzureCredential` στο .NET. Για αναπτυγμένες εφαρμογές, ρυθμίστε ρητά μια διαχειριζόμενη
ταυτότητα. Δεν χρειάζεται κλειδί API μοντέλου ή διαπιστευτήριο GitHub.

## Εκτός σύνδεσης / Τοπικοί πάροχοι

Αν προτιμάτε να μην χρησιμοποιήσετε καθόλου συνδρομή cloud, μπορείτε να εκτελέσετε συμβατά ανοιχτά μοντέλα απευθείας στη συσκευή σας:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** — τοπικό περιβάλλον εκτέλεσης της Microsoft. Επιλέγει αυτόματα τον καλύτερο πάροχο εκτέλεσης (NPU, GPU ή CPU) και παρέχει ένα τελικό σημείο συμβατό με OpenAI, ώστε να μπορείτε να επαναχρησιμοποιήσετε το μεγαλύτερο μέρος του δείγματος κώδικα αυτού του μαθήματος με ελάχιστες αλλαγές. Δείτε την [τεκμηρίωση του Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) για να ξεκινήσετε ή εγκαταστήστε το με `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** — μια δημοφιλής εναλλακτική για την τοπική εκτέλεση ανοιχτών μοντέλων όπως τα Llama, Phi, Mistral και Gemma.

Δείτε το [Μάθημα 19: Δημιουργία με SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) για πρακτικά παραδείγματα και με τις δύο επιλογές.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->