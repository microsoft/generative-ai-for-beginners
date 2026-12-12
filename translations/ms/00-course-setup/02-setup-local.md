# Persediaan Tempatan 🖥️

**Gunakan panduan ini jika anda lebih suka menjalankan semuanya pada komputer riba sendiri.**   
Anda mempunyai dua pilihan: **(A) Python natif + persekitaran maya** atau **(B) Bekas Pembangun VS Code dengan Docker**.  
Pilih mana-mana yang dirasakan lebih mudah—kedua-duanya merangkumi pelajaran yang sama.

## 1. Prasyarat

| Alat               | Versi / Nota                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) disyorkan; minimum Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) untuk sampel TypeScript dalam pelajaran 6–9 dan 11 |
| **Git**            | Terkini (disertakan dengan Xcode / Git untuk Windows / pengurus pakej Linux)                   |
| **VS Code**        | Pilihan tetapi disyorkan <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Hanya* untuk Pilihan B. Pemasangan percuma: <https://docs.docker.com/desktop/>                |

> 💡 **Petua** – Sahkan alat dalam terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Untuk sampel TypeScript, semak `node --version` sebelum memasang kebergantungan. Dalam setiap direktori sampel, jalankan `npm ci`, `npm run build`, dan `npm start`. Kekalkan pengkompil TypeScript 5 yang disertakan: sampel menggunakan `ts-node`, yang memerlukan API pengkompil yang tidak disediakan oleh TypeScript 7.

