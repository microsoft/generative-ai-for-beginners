# Mistral Modelleriyle Geliştirme 

## Giriş 

Bu derste şunları ele alacağız: 
- Farklı Mistral Modellerini keşfetme 
- Her modelin kullanım alanlarını ve senaryolarını anlama 
- Her modelin benzersiz özelliklerini gösteren kod örneklerini inceleme. 

## Mistral Modelleri 

Bu derste 3 farklı Mistral modelini inceleyeceğiz: 
**Mistral Large**, **Mistral Small** ve **Mistral Nemo**. 

Mistral Large ve Mistral Small, şu platformda kullanılabilir: [Microsoft Foundry Modelleri](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ve kullandıkça öde modeliyle Azure aboneliğinize ücretlendirilir. Mistral NeMo artık Foundry'de sunulmadığından bu derste yalnızca API çağrısı yapmadan yerel olarak çalışan belirteçleyicisi kullanılır.

> **Not:** GitHub Models, Temmuz 2026'nın sonunda kullanımdan kaldırıldı; bu nedenle bu derste Microsoft Foundry Modelleri kullanılıyor. Yapay zekâ modelleriyle prototip oluşturmak için [Microsoft Foundry Modelleri](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) kullanımı hakkında daha fazla bilgiye buradan ulaşabilirsiniz. 


## Mistral Large 3
Mistral Large 3 şu anda Mistral'ın amiral gemisi modelidir ve kurumsal kullanım için tasarlanmıştır. Microsoft Foundry'de model kimliğiyle kullanılabilir: `Mistral-Large-3`.

> **Not:** Bu dersin önceki sürümlerinde Mistral Large 2 kullanılıyordu (`Mistral-large-2407`). Bu model ve ardılı `Mistral-large-2411` Microsoft Foundry'den kaldırıldı; bu nedenle örneklerde artık Mistral Large 3 kullanılıyor.

Önceki Mistral Large sürümleriyle karşılaştırıldığında model şunları sunar:
-  Daha geniş bağlam penceresi: 256 bine kadar belirteç
-  Seyrek Uzman Karışımı mimarisi kullanan, Apache 2.0 Lisansı kapsamında açık ağırlıklar (MoE) mimarisi
-  Güçlü çok dilli performans: İngilizce, Fransızca, Almanca, İspanyolca, İtalyanca, Portekizce, Felemenkçe, Rusça, Çince, Japonca, Korece, Arapça ve Hintçe dillerini kapsar.

Bu özellikleriyle Mistral Large şu alanlarda öne çıkar: 
- *Geri Getirme Destekli Üretim (RAG)* - daha geniş bağlam penceresi sayesinde
- *İşlev Çağırma* - bu model, harici araçlar ve API'lerle tümleştirmeye olanak tanıyan yerel işlev çağırma özelliğine sahiptir. Bu çağrılar paralel olarak veya sırayla, biri diğerinin ardından yapılabilir. 
- *Kod Üretimi* - bu model Python, Java, TypeScript ve C++ kodu üretmede öne çıkar. 

### Mistral Large 3 ile RAG Örneği 

Bu örnekte, bir metin belgesi üzerinde RAG kalıbını çalıştırmak için Mistral Large 3 kullanıyoruz. Soru Korece yazılmıştır ve yazarın üniversiteye başlamadan önceki etkinliklerini sorar. 

Cohere Embed v4 modelini kullanarak (`embed-v-4-0`) hem metin belgesinin hem de sorunun gömmelerini oluşturur. Bu örnekte vektör deposu olarak faiss Python paketini kullanır. 

Örneklerde Microsoft Foundry Modelleri çağrılır ve `openai` Python paketi (`pip install openai`) Foundry kaynağının OpenAI uyumlu `/openai/v1/` uç noktası üzerinden kullanılır. 

Mistral modeline gönderilen istem hem soruları hem de soruyla benzerlik gösteren, getirilmiş metin parçalarını içerir. Model daha sonra doğal dilde bir yanıt verir. 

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

embed_model_name = "embed-v-4-0" # Cohere Embed v4

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings)


