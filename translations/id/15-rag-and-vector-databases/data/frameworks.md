# Kerangka Kerja Jaringan Saraf

Seperti yang telah kita pelajari, agar dapat melatih jaringan saraf secara efisien, kita perlu melakukan dua hal:

* Melakukan operasi pada tensor, misalnya mengalikan, menjumlahkan, dan menghitung fungsi seperti sigmoid atau softmax
* Menghitung gradien dari semua ekspresi, untuk melakukan optimisasi penurunan gradien



Meskipun `numpy` pustaka dapat melakukan bagian pertama, kita memerlukan mekanisme untuk menghitung gradien. Dalam kerangka kerja yang kita kembangkan pada bagian sebelumnya, kita harus memprogram semua fungsi turunan secara manual di dalam metode `backward` yang melakukan propagasi balik. Idealnya, sebuah kerangka kerja seharusnya memberi kita kesempatan untuk menghitung gradien dari *ekspresi apa pun* yang dapat kita definisikan.

Hal penting lainnya adalah kemampuan melakukan komputasi di GPU, atau unit komputasi khusus lainnya seperti TPU. Pelatihan jaringan saraf dalam memerlukan *banyak sekali* komputasi, dan kemampuan memparalelkan komputasi tersebut di GPU sangatlah penting.

> ✅ Istilah 'memparalelkan' berarti mendistribusikan komputasi ke beberapa perangkat.

Saat ini, dua kerangka kerja jaringan saraf yang paling populer adalah TensorFlow dan PyTorch. Keduanya menyediakan API tingkat rendah untuk mengoperasikan tensor di CPU maupun GPU. Di atas API tingkat rendah tersebut, tersedia pula API tingkat lebih tinggi, yang masing-masing disebut Keras dan PyTorch Lightning.

API Tingkat Rendah | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
API Tingkat Tinggi| Keras| Pytorch

**API tingkat rendah** di kedua kerangka kerja memungkinkan Anda membangun apa yang disebut **graf komputasi**. Graf ini menentukan cara menghitung keluaran (biasanya fungsi kerugian) dengan parameter masukan yang diberikan, dan dapat dijalankan di GPU jika tersedia. Terdapat fungsi untuk mendiferensiasikan graf komputasi ini dan menghitung gradien, yang kemudian dapat digunakan untuk mengoptimalkan parameter model.

**API tingkat tinggi** pada dasarnya memandang jaringan saraf sebagai **rangkaian lapisan**, dan mempermudah pembuatan sebagian besar jaringan saraf. Pelatihan model biasanya memerlukan persiapan data, lalu pemanggilan sebuah `fit` fungsi untuk melakukannya.

API tingkat tinggi memungkinkan Anda membangun jaringan saraf yang umum dengan sangat cepat tanpa perlu mengkhawatirkan banyak detail. Sementara itu, API tingkat rendah menawarkan kendali yang jauh lebih besar atas proses pelatihan sehingga banyak digunakan dalam penelitian, saat menangani arsitektur jaringan saraf yang baru.

Penting juga untuk memahami bahwa Anda dapat menggunakan kedua API secara bersamaan. Misalnya, Anda dapat mengembangkan arsitektur lapisan jaringan sendiri menggunakan API tingkat rendah, lalu menggunakannya di dalam jaringan yang lebih besar yang dibuat dan dilatih dengan API tingkat tinggi. Atau, Anda dapat mendefinisikan jaringan menggunakan API tingkat tinggi sebagai rangkaian lapisan, lalu menggunakan loop pelatihan tingkat rendah buatan sendiri untuk melakukan optimisasi. Kedua API menggunakan konsep dasar yang sama dan dirancang agar dapat bekerja sama dengan baik.

## Pembelajaran

Dalam kursus ini, sebagian besar materi tersedia untuk PyTorch dan TensorFlow. Anda dapat memilih kerangka kerja yang disukai dan hanya mempelajari notebook yang sesuai. Jika belum yakin kerangka kerja mana yang akan dipilih, bacalah beberapa diskusi di internet tentang **PyTorch vs. TensorFlow**. Anda juga dapat mencoba kedua kerangka kerja untuk memahaminya dengan lebih baik.

Jika memungkinkan, kita akan menggunakan API tingkat tinggi agar lebih sederhana. Namun, kami percaya bahwa penting untuk memahami cara kerja jaringan saraf dari dasar. Karena itu, pada awalnya kita akan bekerja dengan API tingkat rendah dan tensor. Akan tetapi, jika Anda ingin segera mulai dan tidak ingin menghabiskan banyak waktu mempelajari detail ini, Anda dapat melewatinya dan langsung membuka notebook API tingkat tinggi.

## ✍️ Latihan: Kerangka Kerja

