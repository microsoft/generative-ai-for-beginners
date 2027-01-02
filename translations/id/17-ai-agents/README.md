[![Video pelajaran agen AI (direkam sebelum pembaruan Desember 2026 ini)](../../../translated_images/id/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Membangun agen AI

## Pendahuluan

Agen AI menggabungkan model bahasa dengan alat dan status percakapan. Alih-alih hanya
menyarankan tindakan, agen dapat memilih alat yang tersedia, memeriksa hasilnya, lalu
memutuskan tindakan berikutnya. Anda sebagai pengembang menentukan tindakan yang boleh dilakukannya.

Pelajaran ini membahas tiga komponen pelengkap di platform Microsoft:

- **Microsoft Agent Framework**: untuk menulis dan mengorkestrasi agen dengan Python atau .NET.
- **Foundry Agent Service**: untuk menggunakan layanan terkelola bagi definisi agen, percakapan, dan alat.
- **Microsoft Foundry Models**: untuk menemukan dan menerapkan model yang dipanggil oleh agen Anda.

Video aslinya memperkenalkan kerangka kerja terdahulu. Ikuti contoh di bawah ini untuk
implementasi saat ini. Informasi produk dan paket diperiksa pada **4 Desember 2026**.

## Tujuan pembelajaran

Setelah mengikuti pelajaran ini, Anda akan dapat:

- Menjelaskan **LLM + status + alat** sebagai definisi agen.
- Membangun agen Agent Framework dengan alat fungsi bertipe dan autentikasi Microsoft Entra ID.
- Mempertahankan status percakapan dan mengoordinasikan beberapa agen.
- Memilih antara menjalankan aplikasi agen sendiri dan menggunakan Foundry Agent Service.
- Mengevaluasi perilaku agen serta melindungi alat dengan izin dan persetujuan manusia.

## Apa itu agen AI?

**Agen AI memungkinkan model bahasa besar (LLM) melakukan tugas dengan memberinya akses
ke status dan alat.**

![Agen menggabungkan model bahasa, status percakapan, dan alat untuk menindaklanjuti permintaan pengguna.](../../../translated_images/id/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Model bahasa besar** - Model menafsirkan permintaan dan mengusulkan tindakan berikutnya.
Teks kursus menggunakan default `gpt-6-luna` (versi Azure `2026-09-22`), yang diterapkan dengan nama pilihan Anda. Tanggal penghentian yang dipublikasikan adalah
11 Maret 2028 **Label GA tidak**. menjamin ketersediaan di setiap wilayah, kompatibilitas alat, ataupun jaminan enam bulan.
Ikuti
tinjauan siklus hidup penyedia [lalu validasi alat agen dan status percakapan pelajaran ini pada deployment Anda.](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
Gunakan Responses untuk penalaran dengan alat; panggilan fungsi Chat Completions memerlukan
untuk model ini.
`reasoning_effort="none"` Status

**- Riwayat percakapan, hasil alat, dan data aplikasi menyediakan konteks** untuk giliran berikutnya. Status tidak sama dengan pelatihan model dan tidak
bertahan otomatis saat proses dimulai ulang.
Alat

**- Fungsi, layanan pencarian, API, atau agen lain menjalankan tugas tertentu.** Model meminta pemanggilan alat; aplikasi atau layanan Anda yang menjalankannya.
Memberi model suatu alat tidak memberinya izin untuk melewati kontrol akses aplikasi Anda.
Kapan menggunakan agen

## Agen berguna ketika langkah berikutnya bergantung pada informasi yang ditemukan selama pengerjaan tugas.

Asisten pendidikan dapat mengambil panduan kursus, memeriksa prasyarat pelajaran, lalu
mengajukan pertanyaan klarifikasi kepada pelajar. Agen dukungan dapat mendiagnosis masalah dan menyusun
tiket untuk disetujui seseorang.
Gunakan kode biasa untuk penghitungan tetap atau urutan yang dapat diprediksi. Gunakan pencarian dan satu

pemanggilan model jika Anda hanya memerlukan jawaban yang didasarkan pada dokumen. Beberapa agen
menambah latensi, biaya, dan kemungkinan kegagalan: mulailah dengan satu agen dan tambahkan agen lain hanya jika ada alasan jelas.
Kebutuhan Anda

| Titik awal yang sesuai | Hal yang Anda operasikan | Logika Python |
| --- | --- | --- |
| .NET kustom, alur kerja eksplisit, dan alat lokal/Microsoft Agent Framework | Aplikasi, hosting, penyimpanan status, dan telemetri Anda | Definisi agen terkelola, alat sisi layanan, dan percakapan |
| Foundry Agent Service | Konfigurasi agen, akses, evaluasi, dan sumber daya terhubung; Foundry mengoperasikan layanan agen | Aplikasi berbasis graf yang sudah ada atau ekosistem lain |
| Kerangka kerja lain, seperti LangGraph | Aplikasi dan integrasi kerangka kerja Anda; Foundry tetap dapat menyediakan model | Keduanya tidak saling eksklusif. Agent Framework dapat memanggil Foundry Agent Service, |

dan kode Agent Framework dapat dikemas sebagai agen yang dihosting Foundry.
Microsoft Foundry Models

## Microsoft Foundry Models

[menyediakan katalog model dari Microsoft, OpenAI, dan penyedia lain. Periksa kartu](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
model untuk mengetahui lisensi, siklus hidup, API yang didukung, pemanggilan alat, wilayah, dan harga.
Jangan berasumsi bahwa mengganti nama model akan mempertahankan perilaku agen.
Menerapkan model dan melakukan autentikasi

### Ikuti

1. penyiapan penyedia kursus [dan](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   panduan memulai cepat sumber daya Foundry [untuk membuat sumber daya dan proyek Foundry di langganan Azure Anda.](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   Di
2. katalog Foundry [pilih](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   versi `gpt-6-luna` dan terapkan menggunakan deployment `2026-09-22` Global Standard **yang tersedia.** Catat
   nama deployment **bukan hanya ID model katalog.**, Salin
3. endpoint proyek **dari halaman ikhtisar sambutan proyek Anda. Bentuknya seperti** Minta administrator Anda memberikan peran/Foundry User
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. yang sebelumnya bernama **Azure AI User** pada cakupan Foundry yang sesuai (untuk memanggil model dan agen. Membuat sumber daya atau deployment memerlukan **izin tambahan; lihat**) prasyarat panduan memulai cepat
   Instal
   Azure CLI [jalankan](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. , lalu pilih langganan yang dimaksud dengan [Contoh-contoh ini menggunakan](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   secara lokal. Di Azure, utamakan identitas terkelola yang dikonfigurasi secara `az login`sengaja, bukan sesi CLI pengembang. `az account set --subscription <subscription-id>`.
   Foundry memudahkan eksplorasi model, `AzureCliCredential` tetapi tidak menjamin inferensi gratis
   Periksa kelayakan uji coba, penagihan langganan, biaya model dan alat, serta kuota sebelum

> [!IMPORTANT]
> menjalankan contoh. Tetapkan anggaran dan hapus sumber daya yang tidak lagi diperlukan. **Memahami pilihan deployment**.
> API tanpa server
> berarti Microsoft mengoperasikan infrastruktur inferensi. Dalam

### pilihan tersebut, deployment

**Standard** mengenakan biaya per token, sedangkan deployment
Provisioned **menyediakan kapasitas throughput. Pilihan Global, Data Zone, dan berbasis wilayah geografis memengaruhi** lokasi pemrosesan inferensi. Kapasitas Provisioned biasanya tidak diperlukan untuk latihan ini. **Komputasi terkelola merupakan pilihan terpisah untuk model yang memerlukan komputasi khusus.** Lihat
perbandingan jenis deployment
Versi
Model router
berstatus GA dan memilih di antara model dasar yang didukung. [Fitur ini bukan pengganti pemeriksaan kompatibilitas alat atau evaluasi hasil.](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Gunakan deployment tertentu untuk pelajaran ini agar perbandingan lebih mudah ditafsirkan.**, Pernah menggunakan GitHub Models? Berikut cara beralih `2025-11-18`Layanan tersebut dihentikan pada
30 Juli 2026
termasuk API inferensinya. Buat proyek Foundry, terapkan

> [!NOTE]
> **model, ganti endpoint, dan ganti token akses model lama dengan autentikasi.** Entra ID. Hapus rahasia akses model lama dari lingkungan Anda.
> **Lihat**, panduan migrasi resmi
> Berikut ini adalah perbandingan migrasi,
> bukan contoh lama yang dapat dieksekusi
> Contoh lengkap [akses model](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

memuat **, melakukan autentikasi,**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

memanggil model yang diterapkan, lalu menutup kliennya. Endpoint proyek dan endpoint [sumber daya berbeda: jangan menambahkan jalur proyek ke endpoint sumber daya hanya berdasarkan tebakan.](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) Alternatif kunci API `.env`sampel kursus yang sudah ada dan menggunakan
endpoint sumber daya dapat meneruskan kunci dari
ke klien OpenAI.

**Ini bukan opsi default di sini. Jangan meneruskan kunci sebagai kredensial Entra atau berasumsi:** bahwa kunci sumber daya memberikan akses ke API pengelolaan agen proyek. `/openai/v1/`
Microsoft Agent Framework `AZURE_INFERENCE_CREDENTIAL` Microsoft Agent Framework
adalah kerangka kerja sumber terbuka Microsoft untuk agen dan alur kerja multiagen dengan Python dan
.NET. Ini adalah titik awal yang direkomendasikan bagi pendekatan code-first Microsoft dalam pelajaran ini.

## Kerangka kerja berjalan di aplikasi Anda; memilihnya tidak otomatis menghosting

[kode atau mempertahankan status Anda.](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
Menyiapkan pelajaran ini
Gunakan
Python 3.14.11
untuk lingkungan baru;

### Python 3.12

adalah versi minimum untuk kursus ini. **Simpan paket Agent Framework yang dipatok untuk pelajaran ini di lingkungan virtual** terpisah, jangan mencampurnya dengan dependensi kursus pada direktori root. **Dari** , buat dan aktifkan lingkungan virtual dengan mengikuti
petunjuk penyiapan lokal
, lalu jalankan:

Salin `17-ai-agents`ke
[di direktori pelajaran ini](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst)lalu tetapkan

```bash
python -m pip install -r python/requirements.txt
```

dan [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ke endpoint proyek dan nama deployment Anda `.env` **. Kunci API model tidak diperlukan. Skrip Python memuat berkas ini secara persis tanpa**, menimpa variabel lingkungan yang sudah ada.
`FOUNDRY_PROJECT_ENDPOINT` Contoh-contoh ini mematok `FOUNDRY_MODEL` dan
. Periksa
paket PyPI

dan `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` repositori upstream
`python-dotenv==1.2.4`sebelum melakukan pemutakhiran: versi paket tidak semuanya identik.
[Satu agen dengan alat fungsi bertipe](https://pypi.org/project/agent-framework-foundry/1.16.2/)
Jalankan contoh [Python lengkap](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
Fungsi

### mengembalikan kebijakan pendidikan fiktif berlabel jelas yang ringkas. Dekorator,

anotasi parameter, dan docstring [menjelaskan alat kepada model.](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

terhubung ke proyek Anda menggunakan `get_course_policy(topic: str) -> str` menangani perulangan pemanggilan alat.
Ini adalah alat hanya-baca dengan konten tetap, bukan layanan kebijakan sekolah langsung. `@tool` Dalam aplikasi nyata, validasi argumen alat dan terapkan izin pengguna yang masuk
di dalam alat, terpisah dari instruksi model. `FoundryChatClient` Untuk contoh .NET yang setara, instal
`AzureCliCredential`; `Agent` NET 8 SDK atau yang lebih baru

lalu jalankan dari
:
Program.cs

menggunakan **.dan**, , serta memuat pelajaran yang sama
`17-ai-agents`Berkas

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[proyek](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) mematok `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` 1.21.0 dan `DefaultAzureCredential`Paket NuGet `.env`.
menyertakan dependensi inti Agent Framework. [Thread, sesi, dan persistensi](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) Tutorial lama menyebut wadah percakapan sebagai `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` thread `dotenv.net` 4.2.0.
Dalam API Agent Framework saat ini, wadah tersebut adalah [AgentSession](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
Gunakan kembali sesi untuk setiap giliran; jika tidak,

### percakapan lanjutan mungkin tidak memiliki konteks.

Contoh Python membuat sesi dengan *, menjalankan dua giliran,*. menserialisasikannya dengan
dan memulihkannya dengan **Jalankan kembali untuk melanjutkan sesi yang tersimpan. Padanan .NET membuat sesi dengan**. , menserialisasikannya dengan
dan memulihkannya dengan

Contoh-contoh ini menyimpan status di direktori `agent.create_session()`yang diabaikan milik pelajaran ini. Ini adalah
kemudahan untuk pengajaran, `session.to_dict()` bukan rancangan persistensi multi-pengguna `AgentSession.from_dict()`.
Lindungi dan enkripsikan
`CreateSessionAsync()`penyimpanan produksi, tetapkan batas retensi, dan periksa kepemilikan pengguna `SerializeSessionAsync()` serta tenant sebelum
`DeserializeSessionAsync()`.

melanjutkan percakapan. Sesi lokal mungkin merujuk pada riwayat sisi server; menyimpan `.state` referensi itu bukan cadangan independen atas data layanan.
Lihat **panduan penyimpanan sesi**. MCP dan alat yang dihosting
Contoh alat/opsional
menunjukkan dua pilihan yang berbeda:
Code interpreter
menjalankan Python di lingkungan yang dikelola layanan, bukan di [laptop Anda. Alat ini dapat menghitung statistik atau membuat bagan, dan dikenai biaya alat tersendiri.](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### Contoh ini menggunakan

Model Context Protocol [MCP](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) menyediakan alat melalui antarmuka standar.

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**meminta Foundry memanggil server MCP jarak jauh.** Contoh ini hanya mengizinkan
di server Microsoft Learn publik
dan secara eksplisit mengizinkan eksekusi otomatis untuk pencarian hanya-baca tersebut. Contoh ini tidak `FoundryChatClient.get_code_interpreter_tool()`.

**memberikan akses ke alat sembarang atau data privat. Server MCP jarak jauh tetap perlu (dioperasikan oleh seseorang: eksekusi alat yang)** di-hosting
`FoundryChatClient.get_mcp_tool()` tidak berarti Foundry menghosting setiap
server MCP pihak ketiga. `microsoft_docs_search` Untuk alat yang memiliki efek samping, wajibkan persetujuan dan terapkan alur persetujuan bolak-balik
sebelum eksekusi. Jangan pernah menggunakan persetujuan otomatis menyeluruh untuk server MCP yang tidak tepercaya.
Lihat
alat MCP yang dihosting *Alur kerja multiagen* Builder orkestrasi Python saat ini adalah
dan

di
Pemrosesan berurutan meneruskan konteks di sepanjang alur; pemrosesan serentak membagi beban kerja
Pemrosesan bersamaan menyebarkan tugas secara paralel ke beberapa jalur. [Agen dapat menggabungkan hasil dari masing-masing jalur.](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Pilih pendekatan yang sesuai dengan kebutuhan alur kerja Anda.

Misalnya, gunakan orkestrasi berurutan untuk tugas dengan tahapan yang saling bergantung. `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` Gunakan orkestrasi bersamaan ketika tugas dapat berjalan secara independen. `GroupChatBuilder` Periksa hasil dan tangani kegagalan di setiap tahapan. `agent_framework.orchestrations`.
Mulailah dengan alur kerja sederhana sebelum menambahkan kompleksitas.
menyerahkan pekerjaan; serah terima memindahkan kendali; obrolan grup mengoordinasikan diskusi bersama.
Lihat [tutorial alur kerja berurutan](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
sebelum menambahkan pola yang lebih kompleks.

Contoh lengkap [rapat bisnis](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) menggunakan alur kerja
berurutan: pemimpin pengajaran, pemimpin rekayasa, lalu ketua. Setiap peserta melihat
diskusi sebelumnya, dan ketua merangkum pertanyaan yang belum terjawab alih-alih
berpura-pura bahwa keputusan bisnis telah disetujui.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observabilitas OpenTelemetry

Agen Python dan alur kerja memanggil `configure_otel_providers()`. Untuk memeriksa jejak
secara lokal, atur `ENABLE_CONSOLE_EXPORTERS=true` dalam pelajaran `.env`. Untuk kolektor,
konfigurasikan `OTEL_EXPORTER_OTLP_ENDPOINT` dan autentikasi eksportir yang sesuai.
Biarkan pengambilan konten sensitif tetap dinonaktifkan: perintah, data peserta didik, dan hasil alat
mungkin berisi informasi pribadi.

Menghubungkan Application Insights ke proyek Foundry **tidak** menginstrumentasikan aplikasi lokal Anda
secara otomatis. Konfigurasikan eksportir aplikasi Anda untuk mengirim
jejaknya, dan gunakan evaluasi pelacakan Foundry/untuk memeriksa pilihan alat, kegagalan, latensi,
biaya, dan kualitas jawaban. Ikuti panduan [observabilitas Python dan .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
adalah platform terkelola untuk membangun, menyebarkan, dan mengoperasikan agen. Agen **prompt
menyimpan definisi berversi** model, instruksi, dan alat (di Foundry.) Agen yang dihosting
mengemas kode Anda sendiri untuk dijalankan pada infrastruktur yang dikelola Foundry. **Agen sementara** seperti contoh Agent Framework kami, menyimpan definisinya
di aplikasi Anda sambil memanggil Responses API proyek Foundry. **Agen**, seperti contoh Agent Framework kami, menyimpan definisinya
di aplikasi Anda sambil memanggil Responses API proyek Foundry.

Pilih agen prompt terkelola jika model, instruksi, dan alat terkelola sudah
cukup. Pilih proses Agent Framework Anda sendiri jika memerlukan logika aplikasi
kustom, alat lokal, atau kendali atas hosting. Kedua jalur ini dapat menggunakan model dan
alat sisi layanan yang sama; keduanya bukan SDK yang saling bersaing.

### Membuat agen dalam proyek

Di portal Foundry, buka proyek Anda dan halaman **Agen** buat agen prompt,
pilih deployment Anda, tambahkan instruksi, lalu coba di playground.
Tambahkan hanya alat dan koneksi yang dibutuhkan. Label portal dapat berubah;
[panduan memulai cepat agen prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
memuat langkah-langkah terbaru.

Padanan SDK-nya:

```bash
python python/managed_agent.py
```

Contoh [lengkap](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) menggunakan `AIProjectClient`,
`PromptAgentDefinition` dan `project.agents.create_version()`. Contoh ini membuat agen pengajaran dengan nama
unik, secara eksplisit mengarahkan endpoint Responses-nya ke versi baru,
menjalankan dua giliran, lalu menghapus percakapan, respons, dan agen sementara
setelahnya. Contoh ini tidak menyebarkan alat fungsi lokal Anda:
kode lokal harus tetap berada di pemanggil atau dihosting secara terpisah.

### Pesan dan siklus eksekusi

Untuk **agen baru,**, buat versi agen, buat **percakapan,**, dan kirimkan
input menggunakan **Responses.**. Percakapan menyimpan pesan dan item lainnya, termasuk
pemanggilan alat/dan hasilnya; respons mewakili eksekusi dan keluarannya. Gunakan kembali
ID percakapan untuk tindak lanjut. Respons yang memerlukan alat lokal atau persetujuan belum
selesai sampai pemanggil memberikan hasil atau persetujuan yang diminta.

Anda mungkin masih menjumpai **thread, pesan, dan proses** di *Foundry (klasik:)*:
buat thread, tambahkan pesan pengguna, buat proses, tangani tindakan yang diperlukan, dan
periksa apakah eksekusi selesai atau gagal/sebelum membaca pesan asisten. Jangan campur objek SDK atau pemanggilan siklus hidup
tersebut dengan contoh percakapan/dan Responses saat ini.
Pengembangan baru di sini mengikuti
[panduan memulai cepat Responses API proyek](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Alat dan koneksi bawaan

Berikut ini adalah jalur alat GA dalam dokumentasi saat ini, kecuali jika secara eksplisit
ditandai sebagai pratinjau. Periksa persyaratan
model dan wilayah alat/serta izin koneksinya; status GA layanan
tidak menjadikan setiap fitur terkait berstatus GA.

| Alat | Tujuan dan batas ketersediaan |
| --- | --- |
| [Pencarian file](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Mengambil informasi dari file yang diunggah/ke vector store; kelola izin unggah dan biaya penyimpanan. |
| [Code interpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Menjalankan Python di lingkungan terkelola; dikenakan biaya tambahan. |
| [Grounding dengan Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Mendasarkan jawaban pada informasi web publik dan mempertahankan sitasi. Bing Custom Search berstatus **(pratinjau)** dan tidak digunakan di sini. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Mengambil informasi dari indeks pencarian yang terhubung; sumber daya pencarian dan izin datanya tetap menjadi tanggung jawab Anda. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Mengekspos operasi dari spesifikasi OpenAPI yang didukung; konfigurasikan autentikasi dan batasi operasinya. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Menghubungkan server alat jarak jauh dengan daftar izin eksplisit dan kebijakan persetujuan. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Menghubungkan logika bisnis yang Anda hosting melalui alat berbasis antrean yang terdokumentasi atau server MCP; sebarkan dan amankan fungsi tersebut secara terpisah. |

[Jenis alat A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
mendukung protokol 1.0 dan berstatus GA. Integrasi lama `a2a_preview` tetap berstatus
**(pratinjau)**. Menghubungkan agen lain mendelegasikan pekerjaan melalui sebuah endpoint; hal ini
tidak memberikan semantik eksekusi yang sama dengan alur kerja berurutan dalam proses.
Pertahankan latihan multiagen dalam pelajaran ini di Agent Framework, alih-alih menyalin
contoh connected-agent klasik ke SDK baru.

### Identitas, keamanan, dan evaluasi

Gunakan Entra ID, peran dengan cakupan terbatas, dan identitas terkelola untuk beban kerja. Hak pemanggil untuk
memanggil agen tidak otomatis mengizinkan akses ke data hilirnya.
Konfigurasikan identitas koneksi alat dan akses data dengan cermat.

Foundry menyediakan kontrol keamanan konten dan kemampuan pelacakan/serta evaluasi.
Evaluasi keberhasilan tugas, keterdasaran, pengungkapan yang tidak semestinya, pilihan alat, dan
pemulihan dari kegagalan, bukan hanya kelancaran respons. Filter konten tidak menggantikan otorisasi
alat atau peninjauan manusia.

Agent Framework terintegrasi dengan layanan ini melalui `FoundryChatClient` dan integrasi agen terkelolanya.
Jika Anda memerlukan endpoint terkelola untuk alur kerja sendiri,
ikuti [panduan agen Foundry yang dihosting](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
jangan berasumsi bahwa membuat definisi agen prompt akan mengunggah kode Python atau .NET.

## Framework lain yang mungkin Anda temui

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** menyediakan
graf berstatus, eksekusi persisten, dan kendali human-in-the-loop. Ini adalah
opsi berbasis graf untuk dipelajari, bukan tutorial executor LangChain lama yang sebelumnya ada di pelajaran ini.
Framework ini dapat memanggil Foundry Models melalui integrasi model yang sesuai.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** menyediakan agen,
alat, dan serah terima. SDK ini dapat menggunakan endpoint Foundry Models yang kompatibel, tetapi Anda harus
memeriksa dukungan API model yang dipilih dan mengonfigurasi pelacakan secara terpisah, bukan
berasumsi bahwa setiap kemampuan yang dihosting OpenAI tersedia di endpoint lain.

## AI yang Bertanggung Jawab: kendali tetap di tangan manusia

- **Persetujuan human-in-the-loop**: memerlukan persetujuan eksplisit sebelum mengirim pesan,
  mengubah catatan, membelanjakan uang, atau menerbitkan saran. Tegakkan persetujuan dalam kode,
  bukan hanya dalam perintah sistem.
- **Izin alat**: mulailah dengan akses hanya-baca, buat daftar izin alat dan operasi, validasi
  argumen, dan terapkan hak akses minimal. Simpan rahasia di luar perintah dan keluaran alat.
- **Injeksi perintah**: dokumen, halaman web, dan hasil MCP adalah data yang tidak tepercaya.
  Abaikan instruksi tertanam untuk mengungkapkan rahasia, mengubah kebijakan, atau memanggil
  alat yang tidak terkait. Uji serangan ini dan batasi dampaknya meskipun model tertipu.
- **Evaluasi**: susun sekumpulan kecil tugas realistis dan adversarial, periksa jejak,
  ukur hasil yang berhasil, dan tetapkan batas waktu,/pemanggilan alat, dan/biaya. Evaluasi ulang setelah
  mengubah versi model, perintah, alat, atau framework.

## Tugas

Bangun aplikasi yang menyimulasikan rapat bisnis antar-departemen di sebuah
perusahaan rintisan pendidikan. Mulailah dengan [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) dan deployment model Foundry Anda.

1. Ajukan ide produk. Berikan prioritas yang berbeda kepada tim pengajaran, rekayasa, dan keuangan.
2. Gunakan orkestrasi berurutan Agent Framework agar setiap departemen mengajukan
   pertanyaan tindak lanjut yang bermanfaat. Minta ketua mempertahankan perbedaan pendapat dan mencantumkan pertanyaan yang belum terjawab.
3. Tambahkan alat fungsi bertipe hanya-baca, seperti pencarian kebijakan kursus fiktif.
   Simpan dan lanjutkan percakapan, lalu periksa jejaknya.
4. Evaluasi setidaknya tiga usulan, termasuk anggaran yang tidak realistis dan permintaan
   yang melibatkan data sensitif peserta didik. Jadikan keputusan hanya sebagai saran: agen tidak dapat
   mengizinkan pengeluaran atau menghubungi peserta didik.

**Tujuan tambahan:** sebarkan alur kerja rapat sebagai agen Foundry yang dihosting menggunakan
panduan hosting di atas, atau buat agen prompt terkelola yang merangkum rapat.
Dokumentasikan kode mana yang berjalan di aplikasi Anda dan mana yang berjalan di Foundry. Hapus
agen pengujian, percakapan tersimpan, dan sumber daya berbayar yang tidak digunakan setelah selesai.

## Inti pembelajaran

- Agen adalah model ditambah status dan alat, yang dibatasi oleh izin aplikasi Anda.
- Mulailah dengan satu agen Agent Framework dan Entra ID; perkenalkan alur kerja hanya jika diperlukan.
- Foundry Models menyediakan deployment; Foundry Agent Service menambahkan kemampuan agen terkelola.
- Simpan status dengan sengaja, amati pemanggilan alat, serta evaluasi kualitas dan keamanan.
- Utamakan API/conversations dan Responses saat ini untuk agen Foundry baru.

## Lanjutkan belajar

- [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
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