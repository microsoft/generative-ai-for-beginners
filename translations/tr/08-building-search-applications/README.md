# Arama Uygulamaları Oluşturma

[![Üretken Yapay Zekâ ve Büyük Dil Modellerine Giriş](../../../translated_images/tr/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Bu dersin videosunu izlemek için yukarıdaki görsele tıklayın_

BBDM'ler, sohbet robotlarından ve metin oluşturmaktan çok daha fazlasını sunar. Gömme vektörlerini kullanarak arama uygulamaları oluşturmak da mümkündür. Gömme vektörleri, vektörler olarak da bilinen verilerin sayısal gösterimleridir ve veriler üzerinde anlamsal arama yapmak için kullanılabilir.

Bu derste, eğitim girişimimiz için bir arama uygulaması oluşturacaksınız. Girişimimiz, gelişmekte olan ülkelerdeki öğrencilere ücretsiz eğitim sağlayan, kâr amacı gütmeyen bir kuruluştur. Girişimimizin, öğrencilerin yapay zekâ hakkında bilgi edinmek için kullanabileceği çok sayıda YouTube videosu vardır. Girişimimiz, öğrencilerin bir soru yazarak YouTube videosu aramasına olanak tanıyan bir arama uygulaması oluşturmak istiyor.

Örneğin bir öğrenci 'Jupyter Notebooks nedir?' veya 'Azure ML nedir?' diye yazabilir. Arama uygulaması, soruyla ilgili YouTube videolarının bir listesini döndürür. Daha da iyisi, arama uygulaması videoda sorunun yanıtının bulunduğu yere bir bağlantı verir.

## Giriş

Bu derste şunları ele alacağız:

- Anlamsal arama ve anahtar sözcük araması.
- Metin gömmeleri nedir?
- Metin Gömme Dizini oluşturma.
- Metin Gömme Dizini'nde arama yapma.

## Öğrenme Hedefleri

Bu dersi tamamladıktan sonra şunları yapabileceksiniz:

- Anlamsal arama ile anahtar sözcük araması arasındaki farkı açıklamak.
- Metin gömmelerinin ne olduğunu açıklamak.
- Verileri aramak için gömme vektörlerini kullanan bir uygulama oluşturmak.

## Neden bir arama uygulaması oluşturmalı?

Bir arama uygulaması oluşturmak, verileri aramak için gömme vektörlerinin nasıl kullanılacağını anlamanıza yardımcı olur. Ayrıca öğrencilerin bilgileri hızlıca bulmak için kullanabileceği bir arama uygulamasının nasıl oluşturulacağını da öğreneceksiniz.

Bu derste, Microsoft'un [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) YouTube kanalındaki videoların dökümlerinden oluşan bir Gömme Dizini yer alıyor. AI Show, yapay zekâ ve makine öğrenimi hakkında bilgi veren bir YouTube kanalıdır. Gömme Dizini, Ekim 2023'e kadar olan her YouTube dökümünün gömme vektörlerini içerir. Girişimimiz için bir arama uygulaması oluşturmak üzere Gömme Dizini'ni kullanacaksınız. Arama uygulaması, videoda sorunun yanıtının bulunduğu yere bir bağlantı verir. Bu, öğrencilerin ihtiyaç duydukları bilgileri hızlıca bulmaları için harika bir yoldur.

Aşağıda 'azure ml ile rstudio kullanabilir misiniz?' sorusu için anlamsal bir sorgu örneği verilmiştir. YouTube URL'sine göz atın; URL'nin sizi videoda sorunun yanıtının bulunduğu yere götüren bir zaman damgası içerdiğini göreceksiniz.

!["Azure ML ile rstudio kullanabilir misiniz?" sorusuna yönelik anlamsal sorgu](../../../translated_images/tr/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Anlamsal arama nedir?

Şimdi anlamsal aramanın ne olduğunu merak ediyor olabilirsiniz. Anlamsal arama, ilgili sonuçları döndürmek için bir sorgudaki sözcüklerin anlamlarını kullanan bir arama tekniğidir.

Anlamsal aramaya bir örnek verelim. Diyelim ki bir araba satın almak istiyorsunuz ve 'hayalimdeki araba' diye arama yapıyorsunuz. Anlamsal arama, bir araba hakkında `dreaming` olmadığınızı, aksine `ideal` arabanızı satın almak istediğinizi anlar. Anlamsal arama, niyetinizi anlar ve ilgili sonuçları döndürür. Alternatifi olan `keyword search` ise kelimenin tam anlamıyla arabalarla ilgili rüyaları arar ve çoğu zaman alakasız sonuçlar döndürür.

## Metin gömmeleri nedir?

[Metin gömmeleri](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst), [doğal dil işleme](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst) alanında kullanılan bir metin gösterim tekniğidir. Metin gömmeleri, metnin anlamsal ve sayısal gösterimleridir. Gömme vektörleri, verileri makinelerin kolayca anlayabileceği bir şekilde temsil etmek için kullanılır. Metin gömmeleri oluşturmak için birçok model vardır. Bu derste, OpenAI Gömme Modeli'ni kullanarak gömme vektörleri oluşturmaya odaklanacağız.

Bir örnek verelim: Aşağıdaki metnin AI Show YouTube kanalındaki bölümlerden birinin dökümünde yer aldığını düşünün:

```text
Today we are going to learn about Azure Machine Learning.
```

Metni OpenAI Gömme API'sine göndeririz; API, 1536 sayıdan oluşan, yani bir vektör olan aşağıdaki gömme vektörünü döndürür. Vektördeki her sayı metnin farklı bir yönünü temsil eder. Kısa olması için vektördeki ilk 10 sayıyı burada gösteriyoruz.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Gömme Dizini nasıl oluşturulur?

Bu dersin Gömme Dizini bir dizi Python betiğiyle oluşturulmuştur. Bu derse ait betikleri ve yönergeleri 'scripts` klasöründeki [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) dosyasında bulabilirsiniz. Bu dersi tamamlamak için bu betikleri çalıştırmanız gerekmez; Gömme Dizini sizin için sağlanmıştır.

Betikler aşağıdaki işlemleri gerçekleştirir:

1. [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) oynatma listesindeki her YouTube videosunun dökümü indirilir.
2. [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst) kullanılarak, YouTube dökümünün ilk 3 dakikasından konuşmacının adı çıkarılmaya çalışılır. Her videonun konuşmacı adı, `embedding_index_3m.json` adlı Gömme Dizini'nde saklanır.
3. Döküm metni daha sonra **3 dakikalık metin bölümlerine** ayrılır. Bölümün gömme vektörünün kesilmemesini ve daha iyi arama bağlamı sağlamasını güvenceye almak için bölümlerde sonraki bölümden yaklaşık 20 sözcük üst üste bindirilir.
4. Her metin bölümü daha sonra OpenAI Chat API'ye gönderilerek 60 sözcükle özetlenir. Özet de `embedding_index_3m.json` Gömme Dizini'nde saklanır.
5. Son olarak bölüm metni OpenAI Gömme API'sine gönderilir. Gömme API'si, bölümün anlamsal anlamını temsil eden 1536 sayıdan oluşan bir vektör döndürür. Bölüm, OpenAI gömme vektörüyle birlikte `embedding_index_3m.json` Gömme Dizini'nde saklanır.

### Vektör Veritabanları

Dersi basit tutmak için Gömme Dizini, `embedding_index_3m.json` adlı bir JSON dosyasında saklanır ve bir Pandas DataFrame'e yüklenir. Ancak üretim ortamında Gömme Dizini, birkaç örnek vermek gerekirse [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst) veya [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst) gibi bir vektör veritabanında saklanır.

## Kosinüs benzerliğini anlama

Metin gömmelerini öğrendik. Sıradaki adım, verileri aramak için metin gömmelerinin nasıl kullanılacağını ve özellikle kosinüs benzerliğini kullanarak belirli bir sorguya en çok benzeyen gömme vektörlerinin nasıl bulunacağını öğrenmektir.

### Kosinüs benzerliği nedir?

Kosinüs benzerliği, iki vektör arasındaki benzerliğin bir ölçüsüdür; buna `nearest neighbor search` de dendiğini duyabilirsiniz. Kosinüs benzerliği araması yapmak için önce OpenAI Gömme API'sini kullanarak _sorgu_ metnini _vektörleştirmeniz_ gerekir. Ardından sorgu vektörü ile Gömme Dizini'ndeki her vektör arasındaki _kosinüs benzerliğini_ hesaplayın. Gömme Dizini'nin her YouTube döküm metni bölümü için bir vektör içerdiğini unutmayın. Son olarak sonuçları kosinüs benzerliğine göre sıralayın. Kosinüs benzerliği en yüksek olan metin bölümleri, sorguya en çok benzeyen bölümlerdir.

Matematiksel açıdan kosinüs benzerliği, çok boyutlu bir uzaya yansıtılmış iki vektör arasındaki açının kosinüsünü ölçer. Bu ölçüm yararlıdır; çünkü iki belge boyutları nedeniyle Öklid uzaklığı bakımından birbirinden uzak olsa bile aralarındaki açı daha küçük, dolayısıyla kosinüs benzerlikleri daha yüksek olabilir. Kosinüs benzerliği denklemleri hakkında daha fazla bilgi için [Kosinüs benzerliği](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst) sayfasına bakın.

## İlk arama uygulamanızı oluşturma

Şimdi, gömme vektörlerini kullanarak bir arama uygulamasının nasıl oluşturulacağını öğreneceğiz. Arama uygulaması, öğrencilerin bir soru yazarak video aramasına olanak tanıyacak. Uygulama, soruyla ilgili videoların bir listesini döndürecek. Ayrıca videoda sorunun yanıtının bulunduğu yere bir bağlantı da verecek.

Bu çözüm için Python 3.12 veya üzerini kullanın; yeni bir ortam için Python 3.14.11 önerilir. Şu [yerel kurulum kılavuzunu](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) Windows, macOS veya Linux'ta izleyin ve bu dersin gereksinimlerini ayrı bir ortama yükleyin.

## Ödev - öğrencilerin arama uygulaması oluşturmasını sağlama

Bu dersin başında girişimimizi tanıtmıştık. Şimdi öğrencilerin değerlendirmeleri için bir arama uygulaması oluşturmasını sağlama zamanı.

Bu ödevde, arama uygulamasını oluşturmak için kullanılacak Azure OpenAI Hizmetlerini oluşturacaksınız. Aşağıdaki Azure OpenAI Hizmetlerini oluşturacaksınız. Bu ödevi tamamlamak için bir Azure aboneliğine ihtiyacınız olacak.

### Azure Cloud Shell'i başlatma

1. [Azure portalında](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) oturum açın.
2. Azure portalının sağ üst köşesindeki Cloud Shell simgesini seçin.
3. Ortam türü olarak **Bash**'i seçin.

#### Kaynak grubu oluşturma

> Bu yönergelerde, Doğu ABD'de "semantic-video-search" adlı kaynak grubunu kullanıyoruz.
> Kaynak grubunun adını değiştirebilirsiniz, ancak kaynakların konumunu değiştirirken
> [model kullanılabilirliği tablosunu](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst) kontrol edin.

```shell
az group create --name semantic-video-search --location eastus
```

#### Azure OpenAI Hizmeti kaynağı oluşturma

Azure Cloud Shell'den Azure OpenAI Hizmeti kaynağı oluşturmak için aşağıdaki komutu çalıştırın.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Bu uygulamada kullanmak üzere uç noktayı ve anahtarları alma

Azure Cloud Shell'den Azure OpenAI Hizmeti kaynağının uç noktasını ve anahtarlarını almak için aşağıdaki komutları çalıştırın.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### OpenAI Gömme modelini dağıtma

Azure Cloud Shell'den OpenAI Gömme modelini dağıtmak için aşağıdaki komutu çalıştırın.

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## Çözüm

GitHub Codespaces'te [çözüm not defterini](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) açın ve Jupyter Notebook'taki yönergeleri izleyin.

Not defterini çalıştırdığınızda bir sorgu girmeniz istenir. Giriş kutusu şöyle görünür:

![Kullanıcının sorgu gireceği giriş kutusu](../../../translated_images/tr/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Harika İş! Öğrenmeye Devam Edin

Bu dersi tamamladıktan sonra, üretken yapay zekâ bilginizi geliştirmeye devam etmek için [Üretken Yapay Zekâ Öğrenme koleksiyonumuza](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) göz atın!

Görsel oluşturma uygulamalarının nasıl [oluşturulacağını](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst) öğreneceğimiz 9. derse geçin!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->