# Membina dengan Model Keluarga Meta 

## Pengenalan 

Pelajaran ini akan merangkumi: 

- Meneroka dua model utama keluarga Meta - Llama 3.1 dan Llama 3.2, serta alternatif yang tersedia pada masa ini dan digunakan dalam sampel kod (Llama 3.3 dan Llama 4) 
- Memahami kes penggunaan dan senario bagi setiap model 
- Sampel kod untuk menunjukkan ciri unik setiap model 


## Keluarga Model Meta 

Dalam pelajaran ini, kita akan meneroka 2 model daripada keluarga Meta atau "Kawanan Llama" - Llama 3.1 dan Llama 3.2. Contoh kod sedia ada menggunakan tawaran Llama 3.3 dan Llama 4 yang dihoskan, tetapi masih disekat sepanjang tempoh pembelajaran enam bulan yang diterangkan di bawah.

Model ini tersedia dalam pelbagai varian dan boleh didapati dalam [katalog Model Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Nota:** GitHub Models telah ditamatkan pada penghujung Julai 2026. Berikut ialah butiran lanjut tentang penggunaan [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) untuk membuat prototaip dengan model AI.

> **Sekatan kitar hayat (disemak pada 11 Disember 2026):** Tawaran yang dihoskan bagi `Llama-3.3-70B-Instruct` dan `Llama-4-Scout-17B-16E-Instruct` yang digunakan di bawah akan ditamatkan pada **3 Februari 2027**, sebelum tarikh akhir **11 Jun 2027** . Pilihan penjanaannya kekal tidak berubah kerana tiada pengganti Meta yang serasi dengan tempoh yang diperlukan telah disahkan. Lihat [semakan kitar hayat penyedia](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Ini tidak menamatkan ketersediaan pemberat Llama yang boleh dimuat turun dan tidak bermaksud penerbit lain ialah pengganti yang setara untuk pelajaran Meta ini.

Untuk membuka sekatan makmal dihoskan, penyelenggara perlu memilih laluan pengehosan daripada penerbit yang sama dengan kitar hayat yang didokumenkan: penggunaan pengkomputeran terurus yang diluluskan atau masa jalan tempatan yang disokong secara berasingan. Sahkan lesen Llama, keperluan pemecut atau perkakasan tempatan, kos serta tingkah laku panggilan alat dan input imej yang digunakan di bawah sebelum mengubah kod. Tiada pengganti disenaraikan bagi tawaran dihoskan ini dalam jadual yang disemak; jangan beralih kepada penerbit lain atau menganggap bahawa memuat turun pemberat membuktikan makmal dihoskan masih berfungsi.

Tiada model Meta/Llama dikembalikan oleh katalog Foundry Local yang disemak untuk
semakan ini. Tiada pengganti Foundry Local atau makmal alat/dan visi tempatan yang berfungsi didakwa tersedia.
Lihat [matriks keserasian tempatan](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Varian Model (seperti yang dibincangkan pada asalnya dalam pelajaran ini): 
- Llama 3.1 - 70B Instruct (ditamatkan) 
- Llama 3.1 - 405B Instruct (ditamatkan) 
- Llama 3.2 - 11B Vision Instruct (ditamatkan) 
- Llama 3.2 - 90B Vision Instruct (ditamatkan) 

Alternatif yang tersedia pada masa ini dan digunakan dalam contoh kod: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Nota: Varian Llama 3 yang dibincangkan di atas dikekalkan untuk konteks sejarah dan tidak lagi tersedia dalam Microsoft Foundry Models.*

## Llama 3.1 

Dengan 405 Bilion Parameter, Llama 3.1 tergolong dalam kategori LLM sumber terbuka. 

Model ini merupakan naik taraf daripada keluaran Llama 3 yang terdahulu dengan menawarkan: 

- Tetingkap konteks yang lebih besar - 128k token berbanding 8k token 
- Token Output Maksimum yang lebih banyak - 4096 berbanding 2048 
- Sokongan Berbilang Bahasa yang Lebih Baik - hasil peningkatan jumlah token latihan 

Ciri-ciri ini membolehkan Llama 3.1 mengendalikan kes penggunaan yang lebih kompleks semasa membina aplikasi GenAI, termasuk: 
- Panggilan Fungsi Asli - keupayaan untuk memanggil alat dan fungsi luaran di luar aliran kerja LLM
- Prestasi RAG yang Lebih Baik - hasil tetingkap konteks yang lebih besar 
- Penjanaan Data Sintetik - keupayaan untuk mencipta data berkesan bagi tugas seperti penalaan halus 

### Panggilan Fungsi Asli 

Llama 3.1 telah ditala halus supaya lebih berkesan dalam membuat panggilan fungsi atau alat. Model ini juga mempunyai dua alat terbina dalam yang dapat dikenal pasti oleh model sebagai perlu digunakan berdasarkan gesaan pengguna. Alat ini ialah: 

- **Brave Search** - Boleh digunakan untuk mendapatkan maklumat terkini seperti cuaca dengan melakukan carian web 
- **Wolfram Alpha** - Boleh digunakan untuk pengiraan matematik yang lebih kompleks supaya anda tidak perlu menulis fungsi sendiri. 

Anda juga boleh mencipta alat tersuai sendiri yang boleh dipanggil oleh LLM. 

Dalam contoh kod di bawah: 

- Kami mentakrifkan alat yang tersedia (brave_search, wolfram_alpha) dalam gesaan sistem. 
- Hantar gesaan pengguna yang bertanya tentang cuaca di bandar tertentu. 
- LLM akan membalas dengan panggilan alat kepada alat Brave Search, yang akan kelihatan seperti ini `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Nota: Contoh ini hanya membuat panggilan alat. Jika anda ingin mendapatkan hasilnya, anda perlu membuat akaun percuma pada halaman Brave API dan mentakrifkan fungsi itu sendiri.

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

Walaupun merupakan LLM, salah satu batasan Llama 3.1 ialah kekurangan multimodalitinya. Iaitu, ketidakupayaan untuk menggunakan pelbagai jenis input seperti imej sebagai gesaan dan memberikan respons. Keupayaan ini merupakan salah satu ciri utama Llama 3.2. Ciri-ciri ini juga merangkumi: 

- Multimodaliti - berkeupayaan menilai gesaan teks dan imej 
- Varian bersaiz kecil hingga sederhana (11B dan 90B) - ini menyediakan pilihan penggunaan yang fleksibel, 
- Varian teks sahaja (1B dan 3B) - ini membolehkan model digunakan pada peranti / mudah alih dan memberikan kependaman rendah 

Sokongan multimodal merupakan satu langkah besar dalam dunia model sumber terbuka. Contoh kod di bawah menggunakan imej dan gesaan teks untuk mendapatkan analisis imej tersebut. Oleh sebab Llama 3.2 90B Vision Instruct telah ditamatkan, contoh ini menggunakan `Llama-4-Scout-17B-16E-Instruct`, iaitu alternatif multimodal asli yang tersedia pada masa ini. 


### Sokongan Multimodal (konsep Llama 3.2; contoh menggunakan `Llama-4-Scout-17B-16E-Instruct`)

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

## Pembelajaran tidak terhenti di sini, teruskan perjalanan anda

Selepas melengkapkan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan AI Generatif anda!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->