# Membuat prompt tingkat lanjut

[![Membuat Prompt Tingkat Lanjut](../../../translated_images/id/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Mari kita ulas beberapa hal yang telah dipelajari dari bab sebelumnya:

> _Rekayasa_ prompt adalah proses **memandu model menuju respons yang lebih relevan** dengan memberikan instruksi atau konteks yang lebih berguna.

Ada dua langkah dalam menulis prompt: menyusun prompt dengan memberikan konteks yang relevan, dan _optimisasi_, yaitu cara meningkatkan prompt secara bertahap.

Pada tahap ini, kita sudah memahami dasar-dasar penulisan prompt, tetapi kita perlu menggali lebih dalam. Dalam bab ini, Anda akan beralih dari mencoba berbagai prompt menjadi memahami mengapa satu prompt lebih baik daripada yang lain. Anda akan mempelajari cara menyusun prompt dengan mengikuti beberapa teknik dasar yang dapat diterapkan pada LLM apa pun.

## Pendahuluan

Dalam bab ini, kita akan membahas topik-topik berikut:

- Memperluas pengetahuan tentang rekayasa prompt dengan menerapkan berbagai teknik pada prompt Anda.
- Mengonfigurasi prompt agar menghasilkan keluaran yang bervariasi.

## Tujuan pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mampu:

- Menerapkan teknik rekayasa prompt yang meningkatkan hasil prompt Anda.
- Membuat prompt yang menghasilkan keluaran bervariasi atau deterministik.

## Rekayasa prompt

Rekayasa prompt adalah proses membuat prompt yang akan menghasilkan keluaran yang diinginkan. Rekayasa prompt bukan sekadar menulis prompt berupa teks. Rekayasa prompt bukanlah disiplin ilmu teknik, melainkan lebih berupa serangkaian teknik yang dapat Anda terapkan untuk mendapatkan hasil yang diinginkan.

### Contoh prompt

Mari kita lihat prompt dasar seperti ini:

> Buat 10 pertanyaan tentang geografi.

Dalam prompt ini, sebenarnya Anda menerapkan serangkaian teknik prompt yang berbeda.

Mari kita uraikan.

- **Konteks**, Anda menentukan bahwa prompt harus membahas "geografi".
- **Membatasi keluaran**, Anda menginginkan tidak lebih dari 10 pertanyaan.

### Keterbatasan prompt sederhana

Anda mungkin mendapatkan hasil yang diinginkan, atau mungkin juga tidak. Pertanyaan Anda akan dibuat, tetapi geografi adalah topik yang luas dan Anda mungkin tidak mendapatkan yang diinginkan karena alasan berikut:

- **Topik luas**, Anda tidak tahu apakah pertanyaannya akan membahas negara, ibu kota, sungai, dan sebagainya.
- **Format**, bagaimana jika Anda ingin pertanyaannya diformat dengan cara tertentu?

Seperti yang Anda lihat, ada banyak hal yang perlu dipertimbangkan saat membuat prompt.

Sejauh ini, kita telah melihat contoh prompt sederhana, tetapi AI generatif mampu melakukan jauh lebih banyak untuk membantu orang dalam berbagai peran dan industri. Selanjutnya, mari kita pelajari beberapa teknik dasar.

### Teknik membuat prompt

Pertama, kita perlu memahami bahwa pembuatan prompt adalah sifat _emergen_ dari LLM. Artinya, ini bukan fitur yang ditanamkan ke dalam model, melainkan sesuatu yang kita temukan saat menggunakan model.

Ada beberapa teknik dasar yang dapat kita gunakan untuk membuat prompt bagi LLM. Mari kita pelajari.

- **Prompt zero-shot**, ini adalah bentuk pembuatan prompt yang paling dasar. Ini adalah satu prompt yang meminta respons dari LLM hanya berdasarkan data pelatihannya.
- **Prompt few-shot**, jenis prompt ini memandu LLM dengan memberikan satu atau lebih contoh yang dapat diandalkan untuk menghasilkan responsnya.
- **Rantai pemikiran**, jenis prompt ini memberi tahu LLM cara menguraikan masalah menjadi beberapa langkah.
- **Pengetahuan yang dihasilkan**, untuk meningkatkan respons terhadap prompt, Anda dapat memberikan fakta atau pengetahuan yang dihasilkan sebagai tambahan pada prompt.
- **Dari yang paling sederhana ke yang paling kompleks**, seperti rantai pemikiran, teknik ini menguraikan masalah menjadi serangkaian langkah, lalu meminta langkah-langkah tersebut dilakukan secara berurutan.
- **Penyempurnaan mandiri**, teknik ini meminta LLM mengkritik keluarannya, lalu memintanya untuk memperbaikinya.
- **Prompt maieutik**. Tujuan teknik ini adalah memastikan jawaban LLM benar dengan meminta LLM menjelaskan berbagai bagian dari jawabannya. Ini adalah salah satu bentuk penyempurnaan mandiri.

### Prompt zero-shot

Gaya prompt ini sangat sederhana, terdiri dari satu prompt. Teknik ini mungkin yang Anda gunakan saat mulai mempelajari LLM. Berikut contohnya:

- Prompt: "Apa itu Aljabar?"
- Jawaban: "Aljabar adalah cabang matematika yang mempelajari simbol matematika dan aturan untuk memanipulasi simbol-simbol tersebut."

### Prompt few-shot

Gaya prompt ini membantu model dengan memberikan beberapa contoh beserta permintaan. Prompt ini terdiri dari satu prompt dengan data tambahan yang spesifik untuk tugas tersebut. Berikut contohnya:

- Prompt: "Tulislah puisi dengan gaya Shakespeare. Berikut beberapa contoh soneta Shakespeare:
  Soneta 18: 'Haruskah kubandingkan dirimu dengan hari musim panas? Engkau lebih indah dan lebih lembut...'
  Soneta 116: 'Jangan biarkan aku menghalangi pernikahan dua jiwa sejati. Cinta bukanlah cinta jika berubah saat perubahan datang...'
  Soneta 132: 'Matamu kucintai, dan keduanya, seakan mengasihaniku, mengetahui hatimu menyiksaku dengan rasa jijik,...'
  Sekarang, tulislah soneta tentang keindahan bulan."
- Jawaban: "Di langit, bulan berkilau lembut, dalam cahaya perak yang memancarkan pesonanya yang halus,..."

Contoh memberi LLM konteks, format, atau gaya keluaran yang diinginkan. Contoh membantu model memahami tugas tertentu dan menghasilkan respons yang lebih akurat dan relevan.

### Rantai pemikiran

Rantai pemikiran adalah teknik yang sangat menarik karena teknik ini mengarahkan LLM melalui serangkaian langkah. Gagasannya adalah memberikan instruksi kepada LLM sedemikian rupa sehingga LLM memahami cara melakukan sesuatu. Perhatikan contoh berikut, dengan dan tanpa rantai pemikiran:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM menjawab 5, yang salah. Jawaban yang benar adalah 1 apel, berdasarkan perhitungan (5 -3 -2 + 1 = 1).

Jadi, bagaimana kita bisa mengajari LLM agar melakukan ini dengan benar?

Mari kita coba rantai pemikiran. Menerapkan rantai pemikiran berarti:

1. Berikan contoh serupa kepada LLM.
1. Tunjukkan perhitungannya dan cara menghitungnya dengan benar.
1. Berikan prompt awal.

Berikut caranya:

- Prompt: "Lisa memiliki 7 apel, membuang 1 apel, memberikan 4 apel kepada Bart, lalu Bart mengembalikan satu apel:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice memiliki 5 apel, membuang 3 apel, memberikan 2 apel kepada Bob, lalu Bob mengembalikan satu apel. Berapa apel yang dimiliki Alice?"
  Jawaban: 1

Perhatikan bahwa kita menulis prompt yang jauh lebih panjang dengan contoh lain, perhitungan, lalu prompt awal, dan kita memperoleh jawaban yang benar, yaitu 1.

Seperti yang Anda lihat, rantai pemikiran adalah teknik yang sangat ampuh.

### Pengetahuan yang dihasilkan

Sering kali, saat ingin menyusun prompt, Anda ingin menggunakan data perusahaan Anda sendiri. Anda ingin sebagian prompt berasal dari perusahaan, sedangkan bagian lainnya berupa prompt yang sebenarnya Anda perlukan.

Sebagai contoh, inilah tampilan prompt Anda jika Anda bergerak di bidang asuransi:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Di atas, Anda dapat melihat cara menyusun prompt menggunakan templat. Dalam templat tersebut terdapat sejumlah variabel, yang ditandai dengan `{{variable}}`, yang akan diganti dengan nilai sebenarnya dari API perusahaan.

Berikut contoh tampilan prompt setelah variabel diganti dengan konten dari perusahaan Anda:

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- Car, cheap, 500 USD
- Car, expensive, 1100 USD
- Home, cheap, 600 USD
- Home, expensive, 1200 USD
- Life, cheap, 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000
Requirements: Car, Home, and Life insurance
```

Menjalankan prompt ini melalui LLM akan menghasilkan respons seperti berikut:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Seperti yang Anda lihat, prompt tersebut juga menyarankan asuransi jiwa, padahal seharusnya tidak. Hasil ini menunjukkan bahwa kita perlu mengoptimalkan prompt dengan membuatnya lebih jelas tentang hal-hal yang diperbolehkan. Setelah beberapa kali _coba-coba_, kita mendapatkan prompt berikut:

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- type: Car, cheap, cost: 500 USD
- type: Car, expensive, cost: 1100 USD
- type: Home, cheap, cost: 600 USD
- type: Home, expensive, cost: 1200 USD
- type: Life, cheap, cost: 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000 restrict choice to types: Car, Home
```

Perhatikan bahwa penambahan _jenis_ dan _biaya_, serta penggunaan kata kunci _batasi_, membantu LLM memahami apa yang kita inginkan.

Sekarang kita mendapatkan respons berikut:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Contoh ini bertujuan menunjukkan bahwa meskipun kita menggunakan teknik dasar seperti _pengetahuan yang dihasilkan_, dalam kebanyakan kasus kita tetap perlu mengoptimalkan prompt untuk mendapatkan hasil yang diinginkan.

### Dari yang paling sederhana ke yang paling kompleks

Gagasan di balik prompt dari yang paling sederhana ke yang paling kompleks adalah menguraikan masalah besar menjadi submasalah. Dengan begitu, Anda membantu memandu LLM untuk "menaklukkan" masalah yang lebih besar. Contoh yang baik adalah ilmu data, ketika Anda dapat meminta LLM membagi masalah seperti ini:

> Prompt: Bagaimana cara melakukan ilmu data dalam 5 langkah?

Dengan asisten AI yang menjawab:

1. Kumpulkan data
1. Bersihkan data
1. Analisis data
1. Buat plot data
1. Sajikan data

### Penyempurnaan mandiri, mengkritik hasil

Dengan AI generatif dan LLM, Anda tidak bisa begitu saja memercayai keluarannya. Anda perlu memverifikasinya. Bagaimanapun, LLM hanya menyajikan hal yang paling mungkin untuk dikatakan selanjutnya, bukan hal yang benar. Oleh karena itu, sebaiknya minta LLM mengkritik dirinya sendiri. Inilah yang membawa kita pada teknik penyempurnaan mandiri.

Cara kerjanya adalah dengan mengikuti langkah-langkah berikut:

1. Prompt awal yang meminta LLM menyelesaikan masalah
1. LLM menjawab
1. Anda mengkritik jawaban dan meminta AI memperbaikinya
1. LLM menjawab lagi, kali ini dengan mempertimbangkan kritik dan menyarankan solusi yang telah dihasilkannya

Anda dapat mengulangi proses ini sebanyak yang Anda inginkan.

Berikut contoh penggunaan teknik ini:

> Prompt: "Buat API Web Python dengan rute produk dan pelanggan"

Jawaban AI:

```python
import flask
app = Flask(__name__)

@app.route('/products')
def products():
    return 'Products'

@app.route('/customers')
def customers():
    return 'Customers'
```

> Prompt: sarankan 3 perbaikan untuk kode di atas

Jawaban AI:

```text
Sure, here are three suggestions to improve the code:

Import the correct module: The first line should import Flask instead of flask. The correct import statement should be from flask import Flask.

Add a main function: Add a if __name__ == '__main__': block to the end of the file to run the application when the file is executed.

Use f-strings: Use f-strings to format the return statements in the route functions. For example, return 'Products' can be changed to return f'This is the {request.path} page'.
```

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/products')
def products():
    return f'This is the {request.path} page'

@app.route('/customers')
def customers():
    return f'This is the {request.path} page'

if __name__ == '__main__':
    app.run()
```

Seperti yang Anda lihat, respons AI di atas menyempurnakan kode yang disarankan pertama kali berkat kritik terhadap jawaban pertama.

### Prompt maieutik

Prompt maieutik adalah teknik yang mirip dengan penyempurnaan mandiri, tetapi lebih berfokus pada meminta LLM menjelaskan dirinya sendiri. Tujuannya adalah mengurangi inkonsistensi dalam keluaran LLM untuk memastikan LLM mendapatkan jawaban yang benar. Alur kerja yang harus diikuti adalah:

1. Minta LLM menjawab sebuah pertanyaan
1. Untuk setiap bagian jawaban, minta LLM menjelaskannya dengan lebih terperinci.
1. Jika terdapat inkonsistensi, abaikan bagian yang tidak konsisten.

Ulangi langkah 2 dan 3 sampai Anda meninjau semua bagian dan merasa puas dengan jawabannya.

Berikut contoh prompt:

> prompt: Bagaimana cara membuat rencana krisis untuk memitigasi pandemi dalam 5 langkah?
> Jawaban LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Lima langkah telah diidentifikasi, tetapi bisakah kita memastikan bahwa langkah-langkah tersebut benar? Mari minta LLM menjelaskan setiap langkah:

> prompt: Jelaskan langkah pertama dengan lebih terperinci. Apa saja risiko pandemi secara terperinci?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Pada tahap ini, kita ingin memastikan LLM memberikan jawaban yang benar. Jadi, kita memintanya menjelaskan risiko pertama dengan lebih terperinci dan berharap penjelasannya konsisten dengan jawaban di atas:

> prompt: Dalam pandemi, apa risiko terbesar dan mengapa?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Apa dua risiko terbesar dalam pandemi?

```text
The two biggest risks are loss of life and loss of business.
```

Pada tahap ini, jawaban LLM konsisten dan menyebut "kehidupan" dan "bisnis" sebagai dua risiko utama. Sekarang kita dapat melanjutkan ke langkah berikutnya dengan cukup yakin. Namun, kita tidak boleh memercayai LLM begitu saja; kita harus selalu memverifikasi keluarannya.

## Variasikan keluaran Anda

LLM pada dasarnya bersifat nondeterministik, artinya Anda akan mendapatkan hasil yang berbeda setiap kali menjalankan prompt yang sama. Sebagai contoh, cobalah prompt berikut:

> "Buat kode untuk API Web Python"

```python
# Import necessary modules
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result as JSON
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

Menjalankan prompt yang sama lagi akan menghasilkan respons yang sedikit berbeda:

```python
#import necessary packages
import flask
from flask import request, jsonify

#create the Flask application
app = flask.Flask(__name__)
app.config["DEBUG"] = True

#create a list of books
books = [
    {'id': 0,
     'title': 'A Fire Upon the Deep',
     'author': 'Vernor Vinge',
     'first_sentence': 'The coldsleep itself was dreamless.',
     'year_published': '1992'},
    {'id': 1,
     'title': 'The Ones Who Walk Away From Omelas',
     'author': 'Ursula K. Le Guin',
     'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.',
     'published': '1973'},
    {'id': 2,
     'title': 'Dhalgren',
     'author': 'Samuel R. Delany',
     'first_sentence': 'to wound the autumnal city.',
     'published': '1975'}
]

#create an endpoint for the API
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Books API</h1>
<p>A prototype API for retrieving books.</p>'''

#create an endpoint to return all books
@app.route('/api/v1/resources/books/all', methods=['GET'])
def api_all():
    return jsonify(books)

#create an endpoint to return a single book
@app.route('/api/v1/resources/books', methods=['GET'])
def api_id():
    #check if an ID was provided as part of the URL
    #if ID is provided, assign it to a variable
    #if no ID is provided, display an error
    if 'id' in request.args:
        id = int(request.args['id'])
    else:
        return "Error: No id field provided. Please specify an id."

    #create an empty list for our results
    results = []

    #loop through the data and match results that fit the requested ID
    #IDs are unique, but other fields might return many results
    for book in books:
        if book['id'] == id:
            results.append(book)

    #use the jsonify function from Flask to convert our list of
    #Python dictionaries to the JSON format
    return jsonify(results)

app.run()
```

> Jadi, apakah keluaran yang bervariasi menjadi masalah?

Tergantung pada apa yang ingin Anda lakukan. Jika Anda menginginkan respons tertentu, ini menjadi masalah. Jika Anda tidak keberatan dengan keluaran yang bervariasi seperti "Buat 3 pertanyaan apa saja tentang geografi", ini bukan masalah.

### Menggunakan temperature untuk memvariasikan keluaran

Baik, kita sudah memutuskan ingin membatasi keluaran agar lebih mudah diprediksi, yaitu lebih deterministik. Bagaimana caranya?

Temperature adalah nilai antara 0 dan 1, dengan 0 sebagai nilai yang paling deterministik dan 1 sebagai nilai yang paling bervariasi. Nilai bawaannya adalah 0.7. Mari kita lihat hasil dua kali menjalankan prompt yang sama dengan temperature diatur ke 0.1:

> "Buat kode untuk API Web Python"

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create an instance of the Flask class
app = flask.Flask(__name__)

#create an endpoint for the API
@app.route('/api/v1/endpoint', methods=['GET'])
def api_endpoint():
    #get the request data
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#function to process the data
def process_data(data):
    #process the data
    result = {'result': 'success'}

    #return the result
    return result

#run the Flask app
if __name__ == '__main__':
    app.run()

```

Menjalankan prompt sekali lagi memberikan hasil berikut:

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create a Flask app
app = flask.Flask(__name__)

#create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    #get the data from the request
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#define the process_data function
def process_data(data):
    #do something with the data
    result = data + 1

    #return the result
    return result

#run the app
if __name__ == '__main__':
    app.run()

```

Hanya ada sedikit perbedaan antara kedua keluaran ini. Kali ini mari lakukan sebaliknya, dengan mengatur temperature ke 0.9:

```python
# Import necessary libraries
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

dan percobaan kedua dengan nilai temperature 0.9:

```python
import flask
from flask import request, jsonify

# create the Flask app
app = flask.Flask(__name__)
app.config['DEBUG'] = True

# create some test data
books = [
    {'id': 0, 'title': 'A Fire Upon The Deep', 'author': 'Vernor Vinge', 'first_sentence': 'The coldsleep itself was dreamless.', 'year_published': '1992'},
    {'id': 1, 'title': 'The Ones Who Walk Away From Omelas', 'author': 'Ursula K. Le Guin', 'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.', 'published': '1973'},
    {'id': 2, 'title': 'Dhalgren', 'author': 'Samuel R. Delany', 'first_sentence': 'to wound the autumnal city.', 'published': '1975'}
]

# create an endpoint
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Welcome to our book API!</h1>'''

@app.route('/api/v1/resources/books

```

Seperti yang Anda lihat, hasilnya sangat bervariasi.

> Catatan, ada parameter lain yang dapat Anda ubah untuk memvariasikan keluaran, seperti top-k, top-p, repetition penalty, length penalty, dan diversity penalty, tetapi semua ini berada di luar cakupan kurikulum ini.

## Praktik yang baik

Ada banyak praktik yang dapat Anda terapkan untuk mencoba mendapatkan hasil yang Anda inginkan. Anda akan menemukan gaya Anda sendiri seiring semakin sering menggunakan prompting.

Selain teknik yang telah kita bahas, ada beberapa praktik baik yang perlu dipertimbangkan saat melakukan prompting pada LLM.

Berikut beberapa praktik baik yang perlu dipertimbangkan:

- **Tentukan konteks**. Konteks itu penting; semakin banyak hal yang dapat Anda tentukan, seperti domain, topik, dan sebagainya, semakin baik.
- Batasi output. Jika Anda menginginkan jumlah item atau panjang tertentu, tentukan hal tersebut.
- **Tentukan apa dan bagaimana**. Ingatlah untuk menyebutkan apa yang Anda inginkan sekaligus bagaimana Anda menginginkannya, misalnya "Buat API Web Python dengan rute products dan customers, bagi menjadi 3 file".
- **Gunakan templat**. Sering kali, Anda ingin memperkaya prompt dengan data dari perusahaan Anda. Gunakan templat untuk melakukannya. Templat dapat memiliki variabel yang Anda ganti dengan data sebenarnya.
- **Eja dengan benar**. LLM mungkin memberikan respons yang benar, tetapi jika Anda mengeja dengan benar, Anda akan mendapatkan respons yang lebih baik.

## Tugas

Dari root repositori, instal dependensi untuk tugas Flask dan solusi referensi.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Jalankan starter dari root repositori.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Berikut kode Python yang menunjukkan cara membuat API sederhana menggunakan Flask:

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def hello():
    name = request.args.get('name', 'World')
    return f'Hello, {name}!'

if __name__ == '__main__':
    app.run()
```

Gunakan asisten AI seperti GitHub Copilot atau ChatGPT dan terapkan teknik "self-refine" untuk meningkatkan kode.

## Solusi

Silakan coba selesaikan tugas dengan menambahkan prompt yang sesuai ke kode.

> [!TIP]
> Susun prompt untuk memintanya melakukan perbaikan; sebaiknya batasi jumlah perbaikan. Anda juga dapat meminta perbaikan dengan cara tertentu, misalnya dari segi arsitektur, performa, keamanan, dan sebagainya.

[Solusi](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Setelah menghentikan server starter, jalankan solusi menggunakan lingkungan Python yang sama.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Uji pemahaman

Mengapa saya perlu menggunakan prompting chain-of-thought? Tunjukkan 1 jawaban yang benar dan 2 jawaban yang salah.

1. Untuk mengajari LLM cara menyelesaikan masalah.
1. B, Untuk mengajari LLM menemukan kesalahan dalam kode.
1. C, Untuk menginstruksikan LLM agar menghasilkan solusi yang berbeda.

A: 1, karena chain-of-thought adalah tentang menunjukkan kepada LLM cara menyelesaikan masalah dengan memberikannya serangkaian langkah, serta masalah serupa dan cara penyelesaiannya.

## 🚀 Tantangan

Anda baru saja menggunakan teknik self-refine dalam tugas ini. Ambil program apa pun yang pernah Anda buat dan pertimbangkan perbaikan apa yang ingin Anda terapkan. Sekarang gunakan teknik self-refine untuk menerapkan perubahan yang diusulkan. Bagaimana menurut Anda hasilnya, lebih baik atau lebih buruk?

## Kerja Bagus! Lanjutkan Pembelajaran Anda

Setelah menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif kami](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) untuk terus meningkatkan pengetahuan Anda tentang AI Generatif!

Buka Pelajaran 6, tempat kita akan menerapkan pengetahuan Rekayasa Prompt dengan [membangun aplikasi pembuatan teks](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->