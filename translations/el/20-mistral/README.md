# Δημιουργία με μοντέλα Mistral 

## Εισαγωγή 

Σε αυτό το μάθημα θα καλύψουμε: 
- Εξερεύνηση των διαφορετικών μοντέλων Mistral 
- Κατανόηση των περιπτώσεων χρήσης και των σεναρίων για κάθε μοντέλο 
- Εξερεύνηση παραδειγμάτων κώδικα που παρουσιάζουν τα μοναδικά χαρακτηριστικά κάθε μοντέλου. 

## Τα μοντέλα Mistral 

Σε αυτό το μάθημα, θα εξερευνήσουμε 3 διαφορετικά μοντέλα Mistral: 
**Mistral Large**, **Mistral Small** και **Mistral Nemo**. 

Οι παρακάτω ασκήσεις φιλοξενούμενων μοντέλων Mistral χρειάζονται ενημέρωση κύκλου ζωής προτού μπορέσουν να χρησιμοποιηθούν κατά τη διάρκεια του εξαμηνιαίου παραθύρου αξιολόγησης. Όπως διαπιστώθηκε στις **11 Δεκεμβρίου 2026**, `Mistral-Large-3` βρίσκεται σε προεπισκόπηση χωρίς δημοσιευμένη ημερομηνία απόσυρσης, ενώ το `mistral-small-2503` έχει ήδη αποσυρθεί και η απόσυρσή του ολοκληρώνεται στις **15 Φεβρουαρίου 2027**. Δείτε την [αξιολόγηση κύκλου ζωής παρόχου](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) πριν από την ανάπτυξη.

Οι επιλογές μοντέλου δημιουργίας παραμένουν αμετάβλητες μέχρι να επαληθευτεί ένας συμβατός αντικαταστάτης της Mistral. Η προτεινόμενη αντικατάσταση Small, `mistralai-mistral-small-4-119b-2603`, χρησιμοποιεί διαχειριζόμενους υπολογιστικούς πόρους. Ο [οδηγός διαχειριζόμενων υπολογιστικών πόρων](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) τεκμηριώνει το ίδιο `/openai/v1/` σχήμα αιτήματος, αλλά τα αιτήματα πρέπει να χρησιμοποιούν ένα **όνομα ανάπτυξης**, και όχι το αναγνωριστικό μοντέλου του καταλόγου. Το κοινό αυτό σχήμα API δεν επιβεβαιώνει τη συμπεριφορά δειγματοληψίας ή την υποστήριξη του συγκεκριμένου μοντέλου έως τις **11 Ιουνίου 2027**.

Για να μπορέσει να εκτελεστεί η φιλοξενούμενη άσκηση, ένας συντηρητής πρέπει να διαθέτει εγκεκριμένη έκδοση μοντέλου Mistral/και πρότυπο χρόνου εκτέλεσης, ποσόστωση επιταχυντών για διαχειριζόμενους υπολογιστικούς πόρους, προϋπολογισμό συμπερασματολογίας και στοιχεία κύκλου ζωής για αυτήν τη διαδρομή φιλοξενίας. Η χρέωση για διαχειριζόμενους υπολογιστικούς πόρους αφορά τους εκχωρημένους επιταχυντές, ενώ οι ευθύνες φιλτραρίσματος περιεχομένου διαφέρουν από εκείνες της τρέχουσας φιλοξενούμενης προσφοράς· μην τους διαθέσετε απλώς και μόνο για να λειτουργήσει το παλιό όνομα μοντέλου. `mistral-large-4-latest` βρίσκεται επίσης σε προεπισκόπηση σύμφωνα με το χρονοδιάγραμμα που ελέγχθηκε, επομένως δεν αποτελεί τεκμηριωμένη εναλλακτική για έξι μήνες. Οι τοπικές ασκήσεις του tokenizer NeMo/Large είναι ξεχωριστές: η απόσυρση μιας φιλοξενούμενης προσφοράς δεν συνεπάγεται την απόσυρση των ληφθέντων αρχείων tokenizer.

