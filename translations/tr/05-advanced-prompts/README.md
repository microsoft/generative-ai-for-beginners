# Gelişmiş istemler oluşturma

[![Gelişmiş İstemler Oluşturma](../../../translated_images/tr/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Önceki bölümden öğrendiklerimizi gözden geçirelim:

> İstem _mühendisliği_, daha faydalı talimatlar veya bağlam sağlayarak **modeli daha alakalı yanıtlar vermeye yönlendirme** sürecidir.

İstem yazmanın iki adımı da vardır: ilgili bağlamı sağlayarak istemi oluşturmak ve istemi kademeli olarak nasıl iyileştireceğimizi belirleyen _optimizasyon_.

Bu noktada istem yazma konusunda temel bir anlayışa sahibiz ancak daha derine inmemiz gerekiyor. Bu bölümde çeşitli istemleri denemekten, bir istemin neden diğerinden daha iyi olduğunu anlamaya geçeceksiniz. Herhangi bir LLM'ye uygulanabilecek bazı temel teknikleri izleyerek istemlerin nasıl oluşturulacağını öğreneceksiniz.

## Giriş

Bu bölümde aşağıdaki konuları ele alacağız:

- İstemlerinize farklı teknikler uygulayarak istem mühendisliği bilginizi geliştirin.
- Çıktıyı çeşitlendirmek için istemlerinizi yapılandırın.

## Öğrenme hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- İstemlerinizin sonuçlarını iyileştiren istem mühendisliği tekniklerini uygulamak.
- Çeşitli veya deterministik istemler oluşturmak.

## İstem mühendisliği

İstem mühendisliği, istenen sonucu sağlayacak istemler oluşturma sürecidir. İstem mühendisliği, yalnızca bir metin istemi yazmaktan ibaret değildir. İstem mühendisliği bir mühendislik disiplini değil, daha çok istenen sonucu elde etmek için uygulayabileceğiniz bir dizi tekniktir.

### İstem örneği

Şöyle basit bir istem ele alalım:

> Coğrafya hakkında 10 soru oluştur.

Bu istemde aslında bir dizi farklı istem tekniği uyguluyorsunuz.

Bunu inceleyelim.

- **Bağlam**, konunun "coğrafya" olması gerektiğini belirtiyorsunuz.
- **Çıktıyı sınırlama**, en fazla 10 soru istiyorsunuz.

### Basit istemlerin sınırlamaları

İstediğiniz sonucu elde edebilir veya edemeyebilirsiniz. Sorularınız oluşturulur ancak coğrafya geniş bir konu olduğundan aşağıdaki nedenlerle istediğiniz sonucu alamayabilirsiniz:

- **Geniş konu**, konunun ülkeler, başkentler, nehirler vb. hakkında olup olmayacağını bilemezsiniz.
- **Biçim**, soruların belirli bir biçimde düzenlenmesini isteseydiniz ne olurdu?

Gördüğünüz gibi istem oluştururken göz önünde bulundurulması gereken pek çok şey var.

Şimdiye kadar basit bir istem örneği gördük ancak üretken yapay zekâ, çeşitli rollerde ve sektörlerde çalışan insanlara yardımcı olmak için çok daha fazlasını yapabilir. Şimdi bazı temel teknikleri inceleyelim.

### İstem oluşturma teknikleri

Öncelikle istem oluşturmanın bir LLM'nin _ortaya çıkan_ bir özelliği olduğunu anlamamız gerekiyor; yani bu, modele yerleşik bir özellik değil, modeli kullandıkça keşfettiğimiz bir şeydir.

Bir LLM'ye istem vermek için kullanabileceğimiz bazı temel teknikler vardır. Bunları inceleyelim.

- **Sıfır örnekli istem oluşturma**, istem oluşturmanın en temel biçimidir. Yalnızca eğitim verilerine dayanarak LLM'den yanıt isteyen tek bir istemden oluşur.
- **Az örnekli istem oluşturma**, bu istem türünde LLM'ye yanıtını oluştururken yararlanabileceği bir veya daha fazla örnek sunulur.
- **Düşünce zinciri**, bu istem türü LLM'ye bir problemi adımlara nasıl ayıracağını söyler.
- **Bilgi üretimi**, bir istemin yanıtını iyileştirmek için isteminize ek olarak üretilmiş olgular veya bilgiler sağlayabilirsiniz.
- **En azdan en çoğa**, düşünce zinciri gibi bu teknik de bir problemi bir dizi adıma ayırmayı ve ardından bu adımların sırayla uygulanmasını istemeyi içerir.
- **Kendini iyileştirme**, bu teknik LLM'nin çıktısını eleştirmek ve ardından ondan iyileştirmesini istemekle ilgilidir.
- **Maiötik istem oluşturma**. Burada amaç, LLM'nin yanıtının doğru olduğundan emin olmak ve ondan yanıtın çeşitli bölümlerini açıklamasını istemektir. Bu, kendini iyileştirmenin bir biçimidir.

### Sıfır örnekli istem oluşturma

Bu istem biçimi çok basittir ve tek bir istemden oluşur. LLM'leri öğrenmeye başlarken muhtemelen kullandığınız teknik budur. İşte bir örnek:

- İstem: "Cebir nedir?"
- Yanıt: "Cebir, matematiksel sembolleri ve bu sembolleri işleme kurallarını inceleyen bir matematik dalıdır."

### Az örnekli istem oluşturma

Bu istem biçimi, istekle birlikte birkaç örnek sunarak modele yardımcı olur. Göreve özgü ek veriler içeren tek bir istemden oluşur. İşte bir örnek:

- İstem: "Shakespeare tarzında bir şiir yaz. İşte Shakespeare'in sonelerinden birkaç örnek:
  18. Sone: 'Seni bir yaz gününe benzetsem mi? Sen ondan daha güzelsin, daha ılımlısın...'
  116. Sone: 'Gerçek gönüllerin evliliğine engel koymayayım. Değişince değişen sevgi, sevgi değildir...'
  132. Sone: 'Gözlerini seviyorum; bana acıyarak, kalbinin beni küçümseyişinin bana eziyet ettiğini biliyorlar...'
  Şimdi ayın güzelliği hakkında bir sone yaz."
- Yanıt: "Gökyüzünde ay usulca parlar, gümüş ışığıyla nazikçe ışıldar,..."

Örnekler, LLM'ye istenen çıktının bağlamını, biçimini veya tarzını sunar. Modelin belirli görevi anlamasına ve daha doğru, daha alakalı yanıtlar oluşturmasına yardımcı olurlar.

### Düşünce zinciri

Düşünce zinciri, LLM'yi bir dizi adımdan geçirmeyi içerdiği için oldukça ilginç bir tekniktir. Amaç, LLM'ye bir şeyi nasıl yapacağını anlayacağı şekilde talimat vermektir. Düşünce zinciri kullanmadan ve kullanarak aşağıdaki örneği inceleyin:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM, yanlış olan 5 yanıtını veriyor. (5 -3 -2 + 1 = 1) işlemi göz önünde bulundurulduğunda doğru yanıt 1 elmadır.

Peki LLM'ye bunu doğru yapmayı nasıl öğretebiliriz?

Düşünce zincirini deneyelim. Düşünce zinciri uygulamak şu anlama gelir:

1. LLM'ye benzer bir örnek verin.
1. Hesaplamayı ve doğru şekilde nasıl yapılacağını gösterin.
1. Özgün istemi sağlayın.

İşte nasıl:

- İstem: "Lisa'nın 7 elması var, 1 elmayı atıyor, Bart'a 4 elma veriyor ve Bart bir tanesini geri veriyor:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice'in 5 elması var, 3 elmayı atıyor, Bob'a 2 elma veriyor ve Bob bir tanesini geri veriyor. Alice'in kaç elması var?"
  Yanıt: 1

Başka bir örnek ve hesaplama ekleyip ardından özgün istemi yazarak çok daha uzun istemler oluşturduğumuza ve doğru yanıt olan 1'e ulaştığımıza dikkat edin.

Gördüğünüz gibi düşünce zinciri çok güçlü bir tekniktir.

### Bilgi üretimi

Çoğu zaman bir istem oluştururken bunu kendi şirketinizin verilerini kullanarak yapmak istersiniz. İstemin bir bölümünün şirketten alınmasını, diğer bölümünün ise ilgilendiğiniz asıl istem olmasını istersiniz.

Örnek olarak, sigortacılık sektöründeyseniz isteminiz şöyle görünebilir:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Yukarıda, istemin bir şablon kullanılarak nasıl oluşturulduğunu görüyorsunuz. Şablonda, `{{variable}}` ile gösterilen ve şirket API'sinden alınan gerçek değerlerle değiştirilecek birkaç değişken vardır.

Şirketinizden alınan içerikle değişkenler yerlerine konduğunda istemin nasıl görünebileceğine dair bir örnek:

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

Bu istemi bir LLM'den geçirdiğinizde şöyle bir yanıt alırsınız:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Gördüğünüz gibi, sunulmaması gerekirken Hayat Sigortası'nı da öneriyor. Bu sonuç, neleri önerebileceğini daha açık belirtmek için istemi değiştirerek optimize etmemiz gerektiğini gösteriyor. Biraz _deneme yanılma_ sonrasında aşağıdaki isteme ulaşıyoruz:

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

_type_ ve _cost_ eklemenin, ayrıca _restrict_ anahtar sözcüğünü kullanmanın LLM'nin ne istediğimizi anlamasına nasıl yardımcı olduğuna dikkat edin.

Şimdi şu yanıtı alıyoruz:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Bu örneğin amacı, _bilgi üretimi_ gibi temel bir teknik kullansak bile çoğu durumda istenen sonucu elde etmek için istemi optimize etmemiz gerektiğini göstermekti.

### En azdan en çoğa

En azdan en çoğa istem oluşturmanın amacı, daha büyük bir problemi alt problemlere ayırmaktır. Böylece LLM'ye daha büyük problemi nasıl "fethetmesi" gerektiği konusunda yol gösterirsiniz. Veri bilimi buna iyi bir örnek olabilir; LLM'den bir problemi şöyle bölmesini isteyebilirsiniz:

> İstem: Veri bilimi 5 adımda nasıl yapılır?

Yapay zekâ asistanınızın vereceği yanıt:

1. Veri topla
1. Veriyi temizle
1. Veriyi analiz et
1. Verileri grafikle göster
1. Verileri sun

### Kendini iyileştirme, sonuçları eleştirme

Üretken yapay zekâlara ve LLM'lere çıktıları konusunda güvenemezsiniz. Bunları doğrulamanız gerekir. Sonuçta LLM size doğru olanı değil, söylenmesi en olası bir sonraki şeyi sunar. Bu nedenle LLM'den kendi çıktısını eleştirmesini istemek iyi bir fikirdir; bizi kendini iyileştirme tekniğine götüren de budur.

Bu teknik şu adımları izleyerek çalışır:

1. LLM'den bir problemi çözmesini isteyen ilk istem
1. LLM yanıt verir
1. Yanıtı eleştirir ve yapay zekâdan iyileştirmesini istersiniz
1. LLM bu kez eleştiriyi dikkate alarak ve bulduğu çözümleri önererek yeniden yanıt verir

Bu süreci istediğiniz kadar tekrarlayabilirsiniz.

İşte bu tekniği kullanan bir örnek:

> İstem: "Ürünler ve müşteriler için yönlendirmeleri olan bir Python Web API'si oluştur"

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

> İstem: Yukarıdaki kodda 3 iyileştirme öner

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

Gördüğünüz gibi, yukarıdaki yapay zekâ yanıtı ilk yanıtı eleştirdiği için önerilen ilk kodu iyileştiriyor.

### Maiötik istem oluşturma

Maiötik istem oluşturma, kendini iyileştirmeye benzer ancak daha çok LLM'den kendisini açıklamasını istemeye dayanır. Amaç, doğru yanıta ulaştığından emin olmak için LLM'nin çıktısındaki tutarsızlıkları azaltmaktır. İzlenecek iş akışı şöyledir:

1. LLM'den bir soruyu yanıtlamasını isteyin
1. Yanıtın her bölümü için LLM'den bunu daha ayrıntılı açıklamasını isteyin.
1. Tutarsızlıklar varsa tutarsız olan bölümleri çıkarın.

Tüm bölümleri inceleyip yanıttan memnun kalana kadar 2. ve 3. adımları tekrarlayın.

İşte örnek bir istem:

> istem: Bir salgının etkilerini azaltmak için 5 adımda nasıl bir kriz planı oluşturabilirim?
> LLM yanıtı:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Beş adım belirledi. Peki bunların doğru olup olmadığını saptayabilir miyiz? LLM'den her adımı açıklamasını isteyelim:

> istem: İlk adımı daha ayrıntılı açıkla. Bir salgındaki riskler ayrıntılı olarak nelerdir?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Bu noktada LLM'nin doğru yanıt verdiğinden emin olmak istiyoruz; bu nedenle ilk riski daha ayrıntılı açıklamasını istiyor ve bunun yukarıdaki yanıtla tutarlı olmasını umuyoruz:

> istem: Bir salgında en büyük risk hangisidir ve neden?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Bir salgındaki en büyük iki risk nedir?

```text
The two biggest risks are loss of life and loss of business.
```

Bu noktada LLM tutarlıdır ve en büyük iki risk olarak "yaşam" ve "işletme"den söz eder. Artık sonraki adıma geçebilir ve kendimize oldukça güvenebiliriz. Ancak LLM'ye körü körüne güvenmemeliyiz; çıktıyı her zaman doğrulamalıyız.

## Çıktınızı çeşitlendirin

LLM'ler doğaları gereği deterministik değildir; yani aynı istemi her çalıştırdığınızda farklı sonuçlar alırsınız. Örneğin aşağıdaki istemi deneyin:

> "Python Web API'si için kod oluştur"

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

Aynı istemi yeniden çalıştırdığınızda biraz farklı bir yanıt elde edersiniz:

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

> Peki değişken çıktı bir sorun mu?

Ne yapmaya çalıştığınıza bağlı. Belirli bir yanıt istiyorsanız bu bir sorundur. "Coğrafya hakkında herhangi 3 soru oluştur" gibi değişken bir çıktı sizin için uygunsa sorun değildir.

### Çıktınızı çeşitlendirmek için sıcaklık değerini kullanma

Tamam, çıktıyı daha öngörülebilir, yani daha deterministik olacak şekilde sınırlamaya karar verdik. Bunu nasıl yaparız?

Sıcaklık, 0 ile 1 arasında bir değerdir; 0 en deterministik, 1 ise en değişken sonuçları verir. Varsayılan değer 0,7'dir. Aynı istemi sıcaklık değeri 0,1 olarak ayarlıyken iki kez çalıştırdığımızda neler olduğuna bakalım:

> "Python Web API'si için kod oluştur"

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

İstemi yeniden çalıştırdığımızda şu sonucu elde ederiz:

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

Bu iki çıktı arasında yalnızca çok küçük bir fark var. Bu kez tersini yapalım ve sıcaklık değerini 0,9 olarak ayarlayalım:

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

Gördüğünüz gibi, sonuçlar bundan daha değişken olamazdı.

> Not: Çıktıyı çeşitlendirmek için değiştirebileceğiniz top-k, top-p, tekrarlama cezası, uzunluk cezası ve çeşitlilik cezası gibi başka parametreler de vardır ancak bunlar bu müfredatın kapsamı dışındadır.

## İyi uygulamalar

İstediğinizi elde etmeye çalışmak için uygulayabileceğiniz pek çok yöntem var. İstemleri giderek daha fazla kullandıkça kendi tarzınızı bulacaksınız.

Ele aldığımız tekniklere ek olarak, bir LLM'ye istem verirken göz önünde bulundurmanız gereken bazı iyi uygulamalar var.

Göz önünde bulundurmanız gereken bazı iyi uygulamalar şunlardır:

- **Bağlamı belirtin**. Bağlam önemlidir; alan, konu vb. hakkında ne kadar fazla bilgi verirseniz o kadar iyi olur.
- Çıktıyı sınırlayın. Belirli sayıda öğe veya belirli bir uzunluk istiyorsanız bunu belirtin.
- **Hem ne istediğinizi hem de nasıl istediğinizi belirtin**. Hem ne istediğinizi hem de nasıl istediğinizi söylemeyi unutmayın; örneğin, "Ürünler ve müşteriler için rotaları olan bir Python Web API'si oluştur ve bunu 3 dosyaya böl".
- **Şablonlar kullanın**. İstemlerinizi şirketinizden alınan verilerle zenginleştirmek isteyebilirsiniz. Bunu yapmak için şablonları kullanın. Şablonlarda gerçek verilerle değiştirebileceğiniz değişkenler bulunabilir.
- **Doğru yazım kullanın**. LLM'ler size doğru bir yanıt verebilir, ancak siz doğru yazarsanız daha iyi bir yanıt alırsınız.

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
> İyileştirme istemi oluşturun; iyileştirme sayısını sınırlamak iyi bir fikirdir. Ayrıca belirli bir yönde iyileştirmesini isteyebilirsiniz; örneğin mimari, performans, güvenlik vb.

[Çözüm](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Başlangıç sunucusunu durdurduktan sonra çözümü aynı Python ortamını kullanarak çalıştırın.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Bilgi kontrolü

Neden zincirleme düşünme istemi kullanayım? Bana 1 doğru ve 2 yanlış yanıt göster.

1. LLM'ye bir problemi nasıl çözeceğini öğretmek için.
1. B, LLM'ye koddaki hataları bulmayı öğretmek için.
1. C, LLM'ye farklı çözümler üretmesini söylemek için.

A: 1, çünkü zincirleme düşünme, LLM'ye bir dizi adım ve benzer problemlerle bunların nasıl çözüldüğünü sunarak bir problemi nasıl çözeceğini göstermeyi amaçlar.

## 🚀 Meydan okuma

Ödevde self-refine tekniğini kullandınız. Oluşturduğunuz herhangi bir programı ele alın ve ona hangi iyileştirmeleri uygulamak isteyeceğinizi düşünün. Şimdi önerilen değişiklikleri uygulamak için self-refine tekniğini kullanın. Sonuç hakkında ne düşündünüz; daha mı iyi, daha mı kötü?

## Harika İş! Öğrenmeye Devam Edin

Bu dersi tamamladıktan sonra, Üretken Yapay Zekâ bilginizi geliştirmeye devam etmek için [Üretken Yapay Zekâ Öğrenme koleksiyonumuza](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) göz atın!

İstem Mühendisliği bilgimizi [metin oluşturma uygulamaları geliştirerek](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst) uygulayacağımız 6. Derse geçin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->