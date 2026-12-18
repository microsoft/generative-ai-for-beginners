# Membina dengan Model Mistral 

## Pengenalan 

Pelajaran ini akan merangkumi: 
- Meneroka pelbagai Model Mistral 
- Memahami kes penggunaan dan senario bagi setiap model 
- Meneroka contoh kod yang menunjukkan ciri unik setiap model. 

## Model Mistral 

Dalam pelajaran ini, kita akan meneroka 3 model Mistral yang berbeza: 
**Mistral Large**, **Mistral Small** dan **Mistral Nemo**. 

Latihan Mistral terhos di bawah memerlukan kemas kini kitar hayat sebelum boleh digunakan sepanjang tempoh semakan enam bulan. Berdasarkan semakan pada **11 Disember 2026**, `Mistral-Large-3` ialah pratonton tanpa tarikh persaraan yang diterbitkan, manakala `mistral-small-2503` telah ditamatkan dan akan bersara pada **15 Februari 2027**. Lihat [semakan kitar hayat penyedia](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) sebelum penggunaan.

Pilihan model penjanaan kekal tidak berubah sehingga pengganti Mistral yang serasi disahkan. Pengganti Small yang dicadangkan, `mistralai-mistral-small-4-119b-2603`, menggunakan pengiraan terurus. Panduan [pengiraan terurus](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) mendokumenkan bentuk permintaan yang sama, tetapi permintaan mesti menggunakan `/openai/v1/` bentuk permintaan yang sama, tetapi permintaan mesti menggunakan **nama penggunaan**, bukan ID model katalog. Bentuk API yang dikongsi itu tidak membuktikan tingkah laku pensampelan atau sokongan model khusus ini sehingga **11 Jun 2027**.

Untuk membolehkan latihan terhos diteruskan, penyelenggara memerlukan versi model Mistral yang diluluskan/serta templat masa jalan, kuota pemecut pengiraan terurus, belanjawan inferens dan bukti kitar hayat bagi laluan pengehosan itu. Pengiraan terurus mengenakan bayaran untuk pemecut yang diperuntukkan dan mempunyai tanggungjawab penapisan kandungan yang berbeza daripada tawaran terhos semasa; jangan sediakan pengiraan itu semata-mata untuk menjadikan nama model lama berfungsi. `mistral-large-4-latest` juga merupakan pratonton dalam jadual yang disemak, jadi ia bukan alternatif enam bulan yang didokumenkan. Latihan tokenizer NeMo/Large yang dijalankan secara setempat adalah berasingan: persaraan tawaran terhos tidak menyebabkan fail tokenizer yang dimuat turun turut bersara.

