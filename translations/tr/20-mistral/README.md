# Mistral Modelleriyle Oluşturma 

## Giriş 

Bu derste şunları ele alacağız: 
- Farklı Mistral Modellerini keşfetme 
- Her modelin kullanım alanlarını ve senaryolarını anlama 
- Her modelin benzersiz özelliklerini gösteren kod örneklerini inceleme. 

## Mistral Modelleri 

Bu derste 3 farklı Mistral modelini inceleyeceğiz: 
**Mistral Large**, **Mistral Small** ve **Mistral Nemo**. 

Aşağıdaki barındırılan Mistral alıştırmalarının, altı aylık inceleme dönemi boyunca kullanılabilmeleri için yaşam döngüsü güncellemesi gerekiyor. Şu tarihte kontrol edildi: **11 Aralık 2026**, `Mistral-Large-3` önizleme aşamasındadır ve yayımlanmış bir kullanımdan kaldırılma tarihi yoktur; `mistral-small-2503` ise kullanımdan kaldırılmıştır ve şu tarihte hizmetten çıkarılacaktır: **15 Şubat 2027**. Dağıtıma geçmeden önce [sağlayıcı yaşam döngüsü incelemesine](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) bakın.

Uyumlu bir Mistral alternatifinin uygunluğu doğrulanana kadar üretim modeli seçenekleri değişmeden kalır. Önerilen Small alternatifi `mistralai-mistral-small-4-119b-2603`, yönetilen işlem gücü kullanır. [Yönetilen işlem gücü kılavuzu](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) aynı `/openai/v1/` istek yapısını açıklar; ancak isteklerde katalog model kimliği yerine bir **dağıtım adı**, kullanılmalıdır. API yapısının aynı olması, bu modele özgü örnekleme davranışını veya şu tarihe kadar desteği garanti etmez: **11 Haziran 2027**.

Barındırılan alıştırmanın önünü açmak için bakım sorumlusunun onaylanmış bir Mistral model/sürümüne ve çalışma zamanı şablonuna, yönetilen işlem gücü için hızlandırıcı kotasına, çıkarım bütçesine ve bu barındırma yolu için yaşam döngüsü kanıtlarına ihtiyacı vardır. Yönetilen işlem gücü, ayrılan hızlandırıcılar için ücretlendirilir ve içerik filtreleme sorumlulukları mevcut barındırma teklifindekilerden farklıdır; eski model adını çalıştırmak uğruna bu kaynakları sağlamayın. `mistral-large-4-latest` da kontrol edilen programda hâlâ önizleme aşamasındadır; dolayısıyla belgelenmiş altı aylık bir alternatif değildir. Yerel NeMo/Large belirteçleyici alıştırmaları ayrı konudur: barındırılan bir teklifin hizmetten çıkarılması, indirilen belirteçleyici dosyalarının kullanım ömrünü sona erdirmez.

