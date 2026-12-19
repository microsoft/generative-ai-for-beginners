# Meta Ailesi Modelleriyle Geliştirme 

## Giriş 

Bu derste şunları ele alacağız: 

- İki temel Meta ailesi modelini (Llama 3.1 ve Llama 3.2) ve kod örneklerinde kullanılan, şu anda mevcut alternatifleri inceleme (Llama 3.3 ve Llama 4) 
- Her modelin kullanım alanlarını ve senaryolarını anlama 
- Her modelin kendine özgü özelliklerini gösteren kod örneği 


## Meta Model Ailesi 

Bu derste Meta ailesinden veya “Llama Sürüsü”nden iki modeli (Llama 3.1 ve Llama 3.2) inceleyeceğiz. Mevcut kod örneklerinde barındırılan Llama 3.3 ve Llama 4 teklifleri kullanılıyor; ancak aşağıda açıklanan altı aylık öğrenme dönemi boyunca bunlar kullanılamıyor.

Bu modeller farklı varyantlarla sunulur ve [Microsoft Foundry Modelleri kataloğunda](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Not:** GitHub Models, Temmuz 2026 sonunda kullanımdan kaldırıldı. Şunları kullanma hakkında daha fazla bilgi: [Microsoft Foundry Modelleri](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) yapay zeka modelleriyle prototip oluşturmak için.

> **Yaşam döngüsü engeli (11 Aralık 2026'da kontrol edildi):** Barındırılan `Llama-3.3-70B-Instruct` ve `Llama-4-Scout-17B-16E-Instruct` tekliflerinin kullanım süresi **3 Şubat 2027**, tarihinde, **11 Haziran 2027** kesim tarihinden önce sona eriyor. Uyumlu ve gerekli süre boyunca kullanılabilir olduğu doğrulanmış bir Meta alternatifi bulunmadığından, üretim seçenekleri değişmeden kalıyor. Bkz. [sağlayıcının yaşam döngüsü incelemesi](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Bu durum, indirilebilir Llama ağırlıklarının kullanımını sona erdirmez ve başka bir yayıncının bu Meta dersi için eşdeğer bir alternatif olduğu anlamına gelmez.

Barındırılan laboratuvarın yeniden kullanılabilir hâle gelmesi için bir bakım sorumlusunun, belgelenmiş bir yaşam döngüsüne sahip aynı yayıncıya ait bir barındırma yolu seçmesi gerekir: onaylanmış bir yönetilen işlem dağıtımı veya ayrıca desteklenen yerel bir çalışma zamanı. Kodu değiştirmeden önce Llama lisansını, hızlandırıcı ya da yerel donanım gereksinimlerini, maliyeti ve aşağıda kullanılan araç çağırma ile görüntü girişi davranışlarını doğrulayın. Kontrol edilen takvimde bu barındırılan teklifler için herhangi bir alternatif listelenmemiştir; başka bir yayıncıya geçmeyin veya ağırlıkları indirmenin barındırılan laboratuvarın hâlâ çalıştığını kanıtladığını varsaymayın.

Hiçbir Meta/Llama girdisi, bu inceleme için kontrol edilen Foundry Local kataloğunda yer almadı.
Bu inceleme için kontrol edilen Foundry Local kataloğunda hiçbir Foundry Local alternatifi veya çalışan yerel araç/görüntü laboratuvarı bulunduğu iddia edilmiyor.
Bkz. [yerel uyumluluk matrisi](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Model Varyantları (bu derste ilk ele alındığı şekliyle): 
- Llama 3.1 - 70B Instruct (kullanımdan kaldırıldı) 
- Llama 3.1 - 405B Instruct (kullanımdan kaldırıldı) 
- Llama 3.2 - 11B Vision Instruct (kullanımdan kaldırıldı) 
- Llama 3.2 - 90B Vision Instruct (kullanımdan kaldırıldı) 

Kod örneklerinde kullanılan, şu anda mevcut alternatifler: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Not: Yukarıda ele alınan Llama 3 varyantları tarihsel bağlam için korunmuştur ve artık Microsoft Foundry Modellerinde mevcut değildir.*

## Llama 3.1 

405 milyar parametreye sahip Llama 3.1, açık kaynaklı LLM kategorisinde yer alır. 

Model, önceki Llama 3 sürümüne kıyasla şu geliştirmeleri sunar: 

- Daha büyük bağlam penceresi: 8 bin yerine 128 bin belirteç 
- Daha fazla maksimum çıktı belirteci: 2048 yerine 4096 
- Eğitim belirteçlerinin artırılması sayesinde daha iyi çok dilli destek 

Bunlar, Llama 3.1'in Üretken Yapay Zeka uygulamaları geliştirirken aşağıdakiler de dahil olmak üzere daha karmaşık kullanım senaryolarını ele almasını sağlar: 
- Yerel işlev çağırma: LLM iş akışı dışındaki harici araç ve işlevleri çağırabilme
- Daha iyi RAG performansı: daha geniş bağlam penceresi sayesinde 
- Sentetik veri üretimi: ince ayar gibi görevler için etkili veriler oluşturabilme 

### Yerel İşlev Çağırma 

Llama 3.1, işlev veya araç çağrılarında daha etkili olacak şekilde ince ayarlandı. Ayrıca modelin, kullanıcı istemine dayanarak kullanılması gerektiğini belirleyebildiği iki yerleşik araca sahiptir. Bu araçlar şunlardır: 

- **Brave Search** Web'de arama yaparak hava durumu gibi güncel bilgileri edinmek için kullanılabilir 
- **Wolfram Alpha** Kendi işlevlerinizi yazmanız gerekmeden daha karmaşık matematiksel hesaplamalar yapmak için kullanılabilir. 

LLM'nin çağırabileceği kendi özel araçlarınızı da oluşturabilirsiniz. 

Aşağıdaki kod örneğinde: 

- Kullanılabilir araçları tanımlarız (brave_search, wolfram_alpha) sistem isteminde. 
- Belirli bir şehirdeki hava durumunu soran bir kullanıcı istemi göndeririz. 
- LLM, aşağıdaki gibi görünecek bir Brave Search araç çağrısıyla yanıt verir `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Not: Bu örnek yalnızca araç çağrısı yapar. Sonuçları almak istiyorsanız Brave API sayfasında ücretsiz bir hesap oluşturmanız ve işlevin kendisini tanımlamanız gerekir.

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

Bir LLM olmasına rağmen Llama 3.1'in bir kısıtlaması, çok modluluk özelliğinin bulunmamasıdır. Yani görüntüler gibi farklı girdi türlerini istem olarak kullanıp yanıt üretme yeteneği yoktur. Bu yetenek, Llama 3.2'nin temel özelliklerinden biridir. Diğer özellikleri şunlardır: 

- Çok modluluk: hem metin hem de görüntü istemlerini değerlendirebilme 
- Küçük ve orta boyutlu varyantlar (11B ve 90B) esnek dağıtım seçenekleri sunar, 
- Yalnızca metin kullanan varyantlar (1B ve 3B) modelin uç cihazlarda dağıtılmasını sağlar / ve mobil cihazlarda düşük gecikme süresi sunar 

Çok modlu destek, açık kaynaklı model dünyasında büyük bir adımdır. Aşağıdaki kod örneği, görüntüyü analiz etmek için hem görüntü hem de metin istemi kullanır. Llama 3.2 90B Vision Instruct kullanımdan kaldırıldığından, örnekte `Llama-4-Scout-17B-16E-Instruct`, şu anda mevcut olan, yerel olarak çok modlu bir alternatif kullanılıyor. 


### Çok Modlu Destek (Llama 3.2 kavramı; örnekte kullanılan: `Llama-4-Scout-17B-16E-Instruct`)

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

## Öğrenme burada bitmiyor; yolculuğa devam edin

Bu dersi tamamladıktan sonra şu kaynağa göz atın: [Üretken Yapay Zeka Öğrenme koleksiyonu](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) Üretken Yapay Zeka bilginizi geliştirmeye devam etmek için!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->