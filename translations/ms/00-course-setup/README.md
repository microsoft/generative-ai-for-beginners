# Bermula dengan kursus ini

Kami sangat teruja untuk anda memulakan kursus ini dan melihat perkara yang akan anda ilhamkan untuk bina dengan AI Generatif!

Untuk memastikan kejayaan anda, halaman ini menggariskan langkah persediaan, keperluan teknikal dan tempat untuk mendapatkan bantuan jika diperlukan.

## Langkah Persediaan

Untuk mula mengikuti kursus ini, anda perlu melengkapkan langkah-langkah berikut.

### 1. Fork Repo ini

[Fork keseluruhan repo ini](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ke akaun GitHub anda sendiri supaya anda boleh mengubah sebarang kod dan melengkapkan cabaran. Anda juga boleh [memberi bintang (🌟) pada repo ini](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) supaya lebih mudah mencarinya dan repo yang berkaitan.

### 2. Cipta codespace

Untuk mengelakkan sebarang isu kebergantungan semasa menjalankan kod, kami mengesyorkan agar anda mengikuti kursus ini dalam [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Dalam fork anda: **Code -> Codespaces -> New on main**

![Dialog yang memaparkan butang untuk mencipta codespace](../../../translated_images/ms/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Tambah rahsia untuk contoh OpenAI

1. ⚙️ Ikon gear -> Palet Perintah-> Codespaces : Urus rahsia pengguna -> Tambah rahsia baharu.
2. Namakan OPENAI_API_KEY, tampal kunci anda, kemudian Simpan.

Untuk [Pelajaran 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), langkau langkah kunci API ini. Contoh Python dan .NET menggunakan log masuk Microsoft Entra ID dengan projek Foundry. Ikuti persediaan kebergantungan dan persekitaran khusus pelajaran itu, termasuk Python 3.11+ atau .NET 8 SDK atau yang lebih baharu.

### 3.  Apakah langkah seterusnya?

| Saya mahu…          | Pergi ke…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Mulakan Pelajaran 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Bekerja di luar talian        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Sediakan Penyedia LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Berkenalan dengan pelajar lain | [Sertai Discord kami](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Penyelesaian Masalah


| Gejala                                   | Penyelesaian                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Binaan kontena tersekat > 10 minit            | **Codespaces ➜ “Bina Semula Kontena”**                            |
| `python: command not found`               | Terminal tidak disambungkan; klik **+** ➜ *bash*                    |
| `401 Unauthorized` daripada OpenAI            | `OPENAI_API_KEY` salah / tamat tempoh                                |
| VS Code memaparkan “Dev container mounting…”   | Muat semula tab pelayar—Codespaces kadangkala terputus sambungan   |
| Kernel notebook tiada                   | Menu notebook ➜ **Kernel ▸ Pilih Kernel ▸ Python 3**           |

   Sistem berasaskan Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Edit Fail `.env`**: Buka fail `.env` dalam editor teks (cth., VS Code, Notepad++ atau editor lain). Tambahkan baris berikut pada fail, dengan menggantikan ruang letak dengan endpoint dan kunci Microsoft Foundry Models anda yang sebenar (lihat [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) untuk mengetahui cara mendapatkannya):

   > **Nota:** Gunakan [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) untuk model yang dihoskan. [Pelajaran 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) menggunakan Microsoft Entra ID dan bukannya kunci API model; ikuti persediaan khusus pelajaran itu.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Simpan Fail**: Simpan perubahan dan tutup editor teks.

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

## Cara Menjalankannya Secara Setempat pada Komputer Anda

Untuk menjalankan contoh Python secara setempat, [pasang Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) dan semak keperluan untuk pelajaran anda. Pelajaran 17 memerlukan Python 3.11+ dan kebergantungan tersendiri; alternatif .NET memerlukan .NET 8 SDK atau yang lebih baharu.

Untuk menggunakan repo ini, anda perlu mengklonkannya:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Setelah anda selesai membuat checkout semuanya, anda boleh bermula!

## Langkah Pilihan

### Memasang Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) ialah pemasang ringan untuk memasang [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python serta beberapa pakej.
Conda ialah pengurus pakej yang memudahkan persediaan dan pertukaran antara [**persekitaran maya**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python serta pakej yang berbeza. Ia juga berguna untuk memasang pakej yang tidak tersedia melalui `pip`.

Anda boleh mengikuti [panduan pemasangan MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) untuk menyediakannya.

Setelah Miniconda dipasang, anda perlu mengklon [repositori](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (jika anda belum berbuat demikian)

Seterusnya, anda perlu mencipta persekitaran maya. Untuk melakukannya dengan Conda, cipta fail persekitaran baharu (_environment.yml_). Jika anda mengikuti langkah-langkah ini menggunakan Codespaces, cipta fail ini dalam direktori `.devcontainer`, iaitu `.devcontainer/environment.yml`.

Isikan fail persekitaran anda dengan petikan kod di bawah:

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

Jika anda menghadapi ralat semasa menggunakan conda, anda boleh memasang Pustaka AI Microsoft secara manual menggunakan perintah berikut dalam terminal.

```
conda install -c microsoft azure-ai-ml
```

Fail persekitaran menentukan kebergantungan yang kita perlukan. `<environment-name>` merujuk kepada nama yang ingin anda gunakan untuk persekitaran Conda anda, manakala `<python-version>` ialah versi Python yang ingin anda gunakan. Untuk Pelajaran 17, pilih `3.11` atau yang lebih baharu dan pasang keperluan khusus pelajaran itu dan bukannya bergantung pada persekitaran umum ini sahaja.

Setelah selesai, anda boleh mencipta persekitaran Conda dengan menjalankan perintah di bawah pada baris perintah/terminal anda

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Rujuk [panduan persekitaran Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) jika anda menghadapi sebarang masalah.

### Menggunakan Visual Studio Code dengan sambungan sokongan Python

Kami mengesyorkan agar anda menggunakan editor [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) dengan [sambungan sokongan Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) dipasang untuk kursus ini. Walau bagaimanapun, ini sekadar saranan dan bukan keperluan wajib

> **Nota**: Dengan membuka repositori kursus dalam VS Code, anda mempunyai pilihan untuk menyediakan projek dalam kontena. Ini kerana direktori [`.devcontainer` khas](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) yang terdapat dalam repositori kursus. Lebih lanjut tentang hal ini kemudian.

> **Nota**: Sebaik sahaja anda mengklon dan membuka direktori dalam VS Code, ia akan mencadangkan anda memasang sambungan sokongan Python secara automatik.

> **Nota**: Jika VS Code mencadangkan anda membuka semula repositori dalam kontena, tolak permintaan ini supaya anda boleh menggunakan versi Python yang dipasang secara setempat.

### Menggunakan Jupyter dalam Pelayar

Anda juga boleh mengusahakan projek menggunakan [persekitaran Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) terus dalam pelayar anda. Jupyter klasik dan [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) menyediakan persekitaran pembangunan yang agak menyenangkan dengan ciri seperti pelengkapan automatik, penyerlahan kod dan sebagainya.

Untuk memulakan Jupyter secara setempat, pergi ke terminal/baris perintah, navigasi ke direktori kursus dan jalankan:

```bash
jupyter notebook
```

atau

```bash
jupyterhub
```

Ini akan memulakan tika Jupyter dan URL untuk mengaksesnya akan dipaparkan dalam tetingkap baris perintah.

Selepas mengakses URL tersebut, anda sepatutnya melihat rangka kursus dan boleh menavigasi ke mana-mana fail `*.ipynb`. Contohnya, `08-building-search-applications/python/oai-solution.ipynb`.

### Menjalankan dalam kontena

Alternatif kepada penyediaan semuanya pada komputer atau Codespace anda ialah menggunakan [kontena](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Folder `.devcontainer` khas dalam repositori kursus membolehkan VS Code menyediakan projek dalam kontena. Di luar Codespaces, anda perlu memasang Docker dan sejujurnya, proses ini memerlukan sedikit usaha, jadi kami mengesyorkan pilihan ini hanya kepada mereka yang berpengalaman bekerja dengan kontena.

Salah satu cara terbaik untuk memastikan kunci API anda selamat apabila menggunakan GitHub Codespaces adalah dengan menggunakan Codespace Secrets. Ikuti panduan [pengurusan rahsia Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) untuk mengetahui lebih lanjut tentang hal ini.


## Pelajaran dan Keperluan Teknikal

Kursus ini mempunyai pelajaran "Learn" yang menerangkan konsep AI Generatif dan pelajaran "Build" dengan contoh kod praktikal dalam **Python** dan **TypeScript** jika boleh.

Untuk pelajaran pengekodan, kami menggunakan Azure OpenAI dalam Microsoft Foundry. Anda memerlukan langganan Azure dan kunci API. Akses terbuka — tiada permohonan diperlukan — jadi anda boleh [mencipta sumber Microsoft Foundry dan menggunakan model](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) untuk mendapatkan endpoint dan kunci anda.

Setiap pelajaran pengekodan juga menyertakan fail `README.md` yang membolehkan anda melihat kod dan output tanpa menjalankan apa-apa.

## Menggunakan Azure OpenAI Service buat kali pertama

Jika ini kali pertama anda menggunakan Azure OpenAI service, ikuti panduan ini tentang cara [mencipta dan menggunakan sumber Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Menggunakan OpenAI API buat kali pertama

Jika ini kali pertama anda menggunakan OpenAI API, ikuti panduan tentang cara [mencipta dan menggunakan antara muka.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Berkenalan dengan Pelajar Lain

Kami telah mencipta saluran dalam [pelayan Discord Komuniti AI rasmi](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) kami untuk berkenalan dengan pelajar lain. Ini cara yang baik untuk berhubung dengan usahawan, pembina, pelajar dan sesiapa sahaja yang berfikiran serupa serta ingin meningkatkan kemahiran dalam AI Generatif.

[![Sertai saluran Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Pasukan projek juga akan berada di pelayan Discord ini untuk membantu para pelajar.

## Menyumbang

Kursus ini merupakan inisiatif sumber terbuka. Jika anda melihat ruang untuk penambahbaikan atau menemui isu, sila buat [Permintaan Tarik](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) atau laporkan [isu GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Pasukan projek akan menjejaki semua sumbangan. Menyumbang kepada sumber terbuka ialah cara yang hebat untuk membina kerjaya anda dalam AI Generatif.

Kebanyakan sumbangan memerlukan anda bersetuju dengan Perjanjian Lesen Penyumbang (CLA) yang mengisytiharkan bahawa anda berhak memberikan, dan benar-benar memberikan, hak kepada kami untuk menggunakan sumbangan anda. Untuk mendapatkan butiran, lawati [laman web CLA, Perjanjian Lesen Penyumbang](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Penting: apabila menterjemahkan teks dalam repo ini, sila pastikan anda tidak menggunakan terjemahan mesin. Kami akan mengesahkan terjemahan melalui komuniti, jadi sila hanya menawarkan diri untuk menterjemahkan bahasa yang anda kuasai.

Apabila anda menghantar permintaan tarik, bot CLA akan menentukan secara automatik sama ada anda perlu memberikan CLA dan menghias PR dengan sewajarnya (cth., label, komen). Ikuti sahaja arahan yang diberikan oleh bot. Anda hanya perlu melakukan ini sekali sahaja untuk semua repositori yang menggunakan CLA kami.

Projek ini telah menerima pakai [Kod Tatakelakuan Sumber Terbuka Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Untuk mendapatkan maklumat lanjut, baca Soalan Lazim Kod Tatakelakuan atau hubungi [E-mel opencode](mailto:opencode@microsoft.com) jika ada soalan atau komen tambahan.

## Mari Bermula

Kini setelah anda melengkapkan langkah-langkah yang diperlukan untuk mengikuti kursus ini, mari kita mulakan dengan mendapatkan [pengenalan kepada AI Generatif dan LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->