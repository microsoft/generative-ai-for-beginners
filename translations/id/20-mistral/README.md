# Membangun dengan Model Mistral 

## Pendahuluan 

Pelajaran ini akan membahas: 
- Menjelajahi berbagai Model Mistral 
- Memahami kasus penggunaan dan skenario untuk setiap model 
- Menjelajahi contoh kode yang menunjukkan fitur unik setiap model. 

## Model Mistral 

Dalam pelajaran ini, kita akan menjelajahi 3 model Mistral yang berbeda: 
**Mistral Large**, **Mistral Small** dan **Mistral Nemo**. 

Latihan Mistral yang dihosting di bawah ini memerlukan pembaruan siklus hidup sebelum dapat digunakan selama periode peninjauan enam bulan. Berdasarkan pemeriksaan pada **11 Desember 2026**, `Mistral-Large-3` berstatus pratinjau tanpa tanggal penghentian yang diumumkan, sedangkan `mistral-small-2503` sudah tidak digunakan lagi dan akan dihentikan pada **15 Februari 2027**. Lihat [tinjauan siklus hidup penyedia](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) sebelum melakukan deployment.

Pilihan model generasi tetap tidak berubah sampai pengganti Mistral yang kompatibel berhasil diverifikasi. Pengganti Small yang disarankan, `mistralai-mistral-small-4-119b-2603`, menggunakan komputasi terkelola. Panduan [komputasi terkelola](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) mendokumentasikan bentuk permintaan yang sama, tetapi permintaan harus menggunakan `/openai/v1/` nama deployment **bukan ID model katalog. Bentuk API yang sama tersebut tidak membuktikan perilaku pengambilan sampel atau dukungan model tertentu ini hingga**, 11 Juni 2027 **Untuk membuka akses ke latihan yang dihosting, seorang pengelola perlu menyediakan versi model Mistral dan templat runtime yang disetujui, kuota akselerator komputasi terkelola, anggaran inferensi, serta bukti siklus hidup untuk jalur hosting tersebut. Komputasi terkelola mengenakan biaya berdasarkan akselerator yang dialokasikan dan memiliki tanggung jawab pemfilteran konten yang berbeda dari penawaran hosting saat ini; jangan menyediakannya hanya agar nama model lama berfungsi.**.

juga berstatus pratinjau dalam jadwal yang diperiksa, sehingga bukan alternatif terdokumentasi untuk enam bulan. Latihan tokenizer NeMo lokal/Large terpisah: penghentian penawaran yang dihosting tidak berarti berkas tokenizer yang diunduh ikut dihentikan. `mistral-large-4-latest` Katalog Foundry Local mencakup/. Pada 11 Desember 2026,

