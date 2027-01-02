# Δημιουργία με τα μοντέλα της οικογένειας Meta 

## Εισαγωγή 

Σε αυτό το μάθημα θα καλύψουμε: 

- Εξερεύνηση των δύο βασικών μοντέλων της οικογένειας Meta — Llama 3.1 και Llama 3.2 — καθώς και των εναλλακτικών λύσεων που είναι επί του παρόντος διαθέσιμες και χρησιμοποιούνται στα δείγματα κώδικα (Llama 3.3 και Llama 4) 
- Κατανόηση των περιπτώσεων χρήσης και των σεναρίων για κάθε μοντέλο 
- Δείγμα κώδικα που παρουσιάζει τις μοναδικές δυνατότητες κάθε μοντέλου 


## Η οικογένεια μοντέλων Meta 

Σε αυτό το μάθημα, θα εξερευνήσουμε 2 μοντέλα της οικογένειας Meta, ή «κοπαδιού Llama» — τα Llama 3.1 και Llama 3.2. Τα υπάρχοντα παραδείγματα κώδικα χρησιμοποιούν τις φιλοξενούμενες προσφορές Llama 3.3 και Llama 4, αλλά εξακολουθούν να είναι αποκλεισμένα για το εξάμηνο διάστημα εκμάθησης που περιγράφεται παρακάτω.

