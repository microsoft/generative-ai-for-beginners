# Persediaan Setempat 🖥️

**Gunakan panduan ini jika anda lebih suka menjalankan semuanya pada komputer riba anda sendiri.**   
Anda mempunyai dua pilihan: **(A) Python asli + persekitaran maya** atau **(B) Bekas Pembangunan VS Code dengan Docker**.  
Pilih yang mana lebih mudah—kedua-duanya membawa kepada pelajaran yang sama.

## 1.  Prasyarat

| Alat               | Versi / Nota                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (dapatkannya daripada <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) untuk contoh TypeScript dalam pelajaran 6-9 dan 11 |
| **Git**            | Terkini (disertakan dengan Xcode / Git for Windows / pengurus pakej Linux)                   |
| **VS Code**        | Pilihan tetapi disyorkan <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Hanya* untuk Pilihan B. Pemasangan percuma: <https://docs.docker.com/desktop/>                |

> 💡 **Petua** – Sahkan alat dalam terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Untuk contoh TypeScript, semak `node --version` sebelum memasang kebergantungan. Dalam setiap direktori contoh, jalankan `npm ci`, `npm run build`, dan `npm start`. Kekalkan pengkompil TypeScript 5 yang disertakan: contoh-contoh ini menggunakan `ts-node`, yang memerlukan API pengkompil yang tidak disediakan oleh TypeScript 7.

## 2.  Pilihan A – Python Asli (paling pantas)

### Langkah 1  Klon repositori ini

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Langkah 2 Cipta & aktifkan persekitaran maya

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Gesaan kini sepatutnya bermula dengan (.venv)—ini bermakna anda berada di dalam persekitaran tersebut.

### Langkah 3 Pasang kebergantungan

```bash
pip install -r requirements.txt
```

