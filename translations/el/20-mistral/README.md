# Δημιουργία με τα Μοντέλα Mistral 

## Εισαγωγή 

Αυτό το μάθημα θα καλύψει: 
- Εξερεύνηση των διαφορετικών Μοντέλων Mistral 
- Κατανόηση των περιπτώσεων χρήσης και των σεναρίων για κάθε μοντέλο 
- Εξερεύνηση παραδειγμάτων κώδικα που δείχνουν τα μοναδικά χαρακτηριστικά κάθε μοντέλου. 

## Τα Μοντέλα Mistral 

Σε αυτό το μάθημα, θα εξερευνήσουμε 3 διαφορετικά μοντέλα Mistral: 
**Mistral Large**, **Mistral Small** και **Mistral Nemo**. 

Τα Mistral Large και Mistral Small είναι διαθέσιμα στο [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) και χρεώνονται με βάση τη χρήση στη συνδρομή σας Azure. Το Mistral NeMo δεν προσφέρεται πλέον στο Foundry, επομένως αυτό το μάθημα χρησιμοποιεί μόνο τον tokenizer του, ο οποίος εκτελείται τοπικά χωρίς κλήση API.

> **Σημείωση:** Το GitHub Models αποσύρθηκε στα τέλη Ιουλίου 2026, επομένως αυτό το μάθημα χρησιμοποιεί το Microsoft Foundry Models. Περισσότερες λεπτομέρειες σχετικά με τη χρήση των [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) για τη δημιουργία πρωτοτύπων με μοντέλα AI. 


## Mistral Large 3
Το Mistral Large 3 είναι αυτή τη στιγμή το κορυφαίο μοντέλο της Mistral και έχει σχεδιαστεί για εταιρική χρήση. Στο Microsoft Foundry είναι διαθέσιμο με το αναγνωριστικό μοντέλου `Mistral-Large-3`.

> **Σημείωση:** Οι προηγούμενες εκδόσεις αυτού του μαθήματος χρησιμοποιούσαν το Mistral Large 2 (`Mistral-large-2407`). Αυτό το μοντέλο και ο διάδοχός του `Mistral-large-2411` έχουν αποσυρθεί από το Microsoft Foundry, επομένως τα δείγματα χρησιμοποιούν πλέον το Mistral Large 3.

Σε σύγκριση με προηγούμενες εκδόσεις του Mistral Large, το μοντέλο προσφέρει
-  Μεγαλύτερο παράθυρο συμφραζομένων - έως 256k tokens
-  Ανοικτά βάρη υπό την Άδεια Apache 2.0, με χρήση αρχιτεκτονικής αραιού μείγματος ειδικών (MoE)
-  Ισχυρές πολυγλωσσικές επιδόσεις - οι γλώσσες περιλαμβάνουν: Αγγλικά, Γαλλικά, Γερμανικά, Ισπανικά, Ιταλικά, Πορτογαλικά, Ολλανδικά, Ρωσικά, Κινεζικά, Ιαπωνικά, Κορεατικά, Αραβικά και Χίντι.

Με αυτά τα χαρακτηριστικά, το Mistral Large ξεχωρίζει σε 
- *Ανακτηση Βοηθημένη Δημιουργία (RAG)* - λόγω του μεγαλύτερου παραθύρου συμφραζομένων
- *Κλήση Λειτουργιών* - αυτό το μοντέλο διαθέτει εγγενή κλήση λειτουργιών που επιτρέπει την ενσωμάτωση με εξωτερικά εργαλεία και APIs. Αυτές οι κλήσεις μπορούν να γίνουν είτε παράλληλα είτε μία μετά την άλλη σε σειριακή σειρά. 
- *Δημιουργία Κώδικα* - το μοντέλο αυτό διαπρέπει στη δημιουργία Python, Java, TypeScript και C++. 

### Παράδειγμα RAG με χρήση του Mistral Large 3 

Σε αυτό το παράδειγμα, χρησιμοποιούμε το Mistral Large 3 για να εφαρμόσουμε ένα μοτίβο RAG σε ένα κείμενο. Η ερώτηση είναι γραμμένη στα κορεατικά και αφορά τις δραστηριότητες του συγγραφέα πριν από το πανεπιστήμιο. 

Χρησιμοποιεί το μοντέλο Cohere Embed v4 (`embed-v-4-0`) για να δημιουργήσει διανυσματικές ενσωματώσεις του εγγράφου κειμένου καθώς και της ερώτησης. Για αυτό το δείγμα, χρησιμοποιεί το πακέτο Python faiss ως αποθήκη διανυσμάτων. 

Τα δείγματα καλούν τα Microsoft Foundry Models χρησιμοποιώντας το `openai` πακέτο Python (`pip install openai`) μέσω του συμβατού με το OpenAI `/openai/v1/` τελικού σημείου του πόρου Foundry. 

Το prompt που αποστέλλεται στο μοντέλο Mistral περιλαμβάνει και τις ερωτήσεις και τα ανακτηθέντα τμήματα που είναι παρόμοια με την ερώτηση. Το μοντέλο παρέχει στη συνέχεια μια απάντηση σε φυσική γλώσσα. 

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

embed_model_name = "embed-v-4-0" # Cohere Embed v4

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings)


