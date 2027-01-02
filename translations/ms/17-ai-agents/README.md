[![video pelajaran ejen AI (dirakam sebelum kemas kini Disember 2026 ini)](../../../translated_images/ms/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Membina ejen AI

## Pengenalan

Ejen AI menggabungkan model bahasa dengan alat dan keadaan perbualan. Ejen bukan sekadar
mencadangkan tindakan, malah boleh memilih alat yang tersedia, meneliti hasilnya dan
memutuskan tindakan seterusnya. Anda sebagai pembangun menentukan tindakan yang dibenarkan.

Pelajaran ini merangkumi tiga blok binaan saling melengkapi pada platform Microsoft:

- **Microsoft Agent Framework**: menulis dan mengatur ejen dalam Python atau .NET.
- **Foundry Agent Service**: menggunakan perkhidmatan terurus untuk takrifan ejen, perbualan dan alat.
- **Microsoft Foundry Models**: mencari dan menggunakan model yang dipanggil oleh ejen anda.

Video asal memperkenalkan rangka kerja terdahulu. Ikuti contoh di bawah untuk
pelaksanaan semasa. Maklumat produk dan pakej disemak pada **4 Disember 2026**.

## Matlamat pembelajaran

Selepas mengikuti pelajaran ini, anda akan dapat:

- Menerangkan **LLM + keadaan + alat** takrifan ejen.
- Membina ejen Agent Framework dengan alat fungsi bertip dan pengesahan Microsoft Entra ID.
- Mengekalkan keadaan perbualan dan menyelaraskan beberapa ejen.
- Memilih sama ada untuk menjalankan aplikasi ejen sendiri atau menggunakan Foundry Agent Service.
- Menilai tingkah laku ejen dan melindungi alat dengan kebenaran serta kelulusan manusia.

## Apakah ejen AI?

**Ejen AI membolehkan model bahasa besar (LLM) melaksanakan tugas dengan memberikannya akses
kepada keadaan dan alat.**

![Ejen menggabungkan model bahasa, keadaan perbualan dan alat untuk bertindak berdasarkan permintaan pengguna.](../../../translated_images/ms/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Model bahasa besar** - Model mentafsir permintaan dan mencadangkan tindakan seterusnya.
Teks kursus menggunakan lalai `gpt-6-luna` (versi Azure `2026-09-22`), yang digunakan di bawah
nama pilihan anda. Tarikh penamat sokongan yang diterbitkan ialah **11 Mac 2028**. Label GA tidak
mengesahkan ketersediaan di semua rantau, keserasian alat atau jaminan enam bulan.
Ikuti [semakan kitar hayat penyedia](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
kemudian sahkan alat ejen dan keadaan perbualan pelajaran ini pada penggunaan anda.
Gunakan Responses untuk penaakulan dengan alat; panggilan fungsi Chat Completions memerlukan
`reasoning_effort="none"` untuk model ini.

**Keadaan** - Sejarah perbualan, hasil alat dan data aplikasi memberikan konteks
untuk giliran seterusnya. Keadaan tidak sama dengan latihan model dan tidak
kekal secara automatik selepas proses dimulakan semula.

**Alat** - Fungsi, perkhidmatan carian, API atau ejen lain melaksanakan tugas tertentu.
Model meminta panggilan alat; aplikasi atau perkhidmatan anda melaksanakannya.
Memberikan alat kepada model tidak memberinya kebenaran untuk memintas kawalan akses aplikasi anda.

## Bila hendak menggunakan ejen

Ejen berguna apabila langkah seterusnya bergantung pada maklumat yang ditemui semasa menjalankan tugas.
Pembantu pendidikan mungkin mendapatkan panduan kursus, menyemak prasyarat pelajaran dan
mengajukan soalan penjelasan kepada pelajar. Ejen sokongan mungkin mendiagnosis masalah dan merangka
tiket untuk diluluskan oleh seseorang.

Gunakan kod biasa untuk pengiraan tetap atau jujukan yang boleh dijangka. Gunakan pengambilan maklumat dan satu
panggilan model apabila anda hanya memerlukan jawapan berasaskan dokumen. Beberapa ejen
menambah kependaman, kos dan kemungkinan kegagalan: mulakan dengan satu dan tambah lagi hanya atas sebab yang jelas.

| Keperluan anda | Titik permulaan yang sesuai | Perkara yang anda kendalikan |
| --- | --- | --- |
| Logik Python//.NET tersuai, aliran kerja eksplisit dan alat setempat | Microsoft Agent Framework | Aplikasi, hos, storan keadaan dan telemetri anda |
| Takrifan ejen terurus, alat sisi perkhidmatan dan perbualan | Foundry Agent Service | Konfigurasi ejen, akses, penilaian dan sumber bersambung; Foundry mengendalikan perkhidmatan ejen |
| Aplikasi berasaskan graf sedia ada atau ekosistem lain | Rangka kerja lain, seperti LangGraph | Aplikasi dan penyepaduan rangka kerja anda; Foundry masih boleh menyediakan model |

Pilihan ini tidak saling eksklusif. Agent Framework boleh memanggil Foundry Agent Service,
dan kod Agent Framework boleh dibungkus sebagai ejen dihoskan Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
menyediakan katalog model daripada Microsoft, OpenAI dan penyedia lain. Semak kad
model untuk mengetahui lesen, kitar hayat, API yang disokong, panggilan alat, rantau dan harga.
Jangan anggap bahawa menukar nama model akan mengekalkan tingkah laku ejen.

### Gunakan model dan sahkan identiti

1. Ikuti [persediaan penyedia kursus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   dan [panduan mula pantas sumber Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   untuk mencipta sumber dan projek Foundry dalam langganan Azure anda.
2. Dalam [katalog Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   pilih `gpt-6-luna` versi `2026-09-22` dan gunakan model itu dengan **Global Standard** deployment.
   Catatkan **nama deployment**, bukan sekadar ID model katalog.
3. Salin **titik akhir projek** daripada halaman gambaran keseluruhan/selamat datang projek anda. Bentuknya seperti
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Minta pentadbir anda memberikan peranan **Foundry User** sebelum ini dikenali sebagai (dahulunya **Azure AI User**) pada skop Foundry yang sesuai
   untuk memanggil model dan ejen. Penciptaan sumber atau deployment memerlukan
   kebenaran tambahan; lihat [prasyarat panduan mula pantas](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Pasang [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   jalankan `az login`, dan pilih langganan yang dimaksudkan dengan `az account set --subscription <subscription-id>`.
   Contoh menggunakan `AzureCliCredential` secara setempat. Dalam Azure, utamakan identiti terurus yang
   dikonfigurasikan dengan sengaja, bukan sesi CLI pembangun.

> [!IMPORTANT]
> Foundry ialah cara mudah untuk meneroka model, **bukan janji inferens percuma**.
> Semak kelayakan percubaan, pengebilan langganan, caj model dan alat serta kuota sebelum
> menjalankan contoh. Tetapkan belanjawan dan padam sumber yang tidak lagi diperlukan.

### Fahami pilihan deployment

**API tanpa pelayan** bermaksud Microsoft mengendalikan infrastruktur inferens. Dalam
pilihan ini, deployment **Standard** dikenakan caj mengikut token, manakala deployment **Provisioned** menempah
kapasiti pemprosesan. Pilihan Global, Data Zone dan berasaskan geografi mempengaruhi
lokasi pemprosesan inferens. Kapasiti Provisioned biasanya tidak diperlukan untuk latihan ini.
Pengiraan terurus ialah pilihan berasingan untuk model yang memerlukan pengiraan khusus.
Lihat [perbandingan jenis deployment](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Versi**, Model router `2025-11-18`telah mencapai GA dan memilih antara model asas yang disokong.
Ia bukan pengganti kepada semakan keserasian alat atau penilaian hasil.
Gunakan deployment khusus untuk pelajaran ini supaya perbandingan lebih mudah ditafsir.

> [!NOTE]
> **Pernah menggunakan GitHub Models? Begini cara beralih.** Perkhidmatan itu ditamatkan pada
> **30 Julai 2026**, termasuk API inferensnya. Cipta projek Foundry, gunakan
> model, gantikan titik akhir dan gantikan token akses model lama dengan pengesahan Entra ID.
> Buang rahsia akses model lama daripada persekitaran anda.
> Lihat [panduan migrasi rasmi](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Berikut ialah perbandingan migrasi, **bukan contoh legasi yang boleh dilaksanakan**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Contoh lengkap [akses model](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) memuatkan `.env`, mengesahkan identiti,
memanggil model yang digunakan dan menutup kliennya. Titik akhir projek dan titik akhir
sumber berbeza: jangan menambah laluan projek pada titik akhir sumber secara andaian.

**Pilihan kunci API:** sampel kursus sedia ada yang menggunakan titik akhir sumber `/openai/v1/`
mungkin menghantar kunci daripada `AZURE_INFERENCE_CREDENTIAL` kepada klien OpenAI.
Ini bukan tetapan lalai di sini. Jangan hantar kunci sebagai kelayakan Entra atau anggap
kunci sumber memberikan akses kepada API pengurusan ejen projek.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
ialah rangka kerja sumber terbuka Microsoft untuk ejen dan aliran kerja berbilang ejen dalam Python dan
.NET. Ia ialah titik permulaan kod dahulu Microsoft yang disyorkan untuk pelajaran ini.
Rangka kerja ini berjalan dalam aplikasi anda; memilihnya tidak mengehoskan kod anda atau
menyimpan keadaan anda secara automatik.

### Sediakan pelajaran ini

Gunakan **Python 3.14.11** untuk persekitaran baharu; **Python 3.12** ialah versi minimum kursus.
Simpan pakej Agent Framework yang dipinkan untuk pelajaran ini dalam persekitaran maya
berasingan dan jangan campurkannya dengan kebergantungan akar kursus.

Daripada `17-ai-agents`, cipta dan aktifkan persekitaran maya menggunakan
[arahan persediaan setempat](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), kemudian jalankan:

```bash
python -m pip install -r python/requirements.txt
```

Salin [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) kepada `.env` **dalam direktori pelajaran ini**, kemudian tetapkan
`FOUNDRY_PROJECT_ENDPOINT` dan `FOUNDRY_MODEL` kepada titik akhir projek dan deployment anda
nama. Kunci API model tidak diperlukan. Skrip Python memuatkan fail ini dengan tepat tanpa
menggantikan pemboleh ubah persekitaran sedia ada.

Contoh ini meminkan `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` dan
`python-dotenv==1.2.4`. Semak
[pakej PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
dan [repositori huluan](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
sebelum menaik taraf: versi pakej tidak semuanya sama.

### Satu ejen dengan alat fungsi bertip

Jalankan contoh lengkap [Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Fungsi `get_course_policy(topic: str) -> str` memulangkan dasar pendidikan fiksyen yang ringkas dan dilabel dengan jelas.
Penghias `@tool` , anotasi parameter dan docstring
menerangkan alat kepada model. `FoundryChatClient` menyambung kepada projek anda menggunakan
`AzureCliCredential`; `Agent` mengendalikan gelung panggilan alat.

Ini ialah alat baca sahaja dengan kandungan tetap, bukannya perkhidmatan dasar sekolah langsung.
Dalam aplikasi sebenar, sahkan argumen alat dan kuatkuasakan kebenaran pengguna yang
telah log masuk dalam alat itu, secara berasingan daripada arahan model.

Untuk contoh .NET yang setara, pasang **.NET 8 SDK atau yang lebih baharu**, kemudian, daripada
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

Tutorial lama memanggil bekas perbualan sebagai *utas*. Dalam API Agent
Framework semasa, ia ialah **AgentSession**. Gunakan semula sesi antara giliran; jika tidak,
soalan susulan mungkin tiada konteks.

Contoh Python mencipta sesi dengan `agent.create_session()`, menjalankan dua giliran,
mensiriakannya dengan `session.to_dict()` dan memulihkannya dengan `AgentSession.from_dict()`.
Jalankan semula untuk menyambung sesi yang disimpan. Padanan .NET mencipta sesi dengan
`CreateSessionAsync()`, mensiriakannya dengan `SerializeSessionAsync()` dan memulihkannya dengan
`DeserializeSessionAsync()`.

Contoh menyimpan keadaan di bawah direktori `.state` yang diabaikan oleh pelajaran ini. Ini ialah
kemudahan untuk tujuan pengajaran, **bukan reka bentuk pengekalan berbilang pengguna**. Lindungi dan sulitkan
storan produksi, tetapkan had pengekalan dan semak pemilikan pengguna/penyewa sebelum
menyambung semula perbualan. Sesi setempat mungkin merujuk sejarah sisi pelayan; menyimpan
rujukan itu bukan sandaran bebas bagi data perkhidmatan.
Lihat [panduan storan sesi](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP dan alat dihoskan

Contoh alat [pilihan](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) ini menunjukkan dua pilihan berbeza:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Pentafsir kod** melaksanakan Python dalam persekitaran yang diuruskan perkhidmatan, bukan pada
komputer riba anda. Ia boleh mengira statistik atau menghasilkan carta, dan dikenakan caj alat yang berasingan.
Contoh ini menggunakan `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** mendedahkan alat melalui antara muka standard.
`FoundryChatClient.get_mcp_tool()` memberitahu Foundry supaya memanggil pelayan MCP jauh.
Contoh ini hanya membenarkan `microsoft_docs_search` pada pelayan Microsoft Learn awam
dan secara jelas membenarkan pelaksanaan automatik carian baca sahaja itu. Ia tidak
memberikan akses kepada alat sewenang-wenangnya atau data peribadi. Pelayan MCP jauh masih perlu
diurus oleh seseorang: pelaksanaan alat *yang dihoskan* tidak bermakna Foundry mengehoskan setiap
pelayan MCP pihak ketiga.

Bagi alat yang mempunyai kesan sampingan, wajibkan kelulusan dan laksanakan proses ulang alik kelulusan
sebelum pelaksanaan. Jangan sekali-kali menggunakan kelulusan automatik menyeluruh untuk pelayan MCP yang tidak dipercayai.
Lihat [alat MCP yang dihoskan](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Aliran kerja berbilang ejen

Pembina orkestrasi Python semasa ialah `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` dan `GroupChatBuilder` dalam `agent_framework.orchestrations`.
Pemprosesan berjujukan meneruskan konteks melalui saluran paip; pemprosesan serentak mengagihkan kerja
menjalankan kerja; serahan memindahkan kawalan; sembang kumpulan menyelaraskan perbincangan bersama.
Lihat [tutorial aliran kerja berjujukan](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
sebelum menambah corak yang lebih kompleks.

Contoh [mesyuarat perniagaan](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) lengkap menggunakan
aliran kerja berjujukan: ketua pengajaran, ketua kejuruteraan, kemudian pengerusi. Setiap peserta melihat
perbincangan terdahulu, dan pengerusi merumuskan soalan yang belum terjawab dan bukannya
berpura-pura bahawa keputusan perniagaan telah diluluskan.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Pemerhatian OpenTelemetry

Ejen Python dan aliran kerja memanggil `configure_otel_providers()`. Untuk memeriksa jejak
secara setempat, tetapkan `ENABLE_CONSOLE_EXPORTERS=true` dalam pelajaran ini `.env`. Untuk pengumpul,
konfigurasikan `OTEL_EXPORTER_OTLP_ENDPOINT` dan pengesahan pengeksport yang sesuai.
Biarkan penangkapan kandungan sensitif dinyahdayakan: gesaan, data pelajar dan hasil alat
mungkin mengandungi maklumat peribadi.

Menyambungkan Application Insights kepada projek Foundry **tidak** menginstrumentasikan aplikasi
setempat anda secara automatik. Konfigurasikan pengeksport aplikasi anda untuk menghantar
jejaknya, dan gunakan penilaian penjejakan Foundry/untuk memeriksa pilihan alat, kegagalan, kependaman,
kos dan kualiti jawapan. Ikuti panduan pemerhatian [Python dan .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Perkhidmatan Ejen Foundry

[Perkhidmatan Ejen Foundry](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
ialah platform terurus untuk membina, menggunakan dan mengendalikan ejen. Ejen **gesaan
menyimpan takrif berversi** model, arahan dan alat (dalam Foundry.) Ejen
yang dihoskan **membungkus kod anda sendiri untuk dijalankan pada infrastruktur terurus Foundry.** Ejen
sementara **seperti contoh Agent Framework kami, menyimpan takrifnya**, dalam aplikasi anda sambil memanggil API Responses projek Foundry.
Pilih ejen gesaan terurus apabila model, arahan dan alat terurus sudah

mencukupi. Pilih proses Agent Framework anda sendiri apabila anda memerlukan logik aplikasi
tersuai, alat setempat atau kawalan ke atas pengehosan. Laluan ini boleh berkongsi model dan
alat sisi perkhidmatan; kedua-duanya bukan SDK yang bersaing.
Buat ejen dalam projek

### Dalam portal Foundry, buka projek anda dan halaman

Ejen **nya, buat ejen** gesaan, pilih penggunaan anda, tambah arahan dan cubanya dalam taman permainan.
Tambah hanya alat dan sambungan yang diperlukan. Label portal mungkin berubah;
panduan mula pantas ejen gesaan
[mengandungi langkah terkini.](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
Untuk padanan setara SDK:

Contoh

```bash
python python/managed_agent.py
```

lengkap [menggunakan](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) dan `AIProjectClient`,
`PromptAgentDefinition` . Contoh ini mencipta ejen pengajaran yang dinamakan `project.agents.create_version()`secara unik, menghalakan titik akhir Responses secara jelas kepada
versi baharu, menjalankan dua giliran dan memadam perbualan, respons serta ejen sementara
selepas itu. Ia tidak menggunakan alat fungsi setempat anda:
kod setempat mesti kekal dalam pemanggil atau dihoskan secara berasingan.
Mesej dan kitar hayat pelaksanaan

### Untuk

ejen baharu **cipta versi ejen, cipta**, perbualan **dan hantar**, input menggunakan
Responses **Perbualan menyimpan mesej dan item lain, termasuk**. panggilan alat
dan hasilnya; respons mewakili pelaksanaan dan outputnya. Gunakan semula ID/perbualan untuk susulan. Respons yang memerlukan alat setempat atau kelulusan belum
lengkap sehingga pemanggil memberikan hasil atau kelulusan yang diminta.
Anda mungkin masih menemui

utas, mesej dan larian **dalam** Foundry klasik *cipta utas, tambah mesej pengguna, cipta larian, kendalikan tindakan yang diperlukan dan (periksa kegagalan)*:
pelengkapan sebelum membaca mesej pembantu. Jangan campurkan objek SDK atau panggilan kitar hayat
tersebut dengan contoh perbualan/dan Responses semasa.
Pembangunan baharu di sini mengikuti/panduan mula pantas API Responses projek
Alat terbina dalam dan sambungan
[Yang berikut ialah laluan alat GA dalam dokumentasi semasa, kecuali yang ditandakan secara jelas](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### sebagai pratonton. Semak keperluan rantau model setiap

alat
dan kebenaran sambungan; status GA perkhidmatan
tidak bermakna setiap ciri berkaitan turut berstatus GA./Alat
Tujuan dan had ketersediaan

| Carian fail | Mendapatkan maklumat daripada fail yang dimuat naik |
| --- | --- |
| [dan stor vektor; urus kebenaran muat naik dan kos storan.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Pentafsir kod/Melaksanakan Python dalam persekitaran terurus; caj tambahan dikenakan. |
| [Pembumian dengan Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Membumikan jawapan dengan maklumat web awam dan mengekalkan petikan. Bing Custom Search berstatus |
| [pratonton](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | dan tidak digunakan di sini. **(Azure AI Search)** Foundry IQ |
| [Mendapatkan maklumat daripada indeks carian yang disambungkan; sumber carian dan kebenaran datanya kekal tanggungjawab anda. / OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Mendedahkan operasi daripada spesifikasi OpenAPI yang disokong; konfigurasikan pengesahan dan hadkan operasi. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Menyambungkan pelayan alat jauh dengan senarai benarkan dan dasar kelulusan yang jelas. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Menyambungkan logik perniagaan yang dihoskan melalui alat berasaskan baris gilir yang didokumenkan atau pelayan MCP; gunakan dan amankan fungsi itu secara berasingan. |
| [Jenis alat A2A](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | menyokong protokol 1.0 dan berstatus GA. Yang lebih lama |

[penyepaduan kekal berstatus `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
pratonton `a2a_preview` Menyambungkan ejen lain menyerahkan kerja merentas titik akhir; ia
**(tidak menyediakan semantik pelaksanaan yang sama seperti aliran kerja berjujukan dalam proses.)**. Kekalkan latihan berbilang ejen dalam pelajaran ini dalam Agent Framework dan bukannya menyalin
contoh ejen bersambung klasik ke dalam SDK baharu.
Identiti, keselamatan dan penilaian
Gunakan Entra ID, peranan berskop dan identiti terurus untuk beban kerja. Hak pemanggil untuk

### memanggil ejen tidak secara automatik membenarkan akses kepada data hilirannya.

Konfigurasikan identiti sambungan alat dan akses data dengan teliti.
Foundry menyediakan kawalan keselamatan kandungan dan keupayaan penjejakan
serta penilaian.

Nilai kejayaan tugas, pembumian, pendedahan yang tidak wajar, pilihan alat dan/pemulihan daripada kegagalan, bukan sekadar respons yang lancar. Penapis kandungan tidak menggantikan
keizinan alat atau semakan manusia.
Agent Framework disepadukan dengan perkhidmatan ini melalui
dan

penyepaduan ejen terurusnya. Jika anda memerlukan titik akhir terurus untuk aliran kerja anda sendiri, `FoundryChatClient` ikuti
panduan ejen dihoskan Foundry
dan jangan anggap bahawa mencipta takrif ejen gesaan akan memuat naik kod Python atau .NET. [Rangka kerja lain yang mungkin anda temui](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
LangGraph

## menyediakan

**[graf berkeadaan, pelaksanaan tahan lama dan kawalan dengan campur tangan manusia. Ia ialah pilihan berasaskan graf](https://docs.langchain.com/oss/python/langgraph/overview)** untuk dipelajari sebagai ganti tutorial pelaksana LangChain legasi terdahulu dalam pelajaran ini.
Ia boleh memanggil Foundry Models melalui penyepaduan model yang sesuai.
OpenAI Agents SDK
menyediakan ejen,

**[alat dan serahan. Ia boleh menggunakan titik akhir Foundry Models yang serasi, tetapi anda mesti](https://openai.github.io/openai-agents-python/)** menyemak sokongan API model yang dipilih dan mengkonfigurasikan penjejakan secara berasingan, bukannya
menganggap setiap keupayaan yang dihoskan OpenAI tersedia pada titik akhir lain.
AI Bertanggungjawab: pastikan manusia kekal mengawal
Kelulusan dengan campur tangan manusia

## memerlukan kelulusan jelas sebelum menghantar mesej,

- **mengubah rekod, membelanjakan wang atau menerbitkan nasihat. Kuatkuasakan kelulusan dalam kod,**: bukan dalam gesaan sistem sahaja.
  Kebenaran alat
  mulakan dengan akses baca sahaja, benarkan alat dan operasi tertentu, sahkan
- **argumen dan gunakan keistimewaan minimum. Simpan rahsia di luar gesaan dan output alat.**: Suntikan gesaan
  dokumen, halaman web dan hasil MCP ialah data yang tidak dipercayai.
- **Abaikan arahan terbenam untuk mendedahkan rahsia, mengubah dasar atau memanggil alat yang tidak berkaitan.**: Uji serangan ini dan hadkan kesannya walaupun model terpedaya.
  Penilaian
  bina set kecil tugas realistik dan adversarial, periksa jejak,
- **ukur hasil yang berjaya dan tetapkan had masa,**: panggilan alat dan
  kos. Nilai semula selepas/menukar model, gesaan, alat atau versi rangka kerja./Tugasan
  Bina aplikasi yang mensimulasikan mesyuarat perniagaan antara jabatan sebuah

## syarikat pemula pendidikan. Mulakan dengan

meeting.py
dan penggunaan model Foundry anda. [Bentangkan idea produk. Berikan keutamaan yang berbeza kepada bahagian pengajaran, kejuruteraan dan kewangan.](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) Gunakan orkestrasi berjujukan Agent Framework supaya setiap jabatan mengemukakan soalan

1. susulan yang berguna. Minta pengerusi mengekalkan perbezaan pendapat dan menyenaraikan soalan yang belum terjawab.
2. Tambah alat fungsi bertip baca sahaja, seperti carian dasar kursus rekaan.
   Simpan dan sambung semula perbualan, kemudian periksa jejaknya.
3. Nilai sekurang-kurangnya tiga pembentangan, termasuk belanjawan yang tidak realistik dan permintaan
   yang melibatkan data pelajar sensitif. Pastikan keputusan berbentuk nasihat: ejen tidak boleh
4. meluluskan perbelanjaan atau menghubungi pelajar.
   Matlamat lanjutan
   gunakan aliran kerja mesyuarat sebagai ejen dihoskan Foundry menggunakan

**panduan pengehosan di atas, atau cipta ejen gesaan terurus yang merumuskan mesyuarat.:** Dokumentasikan kod yang berjalan dalam aplikasi anda dan yang berjalan dalam Foundry. Alih keluar
ejen ujian, perbualan tersimpan dan sumber berbayar yang tidak digunakan setelah selesai.
Perkara utama
Ejen ialah model bersama keadaan dan alat, yang dibatasi oleh kebenaran aplikasi anda.

## Mulakan dengan satu ejen Agent Framework dan Entra ID; perkenalkan aliran kerja hanya apabila diperlukan.

- Foundry Models menyediakan penggunaan model; Foundry Agent Service menambah keupayaan ejen terurus.
- Kekalkan keadaan dengan sengaja, pantau panggilan alat dan nilai kualiti serta keselamatan.
- Utamakan API perbualan dan
- Responses semasa untuk ejen Foundry baharu.
- Teruskan pembelajaran/AI Agents for Beginners

## Dokumentasi Microsoft Agent Framework

- [Dokumentasi Foundry Agent Service](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Dokumentasi Microsoft Foundry Models](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Dokumentasi Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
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