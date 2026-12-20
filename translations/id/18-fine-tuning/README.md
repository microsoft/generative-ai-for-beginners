[![Model Sumber Terbuka](../../../translated_images/id/18-lesson-banner.f30176815b1a5074.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/6UAwhL9Q-TQ?si=5jJd8yeQsCfJ97em)

# Menyempurnakan LLM Anda

Penggunaan model bahasa besar untuk membangun aplikasi AI generatif menghadirkan tantangan baru. Salah satu masalah utama adalah memastikan kualitas respons (akurasi dan relevansi) dalam konten yang dihasilkan model untuk permintaan pengguna tertentu. Dalam pelajaran sebelumnya, kita membahas teknik seperti rekayasa prompt dan generasi yang ditingkatkan dengan pengambilan informasi yang berupaya mengatasi masalah ini dengan _mengubah masukan prompt_ ke model yang sudah ada.

Dalam pelajaran hari ini, kita membahas teknik ketiga, yaitu **penyempurnaan**, yang berupaya mengatasi tantangan tersebut dengan _melatih ulang model itu sendiri_ menggunakan data tambahan. Mari kita bahas lebih lanjut.

## Tujuan Pembelajaran

Pelajaran ini memperkenalkan konsep penyempurnaan untuk model bahasa yang telah dilatih sebelumnya, membahas manfaat dan tantangan pendekatan ini, serta memberikan panduan tentang kapan dan bagaimana menggunakan penyempurnaan untuk meningkatkan kinerja model AI generatif Anda.

Di akhir pelajaran ini, Anda diharapkan dapat menjawab pertanyaan berikut:

- Apa itu penyempurnaan untuk model bahasa?
- Kapan dan mengapa penyempurnaan berguna?
- Bagaimana cara menyempurnakan model yang telah dilatih sebelumnya?
- Apa saja keterbatasan penyempurnaan?

Siap? Mari kita mulai.

## Panduan Bergambar

Ingin melihat gambaran umum tentang hal-hal yang akan kita bahas sebelum mulai? Lihat panduan bergambar ini yang menjelaskan perjalanan pembelajaran dalam pelajaran ini—mulai dari mempelajari konsep inti dan alasan dilakukannya penyempurnaan hingga memahami proses dan praktik terbaik untuk menjalankan tugas penyempurnaan. Topik ini menarik untuk dijelajahi, jadi jangan lupa membuka halaman [Sumber Daya](./RESOURCES.md?WT.mc_id=academic-105485-koreyst) untuk mendapatkan tautan tambahan yang mendukung perjalanan belajar mandiri Anda!

![Panduan Bergambar untuk Penyempurnaan Model Bahasa](../../../translated_images/id/18-fine-tuning-sketchnote.11b21f9ec8a70346.webp?WT.mc_id=academic-105485-koreyst)

## Apa itu penyempurnaan untuk model bahasa?

Secara definisi, model bahasa besar _telah dilatih sebelumnya_ dengan sejumlah besar teks yang berasal dari beragam sumber, termasuk internet. Seperti yang telah kita pelajari dalam pelajaran sebelumnya, kita memerlukan teknik seperti _rekayasa prompt_ dan _generasi yang ditingkatkan dengan pengambilan informasi_ untuk meningkatkan kualitas respons model terhadap pertanyaan pengguna (“prompt”).

Teknik rekayasa prompt yang populer adalah memberikan lebih banyak panduan kepada model tentang respons yang diharapkan, baik dengan memberikan _instruksi_ (panduan eksplisit) atau _memberikan beberapa contoh_ (panduan implisit). Ini disebut _pembelajaran few-shot_ tetapi memiliki dua keterbatasan:

- Batas token model dapat membatasi jumlah contoh yang dapat Anda berikan dan mengurangi efektivitasnya.
- Biaya token model dapat membuat penambahan contoh ke setiap prompt menjadi mahal dan mengurangi fleksibilitas.

Penyempurnaan adalah praktik umum dalam sistem pembelajaran mesin. Kita mengambil model yang telah dilatih sebelumnya, lalu melatihnya ulang dengan data baru untuk meningkatkan kinerjanya pada tugas tertentu. Dalam konteks model bahasa, kita dapat menyempurnakan model yang telah dilatih sebelumnya _dengan kumpulan contoh terkurasi untuk tugas atau ranah aplikasi tertentu_ untuk membuat **model khusus** yang mungkin lebih akurat dan relevan untuk tugas atau ranah tersebut. Manfaat tambahan dari penyempurnaan adalah teknik ini juga dapat mengurangi jumlah contoh yang dibutuhkan untuk pembelajaran few-shot, sehingga mengurangi penggunaan token dan biaya terkait.

## Kapan dan mengapa kita perlu menyempurnakan model?

Dalam _konteks_ ini, ketika membahas penyempurnaan, yang dimaksud adalah penyempurnaan **terawasi** yang melatih ulang model dengan cara **menambahkan data baru** yang tidak termasuk dalam set data pelatihan awal. Pendekatan ini berbeda dengan penyempurnaan tanpa pengawasan, yang melatih ulang model menggunakan data awal, tetapi dengan hyperparameter berbeda.

Hal utama yang perlu diingat adalah penyempurnaan merupakan teknik lanjutan yang membutuhkan tingkat keahlian tertentu untuk memperoleh hasil yang diinginkan. Jika dilakukan secara keliru, teknik ini mungkin tidak memberikan peningkatan yang diharapkan, bahkan dapat menurunkan kinerja model untuk ranah sasaran Anda.

Jadi, sebelum mempelajari “cara” menyempurnakan model bahasa, Anda perlu tahu “mengapa” harus memilih pendekatan ini dan “kapan” memulai proses penyempurnaan. Mulailah dengan mengajukan pertanyaan berikut kepada diri sendiri:

- **Kasus Penggunaan**: Apa _kasus penggunaan_ Anda untuk penyempurnaan? Aspek apa dari model yang telah dilatih sebelumnya yang ingin Anda tingkatkan?
- **Alternatif**: Apakah Anda sudah mencoba _teknik lain_ untuk mencapai hasil yang diinginkan? Gunakan teknik tersebut untuk membuat tolok ukur perbandingan.
  - Rekayasa prompt: Coba teknik seperti prompting few-shot dengan contoh respons terhadap prompt yang relevan. Evaluasi kualitas responsnya.
  - Generasi yang Ditingkatkan dengan Pengambilan Informasi: Coba perkaya prompt dengan hasil kueri yang diperoleh dari pencarian data Anda. Evaluasi kualitas responsnya.
- **Biaya**: Apakah Anda sudah mengidentifikasi biaya penyempurnaan?
  - Kemampuan untuk disempurnakan — apakah model yang telah dilatih sebelumnya tersedia untuk disempurnakan?
  - Upaya — untuk menyiapkan data pelatihan, mengevaluasi, dan menyempurnakan model.
  - Komputasi — untuk menjalankan tugas penyempurnaan dan menerapkan model yang telah disempurnakan
  - Data — akses ke contoh berkualitas memadai agar penyempurnaan berdampak
- **Manfaat**: Apakah Anda sudah memastikan manfaat penyempurnaan?
  - Kualitas — apakah kinerja model yang telah disempurnakan lebih baik daripada tolok ukur?
  - Biaya — apakah penyederhanaan prompt mengurangi penggunaan token?
  - Ekstensibilitas — apakah model dasar dapat digunakan kembali untuk ranah baru?

Dengan menjawab pertanyaan-pertanyaan ini, Anda seharusnya dapat menentukan apakah penyempurnaan merupakan pendekatan yang tepat untuk kasus penggunaan Anda. Idealnya, pendekatan ini layak digunakan hanya jika manfaatnya lebih besar daripada biayanya. Setelah memutuskan untuk melanjutkan, saatnya memikirkan _bagaimana_ Anda dapat menyempurnakan model yang telah dilatih sebelumnya.

Ingin mengetahui lebih banyak tentang proses pengambilan keputusan? Tonton [Menyempurnakan atau tidak menyempurnakan](https://www.youtube.com/watch?v=0Jo-z-MFxJs)

## Bagaimana cara menyempurnakan model yang telah dilatih sebelumnya?

Untuk menyempurnakan model yang telah dilatih sebelumnya, Anda memerlukan:

- model yang telah dilatih sebelumnya untuk disempurnakan
- set data untuk penyempurnaan
- lingkungan pelatihan untuk menjalankan tugas penyempurnaan
- lingkungan hosting untuk menerapkan model yang telah disempurnakan

## Penyempurnaan di Microsoft Foundry

[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) adalah tempat Anda menyempurnakan, menerapkan, dan mengelola model khusus di Azure saat ini (layanan ini menggabungkan fungsi yang sebelumnya tersedia di Azure OpenAI Studio dan Azure AI Studio). Sebelum memulai tugas, ada baiknya memahami pilihan yang disediakan Foundry serta praktik terbaik yang direkomendasikan platform ini. Di balik layar, Foundry menggunakan **LoRA (adaptasi peringkat rendah)** untuk menyempurnakan model secara efisien, sehingga pelatihan lebih cepat dan terjangkau dibandingkan melatih ulang setiap bobot.

### Langkah 1: Pilih teknik pelatihan

Foundry mendukung tiga teknik penyempurnaan. **Mulailah dengan SFT** — teknik ini mencakup rentang skenario terluas.

| Teknik | Fungsinya | Kapan digunakan |
| --- | --- | --- |
| **Penyempurnaan Terawasi (SFT)** | Melatih model dengan pasangan contoh masukan/dan keluaran agar model belajar menghasilkan respons yang Anda inginkan. | Pilihan standar untuk sebagian besar tugas: spesialisasi ranah, kinerja tugas, gaya dan nada, mengikuti instruksi, serta adaptasi bahasa. |
| **Optimisasi Preferensi Langsung (DPO)** | Belajar dari pasangan respons yang _lebih disukai dan kurang disukai_ untuk menyelaraskan keluaran dengan preferensi manusia. | Meningkatkan kualitas, keamanan, dan keselarasan respons jika Anda memiliki umpan balik komparatif. |
| **Penyempurnaan Penguatan (RFT)** | Menggunakan sinyal imbalan dari _penilai_ untuk mengoptimalkan perilaku kompleks dengan pembelajaran penguatan. | Ranah objektif yang membutuhkan banyak penalaran (matematika, kimia, fisika) dengan jawaban benar dan/salah yang jelas. Membutuhkan keahlian ML yang lebih tinggi. |

### Langkah 2: Pilih tingkat pelatihan

Foundry memungkinkan Anda memilih cara dan lokasi pelatihan:

- **Standar** — pelatihan berlangsung di wilayah sumber daya Anda dan menjamin residensi data. Gunakan opsi ini jika data harus tetap berada di wilayah tertentu.
- **Global** — lebih murah dan antrean lebih cepat dengan menggunakan kapasitas di luar wilayah Anda (data dan bobot disalin ke wilayah pelatihan). Pilihan standar yang baik jika residensi data bukan persyaratan.
- **Developer** — biaya terendah, menggunakan kapasitas yang menganggur tanpa jaminan/SLA (tugas dapat dihentikan sementara dan dilanjutkan kembali). Ideal untuk eksperimen.

### Langkah 3: Pilih model dasar

> **Kendala siklus hidup (diperiksa pada 11 Desember 2026):** Latihan `gpt-4.1-mini` SFT tidak lagi disertifikasi setelah **11 Juni 2027**. Azure memisahkan penghentian pelatihan (paling cepat **14 April 2027** bagi pelanggan yang sudah ada) dari penghentian penerapan model hasil penyempurnaan (**14 Oktober 2027**). Layanan penyempurnaan mandiri OpenAI langsung dihentikan pada **15 Desember 2026**. Pertahankan tujuan pembelajaran SFT: model yang mendukung inferensi atau penyempurnaan penguatan tidak otomatis menjadi pengganti SFT. Periksa [tinjauan siklus hidup penyedia](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) sebelum memulai tugas.

Tabel dukungan pelatihan [saat ini](https://learn.microsoft.com/azure/foundry/fine-tuning/overview?WT.mc_id=academic-105485-koreyst#supported-models) mencantumkan dukungan SFT, DPO, dan RFT untuk tiap model. Dukungan pelatihan berbeda dari dukungan untuk menyajikan hasil: tanggal penghentian model inferensi bukan jaminan ketersediaan pelatihan.

OpenAI `gpt-oss-20b` merupakan opsi migrasi SFT yang mungkin, bukan pengganti yang telah dipastikan kelayakannya. Foundry mendokumentasikan Managed Training dengan Data zone atau pelatihan Global serta **hanya penerapan serverless Global Standard**; Anda tidak perlu menyediakan GPU pelatihan. Namun, jadwal penghentian yang diperiksa tidak memastikan jangka waktu pelatihan dan penyajian model hasil penyempurnaan ini hingga **11 Juni 2027**. Tanggal penawaran `gpt-oss-120b` inferensi tidak berlaku untuk `gpt-oss-20b`.

Sebelum memigrasikan notebook, pengelola harus memastikan jangka waktu siklus hidup tersebut, sumber daya dan wilayah pelatihan yang memenuhi syarat, akses ke model yang dipilih, serta anggaran untuk pelatihan dan penyajian. Panduan [Python SFT](https://learn.microsoft.com/azure/foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) mendokumentasikan API unggah dan tugas v1 Azure. Migrasi juga memerlukan langkah penerapan eksplisit sebelum inferensi; ID model hasil penyempurnaan langsung OpenAI bukan nama penerapan Azure. Biarkan latihan yang ada tetap ditandai terblokir sampai pemeriksaan ini selesai, alih-alih diam-diam mengubah SFT menjadi RFT.

> Foundry menawarkan dua moda: **serverless** (harga berdasarkan penggunaan, tanpa kuota GPU yang perlu dikelola, serta model OpenAI dan model pilihan) dan **komputasi terkelola** (VM milik Anda melalui Azure Machine Learning untuk pilihan model terluas). Sebagian besar pengguna sebaiknya memulai dengan serverless.

### Praktik terbaik Foundry

- **Buat tolok ukur terlebih dahulu.** Ukur kinerja model dasar dengan rekayasa prompt dan RAG _sebelum_ melakukan penyempurnaan, agar Anda dapat membuktikan peningkatannya.
- **Mulai dari skala kecil, lalu tingkatkan.** Mulailah dengan 50–100 contoh berkualitas tinggi untuk memvalidasi pendekatan, lalu tingkatkan menjadi lebih dari 500 untuk penggunaan produksi. Kualitas lebih penting daripada kuantitas—singkirkan contoh berkualitas rendah.
- **Format data dengan benar.** File pelatihan dan validasi harus berformat JSONL, UTF-8 **dengan BOM**, dan berukuran di bawah 512 MB, serta menggunakan format pesan chat-completions. Selalu sertakan file validasi agar Anda dapat memantau overfitting.
- **Pertahankan prompt sistem pelatihan saat inferensi.** Gunakan pesan sistem yang sama saat memanggil model seperti yang digunakan selama pelatihan.
- **Evaluasi checkpoint—jangan menerapkan checkpoint terakhir begitu saja.** Foundry menyimpan tiga epoch terakhir sebagai checkpoint yang dapat diterapkan; pilih checkpoint yang paling mampu melakukan generalisasi dengan memantau `train_loss` / `valid_loss` dan akurasi token.
- **Ukur biaya token sekaligus kualitas** saat membandingkan model yang telah disempurnakan dengan tolok ukur.
- **Lakukan iterasi dengan penyempurnaan berkelanjutan.** Anda dapat menyempurnakan model yang telah disempurnakan menggunakan data baru (didukung untuk model OpenAI).
- **Perhatikan biaya hosting.** Model khusus yang diterapkan dikenai biaya per jam, dan penerapan yang tidak aktif akan dihapus setelah 15 hari—hapus yang tidak Anda perlukan.

Ikuti panduan menyeluruh dari awal hingga akhir di [Menyesuaikan model dengan penyempurnaan](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst)dan lihat panduan untuk [DPO](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-direct-preference-optimization?WT.mc_id=academic-105485-koreyst) dan [RFT](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/reinforcement-fine-tuning?WT.mc_id=academic-105485-koreyst) saat Anda siap mencoba teknik lainnya.

## Penyempurnaan dalam Praktik

Sumber daya berikut menjelaskan alur kerja penyempurnaan dengan set data terkurasi. Sebelum memulai tugas berbayar, periksa model dan layanan hosting dalam setiap tutorial berdasarkan tinjauan siklus hidup di atas. Anda memerlukan akun di penyedia terkait serta akses ke model dan set data yang relevan.

| Penyedia     | Tutorial                                                                                                                                                                       | Deskripsi                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| OpenAI       | [Cara menyempurnakan model chat](https://github.com/openai/openai-cookbook/blob/main/examples/How_to_finetune_chat_models.ipynb?WT.mc_id=academic-105485-koreyst)                | Pelajari cara menyempurnakan model chat OpenAI terbaru untuk ranah tertentu, seperti (“asisten resep”) dengan menyiapkan data pelatihan, menjalankan tugas penyempurnaan, dan menggunakan model hasil penyempurnaan untuk inferensi.                                                                                                                                                                                                                                              |
| Microsoft Foundry | [Menyesuaikan model dengan penyempurnaan](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | Pelajari cara menyempurnakan model yang saat ini didukung, seperti `gpt-4.1-mini` **di Azure** dengan Microsoft Foundry: siapkan dan unggah data pelatihan serta validasi, jalankan tugas penyempurnaan, lalu terapkan dan gunakan model baru.                                                                                                                                                                                                                                                                 |
| Hugging Face | [Penyetelan Halus LLM dengan Hugging Face](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst)                                               | Tulisan blog ini memandu Anda menyetel halus sebuah _LLM terbuka_ (contoh: `CodeLlama 7B`) menggunakan [transformers](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) dan pustaka [Transformer Reinforcement Learning (TRL)](https://huggingface.co/docs/trl/index?WT.mc_id=academic-105485-koreyst) dengan [dataset terbuka](https://huggingface.co/docs/datasets/index?WT.mc_id=academic-105485-koreyst) di Hugging Face. |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🤗 AutoTrain | [Penyetelan Halus LLM dengan AutoTrain](https://github.com/huggingface/autotrain-advanced/?WT.mc_id=academic-105485-koreyst)                                                         | AutoTrain (atau AutoTrain Advanced) adalah pustaka Python yang dikembangkan oleh Hugging Face dan memungkinkan penyetelan halus untuk berbagai tugas, termasuk penyetelan halus LLM. AutoTrain adalah solusi tanpa kode, dan penyetelan halus dapat dilakukan di cloud Anda sendiri, di Hugging Face Spaces, atau secara lokal. AutoTrain mendukung GUI berbasis web, CLI, serta pelatihan melalui berkas konfigurasi yaml.                                                                               |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🦥 Unsloth | [Penyetelan Halus LLM dengan Unsloth](https://github.com/unslothai/unsloth?WT.mc_id=academic-105485-koreyst)                                                         | Unsloth adalah kerangka kerja sumber terbuka yang mendukung penyetelan halus LLM dan pembelajaran penguatan (RL). Unsloth menyederhanakan pelatihan, evaluasi, dan penerapan secara lokal dengan [notebook](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). Unsloth juga mendukung text-to-speech (TTS), BERT, dan model multimodal. Untuk memulai, baca [Panduan Penyetelan Halus LLM](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide).                                                                          |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
## Tugas

Pilih salah satu tutorial di atas dan ikuti langkah-langkahnya. _Kami mungkin membuat ulang versi tutorial ini dalam Jupyter Notebooks di repo ini hanya sebagai referensi. Silakan gunakan sumber asli secara langsung untuk mendapatkan versi terbaru_.

## Kerja Bagus! Lanjutkan Pembelajaran Anda.

Setelah menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan Anda tentang AI Generatif!

Selamat!! Anda telah menyelesaikan pelajaran terakhir dari seri v2 untuk kursus ini! Jangan berhenti belajar dan berkarya. \*\*Lihat [SUMBER DAYA](RESOURCES.md?WT.mc_id=academic-105485-koreyst) untuk daftar saran tambahan khusus untuk topik ini.

Seri pelajaran v1 kami juga telah diperbarui dengan lebih banyak tugas dan konsep. Jadi, luangkan waktu sejenak untuk menyegarkan pengetahuan Anda—dan silakan [bagikan pertanyaan dan masukan Anda](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst) untuk membantu kami menyempurnakan pelajaran ini bagi komunitas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->