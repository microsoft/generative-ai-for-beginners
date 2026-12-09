# Retrieval Augmented Generation (RAG) dan Basis Data Vektor

[![Retrieval Augmented Generation (RAG) dan Basis Data Vektor](../../../translated_images/id/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Dalam pelajaran aplikasi pencarian, kita telah mempelajari secara singkat cara mengintegrasikan data Anda sendiri ke dalam Large Language Models (LLM). Dalam pelajaran ini, kita akan membahas lebih lanjut konsep grounding data Anda dalam aplikasi LLM, mekanisme prosesnya, serta metode untuk menyimpan data, termasuk embedding dan teks.

> **Video Segera Hadir**

## Pendahuluan

Dalam pelajaran ini kita akan membahas hal-hal berikut:

- Pengantar RAG, apa itu RAG dan mengapa RAG digunakan dalam AI (kecerdasan buatan).

- Memahami apa itu basis data vektor dan membuatnya untuk aplikasi kita.

- Contoh praktis tentang cara mengintegrasikan RAG ke dalam aplikasi.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mampu:

- Menjelaskan pentingnya RAG dalam pengambilan dan pemrosesan data.

- Menyiapkan aplikasi RAG dan melakukan grounding pada LLM dengan data Anda

- Mengintegrasikan RAG dan basis data vektor secara efektif dalam aplikasi LLM.

## Skenario Kita: meningkatkan kemampuan LLM kita dengan data kita sendiri

Untuk pelajaran ini, kita ingin menambahkan catatan kita sendiri ke dalam startup pendidikan, sehingga chatbot dapat memperoleh lebih banyak informasi tentang berbagai mata pelajaran. Dengan menggunakan catatan yang kita miliki, peserta didik akan dapat belajar lebih baik dan memahami berbagai topik, sehingga lebih mudah untuk mengulang pelajaran sebelum ujian. Untuk membuat skenario kita, kita akan menggunakan:

- `Azure OpenAI:` LLM yang akan kita gunakan untuk membuat chatbot

- `AI for beginners' lesson on Neural Networks`: ini akan menjadi data yang digunakan untuk melakukan grounding pada LLM kita

- `Azure AI Search` dan `Azure Cosmos DB:` basis data vektor untuk menyimpan data kita dan membuat indeks pencarian

Pengguna akan dapat membuat kuis latihan dan kartu belajar untuk mengulang materi dari catatan mereka serta merangkum catatan tersebut menjadi ikhtisar yang ringkas. Untuk memulai, mari kita lihat apa itu RAG dan cara kerjanya:

## Retrieval Augmented Generation (RAG)

Chatbot yang didukung LLM memproses prompt pengguna untuk menghasilkan respons. Chatbot dirancang agar interaktif dan berinteraksi dengan pengguna dalam berbagai topik. Namun, responsnya terbatas pada konteks yang diberikan dan data pelatihan dasarnya. Sebagai contoh, batas pengetahuan GPT-4 adalah September 2021, artinya GPT-4 tidak memiliki pengetahuan tentang peristiwa yang terjadi setelah periode tersebut. Selain itu, data yang digunakan untuk melatih LLM tidak mencakup informasi rahasia seperti catatan pribadi atau manual produk perusahaan.

### Cara kerja RAG (Retrieval Augmented Generation)

![gambar yang menunjukkan cara kerja RAG](../../../translated_images/id/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Misalkan Anda ingin menerapkan chatbot yang membuat kuis dari catatan Anda; Anda memerlukan koneksi ke basis pengetahuan. Di sinilah RAG menjadi solusi. RAG bekerja sebagai berikut:

- **Basis pengetahuan:** Sebelum pengambilan, dokumen-dokumen ini perlu dimasukkan dan diproses terlebih dahulu, biasanya dengan memecah dokumen besar menjadi bagian-bagian yang lebih kecil, mengubahnya menjadi embedding teks, lalu menyimpannya dalam basis data.

- **Kueri Pengguna:** pengguna mengajukan pertanyaan

- **Pengambilan:** Saat pengguna mengajukan pertanyaan, model embedding mengambil informasi yang relevan dari basis pengetahuan kita untuk memberikan lebih banyak konteks yang akan disertakan dalam prompt.

- **Generasi yang Diperkaya:** LLM menyempurnakan responsnya berdasarkan data yang diambil. Hal ini memungkinkan respons yang dihasilkan tidak hanya berdasarkan data pralatih, tetapi juga informasi relevan dari konteks tambahan. Data yang diambil digunakan untuk memperkaya respons LLM. LLM kemudian memberikan jawaban atas pertanyaan pengguna.

![Diagram yang menunjukkan arsitektur RAG](../../../translated_images/id/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG menggabungkan retriever dengan generator: kueri diubah menjadi vektor, dicocokkan dengan indeks dokumen untuk menemukan bagian teks yang relevan, lalu bagian-bagian tersebut diberikan sebagai konteks kepada LLM yang menghasilkan respons. Retriever dan generator dapat menggunakan model yang berbeda; RAG tidak mengharuskan penggunaan transformer encoder-decoder.

Dua pendekatan untuk menerapkan RAG menurut makalah yang diusulkan: [Retrieval-Augmented Generation for Knowledge intensive NLP (perangkat lunak pemrosesan bahasa alami) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) adalah:

- **_RAG-Sequence_** menggunakan dokumen yang diambil untuk memprediksi jawaban terbaik yang mungkin atas kueri pengguna

- **RAG-Token** menggunakan dokumen untuk menghasilkan token berikutnya, lalu mengambil dokumen tersebut untuk menjawab kueri pengguna

### Mengapa menggunakan RAG? 

- **Kekayaan informasi:** memastikan respons teks selalu mutakhir. Oleh karena itu, metode ini meningkatkan kinerja pada tugas khusus domain dengan mengakses basis pengetahuan internal.

- Mengurangi fabrikasi dengan menggunakan **data yang dapat diverifikasi** dalam basis pengetahuan untuk memberikan konteks pada kueri pengguna.

- **Hemat biaya** karena lebih ekonomis dibandingkan melakukan fine-tuning pada LLM

## Membuat basis pengetahuan

Aplikasi kita didasarkan pada data pribadi kita, yaitu pelajaran Neural Network dari kurikulum AI for Beginners.

### Basis Data Vektor

Basis data vektor, tidak seperti basis data tradisional, adalah basis data khusus yang dirancang untuk menyimpan, mengelola, dan mencari vektor embedding. Basis data ini menyimpan representasi numerik dari dokumen. Mengubah data menjadi embedding numerik memudahkan sistem AI kita memahami dan memproses data.

Karena LLM memiliki batas jumlah token input, kita membagi dokumen menjadi beberapa bagian sebelum membuat embedding. Jika Anda bekerja dengan dokumen besar atau teks panjang, Anda dapat membaginya berdasarkan kueri yang diperkirakan akan diajukan. Pembagian dapat dilakukan pada tingkat kalimat atau paragraf. Karena pembagian mengambil makna dari kata-kata di sekitarnya, Anda dapat menambahkan konteks lain ke dalam bagian tersebut, misalnya dengan menambahkan judul dokumen atau menyertakan teks sebelum atau sesudah bagian itu. Anda dapat membagi data sebagai berikut:

Beberapa basis data vektor yang populer antara lain Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant, dan DeepLake. Anda dapat membuat model Azure Cosmos DB menggunakan Azure CLI dengan perintah berikut:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Dari teks menjadi embedding

Sebelum menyimpan data, kita perlu mengubahnya menjadi embedding vektor. Jika Anda bekerja dengan dokumen besar atau teks panjang, Anda dapat membaginya berdasarkan kueri yang diperkirakan akan diajukan. Pembagian dapat dilakukan pada tingkat kalimat atau paragraf. Karena pembagian mengambil makna dari kata-kata di sekitarnya, Anda dapat menambahkan konteks lain ke dalam bagian tersebut, misalnya dengan menambahkan judul dokumen atau menyertakan teks sebelum atau sesudah bagian itu. Anda dapat membagi data sebagai berikut:

```python
def split_text(text, max_length, min_length):
    words = text.split()
    chunks = []
    current_chunk = []

    for word in words:
        current_chunk.append(word)
        if len(' '.join(current_chunk)) < max_length and len(' '.join(current_chunk)) > min_length:
            chunks.append(' '.join(current_chunk))
            current_chunk = []

    # If the last chunk didn't reach the minimum length, add it anyway
    if current_chunk:
        chunks.append(' '.join(current_chunk))

    return chunks
```

Setelah dibagi, kita dapat membuat embedding teks menggunakan berbagai model embedding. Beberapa model yang dapat Anda gunakan antara lain: word2vec, ada-002 dari OpenAI, Azure Computer Vision, dan banyak lagi. Pemilihan model bergantung pada bahasa yang Anda gunakan, jenis konten yang dikodekan (teks/gambar/audio), ukuran input yang dapat dikodekan, serta panjang output embedding.

Contoh teks yang di-embedding menggunakan model `text-embedding-ada-002` OpenAI adalah:
![embedding dari kata kucing](../../../translated_images/id/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Pengambilan dan Pencarian Vektor

Saat pengguna mengajukan pertanyaan, retriever mengubahnya menjadi vektor menggunakan encoder kueri, lalu mencari vektor relevan di dalam indeks pencarian dokumen kita yang berkaitan dengan input tersebut. Setelah itu, input vektor dan vektor dokumen diubah menjadi teks, lalu diteruskan melalui LLM.

### Pengambilan

Pengambilan terjadi ketika sistem mencoba menemukan dokumen dari indeks yang memenuhi kriteria pencarian dengan cepat. Tujuan retriever adalah memperoleh dokumen yang akan digunakan untuk memberikan konteks dan melakukan grounding pada LLM dengan data Anda.

Ada beberapa cara untuk melakukan pencarian di dalam basis data kita, seperti:

- **Pencarian kata kunci** - digunakan untuk pencarian teks

- **Pencarian vektor** - mengubah dokumen dari teks menjadi representasi vektor menggunakan model embedding, sehingga memungkinkan **pencarian semantik** berdasarkan makna kata. Pengambilan dilakukan dengan mengueri dokumen yang representasi vektornya paling dekat dengan pertanyaan pengguna.

- **Hibrida** - gabungan pencarian kata kunci dan pencarian vektor.

Tantangan dalam pengambilan muncul ketika tidak ada respons serupa untuk kueri di dalam basis data. Sistem kemudian akan memberikan informasi terbaik yang dapat ditemukan. Namun, Anda dapat menggunakan strategi seperti menetapkan jarak maksimum untuk relevansi atau menggunakan pencarian hibrida yang menggabungkan pencarian kata kunci dan vektor. Dalam pelajaran ini kita akan menggunakan pencarian hibrida, yaitu gabungan pencarian vektor dan kata kunci. Kita akan menyimpan data dalam dataframe dengan kolom yang berisi bagian-bagian teks serta embedding.

### Kemiripan Vektor

Retriever akan mencari embedding yang berdekatan—tetangga terdekat—di dalam basis data pengetahuan karena embedding tersebut mewakili teks yang serupa. Dalam skenario ini, ketika pengguna mengirimkan kueri, kueri itu pertama-tama di-embedding lalu dicocokkan dengan embedding serupa. Pengukuran yang paling umum digunakan untuk membandingkan kemiripan vektor adalah kemiripan kosinus, yang didasarkan pada sudut antara dua vektor.

Metrik lain yang dapat kita gunakan untuk mengukur kemiripan meliputi jarak Euclidean, yaitu garis lurus antara titik ujung vektor, dan hasil kali titik, yang mengukur jumlah hasil kali elemen-elemen yang bersesuaian dalam dua vektor.

### Indeks pencarian

Saat melakukan pengambilan, kita perlu membangun indeks pencarian untuk basis pengetahuan sebelum melakukan pencarian. Indeks menyimpan embedding kita dan dapat mengambil bagian-bagian teks yang paling mirip dengan cepat, bahkan dalam basis data yang besar. Kita dapat membuat indeks secara lokal menggunakan:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Pengurutan ulang

Setelah melakukan kueri pada basis data, Anda mungkin perlu mengurutkan hasil berdasarkan relevansinya. LLM pengurutan ulang menggunakan Machine Learning untuk meningkatkan relevansi hasil pencarian dengan mengurutkannya dari yang paling relevan. Dengan menggunakan Azure AI Search, pengurutan ulang dilakukan secara otomatis menggunakan pengurut ulang semantik. Contoh cara kerja pengurutan ulang menggunakan tetangga terdekat:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Latihan opsional: menolak pertanyaan tanpa bagian pendukung

Indeks di atas menggunakan jarak Euclidean bawaan: **jarak yang lebih kecil lebih baik**. `kneighbors` tetap mengembalikan bagian-bagian terdekat meskipun tidak ada yang menjawab pertanyaan. Coba tetapkan jarak maksimum sebelum menggunakan bagian-bagian tersebut:

1. Buat set kalibrasi berlabel yang berisi beberapa pertanyaan yang jawabannya terdapat dalam data pelajaran, seperti "Klasifikasi jenis apa yang dilakukan oleh perceptron?" dan "Kerangka kerja jaringan saraf apa saja yang dibahas?", serta beberapa pertanyaan yang jawabannya memang tidak didukung, seperti "Apa ibu kota Jepang?" dan "Bagaimana cara memanggang roti sourdough?" Periksa bagian sumber untuk memastikan labelnya.
2. Buat embedding untuk setiap pertanyaan menggunakan `create_embeddings`, kueri `nbrs.kneighbors([query_vector])`, dan catat jarak terdekat (`distances[0][0]`) beserta labelnya. Bandingkan jarak-jarak tersebut dan pilih nilai maksimum dari contoh berlabel ini; jaraknya mungkin tumpang tindih, jadi pertimbangkan pertanyaan yang didukung tetapi ditolak serta pertanyaan yang tidak didukung tetapi diterima.
3. Uji nilai maksimum yang dipilih pada pertanyaan terpisah yang didukung dan tidak didukung, yang tidak digunakan untuk kalibrasi. Periksa bagian-bagian yang diambil dan bandingkan keputusan dengan labelnya. Jika hasilnya buruk, tinjau kembali set kalibrasi dan evaluasi lagi menggunakan pertanyaan baru yang disisihkan.
4. Sebagai pengembangan chatbot di bawah ini, pasangkan setiap jarak yang dikembalikan dengan indeksnya dan sertakan hanya bagian yang jaraknya **kurang dari atau sama dengan** nilai maksimum Anda. Jika tidak ada bagian yang memenuhi syarat, tampilkan pesan seperti "Dokumen yang diberikan tidak memuat cukup bukti untuk menjawab pertanyaan ini." sebelum memanggil model. Jika ada, gunakan hanya bagian yang memenuhi syarat sebagai konteks.

Jarak adalah heuristik, bukan bukti bahwa suatu bagian menjawab pertanyaan. Kalibrasi ulang nilai maksimum jika korpus atau embedding berubah; jangan gunakan kembali ambang batas dari metrik jarak atau kemiripan yang berbeda.

## Menggabungkan semuanya

Langkah terakhir adalah menambahkan LLM kita agar dapat memperoleh respons yang berlandaskan data kita. Kita dapat menerapkannya sebagai berikut:

```python
user_input = "what is a perceptron?"

def chatbot(user_input):
    # Convert the question to a query vector
    query_vector = create_embeddings(user_input)

    # Find the most similar documents
    distances, indices = nbrs.kneighbors([query_vector])

    # add documents to query  to provide context
    history = []
    for index in indices[0]:
        history.append(flattened_df['chunks'].iloc[index])

    # combine the history and the user input
    history.append(user_input)

    # create a message object
    messages=[
        {"role": "system", "content": "You are an AI assistant that helps with AI questions."},
        {"role": "user", "content": "\n\n".join(history) }
    ]

    # use the Responses API to generate a response
    response = client.responses.create(
        model="gpt-5-mini",
        max_output_tokens=800,
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Mengevaluasi aplikasi kita

### Metrik Evaluasi

- Kualitas respons yang diberikan, dengan memastikan respons terdengar alami, lancar, dan seperti ditulis manusia

- Keterlandasan data: mengevaluasi apakah respons berasal dari dokumen yang diberikan

- Relevansi: mengevaluasi apakah respons sesuai dan berkaitan dengan pertanyaan yang diajukan

- Kelancaran - apakah respons masuk akal secara tata bahasa

## Kasus Penggunaan RAG (Retrieval Augmented Generation) dan basis data vektor

Ada banyak kasus penggunaan berbeda yang dapat membuat aplikasi Anda lebih baik dengan RAG, seperti:

- Tanya Jawab: melakukan grounding data perusahaan Anda dalam obrolan yang dapat digunakan karyawan untuk mengajukan pertanyaan.

- Sistem Rekomendasi: Anda dapat membuat sistem yang mencocokkan nilai-nilai paling mirip, misalnya film, restoran, dan banyak lagi.

- Layanan chatbot: Anda dapat menyimpan riwayat obrolan dan mempersonalisasi percakapan berdasarkan data pengguna.

- Pencarian gambar berdasarkan embedding vektor, berguna untuk pengenalan gambar dan deteksi anomali.

## Ringkasan

Pelajaran ini membahas dasar-dasar RAG, mulai dari menambahkan data ke aplikasi hingga memproses kueri dan menghasilkan respons. Kerangka kerja seperti Semantic Kernel dan LangChain dapat membantu mengatur pipeline pengambilan. Jika aplikasi Anda memerlukan agen untuk memilih kapan mengambil informasi atau memanggil alat lain, lanjutkan dengan [Pelajaran 17: Membangun agen AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), yang menggunakan Microsoft Agent Framework dan Microsoft Foundry.

## Tugas

Untuk melanjutkan pembelajaran Retrieval Augmented Generation (RAG), Anda dapat membuat:

- Buat front-end untuk aplikasi menggunakan kerangka kerja pilihan Anda

- Gunakan kerangka kerja, baik LangChain maupun Semantic Kernel, lalu buat ulang aplikasi Anda.

Selamat telah menyelesaikan pelajaran ini 👏.

## Pembelajaran tidak berhenti di sini, lanjutkan Perjalanan

Setelah menyelesaikan pelajaran ini, kunjungi [koleksi Pembelajaran AI Generatif](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan Anda tentang AI Generatif!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->