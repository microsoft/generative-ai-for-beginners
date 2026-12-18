# Bermula dengan kursus ini

Kami sangat teruja anda akan memulakan kursus ini dan melihat apa yang anda terinspirasi untuk bina dengan AI Generatif!

Untuk memastikan kejayaan anda, halaman ini menggariskan langkah persediaan, keperluan teknikal dan tempat untuk mendapatkan bantuan jika perlu.

## Langkah Persediaan

Untuk mula mengikuti kursus ini, anda perlu melengkapkan langkah-langkah berikut.

### 1. Fork repositori ini

[Fork keseluruhan repositori ini](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ke akaun GitHub anda sendiri supaya anda boleh mengubah sebarang kod dan melengkapkan cabaran. Anda juga boleh [memberi bintang kepada (🌟) repositori ini](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) supaya lebih mudah mencarinya dan repositori berkaitan.

### 2. Cipta codespace

Untuk mengelakkan sebarang isu kebergantungan semasa menjalankan kod, kami mengesyorkan anda menjalankan kursus ini dalam [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Dalam fork anda: **Kod -> Codespaces -> Baharu pada main**

![Dialog yang menunjukkan butang untuk mencipta codespace](../../../translated_images/ms/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Tambah rahsia untuk contoh OpenAI

1. Ikon gear ⚙️ -> Palet Perintah-> Codespaces : Urus rahsia pengguna -> Tambah rahsia baharu.
2. Nama OPENAI_API_KEY, tampal kunci anda, kemudian Simpan.

Untuk [Pelajaran 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), langkau langkah kunci API ini. Contoh Python dan .NET menggunakan log masuk Microsoft Entra ID dengan projek Foundry. Ikuti persediaan kebergantungan dan persekitaran khusus pelajaran itu, termasuk Python 3.12+ (3.14.11 disyorkan) atau .NET 8 SDK atau lebih baharu.

### 3. Apa seterusnya?

| Saya mahu…          | Pergi ke…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Mulakan Pelajaran 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Bekerja di luar talian        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Sediakan Pembekal LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Temui pelajar lain | [Sertai Discord kami](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Penyelesaian masalah


| Gejala                                   | Penyelesaian                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Pembinaan bekas tersekat > 10 minit            | **Codespaces ➜ “Bina Semula Bekas”**                            |
| `python: command not found`               | Terminal tidak dilampirkan; klik **+** ➜ *bash*                    |
| `401 Unauthorized` daripada OpenAI            | Salah / telah tamat tempoh `OPENAI_API_KEY`                                |
| VS Code memaparkan “Memasang bekas Dev…”   | Muat semula tab pelayar—Codespaces kadangkala terputus sambungan   |
| Kernel notebook tiada                   | Menu Notebook ➜ **Kernel ▸ Pilih Kernel ▸ Python 3**           |

   Sistem berasaskan Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edit `.env` Fail**: Buka `.env` fail dalam penyunting teks (contohnya, VS Code, Notepad++ atau mana-mana penyunting lain). Tambahkan baris berikut pada fail, gantikan ruang letak dengan titik akhir dan kunci Microsoft Foundry Models anda yang sebenar (lihat [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) untuk mengetahui cara mendapatkannya):

   > **Nota:** Gunakan [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) untuk model yang dihoskan. [Pelajaran 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) menggunakan Microsoft Entra ID dan bukannya kunci API model; ikuti persediaan khusus dalam pelajaran tersebut.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Simpan Fail**: Simpan perubahan dan tutup penyunting teks.

5. **Pasang `python-dotenv`**: Jika anda belum berbuat demikian, anda perlu memasang `python-dotenv` pakej untuk memuatkan pemboleh ubah persekitaran daripada fail `.env` ke dalam aplikasi Python anda. Anda boleh memasangnya menggunakan `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Muatkan Pemboleh Ubah Persekitaran dalam Skrip Python Anda**: Dalam skrip Python anda, gunakan `python-dotenv` pakej untuk memuatkan pemboleh ubah persekitaran daripada fail `.env` :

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

Itu sahaja! Anda telah berjaya mencipta fail `.env` , menambahkan kelayakan Microsoft Foundry Models anda dan memuatkannya ke dalam aplikasi Python anda.

## Cara Menjalankan Secara Setempat pada Komputer Anda

Untuk menjalankan contoh Python secara setempat, [pasang Python 3.14.11](https://www.python.org/downloads/release/python-31411/) dan ikuti [panduan persediaan setempat](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 ialah versi minimum untuk kursus ini. Pelajaran 17 mempunyai kebergantungan tersendiri; alternatif .NET-nya memerlukan .NET 8 SDK atau lebih baharu.

Kemudian, untuk menggunakan repositori ini, anda perlu mengklonkannya:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Setelah semuanya selesai disediakan, anda boleh bermula!

## Langkah Pilihan

### Memasang Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ialah pemasang ringan untuk memasang [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python serta beberapa pakej.
Conda ialah pengurus pakej yang memudahkan persediaan dan pertukaran antara persekitaran Python yang berbeza [**maya**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) dan pakej. Ia juga berguna untuk memasang pakej yang tidak tersedia melalui `pip`.

Anda boleh mengikuti [panduan pemasangan MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) untuk menyediakannya.

Selepas memasang Miniconda, anda perlu mengklon repositori [tersebut](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (jika anda belum berbuat demikian)

Gunakan fail `.devcontainer/environment.yml` yang disediakan. Fail ini memilih versi tampalan Python terkini
3.14 yang tersedia dalam saluran `defaults` Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Keluaran Conda mungkin lewat berbanding Python.org. Untuk menggunakan keluaran Python 3.14.11 yang tepat,
ikuti pilihan Python natif dalam [panduan persediaan setempat](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Bagi pelajaran yang mempunyai fail keperluan tersendiri, cipta persekitaran berasingan dan
pasang keperluan tersebut dan bukannya mencampurkan tindanan SDK.

Setelah selesai, anda boleh mencipta persekitaran Conda dengan menjalankan arahan di bawah dalam baris arahan/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Rujuk [panduan persekitaran Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) jika anda menghadapi sebarang masalah.

### Menggunakan Visual Studio Code dengan sambungan sokongan Python

Kami mengesyorkan penggunaan [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) sebagai penyunting, dengan [sambungan sokongan Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) dipasang untuk kursus ini. Walau bagaimanapun, ini sekadar saranan dan bukan keperluan mutlak

> **Nota**: Dengan membuka repositori kursus dalam VS Code, anda boleh menyediakan projek di dalam bekas. Ini kerana [direktori khas `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) yang terdapat dalam repositori kursus. Lebih lanjut tentang hal ini kemudian.

> **Nota**: Sebaik sahaja anda mengklon dan membuka direktori dalam VS Code, aplikasi itu akan mencadangkan pemasangan sambungan sokongan Python secara automatik.

> **Nota**: Jika VS Code mencadangkan anda membuka semula repositori dalam bekas, tolak permintaan itu supaya anda boleh menggunakan versi Python yang dipasang secara setempat.

### Menggunakan Jupyter dalam Pelayar

Anda juga boleh mengerjakan projek ini menggunakan persekitaran [Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) terus dalam pelayar anda. Jupyter klasik dan [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) kedua-duanya menyediakan persekitaran pembangunan yang agak menyenangkan dengan ciri seperti pelengkapan automatik, penyerlahan kod dan sebagainya.

Untuk memulakan Jupyter secara setempat, pergi ke terminal/baris arahan, navigasi ke direktori kursus dan jalankan:

```bash
jupyter notebook
```

atau

```bash
jupyterhub
```

Ini akan memulakan tika Jupyter dan URL untuk mengaksesnya akan dipaparkan dalam tetingkap baris arahan.

Setelah mengakses URL tersebut, anda sepatutnya dapat melihat rangka kursus dan menavigasi ke mana-mana `*.ipynb` fail. Contohnya, `08-building-search-applications/python/oai-solution.ipynb`.

### Menjalankan dalam bekas

Alternatif kepada menyediakan semuanya pada komputer atau Codespace anda ialah menggunakan [bekas](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Folder khas `.devcontainer` dalam repositori kursus membolehkan VS Code menyediakan projek dalam bekas. Di luar Codespaces, anda perlu memasang Docker. Sejujurnya, proses ini agak rumit, jadi kami mengesyorkannya hanya kepada mereka yang berpengalaman menggunakan bekas.

Salah satu cara terbaik untuk memastikan kunci API anda selamat semasa menggunakan GitHub Codespaces ialah dengan menggunakan Codespace Secrets. Sila ikuti [panduan pengurusan rahsia Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) untuk mengetahui lebih lanjut tentang perkara ini.


## Pelajaran dan Keperluan Teknikal

Kursus ini mengandungi pelajaran “Belajar” yang menerangkan konsep AI Generatif dan pelajaran “Bina” yang menyediakan contoh kod praktikal dalam **Python** dan **TypeScript** jika tersedia.

Untuk pelajaran pengaturcaraan, kami menggunakan Azure OpenAI dalam Microsoft Foundry. Anda memerlukan langganan Azure dan kunci API. Akses dibuka kepada semua—tiada permohonan diperlukan—jadi anda boleh [mencipta sumber Microsoft Foundry dan menggunakan model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) untuk mendapatkan titik akhir dan kunci anda.

Setiap pelajaran pengaturcaraan turut menyertakan fail `README.md` yang membolehkan anda melihat kod dan output tanpa menjalankan apa-apa.

## Menggunakan Azure OpenAI Service buat kali pertama

Jika ini kali pertama anda menggunakan Azure OpenAI Service, sila ikuti panduan ini tentang cara [mencipta dan menggunakan sumber Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Menggunakan OpenAI API buat kali pertama

Jika ini kali pertama anda menggunakan OpenAI API, sila ikuti panduan tentang cara [mencipta dan menggunakan Interface.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Temui Pelajar Lain

Kami telah mencipta saluran dalam pelayan [AI Community Discord rasmi kami](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) untuk bertemu pelajar lain. Ini cara yang bagus untuk menjalin rangkaian dengan usahawan, pembina, pelajar dan sesiapa sahaja yang ingin meningkatkan kemahiran dalam AI Generatif.

[![Sertai saluran Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Pasukan projek juga akan berada di pelayan Discord ini untuk membantu para pelajar.

## Menyumbang

Kursus ini ialah inisiatif sumber terbuka. Jika anda melihat ruang untuk penambahbaikan atau menemui isu, sila buat [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) atau laporkan [isu GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Pasukan projek akan menjejaki semua sumbangan. Menyumbang kepada sumber terbuka ialah cara yang hebat untuk membina kerjaya dalam AI Generatif.

Kebanyakan sumbangan memerlukan anda bersetuju dengan Perjanjian Lesen Penyumbang (CLA) yang mengisytiharkan bahawa anda berhak memberikan, dan benar-benar memberikan, hak kepada kami untuk menggunakan sumbangan anda. Untuk butiran lanjut, lawati [laman web CLA, Perjanjian Lesen Penyumbang](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Penting: apabila menterjemah teks dalam repositori ini, sila pastikan anda tidak menggunakan terjemahan mesin. Kami akan mengesahkan terjemahan melalui komuniti, jadi sila hanya menawarkan diri untuk menterjemah ke dalam bahasa yang anda fasih.

Apabila anda menghantar pull request, bot CLA akan menentukan secara automatik sama ada anda perlu memberikan CLA dan menandakan PR tersebut dengan sewajarnya (contohnya, label, komen). Ikuti sahaja arahan yang diberikan oleh bot. Anda hanya perlu melakukannya sekali untuk semua repositori yang menggunakan CLA kami.

Projek ini telah menerima pakai [Tata Tingkah Laku Sumber Terbuka Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Untuk maklumat lanjut, baca Soalan Lazim Tata Tingkah Laku atau hubungi [E-mel opencode](mailto:opencode@microsoft.com) jika ada soalan atau komen tambahan.

## Mari Bermula

Kini setelah anda melengkapkan langkah-langkah yang diperlukan untuk mengikuti kursus ini, mari kita mulakan dengan mendapatkan [pengenalan kepada AI Generatif dan LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->