d = text_embeddings.shape[1]
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding)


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
Mistral Small, Mistral model ailesinin bir başka modelidir ve üst düzey/kurumsal kategorisinde yer alır. Adından da anlaşılacağı gibi bu model, Küçük Dil Modelidir (SLM). Mistral Small kullanmanın avantajları şunlardır: 
- Mistral Large ve NeMo gibi Mistral LLM'lerine kıyasla daha düşük maliyet - %80 fiyat düşüşü
- Düşük gecikme - Mistral'ın LLM'lerine kıyasla daha hızlı yanıt
- Esnek - gerekli kaynaklara yönelik daha az kısıtlamayla farklı ortamlarda dağıtılabilir. 


Mistral Small şu işler için idealdir: 
- Özetleme, duygu analizi ve çeviri gibi metin tabanlı görevler. 
- Maliyet etkinliği sayesinde sık istek yapılan uygulamalar 
- Kod inceleme ve kod önerileri gibi düşük gecikme gerektiren kod görevleri 

> **Not:** Orijinal `Mistral-small` model Microsoft Foundry'den kaldırıldı. Örneklerde `mistral-small-2503` (Mistral Small 3.1)kullanılıyor. Modeller zaman içinde kullanımdan kaldırılır; bu nedenle [Foundry model kullanımdan kaldırma takvimini](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) kontrol edin ve bu model kaldırılmışsa Foundry kataloğunuzda bulunan en yeni Mistral Small modelini kullanın.

## Mistral Small ve Mistral Large Karşılaştırması 

Mistral Small ve Large arasındaki gecikme farklarını görmek için aşağıdaki hücreleri çalıştırın. 

Yanıt sürelerinde 3-5 saniyelik bir fark görmeniz gerekir. Aynı istemle yanıt uzunluklarına ve üslubuna da dikkat edin.  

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

Mistral'ın daha önceki açık kaynaklı LLM'si Mistral 7B'nin geliştirilmiş bir sürümü olarak görülür. 

NeMo modelinin diğer bazı özellikleri şunlardır: 

- *Daha verimli belirteçleme:* Bu model, daha yaygın olarak kullanılan tiktoken yerine Tekken belirteçleyicisini kullanır. Bu, daha fazla dil ve kod için daha iyi performans sağlar. 

- *İnce ayar:* Temel model ince ayar için kullanılabilir. Bu, ince ayarın gerekebileceği kullanım senaryolarında daha fazla esneklik sağlar. 

- *Yerel İşlev Çağırma* - Mistral Large gibi bu model de işlev çağırma konusunda eğitilmiştir. Bu özelliğiyle, bunu yapan ilk açık kaynaklı modellerden biri olarak öne çıkar. 


### Belirteçleyicileri Karşılaştırma 

Bu örnekte, Mistral NeMo'nun belirteçlemeyi Mistral Large ile karşılaştırıldığında nasıl gerçekleştirdiğine bakacağız. 

Her iki örnekte de aynı istem kullanılır. Mistral NeMo, önceki Mistral Large sürümlerinde kullanılan eski SentencePiece belirteçleyicisinden daha az belirteç gerektiren Tekken belirteçleyicisini kullanıma sundu. Mistral Large 3 de artık Tekken kullandığından her iki örneğin de aynı sayıda belirteç döndürdüğünü görmeniz gerekir. 

> **Not:** Mistral NeMo artık Microsoft Foundry model kataloğunda sunulmuyor. Aşağıdaki belirteçleyici örnekleri yerel olarak çalışan `mistral-common` paketi kullanır. Bu paket, her modelin belirteçleyici dosyasını Hugging Face'ten indirir; dolayısıyla model dağıtımına veya API anahtarına gerek yoktur.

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

Bu dersi tamamladıktan sonra, üretken yapay zekâ bilginizi geliştirmeye devam etmek için [Üretken Yapay Zekâ Öğrenme koleksiyonumuza](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) göz atın!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->