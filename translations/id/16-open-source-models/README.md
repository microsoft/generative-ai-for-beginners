[![Model Sumber Terbuka](../../../translated_images/id/16-lesson-banner.6b56555e8404fda1.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/CuICgfuHFSg?si=x8SpFRUsIxM9dohN)

## Pendahuluan

Dunia LLM sumber terbuka sangat menarik dan terus berkembang. Pelajaran ini bertujuan memberikan pembahasan mendalam tentang model sumber terbuka. Jika Anda mencari informasi tentang perbandingan model proprietari dengan model sumber terbuka, buka pelajaran ["Menjelajahi dan Membandingkan Berbagai LLM"](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst). Pelajaran ini juga membahas penyempurnaan, tetapi penjelasan yang lebih mendetail dapat ditemukan dalam pelajaran ["Menyempurnakan LLM"](../18-fine-tuning/README.md?WT.mc_id=academic-105485-koreyst).

## Tujuan pembelajaran

- Memahami Model sumber terbuka
- Memahami manfaat menggunakan Model sumber terbuka
- Menjelajahi model terbuka yang tersedia di Hugging Face dan katalog model Microsoft Foundry

## Apa Itu Model Sumber Terbuka?

Perangkat lunak sumber terbuka telah memainkan peran penting dalam perkembangan teknologi di berbagai bidang. Open Source Initiative (OSI) telah menetapkan [10 kriteria untuk perangkat lunak](https://web.archive.org/web/20241126001143/https://opensource.org/osd?WT.mc_id=academic-105485-koreyst) agar dapat diklasifikasikan sebagai sumber terbuka. Kode sumber harus dibagikan secara terbuka di bawah lisensi yang disetujui oleh OSI.

Meskipun pengembangan LLM memiliki beberapa kesamaan dengan pengembangan perangkat lunak, prosesnya tidak sepenuhnya sama. Hal ini memicu banyak diskusi di komunitas mengenai definisi sumber terbuka dalam konteks LLM. Agar sebuah model sesuai dengan definisi tradisional sumber terbuka, informasi berikut harus tersedia untuk umum:

- Kumpulan data yang digunakan untuk melatih model.
- Bobot model lengkap sebagai bagian dari pelatihan.
- Kode evaluasi.
- Kode penyempurnaan.
- Bobot model lengkap dan metrik pelatihan.

Saat ini hanya ada beberapa model yang memenuhi kriteria ini. Model [OLMo yang dibuat oleh Allen Institute for Artificial Intelligence (AllenAI)](https://huggingface.co/allenai/OLMo-7B?WT.mc_id=academic-105485-koreyst) adalah salah satu model yang sesuai dengan kategori ini.

Dalam pelajaran ini, selanjutnya kita akan menyebut model-model tersebut sebagai "model terbuka", karena saat artikel ini ditulis, model-model itu mungkin belum memenuhi kriteria di atas.

## Manfaat Model Terbuka

**Sangat Dapat Disesuaikan** - Karena model terbuka dirilis dengan informasi pelatihan yang terperinci, peneliti dan pengembang dapat memodifikasi bagian dalam model. Hal ini memungkinkan pembuatan model yang sangat terspesialisasi dan disempurnakan untuk tugas atau bidang studi tertentu. Contohnya mencakup pembuatan kode, operasi matematika, dan biologi.

**Biaya** - Biaya per token untuk menggunakan dan menerapkan model-model ini lebih rendah daripada model proprietari. Saat membangun aplikasi AI Generatif, sebaiknya pertimbangkan kinerja dibandingkan harga ketika menggunakan model-model ini untuk kasus penggunaan Anda.

![Biaya Model](../../../translated_images/id/model-price.3f5a3e4d32ae00b4.webp?WT.mc_id=academic-105485-koreyst)
Sumber: Artificial Analysis

**Fleksibilitas** - Menggunakan model terbuka memberi Anda fleksibilitas untuk menggunakan model yang berbeda atau menggabungkannya. Salah satu contohnya adalah [HuggingChat Assistants ](https://huggingface.co/chat?WT.mc_id=academic-105485-koreyst) yang memungkinkan pengguna memilih model yang digunakan langsung dari antarmuka pengguna:

![Pilih Model](../../../translated_images/id/choose-model.f095d15bbac92214.webp?WT.mc_id=academic-105485-koreyst)

## Menjelajahi Berbagai Model Terbuka

### Llama 2

[LLama2](https://huggingface.co/meta-llama?WT.mc_id=academic-105485-koreyst), yang dikembangkan oleh Meta, adalah model terbuka yang dioptimalkan untuk aplikasi berbasis obrolan. Hal ini berkat metode penyempurnaannya, yang mencakup banyak dialog dan umpan balik manusia. Dengan metode ini, model menghasilkan lebih banyak keluaran yang selaras dengan ekspektasi manusia sehingga memberikan pengalaman pengguna yang lebih baik.

Beberapa contoh versi Llama yang telah disempurnakan mencakup [Japanese Llama](https://huggingface.co/elyza/ELYZA-japanese-Llama-2-7b?WT.mc_id=academic-105485-koreyst), yang dikhususkan untuk bahasa Jepang, dan [Llama Pro](https://huggingface.co/TencentARC/LLaMA-Pro-8B?WT.mc_id=academic-105485-koreyst), yang merupakan versi model dasar yang telah ditingkatkan.

### Mistral

[Mistral](https://huggingface.co/mistralai?WT.mc_id=academic-105485-koreyst) adalah model terbuka yang sangat berfokus pada kinerja tinggi dan efisiensi. Model ini menggunakan pendekatan Mixture-of-Experts yang menggabungkan sejumlah model ahli khusus ke dalam satu sistem. Bergantung pada masukan, model tertentu akan dipilih untuk digunakan. Hal ini membuat komputasi lebih efektif karena setiap model hanya menangani masukan yang sesuai dengan keahliannya.

Beberapa contoh versi Mistral yang telah disempurnakan mencakup [BioMistral](https://huggingface.co/BioMistral/BioMistral-7B?text=Mon+nom+est+Thomas+et+mon+principal?WT.mc_id=academic-105485-koreyst), yang berfokus pada bidang medis, dan [OpenMath Mistral](https://huggingface.co/nvidia/OpenMath-Mistral-7B-v0.1-hf?WT.mc_id=academic-105485-koreyst), yang melakukan komputasi matematika.

### Falcon

[Falcon](https://huggingface.co/tiiuae?WT.mc_id=academic-105485-koreyst) adalah LLM yang dibuat oleh Technology Innovation Institute (**TII**). Falcon-40B dilatih dengan 40 miliar parameter dan terbukti memiliki kinerja lebih baik daripada GPT-3 dengan anggaran komputasi yang lebih rendah. Hal ini berkat penggunaan algoritma FlashAttention dan perhatian multi-kueri, yang mengurangi kebutuhan memori saat inferensi. Dengan waktu inferensi yang lebih singkat ini, Falcon-40B cocok untuk aplikasi obrolan.

Beberapa contoh versi Falcon yang telah disempurnakan adalah [OpenAssistant](https://huggingface.co/OpenAssistant/falcon-40b-sft-top1-560?WT.mc_id=academic-105485-koreyst), asisten yang dibuat berdasarkan model terbuka, dan [GPT4ALL](https://huggingface.co/nomic-ai/gpt4all-falcon?WT.mc_id=academic-105485-koreyst), yang memberikan kinerja lebih tinggi daripada model dasarnya.

## Cara Memilih

Tidak ada satu jawaban yang tepat untuk memilih model terbuka. Salah satu cara yang baik untuk memulai adalah menggunakan fitur filter berdasarkan tugas di katalog model Microsoft Foundry. Fitur ini akan membantu Anda memahami jenis tugas yang telah digunakan untuk melatih model. Hugging Face juga mengelola Papan Peringkat LLM yang menampilkan model dengan kinerja terbaik berdasarkan metrik tertentu.

Untuk membandingkan berbagai jenis LLM, [Artificial Analysis](https://artificialanalysis.ai/?WT.mc_id=academic-105485-koreyst) juga merupakan sumber yang sangat berguna:

![Kualitas Model](../../../translated_images/id/model-quality.aaae1c22e00f7ee1.webp?WT.mc_id=academic-105485-koreyst)
Sumber: Artificial Analysis

Jika mengerjakan kasus penggunaan tertentu, mencari versi model yang telah disempurnakan dan berfokus pada bidang yang sama bisa efektif. Mencoba beberapa model terbuka untuk melihat kinerjanya berdasarkan ekspektasi Anda dan pengguna Anda juga merupakan praktik yang baik.

## Langkah Berikutnya

Hal terbaik dari model terbuka adalah Anda dapat mulai menggunakannya dengan cukup cepat. Lihat [katalog model Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst), yang menampilkan koleksi Hugging Face khusus berisi model-model yang telah kita bahas di sini.

## Pembelajaran tidak berhenti di sini, lanjutkan perjalanan Anda

Setelah menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan Anda tentang AI Generatif.!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->