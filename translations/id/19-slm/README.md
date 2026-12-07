# Pengantar Model Bahasa Kecil untuk AI Generatif bagi Pemula
AI generatif adalah bidang kecerdasan buatan yang menarik dan berfokus pada pembuatan sistem yang mampu menghasilkan konten baru. Konten ini dapat berupa teks dan gambar, musik, bahkan seluruh lingkungan virtual. Salah satu penerapan AI generatif yang paling menarik adalah dalam ranah model bahasa.

## Apa Itu Model Bahasa Kecil?

Model Bahasa Kecil (SLM) adalah versi berskala lebih kecil dari model bahasa besar (LLM), yang memanfaatkan banyak prinsip dan teknik arsitektur LLM, sekaligus memiliki jejak komputasi yang jauh lebih kecil. 

SLM merupakan bagian dari model bahasa yang dirancang untuk menghasilkan teks menyerupai tulisan manusia. Tidak seperti model yang lebih besar, seperti GPT-4, SLM lebih ringkas dan efisien, sehingga ideal untuk aplikasi dengan sumber daya komputasi terbatas. Meskipun ukurannya lebih kecil, SLM tetap dapat menjalankan berbagai tugas. Biasanya, SLM dibuat dengan mengompresi atau mendistilasi LLM, dengan tujuan mempertahankan sebagian besar fungsi dan kemampuan linguistik model aslinya. Pengurangan ukuran model ini menurunkan kompleksitas secara keseluruhan, sehingga SLM lebih efisien dalam hal penggunaan memori maupun kebutuhan komputasi. Meskipun telah dioptimalkan, SLM tetap dapat menjalankan berbagai tugas pemrosesan bahasa alami (NLP):

- Pembuatan Teks: Membuat kalimat atau paragraf yang koheren dan relevan dengan konteks.
- Penyelesaian Teks: Memprediksi dan melengkapi kalimat berdasarkan prompt yang diberikan.
- Penerjemahan: Mengubah teks dari satu bahasa ke bahasa lain.
- Peringkasan: Memadatkan teks panjang menjadi ringkasan yang lebih singkat dan mudah dipahami.

Meskipun demikian, terdapat beberapa kompromi dalam hal kinerja atau kedalaman pemahaman dibandingkan dengan model yang lebih besar. 

## Bagaimana Cara Kerja Model Bahasa Kecil?
SLM dilatih menggunakan data teks dalam jumlah besar. Selama pelatihan, model mempelajari pola dan struktur bahasa, sehingga mampu menghasilkan teks yang benar secara tata bahasa dan sesuai dengan konteks. Proses pelatihan meliputi:

- Pengumpulan Data: Mengumpulkan kumpulan data teks berukuran besar dari berbagai sumber.
- Prapemrosesan: Membersihkan dan menata data agar sesuai untuk pelatihan.
- Pelatihan: Menggunakan algoritma pembelajaran mesin untuk mengajarkan model memahami dan menghasilkan teks.
- Penyetelan Halus: Menyesuaikan model untuk meningkatkan kinerjanya pada tugas tertentu.

Pengembangan SLM sejalan dengan meningkatnya kebutuhan akan model yang dapat diterapkan di lingkungan dengan sumber daya terbatas, seperti perangkat seluler atau platform komputasi edge, tempat LLM skala penuh mungkin tidak praktis karena kebutuhan sumber dayanya yang besar. Dengan berfokus pada efisiensi, SLM menyeimbangkan kinerja dan aksesibilitas, sehingga penggunaannya dapat diperluas ke berbagai ranah.

