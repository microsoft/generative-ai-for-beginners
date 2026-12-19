# Membuat prompt tingkat lanjut

[![Membuat Prompt Tingkat Lanjut](../../../translated_images/id/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Mari kita ulas kembali beberapa hal yang telah dipelajari di bab sebelumnya:

> Rekayasa _prompt_ adalah proses yang digunakan untuk **mengarahkan model agar memberikan respons yang lebih relevan** dengan memberikan instruksi atau konteks yang lebih berguna.

Ada juga dua langkah dalam menulis prompt: menyusun prompt dengan memberikan konteks yang relevan, dan _mengoptimalkannya_, secara bertahap untuk meningkatkan prompt.

Pada tahap ini, kita telah memahami dasar-dasar penulisan prompt, tetapi kita perlu mempelajarinya lebih dalam. Dalam bab ini, Anda akan beralih dari mencoba berbagai prompt menjadi memahami alasan satu prompt lebih baik daripada yang lain. Anda akan mempelajari cara menyusun prompt dengan mengikuti beberapa teknik dasar yang dapat diterapkan pada LLM apa pun.

## Pendahuluan

Dalam bab ini, kita akan membahas topik-topik berikut:

- Kembangkan pengetahuan Anda tentang rekayasa prompt dengan menerapkan berbagai teknik pada prompt Anda.
- Konfigurasikan prompt Anda agar menghasilkan keluaran yang bervariasi.

## Tujuan pembelajaran

Setelah menyelesaikan pelajaran ini, Anda akan mampu:

- Menerapkan teknik rekayasa prompt yang meningkatkan hasil prompt Anda.
- Membuat prompt yang menghasilkan keluaran bervariasi atau deterministik.

## Rekayasa prompt

Rekayasa prompt adalah proses membuat prompt yang akan menghasilkan keluaran yang diinginkan. Rekayasa prompt tidak hanya sebatas menulis teks prompt. Rekayasa prompt bukanlah disiplin ilmu teknik, melainkan sekumpulan teknik yang dapat diterapkan untuk mendapatkan hasil yang diinginkan.

### Contoh sebuah prompt

Mari kita gunakan prompt dasar seperti ini:

> Buat 10 pertanyaan tentang geografi.

Dalam prompt ini, sebenarnya Anda menerapkan beberapa teknik prompt yang berbeda.

Mari kita uraikan.

- **Konteks**, Anda menetapkan bahwa topiknya harus tentang "geografi".
- **Membatasi keluaran**, Anda menginginkan paling banyak 10 pertanyaan.

### Keterbatasan prompt sederhana

Anda mungkin mendapatkan hasil yang diinginkan, mungkin juga tidak. Pertanyaan Anda akan dibuat, tetapi geografi adalah topik yang luas dan Anda mungkin tidak mendapatkan hasil yang diinginkan karena alasan berikut:

- **Topik luas**, Anda tidak tahu apakah pertanyaannya akan membahas negara, ibu kota, sungai, dan sebagainya.
- **Format**, Bagaimana jika Anda ingin pertanyaan diformat dengan cara tertentu?

Seperti yang Anda lihat, ada banyak hal yang perlu dipertimbangkan saat membuat prompt.

Sejauh ini, kita telah melihat contoh prompt sederhana, tetapi AI generatif mampu melakukan jauh lebih banyak untuk membantu orang dalam berbagai peran dan industri. Selanjutnya, mari kita pelajari beberapa teknik dasar.

### Teknik membuat prompt

Pertama, kita perlu memahami bahwa pembuatan prompt merupakan _sifat emergen_ dari LLM, yang berarti bahwa ini bukan fitur yang dibangun ke dalam model, melainkan sesuatu yang kita temukan saat menggunakan model.

Ada beberapa teknik dasar yang dapat kita gunakan untuk membuat prompt bagi LLM. Mari kita pelajari.

- **Prompt zero-shot**, ini adalah bentuk pembuatan prompt yang paling dasar. Ini adalah satu prompt yang meminta respons dari LLM hanya berdasarkan data pelatihannya.
- **Prompt few-shot**, jenis prompt ini memandu LLM dengan memberikan satu contoh atau lebih yang dapat dijadikan acuan untuk menghasilkan respons.
- **Rantai pemikiran**, jenis prompt ini memberi tahu LLM cara memecah suatu masalah menjadi beberapa langkah.
- **Pengetahuan yang dihasilkan**, untuk meningkatkan respons terhadap prompt, Anda dapat menambahkan fakta atau pengetahuan yang dihasilkan ke dalam prompt.
- **Dari yang paling sederhana ke yang paling kompleks**, seperti rantai pemikiran, teknik ini memecah masalah menjadi serangkaian langkah, lalu meminta agar langkah-langkah tersebut dilakukan secara berurutan.
- **Penyempurnaan mandiri**, teknik ini mengkritisi keluaran LLM, lalu memintanya untuk memperbaiki keluaran tersebut.
- **Prompt maieutik**. Tujuan Anda di sini adalah memastikan jawaban LLM benar dengan memintanya menjelaskan berbagai bagian dari jawaban tersebut. Ini merupakan bentuk penyempurnaan mandiri.

### Prompt zero-shot

Gaya pembuatan prompt ini sangat sederhana, hanya terdiri dari satu prompt. Teknik ini mungkin yang Anda gunakan saat mulai mempelajari LLM. Berikut contohnya:

- Prompt: "Apa itu aljabar?"
- Jawaban: "Aljabar adalah cabang matematika yang mempelajari simbol matematika dan aturan untuk memanipulasi simbol-simbol tersebut."

### Prompt few-shot

Gaya pembuatan prompt ini membantu model dengan memberikan beberapa contoh bersama permintaan. Prompt ini terdiri dari satu prompt dengan data tambahan yang khusus untuk tugas tersebut. Berikut contohnya:

- Prompt: "Tulislah puisi dengan gaya Shakespeare. Berikut beberapa contoh soneta Shakespeare:
  Soneta 18: 'Haruskah kubandingkan dirimu dengan hari musim panas? Engkau lebih indah dan lebih lembut...'
  Soneta 116: 'Jangan biarkan aku menghalangi pernikahan jiwa-jiwa sejati. Cinta bukanlah cinta jika berubah saat perubahan datang...'
  Soneta 132: 'Matamu kucintai, dan keduanya, seolah mengasihaniku, mengetahui hatimu menyiksaku dengan rasa tak suka,...'
  Sekarang, tulislah soneta tentang keindahan bulan."
- Jawaban: "Di langit, bulan bersinar lembut, dalam cahaya keperakan yang memancarkan pesonanya,..."

Contoh memberikan konteks, format, atau gaya keluaran yang diinginkan kepada LLM. Contoh membantu model memahami tugas tertentu dan menghasilkan respons yang lebih akurat dan relevan.

### Rantai pemikiran

Rantai pemikiran adalah teknik yang sangat menarik karena teknik ini memandu LLM melalui serangkaian langkah. Idenya adalah memberikan instruksi kepada LLM sedemikian rupa agar model memahami cara melakukan sesuatu. Perhatikan contoh berikut, dengan dan tanpa rantai pemikiran:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM menjawab 5, yang keliru. Jawaban yang benar adalah 1 apel, berdasarkan perhitungan (5 -3 -2 + 1 = 1).

Jadi, bagaimana kita dapat mengajari LLM agar melakukan ini dengan benar?

Mari kita coba rantai pemikiran. Menerapkan rantai pemikiran berarti:

1. Berikan contoh serupa kepada LLM.
1. Tunjukkan perhitungannya dan cara menghitungnya dengan benar.
1. Berikan prompt asli.

Begini caranya:

- Prompt: "Lisa punya 7 apel, membuang 1 apel, memberikan 4 apel kepada Bart, lalu Bart mengembalikan satu apel:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice punya 5 apel, membuang 3 apel, memberikan 2 apel kepada Bob, lalu Bob mengembalikan satu apel. Berapa apel yang dimiliki Alice?"
  Jawaban: 1

Perhatikan bahwa kita menulis prompt yang jauh lebih panjang dengan contoh lain, perhitungan, lalu prompt asli, dan akhirnya mendapatkan jawaban yang benar, yaitu 1.

Seperti yang Anda lihat, rantai pemikiran adalah teknik yang sangat ampuh.

### Pengetahuan yang dihasilkan

Sering kali, saat ingin menyusun prompt, Anda ingin menggunakan data perusahaan sendiri. Sebagian prompt berasal dari perusahaan, sedangkan bagian lainnya merupakan prompt sebenarnya yang ingin Anda gunakan.

Sebagai contoh, berikut bentuk prompt yang dapat Anda gunakan jika Anda bekerja di bidang asuransi:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Di atas, Anda dapat melihat bagaimana prompt disusun menggunakan templat. Di dalam templat terdapat sejumlah variabel, yang ditandai dengan `{{variable}}`, yang akan diganti dengan nilai sebenarnya dari API perusahaan.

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

Seperti yang Anda lihat, prompt tersebut juga menyarankan asuransi jiwa, padahal seharusnya tidak. Hasil ini menunjukkan bahwa kita perlu mengoptimalkan prompt dengan memperjelas hal-hal yang diperbolehkan. Setelah beberapa kali _mencoba-coba_, kita mendapatkan prompt berikut:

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

Perhatikan bahwa menambahkan _jenis_ dan _biaya_ serta menggunakan kata kunci _batasi_ membantu LLM memahami apa yang kita inginkan.

Sekarang, kita mendapatkan respons berikut:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Tujuan contoh ini adalah menunjukkan bahwa meskipun kita menggunakan teknik dasar seperti _pengetahuan yang dihasilkan_, dalam kebanyakan kasus, kita tetap perlu mengoptimalkan prompt untuk mendapatkan hasil yang diinginkan.

### Dari yang paling sederhana ke yang paling kompleks

Tujuan prompt dari yang paling sederhana ke yang paling kompleks adalah memecah masalah besar menjadi beberapa submasalah. Dengan begitu, Anda membantu memandu LLM untuk "menaklukkan" masalah yang lebih besar. Contoh yang baik adalah ilmu data, ketika Anda dapat meminta LLM membagi masalah seperti ini:

> Prompt: Bagaimana cara melakukan ilmu data dalam 5 langkah?

Asisten AI Anda akan menjawab:

1. Mengumpulkan data
1. Membersihkan data
1. Menganalisis data
1. Membuat plot data
1. Menyajikan data

### Penyempurnaan mandiri, kritik terhadap hasil

Dengan AI generatif dan LLM, Anda tidak dapat langsung memercayai keluarannya. Anda perlu memverifikasinya. Bagaimanapun, LLM hanya menyajikan hal yang paling mungkin dikatakan selanjutnya, bukan hal yang benar. Karena itu, sebaiknya kita meminta LLM mengkritik dirinya sendiri. Inilah dasar teknik penyempurnaan mandiri.

Cara kerjanya adalah dengan mengikuti langkah-langkah berikut:

1. Prompt awal yang meminta LLM menyelesaikan masalah
1. LLM menjawab
1. Anda mengkritik jawaban tersebut dan meminta AI memperbaikinya
1. LLM menjawab lagi, kali ini dengan mempertimbangkan kritik dan mengusulkan solusi yang ditemukannya

Anda dapat mengulangi proses ini sebanyak yang diinginkan.

Berikut contoh penggunaan teknik ini:

> Prompt: "Buat API Web Python dengan rute products dan customers"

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

Seperti yang Anda lihat, respons AI di atas menyempurnakan kode yang disarankan pertama berkat kritik terhadap jawaban pertama.

### Prompt maieutik

Prompt maieutik adalah teknik yang mirip dengan penyempurnaan mandiri, tetapi lebih berfokus pada meminta LLM menjelaskan jawabannya. Tujuannya adalah mengurangi inkonsistensi dalam keluaran LLM untuk memastikan model mencapai jawaban yang benar. Alur kerja yang perlu diikuti adalah:

1. Minta LLM menjawab pertanyaan
1. Untuk setiap bagian jawaban, minta LLM menjelaskannya dengan lebih mendalam.
1. Jika terdapat inkonsistensi, buang bagian-bagian yang tidak konsisten.

Ulangi langkah 2 dan 3 sampai Anda membahas semua bagian dan merasa puas dengan jawabannya.

Berikut contoh prompt:

> prompt: Bagaimana cara membuat rencana krisis untuk mengurangi dampak pandemi dalam 5 langkah?
> Jawaban LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

LLM telah mengidentifikasi 5 langkah, tetapi bisakah kita memastikan bahwa ini benar? Mari minta LLM menjelaskan setiap langkah:

> prompt: Jelaskan langkah pertama dengan lebih terperinci. Apa saja risiko pandemi secara terperinci?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Pada tahap ini, kita ingin memastikan bahwa LLM benar, jadi kita memintanya menjelaskan risiko pertama dengan lebih terperinci dan berharap penjelasannya konsisten dengan jawaban di atas:

> prompt: Dalam pandemi, apa risiko terbesar dan mengapa?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Apa dua risiko terbesar dalam pandemi?

```text
The two biggest risks are loss of life and loss of business.
```

Pada tahap ini, jawaban LLM konsisten dan menyebutkan "nyawa" dan "bisnis" sebagai dua risiko teratas. Sekarang kita dapat melanjutkan ke langkah berikutnya dengan keyakinan yang cukup. Namun, kita tidak boleh memercayai LLM begitu saja; kita harus selalu memverifikasi keluarannya.

## Variasikan keluaran Anda

LLM pada dasarnya bersifat nondeterministik, artinya Anda akan mendapatkan hasil yang berbeda setiap kali menjalankan prompt yang sama. Coba prompt berikut, misalnya:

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

Menjalankan prompt yang sama sekali lagi menghasilkan respons yang sedikit berbeda:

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

Tergantung pada tujuan Anda. Jika Anda menginginkan respons tertentu, hal ini menjadi masalah. Jika Anda tidak keberatan dengan keluaran yang bervariasi, seperti "Buat 3 pertanyaan apa saja tentang geografi", maka hal ini bukan masalah.

### Menggunakan temperature untuk memvariasikan keluaran

Baiklah, kita telah memutuskan untuk membatasi keluaran agar lebih mudah diprediksi, yaitu lebih deterministik. Bagaimana caranya?

Temperature adalah nilai antara 0 dan 1, dengan 0 sebagai nilai paling deterministik dan 1 sebagai nilai paling bervariasi. Nilai default-nya adalah 0,7. Mari kita lihat hasil dari dua kali menjalankan prompt yang sama dengan temperature 0,1:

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

Menjalankan prompt sekali lagi menghasilkan keluaran berikut:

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

Hanya ada sedikit perbedaan antara kedua keluaran ini. Kali ini, mari kita lakukan sebaliknya dan menetapkan temperature ke 0,9:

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

dan percobaan kedua dengan nilai temperature 0,9:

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

> Perhatikan bahwa ada parameter lain yang dapat diubah untuk memvariasikan keluaran, seperti top-k, top-p, penalti repetisi, penalti panjang, dan penalti keberagaman, tetapi hal-hal ini berada di luar cakupan kurikulum ini.

## Praktik yang baik

Ada banyak praktik yang dapat Anda terapkan untuk mencoba mendapatkan hasil yang diinginkan. Anda akan menemukan gaya Anda sendiri seiring semakin sering menggunakan prompting.

Selain teknik yang telah kita bahas, ada beberapa praktik baik yang perlu dipertimbangkan saat melakukan prompting pada LLM.

Berikut beberapa praktik baik yang perlu dipertimbangkan:

- **Tentukan konteks**. Konteks itu penting. Semakin banyak detail yang dapat Anda tentukan, seperti domain, topik, dan sebagainya, semakin baik.
- Batasi output. Jika Anda menginginkan jumlah item atau panjang tertentu, tentukan secara spesifik.
- **Tentukan apa yang diinginkan dan bagaimana caranya**. Ingatlah untuk menyebutkan apa yang Anda inginkan sekaligus bagaimana Anda menginginkannya, misalnya "Buat API Web Python dengan rute products dan customers, lalu bagi menjadi 3 file".
- **Gunakan templat**. Sering kali, Anda ingin memperkaya prompt dengan data dari perusahaan Anda. Gunakan templat untuk melakukannya. Templat dapat memiliki variabel yang Anda ganti dengan data sebenarnya.
- **Eja dengan benar**. LLM mungkin memberikan respons yang benar, tetapi jika Anda mengeja dengan benar, respons yang diberikan akan lebih baik.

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

Gunakan asisten AI seperti GitHub Copilot atau ChatGPT dan terapkan teknik "self-refine" untuk menyempurnakan kode.

## Solusi

Cobalah menyelesaikan tugas dengan menambahkan prompt yang sesuai ke dalam kode.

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
1. C, Untuk menginstruksikan LLM agar menghasilkan solusi yang berbeda-beda.

A: 1, karena chain-of-thought bertujuan menunjukkan kepada LLM cara menyelesaikan masalah dengan memberikan serangkaian langkah, serta contoh masalah serupa dan cara menyelesaikannya.

## 🚀 Tantangan

Anda baru saja menggunakan teknik self-refine dalam tugas. Ambil program apa pun yang telah Anda buat dan pikirkan perbaikan apa yang ingin Anda terapkan. Lalu gunakan teknik self-refine untuk menerapkan perubahan yang diusulkan. Bagaimana menurut Anda hasilnya, lebih baik atau lebih buruk?

## Kerja Bagus! Lanjutkan Pembelajaran Anda

Setelah menyelesaikan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kami untuk terus meningkatkan pengetahuan Anda tentang AI Generatif!

Buka Pelajaran 6, tempat kita akan menerapkan pengetahuan kita tentang Prompt Engineering dengan [membangun aplikasi pembuatan teks](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->