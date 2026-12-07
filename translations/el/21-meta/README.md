# Κατασκευή με τα Μοντέλα της Οικογένειας Meta

## Εισαγωγή

Αυτό το μάθημα θα καλύψει:

- Εξερευνώντας τα δύο κύρια μοντέλα της οικογένειας Meta — τα Llama 3.1 και Llama 3.2 — καθώς και τις διαθέσιμες προς το παρόν εναλλακτικές που χρησιμοποιούνται στα δείγματα κώδικα (Llama 3.3 και Llama 4) 
- Κατανοώντας τις περιπτώσεις χρήσης και τα σενάρια για κάθε μοντέλο 
- Δείγμα κώδικα που παρουσιάζει τα μοναδικά χαρακτηριστικά κάθε μοντέλου 


## Η Οικογένεια Μοντέλων Meta

Σε αυτό το μάθημα, θα εξερευνήσουμε 2 μοντέλα από την οικογένεια Meta ή το «Κοπάδι Llama» - τα Llama 3.1 και Llama 3.2. Τα εκτελέσιμα παραδείγματα κώδικα χρησιμοποιούν τα Llama 3.3 και Llama 4, τα οποία είναι προς το παρόν διαθέσιμες εναλλακτικές επιλογές στον κατάλογο μοντέλων του Microsoft Foundry.

