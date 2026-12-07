# Meta Ailesi Modelleri ile İnşa Etmek 

## Giriş 

Bu ders şunları kapsayacak: 

- Meta ailesinin iki ana modelini (Llama 3.1 ve Llama 3.2) ve kod örneklerinde kullanılan şu anda mevcut alternatifleri (Llama 3.3 ve Llama 4) inceleme 
- Her modelin kullanım alanlarını ve senaryolarını anlama 
- Her modelin benzersiz özelliklerini gösteren kod örneği 


## Meta Ailesi Modelleri 

Bu derste, Meta ailesinden veya "Llama Herd"den 2 modeli inceleyeceğiz: Llama 3.1 ve Llama 3.2. Çalıştırılabilir kod örneklerinde, şu anda Microsoft Foundry Models kataloğunda alternatif olarak sunulan Llama 3.3 ve Llama 4 kullanılıyor.

Bu modeller farklı varyantlarda gelir ve [Microsoft Foundry Models katalogunda](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) mevcuttur.

> **Not:** GitHub Models, Temmuz 2026'nın sonunda kullanımdan kaldırıldı. Yapay zekâ modelleriyle prototip oluşturmak için [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) kullanımı hakkında daha fazla bilgiyi burada bulabilirsiniz.

> **Not:** Bu dersin ilk olarak yazıldığı belirli model sürümleri (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) artık Microsoft Foundry Models kataloğundan kaldırılmıştır. Aşağıdaki kod örneklerinde, Microsoft Foundry Models kataloğunda şu anda kullanılabilir alternatifler olarak `Llama-3.3-70B-Instruct` ve `Llama-4-Scout-17B-16E-Instruct` kullanılmaktadır; bu nedenle bugün de çalışırlar.

Model Varyantları (bu derste başlangıçta ele alındığı şekliyle): 
- Llama 3.1 - 70B Instruct (kullanımdan kaldırıldı) 
- Llama 3.1 - 405B Instruct (kullanımdan kaldırıldı) 
- Llama 3.2 - 11B Vision Instruct (kullanımdan kaldırıldı) 
- Llama 3.2 - 90B Vision Instruct (kullanımdan kaldırıldı) 

Şu anda kod örneklerinde kullanılan alternatifler: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Not: Yukarıda ele alınan Llama 3 varyantları tarihsel bağlam için tutulmaktadır ve artık Microsoft Foundry Models'ta mevcut değildir.*

## Llama 3.1 

405 Milyar Parametre ile Llama 3.1 açık kaynak LLM kategorisine girer. 

Model, önceki sürüm Llama 3’e kıyasla şu iyileştirmeleri sunar: 

- Daha büyük bağlam penceresi - 8k token yerine 128k token 
- Daha büyük Maksimum Çıktı Token'ları - 2048 yerine 4096 
- Daha iyi Çokdillilik Desteği - eğitim tokenlarında artış sayesinde 

Bunlar, Llama 3.1’in GenAI uygulamaları oluştururken daha karmaşık kullanım durumlarıyla başa çıkabilmesini sağlar, örneğin: 
- Yerel Fonksiyon Çağrısı - LLM iş akışının dışındaki dış araçları ve fonksiyonları çağırabilme yeteneği
- Daha İyi RAG Performansı - daha yüksek bağlam penceresi sayesinde 
- Sentetik Veri Üretimi - ince ayar gibi görevler için etkili veri oluşturabilme yeteneği 

### Yerel Fonksiyon Çağrısı 

Llama 3.1, fonksiyon veya araç çağrılarında daha etkili olması için ince ayar yapılmıştır. Ayrıca, modelin kullanıcıdan gelen isteme bağlı olarak kullanılması gerektiğini belirleyebileceği iki yerleşik aracı vardır. Bu araçlar: 

- **Brave Search** - Web araması yaparak güncel bilgiler (örneğin hava durumu) alabilir 
- **Wolfram Alpha** - Daha karmaşık matematiksel hesaplamalar için kullanılabilir, kendi fonksiyonlarınızı yazmanız gerekmez. 

Ayrıca LLM’nin çağırabileceği kendi özel araçlarınızı da oluşturabilirsiniz. 

Aşağıdaki kod örneğinde: 

- Sistem isteminde mevcut araçlar (brave_search, wolfram_alpha) tanımlanır. 
- Belirli bir şehirdeki hava durumu hakkında soran bir kullanıcı istemi gönderilir. 
- LLM, Brave Search aracını çağıran şu şekilde bir cevap verecektir: `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Not: Bu örnek yalnızca araç çağrısı yapar; sonuçları almak isterseniz Brave API sayfasında ücretsiz bir hesap oluşturmalı ve fonksiyonun kendisini tanımlamalısınız.

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2 

Llama 3.1 bir LLM olmasına rağmen, bir sınırlaması çok modluluğunun olmamasıdır. Yani, görsel gibi farklı türde girişleri istem olarak kullanamaması ve yanıt vermemesi. Bu yetenek Llama 3.2’nin ana özelliklerinden biridir. Bu özellikler ayrıca şunları içerir: 

- Çok modluluk - hem metin hem görsel istemleri değerlendirebilme yeteneği 
- Küçük ila Orta boy varyantlar (11B ve 90B) - esnek dağıtım seçenekleri sunar, 
- Sadece metin varyantları (1B ve 3B) - bu modelin uç / mobil cihazlarda dağıtılmasını sağlar ve düşük gecikme sunar 

Çok modlu destek, açık kaynaklı modeller dünyasında büyük bir adımdır. Aşağıdaki kod örneği, görselin analizini elde etmek için hem bir görsel hem de bir metin istemi kullanır. Llama 3.2 90B Vision Instruct kullanımdan kaldırıldığı için örnekte, şu anda kullanılabilen yerel çok modlu bir alternatif olan `Llama-4-Scout-17B-16E-Instruct` kullanılmıştır. 


### Çok Modlu Destek (Llama 3.2 kavramı; örnekte `Llama-4-Scout-17B-16E-Instruct` kullanılıyor)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## Öğrenme burada bitmiyor, yolculuğa devam edin

Bu dersi tamamladıktan sonra, [Üretici AI Öğrenme koleksiyonumuza](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) göz atarak Üretici AI bilginizi artırmaya devam edin!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->