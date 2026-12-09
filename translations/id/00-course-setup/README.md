# Memulai Kursus Ini

Kami sangat senang Anda akan memulai kursus ini dan melihat apa yang akan menginspirasi Anda untuk membangun dengan AI Generatif!

Untuk memastikan keberhasilan Anda, halaman ini menjelaskan langkah-langkah penyiapan, persyaratan teknis, dan tempat mendapatkan bantuan jika diperlukan.

## Langkah-Langkah Penyiapan

Untuk mulai mengikuti kursus ini, Anda perlu menyelesaikan langkah-langkah berikut.

### 1. Fork Repo Ini

[Fork seluruh repo ini](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ke akun GitHub Anda sendiri agar dapat mengubah kode apa pun dan menyelesaikan tantangan. Anda juga dapat [memberi bintang (🌟) pada repo ini](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) agar lebih mudah menemukan repo ini dan repo terkait.

### 2. Buat codespace

Untuk menghindari masalah dependensi saat menjalankan kode, kami menyarankan agar Anda menjalankan kursus ini di [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Di fork Anda: **Code -> Codespaces -> New on main**

![Dialog yang menampilkan tombol untuk membuat codespace](../../../translated_images/id/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Tambahkan secret untuk contoh OpenAI

1. ⚙️ Ikon roda gigi -> Command Pallete-> Codespaces : Manage user secret -> Add a new secret.
2. Beri nama OPENAI_API_KEY, tempel kunci Anda, lalu Simpan.

Untuk [Pelajaran 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), lewati langkah kunci API ini. Contoh Python dan .NET-nya menggunakan proses masuk Microsoft Entra ID dengan proyek Foundry. Ikuti penyiapan dependensi dan lingkungan khusus pelajaran tersebut, termasuk Python 3.11+ atau .NET 8 SDK atau versi yang lebih baru.

### 3.  Apa selanjutnya?

| Saya ingin…          | Buka…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Mulai Pelajaran 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Bekerja offline        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Menyiapkan Penyedia LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Bertemu pelajar lain | [Bergabung dengan Discord kami](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Pemecahan Masalah


| Gejala                                   | Solusi                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Pembuatan kontainer macet > 10 menit            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | Terminal tidak tersambung; klik **+** ➜ *bash*                    |
| `401 Unauthorized` dari OpenAI            | `OPENAI_API_KEY` salah / kedaluwarsa                                |
| VS Code menampilkan “Dev container mounting…”   | Muat ulang tab browser—Codespaces terkadang kehilangan koneksi   |
| Kernel notebook tidak ada                   | Menu Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Sistem berbasis Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edit File `.env`**: Buka file `.env` di editor teks (misalnya, VS Code, Notepad++, atau editor lainnya). Tambahkan baris berikut ke file tersebut, ganti placeholder dengan endpoint dan kunci Microsoft Foundry Models Anda yang sebenarnya (lihat [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) untuk mengetahui cara mendapatkannya):

   > **Catatan:** Gunakan [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) untuk model yang dihosting. [Pelajaran 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) menggunakan Microsoft Entra ID, bukan kunci API model; ikuti penyiapan khusus pelajaran tersebut.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Simpan File**: Simpan perubahan dan tutup editor teks.

5. **Instal `python-dotenv`**: Jika belum melakukannya, Anda perlu menginstal paket `python-dotenv` untuk memuat variabel lingkungan dari file `.env` ke aplikasi Python Anda. Anda dapat menginstalnya menggunakan `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Muat Variabel Lingkungan di Skrip Python Anda**: Di skrip Python Anda, gunakan paket `python-dotenv` untuk memuat variabel lingkungan dari file `.env`:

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

Selesai! Anda berhasil membuat file `.env`, menambahkan kredensial Microsoft Foundry Models, dan memuatnya ke aplikasi Python Anda.

## Cara Menjalankannya Secara Lokal di Komputer Anda

Untuk menjalankan contoh Python secara lokal, [instal Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) dan periksa persyaratan pelajaran Anda. Pelajaran 17 memerlukan Python 3.11+ dan dependensinya sendiri; alternatif .NET-nya memerlukan .NET 8 SDK atau versi yang lebih baru.

Untuk menggunakan repositori ini, Anda perlu mengklonnya:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Setelah semua siap, Anda dapat memulai!

## Langkah-Langkah Opsional

### Menginstal Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) adalah penginstal ringan untuk menginstal [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, serta beberapa paket.
Conda sendiri adalah pengelola paket yang memudahkan penyiapan dan peralihan di antara berbagai [**lingkungan virtual**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) dan paket Python. Conda juga berguna untuk menginstal paket yang tidak tersedia melalui `pip`.

Anda dapat mengikuti [panduan instalasi MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) untuk menyiapkannya.

Setelah Miniconda terinstal, Anda perlu mengklon [repositori](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (jika belum melakukannya)

Selanjutnya, Anda perlu membuat lingkungan virtual. Untuk melakukannya dengan Conda, buat file lingkungan baru (_environment.yml_). Jika Anda mengikuti kursus ini menggunakan Codespaces, buat file ini di dalam direktori `.devcontainer`, yaitu `.devcontainer/environment.yml`.

Isi file lingkungan Anda dengan cuplikan di bawah ini:

```yml
name: <environment-name>
channels:
  - defaults
  - microsoft
dependencies:
  - python=<python-version>
  - openai
  - python-dotenv
  - pip
  - pip:
      - azure-ai-ml
```

Jika Anda mengalami kesalahan saat menggunakan conda, Anda dapat menginstal Pustaka AI Microsoft secara manual menggunakan perintah berikut di terminal.

```
conda install -c microsoft azure-ai-ml
```

File lingkungan tersebut menentukan dependensi yang kita perlukan. `<environment-name>` merujuk pada nama yang ingin Anda gunakan untuk lingkungan Conda, dan `<python-version>` adalah versi Python yang ingin Anda gunakan. Untuk Pelajaran 17, pilih `3.11` atau versi yang lebih baru dan instal persyaratan khusus pelajarannya, alih-alih hanya mengandalkan lingkungan umum ini.

Setelah selesai, Anda dapat membuat lingkungan Conda dengan menjalankan perintah di bawah ini pada baris perintah/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Lihat [panduan lingkungan Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) jika Anda mengalami masalah.

### Menggunakan Visual Studio Code dengan ekstensi dukungan Python

Untuk kursus ini, kami menyarankan penggunaan editor [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) dengan [ekstensi dukungan Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) terinstal. Namun, ini hanya saran dan bukan persyaratan mutlak

> **Catatan**: Dengan membuka repositori kursus di VS Code, Anda memiliki opsi untuk menyiapkan proyek di dalam kontainer. Ini karena adanya direktori [khusus `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) di dalam repositori kursus. Penjelasan lebih lanjut nanti.

> **Catatan**: Setelah Anda mengklon dan membuka direktori di VS Code, aplikasi akan otomatis menyarankan Anda untuk menginstal ekstensi dukungan Python.

> **Catatan**: Jika VS Code menyarankan Anda untuk membuka kembali repositori di dalam kontainer, tolak permintaan ini agar dapat menggunakan versi Python yang terinstal secara lokal.

### Menggunakan Jupyter di Browser

Anda juga dapat mengerjakan proyek menggunakan [lingkungan Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) langsung di browser. Jupyter klasik maupun [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) menyediakan lingkungan pengembangan yang cukup nyaman dengan fitur seperti pelengkapan otomatis, penyorotan kode, dan sebagainya.

Untuk memulai Jupyter secara lokal, buka terminal/baris perintah, navigasikan ke direktori kursus, lalu jalankan:

```bash
jupyter notebook
```

atau

```bash
jupyterhub
```

Ini akan memulai instans Jupyter dan URL untuk mengaksesnya akan ditampilkan di jendela baris perintah.

Setelah mengakses URL tersebut, Anda akan melihat ikhtisar kursus dan dapat menavigasi ke file `*.ipynb` mana pun. Misalnya, `08-building-search-applications/python/oai-solution.ipynb`.

### Menjalankan di dalam kontainer

Alternatif untuk menyiapkan semuanya di komputer atau Codespace Anda adalah menggunakan [kontainer](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Folder khusus `.devcontainer` di dalam repositori kursus memungkinkan VS Code menyiapkan proyek di dalam kontainer. Di luar Codespaces, cara ini memerlukan instalasi Docker dan sejujurnya membutuhkan sedikit usaha, jadi kami hanya menyarankannya bagi mereka yang berpengalaman menggunakan kontainer.

Salah satu cara terbaik untuk menjaga keamanan kunci API saat menggunakan GitHub Codespaces adalah dengan menggunakan Codespace Secrets. Silakan ikuti panduan [manajemen secrets Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) untuk mempelajari lebih lanjut.


## Pelajaran dan Persyaratan Teknis

Kursus ini memiliki pelajaran "Belajar" yang menjelaskan konsep AI Generatif dan pelajaran "Membangun" dengan contoh kode praktik langsung dalam **Python** dan **TypeScript** jika memungkinkan.

Untuk pelajaran pemrograman, kami menggunakan Azure OpenAI di Microsoft Foundry. Anda memerlukan langganan Azure dan kunci API. Akses terbuka—tidak perlu mengajukan permohonan—sehingga Anda dapat [membuat sumber daya Microsoft Foundry dan menerapkan model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) untuk mendapatkan endpoint dan kunci Anda.

Setiap pelajaran pemrograman juga menyertakan file `README.md` tempat Anda dapat melihat kode dan hasilnya tanpa menjalankan apa pun.

## Menggunakan Azure OpenAI Service untuk pertama kalinya

Jika ini pertama kalinya Anda menggunakan Azure OpenAI Service, ikuti panduan ini untuk [membuat dan menerapkan sumber daya Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Menggunakan OpenAI API untuk pertama kalinya

Jika ini pertama kalinya Anda menggunakan OpenAI API, ikuti panduan tentang cara [membuat dan menggunakan Antarmuka.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Bertemu Pelajar Lain

Kami telah membuat kanal di [server Discord Komunitas AI resmi](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) untuk bertemu dengan pelajar lain. Ini cara yang bagus untuk menjalin relasi dengan wirausahawan, pembangun, pelajar, dan siapa pun yang ingin meningkatkan kemampuan di bidang AI Generatif.

[![Bergabung dengan kanal discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Tim proyek juga akan hadir di server Discord ini untuk membantu para pelajar.

## Berkontribusi

Kursus ini adalah inisiatif sumber terbuka. Jika Anda melihat area yang dapat ditingkatkan atau masalah, silakan buat [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) atau laporkan [masalah GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Tim proyek akan memantau semua kontribusi. Berkontribusi pada sumber terbuka adalah cara yang luar biasa untuk membangun karier Anda di bidang AI Generatif.

Sebagian besar kontribusi mengharuskan Anda menyetujui Contributor License Agreement (CLA) yang menyatakan bahwa Anda memiliki hak untuk memberikan, dan benar-benar memberikan, hak kepada kami untuk menggunakan kontribusi Anda. Untuk detailnya, kunjungi [situs web CLA, Contributor License Agreement](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Penting: saat menerjemahkan teks di repo ini, pastikan Anda tidak menggunakan terjemahan mesin. Kami akan memverifikasi terjemahan melalui komunitas, jadi silakan hanya menjadi sukarelawan untuk bahasa yang Anda kuasai.

Saat Anda mengirimkan pull request, bot CLA akan secara otomatis menentukan apakah Anda perlu memberikan CLA dan menambahkan penanda yang sesuai pada PR (misalnya, label, komentar). Cukup ikuti petunjuk yang diberikan bot. Anda hanya perlu melakukannya sekali untuk semua repositori yang menggunakan CLA kami.

Proyek ini telah mengadopsi [Kode Etik Sumber Terbuka Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Untuk informasi lebih lanjut, baca FAQ Kode Etik atau hubungi [Email opencode](mailto:opencode@microsoft.com) jika ada pertanyaan atau komentar tambahan.

## Mari Kita Mulai

Setelah menyelesaikan langkah-langkah yang diperlukan untuk mengikuti kursus ini, mari kita mulai dengan mempelajari [pengantar AI Generatif dan LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->