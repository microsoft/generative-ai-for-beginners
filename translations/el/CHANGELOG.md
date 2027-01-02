# Αρχείο αλλαγών

Όλες οι αξιοσημείωτες αλλαγές στο πρόγραμμα σπουδών Generative AI for Beginners καταγράφονται σε αυτό το αρχείο.

Η μορφή βασίζεται στο [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Καθώς πρόκειται για
πρόγραμμα σπουδών και όχι για έκδοση πακέτου λογισμικού, οι καταχωρίσεις ομαδοποιούνται ανά ημερομηνία.

## [2026-12-04] — Ανανέωση του Lesson 17 για την ανάπτυξη agent

### Αλλαγές

- Καθιερώθηκε το Microsoft Agent Framework ως το κύριο framework του Lesson 17, αντικαθιστώντας τα παλαιότερα
  μαθήματα για executor και ερευνητικά έργα με Foundry Models, διαχειριζόμενους κύκλους ζωής
  agent, δικαιώματα εργαλείων, παρατηρησιμότητα και ροή εργασίας για εκπαιδευτική νεοφυή επιχείρηση.
- Προστέθηκαν δείγματα για Python 3.11+ με καθορισμένες εκδόσεις και αντίστοιχο παράδειγμα για .NET με χρήση Entra ID, τυποποιημένων εργαλείων
  και αποθηκευμένων συνεδριών· ενημερώθηκαν οι κοινές οδηγίες ρύθμισης και τα εναλλακτικά κείμενα εικόνων.
- Επισημάνθηκαν οι μεταφράσεις που δημιουργήθηκαν αυτόματα και τα μεταδεδομένα εικόνων για αναδημιουργία μέσω της ροής εργασίας·
  τα μεταφρασμένα αρχεία παραμένουν αμετάβλητα.

## [2026-11-03] — Μετάβαση από το αποσυρμένο Azure AI Inference SDK

### Αλλαγές

- Το beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK
  [αποσύρθηκε στις 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Τα δείγματα Microsoft Foundry Models στα lessons 04, 06, 07, 08, 11 και 21 (`githubmodels-*` και
  `js-githubmodels`) χρησιμοποιούν πλέον το σταθερό `openai` SDK με το Foundry `/openai/v1/` endpoint:
  `client.responses.create()` για `gpt-5-mini`, και `client.chat.completions.create()` για τις
  Llama `temperature` επιδείξεις και τα μοντέλα Llama του lesson 21. Το δείγμα κλήσης εργαλείων JS του lesson 11 χρησιμοποιεί πλέον
  στοιχεία του Responses API `function_call` / `function_call_output` .
- `AZURE_INFERENCE_ENDPOINT` είναι πλέον η βασική διεύθυνση URL του πόρου Foundry
  (`https://<resource-name>.services.ai.azure.com`, χωρίς `/models` επίθημα)· τα δείγματα προσθέτουν `/openai/v1/`.
- Καταργήθηκε `azure-ai-inference` από `requirements.txt`, `pyproject.toml`, καθώς και το περιβάλλον dev container
  και `@azure-rest/ai-inference` / `@azure/core-auth` από τα αρχεία στη ρίζα και τα
  `js-githubmodels` `package.json` αρχεία. Αυξήθηκε η ελάχιστη έκδοση Python σε `openai` το ελάχιστο όριο για το `>=1.66.0` (Responses API).

## [2026-07-16] — Επικύρωση περιεχομένου + στοιχεία εικόνων Lesson 09

### Αλλαγές

- **Το Lesson 10 (για εφαρμογές AI χαμηλού κώδικα):** ενημέρωσε δύο παρωχημένους συνδέσμους `docs.microsoft.com/powerapps/...` Dataverse
  με τους τρέχοντες, `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (επαληθευμένους συνδέσμους).
- **Το Lesson 17 (για AI agents):** εκσυγχρόνισε ένα παρωχημένο παράδειγμα μοντέλου (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) και ένα ενδεικτικό όνομα ανάπτυξης στο δείγμα Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Στη ρίζα `README.md`:** προστέθηκε το ελλείπον `?WT.mc_id=academic-105485-koreyst` αναγνωριστικό παρακολούθησης στον σύνδεσμο
  *Microsoft for Startups* .
- **Τα στοιχεία εικόνων του Lesson 09** αναδημιουργήθηκαν με το `gpt-image` μοντέλο: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, και
  `images/startup.png` (το ζεύγος πριν και μετά του παραδείγματος επεξεργασίας δημιουργήθηκε με πραγματική/κλήση
  `client.images.edit` και παραγόμενη μάσκα).

### Επικύρωση

- Ελέγχθηκαν τα README των lessons 01, 03, 05, 12, 14 και 16 — όλα έχουν ενημερωμένη (ονοματολογία και συνδέσμους του Microsoft Foundry
  και)· δεν απαιτούνται αλλαγές.
- Εκτελέστηκε πλήρης επικύρωση Markdown και στα 41 αρχεία Markdown του αποθετηρίου (εξαιρουμένων των μεταφράσεων) για
  παρωχημένες διαδρομές τεκμηρίωσης, `/en-us/` τοπικές ρυθμίσεις Microsoft, παρωχημένα ονόματα προϊόντων και/μοντέλων, ελλείποντα αναγνωριστικά παρακολούθησης
  και κατεστραμμένους σχετικούς συνδέσμους/εικόνων. Μόνο το μοναδικό κενό αναγνωριστικού παρακολούθησης του *Microsoft for Startups* χρειαζόταν ενέργεια· όλες οι άλλες επισημάνσεις επιβεβαιώθηκαν ως ψευδώς θετικά
  αποτελέσματα (για συνδέσμους αυτόματων μεταφράσεων,
  σχολιασμένα σύμβολα κράτησης θέσης και δομικά URL `/en/` τρίτων).

## [2026-07-15] — Lesson 09 (Εφαρμογές εικόνας) Επαναδιατύπωση για μοντέλα GPT Image

### Αλλαγές

- **Το Lesson 09 «Δημιουργία εφαρμογών παραγωγής εικόνων» επαναδιατυπώθηκε"** με βάση την τρέχουσα **`gpt-image`**
  οικογένεια μοντέλων (και την προεπιλεγμένη έκδοση **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` είναι επίσης γενικά διαθέσιμη), αντικαθιστώντας το
  περιεχόμενο για τα παλαιά DALL·E 2/και 3. Βασικές διορθώσεις:
  - `gpt-image` τα μοντέλα επιστρέφουν την εικόνα ως **base64 (`b64_json`)**, και όχι ως URL. Όλα τα δείγματα ενημερώθηκαν ώστε να χρησιμοποιούν
    `base64.b64decode(...)` αντί να κατεβάζουν ένα `url` με χρήση `requests`.
  - Η έκδοση του Image API αυξήθηκε σε `2025-04-01-preview`.
  - Αντικαταστάθηκε η ανύπαρκτη ενότητα «temperature» (τα μοντέλα εικόνας δεν δέχονται `temperature`) και η
    εικόνα αποκλειστικά για DALL·E-2 **παραλλαγή** με ενότητα για **επεξεργασία εικόνας** (και μάσκα/inpainting) .
  - Ενημερώθηκαν τα `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, και τα δύο
    σημειωματάρια εργασιών (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), καθώς και το σημειωματάριο .NET `.dib` .

### Καταργήθηκε

- Διαγράφηκε το παρωχημένο `python/aoai-app-variation.py` και τα `python/oai-app-variation.py` δείγματα
  (`images.create_variation` είναι αποκλειστικά για DALL·E-2 και δεν υποστηρίζονται από `gpt-image`).
- Διαγράφηκαν 4 ορφανά στοιχεία εικόνων που σχετίζονταν με την ενότητα σύγκρισης temperature που καταργήθηκε
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Καταργήθηκε η περιττή `requests` εξάρτηση από τα δείγματα Python και το requirements του lesson.

### Επικύρωση

- Εκτελέστηκαν `aoai-app.py` από άκρο σε άκρο με αναπτυγμένο `gpt-image-1.5` μοντέλο και επιβεβαιώθηκε ότι η ροή αποκωδικοποίησης base64
  και αποθήκευσης/παράγει PNG. Επιβεβαιώθηκε ότι τα σημειωματάρια είναι έγκυρο JSON.

## [2026-07-14] — Ενημέρωση προεπιλεγμένου μοντέλου + οδηγίες για μοντέλα συλλογισμού

### Αλλαγές

- **Προεπιλεγμένο μοντέλο συνομιλίας `gpt-4o-mini` → `gpt-5-mini`** στα εκτελέσιμα δείγματα του προγράμματος σπουδών,
  στην τεκμηρίωση και στη διαμόρφωση. Η αλλαγή οφείλεται στην κατάσταση κύκλου ζωής των μοντέλων: στο Microsoft Foundry,
  `gpt-4o-mini` (αποσύρεται την 2026-10-01) και ολόκληρη η `gpt-4.1` οικογένεια (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, αποσύρονται την 2026-10-14) ενώ **καταργούνται σταδιακά**, και η **οικογένεια GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) είναι γενικά διαθέσιμη** (αποσύρεται την 2027-02-06). Ενημερώθηκαν:
  - `.env.copy`, `00-course-setup/03-providers.md` (οι προτεινόμενες αναπτύξεις και οι `az cognitiveservices`
    εντολές ανάπτυξης), καθώς και τα README των lessons 04, 06, 07 και 15.
  - Τα δείγματα Python του lesson 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) και τα script του lesson 08.
  - Τα δείγματα TypeScript / και JavaScript των lessons 06, 07 και 11, καθώς και τα `.dib` σημειωματάρια .NET των
    lessons 06 και 07.
  - Τα σημειωματάρια εργασιών των lessons 04, 06, 07 και 11 (και τα κελιά κώδικα), καθώς και `shared/python/api_utils.py`
    παραδείγματα docstring.
- **Οδηγίες παραμέτρων για μοντέλα συλλογισμού (το νέο).** `gpt-5-mini` είναι μοντέλο *συλλογισμού* : δεν **υποστηρίζει**
  το `temperature`/`top_p`, και χρησιμοποιεί `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) αντί για `max_tokens`. Κατά συνέπεια:
  - Καταργήθηκε `temperature`/`top_p`/`max_tokens` από τα δείγματα που πλέον χρησιμοποιούν ως προεπιλογή το `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, καθώς και από το README RAG του lesson 15).
  - Προστέθηκε μια **"Τα μοντέλα συλλογισμού δεν χρησιμοποιούν `temperature`"** σημείωση στο lesson 06, στην οποία εξηγείται ότι
    τα μοντέλα συλλογισμού καθοδηγούνται με **prompt engineering + στοιχεία ελέγχου συλλογισμού** και όχι με
    παραμέτρους δειγματοληψίας, ενώ τα `temperature`/`top_p` παραμένουν έγκυρα για μοντέλα χωρίς συλλογισμό
    (GPT-4.x, Mistral, Llama, Phi και ανοικτά μοντέλα).
- **`gpt-5-mini` Δεν χρησιμοποιείται για το εκπαιδευτικό υλικό βελτιστοποίησης (του lesson 18).** Το GPT-5 υποστηρίζει μόνο
  βελτιστοποίηση με ενισχυτική μάθηση (RFT)· το παράδειγμα εποπτευόμενης βελτιστοποίησης του lesson 18 (SFT) διατηρεί
  `gpt-4.1-mini`, το οποίο υποστηρίζει SFT/και DPO.
- **Οι επιδείξεις Temperature χρησιμοποιούν μοντέλο Llama.** Για να συνεχιστεί η διδασκαλία του `temperature` (τι απορρίπτουν τα μοντέλα συλλογισμού
  όπως), χρησιμοποιείται ένα μοντέλο `Llama-3.3-70B-Instruct` μέσω του endpoint Foundry Models. Προστέθηκε μια νέα
  `AZURE_INFERENCE_CHAT_MODEL` μεταβλητή στο `.env.copy`· τα σημειωματάρια του lesson 04 και το/06 `githubmodels` δείγμα
  την `06` `js-githubmodels` χρησιμοποιούν (με εφεδρική επιλογή το `Llama-3.3-70B-Instruct`) και διατηρούν τις
  `temperature`/`top_p`/`max_tokens` επιδείξεις τους.
- **Τα δείγματα JS / και .NET ενημερώθηκαν για GPT-5.** Καταργήθηκε `temperature`/`top_p`/`max_tokens` από τα δείγματα GPT-5
  των (`06` `recipe-app` TypeScript, `06` `.dib` .NET — γεγονός που αυξάνει επίσης το `MaxOutputTokenCount`
  ώστε η έξοδος συλλογισμού να μην αποκόπτεται). Το δείγμα `06` `js-githubmodels` χρησιμοποιεί πλέον Llama, ώστε να διατηρήσει την
  επίδειξη temperature. Το δείγμα `.dib` επισημαίνει ότι `Azure.AI.Inference` + ένα μοντέλο Llama είναι ο τρόπος για να
  παρουσιαστεί το `Temperature` στο .NET.
- Διατηρήθηκαν `gpt-4o-mini` / `gpt-5-mini` όπου εξακολουθούν να είναι ακριβείς: `tiktoken` αναφορές κωδικοποίησης token
  , λίστες διαθεσιμότητας καταλόγου μοντέλων και μοντέλα ομιλίας του lesson 02 (`gpt-4o-transcribe`).
- Τα δείγματα του lesson 20 για (Mistral) και του lesson 21 για (Meta) διατηρούν το `temperature`/`max_tokens` επειδή στοχεύουν σε μοντέλα
  Mistral/και Llama, τα οποία υποστηρίζουν αυτές τις παραμέτρους.

## [2026-07-06] — Ανανέωση εκσυγχρονισμού περιεχομένου

Μια ευρεία ανανέωση για να παραμείνει το πρόγραμμα σπουδών ακριβές για το 2026: σύγχρονα API, τρέχουσες ονομασίες προϊόντων και
μοντέλων, ενημερωμένες οδηγίες παρόχων και νέα εργαλεία για την εμπειρία προγραμματιστών.

### Προστέθηκε

- **Ενότητα Microsoft Agent Framework** στο lesson `17-ai-agents` που καλύπτει μεμονωμένους agents συνομιλίας,
  εργαλεία/κλήση συναρτήσεων, Azure OpenAI (και Microsoft Foundry) διαμόρφωση και ενορχήστρωση ροών
  εργασίας πολλαπλών agent (`SequentialBuilder` / `ConcurrentBuilder`).
- **Το Foundry Local** τεκμηριώθηκε ως πάροχος εκτός σύνδεσης / και στη συσκευή (μαζί με το Ollama) στο
  `00-course-setup/03-providers.md` και στο lesson `19-slm`.
- **Ροές εργασίας συνεχούς ενσωμάτωσης**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (εφαρμόζονται στο συντηρούμενο `shared/`
    module και έχουν συμβουλευτικό χαρακτήρα για το υπόλοιπο πρόγραμμα σπουδών), με συμβουλευτικό έλεγχο ESLint και εργασία pytest.
  - `.github/workflows/security.yml` — Ανάλυση CodeQL (Python + JavaScript/TypeScript) και
    έλεγχος εξαρτήσεων στα αιτήματα ενσωμάτωσης.
- **Σειρά δοκιμών** με `tests/` — 41 δοκιμές pytest που καλύπτουν το κοινόχρηστο utility module.
- **Δεξιότητα μετάβασης από Azure OpenAI στο Responses API** στο
  `.github/skills/azure-openai-to-responses/` χρησιμοποιήθηκε για την καθοδήγηση της μετάβασης API.

### Αλλαγές

- **Από Chat Completions API σε Responses API** σε όλα τα δείγματα συνομιλίας Python και TypeScript
  (`client.responses.create(...)` → `response.output_text`), συμπεριλαμβανομένων των lessons 04, 06, 07, 11,
  15 και 18, καθώς και των αντίστοιχων README.
- **GitHub Models → Microsoft Foundry Models** σε όλο το κείμενο, τους συνδέσμους και τα δείγματα. Το GitHub Models
  αποσύρεται στα τέλη Ιουλίου 2026· τα δείγματα παραπέμπουν πλέον στον κατάλογο μοντέλων Microsoft Foundry και χρησιμοποιούν
  τις `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` μεταβλητές περιβάλλοντος.
- **`.env.copy`, `AGENTS.md`, και τα έγγραφα παρόχων** ενημερώθηκαν ώστε να αντικατοπτρίζουν ότι το Azure OpenAI αποτελεί πλέον μέρος
  του Microsoft Foundry, ενώ η προεπιλεγμένη έκδοση API αναβαθμίστηκε σε `2024-10-21`.
- **Δείγματα TypeScript** (μαθήματα 06, 07, 08, 11) μεταφέρθηκαν από το καταργημένο `@azure/openai`
  beta SDK στο `openai` πακέτο (οι εφαρμογές συνομιλίας χρησιμοποιούν το Responses API· η εφαρμογή αναζήτησης χρησιμοποιεί το
  client για embeddings).
- **.NET σημειωματάρια** (`dotnet/*.dib`) τυποποιήθηκαν με βάση το `Azure.AI.OpenAI` **2.1.0**: τα μαθήματα 06 και 07
  χρησιμοποιούν το `ChatClient` API, το μάθημα 08 χρησιμοποιεί το `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), και
  το μάθημα 09 χρησιμοποιεί το `ImageClient` (`GenerateImage`) με `gpt-image-1`, αντικαθιστώντας το παλαιό
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` από `1.0.0-beta.9`.
- **Εκσυγχρονισμός ονομάτων προϊόντων**: "Azure AI Studio» / «Azure AI Foundry» → **Microsoft Foundry**
  (τα μαθήματα 14, 16, 17) και «Bing» → **Microsoft Copilot** (μάθημα 12), όπου αυτά αναφέρονταν στα
  τρέχοντα προϊόντα.
- **DevContainer** (`.devcontainer/`) περιλαμβάνει πλέον τα Pylance, Black, Ruff, ESLint, Prettier και τις επεκτάσεις Copilot
  επεκτάσεις, ενεργοποιεί τη μορφοποίηση κατά την αποθήκευση και εγκαθιστά `ruff`, `black`, `mypy`, καθώς και `pytest` ώστε οι έλεγχοι CI
  να μπορούν να αναπαραχθούν τοπικά.
- **Δημιουργία εικόνων** (μάθημα 09) συνιστά το `gpt-image-1` για το Azure (ο κατάλογος Azure αφαίρεσε
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** ενημερώθηκε ώστε να αντικατοπτρίζει την ολοκλήρωση των εργασιών (μετεγκατάσταση API, CI,
  DevContainer, δοκιμές) και τρέχουσες πληροφορίες (οι μεταφράσεις παράγονται αυτόματα από το
  Azure Co-op Translator· το Assistants API έχει αντικατασταθεί από το Responses API).

### Διορθώσεις

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` επιστρέφει πλέον μια
  κενή συμβολοσειρά για είσοδο που περιέχει μόνο κενά διαστήματα, αντί να εμφανίζει σφάλμα «πολύ σύντομη» (σε συμφωνία με την
  `None` περίπτωση). Εντοπίστηκε και καλύφθηκε από τη νέα σουίτα δοκιμών.
- **Δείγματα εικόνων του μαθήματος 09** — διορθώθηκαν πραγματικά σφάλματα: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  και μια μεταβλητή που επισκίαζε το `openai` module.
- **Σημειωματάριο RAG του μαθήματος 15** — επιδιορθώθηκε η ρύθμιση του client, αντικαταστάθηκε το καταργημένο `DataFrame.append`
  με `pd.concat`και εκσυγχρονίστηκε η χρήση του παλαιού SDK.
- Καταργημένα / ονόματα μοντέλων που αποσύρθηκαν (`gpt-3.5-turbo`, `gpt-35-turbo`) αντικαταστάθηκαν με `gpt-4o-mini`
  στα ενεργά δείγματα· τα ιστορικά αποτελέσματα fine-tuning του μαθήματος 18 διατηρήθηκαν και σχολιάστηκαν
  αντί να ξαναγραφτούν.

### Καταργημένες / Σημειώσεις

- **Δείγματα Microsoft Foundry Models** που χρησιμοποιούν το `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — τα `githubmodels-*` και `js-githubmodels` δείγματα και τα μαθήματα 19, 20,
  και 21 — εξακολουθούν να χρησιμοποιούν το Model Inference API, το οποίο **δεν** υποστηρίζει το Responses API. Αυτά
  παραμένουν σκόπιμα σε αυτό το SDK.
- `AzureOpenAI()` διατηρείται σκόπιμα όπου εξακολουθεί να είναι κατάλληλο (τα embeddings και η δημιουργία εικόνων),
  καθώς αυτές οι ροές εργασίας δεν αποτελούν μέρος της μετεγκατάστασης στο Responses API.
- `text-embedding-ada-002` οι αναφορές διατηρούνται όπου τις χρειάζεται ένα προϋπολογισμένο ευρετήριο embeddings.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->