# Integrasi dengan pemanggilan fungsi

[![Integrasi dengan pemanggilan fungsi](../../../translated_images/id/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Sejauh ini, Anda telah mempelajari cukup banyak dalam pelajaran sebelumnya. Namun, kita masih dapat meningkatkannya. Beberapa hal yang dapat kita benahi adalah cara mendapatkan format respons yang lebih konsisten agar respons lebih mudah digunakan pada tahap berikutnya. Selain itu, kita mungkin ingin menambahkan data dari sumber lain untuk lebih memperkaya aplikasi kita.

Masalah-masalah yang disebutkan di atas akan dibahas dalam bab ini.

## Pendahuluan

Pelajaran ini akan membahas:

- Menjelaskan apa itu pemanggilan fungsi dan kasus penggunaannya.
- Membuat pemanggilan fungsi menggunakan Azure OpenAI.
- Cara mengintegrasikan pemanggilan fungsi ke dalam aplikasi.

## Tujuan Pembelajaran

Di akhir pelajaran ini, Anda akan mampu:

- Menjelaskan tujuan penggunaan pemanggilan fungsi.
- Menyiapkan pemanggilan fungsi menggunakan Azure OpenAI Service.
- Merancang pemanggilan fungsi yang efektif sesuai kasus penggunaan aplikasi Anda.

## Skenario: Meningkatkan chatbot kita dengan fungsi

Dalam pelajaran ini, kita ingin membuat fitur untuk startup pendidikan kita yang memungkinkan pengguna menggunakan chatbot untuk menemukan kursus teknis. Kita akan merekomendasikan kursus yang sesuai dengan tingkat keahlian, peran saat ini, dan teknologi yang diminati pengguna.

Untuk menyelesaikan skenario ini, kita akan menggunakan kombinasi:

- `Azure OpenAI` untuk membuat pengalaman obrolan bagi pengguna.
- `Microsoft Learn Catalog API` untuk membantu pengguna menemukan kursus berdasarkan permintaan pengguna.
- `Function Calling` untuk mengambil kueri pengguna dan mengirimkannya ke suatu fungsi guna membuat permintaan API.

Untuk memulai, mari kita lihat alasan kita ingin menggunakan pemanggilan fungsi:

## Alasan Menggunakan Pemanggilan Fungsi

Sebelum ada pemanggilan fungsi, respons dari LLM tidak terstruktur dan tidak konsisten. Pengembang harus menulis kode validasi yang rumit untuk memastikan mereka dapat menangani setiap variasi respons. Pengguna tidak dapat memperoleh jawaban seperti "Bagaimana cuaca saat ini di Stockholm?". Ini karena model terbatas pada data yang digunakan untuk melatihnya.

Function Calling adalah fitur Azure OpenAI Service untuk mengatasi keterbatasan berikut:

- **Format respons yang konsisten**. Jika kita dapat mengendalikan format respons dengan lebih baik, kita dapat lebih mudah mengintegrasikan respons tersebut dengan sistem lain pada tahap berikutnya.
- **Data eksternal**. Kemampuan menggunakan data dari sumber lain dalam aplikasi pada konteks obrolan.

## Mengilustrasikan masalah melalui sebuah skenario

> Kami menyarankan Anda menggunakan [notebook yang disertakan](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) jika ingin menjalankan skenario di bawah ini. Anda juga dapat mengikuti penjelasannya saja karena kami akan mengilustrasikan masalah yang dapat diatasi dengan bantuan fungsi.

Mari kita lihat contoh yang mengilustrasikan masalah format respons:

Misalkan kita ingin membuat basis data berisi data siswa agar kita dapat menyarankan kursus yang tepat untuk mereka. Di bawah ini terdapat dua deskripsi siswa yang sangat mirip dalam hal data yang terkandung di dalamnya.

1. Buat koneksi ke sumber daya Azure OpenAI kita:

   ```python
   import os
   import json
   from openai import OpenAI
   from dotenv import load_dotenv
   load_dotenv()

   # The Responses API is served from the Azure OpenAI (Microsoft Foundry) v1
   # endpoint, so we point the OpenAI client at <your-endpoint>/openai/v1/.
   endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
   client = OpenAI(
   api_key=os.environ['AZURE_OPENAI_API_KEY'],
   base_url=f"{endpoint.rstrip('/')}/openai/v1/",
   )

   deployment=os.environ['AZURE_OPENAI_DEPLOYMENT']
   ```

   Berikut adalah kode Python untuk mengonfigurasi koneksi kita ke Azure OpenAI. Karena kita menggunakan endpoint v1, kita hanya perlu menetapkan `api_key` dan `base_url` (tidak `api_version` diperlukan).

1. Membuat dua deskripsi siswa menggunakan variabel `student_1_description` dan `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Kita ingin mengirimkan deskripsi siswa di atas ke LLM untuk mengurai datanya. Data ini nantinya dapat digunakan dalam aplikasi kita dan dikirim ke API atau disimpan dalam basis data.

1. Mari kita buat dua prompt yang identik, yang menginstruksikan LLM tentang informasi yang kita perlukan:

   ```python
   prompt1 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_1_description}
   '''

   prompt2 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_2_description}
   '''
   ```

   Prompt di atas menginstruksikan LLM untuk mengekstrak informasi dan mengembalikan respons dalam format JSON.

1. Setelah menyiapkan prompt dan koneksi ke Azure OpenAI, sekarang kita akan mengirimkan prompt ke LLM menggunakan `client.responses.create`Kita menyimpan prompt di dalam variabel `input` dan menetapkan peran ke `user`Ini meniru pesan dari pengguna yang dikirim ke chatbot.

   ```python
   # response from prompt one
   openai_response1 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt1}],
   store=False,
   )
   openai_response1.output_text

   # response from prompt two
   openai_response2 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt2}],
   store=False,
   )
   openai_response2.output_text
   ```

Sekarang kita dapat mengirim kedua permintaan ke LLM dan memeriksa respons yang diterima dengan mengambilnya seperti ini `openai_response1.output_text`.

1. Terakhir, kita dapat mengonversi respons ke format JSON dengan memanggil `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Respons 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Respons 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Meskipun prompt-nya sama dan deskripsinya mirip, kita melihat nilai properti `Grades` diformat secara berbeda, karena terkadang kita bisa mendapatkan format `3.7` atau `3.7 GPA` misalnya.

   Hasil ini terjadi karena LLM menerima data tidak terstruktur dalam bentuk prompt tertulis dan juga mengembalikan data yang tidak terstruktur. Kita memerlukan format terstruktur agar tahu apa yang diharapkan saat menyimpan atau menggunakan data ini

