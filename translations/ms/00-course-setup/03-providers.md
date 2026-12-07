# Memilih & Mengkonfigurasi Penyedia LLM 🔑

Tugasan **juga boleh** disediakan untuk menggunakan satu atau lebih pelaksanaan Large Language Model (LLM) melalui penyedia perkhidmatan yang disokong seperti OpenAI, Azure atau Hugging Face. Penyedia ini menawarkan _titik akhir yang dihoskan_ (API) yang boleh kita akses secara programatik dengan kelayakan yang betul (kunci API atau token). Dalam kursus ini, kita membincangkan penyedia berikut:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) dengan pelbagai model termasuk siri GPT teras.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) untuk model OpenAI dengan tumpuan pada kesediaan perusahaan
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) untuk model daripada OpenAI, Meta, Mistral, Cohere, Microsoft dan banyak lagi, dengan pengesahan Microsoft Entra ID atau kunci API sumber seperti yang disokong oleh titik akhir
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) untuk model sumber terbuka dan pelayan inferens
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) atau [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) jika anda lebih suka menjalankan model sepenuhnya di luar talian pada peranti sendiri, tanpa memerlukan langganan awan

**Anda perlu menggunakan akaun sendiri untuk latihan ini**. Tugasan adalah pilihan, jadi anda boleh memilih untuk menyediakan satu, semua - atau tiada - penyedia berdasarkan minat anda. Berikut ialah panduan untuk pendaftaran:

