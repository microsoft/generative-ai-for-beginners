# Görüntü Oluşturma Uygulamaları İnşa Etme

[![Görüntü Oluşturma Uygulamaları İnşa Etme](../../../translated_images/tr/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM'ler sadece metin üretmekten ibaret değildir. Metin açıklamalarından görüntüler de oluşturabilirsiniz. Görüntüler, MedTech, mimari, turizm, oyun geliştirme, pazarlama ve daha fazlası gibi birçok alanda faydalı bir modalitedir. Bu derste bugünün **GPT Görüntü** modellerine bakıyor ve bir görüntü oluşturma uygulaması kuruyoruz.

## Giriş

Görüntü oluşturma, doğal dilde bir istemi bir resme dönüştürmenizi sağlar. Bu derste OpenAI'nin **`gpt-image`** model ailesi ile çalışıyoruz - şu anda **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** ve OpenAI platformunda bulunan nesil görüntü modelleri. Bu modeller eski DALL·E modellerinin yerine geçer (DALL·E 2/3 eski sürümdür).

Ders boyunca, öğrenme araçları geliştiren hayali bir girişim olan **Edu4All** ile çalışıyoruz. Ekip, ödevler ve çalışma materyalleri için görseller oluşturmak istiyor.

## Öğrenme hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- Görüntü oluşturmanın ne olduğunu ve nerelerde faydalı olduğunu açıklayın.
- `gpt-image` model ailesini anlayın ve eski DALL·E modellerinden nasıl farklı olduğunu kavrayın.
- Python (ve TypeScript / .NET) kullanarak bir görüntü oluşturma uygulaması geliştirin.
- Görüntüleri düzenleyin ve metapromptlar ile güvenlik önlemleri uygulayın.

## Görüntü oluşturma nedir?

Görüntü oluşturma modelleri, bir metin isteminden görüntüler yaratır. `gpt-image` gibi modern modeller, transformer + diffusion tekniklerine dayanır: model eğitimi sırasında metin ve görüntü arasındaki ilişkiyi öğrenir, ardından bir istem verildiğinde, açıklamaya uyan görüntüyü oluşturmak için rastgele gürültüyü aşamalı olarak "gürültüden arındırır".

İki bilinen görüntü modeli ailesi şunlardır:

- **`gpt-image` (OpenAI)** - şu anki nesil, bu derste kullanılan. Metinden görüntü üretimi ve görüntü düzenleme (maske ile boya) destekler.
- **Midjourney** - kendi hizmeti ve Discord tabanlı iş akışı olan popüler üçüncü taraf model.

> Eski OpenAI görüntü modelleri - **DALL·E 2** ve **DALL·E 3** - eski sürüm. DALL·E 3 yeni dağıtımlar için artık mevcut değil ve `create_variation` gibi özellikler sadece DALL·E 2’de vardı. Yeni uygulamalar için `gpt-image` modellerini kullanın.

### Hangi `gpt-image` modeli kullanılmalı?

**Yaşam döngüsü incelemesi, 11 Aralık 2026:** Python ve TypeScript örnekleri artık şunu kullanıyor: **`gpt-image-2.5-flare`**, aşağıda açıklanan oluşturma ve düzenleme istek biçimleriyle. Flare, hızlı ve günlük kullanıma uygun görsel seçeneğidir; daha pahalı olan maksimum ayar yerine orta kaliteyi kullanıyoruz. Bu geçiş, doğrudan OpenAI `gpt-image-2` kapatılmasını ortadan kaldırır, ancak **11 Haziran 2027'ye kadar kullanımdan kaldırılmayacağını garanti etmez**. Azure ve doğrudan OpenAI'ın farklı takvimleri vardır.

| Model | Notlar |
| --- | --- |
| **`gpt-image-2.5-flare`** | Yeni örnek seçimi. Azure'ın genel takvimi şu sürümü listeliyor `2026-09-09`, GA, kullanımdan kaldırılma tarihi 9 Eylül 2027; Images API başvurusu şu snapshot'ı listeliyor `2026-09-08`. Bu tarihleri birbirinin yerine kullanmak yerine dağıtımın tam sürümünü ve SKU'sunu kontrol edin. Doğrudan OpenAI şu snapshot'ı kullanıyor `gpt-image-2.5-flare-2026-09-08`; kontrol edilen takvimde duyurulmuş bir kapatma yok; bu, altı aylık bir garanti değildir. |
| `gpt-image-2` | Önceki örnek seçimi. Azure sürümü `2026-04-21` 21 Ekim 2027'de kullanımdan kaldırılıyor. Doğrudan OpenAI bu sürümü kullanım dışı bıraktı ve 10 Şubat 2027'de kapatıyor. |
| `gpt-image-2.5-sunburst` | Takvimde yer alan başka bir Azure GA seçeneği. Bu alıştırma için gerekli değil; geçiş yapmadan önce maliyetini ve kalitesini değerlendirin. |
| `gpt-image-1.5` | Azure'daki kullanımdan kaldırılma tarihi olan 16 Haziran 2027, son tarihten sonra yalnızca beş gün bırakıyor; bu, kullanım dışı bırakılmayacağına dair bir garanti değil. Doğrudan OpenAI bunu 1 Aralık 2026'da kapattı. |
| `gpt-image-1-mini` | Azure bunu 7 Nisan 2027'de kullanımdan kaldırıyor; doğrudan OpenAI 1 Aralık 2026'da kapattı. Bu zaman aralığı için uygun bir alternatif değil. |
| `gpt-image-1` | Azure önizleme teklifi 28 Ekim 2026'da kullanımdan kaldırıldı. Dağıtıma almayın. |

Azure belgelerinde Flare, v1 [oluşturma uç noktasında](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) ve [düzenleme uç noktasında](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Her ikisi de kabul eder `1024x1024`, `quality="medium"` ve `output_format="png"` ve base64 görüntü verisi döndürür. Eski `response_format` parametresini göndermeyin. [OpenAI model kartı](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) doğrudan OpenAI snapshot'ı için oluşturma, düzenleme ve iç boyama desteğini doğrular.

Sağlama işleminden önce [sağlayıcının yaşam döngüsü incelemesini tamamlayın](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), yeni müşterilere yönelik kullanımdan kaldırma tarihleri, bölgesel kullanılabilirlik ve maliyet dâhil. API biçimleri canlı bir görüntü dağıtımıyla değil, belgeler ve çevrimdışı testlerle karşılaştırılarak kontrol edildi.

**Canlı laboratuvar bu inceleme dönemi boyunca engellenmiş durumda.** Herhangi bir Flare girdisi
kontrol edilen test kaynağının bölgesel kataloğunda bulunmadı ve hiçbir görüntü modeli
dağıtılmadı. OpenAI'ın görüntü politikasında doğrudan belirtilen emeklilik bildirimi süresi altı ay değil, en az üç aydır.
Aşağıdaki talimatlar, ayrı olarak onaylanmış bir dağıtım için oluşturma ve
düzenleme alıştırmasını korur; ne sahte PNG baytları
ne de Foundry Local metin oluşturma bu görüntü laboratuvarını doğrular.

> **Önemli:** `gpt-image` modelleri oluşturulan görüntüyü bir URL olarak değil, **base64** (`b64_json`) olarak döner. Kodunuz base64 dizisini byte’lara dönüştürüp kaydeder - indirilecek bir görüntü URL'si yoktur.

## Kurulum

Örnekleri **Microsoft Foundry’de Azure OpenAI** ( `aoai-*` örnekleri) veya **OpenAI platformu** ( `oai-*` örnekleri) üzerinde çalıştırabilirsiniz.

### 1. Model oluşturun ve dağıtın

Azure için bir `gpt-image-2.5-flare` dağıtımını yukarıdaki tam sürümü, bölgeyi ve yaşam döngüsünü kontrol ettikten sonra seçin. Şu [kaynak oluşturma kılavuzunu](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) uyumlu bir kaynağınız yoksa kullanın. Doğrudan OpenAI için erişiminiz olduğunu doğrulayın `gpt-image-2.5-flare-2026-09-08`. Görsel istekleri ücretlendirilir; doğrudan OpenAI betiği bir oluşturma isteği ve bir düzenleme isteği gönderir.

### 2. `.env` dosyanızı yapılandırın

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Bu değerleri **Dağıtımlar** sayfasında, kaynağınızın [Foundry portalında](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Görüntü dağıtımını ayrı tutun `AZURE_OPENAI_DEPLOYMENT`, diğer derslerin metin için kullandığı. Bağımsız Azure betikleri ve TypeScript uygulaması, yalnızca görüntü kullanan mevcut kurulumlar için eski değişkeni yedek olarak hâlâ kabul eder.

Doğrudan OpenAI için şunu ayarlayın `OPENAI_API_KEY`. Betik varsayılan olarak tarihli Flare anlık görüntüsünü kullanır; şunu ayarlayın `OPENAI_IMAGE_MODEL` yalnızca bilerek başka bir uyumlu, yaşam döngüsü incelemesinden geçmiş görüntü modelini seçerken.

### 3. Kitaplıkları yükleyin

Bir `requirements.txt` oluşturun:

```text
python-dotenv
openai
pillow
```

Sonra bir sanal ortam oluşturup etkinleştirin ve yükleyin:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Uygulamayı oluşturma

Aşağıdaki kod ile `app.py` oluşturun. Bir görüntü oluşturur ve PNG olarak kaydeder.

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

`python app.py` ile çalıştırın. `images/` altında bir PNG kaydedilecektir.

> `images.generate` her çağrıda aynı istem için farklı bir görüntü üretir - görüntü modelleri `temperature` parametresi almaz (bu metin üretimi kontrolüdür). Çeşitlilik için API’yi tekrar çağırın; çeşitliliği azaltmak için isteminizi daha spesifik yapın.

## Görüntüleri düzenleme

`gpt-image` modeller **düzenleyebilir** mevcut bir görüntüyü: görüntüyü, isteğe bağlı bir **maske** (değiştirilecek alanı işaretleyen), ve değişikliği açıklayan bir istem sağlayın. Üretimde olduğu gibi, düzenlemeler base64 olarak döndürülür. Maske, 4 MB’tan küçük bir PNG olmalı, giriş görüntüsüyle aynı boyutlara sahip olmalı ve değiştirilecek alan için saydam pikseller kullanmalıdır.

Dinlenme alanı görselini ve eşleşen maskeyi kullanmak için bu örneği ders dizininden çalıştırın `images/`. Üretim örneğindekiyle aynı istemciyi ve dağıtımı kullanır. Şunu kullanın `images.edit`, artık kullanımdan kaldırılmış DALL-E `images.create_variation` işlemini değil.

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/tr/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/tr/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/tr/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Metapromptlarla sınırlar belirleme

Görüntü oluşturmayı öğrendikten sonra, uygulamanızın güvensiz veya markaya uygun olmayan içerik üretmemesi için güvenlik önlemleri gerekir. Bir **metaprompt**, modelin çıktılarını sınırlamak için kullanıcı isteminden önce eklenen metindir.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# `prompt` parametresini client.images.generate(...) fonksiyonuna geçirin
```

Artık her görüntü metaprompt tarafından belirlenen sınırlar içinde oluşturuluyor. Bunu Microsoft Foundry’e gömülü içerik filtreleriyle derin savunma için birleştirin.

## Ödev - öğrencileri destekleyelim

Edu4All öğrencileri değerlendirmeleri için görüntülere ihtiyaç duyuyor. Farklı ve yaratıcı bağlamlarda yer alan **anıtların** (hangi anıtların olduğu size kalmış) görüntülerini oluşturan bir uygulama geliştirin - örneğin, günbatımında ünlü bir anıtın yanında çocuk izliyor.

Kendiniz deneyin, sonra referans çözümlerle karşılaştırın:

- **Python (Azure) çözümü:** Çalışmanızı şu dosyayla karşılaştırın [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) uygulaması:** Tam üretim örneğini şurada inceleyin [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) uygulaması:** Doğrudan OpenAI örneğini şurada görün [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) uygulaması:** Keşfedin [görüntü oluşturma projesini](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) not defterini:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) daha eski SDK yolunu korur. Flare istek sözleşmesinin ve çalışma zamanının hâlâ doğrulanması gerekir; bu geçiş için Python veya TypeScript v1 örneğini kullanın.

Yönlendirmeli uygulama için, not defterlerini [Python klasöründe](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` Azure için veya `oai-assignment.ipynb` OpenAI için.

## Harika iş! Öğrenmeye devam et

Bu dersi tamamladıktan sonra, **Üretken AI Öğrenme koleksiyonumuzu** [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kontrol ederek Üretken AI bilginizi artırmaya devam edin!

Öğrenmeye devam etmek için 10. derse geçin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->