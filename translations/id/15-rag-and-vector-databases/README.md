# Generasi yang Ditingkatkan dengan Pengambilan (RAG) dan Basis Data Vektor

[![Generasi yang Ditingkatkan dengan Pengambilan (RAG) dan Basis Data Vektor](../../../translated_images/id/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Dalam pelajaran aplikasi pencarian, kita telah mempelajari secara singkat cara mengintegrasikan data Anda sendiri ke dalam Model Bahasa Besar (LLM). Dalam pelajaran ini, kita akan membahas lebih dalam konsep grounding data Anda dalam aplikasi LLM, mekanisme prosesnya, serta metode penyimpanan data, termasuk embedding dan teks.

> **Video Segera Hadir**

## Pendahuluan

Dalam pelajaran ini, kita akan membahas hal-hal berikut:

- Pengantar RAG, apa itu RAG, dan alasan penggunaannya dalam AI (kecerdasan buatan).

- Memahami basis data vektor dan membuatnya untuk aplikasi kita.

- Contoh praktis tentang cara mengintegrasikan RAG ke dalam aplikasi.

## Tujuan Pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mampu:

- Menjelaskan pentingnya RAG dalam pengambilan dan pemrosesan data.

- Menyiapkan aplikasi RAG dan melakukan grounding LLM dengan data Anda

- Mengintegrasikan RAG dan basis data vektor secara efektif dalam aplikasi LLM.

## Skenario Kita: meningkatkan LLM dengan data kita sendiri

Dalam pelajaran ini, kita ingin menambahkan catatan kita sendiri ke dalam startup pendidikan, sehingga chatbot dapat memperoleh lebih banyak informasi tentang berbagai mata pelajaran. Dengan menggunakan catatan yang kita miliki, para pelajar akan dapat belajar lebih baik dan memahami berbagai topik, sehingga mereka lebih mudah mengulang materi untuk ujian. Untuk membuat skenario ini, kita akan menggunakan:

- `Azure OpenAI:` LLM yang akan kita gunakan untuk membuat chatbot

- `AI for beginners' lesson on Neural Networks`: data inilah yang akan menjadi dasar grounding LLM kita

- `Azure AI Search` dan `Azure Cosmos DB:` basis data vektor untuk menyimpan data dan membuat indeks pencarian

Pengguna dapat membuat kuis latihan dan kartu belajar untuk mengulang materi dari catatan mereka, serta merangkum catatan tersebut menjadi ikhtisar yang ringkas. Untuk memulai, mari kita lihat apa itu RAG dan cara kerjanya:

## Generasi yang Ditingkatkan dengan Pengambilan (RAG)

Chatbot yang didukung LLM memproses perintah pengguna untuk menghasilkan respons. Chatbot ini dirancang agar interaktif dan dapat berinteraksi dengan pengguna tentang beragam topik. Namun, responsnya terbatas pada konteks yang diberikan dan data pelatihan dasarnya. Misalnya, batas pengetahuan GPT-4 adalah September 2021, yang berarti GPT-4 tidak memiliki pengetahuan tentang peristiwa yang terjadi setelah periode tersebut. Selain itu, data yang digunakan untuk melatih LLM tidak mencakup informasi rahasia seperti catatan pribadi atau panduan produk perusahaan.

### Cara Kerja (Generasi yang Ditingkatkan dengan Pengambilan) RAG

![ilustrasi yang menunjukkan cara kerja RAG](../../../translated_images/id/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Misalkan Anda ingin menerapkan chatbot yang membuat kuis dari catatan Anda. Anda perlu menghubungkannya ke basis pengetahuan. Di sinilah RAG membantu. RAG bekerja sebagai berikut:

- **Basis pengetahuan:** Sebelum pengambilan, dokumen-dokumen ini perlu dimasukkan dan diproses terlebih dahulu, biasanya dengan memecah dokumen besar menjadi bagian-bagian yang lebih kecil, mengubahnya menjadi embedding teks, lalu menyimpannya di dalam basis data.

- **Kueri Pengguna:** pengguna mengajukan pertanyaan

- **Pengambilan:** Saat pengguna mengajukan pertanyaan, model embedding mengambil informasi yang relevan dari basis pengetahuan kita untuk memberikan konteks tambahan yang akan disertakan dalam perintah.

- **Pembuatan yang Ditingkatkan:** LLM menyempurnakan responsnya berdasarkan data yang diambil. Dengan demikian, respons yang dihasilkan tidak hanya didasarkan pada data prapelatihan, tetapi juga pada informasi relevan dari konteks tambahan. Data yang diambil digunakan untuk meningkatkan respons LLM. LLM kemudian memberikan jawaban atas pertanyaan pengguna.

![Diagram yang menunjukkan arsitektur RAG](../../../translated_images/id/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG menggabungkan pengambil dengan generator: kueri diubah menjadi vektor, dicocokkan dengan indeks dokumen untuk menemukan potongan teks yang relevan, lalu potongan tersebut diberikan sebagai konteks kepada LLM untuk menghasilkan respons. Pengambil dan generator dapat menggunakan model yang berbeda; RAG tidak mengharuskan penggunaan transformer encoder-decoder.

Dua pendekatan untuk mengimplementasikan RAG menurut makalah yang diusulkan: [Generasi yang Ditingkatkan dengan Pengambilan untuk Tugas NLP yang Intensif Pengetahuan (perangkat lunak pemrosesan bahasa alami) Tugas](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) adalah:

- **_RAG-Sequence_** menggunakan dokumen yang diambil untuk memprediksi jawaban terbaik atas kueri pengguna

- **RAG-Token** menggunakan dokumen untuk menghasilkan token berikutnya, lalu mengambil dokumen tersebut untuk menjawab kueri pengguna

### Mengapa menggunakan RAG? 

- **Kekayaan informasi:** memastikan respons teks tetap mutakhir. Dengan demikian, cara ini meningkatkan kinerja pada tugas khusus domain dengan mengakses basis pengetahuan internal.

- Mengurangi fabrikasi dengan memanfaatkan **data yang dapat diverifikasi** dalam basis pengetahuan untuk memberikan konteks bagi kueri pengguna.

- Cara ini **hemat biaya** karena lebih ekonomis dibandingkan menyempurnakan LLM

## Membuat basis pengetahuan

Aplikasi kita didasarkan pada data pribadi kita, yaitu pelajaran Jaringan Neural dari kurikulum AI for Beginners.

### Basis Data Vektor

Tidak seperti basis data tradisional, basis data vektor adalah basis data khusus yang dirancang untuk menyimpan, mengelola, dan mencari vektor embedding. Basis data ini menyimpan representasi numerik dokumen. Mengubah data menjadi embedding numerik memudahkan sistem AI kita memahami dan memproses data.

Karena jumlah token masukan LLM terbatas, kita membagi dokumen menjadi beberapa bagian sebelum membuat embedding. Saat pengguna mengajukan pertanyaan, embedding yang paling mirip dengan kueri digunakan untuk mengidentifikasi potongan teks yang relevan, yang kemudian dikembalikan bersama perintah. Pembagian ini juga mengurangi jumlah token yang dikirim ke LLM sehingga dapat mengurangi biaya.

Beberapa basis data vektor yang populer antara lain Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant, dan DeepLake. Anda dapat membuat model Azure Cosmos DB menggunakan Azure CLI dengan perintah berikut:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Dari teks menjadi embedding

Sebelum menyimpan data, kita perlu mengubahnya menjadi embedding vektor terlebih dahulu. Jika Anda bekerja dengan dokumen besar atau teks panjang, Anda dapat membaginya berdasarkan kueri yang diperkirakan akan diajukan. Pembagian dapat dilakukan pada tingkat kalimat atau paragraf. Karena pembagian mengambil makna dari kata-kata di sekitarnya, Anda dapat menambahkan konteks lain ke suatu bagian, misalnya dengan menambahkan judul dokumen atau menyertakan teks sebelum atau sesudah bagian tersebut. Anda dapat membagi data sebagai berikut:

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

Setelah dibagi, kita dapat membuat embedding teks menggunakan berbagai model embedding. Beberapa model yang dapat digunakan antara lain word2vec, ada-002 dari OpenAI, Azure Computer Vision, dan banyak lagi. Pemilihan model bergantung pada bahasa yang Anda gunakan, jenis konten yang dikodekan (teks/gambar/audio), ukuran masukan yang dapat dikodekan, dan panjang keluaran embedding.

Contoh teks yang dibuat embedding menggunakan model `text-embedding-ada-002` OpenAI adalah:
![embedding dari kata cat](../../../translated_images/id/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Pengambilan dan Pencarian Vektor

Saat pengguna mengajukan pertanyaan, pengambil mengubahnya menjadi vektor menggunakan encoder kueri, lalu mencari vektor relevan dalam indeks pencarian dokumen kita. Setelah itu, kueri dan vektor dokumen diubah menjadi teks, kemudian diteruskan ke LLM.

### Pengambilan

Pengambilan terjadi saat sistem berusaha menemukan dokumen dalam indeks yang memenuhi kriteria pencarian dengan cepat. Tujuan pengambil adalah memperoleh dokumen yang akan digunakan untuk memberikan konteks dan melakukan grounding LLM dengan data Anda.

Ada beberapa cara untuk melakukan pencarian dalam basis data kita, seperti:

- **Pencarian kata kunci** - digunakan untuk pencarian teks

- **Pencarian vektor** - mengubah dokumen dari teks menjadi representasi vektor menggunakan model embedding, sehingga memungkinkan **pencarian semantik** berdasarkan makna kata. Pengambilan dilakukan dengan mencari dokumen yang representasi vektornya paling dekat dengan pertanyaan pengguna.

- **Hibrida** - gabungan pencarian kata kunci dan pencarian vektor.

Salah satu tantangan dalam pengambilan muncul ketika tidak ada respons yang mirip dengan kueri di dalam basis data. Sistem akan mengembalikan informasi terbaik yang dapat ditemukan. Namun, Anda dapat menggunakan strategi seperti menetapkan jarak maksimum untuk relevansi atau menggunakan pencarian hibrida yang menggabungkan pencarian kata kunci dan vektor. Dalam pelajaran ini kita akan menggunakan pencarian hibrida, yaitu gabungan pencarian vektor dan kata kunci. Kita akan menyimpan data dalam dataframe dengan kolom yang berisi potongan teks dan embedding.

### Kemiripan Vektor

Pengambil akan mencari embedding yang berdekatan dalam basis pengetahuan—tetangga terdekat—karena embedding tersebut mewakili teks yang serupa. Dalam skenario ini, saat pengguna mengirimkan kueri, kueri tersebut terlebih dahulu dibuat embedding, lalu dicocokkan dengan embedding serupa. Ukuran yang paling umum digunakan untuk membandingkan kemiripan vektor adalah kemiripan kosinus, yang didasarkan pada sudut antara dua vektor.

Metrik lain yang dapat digunakan untuk mengukur kemiripan meliputi jarak Euclidean, yaitu garis lurus antara ujung-ujung vektor, dan hasil kali titik, yang mengukur jumlah hasil kali elemen-elemen yang bersesuaian dalam dua vektor.

### Indeks pencarian

Untuk melakukan pengambilan, kita perlu membuat indeks pencarian untuk basis pengetahuan sebelum melakukan pencarian. Indeks akan menyimpan embedding dan dapat mengambil potongan yang paling mirip dengan cepat, bahkan dalam basis data yang besar. Kita dapat membuat indeks secara lokal menggunakan:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Pemeringkatan ulang

Setelah membuat kueri ke basis data, Anda mungkin perlu mengurutkan hasil dari yang paling relevan. LLM pemeringkat ulang memanfaatkan Machine Learning untuk meningkatkan relevansi hasil pencarian dengan mengurutkannya mulai dari yang paling relevan. Dengan Azure AI Search, pemeringkatan ulang dilakukan secara otomatis menggunakan pemeringkat semantik. Contoh cara kerja pemeringkatan ulang menggunakan tetangga terdekat:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Latihan opsional: tolak pertanyaan yang tidak didukung oleh kutipan sumber

Indeks di atas menggunakan jarak Euclidean default: **jarak yang lebih kecil lebih baik**. `kneighbors` tetap mengembalikan kutipan terdekat meskipun tidak ada yang menjawab pertanyaan. Cobalah menetapkan jarak maksimum sebelum menggunakan kutipan tersebut:

1. Buat set kalibrasi berlabel yang berisi beberapa pertanyaan yang jawabannya terdapat dalam data pelajaran, seperti "Jenis klasifikasi apa yang dilakukan perceptron?" dan "Kerangka kerja jaringan neural apa saja yang dibahas?", serta beberapa pertanyaan yang jawabannya sengaja tidak tersedia, seperti "Apa ibu kota Jepang?" dan "Bagaimana cara membuat roti sourdough?" Periksa kutipan sumber untuk memastikan labelnya.
2. Buat embedding untuk setiap pertanyaan menggunakan `create_embeddings`, kueri `nbrs.kneighbors([query_vector])`, dan catat jarak terdekat (`distances[0][0]`) beserta labelnya. Bandingkan jarak tersebut dan pilih nilai maksimum dari contoh berlabel ini; mungkin ada tumpang tindih, jadi pertimbangkan baik pertanyaan yang jawabannya tersedia tetapi ditolak maupun pertanyaan yang jawabannya tidak tersedia tetapi diterima.
3. Uji nilai maksimum yang dipilih pada pertanyaan lain yang jawabannya tersedia maupun yang tidak tersedia dan tidak digunakan untuk kalibrasi. Periksa kutipan yang diambil dan bandingkan keputusannya dengan label. Jika hasilnya buruk, tinjau kembali set kalibrasi dan lakukan evaluasi lagi pada pertanyaan baru yang disisihkan.
4. Sebagai pengembangan chatbot di bawah ini, pasangkan setiap jarak yang dikembalikan dengan indeksnya dan sertakan hanya bagian yang jaraknya **kurang dari atau sama dengan** nilai maksimum Anda. Jika tidak ada bagian yang memenuhi syarat, tampilkan pesan seperti "Dokumen yang diberikan tidak memuat bukti yang cukup untuk menjawab pertanyaan ini." sebelum memanggil model. Jika ada, gunakan hanya bagian yang memenuhi syarat sebagai konteks.

Jarak adalah heuristik, bukan bukti bahwa suatu kutipan menjawab pertanyaan. Kalibrasi ulang nilai maksimum jika korpus atau embedding berubah; jangan gunakan kembali ambang batas dari metrik jarak atau kemiripan yang berbeda.

## Menggabungkan semuanya

Langkah terakhir adalah menambahkan LLM ke dalam proses agar kita dapat memperoleh respons yang didasarkan pada data kita. Kita dapat mengimplementasikannya sebagai berikut:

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
        model="gpt-6-luna",
        max_output_tokens=800,
        reasoning={"effort": "none"},
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Mengevaluasi aplikasi kita

### Metrik Evaluasi

- Kualitas respons yang diberikan, untuk memastikan respons terdengar alami, lancar, dan menyerupai bahasa manusia

- Grounding data: mengevaluasi apakah respons berasal dari dokumen yang diberikan

- Relevansi: mengevaluasi apakah respons sesuai dan berkaitan dengan pertanyaan yang diajukan

- Kelancaran - apakah respons masuk akal secara tata bahasa

## Kasus Penggunaan RAG (Generasi yang Ditingkatkan dengan Pengambilan) dan basis data vektor

Ada banyak kasus penggunaan yang dapat meningkatkan aplikasi Anda dengan RAG, seperti:

- Tanya Jawab: melakukan grounding data perusahaan Anda pada obrolan yang dapat digunakan karyawan untuk mengajukan pertanyaan.

- Sistem Rekomendasi: Anda dapat membuat sistem yang mencocokkan item dengan nilai kemiripan tertinggi, misalnya film, restoran, dan lainnya.

- Layanan chatbot: Anda dapat menyimpan riwayat obrolan dan mempersonalisasi percakapan berdasarkan data pengguna.

- Pencarian gambar berdasarkan embedding vektor, berguna untuk pengenalan gambar dan deteksi anomali.

## Ringkasan

Pelajaran ini membahas dasar-dasar RAG, mulai dari menambahkan data ke aplikasi hingga memproses kueri dan menghasilkan respons. Kerangka kerja seperti Semantic Kernel dan LangChain dapat membantu mengatur pipeline pengambilan. Jika aplikasi Anda memerlukan agen untuk memilih kapan mengambil informasi atau memanggil alat lain, lanjutkan ke [Pelajaran 17: Membangun agen AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), yang menggunakan Microsoft Agent Framework dan Microsoft Foundry.

## Tugas

Untuk melanjutkan pembelajaran tentang Generasi yang Ditingkatkan dengan Pengambilan (RAG) Anda dapat membuat:

- Buat antarmuka front-end untuk aplikasi menggunakan kerangka kerja pilihan Anda

- Gunakan kerangka kerja LangChain atau Semantic Kernel, lalu buat ulang aplikasi Anda.

Selamat telah menyelesaikan pelajaran ini 👏.

## Pembelajaran tidak berhenti sampai di sini, lanjutkan perjalanan Anda

Setelah menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan AI Generatif Anda!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->