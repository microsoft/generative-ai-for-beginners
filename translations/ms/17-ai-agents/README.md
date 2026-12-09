[![Video pelajaran ejen AI (dirakam sebelum kemas kini Disember 2026 ini)](../../../translated_images/ms/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Membina ejen AI

## Pengenalan

Ejen AI menggabungkan model bahasa dengan alat dan keadaan perbualan. Daripada hanya
mencadangkan tindakan, ejen boleh memilih alat yang tersedia, memeriksa hasilnya dan
memutuskan tindakan seterusnya. Anda, sebagai pembangun, menentukan tindakan yang boleh diambilnya.

Pelajaran ini merangkumi tiga komponen pelengkap pada platform Microsoft:

- **Microsoft Agent Framework**: tulis dan orkestrasikan ejen dalam Python atau .NET.
- **Foundry Agent Service**: gunakan perkhidmatan terurus untuk definisi ejen, perbualan dan alat.
- **Microsoft Foundry Models**: cari dan gunakan model yang dipanggil oleh ejen anda.

Video asal memperkenalkan framework terdahulu. Ikuti contoh di bawah untuk
pelaksanaan terkini. Maklumat produk dan pakej telah disemak pada **4 Disember 2026**.

## Matlamat pembelajaran

Selepas mengikuti pelajaran ini, anda akan dapat:

- Menjelaskan definisi ejen **LLM + keadaan + alat** tersebut.
- Membina ejen Agent Framework dengan alat fungsi bertip dan pengesahan Microsoft Entra ID.
- Mengekalkan keadaan perbualan dan menyelaraskan beberapa ejen.
- Memilih antara menjalankan aplikasi ejen sendiri dengan menggunakan Foundry Agent Service.
- Menilai tingkah laku ejen dan melindungi alat dengan keizinan serta kelulusan manusia.

## Apakah ejen AI?

**Ejen AI membolehkan model bahasa besar (LLM) melaksanakan tugas dengan memberikan akses
kepada keadaan dan alat.**

![Ejen menggabungkan model bahasa, keadaan perbualan dan alat untuk bertindak berdasarkan permintaan pengguna.](../../../translated_images/ms/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Model bahasa besar** - Model mentafsir permintaan dan mencadangkan tindakan seterusnya.
Contoh dalam katalog Foundry termasuk `gpt-5-mini` (versi `2025-08-07`),
`gpt-5.4-mini` (versi `2026-03-17`) dan `Llama-3.3-70B-Instruct`. Model ini
tersedia secara umum (GA) dalam
[jadual kitaran hayat model yang disemak](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA tidak bermaksud tersedia di setiap rantau atau serasi dengan setiap alat. Pelajaran ini
menggunakan lalai kursus, `gpt-5-mini`, yang digunakan dengan nama pilihan anda.

**Keadaan** - Sejarah perbualan, hasil alat dan data aplikasi memberikan konteks
untuk giliran seterusnya. Keadaan tidak sama dengan latihan model dan tidak
kekal secara automatik selepas proses dimulakan semula.

**Alat** - Fungsi, perkhidmatan carian, API atau ejen lain melaksanakan tugas tertentu.
Model meminta panggilan alat; aplikasi atau perkhidmatan anda melaksanakannya.
Memberikan alat kepada model tidak memberinya keizinan untuk memintas kawalan akses aplikasi anda.

## Bila hendak menggunakan ejen

Ejen berguna apabila langkah seterusnya bergantung pada maklumat yang ditemukan semasa tugas.
Pembantu pendidikan mungkin mendapatkan panduan kursus, menyemak prasyarat pelajaran dan
mengajukan soalan penjelasan kepada pelajar. Ejen sokongan mungkin mendiagnosis masalah dan merangka
tiket untuk diluluskan oleh seseorang.

Gunakan kod biasa untuk pengiraan tetap atau urutan yang boleh diramal. Gunakan perolehan maklumat dan
satu panggilan model apabila anda hanya memerlukan jawapan yang berasaskan dokumen. Berbilang ejen
menambah kependaman, kos dan kemungkinan kegagalan: mulakan dengan satu dan tambah hanya jika ada sebab yang jelas.

| Keperluan anda | Titik permulaan yang sesuai | Apa yang anda kendalikan |
| --- | --- | --- |
| Logik Python tersuai/logik .NET tersuai, aliran kerja eksplisit dan alat setempat | Microsoft Agent Framework | Aplikasi, pengehosan, storan keadaan dan telemetri anda |
| Definisi ejen terurus, alat di sisi perkhidmatan dan perbualan | Foundry Agent Service | Konfigurasi ejen, akses, penilaian dan sumber yang disambungkan; Foundry mengendalikan perkhidmatan ejen |
| Aplikasi berasaskan graf sedia ada atau ekosistem lain | Framework lain, seperti LangGraph | Aplikasi dan integrasi framework anda; Foundry masih boleh membekalkan model |

Pilihan ini tidak saling mengecualikan. Agent Framework boleh memanggil Foundry Agent Service,
dan kod Agent Framework boleh dipakejkan sebagai ejen yang dihoskan oleh Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
menyediakan katalog model daripada Microsoft, OpenAI dan penyedia lain. Periksa
kad model untuk lesen, kitaran hayat, API yang disokong, panggilan alat, rantau dan harganya.
Jangan anggap bahawa menukar nama model akan mengekalkan tingkah laku ejen.

### Gunakan model dan lakukan pengesahan

1. Ikuti [persediaan penyedia kursus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   dan [panduan mula pantas sumber Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   untuk mencipta sumber dan projek Foundry dalam langganan Azure anda.
2. Dalam [katalog Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   pilih `gpt-5-mini` dan gunakannya dengan penggunaan **Global Standard** yang tersedia.
   Catat **nama penggunaan**, bukan sekadar ID model katalog.
3. Salin **titik akhir projek** daripada halaman alu-aluan/gambaran keseluruhan projek anda. Bentuknya seperti
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Minta pentadbir anda memberikan peranan **Foundry User** tersebut (dahulunya **Azure AI User**) pada skop Foundry yang sesuai
   untuk memanggil model dan ejen. Penciptaan sumber atau penggunaan memerlukan
   keizinan tambahan; lihat [prasyarat panduan mula pantas](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Pasang [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   jalankan `az login`, dan pilih langganan yang dikehendaki dengan `az account set --subscription <subscription-id>`.
   Contoh ini menggunakan `AzureCliCredential` secara setempat. Dalam Azure, utamakan identiti terurus yang
   dikonfigurasikan dengan sengaja, bukannya sesi CLI pembangun.

> [!IMPORTANT]
> Foundry ialah cara mudah untuk meneroka model, **bukan jaminan inferens percuma**.
> Semak kelayakan percubaan, pengebilan langganan, caj model dan alat serta kuota sebelum
> menjalankan contoh. Tetapkan belanjawan dan buang sumber yang tidak lagi diperlukan.

### Fahami pilihan penggunaan

**API tanpa pelayan** bermaksud Microsoft mengendalikan infrastruktur inferens. Dalam
pilihan itu, penggunaan **Standard** dikenakan caj bagi setiap token, manakala penggunaan **Provisioned** memperuntukkan
kapasiti daya pemprosesan. Pilihan Global, Data Zone dan berasaskan geografi mempengaruhi
lokasi inferens diproses. Kapasiti yang diperuntukkan biasanya tidak diperlukan untuk latihan ini.
Pengkomputeran terurus ialah pilihan berasingan untuk model yang memerlukan pengkomputeran khusus.
Lihat [perbandingan jenis penggunaan](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, versi `2025-11-18`, tersedia secara umum dan memilih antara
model asas yang disokong. Ia tidak menggantikan keperluan untuk menyemak keserasian alat atau menilai hasil.
Gunakan penggunaan khusus untuk pelajaran ini supaya perbandingan lebih mudah ditafsirkan.

> [!NOTE]
> **Pernah menggunakan GitHub Models? Begini cara beralih.** Perkhidmatan itu ditamatkan pada
> **30 Julai 2026**, termasuk API inferensnya. Cipta projek Foundry, gunakan
> model, gantikan titik akhir dan gantikan token akses model lama dengan pengesahan
> Entra ID. Buang rahsia akses model lama daripada persekitaran anda.
> Lihat [panduan migrasi rasmi](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Berikut ialah perbandingan migrasi, **bukan contoh legasi yang boleh dilaksanakan**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Contoh lengkap [akses model](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) memuatkan `.env`, melakukan pengesahan,
memanggil model yang digunakan dan menutup kliennya. Titik akhir projek dan titik akhir
sumber adalah berbeza: jangan tambahkan laluan projek pada titik akhir sumber dengan meneka.

**Alternatif kunci API:** sampel kursus sedia ada yang menggunakan titik akhir `/openai/v1/`
sumber boleh menghantar kunci daripada `AZURE_INFERENCE_CREDENTIAL` kepada klien OpenAI.
Ini bukan lalai di sini. Jangan hantar kunci sebagai kelayakan Entra atau menganggap
kunci sumber memberikan akses kepada API pengurusan ejen projek.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
ialah framework sumber terbuka Microsoft untuk ejen dan aliran kerja berbilang ejen dalam Python dan
.NET. Ia ialah titik permulaan Microsoft yang mengutamakan kod dan disyorkan untuk pelajaran ini.
Framework ini berjalan dalam aplikasi anda; memilihnya tidak menghoskan kod anda
atau mengekalkan keadaan anda secara automatik.

### Sediakan pelajaran ini

Gunakan **Python 3.11+**. Walaupun sesetengah SDK Foundry menyokong Python 3.10, pakej
Agent Framework semasa memerlukan 3.11 atau lebih baharu. Kebergantungan khusus pelajaran ini
tidak mengubah keperluan Python untuk bahagian kursus yang lain.

Daripada `17-ai-agents`, cipta dan aktifkan persekitaran maya menggunakan
[arahan persediaan setempat](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), kemudian jalankan:

```bash
python -m pip install -r python/requirements.txt
```

Salin [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) kepada `.env` **dalam direktori pelajaran ini**, kemudian tetapkan
`FOUNDRY_PROJECT_ENDPOINT` dan `FOUNDRY_MODEL` kepada titik akhir projek dan nama penggunaan
anda. Tiada kunci API model diperlukan. Skrip Python memuatkan fail ini secara tepat tanpa
menulis ganti pemboleh ubah persekitaran sedia ada.

Contoh ini menetapkan versi `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` dan
`python-dotenv==1.2.4`. Semak
[pakej PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
dan [repositori huluan](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
sebelum menaik taraf: versi pakej tidak semuanya sama.

### Satu ejen dengan alat fungsi bertip

Jalankan [contoh Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Fungsi `get_course_policy(topic: str) -> str` mengembalikan dasar pendidikan fiksyen yang ringkas
dan dilabel dengan jelas. Penghias, anotasi parameter dan docstring `@tool` tersebut
menerangkan alat kepada model. `FoundryChatClient` bersambung ke projek anda menggunakan
`AzureCliCredential`; `Agent` mengendalikan gelung panggilan alat.

Ini ialah alat baca sahaja dengan kandungan tetap, bukan perkhidmatan dasar sekolah langsung.
Dalam aplikasi sebenar, sahkan argumen alat dan kuatkuasakan keizinan pengguna
yang log masuk dalam alat itu, secara bebas daripada arahan model.

Untuk contoh .NET yang setara, pasang **.NET 8 SDK atau lebih baharu**, kemudian, daripada
`17-ai-agents`, jalankan:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) menggunakan `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` dan `DefaultAzureCredential`, serta memuatkan fail pelajaran yang sama `.env`.
Fail [projek](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) menetapkan versi `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 dan `dotenv.net` 4.2.0.
Pakej [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
membawa masuk kebergantungan teras Agent Framework.

### Thread, sesi dan pengekalan

Tutorial lama memanggil bekas perbualan sebagai *thread*. Dalam API Agent
Framework semasa, ia ialah **AgentSession**. Gunakan semula sesi merentas giliran; jika tidak,
susulan mungkin tiada konteks.

Contoh Python mencipta sesi dengan `agent.create_session()`, menjalankan dua giliran,
mensirialkannya dengan `session.to_dict()` dan memulihkannya dengan `AgentSession.from_dict()`.
Jalankan semula untuk menyambung sesi yang disimpan. Contoh .NET yang setara mencipta sesi dengan
`CreateSessionAsync()`, mensirialkannya dengan `SerializeSessionAsync()` dan memulihkannya dengan
`DeserializeSessionAsync()`.

Contoh ini menyimpan keadaan dalam direktori `.state` pelajaran yang diabaikan. Ini ialah
kemudahan untuk pengajaran, **bukan reka bentuk pengekalan berbilang pengguna**. Lindungi dan sulitkan
storan pengeluaran, tetapkan had pengekalan dan semak pemilikan pengguna/penyewa sebelum
menyambung semula perbualan. Sesi setempat mungkin merujuk kepada sejarah di sisi pelayan; menyimpan
rujukan itu bukan sandaran bebas bagi data perkhidmatan.
Lihat [panduan storan sesi](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP dan alat yang dihoskan

Contoh [alat pilihan](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) menunjukkan dua pilihan yang berbeza:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Penterjemah kod** melaksanakan Python dalam persekitaran yang diuruskan perkhidmatan, bukan pada
komputer riba anda. Ia boleh mengira statistik atau menghasilkan carta dan mempunyai caj alat yang berasingan.
Contoh ini menggunakan `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** mendedahkan alat melalui antara muka standard.
`FoundryChatClient.get_mcp_tool()` memberitahu Foundry supaya memanggil pelayan MCP jauh.
Contoh ini hanya membenarkan `microsoft_docs_search` pada pelayan Microsoft Learn awam
dan membenarkan pelaksanaan automatik carian baca sahaja itu secara eksplisit. Ia tidak
memberikan akses kepada alat sewenang-wenangnya atau data peribadi. Pelayan MCP jauh masih memerlukan
seseorang untuk mengendalikannya: *pelaksanaan alat* yang dihoskan tidak bermaksud Foundry menghoskan setiap
pelayan MCP pihak ketiga.

Untuk alat yang mempunyai kesan sampingan, wajibkan kelulusan dan laksanakan proses pergi balik kelulusan
sebelum pelaksanaan. Jangan sekali-kali gunakan kelulusan automatik menyeluruh untuk pelayan MCP yang tidak dipercayai.
Lihat [alat MCP yang dihoskan](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Aliran kerja berbilang ejen

Pembina orkestrasi Python semasa ialah `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` dan `GroupChatBuilder` dalam `agent_framework.orchestrations`.
Pemprosesan berurutan meneruskan konteks sepanjang saluran paip; pemprosesan serentak
mengagihkan kerja; penyerahan memindahkan kawalan; sembang kumpulan menyelaraskan perbincangan bersama.
Lihat [tutorial aliran kerja berjujukan](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
sebelum menambah corak yang lebih kompleks.

[Contoh mesyuarat perniagaan yang lengkap](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) menggunakan aliran kerja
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
Biarkan tangkapan kandungan sensitif dinyahdayakan: gesaan, data pelajar dan hasil alat
mungkin mengandungi maklumat peribadi.

Menyambungkan Application Insights kepada projek Foundry **tidak** melengkapi aplikasi
setempat anda secara automatik dengan instrumentasi. Konfigurasikan pengeksport aplikasi anda untuk menghantar
jejaknya, dan gunakan penjejakan/penilaian Foundry untuk memeriksa pilihan alat, kegagalan, kependaman,
kos dan kualiti jawapan. Ikuti [panduan kebolehcerapan Python dan .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
ialah platform terurus untuk membina, menggunakan dan mengendalikan ejen. **Ejen
gesaan** menyimpan definisi berversi (model, arahan dan alat) dalam Foundry.
**Ejen dihoskan** membungkus kod anda sendiri untuk dijalankan pada infrastruktur terurus Foundry.
**Ejen sementara**, seperti contoh Agent Framework kami, menyimpan definisinya
dalam aplikasi anda sambil memanggil API Responses projek Foundry.

Pilih ejen gesaan terurus apabila model, arahan dan alat terurus sudah
mencukupi. Pilih proses Agent Framework anda sendiri apabila anda memerlukan logik aplikasi tersuai,
alat setempat atau kawalan ke atas pengehosan. Laluan ini boleh berkongsi model dan
alat sebelah perkhidmatan; kedua-duanya bukan SDK yang bersaing.

### Cipta ejen dalam projek

Dalam portal Foundry, buka projek anda dan halaman **Agents**, cipta ejen gesaan,
pilih deployment anda, tambah arahan dan cubanya dalam taman permainan.
Tambahkan hanya alat dan sambungan yang diperlukan. Label portal mungkin berubah; 
[panduan mula pantas ejen gesaan](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
mengandungi langkah terkini.

Untuk yang setara dalam SDK:

```bash
python python/managed_agent.py
```

[Contoh lengkap](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) menggunakan `AIProjectClient`,
`PromptAgentDefinition` dan `project.agents.create_version()`. Ia mencipta
ejen pengajaran dengan nama unik, menghalakan titik akhir Responsesnya secara eksplisit kepada
versi baharu, menjalankan dua giliran dan memadamkan perbualan, respons serta ejen sementara
selepas itu. Ia tidak menggunakan alat fungsi setempat anda:
kod setempat mesti kekal dalam pemanggil atau dihoskan secara berasingan.

### Mesej dan kitar hayat pelaksanaan

Untuk **ejen baharu**, cipta versi ejen, cipta **perbualan**, dan hantar
input menggunakan **Responses**. Perbualan menyimpan mesej dan item lain, termasuk
panggilan/hasil alat; respons mewakili pelaksanaan dan outputnya. Gunakan semula
ID perbualan untuk tindakan susulan. Respons yang memerlukan alat setempat atau kelulusan belum
selesai sehingga pemanggil memberikan hasil atau kelulusan yang diminta.

Anda mungkin masih menemui **utas, mesej dan larian** dalam *Foundry (klasik)*:
cipta utas, tambah mesej pengguna, cipta larian, kendalikan tindakan yang diperlukan dan
periksa sama ada proses selesai/gagal sebelum membaca mesej pembantu. Jangan campurkan objek SDK tersebut
atau panggilan kitar hayat dengan contoh perbualan/Responses semasa.
Pembangunan baharu di sini mengikuti
[panduan mula pantas API Responses projek](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Alat dan sambungan terbina dalam

Berikut ialah laluan alat GA dalam dokumentasi semasa, kecuali jika dinyatakan secara jelas
sebagai pratonton. Semak keperluan model/rantau dan kebenaran sambungan bagi setiap
alat; status GA bagi perkhidmatan tidak bermakna setiap ciri berkaitan juga GA.


| Alat | Tujuan dan had ketersediaan |
| --- | --- |
| [Carian fail](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Mendapatkan maklumat daripada fail/stor vektor yang dimuat naik; urus kebenaran muat naik dan kos storan. |
| [Pentafsir kod](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Melaksanakan Python dalam persekitaran terurus; caj tambahan dikenakan. |
| [Pembumian dengan Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Membumikan jawapan dengan maklumat web awam dan mengekalkan petikan. Bing Custom Search ialah **(pratonton)** dan tidak digunakan di sini. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Mendapatkan maklumat daripada indeks carian yang disambungkan; sumber carian dan kebenaran datanya kekal di bawah tanggungjawab anda. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Mendedahkan operasi daripada spesifikasi OpenAPI yang disokong; konfigurasikan pengesahan dan hadkan operasi. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Menyambungkan pelayan alat jauh dengan senarai benarkan yang jelas dan dasar kelulusan. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Sambungkan logik perniagaan yang dihoskan melalui alat berasaskan baris gilir yang didokumenkan atau pelayan MCP; gunakan dan amankan fungsi secara berasingan. |

[Jenis alat A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
menyokong protokol 1.0 dan berstatus GA. Integrasi `a2a_preview` yang lebih lama kekal
**(pratonton)**. Menyambungkan ejen lain mendelegasikan kerja merentas titik akhir; ia
tidak memberikan semantik pelaksanaan yang sama seperti aliran kerja berjujukan dalam proses.
Kekalkan latihan berbilang ejen dalam pelajaran ini menggunakan Agent Framework dan bukannya menyalin
contoh ejen bersambung klasik ke dalam SDK baharu.

### Identiti, keselamatan dan penilaian

Gunakan Entra ID, peranan berskop dan identiti terurus untuk beban kerja. Hak pemanggil untuk
memanggil ejen tidak secara automatik membenarkan akses kepada data hilirannya.
Konfigurasikan identiti sambungan alat dan akses data dengan teliti.

Foundry menyediakan kawalan keselamatan kandungan dan keupayaan penjejakan/penilaian.
Nilai kejayaan tugas, keterbumian, pendedahan yang tidak wajar, pilihan alat dan
pemulihan kegagalan, bukan sekadar respons yang lancar. Penapis kandungan tidak menggantikan kebenaran
alat atau semakan manusia.

Agent Framework berintegrasi dengan perkhidmatan ini melalui `FoundryChatClient` dan
integrasi ejen terurusnya. Jika anda memerlukan titik akhir terurus untuk aliran kerja anda sendiri,
ikuti [panduan ejen dihoskan Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
jangan anggap bahawa mencipta definisi ejen gesaan akan memuat naik kod Python atau .NET.

## Rangka kerja lain yang mungkin anda temui

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** menyediakan
graf berkeadaan, pelaksanaan tahan lama dan kawalan human-in-the-loop. Ini ialah pilihan berasaskan graf
untuk dipelajari sebagai ganti tutorial pelaksana LangChain legasi terdahulu dalam pelajaran ini.
Ia boleh memanggil Foundry Models melalui integrasi model yang sesuai.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** menyediakan ejen,
alat dan penyerahan tugas. Ia boleh menggunakan titik akhir Foundry Models yang serasi, tetapi anda mesti
menyemak sokongan API model yang dipilih dan mengkonfigurasikan penjejakan secara berasingan, bukannya
menganggap bahawa setiap keupayaan yang dihoskan OpenAI tersedia pada titik akhir lain.

## AI Bertanggungjawab: pastikan manusia kekal mengawal

- **Kelulusan human-in-the-loop**: perlukan kelulusan jelas sebelum menghantar mesej,
  mengubah rekod, membelanjakan wang atau menerbitkan nasihat. Kuatkuasakan kelulusan dalam kod,
  bukan hanya dalam gesaan sistem.
- **Kebenaran alat**: mulakan dengan akses baca sahaja, senaraikan alat dan operasi yang dibenarkan, sahkan
  argumen dan gunakan keistimewaan minimum. Simpan rahsia di luar gesaan dan output alat.
- **Suntikan gesaan**: dokumen, halaman web dan hasil MCP ialah data yang tidak dipercayai.
  Abaikan arahan terbenam untuk mendedahkan rahsia, mengubah dasar atau memanggil alat yang tidak berkaitan.
  Uji serangan ini dan hadkan kesannya walaupun model tertipu.
- **Penilaian**: bina set kecil tugas realistik dan adversarial, periksa jejak,
  ukur hasil yang berjaya dan tetapkan had masa/panggilan alat/kos. Nilai semula selepas
  mengubah versi model, gesaan, alat atau rangka kerja.

## Tugasan

Bina aplikasi yang mensimulasikan mesyuarat perniagaan antara jabatan sebuah syarikat pemula
pendidikan. Mulakan dengan [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) dan deployment model Foundry anda.

1. Bentangkan idea produk. Berikan keutamaan yang berbeza kepada bahagian pengajaran, kejuruteraan dan kewangan.
2. Gunakan orkestrasi berjujukan Agent Framework supaya setiap bahagian mengemukakan soalan susulan
   yang berguna. Minta pengerusi mengekalkan perbezaan pendapat dan menyenaraikan soalan yang belum terjawab.
3. Tambahkan alat fungsi bertip baca sahaja, seperti carian dasar kursus rekaan.
   Simpan dan sambung semula perbualan, kemudian periksa jejaknya.
4. Nilai sekurang-kurangnya tiga pembentangan, termasuk belanjawan yang tidak realistik dan permintaan
   yang melibatkan data pelajar sensitif. Pastikan keputusan hanya bersifat nasihat: ejen tidak boleh
   membenarkan perbelanjaan atau menghubungi pelajar.

**Matlamat tambahan:** gunakan aliran kerja mesyuarat sebagai ejen dihoskan Foundry menggunakan
panduan pengehosan di atas, atau cipta ejen gesaan terurus untuk merumuskan mesyuarat.
Dokumentasikan kod yang dijalankan dalam aplikasi anda dan kod yang dijalankan dalam Foundry. Alih keluar
ejen ujian, perbualan tersimpan dan sumber boleh dibil yang tidak digunakan apabila selesai.

## Inti pati utama

- Ejen ialah model bersama keadaan dan alat, yang dibataskan oleh kebenaran aplikasi anda.
- Mulakan dengan satu ejen Agent Framework dan Entra ID; perkenalkan aliran kerja hanya apabila perlu.
- Foundry Models menyediakan deployment; Foundry Agent Service menambah keupayaan ejen terurus.
- Kekalkan keadaan dengan sengaja, perhatikan panggilan alat dan nilai kualiti serta keselamatan.
- Utamakan API conversations/Responses semasa untuk ejen Foundry baharu.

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