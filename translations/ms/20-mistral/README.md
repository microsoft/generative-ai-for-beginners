# Membina dengan Model Mistral 

## Pengenalan 

Pelajaran ini akan merangkumi: 
- Meneroka pelbagai Model Mistral 
- Memahami kes penggunaan dan senario bagi setiap model 
- Meneroka sampel kod yang menunjukkan ciri unik setiap model. 

## Model Mistral 

Dalam pelajaran ini, kita akan meneroka 3 model Mistral yang berbeza: 
**Mistral Large**, **Mistral Small** dan **Mistral Nemo**. 

Mistral Large dan Mistral Small tersedia pada [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) dan dicaj mengikut penggunaan kepada langganan Azure anda. Mistral NeMo tidak lagi ditawarkan di Foundry, jadi pelajaran ini hanya menggunakan tokenizer-nya, yang berjalan secara setempat tanpa panggilan API.

> **Nota:** GitHub Models telah dihentikan pada penghujung Julai 2026, jadi pelajaran ini menggunakan Microsoft Foundry Models. Berikut ialah maklumat lanjut tentang penggunaan [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) untuk membuat prototaip dengan model AI. 


## Mistral Large 3
Mistral Large 3 kini merupakan model utama daripada Mistral dan direka untuk kegunaan perusahaan. Di Microsoft Foundry, model ini tersedia dengan ID model `Mistral-Large-3`.

> **Nota:** Versi terdahulu pelajaran ini menggunakan Mistral Large 2 (`Mistral-large-2407`). Model itu dan penggantinya `Mistral-large-2411` telah dihentikan daripada Microsoft Foundry, jadi sampel kini menggunakan Mistral Large 3.

Berbanding versi Mistral Large yang terdahulu, model ini menawarkan
-  Tetingkap Konteks Lebih Besar - sehingga 256k token
-  Weights terbuka di bawah Lesen Apache 2.0, menggunakan seni bina Mixture-of-Experts (MoE) jarang
-  Prestasi berbilang bahasa yang mantap - bahasa yang disertakan: Inggeris, Perancis, Jerman, Sepanyol, Itali, Portugis, Belanda, Rusia, Cina, Jepun, Korea, Arab dan Hindi.

Dengan ciri-ciri ini, Mistral Large cemerlang dalam 
- *Retrieval Augmented Generation (RAG)* - disebabkan tetingkap konteks yang lebih besar
- *Function Calling* - model ini mempunyai panggilan fungsi natif yang membolehkan integrasi dengan alat dan API luaran. Panggilan ini boleh dibuat secara serentak atau satu demi satu mengikut susunan berjujukan. 
- *Penjanaan Kod* - model ini cemerlang dalam penjanaan Python, Java, TypeScript dan C++. 

### Contoh RAG menggunakan Mistral Large 3 

Dalam contoh ini, kita menggunakan Mistral Large 3 untuk menjalankan corak RAG pada dokumen teks. Soalan ditulis dalam bahasa Korea dan bertanya tentang aktiviti penulis sebelum kolej. 

Contoh ini menggunakan model Cohere Embed v4 (`embed-v-4-0`) untuk mencipta embedding bagi dokumen teks serta soalan. Untuk sampel ini, ia menggunakan pakej Python faiss sebagai stor vektor. 

Sampel ini memanggil Microsoft Foundry Models dengan pakej Python `openai` (`pip install openai`) melalui titik akhir `/openai/v1/` yang serasi dengan OpenAI bagi sumber Foundry. 

Prom yang dihantar kepada model Mistral merangkumi soalan dan cebisan yang diperoleh semula yang serupa dengan soalan. Model kemudian memberikan respons dalam bahasa semula jadi. 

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
Mistral Small ialah satu lagi model dalam keluarga model Mistral di bawah kategori premier/perusahaan. Seperti yang ditunjukkan oleh namanya, model ini ialah Model Bahasa Kecil (SLM). Kelebihan menggunakan Mistral Small ialah: 
- Menjimatkan Kos berbanding LLM Mistral seperti Mistral Large dan NeMo - penurunan harga sebanyak 80%
- Kependaman rendah - respons lebih pantas berbanding LLM Mistral
- Fleksibel - boleh digunakan merentasi persekitaran yang berbeza dengan kurang sekatan pada sumber yang diperlukan. 


Mistral Small sesuai untuk: 
- Tugasan berasaskan teks seperti peringkasan, analisis sentimen dan terjemahan. 
- Aplikasi yang membuat permintaan dengan kerap kerana keberkesanan kosnya 
- Tugasan kod berkependaman rendah seperti semakan dan cadangan kod 

> **Nota:** Model `Mistral-small` yang asal telah dihentikan daripada Microsoft Foundry. Sampel ini menggunakan `mistral-small-2503` (Mistral Small 3.1). Model dihentikan dari semasa ke semasa, jadi semak [jadual pemberhentian model Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) dan gunakan Mistral Small terkini yang tersedia dalam katalog Foundry anda jika model ini telah dihentikan.

## Membandingkan Mistral Small dan Mistral Large 

Untuk menunjukkan perbezaan kependaman antara Mistral Small dan Large, jalankan sel di bawah. 

Anda sepatutnya melihat perbezaan masa respons antara 3-5 saat. Perhatikan juga panjang dan gaya respons bagi prom yang sama.  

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

Mistral NeMo ialah model terbuka yang dikeluarkan di bawah Lesen Apache 2.0. 

Model ini dianggap sebagai peningkatan kepada LLM sumber terbuka Mistral yang terdahulu, Mistral 7B. 

Beberapa ciri lain model NeMo ialah: 

- *Tokenisasi lebih cekap:* Model ini menggunakan tokenizer Tekken berbanding tiktoken yang lebih lazim digunakan. Ini membolehkan prestasi yang lebih baik merentasi lebih banyak bahasa dan kod. 

- *Penalaan halus:* Model asas tersedia untuk penalaan halus. Ini memberikan lebih banyak fleksibiliti bagi kes penggunaan yang mungkin memerlukan penalaan halus. 

- *Panggilan Fungsi Natif* - Seperti Mistral Large, model ini telah dilatih menggunakan panggilan fungsi. Ini menjadikannya unik sebagai salah satu model sumber terbuka pertama yang berbuat demikian. 


### Membandingkan Tokenizer 

Dalam sampel ini, kita akan melihat cara Mistral NeMo mengendalikan tokenisasi berbanding Mistral Large. 

Kedua-dua sampel menggunakan prom yang sama. Mistral NeMo memperkenalkan tokenizer Tekken, yang memerlukan lebih sedikit token berbanding tokenizer SentencePiece yang lebih lama dan digunakan oleh versi Mistral Large terdahulu. Mistral Large 3 kini turut menggunakan Tekken, jadi anda sepatutnya mendapati kedua-dua sampel mengembalikan bilangan token yang sama. 

> **Nota:** Mistral NeMo tidak lagi ditawarkan dalam katalog model Microsoft Foundry. Sampel tokenizer di bawah berjalan secara setempat dengan pakej `mistral-common`, yang memuat turun fail tokenizer setiap model daripada Hugging Face, jadi sampel ini tidak memerlukan penggunaan model atau kunci API.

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

## Pembelajaran tidak terhenti di sini, teruskan perjalanan anda

Selepas menamatkan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan AI Generatif anda!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->