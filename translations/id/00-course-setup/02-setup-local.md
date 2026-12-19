# Penyiapan Lokal 🖥️

**Gunakan panduan ini jika Anda lebih suka menjalankan semuanya di laptop sendiri.**   
Ada dua pilihan: **(A) Python native + lingkungan virtual** atau **(B) Dev Container VS Code dengan Docker**.  
Pilih yang terasa lebih mudah—keduanya menyajikan materi yang sama.

**Kode lokal dan inferensi lokal adalah hal yang berbeda.** Opsi di bawah ini memasang
perangkat kursus di komputer Anda; contoh cloud tetap memerlukan penyedia terkait. Untuk inferensi
di perangkat, gunakan lingkungan native dan [diagnostik Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces tidak dapat mengakses alamat loopback laptop Anda, dan
`localhost` mengacu pada container tersebut, bukan mesin host.

## 1. Prasyarat

| Alat               | Versi / Catatan                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) direkomendasikan; minimal Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) untuk contoh TypeScript pada pelajaran 6–9 dan 11 |
| **Git**            | Terbaru (disertakan dengan Xcode / Git untuk Windows / manajer paket Linux)                   |
| **VS Code**        | Opsional, tetapi direkomendasikan <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Hanya* untuk Opsi B. Instalasi gratis: <https://docs.docker.com/desktop/>                |

> 💡 **Tips** – Verifikasi alat melalui terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Untuk contoh TypeScript, periksa `node --version` sebelum memasang dependensi. Di setiap direktori contoh, jalankan `npm ci`, `npm run build`, dan `npm start`. Gunakan compiler TypeScript 5 yang disertakan: contoh-contoh ini menggunakan `ts-node`, yang memerlukan API compiler yang tidak tersedia di TypeScript 7.

