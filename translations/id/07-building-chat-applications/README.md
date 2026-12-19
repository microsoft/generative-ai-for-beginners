# Membangun Aplikasi Obrolan dengan Dukungan AI Generatif

[![Membangun Aplikasi Obrolan dengan Dukungan AI Generatif](../../../translated_images/id/07-lesson-banner.a279b937f2843833.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/R9V0ZY1BEQo?si=IHuU-fS9YWT8s4sA)

> _(Klik gambar di atas untuk menonton video pelajaran ini)_

Setelah melihat cara membangun aplikasi pembuat teks, mari kita bahas aplikasi obrolan.

Aplikasi obrolan telah menjadi bagian dari kehidupan sehari-hari kita, menawarkan lebih dari sekadar sarana percakapan santai. Aplikasi ini merupakan bagian integral dari layanan pelanggan, dukungan teknis, dan bahkan sistem konsultasi canggih. Mungkin belum lama ini Anda pernah mendapatkan bantuan dari aplikasi obrolan. Seiring dengan semakin banyaknya teknologi canggih seperti AI generatif yang diintegrasikan ke dalam platform ini, kompleksitasnya pun meningkat, begitu pula tantangannya.

Beberapa pertanyaan yang perlu kita jawab adalah:

- **Membangun aplikasi**. Bagaimana cara membangun dan mengintegrasikan aplikasi bertenaga AI ini secara efisien dan lancar untuk kasus penggunaan tertentu?
- **Pemantauan**. Setelah diterapkan, bagaimana kita dapat memantau dan memastikan aplikasi beroperasi dengan kualitas terbaik, baik dari segi fungsionalitas maupun kepatuhan terhadap [enam prinsip AI yang bertanggung jawab](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst)?

Seiring kita melangkah lebih jauh ke era yang ditandai oleh otomatisasi dan interaksi manusia-mesin yang lancar, memahami bagaimana AI generatif mengubah cakupan, kedalaman, dan kemampuan adaptasi aplikasi obrolan menjadi hal yang penting. Pelajaran ini akan mengkaji aspek arsitektur yang mendukung sistem rumit ini, mendalami metodologi untuk menyempurnakannya bagi tugas khusus domain, serta mengevaluasi metrik dan pertimbangan yang relevan untuk memastikan penerapan AI yang bertanggung jawab.

## Pengantar

Pelajaran ini mencakup:

- Teknik untuk membangun dan mengintegrasikan aplikasi obrolan secara efisien.
- Cara menerapkan penyesuaian dan penyempurnaan pada aplikasi.
- Strategi dan pertimbangan untuk memantau aplikasi obrolan secara efektif.

## Tujuan Pembelajaran

Di akhir pelajaran ini, Anda akan mampu:

- Menjelaskan pertimbangan untuk membangun dan mengintegrasikan aplikasi obrolan ke dalam sistem yang sudah ada.
- Menyesuaikan aplikasi obrolan untuk kasus penggunaan tertentu.
- Mengidentifikasi metrik utama dan pertimbangan untuk memantau dan mempertahankan kualitas aplikasi obrolan bertenaga AI secara efektif.
- Memastikan aplikasi obrolan memanfaatkan AI secara bertanggung jawab.

## Mengintegrasikan AI Generatif ke dalam Aplikasi Obrolan

Meningkatkan aplikasi obrolan melalui AI generatif bukan hanya berfokus pada membuatnya lebih cerdas; tetapi juga mengoptimalkan arsitektur, kinerja, dan antarmuka penggunanya untuk menghadirkan pengalaman pengguna yang berkualitas. Hal ini mencakup pengkajian fondasi arsitektur, integrasi API, dan pertimbangan antarmuka pengguna. Bagian ini bertujuan memberi Anda panduan menyeluruh untuk menavigasi berbagai aspek rumit ini, baik saat mengintegrasikannya ke dalam sistem yang sudah ada maupun membangunnya sebagai platform mandiri.

Di akhir bagian ini, Anda akan memiliki keahlian yang diperlukan untuk membangun dan mengintegrasikan aplikasi obrolan secara efisien.

### Chatbot atau aplikasi obrolan?

Sebelum mulai membangun aplikasi obrolan, mari kita bandingkan “chatbot” dengan “aplikasi obrolan bertenaga AI”, yang memiliki peran dan fungsi berbeda. Tujuan utama chatbot adalah mengotomatiskan tugas percakapan tertentu, seperti menjawab pertanyaan umum atau melacak paket. Chatbot biasanya dikendalikan oleh logika berbasis aturan atau algoritme AI yang kompleks. Sebaliknya, aplikasi obrolan bertenaga AI adalah lingkungan yang jauh lebih luas, dirancang untuk memfasilitasi berbagai bentuk komunikasi digital, seperti obrolan teks, suara, dan video antarpengguna. Ciri khasnya adalah integrasi model AI generatif yang menyimulasikan percakapan bernuansa seperti percakapan manusia, dengan menghasilkan respons berdasarkan beragam masukan dan petunjuk kontekstual. Aplikasi obrolan yang didukung AI generatif dapat terlibat dalam diskusi domain terbuka, menyesuaikan diri dengan konteks percakapan yang terus berubah, dan bahkan menghasilkan dialog yang kreatif atau kompleks.

Tabel di bawah ini menguraikan perbedaan dan persamaan utama untuk membantu kita memahami peran unik keduanya dalam komunikasi digital.

| Chatbot                               | Aplikasi Obrolan Bertenaga AI Generatif |
| ------------------------------------- | -------------------------------------- |
| Berfokus pada tugas dan berbasis aturan           | Peka terhadap konteks                          |
| Sering diintegrasikan ke dalam sistem yang lebih besar  | Dapat menampung satu atau beberapa chatbot      |
| Terbatas pada fungsi yang telah diprogram       | Menggunakan model AI generatif      |
| Interaksi khusus dan terstruktur | Mampu melakukan diskusi domain terbuka     |

### Memanfaatkan fungsionalitas bawaan melalui SDK dan API

Saat membangun aplikasi obrolan, langkah awal yang baik adalah menilai apa yang sudah tersedia. Menggunakan SDK dan API untuk membangun aplikasi obrolan merupakan strategi yang menguntungkan karena berbagai alasan. Dengan mengintegrasikan SDK dan API yang terdokumentasi dengan baik, Anda menempatkan aplikasi secara strategis untuk meraih keberhasilan jangka panjang, sekaligus mengatasi masalah skalabilitas dan pemeliharaan.

- **Mempercepat proses pengembangan dan mengurangi beban kerja**: Dengan mengandalkan fungsionalitas bawaan alih-alih proses mahal untuk membangunnya sendiri, Anda dapat berfokus pada aspek lain dari aplikasi yang mungkin lebih penting bagi Anda, seperti logika bisnis.
- **Kinerja lebih baik**: Saat membangun fungsionalitas dari awal, pada akhirnya Anda akan bertanya kepada diri sendiri, “Bagaimana skalanya? Apakah aplikasi ini mampu menangani lonjakan pengguna secara tiba-tiba?” SDK dan API yang terpelihara dengan baik sering kali memiliki solusi bawaan untuk masalah ini.
- **Pemeliharaan lebih mudah**: Pembaruan dan peningkatan lebih mudah dikelola karena sebagian besar API dan SDK hanya memerlukan pembaruan pustaka saat versi yang lebih baru dirilis.
- **Akses ke teknologi mutakhir**: Dengan memanfaatkan model yang telah disempurnakan dan dilatih menggunakan kumpulan data yang luas, aplikasi Anda akan memiliki kemampuan bahasa alami.

Untuk mengakses fungsionalitas SDK atau API, biasanya Anda perlu memperoleh izin untuk menggunakan layanan yang disediakan, sering kali melalui kunci unik atau token autentikasi. Kita akan menggunakan OpenAI Python Library untuk melihat contohnya. Anda juga dapat mencobanya sendiri melalui [notebook OpenAI](./python/oai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) atau [notebook Azure OpenAI Services](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreys) untuk pelajaran ini.

```python
import os
from openai import OpenAI

API_KEY = os.getenv("OPENAI_API_KEY","")

client = OpenAI(
    api_key=API_KEY
    )

response = client.responses.create(model="gpt-6-luna", input="Suggest two titles for an instructional lesson on chat applications for generative AI.", store=False)
print(response.output_text)
```

Contoh di atas menggunakan model GPT-5 mini dengan Responses API untuk menyelesaikan prompt, tetapi perhatikan bahwa kunci API diatur sebelumnya. Anda akan menerima kesalahan jika tidak mengatur kuncinya.

## Pengalaman Pengguna (UX)

Prinsip UX umum berlaku untuk aplikasi obrolan, tetapi berikut beberapa pertimbangan tambahan yang menjadi sangat penting karena adanya komponen pembelajaran mesin.

- **Mekanisme untuk menangani ambiguitas**: Model AI generatif sesekali menghasilkan jawaban yang ambigu. Fitur yang memungkinkan pengguna meminta klarifikasi dapat membantu jika mereka mengalami masalah ini.
- **Retensi konteks**: Model AI generatif canggih mampu mengingat konteks dalam percakapan, yang dapat menjadi aset penting bagi pengalaman pengguna. Memberi pengguna kemampuan untuk mengendalikan dan mengelola konteks akan meningkatkan pengalaman pengguna, tetapi juga menimbulkan risiko tersimpannya informasi sensitif pengguna. Pertimbangan mengenai lamanya informasi ini disimpan, misalnya dengan menerapkan kebijakan retensi, dapat menyeimbangkan kebutuhan akan konteks dengan privasi.
- **Personalisasi**: Dengan kemampuan untuk belajar dan beradaptasi, model AI menawarkan pengalaman yang dipersonalisasi bagi pengguna. Menyesuaikan pengalaman pengguna melalui fitur seperti profil pengguna tidak hanya membuat pengguna merasa dipahami, tetapi juga membantu mereka menemukan jawaban tertentu sehingga interaksi menjadi lebih efisien dan memuaskan.

Salah satu contoh personalisasi adalah pengaturan “Instruksi khusus” di ChatGPT milik OpenAI. Fitur ini memungkinkan Anda memberikan informasi tentang diri Anda yang mungkin menjadi konteks penting bagi prompt. Berikut contoh instruksi khusus.

![Pengaturan Instruksi Khusus di ChatGPT](../../../translated_images/id/custom-instructions.b96f59aa69356fcf.webp?WT.mc_id=academic-105485-koreyst)

“Profil” ini meminta ChatGPT membuat rencana pelajaran tentang linked list. Perhatikan bahwa ChatGPT mempertimbangkan kemungkinan pengguna menginginkan rencana pelajaran yang lebih mendalam berdasarkan pengalamannya.

![Prompt di ChatGPT untuk rencana pelajaran tentang linked list](../../../translated_images/id/lesson-plan-prompt.cc47c488cf1343df.webp?WT.mc_id=academic-105485-koreyst)

### Kerangka Pesan Sistem Microsoft untuk Model Bahasa Besar

[Microsoft telah memberikan panduan](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/system-message#define-the-models-output-format?WT.mc_id=academic-105485-koreyst) untuk menulis pesan sistem yang efektif saat membuat respons dari LLM, yang dibagi menjadi 4 bagian:

1. Menentukan untuk siapa model ditujukan, serta kemampuan dan keterbatasannya.
2. Menentukan format keluaran model.
3. Memberikan contoh spesifik yang menunjukkan perilaku model yang diharapkan.
4. Memberikan batasan perilaku tambahan.

### Aksesibilitas

Baik pengguna memiliki gangguan penglihatan, pendengaran, motorik, maupun kognitif, aplikasi obrolan yang dirancang dengan baik seharusnya dapat digunakan oleh semua orang. Daftar berikut menguraikan fitur khusus yang ditujukan untuk meningkatkan aksesibilitas bagi pengguna dengan berbagai gangguan.

- **Fitur untuk Gangguan Penglihatan**: Tema kontras tinggi dan teks yang dapat diubah ukurannya, kompatibilitas dengan pembaca layar.
- **Fitur untuk Gangguan Pendengaran**: Fungsi teks-ke-ucapan dan ucapan-ke-teks, serta petunjuk visual untuk notifikasi audio.
- **Fitur untuk Gangguan Motorik**: Dukungan navigasi keyboard, perintah suara.
- **Fitur untuk Gangguan Kognitif**: Pilihan bahasa yang disederhanakan.

## Penyesuaian dan Penyempurnaan Model Bahasa Khusus Domain

Bayangkan aplikasi obrolan yang memahami istilah khusus perusahaan Anda dan mengantisipasi pertanyaan tertentu yang umum diajukan oleh basis penggunanya. Ada beberapa pendekatan yang patut disebutkan:

- **Memanfaatkan model DSL**. DSL adalah singkatan dari bahasa khusus domain. Anda dapat memanfaatkan model DSL yang dilatih untuk domain tertentu agar memahami konsep dan skenario di dalamnya.
- **Menerapkan penyempurnaan**. Penyempurnaan adalah proses melatih model Anda lebih lanjut dengan data tertentu.

## Penyesuaian: Menggunakan DSL

Memanfaatkan model bahasa khusus domain (Model DSL) dapat meningkatkan keterlibatan pengguna dengan menyediakan interaksi khusus yang relevan dengan konteks. Model ini dilatih atau disempurnakan untuk memahami dan menghasilkan teks yang terkait dengan bidang, industri, atau subjek tertentu. Pilihan untuk menggunakan model DSL beragam, mulai dari melatihnya dari awal hingga menggunakan model yang sudah tersedia melalui SDK dan API. Pilihan lainnya adalah penyempurnaan, yaitu menggunakan model pralatih yang sudah ada lalu menyesuaikannya untuk domain tertentu.

## Penyesuaian: Menerapkan penyempurnaan

Penyempurnaan sering kali dipertimbangkan ketika model pralatih tidak memadai untuk domain khusus atau tugas tertentu.

Misalnya, pertanyaan medis bersifat kompleks dan membutuhkan banyak konteks. Saat tenaga medis mendiagnosis pasien, diagnosis tersebut didasarkan pada berbagai faktor seperti gaya hidup atau kondisi yang telah ada sebelumnya, dan bahkan mungkin merujuk pada jurnal medis terbaru untuk memvalidasi diagnosisnya. Dalam situasi bernuansa seperti ini, aplikasi obrolan AI serbaguna tidak dapat menjadi sumber yang andal.

### Skenario: aplikasi medis

Bayangkan aplikasi obrolan yang dirancang untuk membantu tenaga medis dengan menyediakan referensi cepat mengenai panduan pengobatan, interaksi obat, atau temuan penelitian terbaru.

Model serbaguna mungkin cukup untuk menjawab pertanyaan medis dasar atau memberikan saran umum, tetapi mungkin kesulitan dalam hal berikut:

- **Kasus yang sangat spesifik atau kompleks**. Misalnya, seorang ahli saraf mungkin bertanya kepada aplikasi, “Apa praktik terbaik saat ini untuk menangani epilepsi resistan obat pada pasien anak?”
- **Tidak memiliki perkembangan terbaru**. Model serbaguna mungkin kesulitan memberikan jawaban terkini yang mencakup perkembangan terbaru di bidang neurologi dan farmakologi.

Dalam situasi seperti ini, menyempurnakan model dengan kumpulan data medis khusus dapat meningkatkan secara signifikan kemampuannya untuk menangani pertanyaan medis rumit tersebut dengan lebih akurat dan andal. Hal ini memerlukan akses ke kumpulan data yang besar dan relevan, yang mewakili tantangan dan pertanyaan khusus domain yang perlu ditangani.

## Pertimbangan untuk Pengalaman Obrolan Berkualitas Tinggi yang Didukung AI

Bagian ini menguraikan kriteria aplikasi obrolan “berkualitas tinggi”, yang mencakup pengumpulan metrik yang dapat ditindaklanjuti dan kepatuhan terhadap kerangka kerja yang memanfaatkan teknologi AI secara bertanggung jawab.

### Metrik Utama

Untuk mempertahankan kinerja aplikasi yang berkualitas tinggi, penting untuk melacak metrik dan pertimbangan utama. Pengukuran ini tidak hanya memastikan fungsionalitas aplikasi, tetapi juga menilai kualitas model AI dan pengalaman pengguna. Berikut daftar metrik dasar, AI, dan pengalaman pengguna yang perlu dipertimbangkan.

| Metrik                        | Definisi                                                                                                             | Pertimbangan bagi Pengembang Obrolan                                         |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Waktu Aktif**                    | Mengukur lamanya aplikasi beroperasi dan dapat diakses oleh pengguna.                                              | Bagaimana Anda akan meminimalkan waktu henti?                                           |
| **Waktu Respons**             | Waktu yang dibutuhkan aplikasi untuk menjawab pertanyaan pengguna.                                                          | Bagaimana Anda dapat mengoptimalkan pemrosesan kueri untuk meningkatkan waktu respons?           |
| **Presisi**                 | Rasio prediksi positif benar terhadap jumlah total prediksi positif                                     | Bagaimana Anda akan memvalidasi presisi model?                        |
| **Recall (Sensitivitas)**      | Rasio prediksi positif benar terhadap jumlah positif yang sebenarnya                                               | Bagaimana Anda akan mengukur dan meningkatkan recall?                                  |
| **Skor F1**                  | Rata-rata harmonis antara presisi dan recall, yang menyeimbangkan kompromi antara keduanya.                                   | Berapa target Skor F1 Anda? Bagaimana Anda akan menyeimbangkan presisi dan recall?  |
| **Perpleksitas**                | Mengukur seberapa baik distribusi probabilitas yang diprediksi model sesuai dengan distribusi data yang sebenarnya. | Bagaimana Anda akan meminimalkan perpleksitas?                                         |
| **Metrik Kepuasan Pengguna** | Mengukur persepsi pengguna terhadap aplikasi. Biasanya dikumpulkan melalui survei.                                     | Seberapa sering Anda akan mengumpulkan umpan balik pengguna? Bagaimana Anda akan menyesuaikan diri berdasarkan umpan balik tersebut? |
| **Tingkat Kesalahan**                | Tingkat kesalahan yang dibuat model dalam memahami atau menghasilkan keluaran.                                                 | Strategi apa yang Anda siapkan untuk mengurangi tingkat kesalahan?               |
| **Siklus Pelatihan Ulang**         | Frekuensi pembaruan model untuk menyertakan data dan wawasan baru.                                    | Seberapa sering Anda akan melatih ulang model? Apa yang memicu siklus pelatihan ulang?   |
| **Deteksi Anomali**         | Alat dan teknik untuk mengidentifikasi pola tidak biasa yang tidak sesuai dengan perilaku yang diharapkan.                        | Bagaimana Anda akan menanggapi anomali?                                        |

### Menerapkan Praktik AI yang Bertanggung Jawab dalam Aplikasi Obrolan

Pendekatan Microsoft terhadap AI yang Bertanggung Jawab telah menetapkan enam prinsip yang seharusnya memandu pengembangan dan penggunaan AI. Berikut prinsip-prinsip tersebut, definisinya, serta hal-hal yang perlu dipertimbangkan oleh pengembang obrolan dan alasan pentingnya.

| Prinsip             | Definisi Microsoft                                | Pertimbangan bagi Pengembang Obrolan                                      | Alasan Pentingnya                                                                     |
| ---------------------- | ----------------------------------------------------- | ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Keadilan               | Sistem AI harus memperlakukan semua orang dengan adil.            | Pastikan aplikasi obrolan tidak mendiskriminasi berdasarkan data pengguna.  | Membangun kepercayaan dan inklusivitas di antara pengguna serta menghindari konsekuensi hukum.                |
| Keandalan dan Keamanan | Sistem AI harus bekerja dengan andal dan aman.        | Terapkan pengujian dan mekanisme pengamanan untuk meminimalkan kesalahan dan risiko.         | Memastikan kepuasan pengguna dan mencegah potensi bahaya.                                 |
| Privasi dan Keamanan   | Sistem AI harus aman dan menghormati privasi.      | Terapkan enkripsi yang kuat dan langkah-langkah perlindungan data.              | Untuk melindungi data sensitif pengguna dan mematuhi undang-undang privasi.                         |
| Inklusivitas          | Sistem AI harus memberdayakan semua orang dan melibatkan mereka. | Desain UI/UX yang mudah diakses dan digunakan oleh beragam kalangan. | Memastikan lebih banyak orang dapat menggunakan aplikasi secara efektif.                   |
| Transparansi           | Sistem AI harus mudah dipahami.                  | Sediakan dokumentasi dan penjelasan yang jelas untuk respons AI.            | Pengguna cenderung lebih memercayai sistem jika mereka dapat memahami cara keputusan dibuat. |
| Akuntabilitas         | Manusia harus bertanggung jawab atas sistem AI.          | Tetapkan proses yang jelas untuk mengaudit dan menyempurnakan keputusan AI.     | Memungkinkan penyempurnaan berkelanjutan dan tindakan korektif jika terjadi kesalahan.               |

## Tugas

Lihat [tugas](../../../07-building-chat-applications/python?WT.mc_id=academic-105485-koreyst). Anda akan mengikuti serangkaian latihan, mulai dari menjalankan prompt obrolan pertama hingga mengklasifikasikan dan merangkum teks, dan banyak lagi. Perhatikan bahwa tugas tersedia dalam berbagai bahasa pemrograman!

## Kerja Bagus! Lanjutkan Perjalanan

Setelah menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan AI Generatif Anda!

Buka Pelajaran 8 untuk melihat cara mulai [membangun aplikasi pencarian](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->