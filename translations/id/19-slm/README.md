# Pengantar Model Bahasa Kecil untuk AI Generatif bagi Pemula
AI generatif adalah bidang kecerdasan buatan yang menarik dan berfokus pada pembuatan sistem yang mampu menghasilkan konten baru. Konten ini dapat berupa teks dan gambar, musik, bahkan seluruh lingkungan virtual. Salah satu penerapan AI generatif yang paling menarik adalah dalam ranah model bahasa.

## Apa Itu Model Bahasa Kecil?

Model Bahasa Kecil (SLM) merupakan versi model bahasa besar yang diperkecil (LLM), yang memanfaatkan banyak prinsip dan teknik arsitektur LLM, tetapi memiliki jejak komputasi yang jauh lebih kecil. 

SLM adalah bagian dari model bahasa yang dirancang untuk menghasilkan teks menyerupai tulisan manusia. Tidak seperti model yang lebih besar, seperti GPT-4, SLM lebih ringkas dan efisien sehingga ideal untuk aplikasi dengan sumber daya komputasi terbatas. Meski ukurannya lebih kecil, SLM tetap dapat menjalankan beragam tugas. Biasanya, SLM dibuat dengan memampatkan atau mendistilasi LLM, dengan tujuan mempertahankan sebagian besar fungsi dan kemampuan berbahasa model aslinya. Pengurangan ukuran model ini menurunkan kompleksitas keseluruhan sehingga SLM lebih efisien dalam penggunaan memori maupun kebutuhan komputasi. Meski telah dioptimalkan, SLM tetap dapat menjalankan beragam tugas pemrosesan bahasa alami (NLP) :

- Pembuatan Teks: Menghasilkan kalimat atau paragraf yang koheren dan relevan dengan konteks.
- Penyelesaian Teks: Memprediksi dan melengkapi kalimat berdasarkan prompt yang diberikan.
- Penerjemahan: Mengubah teks dari satu bahasa ke bahasa lain.
- Perangkuman: Memadatkan teks panjang menjadi ringkasan yang lebih singkat dan mudah dipahami.

Meski demikian, ada kompromi dalam hal kinerja atau kedalaman pemahaman dibandingkan dengan model yang lebih besar. 

## Bagaimana Cara Kerja Model Bahasa Kecil?
SLM dilatih dengan data teks dalam jumlah besar. Selama pelatihan, model mempelajari pola dan struktur bahasa sehingga mampu menghasilkan teks yang benar secara tata bahasa dan sesuai konteks. Proses pelatihan mencakup:

- Pengumpulan Data: Mengumpulkan kumpulan data teks berukuran besar dari berbagai sumber.
- Prapemrosesan: Membersihkan dan menata data agar sesuai untuk pelatihan.
- Pelatihan: Menggunakan algoritma pembelajaran mesin untuk mengajari model memahami dan menghasilkan teks.
- Penyempurnaan: Menyesuaikan model untuk meningkatkan kinerjanya pada tugas tertentu.

Pengembangan SLM sejalan dengan meningkatnya kebutuhan akan model yang dapat diterapkan di lingkungan dengan sumber daya terbatas, seperti perangkat seluler atau platform komputasi tepi, tempat LLM berskala penuh mungkin tidak praktis karena kebutuhan sumber dayanya yang besar. Dengan berfokus pada efisiensi, SLM menyeimbangkan kinerja dan aksesibilitas sehingga memungkinkan penerapan yang lebih luas di berbagai bidang.

