[![Video pelajaran agen AI (direkam sebelum pembaruan Desember 2026 ini)](../../../translated_images/id/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Membangun agen AI

## Pendahuluan

Agen AI menggabungkan model bahasa dengan alat dan status percakapan. Alih-alih hanya
menyarankan tindakan, agen dapat memilih alat yang tersedia, memeriksa hasilnya, lalu
memutuskan tindakan berikutnya. Anda sebagai pengembang menentukan tindakan yang boleh dilakukannya.

Pelajaran ini membahas tiga komponen penyusun yang saling melengkapi di platform Microsoft:

- **Microsoft Agent Framework**: menulis dan mengatur agen dalam Python atau .NET.
- **Foundry Agent Service**: menggunakan layanan terkelola untuk definisi agen, percakapan, dan alat.
- **Microsoft Foundry Models**: menemukan dan menerapkan model yang dipanggil agen Anda.

Video aslinya memperkenalkan kerangka kerja yang lebih lama. Ikuti contoh di bawah untuk
implementasi saat ini. Informasi produk dan paket diperiksa pada **4 Desember 2026**.

## Tujuan pembelajaran

Setelah mengikuti pelajaran ini, Anda akan dapat:

- Menjelaskan **LLM + status + alat** sebagai definisi agen.
- Membangun agen Agent Framework dengan alat fungsi bertipe dan autentikasi Microsoft Entra ID.
- Mempertahankan status percakapan dan mengoordinasikan beberapa agen.
- Memilih antara menjalankan aplikasi agen sendiri dan menggunakan Foundry Agent Service.
- Mengevaluasi perilaku agen serta melindungi alat dengan izin dan persetujuan manusia.

## Apa itu agen AI?

**Agen AI memungkinkan model bahasa besar (LLM) melakukan tugas dengan memberi mereka akses
ke status dan alat.**

![Agen menggabungkan model bahasa, status percakapan, dan alat untuk bertindak berdasarkan permintaan pengguna.](../../../translated_images/id/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Model bahasa besar** - Model menafsirkan permintaan dan mengusulkan tindakan berikutnya.
Contoh dalam katalog Foundry mencakup `gpt-5-mini` (versi `2025-08-07`),
`gpt-5.4-mini` (versi `2026-03-17`) dan `Llama-3.3-70B-Instruct`. Model-model ini
tersedia secara umum (GA) dalam
[tabel siklus hidup model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
Status GA tidak berarti model tersedia di setiap wilayah atau kompatibel dengan setiap alat. Pelajaran ini
menggunakan default kursus, `gpt-5-mini`, yang diterapkan dengan nama pilihan Anda.

**Status** - Riwayat percakapan, hasil alat, dan data aplikasi memberi konteks
untuk giliran berikutnya. Status tidak sama dengan pelatihan model, dan tidak
otomatis bertahan setelah proses dimulai ulang.

**Alat** - Fungsi, layanan pencarian, API, atau agen lain melakukan tugas tertentu.
Model meminta pemanggilan alat; aplikasi atau layanan Anda yang menjalankannya.
Memberi model sebuah alat tidak memberinya izin untuk melewati kontrol akses aplikasi Anda.

## Kapan menggunakan agen

Agen berguna ketika langkah berikutnya bergantung pada informasi yang ditemukan selama tugas.
Asisten pendidikan dapat mengambil panduan kursus, memeriksa prasyarat pelajaran, lalu
mengajukan pertanyaan klarifikasi kepada pelajar. Agen dukungan dapat mendiagnosis masalah dan menyusun
tiket untuk disetujui seseorang.

Gunakan kode biasa untuk perhitungan tetap atau urutan yang dapat diprediksi. Gunakan pengambilan informasi dan satu
pemanggilan model jika Anda hanya memerlukan jawaban yang didasarkan pada dokumen. Beberapa agen
menambah latensi, biaya, dan potensi kegagalan: mulailah dengan satu agen dan tambahkan lainnya hanya jika ada alasan yang jelas.

| Kebutuhan Anda | Titik awal yang sesuai | Yang Anda operasikan |
| --- | --- | --- |
| Python khusus/logika .NET, alur kerja eksplisit, dan alat lokal | Microsoft Agent Framework | Aplikasi, hosting, penyimpanan status, dan telemetri Anda |
| Definisi agen terkelola, alat di sisi layanan, dan percakapan | Foundry Agent Service | Konfigurasi agen, akses, evaluasi, dan sumber daya yang terhubung; Foundry mengoperasikan layanan agen |
| Aplikasi berbasis graf yang sudah ada atau ekosistem lain | Kerangka kerja lain, seperti LangGraph | Aplikasi dan integrasi kerangka kerja Anda; Foundry tetap dapat menyediakan model |

Pilihan ini tidak saling meniadakan. Agent Framework dapat memanggil Foundry Agent Service,
dan kode Agent Framework dapat dikemas sebagai agen yang dihosting Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
menyediakan katalog model dari Microsoft, OpenAI, dan penyedia lainnya. Periksa kartu
model untuk mengetahui lisensi, siklus hidup, API yang didukung, pemanggilan alat, wilayah, dan harga.
Jangan berasumsi bahwa mengganti nama model akan mempertahankan perilaku agen.

### Menerapkan model dan melakukan autentikasi

1. Ikuti [penyiapan penyedia kursus](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   dan [panduan memulai cepat sumber daya Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   untuk membuat sumber daya dan proyek Foundry di langganan Azure Anda.
2. Di [katalog Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   pilih `gpt-5-mini` dan terapkan menggunakan **Global Standard** yang tersedia.
   Catat **nama penerapan**, bukan hanya ID model katalog.
3. Salin **titik akhir proyek** dari halaman ikhtisar sambutan proyek Anda. Tampilannya seperti/Salin
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Minta administrator menetapkan peran **Foundry User** sebelumnya (yang dahulu bernama **Azure AI User**) pada lingkup Foundry yang sesuai
   untuk memanggil model dan agen. Membuat sumber daya atau penerapan memerlukan izin tambahan;
   lihat [prasyarat panduan memulai cepat](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Instal [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   jalankan `az login`, lalu pilih langganan yang dimaksud dengan `az account set --subscription <subscription-id>`.
   Contoh menggunakan `AzureCliCredential` secara lokal. Di Azure, gunakan identitas terkelola yang dikonfigurasi
   secara sengaja, bukan sesi CLI pengembang.

> [!IMPORTANT]
> Foundry memudahkan Anda menjelajahi model, **tetapi bukan jaminan inferensi gratis**.
> Periksa kelayakan uji coba, penagihan langganan, biaya model dan alat, serta kuota sebelum
> menjalankan contoh. Tetapkan anggaran dan hapus sumber daya yang tidak lagi diperlukan.

### Memahami pilihan penerapan

**API tanpa server** berarti Microsoft mengoperasikan infrastruktur inferensi. Dalam
pilihan ini, penerapan **Standard** mengenakan biaya per token, sedangkan penerapan **Provisioned** menyediakan
kapasitas throughput. Pilihan Global, Data Zone, dan berbasis geografi memengaruhi
lokasi pemrosesan inferensi. Kapasitas Provisioned biasanya tidak diperlukan untuk latihan ini.
Komputasi terkelola adalah pilihan terpisah untuk model yang memerlukan komputasi khusus.
Lihat [perbandingan jenis penerapan](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, versi `2025-11-18`, berstatus GA dan memilih di antara model dasar yang didukung.
Fitur ini bukan pengganti pemeriksaan kompatibilitas alat atau evaluasi hasil.
Gunakan penerapan tertentu untuk pelajaran ini agar perbandingan lebih mudah ditafsirkan.

> [!NOTE]
> **Pernah menggunakan GitHub Models? Berikut cara beralih.** Layanan tersebut dihentikan pada
> **30 Juli 2026**, termasuk API inferensinya. Buat proyek Foundry, terapkan
> model, ganti titik akhir, lalu ganti token akses model lama dengan autentikasi Entra ID.
> Hapus rahasia akses model lama dari lingkungan Anda.
> Lihat [panduan migrasi resmi](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Berikut adalah perbandingan migrasi, **bukan contoh lama yang dapat dieksekusi**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Contoh lengkap [akses model](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) memuat `.env`, melakukan autentikasi,
memanggil model yang diterapkan, lalu menutup kliennya. Titik akhir proyek dan titik akhir sumber daya
berbeda: jangan menambahkan jalur proyek ke titik akhir sumber daya dengan menebak-nebak.

**Alternatif kunci API:** sampel kursus yang sudah ada dan menggunakan titik akhir sumber daya `/openai/v1/`
dapat meneruskan kunci dari `AZURE_INFERENCE_CREDENTIAL` ke klien OpenAI.
Ini bukan pilihan default di sini. Jangan meneruskan kunci sebagai kredensial Entra atau berasumsi bahwa
kunci sumber daya memberikan akses ke API pengelolaan agen proyek.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
adalah kerangka kerja sumber terbuka Microsoft untuk agen dan alur kerja multiagen dalam Python dan
.NET. Ini adalah titik awal berbasis kode yang direkomendasikan Microsoft untuk pelajaran ini.
Kerangka kerja ini berjalan di aplikasi Anda; memilihnya tidak otomatis menghosting
kode atau menyimpan status Anda.

### Menyiapkan pelajaran ini

Gunakan **Python 3.14.11** untuk lingkungan baru; **Python 3.12** adalah versi minimum kursus.
Simpan paket Agent Framework yang dipatok untuk pelajaran ini di lingkungan virtual
terpisah, alih-alih mencampurnya dengan dependensi kursus di direktori root.

Dari `17-ai-agents`, buat dan aktifkan lingkungan virtual menggunakan
[petunjuk penyiapan lokal](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), lalu jalankan:

```bash
python -m pip install -r python/requirements.txt
```

Salin [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ke `.env` **di direktori pelajaran ini**, lalu tetapkan
`FOUNDRY_PROJECT_ENDPOINT` dan `FOUNDRY_MODEL` ke titik akhir proyek dan nama penerapan Anda
Tidak diperlukan kunci API model. Skrip Python memuat berkas ini persis seperti adanya tanpa
menimpa variabel lingkungan yang sudah ada.

Contoh mematok versi `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` dan
`python-dotenv==1.2.4`. Periksa
[paket PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
dan [repositori upstream](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
sebelum melakukan peningkatan: versi paket tidak semuanya sama.

### Satu agen dengan alat fungsi bertipe

Jalankan [contoh Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Fungsi `get_course_policy(topic: str) -> str` mengembalikan kebijakan pendidikan fiktif yang diberi label dengan jelas.
Dekorator, anotasi parameter, dan docstring `@tool` menjelaskan alat kepada model.
terhubung ke proyek Anda menggunakan `FoundryChatClient` menangani putaran pemanggilan alat.
`AzureCliCredential`; `Agent` Ini adalah alat hanya-baca dengan konten tetap, bukan layanan kebijakan sekolah langsung.

Dalam aplikasi nyata, validasi argumen alat dan terapkan izin pengguna yang masuk
di dalam alat, secara terpisah dari instruksi model.
Untuk contoh .NET yang setara, instal

NET 8 SDK atau yang lebih baru **.lalu, dari**, , jalankan:
`17-ai-agents`Program.cs

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[menggunakan](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) dan `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` , serta memuat pelajaran yang sama `DefaultAzureCredential`File `.env`.
proyek [mematok](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) 1.21.0 dan `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` File `dotenv.net` 4.2.0.
paket NuGet [menyertakan dependensi inti Agent Framework.](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
Thread, sesi, dan persistensi

### Tutorial lama menyebut wadah percakapan sebagai

thread *Dalam API Agent Framework saat ini, istilahnya adalah*. AgentSession
Gunakan kembali sesi di antara giliran; jika tidak, **pertanyaan lanjutan mungkin tidak memiliki konteks.**. Contoh Python membuat sesi dengan
, menjalankan dua giliran,

menserialisasikannya dengan `agent.create_session()`dan memulihkannya dengan
Jalankan lagi untuk melanjutkan sesi tersimpan. Padanan .NET membuat sesi dengan `session.to_dict()` , menserialisasikannya dengan `AgentSession.from_dict()`.
dan memulihkannya dengan
`CreateSessionAsync()`Contoh menyimpan status di direktori `SerializeSessionAsync()` yang diabaikan untuk pelajaran ini. Ini merupakan
`DeserializeSessionAsync()`.

kemudahan untuk pembelajaran, `.state` bukan rancangan persistensi multi-pengguna
Lindungi dan enkripsi **penyimpanan produksi, tetapkan batas retensi, dan periksa kepemilikan pengguna**. tenant sebelum
melanjutkan percakapan. Sesi lokal mungkin merujuk pada riwayat di sisi server; menyimpan/referensi itu bukan cadangan mandiri untuk data layanan.
Lihat
panduan penyimpanan sesi
Alat MCP dan alat yang dihosting [Contoh alat](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### opsional

menunjukkan dua pilihan yang berbeda: [Code interpreter](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) menjalankan Python di lingkungan yang dikelola layanan, bukan di

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**laptop Anda. Alat ini dapat menghitung statistik atau menghasilkan bagan, dan dikenai biaya alat tersendiri.** Contoh ini menggunakan
Model Context Protocol
MCP `FoundryChatClient.get_code_interpreter_tool()`.

**menyediakan alat melalui antarmuka standar. (meminta Foundry memanggil server MCP jarak jauh.)** Contoh ini hanya mengizinkan
`FoundryChatClient.get_mcp_tool()` di server Microsoft Learn publik
dan secara eksplisit mengizinkan eksekusi otomatis pencarian hanya-baca tersebut. Contoh ini tidak `microsoft_docs_search` memberikan akses ke alat sembarang atau data privat. Server MCP jarak jauh tetap perlu
dioperasikan seseorang: eksekusi alat
yang dihosting
tidak berarti Foundry menghosting setiap server MCP *pihak ketiga.* Untuk alat yang memiliki efek samping, wajibkan persetujuan dan terapkan alur bolak-balik persetujuan
sebelum eksekusi. Jangan pernah menggunakan persetujuan otomatis menyeluruh untuk server MCP yang tidak tepercaya.

Lihat
alat MCP yang dihosting
Alur kerja multiagen [Builder orkestrasi Python saat ini adalah](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### dan

di `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` Pemrosesan berurutan meneruskan konteks sepanjang alur; pemrosesan serentak membagi pekerjaan `GroupChatBuilder` ke beberapa tugas; serah-terima memindahkan kendali; obrolan grup mengoordinasikan diskusi bersama. `agent_framework.orchestrations`.
Pemrosesan berurutan meneruskan konteks sepanjang alur; pemrosesan serentak membagi pekerjaan
ke beberapa tugas; serah-terima memindahkan kendali; obrolan grup mengoordinasikan diskusi bersama.
Lihat [tutorial alur kerja berurutan](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
sebelum menambahkan pola yang lebih kompleks.

Contoh lengkap [contoh rapat bisnis](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) menggunakan
alur kerja berurutan: pemimpin pengajaran, pemimpin teknik, lalu ketua. Setiap peserta melihat
diskusi sebelumnya, dan ketua merangkum pertanyaan yang belum terselesaikan alih-alih
berpura-pura bahwa keputusan bisnis telah disetujui.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Observabilitas OpenTelemetry

Agen Python dan alur kerja memanggil `configure_otel_providers()`. Untuk memeriksa rekam jejak
secara lokal, atur `ENABLE_CONSOLE_EXPORTERS=true` dalam pelajaran `.env`. Untuk collector,
konfigurasikan `OTEL_EXPORTER_OTLP_ENDPOINT` dan autentikasi exporter yang sesuai.
Biarkan pengambilan konten sensitif tetap dinonaktifkan: perintah, data peserta didik, dan hasil alat
mungkin berisi informasi pribadi.

Menghubungkan Application Insights ke proyek Foundry tidak **akan** menginstrumentasikan
aplikasi lokal Anda secara otomatis. Konfigurasikan exporter aplikasi Anda untuk mengirim
rekam jejaknya, dan gunakan evaluasi/rekam jejak Foundry untuk memeriksa pilihan alat, kegagalan, latensi,
biaya, dan kualitas jawaban. Ikuti panduan [observabilitas Python dan .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
adalah platform terkelola untuk membangun, menerapkan, dan mengoperasikan agen. Agen **prompt
menyimpan definisi berversi yang terdiri atas** di Foundry. (model, instruksi, dan alat) Agen
yang **dihosting** mengemas kode Anda sendiri untuk dijalankan di infrastruktur yang dikelola Foundry.
Agen **ephemeral**, seperti contoh Agent Framework kami, menyimpan definisinya
di aplikasi Anda sambil memanggil API Responses proyek Foundry.

Pilih agen prompt terkelola jika model, instruksi, dan alat terkelola sudah
memadai. Pilih proses Agent Framework Anda sendiri jika membutuhkan logika aplikasi
khusus, alat lokal, atau kendali atas hosting. Kedua jalur ini dapat menggunakan model dan
alat sisi layanan yang sama; keduanya bukan SDK yang saling bersaing.

### Membuat agen dalam proyek

Di portal Foundry, buka proyek dan halaman **Agen** -nya, buat agen prompt
pilih deployment Anda, tambahkan instruksi, lalu coba di playground.
Tambahkan hanya alat dan koneksi yang dibutuhkan. Label portal dapat berubah;
[panduan memulai cepat agen prompt](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
memuat langkah-langkah terbaru.

Untuk padanan SDK:

```bash
python python/managed_agent.py
```

Contoh [lengkap](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) menggunakan `AIProjectClient`,
`PromptAgentDefinition` dan `project.agents.create_version()`. Contoh ini membuat
agen pengajaran dengan nama unik, secara eksplisit mengarahkan endpoint Responses-nya ke versi baru,
menjalankan dua giliran, lalu menghapus percakapan, respons, dan agen sementara
setelahnya. Contoh ini tidak menerapkan alat fungsi lokal Anda:
kode lokal harus tetap berada di pemanggil atau dihosting secara terpisah.

### Pesan dan siklus eksekusi

Untuk **agen baru**, buat versi agen, buat **percakapan**, dan kirimkan
masukan menggunakan **Responses**. Percakapan menyimpan pesan dan item lain, termasuk
pemanggilan alat/beserta hasilnya; respons mewakili eksekusi dan keluarannya. Gunakan kembali
ID percakapan untuk tindak lanjut. Respons yang memerlukan alat lokal atau persetujuan belum
selesai sampai pemanggil memberikan hasil atau persetujuan yang diminta.

Anda mungkin masih menjumpai **thread, pesan, dan run** di *Foundry (classic)*:
buat thread, tambahkan pesan pengguna, buat run, tangani tindakan yang diperlukan, lalu
periksa apakah eksekusi selesai atau/gagal sebelum membaca pesan asisten. Jangan mencampur objek SDK atau pemanggilan siklus hidup tersebut dengan contoh
percakapan dan/Responses terkini.
Pengembangan baru di sini mengikuti
[panduan memulai cepat API Responses proyek](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Alat dan koneksi bawaan

Berikut adalah jalur alat GA dalam dokumentasi saat ini, kecuali jika secara eksplisit
ditandai sebagai pratinjau. Periksa persyaratan
model alat/dan izin koneksi untuk wilayah Anda; status GA layanan
tidak berarti setiap fitur terkait juga berstatus GA.

| Alat | Tujuan dan batas ketersediaan |
| --- | --- |
| [Pencarian file](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Mengambil informasi dari file yang diunggah/ke penyimpanan vektor; kelola izin unggah dan biaya penyimpanan. |
| [Code interpreter](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Menjalankan Python di lingkungan terkelola; dikenakan biaya tambahan. |
| [Grounding dengan Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Mendasarkan jawaban pada informasi web publik dan mempertahankan sitasi. Bing Custom Search berstatus **(pratinjau)** dan tidak digunakan di sini. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Mengambil informasi dari indeks pencarian yang terhubung; sumber daya pencarian dan izin datanya tetap menjadi tanggung jawab Anda. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Mengekspos operasi dari spesifikasi OpenAPI yang didukung; konfigurasikan autentikasi dan batasi operasi. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Menghubungkan server alat jarak jauh dengan daftar izin eksplisit dan kebijakan persetujuan. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Menghubungkan logika bisnis yang dihosting melalui alat berbasis antrean yang didokumentasikan atau server MCP; terapkan dan amankan fungsi secara terpisah. |

[Jenis alat A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
mendukung protokol 1.0 dan berstatus GA. Integrasi yang lebih lama `a2a_preview` tetap berstatus
**(pratinjau)**. Menghubungkan agen lain akan mendelegasikan pekerjaan melalui suatu endpoint; hal ini
tidak memberikan semantik eksekusi yang sama dengan alur kerja berurutan yang berjalan dalam satu proses.
Jalankan latihan multiagen dalam pelajaran ini menggunakan Agent Framework, alih-alih menyalin
contoh connected-agent classic ke SDK baru.

### Identitas, keselamatan, dan evaluasi

Gunakan Entra ID, peran dengan cakupan terbatas, dan identitas terkelola untuk beban kerja. Hak pemanggil untuk
memanggil agen tidak otomatis memberikan wewenang untuk mengakses data hilirnya.
Konfigurasikan identitas koneksi alat dan akses data dengan cermat.

Foundry menyediakan kontrol keamanan konten dan kemampuan evaluasi/rekam jejak.
Evaluasi keberhasilan tugas, keterdasaran, pengungkapan yang tidak pantas, pilihan alat, dan
pemulihan dari kegagalan, bukan hanya kelancaran respons. Filter konten tidak menggantikan otorisasi alat
atau tinjauan manusia.

Agent Framework terintegrasi dengan layanan ini melalui `FoundryChatClient` serta
integrasi agen terkelolanya. Jika Anda memerlukan endpoint terkelola untuk alur kerja sendiri,
ikuti [panduan agen Foundry yang dihosting](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
jangan berasumsi bahwa membuat definisi agen prompt akan mengunggah kode Python atau .NET.

## Framework lain yang mungkin Anda temui

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** menyediakan
graf berstatus, eksekusi tahan lama, dan kendali dengan keterlibatan manusia. Ini adalah
opsi berbasis graf untuk dipelajari sebagai pengganti tutorial executor LangChain lama yang sebelumnya ada di pelajaran ini.
Framework ini dapat memanggil Foundry Models melalui integrasi model yang sesuai.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** menyediakan agen,
alat, dan handoff. SDK ini dapat menggunakan endpoint Foundry Models yang kompatibel, tetapi Anda harus
memeriksa dukungan API model yang dipilih dan mengonfigurasi rekam jejak secara terpisah, alih-alih
berasumsi bahwa setiap kemampuan yang dihosting OpenAI tersedia di endpoint lain.

## AI yang bertanggung jawab: kendali tetap di tangan manusia

- **Persetujuan dengan keterlibatan manusia**: memerlukan persetujuan eksplisit sebelum mengirim pesan,
  mengubah catatan, membelanjakan uang, atau menerbitkan saran. Terapkan persetujuan dalam kode,
  bukan hanya dalam prompt sistem.
- **Izin alat**: awali dengan akses hanya-baca, izinkan alat dan operasi tertentu saja, validasi
  argumen, dan terapkan hak istimewa minimum. Simpan rahasia di luar prompt dan keluaran alat.
- **Injeksi prompt**: Dokumen, halaman web, dan hasil MCP adalah data yang tidak tepercaya.
  Abaikan instruksi yang disisipkan untuk mengungkap rahasia, mengubah kebijakan, atau memanggil
  alat yang tidak terkait. Uji serangan ini dan batasi dampaknya sekalipun model tertipu.
- **Evaluasi**: susun sekumpulan kecil tugas realistis dan adversarial, periksa rekam jejak,
  ukur hasil yang berhasil, dan tetapkan batas waktu,/pemanggilan alat,/serta biaya. Evaluasi ulang setelah
  mengubah versi model, prompt, alat, atau framework.

## Tugas

Bangun aplikasi yang menyimulasikan rapat bisnis antardepartemen di sebuah
perusahaan rintisan pendidikan. Mulailah dengan [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) dan deployment model Foundry Anda.

1. Ajukan ide produk. Berikan prioritas yang berbeda kepada tim pengajaran, teknik, dan keuangan.
2. Gunakan orkestrasi berurutan Agent Framework agar setiap departemen mengajukan
   pertanyaan tindak lanjut yang berguna. Minta ketua mempertahankan perbedaan pendapat dan mencatat pertanyaan yang belum terjawab.
3. Tambahkan alat fungsi bertipe yang hanya-baca, seperti pencarian kebijakan kursus fiktif.
   Simpan dan lanjutkan percakapan, lalu periksa rekam jejaknya.
4. Evaluasi setidaknya tiga usulan, termasuk anggaran yang tidak realistis dan permintaan
   yang melibatkan data sensitif peserta didik. Pastikan keputusan hanya berupa saran: agen tidak dapat
   menyetujui pengeluaran atau menghubungi peserta didik.

**Tujuan tambahan:** terapkan alur kerja rapat sebagai agen Foundry yang dihosting menggunakan
panduan di atas, atau buat agen prompt terkelola yang merangkum rapat.
Dokumentasikan kode mana yang berjalan di aplikasi Anda dan mana yang berjalan di Foundry. Hapus
agen uji, percakapan tersimpan, dan sumber daya berbayar yang tidak digunakan setelah selesai.

## Inti pelajaran

- Agen adalah model yang dilengkapi status dan alat, dengan batasan izin aplikasi Anda.
- Mulailah dengan satu agen Agent Framework dan Entra ID; gunakan alur kerja hanya jika diperlukan.
- Foundry Models menyediakan deployment; Foundry Agent Service menambahkan kemampuan agen terkelola.
- Simpan status dengan sengaja, amati pemanggilan alat, dan evaluasi kualitas serta keselamatan.
- Utamakan API/conversations dan Responses terkini untuk agen Foundry baru.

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