Αυτά τα μοντέλα διατίθενται σε διάφορες παραλλαγές και είναι διαθέσιμα στον [Κατάλογο Μοντέλων Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Σημείωση:** Το GitHub Models αποσύρθηκε στα τέλη Ιουλίου 2026. Δείτε περισσότερες λεπτομέρειες σχετικά με τη χρήση των [Μοντέλων Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) για τη δημιουργία πρωτοτύπων με μοντέλα τεχνητής νοημοσύνης.

> **Σημείωση:** Οι συγκεκριμένες εκδόσεις μοντέλων για τις οποίες γράφτηκε αρχικά αυτό το μάθημα (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) έχουν έκτοτε αποσυρθεί από τον κατάλογο Microsoft Foundry Models. Τα παραδείγματα κώδικα παρακάτω χρησιμοποιούν τα `Llama-3.3-70B-Instruct` και `Llama-4-Scout-17B-16E-Instruct` ως διαθέσιμες σήμερα εναλλακτικές λύσεις στον κατάλογο Microsoft Foundry Models, επομένως εξακολουθούν να λειτουργούν σήμερα.

Παραλλαγές μοντέλων (όπως καλύφθηκαν αρχικά σε αυτό το μάθημα): 
- Llama 3.1 - 70B Instruct (αποσύρθηκε) 
- Llama 3.1 - 405B Instruct (αποσύρθηκε) 
- Llama 3.2 - 11B Vision Instruct (αποσύρθηκε) 
- Llama 3.2 - 90B Vision Instruct (αποσύρθηκε) 

Εναλλακτικές που είναι επί του παρόντος διαθέσιμες και χρησιμοποιούνται στα παραδείγματα κώδικα: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Σημείωση: Οι παραλλαγές του Llama 3 που συζητήθηκαν παραπάνω διατηρούνται για ιστορικό πλαίσιο και δεν είναι πλέον διαθέσιμες στο Microsoft Foundry Models.*

## Llama 3.1

Με 405 δισεκατομμύρια παραμέτρους, το Llama 3.1 ανήκει στην κατηγορία των ανοικτών μοντέλων μεγάλων γλωσσών (LLM).

Το μοντέλο είναι μια αναβάθμιση της προηγούμενης έκδοσης Llama 3 παρέχοντας:

- Μεγαλύτερο παράθυρο συμφραζομένων - 128k tokens έναντι 8k tokens
- Μεγαλύτερο μέγιστο αριθμό tokens εξόδου - 4096 έναντι 2048
- Καλύτερη υποστήριξη πολυγλωσσίας - λόγω αύξησης των tokens εκπαίδευσης

Αυτά επιτρέπουν στο Llama 3.1 να χειρίζεται πιο σύνθετες περιπτώσεις χρήσης κατά την ανάπτυξη εφαρμογών Generative AI, όπως:
- Native Function Calling - η δυνατότητα κλήσης εξωτερικών εργαλείων και συναρτήσεων εκτός της ροής LLM
- Καλύτερη απόδοση RAG - λόγω του μεγαλύτερου παραθύρου συμφραζομένων
- Παραγωγή συνθετικών δεδομένων - η δυνατότητα δημιουργίας αποτελεσματικών δεδομένων για εργασίες όπως το fine-tuning

### Native Function Calling

Το Llama 3.1 έχει βελτιωθεί για να είναι πιο αποτελεσματικό στην κλήση συναρτήσεων ή εργαλείων. Διαθέτει επίσης δύο ενσωματωμένα εργαλεία που το μοντέλο μπορεί να αναγνωρίσει ότι πρέπει να χρησιμοποιήσει βάσει της εντολής από τον χρήστη. Αυτά τα εργαλεία είναι:

- **Brave Search** - Μπορεί να χρησιμοποιηθεί για την αναζήτηση ενημερωμένων πληροφοριών όπως ο καιρός μέσω αναζήτησης στο διαδίκτυο
- **Wolfram Alpha** - Μπορεί να χρησιμοποιηθεί για πιο σύνθετους μαθηματικούς υπολογισμούς ώστε να μην χρειάζεται να γράφετε τις δικές σας συναρτήσεις.

Μπορείτε επίσης να δημιουργήσετε δικά σας προσαρμοσμένα εργαλεία που το LLM μπορεί να καλέσει.

Στο παράδειγμα κώδικα παρακάτω:

- Ορίζουμε τα διαθέσιμα εργαλεία (brave_search, wolfram_alpha) στο σύστημα προτροπής.
- Στέλνουμε μια προτροπή χρήστη που ρωτά για τον καιρό σε μια συγκεκριμένη πόλη.
- Το LLM θα απαντήσει με μια κλήση εργαλείου προς το Brave Search tool που θα μοιάζει ως εξής `<|python_tag|>brave_search.call(query="Stockholm weather")`

*Σημείωση: Αυτό το παράδειγμα κάνει μόνο την κλήση του εργαλείου, αν θέλετε να λάβετε τα αποτελέσματα, θα χρειαστεί να δημιουργήσετε δωρεάν λογαριασμό στη σελίδα Brave API και να ορίσετε τη συνάρτηση η ίδια.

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

Παρά το ότι είναι LLM, ένας περιορισμός του Llama 3.1 είναι η έλλειψη πολυτροπικότητας. Δηλαδή, η αδυναμία χρήσης διαφορετικών τύπων εισόδου όπως εικόνες ως προτροπές και παροχή απαντήσεων. Αυτή η δυνατότητα είναι ένα από τα κύρια χαρακτηριστικά του Llama 3.2. Αυτά τα χαρακτηριστικά περιλαμβάνουν επίσης:

- Πολυτροπικότητα - η ικανότητα αξιολόγησης τόσο κειμένων όσο και εικόνων ως προτροπών
- Παραλλαγές μικρού έως μεσαίου μεγέθους (11B και 90B) - παρέχει ευέλικτες επιλογές ανάπτυξης,
- Παραλλαγές μόνο κειμένου (1B και 3B) - επιτρέπει την ανάπτυξη του μοντέλου σε edge / κινητές συσκευές και παρέχει χαμηλή καθυστέρηση

Η πολυτροπική υποστήριξη αποτελεί ένα σημαντικό βήμα στον κόσμο των μοντέλων ανοικτού κώδικα. Το παρακάτω παράδειγμα κώδικα χρησιμοποιεί τόσο μια εικόνα όσο και μια προτροπή κειμένου για να λάβει μια ανάλυση της εικόνας. Επειδή το Llama 3.2 90B Vision Instruct έχει αποσυρθεί, το παράδειγμα χρησιμοποιεί το `Llama-4-Scout-17B-16E-Instruct`, μια διαθέσιμη αυτήν τη στιγμή εγγενώς πολυτροπική εναλλακτική. 


### Πολυτροπική Υποστήριξη (έννοια του Llama 3.2· το παράδειγμα χρησιμοποιεί `Llama-4-Scout-17B-16E-Instruct`)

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

## Η μάθηση δεν σταματά εδώ, συνεχίστε το ταξίδι

Αφού ολοκληρώσετε αυτό το μάθημα, ρίξτε μια ματιά στη [Συλλογή Εκμάθησης Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) για να συνεχίσετε να ανεβάζετε το επίπεδο γνώσεών σας στα Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->