Python 3.14 menerima pembaikan pepijat dan keselamatan daripada projek Python. Python
3.12 dan 3.13 masih disokong untuk pembaikan keselamatan, tetapi bukan titik permulaan yang disyorkan
untuk persekitaran baharu. Semak [status versi Python](https://devguide.python.org/versions/)
semasa memilih pentafsir.

Mulakan dengan versi yang disyorkan dan jangan anggap keluaran Python yang lebih baharu
mempunyai pakej untuk setiap pelajaran. Khususnya, pustaka FAISS yang digunakan dalam Pelajaran 20
memerlukan binaan yang serasi dengan versi Python dan sistem pengendalian anda.

## 2. Pilihan A – Python Natif (paling pantas)

### Langkah 1 Klon repo ini

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Langkah 2 Cipta dan aktifkan persekitaran maya

Mula-mula, jalankan `python --version` untuk menyemak pentafsir yang digunakan oleh terminal anda.
Jika anda menaik taraf persekitaran sedia ada, cipta persekitaran baharu menggunakan pemasangan
Python yang lebih baharu dan bukannya menyalin persekitaran lama. Persekitaran maya
mengasingkan pakej kursus ini daripada projek lain.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Gesaan kini sepatutnya bermula dengan (.venv)—ini bermakna anda berada dalam persekitaran tersebut.

### Langkah 3 Pasang kebergantungan

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Jika sesuatu pelajaran mempunyai fail `requirements.txt`tersendiri, cipta persekitaran maya yang berasingan
untuk pelajaran itu dan pasang fail tersebut sebagai ganti. Ini memastikan versi SDK berkaitan kekal bersama;
contohnya, Pelajaran 17 menggunakan tindanan Agent Framework yang dikunci versinya secara berasingan.

Langkau ke Bahagian 3 tentang [kunci API](#3-add-your-api-keys)

## 2. Pilihan B – Bekas Pembangun VS Code (Docker)

Kami menyediakan repositori dan kursus ini dengan [bekas pembangunan](https://containers.dev?WT.mc_id=academic-105485-koreyst) yang mengekalkan alat .NET, Node.js dan Java bagi imej Universal serta memilih Python 3.14.11. Konfigurasi berada dalam `.devcontainer/devcontainer.json`. Apabila membuka buku nota, pilih **Python (Kursus GenAI)** kernel.

>**Mengapa memilih pilihan ini?**
>Persekitaran sama seperti Codespaces; tiada hanyutan kebergantungan.

### Langkah 0 Pasang komponen tambahan

Docker Desktop – pastikan ```docker --version``` berfungsi.
Sambungan VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Langkah 1 Buka repo dalam VS Code

Fail ▸ Buka Folder… → generative-ai-for-beginners

VS Code mengesan .devcontainer/ dan memaparkan gesaan.

### Langkah 2 Buka semula dalam bekas

Klik “Buka Semula dalam Bekas”. Binaan pertama mungkin mengambil masa beberapa minit sementara Python dan pakej kursus dipasang.
Apabila gesaan terminal muncul, anda berada dalam bekas.

## 2. Pilihan C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ialah pemasang ringan untuk memasang [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python serta beberapa pakej.
Conda sendiri ialah pengurus pakej yang memudahkan penyediaan dan pertukaran antara persekitaran maya Python yang berbeza [**persekitaran maya**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) dan pakej. Ia juga berguna untuk memasang pakej yang tidak tersedia melalui `pip`.

### Langkah 0 Pasang Miniconda

Ikuti [panduan pemasangan MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) untuk menyediakannya.

```bash
conda --version
```

### Langkah 1 Cipta persekitaran maya

Gunakan fail yang disediakan `.devcontainer/environment.yml` daripada akar repositori.

### Langkah 2 Isikan fail persekitaran anda

Fail tersebut memilih tampalan Python 3.14 terkini yang tersedia dalam saluran `defaults`
. Pakej Conda mungkin tersedia lebih lewat daripada keluaran Python.org; gunakan Pilihan A
jika anda memerlukan pentafsir Python 3.14.11 yang tepat dengan segera.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Langkah 3 Cipta persekitaran Conda anda

Jalankan arahan di bawah dalam/terminal baris perintah

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Rujuk [panduan persekitaran Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) jika anda menghadapi sebarang masalah.

## 2 Pilihan D – Jupyter Klasik / Jupyter Lab (dalam pelayar anda)

> **Untuk siapa pilihan ini?**  
> Sesiapa sahaja yang menyukai antara muka Jupyter klasik atau mahu menjalankan buku nota tanpa VS Code.  

### Langkah 1 Pastikan Jupyter dipasang

Untuk memulakan Jupyter secara setempat, buka terminal/baris perintah, pergi ke direktori kursus dan jalankan:

```bash
jupyter notebook
```

atau

```bash
jupyterhub
```

Ini akan memulakan tika Jupyter dan URL untuk mengaksesnya akan dipaparkan dalam tetingkap baris perintah.

Sebaik sahaja anda mengakses URL itu, anda sepatutnya melihat rangka kursus dan dapat menavigasi ke mana-mana `*.ipynb` fail. Contohnya, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Tambahkan Kunci API Anda

Menjaga keselamatan kunci API anda penting apabila membina apa-apa jenis aplikasi. Kami mengesyorkan agar anda tidak menyimpan sebarang kunci API secara langsung dalam kod. Menerbitkan butiran tersebut ke repositori awam boleh mengakibatkan isu keselamatan dan kos yang tidak diingini jika disalahgunakan.
Berikut ialah panduan langkah demi langkah untuk mencipta fail `.env` bagi Python dan menambahkan kelayakan Microsoft Foundry Models anda:

> **Nota:** Panduan ini menggunakan [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Pelajaran 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) menggunakan minimum Python yang sama dan pengesahan Microsoft Entra ID, bukannya kunci API model; ikuti persediaan khusus pelajaran itu. Mahu bekerja sepenuhnya di luar talian? Lihat [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Navigasi ke Direktori Projek Anda**: Buka terminal atau gesaan perintah anda dan pergi ke direktori akar projek tempat anda mahu mencipta fail `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **Cipta Fail `.env` Fail**: Gunakan penyunting teks pilihan anda untuk mencipta fail baharu bernama `.env`. Jika menggunakan baris perintah, anda boleh menggunakan `touch` (pada sistem berasaskan Unix) atau `echo` (pada Windows):

   Sistem berasaskan Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edit Fail `.env` Fail**: Buka fail `.env` dalam penyunting teks (contohnya, VS Code, Notepad++ atau mana-mana penyunting lain). Tambahkan baris berikut pada fail dan gantikan pemegang tempat dengan titik akhir projek dan kunci API Microsoft Foundry sebenar anda:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Simpan Fail**: Simpan perubahan dan tutup penyunting teks.

5. **Pasang `python-dotenv`**: Jika anda belum berbuat demikian, anda perlu memasang pakej `python-dotenv` untuk memuatkan pemboleh ubah persekitaran daripada fail `.env` ke dalam aplikasi Python anda. Anda boleh memasangnya menggunakan `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Muatkan Pemboleh Ubah Persekitaran dalam Skrip Python Anda**: Dalam skrip Python anda, gunakan pakej `python-dotenv` untuk memuatkan pemboleh ubah persekitaran daripada fail `.env` :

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

Selesai! Anda telah berjaya mencipta fail `.env` , menambahkan kelayakan Microsoft Foundry Models anda dan memuatkannya ke dalam aplikasi Python anda.

🔐 Jangan sekali-kali komit .env—fail itu sudah tersenarai dalam .gitignore.
Arahan penuh bagi penyedia terdapat dalam [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Apa seterusnya?

| Saya mahu…          | Pergi ke…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Mulakan Pelajaran 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Sediakan Penyedia LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Temui pelajar lain | [Sertai Discord kami](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Penyelesaian Masalah

| Gejala                                   | Penyelesaian                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Tambahkan Python pada PATH atau buka semula terminal selepas pemasangan            |
| `pip` tidak dapat membina roda (Windows)       | `pip install --upgrade pip setuptools wheel` kemudian cuba lagi.        |
| `ModuleNotFoundError: dotenv`             | Jalankan `pip install -r requirements.txt` (persekitaran tidak dipasang).   |
| Binaan Docker gagal *Ruang tidak mencukupi*        | Docker Desktop ▸ *Tetapan* ▸ *Sumber* → tingkatkan saiz cakera. |
| VS Code terus meminta untuk dibuka semula         | Anda mungkin mengaktifkan kedua-dua pilihan; pilih salah satu (venv **atau** bekas)|
| OpenAI 401 / ralat 429                   | Semak nilai `OPENAI_API_KEY` nilai / had kadar permintaan.             |
| Conda tidak dapat menemukan versi Python yang diminta    | Semak versi yang tersedia dalam saluran terpilih, atau gunakan Pilihan A untuk keluaran Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->