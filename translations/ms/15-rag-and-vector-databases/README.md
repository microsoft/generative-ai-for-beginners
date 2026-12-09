# Penjanaan Dipertingkatkan Pengambilan (RAG) dan Pangkalan Data Vektor

[![Penjanaan Dipertingkatkan Pengambilan (RAG) dan Pangkalan Data Vektor](../../../translated_images/ms/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Dalam pelajaran aplikasi carian, kita telah mempelajari secara ringkas cara mengintegrasikan data anda sendiri ke dalam Model Bahasa Besar (LLM). Dalam pelajaran ini, kita akan mendalami konsep membumikan data anda dalam aplikasi LLM, mekanisme proses tersebut dan kaedah menyimpan data, termasuk pembenaman dan teks.

> **Video Akan Datang Tidak Lama Lagi**

## Pengenalan

Dalam pelajaran ini, kita akan membincangkan perkara berikut:

- Pengenalan kepada RAG, maksudnya dan sebab ia digunakan dalam AI (kecerdasan buatan).

- Memahami pangkalan data vektor dan menciptanya untuk aplikasi kita.

- Contoh praktikal tentang cara mengintegrasikan RAG ke dalam aplikasi.

## Matlamat Pembelajaran

Selepas melengkapkan pelajaran ini, anda akan dapat:

- Menjelaskan kepentingan RAG dalam mendapatkan dan memproses data.

- Menyediakan aplikasi RAG dan membumikan LLM dengan data anda

- Mengintegrasikan RAG dan pangkalan data vektor dengan berkesan dalam aplikasi LLM.

## Senario Kita: mempertingkatkan LLM kita dengan data kita sendiri

Untuk pelajaran ini, kita mahu menambahkan nota kita sendiri ke dalam syarikat pemula pendidikan, yang membolehkan chatbot mendapatkan lebih banyak maklumat tentang pelbagai subjek. Dengan menggunakan nota yang kita miliki, pelajar akan dapat belajar dengan lebih baik dan memahami pelbagai topik, sekali gus memudahkan ulang kaji untuk peperiksaan mereka. Untuk mencipta senario kita, kita akan menggunakan:

- `Azure OpenAI:` LLM yang akan kita gunakan untuk mencipta chatbot kita

- `AI for beginners' lesson on Neural Networks`: ini akan menjadi data yang kita gunakan untuk membumikan LLM kita

- `Azure AI Search` dan pangkalan data vektor `Azure Cosmos DB:` untuk menyimpan data kita dan mencipta indeks carian

Pengguna akan dapat mencipta kuiz latihan dan kad imbas ulang kaji daripada nota mereka serta meringkaskan nota tersebut menjadi gambaran keseluruhan yang ringkas. Untuk bermula, mari kita lihat maksud RAG dan cara ia berfungsi:

## Penjanaan Dipertingkatkan Pengambilan (RAG)

Chatbot berkuasa LLM memproses gesaan pengguna untuk menjana respons. Ia direka bentuk supaya interaktif dan berinteraksi dengan pengguna tentang pelbagai topik. Walau bagaimanapun, responsnya terhad kepada konteks yang diberikan dan data latihan asasnya. Contohnya, tarikh pemotongan pengetahuan GPT-4 ialah September 2021, bermakna ia tidak mempunyai pengetahuan tentang peristiwa yang berlaku selepas tempoh ini. Selain itu, data yang digunakan untuk melatih LLM tidak merangkumi maklumat sulit seperti nota peribadi atau manual produk syarikat.

### Cara RAG (Penjanaan Dipertingkatkan Pengambilan) berfungsi

![lukisan yang menunjukkan cara RAG berfungsi](../../../translated_images/ms/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Andaikan anda mahu menggunakan chatbot yang mencipta kuiz daripada nota anda, anda perlu menyambungkannya kepada pangkalan pengetahuan. Di sinilah RAG membantu. RAG berfungsi seperti berikut:

- **Pangkalan pengetahuan:** Sebelum mendapatkan maklumat, dokumen ini perlu dimasukkan dan dipraproses, biasanya dengan memecahkan dokumen besar kepada cebisan yang lebih kecil, menukarkannya kepada pembenaman teks dan menyimpannya dalam pangkalan data.

- **Pertanyaan pengguna:** pengguna mengajukan soalan

- **Pengambilan:** Apabila pengguna mengajukan soalan, model pembenaman mendapatkan maklumat yang berkaitan daripada pangkalan pengetahuan kita untuk memberikan lebih banyak konteks yang akan disertakan dalam gesaan.

- **Penjanaan Dipertingkatkan:** LLM mempertingkatkan responsnya berdasarkan data yang diperoleh. Ini membolehkan respons yang dijana bukan sahaja berdasarkan data pralatihan, tetapi juga maklumat berkaitan daripada konteks tambahan. Data yang diperoleh digunakan untuk mempertingkatkan respons LLM. LLM kemudian memberikan jawapan kepada soalan pengguna.

![Rajah yang menunjukkan seni bina RAG](../../../translated_images/ms/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG menggabungkan pengambil dengan penjana: pertanyaan ditukar menjadi vektor, dipadankan dengan indeks dokumen untuk mencari cebisan teks yang berkaitan, dan cebisan tersebut dibekalkan sebagai konteks kepada LLM yang menjana respons. Pengambil dan penjana mungkin menggunakan model yang berbeza; RAG tidak memerlukan transformer pengekod-penyahkod.

Dua pendekatan semasa melaksanakan RAG menurut kertas kerja yang dicadangkan: [Penjanaan Dipertingkatkan Pengambilan untuk Tugasan NLP (perisian pemprosesan bahasa semula jadi) yang Intensif Pengetahuan](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) ialah:

- **_RAG-Sequence_** menggunakan dokumen yang diperoleh untuk meramalkan jawapan terbaik yang mungkin bagi pertanyaan pengguna

- **RAG-Token** menggunakan dokumen untuk menjana token seterusnya, kemudian mendapatkannya untuk menjawab pertanyaan pengguna

### Mengapa anda perlu menggunakan RAG? 

- **Kekayaan maklumat:** memastikan respons teks sentiasa terkini. Oleh itu, ia mempertingkatkan prestasi bagi tugasan khusus domain dengan mengakses pangkalan pengetahuan dalaman.

- Mengurangkan rekaan maklumat dengan menggunakan **data yang boleh disahkan** dalam pangkalan pengetahuan untuk memberikan konteks kepada pertanyaan pengguna.

- Ia **menjimatkan kos** kerana lebih ekonomik berbanding penalaan halus LLM

## Mencipta pangkalan pengetahuan

Aplikasi kita berasaskan data peribadi kita, iaitu pelajaran Rangkaian Neural daripada kurikulum AI for Beginners.

### Pangkalan Data Vektor

Tidak seperti pangkalan data tradisional, pangkalan data vektor ialah pangkalan data khusus yang direka bentuk untuk menyimpan, mengurus dan mencari vektor terbenam. Ia menyimpan perwakilan berangka dokumen. Memecahkan data kepada pembenaman berangka memudahkan sistem AI kita memahami dan memproses data tersebut.

Oleh sebab LLM mempunyai had bilangan token input, kita membahagikan dokumen kepada cebisan sebelum membenamkannya. Jika anda bekerja dengan dokumen besar atau teks panjang, anda boleh membahagikannya berdasarkan pertanyaan yang dijangkakan. Pembahagian boleh dilakukan pada peringkat ayat atau perenggan. Memandangkan pembahagian memperoleh makna daripada perkataan di sekelilingnya, anda boleh menambahkan konteks lain pada cebisan, contohnya dengan menambahkan tajuk dokumen atau memasukkan teks sebelum atau selepas cebisan. Anda boleh membahagikan data seperti berikut:

Beberapa pangkalan data vektor yang popular termasuk Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant dan DeepLake. Anda boleh mencipta model Azure Cosmos DB menggunakan Azure CLI dengan arahan berikut:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Daripada teks kepada pembenaman

Sebelum menyimpan data, kita perlu menukarkannya kepada pembenaman vektor sebelum disimpan dalam pangkalan data. Jika anda bekerja dengan dokumen besar atau teks panjang, anda boleh membahagikannya berdasarkan pertanyaan yang dijangkakan. Pembahagian boleh dilakukan pada peringkat ayat atau perenggan. Memandangkan pembahagian memperoleh makna daripada perkataan di sekelilingnya, anda boleh menambahkan konteks lain pada cebisan, contohnya dengan menambahkan tajuk dokumen atau memasukkan teks sebelum atau selepas cebisan. Anda boleh membahagikan data seperti berikut:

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

Selepas dibahagikan, kita boleh membenamkan teks menggunakan model pembenaman yang berbeza. Antara model yang boleh digunakan termasuk word2vec, ada-002 oleh OpenAI, Azure Computer Vision dan banyak lagi. Pemilihan model bergantung pada bahasa yang digunakan, jenis kandungan yang dikodkan (teks/imej/audio), saiz input yang boleh dikodkan dan panjang output pembenaman.

Contoh teks terbenam menggunakan model `text-embedding-ada-002` OpenAI ialah:
![pembenaman perkataan kucing](../../../translated_images/ms/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Pengambilan dan Carian Vektor

Apabila pengguna mengajukan soalan, pengambil menukarkannya kepada vektor menggunakan pengekod pertanyaan, kemudian mencari vektor yang berkaitan dalam indeks carian dokumen kita. Setelah selesai, ia menukarkan kedua-dua vektor input dan vektor dokumen kepada teks lalu menghantarnya kepada LLM.

### Pengambilan

Pengambilan berlaku apabila sistem cuba mencari dokumen daripada indeks dengan pantas yang memenuhi kriteria carian. Matlamat pengambil adalah untuk mendapatkan dokumen yang akan digunakan bagi memberikan konteks dan membumikan LLM dengan data anda.

Terdapat beberapa cara untuk melakukan carian dalam pangkalan data kita seperti:

- **Carian kata kunci** - digunakan untuk carian teks

- **Carian vektor** - menukarkan dokumen daripada teks kepada perwakilan vektor menggunakan model pembenaman, membolehkan **carian semantik** berdasarkan makna perkataan. Pengambilan dilakukan dengan menanya dokumen yang perwakilan vektornya paling hampir dengan soalan pengguna.

- **Hibrid** - gabungan carian kata kunci dan carian vektor.

Cabaran dalam pengambilan berlaku apabila tiada respons yang serupa dengan pertanyaan dalam pangkalan data. Sistem kemudian akan memberikan maklumat terbaik yang dapat diperoleh. Walau bagaimanapun, anda boleh menggunakan kaedah seperti menetapkan jarak maksimum untuk perkaitan atau menggunakan carian hibrid yang menggabungkan carian kata kunci dan vektor. Dalam pelajaran ini, kita akan menggunakan carian hibrid, iaitu gabungan carian vektor dan kata kunci. Kita akan menyimpan data dalam bingkai data dengan lajur yang mengandungi cebisan serta pembenaman.

### Keserupaan Vektor

Pengambil akan mencari pembenaman yang berdekatan dalam pangkalan data pengetahuan—jiran terdekat—kerana pembenaman tersebut mewakili teks yang serupa. Dalam senario ini, apabila pengguna menghantar pertanyaan, pertanyaan itu terlebih dahulu dibenamkan dan kemudian dipadankan dengan pembenaman yang serupa. Ukuran yang paling lazim digunakan untuk membandingkan keserupaan vektor ialah keserupaan kosinus, yang berdasarkan sudut antara dua vektor.

Metrik lain yang boleh digunakan untuk mengukur keserupaan termasuk jarak Euclidean, iaitu garis lurus antara hujung vektor, dan hasil darab titik, yang mengukur jumlah hasil darab unsur sepadan dalam dua vektor.

### Indeks carian

Semasa melakukan pengambilan, kita perlu membina indeks carian untuk pangkalan pengetahuan sebelum melakukan carian. Indeks akan menyimpan pembenaman kita dan dapat mendapatkan cebisan yang paling serupa dengan pantas, walaupun dalam pangkalan data yang besar. Kita boleh mencipta indeks secara setempat menggunakan:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Penarafan semula

Selepas membuat pertanyaan pada pangkalan data, anda mungkin perlu menyusun hasil daripada yang paling berkaitan. LLM penarafan semula menggunakan Pembelajaran Mesin untuk mempertingkatkan perkaitan hasil carian dengan menyusunnya mengikut tahap perkaitan. Dengan menggunakan Azure AI Search, penarafan semula dilakukan secara automatik menggunakan penaraf semula semantik. Contoh cara penarafan semula berfungsi menggunakan jiran terdekat:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

## Menggabungkan semuanya

Langkah terakhir ialah menambahkan LLM kita ke dalam gabungan supaya kita boleh mendapatkan respons yang dibumikan dengan data kita. Kita boleh melaksanakannya seperti berikut:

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

- Kualiti respons yang diberikan, bagi memastikan respons kedengaran semula jadi, lancar dan seperti manusia

- Asas data: menilai sama ada respons itu berpunca daripada dokumen yang diberikan

- Perkaitan: menilai sama ada respons sepadan dan berkaitan dengan soalan yang diajukan

- Kelancaran - sama ada respons betul dari segi tatabahasa

## Kes Penggunaan RAG (Penjanaan Dipertingkatkan Pengambilan) dan pangkalan data vektor

Terdapat banyak kes penggunaan berbeza yang membolehkan RAG mempertingkatkan aplikasi anda, seperti:

- Soal Jawab: membumikan data syarikat anda dalam sembang yang boleh digunakan oleh pekerja untuk mengajukan soalan.

- Sistem Pengesyoran: anda boleh mencipta sistem yang memadankan nilai yang paling serupa, contohnya filem, restoran dan banyak lagi.

- Perkhidmatan chatbot: anda boleh menyimpan sejarah sembang dan memperibadikan perbualan berdasarkan data pengguna.

- Carian imej berdasarkan pembenaman vektor, berguna untuk pengecaman imej dan pengesanan anomali.

## Ringkasan

Pelajaran ini membincangkan asas RAG, daripada menambahkan data pada aplikasi anda hinggalah memproses pertanyaan dan menjana respons. Rangka kerja seperti Semantic Kernel dan LangChain dapat membantu menyusun saluran paip pengambilan. Jika aplikasi anda memerlukan ejen untuk memilih masa mendapatkan maklumat atau memanggil alat lain, teruskan dengan [Pelajaran 17: Membina ejen AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), yang menggunakan Microsoft Agent Framework dan Microsoft Foundry.

## Tugasan

Untuk meneruskan pembelajaran tentang Penjanaan Dipertingkatkan Pengambilan (RAG), anda boleh membina:

- Bina bahagian hadapan untuk aplikasi menggunakan rangka kerja pilihan anda

- Gunakan rangka kerja, sama ada LangChain atau Semantic Kernel, dan cipta semula aplikasi anda.

Tahniah kerana telah melengkapkan pelajaran 👏.

## Pembelajaran tidak terhenti di sini, teruskan perjalanan

Selepas melengkapkan pelajaran ini, lihat [Koleksi Pembelajaran AI Generatif](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kami untuk terus meningkatkan pengetahuan AI Generatif anda!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->