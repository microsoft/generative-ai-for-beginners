# Rangka Kerja Rangkaian Neural

Seperti yang telah kita pelajari, untuk melatih rangkaian neural dengan cekap, kita perlu melakukan dua perkara:

* Melakukan operasi pada tensor, contohnya mendarab, menambah dan mengira beberapa fungsi seperti sigmoid atau softmax
* Mengira kecerunan semua ungkapan, untuk menjalankan pengoptimuman penurunan kecerunan



Walaupun `numpy` pustaka boleh melakukan bahagian pertama, kita memerlukan mekanisme untuk mengira kecerunan. Dalam rangka kerja yang kita bangunkan dalam bahagian sebelumnya, kita perlu memprogram semua fungsi terbitan secara manual dalam kaedah `backward` yang melakukan perambatan balik. Sebaik-baiknya, rangka kerja sepatutnya memberi kita peluang untuk mengira kecerunan bagi *sebarang ungkapan* yang boleh kita takrifkan.

Satu lagi perkara penting ialah keupayaan untuk melakukan pengiraan pada GPU atau unit pengkomputeran khusus lain seperti TPU. Latihan rangkaian neural mendalam memerlukan *banyak* pengiraan, dan keupayaan untuk memparalelkan pengiraan tersebut pada GPU amat penting.

> ✅ Istilah 'memparalelkan' bermaksud mengagihkan pengiraan merentas beberapa peranti.

Pada masa ini, dua rangka kerja neural yang paling popular ialah TensorFlow dan PyTorch. Kedua-duanya menyediakan API aras rendah untuk mengendalikan tensor pada CPU dan GPU. Di samping API aras rendah, terdapat juga API aras lebih tinggi yang masing-masing dipanggil Keras dan PyTorch Lightning.

API Aras Rendah | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
API Aras Tinggi| Keras| Pytorch

**API aras rendah** dalam kedua-dua rangka kerja membolehkan anda membina apa yang dipanggil **graf pengiraan**. Graf ini mentakrifkan cara mengira output (biasanya fungsi kehilangan) dengan parameter input yang diberikan, dan boleh dihantar untuk pengiraan pada GPU jika tersedia. Terdapat fungsi untuk membezakan graf pengiraan ini dan mengira kecerunan, yang kemudiannya boleh digunakan untuk mengoptimumkan parameter model.

**API aras tinggi** pada asasnya menganggap rangkaian neural sebagai **jujukan lapisan**, dan menjadikan pembinaan kebanyakan rangkaian neural jauh lebih mudah. Untuk melatih model, biasanya data perlu disediakan sebelum memanggil `fit` fungsi untuk melaksanakan tugas tersebut.

API aras tinggi membolehkan anda membina rangkaian neural lazim dengan sangat pantas tanpa perlu risau tentang banyak perincian. Pada masa yang sama, API aras rendah menawarkan kawalan yang jauh lebih besar terhadap proses latihan, justeru API ini banyak digunakan dalam penyelidikan apabila anda mengendalikan seni bina rangkaian neural yang baharu.

Penting juga untuk memahami bahawa anda boleh menggunakan kedua-dua API bersama-sama. Contohnya, anda boleh membangunkan seni bina lapisan rangkaian sendiri menggunakan API aras rendah, kemudian menggunakannya dalam rangkaian lebih besar yang dibina dan dilatih dengan API aras tinggi. Atau anda boleh mentakrifkan rangkaian menggunakan API aras tinggi sebagai jujukan lapisan, kemudian menggunakan gelung latihan aras rendah anda sendiri untuk menjalankan pengoptimuman. Kedua-dua API menggunakan konsep asas yang sama dan direka bentuk untuk berfungsi dengan baik bersama-sama.

## Pembelajaran

Dalam kursus ini, kami menyediakan kebanyakan kandungan untuk PyTorch dan TensorFlow. Anda boleh memilih rangka kerja pilihan anda dan hanya mengikuti buku nota yang berkaitan. Jika anda tidak pasti rangka kerja yang patut dipilih, baca beberapa perbincangan di internet tentang **PyTorch berbanding TensorFlow**. Anda juga boleh mencuba kedua-dua rangka kerja untuk mendapatkan pemahaman yang lebih baik.

Jika boleh, kami akan menggunakan API Aras Tinggi demi kesederhanaan. Walau bagaimanapun, kami percaya bahawa penting untuk memahami cara rangkaian neural berfungsi dari asasnya. Oleh itu, pada permulaan kursus, kita akan menggunakan API aras rendah dan tensor. Namun, jika anda mahu bermula dengan cepat dan tidak mahu menghabiskan banyak masa mempelajari perincian ini, anda boleh melangkau bahagian tersebut dan terus beralih kepada buku nota API aras tinggi.

## ✍️ Latihan: Rangka Kerja

