[![Video pelajaran tentang agen AI (direkam sebelum pembaruan Desember 2026 ini)](../../../translated_images/id/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Membangun agen AI

## Pendahuluan

Agen AI menggabungkan model bahasa dengan alat dan status percakapan. Alih-alih hanya
menyarankan tindakan, agen dapat memilih alat yang tersedia, memeriksa hasilnya, dan
memutuskan tindakan selanjutnya. Anda sebagai pengembang menentukan tindakan yang boleh dilakukannya.

Pelajaran ini membahas tiga komponen yang saling melengkapi di platform Microsoft:

- **Microsoft Agent Framework**: menulis dan mengorkestrasi agen dalam Python atau .NET.
- **Foundry Agent Service**: menggunakan layanan terkelola untuk definisi agen, percakapan, dan alat.
- **Microsoft Foundry Models**: menemukan dan men-deploy model yang dipanggil oleh agen Anda.

Video asli memperkenalkan framework yang lebih lama. Ikuti contoh di bawah ini untuk
implementasi saat ini. Informasi produk dan paket diperiksa pada **4 Desember 2026**.

## Tujuan pembelajaran

Setelah mengikuti pelajaran ini, Anda akan mampu:

- Menjelaskan definisi agen sebagai **LLM + status + alat** dalam sebuah agen.
- Membangun agen Agent Framework dengan alat fungsi bertipe dan autentikasi Microsoft Entra ID.
- Mempertahankan status percakapan dan mengoordinasikan beberapa agen.
- Memilih antara menjalankan aplikasi agen sendiri dan menggunakan Foundry Agent Service.
- Mengevaluasi perilaku agen dan melindungi alat dengan izin serta persetujuan manusia.

## Apa itu agen AI?

**Agen AI memungkinkan model bahasa besar (LLM) melakukan tugas dengan memberinya akses
ke status dan alat.**

![Agen menggabungkan model bahasa, status percakapan, dan alat untuk menindaklanjuti permintaan pengguna.](../../../translated_images/id/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Model bahasa besar** - Model menafsirkan permintaan dan mengusulkan tindakan selanjutnya.
Contoh dalam katalog Foundry meliputi `gpt-5-mini` (versi `2025-08-07`),
`gpt-5.4-mini` (versi `2026-03-17`) dan `Llama-3.3-70B-Instruct`. Model-model ini
tersedia secara umum (GA) menurut
[tabel siklus hidup model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA tidak berarti tersedia di setiap wilayah atau kompatibel dengan setiap alat. Pelajaran ini
menggunakan model default kursus, `gpt-5-mini`, yang di-deploy dengan nama pilihan Anda.

**Status** - Riwayat percakapan, hasil alat, dan data aplikasi menyediakan konteks
untuk giliran berikutnya. Status tidak sama dengan pelatihan model dan tidak
secara otomatis bertahan saat proses dimulai ulang.

**Alat** - Fungsi, layanan pencarian, API, atau agen lain melakukan tugas tertentu.
Model meminta pemanggilan alat; aplikasi Anda atau layanan yang menjalankannya.
Memberi model sebuah alat tidak memberinya izin untuk melewati kontrol akses aplikasi Anda.

## Kapan menggunakan agen

Agen berguna ketika langkah selanjutnya bergantung pada informasi yang ditemukan selama tugas berlangsung.
Asisten pendidikan dapat mengambil panduan kursus, memeriksa prasyarat pelajaran, dan
mengajukan pertanyaan klarifikasi kepada peserta didik. Agen dukungan dapat mendiagnosis masalah dan membuat draf
tiket untuk disetujui oleh manusia.

Gunakan kode biasa untuk perhitungan tetap atau urutan yang dapat diprediksi. Gunakan retrieval dan
satu panggilan model jika Anda hanya memerlukan jawaban yang didasarkan pada dokumen. Beberapa agen
menambah latensi, biaya, dan potensi kegagalan: mulailah dengan satu agen dan tambahkan agen lain hanya jika ada alasan yang jelas.

| Kebutuhan Anda | Titik awal yang sesuai | Yang Anda operasikan |
| --- | --- | --- |
| Logika Python/.NET kustom, alur kerja eksplisit, dan alat lokal | Microsoft Agent Framework | Aplikasi, hosting, penyimpanan status, dan telemetri Anda |
| Definisi agen terkelola, alat di sisi layanan, dan percakapan | Foundry Agent Service | Konfigurasi agen, akses, evaluasi, dan sumber daya yang terhubung; Foundry mengoperasikan layanan agen |
| Aplikasi berbasis graf yang sudah ada atau ekosistem lain | Framework lain, seperti LangGraph | Aplikasi dan integrasi framework Anda; Foundry tetap dapat menyediakan model |

Pilihan-pilihan ini tidak saling mengecualikan. Agent Framework dapat memanggil Foundry Agent Service,
dan kode Agent Framework dapat dikemas sebagai agen yang di-host di Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
menyediakan katalog model dari Microsoft, OpenAI, dan penyedia lainnya. Periksa
kartu model untuk lisensi, siklus hidup, API yang didukung, pemanggilan alat, wilayah, dan harganya.
Jangan menganggap bahwa mengubah nama model akan mempertahankan perilaku agen.

### Deploy model dan lakukan autentikasi

1. Ikuti [pengaturan penyedia kursus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   dan [panduan cepat sumber daya Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   untuk membuat sumber daya dan proyek Foundry di langganan Azure Anda.
2. Di [katalog Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   pilih `gpt-5-mini` dan deploy menggunakan deployment **Global Standard** yang tersedia.
   Catat **nama deployment**, bukan hanya ID model katalog.
3. Salin **endpoint proyek** dari halaman selamat datang/ringkasan proyek Anda. Bentuknya seperti
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Mintalah administrator Anda memberikan peran **Foundry User** kepada Anda (sebelumnya bernama **Azure AI User**) pada cakupan Foundry yang sesuai
   untuk memanggil model dan agen. Membuat sumber daya atau deployment memerlukan
   izin tambahan; lihat [prasyarat panduan cepat](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Instal [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   jalankan `az login`, dan pilih langganan yang dimaksud dengan `az account set --subscription <subscription-id>`.
   Contoh-contoh ini menggunakan `AzureCliCredential` secara lokal. Di Azure, sebaiknya gunakan identitas terkelola yang
   dikonfigurasi secara khusus, bukan sesi CLI pengembang.

> [!IMPORTANT]
> Foundry memudahkan eksplorasi model, **tetapi tidak menjanjikan inferensi gratis**.
> Periksa kelayakan uji coba, penagihan langganan, biaya model dan alat, serta kuota sebelum
> menjalankan contoh. Tetapkan anggaran dan hapus sumber daya yang tidak lagi diperlukan.

### Memahami pilihan deployment

**Serverless API** berarti Microsoft mengoperasikan infrastruktur inferensi. Dalam
pilihan tersebut, deployment **Standard** dikenai biaya per token, sedangkan deployment **Provisioned** mencadangkan
kapasitas throughput. Pilihan Global, Data Zone, dan berbasis geografi memengaruhi
tempat inferensi diproses. Kapasitas Provisioned biasanya tidak diperlukan untuk latihan ini.
Managed compute adalah pilihan terpisah untuk model yang memerlukan komputasi khusus.
Lihat [perbandingan jenis deployment](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, versi `2025-11-18`, berstatus GA dan memilih di antara model dasar
yang didukung. Ini bukan pengganti pemeriksaan kompatibilitas alat atau evaluasi hasil.
Gunakan deployment tertentu untuk pelajaran ini agar perbandingan lebih mudah ditafsirkan.

> [!NOTE]
> **Pernah menggunakan GitHub Models? Berikut cara beralih.** Layanan tersebut dihentikan pada
> **30 Juli 2026**, termasuk API inferensinya. Buat proyek Foundry, deploy
> model, ganti endpoint, dan ganti token akses model lama dengan autentikasi
> Entra ID. Hapus rahasia akses model lama dari lingkungan Anda.
> Lihat [panduan migrasi resmi](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Berikut adalah perbandingan migrasi, **bukan contoh lama yang dapat dijalankan**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Contoh lengkap [akses model](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) memuat `.env`, melakukan autentikasi,
memanggil model yang di-deploy, dan menutup kliennya. Endpoint proyek dan
endpoint sumber daya berbeda: jangan menambahkan jalur proyek ke endpoint sumber daya dengan menebak-nebak.

**Alternatif kunci API:** contoh kursus yang ada dan menggunakan endpoint `/openai/v1/`
sumber daya dapat meneruskan kunci dari `AZURE_INFERENCE_CREDENTIAL` ke klien OpenAI.
Ini bukan pilihan default di sini. Jangan meneruskan kunci sebagai kredensial Entra atau menganggap
kunci sumber daya memberikan akses ke API manajemen agen proyek.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
adalah framework sumber terbuka Microsoft untuk agen dan alur kerja multiagen dalam Python dan
.NET. Ini adalah titik awal berbasis kode yang direkomendasikan Microsoft untuk pelajaran ini.
Framework ini berjalan di aplikasi Anda; memilihnya tidak secara otomatis meng-host
kode Anda atau menyimpan status Anda secara persisten.

### Menyiapkan pelajaran ini

Gunakan **Python 3.11+**. Meskipun beberapa SDK Foundry mendukung Python 3.10, paket
Agent Framework saat ini memerlukan versi 3.11 atau lebih baru. Dependensi khusus pelajaran ini
tidak mengubah persyaratan Python untuk bagian kursus lainnya.

Dari `17-ai-agents`, buat dan aktifkan lingkungan virtual menggunakan
[petunjuk penyiapan lokal](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), lalu jalankan:

```bash
python -m pip install -r python/requirements.txt
```

Salin [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ke `.env` **di direktori pelajaran ini**, lalu tetapkan
`FOUNDRY_PROJECT_ENDPOINT` dan `FOUNDRY_MODEL` ke endpoint proyek dan nama deployment
Anda. Tidak diperlukan kunci API model. Skrip Python memuat file ini secara khusus tanpa
menimpa variabel lingkungan yang sudah ada.

Contoh-contoh ini menetapkan versi `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` dan
`python-dotenv==1.2.4`. Periksa
[paket PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
dan [repositori upstream](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
sebelum meningkatkan versi: versi paket tidak semuanya sama.

### Satu agen dengan alat fungsi bertipe

Jalankan [contoh Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Fungsi `get_course_policy(topic: str) -> str` mengembalikan kebijakan pendidikan fiktif yang singkat dan
diberi label dengan jelas. Dekorator `@tool` , anotasi parameter, dan docstring
menjelaskan alat tersebut kepada model. `FoundryChatClient` terhubung ke proyek Anda menggunakan
`AzureCliCredential`; `Agent` menangani loop pemanggilan alat.

Ini adalah alat baca-saja dengan konten tetap, bukan layanan kebijakan sekolah langsung.
Dalam aplikasi nyata, validasi argumen alat dan terapkan izin pengguna yang masuk
di dalam alat, terlepas dari instruksi model.

Untuk contoh .NET yang setara, instal **.NET 8 SDK atau yang lebih baru**, lalu, dari
`17-ai-agents`, jalankan:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) menggunakan `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` dan `DefaultAzureCredential`, serta memuat file pelajaran yang sama `.env`.
File [proyek](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) menetapkan versi `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 dan `dotenv.net` 4.2.0.
Paket [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
menyertakan dependensi inti Agent Framework.

### Thread, sesi, dan persistensi

Tutorial lama menyebut wadah percakapan sebagai *thread*. Dalam API Agent
Framework saat ini, wadah tersebut disebut **AgentSession**. Gunakan kembali sesi di seluruh giliran; jika tidak,
tindak lanjut mungkin tidak memiliki konteks.

Contoh Python membuat sesi dengan `agent.create_session()`, menjalankan dua giliran,
melakukan serialisasi dengan `session.to_dict()` dan memulihkannya dengan `AgentSession.from_dict()`.
Jalankan kembali untuk melanjutkan sesi yang tersimpan. Contoh .NET yang setara membuat sesi dengan
`CreateSessionAsync()`, melakukan serialisasi dengan `SerializeSessionAsync()` dan memulihkannya dengan
`DeserializeSessionAsync()`.

Contoh-contoh ini menyimpan status di direktori `.state` pelajaran yang diabaikan. Ini adalah
kemudahan untuk pembelajaran, **bukan rancangan persistensi multipengguna**. Lindungi dan enkripsi
penyimpanan produksi, tetapkan batas retensi, dan periksa kepemilikan pengguna/tenant sebelum
melanjutkan percakapan. Sesi lokal dapat merujuk ke riwayat di sisi server; menyimpan
referensi itu bukanlah cadangan independen dari data layanan.
Lihat [panduan penyimpanan sesi](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP dan alat yang di-host

Contoh [alat opsional](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) menunjukkan dua pilihan yang berbeda:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** menjalankan Python di lingkungan yang dikelola layanan, bukan di
laptop Anda. Alat ini dapat menghitung statistik atau membuat grafik, dan memiliki biaya alat tersendiri.
Contoh ini menggunakan `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** menyediakan alat melalui antarmuka standar.
`FoundryChatClient.get_mcp_tool()` memerintahkan Foundry untuk memanggil server MCP jarak jauh.
Contoh ini hanya mengizinkan `microsoft_docs_search` pada server Microsoft Learn publik
dan secara eksplisit mengizinkan eksekusi otomatis pencarian baca-saja tersebut. Ini tidak
memberikan akses ke alat sembarang atau data pribadi. Server MCP jarak jauh tetap memerlukan
seseorang untuk mengoperasikannya: *eksekusi alat* yang di-host tidak berarti Foundry meng-host setiap
server MCP pihak ketiga.

Untuk alat dengan efek samping, wajibkan persetujuan dan implementasikan proses bolak-balik persetujuan
sebelum eksekusi. Jangan pernah menggunakan persetujuan otomatis menyeluruh untuk server MCP yang tidak tepercaya.
Lihat [alat MCP yang di-host](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Alur kerja multiagen

Builder orkestrasi Python saat ini adalah `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` dan `GroupChatBuilder` dalam `agent_framework.orchestrations`.
Pemrosesan berurutan meneruskan konteks melalui pipeline; pemrosesan bersamaan membagi
pekerjaan; handoff memindahkan kendali; group chat mengoordinasikan diskusi bersama.
Lihat [tutorial alur kerja berurutan](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
sebelum menambahkan pola yang lebih kompleks.

[Contoh rapat bisnis lengkap](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) menggunakan alur kerja
berurutan: pemimpin pengajaran, pemimpin teknik, lalu ketua. Setiap peserta melihat
diskusi sebelumnya, dan ketua merangkum pertanyaan yang belum terjawab alih-alih
berpura-pura bahwa keputusan bisnis telah disetujui.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observabilitas OpenTelemetry

Agen Python dan alur kerja memanggil `configure_otel_providers()`. Untuk memeriksa trace
secara lokal, atur `ENABLE_CONSOLE_EXPORTERS=true` di pelajaran `.env`. Untuk collector,
konfigurasi `OTEL_EXPORTER_OTLP_ENDPOINT` dan autentikasi exporter yang sesuai.
Biarkan pengambilan konten sensitif tetap dinonaktifkan: prompt, data peserta didik, dan hasil alat
mungkin berisi informasi pribadi.

Menghubungkan Application Insights ke proyek Foundry **tidak** menginstrumentasi
aplikasi lokal Anda secara otomatis. Konfigurasikan exporter aplikasi Anda untuk mengirim
trace-nya, dan gunakan tracing/evaluasi Foundry untuk memeriksa pilihan alat, kegagalan, latensi,
biaya, dan kualitas jawaban. Ikuti [panduan observabilitas Python dan .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
adalah platform terkelola untuk membangun, menerapkan, dan mengoperasikan agen. **Agen
prompt** menyimpan definisi berversi (model, instruksi, dan alat) di Foundry.
**Agen ter-host** mengemas kode Anda sendiri agar dijalankan di infrastruktur yang dikelola Foundry.
**Agen sementara**, seperti contoh Agent Framework kita, menyimpan definisinya
di aplikasi Anda sambil memanggil Responses API proyek Foundry.

Pilih agen prompt terkelola jika model, instruksi, dan alat terkelola sudah
memadai. Pilih proses Agent Framework Anda sendiri jika Anda membutuhkan logika aplikasi
khusus, alat lokal, atau kendali atas hosting. Jalur-jalur ini dapat menggunakan model dan
alat sisi layanan yang sama; keduanya bukan SDK yang saling bersaing.

### Membuat agen di proyek

Di portal Foundry, buka proyek Anda dan halaman **Agents**-nya, buat agen prompt,
pilih deployment Anda, tambahkan instruksi, lalu coba di playground.
Tambahkan hanya alat dan koneksi yang diperlukan. Label portal dapat berubah; 
[panduan memulai cepat agen prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
memuat langkah-langkah terbaru.

Untuk padanan SDK:

```bash
python python/managed_agent.py
```

[Contoh lengkap](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) menggunakan `AIProjectClient`,
`PromptAgentDefinition` dan `project.agents.create_version()`. Contoh ini membuat
agen pengajaran dengan nama unik, secara eksplisit mengarahkan endpoint Responses-nya ke versi baru,
menjalankan dua giliran, lalu menghapus percakapan, respons, dan agen sementara
setelahnya. Contoh ini tidak menerapkan alat fungsi lokal Anda:
kode lokal harus tetap berada di pemanggil atau di-host secara terpisah.

### Pesan dan siklus hidup eksekusi

Untuk **agen baru**, buat versi agen, buat **percakapan**, lalu kirimkan
input menggunakan **Responses**. Percakapan menyimpan pesan dan item lainnya, termasuk
pemanggilan/hasil alat; respons merepresentasikan eksekusi dan keluarannya. Gunakan kembali
ID percakapan untuk tindak lanjut. Respons yang memerlukan alat lokal atau persetujuan belum
selesai sampai pemanggil memberikan hasil atau persetujuan yang diminta.

Anda mungkin masih menemukan **threads, messages, dan runs** di *Foundry (classic)*:
buat thread, tambahkan pesan pengguna, buat run, tangani tindakan yang diwajibkan, lalu
periksa apakah proses selesai/gagal sebelum membaca pesan asisten. Jangan mencampur
objek SDK atau pemanggilan siklus hidup tersebut dengan contoh conversations/Responses saat ini.
Pengembangan baru di sini mengikuti
[panduan memulai cepat project Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Alat dan koneksi bawaan

Berikut ini adalah jalur alat GA dalam dokumentasi saat ini, kecuali jika secara eksplisit
ditandai sebagai pratinjau. Periksa persyaratan model/wilayah dan izin koneksi setiap
alat; status GA layanan tidak membuat setiap fitur terkait berstatus GA.


| Alat | Tujuan dan batas ketersediaan |
| --- | --- |
| [Pencarian file](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Mengambil informasi dari file yang diunggah/penyimpanan vektor; kelola izin unggah dan biaya penyimpanan. |
| [Interpreter kode](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Menjalankan Python di lingkungan terkelola; dikenakan biaya tambahan. |
| [Grounding dengan Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Mendasarkan jawaban pada informasi web publik dan mempertahankan sitasi. Bing Custom Search berstatus **(pratinjau)** dan tidak digunakan di sini. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Mengambil informasi dari indeks pencarian yang terhubung; sumber daya pencarian dan izin datanya tetap menjadi tanggung jawab Anda. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Mengekspos operasi dari spesifikasi OpenAPI yang didukung; konfigurasikan autentikasi dan batasi operasi. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Menghubungkan server alat jarak jauh dengan daftar izin eksplisit dan kebijakan persetujuan. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Menghubungkan logika bisnis ter-host Anda melalui alat berbasis antrean yang terdokumentasi atau server MCP; terapkan dan amankan fungsi tersebut secara terpisah. |

[Jenis alat A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
mendukung protokol 1.0 dan berstatus GA. Integrasi `a2a_preview` yang lebih lama tetap
berstatus **(pratinjau)**. Menghubungkan agen lain mendelegasikan pekerjaan ke seluruh endpoint; hal itu
tidak memberikan semantik eksekusi yang sama dengan alur kerja berurutan dalam proses.
Pertahankan latihan multiagen dalam pelajaran ini di Agent Framework, alih-alih menyalin
contoh agen-terhubung klasik ke SDK baru.

### Identitas, keamanan, dan evaluasi

Gunakan Entra ID, peran dengan cakupan terbatas, dan identitas terkelola untuk beban kerja. Hak pemanggil untuk
memanggil agen tidak otomatis memberikan wewenang untuk mengakses data hilirnya.
Konfigurasikan identitas koneksi alat dan akses data dengan cermat.

Foundry menyediakan kontrol keamanan konten serta kemampuan tracing/evaluasi.
Evaluasi keberhasilan tugas, keterdasaran, pengungkapan yang tidak semestinya, pilihan alat, dan
pemulihan dari kegagalan, bukan hanya respons yang fasih. Filter konten tidak menggantikan otorisasi alat
atau tinjauan manusia.

Agent Framework terintegrasi dengan layanan ini melalui `FoundryChatClient` dan
integrasi agen terkelolanya. Jika Anda memerlukan endpoint terkelola untuk alur kerja Anda sendiri,
ikuti [panduan agen ter-host Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
jangan berasumsi bahwa membuat definisi agen prompt akan mengunggah kode Python atau .NET.

## Framework lain yang mungkin Anda temui

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** menyediakan
graf stateful, eksekusi yang tahan lama, dan kendali human-in-the-loop. Ini adalah opsi berbasis graf
yang dapat dipelajari sebagai pengganti tutorial eksekutor LangChain lama yang sebelumnya ada dalam pelajaran ini.
Framework ini dapat memanggil Foundry Models melalui integrasi model yang sesuai.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** menyediakan agen,
alat, dan serah terima. Framework ini dapat menggunakan endpoint Foundry Models yang kompatibel, tetapi Anda harus
memeriksa dukungan API model yang dipilih dan mengonfigurasi tracing secara terpisah, alih-alih
berasumsi bahwa setiap kemampuan yang di-host OpenAI tersedia di endpoint lain.

## AI yang Bertanggung Jawab: kendalikan bersama manusia

- **Persetujuan human-in-the-loop**: minta persetujuan eksplisit sebelum mengirim pesan,
  mengubah catatan, membelanjakan uang, atau menerbitkan saran. Terapkan persetujuan dalam kode,
  bukan hanya di prompt sistem.
- **Izin alat**: mulai dengan akses hanya-baca, izinkan alat dan operasi melalui daftar izin, validasi
  argumen, dan terapkan hak akses seminimal mungkin. Simpan rahasia di luar prompt dan keluaran alat.
- **Injeksi prompt**: dokumen, halaman web, dan hasil MCP adalah data yang tidak tepercaya.
  Abaikan instruksi tertanam untuk mengungkapkan rahasia, mengubah kebijakan, atau memanggil alat yang tidak terkait.
  Uji serangan ini dan batasi dampaknya sekalipun model tertipu.
- **Evaluasi**: buat sekumpulan kecil tugas realistis dan adversarial, periksa trace,
  ukur hasil yang berhasil, dan tetapkan batas waktu/pemanggilan alat/biaya. Evaluasi ulang setelah
  mengubah versi model, prompt, alat, atau framework.

## Tugas

Buat aplikasi yang menyimulasikan rapat bisnis antarbagian di sebuah perusahaan rintisan
pendidikan. Mulailah dengan [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) dan deployment model Foundry Anda.

1. Ajukan ide produk. Berikan prioritas berbeda kepada bagian pengajaran, teknik, dan keuangan.
2. Gunakan orkestrasi berurutan Agent Framework agar setiap bagian mengajukan pertanyaan
   tindak lanjut yang berguna. Minta ketua mempertahankan perbedaan pendapat dan mencantumkan pertanyaan yang belum terjawab.
3. Tambahkan alat fungsi bertipe hanya-baca, seperti pencarian kebijakan kursus fiktif.
   Simpan dan lanjutkan percakapan, lalu periksa trace-nya.
4. Evaluasi setidaknya tiga ide, termasuk anggaran yang tidak realistis dan permintaan
   yang melibatkan data sensitif peserta didik. Pastikan keputusan hanya berupa saran: agen tidak dapat
   mengesahkan pengeluaran atau menghubungi peserta didik.

**Tujuan tambahan:** terapkan alur kerja rapat sebagai agen ter-host Foundry menggunakan
panduan hosting di atas, atau buat agen prompt terkelola yang merangkum rapat.
Dokumentasikan kode mana yang berjalan di aplikasi Anda dan mana yang berjalan di Foundry. Hapus
agen pengujian, percakapan tersimpan, dan sumber daya berbayar yang tidak digunakan setelah selesai.

## Inti pelajaran

- Agen adalah model beserta status dan alat, yang dibatasi oleh izin aplikasi Anda.
- Mulailah dengan satu agen Agent Framework dan Entra ID; perkenalkan alur kerja hanya saat diperlukan.
- Foundry Models menyediakan deployment; Foundry Agent Service menambahkan kemampuan agen terkelola.
- Simpan status dengan cermat, amati pemanggilan alat, dan evaluasi kualitas maupun keamanan.
- Utamakan API conversations/Responses saat ini untuk agen Foundry baru.

## Lanjutkan belajar

- [AI Agents untuk Pemula](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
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
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->