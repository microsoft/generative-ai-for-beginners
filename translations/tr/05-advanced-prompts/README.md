# Gelişmiş istemler oluşturma

[![Gelişmiş İstemler Oluşturma](../../../translated_images/tr/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Önceki bölümde öğrendiklerimizi gözden geçirelim:

> İstem _mühendisliği,_ daha yararlı yönergeler veya bağlam sağlayarak modeli **daha alakalı yanıtlar vermeye yönlendirdiğimiz** süreçtir.

İstem yazmanın iki adımı vardır: ilgili bağlamı sağlayarak istemi oluşturmak ve _iyileştirmek;_, yani istemi kademeli olarak geliştirmek.

Bu noktada istem yazma konusunda temel bir anlayışa sahibiz, ancak daha derine inmemiz gerekiyor. Bu bölümde çeşitli istemleri denemekten, bir istemin neden diğerinden daha iyi olduğunu anlamaya geçeceksiniz. Herhangi bir LLM'ye uygulanabilecek bazı temel teknikleri izleyerek istem oluşturmayı öğreneceksiniz.

## Giriş

Bu bölümde şu konuları ele alacağız:

- Farklı teknikleri istemlerinize uygulayarak istem mühendisliği bilginizi genişletin.
- Çıktının çeşitlilik göstermesi için istemlerinizi yapılandırma.

## Öğrenme hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- İstemlerinizin sonuçlarını iyileştiren istem mühendisliği tekniklerini uygulamak.
- Çeşitlilik gösteren veya deterministik istemler oluşturmak.

## İstem mühendisliği

İstem mühendisliği, istenen sonucu üretecek istemler oluşturma sürecidir. İstem mühendisliği, yalnızca metin biçiminde bir istem yazmaktan ibaret değildir. İstem mühendisliği bir mühendislik disiplini değil, istenen sonucu elde etmek için uygulayabileceğiniz bir teknikler kümesidir.

### Bir istem örneği

Şöyle temel bir istem ele alalım:

> Coğrafya hakkında 10 soru oluştur.

Bu istemde aslında bir dizi farklı istem tekniği uyguluyorsunuz.

Bunu inceleyelim.

- **Bağlam**, konunun "coğrafya" olması gerektiğini belirtiyorsunuz.
- **Çıktıyı sınırlama**, en fazla 10 soru istiyorsunuz.

### Basit istemlerin sınırlamaları

İstediğiniz sonucu elde edebilir de edemeyebilirsiniz. Sorularınız oluşturulur, ancak coğrafya çok geniş bir konudur ve aşağıdaki nedenlerden dolayı istediğinizi elde edemeyebilirsiniz:

- **Geniş konu**, soruların ülkeler, başkentler, nehirler ve benzeri konularla ilgili olup olmayacağını bilemezsiniz.
- **Biçim**, soruların belirli bir biçimde düzenlenmesini isteseydiniz ne olurdu?

Gördüğünüz gibi, istem oluştururken dikkate alınması gereken pek çok şey var.

Şimdiye kadar basit bir istem örneği gördük; ancak üretken yapay zekâ, çeşitli roller ve sektörlerdeki insanlara yardımcı olmak için çok daha fazlasını yapabilir. Şimdi bazı temel teknikleri inceleyelim.

### İstem oluşturma teknikleri

Öncelikle, istem oluşturmanın bir LLM'nin _ortaya çıkan_ özelliği olduğunu anlamamız gerekiyor; yani bu, modelin içine yerleştirilmiş bir özellik değil, modeli kullandıkça keşfettiğimiz bir şeydir.

Bir LLM'ye istem vermek için kullanabileceğimiz bazı temel teknikler var. Bunları inceleyelim.

- **Sıfır örnekli istem oluşturma**, bu, istem oluşturmanın en temel biçimidir. LLM'den yalnızca eğitim verilerine dayanarak yanıt vermesini isteyen tek bir istemden oluşur.
- **Az örnekli istem oluşturma**, bu istem oluşturma türünde, LLM'ye yanıtını oluştururken yararlanabileceği bir veya daha fazla örnek sunarak onu yönlendirirsiniz.
- **Düşünce zinciri**, bu istem oluşturma türünde LLM'ye bir problemi adımlara nasıl ayıracağı söylenir.
- **Üretilmiş bilgi**, bir istemin yanıtını iyileştirmek için isteminize ek olarak üretilmiş olgular veya bilgiler sağlayabilirsiniz.
- **Basitten karmaşığa**, düşünce zinciri gibi, bu teknik de bir problemi bir dizi adıma ayırmayı ve ardından bu adımların sırayla uygulanmasını istemeyi içerir.
- **Kendi kendini iyileştirme**, bu teknik, LLM'nin çıktısını eleştirmeyi ve ardından ondan çıktıyı iyileştirmesini istemeyi içerir.
- **Maiötik istem oluşturma**. Buradaki amaç, LLM'nin yanıtının doğru olduğundan emin olmak ve yanıtın çeşitli bölümlerini açıklamasını istemektir. Bu, kendi kendini iyileştirmenin bir biçimidir.

### Sıfır örnekli istem oluşturma

Bu istem oluşturma biçimi çok basittir; tek bir istemden oluşur. LLM'leri öğrenmeye başlarken muhtemelen kullandığınız teknik budur. İşte bir örnek:

- İstem: "Cebir nedir?"
- Yanıt: "Cebir, matematiksel sembolleri ve bu sembolleri işleme kurallarını inceleyen bir matematik dalıdır."

### Az örnekli istem oluşturma

Bu istem oluşturma biçimi, isteğin yanına birkaç örnek sağlayarak modele yardımcı olur. Göreve özgü ek veriler içeren tek bir istemden oluşur. İşte bir örnek:

- İstem: "Shakespeare tarzında bir şiir yaz. İşte Shakespeare sonelerinden birkaç örnek:
  Sone 18: 'Seni bir yaz gününe benzetsem mi? Sen ondan daha güzelsin, daha ılımlı...'
  Sone 116: 'Gerçek gönüllerin evliliğine engel koymayayım. Değişince değişen sevgi, sevgi değildir...'
  Sone 132: 'Gözlerini seviyorum; onlar, bana acıyarak, kalbinin beni küçümseyerek incittiğini biliyorlar...'
  Şimdi ayın güzelliği hakkında bir sone yaz."
- Yanıt: "Gökyüzünde ay usulca parlar, Gümüş ışığı nazikçe lütuf saçar,..."

Örnekler, istenen çıktının bağlamını, biçimini veya tarzını LLM'ye sunar. Modelin belirli görevi anlamasına ve daha doğru, alakalı yanıtlar üretmesine yardımcı olurlar.

### Düşünce zinciri

Düşünce zinciri, LLM'yi bir dizi adımdan geçirmeyi içerdiği için oldukça ilginç bir tekniktir. Amaç, LLM'ye bir şeyi nasıl yapacağını anlayacağı biçimde yönerge vermektir. Düşünce zinciri kullanıldığında ve kullanılmadığında ortaya çıkan sonuçları içeren şu örneği inceleyin:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM 5 yanıtını veriyor; bu yanlıştır. Hesaplamaya göre doğru yanıt 1 elmadır (5 -3 -2 + 1 = 1).

Peki, LLM'ye bunu doğru yapmayı nasıl öğretebiliriz?

Düşünce zincirini deneyelim. Düşünce zinciri uygulamak şunları içerir:

1. LLM'ye benzer bir örnek verin.
1. Hesaplamayı ve doğru şekilde nasıl yapılacağını gösterin.
1. Asıl istemi verin.

Şöyle yapabilirsiniz:

- İstem: "Lisa'nın 7 elması var, 1 elmasını atıyor, Bart'a 4 elma veriyor ve Bart da bir elmayı geri veriyor:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice'in 5 elması var, 3 elmasını atıyor, Bob'a 2 elma veriyor ve Bob da bir elmayı geri veriyor. Alice'in kaç elması var?"
  Yanıt: 1

Başka bir örnek ve bir hesaplama ekleyerek, ardından asıl istemi vererek çok daha uzun istemler yazdığımıza ve doğru yanıt olan 1'e ulaştığımıza dikkat edin.

Gördüğünüz gibi düşünce zinciri çok güçlü bir tekniktir.

### Üretilmiş bilgi

Çoğu zaman bir istem oluştururken bunu kendi şirketinizin verilerini kullanarak yapmak istersiniz. İstemin bir kısmının şirketten gelmesini, diğer kısmının ise ilgilendiğiniz asıl istem olmasını istersiniz.

Örneğin, sigorta sektöründeyseniz isteminiz şöyle görünebilir:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Yukarıda, istemin bir şablon kullanılarak nasıl oluşturulduğunu görüyorsunuz. Şablonda şu şekilde gösterilen birkaç değişken bulunuyor: `{{variable}}`. Bunlar, şirket API'sinden alınan gerçek değerlerle değiştirilecektir.

Şirketinizden gelen içerikle değişkenler değiştirildikten sonra istemin nasıl görünebileceğine dair bir örnek:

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

Bu istemi bir LLM'de çalıştırmak şöyle bir yanıt üretir:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Gördüğünüz gibi, olmaması gerekirken Hayat Sigortası'nı da öneriyor. Bu sonuç, neleri önerebileceğini daha açık belirtmek için istemi değiştirerek iyileştirmemiz gerektiğini gösteriyor. Biraz _deneme yanılmadan_, sonra aşağıdaki isteme ulaşıyoruz:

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

Şunu eklemenin _tür_ ve _maliyet_ yanı sıra _kısıtla_ anahtar sözcüğünü kullanmanın LLM'nin ne istediğimizi anlamasına yardımcı olduğuna dikkat edin.

Şimdi şu yanıtı alıyoruz:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Bu örneğin amacı, _üretilmiş bilgi_, gibi temel bir teknik kullanıyor olsak bile, çoğu durumda istenen sonucu elde etmek için istemi iyileştirmemiz gerektiğini göstermekti.

### Basitten karmaşığa

Basitten karmaşığa istem oluşturma tekniğinin amacı, büyük bir problemi alt problemlere ayırmaktır. Böylece LLM'yi büyük problemi nasıl "çözeceği" konusunda yönlendirmeye yardımcı olursunuz. Veri bilimi için LLM'den bir problemi aşağıdaki gibi bölmesini istemek iyi bir örnek olabilir:

> İstem: Veri bilimi 5 adımda nasıl yapılır?

Yapay zekâ asistanınız şöyle yanıt verir:

1. Veri toplama
1. Verileri temizleme
1. Verileri analiz etme
1. Verileri grafiğe dökme
1. Verileri sunma

### Kendi kendini iyileştirme, sonuçları eleştirme

Üretken yapay zekâlara ve LLM'lere güvenemezsiniz; çıktıyı doğrulamanız gerekir. Sonuçta LLM size doğru olanı değil, söylemesi en olası bir sonraki şeyi sunar. Bu nedenle, LLM'den kendi yanıtını eleştirmesini istemek iyi bir fikirdir; bu da bizi kendi kendini iyileştirme tekniğine götürür.

Bu teknik şöyle uygulanır:

1. LLM'den bir problemi çözmesini isteyen ilk istem
1. LLM yanıt verir
1. Yanıtı eleştirir ve yapay zekâdan iyileştirmesini istersiniz
1. LLM, bu kez eleştiriyi dikkate alarak ve bulduğu çözümleri önererek yeniden yanıt verir

Bu süreci istediğiniz kadar tekrarlayabilirsiniz.

İşte bu tekniği kullanan bir örnek:

> İstem: "products ve customers rotalarına sahip bir Python Web API oluştur"

Yapay zekâ yanıtı:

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

> İstem: yukarıdaki kod için 3 iyileştirme öner

Yapay zekâ yanıtı:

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

Gördüğünüz gibi, ilk yanıtı eleştirmek sayesinde yukarıdaki yapay zekâ yanıtı ilk önerilen kodu iyileştiriyor.

### Maiötik istem oluşturma

Maiötik istem oluşturma, kendi kendini iyileştirmeye benzer bir tekniktir; ancak daha çok LLM'den kendini açıklamasını istemeye dayanır. Amaç, doğru yanıta ulaştığından emin olmak için LLM çıktısındaki tutarsızlıkları azaltmaktır. İzlenecek iş akışı şöyledir:

1. LLM'den bir soruyu yanıtlamasını isteyin
1. Yanıtın her bölümü için LLM'den daha ayrıntılı açıklama isteyin.
1. Tutarsızlıklar varsa tutarsız bölümleri çıkarın.

Tüm bölümleri inceleyip yanıttan memnun kalana kadar 2. ve 3. adımları tekrarlayın.

İşte bir istem örneği:

> istem: Bir salgını hafifletmek için 5 adımlı bir kriz planını nasıl oluşturabilirim?
> LLM yanıtı:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Beş adım belirledi; peki bunların doğru olduğunu saptayabilir miyiz? LLM'den her adımı açıklamasını isteyelim:

> istem: İlk adımı daha ayrıntılı açıkla; bir salgındaki riskler nelerdir?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Bu noktada LLM'nin doğru olduğundan emin olmak istiyoruz; bu yüzden ilk riski daha ayrıntılı açıklamasını istiyor ve açıklamanın yukarıdaki yanıtla tutarlı olmasını umuyoruz:

> istem: Bir salgında en büyük risk hangisidir ve neden?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Bir salgındaki en büyük iki risk nedir?

```text
The two biggest risks are loss of life and loss of business.
```

Bu noktada LLM tutarlı davranıyor ve en büyük iki risk olarak "yaşam" ve "iş dünyası"ndan söz ediyor. Şimdi sonraki adıma geçebilir ve kendimizi oldukça güvende hissedebiliriz. Ancak LLM'ye körü körüne güvenmemeli, çıktıyı her zaman doğrulamalıyız.

## Çıktınızda çeşitlilik sağlayın

LLM'ler doğaları gereği deterministik değildir; yani aynı istemi her çalıştırdığınızda farklı sonuçlar alırsınız. Örneğin şu istemi deneyin:

> "Python Web API için kod oluştur"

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

Aynı istemi yeniden çalıştırmak biraz farklı bir yanıt üretir:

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

> Peki, çıktıdaki çeşitlilik bir sorun mu?

Ne yapmaya çalıştığınıza bağlı. Belirli bir yanıt istiyorsanız bu bir sorundur. "Coğrafya hakkında herhangi 3 soru oluştur" gibi çeşitlilik gösteren bir çıktı sizin için uygunsa sorun değildir.

### Çıktı çeşitliliğini sıcaklık ayarıyla kontrol etme

Peki, çıktıyı daha öngörülebilir, yani daha deterministik olacak şekilde sınırlamak istediğimize karar verdik. Bunu nasıl yaparız?

Sıcaklık, 0 ile 1 arasında bir değerdir; 0 en deterministik, 1 ise en fazla çeşitlilik gösteren değerdir. Varsayılan değer 0,7'dir. Aynı istemi sıcaklık 0,1 olarak ayarlanmış şekilde iki kez çalıştırdığımızda ne olduğuna bakalım:

> "Python Web API için kod oluştur"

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

İstemi yeniden çalıştırdığımızda şu sonucu alıyoruz:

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

Bu iki çıktı arasında yalnızca çok küçük bir fark var. Bu kez tersini yapalım ve sıcaklığı 0,9 olarak ayarlayalım:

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

ve sıcaklık değeri 0,9 iken yapılan ikinci deneme:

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

Gördüğünüz gibi sonuçlar birbirinden son derece farklı.

> Çıktı çeşitliliğini değiştirmek için top-k, top-p, tekrar cezası, uzunluk cezası ve çeşitlilik cezası gibi değiştirebileceğiniz başka parametreler de olduğunu unutmayın; ancak bunlar bu müfredatın kapsamı dışındadır.

## İyi uygulamalar

İstediğinizi elde etmek için uygulayabileceğiniz birçok yöntem var. İstem yazma pratiği yaptıkça kendi tarzınızı bulacaksınız.

Ele aldığımız tekniklere ek olarak, bir LLM'ye istem yazarken göz önünde bulundurmanız gereken bazı iyi uygulamalar var.

Göz önünde bulundurmanız gereken bazı iyi uygulamalar şunlardır:

- **Bağlamı belirtin**. Bağlam önemlidir; alan, konu vb. hakkında ne kadar fazla ayrıntı verirseniz o kadar iyi olur.
- Çıktıyı sınırlandırın. Belirli sayıda öğe veya belirli bir uzunluk istiyorsanız bunu belirtin.
- **Hem ne istediğinizi hem de nasıl istediğinizi belirtin**. Hem ne istediğinizi hem de bunu nasıl istediğinizi belirtmeyi unutmayın; örneğin, "Ürünler ve müşteriler için rotaları olan bir Python Web API'si oluştur ve bunu 3 dosyaya böl".
- **Şablon kullanın**. İstemlerinizi şirketinizden alınan verilerle zenginleştirmek isteyebilirsiniz. Bunun için şablonlar kullanın. Şablonlarda gerçek verilerle değiştirebileceğiniz değişkenler bulunabilir.
- **Yazım kurallarına uyun**. LLM'ler size doğru bir yanıt verebilir, ancak yazım kurallarına uyarsanız daha iyi bir yanıt alırsınız.

## Ödev

Depo kök dizininden Flask ödevi ve referans çözümü için bağımlılıkları yükleyin.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Başlangıç uygulamasını depo kök dizininden çalıştırın.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Flask kullanarak basit bir API'nin nasıl oluşturulacağını gösteren Python kodu:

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

Kodu iyileştirmek için GitHub Copilot veya ChatGPT gibi bir yapay zekâ asistanı kullanın ve "self-refine" tekniğini uygulayın.

## Çözüm

Lütfen koda uygun istemler ekleyerek ödevi çözmeye çalışın.

> [!TIP]
> İyileştirme istemi oluşturun; iyileştirme sayısını sınırlandırmak iyi bir fikirdir. Ayrıca mimari, performans, güvenlik vb. belirli bir yönde iyileştirme yapmasını da isteyebilirsiniz.

[Çözüm](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Başlangıç sunucusunu durdurduktan sonra çözümü aynı Python ortamını kullanarak çalıştırın.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Bilgi kontrolü

Düşünce zinciri istemini neden kullanmalıyım? Bana 1 doğru ve 2 yanlış yanıt göster.

1. LLM'ye bir problemi nasıl çözeceğini öğretmek için.
1. B, LLM'ye koddaki hataları bulmayı öğretmek için.
1. C, LLM'ye farklı çözümler üretmesini söylemek için.

A: 1; çünkü düşünce zinciri, LLM'ye bir problemi nasıl çözeceğini bir dizi adım ve benzer problemlerle bunların nasıl çözüldüğünü göstererek anlatmakla ilgilidir.

## 🚀 Meydan Okuma

Ödevde self-refine tekniğini kullandınız. Oluşturduğunuz herhangi bir programı ele alın ve üzerinde hangi iyileştirmeleri yapmak istediğinizi değerlendirin. Ardından önerdiğiniz değişiklikleri uygulamak için self-refine tekniğini kullanın. Sonuç sizce daha mı iyi, yoksa daha mı kötü oldu?

## Harika İş! Öğrenmeye Devam Edin

Bu dersi tamamladıktan sonra, Üretken Yapay Zekâ bilginizi geliştirmeye devam etmek için [Üretken Yapay Zekâ Öğrenme koleksiyonumuza](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) göz atın!!

İstem Mühendisliği hakkındaki bilgilerimizi uygulayacağımız 6. Derse geçin ve [metin oluşturma uygulamaları geliştirin](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->