Teruskan pembelajaran anda dalam buku nota berikut:

API Aras Rendah | Buku Nota TensorFlow+Keras | PyTorch
--------------|-------------------------------------|--------------------------------
API Aras Tinggi| Keras | *PyTorch Lightning*

Setelah menguasai rangka kerja ini, mari kita imbas semula konsep terlebih padan.

# Terlebih Padan

Terlebih padan ialah konsep yang amat penting dalam pembelajaran mesin, dan sangat penting untuk memahaminya dengan betul!

Pertimbangkan masalah berikut untuk menganggar 5 titik (yang diwakili oleh `x` dalam graf di bawah):

!linear | terlebih padan
-------------------------|--------------------------
**Model linear, 2 parameter** | **Model bukan linear, 7 parameter**
Ralat latihan = 5.3 | Ralat latihan = 0
Ralat pengesahan = 5.1 | Ralat pengesahan = 20

* Di sebelah kiri, kita melihat anggaran garis lurus yang baik. Oleh sebab bilangan parameternya sesuai, model ini berjaya menangkap pola taburan titik.
* Di sebelah kanan, model ini terlalu berkuasa. Oleh sebab kita hanya mempunyai 5 titik dan model ini mempunyai 7 parameter, model boleh dilaraskan supaya melalui semua titik, lalu menghasilkan ralat latihan 0. Walau bagaimanapun, ini menghalang model daripada memahami pola sebenar di sebalik data, maka ralat pengesahan adalah sangat tinggi.

Sangat penting untuk mencari keseimbangan yang tepat antara kerumitan model (bilangan parameter) dengan bilangan sampel latihan.

## Sebab berlakunya terlebih padan

  * Data latihan tidak mencukupi
  * Model terlalu berkuasa
  * Terlalu banyak hingar dalam data input

## Cara mengesan terlebih padan

Seperti yang dapat dilihat daripada graf di atas, terlebih padan boleh dikesan melalui ralat latihan yang sangat rendah dan ralat pengesahan yang tinggi. Biasanya semasa latihan, kita akan melihat ralat latihan dan pengesahan mula menurun, kemudian pada suatu ketika ralat pengesahan mungkin berhenti menurun lalu mula meningkat. Ini menandakan berlakunya terlebih padan dan menunjukkan bahawa kita mungkin patut menghentikan latihan pada ketika ini (atau sekurang-kurangnya menyimpan petikan model).

terlebih padan

## Cara mencegah terlebih padan

Jika anda melihat bahawa terlebih padan berlaku, anda boleh melakukan salah satu perkara berikut:

 * Tambah jumlah data latihan
 * Kurangkan kerumitan model
 * Gunakan teknik pengregularan seperti Dropout, yang akan kita bincangkan kemudian.

## Terlebih Padan dan Pertukaran Bias-Varians

Terlebih padan sebenarnya ialah satu kes bagi masalah yang lebih umum dalam statistik, yang dipanggil pertukaran bias-varians. Jika kita mempertimbangkan kemungkinan punca ralat dalam model kita, kita dapat melihat dua jenis ralat:

* **Ralat bias** berpunca daripada algoritma kita yang tidak dapat menangkap hubungan dalam data latihan dengan betul. Hal ini mungkin disebabkan model kita tidak cukup berkuasa (**terkurang padan**).
* **Ralat varians**, yang berpunca apabila model menganggar hingar dalam data input dan bukannya hubungan yang bermakna (**terlebih padan**).

Semasa latihan, ralat bias berkurang (apabila model kita belajar menganggar data), manakala ralat varians meningkat. Penting untuk menghentikan latihan — sama ada secara manual (apabila kita mengesan terlebih padan) atau secara automatik (dengan memperkenalkan pengregularan) — untuk mencegah terlebih padan.

## Kesimpulan

Dalam pelajaran ini, anda telah mempelajari perbezaan antara pelbagai API untuk dua rangka kerja AI paling popular, TensorFlow dan PyTorch. Selain itu, anda telah mempelajari topik yang sangat penting, iaitu terlebih padan.

## 🚀 Cabaran

Dalam buku nota yang disertakan, anda akan menemukan 'tugasan' di bahagian bawah; ikuti buku nota tersebut dan selesaikan tugasan berkenaan.

## Ulang Kaji & Pembelajaran Kendiri

Buat kajian tentang topik berikut:

- TensorFlow
- PyTorch
- Terlebih padan

Tanyakan soalan berikut kepada diri sendiri:

- Apakah perbezaan antara TensorFlow dengan PyTorch?
- Apakah perbezaan antara terlebih padan dengan terkurang padan?

## Tugasan

Dalam makmal ini, anda diminta menyelesaikan dua masalah pengelasan menggunakan rangkaian bersambung penuh satu lapisan dan berbilang lapisan dengan PyTorch atau TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->