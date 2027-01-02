# Penjanaan Diperkaya dengan Pengambilan (RAG) dan Pangkalan Data Vektor

[![Penjanaan Diperkaya dengan Pengambilan (RAG) dan Pangkalan Data Vektor](../../../translated_images/ms/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Dalam pelajaran aplikasi carian, kita telah mempelajari secara ringkas cara mengintegrasikan data anda sendiri ke dalam Model Bahasa Besar (LLM). Dalam pelajaran ini, kita akan mendalami konsep membumikan data anda dalam aplikasi LLM, mekanisme proses tersebut dan kaedah menyimpan data, termasuk embedding dan teks.

> **Video Akan Datang**

## Pengenalan

Dalam pelajaran ini, kita akan membincangkan perkara berikut:

- Pengenalan kepada RAG, maksudnya dan sebab ia digunakan dalam kecerdasan buatan (kecerdasan buatan).

- Memahami maksud pangkalan data vektor dan menciptanya untuk aplikasi kita.

- Contoh praktikal tentang cara mengintegrasikan RAG ke dalam aplikasi.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan dapat:

- Menjelaskan kepentingan RAG dalam pengambilan dan pemprosesan data.

- Menyediakan aplikasi RAG dan membumikan LLM dengan data anda

- Mengintegrasikan RAG dan pangkalan data vektor dengan berkesan dalam aplikasi LLM.

## Senario Kita: menambah baik LLM kita dengan data sendiri

Untuk pelajaran ini, kita ingin menambahkan nota sendiri ke dalam syarikat pemula pendidikan, yang membolehkan chatbot mendapatkan lebih banyak maklumat tentang pelbagai mata pelajaran. Dengan menggunakan nota yang ada, pelajar dapat belajar dengan lebih baik dan memahami pelbagai topik, sekali gus memudahkan mereka membuat ulang kaji untuk peperiksaan. Untuk membina senario kita, kita akan menggunakan:

- `Azure OpenAI:` LLM yang akan kita gunakan untuk mencipta chatbot

- `AI for beginners' lesson on Neural Networks`: inilah data yang akan kita gunakan untuk membumikan LLM

- `Azure AI Search` dan `Azure Cosmos DB:` pangkalan data vektor untuk menyimpan data dan mencipta indeks carian

Pengguna dapat mencipta kuiz latihan dan kad imbas ulang kaji daripada nota mereka, serta meringkaskan nota tersebut menjadi gambaran keseluruhan yang ringkas. Untuk bermula, mari kita lihat maksud RAG dan cara ia berfungsi:

## Penjanaan Diperkaya dengan Pengambilan (RAG)

Chatbot berkuasa LLM memproses gesaan pengguna untuk menjana respons. Chatbot ini direka bentuk untuk berinteraksi dengan pengguna tentang pelbagai topik. Walau bagaimanapun, responsnya terhad kepada konteks yang diberikan dan data latihan asasnya. Contohnya, pengetahuan GPT-4 terhenti pada September 2021, bermakna ia tidak mengetahui peristiwa yang berlaku selepas tempoh tersebut. Selain itu, data yang digunakan untuk melatih LLM tidak merangkumi maklumat sulit seperti nota peribadi atau manual produk syarikat.

### Cara RAG (Penjanaan Diperkaya dengan Pengambilan) berfungsi

![rajah yang menunjukkan cara RAG berfungsi](../../../translated_images/ms/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Katakan anda ingin menggunakan chatbot yang mencipta kuiz daripada nota anda; anda memerlukan sambungan kepada pangkalan pengetahuan. Di sinilah RAG membantu. RAG beroperasi seperti berikut:

- **Pangkalan pengetahuan:** Sebelum mendapatkan semula dokumen ini, dokumen tersebut perlu dimasukkan dan dipraproses, biasanya dengan memecahkan dokumen besar kepada cebisan yang lebih kecil, menukarkannya kepada embedding teks dan menyimpannya dalam pangkalan data.

- **Pertanyaan pengguna:** pengguna mengajukan soalan

- **Pengambilan:** Apabila pengguna mengajukan soalan, model embedding mendapatkan maklumat yang berkaitan daripada pangkalan pengetahuan kita untuk memberikan lebih banyak konteks yang akan dimasukkan ke dalam gesaan.

- **Penjanaan Diperkaya:** LLM menambah baik responsnya berdasarkan data yang diperoleh. Ini membolehkan respons yang dijana bukan sahaja berdasarkan data pralatihan, malah turut merangkumi maklumat berkaitan daripada konteks tambahan. Data yang diperoleh digunakan untuk memperkaya respons LLM. LLM kemudiannya memberikan jawapan kepada soalan pengguna.

![Rajah yang menunjukkan seni bina RAG](../../../translated_images/ms/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG menggabungkan pengambil dengan penjana: pertanyaan ditukar menjadi vektor, dipadankan dengan indeks dokumen untuk mencari cebisan teks yang berkaitan, kemudian cebisan tersebut diberikan sebagai konteks kepada LLM yang menjana respons. Pengambil dan penjana mungkin menggunakan model yang berbeza; RAG tidak memerlukan transformer pengekod-penyahkod.

Dua pendekatan untuk melaksanakan RAG menurut kertas kerja yang dicadangkan: [Penjanaan Diperkaya dengan Pengambilan untuk Tugas NLP Intensif Pengetahuan (perisian pemprosesan bahasa semula jadi) Tugas](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) adalah:

- **_RAG-Sequence_** menggunakan dokumen yang diperoleh untuk meramalkan jawapan terbaik yang mungkin bagi pertanyaan pengguna

- **RAG-Token** menggunakan dokumen untuk menjana token seterusnya, kemudian mendapatkannya semula untuk menjawab pertanyaan pengguna

### Mengapa menggunakan RAG? 

- **Kekayaan maklumat:** memastikan respons teks sentiasa terkini dan semasa. Oleh itu, kaedah ini meningkatkan prestasi bagi tugas khusus domain dengan mengakses pangkalan pengetahuan dalaman.

- Mengurangkan rekaan maklumat dengan menggunakan **data yang boleh disahkan** dalam pangkalan pengetahuan untuk memberikan konteks kepada pertanyaan pengguna.

- Ia **menjimatkan kos** kerana lebih ekonomik berbanding penalaan halus LLM

## Mencipta pangkalan pengetahuan

Aplikasi kita berasaskan data peribadi, iaitu pelajaran Rangkaian Neural daripada kurikulum AI untuk Pemula.

### Pangkalan Data Vektor

Tidak seperti pangkalan data tradisional, pangkalan data vektor ialah pangkalan data khusus yang direka untuk menyimpan, mengurus dan mencari vektor terbenam. Pangkalan data ini menyimpan perwakilan berangka bagi dokumen. Menukarkan data kepada embedding berangka memudahkan sistem AI kita memahami dan memproses data tersebut.

Oleh sebab LLM mempunyai had bilangan token input, kita memecahkan dokumen kepada cebisan sebelum membuat embedding. Apabila pengguna mengajukan soalan, embedding yang paling serupa dengan pertanyaan mengenal pasti cebisan teks yang berkaitan, lalu cebisan tersebut dikembalikan bersama gesaan. Pembahagian kepada cebisan juga mengurangkan bilangan token yang dihantar kepada LLM dan oleh itu dapat mengurangkan kos.

Antara pangkalan data vektor yang popular termasuk Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant dan DeepLake. Anda boleh mencipta model Azure Cosmos DB menggunakan Azure CLI dengan perintah berikut:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Daripada teks kepada embedding

Sebelum menyimpan data, kita perlu menukarkannya kepada embedding vektor. Jika anda bekerja dengan dokumen besar atau teks panjang, anda boleh membahagikannya kepada cebisan berdasarkan pertanyaan yang dijangkakan. Pembahagian boleh dilakukan pada peringkat ayat atau perenggan. Oleh sebab pembahagian kepada cebisan mengambil makna daripada perkataan di sekelilingnya, anda boleh menambahkan konteks lain pada cebisan, contohnya dengan menambahkan tajuk dokumen atau memasukkan teks sebelum atau selepas cebisan. Anda boleh membahagikan data seperti berikut:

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

Selepas dibahagikan kepada cebisan, kita boleh membuat embedding teks menggunakan pelbagai model embedding. Antara model yang boleh digunakan termasuk word2vec, ada-002 daripada OpenAI, Azure Computer Vision dan banyak lagi. Pemilihan model bergantung pada bahasa yang digunakan, jenis kandungan yang dikodkan (teks/imej/audio), saiz input yang boleh dikodkan dan panjang output embedding.

Contoh teks yang dibuat embedding menggunakan model OpenAI `text-embedding-ada-002` ialah:
![embedding bagi perkataan cat](../../../translated_images/ms/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Carian Pengambilan dan Vektor

Apabila pengguna mengajukan soalan, pengambil menukarkannya kepada vektor menggunakan pengekod pertanyaan, kemudian mencari vektor berkaitan dalam dokumen melalui indeks carian dokumen kita. Setelah selesai, ia menukarkan kedua-dua vektor input dan vektor dokumen kepada teks, lalu menghantarnya melalui LLM.

### Pengambilan

Pengambilan berlaku apabila sistem cuba mencari dokumen daripada indeks yang memenuhi kriteria carian dengan pantas. Matlamat pengambil adalah untuk mendapatkan dokumen yang akan digunakan bagi memberikan konteks dan membumikan LLM dengan data anda.

Terdapat beberapa cara untuk melakukan carian dalam pangkalan data kita, seperti:

- **Carian kata kunci** - digunakan untuk carian teks

- **Carian vektor** - menukarkan dokumen daripada teks kepada perwakilan vektor menggunakan model embedding, sekali gus membolehkan **carian semantik** berdasarkan makna perkataan. Pengambilan dilakukan dengan membuat pertanyaan pada dokumen yang perwakilan vektornya paling hampir dengan soalan pengguna.

- **Hibrid** - gabungan carian kata kunci dan carian vektor.

Cabaran pengambilan timbul apabila tiada respons yang serupa dengan pertanyaan dalam pangkalan data. Sistem akan mengembalikan maklumat terbaik yang dapat ditemuinya. Walau bagaimanapun, anda boleh menggunakan taktik seperti menetapkan jarak maksimum untuk kerelevanan atau menggunakan carian hibrid yang menggabungkan carian kata kunci dan vektor. Dalam pelajaran ini, kita akan menggunakan carian hibrid, iaitu gabungan carian vektor dan kata kunci. Kita akan menyimpan data dalam bingkai data dengan lajur yang mengandungi cebisan serta embedding.

### Persamaan Vektor

Pengambil akan mencari embedding yang berdekatan antara satu sama lain—jiran terdekat—dalam pangkalan data pengetahuan kerana embedding tersebut mewakili teks yang serupa. Dalam senario ini, apabila pengguna menghantar pertanyaan, pertanyaan itu mula-mula dibuat embedding, kemudian dipadankan dengan embedding yang serupa. Ukuran paling lazim untuk membandingkan persamaan vektor ialah persamaan kosinus, yang berdasarkan sudut antara dua vektor.

Metrik lain yang boleh digunakan untuk mengukur persamaan termasuk jarak Euclid, iaitu garis lurus antara hujung vektor, dan hasil darab titik, yang mengukur jumlah hasil darab unsur sepadan dalam dua vektor.

### Indeks carian

Semasa melakukan pengambilan, kita perlu membina indeks carian untuk pangkalan pengetahuan sebelum melakukan carian. Indeks menyimpan embedding kita dan dapat mendapatkan cebisan yang paling serupa dengan pantas, walaupun dalam pangkalan data yang besar. Kita boleh mencipta indeks secara setempat menggunakan:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Penarafan semula

Selepas membuat pertanyaan pada pangkalan data, anda mungkin perlu menyusun hasil mengikut kerelevanan. LLM penarafan semula menggunakan Pembelajaran Mesin untuk meningkatkan kerelevanan hasil carian dengan menyusunnya daripada yang paling relevan. Dengan Azure AI Search, penarafan semula dilakukan secara automatik menggunakan pemeringkat semula semantik. Contoh cara penarafan semula berfungsi menggunakan jiran terdekat:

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

Indeks di atas menggunakan jarak Euclid lalai: **jarak yang lebih kecil adalah lebih baik**. `kneighbors` tetap mengembalikan petikan yang paling hampir walaupun tiada satu pun yang menjawab soalan. Cuba tetapkan jarak maksimum sebelum menggunakan petikan tersebut:

1. Bina set penentukuran berlabel dengan beberapa soalan yang dijawab oleh data pelajaran, seperti "Apakah jenis pengelasan yang dilakukan oleh perceptron?" dan "Rangka kerja rangkaian neural yang manakah dibincangkan?", serta beberapa soalan yang sengaja tidak disokong, seperti "Apakah ibu negara Jepun?" dan "Bagaimanakah cara membakar roti masam?" Semak petikan sumber untuk mengesahkan label.
2. Buat embedding bagi setiap soalan menggunakan `create_embeddings`, buat pertanyaan `nbrs.kneighbors([query_vector])`dan catat jarak terdekat (`distances[0][0]`) berserta labelnya. Bandingkan jarak tersebut dan pilih nilai maksimum daripada contoh berlabel ini; mungkin terdapat pertindihan, jadi pertimbangkan juga soalan disokong yang ditolak dan soalan tidak disokong yang diterima.
3. Uji nilai maksimum yang dipilih pada soalan disokong dan tidak disokong yang berasingan dan tidak digunakan untuk penentukuran. Periksa petikan yang diperoleh dan bandingkan keputusan dengan label. Jika hasilnya kurang memuaskan, semak semula set penentukuran dan lakukan penilaian sekali lagi menggunakan soalan baharu yang diketepikan.
4. Sebagai peluasan kepada chatbot di bawah, padankan setiap jarak yang dikembalikan dengan indeksnya dan sertakan hanya cebisan yang jaraknya **kurang daripada atau sama dengan** nilai maksimum anda. Jika tiada cebisan yang memenuhi syarat, berikan mesej seperti "Bukti yang diberikan dalam dokumen tidak mencukupi untuk menjawab soalan ini." sebelum memanggil model. Jika tidak, gunakan hanya cebisan yang memenuhi syarat sebagai konteks.

Jarak ialah heuristik, bukan bukti bahawa sesuatu petikan menjawab soalan. Kalibrasi semula nilai maksimum jika korpus atau embedding berubah; jangan gunakan semula ambang daripada metrik jarak atau persamaan yang berbeza.

## Menggabungkan semuanya

Langkah terakhir ialah menambahkan LLM kita supaya kita dapat menerima respons yang dibumikan dengan data kita. Kita boleh melaksanakannya seperti berikut:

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

## Menilai aplikasi kita

### Metrik Penilaian

- Kualiti respons yang diberikan, dengan memastikan respons kedengaran semula jadi, lancar dan menyerupai manusia

- Kebersandaran pada data: menilai sama ada respons yang dijana berasal daripada dokumen yang diberikan

- Kerelevanan: menilai sama ada respons sepadan dan berkaitan dengan soalan yang diajukan

- Kelancaran - sama ada respons itu gramatis dan masuk akal

## Kes Penggunaan RAG (Penjanaan Diperkaya dengan Pengambilan) dan pangkalan data vektor

Terdapat banyak kes penggunaan berbeza yang membolehkan RAG menambah baik aplikasi anda, seperti:

- Soal Jawab: membumikan data syarikat anda dalam sembang yang boleh digunakan oleh pekerja untuk mengajukan soalan.

- Sistem Pengesyoran: anda boleh mencipta sistem yang memadankan nilai paling serupa, contohnya filem, restoran dan banyak lagi.

- Perkhidmatan chatbot: anda boleh menyimpan sejarah sembang dan memperibadikan perbualan berdasarkan data pengguna.

- Carian imej berdasarkan embedding vektor, berguna untuk pengecaman imej dan pengesanan anomali.

## Rumusan

Pelajaran ini merangkumi asas RAG, daripada menambahkan data ke dalam aplikasi anda hingga memproses pertanyaan dan menjana respons. Rangka kerja seperti Semantic Kernel dan LangChain dapat membantu menyusun saluran paip pengambilan. Jika aplikasi anda memerlukan ejen untuk memilih masa mendapatkan maklumat atau memanggil alat lain, teruskan dengan [Pelajaran 17: Membina ejen AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), yang menggunakan Microsoft Agent Framework dan Microsoft Foundry.

## Tugasan

Untuk meneruskan pembelajaran tentang Penjanaan Diperkaya dengan Pengambilan (RAG) anda boleh membina:

- Bina bahagian hadapan aplikasi menggunakan rangka kerja pilihan anda

- Gunakan rangka kerja LangChain atau Semantic Kernel, dan bina semula aplikasi anda.

Tahniah kerana telah melengkapkan pelajaran ini 👏.

## Pembelajaran tidak terhenti di sini, teruskan perjalanan anda

Selepas melengkapkan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan anda tentang AI Generatif!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->