Αυτά τα μοντέλα διατίθενται σε διαφορετικές παραλλαγές και βρίσκονται στον [κατάλογο μοντέλων Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Σημείωση:** Το GitHub Models αποσύρθηκε στα τέλη Ιουλίου 2026. Ακολουθούν περισσότερες λεπτομέρειες σχετικά με τη χρήση των [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) για δημιουργία πρωτοτύπων με μοντέλα AI.

> **Εμπόδιο κύκλου ζωής (ελέγχθηκε στις 11 Δεκεμβρίου 2026):** Οι φιλοξενούμενες προσφορές `Llama-3.3-70B-Instruct` και `Llama-4-Scout-17B-16E-Instruct` που χρησιμοποιούνται παρακάτω αποσύρονται στις **3 Φεβρουαρίου 2027**, πριν από την καταληκτική ημερομηνία της **11ης Ιουνίου 2027** Οι επιλογές δημιουργίας τους παραμένουν αμετάβλητες, καθώς δεν έχει επαληθευτεί κάποια συμβατή αντικατάσταση Meta με τον απαιτούμενο χρονικό ορίζοντα. Δείτε την [ανασκόπηση κύκλου ζωής παρόχων](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Αυτό δεν συνεπάγεται την απόσυρση των βαρών Llama που διατίθενται για λήψη ούτε ότι κάποιος άλλος εκδότης αποτελεί ισοδύναμη αντικατάσταση για αυτό το μάθημα της Meta.

Για να αρθεί ο αποκλεισμός του φιλοξενούμενου εργαστηρίου, ένας συντηρητής πρέπει να επιλέξει μια διαδρομή φιλοξενίας του ίδιου εκδότη με τεκμηριωμένο κύκλο ζωής: μια εγκεκριμένη ανάπτυξη σε διαχειριζόμενο υπολογιστικό περιβάλλον ή έναν τοπικό χρόνο εκτέλεσης με ξεχωριστή υποστήριξη. Επιβεβαιώστε την άδεια χρήσης του Llama, τις απαιτήσεις για επιταχυντή ή τοπικό υλικό, το κόστος, καθώς και τις συμπεριφορές κλήσης εργαλείων και εισαγωγής εικόνας που χρησιμοποιούνται παρακάτω, προτού αλλάξετε τον κώδικα. Στο πρόγραμμα που ελέγχθηκε δεν αναφέρεται αντικατάσταση για αυτές τις φιλοξενούμενες προσφορές· μην μεταβείτε σε άλλον εκδότη και μην υποθέσετε ότι η λήψη των βαρών αποδεικνύει πως το φιλοξενούμενο εργαστήριο εξακολουθεί να λειτουργεί.

Κανένα Meta/Llama δεν βρέθηκε στον κατάλογο Foundry Local που ελέγχθηκε για αυτή την
ανασκόπηση. Δεν υποστηρίζεται ότι υπάρχει υποκατάστατο στο Foundry Local ή λειτουργικό τοπικό εργαστήριο/όρασης.
Δείτε τον [πίνακα τοπικής συμβατότητας](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Παραλλαγές μοντέλων (όπως καλύπτονταν αρχικά σε αυτό το μάθημα): 
- Llama 3.1 - 70B Instruct (αποσύρθηκε) 
- Llama 3.1 - 405B Instruct (αποσύρθηκε) 
- Llama 3.2 - 11B Vision Instruct (αποσύρθηκε) 
- Llama 3.2 - 90B Vision Instruct (αποσύρθηκε) 

Εναλλακτικές λύσεις που είναι επί του παρόντος διαθέσιμες και χρησιμοποιούνται στα παραδείγματα κώδικα: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Σημείωση: Οι παραλλαγές Llama 3 που αναφέρθηκαν παραπάνω διατηρούνται για ιστορικό πλαίσιο και δεν είναι πλέον διαθέσιμες στο Microsoft Foundry Models.*

## Llama 3.1 

Με 405 δισεκατομμύρια παραμέτρους, το Llama 3.1 ανήκει στην κατηγορία των LLM ανοικτού κώδικα. 

Το μοντέλο αποτελεί αναβάθμιση της προηγούμενης έκδοσης Llama 3, προσφέροντας: 

- Μεγαλύτερο παράθυρο συμφραζομένων — 128k tokens έναντι 8k tokens 
- Μεγαλύτερο μέγιστο πλήθος tokens εξόδου — 4096 έναντι 2048 
- Καλύτερη πολυγλωσσική υποστήριξη — χάρη στην αύξηση των tokens εκπαίδευσης 

Αυτά επιτρέπουν στο Llama 3.1 να διαχειρίζεται πιο σύνθετες περιπτώσεις χρήσης κατά την ανάπτυξη εφαρμογών GenAI, όπως: 
- Εγγενής κλήση συναρτήσεων — η δυνατότητα κλήσης εξωτερικών εργαλείων και συναρτήσεων εκτός της ροής εργασιών του LLM
- Καλύτερη απόδοση RAG — χάρη στο μεγαλύτερο παράθυρο συμφραζομένων 
- Δημιουργία συνθετικών δεδομένων — η δυνατότητα δημιουργίας αποτελεσματικών δεδομένων για εργασίες όπως η λεπτομερής ρύθμιση 

### Εγγενής κλήση συναρτήσεων 

Το Llama 3.1 έχει υποβληθεί σε λεπτομερή ρύθμιση ώστε να είναι πιο αποτελεσματικό στην κλήση συναρτήσεων ή εργαλείων. Διαθέτει επίσης δύο ενσωματωμένα εργαλεία, τα οποία το μοντέλο μπορεί να αναγνωρίσει ως απαραίτητα με βάση την προτροπή του χρήστη. Αυτά τα εργαλεία είναι: 

- **Brave Search** - Μπορεί να χρησιμοποιηθεί για τη λήψη ενημερωμένων πληροφοριών, όπως ο καιρός, μέσω αναζήτησης στον ιστό 
- **Wolfram Alpha** - Μπορεί να χρησιμοποιηθεί για πιο σύνθετους μαθηματικούς υπολογισμούς, ώστε να μην χρειάζεται να γράψετε δικές σας συναρτήσεις. 

Μπορείτε επίσης να δημιουργήσετε τα δικά σας προσαρμοσμένα εργαλεία που μπορεί να καλέσει το LLM. 

Στο παρακάτω παράδειγμα κώδικα: 

- Ορίζουμε τα διαθέσιμα εργαλεία (brave_search, wolfram_alpha) στην προτροπή συστήματος. 
- Στέλνουμε μια προτροπή χρήστη που ρωτά για τον καιρό σε μια συγκεκριμένη πόλη. 
- Το LLM θα απαντήσει με κλήση του εργαλείου Brave Search, η οποία θα μοιάζει ως εξής `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Σημείωση: Αυτό το παράδειγμα πραγματοποιεί μόνο την κλήση του εργαλείου. Αν θέλετε να λάβετε τα αποτελέσματα, θα πρέπει να δημιουργήσετε έναν δωρεάν λογαριασμό στη σελίδα του Brave API και να ορίσετε τη συνάρτηση.

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2 

Παρότι είναι LLM, ένας περιορισμός του Llama 3.1 είναι η έλλειψη πολυτροπικότητας. Δηλαδή, η αδυναμία χρήσης διαφορετικών τύπων εισόδου, όπως εικόνες στις προτροπές, και παροχής απαντήσεων. Αυτή η δυνατότητα είναι ένα από τα κύρια χαρακτηριστικά του Llama 3.2. Στα χαρακτηριστικά αυτά περιλαμβάνονται επίσης: 

- Πολυτροπικότητα — δυνατότητα αξιολόγησης τόσο προτροπών κειμένου όσο και εικόνας 
- Παραλλαγές μικρού έως μεσαίου μεγέθους (11B και 90B) — αυτό παρέχει ευέλικτες επιλογές ανάπτυξης, 
- Παραλλαγές μόνο κειμένου (1B και 3B) — αυτό επιτρέπει την ανάπτυξη του μοντέλου σε συσκευές άκρου / και κινητές συσκευές, προσφέροντας χαμηλή καθυστέρηση 

Η υποστήριξη πολυτροπικότητας αποτελεί σημαντικό βήμα στον κόσμο των μοντέλων ανοικτού κώδικα. Το παρακάτω παράδειγμα κώδικα λαμβάνει μια εικόνα και μια προτροπή κειμένου για να αναλύσει την εικόνα. Επειδή το Llama 3.2 90B Vision Instruct έχει αποσυρθεί, το παράδειγμα χρησιμοποιεί το `Llama-4-Scout-17B-16E-Instruct`, μια εναλλακτική λύση με εγγενή πολυτροπικότητα που είναι επί του παρόντος διαθέσιμη. 


### Υποστήριξη πολυτροπικότητας (Η έννοια του Llama 3.2· το παράδειγμα χρησιμοποιεί `Llama-4-Scout-17B-16E-Instruct`)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## Η μάθηση δεν σταματά εδώ· συνεχίστε το ταξίδι

Αφού ολοκληρώσετε αυτό το μάθημα, δείτε τη συλλογή μας [εκμάθησης Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) για να συνεχίσετε να διευρύνετε τις γνώσεις σας στη Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->