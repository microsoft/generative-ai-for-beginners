# Mencipta prompt lanjutan

[![Creating Advanced Prompts](../../../translated_images/ms/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Mari kita imbas kembali beberapa perkara yang telah dipelajari dalam bab sebelumnya:

> _Kejuruteraan_ prompt ialah proses **membimbing model ke arah respons yang lebih relevan** dengan memberikan arahan atau konteks yang lebih berguna.

Terdapat juga dua langkah untuk menulis prompt: membina prompt dengan memberikan konteks yang relevan, dan _pengoptimuman_, iaitu cara untuk menambah baik prompt secara beransur-ansur.

Setakat ini, kita mempunyai pemahaman asas tentang cara menulis prompt, tetapi kita perlu mendalaminya. Dalam bab ini, anda akan beralih daripada mencuba pelbagai prompt kepada memahami sebab satu prompt lebih baik daripada yang lain. Anda akan belajar cara membina prompt dengan mengikuti beberapa teknik asas yang boleh digunakan pada mana-mana LLM.

## Pengenalan

Dalam bab ini, kita akan membincangkan topik berikut:

- Luaskan pengetahuan anda tentang kejuruteraan prompt dengan menggunakan teknik yang berbeza pada prompt anda.
- Mengkonfigurasi prompt anda untuk mempelbagaikan output.

## Matlamat pembelajaran

Selepas melengkapkan pelajaran ini, anda akan dapat:

- Menggunakan teknik kejuruteraan prompt yang meningkatkan hasil prompt anda.
- Melaksanakan prompting yang sama ada pelbagai atau deterministik.

## Kejuruteraan prompt

Kejuruteraan prompt ialah proses mencipta prompt yang akan menghasilkan hasil yang diingini. Kejuruteraan prompt bukan sekadar menulis prompt teks. Kejuruteraan prompt bukanlah disiplin kejuruteraan, sebaliknya merupakan satu set teknik yang boleh anda gunakan untuk mendapatkan hasil yang diingini.

### Contoh prompt

Mari kita lihat prompt asas seperti ini:

> Hasilkan 10 soalan tentang geografi.

Dalam prompt ini, anda sebenarnya menggunakan satu set teknik prompt yang berbeza.

Mari kita huraikan perkara ini.

- **Konteks**, anda menetapkan bahawa topiknya ialah "geografi".
- **Mengehadkan output**, anda mahukan tidak lebih daripada 10 soalan.

### Batasan prompting ringkas

Anda mungkin mendapat atau tidak mendapat hasil yang diingini. Soalan anda akan dijana, tetapi geografi ialah topik yang luas dan anda mungkin tidak mendapat apa yang anda mahukan atas sebab-sebab berikut:

- **Topik yang luas**, anda tidak tahu sama ada soalan itu akan berkaitan negara, ibu kota, sungai dan sebagainya.
- **Format**, bagaimana jika anda mahu soalan diformatkan dengan cara tertentu?

Seperti yang anda lihat, terdapat banyak perkara yang perlu dipertimbangkan semasa mencipta prompt.

Setakat ini, kita telah melihat contoh prompt ringkas, tetapi AI generatif mampu melakukan lebih banyak perkara untuk membantu orang ramai dalam pelbagai peranan dan industri. Mari kita terokai beberapa teknik asas seterusnya.

### Teknik prompting

Pertama, kita perlu memahami bahawa prompting ialah sifat _emergen_ bagi LLM, yang bermaksud bahawa ini bukan ciri yang dibina ke dalam model, sebaliknya sesuatu yang kita temui apabila menggunakan model tersebut.

Terdapat beberapa teknik asas yang boleh kita gunakan untuk memberikan prompt kepada LLM. Mari kita terokainya.

- **Prompting zero-shot**, ini ialah bentuk prompting yang paling asas. Ia merupakan satu prompt yang meminta respons daripada LLM berdasarkan data latihannya sahaja.
- **Prompting few-shot**, jenis prompting ini membimbing LLM dengan memberikan 1 atau lebih contoh yang boleh dijadikan sandaran untuk menjana responsnya.
- **Rantaian pemikiran**, jenis prompting ini memberitahu LLM cara membahagikan masalah kepada beberapa langkah.
- **Pengetahuan yang dijana**, untuk meningkatkan respons kepada sesuatu prompt, anda boleh memberikan fakta atau pengetahuan yang dijana sebagai tambahan kepada prompt anda.
- **Daripada paling mudah kepada paling sukar**, seperti rantaian pemikiran, teknik ini membahagikan masalah kepada satu siri langkah dan kemudian meminta langkah-langkah tersebut dilaksanakan mengikut turutan.
- **Penambahbaikan kendiri**, teknik ini melibatkan kritikan terhadap output LLM dan kemudian memintanya untuk menambah baik output tersebut.
- **Prompting maieutik**. Tujuan anda di sini adalah untuk memastikan jawapan LLM betul dan meminta LLM menerangkan pelbagai bahagian jawapan tersebut. Ini ialah satu bentuk penambahbaikan kendiri.

### Prompting zero-shot

Gaya prompting ini sangat ringkas, ia terdiri daripada satu prompt sahaja. Teknik ini mungkin yang anda gunakan semasa mula belajar tentang LLM. Berikut ialah contohnya:

- Prompt: "Apakah itu Algebra?"
- Jawapan: "Algebra ialah cabang matematik yang mengkaji simbol matematik dan peraturan untuk memanipulasi simbol-simbol ini."

### Prompting few-shot

Gaya prompting ini membantu model dengan memberikan beberapa contoh bersama-sama permintaan. Ia terdiri daripada satu prompt dengan data tambahan yang khusus untuk tugas tersebut. Berikut ialah contohnya:

- Prompt: "Tulis sebuah puisi dalam gaya Shakespeare. Berikut ialah beberapa contoh soneta Shakespeare:
  Soneta 18: 'Haruskah aku membandingkanmu dengan hari musim panas? Kau lebih indah dan lebih nyaman...'
  Soneta 116: 'Jangan biarkan aku menghalang perkahwinan dua jiwa yang tulus. Cinta bukanlah cinta jika berubah apabila perubahan ditemui...'
  Soneta 132: 'Matamu kucintai, dan mata itu, seolah-olah mengasihaniku, Mengetahui hatimu menyiksaku dengan rasa hina,...'
  Sekarang, tulis sebuah soneta tentang keindahan bulan."
- Jawapan: "Di langit, bulan bersinar lembut, Dalam cahaya keperakan yang memancarkan keanggunannya,..."

Contoh memberikan konteks, format atau gaya output yang diingini kepada LLM. Contoh membantu model memahami tugas khusus dan menjana respons yang lebih tepat dan relevan.

### Rantaian pemikiran

Rantaian pemikiran ialah teknik yang sangat menarik kerana teknik ini membimbing LLM melalui satu siri langkah. Tujuannya adalah untuk memberikan arahan kepada LLM dengan cara yang membolehkannya memahami cara melakukan sesuatu. Pertimbangkan contoh berikut, dengan dan tanpa rantaian pemikiran:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM menjawab 5, yang tidak betul. Jawapan yang betul ialah 1 biji epal, berdasarkan pengiraan (5 -3 -2 + 1 = 1).

Jadi, bagaimana kita boleh mengajar LLM untuk melakukannya dengan betul?

Mari kita cuba rantaian pemikiran. Menggunakan rantaian pemikiran bermaksud:

1. Berikan contoh yang serupa kepada LLM.
1. Tunjukkan pengiraan dan cara mengiranya dengan betul.
1. Berikan prompt asal.

Beginilah caranya:

- Prompt: "Lisa mempunyai 7 biji epal, membuang 1 biji epal, memberikan 4 biji epal kepada Bart dan Bart memberikan satu biji semula:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice mempunyai 5 biji epal, membuang 3 biji epal, memberikan 2 biji kepada Bob dan Bob memberikan satu biji semula, berapa biji epal yang dimiliki Alice?"
  Jawapan: 1

Perhatikan bahawa kita menulis prompt yang jauh lebih panjang dengan contoh lain, pengiraan dan kemudian prompt asal, lalu kita memperoleh jawapan yang betul, iaitu 1.

Seperti yang anda lihat, rantaian pemikiran ialah teknik yang sangat berkesan.

### Pengetahuan yang dijana

Selalunya, apabila anda ingin membina prompt, anda mahu melakukannya menggunakan data syarikat anda sendiri. Anda mahu sebahagian daripada prompt berasal daripada syarikat dan bahagian yang satu lagi ialah prompt sebenar yang anda perlukan.

Sebagai contoh, beginilah rupa prompt anda jika anda bekerja dalam perniagaan insurans:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Di atas, anda dapat melihat cara prompt dibina menggunakan templat. Dalam templat itu terdapat beberapa pemboleh ubah, yang ditandakan dengan `{{variable}}`, yang akan digantikan dengan nilai sebenar daripada API syarikat.

Berikut ialah contoh rupa prompt selepas pemboleh ubah digantikan dengan kandungan daripada syarikat anda:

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

Menjalankan prompt ini melalui LLM akan menghasilkan respons seperti ini:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Seperti yang anda lihat, prompt itu turut mencadangkan insurans Hayat, sedangkan ia tidak sepatutnya. Hasil ini menunjukkan bahawa kita perlu mengoptimumkan prompt dengan menjadikannya lebih jelas tentang perkara yang boleh dibenarkan. Selepas beberapa _percubaan dan kesilapan_, kita memperoleh prompt berikut:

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

Perhatikan bahawa penambahan _jenis_ dan _kos_, serta penggunaan kata kunci _hadkan_, membantu LLM memahami perkara yang kita mahukan.

Kini kita mendapat respons berikut:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Tujuan contoh ini adalah untuk menunjukkan bahawa walaupun kita menggunakan teknik asas seperti _pengetahuan yang dijana_, kita masih perlu mengoptimumkan prompt dalam kebanyakan keadaan untuk mendapatkan hasil yang diingini.

### Daripada paling mudah kepada paling sukar

Idea prompting daripada paling mudah kepada paling sukar adalah untuk membahagikan masalah yang lebih besar kepada submasalah. Dengan cara itu, anda membantu membimbing LLM tentang cara "menakluki" masalah yang lebih besar. Contoh yang baik ialah sains data, yang membolehkan anda meminta LLM membahagikan masalah seperti berikut:

> Prompt: Bagaimanakah cara menjalankan sains data dalam 5 langkah?

Pembantu AI anda menjawab:

1. Kumpulkan data
1. Bersihkan data
1. Analisis data
1. Plotkan data
1. Bentangkan data

### Penambahbaikan kendiri, mengkritik hasil

Dengan AI generatif dan LLM, anda tidak boleh mempercayai outputnya. Anda perlu mengesahkannya. Lagipun, LLM hanya memberikan perkara yang paling mungkin disebut seterusnya, bukannya perkara yang betul. Oleh itu, idea yang baik ialah meminta LLM mengkritik dirinya sendiri, yang membawa kita kepada teknik penambahbaikan kendiri.

Cara teknik ini berfungsi adalah dengan mengikuti langkah-langkah berikut:

1. Prompt awal yang meminta LLM menyelesaikan masalah
1. LLM menjawab
1. Anda mengkritik jawapan itu dan meminta AI menambah baiknya
1. LLM menjawab sekali lagi, kali ini dengan mempertimbangkan kritikan dan mencadangkan penyelesaian yang dihasilkannya

Anda boleh mengulangi proses ini seberapa banyak kali yang anda mahu.

Berikut ialah contoh penggunaan teknik ini:

> Prompt: "Cipta API Web Python dengan laluan products dan customers"

Jawapan AI:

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

> Prompt: cadangkan 3 penambahbaikan untuk kod di atas

Jawapan AI:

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

Seperti yang anda lihat, respons AI di atas menambah baik kod yang dicadangkan pada awalnya hasil daripada kritikan terhadap jawapan pertama.

### Prompting maieutik

Prompting maieutik ialah teknik yang serupa dengan penambahbaikan kendiri, tetapi lebih menumpukan pada meminta LLM menerangkan dirinya sendiri. Matlamatnya adalah untuk mengurangkan ketidakselarasan dalam output LLM bagi memastikan ia memberikan jawapan yang betul. Aliran kerja yang perlu diikuti ialah:

1. Minta LLM menjawab soalan
1. Untuk setiap bahagian jawapan, minta LLM menerangkannya dengan lebih terperinci.
1. Jika terdapat ketidakselarasan, buang bahagian yang tidak selaras.

Ulangi langkah 2 dan 3 sehingga anda meneliti semua bahagian dan berpuas hati dengan jawapannya.

Berikut ialah contoh prompt:

> prompt: Bagaimanakah saya boleh mencipta pelan krisis untuk mengurangkan kesan pandemik dalam 5 langkah?
> Jawapan LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

LLM telah mengenal pasti 5 langkah, tetapi bolehkah kita menentukan sama ada langkah ini betul? Mari kita minta LLM menerangkan setiap langkah:

> prompt: Terangkan langkah pertama dengan lebih terperinci, apakah risiko pandemik secara terperinci?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Pada ketika ini, kita mahu memastikan LLM memberikan jawapan yang betul, jadi kita memintanya menerangkan risiko pertama dengan lebih terperinci dan berharap penerangannya selaras dengan jawapan di atas:

> prompt: Dalam pandemik, apakah risiko yang paling besar dan mengapa?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Apakah dua risiko terbesar dalam pandemik?

```text
The two biggest risks are loss of life and loss of business.
```

Pada ketika ini, jawapan LLM selaras dan menyebut "nyawa" dan "perniagaan" sebagai dua risiko utama. Kini kita boleh meneruskan ke langkah seterusnya dengan agak yakin. Walau bagaimanapun, kita tidak sepatutnya mempercayai LLM secara membuta tuli; kita harus sentiasa mengesahkan outputnya.

## Pelbagaikan output anda

LLM secara semula jadi bersifat tidak deterministik, yang bermaksud anda akan mendapat hasil yang berbeza setiap kali menjalankan prompt yang sama. Cuba prompt berikut sebagai contoh:

> "Jana kod untuk API Web Python"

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

Menjalankan prompt yang sama sekali lagi akan menghasilkan respons yang sedikit berbeza:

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

> Jadi, adakah output yang pelbagai menjadi masalah?

Bergantung pada perkara yang ingin anda lakukan. Jika anda mahukan respons tertentu, maka hal ini menjadi masalah. Jika anda tidak kisah dengan output yang pelbagai seperti "Jana mana-mana 3 soalan tentang geografi", maka hal ini bukan masalah.

### Menggunakan suhu untuk mempelbagaikan output anda

Baiklah, kita telah memutuskan bahawa kita mahu mengehadkan output supaya lebih mudah dijangka, iaitu lebih deterministik. Bagaimanakah kita melakukannya?

Suhu ialah nilai antara 0 hingga 1, dengan 0 paling deterministik dan 1 paling pelbagai. Nilai lalai ialah 0.7. Mari lihat apa yang berlaku apabila prompt yang sama dijalankan dua kali dengan suhu ditetapkan kepada 0.1:

> "Jana kod untuk API Web Python"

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

Menjalankan prompt sekali lagi memberikan hasil ini:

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

Hanya terdapat perbezaan kecil antara kedua-dua output ini. Kali ini, mari kita lakukan sebaliknya dan tetapkan suhu kepada 0.9:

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

dan percubaan kedua dengan nilai suhu 0.9:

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

Seperti yang anda lihat, hasilnya sangat berbeza antara satu sama lain.

> Nota, terdapat lebih banyak parameter yang boleh anda ubah untuk mempelbagaikan output, seperti top-k, top-p, penalti pengulangan, penalti panjang dan penalti kepelbagaian, tetapi semua ini di luar skop kurikulum ini.

## Amalan yang baik

Terdapat banyak amalan yang boleh anda gunakan untuk cuba mendapatkan apa yang anda mahukan. Anda akan menemukan gaya anda sendiri apabila semakin kerap menggunakan prompting.

Selain teknik yang telah kita pelajari, terdapat beberapa amalan baik yang perlu dipertimbangkan apabila memberikan prompt kepada LLM.

Berikut ialah beberapa amalan baik yang perlu dipertimbangkan:

- **Nyatakan konteks**. Konteks penting; lebih banyak perkara yang dapat anda nyatakan seperti domain, topik dan sebagainya, lebih baik.
- Hadkan output. Jika anda mahukan bilangan item tertentu atau panjang tertentu, nyatakannya.
- **Nyatakan perkara yang dimahukan dan cara melakukannya**. Ingat untuk menyebut perkara yang anda mahukan dan cara anda mahukannya, contohnya "Cipta API Web Python dengan laluan products dan customers, bahagikannya kepada 3 fail".
- **Gunakan templat**. Selalunya, anda mungkin mahu memperkaya prompt anda dengan data daripada syarikat anda. Gunakan templat untuk berbuat demikian. Templat boleh mempunyai pemboleh ubah yang anda gantikan dengan data sebenar.
- **Eja dengan betul**. LLM mungkin memberikan respons yang betul, tetapi jika anda mengeja dengan betul, anda akan mendapat respons yang lebih baik.

## Tugasan

Dari akar repositori, pasang kebergantungan untuk tugasan Flask dan penyelesaian rujukan.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Jalankan aplikasi permulaan dari akar repositori.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Berikut ialah kod Python yang menunjukkan cara membina API ringkas menggunakan Flask:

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

Gunakan pembantu AI seperti GitHub Copilot atau ChatGPT dan gunakan teknik "self-refine" untuk menambah baik kod tersebut.

## Penyelesaian

Cuba selesaikan tugasan ini dengan menambahkan prompt yang sesuai pada kod.

> [!TIP]
> Rangka prompt untuk meminta AI menambah baik kod tersebut; mengehadkan bilangan penambahbaikan ialah idea yang baik. Anda juga boleh meminta AI menambah baiknya dengan cara tertentu, contohnya dari segi seni bina, prestasi, keselamatan dan sebagainya.

[Penyelesaian](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Selepas menghentikan pelayan aplikasi permulaan, jalankan penyelesaian menggunakan persekitaran Python yang sama.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Semakan pengetahuan

Mengapakah saya perlu menggunakan prompting rantaian pemikiran? Tunjukkan kepada saya 1 respons yang betul dan 2 respons yang salah.

1. Untuk mengajar LLM cara menyelesaikan masalah.
1. B, Untuk mengajar LLM mencari ralat dalam kod.
1. C, Untuk mengarahkan LLM menghasilkan penyelesaian yang berbeza.

A: 1, kerana rantaian pemikiran adalah tentang menunjukkan kepada LLM cara menyelesaikan masalah dengan memberikannya satu siri langkah, serta masalah yang serupa dan cara masalah tersebut diselesaikan.

## 🚀 Cabaran

Anda baru sahaja menggunakan teknik self-refine dalam tugasan ini. Pilih mana-mana program yang telah anda bina dan fikirkan penambahbaikan yang ingin anda lakukan padanya. Kemudian gunakan teknik self-refine untuk melaksanakan perubahan yang dicadangkan. Apakah pendapat anda tentang hasilnya, lebih baik atau lebih buruk?

## Syabas! Teruskan Pembelajaran Anda

Selepas melengkapkan pelajaran ini, lihat [koleksi Pembelajaran AI Generatif](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kami untuk terus meningkatkan pengetahuan AI Generatif anda!

Pergi ke Pelajaran 6, tempat kita akan menggunakan pengetahuan Kejuruteraan Prompt dengan [membina aplikasi penjanaan teks](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->