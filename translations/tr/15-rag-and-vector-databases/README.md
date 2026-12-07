# Retrieval Augmented Generation (RAG) ve Vektör Veritabanları

[![Retrieval Augmented Generation (RAG) ve Vektör Veritabanları](../../../translated_images/tr/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Arama uygulamaları dersinde, kendi verilerinizi Büyük Dil Modellerine (LLM'ler) nasıl entegre edeceğinizi kısaca öğrendik. Bu derste, verilerinizi LLM uygulamanızda temellendirme kavramlarını, sürecin işleyişini ve hem gömmeler hem de metin dahil olmak üzere verileri depolama yöntemlerini daha ayrıntılı inceleyeceğiz.

> **Video Yakında**

## Giriş

Bu derste aşağıdakileri ele alacağız:

- RAG'e, ne olduğuna ve yapay zekâda (AI) neden kullanıldığına giriş.

- Vektör veritabanlarının ne olduğunu anlama ve uygulamamız için bir tane oluşturma.

- RAG'in bir uygulamaya nasıl entegre edileceğine dair pratik bir örnek.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- Veri alma ve işlemede RAG'in önemini açıklamak.

- Bir RAG uygulaması kurmak ve bir LLM'i verilerinizle temellendirmek

- RAG'i ve vektör veritabanlarını LLM uygulamalarına etkili biçimde entegre etmek.

## Senaryomuz: LLM'lerimizi kendi verilerimizle geliştirme

Bu derste, sohbet robotunun farklı konular hakkında daha fazla bilgi edinmesini sağlayacak kendi notlarımızı eğitim girişimine eklemek istiyoruz. Sahip olduğumuz notları kullanarak öğrenciler daha iyi çalışabilecek ve farklı konuları anlayabilecek, böylece sınavlarına hazırlanmaları kolaylaşacak. Senaryomuzu oluşturmak için şunları kullanacağız:

- `Azure OpenAI:` sohbet robotumuzu oluşturmak için kullanacağımız LLM

- `AI for beginners' lesson on Neural Networks`: LLM'imizi temellendireceğimiz veriler

- Verilerimizi depolamak ve bir arama dizini oluşturmak için `Azure AI Search` ve `Azure Cosmos DB:` vektör veritabanı

Kullanıcılar notlarından alıştırma sınavları ve tekrar bilgi kartları oluşturabilecek ve bu notları özlü özetlere dönüştürebilecek. Başlamak için RAG'in ne olduğuna ve nasıl çalıştığına bakalım:

## Retrieval Augmented Generation (RAG)

LLM destekli bir sohbet robotu, yanıtlar oluşturmak için kullanıcı istemlerini işler. Etkileşimli olacak şekilde tasarlanmıştır ve kullanıcılarla çok çeşitli konularda iletişim kurar. Ancak yanıtları, sağlanan bağlam ve temel eğitim verileriyle sınırlıdır. Örneğin, GPT-4'ün bilgi kesim tarihi Eylül 2021'dir; bu da bu tarihten sonra gerçekleşen olaylar hakkında bilgi sahibi olmadığı anlamına gelir. Ayrıca, LLM'leri eğitmek için kullanılan veriler kişisel notlar veya bir şirketin ürün kılavuzu gibi gizli bilgileri içermez.

### RAG'ler (Retrieval Augmented Generation) nasıl çalışır?

![RAG'lerin nasıl çalıştığını gösteren çizim](../../../translated_images/tr/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Notlarınızdan sınavlar oluşturan bir sohbet robotu devreye almak istediğinizi varsayalım; bilgi tabanına bağlantı kurmanız gerekir. RAG burada imdadımıza yetişir. RAG'ler şu şekilde çalışır:

- **Bilgi tabanı:** Alma işleminden önce bu belgelerin alınması ve ön işleme tabi tutulması gerekir. Bu işlem genellikle büyük belgeleri daha küçük parçalara bölmeyi, metin gömmelerine dönüştürmeyi ve bir veritabanında depolamayı içerir.

- **Kullanıcı sorgusu:** kullanıcı bir soru sorar

- **Bilgi alma:** Kullanıcı bir soru sorduğunda gömme modeli, isteme eklenecek daha fazla bağlam sağlamak üzere bilgi tabanımızdan ilgili bilgileri alır.

- **Artırılmış üretim:** LLM, alınan verilere göre yanıtını geliştirir. Böylece oluşturulan yanıt yalnızca önceden eğitilmiş verilere değil, eklenen bağlamdan gelen ilgili bilgilere de dayanır. Alınan veriler, LLM'in yanıtlarını artırmak için kullanılır. LLM daha sonra kullanıcının sorusuna yanıt verir.

![RAG mimarisini gösteren diyagram](../../../translated_images/tr/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG, bir bilgi alıcıyı bir üreticiyle birleştirir: sorgu bir vektöre dönüştürülür, ilgili metin parçalarını bulmak için belge diziniyle eşleştirilir ve bu parçalar bağlam olarak bir LLM'e verilir; LLM de yanıtı oluşturur. Bilgi alıcı ve üretici farklı modeller kullanabilir; RAG, kodlayıcı-kod çözücü transformatör gerektirmez.

Önerilen makaleye göre RAG'i uygulamak için iki yaklaşım: [Bilgi yoğun NLP (doğal dil işleme yazılımı) Görevleri için Retrieval-Augmented Generation](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) şunlardır:

- **_RAG-Sequence_** bir kullanıcı sorgusuna verilebilecek en iyi yanıtı tahmin etmek için alınan belgeleri kullanır

- **RAG-Token** sonraki belirteci oluşturmak için belgeleri kullanır, ardından kullanıcının sorgusunu yanıtlamak üzere bunları alır

### RAG'leri neden kullanmalısınız? 

- **Bilgi zenginliği:** metin yanıtlarının güncel ve yeni olmasını sağlar. Böylece dahili bilgi tabanına erişerek alana özgü görevlerdeki performansı artırır.

- Kullanıcı sorgularına bağlam sağlamak için bilgi tabanındaki **doğrulanabilir verileri** kullanarak uydurma yanıtları azaltır.

- Bir LLM'i ince ayar yaparak eğitmeye kıyasla daha ekonomik olduğundan **maliyet açısından verimlidir**

## Bilgi tabanı oluşturma

Uygulamamız, kişisel verilerimize, yani AI for Beginners müfredatındaki Sinir Ağları dersine dayanmaktadır.

### Vektör Veritabanları

Geleneksel veritabanlarından farklı olarak vektör veritabanı, gömülü vektörleri depolamak, yönetmek ve aramak için tasarlanmış özel bir veritabanıdır. Belgelerin sayısal gösterimlerini depolar. Verileri sayısal gömmelere dönüştürmek, yapay zekâ sistemimizin verileri anlamasını ve işlemesini kolaylaştırır.

LLM'lerin girdi belirteci sayısı sınırlı olduğundan, belgeleri gömme işleminden önce parçalara ayırırız. Kullanıcı bir soru sorduğunda, sorguya en çok benzeyen gömmeler ilgili metin parçalarını belirler ve bu parçalar istemle birlikte döndürülür. Parçalama ayrıca LLM'e aktarılan belirteç sayısını azaltır ve böylece maliyetleri düşürebilir.

Popüler vektör veritabanlarından bazıları Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant ve DeepLake'tir. Aşağıdaki komutu kullanarak Azure CLI ile bir Azure Cosmos DB modeli oluşturabilirsiniz:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Metinden gömmelere

Verilerimizi depolamadan önce, veritabanında saklanabilmeleri için onları vektör gömmelerine dönüştürmemiz gerekir. Büyük belgelerle veya uzun metinlerle çalışıyorsanız, bunları beklediğiniz sorgulara göre parçalara ayırabilirsiniz. Parçalama cümle veya paragraf düzeyinde yapılabilir. Parçalama, çevresindeki sözcüklerden anlam çıkardığından, örneğin belge başlığını ekleyerek veya parçadan önceki ya da sonraki bir miktar metni dahil ederek parçaya başka bir bağlam ekleyebilirsiniz. Verileri şu şekilde parçalara ayırabilirsiniz:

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

Parçalara ayırdıktan sonra, metnimizi farklı gömme modelleriyle gömebiliriz. Kullanabileceğiniz modellerden bazıları şunlardır: word2vec, OpenAI'ın ada-002 modeli, Azure Computer Vision ve daha pek çoğu. Kullanılacak modeli seçmek; kullandığınız dillere, kodlanan içerik türüne (metin/görüntü/ses), kodlayabileceği girdi boyutuna ve gömme çıktısının uzunluğuna bağlıdır.

OpenAI'ın `text-embedding-ada-002` modeliyle gömülmüş metin örneği:
![cat sözcüğünün gömmesi](../../../translated_images/tr/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Bilgi Alma ve Vektör Araması

Kullanıcı bir soru sorduğunda, bilgi alıcı sorgu kodlayıcısını kullanarak soruyu bir vektöre dönüştürür ve ardından girdiye bağlı olan belge içindeki ilgili vektörleri bulmak için belge arama dizinimizde arama yapar. İşlem tamamlandığında hem girdi vektörünü hem de belge vektörlerini metne dönüştürür ve LLM'e aktarır.

### Bilgi Alma

Bilgi alma, sistem arama ölçütlerini karşılayan belgeleri dizinden hızla bulmaya çalıştığında gerçekleşir. Bilgi alıcının amacı, bağlam sağlamak ve LLM'i verilerinizle temellendirmek için kullanılacak belgeleri bulmaktır.

Veritabanımızda arama yapmanın birkaç yolu vardır:

- **Anahtar sözcük araması** - metin aramaları için kullanılır

- **Vektör araması** - gömme modellerini kullanarak belgeleri metinden vektör gösterimlerine dönüştürür ve sözcüklerin anlamını kullanarak **anlamsal arama** yapılmasını sağlar. Bilgi alma işlemi, vektör gösterimleri kullanıcı sorusuna en yakın olan belgeler sorgulanarak gerçekleştirilir.

- **Karma** - anahtar sözcük ve vektör aramasının birleşimi.

Bilgi alma sırasında, veritabanında sorguya benzer bir yanıt bulunmadığında bir zorluk ortaya çıkar. Sistem bulabildiği en iyi bilgileri döndürür; ancak ilgililik için maksimum mesafe belirlemek veya anahtar sözcük ve vektör aramasını birleştiren karma arama kullanmak gibi yöntemlerden yararlanabilirsiniz. Bu derste, vektör ve anahtar sözcük aramasının birleşimi olan karma aramayı kullanacağız. Verilerimizi, parçalara ve gömmelere ait sütunlar içeren bir veri çerçevesinde depolayacağız.

### Vektör Benzerliği

Bilgi alıcı, benzer metinleri temsil ettiklerinden birbirine yakın gömmeleri—en yakın komşuları—bulmak için bilgi veritabanında arama yapar. Bu senaryoda, bir kullanıcı sorgu gönderdiğinde sorgu önce gömülür ve ardından benzer gömmelerle eşleştirilir. Vektör benzerliğini karşılaştırmak için en yaygın kullanılan ölçüm, iki vektör arasındaki açıya dayanan kosinüs benzerliğidir.

Benzerliği ölçmek için kullanabileceğimiz diğer ölçütler arasında vektör uç noktaları arasındaki düz çizgi olan Öklid mesafesi ve iki vektördeki karşılık gelen elemanların çarpımlarının toplamını ölçen noktasal çarpım bulunur.

### Arama dizini

Bilgi alma işlemi sırasında arama yapmadan önce bilgi tabanımız için bir arama dizini oluşturmamız gerekir. Bir dizin gömmelerimizi depolar ve büyük bir veritabanında bile en benzer parçaları hızla alabilir. Dizinimizi yerel olarak şu şekilde oluşturabiliriz:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Yeniden sıralama

Veritabanını sorguladıktan sonra sonuçları en ilgili olandan başlayarak sıralamanız gerekebilir. Yeniden sıralama yapan bir LLM, arama sonuçlarını en ilgili olandan başlayarak sıralamak için Makine Öğrenimini kullanarak ilgililiği artırır. Azure AI Search kullanıldığında yeniden sıralama, anlamsal yeniden sıralayıcıyla sizin için otomatik olarak yapılır. En yakın komşuları kullanarak yeniden sıralamanın nasıl çalıştığına dair bir örnek:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### İsteğe bağlı alıştırma: destekleyici pasajlar olmadan soruları reddetme

Yukarıdaki dizin, varsayılan Öklid mesafesini kullanır: **daha küçük mesafeler daha iyidir**. `kneighbors`, hiçbir pasaj soruyu yanıtlamasa bile en yakın pasajları döndürür. Bu pasajları kullanmadan önce bir maksimum mesafe belirlemeyi deneyin:

1. Dersin verileriyle yanıtlanabilecek "Bir perceptron ne tür bir sınıflandırma yapar?" ve "Hangi sinir ağı çerçeveleri ele alınıyor?" gibi birkaç sorudan ve "Japonya'nın başkenti neresidir?" ve "Ekşi mayalı ekmek nasıl yapılır?" gibi bilerek desteklenmeyen birkaç sorudan oluşan etiketli bir kalibrasyon kümesi oluşturun. Etiketleri doğrulamak için kaynak pasajları kontrol edin.
2. Her soruyu `create_embeddings` ile gömün, `nbrs.kneighbors([query_vector])` üzerinde sorgu çalıştırın ve en yakın mesafeyi (`distances[0][0]`) etiketiyle birlikte kaydedin. Mesafeleri karşılaştırın ve bu etiketli örneklerden bir maksimum seçin; aralıklar örtüşebilir, bu nedenle desteklenen soruların reddedilmesini ve desteklenmeyen soruların kabul edilmesini de göz önünde bulundurun.
3. Seçilen maksimumu kalibrasyonda kullanılmamış, desteklenen ve desteklenmeyen ayrı sorular üzerinde test edin. Alınan pasajları inceleyin ve kararları etiketlerle karşılaştırın. Sonuçlar yetersizse kalibrasyon kümesini yeniden gözden geçirin ve yeni, eğitim dışında tutulan sorularla tekrar değerlendirin.
4. Aşağıdaki sohbet robotunu geliştirirken, döndürülen her mesafeyi kendi diziniyle eşleştirin ve yalnızca mesafesi maksimumunuzdan **küçük veya eşit olan** parçaları dahil edin. Hiçbir parça bu koşulu karşılamazsa modeli çağırmadan önce "Sağlanan belgelerde bu soruyu yanıtlayacak yeterli kanıt yok." gibi bir mesaj döndürün. Aksi takdirde bağlam olarak yalnızca koşulu karşılayan parçaları kullanın.

Mesafe bir sezgisel yöntemdir; bir pasajın soruyu yanıtladığının kanıtı değildir. Derlem veya gömmeler değişirse maksimumu yeniden kalibre edin; farklı bir mesafe ya da benzerlik ölçütünden alınan eşiği yeniden kullanmayın.

## Hepsini bir araya getirme

Son adım, verilerimize dayalı yanıtlar alabilmek için LLM'imizi sürece dahil etmektir. Bunu şu şekilde uygulayabiliriz:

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

## Uygulamamızı değerlendirme

### Değerlendirme Ölçütleri

- Sağlanan yanıtların kalitesi; doğal, akıcı ve insana benzer olduğundan emin olma

- Verilerin temellendirilmişliği: yanıtın sağlanan belgelerden gelip gelmediğini değerlendirme

- İlgililik: yanıtın soruyla örtüşüp örtüşmediğini ve soruyla ilgili olup olmadığını değerlendirme

- Akıcılık - yanıtın dil bilgisi açısından anlamlı olup olmadığı

## RAG (Retrieval Augmented Generation) ve vektör veritabanlarının kullanım alanları

RAG'in uygulamanızı geliştirebileceği pek çok farklı kullanım alanı vardır; örneğin:

- Soru-Cevap: çalışanların soru sormak için kullanabileceği bir sohbette şirket verilerinizi temellendirme.

- Öneri Sistemleri: filmler, restoranlar ve daha pek çok örnekte en benzer değerleri eşleştiren bir sistem oluşturabileceğiniz alanlar.

- Sohbet robotu hizmetleri: sohbet geçmişini depolayabilir ve kullanıcı verilerine göre sohbeti kişiselleştirebilirsiniz.

- Görüntü tanıma ve anomali tespiti yaparken kullanışlı olan, vektör gömmelerine dayalı görüntü arama.

## Özet

Bu derste, uygulamanıza veri eklemekten bir sorguyu işlemeye ve yanıt oluşturmaya kadar RAG'in temelleri ele alındı. Semantic Kernel ve LangChain gibi çerçeveler, bilgi alma işlem hatlarını düzenlemeye yardımcı olabilir. Uygulamanızın bilgiyi ne zaman alacağına veya diğer araçları ne zaman çağıracağına karar veren bir aracıya ihtiyacı varsa, Microsoft Agent Framework ve Microsoft Foundry'yi kullanan [Ders 17: Yapay zekâ aracıları oluşturma](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ile devam edin.

## Ödev

Retrieval Augmented Generation (RAG) konusundaki öğreniminize devam etmek için şunları oluşturabilirsiniz:

- Seçtiğiniz çerçeveyi kullanarak uygulama için bir ön uç oluşturun

- LangChain veya Semantic Kernel çerçevelerinden birini kullanın ve uygulamanızı yeniden oluşturun.

Dersi tamamladığınız için tebrikler 👏.

## Öğrenme burada bitmiyor, Yolculuğa devam edin

Bu dersi tamamladıktan sonra Üretken Yapay Zekâ bilginizi geliştirmeye devam etmek için [Üretken Yapay Zekâ Öğrenme koleksiyonumuza](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) göz atın!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->