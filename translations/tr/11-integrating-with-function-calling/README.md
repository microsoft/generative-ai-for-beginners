# İşlev çağırma ile entegrasyon

[![İşlev çağırma ile entegrasyon](../../../translated_images/tr/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Önceki derslerde şimdiye kadar epey şey öğrendiniz. Ancak daha da iyileştirme yapabiliriz. Ele alabileceğimiz konulardan biri, yanıtı sonraki aşamalarda kullanmayı kolaylaştırmak için daha tutarlı bir yanıt biçimini nasıl elde edebileceğimizdir. Ayrıca uygulamamızı daha da zenginleştirmek için başka kaynaklardan veri eklemek isteyebiliriz.

Yukarıda belirtilen sorunlar, bu bölümde ele alacağımız konulardır.

## Giriş

Bu derste şunları ele alacağız:

- İşlev çağırmanın ne olduğunu ve kullanım alanlarını açıklamak.
- Azure OpenAI kullanarak bir işlev çağrısı oluşturmak.
- Bir işlev çağrısını uygulamaya entegre etmek.

## Öğrenme hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- İşlev çağırma kullanımının amacını açıklamak.
- Azure OpenAI Service kullanarak işlev çağrısı oluşturmak.
- Uygulamanızın kullanım alanına uygun etkili işlev çağrıları tasarlamak.

## Senaryo: Sohbet botumuzu işlevlerle geliştirme

Bu derste, eğitim girişimimiz için kullanıcıların teknik kursları bir sohbet botuyla bulmasını sağlayan bir özellik oluşturmak istiyoruz. Kullanıcılara beceri düzeylerine, mevcut rollerine ve ilgilendikleri teknolojiye uygun kurslar önereceğiz.

Bu senaryoyu tamamlamak için şunların bir birleşimini kullanacağız:

- `Azure OpenAI` kullanıcı için bir sohbet deneyimi oluşturmak üzere.
- `Microsoft Learn Catalog API` kullanıcıların isteklerine göre kurs bulmasına yardımcı olmak üzere.
- `Function Calling` kullanıcının sorgusunu alıp API isteği yapmak için bir işleve göndermek üzere.

Başlamak için, öncelikle neden işlev çağırma kullanmak isteyebileceğimize bakalım:

## İşlev çağırma neden kullanılır?

İşlev çağırma kullanılmadan önce bir LLM'den gelen yanıtlar yapılandırılmamış ve tutarsızdı. Geliştiricilerin, yanıtların her türlü biçimini işleyebildiklerinden emin olmak için karmaşık doğrulama kodları yazmaları gerekiyordu. Kullanıcılar “Stockholm'de hava şu anda nasıl?” gibi sorulara yanıt alamıyordu. Bunun nedeni, modellerin yalnızca eğitildikleri zamana kadar olan verilerle sınırlı olmasıydı.

İşlev çağırma, Azure OpenAI Service'in aşağıdaki sınırlamaları aşmaya yönelik bir özelliğidir:

- **Tutarlı yanıt biçimi**. Yanıt biçimini daha iyi kontrol edebilirsek yanıtı sonraki aşamalarda diğer sistemlere daha kolay entegre edebiliriz.
- **Harici veriler**. Sohbet bağlamında uygulamanın diğer kaynaklarından gelen verileri kullanabilme olanağı.

## Sorunu bir senaryo üzerinden açıklama

> Aşağıdaki senaryoyu çalıştırmak istiyorsanız [ekli not defterini](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) kullanmanızı öneririz. Ayrıca, işlevlerin çözmeye yardımcı olabileceği bir sorunu açıklamaya çalışırken bizi takip edip yalnızca okuyabilirsiniz.

Yanıt biçimi sorununu açıklayan örneğe bakalım:

Öğrencilere uygun kursu önerebilmek için öğrenci verilerinden oluşan bir veritabanı oluşturmak istediğimizi varsayalım. Aşağıda, içerdikleri veriler bakımından birbirine çok benzeyen iki öğrenci açıklaması yer alıyor.

1. Azure OpenAI kaynağımıza bağlantı oluşturalım:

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

   Aşağıda, Azure OpenAI bağlantımızı yapılandırmaya yönelik Python kodu yer alıyor. v1 uç noktasını kullandığımız için yalnızca `api_key` ve `base_url` (hayır `api_version` gerekli).

1. Değişkenleri kullanarak iki öğrenci açıklaması oluşturma `student_1_description` ve `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Yukarıdaki öğrenci açıklamalarını, verileri ayrıştırması için bir LLM'ye göndermek istiyoruz. Bu veriler daha sonra uygulamamızda kullanılabilir, bir API'ye gönderilebilir veya veritabanında saklanabilir.

1. LLM'ye hangi bilgilerle ilgilendiğimizi belirttiğimiz iki özdeş istem oluşturalım:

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

   Yukarıdaki istemler, LLM'ye bilgileri çıkarmasını ve yanıtı JSON biçiminde döndürmesini söyler.

1. İstemleri ve Azure OpenAI bağlantısını ayarladıktan sonra, şimdi istemleri LLM'ye şu yöntemi kullanarak göndereceğiz: `client.responses.create`. İstemi şu değişkende saklıyoruz: `input` değişkenine atıyor ve rolü şu değere ayarlıyoruz: `user`. Bu, bir kullanıcının sohbet botuna mesaj yazmasını taklit etmek içindir.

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

Şimdi her iki isteği de LLM'ye gönderebilir ve aldığımız yanıtı aşağıdaki gibi bulup inceleyebiliriz: `openai_response1.output_text`.

1. Son olarak, yanıtı şu işlevi çağırarak JSON biçimine dönüştürebiliriz: `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Yanıt 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Yanıt 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   İstemler aynı ve açıklamalar benzer olsa da, `Grades` özelliğinin değerlerinin farklı biçimlerde sunulduğunu görüyoruz; bazen `3.7` biçimini `3.7 GPA` veya örneğin bu biçimi alabiliyoruz.

   Bu sonuç, LLM'nin yazılı istem biçimindeki yapılandırılmamış verileri alıp yine yapılandırılmamış veriler döndürmesinden kaynaklanır. Bu verileri saklarken veya kullanırken ne bekleyeceğimizi bilmek için yapılandırılmış bir biçime ihtiyacımız var.

Peki biçimlendirme sorununu nasıl çözeriz? İşlev çağırmayı kullanarak yapılandırılmış veriler aldığımızdan emin olabiliriz. İşlev çağırma kullanıldığında LLM herhangi bir işlevi gerçekten çağırmaz veya çalıştırmaz. Bunun yerine, LLM'nin yanıtlarında izlemesi için bir yapı oluştururuz. Daha sonra uygulamalarımızda hangi işlevi çalıştıracağımızı belirlemek için bu yapılandırılmış yanıtları kullanırız.

![işlev akışı](../../../translated_images/tr/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Ardından işlevden döndürülen veriyi alıp LLM'ye geri gönderebiliriz. LLM de kullanıcının sorgusunu yanıtlamak için doğal dil kullanarak yanıt verir.

## İşlev çağrılarının kullanım alanları

İşlev çağrılarının uygulamanızı geliştirebileceği pek çok farklı kullanım alanı vardır. Örneğin:

- **Harici araçları çağırma**. Sohbet botları, kullanıcıların sorularını yanıtlamada oldukça iyidir. İşlev çağırmayı kullanan sohbet botları, belirli görevleri yerine getirmek için kullanıcılardan gelen mesajları kullanabilir. Örneğin bir öğrenci sohbet botundan “Bu konuda daha fazla yardıma ihtiyacım olduğunu eğitmenime bildiren bir e-posta gönder” isteğinde bulunabilir. Bu istek, şu işlevi çağırabilir: `send_email(to: string, body: string)`

- **API veya veritabanı sorguları oluşturma**. Kullanıcılar, doğal dili biçimlendirilmiş bir sorguya veya API isteğine dönüştürerek bilgi bulabilir. Örneğin bir öğretmen “Son ödevi tamamlayan öğrenciler kimler?” diye sorabilir ve bu, şu adlı bir işlevi çağırabilir: `get_completed(student_name: string, assignment: int, current_status: string)`

- **Yapılandırılmış veriler oluşturma**. Kullanıcılar bir metin bloğundan veya CSV dosyasından önemli bilgileri çıkarmak için LLM'yi kullanabilir. Örneğin bir öğrenci, Wikipedia'daki barış anlaşmalarıyla ilgili bir makaleyi yapay zekâ destekli bilgi kartları oluşturmak üzere dönüştürebilir. Bu, şu adlı bir işlev kullanılarak yapılabilir: `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## İlk işlev çağrınızı oluşturma

İşlev çağrısı oluşturma süreci üç ana adımdan oluşur:

1. **Çağırma** işlevlerinizin bir listesini içeren Responses API'yi (araçlar) ve bir kullanıcı mesajıyla birlikte.
2. **Okuma** modelin bir eylem gerçekleştirmek, yani bir işlevi veya API çağrısını yürütmek için verdiği yanıtı.
3. **Yapma** işlevinizden gelen yanıtı içeren başka bir Responses API çağrısı ve bu bilgiyi kullanarak kullanıcıya yanıt oluşturma.

![LLM akışı](../../../translated_images/tr/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 1. adım - mesajları oluşturma

İlk adım, bir kullanıcı mesajı oluşturmaktır. Bu mesaja, bir metin girişinin değerini alarak dinamik olarak değer atayabilir veya burada bir değer belirleyebilirsiniz. Responses API'yi ilk kez kullanıyorsanız, mesajın `role` ve `content` öğelerini tanımlamamız gerekir.

öğe `role` şunlardan biri olabilir: `system` (kurallar oluşturma), `assistant` (modeli) veya `user` (son kullanıcıyı). İşlev çağırma için bunu şu şekilde ayarlayacağız: `user` ve örnek bir soru.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Farklı roller atamak, LLM'ye bir şeyi sistemin mi yoksa kullanıcının mı söylediğini açıkça gösterir. Bu da LLM'nin üzerine konuşma geçmişi oluşturmasına yardımcı olur.

### 2. adım - işlevleri oluşturma

Sonra bir işlevi ve bu işlevin parametrelerini tanımlayacağız. Burada yalnızca şu adlı bir işlev kullanacağız: `search_courses` ancak birden fazla işlev oluşturabilirsiniz.

> **Önemli** : İşlevler, LLM'ye gönderilen sistem mesajına eklenir ve kullanabileceğiniz toplam belirteç sayısını azaltır.

Aşağıda işlevleri bir öğe dizisi olarak oluşturuyoruz. Her öğe, düz Responses API biçiminde bir araçtır ve şu özelliklere sahiptir: `type`, `name`, `description` ve `parameters`:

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

Aşağıda her işlev örneğini daha ayrıntılı olarak açıklayalım:

- `name` - Çağrılmasını istediğimiz işlevin adı.
- `description` - Bu, işlevin nasıl çalıştığının açıklamasıdır. Burada açık ve net olmak önemlidir.
- `parameters` - Modelin yanıtında üretmesini istediğiniz değerlerin ve biçimin listesi. Parametreler dizisi, aşağıdaki özelliklere sahip öğelerden oluşur:
  1.  `type` - Özelliklerin saklanacağı veri türü.
  1.  `properties` - Modelin yanıtında kullanacağı belirli değerlerin listesi.
      1. `name` - Anahtar, biçimlendirilmiş yanıtında modelin kullanacağı özelliğin adıdır; örneğin `product`.
      1. `type` - Bu özelliğin veri türü; örneğin `string`.
      1. `description` - Belirli özelliğin açıklaması.

Ayrıca isteğe bağlı bir özellik de vardır: `required` - işlev çağrısının tamamlanması için gereken özellik.

### 3. adım - işlev çağrısını yapma

Bir işlev tanımladıktan sonra, bunu Responses API çağrısına eklememiz gerekir. Bunu, isteğe şunu ekleyerek yaparız: `tools` . Bu durumda `tools=functions`.

ayarlama seçeneği de vardır: `tool_choice` olarak `auto`. Bu, hangi işlevin çağrılacağını kendimiz belirlemek yerine, LLM'nin kullanıcı mesajına göre karar vermesine izin vereceğimiz anlamına gelir.

Aşağıda şu işlevi çağırdığımız bir kod örneği var: `client.responses.create`. Şunları nasıl ayarladığımıza dikkat edin: `tools=functions` ve `tool_choice="auto"` böylece LLM'ye sağladığımız işlevleri ne zaman çağıracağı konusunda seçim olanağı tanıyoruz:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Dönen yanıt artık şu öğeyi içeriyor: `function_call` içindeki `response.output` öğesi şu şekilde görünüyor:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Burada, işlevin `search_courses` çağrıldığını ve hangi bağımsız değişkenlerle çağrıldığını, JSON yanıtındaki `arguments` özelliğinde listelendiği gibi görebiliriz.

LLM, işlevin bağımsız değişkenlerine uygun verileri bulmayı başardı; verileri, Responses API çağrısında şu parametreye sağlanan değerden çıkardı: `input` . Aşağıda `messages` değerini yeniden görebilirsiniz:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Gördüğünüz gibi, `student`, `Azure` ve `beginner` şuradan çıkarıldı: `messages` ve işleve girdi olarak ayarlandı. İşlevleri bu şekilde kullanmak, bir istemden bilgi çıkarmanın yanı sıra LLM'ye yapı kazandırmak ve yeniden kullanılabilir işlevsellik sunmak için harika bir yöntemdir.

Şimdi bunu uygulamamızda nasıl kullanabileceğimize bakalım.

## İşlev çağrılarını bir uygulamaya entegre etme

LLM'den gelen biçimlendirilmiş yanıtı test ettikten sonra, bunu artık bir uygulamaya entegre edebiliriz.

### Akışı yönetme

Bunu uygulamamıza entegre etmek için şu adımları izleyelim:

1. Önce OpenAI hizmetlerine çağrı yapalım ve yanıttan işlev çağrısı öğelerini çıkaralım. `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Şimdi, Microsoft Learn API'sini çağırarak kursların listesini alacak işlevi tanımlayacağız:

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

   Şimdi, `functions` değişkeninde tanıtılan işlev adlarıyla eşleşen gerçek bir Python işlevi oluşturduğumuza dikkat edin. Ayrıca ihtiyacımız olan verileri almak için gerçek harici API çağrıları yapıyoruz. Bu durumda eğitim modüllerini aramak için Microsoft Learn API'sine başvuruyoruz.

Tamam, şu değişkenleri `functions` ve bunlara karşılık gelen bir Python işlevi oluşturduk. Python işlevimizin çağrılması için LLM'ye bu ikisini nasıl eşleştireceğini söyleriz?

1. Bir Python işlevini çağırmamız gerekip gerekmediğini anlamak için LLM yanıtına bakıp bir `function_call` öğesinin bulunup bulunmadığını kontrol etmemiz ve belirtilen işlevi çağırmamız gerekir. Aşağıda bu kontrolü nasıl yapacağınız gösterilmiştir:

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

   Bu üç satır, işlev adını ve bağımsız değişkenleri çıkarmamızı ve çağrıyı yapmamızı sağlar:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Aşağıda kodumuzu çalıştırdığımızda elde ettiğimiz çıktı yer alıyor:

   **Çıktı**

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

1. Şimdi güncellenmiş mesajı `messages` LLM'ye göndereceğiz; böylece API'den gelen JSON biçimli bir yanıt yerine doğal dilde bir yanıt alabiliriz.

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

   **Çıktı**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Ödev

Azure OpenAI İşlev Çağırma konusundaki öğreniminize devam etmek için şunları geliştirebilirsiniz:

- Öğrenenlerin daha fazla kurs bulmasına yardımcı olabilecek daha fazla işlev parametresi.
- Öğrenenden ana dili gibi daha fazla bilgi alan başka bir işlev çağrısı oluşturun
- İşlev çağrısı ve/veya API çağrısı uygun kurs döndürmediğinde hata işleme oluşturun

İpucu: Bu verilerin nerede ve nasıl kullanılabilir olduğunu görmek için [Learn API başvuru belgeleri](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) sayfasını izleyin.

## Harika İş! Yolculuğa Devam Edin

Bu dersi tamamladıktan sonra, Üretken Yapay Zâ hakkında bilginizi geliştirmeye devam etmek için [Üretken Yapay Zekâ Öğrenme koleksiyonumuza](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) göz atın!

Yapay zekâ uygulamaları için [UX tasarımını](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst) inceleyeceğimiz 12. Derse geçin!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->