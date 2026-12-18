# Pengenalan kepada Rangkaian Neural: Perceptron

Salah satu percubaan terawal untuk melaksanakan sesuatu yang serupa dengan rangkaian neural moden dilakukan oleh Frank Rosenblatt dari Makmal Aeronautik Cornell pada tahun 1957. Ia merupakan pelaksanaan perkakasan yang dipanggil "Mark-1", direka untuk mengenali bentuk geometri primitif seperti segi tiga, segi empat sama dan bulatan.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/ms/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/ms/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Imej daripada Wikipedia

Imej input diwakili oleh susunan sel foto 20x20, jadi rangkaian neural itu mempunyai 400 input dan satu output binari. Rangkaian ringkas mengandungi satu neuron, yang juga dipanggil **unit logik ambang**. Pemberat rangkaian neural berfungsi seperti potensiometer yang memerlukan pelarasan manual semasa fasa latihan.

> ✅ Potensiometer ialah peranti yang membolehkan pengguna melaraskan rintangan litar.

> The New York Times menulis tentang perceptron pada masa itu: *embrio sebuah komputer elektronik yang [the Navy] dijangka akan dapat berjalan, bercakap, melihat, menulis, membiak dan menyedari kewujudannya sendiri.*

## Model Perceptron

Katakan model kita mempunyai N ciri, dalam hal ini vektor input ialah vektor bersaiz N. Perceptron ialah model **pengelasan binari** iaitu, model ini boleh membezakan antara dua kelas data input. Kita akan mengandaikan bahawa bagi setiap vektor input x, output perceptron kita sama ada +1 atau -1, bergantung pada kelasnya. Output akan dikira menggunakan formula:

y(x) = f(w<sup>T</sup>x)

dengan f ialah fungsi pengaktifan langkah

## Melatih Perceptron

Untuk melatih perceptron, kita perlu mencari vektor pemberat w yang mengelaskan kebanyakan nilai dengan betul, iaitu menghasilkan **ralat**. yang paling kecil. Ralat ini ditakrifkan oleh **kriteria perceptron** seperti berikut:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

dengan:

* jumlah diambil bagi titik data latihan i yang menghasilkan pengelasan yang salah
* x<sub>i</sub> ialah data input, dan t<sub>i</sub> sama ada -1 atau +1 masing-masing bagi contoh negatif dan positif.

Kriteria ini dianggap sebagai fungsi pemberat w, dan kita perlu meminimumkannya. Selalunya, kaedah yang dipanggil **penurunan kecerunan** digunakan. Kita bermula dengan pemberat awal w<sup>(0)</sup>, kemudian pada setiap langkah, kita mengemas kini pemberat mengikut formula:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Di sini &eta; ialah apa yang dipanggil **kadar pembelajaran**, dan &nabla;E(w) menandakan **kecerunan** E. Selepas kita mengira kecerunan, kita memperoleh

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algoritma dalam Python kelihatan seperti ini:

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

Dalam pelajaran ini, anda telah mempelajari tentang perceptron, iaitu model pengelasan binari, dan cara melatihnya menggunakan vektor pemberat.

## 🚀 Cabaran

Jika anda ingin mencuba membina perceptron sendiri, cuba makmal ini di Microsoft Learn yang menggunakan pereka bentuk Azure ML


## Ulasan & Pembelajaran Kendiri

Untuk melihat cara kita boleh menggunakan perceptron bagi menyelesaikan masalah mudah serta masalah dunia sebenar, dan untuk meneruskan pembelajaran, pergi ke buku nota Perceptron.

Berikut ialah artikel menarik tentang perceptron juga.

## Tugasan

Dalam pelajaran ini, kita telah melaksanakan perceptron untuk tugas pengelasan binari, dan menggunakannya untuk mengelaskan antara dua digit tulisan tangan. Dalam makmal ini, anda diminta menyelesaikan keseluruhan masalah pengelasan digit, iaitu menentukan digit yang paling berkemungkinan sepadan dengan imej yang diberikan.

* Arahan
* Buku nota

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->