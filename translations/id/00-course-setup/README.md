# Memulai Kursus Ini

Kami sangat antusias Anda memulai kursus ini dan melihat apa yang menginspirasi Anda untuk dibuat dengan AI Generatif!

Untuk memastikan keberhasilan Anda, halaman ini menjelaskan langkah-langkah penyiapan, persyaratan teknis, dan tempat mendapatkan bantuan jika diperlukan.

## Langkah-Langkah Penyiapan

Untuk mulai mengikuti kursus ini, Anda perlu menyelesaikan langkah-langkah berikut.

Pertama, pilih tempat **model** Anda akan dijalankan. Menjalankan Python di laptop Anda tidak
secara otomatis membuat pelajaran dapat digunakan secara offline: contoh cloud tetap mengirim permintaan ke
penyedia yang dikonfigurasi. Periksa [panduan penyedia dan siklus hidup](./03-providers.md?WT.mc_id=academic-105485-koreyst)
sebelum memilih model atau membayar penerapan.

| Tujuan Anda | Titik awal |
| --- | --- |
| Menggunakan model cloud Microsoft Foundry | Ikuti [penyiapan penyedia cloud](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Setiap model memerlukan penerapan, metode autentikasi yang diizinkan, dan pemeriksaan siklus hidup. |
| Menggunakan sumber daya Foundry dengan kunci API dinonaktifkan | Gunakan [contoh Python Lesson 06 tanpa kunci](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) atau penyiapan tersendiri Lesson 17. Contoh lain yang menggunakan kunci perlu disesuaikan; masuk melalui CLI saja tidak mengubah autentikasinya. |
| Memeriksa model yang diunduh di perangkat Anda sendiri | Ikuti [diagnostik teks Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Ini pemeriksaan pratinjau opsional, bukan pengganti lab cloud yang disetujui untuk enam bulan. Jalankan secara native, di luar Codespaces. |

### 1. Fork Repo Ini

[Fork seluruh repo ini](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ke akun GitHub Anda sendiri agar dapat mengubah kode apa pun dan menyelesaikan tantangan. Anda juga dapat [memberi bintang (🌟) pada repo ini](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) agar lebih mudah menemukan repo ini dan repo terkait.

### 2. Buat Codespace

Untuk menghindari masalah dependensi saat menjalankan kode, kami menyarankan Anda menjalankan kursus ini di [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Di fork Anda: **Code -> Codespaces -> New on main**

![Dialog yang menampilkan tombol untuk membuat codespace](../../../translated_images/id/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Tambahkan rahasia untuk contoh OpenAI

1. ⚙️ Ikon roda gigi -> Palet Perintah-> Codespaces : Kelola rahasia pengguna -> Tambahkan rahasia baru.
2. Nama OPENAI_API_KEY, tempelkan kunci Anda, lalu klik Save.

Untuk [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), lewati langkah kunci API ini. Contoh Python dan .NET-nya menggunakan autentikasi masuk Microsoft Entra ID dengan proyek Foundry. Ikuti penyiapan dependensi dan lingkungan khusus pelajaran tersebut, termasuk Python 3.12+ (disarankan 3.14.11) atau .NET 8 SDK atau versi lebih baru.

### 3. Apa selanjutnya?

| Saya ingin…          | Buka…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Mulai Lesson 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Bekerja secara offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Menyiapkan Penyedia LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Bertemu pelajar lain | [Bergabung dengan Discord kami](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Pemecahan Masalah


| Gejala                                   | Perbaikan                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Build kontainer macet > 10 menit            | **Codespaces ➜ “Bangun Ulang Kontainer”**                            |
| `python: command not found`               | Terminal tidak terhubung; klik **+** ➜ *bash*                    |
| `401 Unauthorized` dari OpenAI            | Salah / kedaluwarsa `OPENAI_API_KEY`                                |
| VS Code menampilkan “Dev container mounting…”   | Segarkan tab browser—Codespaces terkadang kehilangan koneksi   |
| Kernel notebook tidak ditemukan                   | Menu Notebook ➜ **Kernel ▸ Pilih Kernel ▸ Python 3**           |

   Sistem berbasis Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edit `.env` File**: Buka `.env` file di editor teks (misalnya VS Code, Notepad++, atau editor lainnya). Tambahkan baris berikut ke file, ganti placeholder dengan endpoint dan kunci Microsoft Foundry Models Anda yang sebenarnya (lihat [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) untuk mengetahui cara mendapatkannya):

   > **Catatan:** Gunakan [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) untuk model yang di-host. [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) menggunakan Microsoft Entra ID, bukan kunci API model; ikuti penyiapan khusus pelajaran tersebut.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Simpan File**: Simpan perubahan dan tutup editor teks.

5. **Instal `python-dotenv`**: Jika belum, Anda perlu menginstal `python-dotenv` paket untuk memuat variabel lingkungan dari `.env` file ke aplikasi Python Anda. Anda dapat menginstalnya menggunakan `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Muat Variabel Lingkungan di Skrip Python Anda**: Di skrip Python, gunakan `python-dotenv` paket untuk memuat variabel lingkungan dari `.env` file:

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

Selesai! Anda telah berhasil membuat `.env` file, menambahkan kredensial Microsoft Foundry Models, dan memuatnya ke aplikasi Python Anda.

## Cara Menjalankannya Secara Lokal di Komputer Anda

Untuk menjalankan contoh Python secara lokal, [instal Python 3.14.11](https://www.python.org/downloads/release/python-31411/) dan ikuti [panduan penyiapan lokal](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 adalah versi minimum untuk kursus ini. Lesson 17 memiliki dependensinya sendiri; alternatif .NET-nya memerlukan .NET 8 SDK atau versi lebih baru.

Selanjutnya, untuk menggunakan repositori ini, Anda perlu mengklonnya:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Setelah semuanya berhasil di-checkout, Anda dapat mulai!

## Langkah Opsional

### Menginstal Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) adalah penginstal ringan untuk memasang [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, serta beberapa paket.
Conda sendiri adalah pengelola paket yang memudahkan penyiapan dan peralihan di antara berbagai [**lingkungan virtual**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python dan paket. Conda juga berguna untuk memasang paket yang tidak tersedia melalui `pip`.

Anda dapat mengikuti [panduan instalasi MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) untuk menyiapkannya.

Setelah Miniconda terpasang, Anda perlu mengklon [repositori](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (jika belum melakukannya)

Gunakan file `.devcontainer/environment.yml` yang disediakan. File ini memilih versi Python terbaru
3.14 yang tersedia di kanal `defaults` Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Rilis Conda mungkin tertinggal dari Python.org. Untuk menggunakan rilis Python 3.14.11 yang persis,
ikuti opsi Python native di [panduan penyiapan lokal](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Untuk pelajaran yang memiliki file persyaratannya sendiri, buat lingkungan terpisah dan
instal persyaratan tersebut alih-alih mencampur tumpukan SDK.

Setelah itu, Anda dapat membuat lingkungan Conda dengan menjalankan perintah di bawah ini pada/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Lihat [panduan lingkungan Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) jika Anda mengalami masalah.

### Menggunakan Visual Studio Code dengan ekstensi dukungan Python

Kami menyarankan penggunaan editor [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) dengan ekstensi dukungan [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) yang terpasang untuk kursus ini. Namun, ini hanya rekomendasi dan bukan persyaratan mutlak

> **Catatan**: Dengan membuka repositori kursus di VS Code, Anda memiliki opsi untuk menyiapkan proyek di dalam kontainer. Ini karena adanya direktori [khusus `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) di dalam repositori kursus. Penjelasan lebih lanjut nanti.

> **Catatan**: Setelah Anda mengklon dan membuka direktori di VS Code, aplikasi akan otomatis menyarankan Anda untuk memasang ekstensi dukungan Python.

> **Catatan**: Jika VS Code menyarankan Anda untuk membuka kembali repositori di dalam kontainer, tolak permintaan tersebut agar dapat menggunakan versi Python yang terpasang secara lokal.

### Menggunakan Jupyter di Browser

Anda juga dapat mengerjakan proyek ini menggunakan lingkungan [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) langsung di browser. Jupyter klasik dan [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) menyediakan lingkungan pengembangan yang cukup nyaman dengan fitur seperti pelengkapan otomatis, penyorotan kode, dan sebagainya.

Untuk memulai Jupyter secara lokal, buka terminal/baris perintah, navigasikan ke direktori kursus, lalu jalankan:

```bash
jupyter notebook
```

atau

```bash
jupyterhub
```

Ini akan memulai instans Jupyter dan URL untuk mengaksesnya akan ditampilkan di jendela baris perintah.

Setelah mengakses URL tersebut, Anda akan melihat kerangka kursus dan dapat menavigasi ke file `*.ipynb` mana pun. Misalnya, `08-building-search-applications/python/oai-solution.ipynb`.

### Menjalankan di dalam kontainer

Alternatif untuk menyiapkan semuanya di komputer atau Codespace Anda adalah menggunakan [kontainer](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Folder `.devcontainer` khusus di dalam repositori kursus memungkinkan VS Code menyiapkan proyek di dalam kontainer. Di luar Codespaces, Anda perlu menginstal Docker. Terus terang, prosesnya cukup merepotkan, jadi kami hanya menyarankan cara ini bagi mereka yang berpengalaman menggunakan kontainer.

Salah satu cara terbaik untuk menjaga keamanan kunci API saat menggunakan GitHub Codespaces adalah menggunakan Codespace Secrets. Silakan ikuti [panduan pengelolaan rahasia Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) untuk mengetahui lebih lanjut.


## Pelajaran dan Persyaratan Teknis

Kursus ini memiliki pelajaran “Learn” yang menjelaskan konsep AI Generatif dan pelajaran “Build” dengan contoh kode langsung dalam **Python** dan **TypeScript** jika memungkinkan.

Banyak pelajaran pemrograman menggunakan Azure OpenAI di Microsoft Foundry. Anda memerlukan langganan Azure
, penerapan model yang memenuhi syarat, dan metode autentikasi yang didukung
oleh contoh tersebut. Akses model, wilayah, kuota, dan siklus hidup berbeda-beda. Ikuti
[penyiapan penyedia](./03-providers.md?WT.mc_id=academic-105485-koreyst) alih-alih
menganggap bahwa setiap sumber daya mengizinkan kunci API atau setiap model katalog dapat diterapkan.

Setiap pelajaran pemrograman juga menyertakan file `README.md` yang memungkinkan Anda melihat kode dan hasilnya tanpa menjalankan apa pun.

## Menggunakan Azure OpenAI Service untuk Pertama Kalinya

Jika ini pertama kalinya Anda menggunakan Azure OpenAI Service, ikuti panduan ini tentang cara [membuat dan menerapkan sumber daya Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Menggunakan OpenAI API untuk Pertama Kalinya

Jika ini pertama kalinya Anda menggunakan OpenAI API, ikuti panduan tentang cara [membuat dan menggunakan antarmuka.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Bertemu Pelajar Lain

Kami telah membuat kanal di server [AI Community Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) resmi kami untuk bertemu pelajar lain. Ini cara yang bagus untuk membangun jaringan dengan wirausahawan, pengembang, pelajar, dan siapa pun yang ingin meningkatkan kemampuan dalam AI Generatif.

[![Bergabung dengan kanal Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Tim proyek juga akan berada di server Discord ini untuk membantu para pelajar.

## Berkontribusi

Kursus ini merupakan inisiatif sumber terbuka. Jika Anda melihat bagian yang perlu diperbaiki atau menemukan masalah, silakan buat [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) atau laporkan [masalah GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Tim proyek akan memantau semua kontribusi. Berkontribusi pada proyek sumber terbuka adalah cara yang luar biasa untuk membangun karier di bidang AI Generatif.

Sebagian besar kontribusi mengharuskan Anda menyetujui Contributor License Agreement (CLA) yang menyatakan bahwa Anda memiliki hak untuk memberikan, dan benar-benar memberikan, kepada kami hak untuk menggunakan kontribusi Anda. Untuk detailnya, kunjungi [situs CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Penting: saat menerjemahkan teks di repo ini, pastikan Anda tidak menggunakan terjemahan mesin. Kami akan memverifikasi terjemahan melalui komunitas, jadi silakan menjadi sukarelawan untuk menerjemahkan hanya ke bahasa yang Anda kuasai.

Saat mengirimkan pull request, bot CLA akan otomatis menentukan apakah Anda perlu memberikan CLA dan memberi label yang sesuai pada PR (misalnya label, komentar). Cukup ikuti petunjuk yang diberikan bot. Anda hanya perlu melakukannya sekali untuk semua repositori kami yang menggunakan CLA.

Proyek ini telah mengadopsi [Kode Etik Sumber Terbuka Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Untuk informasi lebih lanjut, baca FAQ Kode Etik atau hubungi [Email opencode](mailto:opencode@microsoft.com) jika ada pertanyaan atau komentar tambahan.

## Mari Kita Mulai

Sekarang setelah Anda menyelesaikan langkah-langkah yang diperlukan untuk menuntaskan kursus ini, mari kita mulai dengan mendapatkan sebuah [pengantar tentang AI Generatif dan LLMs](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->