| Pendaftaran | Kos | Kunci API | Taman permainan | Komen |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Harga](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Berasaskan projek](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Tanpa kod, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Pelbagai model tersedia |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Harga](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Mula pantas SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Mula pantas Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Perlu memohon terlebih dahulu untuk mendapatkan akses](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Harga](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Persediaan projek](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Taman permainan Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Langganan Azure diperlukan; semak caj model/alat, kelayakan percubaan dan kuota |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Harga](https://huggingface.co/pricing) | [Token akses](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat mempunyai model yang terhad](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Percuma (berjalan pada peranti anda) | Tidak diperlukan | [CLI/SDK setempat](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Sepenuhnya di luar talian, titik akhir serasi OpenAI |
| | | | | |

Ikuti arahan di bawah untuk _mengkonfigurasi_ repositori ini bagi digunakan dengan penyedia yang berbeza. Tugasan yang memerlukan penyedia tertentu akan mengandungi salah satu tag ini dalam nama failnya:

- `aoai` - memerlukan titik akhir dan kunci Azure OpenAI
- `oai` - memerlukan titik akhir dan kunci OpenAI
- `hf` - memerlukan token Hugging Face
- `githubmodels` - awalan nama fail lama; sampel yang dipindahkan ini memerlukan titik akhir dan kunci Microsoft Foundry Models

Anda boleh mengkonfigurasi satu, tiada atau semua penyedia. Tugasan yang berkaitan hanya akan memaparkan ralat jika kelayakan tiada.

## Cipta fail `.env`

Kami mengandaikan bahawa anda telah membaca panduan di atas dan mendaftar dengan penyedia yang berkaitan, serta memperoleh kelayakan pengesahan yang diperlukan (API_KEY atau token). Bagi Azure OpenAI, kami juga mengandaikan bahawa anda mempunyai pelaksanaan Azure OpenAI Service (titik akhir) yang sah dengan sekurang-kurangnya satu model GPT yang dilaksanakan untuk pelengkapan sembang.

Langkah seterusnya ialah mengkonfigurasi **pemboleh ubah persekitaran setempat** anda seperti berikut:

1. Cari fail `.env.copy` dalam folder akar yang sepatutnya mengandungi kandungan seperti ini:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Salin fail tersebut ke `.env` menggunakan arahan di bawah. Fail ini _diabaikan oleh gitignore_, bagi memastikan rahsia kekal selamat.

   ```bash
   cp .env.copy .env
   ```

3. Isikan nilai (gantikan ruang letak di sebelah kanan `=`) seperti yang diterangkan dalam bahagian seterusnya.

4. (Pilihan) Jika anda menggunakan GitHub Codespaces, anda boleh menyimpan pemboleh ubah persekitaran sebagai _rahsia Codespaces_ yang dikaitkan dengan repositori ini. Dalam hal itu, anda tidak perlu menyediakan fail .env setempat. **Walau bagaimanapun, ambil perhatian bahawa pilihan ini hanya berfungsi jika anda menggunakan GitHub Codespaces.** Anda masih perlu menyediakan fail .env jika anda menggunakan Docker Desktop.

## Isikan fail `.env`

Mari kita lihat sepintas lalu nama pemboleh ubah untuk memahami maksudnya:

| Pemboleh ubah  | Penerangan  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Ini ialah token akses pengguna yang anda sediakan dalam profil anda |
| OPENAI_API_KEY | Ini ialah kunci pengesahan untuk menggunakan perkhidmatan bagi titik akhir OpenAI bukan Azure |
| AZURE_OPENAI_API_KEY | Ini ialah kunci pengesahan untuk menggunakan perkhidmatan tersebut |
| AZURE_OPENAI_ENDPOINT | Ini ialah titik akhir yang dilaksanakan untuk sumber Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Ini ialah titik akhir pelaksanaan model _penjanaan teks_ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Ini ialah titik akhir pelaksanaan model _pembenaman teks_ |
| AZURE_INFERENCE_ENDPOINT | Ini ialah titik akhir asas sumber Microsoft Foundry anda (cth. `https://<resource-name>.services.ai.azure.com`), yang digunakan untuk Microsoft Foundry Models. Sampel menambahkan `/openai/v1/` padanya |
| AZURE_INFERENCE_CREDENTIAL | Ini ialah kunci API untuk projek Microsoft Foundry anda |
| | |

Nota: Dua pemboleh ubah Azure OpenAI yang terakhir masing-masing mencerminkan model lalai untuk pelengkapan sembang (penjanaan teks) dan carian vektor (pembenaman). Arahan untuk menetapkannya akan diberikan dalam tugasan yang berkaitan.

## Konfigurasikan Azure OpenAI: Dari Portal

> **Nota:** Azure OpenAI Service kini merupakan sebahagian daripada [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Sumber dan pelaksanaan masih dipaparkan dalam Azure Portal, tetapi pengurusan model harian (pelaksanaan, taman permainan, pemantauan) kini dilakukan dalam portal Foundry dan bukannya "Azure OpenAI Studio" kendiri yang lama.

Nilai titik akhir dan kunci Azure OpenAI boleh ditemukan dalam [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst), jadi mari kita mulakan di situ.

1. Pergi ke [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klik pilihan **Keys and Endpoint** pada bar sisi (menu di sebelah kiri).
1. Klik **Show Keys** - anda sepatutnya melihat yang berikut: KEY 1, KEY 2 dan Endpoint.
1. Gunakan nilai KEY 1 untuk AZURE_OPENAI_API_KEY
1. Gunakan nilai Endpoint untuk AZURE_OPENAI_ENDPOINT

Seterusnya, kita memerlukan titik akhir bagi model tertentu yang telah kita laksanakan.

1. Klik pilihan **Model deployments** pada bar sisi (menu sebelah kiri) untuk sumber Azure OpenAI.
1. Pada halaman yang dipaparkan, klik **Go to Microsoft Foundry portal** (atau **Manage Deployments**, bergantung pada jenis sumber anda)

Tindakan ini akan membawa anda ke portal Microsoft Foundry, tempat kita akan menemukan nilai lain seperti yang diterangkan di bawah.

## Konfigurasikan Azure OpenAI: Dari portal Microsoft Foundry

1. Navigasi ke [portal Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **daripada sumber anda** seperti yang diterangkan di atas.
1. Klik tab **Deployments** (bar sisi, sebelah kiri) untuk melihat model yang sedang dilaksanakan.
1. Jika model yang anda inginkan belum dilaksanakan, gunakan **Deploy model** untuk melaksanakannya daripada [katalog model](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Anda memerlukan model _penjanaan teks_ - kami mengesyorkan: **gpt-5-mini**
1. Anda memerlukan model _pembenaman teks_ - kami mengesyorkan **text-embedding-3-small**

Sekarang kemas kini pemboleh ubah persekitaran supaya mencerminkan _Nama pelaksanaan_ yang digunakan. Biasanya, nama ini sama dengan nama model melainkan anda menukarnya secara jelas. Jadi, sebagai contoh, anda mungkin mempunyai:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Jangan lupa simpan fail .env apabila selesai**. Anda kini boleh menutup fail itu dan kembali kepada arahan untuk menjalankan buku nota.

## Konfigurasikan OpenAI: Dari Profil

Kunci API OpenAI anda boleh ditemukan dalam [akaun OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) anda. Jika anda belum memilikinya, anda boleh mendaftar akaun dan mencipta kunci API. Setelah mempunyai kunci tersebut, anda boleh menggunakannya untuk mengisi pemboleh ubah `OPENAI_API_KEY` dalam fail `.env`.

## Konfigurasikan Hugging Face: Dari Profil

Token Hugging Face anda boleh ditemukan dalam profil di bawah [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Jangan siarkan atau kongsi token ini secara terbuka. Sebaliknya, cipta token baharu untuk kegunaan projek ini dan salinkannya ke dalam fail `.env` di bawah pemboleh ubah `HUGGING_FACE_API_KEY`. _Nota:_ Dari segi teknikal, ini bukan kunci API tetapi digunakan untuk pengesahan, jadi kami mengekalkan konvensyen penamaan tersebut demi konsistensi.

## Konfigurasikan Microsoft Foundry Models: Dari Portal

> **Nota:** Microsoft Foundry Models menawarkan katalog model daripada pelbagai penyedia. Penggunaannya tidak semestinya percuma: semak pengebilan langganan, harga model dan kuota. Sampel kursus sedia ada menggunakan OpenAI SDK standard melalui titik akhir `/openai/v1/` bagi sesuatu sumber.

1. Pergi ke [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) dan cipta (atau buka) projek Foundry.
1. Semak imbas [katalog model](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) dan laksanakan model, contohnya `gpt-5-mini`.
1. Pada halaman **Overview** projek, salin **endpoint** dan **API key**.
1. Gunakan nilai kunci untuk `AZURE_INFERENCE_CREDENTIAL` dan URL asas sumber untuk `AZURE_INFERENCE_ENDPOINT` dalam fail `.env` anda - hanya `https://<resource-name>.services.ai.azure.com`, tanpa akhiran `/models` atau `/api/projects/...`. Sampel menambahkan `/openai/v1/` padanya dan menggunakan SDK `openai`, jadi titik akhir yang sama berfungsi untuk model OpenAI (cth. `gpt-5-mini`) dan model katalog lain (cth. `Llama-3.3-70B-Instruct`).

### Pelajaran 17: persediaan ejen tanpa kunci

[Pelajaran 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) menggunakan **titik akhir projek
**, bukannya URL asas sumber di atas. Ia memerlukan Python 3.11+ (atau SDK .NET 8
), pelaksanaan model dan identiti Entra dengan peranan **Foundry User**
(sebelum ini **Azure AI User**) pada skop
yang sesuai. Penciptaan sumber/pelaksanaan memerlukan kebenaran tambahan.
Ikuti [panduan mula pantas sumber Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Jalankan `az login`, pilih langganan anda, kemudian salin
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) Pelajaran 17 ke `.env` dalam direktori pelajaran tersebut:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Pasang keperluan yang dipinkan untuk pelajaran ini dan bukannya menambahkan Agent Framework pada
persekitaran seluruh kursus. Contoh menggunakan `AzureCliCredential` dalam Python dan
`DefaultAzureCredential` dalam .NET. Untuk aplikasi yang dilaksanakan, konfigurasikan identiti terurus
secara jelas. Kunci API model atau kelayakan GitHub tidak diperlukan.

## Penyedia Luar Talian / Setempat

Jika anda lebih suka tidak menggunakan langganan awan langsung, anda boleh menjalankan model terbuka yang serasi terus pada peranti sendiri:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - persekitaran masa jalan pada peranti daripada Microsoft. Ia memilih penyedia pelaksanaan terbaik secara automatik (NPU, GPU atau CPU) dan menyediakan titik akhir yang serasi dengan OpenAI, jadi anda boleh menggunakan semula kebanyakan kod sampel dalam kursus ini dengan perubahan yang minimum. Lihat [dokumentasi Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) untuk memulakan, atau pasang menggunakan `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - alternatif popular untuk menjalankan model terbuka seperti Llama, Phi, Mistral dan Gemma secara setempat.

Lihat [Pelajaran 19: Membina dengan SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) untuk contoh praktikal menggunakan kedua-dua pilihan tersebut.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->