Lalu, bagaimana cara mengatasi masalah pemformatan ini? Dengan menggunakan pemanggilan fungsi, kita dapat memastikan bahwa data terstruktur dikembalikan. Saat menggunakan pemanggilan fungsi, LLM sebenarnya tidak memanggil atau menjalankan fungsi apa pun. Sebaliknya, kita membuat struktur yang harus diikuti LLM dalam responsnya. Selanjutnya, kita menggunakan respons terstruktur tersebut untuk menentukan fungsi yang akan dijalankan di aplikasi kita.

![alur fungsi](../../../translated_images/id/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Selanjutnya, kita dapat mengambil hasil yang dikembalikan dari fungsi dan mengirimkannya kembali ke LLM. LLM kemudian akan merespons menggunakan bahasa alami untuk menjawab kueri pengguna.

## Kasus Penggunaan Pemanggilan Fungsi

Ada banyak kasus penggunaan berbeda yang dapat meningkatkan aplikasi Anda dengan pemanggilan fungsi, seperti:

- **Memanggil Alat Eksternal**. Chatbot sangat baik dalam memberikan jawaban atas pertanyaan pengguna. Dengan menggunakan pemanggilan fungsi, chatbot dapat memanfaatkan pesan dari pengguna untuk menyelesaikan tugas tertentu. Misalnya, seorang siswa dapat meminta chatbot, "Kirim email kepada pengajar saya dan beri tahu bahwa saya memerlukan bantuan lebih lanjut untuk mata pelajaran ini." Ini dapat memicu pemanggilan fungsi untuk `send_email(to: string, body: string)`

- **Membuat Kueri API atau Basis Data**. Pengguna dapat menemukan informasi menggunakan bahasa alami yang diubah menjadi kueri atau permintaan API berformat. Contohnya, seorang guru meminta, "Siapa saja siswa yang menyelesaikan tugas terakhir?", yang dapat memanggil fungsi bernama `get_completed(student_name: string, assignment: int, current_status: string)`

- **Membuat Data Terstruktur**. Pengguna dapat memberikan blok teks atau CSV dan menggunakan LLM untuk mengekstrak informasi penting darinya. Misalnya, seorang siswa dapat mengubah artikel Wikipedia tentang perjanjian damai menjadi kartu belajar AI. Hal ini dapat dilakukan dengan menggunakan fungsi bernama `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Membuat Pemanggilan Fungsi Pertama Anda

Proses membuat pemanggilan fungsi mencakup 3 langkah utama:

1. **Memanggil** Responses API dengan daftar fungsi Anda (tools) dan pesan pengguna.
2. **Membaca** respons model untuk melakukan tindakan, yaitu menjalankan fungsi atau Panggilan API.
3. **Membuat** panggilan lain ke Responses API dengan respons dari fungsi Anda untuk menggunakan informasi tersebut dalam membuat respons bagi pengguna.

![Alur LLM](../../../translated_images/id/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Langkah 1 - membuat pesan

Langkah pertama adalah membuat pesan pengguna. Pesan ini dapat ditetapkan secara dinamis dengan mengambil nilai dari input teks, atau Anda dapat menetapkan nilainya di sini. Jika ini pertama kalinya Anda menggunakan Responses API, kita perlu menentukan `role` dan `content` pesan tersebut.

Bagian `role` dapat berupa `system` (membuat aturan), `assistant` (model) atau `user` (pengguna akhir). Untuk pemanggilan fungsi, kita akan menetapkannya sebagai `user` dan contoh pertanyaan.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Dengan menetapkan peran yang berbeda, LLM dapat membedakan apakah sesuatu dikatakan oleh sistem atau pengguna. Hal ini membantu membangun riwayat percakapan yang dapat digunakan LLM sebagai konteks.

### Langkah 2 - membuat fungsi

Selanjutnya, kita akan menentukan fungsi dan parameternya. Di sini kita hanya akan menggunakan satu fungsi bernama `search_courses` tetapi Anda dapat membuat beberapa fungsi.

> **Penting** : Fungsi disertakan dalam pesan sistem untuk LLM dan akan dihitung sebagai bagian dari jumlah token yang tersedia.

Di bawah ini, kita membuat fungsi sebagai larik item. Setiap item merupakan alat dalam format Responses API datar, dengan properti `type`, `name`, `description` dan `parameters`:

```python
functions = [
   {
      "type":"function",
      "name":"search_courses",
      "description":"Retrieves courses from the search index based on the parameters provided",
      "parameters":{
         "type":"object",
         "properties":{
            "role":{
               "type":"string",
               "description":"The role of the learner (i.e. developer, data scientist, student, etc.)"
            },
            "product":{
               "type":"string",
               "description":"The product that the lesson is covering (i.e. Azure, Power BI, etc.)"
            },
            "level":{
               "type":"string",
               "description":"The level of experience the learner has prior to taking the course (i.e. beginner, intermediate, advanced)"
            }
         },
         "required":[
            "role"
         ]
      }
   }
]
```

Mari kita uraikan setiap instans fungsi secara lebih terperinci di bawah ini:

- `name` - Nama fungsi yang ingin kita panggil.
- `description` - Ini adalah deskripsi tentang cara kerja fungsi. Di sini, penting untuk menyampaikannya secara spesifik dan jelas.
- `parameters` - Daftar nilai dan format yang ingin Anda hasilkan dalam respons model. Larik parameters terdiri atas item-item yang memiliki properti berikut:
  1.  `type` - Jenis data tempat properti akan disimpan.
  1.  `properties` - Daftar nilai spesifik yang akan digunakan model dalam responsnya
      1. `name` - Kunci adalah nama properti yang akan digunakan model dalam respons berformatnya, misalnya, `product`.
      1. `type` - Jenis data properti ini, misalnya, `string`.
      1. `description` - Deskripsi properti tertentu.

Ada juga properti opsional `required` - properti required agar pemanggilan fungsi dapat diselesaikan.

### Langkah 3 - Melakukan pemanggilan fungsi

Setelah menentukan fungsi, kita perlu menyertakannya dalam panggilan ke Responses API. Caranya dengan menambahkan `tools` ke permintaan. Dalam kasus ini `tools=functions`.

Ada juga opsi untuk menetapkan `tool_choice` ke `auto`. Artinya, kita membiarkan LLM menentukan fungsi mana yang harus dipanggil berdasarkan pesan pengguna, alih-alih menetapkannya sendiri.

Berikut adalah kode untuk memanggil `client.responses.create`, perhatikan bahwa kita menetapkan `tools=functions` dan `tool_choice="auto"` sehingga LLM dapat memilih kapan akan memanggil fungsi yang kita sediakan:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Respons yang diterima sekarang menyertakan item `function_call` di dalam `response.output` yang tampak seperti ini:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Di sini kita dapat melihat fungsi `search_courses` dipanggil beserta argumennya, seperti yang tercantum dalam properti `arguments` di respons JSON.

LLM dapat menemukan data yang sesuai dengan argumen fungsi dengan mengekstraknya dari nilai yang diberikan ke parameter `input` dalam panggilan Responses API. Berikut pengingat untuk nilai `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Seperti yang Anda lihat, `student`, `Azure` dan `beginner` diekstrak dari `messages` dan ditetapkan sebagai input untuk fungsi. Menggunakan fungsi dengan cara ini merupakan cara yang bagus untuk mengekstrak informasi dari prompt, sekaligus memberikan struktur kepada LLM dan menyediakan fungsionalitas yang dapat digunakan kembali.

Selanjutnya, kita perlu melihat cara menggunakannya dalam aplikasi kita.

## Mengintegrasikan Pemanggilan Fungsi ke dalam Aplikasi

Setelah menguji respons berformat dari LLM, sekarang kita dapat mengintegrasikannya ke dalam aplikasi.

### Mengelola alur

Untuk mengintegrasikannya ke dalam aplikasi, mari ikuti langkah-langkah berikut:

1. Pertama, mari lakukan panggilan ke layanan OpenAI dan ekstrak item pemanggilan fungsi dari respons `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Sekarang kita akan menentukan fungsi yang akan memanggil Microsoft Learn API untuk mendapatkan daftar kursus:

   ```python
   import requests

   def search_courses(role, product, level):
     url = "https://learn.microsoft.com/api/catalog/"
     params = {
        "role": role,
        "product": product,
        "level": level
     }
     response = requests.get(url, params=params)
     modules = response.json()["modules"]
     results = []
     for module in modules[:5]:
        title = module["title"]
        url = module["url"]
        results.append({"title": title, "url": url})
     return str(results)
   ```

   Perhatikan bahwa sekarang kita membuat fungsi Python sungguhan yang dipetakan ke nama-nama fungsi yang diperkenalkan dalam variabel `functions` Kita juga melakukan panggilan API eksternal sungguhan untuk mengambil data yang diperlukan. Dalam hal ini, kita menggunakan Microsoft Learn API untuk mencari modul pelatihan.

Baik, kita telah membuat variabel `functions` dan fungsi Python yang sesuai. Bagaimana cara memberi tahu LLM untuk memetakan keduanya agar fungsi Python kita dipanggil?

1. Untuk mengetahui apakah kita perlu memanggil fungsi Python, kita perlu memeriksa respons LLM dan melihat apakah ada item `function_call` di dalamnya, lalu memanggil fungsi yang ditunjuk. Berikut cara melakukan pemeriksaan tersebut:

   ```python
   # Check if the model wants to call a function
   if tool_calls:
    for tool_call in tool_calls:
     print("Recommended Function call:")
     print(tool_call.name)
     print()

     # Call the function.
     function_name = tool_call.name

     available_functions = {
             "search_courses": search_courses,
     }
     function_to_call = available_functions[function_name]

     function_args = json.loads(tool_call.arguments)
     function_response = function_to_call(**function_args)

     print("Output of function call:")
     print(function_response)
     print(type(function_response))

     # Add the function call and its result back to the conversation.
     # The model's function_call item must be appended before its output.
     messages.append(tool_call)  # the assistant's function_call item
     messages.append( # the function result
         {
             "type": "function_call_output",
             "call_id": tool_call.call_id,
             "output": function_response,
         }
     )
   ```

   Ketiga baris ini memastikan kita mengekstrak nama fungsi dan argumennya, lalu melakukan pemanggilan:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Berikut adalah output dari menjalankan kode kita:

   **Output**

   ```Recommended Function call:
   {
     "name": "search_courses",
     "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
   }

   Output of function call:
   [{'title': 'Describe concepts of cryptography', 'url': 'https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Introduction to audio classification with TensorFlow', 'url': 'https://learn.microsoft.com/en-
   us/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi'}, {'title': 'Design a Performant Data Model in Azure SQL
   Database with Azure Data Studio', 'url': 'https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Getting started with the Microsoft Cloud Adoption Framework for Azure', 'url':
   'https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi'}, {'title': 'Set up the
   Rust development environment', 'url': 'https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi'}]
   <class 'str'>
   ```

1. Sekarang kita akan mengirim pesan yang telah diperbarui, `messages` ke LLM agar kita dapat menerima respons dalam bahasa alami, bukan respons berformat JSON dari API.

   ```python
   print("Messages in next request:")
   print(messages)
   print()

   second_response = client.responses.create(
      input=messages,
      model=deployment,
      tool_choice="auto",
      tools=functions,
      store=False,
         )  # get a new response from the model where it can see the function response


   print(second_response.output_text)
   ```

   **Output**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Tugas

Untuk melanjutkan pembelajaran Anda tentang Pemanggilan Fungsi Azure OpenAI, Anda dapat membuat:

- Lebih banyak parameter fungsi yang dapat membantu peserta menemukan lebih banyak kursus.
- Buat pemanggilan fungsi lain yang meminta informasi lebih lanjut dari peserta, seperti bahasa ibu mereka
- Buat penanganan kesalahan ketika pemanggilan fungsi dan/atau pemanggilan API tidak mengembalikan kursus yang sesuai

Petunjuk: Ikuti [dokumentasi referensi Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) untuk melihat bagaimana dan di mana data ini tersedia.

## Kerja Bagus! Lanjutkan Perjalanan

Setelah menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan Anda tentang AI Generatif!

Lanjutkan ke Pelajaran 12, tempat kita akan membahas cara [merancang UX untuk aplikasi AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->