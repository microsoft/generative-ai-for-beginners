# Pengenalan kepada Rangkaian Neural. Perceptron Berbilang Lapisan

Dalam bahagian sebelumnya, anda telah mempelajari model rangkaian neural yang paling ringkas — perceptron satu lapisan, iaitu model pengelasan linear dua kelas.

Dalam bahagian ini, kita akan mengembangkan model ini menjadi rangka kerja yang lebih fleksibel, yang membolehkan kita:

* melakukan **pengelasan berbilang kelas** selain pengelasan dua kelas
* menyelesaikan **masalah regresi** selain pengelasan
* memisahkan kelas yang tidak boleh dipisahkan secara linear

Kita juga akan membangunkan rangka kerja modular kita sendiri dalam Python yang membolehkan kita membina pelbagai seni bina rangkaian neural.

## Pemformalan Pembelajaran Mesin

Mari kita mulakan dengan memformalkan masalah Pembelajaran Mesin. Katakan kita mempunyai set data latihan **X** dengan label **Y**, dan kita perlu membina model *f* yang akan menghasilkan ramalan setepat mungkin. Kualiti ramalan diukur menggunakan **fungsi kehilangan** &lagran;. Fungsi kehilangan berikut sering digunakan:

* Untuk masalah regresi, apabila kita perlu meramalkan suatu nombor, kita boleh menggunakan **ralat mutlak** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|atau **ralat kuasa dua** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Untuk pengelasan, kita menggunakan **kehilangan 0-1** (yang pada asasnya sama dengan **ketepatan** model)atau **kehilangan logistik**.

Bagi perceptron satu lapisan, fungsi *f* ditakrifkan sebagai fungsi linear *f(x)=wx+b* (di sini *w* ialah matriks pemberat, *x* ialah vektor ciri input, dan *b* ialah vektor pincang). Bagi seni bina rangkaian neural yang berbeza, fungsi ini boleh mempunyai bentuk yang lebih kompleks.

> Dalam kes pengelasan, kita selalunya mahu mendapatkan kebarangkalian kelas yang sepadan sebagai output rangkaian. Untuk menukarkan nombor arbitrari kepada kebarangkalian (contohnya untuk menormalkan output), kita sering menggunakan fungsi **softmax** fungsi &sigma;, dan fungsi *f* menjadi *f(x)=&sigma;(wx+b)*

Dalam takrifan *f* di atas, *w* dan *b* dipanggil **parameter** &theta;=⟨*w,b*⟩. Berdasarkan set data ⟨**X**,**Y**⟩, kita boleh mengira ralat keseluruhan bagi seluruh set data sebagai fungsi parameter &theta;.

> ✅ **Matlamat latihan rangkaian neural adalah untuk meminimumkan ralat dengan mengubah parameter &theta;**

## Pengoptimuman Penurunan Kecerunan

Terdapat kaedah pengoptimuman fungsi yang terkenal, yang dipanggil **penurunan kecerunan**. Ideanya adalah kita boleh mengira terbitan (yang dalam kes berbilang dimensi dipanggil **kecerunan**) fungsi kehilangan terhadap parameter, lalu mengubah parameter sedemikian rupa sehingga ralat berkurang. Kaedah ini boleh diformalkan seperti berikut:

* Mulakan parameter dengan beberapa nilai rawak w<sup>(0)</sup>, b<sup>(0)</sup>
* Ulangi langkah berikut berkali-kali:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Semasa latihan, langkah pengoptimuman sepatutnya dikira dengan mengambil kira seluruh set data (ingat bahawa kehilangan dikira sebagai jumlah bagi semua sampel latihan). Walau bagaimanapun, dalam amalan kita mengambil bahagian kecil set data yang dipanggil **kelompok mini**, dan mengira kecerunan berdasarkan subset data. Oleh sebab subset dipilih secara rawak setiap kali, kaedah ini dipanggil **penurunan kecerunan stokastik** (SGD).

## Perceptron Berbilang Lapisan dan Perambatan Balik

Rangkaian satu lapisan, seperti yang telah kita lihat di atas, mampu mengelaskan kelas yang boleh dipisahkan secara linear. Untuk membina model yang lebih kaya, kita boleh menggabungkan beberapa lapisan rangkaian. Dari segi matematik, ini bermaksud fungsi *f* akan mempunyai bentuk yang lebih kompleks dan akan dikira dalam beberapa langkah:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Di sini, &alpha; ialah **fungsi pengaktifan bukan linear**, &sigma; ialah fungsi softmax, manakala parameter &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritma penurunan kecerunan kekal sama, tetapi pengiraan kecerunan akan menjadi lebih sukar. Dengan menggunakan peraturan pembezaan rantai, kita boleh mengira terbitan seperti berikut:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> Peraturan pembezaan rantai digunakan untuk mengira terbitan fungsi kehilangan terhadap parameter.

Perhatikan bahawa bahagian paling kiri bagi semua ungkapan ini adalah sama. Oleh itu, kita boleh mengira terbitan dengan cekap bermula daripada fungsi kehilangan dan bergerak "ke belakang" melalui graf pengiraan. Maka, kaedah melatih perceptron berbilang lapisan dipanggil **perambatan balik**, atau 'backprop'.



> TODO: petikan imej

> Kita akan membincangkan backprop dengan lebih terperinci dalam contoh buku nota kita.  

## Kesimpulan

Dalam pelajaran ini, kita telah membina pustaka rangkaian neural kita sendiri dan menggunakannya untuk tugasan pengelasan dua dimensi yang ringkas.

## 🚀 Cabaran

Dalam buku nota yang disertakan, anda akan melaksanakan rangka kerja sendiri untuk membina dan melatih perceptron berbilang lapisan. Anda akan dapat melihat dengan terperinci cara rangkaian neural moden beroperasi.

Teruskan ke buku nota OwnFramework dan ikuti langkah-langkahnya.



## Ulasan & Pembelajaran Kendiri

Perambatan balik ialah algoritma lazim yang digunakan dalam AI dan ML, dan wajar dikaji dengan lebih terperinci

## Tugasan

Dalam makmal ini, anda diminta menggunakan rangka kerja yang anda bina dalam pelajaran ini untuk menyelesaikan pengelasan digit tulisan tangan MNIST.

* Arahan
* Buku nota

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->