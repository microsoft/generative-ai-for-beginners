# Memilih dan Mengkonfigurasi Penyedia LLM 🔑

Tugasan **boleh** juga dikonfigurasikan untuk menggunakan satu atau lebih model Bahasa Besar (LLM) melalui penyedia perkhidmatan yang disokong seperti OpenAI, Azure atau Hugging Face. Penyedia ini menawarkan _titik akhir yang dihoskan_ (API) yang boleh kita akses secara terprogram dengan kelayakan yang betul (kunci atau token API). Dalam kursus ini, kita membincangkan penyedia berikut:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) dengan pelbagai model termasuk siri teras GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) untuk model OpenAI dengan tumpuan pada kesediaan perusahaan
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) untuk model daripada OpenAI, Meta, Mistral, Cohere, Microsoft dan banyak lagi, dengan pengesahan Microsoft Entra ID atau kunci API sumber seperti yang disokong oleh titik akhir
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) untuk model sumber terbuka dan pelayan inferens
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) atau [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) untuk inferens pada peranti selepas muat turun awal, dengan sokongan masa jalan model yang berasingan/semakan sokongan

**Anda perlu menggunakan akaun sendiri untuk latihan ini**. Tugasan adalah pilihan, jadi anda boleh memilih untuk menyediakan satu, semua — atau tiada — penyedia mengikut minat anda. Panduan pendaftaran:

| Pendaftaran | Kos | Kunci API | Taman permainan | Ulasan |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Harga](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Berasaskan projek](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Tanpa kod, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Pelbagai model tersedia |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Harga](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Mula pantas SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Mula pantas Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Mesti memohon lebih awal untuk mendapatkan akses](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Harga](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Persediaan projek](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Langganan Azure diperlukan; semak model/caj alat, kelayakan percubaan dan kuota |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Harga](https://huggingface.co/pricing) | [Token akses](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat mempunyai model yang terhad](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Dijalankan pada peranti anda; perkakasan/storan diperlukan | Tidak diperlukan | [CLI tempatan](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Pratonton; inferens luar talian selepas muat turun, bukan setara dengan API awan |
| | | | | |

Ikuti arahan di bawah untuk _mengkonfigurasi_ repositori ini agar dapat digunakan dengan penyedia yang berbeza. Tugasan yang memerlukan penyedia tertentu akan mempunyai salah satu teg ini dalam nama failnya:

- `aoai` - memerlukan titik akhir dan kunci Azure OpenAI
- `oai` - memerlukan titik akhir dan kunci OpenAI
- `hf` - memerlukan token Hugging Face
- `githubmodels` - awalan nama fail legasi; sampel ini menggunakan Microsoft Foundry Models. Kebanyakannya memerlukan kunci; skrip resipi Python Lesson 06 kendiri turut menyokong Entra ID.

Anda boleh mengkonfigurasi satu, tiada atau semua penyedia. Tugasan berkaitan hanya akan memaparkan ralat jika kelayakan tiada.

## Semakan kitar hayat model

Sebelum melaksanakan, semak sama ada model pilihan anda akan kekal tersedia sepanjang tempoh yang diperlukan. **Penyusutan** boleh menghalang pelajar baharu daripada melaksanakan model walaupun pelaksanaan sedia ada masih berfungsi; **penamatan** menghentikan inferens. Semakan ini dibuat pada **11 Disember 2026** untuk tempoh pembelajaran yang berakhir pada **11 Jun 2027**.

Pilihan di bawah menggunakan maklumat yang diterbitkan setakat ini, bukan jaminan bahawa penyedia tidak akan membuat pengumuman baharu. Azure dan OpenAI terus mempunyai jadual yang berbeza. Semak model yang tepat **versi**, perkhidmatan hos, rantau dan jenis pelaksanaan (cara Azure menyediakan dan mengenakan bayaran untuk model anda), dan jangan bergantung pada nama model sahaja.

| Laluan sampel | Pilihan atau had sedia ada | Hasil semakan |
| --- | --- | --- |
| Azure/Teks Foundry, API Responses | `gpt-6-luna`, versi `2026-09-22` | **Disokong dalam tempoh kitar hayat dasar biasa; semakan teks langsung yang terhad berjaya.** Pelancaran GA yang disahkan pada **22 September 2026** serta dasar Azure selama dua belas bulan memberikan **tarikh sempadan penyusutan berasaskan dasar, iaitu 22 September 2027**. Secara berasingan, penamatan berjadual ialah pada **11 Mac 2028**, seperti yang disahkan oleh jadual dan Models API. Kedua-duanya melebihi tarikh semakan; tarikh kitar hayat tidak mengesahkan keseluruhan makmal. Lihat skop semakan ringkas di bawah. |
| Latihan suhu, pelajaran 04/06 | `gpt-6-luna` melalui Chat Completions | Tetapkan `reasoning_effort="none"` dan gunakan `max_completion_tokens`. Kawalan pensampelan kekal sebagai sebahagian daripada latihan; ini bukan peraturan umum untuk semua model penaakulan. |
| Teks OpenAI terus, API Responses | `gpt-6-luna` | Aktif tanpa penutupan diumumkan dalam jadual yang disemak; ini sahaja **tidak mengesahkan tempoh enam bulan tanpa penyusutan**. OpenAI terus `gpt-5-mini` akan ditutup pada **11 Disember 2026**, tidak seperti jadual Azure. |
| Benaman Azure, termasuk pelajaran 20 | `text-embedding-3-small`, versi `1` | Kini GA; penamatan berjadual pada **9 Februari 2028** menyokong tempoh inferens bagi langganan yang melaksanakan model semasa masih layak. **Ketersediaan kepada langganan baharu sepanjang tempoh pembelajaran masih belum disahkan.** Tarikh penamatan yang dilanjutkan tidak memanjangkan akses pelanggan baharu. Gunakan satu pelaksanaan dan dimensi yang sepadan untuk dokumen dan pertanyaan; bina semula setiap vektor dan indeks tersimpan apabila menukar model. |
| Penjanaan imej, pelajaran 09 | Python/TypeScript: `gpt-image-2.5-flare` melalui API Images v1 | **Dihalang untuk tempoh kitar hayat yang ketat; migrasi luar talian sahaja.** Jadual Azure menyenaraikan versi `2026-09-09` dan penamatan pada **9 September 2027**, manakala rujukan API menyenaraikan snapshot `2026-09-08`; kedua-duanya tidak boleh saling menggantikan. Tiada entri Flare ditemui dalam katalog serantau sumber yang disemak. OpenAI terus menyenaraikan snapshot `gpt-image-2.5-flare-2026-09-08` tanpa penutupan diumumkan, tetapi model imej hanya mempunyai notis penamatan minimum tiga bulan. Laluan SDK .NET masih belum disahkan. |
| Latihan SFT, pelajaran 18 | Sedia ada `gpt-4.1-mini` latihan | **Dihalang.** Penalaan halus layan diri OpenAI terus ditutup pada **15 Disember 2026**. Azure menyenaraikan penamatan latihan tidak lebih awal daripada **14 April 2027** (pelanggan sedia ada) dan penamatan pelaksanaan yang ditala halus pada **14 Oktober 2027**; jaminan tersebut berbeza. Model inferens sahaja bukan pengganti SFT. |
| Penjanaan Mistral, pelajaran 20 | Latihan Mistral Small sedia ada/Large | **Dihalang.** `mistral-small-2503` telah disusutkan dan akan ditamatkan pada **15 Februari 2027**. `Mistral-Large-3` ialah pratonton tanpa tarikh penamatan yang diterbitkan. Pengganti Small yang disyorkan menggunakan pengiraan terurus dan bukan pengganti terus yang disahkan. |
| Inferens hos Meta, pelajaran 21 | Tawaran Llama 3.3 sedia ada/4 | **Dihalang.** Tawaran hos ini akan ditamatkan pada **3 Februari 2027**. Menggantikan Meta dengan penerbit lain akan mengubah objektif pelajaran. |
| Contoh katalog hos yang lain | Keluarga Phi-4; benaman Cohere v3 | **Bukan pilihan alternatif untuk tempoh ini.** Tawaran Phi-4 hos akan ditamatkan pada **17 Januari 2027**; Tawaran benaman Cohere v3 akan ditamatkan pada **15 Februari 2027**. Tarikh ini tidak terpakai pada pemberat yang dimuat turun secara setempat. |
| Model yang dimuat turun/tokenizer, pelajaran 19 dan bahagian setempat pelajaran 20/21 | Pemberat model dan fail tokenizer setempat | Penamatan tawaran hos tidak **menamatkan** muat turun ini. Sahkan lesen, perkakasan dan masa jalan setempat secara berasingan; ketersediaan muat turun yang berterusan tidak disahkan di sini. |
| Diagnostik Foundry Local, pelajaran 19 | CLI `0.14.0`, dicache `Phi-4-mini-instruct-generic-cpu:5` | Permintaan teks CLI dan SDK OpenAI memberikan respons yang tidak kosong. **Kelulusan sokongan enam bulan masih dihalang:** CLI/REST API ialah pratonton dan dokumentasinya membenarkan perubahan yang merosakkan tanpa notis. Ini ialah bukti laluan teks hari ini, bukan janji kitar hayat atau pengesahan keseluruhan pelajaran. |

Sebagai perbandingan, Azure `gpt-5-mini` versi `2025-08-07` kini GA dengan
penamatan inferens berjadual pada **13 Julai 2027**. Tarikh itu melebihi tarikh semakan,
tetapi tidak menetapkan bila penyusutan pelanggan baharu bermula. OpenAI terus
mengumumkan penyusutan `gpt-5-mini` / `gpt-5-mini-2025-08-07` pada **11 Jun 2026**
dan menyenaraikan penutupan pada **11 Disember 2026**. Kedua-dua jadual tidak boleh saling menggantikan
antara satu sama lain. Model tujuan umum OpenAI yang aktif mempunyai notis penamatan minimum enam bulan, tertakluk pada pengecualian keselamatan
dan pematuhan; ini bukan jaminan/bahawa tiada penyusutan akan diumumkan.
Pemeriksaan awal baca sahaja tidak menemui sebarang pelaksanaan model. Selepas kelulusan berasingan,

7 permintaan teks dan 4 permintaan benaman berjaya
**dalam semakan langsung terhad menggunakan sementara** Azure
dan `gpt-6-luna` pelaksanaan. Satu `text-embedding-3-small` semakan ringkas **ialah** ujian kecil yang terhad tempohnya bagi tingkah laku terpilih, bukan pelaksanaan pelajaran yang lengkap. Kedua-dua
pelaksanaan sementara dipadam selepas ujian.
Semakan ini menguji resipi Lesson 06 tanpa kunci, pembantu terpilih Lesson 04

dan
perbandingan benaman Lesson 08, serta/prob API fungsi sembang yang kecil.
Semakan tersebut **tidak** mengesahkan semua laluan dalam sampel, keseluruhan buku nota, sampel TypeScript
atau keseluruhan kursus. Semakan pembantu buku nota menggunakan klien Entra ID
yang dibekalkan oleh pelaksana ujian, bukan sel persediaan berasaskan kunci. Persediaan berasaskan kunci
kekal tidak serasi dengan sumber yang menyahdayakan kunci API melainkan diubah suai secara berasingan.
Pastikan butiran akaun, sumber dan titik akhir sebenar dirahsiakan apabila berkongsi
hasil.

Gunakan [jadual penamatan Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [dasar kitar hayat](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst), dan [penyusutan OpenAI terus](https://developers.openai.com/api/docs/deprecations) secara bersama. Dasar standard Azure memulakan penyusutan selepas 12 bulan dan penamatan selepas 18 bulan, dengan pengecualian khusus penerbit. Jangan kira tarikh penyusutan tepat daripada rentetan versi model atau menganggap tarikh penamatan yang dilanjutkan turut memanjangkan akses pelanggan baharu.

Bagi Azure Luna, [pengumuman pelancaran GA rasmi](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) menetapkan **22 September 2026** secara berasingan daripada rentetan versi. Menambah dua belas bulan mengikut dasar memberikan **22 September 2027**. Ini ialah sempadan yang dikira berasaskan dasar, bukannya tarikh penyusutan khusus model yang diterbitkan secara berasingan. Kekalkan tarikh penamatan berjadual **11 Mac 2028** secara berasingan dan bukannya mengiranya semula. Komitmen dasar biasa merupakan bukti perancangan yang mencukupi untuk semakan ini; ia tidak menghapuskan had kapasiti serantau atau penamatan luar biasa yang didorong oleh keselamatan.

Azure mentakrifkan pelanggan sedia ada pada peringkat **langganan dan versi model yang tepat** : langganan itu mesti telah melaksanakan versi tersebut sebelum ini. Langganan baharu dalam penyewa yang sama tidak mewarisi akses. Hal ini penting untuk benaman: melaksanakan versi yang kini layak menyokong penggunaan berterusan sehingga tarikh penamatan berjadualnya, tetapi tidak menetapkan bila langganan baharu pelajar pada masa hadapan boleh mula melaksanakannya.

• **Semak pelaksanaan anda**: Periksa `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` dan setiap SKU dalam `deprecationDate` API [Models](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). [Pemetaan API dasar kitar hayat penuh](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) mentakrifkan dengan jelas `GenerallyAvailable` sebagai GA, `Deprecating` sebagai disusutkan tetapi masih berkhidmat kepada pelanggan sedia ada, dan `Deprecated` sebagai ditamatkan. Baca status dan tarikh secara bersama: `deprecation.inference` ialah sempadan penamatan inferens, bukannya permulaan penyusutan pelanggan baharu. Bandingkan dengan jadual semasa dan bezakan tarikh yang diterbitkan, sempadan berasaskan dasar dan tarikh yang belum dipastikan.
• **Semak permintaan**: Sahkan [sokongan Responses untuk](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [parameter penaakulan dan pensampelan](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst), serta [panduan migrasi GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). Contoh pendek kami menyahdayakan penaakulan supaya belanjawan token yang kecil dapat menghasilkan teks yang kelihatan. Jangan gantikan `max_tokens` dengan `max_output_tokens`.
• **Cuba contoh kecil**: Uji gesaan perwakilan, panggilan fungsi, benaman dan output imej pada pelaksanaan anda sendiri sebelum menjalankan seluruh pelajaran. Ujian sintaks setempat atau permintaan olok-olok tidak dapat membuktikan ketersediaan perkhidmatan, kualiti jawapan atau kos. Kad model [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) menyifatkannya sebagai pilihan yang menjimatkan kos; semak harga dan kuota sebenar penyedia anda.
• **Pastikan konfigurasi dirahsiakan**: Letakkan kunci dan titik akhir sebenar hanya dalam fail diabaikan anda `.env`. Gunakan ruang letak dalam kod sumber, tangkapan skrin dan output buku nota. Semak semula tarikh kitar hayat sebelum setiap pelaksanaan kursus dan pantau notis penyedia.

## Cipta `.env` fail

Kami mengandaikan bahawa anda telah membaca panduan di atas, mendaftar dengan penyedia yang berkaitan dan memperoleh kelayakan pengesahan yang diperlukan (API_KEY atau token). Bagi Azure OpenAI, kami juga mengandaikan bahawa anda mempunyai penggunaan Azure OpenAI Service yang sah (titik akhir) dengan sekurang-kurangnya satu model GPT yang digunakan untuk pelengkapan sembang.

Langkah seterusnya ialah mengkonfigurasi **pemboleh ubah persekitaran setempat** anda seperti berikut:

1. Cari dalam folder akar fail `.env.copy` yang sepatutnya mempunyai kandungan seperti ini:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Salin fail itu ke `.env` menggunakan arahan di bawah. Fail ini diabaikan oleh _git_, untuk memastikan rahsia kekal selamat.

   ```bash
   cp .env.copy .env
   ```

3. Isikan nilai (menggantikan ruang letak di sebelah kanan `=`) seperti yang diterangkan dalam bahagian seterusnya.

4. (Pilihan) Jika anda menggunakan GitHub Codespaces, anda boleh menyimpan pemboleh ubah persekitaran sebagai _rahsia Codespaces_ yang dikaitkan dengan repositori ini. Dalam keadaan itu, anda tidak perlu menyediakan fail .env setempat. **Walau bagaimanapun, ambil perhatian bahawa pilihan ini hanya berfungsi jika anda menggunakan GitHub Codespaces.** Anda masih perlu menyediakan fail .env jika anda menggunakan Docker Desktop.

## Isi `.env` fail

Mari kita lihat sepintas lalu nama pemboleh ubah untuk memahami maksudnya:

| Pemboleh ubah  | Perihalan  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Ini ialah token akses pengguna yang anda sediakan dalam profil anda |
| OPENAI_API_KEY | Ini ialah kunci kebenaran untuk menggunakan perkhidmatan bagi titik akhir bukan Azure OpenAI |
| OPENAI_IMAGE_MODEL | Penggantian syot kilat imej pilihan untuk skrip OpenAI langsung; semak kitar hayatnya secara berasingan daripada Azure |
| AZURE_OPENAI_API_KEY | Ini ialah kunci kebenaran untuk menggunakan perkhidmatan tersebut |
| AZURE_OPENAI_ENDPOINT | Ini ialah titik akhir yang digunakan bagi sumber Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Ini ialah _penjanaan teks_ titik akhir penggunaan model |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Ini ialah _pembenaman teks_ titik akhir penggunaan model |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Ini ialah nama penggunaan berasingan untuk _penjanaan imej_ yang digunakan oleh pelajaran 09 |
| AZURE_INFERENCE_ENDPOINT | Ini ialah titik akhir asas sumber Microsoft Foundry anda (cth. `https://<resource-name>.services.ai.azure.com`), digunakan untuk Microsoft Foundry Models. Contoh-contoh menambah `/openai/v1/` padanya |
| AZURE_INFERENCE_CREDENTIAL | Kunci API sumber untuk contoh Microsoft Foundry berasaskan kunci, hanya apabila dibenarkan |
| AZURE_INFERENCE_AUTH | Hanya contoh Python kendiri Pelajaran 06 membaca suis pilihan ini: `key` (lalai) atau `entra`. Ia tidak mengubah buku nota atau aplikasi lain. |
| AZURE_INFERENCE_CHAT_MODEL | Nama penggunaan untuk latihan suhu dan skrip resipi kendiri Pelajaran 06 yang menggunakan `gpt-6-luna` dengan penaakulan dilumpuhkan |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Nama penggunaan untuk pembenaman Pelajaran 20; gunakan model yang sama untuk dokumen dan pertanyaan |
| | |

Nota: Pemboleh ubah penggunaan Azure OpenAI mengasingkan model teks, pembenaman dan imej. Ikuti panduan model dan kitar hayat bagi setiap tugasan semasa menetapkannya; penggunaan teks tidak boleh menjana imej.

## Konfigurasikan Azure OpenAI: Dari Portal

> **Nota:** Azure OpenAI Service kini sebahagian daripada [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Sumber dan penggunaan masih dipaparkan dalam Azure Portal, tetapi pengurusan model harian (penggunaan, taman permainan, pemantauan) kini dilakukan dalam portal Foundry dan bukannya "Azure OpenAI Studio" kendiri yang lama.

Nilai titik akhir dan kunci Azure OpenAI boleh didapati dalam [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) jadi mari kita mulakan di sana.

1. Pergi ke [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Klik pilihan **Keys and Endpoint** dalam bar sisi (menu di sebelah kiri).
1. Klik **Show Keys** — anda sepatutnya melihat yang berikut: KEY 1, KEY 2 dan Endpoint.
1. Gunakan nilai KEY 1 untuk AZURE_OPENAI_API_KEY
1. Gunakan nilai Endpoint untuk AZURE_OPENAI_ENDPOINT

Seterusnya, kita memerlukan titik akhir bagi model tertentu yang telah kita gunakan.

1. Klik pilihan **Model deployments** dalam bar sisi (menu sebelah kiri) untuk sumber Azure OpenAI.
1. Pada halaman destinasi, klik **Go to Microsoft Foundry portal** (atau **Manage Deployments**, bergantung pada jenis sumber anda)

Ini akan membawa anda ke portal Microsoft Foundry, tempat kita akan mendapatkan nilai lain seperti yang diterangkan di bawah.

## Konfigurasikan Azure OpenAI: Dari portal Microsoft Foundry

1. Pergi ke [portal Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **daripada sumber anda** seperti yang diterangkan di atas.
1. Klik tab **Deployments** di (bar sisi sebelah kiri) untuk melihat model yang kini digunakan.
1. Jika model yang anda inginkan belum digunakan, gunakan **Deploy model** untuk menggunakannya daripada [katalog model](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Anda memerlukan model _penjanaan teks_ — gunakan **gpt-6-luna**, versi **2026-09-22**, selepas menyelesaikan pemeriksaan kitar hayat di atas.
1. Anda memerlukan model _pembenaman teks_ — kami mengesyorkan **text-embedding-3-small**

Sekarang kemas kini pemboleh ubah persekitaran supaya sepadan dengan _Nama penggunaan_ yang digunakan. Biasanya nama ini sama dengan nama model melainkan anda mengubahnya secara jelas. Jadi, sebagai contoh, anda mungkin mempunyai:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Jangan lupa simpan fail .env apabila selesai**. Kini anda boleh keluar daripada fail dan kembali kepada arahan untuk menjalankan buku nota.

## Konfigurasikan OpenAI: Dari Profil

Kunci API OpenAI anda boleh didapati dalam [akaun OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Jika anda belum mempunyai akaun, anda boleh mendaftar dan mencipta kunci API. Setelah mendapat kunci itu, anda boleh menggunakannya untuk mengisi pemboleh ubah `OPENAI_API_KEY` dalam fail `.env` .

## Konfigurasikan Hugging Face: Dari Profil

Token Hugging Face anda boleh didapati dalam profil di bawah [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Jangan siarkan atau kongsikannya kepada umum. Sebaliknya, cipta token baharu untuk projek ini dan salin token itu ke dalam fail `.env` di bawah pemboleh ubah `HUGGING_FACE_API_KEY` . _Nota:_ Dari segi teknikal, ini bukan kunci API tetapi digunakan untuk pengesahan, jadi kami mengekalkan konvensyen penamaan itu demi konsistensi.

## Konfigurasikan Microsoft Foundry Models: Dari Portal

> **Nota:** Microsoft Foundry Models menawarkan katalog model berbilang penyedia. Penggunaan tidak semestinya percuma: semak bil langganan, harga model dan kuota. Contoh kursus sedia ada menggunakan SDK OpenAI standard melalui `/openai/v1/` titik akhir sumber.

1. Pergi ke [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) dan cipta (atau buka) projek Foundry.
1. Layari [katalog model](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) dan gunakan `gpt-6-luna` versi `2026-09-22` di rantau dan jenis penggunaan yang disokong.
1. Salin **URL asas sumber** untuk `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, tanpa `/models` atau `/api/projects/...`.
1. Untuk contoh berasaskan kunci, dapatkan kunci sumber hanya jika organisasi anda membenarkan pengesahan kunci setempat, dan tetapkan/kepada `AZURE_INFERENCE_CREDENTIAL`. Jika kunci dilumpuhkan, gunakan contoh tanpa kunci di bawah dan bukannya mengubah tetapan keselamatan sumber. Contoh-contoh menambah `/openai/v1/`; setiap model masih memerlukan penggunaan tersendiri dan semakan keserasian.

### Pelajaran 06: penjanaan teks tanpa kunci

Contoh resipi [kendiri](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
menyokong **Microsoft Entra ID**, yang menggunakan identiti anda yang telah log masuk dan bukannya kunci model
yang disimpan. Ini membolehkan latihan resipi diteruskan pada sumber yang kuncinya dilumpuhkan. Contoh
lain masih memerlukan kunci yang didokumenkan; `githubmodels-*` suis ini tidak memindahkannya secara senyap.
Gunakan identiti yang mempunyai kebenaran untuk memanggil model, seperti

Cognitive Services **OpenAI User
pada skop sumber yang sesuai, dan ikuti** contoh permintaan tanpa kunci
[.](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Log masuk dengan `az login` jika perlu dan pilih langganan anda. Pentadbir
mesti mengurus sebarang akses yang tiada; contoh ini tidak mencipta peranan, sumber atau
penggunaan.

Dalam `.env`yang diabaikan oleh repositori, tetapkan:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Nilai pertama memilih kaedah pengesahan. Nilai kedua ialah alamat sumber, bukannya
alamat projek. Nilai ketiga ialah nama **penggunaan sedia ada**, yang mungkin berbeza
daripada nama model katalog. `AZURE_INFERENCE_CREDENTIAL` diabaikan dalam mod Entra.

Cipta persekitaran Python Pelajaran 06 yang berasingan seperti yang diterangkan dalam panduan persediaan setempat
kemudian jalankan arahan ini dari akar repositori:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Contoh ini menggunakan `AzureCliCredential` dan penyedia token yang boleh diperbaharui untuk skop
`https://cognitiveservices.azure.com/.default` . Ia membuat satu permintaan Responses yang dikenakan bayaran dengan had bajet output. Kekalkan tetapan lalai berasaskan kunci apabila
menggunakan persediaan kunci sedia ada yang dibenarkan. Pengesahan yang tidak sah akan gagal
secara jelas dan tidak beralih kepada identiti lain.
Pelajaran 17: persediaan ejen tanpa kunci

### Pelajaran 17

[menggunakan titik akhir](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) projek **dan bukannya URL asas sumber di atas. Ia memerlukan Python 3.12+
atau SDK .NET 8**, SDK (, penggunaan model dan identiti Entra dengan peranan
Foundry User)yang sebelum ini ialah **Azure AI User** pada skop
(yang sesuai. Penciptaan sumber dan **penggunaan**) memerlukan kebenaran tambahan.
Ikuti/panduan mula pantas sumber Foundry
. [Jalankan](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

, pilih langganan anda, kemudian salin `az login`milik Pelajaran 17
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ke dalam `.env` direktori pelajaran itu:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Pasang keperluan berpinkan bagi pelajaran itu dan bukannya menambah Agent Framework kepada persekitaran seluruh kursus. Contoh-contoh menggunakan
dalam Python dan `AzureCliCredential` dalam .NET. Bagi aplikasi yang digunakan, konfigurasi identiti
`DefaultAzureCredential` terurus secara jelas. Kunci API model atau kelayakan GitHub tidak diperlukan.
Luar talian

## Penyedia Setempat / Inferens pada peranti bermaksud model memproses gesaan pada komputer anda dan bukannya menghantarnya ke sumber awan. Ini berguna untuk meneroka model bahasa kecil, tetapi memasang masa jalan setempat tidak menjadikan setiap tugasan kursus serasi dengannya.

Mulakan dengan
diagnostik teks Pelajaran 19
pada mesin natif anda. Foundry Local memerlukan akses Internet untuk memuat turun model dan penyedia pelaksanaan pada kali pertama. CLI dan
API REST

masih dalam pratonton; tempoh sokongan enam bulan belum ditetapkan. [Objektif kursus](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
Status Foundry Local dalam semakan ini
Penjanaan teks asas dan gesaan ringkas [Diagnostik teks Phi yang dicache berjaya melalui CLI dan OpenAI Chat Completions; laluan pratonton pilihan sahaja.](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
Perbandingan suhu dalam pelajaran 04 [Satu respons setempat bukan latihan perbandingan atau pengesahan kualiti model. Laluan pensampelan GPT-6 awan kekal berasingan.](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
Pembenaman dan RAG dalam pelajaran 07

| Belum disahkan secara setempat. Semak model pembenaman sebenar dan jana semula semua vektor yang disimpan; sokongan penjanaan teks sahaja tidak mencukupi. | Penjanaan imej |
| --- | --- |
| penyuntingan dalam pelajaran 09 | Tiada makmal penjanaan imej setempat yang setara telah disahkan. Input imej pada model penglihatan bukanlah output imej. |
| Alat fungsi dan ejen terhos dalam pelajaran 11/06 | Belum disahkan secara setempat. Bendera katalog |
| tidak membuktikan bahawa panggilan alat berfungsi. Dalam semakan ini,/08/15/20 | mempunyai bendera itu, tetapi Foundry Local mengembalikan ralat pelayan apabila permintaan menyertakan alat fungsi. Tiada gelung alat setempat, perkhidmatan terhos atau ujian pengurusan keadaan yang berjaya. |
| SFT dalam pelajaran 18/Tidak disediakan oleh diagnostik teks setempat; jangan gantikan latihan dengan inferens. | Penjanaan Mistral dalam pelajaran 20 |
| Varian/17 | yang dimuat turun `supportsToolCalling` kira-kira 7 GB `mistral-nemo-12b-instruct-generic-cpu:1` menjawab satu gesaan ringkas dan satu terjemahan bahasa Sepanyol. Permintaan alat fungsinya gagal. Semakan ini tidak dapat mengesahkan perbandingan Large dan Small atau latihan RAG. |
| Alat Meta | penglihatan dalam pelajaran 21 |
| Tiada entri Meta | Llama dikembalikan oleh katalog setempat yang disemak. Tiada pengganti Foundry Local yang didakwa. `mistral-nemo-12b-instruct-generic-cpu:1` Ollama (ialah masa jalan setempat yang berasingan) yang dibincangkan dalam Pelajaran 19. Sokongan model dan kitar hayatnya memerlukan/semakan tersendiri; ia bukan pilihan sandaran yang diluluskan secara automatik untuk makmal Foundry yang disekat. |
| Kami mengandaikan bahawa anda telah membaca panduan di atas, mendaftar dengan penyedia yang berkaitan dan memperoleh kelayakan pengesahan yang diperlukan/atau token | . Bagi Azure OpenAI, kami juga mengandaikan bahawa anda mempunyai penggunaan Azure OpenAI Service yang sah/titik akhir |

[dengan sekurang-kurangnya satu model GPT yang digunakan untuk pelengkapan sembang.](https://ollama.com/?WT.mc_id=academic-105485-koreyst) Langkah seterusnya ialah mengkonfigurasi pemboleh ubah persekitaran setempat anda seperti berikut:
Cari dalam folder akar fail yang sepatutnya mempunyai kandungan seperti ini:
Salin fail itu ke

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->