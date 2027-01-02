# İşlev çağırmayla entegrasyon

[![İşlev çağırmayla entegrasyon](../../../translated_images/tr/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Önceki derslerde şimdiye kadar epey şey öğrendiniz. Ancak daha da geliştirebiliriz. Ele alabileceğimiz konulardan biri, yanıtla sonraki aşamalarda çalışmayı kolaylaştırmak için daha tutarlı bir yanıt biçimini nasıl elde edebileceğimizdir. Ayrıca uygulamamızı daha da zenginleştirmek için başka kaynaklardan veri eklemek isteyebiliriz.

Yukarıda belirtilen sorunlar, bu bölümde ele alacağımız konulardır.

## Giriş

Bu derste şunları ele alacağız:

- İşlev çağırmanın ne olduğunu ve kullanım alanlarını açıklama.
- Azure OpenAI kullanarak bir işlev çağrısı oluşturma.
- Bir işlev çağrısını uygulamaya entegre etme.

## Öğrenme hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- İşlev çağırmayı kullanmanın amacını açıklama.
- Azure OpenAI Hizmeti'ni kullanarak işlev çağrısı ayarlama.
- Uygulamanızın kullanım senaryosu için etkili işlev çağrıları tasarlama.

## Senaryo: Sohbet botumuzu işlevlerle geliştirme

Bu derste, eğitim girişimimiz için kullanıcıların bir sohbet botuyla teknik kurslar bulmasını sağlayan bir özellik geliştirmek istiyoruz. Kullanıcıların beceri düzeylerine, mevcut rollerine ve ilgilendikleri teknolojiye uygun kurslar önereceğiz.

Bu senaryoyu tamamlamak için aşağıdakilerin bir birleşimini kullanacağız:

- `Azure OpenAI` kullanıcıya sohbet deneyimi sunmak için.
- `Microsoft Learn Catalog API` kullanıcıların kendi isteklerine göre kurs bulmalarına yardımcı olmak için.
- `Function Calling` kullanıcının sorgusunu alıp API isteği yapmak üzere bir işleve göndermek için.

Başlamak için önce işlev çağırmayı neden kullanmak isteyebileceğimize bakalım:

## İşlev çağırma neden kullanılır?

İşlev çağırmadan önce bir LLM'nin yanıtları yapılandırılmamış ve tutarsızdı. Geliştiricilerin, yanıtların her çeşidini işleyebildiklerinden emin olmak için karmaşık doğrulama kodları yazması gerekiyordu. Kullanıcılar "Stockholm'da şu an hava nasıl?" gibi soruların yanıtlarını alamıyordu. Bunun nedeni, modellerin eğitildikleri dönemdeki verilerle sınırlı olmasıydı.

İşlev çağırma, Azure OpenAI Hizmeti'nin aşağıdaki sınırlamaları aşmaya yönelik bir özelliğidir:

- **Tutarlı yanıt biçimi**. Yanıt biçimini daha iyi kontrol edebilirsek, yanıtı sonraki aşamalarda diğer sistemlerle daha kolay tümleştirebiliriz.
- **Harici veriler**. Bir uygulamanın diğer kaynaklarından alınan verileri sohbet bağlamında kullanabilme olanağı.

## Bir senaryo aracılığıyla sorunu açıklama

> Aşağıdakileri kullanmanızı öneririz: [ekli not defterini](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) aşağıdaki senaryoyu çalıştırmak istiyorsanız. Ayrıca yalnızca okuyup takip edebilir, işlevlerin çözmeye yardımcı olabileceği bir sorunu açıklamamızı izleyebilirsiniz.

Yanıt biçimi sorununu açıklayan örneğe bakalım:

Öğrencilere doğru kursu önerebilmek için öğrenci verilerinden oluşan bir veritabanı oluşturmak istediğimizi varsayalım. Aşağıda, içerdikleri veriler bakımından birbirine çok benzeyen iki öğrenci açıklaması bulunuyor.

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

   Aşağıda, Azure OpenAI bağlantımızı yapılandırmak için kullanılan bir miktar Python kodu yer alıyor. v1 uç noktasını kullandığımız için yalnızca şunu ayarlamamız yeterli: `api_key` ve `base_url` (gerekli `api_version` değil).

1. Değişkenleri kullanarak iki öğrenci açıklaması oluşturma `student_1_description` ve `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Verileri ayrıştırması için yukarıdaki öğrenci açıklamalarını bir LLM'ye göndermek istiyoruz. Bu veriler daha sonra uygulamamızda kullanılabilir, bir API'ye gönderilebilir veya veritabanında saklanabilir.

1. İlgilendiğimiz bilgileri LLM'ye belirttiğimiz, birbirinin aynı iki istem oluşturalım:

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

   Yukarıdaki istemler, LLM'ye bilgileri çıkarmasını ve yanıtı JSON biçiminde döndürmesini söylüyor.

1. İstemleri ve Azure OpenAI bağlantısını ayarladıktan sonra, istemleri LLM'ye şu yöntemi kullanarak göndereceğiz: `client.responses.create`. İstemi şu değişkende saklıyoruz: `input` değişkenine atayıp rolü şu değere ayarlıyoruz: `user`. Bu, bir kullanıcının sohbet botuna mesaj yazmasını taklit eder.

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

Artık her iki isteği de LLM'ye gönderebilir ve yanıtı şu şekilde bularak aldığımız yanıtı inceleyebiliriz: `openai_response1.output_text`.

1. Son olarak, yanıtı şu yöntemi çağırarak JSON biçimine dönüştürebiliriz: `json.loads`:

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

   İstemler aynı ve açıklamalar benzer olsa da, bazen aşağıdaki biçimlerde elde edebildiğimiz `Grades` özelliğinin değerlerinin farklı biçimlerde düzenlendiğini görüyoruz: `3.7` veya `3.7 GPA` örneğin.

   Bu sonuç, LLM'nin yazılı istem biçimindeki yapılandırılmamış verileri alıp yine yapılandırılmamış veriler döndürmesinden kaynaklanıyor. Bu verileri saklarken veya kullanırken ne beklememiz gerektiğini bilmek için yapılandırılmış bir biçime ihtiyacımız var.

Peki biçimlendirme sorununu nasıl çözeriz? İşlev çağırmayı kullanarak yapılandırılmış veriler almamızı sağlayabiliriz. İşlev çağırma kullanıldığında LLM aslında herhangi bir işlevi çağırmaz veya çalıştırmaz. Bunun yerine, LLM'nin yanıtlarında izleyeceği bir yapı oluştururuz. Ardından bu yapılandırılmış yanıtları kullanarak uygulamalarımızda hangi işlevi çalıştıracağımızı belirleriz.

![işlev akışı](../../../translated_images/tr/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Ardından işlevden döndürülenleri alıp LLM'ye geri gönderebiliriz. LLM de kullanıcının sorgusunu yanıtlamak için doğal dilde bir yanıt verir.

## İşlev çağrılarının kullanım alanları

İşlev çağrılarının uygulamanızı geliştirebileceği birçok farklı kullanım alanı vardır; örneğin:

- **Harici araçları çağırma**. Sohbet botları, kullanıcıların sorularını yanıtlamakta çok başarılıdır. İşlev çağırma sayesinde sohbet botları, kullanıcıların mesajlarını belirli görevleri tamamlamak için kullanabilir. Örneğin bir öğrenci sohbet botundan "Bu konuda daha fazla yardıma ihtiyacım olduğunu eğitmenime e-postayla gönder" diyebilir. Bu, şu işlevi çağırabilir: `send_email(to: string, body: string)`

- **API veya veritabanı sorguları oluşturma**. Kullanıcılar, doğal dil kullanarak bilgi bulabilir; bu dil biçimlendirilmiş bir sorguya veya API isteğine dönüştürülür. Örneğin bir öğretmen "Son ödevi tamamlayan öğrenciler kimler?" diye sorabilir ve bu da şu adlı işlevi çağırabilir: `get_completed(student_name: string, assignment: int, current_status: string)`

- **Yapılandırılmış veri oluşturma**. Kullanıcılar bir metin bloğu veya CSV alıp önemli bilgileri çıkarmak için LLM'yi kullanabilir. Örneğin bir öğrenci, barış anlaşmaları hakkındaki bir Wikipedia makalesini kullanarak yapay zekâ destekli bilgi kartları oluşturabilir. Bu, şu adlı işlev kullanılarak yapılabilir: `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## İlk işlev çağrınızı oluşturma

İşlev çağrısı oluşturma süreci üç ana adımdan oluşur:

1. **Yanıtlar API'sini** işlevlerinizin listesini içeren (araçlar) ve bir kullanıcı mesajıyla çağırma.
2. **Modelin yanıtını** bir eylem gerçekleştirmek, yani bir işlevi veya API çağrısını yürütmek için okuma.
3. **İşlevinizin yanıtını içeren Yanıtlar API'sine** bir kez daha çağrı yaparak bu bilgileri kullanıcıya yanıt oluşturmak için kullanma.

![LLM akışı](../../../translated_images/tr/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### 1. adım - mesajları oluşturma

İlk adım, bir kullanıcı mesajı oluşturmaktır. Bu mesajı bir metin girişinin değerini alarak dinamik olarak atayabilir veya burada bir değer belirleyebilirsiniz. Yanıtlar API'siyle ilk kez çalışıyorsanız, mesajın `role` ve `content` öğelerini tanımlamamız gerekir.

öğesi `role` şu değerlerden biri olabilir: `system` (kurallar oluşturmak), `assistant` (model için) veya `user` (son kullanıcı için). İşlev çağırma için bunu şu şekilde ayarlayacağız: `user` ve örnek bir soru.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Farklı roller atamak, LLM'ye bir şeyin sistem tarafından mı yoksa kullanıcı tarafından mı söylendiğini açıkça belirtir. Bu da LLM'nin üzerine konuşma geçmişi oluşturmasına yardımcı olur.

### 2. adım - işlevleri oluşturma

Ardından, bir işlevi ve bu işlevin parametrelerini tanımlayacağız. Burada yalnızca şu adlı bir işlev kullanacağız: `search_courses` ancak birden çok işlev oluşturabilirsiniz.

> **Önemli** : İşlevler, LLM'ye gönderilen sistem mesajına dahil edilir ve kullanabileceğiniz toplam belirteç sayısından düşülür.

Aşağıda işlevleri öğe dizisi olarak oluşturuyoruz. Her öğe, özellikleri olan düz Yanıtlar API biçimindeki bir araçtır: `type`, `name`, `description` ve `parameters`:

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

Her işlev örneğini aşağıda daha ayrıntılı açıklayalım:

- `name` - Çağrılmasını istediğimiz işlevin adı.
- `description` - İşlevin nasıl çalıştığını açıklayan metin. Burada açık ve net olmak önemlidir.
- `parameters` - Modelin yanıtında üretmesini istediğiniz değerlerin ve biçimin listesi. Parametre dizisi, aşağıdaki özelliklere sahip öğelerden oluşur:
  1.  `type` - Özelliklerin saklanacağı veri türü.
  1.  `properties` - Modelin yanıtında kullanacağı belirli değerlerin listesi
      1. `name` - Anahtar, modelin biçimlendirilmiş yanıtında kullanacağı özelliğin adıdır; örneğin, `product`.
      1. `type` - Bu özelliğin veri türü; örneğin, `string`.
      1. `description` - Belirli özelliğin açıklaması.

Ayrıca isteğe bağlı bir özellik de vardır: `required` - işlev çağrısının tamamlanması için gerekli olan özellik.

### 3. adım - işlev çağrısını yapma

Bir işlevi tanımladıktan sonra, onu Yanıtlar API'sine yapılan çağrıya eklememiz gerekir. Bunu, isteğe şunu ekleyerek yaparız: `tools` . Bu durumda `tools=functions`.

ayarlama seçeneği de vardır: `tool_choice` olarak `auto`. Bu, hangi işlevin çağrılacağına bizim karar vermemiz yerine, kullanıcı mesajına göre LLM'nin karar vermesine izin vereceğimiz anlamına gelir.

Aşağıda, şu çağrıyı yaptığımız bir kod örneği yer alıyor: `client.responses.create`, nasıl ayarladığımıza dikkat edin: `tools=functions` ve `tool_choice="auto"` böylece LLM'ye sunduğumuz işlevleri ne zaman çağıracağı konusunda seçim olanağı tanıyoruz:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Dönen yanıt artık bir `function_call` öğesi içeriyor: `response.output` bu öğe, aşağıdaki gibi görünüyor:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Burada, işlevin `search_courses` çağrıldığını ve hangi bağımsız değişkenlerle çağrıldığını, JSON yanıtındaki `arguments` özelliğinde listelendiği şekilde görebiliriz.

LLM, işlevin bağımsız değişkenlerine uyan verileri bulurken bunları Yanıtlar API'si çağrısının `input` parametresine sağlanan değerden çıkardı. Aşağıda `messages` değerini hatırlatmak için yeniden veriyoruz:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Gördüğünüz gibi, `student`, `Azure` ve `beginner` şuradan çıkarıldı: `messages` ve işleve girdi olarak ayarlandı. İşlevleri bu şekilde kullanmak, istemden bilgi çıkarmanın yanı sıra LLM'ye yapı kazandırmak ve yeniden kullanılabilir işlevsellik sunmak için de harika bir yoldur.

Şimdi bunu uygulamamızda nasıl kullanabileceğimizi görmemiz gerekiyor.

## İşlev çağrılarını uygulamaya entegre etme

LLM'den gelen biçimlendirilmiş yanıtı test ettikten sonra bunu artık bir uygulamaya entegre edebiliriz.

### Akışı yönetme

Bunu uygulamamıza entegre etmek için şu adımları izleyelim:

1. Öncelikle OpenAI hizmetlerine çağrı yapalım ve yanıttan işlev çağrısı öğelerini çıkaralım. `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Şimdi, Microsoft Learn API'sini çağırıp kursların listesini alacak işlevi tanımlayacağız:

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

   Artık, `functions` değişkeninde tanımlanan işlev adlarıyla eşleşen gerçek bir Python işlevi oluşturduğumuza dikkat edin. Ayrıca ihtiyacımız olan verileri almak için gerçek harici API çağrıları yapıyoruz. Bu durumda, eğitim modüllerini aramak için Microsoft Learn API'sini kullanıyoruz.

Peki, `functions` değişkenlerini ve bunlara karşılık gelen bir Python işlevini oluşturduk; Python işlevimizin çağrılması için LLM'ye bu ikisini nasıl eşleştireceğini nasıl bildiririz?

1. Bir Python işlevini çağırmamız gerekip gerekmediğini anlamak için LLM yanıtını inceleyip bir `function_call` öğesi içerip içermediğine bakmalı ve belirtilen işlevi çağırmalıyız. Aşağıda, belirtilen denetimi nasıl yapabileceğinizi görebilirsiniz:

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

   Bu üç satırda işlev adını ve bağımsız değişkenleri çıkarıp çağrıyı yapıyoruz:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Aşağıda kodumuzu çalıştırdığımızda elde edilen çıktı yer alıyor:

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

1. Şimdi güncellenmiş mesajı, `messages` API'den gelen JSON biçimli yanıt yerine doğal dilde bir yanıt alabilmek için LLM'ye göndereceğiz.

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

## Görev

Azure OpenAI Function Calling konusundaki öğreniminize devam etmek için şunları oluşturabilirsiniz&#58;

- Öğrenenlerin daha fazla kurs bulmasına yardımcı olabilecek işleve başka parametreler ekleyin&#46;
- Öğrenenin ana dili gibi daha fazla bilgi alan başka bir işlev çağrısı oluşturun
- İşlev çağrısı ve/ya da API çağrısı uygun kurs döndürmediğinde hata yönetimi ekleyin

İpucu&#58; Verilerin nasıl ve nerede kullanılabildiğini görmek için [Learn API başvuru belgeleri](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) sayfasını izleyin&#46;

## Harika İş! Yolculuğa Devam Edin

Bu dersi tamamladıktan sonra, [Üretken Yapay Z zekâ Öğrenme koleksiyonumuza](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) Üretken Yapay Zekâ bilginizi geliştirmeye devam etmek için göz atın!

12&#46; Derse geçin; burada nasıl [AI uygulamaları için UX tasarlanacağını inceleyeceğiz](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->