![slm](../../../translated_images/id/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Tujuan Pembelajaran

Dalam pelajaran ini, kami akan memperkenalkan pengetahuan tentang SLM dan menggabungkannya dengan Microsoft Phi-3 untuk mempelajari berbagai skenario dalam konten teks, visi, dan MoE.

Di akhir pelajaran ini, Anda diharapkan dapat menjawab pertanyaan-pertanyaan berikut:

- Apa itu SLM?
- Apa perbedaan antara SLM dan LLM?
- Apa itu keluarga Microsoft Phi-3/3.5?
- Bagaimana cara menjalankan inferensi dengan keluarga Microsoft Phi-3/3.5?

Siap? Mari kita mulai. Perbandingan Phi-3/3.5 di bawah ini tetap menjadi bagian dari
tujuan pembelajaran. Diagnostik teks [Foundry Local](#foundry-local-text-diagnostic)
memeriksa model Phi terpisah yang tersimpan di cache; diagnostik ini tidak menyelesaikan latihan visi atau
mixture-of-experts.

## Perbedaan antara Model Bahasa Besar (LLM) dan Model Bahasa Kecil (SLM)

LLM dan SLM sama-sama dibangun berdasarkan prinsip dasar pembelajaran mesin probabilistik, dengan pendekatan serupa dalam desain arsitektur, metodologi pelatihan, proses pembuatan data, dan teknik evaluasi model. Namun, beberapa faktor utama membedakan kedua jenis model ini.

## Penerapan Model Bahasa Kecil

SLM memiliki beragam penerapan, termasuk:

- Chatbot: Memberikan dukungan pelanggan dan berinteraksi dengan pengguna melalui percakapan.
- Pembuatan Konten: Membantu penulis dengan menghasilkan ide atau bahkan menyusun artikel lengkap.
- Pendidikan: Membantu siswa mengerjakan tugas menulis atau mempelajari bahasa baru.
- Aksesibilitas: Membuat alat bantu bagi penyandang disabilitas, seperti sistem text-to-speech.

**Ukuran**
  
Salah satu perbedaan utama antara LLM dan SLM terletak pada skala modelnya. LLM seperti ChatGPT (GPT-4), diperkirakan dapat memiliki 1,76 triliun parameter, sedangkan SLM sumber terbuka seperti Mistral 7B dirancang dengan jumlah parameter yang jauh lebih sedikit—sekitar 7 miliar. Perbedaan ini terutama disebabkan oleh perbedaan arsitektur model dan proses pelatihan. Sebagai contoh, ChatGPT menggunakan mekanisme self-attention dalam kerangka encoder-decoder, sedangkan Mistral 7B menggunakan sliding window attention, yang memungkinkan pelatihan lebih efisien pada model decoder-only. Perbedaan arsitektur ini berdampak besar pada kompleksitas dan kinerja model-model tersebut.

**Pemahaman**

SLM biasanya dioptimalkan untuk kinerja dalam bidang tertentu sehingga sangat terspesialisasi, tetapi kemampuannya memberikan pemahaman kontekstual yang luas di berbagai bidang pengetahuan mungkin terbatas. Sebaliknya, LLM bertujuan menyimulasikan kecerdasan menyerupai manusia pada tingkat yang lebih menyeluruh. LLM dilatih dengan kumpulan data yang beragam dan berukuran besar, serta dirancang agar bekerja dengan baik di berbagai bidang sehingga lebih serbaguna dan adaptif. Karena itu, LLM lebih sesuai untuk beragam tugas lanjutan, seperti pemrosesan bahasa alami dan pemrograman.

**Komputasi**

Pelatihan dan penerapan LLM membutuhkan banyak sumber daya, dan sering kali memerlukan infrastruktur komputasi yang besar, termasuk klaster GPU berskala besar. Sebagai contoh, melatih model seperti ChatGPT dari awal mungkin memerlukan ribuan GPU dalam waktu yang lama. Sebaliknya, SLM dengan jumlah parameter yang lebih sedikit lebih mudah digunakan dari segi sumber daya komputasi. Model seperti Mistral 7B dapat dilatih dan dijalankan pada komputer lokal dengan kemampuan GPU menengah, meski pelatihan tetap membutuhkan waktu beberapa jam dan beberapa GPU.

**Bias**

Bias merupakan masalah yang diketahui pada LLM, terutama karena karakteristik data pelatihannya. Model-model ini sering mengandalkan data mentah yang tersedia secara terbuka di internet. Data tersebut mungkin kurang mewakili atau keliru menggambarkan kelompok tertentu, memuat pelabelan yang salah, atau mencerminkan bias bahasa yang dipengaruhi dialek, variasi geografis, dan kaidah tata bahasa. Selain itu, kompleksitas arsitektur LLM dapat tanpa sengaja memperparah bias, yang mungkin tidak terdeteksi tanpa penyempurnaan yang cermat. Di sisi lain, SLM yang dilatih dengan kumpulan data terbatas dan spesifik bidang pada dasarnya lebih kecil kemungkinannya untuk mengalami bias semacam itu, meskipun tidak sepenuhnya kebal.

**Inferensi**

Ukuran SLM yang lebih kecil memberi keuntungan besar dalam kecepatan inferensi sehingga model dapat menghasilkan keluaran secara efisien pada perangkat keras lokal tanpa memerlukan pemrosesan paralel yang ekstensif. Sebaliknya, LLM karena ukuran dan kompleksitasnya sering membutuhkan sumber daya komputasi paralel yang besar agar waktu inferensinya memadai. Banyaknya pengguna yang menggunakannya secara bersamaan semakin memperlambat waktu respons LLM, terutama saat diterapkan dalam skala besar.

Singkatnya, meskipun LLM dan SLM sama-sama memiliki dasar pembelajaran mesin, keduanya berbeda secara signifikan dalam ukuran model, kebutuhan sumber daya, pemahaman kontekstual, kerentanan terhadap bias, dan kecepatan inferensi. Perbedaan ini mencerminkan kesesuaian masing-masing untuk berbagai kasus penggunaan: LLM lebih serbaguna tetapi membutuhkan banyak sumber daya, sedangkan SLM lebih efisien untuk bidang tertentu dengan kebutuhan komputasi yang lebih rendah.

***Catatan: Dalam pelajaran ini, kami akan memperkenalkan SLM menggunakan Microsoft Phi-3 / 3.5 sebagai contoh.***

## Pengantar Phi-3 / Keluarga Phi-3.5

Keluarga Phi-3 / 3.5 terutama ditujukan untuk skenario penerapan teks, visi, dan Agen (MoE) :

### Phi-3 / 3.5 Instruct

Terutama untuk pembuatan teks, pelengkapan percakapan, ekstraksi informasi dari konten, dan sebagainya.

**Phi-3-mini**

Model bahasa 3.8B ini ditawarkan di Microsoft Foundry dan didistribusikan melalui Hugging Face dan Ollama. Penawaran yang dihosting Microsoft kini telah dihentikan; ketersediaan bobot model yang dapat diunduh dan runtime lokal perlu diperiksa secara terpisah. Model Phi-3 mengungguli model bahasa dengan ukuran setara maupun lebih besar secara signifikan pada tolok ukur utama (lihat angka tolok ukur di bawah; angka yang lebih tinggi lebih baik). Phi-3-mini mengungguli model yang ukurannya dua kali lebih besar, sementara Phi-3-small dan Phi-3-medium mengungguli model yang lebih besar, termasuk GPT-3.5.

**Phi-3-small & medium**

Dengan hanya 7B parameter, Phi-3-small mengungguli GPT-3.5T dalam berbagai tolok ukur bahasa, penalaran, pemrograman, dan matematika.

Phi-3-medium dengan 14B parameter melanjutkan tren ini dan mengungguli Gemini 1.0 Pro.

**Phi-3.5-mini**

Kita dapat menganggapnya sebagai peningkatan dari Phi-3-mini. Jumlah parameternya tetap sama, tetapi kemampuannya dalam mendukung berbagai bahasa meningkat (mendukung lebih dari 20 bahasa: Arab, Tionghoa, Ceko, Denmark, Belanda, Inggris, Finlandia, Prancis, Jerman, Ibrani, Hungaria, Italia, Jepang, Korea, Norwegia, Polandia, Portugis, Rusia, Spanyol, Swedia, Thai, Turki, dan Ukraina) serta memiliki dukungan yang lebih kuat untuk konteks panjang.

Phi-3.5-mini dengan 3.8B parameter mengungguli model bahasa dengan ukuran yang sama dan setara dengan model yang ukurannya dua kali lebih besar.

### Phi-3 / 3.5 Vision

Kita dapat menganggap model Instruct Phi-3/3.5 sebagai kemampuan Phi untuk memahami; Vision adalah kemampuan yang membuat Phi memiliki mata untuk memahami dunia.


**Phi-3-Vision**

Phi-3-vision, yang hanya memiliki 4.2B parameter, melanjutkan tren ini dan mengungguli model yang lebih besar seperti Claude-3 Haiku dan Gemini 1.0 Pro V pada tugas penalaran visual umum, OCR, serta pemahaman tabel dan diagram.


**Phi-3.5-Vision**

Phi-3.5-Vision juga merupakan peningkatan dari Phi-3-Vision, dengan tambahan dukungan untuk banyak gambar. Anggap saja ini sebagai peningkatan kemampuan visi: model tidak hanya dapat melihat gambar, tetapi juga video.

Phi-3.5-vision mengungguli model yang lebih besar seperti Claude-3.5 Sonnet dan Gemini 1.5 Flash pada tugas OCR, pemahaman tabel dan bagan, serta setara dalam tugas penalaran pengetahuan visual umum. Mendukung masukan multibingkai, yaitu melakukan penalaran terhadap beberapa gambar masukan


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** memungkinkan model menjalani prapelatihan dengan komputasi yang jauh lebih sedikit. Artinya, Anda dapat meningkatkan skala model atau ukuran kumpulan data secara drastis dengan anggaran komputasi yang sama seperti model padat. Secara khusus, selama prapelatihan, model MoE seharusnya dapat mencapai kualitas yang sama dengan model padat pembandingnya dengan jauh lebih cepat.

Phi-3.5-MoE terdiri atas modul pakar 16x3.8B. Dengan hanya 6.6B parameter aktif, Phi-3.5-MoE mencapai tingkat penalaran, pemahaman bahasa, dan matematika yang serupa dengan model yang jauh lebih besar

Kita dapat menggunakan model keluarga Phi-3/3.5 untuk berbagai skenario. Tidak seperti LLM, Anda dapat menerapkan Phi-3/3.5-mini atau Phi-3/3.5-Vision di perangkat edge.


## Cara menggunakan model keluarga Phi-3/3.5

Kami berharap dapat menggunakan Phi-3/3.5 dalam berbagai skenario. Selanjutnya, kita akan menggunakan Phi-3/3.5 untuk berbagai skenario.

![phi3](../../../translated_images/id/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferensi melalui API Cloud

**Model Microsoft Foundry**

> **Catatan:** GitHub Models dihentikan pada akhir Juli 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) adalah penggantinya secara langsung.

> **Penghambat siklus hidup (diperiksa pada 11 Desember 2026):** Penawaran Phi-3/3.5 yang dihosting telah dihentikan dari Microsoft Foundry. Penerus Phi-4 yang dihosting akan dihentikan pada **17 Januari 2027**, sehingga tidak memenuhi batas peninjauan kursus pada **11 Juni 2027** . Jangan menyediakannya sebagai pengganti untuk enam bulan. Lihat [tinjauan siklus hidup penyedia](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Perbandingan di bawah menunjukkan skenario pembelajaran awal, bukan rekomendasi penerapan saat ini. Bobot model yang dapat diunduh, runtime lokal, dan layanan hosting pihak ketiga
memiliki lisensi dan kebijakan dukungan masing-masing; tidak satu pun disertifikasi oleh
tanggal penghentian
penawaran yang dihosting Microsoft.

- Demo: Perbandingan dampak Phi-3-mini dan Phi-3.5-mini dalam skenario berbahasa Tionghoa

![phi3](../../../translated_images/id/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/id/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Latihan cloud untuk teks, visi, dan MoE tetap terhambat hingga jalur hosting Phi yang didukung
diverifikasi untuk jangka waktu pembelajaran yang diperlukan. Model khusus teks
tidak dapat menggantikan model visi, dan inferensi model padat bukan demonstrasi
MoE. Buku resep [Phi](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
menyediakan latar belakang implementasi, tetapi contoh-contohnya juga perlu melalui pemeriksaan siklus hidup
dan kapabilitas di atas.


**NVIDIA NIM**

Selain katalog Microsoft Foundry Models berbasis cloud, Anda juga dapat menggunakan [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) untuk melakukan panggilan terkait. Anda dapat mengunjungi NVIDIA NIM untuk melakukan panggilan API keluarga Phi-3/3.5. NVIDIA NIM (NVIDIA Inference Microservices) adalah sekumpulan layanan mikro inferensi yang dipercepat, dirancang untuk membantu pengembang menerapkan model AI secara efisien di berbagai lingkungan, termasuk cloud, pusat data, dan workstation.

Berikut beberapa fitur utama NVIDIA NIM:

- **Kemudahan Penerapan:** NIM memungkinkan penerapan model AI dengan satu perintah, sehingga mudah diintegrasikan ke dalam alur kerja yang sudah ada.
- **Performa yang Dioptimalkan:** NIM memanfaatkan mesin inferensi yang telah dioptimalkan NVIDIA, seperti TensorRT dan TensorRT-LLM, untuk memastikan latensi rendah dan throughput tinggi.
- **Skalabilitas:** NIM mendukung penskalaan otomatis di Kubernetes, sehingga dapat menangani beban kerja yang bervariasi secara efektif.
- **Keamanan dan Kendali:** Organisasi dapat mempertahankan kendali atas data dan aplikasi mereka dengan menghosting sendiri layanan mikro NIM di infrastruktur yang mereka kelola.
- **API Standar:** NIM menyediakan API standar industri, sehingga memudahkan pembuatan dan integrasi aplikasi AI seperti chatbot, asisten AI, dan lainnya.

NIM merupakan bagian dari NVIDIA AI Enterprise, yang bertujuan menyederhanakan penerapan dan operasionalisasi model AI, serta memastikan model berjalan secara efisien pada GPU NVIDIA.

- Demo: Menggunakan NVIDIA NIM untuk memanggil Phi-3.5-Vision-API  [[Klik tautan ini](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Menjalankan Phi-3/3.5 secara lokal
Inferensi dalam konteks Phi-3, atau model bahasa apa pun seperti GPT-3, mengacu pada proses menghasilkan respons atau prediksi berdasarkan masukan yang diterimanya. Saat Anda memberikan prompt atau pertanyaan kepada Phi-3, model tersebut menggunakan jaringan saraf yang telah dilatih untuk menyimpulkan respons yang paling mungkin dan relevan dengan menganalisis pola dan hubungan dalam data pelatihannya.

**Transformer Hugging Face**
Hugging Face Transformers adalah pustaka canggih yang dirancang untuk pemrosesan bahasa alami (NLP) dan tugas pembelajaran mesin lainnya. Berikut beberapa poin utamanya:

1. **Model Terlatih**: Pustaka ini menyediakan ribuan model terlatih yang dapat digunakan untuk berbagai tugas seperti klasifikasi teks, pengenalan entitas bernama, menjawab pertanyaan, peringkasan, penerjemahan, dan pembuatan teks.

2. **Interoperabilitas Kerangka Kerja**: Pustaka ini mendukung beberapa kerangka kerja deep learning, termasuk PyTorch, TensorFlow, dan JAX. Dengan demikian, Anda dapat melatih model dalam satu kerangka kerja dan menggunakannya di kerangka kerja lain.

3. **Kemampuan Multimodal**: Selain NLP, Hugging Face Transformers juga mendukung tugas-tugas visi komputer (misalnya, klasifikasi gambar, deteksi objek) serta pemrosesan audio (misalnya, pengenalan ucapan, klasifikasi audio).

4. **Kemudahan Penggunaan**: Pustaka ini menawarkan API dan alat untuk mengunduh dan menyempurnakan model dengan mudah, sehingga dapat digunakan baik oleh pemula maupun pakar.

5. **Komunitas dan Sumber Daya**: Hugging Face memiliki komunitas yang aktif serta dokumentasi, tutorial, dan panduan yang lengkap untuk membantu pengguna memulai dan memanfaatkan pustaka ini sebaik-baiknya.
[dokumentasi resmi](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) atau [repositori GitHub mereka](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Ini adalah metode yang paling umum digunakan, tetapi juga memerlukan akselerasi GPU. Bagaimanapun, skenario seperti Vision dan MoE membutuhkan banyak perhitungan, yang akan berjalan sangat lambat pada CPU jika tidak dikuantisasi.


- Demo: Menggunakan Transformer untuk memanggil Phi-3.5-Instruct [Klik tautan ini](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Menggunakan Transformer untuk memanggil Phi-3.5-Vision [Klik tautan ini](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Menggunakan Transformer untuk memanggil Phi-3.5-MoE [Klik tautan ini](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) adalah platform yang dirancang untuk memudahkan menjalankan model bahasa besar (LLM) secara lokal di komputer Anda. Platform ini mendukung berbagai model, seperti Llama 3.1, Phi 3, Mistral, dan Gemma 2. Platform ini menyederhanakan proses dengan menggabungkan bobot model, konfigurasi, dan data ke dalam satu paket, sehingga pengguna lebih mudah menyesuaikan dan membuat model mereka sendiri. Ollama tersedia untuk macOS, Linux, dan Windows. Ini adalah alat yang bagus jika Anda ingin bereksperimen dengan atau menerapkan LLM tanpa bergantung pada layanan cloud. Ollama adalah cara yang paling langsung; Anda hanya perlu menjalankan perintah berikut.


```bash

ollama run phi3.5

```

### Diagnostik teks Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) menjalankan
inferensi pada perangkat keras Anda sendiri tanpa langganan cloud atau kunci API model.
Instalasi awal, pengunduhan model, dan pengunduhan penyedia eksekusi memerlukan
koneksi jaringan dan ruang disk yang memadai. Sebuah **penyedia eksekusi** adalah komponen
runtime yang menjalankan model pada CPU, GPU, atau NPU.

Diagnostik opsional ini diperiksa dengan CLI **0.14.0** versi 0.14.0 dan CPU yang tersimpan dalam cache
varian **`Phi-4-mini-instruct-generic-cpu:5`**. Permintaan CLI dan OpenAI SDK sama-sama
menghasilkan teks. CLI [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
dan [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
masih dalam pratinjau: dokumentasinya mengizinkan perubahan yang dapat merusak kompatibilitas tanpa pemberitahuan.
**Dukungan selama enam bulan belum terverifikasi.** Anggap ini sebagai diagnostik teks saat ini
bukan sebagai penyelesaian pelajaran ini atau pengganti lab cloud.

Instal runtime menggunakan [panduan penyiapan Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Jalankan langkah berikut di mesin Anda sendiri, bukan di dalam Codespaces atau kontainer
pengembangan. Di CLI 0.14.0, periksa server yang ada dan model yang dipilih:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Jika tidak ada server yang berjalan, mulai server dengan `foundry server start`. Jika model yang dipilih
belum tersimpan dalam cache, tinjau terlebih dahulu lisensi, ukuran unduhan, dan perangkat keras yang didukung. Pengunduhan merupakan operasi terpisah yang harus dilakukan secara eksplisit:
Mengunduh adalah operasi terpisah yang harus dilakukan secara eksplisit:

```shell
foundry model download phi-4-mini
```

Setelah model tersimpan dalam cache, coba satu permintaan singkat. Ini memeriksa proses pembuatan keluaran, bukan
akurasi atau masa dukungan model:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Selanjutnya, gunakan lingkungan Python kursus dengan paket `openai` yang telah terinstal.
Dari direktori root repositori, jalankan [diagnostik Python](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Skrip ini membaca alamat loopback server saat ini dan ID model aktual
yang dipilih oleh CLI. Skrip ini tidak mengunduh model, memulai server, atau menggunakan kredensial cloud.
Port dapat berubah di antara proses, jadi jangan menyalin alamat lama.
Jika model yang dipilih belum tersimpan dalam cache atau server belum siap, proses akan berhenti dengan
penjelasan.

Foundry Local menggunakan `/v1/chat/completions` di sini, bukan jalur cloud
`/openai/v1/responses` placeholder key hanya diperlukan oleh antarmuka klien OpenAI; ini bukan rahasia Azure. Penggantian endpoint saja
tidak dapat memindahkan riwayat Responses kursus, embeddings, gambar, agen yang di-host, atau latihan fine-tuning.
Penggantian endpoint saja tidak dapat memindahkan riwayat Responses kursus, embeddings, gambar, agen yang di-host, atau latihan fine-tuning.
Tidak ada latihan visi lokal, MoE, atau eksekusi alat yang
divalidasi dalam diagnostik ini.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) adalah akselerator pembelajaran mesin lintas platform untuk inferensi dan pelatihan. ONNX Runtime for Generative AI (GENAI) adalah alat canggih yang membantu Anda menjalankan model AI generatif secara efisien di berbagai platform. 

## Apa itu ONNX Runtime?
ONNX Runtime adalah proyek sumber terbuka yang memungkinkan inferensi model pembelajaran mesin berperforma tinggi. Proyek ini mendukung model dalam format Open Neural Network Exchange (ONNX) yang merupakan standar untuk merepresentasikan model pembelajaran mesin. Inferensi ONNX Runtime dapat menghadirkan pengalaman pelanggan yang lebih cepat dan biaya yang lebih rendah, serta mendukung model dari kerangka kerja deep learning seperti PyTorch dan TensorFlow/Keras serta pustaka pembelajaran mesin klasik seperti scikit-learn, LightGBM, XGBoost, dan lainnya. ONNX Runtime kompatibel dengan berbagai perangkat keras, driver, dan sistem operasi, serta memberikan performa optimal dengan memanfaatkan akselerator perangkat keras jika tersedia, disertai pengoptimalan dan transformasi graf.

## Apa itu AI Generatif?
AI generatif mengacu pada sistem AI yang dapat menghasilkan konten baru, seperti teks, gambar, atau musik, berdasarkan data yang digunakan untuk melatihnya. Contohnya mencakup model bahasa seperti GPT-3 dan model pembuatan gambar seperti Stable Diffusion. Pustaka ONNX Runtime for GenAI menyediakan loop AI generatif untuk model ONNX, termasuk inferensi dengan ONNX Runtime, pemrosesan logits, pencarian dan pengambilan sampel, serta pengelolaan cache KV.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI memperluas kemampuan ONNX Runtime untuk mendukung model AI generatif. Berikut beberapa fitur utamanya:

- **Dukungan Platform yang Luas:** Pustaka ini berfungsi di berbagai platform, termasuk Windows, Linux, macOS, Android, dan iOS.
- **Dukungan Model:** Pustaka ini mendukung banyak model AI generatif populer, seperti LLaMA, GPT-Neo, BLOOM, dan lainnya.
- **Pengoptimalan Performa:** Pustaka ini mencakup pengoptimalan untuk berbagai akselerator perangkat keras seperti GPU NVIDIA, GPU AMD, dan lainnya2.
- **Kemudahan Penggunaan:** Pustaka ini menyediakan API untuk memudahkan integrasi ke dalam aplikasi, sehingga Anda dapat menghasilkan teks, gambar, dan konten lainnya dengan kode minimal
- Pengguna dapat memanggil fungsi generate tingkat tinggi() atau menjalankan setiap iterasi model dalam sebuah loop, menghasilkan satu token setiap kali, dan secara opsional memperbarui parameter pembuatan keluaran di dalam loop.
- ONNX Runtime juga mendukung greedy/beam search serta pengambilan sampel TopP dan TopK untuk menghasilkan rangkaian token, serta pemrosesan logits bawaan seperti penalti pengulangan. Anda juga dapat dengan mudah menambahkan penilaian khusus.

## Memulai
Untuk mulai menggunakan ONNX Runtime for GENAI, Anda dapat mengikuti langkah-langkah berikut:

### Instal ONNX Runtime:
```Python
pip install onnxruntime
```
### Instal Ekstensi Generative AI:
```Python
pip install onnxruntime-genai
```

### Jalankan Model: Berikut contoh sederhana dalam Python:
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### Demo: Menggunakan ONNX Runtime GenAI untuk memanggil Phi-3.5-Vision


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


**Lainnya**

Selain metode referensi ONNX Runtime, Ollama, dan Foundry Local, kita juga dapat melengkapi referensi model terkuantisasi berdasarkan metode referensi model yang disediakan oleh berbagai produsen. Misalnya, kerangka kerja Apple MLX dengan Apple Metal, Qualcomm QNN dengan NPU, serta Intel OpenVINO dengan CPU/GPU, dan lainnya. Anda juga bisa mendapatkan lebih banyak konten dari [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Selengkapnya

Kita telah mempelajari dasar-dasar Phi-3/Family 3.5, tetapi untuk mempelajari lebih lanjut tentang SLM, kita memerlukan lebih banyak pengetahuan. Anda dapat menemukan jawabannya di Phi-3 Cookbook. Jika ingin belajar lebih lanjut, silakan kunjungi [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->