Katalog Foundry Local merangkumi `mistral-nemo-12b-instruct`. Pada 11 Disember 2026,
kami memuat turun varian CPUnya, `mistral-nemo-12b-instruct-generic-cpu:1` (kira-kira
7 GB), lalu mengujinya dengan Foundry Local CLI 0.14.0 dan pakej masa jalan 2.4.1. Model itu
menjawab gesaan ringkas dan menterjemahkan frasa ke dalam bahasa Sepanyol. Permintaan yang
menawarkan alat fungsi kepada model itu gagal dengan ralat pelayan, jadi jangan bergantung pada
panggilan alat setempat dengan varian ini dalam keluaran tersebut. Pemeriksaan ringkas ini tidak
mengesahkan perbandingan Large/Small atau latihan pengambilan maklumat yang lengkap. Matriks
[keserasian setempat](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
memisahkan batas keupayaan dan kitar hayat ini.

> **Nota:** GitHub Models telah ditamatkan pada penghujung Julai 2026, jadi pelajaran ini menggunakan Microsoft Foundry Models. Berikut ialah maklumat lanjut tentang penggunaan [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) untuk membuat prototaip dengan model AI. 


## Mistral Large 3
Mistral Large 3 kini merupakan model utama Mistral dan direka untuk kegunaan perusahaan. Di Microsoft Foundry, model ini tersedia dengan ID model `Mistral-Large-3`.

> **Nota:** Versi terdahulu pelajaran ini menggunakan Mistral Large 2 (`Mistral-large-2407`). Model itu dan penggantinya `Mistral-large-2411` telah ditamatkan daripada Microsoft Foundry, jadi contoh kini menggunakan Mistral Large 3.

Berbanding versi Mistral Large yang terdahulu, model ini menawarkan
-  Tetingkap konteks lebih besar - sehingga 256k token
-  Pemberat terbuka di bawah Lesen Apache 2.0, menggunakan gabungan pakar jarang (MoE) seni bina
-  Prestasi berbilang bahasa yang kukuh - bahasa yang disokong termasuk: Inggeris, Perancis, Jerman, Sepanyol, Itali, Portugis, Belanda, Rusia, Cina, Jepun, Korea, Arab dan Hindi.

Dengan ciri-ciri ini, Mistral Large cemerlang dalam 
- *Penjanaan Diperkaya dengan Pengambilan Maklumat (RAG)* - disebabkan tetingkap konteks yang lebih besar
- *Panggilan Fungsi* - model ini mempunyai panggilan fungsi natif yang membolehkan penyepaduan dengan alat dan API luaran. Panggilan ini boleh dibuat secara selari atau satu demi satu mengikut turutan. 
- *Penjanaan Kod* - model ini cemerlang dalam penjanaan kod Python, Java, TypeScript dan C++. 

### Contoh RAG menggunakan Mistral Large 3 

Dalam contoh ini, kita menggunakan Mistral Large 3 untuk menjalankan corak RAG pada dokumen teks. Soalan ditulis dalam bahasa Korea dan bertanya tentang kegiatan penulis sebelum memasuki kolej. 

Contoh ini menggunakan `text-embedding-3-small` (versi Azure `1`) untuk menghasilkan benaman bagi dokumen dan soalan. Benaman **benaman** ialah senarai nombor yang mewakili makna teks; FAISS mencari senarai tersebut untuk mendapatkan petikan yang serupa. Ini menggantikan tawaran Cohere terhos `embed-v-4-0` yang akan bersara **1 Jun 2027**, tanpa mengubah latihan penjanaan Mistral.

Gunakan model benaman dalam sumber Foundry yang sama dan tetapkan `AZURE_INFERENCE_EMBEDDINGS_MODEL` kepada nama penggunaannya. Jalankan semula keseluruhan sel pengambilan maklumat untuk menjana semula **semua** vektor dokumen dan pertanyaan serta membina semula indeks. Walaupun dua model menghasilkan bilangan nilai yang sama, vektornya tidak boleh saling ditukar ganti. Perubahan benaman ini tidak menyelesaikan halangan kitar hayat penjanaan Mistral.

Contoh menggunakan Microsoft Foundry Models dengan `openai` pakej Python (`pip install openai`) melalui `/openai/v1/` titik akhir yang serasi dengan OpenAI bagi sumber Foundry. 

Gesaan yang dihantar kepada model Mistral merangkumi soalan dan cebisan yang diambil semula serta serupa dengan soalan tersebut. Model kemudian memberikan respons dalam bahasa semula jadi. 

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
Mistral Small ialah satu lagi model dalam keluarga model Mistral di bawah kategori/perusahaan premium. Seperti yang tersirat pada namanya, model ini ialah Model Bahasa Kecil (SLM). Kelebihan menggunakan Mistral Small ialah: 
- Menjimatkan kos berbanding LLM Mistral seperti Mistral Large dan NeMo - harga 80% lebih rendah
- Kependaman rendah - respons lebih pantas berbanding LLM Mistral
- Fleksibel - boleh digunakan merentasi persekitaran yang berbeza dengan kurang sekatan terhadap sumber yang diperlukan. 


Mistral Small sesuai untuk: 
- Tugas berasaskan teks seperti peringkasan, analisis sentimen dan terjemahan. 
- Aplikasi yang menerima permintaan kerap kerana kosnya berpatutan 
- Tugas kod berkependaman rendah seperti semakan dan cadangan kod 

> **Halangan kitar hayat:** `mistral-small-2503` telah ditamatkan pada **9 Oktober 2026** dan akan bersara pada **15 Februari 2027**. Jangan mulakan penggunaan baharu untuk latihan ini. Semak [jadual persaraan model Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); pengganti mesti mengekalkan objektif Mistral bagi perbandingan ini dan mempunyai kontrak API yang disahkan.

## Membandingkan Mistral Small dan Mistral Large 

Untuk menunjukkan perbezaan kependaman antara Mistral Small dan Large, jalankan sel di bawah. 

Anda sepatutnya melihat perbezaan masa respons sebanyak 3-5 saat. Perhatikan juga panjang dan gaya respons bagi gesaan yang sama.  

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

- *Penalaan halus:* Model asas tersedia untuk penalaan halus. Ini memberikan lebih fleksibiliti bagi kes penggunaan yang mungkin memerlukan penalaan halus. 

- *Panggilan fungsi:* Mistral melatih NeMo untuk panggilan fungsi, yang bermaksud model boleh meminta kod anda menjalankan alat. Masa jalan anda juga mesti menyokong panggilan alat. Dalam semakan ini, Foundry Local menolak permintaan alat fungsi untuk varian CPU NeMo, jadi uji persediaan anda sendiri terlebih dahulu.


### Membandingkan Tokenizer 

Dalam contoh ini, kita akan melihat cara Mistral NeMo mengendalikan tokenisasi berbanding Mistral Large. 

Kedua-dua contoh menggunakan gesaan yang sama. Mistral NeMo memperkenalkan tokenizer Tekken, yang memerlukan lebih sedikit token berbanding tokenizer SentencePiece lama yang digunakan oleh versi Mistral Large terdahulu. Mistral Large 3 kini turut menggunakan Tekken, jadi kedua-dua contoh sepatutnya mengembalikan bilangan token yang sama. 

> **Nota:** Mistral NeMo tidak lagi ditawarkan dalam katalog model Microsoft Foundry. Contoh tokenizer di bawah dijalankan secara setempat menggunakan `mistral-common` pakej tersebut, yang memuat turun fail tokenizer setiap model daripada Hugging Face, jadi contoh itu tidak memerlukan penggunaan model atau kunci API.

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

Selepas melengkapkan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan AI Generatif anda!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->