# Retrieval Augmented Generation (RAG) ve Vektör Veritabanları

[![Retrieval Augmented Generation (RAG) ve Vektör Veritabanları](../../../translated_images/tr/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Arama uygulamaları dersinde, kendi verilerinizi Büyük Dil Modellerine nasıl entegre edeceğimizi kısaca öğrendik (BDM'ler). Bu derste, BDM uygulamanızda verilerinizi temellendirme kavramlarını, sürecin işleyişini ve hem gömmeler hem de metin dâhil olmak üzere verileri depolama yöntemlerini daha ayrıntılı inceleyeceğiz.

> **Video Yakında Yayında**

## Giriş

Bu derste şunları ele alacağız:

- RAG'e, ne olduğuna ve yapay zekâda neden kullanıldığına giriş (yapay zekâ).

- Vektör veritabanlarının ne olduğunu anlama ve uygulamamız için bir tane oluşturma.

- RAG'in bir uygulamaya nasıl entegre edileceğine dair pratik bir örnek.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- RAG'in veri alma ve işlemedeki önemini açıklamak.

- Bir RAG uygulaması kurmak ve bir BDM'yi verilerinizle temellendirmek

- RAG'i ve vektör veritabanlarını BDM uygulamalarına etkili bir şekilde entegre etmek.

## Senaryomuz: BDM'lerimizi kendi verilerimizle geliştirmek

Bu derste, sohbet robotunun farklı konular hakkında daha fazla bilgi edinmesini sağlamak için kendi notlarımızı eğitim girişimimize eklemek istiyoruz. Sahip olduğumuz notları kullanarak öğrenciler daha iyi çalışabilecek ve farklı konuları anlayabilecek, böylece sınavlarına hazırlanmaları kolaylaşacak. Senaryomuzu oluşturmak için şunları kullanacağız:

- `Azure OpenAI:` sohbet robotumuzu oluşturmak için kullanacağımız BDM

- `AI for beginners' lesson on Neural Networks`: BDM'mizi bu verilerle temellendireceğiz

- `Azure AI Search` ve `Azure Cosmos DB:` verilerimizi depolamak ve bir arama dizini oluşturmak için vektör veritabanı

Kullanıcılar notlarından alıştırma sınavları ve tekrar bilgi kartları oluşturabilecek ve notlarını özlü özetlere dönüştürebilecek. Başlamak için RAG'in ne olduğuna ve nasıl çalıştığına bakalım:

## Retrieval Augmented Generation (RAG)

BDM destekli bir sohbet robotu, yanıtlar üretmek için kullanıcı istemlerini işler. Etkileşimli olacak şekilde tasarlanmıştır ve çok çeşitli konularda kullanıcılarla iletişim kurar. Ancak yanıtları, sağlanan bağlam ve temel eğitim verileriyle sınırlıdır. Örneğin, GPT-4'ün bilgi kesim tarihi Eylül 2021'dir; yani bu tarihten sonra gerçekleşen olaylar hakkında bilgisi yoktur. Ayrıca BDM'leri eğitmek için kullanılan veriler, kişisel notlar veya bir şirketin ürün kılavuzu gibi gizli bilgileri içermez.

### RAG'ler (Retrieval Augmented Generation) nasıl çalışır

![RAG'lerin nasıl çalıştığını gösteren çizim](../../../translated_images/tr/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Notlarınızdan sınavlar oluşturan bir sohbet robotu dağıtmak istediğinizi varsayalım; bilgi tabanına bağlanmanız gerekir. RAG bu noktada imdadımıza yetişir. RAG'ler şu şekilde çalışır:

- **Bilgi tabanı:** Bilgi alınmadan önce bu belgelerin sisteme alınması ve ön işleme tabi tutulması gerekir. Bu işlem genellikle büyük belgeleri daha küçük parçalara ayırmayı, metin gömmelerine dönüştürmeyi ve bir veritabanında depolamayı içerir.

- **Kullanıcı sorgusu:** kullanıcı bir soru sorar

- **Bilgi alma:** Kullanıcı bir soru sorduğunda, gömme modeli isteme eklenecek daha fazla bağlam sağlamak için bilgi tabanımızdan ilgili bilgileri alır.

- **Geliştirilmiş üretim:** BDM, alınan verilere dayanarak yanıtını geliştirir. Böylece oluşturulan yanıt yalnızca önceden eğitilmiş verilere değil, eklenen bağlamdaki ilgili bilgilere de dayanır. Alınan veriler BDM'nin yanıtlarını zenginleştirmek için kullanılır. Ardından BDM, kullanıcının sorusunu yanıtlar.

![RAG mimarisini gösteren diyagram](../../../translated_images/tr/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG, bir alıcıyı bir üreticiyle birleştirir: sorgu bir vektöre dönüştürülür, ilgili metin parçalarını bulmak için belge diziniyle eşleştirilir ve bu parçalar bağlam olarak bir BDM'ye verilir; BDM de yanıtı oluşturur. Alıcı ve üretici farklı modeller kullanabilir; RAG, kodlayıcı-kod çözücü transformatör gerektirmez.

Önerilen makaleye göre RAG'i uygularken kullanılabilecek iki yaklaşım: [Bilgi yoğun NLP görevleri için Retrieval-Augmented Generation (doğal dil işleme yazılımı) Görevleri](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) şunlardır:

- **_RAG-Sequence_** kullanıcı sorgusuna verilebilecek en iyi yanıtı tahmin etmek için alınan belgeleri kullanma

- **RAG-Token** sonraki belirteci oluşturmak için belgeleri kullanma, ardından kullanıcının sorgusunu yanıtlamak için belgeleri alma

### RAG'leri neden kullanmalısınız? 

- **Bilgi zenginliği:** metin yanıtlarının güncel olmasını sağlar. Bu nedenle, kurum içi bilgi tabanına erişerek alana özgü görevlerde performansı artırır.

- Şunlardan yararlanarak uydurma yanıtları azaltır: **doğrulanabilir veriler** kullanıcı sorgularına bağlam sağlamak için bilgi tabanında bulunan.

- Bu yaklaşım **maliyet açısından verimlidir** çünkü BDM ince ayarına kıyasla daha ekonomiktir

## Bilgi tabanı oluşturma

Uygulamamız, kişisel verilerimize, yani Yapay Zekâya Giriş müfredatındaki Sinir Ağı dersine dayanmaktadır.

### Vektör Veritabanları

Geleneksel veritabanlarından farklı olarak vektör veritabanı, gömülü vektörleri depolamak, yönetmek ve aramak için tasarlanmış özel bir veritabanıdır. Belgelerin sayısal temsillerini depolar. Verileri sayısal gömmelere dönüştürmek, yapay zekâ sistemimizin verileri anlamasını ve işlemesini kolaylaştırır.

BDM'lerin girdi belirteçlerinin sayısına ilişkin bir sınırı olduğundan, gömme işlemi öncesinde belgeleri parçalara ayırırız. Kullanıcı bir soru sorduğunda, sorguya en çok benzeyen gömmeler ilgili metin parçalarını belirler ve bunlar istemle birlikte döndürülür. Parçalama, BDM'ye aktarılan belirteç sayısını da azaltır ve böylece maliyetleri düşürebilir.

Popüler vektör veritabanları arasında Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant ve DeepLake bulunur. Aşağıdaki komutu kullanarak Azure CLI ile bir Azure Cosmos DB modeli oluşturabilirsiniz:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Metinden gömmelere

Verilerimizi depolamadan önce, veritabanında saklanabilmeleri için onları vektör gömmelerine dönüştürmemiz gerekir. Büyük belgeler veya uzun metinlerle çalışıyorsanız, beklediğiniz sorgulara göre bunları parçalara ayırabilirsiniz. Parçalama cümle veya paragraf düzeyinde yapılabilir. Parçalama, sözcüklerin çevresindekilerden anlam çıkardığı için bir parçaya belge başlığını eklemek veya öncesinden ya da sonrasından biraz metin eklemek gibi ek bağlamlar sağlayabilirsiniz. Verileri şu şekilde parçalara ayırabilirsiniz:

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

Parçalara ayırdıktan sonra metnimizi farklı gömme modelleriyle gömebiliriz. Kullanabileceğiniz modeller arasında word2vec, OpenAI'ın ada-002 modeli, Azure Computer Vision ve daha fazlası bulunur. Kullanılacak modelin seçimi, kullandığınız dillere, kodlanan içeriğin türüne (metin/görseller/ses), kodlayabildiği girdi boyutuna ve gömme çıktısının uzunluğuna bağlıdır.

OpenAI'ın şu modeli kullanılarak gömülmüş metin örneği: `text-embedding-ada-002` modelinin örneği:
![cat sözcüğünün gömmesi](../../../translated_images/tr/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Bilgi Alma ve Vektör Araması

Kullanıcı bir soru sorduğunda, alıcı bu soruyu sorgu kodlayıcısını kullanarak bir vektöre dönüştürür ve ardından girdiye ilişkin belgelerdeki ilgili vektörleri bulmak için belge arama dizinimizde arama yapar. İşlem tamamlandığında, hem girdi vektörünü hem de belge vektörlerini metne dönüştürür ve BDM'ye aktarır.

### Bilgi alma

Bilgi alma, sistem arama ölçütlerini karşılayan belgeleri dizinde hızla bulmaya çalıştığında gerçekleşir. Alıcının amacı, bağlam sağlamak ve BDM'yi verilerinizle temellendirmek için kullanılacak belgeleri bulmaktır.

Veritabanımızda arama yapmanın birkaç yolu vardır; örneğin:

- **Anahtar sözcük araması** - metin aramalarında kullanılır

- **Vektör araması** - gömme modellerini kullanarak belgeleri metinden vektör temsillerine dönüştürür ve böylece **anlamsal aramaya** sözcüklerin anlamını kullanarak olanak tanır. Bilgi alma işlemi, vektör temsilleri kullanıcı sorusuna en yakın olan belgeler sorgulanarak yapılır.

- **Hibrit** - anahtar sözcük ve vektör aramasının birleşimi.

Veritabanında sorguya benzer bir yanıt bulunmadığında bilgi alma işlemi zorlaşır. Sistem bulabildiği en iyi bilgiyi döndürür; ancak alaka düzeyi için maksimum mesafe belirlemek veya anahtar sözcük ve vektör aramasını birleştiren hibrit aramayı kullanmak gibi yöntemlerden yararlanabilirsiniz. Bu derste vektör ve anahtar sözcük aramasını birleştiren hibrit aramayı kullanacağız. Verilerimizi, parçaları ve gömmeleri içeren sütunlara sahip bir veri çerçevesinde depolayacağız.

### Vektör Benzerliği

Alıcı, birbirine yakın olan ve benzer metinleri temsil eden gömmeleri, yani en yakın komşuları, bulmak için bilgi veritabanında arama yapar. Bu senaryoda kullanıcı bir sorgu gönderdiğinde, sorgu önce gömülür ve ardından benzer gömmelerle eşleştirilir. Vektör benzerliğini karşılaştırmak için en yaygın kullanılan ölçüm, iki vektör arasındaki açıya dayanan kosinüs benzerliğidir.

Benzerliği ölçmek için kullanabileceğimiz diğer ölçütler arasında vektör uç noktaları arasındaki düz çizgi olan Öklid mesafesi ve iki vektördeki karşılık gelen öğelerin çarpımlarının toplamını ölçen skaler çarpım bulunur.

### Arama dizini

Bilgi alma işlemi sırasında arama yapmadan önce bilgi tabanımız için bir arama dizini oluşturmamız gerekir. Dizin, gömmelerimizi depolar ve büyük bir veritabanında bile en benzer parçaları hızla bulabilir. Dizinimizi yerel olarak şu komutla oluşturabiliriz:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Yeniden sıralama

Veritabanını sorguladıktan sonra sonuçları en alakalıdan başlayarak sıralamanız gerekebilir. Yeniden sıralama yapan bir BDM, arama sonuçlarını en alakalıdan başlayarak sıralamak için makine öğreniminden yararlanır ve böylece sonuçların alaka düzeyini artırır. Azure AI Search kullanıldığında yeniden sıralama, anlamsal bir yeniden sıralayıcı aracılığıyla otomatik olarak yapılır. En yakın komşuları kullanan yeniden sıralamanın nasıl çalıştığına dair bir örnek:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### İsteğe bağlı alıştırma: destekleyici pasajı olmayan soruları reddetme

Yukarıdaki dizin, varsayılan Öklid mesafesini kullanır: **daha küçük mesafeler daha iyidir**. `kneighbors` soruyu yanıtlayan hiçbir pasaj olmasa bile en yakın pasajları yine de döndürür. Bu pasajları kullanmadan önce bir maksimum mesafe belirlemeyi deneyin:

1. Dersin verileriyle yanıtlanabilecek birkaç soru (örneğin, "Bir algılayıcı ne tür bir sınıflandırma yapar?" ve "Hangi sinir ağı çerçevelerinden bahsediliyor?") ile bilerek desteklenmeyen birkaç sorudan (örneğin, "Japonya'nın başkenti neresidir?" ve "Ekşi mayalı ekmek nasıl yapılır?") oluşan etiketli bir kalibrasyon kümesi hazırlayın. Etiketleri doğrulamak için kaynak pasajları kontrol edin.
2. Her soruyu şu modelle gömün: `create_embeddings`, sorguyu `nbrs.kneighbors([query_vector])`ve en yakın mesafeyi (`distances[0][0]`) etiketiyle birlikte kaydedin. Mesafeleri karşılaştırın ve bu etiketli örneklerden bir maksimum değer seçin; sonuçlar örtüşebilir, bu nedenle desteklenen soruların reddedilmesini ve desteklenmeyen soruların kabul edilmesini de göz önünde bulundurun.
3. Seçtiğiniz maksimum değeri, kalibrasyonda kullanılmamış ayrı desteklenen ve desteklenmeyen sorular üzerinde sınayın. Alınan pasajları inceleyin ve kararları etiketlerle karşılaştırın. Sonuçlar kötüyse kalibrasyon kümesini yeniden gözden geçirin ve yeni, eğitim dışında tutulan sorularla tekrar değerlendirin.
4. Aşağıdaki sohbet robotuna ek olarak, döndürülen her mesafeyi diziniyle eşleştirin ve yalnızca mesafesi **küçük veya eşit olan** maksimum değere sahip parçaları ekleyin. Hiçbir parça bu koşulu karşılamazsa modeli çağırmadan önce "Sağlanan belgelerde bu soruyu yanıtlamak için yeterli kanıt yok." gibi bir mesaj döndürün. Aksi takdirde bağlam olarak yalnızca koşulu karşılayan parçaları kullanın.

Mesafe, bir pasajın soruyu yanıtladığının kanıtı değil, sezgisel bir ölçüttür. Derlem veya gömmeler değişirse maksimum değeri yeniden kalibre edin; farklı bir mesafe ya da benzerlik ölçütünden alınan eşiği kullanmayın.

## Hepsini bir araya getirme

Son adım, verilerimize dayalı yanıtlar alabilmek için BDM'mizi sürece dâhil etmektir. Bunu şu şekilde uygulayabiliriz:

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
        model="gpt-6-luna",
        max_output_tokens=800,
        reasoning={"effort": "none"},
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Uygulamamızı değerlendirme

### Değerlendirme Ölçütleri

- Sağlanan yanıtların doğal, akıcı ve insana benzer olmasını sağlayarak kalitesini değerlendirme

- Verilerin temellendirilmesi: yanıtın sağlanan belgelerden gelip gelmediğini değerlendirme

- Alaka düzeyi: yanıtın soruyla eşleşip eşleşmediğini ve soruyla ilgili olup olmadığını değerlendirme

- Akıcılık - yanıtın dil bilgisi açısından anlamlı olup olmadığı

## RAG Kullanım Alanları (Retrieval Augmented Generation) ve vektör veritabanları

RAG'in uygulamanızı geliştirebileceği birçok farklı kullanım alanı vardır. Örneğin:

- Soru-Cevap: çalışanların soru sormak için kullanabileceği bir sohbet uygulamasını şirket verilerinizle temellendirme.

- Öneri Sistemleri: film, restoran ve daha pek çok örnekte en benzer seçenekleri eşleştiren bir sistem oluşturma.

- Sohbet robotu hizmetleri: sohbet geçmişini depolayabilir ve kullanıcı verilerine göre konuşmayı kişiselleştirebilirsiniz.

- Vektör gömmelerine dayalı görsel arama; görsel tanıma ve anomali tespiti için kullanışlıdır.

## Özet

Bu derste, uygulamanıza veri eklemekten bir sorguyu işleyip yanıt oluşturmaya kadar RAG'in temellerini ele aldık. Semantic Kernel ve LangChain gibi çerçeveler, bilgi alma işlem hatlarını düzenlemeye yardımcı olabilir. Uygulamanızın ne zaman bilgi alacağına veya başka araçları çağıracağına bir aracının karar vermesi gerekiyorsa, Microsoft Agent Framework ve Microsoft Foundry'yi kullanan [17. Ders: Yapay Zekâ Aracıları Oluşturma](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)dersine geçin.

## Ödev

Retrieval Augmented Generation konusundaki öğreniminize devam etmek için (RAG) şunları oluşturabilirsiniz:

- Seçtiğiniz çerçeveyi kullanarak uygulama için bir ön uç oluşturun

- LangChain veya Semantic Kernel çerçevelerinden birini kullanarak uygulamanızı yeniden oluşturun.

Dersi tamamladığınız için tebrikler 👏.

## Öğrenme burada bitmiyor, yolculuğunuza devam edin

Bu dersi tamamladıktan sonra şu kaynağa göz atın: [Üretken Yapay Zekâ Öğrenme koleksiyonu](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) Üretken Yapay Zekâ bilginizi geliştirmeye devam etmek için!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->