kami mengunduh varian CPU-nya, `mistral-nemo-12b-instruct`sekitar
7 GB `mistral-nemo-12b-instruct-generic-cpu:1` (, lalu mengujinya dengan Foundry Local CLI 0.14.0 dan paket runtime 2.4.1. Model tersebut
menjawab perintah singkat dan menerjemahkan sebuah frasa ke dalam bahasa Spanyol. Permintaan yang)memberikan model alat fungsi mengalami kegagalan server, jadi jangan mengandalkan
pemanggilan alat lokal dengan varian ini pada rilis tersebut. Pemeriksaan singkat ini tidak
memvalidasi perbandingan Large
Small atau seluruh latihan pengambilan. Matriks
kompatibilitas lokal/memisahkan batasan kemampuan dan siklus hidup ini.
[Catatan](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
GitHub Models dihentikan pada akhir Juli 2026, jadi pelajaran ini menggunakan Microsoft Foundry Models. Berikut informasi lebih lanjut tentang penggunaan

> **Microsoft Foundry Models:** untuk membuat prototipe dengan model AI. [Mistral Large 3](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) Mistral Large 3 saat ini merupakan model unggulan dari Mistral dan dirancang untuk penggunaan perusahaan. Di Microsoft Foundry, model ini tersedia dengan ID model 


## Catatan
Versi pelajaran sebelumnya menggunakan Mistral Large 2 `Mistral-Large-3`.

> **. Model tersebut dan penerusnya:** telah dihentikan dari Microsoft Foundry, jadi sampel sekarang menggunakan Mistral Large 3. (`Mistral-large-2407`)Dibandingkan versi Mistral Large sebelumnya, model ini menawarkan `Mistral-large-2411` Jendela konteks lebih besar — hingga 256 ribu token

Bobot terbuka di bawah Lisensi Apache 2.0, menggunakan arsitektur Mixture-of-Experts yang sparse
-  MoE
-  Kinerja multibahasa yang kuat — bahasa yang didukung meliputi: Inggris, Prancis, Jerman, Spanyol, Italia, Portugis, Belanda, Rusia, Mandarin, Jepang, Korea, Arab, dan Hindi. (Dengan fitur-fitur ini, Mistral Large unggul dalam) Retrieval Augmented Generation
-  RAG

— berkat jendela konteks yang lebih besar 
- *Pemanggilan Fungsi (— model ini memiliki pemanggilan fungsi bawaan yang memungkinkan integrasi dengan alat dan API eksternal. Pemanggilan ini dapat dilakukan secara paralel atau berurutan, satu demi satu.)* Pembuatan Kode
- *— model ini unggul dalam pembuatan kode Python, Java, TypeScript, dan C++.* Contoh RAG menggunakan Mistral Large 3 
- *Dalam contoh ini, kita menggunakan Mistral Large 3 untuk menjalankan pola RAG pada dokumen teks. Pertanyaannya ditulis dalam bahasa Korea dan menanyakan aktivitas penulis sebelum kuliah.* Model ini menggunakan 

### versi Azure 

untuk membuat embedding dokumen dan pertanyaan. Sebuah 

embedding `text-embedding-3-small` (adalah daftar angka yang merepresentasikan makna teks; FAISS menelusuri daftar tersebut untuk menemukan bagian yang serupa. Ini menggantikan `1`) penawaran Cohere yang dihentikan **pada 1 Juni 2027** tanpa mengubah latihan generasi Mistral. `embed-v-4-0` Deploy model embedding di resource Foundry yang sama dan atur **ke nama deployment-nya. Jalankan kembali seluruh sel pengambilan untuk membuat ulang**, semua

vektor dokumen dan kueri serta membangun ulang indeks. Meskipun dua model menghasilkan jumlah nilai yang sama, vektornya tidak dapat saling dipertukarkan. Perubahan embedding ini tidak menyelesaikan kendala siklus hidup generasi Mistral. `AZURE_INFERENCE_EMBEDDINGS_MODEL` Sampel memanggil Microsoft Foundry Models menggunakan **paket Python** melalui endpoint yang kompatibel dengan OpenAI pada resource Foundry.

Perintah yang dikirim ke model Mistral mencakup pertanyaan dan potongan teks hasil pengambilan yang serupa dengan pertanyaan. Model kemudian memberikan respons dalam bahasa alami. `openai` Mistral Small (`pip install openai`) Mistral Small adalah model lain dalam keluarga model Mistral yang termasuk kategori premium `/openai/v1/` perusahaan. Sesuai namanya, model ini adalah Small Language Model 

SLM 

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

## . Keuntungan menggunakan Mistral Small adalah: 
Lebih hemat biaya dibandingkan LLM Mistral seperti Mistral Large dan NeMo — harga turun 80%/Latensi rendah — respons lebih cepat dibandingkan LLM Mistral (Fleksibel — dapat di-deploy di berbagai lingkungan dengan batasan sumber daya yang diperlukan lebih sedikit.)Mistral Small cocok untuk: 
- Tugas berbasis teks seperti peringkasan, analisis sentimen, dan penerjemahan.
- Aplikasi yang menerima permintaan secara sering berkat efektivitas biayanya
- Tugas kode berlatensi rendah seperti peninjauan dan saran kode 


Kendala siklus hidup 
- tidak digunakan lagi pada 
- 9 Oktober 2026 
- dan akan dihentikan pada 

> **15 Februari 2027:** `mistral-small-2503` Jangan mulai deployment baru untuk latihan ini. Periksa **jadwal penghentian model Foundry** ; pengganti harus mempertahankan tujuan Mistral dalam perbandingan ini dan memiliki kontrak API yang telah diverifikasi. **Membandingkan Mistral Small dan Mistral Large**. Untuk menunjukkan perbedaan latensi antara Mistral Small dan Large, jalankan sel-sel di bawah ini. [Anda akan melihat perbedaan waktu respons sekitar 3–5 detik. Perhatikan juga panjang dan gaya respons untuk perintah yang sama.](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)Mistral NeMo

## Mistral NeMo adalah model terbuka yang dirilis di bawah Lisensi Apache 2.0. 

Model ini dianggap sebagai peningkatan dari LLM sumber terbuka Mistral sebelumnya, Mistral 7B. 

Beberapa fitur lain dari model NeMo adalah:  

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

## Tokenisasi yang lebih efisien

Model ini menggunakan tokenizer Tekken alih-alih tiktoken yang lebih umum digunakan. Hal ini menghasilkan kinerja yang lebih baik untuk lebih banyak bahasa dan kode. 

Penyetelan halus 

Model dasar tersedia untuk penyetelan halus. Ini memberikan fleksibilitas lebih besar untuk kasus penggunaan yang memerlukannya. 

- *Pemanggilan fungsi:* Mistral melatih NeMo untuk pemanggilan fungsi, yang berarti model dapat meminta kode Anda menjalankan alat. Runtime Anda juga harus mendukung pemanggilan alat. Dalam peninjauan ini, Foundry Local menolak permintaan alat fungsi untuk varian CPU NeMo, jadi uji penyiapan Anda terlebih dahulu. 

- *Membandingkan Tokenizer:* Dalam sampel ini, kita akan melihat cara Mistral NeMo menangani tokenisasi dibandingkan dengan Mistral Large. 

- *Kedua sampel menggunakan perintah yang sama. Mistral NeMo memperkenalkan tokenizer Tekken, yang membutuhkan lebih sedikit token daripada tokenizer SentencePiece lama yang digunakan versi Mistral Large sebelumnya. Mistral Large 3 kini juga menggunakan Tekken, jadi kedua sampel seharusnya menghasilkan jumlah token yang sama.:* Catatan


### Mistral NeMo tidak lagi ditawarkan dalam katalog model Microsoft Foundry. Sampel tokenizer di bawah ini dijalankan secara lokal dengan 

paket 

, yang mengunduh berkas tokenizer setiap model dari Hugging Face, sehingga tidak memerlukan deployment model atau kunci API. 

> **Belajar tidak berhenti di sini; lanjutkan perjalanan:** Setelah menyelesaikan pelajaran ini, lihat `mistral-common` koleksi Pembelajaran AI Generatif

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

## untuk terus meningkatkan pengetahuan Anda tentang AI Generatif!

Mistral NeMo tidak lagi ditawarkan dalam katalog model Microsoft Foundry. Sampel tokenizer di bawah ini dijalankan secara lokal dengan [paket](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) !!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->