Python 3.14 menerima perbaikan bug dan keamanan dari proyek Python. Python
3.12 dan 3.13 tetap didukung untuk perbaikan keamanan, tetapi bukan titik awal
yang direkomendasikan untuk lingkungan baru. Periksa [status versi Python](https://devguide.python.org/versions/)
saat memilih interpreter.

Mulailah dengan versi yang direkomendasikan, jangan berasumsi bahwa rilis Python yang lebih baru
memiliki paket untuk setiap pelajaran. Secara khusus, pustaka FAISS yang digunakan di Pelajaran 20
memerlukan build yang sesuai dengan versi Python dan sistem operasi Anda.

## 2. Opsi A – Python Native (tercepat)

### Langkah 1 Klon repo ini

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Langkah 2 Buat & aktifkan lingkungan virtual

Pertama, jalankan `python --version` untuk memeriksa interpreter yang digunakan terminal Anda.
Jika Anda meningkatkan versi lingkungan yang sudah ada, buat lingkungan baru dengan instalasi
Python yang lebih baru, alih-alih menyalin lingkungan lama. Lingkungan virtual
memisahkan paket kursus ini dari proyek lain.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Awalan prompt kini seharusnya menampilkan (.venv)—artinya Anda berada di dalam lingkungan tersebut.

### Langkah 3 Pasang dependensi

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Jika suatu pelajaran memiliki file `requirements.txt`tersendiri, buat lingkungan virtual terpisah
untuk pelajaran tersebut dan pasang file itu. Dengan begitu, versi SDK tetap selaras;
misalnya, Pelajaran 17 menggunakan tumpukan Agent Framework dengan versi yang dikunci secara terpisah.

Lanjutkan ke Bagian 3 tentang [kunci API](#3-add-your-api-keys)

## 2. Opsi B – Dev Container VS Code (Docker)

Repositori dan kursus ini disiapkan dengan [container pengembangan](https://containers.dev?WT.mc_id=academic-105485-koreyst) yang menyediakan alat .NET, Node.js, dan Java dari image Universal serta memilih Python 3.14.11. Konfigurasinya ada di `.devcontainer/devcontainer.json`. Saat membuka notebook, pilih kernel **Python (kursus GenAI)** .

>**Mengapa memilih ini?**
>Lingkungannya identik dengan Codespaces; tidak ada pergeseran dependensi.

### Langkah 0 Pasang komponen tambahan

Docker Desktop – pastikan ```docker --version``` berfungsi.
Ekstensi VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Langkah 1 Buka repo di VS Code

File ▸ Buka Folder… → generative-ai-for-beginners

VS Code mendeteksi .devcontainer/ dan menampilkan prompt.

### Langkah 2 Buka ulang di dalam container

Klik “Buka Ulang di Container”. Build pertama dapat memerlukan beberapa menit sementara Python dan paket kursus dipasang.
Saat prompt terminal muncul, Anda berada di dalam container.

## 2. Opsi C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) adalah installer ringan untuk memasang [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, serta beberapa paket.
Conda sendiri adalah manajer paket yang memudahkan penyiapan dan perpindahan di antara berbagai lingkungan Python [**virtual**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) serta paket. Conda juga berguna untuk memasang paket yang tidak tersedia melalui `pip`.

### Langkah 0 Pasang Miniconda

Ikuti [panduan instalasi MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) untuk menyiapkannya.

```bash
conda --version
```

### Langkah 1 Buat lingkungan virtual

Gunakan file `.devcontainer/environment.yml` yang disediakan dari root repositori.

### Langkah 2 Isi file lingkungan Anda

File ini memilih patch Python 3.14 terbaru yang tersedia di kanal `defaults`
Conda. Paket Conda mungkin tersedia lebih lambat daripada rilis Python.org; gunakan Opsi A
jika Anda memerlukan interpreter Python 3.14.11 yang persis saat ini.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Langkah 3 Buat lingkungan Conda Anda

Jalankan perintah di bawah ini di terminal/baris perintah

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Lihat panduan [lingkungan Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) jika mengalami masalah.

## 2. Opsi D – Jupyter Klasik / Jupyter Lab (di browser)

> **Untuk siapa ini?**  
> Siapa pun yang menyukai antarmuka Jupyter klasik atau ingin menjalankan notebook tanpa VS Code.  

### Langkah 1 Pastikan Jupyter terpasang

Untuk memulai Jupyter secara lokal, buka terminal/baris perintah, pindah ke direktori kursus, lalu jalankan:

```bash
jupyter notebook
```

atau

```bash
jupyterhub
```

Perintah ini akan memulai instans Jupyter dan URL untuk mengaksesnya akan ditampilkan di jendela baris perintah.

Setelah membuka URL, Anda akan melihat garis besar kursus dan dapat membuka file apa pun `*.ipynb` . Misalnya, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Tambahkan Kunci API Anda

Menjaga keamanan kunci API penting saat membangun aplikasi apa pun. Sebaiknya jangan menyimpan kunci API langsung di kode. Mengirim detail tersebut ke repositori publik dapat menimbulkan masalah keamanan dan bahkan biaya tak diinginkan jika disalahgunakan.
Berikut panduan langkah demi langkah untuk membuat file `.env` bagi Python dan menambahkan kredensial Microsoft Foundry Models Anda:

> **Catatan:** Bagian ini mengonfigurasi contoh [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) yang menggunakan kunci. Jika sumber daya Anda menonaktifkan kunci API, jangan aktifkan kunci hanya untuk kursus ini: gunakan penyiapan [Pelajaran 06 tanpa kunci](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) atau [Pelajaran 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Foundry Local tidak memerlukan kunci cloud, tetapi pengunduhan model awal/memerlukan koneksi jaringan, dan masa dukungan pratinjaunya belum dipastikan.

1. **Buka Direktori Proyek Anda**: Buka terminal atau prompt perintah, lalu pindah ke direktori root proyek tempat Anda ingin membuat `.env` file.

   ```bash
   cd path/to/your/project
   ```

2. **Buat `.env` File**: Gunakan editor teks pilihan Anda untuk membuat file baru bernama `.env`. Jika menggunakan baris perintah, Anda dapat menggunakan `touch` (di sistem berbasis Unix) atau `echo` (di Windows):

   Sistem berbasis Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edit `.env` File**: Buka file `.env` di editor teks (misalnya VS Code, Notepad++, atau editor lainnya). Tambahkan baris berikut ke file, lalu ganti placeholder dengan endpoint proyek dan kunci API Microsoft Foundry Anda yang sebenarnya:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Simpan File**: Simpan perubahan dan tutup editor teks.

5. **Pasang `python-dotenv`**: Jika belum melakukannya, Anda perlu memasang paket `python-dotenv` untuk memuat variabel lingkungan dari file `.env` ke aplikasi Python Anda. Anda dapat memasangnya menggunakan `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Muat Variabel Lingkungan dalam Skrip Python Anda**: Di skrip Python, gunakan paket `python-dotenv` untuk memuat variabel lingkungan dari file `.env` :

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

Selesai! Anda berhasil membuat file `.env` , menambahkan kredensial Microsoft Foundry Models, dan memuatnya ke aplikasi Python Anda.

🔐 Jangan pernah mengirim .env ke repositori—file ini sudah tercantum di .gitignore.
Petunjuk lengkap untuk penyedia tersedia di [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Apa selanjutnya?

| Saya ingin…          | Buka…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Mulai Pelajaran 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Siapkan Penyedia LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Bertemu dengan peserta lain | [Bergabung ke Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Pemecahan Masalah

| Gejala                                   | Solusi                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Tambahkan Python ke PATH atau buka ulang terminal setelah instalasi            |
| `pip` tidak dapat membangun wheel (Windows)       | `pip install --upgrade pip setuptools wheel` lalu coba lagi.        |
| `ModuleNotFoundError: dotenv`             | Jalankan `pip install -r requirements.txt` (lingkungan tidak terpasang).   |
| Build Docker gagal *Ruang disk habis*        | Docker Desktop ▸ *Pengaturan* ▸ *Sumber Daya* → tambah ukuran disk. |
| VS Code terus meminta untuk membuka ulang         | Mungkin kedua Opsi sedang aktif; pilih salah satu (venv **atau** container)|
| Kesalahan 401 OpenAI / kesalahan 429                   | Periksa nilai `OPENAI_API_KEY` value / batas laju permintaan.             |
| Conda tidak dapat menemukan versi Python yang diminta    | Periksa versi yang tersedia di kanal terpilih, atau gunakan Opsi A untuk rilis Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->