d = text_embeddings.shape[1]
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding)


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
Το Mistral Small είναι ένα ακόμη μοντέλο στην οικογένεια Mistral κάτω από την κατηγορία premier/enterprise. Όπως υποδηλώνει το όνομα, αυτό το μοντέλο είναι ένα Μικρό Μοντέλο Γλώσσας (SLM). Τα πλεονεκτήματα της χρήσης του Mistral Small είναι ότι είναι: 
- Εξοικονόμηση κόστους σε σύγκριση με τα Mistral LLMs όπως το Mistral Large και NeMo - μείωση τιμής κατά 80%
- Χαμηλή καθυστέρηση - ταχύτερη απόκριση σε σύγκριση με τα LLMs της Mistral
- Ευέλικτο - μπορεί να αναπτυχθεί σε διαφορετικά περιβάλλοντα με λιγότερους περιορισμούς στους απαιτούμενους πόρους. 


Το Mistral Small είναι ιδανικό για: 
- Εργασίες βασισμένες σε κείμενο όπως περίληψη, ανάλυση συναισθήματος και μετάφραση. 
- Εφαρμογές όπου γίνονται συχνά αιτήματα λόγω της οικονομικής αποδοτικότητας 
- Κωδικοποιητικές εργασίες με χαμηλή καθυστέρηση όπως αναθεώρηση και προτάσεις κώδικα 

> **Σημείωση:** Το αρχικό μοντέλο `Mistral-small` έχει αποσυρθεί από το Microsoft Foundry. Τα δείγματα χρησιμοποιούν το `mistral-small-2503` (Mistral Small 3.1). Τα μοντέλα αποσύρονται με την πάροδο του χρόνου, επομένως ελέγξτε το [χρονοδιάγραμμα απόσυρσης μοντέλων του Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) και χρησιμοποιήστε το νεότερο διαθέσιμο Mistral Small στον κατάλογό σας στο Foundry, αν αυτό έχει αποσυρθεί.

## Σύγκριση Mistral Small και Mistral Large 

Για να δείτε τις διαφορές στην καθυστέρηση μεταξύ Mistral Small και Large, εκτελέστε τα παρακάτω κελιά. 

Θα πρέπει να δείτε μια διαφορά στους χρόνους απόκρισης μεταξύ 3-5 δευτερολέπτων. Επίσης προσέξτε τα μήκη και το στυλ των απαντήσεων στο ίδιο prompt.  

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

Το Mistral NeMo είναι ένα ανοιχτό μοντέλο που κυκλοφορεί υπό την Άδεια Apache 2.0. 

Θεωρείται αναβάθμιση του προηγούμενου ανοιχτού LLM της Mistral, Mistral 7B. 

Μερικά άλλα χαρακτηριστικά του μοντέλου NeMo είναι: 

- *Πιο αποδοτική τοκενποίηση:* Αυτό το μοντέλο χρησιμοποιεί τον tokenizer Tekken αντί του πιο κοινά χρησιμοποιούμενου tiktoken. Αυτό επιτρέπει καλύτερη απόδοση σε περισσότερες γλώσσες και κώδικα. 

- *Λεπτομερής εκπαίδευση:* Το βασικό μοντέλο είναι διαθέσιμο για λεπτομερή εκπαίδευση. Αυτό επιτρέπει μεγαλύτερη ευελιξία για περιπτώσεις χρήσης όπου απαιτείται λεπτομερής εκπαίδευση. 

- *Εγγενής Κλήση Λειτουργιών* - Όπως το Mistral Large, αυτό το μοντέλο έχει εκπαιδευτεί στην κλήση λειτουργιών. Αυτό το καθιστά μοναδικό καθώς είναι από τα πρώτα ανοιχτά μοντέλα που το κάνουν. 


### Σύγκριση Tokenizers 

Σε αυτό το δείγμα, θα δούμε πώς το Mistral NeMo διαχειρίζεται την τοκενποίηση σε σύγκριση με το Mistral Large. 

Και τα δύο δείγματα χρησιμοποιούν την ίδια προτροπή. Το Mistral NeMo εισήγαγε τον tokenizer Tekken, ο οποίος χρειάζεται λιγότερα tokens από τον παλαιότερο tokenizer SentencePiece που χρησιμοποιούσαν οι προηγούμενες εκδόσεις του Mistral Large. Το Mistral Large 3 χρησιμοποιεί πλέον και αυτό το Tekken, επομένως θα πρέπει να δείτε και τα δύο δείγματα να επιστρέφουν τον ίδιο αριθμό tokens. 

> **Σημείωση:** Το Mistral NeMo δεν διατίθεται πλέον στον κατάλογο μοντέλων του Microsoft Foundry. Τα παρακάτω δείγματα tokenizer εκτελούνται τοπικά με το πακέτο `mistral-common`, το οποίο κατεβάζει το αρχείο tokenizer κάθε μοντέλου από το Hugging Face, επομένως δεν χρειάζονται ανάπτυξη μοντέλου ή κλειδί API.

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

## Η μάθηση δεν σταματά εδώ, συνεχίστε το ταξίδι

Αφού ολοκληρώσετε αυτό το μάθημα, δείτε τη [Συλλογή Μάθησης για Γενετική Τεχνητή Νοημοσύνη](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) για να συνεχίσετε να βελτιώνετε τις γνώσεις σας στην Γενετική Τεχνητή Νοημοσύνη!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->