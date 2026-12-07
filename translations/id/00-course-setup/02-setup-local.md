# Penyiapan Lokal 🖥️

**Gunakan panduan ini jika Anda lebih suka menjalankan semuanya di laptop sendiri.**   
Ada dua pilihan: **(A) Python native + virtual-env** atau **(B) Dev Container VS Code dengan Docker**.  
Pilih mana pun yang terasa lebih mudah—keduanya akan membawa Anda ke pelajaran yang sama.

## 1.  Prasyarat

| Alat               | Versi / Catatan                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (dapatkan dari <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) untuk contoh TypeScript di pelajaran 6-9 dan 11 |
| **Git**            | Terbaru (disertakan dengan Xcode / Git for Windows / pengelola paket Linux)                   |
| **VS Code**        | Opsional, tetapi disarankan <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Hanya* untuk Opsi B. Instalasi gratis: <https://docs.docker.com/desktop/>                |

> 💡 **Kiat** – Verifikasi alat di terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Untuk contoh TypeScript, periksa `node --version` sebelum menginstal dependensi. Di setiap direktori contoh, jalankan `npm ci`, `npm run build`, dan `npm start`. Tetap gunakan compiler TypeScript 5 yang disertakan: contoh-contoh ini menggunakan `ts-node`, yang memerlukan API compiler yang tidak tersedia di TypeScript 7.

## 2.  Opsi A – Python Native (paling cepat)

### Langkah 1  Kloning repositori ini

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Langkah 2 Buat & aktifkan lingkungan virtual

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Prompt kini seharusnya diawali dengan (.venv)—artinya Anda berada di dalam env.

### Langkah 3 Instal dependensi

```bash
pip install -r requirements.txt
```

