[![Video pelajaran ejen AI (dirakam sebelum kemas kini Disember 2026 ini)](../../../translated_images/ms/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Membina ejen AI

## Pengenalan

Ejen AI menggabungkan model bahasa dengan alat dan keadaan perbualan. Tidak seperti sekadar
mencadangkan perkara yang perlu dilakukan, ejen boleh memilih alat yang tersedia, memeriksa hasilnya dan
memutuskan tindakan seterusnya. Anda, sebagai pembangun, menentukan tindakan yang boleh dilakukannya.

Pelajaran ini merangkumi tiga blok binaan pelengkap pada platform Microsoft:

- **Microsoft Agent Framework**: menulis dan mengatur ejen dalam Python atau .NET.
- **Foundry Agent Service**: menggunakan perkhidmatan terurus untuk takrif ejen, perbualan dan alat.
- **Microsoft Foundry Models**: menemui dan menggunakan model yang dipanggil oleh ejen anda.

Video asal memperkenalkan rangka kerja terdahulu. Ikuti contoh di bawah untuk
pelaksanaan semasa. Maklumat produk dan pakej disemak pada **4 Disember 2026**.

## Matlamat pembelajaran

Selepas mengikuti pelajaran ini, anda akan dapat:

- Menerangkan **LLM + keadaan + alat** sebagai takrif ejen.
- Membina ejen Agent Framework dengan alat fungsi bertip dan pengesahan Microsoft Entra ID.
- Mengekalkan keadaan perbualan dan menyelaraskan beberapa ejen.
- Memilih antara menjalankan aplikasi ejen sendiri dengan menggunakan Foundry Agent Service.
- Menilai tingkah laku ejen dan melindungi alat dengan keizinan serta kelulusan manusia.

## Apakah ejen AI?

**Ejen AI membolehkan model bahasa besar (LLM) melaksanakan tugas dengan memberikannya akses
kepada keadaan dan alat.**

![Ejen menggabungkan model bahasa, keadaan perbualan dan alat untuk bertindak atas permintaan pengguna.](../../../translated_images/ms/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Model bahasa besar** - Model mentafsir permintaan dan mencadangkan tindakan seterusnya.
Contoh dalam katalog Foundry termasuk `gpt-5-mini` (versi `2025-08-07`),
`gpt-5.4-mini` (versi `2026-03-17`) dan `Llama-3.3-70B-Instruct`. Semua ini
tersedia secara umum (GA) dalam yang disemak
[jadual kitar hayat model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA tidak bermaksud tersedia di setiap rantau atau serasi dengan setiap alat. Pelajaran ini
menggunakan tetapan lalai kursus, `gpt-5-mini`, yang digunakan dengan nama pilihan anda.

**Keadaan** - Sejarah perbualan, hasil alat dan data aplikasi memberikan konteks
untuk giliran seterusnya. Keadaan tidak sama dengan latihan model dan
tidak kekal secara automatik selepas proses dimulakan semula.

**Alat** - Fungsi, perkhidmatan carian, API atau ejen lain melaksanakan tugas tertentu.
Model meminta panggilan alat; aplikasi atau perkhidmatan anda melaksanakannya.
Memberikan alat kepada model tidak memberinya kebenaran untuk memintas kawalan akses aplikasi anda.

## Bila hendak menggunakan ejen

Ejen berguna apabila langkah seterusnya bergantung pada maklumat yang ditemui semasa sesuatu tugas.
Pembantu pendidikan mungkin mendapatkan panduan kursus, menyemak prasyarat pelajaran dan
mengemukakan soalan penjelasan kepada pelajar. Ejen sokongan mungkin mendiagnosis masalah dan menyediakan
tiket untuk diluluskan oleh seseorang.

Gunakan kod biasa untuk pengiraan tetap atau jujukan yang boleh diramal. Gunakan perolehan maklumat dan satu
panggilan model apabila anda hanya memerlukan jawapan berasaskan dokumen. Beberapa ejen
menambah kependaman, kos dan kemungkinan kegagalan: mulakan dengan satu dan tambah lagi hanya jika ada sebab yang jelas.

| Keperluan anda | Titik permulaan yang sesuai | Perkara yang anda kendalikan |
| --- | --- | --- |
| Logik Python tersuai/logik .NET, aliran kerja yang jelas dan alat setempat | Microsoft Agent Framework | Aplikasi, pengehosan, storan keadaan dan telemetri anda |
| Takrif ejen terurus, alat di pihak perkhidmatan dan perbualan | Foundry Agent Service | Konfigurasi ejen, akses, penilaian dan sumber yang disambungkan; Foundry mengendalikan perkhidmatan ejen |
| Aplikasi berasaskan graf sedia ada atau ekosistem lain | Rangka kerja lain, seperti LangGraph | Aplikasi dan penyepaduan rangka kerja anda; Foundry masih boleh menyediakan model |

Pilihan ini tidak saling eksklusif. Agent Framework boleh memanggil Foundry Agent Service,
dan kod Agent Framework boleh dipakejkan sebagai ejen yang dihoskan Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
menyediakan katalog model daripada Microsoft, OpenAI dan penyedia lain. Periksa kad
model untuk mengetahui lesen, kitar hayat, API yang disokong, panggilan alat, rantau dan harga.
Jangan anggap bahawa menukar nama model akan mengekalkan tingkah laku ejen.

### Gunakan model dan lakukan pengesahan

1. Ikuti [persediaan penyedia kursus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   dan [panduan mula pantas sumber Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   untuk mencipta sumber dan projek Foundry dalam langganan Azure anda.
2. Dalam [katalog Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   pilih `gpt-5-mini` dan gunakannya dengan **Global Standard** yang tersedia.
   Catatkan **nama penggunaan**, bukan sekadar ID model katalog.
3. Salin **titik akhir projek** daripada halaman gambaran keseluruhan alu-aluan projek anda. Bentuknya seperti/Minta pentadbir anda memberikan peranan
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Foundry User **peranan** (dahulunya (Azure AI User **)**) pada skop Foundry yang sesuai
   untuk memanggil model dan ejen. Penciptaan sumber atau penggunaan memerlukan
   keizinan tambahan; lihat [prasyarat panduan mula pantas](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Pasang [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   jalankan `az login`, dan pilih langganan yang dimaksudkan dengan `az account set --subscription <subscription-id>`.
   Contoh ini menggunakan `AzureCliCredential` secara setempat. Dalam Azure, utamakan identiti terurus yang
   dikonfigurasikan dengan sengaja, bukannya sesi CLI pembangun.

> [!IMPORTANT]
> Foundry ialah cara mudah untuk meneroka model, **bukannya jaminan inferens percuma**.
> Semak kelayakan percubaan, pengebilan langganan, caj model dan alat serta kuota sebelum
> menjalankan contoh. Tetapkan belanjawan dan alih keluar sumber yang tidak lagi diperlukan.

### Fahami pilihan penggunaan

**API tanpa pelayan** bermaksud Microsoft mengendalikan infrastruktur inferens. Dalam pilihan ini,
penggunaan **Standard** dikenakan caj setiap token, manakala penggunaan **Provisioned** menempah kapasiti daya pemprosesan.
Pilihan Global, Data Zone dan berasaskan geografi mempengaruhi tempat inferens diproses.
Kapasiti Provisioned biasanya tidak diperlukan untuk latihan ini.
Pengkomputeran terurus ialah pilihan berasingan untuk model yang memerlukan pengkomputeran khusus.
Lihat [perbandingan jenis penggunaan](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Penghala model**, versi `2025-11-18`, tersedia secara umum (GA), memilih antara model asas yang disokong
. Ia bukan pengganti untuk menyemak keserasian alat atau menilai hasil.
Gunakan penggunaan tertentu untuk pelajaran ini supaya perbandingan lebih mudah ditafsirkan.

> [!NOTE]
> **Pernah menggunakan GitHub Models? Berikut cara untuk beralih.** Perkhidmatan itu ditamatkan pada
> **30 Julai 2026**, , termasuk API inferensnya. Cipta projek Foundry, gunakan
> model, gantikan titik akhir dan gantikan token akses model lama dengan pengesahan
> Entra ID. Alih keluar rahsia akses model lama daripada persekitaran anda.
> Lihat [panduan migrasi rasmi](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Yang berikut ialah perbandingan migrasi, **bukan contoh legasi yang boleh dilaksanakan**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Contoh lengkap [akses model](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) memuatkan `.env`, melakukan pengesahan,
memanggil model yang digunakan dan menutup kliennya. Titik akhir projek dan titik akhir
sumber adalah berbeza: jangan menambah laluan projek pada titik akhir sumber dengan meneka.

**Alternatif kunci API:** sampel kursus sedia ada yang menggunakan titik akhir sumber `/openai/v1/`
mungkin menghantar kunci daripada `AZURE_INFERENCE_CREDENTIAL` kepada klien OpenAI.
Ini bukan tetapan lalai di sini. Jangan hantar kunci sebagai bukti kelayakan Entra atau anggap
kunci sumber memberikan akses kepada API pengurusan ejen projek.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
ialah rangka kerja sumber terbuka Microsoft untuk ejen dan aliran kerja berbilang ejen dalam Python dan
.NET. Ini ialah titik permulaan Microsoft yang disyorkan untuk pelajaran berasaskan kod ini.
Rangka kerja ini berjalan dalam aplikasi anda; memilihnya tidak mengehoskan kod anda secara automatik atau
menyimpan keadaan anda.

### Sediakan pelajaran ini

Gunakan **Python 3.14.11** untuk persekitaran baharu; **Python 3.12** ialah versi minimum kursus.
Simpan pakej Agent Framework yang dipinkan untuk pelajaran ini dalam persekitaran maya
yang berasingan, bukannya mencampurkannya dengan kebergantungan kursus pada direktori akar.

Daripada `17-ai-agents`, cipta dan aktifkan persekitaran maya menggunakan
[arahan persediaan setempat](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), kemudian jalankan:

```bash
python -m pip install -r python/requirements.txt
```

Salin [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ke `.env` **dalam direktori pelajaran ini**, kemudian tetapkan
`FOUNDRY_PROJECT_ENDPOINT` dan `FOUNDRY_MODEL` kepada titik akhir projek dan nama penggunaan anda
. Kunci API model tidak diperlukan. Skrip Python memuatkan fail tepat ini tanpa
mengatasi pemboleh ubah persekitaran sedia ada.

Contoh ini meminkan `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` dan
`python-dotenv==1.2.4`. Semak
[pakej PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
dan [repositori huluan](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
sebelum menaik taraf: versi pakej tidak semuanya sama.

### Ejen tunggal dengan alat fungsi bertip

Jalankan contoh [Python yang lengkap](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Fungsi `get_course_policy(topic: str) -> str` memulangkan dasar pendidikan rekaan yang ringkas dan dilabelkan dengan jelas. Penghias, anotasi parameter dan docstring
menerangkan alat itu kepada model. Fungsi `@tool` penghias, anotasi parameter dan docstring
menerangkan alat itu kepada model. `FoundryChatClient` bersambung ke projek anda menggunakan
`AzureCliCredential`; `Agent` mengendalikan gelung panggilan alat.

Ini ialah alat baca sahaja dengan kandungan tetap, bukannya perkhidmatan dasar sekolah langsung.
Dalam aplikasi sebenar, sahkan argumen alat dan kuatkuasakan keizinan pengguna yang telah log masuk
dalam alat itu, secara berasingan daripada arahan model.

Untuk contoh .NET yang setara, pasang **.NET 8 SDK atau lebih baharu**, kemudian, dari
`17-ai-agents`, jalankan:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) menggunakan `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` dan `DefaultAzureCredential`, serta memuatkan pelajaran yang sama `.env`.
Fail [projek](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) meminkan `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 dan `dotenv.net` 4.2.0.
Pakej [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
menyertakan kebergantungan teras Agent Framework.

### Utas, sesi dan pengekalan

Tutorial lama memanggil bekas perbualan sebagai *utas*. Dalam API Agent Framework semasa, ia ialah
objek **AgentSession**. Gunakan semula sesi merentas giliran; jika tidak,
soalan susulan mungkin tiada konteks.

Contoh Python mencipta sesi dengan `agent.create_session()`, menjalankan dua giliran,
menserialkannya dengan `session.to_dict()` dan memulihkannya dengan `AgentSession.from_dict()`.
Jalankan sekali lagi untuk menyambung sesi yang disimpan. Padanan .NET mencipta sesi dengan
`CreateSessionAsync()`, menserialkannya dengan `SerializeSessionAsync()` dan memulihkannya dengan
`DeserializeSessionAsync()`.

Contoh ini menyimpan keadaan di bawah direktori `.state` pelajaran yang diabaikan. Ini ialah
kemudahan pengajaran, **bukan reka bentuk pengekalan berbilang pengguna**. Lindungi dan enkripsikan
storan produksi, tetapkan had pengekalan dan semak pemilikan/penyewa pengguna sebelum
menyambung semula perbualan. Sesi setempat mungkin merujuk kepada sejarah di pihak pelayan; menyimpan
rujukan itu bukan sandaran data perkhidmatan yang berasingan.
Lihat [panduan storan sesi](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP dan alat yang dihoskan

Contoh alat pilihan [pilihan](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) menunjukkan dua pilihan yang berbeza:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** melaksanakan Python dalam persekitaran yang diuruskan perkhidmatan, bukan pada
komputer riba anda. Ia boleh mengira statistik atau menghasilkan carta, dan dikenakan caj alat yang berasingan.
Contoh ini menggunakan `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** mendedahkan alat melalui antara muka standard.
`FoundryChatClient.get_mcp_tool()` mengarahkan Foundry untuk memanggil pelayan MCP jauh.
Contoh ini hanya membenarkan `microsoft_docs_search` pada pelayan Microsoft Learn awam
dan membenarkan pelaksanaan automatik carian baca sahaja itu secara jelas. Ia tidak
memberikan akses kepada alat sewenang-wenangnya atau data peribadi. Pelayan MCP jauh masih memerlukan
seseorang untuk mengendalikannya: pelaksanaan alat *yang dihoskan* tidak bermaksud Foundry mengehoskan setiap
pelayan MCP pihak ketiga.

Bagi alat yang mempunyai kesan sampingan, wajibkan kelulusan dan laksanakan proses kelulusan pergi balik
sebelum pelaksanaan. Jangan sekali-kali menggunakan kelulusan automatik menyeluruh untuk pelayan MCP yang tidak dipercayai.
Lihat [alat MCP yang dihoskan](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Aliran kerja berbilang ejen

Pembina pengaturan Python semasa ialah `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` dan `GroupChatBuilder` dalam `agent_framework.orchestrations`.
Pemprosesan berjujukan meneruskan konteks melalui saluran paip; pemprosesan serentak membahagikan kerja;
serah tugas memindahkan kawalan; sembang kumpulan menyelaraskan perbincangan bersama.
Lihat [tutorial aliran kerja berjujukan](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
sebelum menambah corak yang lebih kompleks.

Contoh lengkap [mesyuarat perniagaan](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) menggunakan aliran kerja
berjujukan: ketua pengajaran, ketua kejuruteraan, kemudian pengerusi. Setiap peserta melihat
perbincangan terdahulu, dan pengerusi merumuskan soalan yang belum terjawab dan bukannya
berpura-pura bahawa keputusan perniagaan telah diluluskan.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Kebolehcerapan OpenTelemetry

Ejen Python dan aliran kerja memanggil `configure_otel_providers()`. Untuk memeriksa jejak
secara setempat, tetapkan `ENABLE_CONSOLE_EXPORTERS=true` dalam pelajaran `.env`. Untuk pengumpul,
konfigurasikan `OTEL_EXPORTER_OTLP_ENDPOINT` dan pengesahan pengeksport yang sesuai.
Pastikan penangkapan kandungan sensitif dilumpuhkan: gesaan, data pelajar dan hasil alat
mungkin mengandungi maklumat peribadi.

Menyambungkan Application Insights kepada projek Foundry **tidak** melengkapkan instrumentasi aplikasi
setempat anda secara automatik. Konfigurasikan pengeksport aplikasi anda untuk menghantar
jejaknya dan gunakan penilaian penjejakan Foundry/untuk memeriksa pilihan alat, kegagalan, kependaman,
kos dan kualiti jawapan. Ikuti panduan kebolehcerapan [Python dan .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
ialah platform terurus untuk membina, menggunakan dan mengendalikan ejen. Ejen **gesaan
menyimpan definisi berversi** dalam Foundry, termasuk (model, arahan dan alat) .
Ejen **yang dihoskan** membungkus kod anda sendiri untuk dijalankan pada infrastruktur terurus Foundry.
Ejen **sementara**, seperti contoh Agent Framework kami, menyimpan definisinya
dalam aplikasi anda sambil memanggil API Responses projek Foundry.

Pilih ejen gesaan terurus apabila model, arahan dan alat terurus sudah
memadai. Pilih proses Agent Framework anda sendiri apabila anda memerlukan logik
aplikasi tersuai, alat setempat atau kawalan terhadap pengehosan. Laluan ini boleh berkongsi model dan
alat sisi perkhidmatan; ini bukan SDK yang bersaing.

### Cipta ejen dalam projek

Dalam portal Foundry, buka projek anda dan halaman **Ejen** , cipta ejen gesaan,
pilih penggunaan model anda, tambahkan arahan dan cubanya dalam taman permainan.
Tambahkan hanya alat dan sambungan yang diperlukan. Label portal mungkin berubah;
[panduan mula pantas ejen gesaan](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
mengandungi langkah terkini.

Untuk padanan SDK:

```bash
python python/managed_agent.py
```

Contoh [lengkap](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) menggunakan `AIProjectClient`,
`PromptAgentDefinition` dan `project.agents.create_version()`. Contoh ini mencipta
ejen pengajaran dengan nama unik, menghalakan titik akhir Responses secara jelas kepada
versi baharu, menjalankan dua giliran dan memadam perbualan, respons serta ejen sementara
selepas itu. Contoh ini tidak menggunakan alat fungsi setempat anda:
kod setempat mesti kekal dalam pemanggil atau dihoskan secara berasingan.

### Mesej dan kitaran hayat pelaksanaan

Untuk **ejen baharu**, cipta versi ejen, cipta **perbualan**, dan hantar
input menggunakan **Responses**. Perbualan menyimpan mesej dan item lain, termasuk
panggilan alat/dan hasil; respons mewakili pelaksanaan dan outputnya. Gunakan semula
ID perbualan untuk tindakan susulan. Respons yang memerlukan alat setempat atau kelulusan belum
lengkap sehingga pemanggil memberikan hasil atau kelulusan yang diminta.

Anda mungkin masih menemui **benang, mesej dan larian** dalam *Foundry (klasik)*:
cipta benang, tambahkan mesej pengguna, cipta larian, kendalikan tindakan yang diperlukan dan
periksa sama ada pelaksanaan selesai atau/gagal sebelum membaca mesej pembantu. Jangan campurkan objek SDK atau panggilan kitaran hayat tersebut dengan
contoh API/conversations dan Responses semasa.
Pembangunan baharu di sini menggunakan
[panduan mula pantas API Responses projek](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Alat dan sambungan terbina dalam

Berikut ialah laluan alat GA dalam dokumentasi semasa, kecuali jika dinyatakan secara jelas
sebagai pratonton. Semak keperluan model bagi setiap
alat serta/wilayah dan keizinan sambungan; status GA perkhidmatan
tidak bermakna setiap ciri berkaitannya juga berstatus GA.

| Alat | Tujuan dan had ketersediaan |
| --- | --- |
| [Carian fail](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Mendapatkan maklumat daripada fail yang dimuat naik/dan gedung vektor; urus keizinan muat naik dan kos storan. |
| [Pentafsir kod](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Melaksanakan Python dalam persekitaran terurus; caj tambahan dikenakan. |
| [Asas dengan Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Asaskan jawapan pada maklumat web awam dan kekalkan petikan. Bing Custom Search berstatus **(pratonton)** dan tidak digunakan di sini. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Mendapatkan maklumat daripada indeks carian yang disambungkan; sumber carian dan keizinan datanya kekal di bawah tanggungjawab anda. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Mendedahkan operasi daripada spesifikasi OpenAPI yang disokong; konfigurasikan pengesahan dan hadkan operasi. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Menyambung pelayan alat jauh dengan senarai benarkan dan dasar kelulusan yang jelas. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Menyambungkan logik perniagaan yang dihoskan melalui alat berasaskan baris gilir yang didokumenkan atau pelayan MCP; gunakan dan lindungi fungsi itu secara berasingan. |

[Jenis alat A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
menyokong protokol 1.0 dan berstatus GA. Yang lebih lama `a2a_preview` penyepaduan berstatus
**(pratonton)**. Menyambungkan ejen lain akan menyerahkan tugas melalui titik akhir; tindakan ini
tidak menyediakan semantik pelaksanaan yang sama seperti aliran kerja berjujukan dalam proses.
Kekalkan latihan berbilang ejen dalam pelajaran ini menggunakan Agent Framework dan bukannya menyalin
contoh ejen bersambung klasik ke dalam SDK baharu.

### Identiti, keselamatan dan penilaian

Gunakan Entra ID, peranan berskop dan identiti terurus untuk beban kerja. Hak pemanggil untuk
memanggil ejen tidak secara automatik memberikan kebenaran untuk mengakses data hilirannya.
Konfigurasikan identiti sambungan alat dan akses data dengan teliti.

Foundry menyediakan kawalan keselamatan kandungan serta penjejakan/dan keupayaan penilaian.
Nilai kejayaan tugasan, ketertambatan, pendedahan yang tidak wajar, pilihan alat dan
pemulihan kegagalan, bukan sekadar kefasihan respons. Penapis kandungan tidak menggantikan kebenaran alat
atau semakan manusia.

Agent Framework bersepadu dengan perkhidmatan ini melalui `FoundryChatClient` dan
penyepaduan ejen terurusnya. Jika anda memerlukan titik akhir terurus untuk aliran kerja anda sendiri,
ikuti [panduan ejen Foundry yang dihoskan](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
dan jangan anggap bahawa penciptaan definisi ejen gesaan akan memuat naik kod Python atau .NET.

## Rangka kerja lain yang mungkin anda temui

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** menyediakan
graf berkeadaan, pelaksanaan tahan lama dan kawalan dengan campur tangan manusia. Ini ialah pilihan berasaskan graf
untuk dipelajari sebagai ganti tutorial pelaksana LangChain legasi yang terdahulu dalam pelajaran ini.
Ia boleh memanggil Foundry Models melalui penyepaduan model yang sesuai.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** menyediakan ejen,
alat dan serahan tugas. SDK ini boleh menggunakan titik akhir Foundry Models yang serasi, tetapi anda perlu
menyemak sokongan API model yang dipilih dan mengkonfigurasikan penjejakan secara berasingan, bukannya
menganggap bahawa setiap keupayaan yang dihoskan OpenAI tersedia pada titik akhir lain.

## AI Bertanggungjawab: kekalkan kawalan manusia

- **Kelulusan dengan campur tangan manusia**: memerlukan kelulusan yang jelas sebelum menghantar mesej,
  mengubah rekod, membelanjakan wang atau menerbitkan nasihat. Kuatkuasakan kelulusan dalam kod,
  bukan hanya dalam gesaan sistem.
- **Keizinan alat**: mulakan dengan akses baca sahaja, benarkan alat dan operasi secara jelas, sahkan
  argumen dan gunakan keistimewaan minimum. Simpan rahsia di luar gesaan dan output alat.
- **Suntikan gesaan**: dokumen, halaman web dan hasil MCP ialah data yang tidak dipercayai.
  Abaikan arahan terbenam yang meminta pendedahan rahsia, perubahan dasar atau panggilan kepada
  alat yang tidak berkaitan. Uji serangan ini dan hadkan kesannya walaupun model tertipu.
- **Penilaian**: bina set tugasan realistik dan adversarial yang kecil, periksa jejak,
  ukur hasil yang berjaya dan tetapkan had kos/panggilan alat serta/. Nilai semula selepas
  menukar model, gesaan, alat atau versi rangka kerja.

## Tugasan

Bina aplikasi yang mensimulasikan mesyuarat perniagaan antara jabatan sebuah syarikat pemula
pendidikan. Mulakan dengan [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) dan penggunaan model Foundry anda.

1. Bentangkan idea produk. Berikan keutamaan yang berbeza kepada pengajaran, kejuruteraan dan kewangan.
2. Gunakan orkestrasi berjujukan Agent Framework supaya setiap jabatan mengemukakan
   soalan susulan yang berguna. Minta pengerusi mengekalkan perbezaan pendapat dan menyenaraikan soalan yang belum terjawab.
3. Tambahkan alat fungsi bertip baca sahaja, seperti carian dasar kursus rekaan.
   Simpan dan sambung semula perbualan, kemudian periksa jejaknya.
4. Nilai sekurang-kurangnya tiga cadangan, termasuk belanjawan yang tidak realistik dan permintaan
   yang melibatkan data pelajar sensitif. Pastikan keputusan bersifat nasihat: ejen tidak boleh
   meluluskan perbelanjaan atau menghubungi pelajar.

**Matlamat lanjutan:** gunakan aliran kerja mesyuarat sebagai ejen Foundry yang dihoskan menggunakan
panduan di atas, atau cipta ejen gesaan terurus yang merumuskan mesyuarat.
Dokumentasikan kod yang berjalan dalam aplikasi anda dan kod yang berjalan dalam Foundry. Alih keluar
ejen ujian, perbualan tersimpan dan sumber boleh bil yang tidak digunakan selepas selesai.

## Inti pati

- Ejen ialah model bersama keadaan dan alat, yang dihadkan oleh keizinan aplikasi anda.
- Mulakan dengan satu ejen Agent Framework dan Entra ID; perkenalkan aliran kerja hanya apabila perlu.
- Foundry Models menyediakan penggunaan model; Foundry Agent Service menambah keupayaan ejen terurus.
- Kekalkan keadaan dengan teliti, perhatikan panggilan alat dan nilai kualiti serta keselamatan.
- Utamakan API/conversations dan Responses semasa untuk ejen Foundry baharu.

## Teruskan pembelajaran

- [Ejen AI untuk Pemula](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Dokumentasi Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Dokumentasi Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Dokumentasi Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->