Ο κατάλογος του Foundry Local περιλαμβάνει το `mistral-nemo-12b-instruct`. Στις 11 Δεκεμβρίου 2026,
κατεβάσαμε την παραλλαγή CPU, `mistral-nemo-12b-instruct-generic-cpu:1` (περίπου
7 GB), και τη δοκιμάσαμε με το Foundry Local CLI 0.14.0 και το πακέτο χρόνου εκτέλεσης 2.4.1. Απάντησε σε μια σύντομη προτροπή και μετέφρασε μια φράση στα ισπανικά. Ένα αίτημα που
έδωσε στο μοντέλο ένα εργαλείο συνάρτησης απέτυχε με σφάλμα διακομιστή, οπότε μην βασίζεστε
στην τοπική κλήση εργαλείων με αυτήν την παραλλαγή σε εκείνη την έκδοση. Αυτοί οι σύντομοι έλεγχοι δεν
επαληθεύουν τη σύγκριση Large
και Small/ή την ολοκληρωμένη άσκηση ανάκτησης. Ο
[πίνακας τοπικής συμβατότητας](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
διαχωρίζει αυτούς τους περιορισμούς δυνατοτήτων και κύκλου ζωής.

> **Σημείωση:** Το GitHub Models αποσύρθηκε στα τέλη Ιουλίου 2026, οπότε αυτό το μάθημα χρησιμοποιεί το Microsoft Foundry Models. Περισσότερες λεπτομέρειες για τη χρήση του [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) για τη δημιουργία πρωτοτύπων με μοντέλα AI. 


## Mistral Large 3
Το Mistral Large 3 είναι προς το παρόν το κορυφαίο μοντέλο της Mistral και έχει σχεδιαστεί για επιχειρηματική χρήση. Στο Microsoft Foundry διατίθεται με το αναγνωριστικό μοντέλου `Mistral-Large-3`.

> **Σημείωση:** Παλαιότερες εκδόσεις αυτού του μαθήματος χρησιμοποιούσαν το Mistral Large 2 (`Mistral-large-2407`). Αυτό το μοντέλο και ο διάδοχός του `Mistral-large-2411` έχουν αποσυρθεί από το Microsoft Foundry, επομένως τα δείγματα χρησιμοποιούν πλέον το Mistral Large 3.

Σε σύγκριση με παλαιότερες εκδόσεις του Mistral Large, το μοντέλο προσφέρει
-  Μεγαλύτερο παράθυρο περιβάλλοντος — έως 256k tokens
-  Ανοιχτά βάρη υπό την άδεια Apache 2.0, με χρήση αραιού μείγματος ειδικών (MoE) αρχιτεκτονικής
-  Ισχυρές πολυγλωσσικές επιδόσεις — οι γλώσσες περιλαμβάνουν: Αγγλικά, Γαλλικά, Γερμανικά, Ισπανικά, Ιταλικά, Πορτογαλικά, Ολλανδικά, Ρωσικά, Κινεζικά, Ιαπωνικά, Κορεατικά, Αραβικά και Χίντι.

Με αυτά τα χαρακτηριστικά, το Mistral Large διαπρέπει σε 
- *παραγωγή με επαυξημένη ανάκτηση (RAG)* — χάρη στο μεγαλύτερο παράθυρο περιβάλλοντος
- *Κλήση συναρτήσεων* — αυτό το μοντέλο υποστηρίζει εγγενώς την κλήση συναρτήσεων, επιτρέποντας την ενσωμάτωση εξωτερικών εργαλείων και API. Αυτές οι κλήσεις μπορούν να γίνουν παράλληλα ή διαδοχικά, η μία μετά την άλλη. 
- *Δημιουργία κώδικα* — αυτό το μοντέλο διαπρέπει στη δημιουργία κώδικα Python, Java, TypeScript και C++. 

### Παράδειγμα RAG με χρήση του Mistral Large 3 

Σε αυτό το παράδειγμα, χρησιμοποιούμε το Mistral Large 3 για να εφαρμόσουμε ένα μοτίβο RAG σε ένα έγγραφο κειμένου. Η ερώτηση είναι γραμμένη στα Κορεατικά και αφορά τις δραστηριότητες του συγγραφέα πριν από το πανεπιστήμιο. 

Χρησιμοποιεί την `text-embedding-3-small` (έκδοση Azure `1`) για τη δημιουργία ενσωματώσεων τόσο για το έγγραφο όσο και για την ερώτηση. Μια **ενσωμάτωση** είναι μια λίστα αριθμών που αναπαριστά το νόημα του κειμένου· το FAISS αναζητά σε αυτές τις λίστες παρόμοια αποσπάσματα. Αυτό αντικαθιστά την `embed-v-4-0` προσφορά Cohere που αποσύρεται **την 1η Ιουνίου 2027**, χωρίς να αλλάζει η άσκηση δημιουργίας με Mistral.

Αναπτύξτε το μοντέλο ενσωμάτωσης στον ίδιο πόρο Foundry και ορίστε το `AZURE_INFERENCE_EMBEDDINGS_MODEL` στο όνομα της ανάπτυξής του. Εκτελέστε ξανά ολόκληρο το κελί ανάκτησης για να δημιουργήσετε εκ νέου **όλα τα** διανύσματα εγγράφου και ερωτήματος και να αναδημιουργήσετε το ευρετήριο. Ακόμη κι όταν δύο μοντέλα παράγουν τον ίδιο αριθμό τιμών, τα διανύσματά τους δεν είναι εναλλάξιμα. Αυτή η αλλαγή ενσωμάτωσης δεν επιλύει το εμπόδιο κύκλου ζωής της δημιουργίας με Mistral.

Τα δείγματα καλούν το Microsoft Foundry Models με το `openai` πακέτο Python (`pip install openai`) μέσω του συμβατού με OpenAI `/openai/v1/` τελικού σημείου του πόρου Foundry. 

Η προτροπή που αποστέλλεται στο μοντέλο Mistral περιλαμβάνει τόσο τις ερωτήσεις όσο και τα ανακτημένα τμήματα που είναι παρόμοια με την ερώτηση. Στη συνέχεια, το μοντέλο παρέχει μια απάντηση σε φυσική γλώσσα. 

```python 
pip install faiss-cpu
```

```python 
import requests
import numpy as np
import faiss
import os

from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# The openai SDK uses the Foundry resource's OpenAI-compatible /openai/v1/ route.
# This works whether your endpoint is the resource URL, ends in /models, or is a project endpoint.
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
from urllib.parse import urlsplit

parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = requests.get('https://raw.githubusercontent.com/run-llama/llama_index/main/docs/examples/data/paul_graham/paul_graham_essay.txt')
text = response.text

chunk_size = 2048
chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
len(chunks)

# Deploy text-embedding-3-small version 1; use it for both documents and queries.
embed_model_name = os.environ.get("AZURE_INFERENCE_EMBEDDINGS_MODEL", "text-embedding-3-small")

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings, dtype=np.float32)


d = text_embeddings.shape[1]
# Rebuild from these new document vectors; do not reuse an index from another model.
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding, dtype=np.float32)


D, I = index.search(question_embeddings.reshape(1, -1), k=2) # distance, index
retrieved_chunks = [chunks[i] for i in I.tolist()[0]]

prompt = f"""
Context information is below.
---------------------
{retrieved_chunks}
---------------------
Given the context information and not prior knowledge, answer the query.
Query: {question}
Answer:
"""


chat_response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(chat_response.choices[0].message.content)
```

## Mistral Small 
Το Mistral Small είναι ένα ακόμη μοντέλο της οικογένειας Mistral στην κορυφαία κατηγορία/επιχειρηματικών μοντέλων. Όπως υποδηλώνει το όνομά του, είναι ένα μικρό γλωσσικό μοντέλο (SLM). Τα πλεονεκτήματα της χρήσης του Mistral Small είναι τα εξής: 
- Εξοικονόμηση κόστους σε σύγκριση με τα LLM της Mistral, όπως τα Mistral Large και NeMo — 80% χαμηλότερη τιμή
- Χαμηλή καθυστέρηση — ταχύτερη απόκριση σε σύγκριση με τα LLM της Mistral
- Ευελιξία — μπορεί να αναπτυχθεί σε διαφορετικά περιβάλλοντα, με λιγότερους περιορισμούς στους απαιτούμενους πόρους. 


Το Mistral Small είναι ιδανικό για: 
- Εργασίες κειμένου, όπως σύνοψη, ανάλυση συναισθήματος και μετάφραση. 
- Εφαρμογές με συχνά αιτήματα, χάρη στην οικονομική του αποδοτικότητα 
- Εργασίες κώδικα χαμηλής καθυστέρησης, όπως έλεγχος και προτάσεις κώδικα 

> **Εμπόδιο κύκλου ζωής:** `mistral-small-2503` αποσύρθηκε στις **9 Οκτωβρίου 2026** και η απόσυρσή του ολοκληρώνεται στις **15 Φεβρουαρίου 2027**. Μην ξεκινήσετε νέα ανάπτυξη για αυτήν την άσκηση. Ελέγξτε το [χρονοδιάγραμμα απόσυρσης μοντέλων του Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)· ένας αντικαταστάτης πρέπει να διατηρεί τον στόχο της σύγκρισης με Mistral και να διαθέτει επαληθευμένο συμβόλαιο API.

## Σύγκριση Mistral Small και Mistral Large 

Για να δείτε τις διαφορές στην καθυστέρηση μεταξύ Mistral Small και Large, εκτελέστε τα παρακάτω κελιά. 

Θα πρέπει να παρατηρήσετε διαφορά στους χρόνους απόκρισης της τάξης των 3–5 δευτερολέπτων. Παρατηρήστε επίσης τα μήκη και το ύφος των απαντήσεων με την ίδια προτροπή.  

```python 

import os 
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "mistral-small-2503"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

```python 

import os
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

## Mistral NeMo

Το Mistral NeMo είναι ένα ανοιχτό μοντέλο που κυκλοφόρησε υπό την άδεια Apache 2.0. 

Θεωρείται αναβάθμιση του παλαιότερου μοντέλου ανοιχτού κώδικα LLM της Mistral, του Mistral 7B. 

Μερικά ακόμη χαρακτηριστικά του μοντέλου NeMo είναι: 

- *Αποδοτικότερη δημιουργία tokens:* Αυτό το μοντέλο χρησιμοποιεί τον tokenizer Tekken αντί για τον πιο διαδεδομένο tiktoken. Αυτό προσφέρει καλύτερες επιδόσεις σε περισσότερες γλώσσες και στον κώδικα. 

- *Βελτιστοποίηση μέσω προσαρμογής:* Το βασικό μοντέλο είναι διαθέσιμο για βελτιστοποίηση μέσω προσαρμογής. Αυτό προσφέρει μεγαλύτερη ευελιξία σε περιπτώσεις χρήσης όπου ενδέχεται να χρειάζεται προσαρμογή. 

- *Κλήση συναρτήσεων:* Η Mistral εκπαίδευσε το NeMo για κλήση συναρτήσεων, πράγμα που σημαίνει ότι το μοντέλο μπορεί να ζητήσει από τον κώδικά σας να εκτελέσει ένα εργαλείο. Και ο χρόνος εκτέλεσής σας πρέπει να υποστηρίζει κλήσεις εργαλείων. Σε αυτήν την αξιολόγηση, το Foundry Local απέρριψε ένα αίτημα εργαλείου συνάρτησης για την παραλλαγή CPU του NeMo, οπότε δοκιμάστε πρώτα τη δική σας διαμόρφωση.


### Σύγκριση tokenizers 

Σε αυτό το δείγμα, θα εξετάσουμε πώς το Mistral NeMo χειρίζεται την κωδικοποίηση σε tokens σε σύγκριση με το Mistral Large. 

Και τα δύο δείγματα χρησιμοποιούν την ίδια προτροπή. Το Mistral NeMo εισήγαγε τον tokenizer Tekken, ο οποίος χρειάζεται λιγότερα tokens από τον παλαιότερο tokenizer SentencePiece που χρησιμοποιούσαν προηγούμενες εκδόσεις του Mistral Large. Το Mistral Large 3 χρησιμοποιεί πλέον επίσης το Tekken, επομένως θα πρέπει και τα δύο δείγματα να επιστρέφουν τον ίδιο αριθμό tokens. 

> **Σημείωση:** Το Mistral NeMo δεν προσφέρεται πλέον στον κατάλογο μοντέλων του Microsoft Foundry. Τα παρακάτω δείγματα tokenizer εκτελούνται τοπικά με το `mistral-common` πακέτο, το οποίο κατεβάζει το αρχείο tokenizer κάθε μοντέλου από το Hugging Face, οπότε δεν χρειάζονται ανάπτυξη μοντέλου ή κλειδί API.

```bash
pip install "mistral-common[hf-hub]"
```

```python 
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Nemo-Instruct-2407"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

```python
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Large-3-675B-Instruct-2512"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

## Η μάθηση δεν σταματά εδώ· συνεχίστε το ταξίδι

Αφού ολοκληρώσετε αυτό το μάθημα, δείτε τη συλλογή μας [μάθησης Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) για να συνεχίσετε να εμπλουτίζετε τις γνώσεις σας γύρω από τη Generative AI!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->