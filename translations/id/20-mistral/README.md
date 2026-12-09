# Membangun dengan Model Mistral 

## Pendahuluan 

Pelajaran ini akan membahas: 
- Menjelajahi berbagai Model Mistral 
- Memahami kasus penggunaan dan skenario untuk setiap model 
- Menjelajahi contoh kode yang menunjukkan fitur unik setiap model. 

## Model Mistral 

Dalam pelajaran ini, kita akan menjelajahi 3 model Mistral yang berbeda: 
**Mistral Large**, **Mistral Small** dan **Mistral Nemo**. 

Mistral Large dan Mistral Small tersedia di [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) dan ditagihkan sesuai pemakaian ke langganan Azure Anda. Mistral NeMo tidak lagi ditawarkan di Foundry, jadi pelajaran ini hanya menggunakan tokenizer-nya, yang berjalan secara lokal tanpa panggilan API.

> **Catatan:** GitHub Models dihentikan pada akhir Juli 2026, jadi pelajaran ini menggunakan Microsoft Foundry Models. Berikut detail selengkapnya tentang penggunaan [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) untuk membuat prototipe dengan model AI. 


## Mistral Large 3
Mistral Large 3 saat ini merupakan model unggulan dari Mistral dan dirancang untuk penggunaan perusahaan. Di Microsoft Foundry, model ini tersedia dengan ID model `Mistral-Large-3`.

> **Catatan:** Versi sebelumnya dari pelajaran ini menggunakan Mistral Large 2 (`Mistral-large-2407`). Model tersebut dan penerusnya `Mistral-large-2411` telah dihentikan dari Microsoft Foundry, jadi sampel kini menggunakan Mistral Large 3.

Dibandingkan dengan versi Mistral Large sebelumnya, model ini menawarkan
-  Jendela konteks yang lebih besar - hingga 256k token
-  Bobot terbuka di bawah Lisensi Apache 2.0, menggunakan arsitektur Mixture-of-Experts (MoE) yang jarang
-  Performa multibahasa yang kuat - bahasa yang didukung meliputi: Inggris, Prancis, Jerman, Spanyol, Italia, Portugis, Belanda, Rusia, Mandarin, Jepang, Korea, Arab, dan Hindi.

Dengan fitur-fitur ini, Mistral Large unggul dalam 
- *Retrieval Augmented Generation (RAG)* - berkat jendela konteks yang lebih besar
- *Pemanggilan Fungsi* - model ini memiliki kemampuan pemanggilan fungsi bawaan yang memungkinkan integrasi dengan alat dan API eksternal. Pemanggilan ini dapat dilakukan secara paralel atau berurutan satu demi satu. 
- *Pembuatan Kode* - model ini unggul dalam pembuatan kode Python, Java, TypeScript, dan C++. 

### Contoh RAG menggunakan Mistral Large 3 

Dalam contoh ini, kita menggunakan Mistral Large 3 untuk menjalankan pola RAG pada dokumen teks. Pertanyaannya ditulis dalam bahasa Korea dan menanyakan kegiatan penulis sebelum kuliah. 

Contoh ini menggunakan model Cohere Embed v4 (`embed-v-4-0`) untuk membuat embedding dokumen teks serta pertanyaan. Untuk sampel ini, contoh menggunakan paket Python faiss sebagai penyimpanan vektor. 

Sampel ini memanggil Microsoft Foundry Models dengan paket Python `openai` (`pip install openai`) melalui titik akhir `/openai/v1/` yang kompatibel dengan OpenAI dari sumber daya Foundry. 

Prompt yang dikirim ke model Mistral mencakup pertanyaan dan potongan teks yang diambil, yang serupa dengan pertanyaan tersebut. Model kemudian memberikan respons dalam bahasa alami. 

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
Mistral Small adalah model lain dalam keluarga model Mistral yang termasuk dalam kategori premium/perusahaan. Sesuai namanya, model ini adalah Small Language Model (SLM). Keunggulan penggunaan Mistral Small adalah: 
- Hemat biaya dibandingkan LLM Mistral seperti Mistral Large dan NeMo - penurunan harga sebesar 80%
- Latensi rendah - respons lebih cepat dibandingkan LLM Mistral
- Fleksibel - dapat diterapkan di berbagai lingkungan dengan lebih sedikit batasan pada sumber daya yang diperlukan. 


Mistral Small sangat cocok untuk: 
- Tugas berbasis teks seperti peringkasan, analisis sentimen, dan penerjemahan. 
- Aplikasi yang sering menerima permintaan berkat efisiensi biayanya 
- Tugas kode dengan latensi rendah seperti peninjauan dan saran kode 

> **Catatan:** Model `Mistral-small` yang asli telah dihentikan dari Microsoft Foundry. Sampel menggunakan `mistral-small-2503` (Mistral Small 3.1). Model dihentikan seiring waktu, jadi periksa [jadwal penghentian model Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) dan gunakan Mistral Small terbaru yang tersedia di katalog Foundry Anda jika model ini telah dihentikan.

## Membandingkan Mistral Small dan Mistral Large 

Untuk menunjukkan perbedaan latensi antara Mistral Small dan Large, jalankan sel-sel di bawah ini. 

Anda akan melihat perbedaan waktu respons sekitar 3-5 detik. Perhatikan juga panjang dan gaya respons untuk prompt yang sama.  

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

Mistral NeMo adalah model terbuka yang dirilis di bawah Lisensi Apache 2.0. 

Model ini dianggap sebagai peningkatan dari LLM sumber terbuka Mistral sebelumnya, Mistral 7B. 

Beberapa fitur lain dari model NeMo adalah: 

- *Tokenisasi yang lebih efisien:* Model ini menggunakan tokenizer Tekken, bukan tiktoken yang lebih umum digunakan. Hal ini memungkinkan performa yang lebih baik untuk berbagai bahasa dan kode. 

- *Penyempurnaan:* Model dasar tersedia untuk disempurnakan. Hal ini memberikan fleksibilitas lebih besar untuk kasus penggunaan yang mungkin memerlukan penyempurnaan. 

- *Pemanggilan Fungsi Bawaan* - Seperti Mistral Large, model ini telah dilatih untuk melakukan pemanggilan fungsi. Hal ini menjadikannya unik sebagai salah satu model sumber terbuka pertama yang mampu melakukannya. 


### Membandingkan Tokenizer 

Dalam sampel ini, kita akan melihat cara Mistral NeMo menangani tokenisasi dibandingkan dengan Mistral Large. 

Kedua sampel menggunakan prompt yang sama. Mistral NeMo memperkenalkan tokenizer Tekken, yang memerlukan lebih sedikit token dibandingkan tokenizer SentencePiece lama yang digunakan oleh versi Mistral Large sebelumnya. Mistral Large 3 kini juga menggunakan Tekken, jadi kedua sampel seharusnya menghasilkan jumlah token yang sama. 

> **Catatan:** Mistral NeMo tidak lagi ditawarkan dalam katalog model Microsoft Foundry. Sampel tokenizer di bawah ini berjalan secara lokal dengan paket `mistral-common`, yang mengunduh file tokenizer setiap model dari Hugging Face, sehingga tidak memerlukan penerapan model atau kunci API.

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

## Pembelajaran tidak berhenti di sini, lanjutkan perjalanan Anda

Setelah menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kami untuk terus meningkatkan pengetahuan AI Generatif Anda!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->