# Mengintegrasikan dengan panggilan fungsi

[![Mengintegrasikan dengan panggilan fungsi](../../../translated_images/ms/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Anda telah mempelajari banyak perkara dalam pelajaran terdahulu. Namun begitu, kita masih boleh menambah baik lagi. Antara perkara yang boleh kita tangani ialah cara mendapatkan format respons yang lebih konsisten supaya respons lebih mudah digunakan dalam langkah seterusnya. Kita juga mungkin mahu menambahkan data daripada sumber lain untuk memperkaya aplikasi kita.

Masalah yang disebut di atas ialah perkara yang ingin ditangani oleh bab ini.

## Pengenalan

Pelajaran ini akan merangkumi:

- Menerangkan maksud panggilan fungsi dan kes penggunaannya.
- Mencipta panggilan fungsi menggunakan Azure OpenAI.
- Cara mengintegrasikan panggilan fungsi ke dalam aplikasi.

## Matlamat Pembelajaran

Pada akhir pelajaran ini, anda akan dapat:

- Menerangkan tujuan penggunaan panggilan fungsi.
- Menyediakan Panggilan Fungsi menggunakan Azure OpenAI Service.
- Mereka bentuk panggilan fungsi yang berkesan untuk kes penggunaan aplikasi anda.

## Senario: Menambah baik chatbot kami dengan fungsi

Dalam pelajaran ini, kami ingin membina ciri untuk syarikat pemula pendidikan kami yang membolehkan pengguna menggunakan chatbot untuk mencari kursus teknikal. Kami akan mengesyorkan kursus yang sesuai dengan tahap kemahiran, peranan semasa dan teknologi yang diminati mereka.

Untuk melengkapkan senario ini, kami akan menggunakan gabungan:

- `Azure OpenAI` untuk mewujudkan pengalaman sembang bagi pengguna.
- `Microsoft Learn Catalog API` untuk membantu pengguna mencari kursus berdasarkan permintaan pengguna.
- `Function Calling` untuk mengambil pertanyaan pengguna dan menghantarnya kepada fungsi bagi membuat permintaan API.

Untuk memulakan, mari kita lihat sebab kita mahu menggunakan panggilan fungsi:

## Sebab Menggunakan Panggilan Fungsi

Sebelum adanya panggilan fungsi, respons daripada LLM tidak berstruktur dan tidak konsisten. Pembangun perlu menulis kod pengesahan yang rumit bagi memastikan mereka dapat mengendalikan setiap variasi respons. Pengguna tidak dapat memperoleh jawapan seperti "Bagaimanakah cuaca semasa di Stockholm?". Hal ini kerana model terhad kepada data yang digunakan semasa latihan.

Panggilan Fungsi ialah ciri Azure OpenAI Service untuk mengatasi batasan berikut:

- **Format respons yang konsisten**. Jika kita dapat mengawal format respons dengan lebih baik, kita dapat mengintegrasikan respons dengan lebih mudah ke dalam sistem lain pada langkah seterusnya.
- **Data luaran**. Keupayaan menggunakan data daripada sumber lain dalam aplikasi dalam konteks sembang.

## Menggambarkan masalah melalui senario

> Kami mengesyorkan anda menggunakan [notebook yang disertakan](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) jika anda mahu menjalankan senario di bawah. Anda juga boleh membaca sahaja sambil kami cuba menggambarkan masalah yang boleh ditangani dengan bantuan fungsi.

Mari kita lihat contoh yang menggambarkan masalah format respons:

Katakan kita mahu mencipta pangkalan data maklumat pelajar supaya kita dapat mencadangkan kursus yang sesuai kepada mereka. Di bawah, kita mempunyai dua perihalan pelajar yang sangat serupa dari segi data yang terkandung di dalamnya.

1. Cipta sambungan kepada sumber Azure OpenAI kita:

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

   Di bawah ialah kod Python untuk mengkonfigurasi sambungan kita kepada Azure OpenAI. Oleh sebab kita menggunakan titik akhir v1, kita hanya perlu menetapkan `api_key` dan `base_url` (tiada `api_version` diperlukan).

1. Mencipta dua perihalan pelajar menggunakan pemboleh ubah `student_1_description` dan `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Kita mahu menghantar perihalan pelajar di atas kepada LLM untuk menghuraikan data tersebut. Data ini kemudiannya boleh digunakan dalam aplikasi kita dan dihantar kepada API atau disimpan dalam pangkalan data.

1. Mari kita cipta dua gesaan yang serupa, yang mengarahkan LLM tentang maklumat yang kita perlukan:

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

   Gesaan di atas mengarahkan LLM untuk mengekstrak maklumat dan mengembalikan respons dalam format JSON.

1. Selepas menyediakan gesaan dan sambungan kepada Azure OpenAI, kini kita akan menghantar gesaan kepada LLM dengan menggunakan `client.responses.create`. Kita menyimpan gesaan dalam pemboleh ubah `input` dan menetapkan peranan kepada `user`. Ini meniru mesej daripada pengguna yang ditaip kepada chatbot.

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

Kini kita boleh menghantar kedua-dua permintaan kepada LLM dan memeriksa respons yang diterima dengan mencarinya seperti berikut `openai_response1.output_text`.

1. Akhir sekali, kita boleh menukar respons kepada format JSON dengan memanggil `json.loads`:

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

   Walaupun gesaan adalah sama dan perihalan adalah serupa, kita melihat nilai bagi sifat `Grades` diformat secara berbeza, kerana kadangkala kita mungkin mendapat format `3.7` atau `3.7 GPA` sebagai contoh.

   Hasil ini berlaku kerana LLM mengambil data tidak berstruktur dalam bentuk gesaan bertulis dan turut mengembalikan data tidak berstruktur. Kita perlu mempunyai format berstruktur supaya kita tahu perkara yang dijangkakan apabila menyimpan atau menggunakan data ini

Jadi, bagaimanakah kita menyelesaikan masalah pemformatan ini? Dengan menggunakan panggilan fungsi, kita boleh memastikan bahawa kita menerima data berstruktur. Apabila menggunakan panggilan fungsi, LLM sebenarnya tidak memanggil atau menjalankan sebarang fungsi. Sebaliknya, kita mencipta struktur yang perlu diikuti oleh LLM untuk responsnya. Kemudian, kita menggunakan respons berstruktur tersebut untuk menentukan fungsi yang perlu dijalankan dalam aplikasi kita.

![aliran fungsi](../../../translated_images/ms/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Kemudian, kita boleh mengambil hasil yang dikembalikan daripada fungsi dan menghantarnya semula kepada LLM. LLM kemudian akan memberikan respons dalam bahasa semula jadi untuk menjawab pertanyaan pengguna.

## Kes Penggunaan Panggilan Fungsi

Terdapat banyak kes penggunaan yang membolehkan panggilan fungsi menambah baik aplikasi anda, seperti:

- **Memanggil Alat Luaran**. Chatbot sangat baik dalam memberikan jawapan kepada soalan pengguna. Dengan menggunakan panggilan fungsi, chatbot boleh menggunakan mesej daripada pengguna untuk menyelesaikan tugasan tertentu. Contohnya, seorang pelajar boleh meminta chatbot, "Hantar e-mel kepada pengajar saya dan beritahu bahawa saya memerlukan lebih banyak bantuan dalam subjek ini". Permintaan ini boleh membuat panggilan fungsi kepada `send_email(to: string, body: string)`

- **Mencipta Pertanyaan API atau Pangkalan Data**. Pengguna boleh mencari maklumat menggunakan bahasa semula jadi yang ditukar kepada pertanyaan berformat atau permintaan API. Contohnya, seorang guru meminta "Siapakah pelajar yang telah menyelesaikan tugasan terakhir?"; permintaan ini boleh memanggil fungsi bernama `get_completed(student_name: string, assignment: int, current_status: string)`

- **Mencipta Data Berstruktur**. Pengguna boleh mengambil blok teks atau CSV dan menggunakan LLM untuk mengekstrak maklumat penting daripadanya. Contohnya, seorang pelajar boleh menukar artikel Wikipedia tentang perjanjian damai untuk mencipta kad imbas AI. Hal ini boleh dilakukan dengan menggunakan fungsi yang dipanggil `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Mencipta Panggilan Fungsi Pertama Anda

Proses mencipta panggilan fungsi merangkumi 3 langkah utama:

1. **Memanggil** Responses API dengan senarai fungsi anda (alat) dan mesej pengguna.
2. **Membaca** respons model untuk melakukan tindakan, iaitu melaksanakan fungsi atau panggilan API.
3. **Membuat** panggilan lain kepada Responses API dengan respons daripada fungsi anda untuk menggunakan maklumat tersebut bagi menghasilkan respons kepada pengguna.

![Aliran LLM](../../../translated_images/ms/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Langkah 1 - mencipta mesej

Langkah pertama ialah mencipta mesej pengguna. Mesej ini boleh ditetapkan secara dinamik dengan mengambil nilai daripada input teks, atau anda boleh menetapkan nilai di sini. Jika ini kali pertama anda menggunakan Responses API, kita perlu menentukan `role` dan `content` mesej tersebut.

Peranan `role` boleh jadi sama ada `system` (mencipta peraturan), `assistant` (model) atau `user` (pengguna akhir). Untuk panggilan fungsi, kita akan menetapkan ini sebagai `user` serta contoh soalan.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Dengan menetapkan peranan yang berbeza, LLM dapat membezakan sama ada sesuatu perkara dikatakan oleh sistem atau pengguna. Ini membantu membina sejarah perbualan yang boleh digunakan oleh LLM sebagai konteks.

### Langkah 2 - mencipta fungsi

Seterusnya, kita akan mentakrifkan fungsi dan parameternya. Di sini kita hanya akan menggunakan satu fungsi yang dipanggil `search_courses` tetapi anda boleh mencipta berbilang fungsi.

> **Penting** : Fungsi disertakan dalam mesej sistem kepada LLM dan akan dikira dalam jumlah token yang tersedia untuk anda.

Di bawah, kita mencipta fungsi sebagai tatasusunan item. Setiap item ialah alat dalam format rata Responses API, dengan sifat `type`, `name`, `description` dan `parameters`:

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

Mari kita huraikan setiap contoh fungsi dengan lebih terperinci di bawah:

- `name` - Nama fungsi yang kita mahu dipanggil.
- `description` - Ini ialah perihalan tentang cara fungsi berfungsi. Di sini, penting untuk memberikan maklumat yang khusus dan jelas.
- `parameters` - Senarai nilai dan format yang kita mahu model hasilkan dalam responsnya. Tatasusunan parameter terdiri daripada item yang mempunyai sifat berikut:
  1.  `type` - Jenis data bagi sifat yang akan disimpan dalam.
  1.  `properties` - Senarai nilai khusus yang akan digunakan oleh model untuk responsnya
      1. `name` - Kunci ialah nama sifat yang akan digunakan oleh model dalam respons berformatnya, contohnya, `product`.
      1. `type` - Jenis data bagi sifat ini, contohnya, `string`.
      1. `description` - Perihalan sifat khusus.

Terdapat juga sifat pilihan `required` - sifat required untuk melengkapkan panggilan fungsi.

### Langkah 3 - Membuat panggilan fungsi

Selepas mentakrifkan fungsi, kita perlu menyertakannya dalam panggilan kepada Responses API. Kita melakukan ini dengan menambahkan `tools` kepada permintaan. Dalam kes ini `tools=functions`.

Terdapat juga pilihan untuk menetapkan `tool_choice` kepada `auto`. Ini bermakna kita membenarkan LLM menentukan fungsi yang patut dipanggil berdasarkan mesej pengguna, bukannya menetapkannya sendiri.

Di bawah ialah contoh kod untuk memanggil `client.responses.create`, perhatikan cara kita menetapkan `tools=functions` dan `tool_choice="auto"` sekali gus membolehkan LLM memilih masa untuk memanggil fungsi yang kita sediakan:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Respons yang diterima kini merangkumi item `function_call` dalam `response.output` yang kelihatan seperti berikut:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Di sini kita dapat melihat fungsi `search_courses` telah dipanggil dan argumen yang digunakan, seperti yang disenaraikan dalam sifat `arguments` dalam respons JSON.

LLM berjaya mencari data yang sesuai dengan argumen fungsi dengan mengekstraknya daripada nilai yang diberikan kepada parameter `input` dalam panggilan Responses API. Di bawah ialah peringatan tentang nilai `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Seperti yang anda lihat, `student`, `Azure` dan `beginner` diekstrak daripada `messages` dan ditetapkan sebagai input kepada fungsi. Menggunakan fungsi dengan cara ini ialah kaedah yang bagus untuk mengekstrak maklumat daripada gesaan, di samping memberikan struktur kepada LLM dan menyediakan kefungsian yang boleh digunakan semula.

Seterusnya, kita perlu melihat cara menggunakan ini dalam aplikasi kita.

## Mengintegrasikan Panggilan Fungsi ke dalam Aplikasi

Selepas menguji respons berformat daripada LLM, kini kita boleh mengintegrasikannya ke dalam aplikasi.

### Mengurus aliran

Untuk mengintegrasikan ini ke dalam aplikasi kita, mari ikuti langkah-langkah berikut:

1. Pertama, mari buat panggilan kepada perkhidmatan OpenAI dan ekstrak item panggilan fungsi daripada respons `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Sekarang kita akan mentakrifkan fungsi yang akan memanggil Microsoft Learn API untuk mendapatkan senarai kursus:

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

   Perhatikan bahawa kini kita mencipta fungsi Python sebenar yang dipadankan dengan nama fungsi yang diperkenalkan dalam pemboleh ubah `functions` . Kita juga membuat panggilan API luaran sebenar untuk mendapatkan data yang diperlukan. Dalam kes ini, kita menggunakan Microsoft Learn API untuk mencari modul latihan.

Baiklah, kita telah mencipta pemboleh ubah `functions` dan fungsi Python yang sepadan. Bagaimanakah kita memberitahu LLM cara memadankan kedua-duanya supaya fungsi Python kita dipanggil?

1. Untuk mengetahui sama ada kita perlu memanggil fungsi Python, kita perlu memeriksa respons LLM dan melihat sama ada terdapat item `function_call` di dalamnya, kemudian memanggil fungsi yang dinyatakan. Berikut ialah cara melakukan pemeriksaan tersebut:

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

   Tiga baris ini memastikan kita mengekstrak nama fungsi dan argumen, kemudian membuat panggilan:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Di bawah ialah output daripada menjalankan kod kita:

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

1. Sekarang kita akan menghantar mesej yang dikemas kini, `messages` kepada LLM supaya kita boleh menerima respons dalam bahasa semula jadi dan bukannya respons berformat JSON API.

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

## Tugasan

Untuk meneruskan pembelajaran anda tentang Azure OpenAI Function Calling, anda boleh membina:

- Lebih banyak parameter fungsi yang mungkin membantu pelajar mencari lebih banyak kursus.
- Cipta panggilan fungsi lain yang meminta lebih banyak maklumat daripada pelajar, seperti bahasa ibunda mereka
- Cipta pengendalian ralat apabila panggilan fungsi dan/atau panggilan API tidak mengembalikan kursus yang sesuai

Petua: Ikuti [dokumentasi rujukan API Pembelajaran](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) untuk melihat cara dan tempat data ini tersedia.

## Syabas! Teruskan Perjalanan

Selepas melengkapkan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan AI Generatif anda!

Pergi ke Pelajaran 12, tempat kita akan melihat cara untuk [mereka bentuk UX untuk aplikasi AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->