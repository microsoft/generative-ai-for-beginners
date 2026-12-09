# Penjanaan Diperkaya dengan Pengambilan Semula (RAG) dan Pangkalan Data Vektor

[![Penjanaan Diperkaya dengan Pengambilan Semula (RAG) dan Pangkalan Data Vektor](../../../translated_images/ms/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Dalam pelajaran aplikasi carian, kita telah mempelajari secara ringkas cara mengintegrasikan data anda sendiri ke dalam Model Bahasa Besar (LLM). Dalam pelajaran ini, kita akan mendalami konsep pembumian data anda dalam aplikasi LLM, mekanisme proses tersebut dan kaedah menyimpan data, termasuk pembenaman dan teks.

> **Video Akan Datang**

## Pengenalan

Dalam pelajaran ini kita akan membincangkan perkara berikut:

- Pengenalan kepada RAG, maksudnya dan sebab ia digunakan dalam AI (kecerdasan buatan).

- Memahami maksud pangkalan data vektor dan mencipta satu untuk aplikasi kita.

- Contoh praktikal tentang cara mengintegrasikan RAG ke dalam aplikasi.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan dapat:

- Menjelaskan kepentingan RAG dalam pengambilan dan pemprosesan data.

- Menyediakan aplikasi RAG dan membumikan LLM dengan data anda

- Mengintegrasikan RAG dan pangkalan data vektor secara berkesan dalam aplikasi LLM.

## Senario Kita: mempertingkatkan LLM kita dengan data kita sendiri

Untuk pelajaran ini, kita mahu menambahkan nota kita sendiri ke dalam syarikat pemula pendidikan, supaya chatbot boleh mendapatkan lebih banyak maklumat tentang mata pelajaran yang berbeza. Dengan menggunakan nota yang kita miliki, pelajar akan dapat belajar dengan lebih baik dan memahami pelbagai topik, sekali gus memudahkan mereka mengulang kaji untuk peperiksaan. Untuk mencipta senario kita, kita akan menggunakan:

- `Azure OpenAI:` LLM yang akan kita gunakan untuk mencipta chatbot kita

- `AI for beginners' lesson on Neural Networks`: ini akan menjadi data yang digunakan untuk membumikan LLM kita

- pangkalan data vektor `Azure AI Search` dan `Azure Cosmos DB:` untuk menyimpan data kita dan mencipta indeks carian

Pengguna akan dapat mencipta kuiz latihan dan kad imbasan ulang kaji daripada nota mereka serta meringkaskan nota tersebut menjadi ringkasan yang padat. Untuk bermula, mari kita lihat maksud RAG dan cara ia berfungsi:

## Penjanaan Diperkaya dengan Pengambilan Semula (RAG)

Chatbot yang dikuasakan oleh LLM memproses gesaan pengguna untuk menjana respons. Chatbot ini direka bentuk untuk berinteraksi dan berbual dengan pengguna tentang pelbagai topik. Walau bagaimanapun, responsnya terhad kepada konteks yang diberikan dan data latihan asasnya. Contohnya, tarikh akhir pengetahuan GPT-4 ialah September 2021, bermakna ia tidak mempunyai pengetahuan tentang peristiwa yang berlaku selepas tempoh tersebut. Selain itu, data yang digunakan untuk melatih LLM tidak merangkumi maklumat sulit seperti nota peribadi atau manual produk syarikat.

### Cara RAG (Penjanaan Diperkaya dengan Pengambilan Semula) berfungsi

![lukisan yang menunjukkan cara RAG berfungsi](../../../translated_images/ms/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Andaikan anda mahu menggunakan chatbot yang mencipta kuiz daripada nota anda, anda memerlukan sambungan kepada pangkalan pengetahuan. Di sinilah RAG membantu. RAG berfungsi seperti berikut:

- **Pangkalan pengetahuan:** Sebelum maklumat diperoleh semula, dokumen ini perlu dimasukkan dan dipraproses, biasanya dengan memecahkan dokumen besar kepada bahagian yang lebih kecil, menukarkannya kepada pembenaman teks dan menyimpannya dalam pangkalan data.

- **Pertanyaan Pengguna:** pengguna mengemukakan soalan

- **Pengambilan Semula:** Apabila pengguna mengemukakan soalan, model pembenaman mendapatkan maklumat yang berkaitan daripada pangkalan pengetahuan kita untuk memberikan lebih banyak konteks yang akan dimasukkan ke dalam gesaan.

- **Penjanaan Diperkaya:** LLM mempertingkatkan responsnya berdasarkan data yang diperoleh semula. Hal ini membolehkan respons yang dijana bukan sahaja berasaskan data pralatihan, tetapi juga maklumat berkaitan daripada konteks yang ditambahkan. Data yang diperoleh semula digunakan untuk memperkaya respons LLM. LLM kemudian memberikan jawapan kepada soalan pengguna.

![Rajah yang menunjukkan seni bina RAG](../../../translated_images/ms/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG menggabungkan pengambil semula dengan penjana: pertanyaan ditukarkan menjadi vektor, dipadankan dengan indeks dokumen untuk mencari bahagian teks yang berkaitan, dan bahagian tersebut diberikan sebagai konteks kepada LLM yang menjana respons. Pengambil semula dan penjana mungkin menggunakan model yang berbeza; RAG tidak memerlukan pengubah pengekod-penyahkod.

Dua pendekatan untuk melaksanakan RAG menurut kertas kerja yang dicadangkan: [Penjanaan Diperkaya dengan Pengambilan Semula untuk Tugasan NLP (perisian pemprosesan bahasa semula jadi) yang Intensif Pengetahuan](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) ialah:

- **_RAG-Sequence_** menggunakan dokumen yang diperoleh semula untuk meramalkan jawapan terbaik yang mungkin bagi pertanyaan pengguna

- **RAG-Token** menggunakan dokumen untuk menjana token seterusnya, kemudian mendapatkannya semula untuk menjawab pertanyaan pengguna

### Mengapa menggunakan RAG? 

- **Kekayaan maklumat:** memastikan respons teks sentiasa terkini. Oleh itu, ia meningkatkan prestasi bagi tugasan khusus domain dengan mengakses pangkalan pengetahuan dalaman.

- Mengurangkan reka cipta maklumat dengan menggunakan **data yang boleh disahkan** dalam pangkalan pengetahuan untuk memberikan konteks kepada pertanyaan pengguna.

- Ia **menjimatkan kos** kerana lebih ekonomik berbanding penalaan halus LLM

## Mencipta pangkalan pengetahuan

Aplikasi kita berasaskan data peribadi kita, iaitu pelajaran Neural Network daripada kurikulum AI for Beginners.

### Pangkalan Data Vektor

Tidak seperti pangkalan data tradisional, pangkalan data vektor ialah pangkalan data khusus yang direka untuk menyimpan, mengurus dan mencari vektor terbenam. Pangkalan data ini menyimpan perwakilan berangka bagi dokumen. Memecahkan data kepada pembenaman berangka memudahkan sistem AI kita memahami dan memproses data tersebut.

Oleh sebab LLM mempunyai had bilangan token input, kita membahagikan dokumen kepada beberapa bahagian sebelum membenamkannya. Apabila pengguna mengemukakan soalan, pembenaman yang paling serupa dengan pertanyaan mengenal pasti bahagian teks yang berkaitan, yang kemudian dikembalikan bersama gesaan. Pembahagian juga mengurangkan bilangan token yang dihantar kepada LLM, lalu dapat mengurangkan kos.

Antara pangkalan data vektor yang popular termasuk Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant dan DeepLake. Anda boleh mencipta model Azure Cosmos DB menggunakan Azure CLI dengan arahan berikut:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Daripada teks kepada pembenaman

Sebelum menyimpan data kita, kita perlu menukarkannya kepada pembenaman vektor terlebih dahulu. Jika anda bekerja dengan dokumen besar atau teks yang panjang, anda boleh membahagikannya berdasarkan pertanyaan yang dijangkakan. Pembahagian boleh dilakukan pada peringkat ayat atau perenggan. Memandangkan pembahagian memperoleh makna daripada perkataan di sekelilingnya, anda boleh menambahkan konteks lain pada sesuatu bahagian, contohnya dengan menambahkan tajuk dokumen atau memasukkan teks sebelum atau selepas bahagian tersebut. Anda boleh membahagikan data seperti berikut:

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

Setelah dibahagikan, kita boleh membenamkan teks menggunakan model pembenaman yang berbeza. Antara model yang boleh digunakan ialah word2vec, ada-002 oleh OpenAI, Azure Computer Vision dan banyak lagi. Pemilihan model bergantung pada bahasa yang anda gunakan, jenis kandungan yang dikodkan (teks/imej/audio), saiz input yang boleh dikodkannya dan panjang output pembenaman.

Contoh teks terbenam menggunakan model `text-embedding-ada-002` OpenAI ialah:
![pembenaman perkataan kucing](../../../translated_images/ms/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Pengambilan Semula dan Carian Vektor

Apabila pengguna mengemukakan soalan, pengambil semula menukarkannya kepada vektor menggunakan pengekod pertanyaan, kemudian mencari vektor yang berkaitan dalam dokumen melalui indeks carian dokumen kita. Setelah selesai, pengambil semula menukarkan vektor input dan vektor dokumen kepada teks lalu menghantarnya melalui LLM.

### Pengambilan Semula

Pengambilan semula berlaku apabila sistem cuba mencari dengan pantas dokumen dalam indeks yang memenuhi kriteria carian. Matlamat pengambil semula adalah untuk mendapatkan dokumen yang akan digunakan bagi memberikan konteks dan membumikan LLM dengan data anda.

Terdapat beberapa cara untuk melakukan carian dalam pangkalan data kita, seperti:

- **Carian kata kunci** - digunakan untuk carian teks

- **Carian vektor** - menukarkan dokumen daripada teks kepada perwakilan vektor menggunakan model pembenaman, lalu membolehkan **carian semantik** berdasarkan makna perkataan. Pengambilan semula dilakukan dengan membuat pertanyaan terhadap dokumen yang perwakilan vektornya paling hampir dengan soalan pengguna.

- **Hibrid** - gabungan carian kata kunci dan carian vektor.

Cabaran pengambilan semula timbul apabila tiada respons yang serupa dengan pertanyaan dalam pangkalan data. Sistem kemudian akan mengembalikan maklumat terbaik yang dapat diperoleh. Walau bagaimanapun, anda boleh menggunakan taktik seperti menetapkan jarak maksimum untuk perkaitan atau menggunakan carian hibrid yang menggabungkan carian kata kunci dan vektor. Dalam pelajaran ini kita akan menggunakan carian hibrid, iaitu gabungan carian vektor dan kata kunci. Kita akan menyimpan data dalam bingkai data dengan lajur yang mengandungi bahagian teks serta pembenaman.

### Keserupaan Vektor

Pengambil semula akan mencari pembenaman yang berdekatan—jiran terdekat—dalam pangkalan data pengetahuan kerana pembenaman tersebut mewakili teks yang serupa. Dalam senario ini, apabila pengguna menghantar pertanyaan, pertanyaan itu terlebih dahulu dibenamkan, kemudian dipadankan dengan pembenaman yang serupa. Ukuran yang paling lazim digunakan untuk membandingkan keserupaan vektor ialah keserupaan kosinus, yang berasaskan sudut antara dua vektor.

Metrik lain yang boleh digunakan untuk mengukur keserupaan termasuk jarak Euclidean, iaitu garis lurus antara hujung vektor, dan hasil darab titik, yang mengukur jumlah hasil darab unsur sepadan dalam dua vektor.

### Indeks carian

Semasa melakukan pengambilan semula, kita perlu membina indeks carian untuk pangkalan pengetahuan sebelum menjalankan carian. Indeks menyimpan pembenaman kita dan dapat mendapatkan semula bahagian yang paling serupa dengan pantas, walaupun dalam pangkalan data yang besar. Kita boleh mencipta indeks secara setempat menggunakan:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Penarafan semula

Setelah membuat pertanyaan kepada pangkalan data, anda mungkin perlu menyusun hasil mengikut kerelevanan. LLM penarafan semula menggunakan Pembelajaran Mesin untuk meningkatkan kerelevanan hasil carian dengan menyusunnya daripada yang paling relevan. Dengan menggunakan Azure AI Search, penarafan semula dilakukan secara automatik menggunakan pemeringkat semula semantik. Contoh cara penarafan semula berfungsi menggunakan jiran terdekat:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Latihan pilihan: tolak soalan tanpa petikan sokongan

Indeks di atas menggunakan jarak Euclidean lalai: **jarak yang lebih kecil adalah lebih baik**. `kneighbors` masih mengembalikan petikan yang paling hampir walaupun tiada satu pun yang menjawab soalan. Cuba tetapkan jarak maksimum sebelum menggunakan petikan tersebut:

1. Sediakan set kalibrasi berlabel dengan beberapa soalan yang dijawab oleh data pelajaran, seperti "Apakah jenis pengelasan yang dilakukan oleh perceptron?" dan "Rangka kerja rangkaian neural yang manakah dibincangkan?", serta beberapa soalan yang sengaja tidak disokong, seperti "Apakah ibu negara Jepun?" dan "Bagaimanakah cara membakar roti masam?" Semak petikan sumber untuk mengesahkan label.
2. Benamkan setiap soalan dengan `create_embeddings`, buat pertanyaan kepada `nbrs.kneighbors([query_vector])` dan catat jarak terdekat (`distances[0][0]`) bersama labelnya. Bandingkan jarak tersebut dan pilih nilai maksimum daripada contoh berlabel ini; mungkin terdapat pertindihan, jadi pertimbangkan kedua-dua soalan yang disokong tetapi ditolak dan soalan yang tidak disokong tetapi diterima.
3. Uji nilai maksimum yang dipilih pada soalan disokong dan tidak disokong yang berasingan dan tidak digunakan untuk kalibrasi. Periksa petikan yang diperoleh semula dan bandingkan keputusan dengan label. Jika hasilnya kurang baik, semak semula set kalibrasi dan nilai sekali lagi menggunakan soalan baharu yang diketepikan.
4. Sebagai peluasan kepada chatbot di bawah, padankan setiap jarak yang dikembalikan dengan indeksnya dan masukkan hanya bahagian yang jaraknya **kurang daripada atau sama dengan** nilai maksimum anda. Jika tiada bahagian yang melepasi syarat, kembalikan mesej seperti "Dokumen yang diberikan tidak mengandungi bukti yang mencukupi untuk menjawab soalan ini." sebelum memanggil model. Jika tidak, gunakan hanya bahagian yang melepasi syarat sebagai konteks.

Jarak ialah heuristik, bukannya bukti bahawa sesuatu petikan menjawab soalan. Kalibrasi semula nilai maksimum jika korpus atau pembenaman berubah; jangan gunakan semula ambang daripada metrik jarak atau keserupaan yang berbeza.

## Menggabungkan semuanya

Langkah terakhir ialah menambahkan LLM kita supaya kita boleh mendapatkan respons yang dibumikan dengan data kita. Kita boleh melaksanakannya seperti berikut:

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

## Menilai aplikasi kita

### Metrik Penilaian

- Kualiti respons yang diberikan, bagi memastikan bunyinya semula jadi, lancar dan seperti manusia

- Pembumian data: menilai sama ada respons yang diberikan bersumberkan dokumen yang disediakan

- Perkaitan: menilai sama ada respons sepadan dan berkaitan dengan soalan yang ditanya

- Kelancaran - sama ada respons itu gramatis

## Kes Penggunaan RAG (Penjanaan Diperkaya dengan Pengambilan Semula) dan pangkalan data vektor

Terdapat banyak kes penggunaan yang membolehkan RAG mempertingkatkan aplikasi anda, seperti:

- Soal Jawab: membumikan data syarikat anda dalam sembang yang boleh digunakan oleh pekerja untuk mengemukakan soalan.

- Sistem Pengesyoran: anda boleh mencipta sistem yang memadankan nilai yang paling serupa, contohnya filem, restoran dan banyak lagi.

- Perkhidmatan chatbot: anda boleh menyimpan sejarah sembang dan memperibadikan perbualan berdasarkan data pengguna.

- Carian imej berdasarkan pembenaman vektor, berguna untuk pengecaman imej dan pengesanan anomali.

## Ringkasan

Pelajaran ini merangkumi asas RAG, daripada menambahkan data pada aplikasi anda hingga memproses pertanyaan dan menjana respons. Rangka kerja seperti Semantic Kernel dan LangChain dapat membantu menyusun saluran paip pengambilan semula. Jika aplikasi anda memerlukan ejen untuk memilih masa mendapatkan semula maklumat atau memanggil alat lain, teruskan dengan [Pelajaran 17: Membina ejen AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), yang menggunakan Microsoft Agent Framework dan Microsoft Foundry.

## Tugasan

Untuk meneruskan pembelajaran tentang Penjanaan Diperkaya dengan Pengambilan Semula (RAG), anda boleh membina:

- Bina bahagian hadapan untuk aplikasi menggunakan rangka kerja pilihan anda

- Gunakan rangka kerja, sama ada LangChain atau Semantic Kernel, dan cipta semula aplikasi anda.

Tahniah kerana telah melengkapkan pelajaran ini 👏.

## Pembelajaran tidak terhenti di sini, teruskan perjalanan anda

Setelah melengkapkan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan AI Generatif anda!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->