Lanjutkan ke Bagian 3 tentang [kunci API](#3-add-your-api-keys)

## 2. Opsi B – Dev Container VS Code (Docker)

Kami menyiapkan repositori dan kursus ini dengan [kontainer pengembangan](https://containers.dev?WT.mc_id=academic-105485-koreyst) yang memiliki runtime Universal yang mendukung pengembangan Python3, .NET, Node.js, dan Java. Konfigurasi terkait ditentukan dalam berkas `devcontainer.json` yang terletak di folder `.devcontainer/` pada root repositori ini.

>**Mengapa memilih ini?**
>Lingkungannya identik dengan Codespaces; tidak ada pergeseran dependensi.

### Langkah 0 Instal komponen tambahan

Docker Desktop – pastikan ```docker --version``` berfungsi.
Ekstensi VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Langkah 1 Buka repositori di VS Code

File ▸ Open Folder…  → generative-ai-for-beginners

VS Code mendeteksi .devcontainer/ dan menampilkan prompt.

### Langkah 2 Buka kembali di kontainer

Klik “Reopen in Container”. Docker membangun image (≈ 3 menit untuk pertama kali).
Saat prompt terminal muncul, Anda berada di dalam kontainer.

## 2.  Opsi C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) adalah installer ringan untuk menginstal [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python, serta beberapa paket.
Conda sendiri adalah pengelola paket yang memudahkan penyiapan dan peralihan di antara berbagai [**lingkungan virtual**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python dan paket. Conda juga berguna untuk menginstal paket yang tidak tersedia melalui `pip`.

### Langkah 0  Instal Miniconda

Ikuti [panduan instalasi MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) untuk menyiapkannya.

```bash
conda --version
```

### Langkah 1 Buat lingkungan virtual

Buat berkas lingkungan baru (*environment.yml*). Jika Anda mengikuti langkah-langkah ini menggunakan Codespaces, buat berkas tersebut di dalam direktori `.devcontainer`, yaitu `.devcontainer/environment.yml`.

### Langkah 2  Isi berkas lingkungan Anda

Tambahkan cuplikan berikut ke  `environment.yml`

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

### Langkah 3 Buat lingkungan Conda Anda

Jalankan perintah di bawah ini pada baris perintah/terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Lihat [panduan lingkungan Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) jika Anda mengalami masalah.

## 2  Opsi D – Jupyter Klasik / Jupyter Lab (di browser)

> **Untuk siapa ini?**  
> Siapa pun yang menyukai antarmuka Jupyter klasik atau ingin menjalankan notebook tanpa VS Code.  

### Langkah 1  Pastikan Jupyter telah terinstal

Untuk memulai Jupyter secara lokal, buka terminal/baris perintah, buka direktori kursus, lalu jalankan:

```bash
jupyter notebook
```

atau

```bash
jupyterhub
```

Ini akan memulai instans Jupyter dan URL untuk mengaksesnya akan ditampilkan di jendela baris perintah.

Setelah mengakses URL tersebut, Anda akan melihat garis besar kursus dan dapat membuka file `*.ipynb` mana pun. Misalnya, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Tambahkan Kunci API Anda

Menjaga keamanan kunci API Anda penting saat membangun aplikasi jenis apa pun. Kami menyarankan agar Anda tidak menyimpan kunci API secara langsung di dalam kode. Mengirimkan detail tersebut ke repositori publik dapat menimbulkan masalah keamanan dan bahkan biaya yang tidak diinginkan jika disalahgunakan oleh pihak jahat.
Berikut panduan langkah demi langkah untuk membuat berkas `.env` bagi Python dan menambahkan kredensial Microsoft Foundry Models Anda:

> **Catatan:** Panduan ini menggunakan [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Pelajaran 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) memerlukan Python 3.11+ dan menggunakan autentikasi Microsoft Entra ID, bukan kunci API model; ikuti penyiapan khusus di pelajaran tersebut. Ingin bekerja sepenuhnya secara offline? Lihat [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Buka Direktori Proyek Anda**: Buka terminal atau prompt perintah, lalu buka direktori root proyek tempat Anda ingin membuat berkas `.env`.

   ```bash
   cd path/to/your/project
   ```

2. **Buat Berkas `.env`**: Gunakan editor teks pilihan Anda untuk membuat berkas baru bernama `.env`. Jika Anda menggunakan baris perintah, Anda dapat menggunakan `touch` (di sistem berbasis Unix) atau `echo` (di Windows):

   Sistem berbasis Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edit Berkas `.env`**: Buka berkas `.env` di editor teks (misalnya, VS Code, Notepad++, atau editor lainnya). Tambahkan baris berikut ke dalam berkas, lalu ganti placeholder dengan endpoint proyek dan kunci API Microsoft Foundry Anda yang sebenarnya:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Simpan Berkas**: Simpan perubahan, lalu tutup editor teks.

5. **Instal `python-dotenv`**: Jika belum, Anda perlu menginstal paket `python-dotenv` untuk memuat variabel lingkungan dari berkas `.env` ke aplikasi Python Anda. Anda dapat menginstalnya menggunakan `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Muat Variabel Lingkungan di Skrip Python Anda**: Di skrip Python, gunakan paket `python-dotenv` untuk memuat variabel lingkungan dari berkas `.env`:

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

Selesai! Anda telah berhasil membuat berkas `.env`, menambahkan kredensial Microsoft Foundry Models, dan memuatnya ke aplikasi Python Anda.

🔐 Jangan pernah mengirimkan .env—berkas tersebut sudah tercantum di .gitignore.
Petunjuk lengkap untuk penyedia tersedia di [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Apa selanjutnya?

| Saya ingin…          | Buka…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Memulai Pelajaran 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Menyiapkan Penyedia LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Bertemu dengan peserta lain | [Bergabung dengan Discord kami](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Pemecahan Masalah

| Gejala                                   | Solusi                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Tambahkan Python ke PATH atau buka ulang terminal setelah instalasi            |
| `pip` tidak dapat membangun wheel (Windows)       | `pip install --upgrade pip setuptools wheel` lalu coba lagi.        |
| `ModuleNotFoundError: dotenv`             | Jalankan `pip install -r requirements.txt` (env belum diinstal).   |
| Build Docker gagal *No space left*        | Docker Desktop ▸ *Settings* ▸ *Resources* → tingkatkan ukuran disk. |
| VS Code terus meminta untuk membuka kembali         | Anda mungkin mengaktifkan kedua Opsi; pilih salah satu (venv **atau** kontainer)|
| Kesalahan OpenAI 401 / 429                   | Periksa nilai `OPENAI_API_KEY` / batas laju permintaan.             |
| Kesalahan saat menggunakan Conda                        | Instal pustaka Microsoft AI menggunakan `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->