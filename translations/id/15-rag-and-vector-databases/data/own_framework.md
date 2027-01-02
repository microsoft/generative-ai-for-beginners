# Pengantar Jaringan Saraf. Perceptron Berlapis

Pada bagian sebelumnya, Anda telah mempelajari model jaringan saraf paling sederhana—perceptron satu lapis, model klasifikasi linear dua kelas.

Pada bagian ini, kita akan memperluas model ini menjadi kerangka kerja yang lebih fleksibel, sehingga kita dapat:

* melakukan **klasifikasi multikelas** selain klasifikasi dua kelas
* menyelesaikan **masalah regresi** selain klasifikasi
* memisahkan kelas yang tidak dapat dipisahkan secara linear

Kita juga akan mengembangkan kerangka kerja modular kita sendiri di Python yang memungkinkan kita membangun berbagai arsitektur jaringan saraf.

## Formalisasi Pembelajaran Mesin

Mari kita mulai dengan memformalkan masalah Pembelajaran Mesin. Misalkan kita memiliki himpunan data pelatihan **X** dengan label **Y**, dan kita perlu membangun model *f* yang akan menghasilkan prediksi seakurat mungkin. Kualitas prediksi diukur dengan **fungsi kerugian** &lagran;. Fungsi kerugian berikut sering digunakan:

* Untuk masalah regresi, saat kita perlu memprediksi suatu angka, kita dapat menggunakan **galat absolut** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, atau **galat kuadrat** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Untuk klasifikasi, kita menggunakan **kerugian 0-1** (yang pada dasarnya sama dengan **akurasi** model), atau **kerugian logistik**.

Untuk perceptron satu lapis, fungsi *f* didefinisikan sebagai fungsi linear *f(x)=wx+b* (di sini *w* adalah matriks bobot, *x* adalah vektor fitur masukan, dan *b* adalah vektor bias). Untuk berbagai arsitektur jaringan saraf, fungsi ini dapat memiliki bentuk yang lebih kompleks.

> Dalam kasus klasifikasi, sering kali kita ingin mendapatkan probabilitas kelas-kelas yang bersangkutan sebagai keluaran jaringan. Untuk mengubah angka sembarang menjadi probabilitas (misalnya, untuk menormalkan keluaran), kita sering menggunakan fungsi **softmax** , dan fungsi &sigma;, sementara fungsi *f* menjadi *f(x)=&sigma;(wx+b)*

Dalam definisi *f* di atas, *w* dan *b* disebut **parameter** &theta;=⟨*w,b*⟩. Dengan himpunan data ⟨**X**,**Y**⟩, kita dapat menghitung galat keseluruhan pada seluruh himpunan data sebagai fungsi dari parameter &theta;.

> ✅ **Tujuan pelatihan jaringan saraf adalah meminimalkan galat dengan mengubah-ubah parameter &theta;**

## Optimisasi Penurunan Gradien

Ada metode optimisasi fungsi yang dikenal luas, yaitu **penurunan gradien**. Gagasannya adalah kita dapat menghitung turunan (yang dalam kasus multidimensi disebut **gradien**) fungsi kerugian terhadap parameter, lalu mengubah parameter sedemikian rupa agar galat berkurang. Hal ini dapat diformalkan sebagai berikut:

* Inisialisasi parameter dengan beberapa nilai acak w<sup>(0)</sup>, b<sup>(0)</sup>
* Ulangi langkah berikut berkali-kali:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Selama pelatihan, langkah-langkah optimisasi seharusnya dihitung dengan mempertimbangkan seluruh himpunan data (ingat bahwa kerugian dihitung sebagai jumlah dari semua sampel pelatihan). Namun, dalam praktiknya kita mengambil sebagian kecil dari himpunan data yang disebut **minibatch**, dan menghitung gradien berdasarkan subset data. Karena subset diambil secara acak setiap kali, metode ini disebut **penurunan gradien stokastik** (SGD).

## Perceptron Multilapis dan Propagasi Balik

Seperti yang telah kita lihat di atas, jaringan satu lapis mampu mengklasifikasikan kelas-kelas yang terpisah secara linear. Untuk membangun model yang lebih kaya, kita dapat menggabungkan beberapa lapisan jaringan. Secara matematis, ini berarti fungsi *f* akan memiliki bentuk yang lebih kompleks dan dihitung dalam beberapa langkah:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Di sini, &alpha; adalah **fungsi aktivasi nonlinier**, &sigma; adalah fungsi softmax, dan parameternya &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritme penurunan gradien tetap sama, tetapi gradien akan lebih sulit dihitung. Dengan aturan diferensiasi rantai, kita dapat menghitung turunan sebagai berikut:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Aturan diferensiasi rantai digunakan untuk menghitung turunan fungsi kerugian terhadap parameter.

Perhatikan bahwa bagian paling kiri dari semua ekspresi tersebut sama, sehingga kita dapat menghitung turunan secara efektif dengan memulai dari fungsi kerugian dan bergerak "mundur" melalui graf komputasi. Karena itu, metode pelatihan perceptron multilapis disebut **propagasi balik**, atau 'backprop'.



> TODO: atribusi gambar

> ✅ Kita akan membahas backprop dengan lebih terperinci dalam contoh notebook.  

## Kesimpulan

Dalam pelajaran ini, kita telah membangun pustaka jaringan saraf sendiri dan menggunakannya untuk tugas klasifikasi dua dimensi sederhana.

## 🚀 Tantangan

Dalam notebook pendamping, Anda akan menerapkan kerangka kerja sendiri untuk membangun dan melatih perceptron multilapis. Anda akan dapat melihat secara terperinci cara kerja jaringan saraf modern.

Buka notebook OwnFramework dan ikuti langkah-langkah di dalamnya.



## Tinjauan & Belajar Mandiri

Propagasi balik adalah algoritme umum yang digunakan dalam AI dan ML, dan patut dipelajari lebih terperinci

## Tugas

Dalam lab ini, Anda diminta menggunakan kerangka kerja yang Anda bangun dalam pelajaran ini untuk menyelesaikan klasifikasi digit tulisan tangan MNIST.

* Petunjuk
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->