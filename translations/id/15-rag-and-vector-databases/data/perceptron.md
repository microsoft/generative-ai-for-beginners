# Pengantar Jaringan Saraf: Perceptron

Salah satu upaya pertama untuk menerapkan sesuatu yang mirip dengan jaringan saraf modern dilakukan oleh Frank Rosenblatt dari Cornell Aeronautical Laboratory pada tahun 1957. Implementasi perangkat keras ini disebut "Mark-1" dan dirancang untuk mengenali bentuk geometris sederhana, seperti segitiga, persegi, dan lingkaran.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/id/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/id/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Gambar dari Wikipedia

Citra masukan direpresentasikan oleh susunan sel fotolistrik berukuran 20x20, sehingga jaringan saraf ini memiliki 400 masukan dan satu keluaran biner. Jaringan sederhana terdiri dari satu neuron, yang juga disebut **unit logika ambang**. Bobot jaringan saraf berfungsi seperti potensiometer yang perlu disesuaikan secara manual selama fase pelatihan.

> ✅ Potensiometer adalah perangkat yang memungkinkan pengguna menyesuaikan resistansi suatu rangkaian.

> The New York Times menulis tentang perceptron pada saat itu: *embrio komputer elektronik yang [the Navy] diperkirakan akan mampu berjalan, berbicara, melihat, menulis, bereproduksi, dan menyadari keberadaannya.*

## Model Perceptron

Misalkan model kita memiliki N fitur; dalam hal ini, vektor masukan berukuran N. Perceptron adalah sebuah **klasifikasi biner** model, yaitu model yang dapat membedakan dua kelas data masukan. Kita akan menganggap bahwa untuk setiap vektor masukan x, keluaran perceptron kita adalah +1 atau -1, bergantung pada kelasnya. Keluaran tersebut akan dihitung menggunakan rumus:

y(x) = f(w<sup>T</sup>x)

dengan f adalah fungsi aktivasi langkah

## Melatih Perceptron

Untuk melatih perceptron, kita perlu menemukan vektor bobot w yang mengklasifikasikan sebagian besar nilai dengan benar, yaitu menghasilkan **kesalahan**. terkecil. Kesalahan ini didefinisikan oleh **kriteria perceptron** sebagai berikut:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

dengan:

* penjumlahan dilakukan atas titik data pelatihan i yang menghasilkan klasifikasi yang salah
* x<sub>i</sub> adalah data masukan, dan t<sub>i</sub> bernilai -1 atau +1 untuk contoh negatif dan positif.

Kriteria ini dipandang sebagai fungsi dari bobot w, dan kita perlu meminimalkannya. Metode yang disebut **penurunan gradien** sering digunakan; kita memulai dengan bobot awal w<sup>(0)</sup>, lalu pada setiap langkah memperbarui bobot sesuai rumus:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Di sini &eta; disebut **laju pembelajaran**, dan &nabla;E(w) menyatakan **gradien** dari E. Setelah menghitung gradien, kita memperoleh

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritmanya dalam Python terlihat seperti ini:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## Kesimpulan

Dalam pelajaran ini, Anda telah mempelajari perceptron, yaitu model klasifikasi biner, serta cara melatihnya menggunakan vektor bobot.

## 🚀 Tantangan

Jika Anda ingin mencoba membuat perceptron sendiri, cobalah lab di Microsoft Learn ini yang menggunakan desainer Azure ML


## Tinjauan & Belajar Mandiri

Untuk melihat bagaimana kita dapat menggunakan perceptron untuk menyelesaikan masalah sederhana maupun masalah di dunia nyata, sekaligus melanjutkan pembelajaran, buka notebook Perceptron.

Berikut juga sebuah artikel menarik tentang perceptron.

## Tugas

Dalam pelajaran ini, kita telah menerapkan perceptron untuk tugas klasifikasi biner dan menggunakannya untuk membedakan dua digit tulisan tangan. Dalam lab ini, Anda diminta menyelesaikan masalah klasifikasi digit sepenuhnya, yaitu menentukan digit mana yang paling mungkin sesuai dengan gambar yang diberikan.

* Petunjuk
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->