![slm](../../../translated_images/id/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Tujuan Pembelajaran

Dalam pelajaran ini, kami berharap dapat memperkenalkan pengetahuan tentang SLM dan menggabungkannya dengan Microsoft Phi-3 untuk mempelajari berbagai skenario dalam konten teks, visi, dan MoE.

Di akhir pelajaran ini, Anda diharapkan dapat menjawab pertanyaan-pertanyaan berikut:

- Apa itu SLM?
- Apa perbedaan antara SLM dan LLM?
- Apa itu Keluarga Microsoft Phi-3/3.5?
- Bagaimana cara menjalankan inferensi dengan Keluarga Microsoft Phi-3/3.5?

Siap? Mari kita mulai.

## Perbedaan antara Model Bahasa Besar (LLM) dan Model Bahasa Kecil (SLM)

LLM dan SLM sama-sama dibangun berdasarkan prinsip dasar pembelajaran mesin probabilistik, dengan pendekatan serupa dalam desain arsitektur, metodologi pelatihan, proses pembuatan data, dan teknik evaluasi model. Namun, ada beberapa faktor utama yang membedakan kedua jenis model ini.

## Penerapan Model Bahasa Kecil

SLM memiliki beragam penerapan, termasuk:

- Chatbot: Memberikan dukungan pelanggan dan berinteraksi dengan pengguna secara percakapan.
- Pembuatan Konten: Membantu penulis menghasilkan ide atau bahkan menyusun draf artikel lengkap.
- Pendidikan: Membantu siswa mengerjakan tugas menulis atau mempelajari bahasa baru.
- Aksesibilitas: Membuat alat bagi penyandang disabilitas, seperti sistem teks-ke-ucapan.

**Ukuran**
  
Perbedaan utama antara LLM dan SLM terletak pada skala modelnya. LLM seperti ChatGPT (GPT-4) diperkirakan memiliki hingga 1,76 triliun parameter, sedangkan SLM sumber terbuka seperti Mistral 7B dirancang dengan parameter yang jauh lebih sedikit—sekitar 7 miliar. Perbedaan ini terutama disebabkan oleh perbedaan arsitektur model dan proses pelatihan. Sebagai contoh, ChatGPT menggunakan mekanisme perhatian-diri dalam kerangka encoder-decoder, sedangkan Mistral 7B menggunakan perhatian jendela geser, yang memungkinkan pelatihan lebih efisien dalam model yang hanya menggunakan decoder. Variasi arsitektur ini berdampak besar pada kompleksitas dan kinerja model-model tersebut.

**Pemahaman**

SLM biasanya dioptimalkan untuk kinerja dalam ranah tertentu, sehingga sangat terspesialisasi, tetapi kemampuannya memberikan pemahaman kontekstual yang luas di berbagai bidang pengetahuan mungkin terbatas. Sebaliknya, LLM bertujuan menyimulasikan kecerdasan menyerupai manusia secara lebih menyeluruh. LLM dilatih dengan kumpulan data yang beragam dan berukuran besar, serta dirancang agar berkinerja baik di berbagai ranah, sehingga lebih serbaguna dan mudah beradaptasi. Oleh karena itu, LLM lebih sesuai untuk beragam tugas lanjutan, seperti pemrosesan bahasa alami dan pemrograman.

**Komputasi**

Pelatihan dan penerapan LLM membutuhkan banyak sumber daya, dan sering kali memerlukan infrastruktur komputasi yang besar, termasuk klaster GPU berskala besar. Sebagai contoh, melatih model seperti ChatGPT dari awal mungkin memerlukan ribuan GPU dalam jangka waktu yang lama. Sebaliknya, SLM dengan jumlah parameter yang lebih sedikit lebih mudah diakses dari segi sumber daya komputasi. Model seperti Mistral 7B dapat dilatih dan dijalankan pada komputer lokal yang dilengkapi kemampuan GPU sedang, meskipun pelatihan tetap membutuhkan waktu beberapa jam dengan menggunakan beberapa GPU.

**Bias**

Bias merupakan masalah yang telah diketahui pada LLM, terutama karena sifat data pelatihannya. Model-model ini sering mengandalkan data mentah yang tersedia secara terbuka di internet, yang mungkin kurang mewakili atau salah merepresentasikan kelompok tertentu, menyertakan pelabelan yang keliru, atau mencerminkan bias linguistik yang dipengaruhi dialek, variasi geografis, dan aturan tata bahasa. Selain itu, kompleksitas arsitektur LLM dapat secara tidak sengaja memperparah bias, yang mungkin tidak terdeteksi tanpa penyetelan halus yang cermat. Di sisi lain, karena dilatih dengan kumpulan data yang lebih terbatas dan spesifik untuk ranah tertentu, SLM pada dasarnya tidak terlalu rentan terhadap bias semacam itu, meskipun tidak sepenuhnya kebal.

**Inferensi**

Ukuran SLM yang lebih kecil memberikan keuntungan signifikan dalam kecepatan inferensi, sehingga model dapat menghasilkan keluaran secara efisien di perangkat keras lokal tanpa memerlukan pemrosesan paralel yang ekstensif. Sebaliknya, karena ukuran dan kompleksitasnya, LLM sering membutuhkan sumber daya komputasi paralel yang besar agar dapat mencapai waktu inferensi yang memadai. Kehadiran beberapa pengguna secara bersamaan semakin memperlambat waktu respons LLM, terutama saat diterapkan dalam skala besar.

Singkatnya, meskipun LLM dan SLM sama-sama memiliki dasar dalam pembelajaran mesin, keduanya berbeda secara signifikan dalam ukuran model, kebutuhan sumber daya, pemahaman kontekstual, kerentanan terhadap bias, dan kecepatan inferensi. Perbedaan ini mencerminkan kesesuaian masing-masing model untuk kasus penggunaan yang berbeda. LLM lebih serbaguna, tetapi membutuhkan banyak sumber daya, sedangkan SLM menawarkan efisiensi yang lebih spesifik untuk ranah tertentu dengan kebutuhan komputasi yang lebih rendah.

***Catatan: Dalam pelajaran ini, kami akan memperkenalkan SLM dengan menggunakan Microsoft Phi-3 / 3.5 sebagai contoh.***

## Memperkenalkan Keluarga Phi-3 / Phi-3.5

Keluarga Phi-3 / 3.5 terutama ditujukan untuk skenario penerapan teks, visi, dan Agen (MoE):

### Phi-3 / 3.5 Instruct

Terutama untuk pembuatan teks, penyelesaian percakapan, dan ekstraksi informasi konten, dan sebagainya.

**Phi-3-mini**

Model bahasa 3.8B ini tersedia di Microsoft Foundry, Hugging Face, dan Ollama. Model Phi-3 secara signifikan mengungguli model bahasa dengan ukuran yang sama maupun lebih besar pada tolok ukur utama (lihat angka tolok ukur di bawah; angka yang lebih tinggi lebih baik). Phi-3-mini mengungguli model yang ukurannya dua kali lipat, sedangkan Phi-3-small dan Phi-3-medium mengungguli model yang lebih besar, termasuk GPT-3.5.

**Phi-3-small & medium**

Dengan hanya 7B parameter, Phi-3-small mengungguli GPT-3.5T dalam berbagai tolok ukur bahasa, penalaran, pengodean, dan matematika.

Phi-3-medium dengan 14B parameter melanjutkan tren ini dan mengungguli Gemini 1.0 Pro.

**Phi-3.5-mini**

Kita dapat menganggapnya sebagai peningkatan dari Phi-3-mini. Meskipun jumlah parameternya tetap sama, kemampuannya mendukung berbagai bahasa meningkat (mendukung lebih dari 20 bahasa: Arab, Mandarin, Ceko, Denmark, Belanda, Inggris, Finlandia, Prancis, Jerman, Ibrani, Hungaria, Italia, Jepang, Korea, Norwegia, Polandia, Portugis, Rusia, Spanyol, Swedia, Thai, Turki, Ukraina) ​​dan dukungannya untuk konteks panjang menjadi lebih kuat.

Phi-3.5-mini dengan 3.8B parameter mengungguli model bahasa dengan ukuran yang sama dan sebanding dengan model yang ukurannya dua kali lipat.

### Phi-3 / 3.5 Vision

Kita dapat menganggap model Instruct Phi-3/3.5 sebagai kemampuan Phi untuk memahami, sedangkan Vision memberi Phi mata untuk memahami dunia.


**Phi-3-Vision**

Phi-3-vision, dengan hanya 4.2B parameter, melanjutkan tren ini dan mengungguli model yang lebih besar seperti Claude-3 Haiku dan Gemini 1.0 Pro V dalam tugas penalaran visual umum, OCR, serta pemahaman tabel dan diagram.


**Phi-3.5-Vision**

Phi-3.5-Vision juga merupakan peningkatan dari Phi-3-Vision, dengan menambahkan dukungan untuk banyak gambar. Anda dapat menganggapnya sebagai peningkatan kemampuan visi: model ini tidak hanya dapat melihat gambar, tetapi juga video.

Phi-3.5-vision mengungguli model yang lebih besar seperti Claude-3.5 Sonnet dan Gemini 1.5 Flash dalam tugas OCR serta pemahaman tabel dan bagan, dan sebanding dalam tugas penalaran pengetahuan visual umum. Mendukung masukan multi-frame, yaitu melakukan penalaran terhadap beberapa gambar masukan


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** memungkinkan model dipra-latih dengan komputasi yang jauh lebih sedikit. Artinya, Anda dapat meningkatkan skala model atau ukuran kumpulan data secara drastis dengan anggaran komputasi yang sama seperti model padat. Secara khusus, model MoE seharusnya dapat mencapai kualitas yang sama dengan model padat yang sebanding dengan lebih cepat selama prapelatihan.

Phi-3.5-MoE terdiri dari 16 modul ahli berukuran 3.8B. Dengan hanya 6.6B parameter aktif, Phi-3.5-MoE mencapai tingkat penalaran, pemahaman bahasa, dan matematika yang serupa dengan model yang jauh lebih besar

Kita dapat menggunakan model Keluarga Phi-3/3.5 untuk berbagai skenario. Tidak seperti LLM, Anda dapat menerapkan Phi-3/3.5-mini atau Phi-3/3.5-Vision di perangkat edge.


## Cara menggunakan model Keluarga Phi-3/3.5

Kami berharap dapat menggunakan Phi-3/3.5 dalam berbagai skenario. Selanjutnya, kita akan menggunakan Phi-3/3.5 untuk berbagai skenario.

![phi3](../../../translated_images/id/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inferensi melalui API Cloud

**Model Microsoft Foundry**

> **Catatan:** GitHub Models dihentikan pada akhir Juli 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) adalah penggantinya secara langsung.

> **Catatan:** Seluruh keluarga Phi-3/3.5 (varian Instruct, Vision, dan MoE) dihentikan dari katalog Microsoft Foundry Models pada 2025-08-30. Gunakan `Phi-4` (Instruct) atau `Phi-4-mini-instruct` di sana sebagai gantinya — contoh Phi-3/3.5 di bawah tetap dapat digunakan melalui Hugging Face, Ollama, ONNX Runtime, dan NVIDIA NIM.

Microsoft Foundry Models kini menyediakan penerus Phi-4. Gunakan `Phi-4` atau `Phi-4-mini-instruct` sebagai pengganti model Phi-3/3.5 yang dihentikan saat mengikuti contoh API cloud.

- Demo: Perbandingan efek Phi-3-mini dan Phi-3.5-mini dalam skenario berbahasa Mandarin

![phi3](../../../translated_images/id/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/id/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Jika ingin menggunakan model visi (multimodal) di cloud, gunakan `Phi-4-multimodal-instruct` yang tersedia saat ini melalui Microsoft Foundry, bukan model Phi-3/3.5 Vision yang telah dihentikan; untuk tugas teks, gunakan `Phi-4` atau `Phi-4-mini-instruct`. Model Phi-3.5 MoE telah dihentikan dari Microsoft Foundry, jadi gunakan opsi lain yang dijelaskan dalam pelajaran ini (misalnya Hugging Face) jika ingin bereksperimen dengannya. Jika tertarik, Anda dapat membaca Phi Cookbook untuk mempelajari cara memanggil model Phi melalui Microsoft Foundry [Klik tautan ini](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Selain katalog Microsoft Foundry Models berbasis cloud, Anda juga dapat menggunakan [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) untuk melakukan panggilan terkait. Anda dapat mengunjungi NVIDIA NIM untuk melakukan panggilan API Keluarga Phi-3/3.5. NVIDIA NIM (NVIDIA Inference Microservices) adalah kumpulan layanan mikro inferensi terakselerasi yang dirancang untuk membantu pengembang menerapkan model AI secara efisien di berbagai lingkungan, termasuk cloud, pusat data, dan stasiun kerja.

Berikut adalah beberapa fitur utama NVIDIA NIM:

- **Kemudahan Deployment:** NIM memungkinkan deployment model AI dengan satu perintah, sehingga mudah diintegrasikan ke dalam alur kerja yang sudah ada.
- **Performa yang Dioptimalkan:** NIM memanfaatkan mesin inferensi yang telah dioptimalkan sebelumnya oleh NVIDIA, seperti TensorRT dan TensorRT-LLM, untuk memastikan latensi rendah dan throughput tinggi.
- **Skalabilitas:** NIM mendukung penskalaan otomatis di Kubernetes, sehingga dapat menangani beban kerja yang bervariasi secara efektif.
- **Keamanan dan Kontrol:** Organisasi dapat mempertahankan kendali atas data dan aplikasi mereka dengan menghosting sendiri layanan mikro NIM pada infrastruktur terkelola mereka sendiri.
- **API Standar:** NIM menyediakan API standar industri, sehingga memudahkan pembuatan dan integrasi aplikasi AI seperti chatbot, asisten AI, dan lainnya.

NIM adalah bagian dari NVIDIA AI Enterprise, yang bertujuan menyederhanakan deployment dan operasionalisasi model AI, serta memastikan model berjalan secara efisien di GPU NVIDIA.

- Demo: Menggunakan NVIDIA NIM untuk memanggil Phi-3.5-Vision-API  [[Klik tautan ini](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Menjalankan Phi-3/3.5 Secara Lokal
Inferensi dalam konteks Phi-3, atau model bahasa apa pun seperti GPT-3, mengacu pada proses menghasilkan respons atau prediksi berdasarkan masukan yang diterima. Saat Anda memberikan prompt atau pertanyaan kepada Phi-3, model ini menggunakan jaringan saraf yang telah dilatih untuk menyimpulkan respons yang paling mungkin dan relevan dengan menganalisis pola dan hubungan dalam data pelatihannya.

**Hugging Face Transformer**
Hugging Face Transformers adalah pustaka canggih yang dirancang untuk pemrosesan bahasa alami (NLP) dan tugas pembelajaran mesin lainnya. Berikut beberapa hal penting tentangnya:

1. **Model Pralatih**: Pustaka ini menyediakan ribuan model pralatih yang dapat digunakan untuk berbagai tugas seperti klasifikasi teks, pengenalan entitas bernama, menjawab pertanyaan, peringkasan, penerjemahan, dan pembuatan teks.

2. **Interoperabilitas Kerangka Kerja**: Pustaka ini mendukung berbagai kerangka kerja deep learning, termasuk PyTorch, TensorFlow, dan JAX. Dengan demikian, Anda dapat melatih model dalam satu kerangka kerja dan menggunakannya di kerangka kerja lain.

3. **Kemampuan Multimodal**: Selain NLP, Hugging Face Transformers juga mendukung tugas visi komputer (misalnya, klasifikasi gambar, deteksi objek) dan pemrosesan audio (misalnya, pengenalan ucapan, klasifikasi audio).

4. **Kemudahan Penggunaan**: Pustaka ini menyediakan API dan alat untuk mengunduh serta menyempurnakan model dengan mudah, sehingga dapat digunakan oleh pemula maupun pakar.

5. **Komunitas dan Sumber Daya**: Hugging Face memiliki komunitas yang aktif serta dokumentasi, tutorial, dan panduan yang lengkap untuk membantu pengguna memulai dan memanfaatkan pustaka ini sebaik-baiknya.
[dokumentasi resmi](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) atau [repositori GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst) mereka.

Ini adalah metode yang paling umum digunakan, tetapi juga memerlukan akselerasi GPU. Bagaimanapun, skenario seperti Vision dan MoE memerlukan banyak komputasi, yang akan sangat lambat di CPU jika tidak dikuantisasi.


- Demo: Menggunakan Transformer untuk memanggil Phi-3.5-Instruct [Klik tautan ini](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Menggunakan Transformer untuk memanggil Phi-3.5-Vision [Klik tautan ini](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Menggunakan Transformer untuk memanggil Phi-3.5-MoE [Klik tautan ini](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) adalah platform yang dirancang untuk memudahkan menjalankan model bahasa besar (LLM) secara lokal di komputer Anda. Platform ini mendukung berbagai model seperti Llama 3.1, Phi 3, Mistral, dan Gemma 2, serta model lainnya. Platform ini menyederhanakan proses dengan mengemas bobot model, konfigurasi, dan data ke dalam satu paket, sehingga pengguna lebih mudah menyesuaikan dan membuat model mereka sendiri. Ollama tersedia untuk macOS, Linux, dan Windows. Ini adalah alat yang hebat jika Anda ingin bereksperimen dengan atau men-deploy LLM tanpa bergantung pada layanan cloud. Ollama adalah cara yang paling langsung; Anda hanya perlu menjalankan perintah berikut.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) adalah runtime offline di perangkat dari Microsoft untuk menjalankan model seperti Phi sepenuhnya di perangkat keras Anda sendiri — tanpa langganan Azure, kunci API, atau koneksi jaringan. Runtime ini secara otomatis memilih penyedia eksekusi terbaik yang tersedia (NPU, GPU, atau CPU) dan menyediakan endpoint yang kompatibel dengan OpenAI, sehingga kode `openai`/Azure AI Inference SDK yang sudah ada dapat menggunakannya dengan perubahan minimal. Lihat [dokumentasi Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) untuk memulai.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Atau gunakan SDK secara langsung di Python:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime untuk GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) adalah akselerator pembelajaran mesin lintas platform untuk inferensi dan pelatihan. ONNX Runtime untuk Generative AI (GENAI) adalah alat canggih yang membantu Anda menjalankan model AI generatif secara efisien di berbagai platform.

## Apa itu ONNX Runtime?
ONNX Runtime adalah proyek sumber terbuka yang memungkinkan inferensi model pembelajaran mesin berperforma tinggi. ONNX Runtime mendukung model dalam format Open Neural Network Exchange (ONNX), yang merupakan standar untuk merepresentasikan model pembelajaran mesin. Inferensi ONNX Runtime dapat menghadirkan pengalaman pelanggan yang lebih cepat dan biaya yang lebih rendah, dengan mendukung model dari kerangka kerja deep learning seperti PyTorch dan TensorFlow/Keras, serta pustaka pembelajaran mesin klasik seperti scikit-learn, LightGBM, XGBoost, dll. ONNX Runtime kompatibel dengan berbagai perangkat keras, driver, dan sistem operasi, serta memberikan performa optimal dengan memanfaatkan akselerator perangkat keras jika tersedia, di samping optimisasi dan transformasi graf.

## Apa itu AI Generatif?
AI generatif mengacu pada sistem AI yang dapat menghasilkan konten baru, seperti teks, gambar, atau musik, berdasarkan data yang telah digunakan untuk melatihnya. Contohnya mencakup model bahasa seperti GPT-3 dan model pembuatan gambar seperti Stable Diffusion. Pustaka ONNX Runtime for GenAI menyediakan alur AI generatif untuk model ONNX, termasuk inferensi dengan ONNX Runtime, pemrosesan logits, pencarian dan pengambilan sampel, serta pengelolaan cache KV.

## ONNX Runtime untuk GENAI
ONNX Runtime untuk GENAI memperluas kemampuan ONNX Runtime untuk mendukung model AI generatif. Berikut beberapa fitur utamanya:

- **Dukungan Platform yang Luas:** Berfungsi di berbagai platform, termasuk Windows, Linux, macOS, Android, dan iOS.
- **Dukungan Model:** Mendukung banyak model AI generatif populer, seperti LLaMA, GPT-Neo, BLOOM, dan lainnya.
- **Optimisasi Performa:** Mencakup optimisasi untuk berbagai akselerator perangkat keras seperti GPU NVIDIA, GPU AMD, dan lainnya2.
- **Kemudahan Penggunaan:** Menyediakan API untuk memudahkan integrasi ke dalam aplikasi, sehingga Anda dapat menghasilkan teks, gambar, dan konten lainnya dengan kode minimal
- Pengguna dapat memanggil metode generate() tingkat tinggi, atau menjalankan setiap iterasi model dalam satu loop, menghasilkan satu token setiap kali, dan secara opsional memperbarui parameter generasi di dalam loop.
- ONNX Runtime juga mendukung pencarian greedy/beam dan pengambilan sampel TopP, TopK untuk menghasilkan urutan token, serta pemrosesan logits bawaan seperti penalti repetisi. Anda juga dapat dengan mudah menambahkan penilaian khusus.

## Memulai
Untuk mulai menggunakan ONNX Runtime untuk GENAI, Anda dapat mengikuti langkah-langkah berikut:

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

Selain metode referensi ONNX Runtime, Ollama, dan Foundry Local, kita juga dapat menyelesaikan referensi model terkuantisasi berdasarkan metode referensi model yang disediakan oleh berbagai produsen. Misalnya, kerangka kerja Apple MLX dengan Apple Metal, Qualcomm QNN dengan NPU, Intel OpenVINO dengan CPU/GPU, dan sebagainya. Anda juga dapat menemukan konten lainnya di [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Selengkapnya

Kita telah mempelajari dasar-dasar Keluarga Phi-3/3.5, tetapi untuk mempelajari lebih lanjut tentang SLM, kita memerlukan pengetahuan tambahan. Anda dapat menemukan jawabannya di Phi-3 Cookbook. Jika ingin mempelajari lebih lanjut, silakan kunjungi [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->