Langkau ke Bahagian 3 tentang [kunci API](#3-add-your-api-keys)

## 2. Pilihan B – Bekas Pembangunan VS Code (Docker)

Kami menyediakan repositori dan kursus ini dengan [bekas pembangunan](https://containers.dev?WT.mc_id=academic-105485-koreyst) yang mempunyai masa jalan Universal yang menyokong pembangunan Python3, .NET, Node.js dan Java. Konfigurasi berkaitan ditakrifkan dalam fail `devcontainer.json` yang terletak dalam folder `.devcontainer/` di akar repositori ini.

>**Mengapa memilih pilihan ini?**
>Persekitaran serupa dengan Codespaces; tiada perubahan kebergantungan.

### Langkah 0 Pasang komponen tambahan

Docker Desktop – pastikan ```docker --version``` berfungsi.
Sambungan VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Langkah 1 Buka repositori dalam VS Code

Fail ▸ Buka Folder…  → generative-ai-for-beginners

VS Code mengesan .devcontainer/ dan memaparkan gesaan.

### Langkah 2 Buka semula dalam bekas

Klik “Buka Semula dalam Bekas”. Docker membina imej (≈ 3 minit kali pertama).
Apabila gesaan terminal muncul, anda berada di dalam bekas.

## 2.  Pilihan C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ialah pemasang ringan untuk memasang [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python serta beberapa pakej.
Conda sendiri ialah pengurus pakej yang memudahkan persediaan dan pertukaran antara [**persekitaran maya**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) dan pakej Python yang berbeza. Ia juga berguna untuk memasang pakej yang tidak tersedia melalui `pip`.

### Langkah 0  Pasang Miniconda

Ikuti [panduan pemasangan MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) untuk menyediakannya.

```bash
conda --version
```

### Langkah 1 Cipta persekitaran maya

Cipta fail persekitaran baharu (*environment.yml*). Jika anda mengikuti panduan ini menggunakan Codespaces, cipta fail ini dalam direktori `.devcontainer`, iaitu `.devcontainer/environment.yml`.

### Langkah 2  Isi fail persekitaran anda

Tambahkan cebisan berikut pada  `environment.yml`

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

### Langkah 3 Cipta persekitaran Conda anda

Jalankan arahan di bawah dalam baris perintah/terminal anda

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Rujuk [panduan persekitaran Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) jika anda menghadapi sebarang masalah.

## 2  Pilihan D – Jupyter Klasik / Jupyter Lab (dalam pelayar anda)

> **Untuk siapa pilihan ini?**  
> Sesiapa sahaja yang menyukai antara muka Jupyter klasik atau ingin menjalankan buku nota tanpa VS Code.  

### Langkah 1  Pastikan Jupyter dipasang

Untuk memulakan Jupyter secara setempat, buka terminal/baris perintah, navigasi ke direktori kursus dan jalankan:

```bash
jupyter notebook
```

atau

```bash
jupyterhub
```

Ini akan memulakan tika Jupyter dan URL untuk mengaksesnya akan dipaparkan dalam tetingkap baris perintah.

Sebaik sahaja anda mengakses URL tersebut, anda sepatutnya dapat melihat rangka kursus dan menavigasi ke mana-mana fail `*.ipynb`. Contohnya, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Tambah Kunci API Anda

Memastikan kunci API anda selamat dan terjamin adalah penting semasa membina apa-apa jenis aplikasi. Kami mengesyorkan agar anda tidak menyimpan sebarang kunci API secara langsung dalam kod anda. Menerbitkan butiran tersebut ke repositori awam boleh mengakibatkan isu keselamatan dan juga kos yang tidak diingini jika digunakan oleh pihak berniat jahat.
Berikut ialah panduan langkah demi langkah untuk mencipta fail `.env` bagi Python dan menambahkan kelayakan Microsoft Foundry Models anda:

> **Nota:** Panduan ini menggunakan [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Pelajaran 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) memerlukan Python 3.11+ dan menggunakan pengesahan Microsoft Entra ID dan bukannya kunci API model; ikuti persediaan khusus pelajaran tersebut. Lebih suka bekerja sepenuhnya di luar talian? Lihat [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Navigasi ke Direktori Projek Anda**: Buka terminal atau gesaan perintah anda dan navigasi ke direktori akar projek tempat anda ingin mencipta fail `.env`.

   ```bash
   cd path/to/your/project
   ```

2. **Cipta Fail `.env`**: Gunakan penyunting teks pilihan anda untuk mencipta fail baharu bernama `.env`. Jika anda menggunakan baris perintah, anda boleh menggunakan `touch` (pada sistem berasaskan Unix) atau `echo` (pada Windows):

   Sistem berasaskan Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Sunting Fail `.env`**: Buka fail `.env` dalam penyunting teks (cth., VS Code, Notepad++ atau mana-mana penyunting lain). Tambahkan baris berikut pada fail tersebut, gantikan ruang letak dengan titik akhir projek dan kunci API Microsoft Foundry sebenar anda:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Simpan Fail**: Simpan perubahan dan tutup penyunting teks.

5. **Pasang `python-dotenv`**: Jika anda belum berbuat demikian, anda perlu memasang pakej `python-dotenv` untuk memuatkan pemboleh ubah persekitaran daripada fail `.env` ke dalam aplikasi Python anda. Anda boleh memasangnya menggunakan `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Muatkan Pemboleh Ubah Persekitaran dalam Skrip Python Anda**: Dalam skrip Python anda, gunakan pakej `python-dotenv` untuk memuatkan pemboleh ubah persekitaran daripada fail `.env`:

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

Selesai! Anda telah berjaya mencipta fail `.env`, menambahkan kelayakan Microsoft Foundry Models anda dan memuatkannya ke dalam aplikasi Python anda.

🔐 Jangan sekali-kali komit .env—fail ini sudah disenaraikan dalam .gitignore.
Arahan penuh penyedia tersedia dalam [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Apa seterusnya?

| Saya mahu…          | Pergi ke…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Mulakan Pelajaran 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Sediakan Penyedia LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Temui pelajar lain | [Sertai Discord kami](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Penyelesaian masalah

| Gejala                                   | Penyelesaian                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Tambahkan Python pada PATH atau buka semula terminal selepas pemasangan            |
| `pip` tidak dapat membina wheels (Windows)       | `pip install --upgrade pip setuptools wheel` kemudian cuba semula.        |
| `ModuleNotFoundError: dotenv`             | Jalankan `pip install -r requirements.txt` (persekitaran belum dipasang).   |
| Binaan Docker gagal *Tiada ruang yang tinggal*        | Docker Desktop ▸ *Tetapan* ▸ *Sumber* → tingkatkan saiz cakera. |
| VS Code terus meminta untuk membuka semula         | Anda mungkin mengaktifkan kedua-dua Pilihan; pilih satu (venv **atau** bekas)|
| Ralat OpenAI 401 / 429                   | Semak nilai `OPENAI_API_KEY` / had kadar permintaan.             |
| Ralat menggunakan Conda                        | Pasang pustaka Microsoft AI menggunakan `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->