# Memilih & Mengkonfigurasi Penyedia LLM 🔑

Tugasan **mungkin** juga disediakan untuk berfungsi dengan satu atau lebih (LLM) melalui penyedia perkhidmatan yang disokong seperti OpenAI, Azure atau Hugging Face. Perkhidmatan ini menyediakan _titik akhir terhos_ (API) yang boleh kita akses secara programatik dengan kelayakan yang betul (kunci API atau token). Dalam kursus ini, kita membincangkan penyedia berikut:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) dengan pelbagai model termasuk siri GPT teras.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) untuk model OpenAI dengan fokus pada kesediaan perusahaan
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) untuk model daripada OpenAI, Meta, Mistral, Cohere, Microsoft dan banyak lagi, dengan pengesahan Microsoft Entra ID atau kunci API sumber, mengikut sokongan titik akhir
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) untuk model sumber terbuka dan pelayan inferens
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) atau [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) jika anda lebih suka menjalankan model sepenuhnya di luar talian pada peranti sendiri tanpa memerlukan langganan awan

**Anda perlu menggunakan akaun sendiri untuk latihan ini**. Tugasan adalah pilihan, jadi anda boleh memilih untuk menyediakan satu, semua — atau tiada — penyedia, mengikut minat anda. Berikut ialah beberapa panduan untuk mendaftar:

| Pendaftaran | Kos | Kunci API | Taman permainan | Ulasan |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Harga](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Berasaskan projek](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Tanpa kod, web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Pelbagai model tersedia |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Harga](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Panduan ringkas SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Panduan ringkas Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Permohonan akses perlu dibuat lebih awal](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Harga](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Persediaan projek](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Taman permainan Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Langganan Azure diperlukan; semak model/caj alat, kelayakan percubaan dan kuota |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Harga](https://huggingface.co/pricing) | [Token akses](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat mempunyai model yang terhad](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Percuma (berjalan pada peranti anda) | Tidak diperlukan | [CLI setempat/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Sepenuhnya di luar talian, titik akhir serasi OpenAI |
| | | | | |

Ikuti arahan di bawah untuk _mengkonfigurasi_ repositori ini untuk digunakan dengan penyedia yang berbeza. Tugasan yang memerlukan penyedia tertentu akan mengandungi salah satu tag ini dalam nama failnya:

- `aoai` - memerlukan titik akhir dan kunci Azure OpenAI
- `oai` - memerlukan titik akhir dan kunci OpenAI
- `hf` - memerlukan token Hugging Face
- `githubmodels` - awalan nama fail legasi; sampel yang telah dipindahkan ini memerlukan titik akhir dan kunci Microsoft Foundry Models

Anda boleh mengkonfigurasi satu, tiada atau semua penyedia. Tugasan yang berkaitan hanya akan memaparkan ralat jika kelayakan tiada.

## Cipta `.env` fail

Kami mengandaikan bahawa anda telah membaca panduan di atas, mendaftar dengan penyedia yang berkenaan dan memperoleh kelayakan pengesahan yang diperlukan (API_KEY atau token). Untuk Azure OpenAI, kami juga mengandaikan bahawa anda mempunyai penempatan Azure OpenAI Service yang sah (titik akhir) dengan sekurang-kurangnya satu model GPT yang ditempatkan untuk pelengkapan sembang.

Langkah seterusnya ialah mengkonfigurasi **pemboleh ubah persekitaran setempat** anda seperti berikut:

1. Cari dalam folder akar untuk `.env.copy` fail yang kandungannya sepatutnya kelihatan seperti ini:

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

2. Salin fail itu ke `.env` dengan menggunakan arahan di bawah. Fail ini _diabaikan oleh git_, untuk memastikan rahsia kekal selamat.

   ```bash
   cp .env.copy .env
   ```

3. Isikan nilainya (gantikan pemegang tempat di sebelah kanan `=`) seperti yang diterangkan dalam bahagian seterusnya.

4. (Pilihan) Jika anda menggunakan GitHub Codespaces, anda boleh menyimpan pemboleh ubah persekitaran sebagai _rahsia Codespaces_ yang dikaitkan dengan repositori ini. Dalam hal itu, anda tidak perlu menyediakan fail .env setempat. **Walau bagaimanapun, ambil perhatian bahawa pilihan ini hanya berfungsi jika anda menggunakan GitHub Codespaces.** Anda masih perlu menyediakan fail .env jika anda menggunakan Docker Desktop.

## Isikan `.env` fail

Mari kita lihat sepintas lalu nama pemboleh ubah untuk memahami maksudnya:

| Pemboleh ubah  | Perihalan  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Ini ialah token akses pengguna yang anda sediakan dalam profil anda |
| OPENAI_API_KEY | Ini ialah kunci pengesahan untuk menggunakan perkhidmatan bagi titik akhir OpenAI bukan Azure |
| AZURE_OPENAI_API_KEY | Ini ialah kunci pengesahan untuk menggunakan perkhidmatan itu |
| AZURE_OPENAI_ENDPOINT | Ini ialah titik akhir yang ditempatkan untuk sumber Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Ini ialah _penjanaan teks_ titik akhir penempatan model |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Ini ialah _pembenaman teks_ titik akhir penempatan model |
| AZURE_INFERENCE_ENDPOINT | Ini ialah titik akhir asas sumber Microsoft Foundry anda (cth. `https://<resource-name>.services.ai.azure.com`), digunakan untuk Microsoft Foundry Models. Sampel akan menambah `/openai/v1/` padanya |
| AZURE_INFERENCE_CREDENTIAL | Ini ialah kunci API untuk projek Microsoft Foundry anda |
| | |

Nota: Dua pemboleh ubah Azure OpenAI yang terakhir menunjukkan model lalai untuk pelengkapan sembang (penjanaan teks) dan carian vektor (pembenaman) masing-masing. Arahan untuk menetapkannya akan diberikan dalam tugasan yang berkaitan.

## Konfigurasikan Azure OpenAI: Dari Portal

> **Nota:** Azure OpenAI Service kini sebahagian daripada [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Sumber dan penempatan masih dipaparkan dalam Azure Portal, tetapi pengurusan model harian (penempatan, taman permainan, pemantauan) kini dilakukan dalam portal Foundry dan bukannya "Azure OpenAI Studio" kendiri yang lama.

Nilai titik akhir dan kunci Azure OpenAI boleh didapati dalam [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) jadi mari kita mulakan di sana.

1. Pergi ke [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klik pilihan **Kunci dan Titik Akhir** dalam bar sisi (menu di sebelah kiri).
1. Klik **Tunjukkan Kunci** - anda sepatutnya melihat yang berikut: KEY 1, KEY 2 dan Endpoint.
1. Gunakan nilai KEY 1 untuk AZURE_OPENAI_API_KEY
1. Gunakan nilai Endpoint untuk AZURE_OPENAI_ENDPOINT

Seterusnya, kita memerlukan titik akhir bagi model tertentu yang telah kita tempatkan.

1. Klik pilihan **Penempatan Model** dalam bar sisi (menu sebelah kiri) untuk sumber Azure OpenAI.
1. Pada halaman destinasi, klik **Pergi ke portal Microsoft Foundry** (atau **Urus Penempatan**, bergantung pada jenis sumber anda)

Tindakan ini akan membawa anda ke portal Microsoft Foundry, tempat kita akan mendapatkan nilai lain seperti yang diterangkan di bawah.

## Konfigurasikan Azure OpenAI: Dari portal Microsoft Foundry

1. Pergi ke [portal Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **daripada sumber anda** seperti yang diterangkan di atas.
1. Klik tab **Penempatan** tab (bar sisi di sebelah kiri) untuk melihat model yang sedang ditempatkan.
1. Jika model yang anda inginkan belum ditempatkan, gunakan **Tempatkan model** untuk menempatkannya daripada [katalog model](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Anda memerlukan model _penjanaan teks_ — kami mengesyorkan: **gpt-5-mini**
1. Anda memerlukan model _pembenaman teks_ — kami mengesyorkan **text-embedding-3-small**

Kini kemas kini pemboleh ubah persekitaran agar sepadan dengan _Nama penempatan_ yang digunakan. Biasanya, nama ini sama dengan nama model melainkan anda mengubahnya secara khusus. Jadi, sebagai contoh, anda mungkin mempunyai:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Jangan lupa simpan fail .env setelah selesai**. Kini anda boleh keluar daripada fail itu dan kembali kepada arahan untuk menjalankan buku nota.

## Konfigurasikan OpenAI: Dari Profil

Kunci API OpenAI anda boleh didapati dalam [akaun OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Jika anda belum mempunyai akaun, anda boleh mendaftar dan mencipta kunci API. Setelah mendapat kunci, anda boleh menggunakannya untuk mengisi pemboleh ubah `OPENAI_API_KEY` dalam `.env` fail.

## Konfigurasikan Hugging Face: Dari Profil

Token Hugging Face anda boleh didapati dalam profil di bawah [Token Akses](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Jangan siarkan atau kongsikan token ini kepada orang ramai. Sebaliknya, cipta token baharu untuk projek ini dan salinkannya ke dalam `.env` fail di bawah pemboleh ubah `HUGGING_FACE_API_KEY` . _Nota:_ Dari segi teknikal, ini bukan kunci API tetapi digunakan untuk pengesahan, jadi kami mengekalkan konvensyen penamaan itu demi konsistensi.

## Konfigurasikan Microsoft Foundry Models: Dari Portal

> **Nota:** Microsoft Foundry Models menawarkan katalog model berbilang penyedia. Penggunaan tidak semestinya percuma: semak bil langganan, harga model dan kuota. Sampel kursus sedia ada menggunakan SDK OpenAI standard melalui `/openai/v1/` titik akhir sumber.

1. Pergi ke [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) dan cipta (atau buka) projek Foundry.
1. Semak imbas [katalog model](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) dan tempatkan model, contohnya `gpt-5-mini`.
1. Pada halaman **Gambaran keseluruhan** projek, salin **titik akhir** dan **kunci API**.
1. Gunakan nilai kunci untuk `AZURE_INFERENCE_CREDENTIAL` dan URL asas sumber untuk `AZURE_INFERENCE_ENDPOINT` dalam `.env` fail anda — hanya `https://<resource-name>.services.ai.azure.com`, tanpa sebarang akhiran `/models` atau `/api/projects/...` . Sampel akan menambah `/openai/v1/` padanya dan menggunakan `openai` SDK, jadi titik akhir yang sama berfungsi untuk model OpenAI (cth. `gpt-5-mini`) serta model katalog yang lain (cth. `Llama-3.3-70B-Instruct`).

### Pelajaran 17: persediaan ejen tanpa kunci

[Pelajaran 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) menggunakan titik akhir **projek
bukan URL asas sumber di atas. Ia memerlukan Python 3.12+**, atau .NET 8 (SDK
SDK), penempatan model dan identiti Entra dengan peranan **Pengguna Foundry** peranan
(yang sebelum ini dikenali sebagai **Pengguna Azure AI**) pada skop
yang sesuai. Penciptaan sumber dan/penempatan memerlukan kebenaran tambahan.
Ikuti [panduan ringkas sumber Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Jalankan `az login`, pilih langganan anda, kemudian salin
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ke `.env` dalam direktori pelajaran itu:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Pasang keperluan khusus pelajaran yang dipinkan dan bukannya menambah Agent Framework ke persekitaran seluruh
kursus. Contoh-contoh menggunakan `AzureCliCredential` dalam Python dan
`DefaultAzureCredential` dalam .NET. Untuk aplikasi yang ditempatkan, konfigurasikan identiti terurus secara
jelas. Kunci API model atau kelayakan GitHub tidak diperlukan.

## Luar talian / Penyedia Setempat

Jika anda lebih suka tidak menggunakan langganan awan langsung, anda boleh menjalankan model terbuka yang serasi terus pada peranti sendiri:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - persekitaran masa jalan pada peranti daripada Microsoft. Ia memilih penyedia pelaksanaan terbaik secara automatik (NPU, GPU atau CPU) dan menyediakan titik akhir serasi OpenAI, jadi anda boleh menggunakan semula kebanyakan kod sampel dalam kursus ini dengan perubahan yang minimum. Lihat [dokumentasi Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) untuk bermula, atau pasang dengan `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - alternatif popular untuk menjalankan model terbuka seperti Llama, Phi, Mistral dan Gemma secara setempat.

Lihat [Pelajaran 19: Membina dengan SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) untuk contoh praktikal menggunakan kedua-dua pilihan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->