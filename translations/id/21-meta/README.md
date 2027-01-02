# Membangun dengan Model Keluarga Meta 

## Pendahuluan 

Pelajaran ini akan membahas: 

- Menjelajahi dua model utama keluarga Meta - Llama 3.1 dan Llama 3.2, serta alternatif yang saat ini tersedia dan digunakan dalam contoh kode (Llama 3.3 dan Llama 4) 
- Memahami kasus penggunaan dan skenario untuk setiap model 
- Contoh kode untuk menunjukkan fitur unik setiap model 


## Keluarga Model Meta 

Dalam pelajaran ini, kita akan menjelajahi 2 model dari keluarga Meta atau "Llama Herd" - Llama 3.1 dan Llama 3.2. Contoh kode yang ada menggunakan penawaran Llama 3.3 dan Llama 4 yang dihosting, tetapi tetap diblokir selama periode pembelajaran enam bulan yang dijelaskan di bawah.

Model-model ini hadir dalam berbagai varian dan tersedia di [katalog Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Catatan:** GitHub Models dihentikan pada akhir Juli 2026. Berikut detail selengkapnya tentang penggunaan [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) untuk membuat prototipe dengan model AI.

> **Penghambat siklus hidup (diperiksa 11 Desember 2026):** Penawaran yang dihosting `Llama-3.3-70B-Instruct` dan `Llama-4-Scout-17B-16E-Instruct` yang digunakan di bawah akan dihentikan pada **3 Februari 2027**, sebelum batas **11 Juni 2027** . Pilihan generasinya tetap tidak berubah karena belum ada pengganti Meta yang kompatibel dan memenuhi jangka waktu yang diperlukan yang telah diverifikasi. Lihat [tinjauan siklus hidup penyedia](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Ini tidak berarti bobot Llama yang dapat diunduh dihentikan, maupun bahwa penerbit lain merupakan pengganti yang setara untuk pelajaran Meta ini.

Untuk membuka blokir lab yang dihosting, pengelola perlu memilih jalur hosting dari penerbit yang sama dengan siklus hidup yang terdokumentasi: deployment komputasi terkelola yang disetujui atau runtime lokal yang didukung secara terpisah. Pastikan lisensi Llama, persyaratan akselerator atau perangkat keras lokal, biaya, serta perilaku pemanggilan alat dan masukan gambar yang digunakan di bawah ini sebelum mengubah kode. Tidak ada pengganti yang dicantumkan untuk penawaran yang dihosting ini dalam jadwal yang diperiksa; jangan beralih ke penerbit lain atau menganggap bahwa mengunduh bobot membuktikan lab yang dihosting masih berfungsi.

Tidak ada entri Meta/Llama yang ditemukan dalam katalog Foundry Local yang diperiksa untuk
tinjauan ini. Tidak ada pengganti Foundry Local atau lab alat/dan visi lokal yang berfungsi yang diklaim.
Lihat [matriks kompatibilitas lokal](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Varian Model (sebagaimana dibahas pada awalnya dalam pelajaran ini): 
- Llama 3.1 - 70B Instruct (dihentikan) 
- Llama 3.1 - 405B Instruct (dihentikan) 
- Llama 3.2 - 11B Vision Instruct (dihentikan) 
- Llama 3.2 - 90B Vision Instruct (dihentikan) 

Alternatif yang saat ini tersedia dan digunakan dalam contoh kode: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Catatan: Varian Llama 3 yang dibahas di atas disertakan untuk konteks historis dan tidak lagi tersedia di Microsoft Foundry Models.*

## Llama 3.1 

Dengan 405 miliar parameter, Llama 3.1 termasuk dalam kategori LLM sumber terbuka. 

Model ini merupakan peningkatan dari rilis sebelumnya, Llama 3, dengan menawarkan: 

- Jendela konteks yang lebih besar - 128k token dibandingkan 8k token 
- Token Output Maksimum yang lebih banyak - 4096 dibandingkan 2048 
- Dukungan multibahasa yang lebih baik - berkat peningkatan jumlah token pelatihan 

Hal-hal ini memungkinkan Llama 3.1 menangani kasus penggunaan yang lebih kompleks saat membangun aplikasi GenAI, termasuk: 
- Pemanggilan Fungsi Bawaan - kemampuan untuk memanggil alat dan fungsi eksternal di luar alur kerja LLM
- Performa RAG yang lebih baik - berkat jendela konteks yang lebih besar 
- Pembuatan Data Sintetis - kemampuan membuat data efektif untuk tugas seperti penyempurnaan 

### Pemanggilan Fungsi Bawaan 

Llama 3.1 telah disempurnakan agar lebih efektif dalam melakukan pemanggilan fungsi atau alat. Model ini juga memiliki dua alat bawaan yang dapat diidentifikasi sebagai alat yang perlu digunakan berdasarkan prompt dari pengguna. Alat-alat tersebut adalah: 

- **Brave Search** - Dapat digunakan untuk mendapatkan informasi terkini seperti cuaca dengan melakukan pencarian web 
- **Wolfram Alpha** - Dapat digunakan untuk perhitungan matematika yang lebih kompleks sehingga Anda tidak perlu menulis fungsi sendiri. 

Anda juga dapat membuat alat kustom sendiri yang dapat dipanggil oleh LLM. 

Dalam contoh kode di bawah: 

- Kita menentukan alat yang tersedia (brave_search, wolfram_alpha) di prompt sistem. 
- Kirim prompt pengguna yang menanyakan cuaca di kota tertentu. 
- LLM akan merespons dengan pemanggilan alat ke alat Brave Search yang tampilannya seperti ini `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Catatan: Contoh ini hanya melakukan pemanggilan alat. Jika Anda ingin mendapatkan hasilnya, buat akun gratis di halaman Brave API dan tentukan fungsinya sendiri.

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

Meskipun merupakan LLM, salah satu keterbatasan Llama 3.1 adalah tidak adanya multimodalitas. Artinya, model ini tidak dapat menggunakan berbagai jenis masukan, seperti gambar sebagai prompt, lalu memberikan respons. Kemampuan ini merupakan salah satu fitur utama Llama 3.2. Fitur lainnya meliputi: 

- Multimodalitas - mampu mengevaluasi prompt teks maupun gambar 
- Varian ukuran kecil hingga sedang (11B dan 90B) - ini memberikan opsi deployment yang fleksibel, 
- Varian khusus teks (1B dan 3B) - ini memungkinkan model di-deploy pada perangkat edge / dan perangkat seluler serta memberikan latensi rendah 

Dukungan multimodal merupakan langkah besar dalam dunia model sumber terbuka. Contoh kode di bawah menggunakan gambar dan prompt teks untuk mendapatkan analisis gambar. Karena Llama 3.2 90B Vision Instruct telah dihentikan, contoh ini menggunakan `Llama-4-Scout-17B-16E-Instruct`, alternatif multimodal bawaan yang saat ini tersedia. 


### Dukungan Multimodal (konsep Llama 3.2; contoh menggunakan `Llama-4-Scout-17B-16E-Instruct`)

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

## Pembelajaran tidak berhenti di sini, lanjutkan perjalanan Anda

Setelah menyelesaikan pelajaran ini, kunjungi [koleksi Pembelajaran Generative AI kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan Generative AI Anda!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->