Lanjutkan pembelajaran Anda di notebook berikut:

API Tingkat Rendah | Notebook TensorFlow+Keras | PyTorch
--------------|-------------------------------------|--------------------------------
API Tingkat Tinggi| Keras | *PyTorch Lightning*

Setelah menguasai kerangka kerja ini, mari kita ulas kembali konsep overfitting.

# Overfitting

Overfitting adalah konsep yang sangat penting dalam pembelajaran mesin, dan sangat penting untuk memahaminya dengan benar!

Perhatikan masalah berikut: mendekati 5 titik (yang direpresentasikan oleh `x` pada grafik di bawah ini):

!linear | overfit
-------------------------|--------------------------
**Model linear, 2 parameter** | **Model non-linear, 7 parameter**
Galat pelatihan = 5.3 | Galat pelatihan = 0
Galat validasi = 5.1 | Galat validasi = 20

* Di sebelah kiri, kita melihat pendekatan garis lurus yang baik. Karena jumlah parameternya memadai, model dapat menangkap pola distribusi titik dengan benar.
* Di sebelah kanan, model terlalu kuat. Karena hanya ada 5 titik sedangkan model memiliki 7 parameter, model dapat menyesuaikan diri sedemikian rupa hingga melewati semua titik, sehingga galat pelatihan menjadi 0. Namun, hal ini membuat model gagal memahami pola data yang benar, sehingga galat validasinya sangat tinggi.

Sangat penting untuk menemukan keseimbangan yang tepat antara kompleksitas model (jumlah parameter) dan jumlah sampel pelatihan.

## Penyebab terjadinya overfitting

  * Data pelatihan tidak cukup
  * Model terlalu kuat
  * Terlalu banyak noise pada data masukan

## Cara mendeteksi overfitting

Seperti yang dapat Anda lihat pada grafik di atas, overfitting dapat dideteksi dari galat pelatihan yang sangat rendah dan galat validasi yang tinggi. Biasanya selama pelatihan, kita akan melihat galat pelatihan dan validasi mulai menurun, lalu pada suatu titik galat validasi mungkin berhenti menurun dan mulai meningkat. Ini merupakan tanda terjadinya overfitting dan petunjuk bahwa kita sebaiknya menghentikan pelatihan pada titik ini (atau setidaknya membuat snapshot model).

overfitting

## Cara mencegah overfitting

Jika Anda melihat bahwa overfitting terjadi, Anda dapat melakukan salah satu hal berikut:

 * Menambah jumlah data pelatihan
 * Mengurangi kompleksitas model
 * Menggunakan teknik regularisasi, seperti Dropout, yang akan kita bahas nanti.

## Overfitting dan Bias-Variance Tradeoff

Overfitting sebenarnya merupakan salah satu kasus dari masalah yang lebih umum dalam statistika, yang disebut Bias-Variance Tradeoff. Jika kita mempertimbangkan kemungkinan sumber galat pada model, kita dapat melihat dua jenis galat:

* **Galat bias** disebabkan oleh ketidakmampuan algoritme kita menangkap hubungan dalam data pelatihan dengan benar. Hal ini dapat terjadi karena model kita tidak cukup kuat (**underfitting**).
* **Galat varians**, disebabkan oleh model yang memperkirakan noise dalam data masukan, alih-alih hubungan yang bermakna (**overfitting**).

Selama pelatihan, galat bias menurun (seiring model kita belajar memperkirakan data), sedangkan galat varians meningkat. Penting untuk menghentikan pelatihan—secara manual (ketika kita mendeteksi overfitting) atau secara otomatis (dengan menerapkan regularisasi) —untuk mencegah overfitting.

## Kesimpulan

Dalam pelajaran ini, Anda telah mempelajari perbedaan antara berbagai API untuk dua kerangka kerja AI paling populer, TensorFlow dan PyTorch. Selain itu, Anda juga telah mempelajari topik yang sangat penting, yaitu overfitting.

## 🚀 Tantangan

Di notebook yang menyertai materi ini, Anda akan menemukan 'tugas' di bagian bawah; kerjakan notebook tersebut dan selesaikan tugas-tugasnya.

## Tinjauan & Belajar Mandiri

Cari tahu lebih lanjut tentang topik-topik berikut:

- TensorFlow
- PyTorch
- Overfitting

Ajukan pertanyaan berikut kepada diri sendiri:

- Apa perbedaan antara TensorFlow dan PyTorch?
- Apa perbedaan antara overfitting dan underfitting?

## Tugas

Dalam praktikum ini, Anda diminta menyelesaikan dua masalah klasifikasi menggunakan jaringan fully-connected satu lapis dan beberapa lapis dengan PyTorch atau TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->