Foundry Local kataloğunda `mistral-nemo-12b-instruct`bulunur. 11 Aralık 2026'da
CPU varyantını indirdik, yaklaşık `mistral-nemo-12b-instruct-generic-cpu:1` (yaklaşık
7 GB)boyutundaki bu varyantı Foundry Local CLI 0.14.0 ve çalışma zamanı paketi 2.4.1 ile test ettik. Kısa bir istemi yanıtladı ve bir ifadeyi İspanyolcaya çevirdi. Modele
bir işlev aracı sunan istek sunucu hatası verdi; bu nedenle bu sürümdeki varyantla
yerel araç çağrısına güvenmeyin. Bu kısa kontroller,
Large ile Small karşılaştırmasını veya tüm bilgi getirme alıştırmasını
doğrulamaz./Büyük
[yerel uyumluluk matrisi](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
bu yetenek ve yaşam döngüsü sınırlamalarını ayrı ayrı gösterir.

> **Not:** GitHub Models, Temmuz 2026'nın sonunda kullanımdan kaldırıldı; bu nedenle bu derste Microsoft Foundry Models kullanılıyor. Yapay zekâ modelleriyle prototip oluşturmak için [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) kullanımıyla ilgili daha fazla ayrıntıyı burada bulabilirsiniz. 


## Mistral Large 3
Mistral Large 3 şu anda Mistral'ın amiral gemisi modelidir ve kurumsal kullanım için tasarlanmıştır. Microsoft Foundry'de model kimliğiyle kullanılabilir: `Mistral-Large-3`.

> **Not:** Bu dersin önceki sürümlerinde Mistral Large 2 kullanılıyordu (`Mistral-large-2407`). Bu model ve halefi `Mistral-large-2411` Microsoft Foundry'den kaldırıldı; bu nedenle örneklerde artık Mistral Large 3 kullanılıyor.

Önceki Mistral Large sürümleriyle karşılaştırıldığında model şu özellikleri sunar:
-  Daha geniş bağlam penceresi - 256 bin belirtece kadar
-  Seyrek Uzmanlar Karışımı mimarisini kullanan, Apache 2.0 Lisansı kapsamında açık ağırlıklar (MoE) mimarisi
-  Güçlü çok dilli performans - desteklenen diller arasında İngilizce, Fransızca, Almanca, İspanyolca, İtalyanca, Portekizce, Felemenkçe, Rusça, Çince, Japonca, Korece, Arapça ve Hintçe bulunur.

Bu özellikleriyle Mistral Large şu alanlarda öne çıkar: 
- *Getirim Destekli Üretim (RAG)* - daha geniş bağlam penceresi sayesinde
- *İşlev Çağırma* - bu modelde harici araçlar ve API'lerle tümleştirme sağlayan yerel işlev çağırma özelliği vardır. Bu çağrılar paralel olarak veya sıralı biçimde art arda yapılabilir. 
- *Kod Üretimi* - bu model Python, Java, TypeScript ve C++ kodu üretmede başarılıdır. 

### Mistral Large 3 ile RAG Örneği 

Bu örnekte, bir metin belgesi üzerinde RAG örüntüsünü çalıştırmak için Mistral Large 3 kullanıyoruz. Soru Korece yazılmıştır ve yazarın üniversiteden önceki etkinliklerini sorar. 

Belgenin ve sorunun gömmelerini oluşturmak için `text-embedding-3-small` (Azure sürümünü `1`) kullanır. Bir **gömme** metnin anlamını temsil eden sayı listesidir; FAISS benzer bölümleri bulmak için bu listeleri arar. Bu, kullanım süresi dolacak barındırılan Cohere `embed-v-4-0` teklifinin yerini alır **1 Haziran 2027**, ve Mistral üretim alıştırmasını değiştirmez.

Gömme modelini aynı Foundry kaynağına dağıtın ve `AZURE_INFERENCE_EMBEDDINGS_MODEL` değerini dağıtım adı olarak ayarlayın. Tüm bilgi getirme hücresini yeniden çalıştırarak **tüm** belge ve sorgu vektörlerini yeniden oluşturun ve dizini baştan kurun. İki model aynı sayıda değer üretse bile vektörleri birbirinin yerine kullanılamaz. Bu gömme değişikliği, Mistral üretim modelinin yaşam döngüsüyle ilgili engeli çözmez.

Örnekler, Microsoft Foundry Models'i Foundry kaynağının OpenAI uyumlu `openai` Python paketi (`pip install openai`) aracılığıyla `/openai/v1/` uç noktasıyla çağırır. 

Mistral modeline gönderilen istem, hem soruları hem de soruyla benzerlik taşıyan, bilgi getirme işlemiyle bulunan parçaları içerir. Model daha sonra doğal dilde bir yanıt verir. 

```python 
pip install faiss-cpu
```

```python 
import requests
import numpy as np
import faiss
import os

from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# The openai SDK uses the Foundry resource's OpenAI-compatible /openai/v1/ route.
# This works whether your endpoint is the resource URL, ends in /models, or is a project endpoint.
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
from urllib.parse import urlsplit

parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = requests.get('https://raw.githubusercontent.com/run-llama/llama_index/main/docs/examples/data/paul_graham/paul_graham_essay.txt')
text = response.text

chunk_size = 2048
chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
len(chunks)

# Deploy text-embedding-3-small version 1; use it for both documents and queries.
embed_model_name = os.environ.get("AZURE_INFERENCE_EMBEDDINGS_MODEL", "text-embedding-3-small")

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings, dtype=np.float32)


d = text_embeddings.shape[1]
# Rebuild from these new document vectors; do not reuse an index from another model.
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding, dtype=np.float32)


D, I = index.search(question_embeddings.reshape(1, -1), k=2) # distance, index
retrieved_chunks = [chunks[i] for i in I.tolist()[0]]

prompt = f"""
Context information is below.
---------------------
{retrieved_chunks}
---------------------
Given the context information and not prior knowledge, answer the query.
Query: {question}
Answer:
"""


chat_response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(chat_response.choices[0].message.content)
```

## Mistral Small 
Mistral Small, Mistral model ailesinin önde gelen/kurumsal kategorisindeki diğer bir modelidir. Adından da anlaşılacağı gibi bu model bir Küçük Dil Modelidir (SLM). Mistral Small kullanmanın avantajları şunlardır: 
- Mistral Large ve NeMo gibi Mistral LLM'lerine kıyasla daha düşük maliyet - %80 fiyat düşüşü
- Düşük gecikme - Mistral'ın LLM'lerine kıyasla daha hızlı yanıt
- Esneklik - gerekli kaynaklarla ilgili daha az kısıtlamayla farklı ortamlara dağıtılabilir. 


Mistral Small şu işler için idealdir: 
- Özetleme, duygu analizi ve çeviri gibi metin tabanlı görevler. 
- Maliyet etkinliği sayesinde sık istek alan uygulamalar 
- İnceleme ve kod önerileri gibi düşük gecikme gerektiren kod görevleri 

> **Yaşam döngüsü engeli:** `mistral-small-2503` şu tarihte kullanımdan kaldırıldı: **9 Ekim 2026** ve şu tarihte hizmetten çıkarılacak: **15 Şubat 2027**. Bu alıştırma için yeni bir dağıtım başlatmayın. [Foundry modelinin hizmetten çıkarılma takvimini](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)kontrol edin; alternatif model bu karşılaştırmanın Mistral hedefini korumalı ve API sözleşmesi doğrulanmış olmalıdır.

## Mistral Small ve Mistral Large'ı Karşılaştırma 

Mistral Small ve Large arasındaki gecikme farklarını göstermek için aşağıdaki hücreleri çalıştırın. 

Yanıt sürelerinde 3-5 saniyelik bir fark görmeniz gerekir. Ayrıca aynı istem için yanıt uzunluklarını ve biçemlerini de not edin.  

```python 

import os 
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "mistral-small-2503"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

```python 

import os
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

## Mistral NeMo

Mistral NeMo, Apache 2.0 Lisansı kapsamında yayımlanmış açık bir modeldir. 

Mistral'ın önceki açık kaynaklı LLM'si Mistral 7B'nin yükseltilmiş sürümü olarak görülür. 

NeMo modelinin diğer bazı özellikleri şunlardır: 

- *Daha verimli belirteçleme:* Bu model, daha yaygın olarak kullanılan tiktoken yerine Tekken belirteçleyicisini kullanır. Bu sayede daha fazla dil ve kodda daha iyi performans sağlar. 

- *İnce ayar:* Temel model ince ayar için kullanılabilir. Bu, ince ayarın gerekebileceği kullanım alanlarında daha fazla esneklik sağlar. 

- *İşlev çağırma:* Mistral, NeMo'yu işlev çağırma için eğitti; yani model, kodunuzdan bir araç çalıştırmasını isteyebilir. Çalışma zamanınızın da araç çağrılarını desteklemesi gerekir. Bu incelemede Foundry Local, NeMo'nun CPU varyantına yönelik bir işlev aracı isteğini reddetti; bu nedenle önce kendi kurulumunuzu test edin.


### Belirteçleyicileri Karşılaştırma 

Bu örnekte Mistral NeMo'nun belirteçlemeyi Mistral Large'a kıyasla nasıl ele aldığını inceleyeceğiz. 

Her iki örnek de aynı istemi kullanır. Mistral NeMo, önceki Mistral Large sürümlerinde kullanılan eski SentencePiece belirteçleyicisine göre daha az belirteç gerektiren Tekken belirteçleyicisini kullanıma sundu. Mistral Large 3 de artık Tekken kullandığından, her iki örneğin de aynı sayıda belirteç döndürdüğünü görmeniz gerekir. 

> **Not:** Mistral NeMo artık Microsoft Foundry model kataloğunda sunulmuyor. Aşağıdaki belirteçleyici örnekleri yerel olarak `mistral-common` paketiyle çalışır. Bu paket, her modelin belirteçleyici dosyasını Hugging Face'ten indirir; dolayısıyla model dağıtımı veya API anahtarı gerekmez.

```bash
pip install "mistral-common[hf-hub]"
```

```python 
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Nemo-Instruct-2407"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

```python
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Large-3-675B-Instruct-2512"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

## Öğrenme burada bitmiyor; yolculuğa devam edin

Bu dersi tamamladıktan sonra, öğrenmeye devam etmek için [Üretken Yapay Z zekâ Öğrenme koleksiyonumuza](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) göz atın!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->