# Değişiklik Günlüğü

Generative AI for Beginners müfredatındaki kayda değer tüm değişiklikler bu dosyada belgelenmiştir&#46;

Biçim, [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)temel alınmıştır&#46; Bu bir
sürüm numaralı yazılım paketi değil, bir öğrenme müfredatı olduğundan girdiler tarihe göre gruplandırılmıştır&#46;

## [2026-12-04] — 17&#46; Dersin aracı geliştirme içeriğinin yenilenmesi

### Değiştirildi

- 17&#46; Dersin temel çerçevesi olarak Microsoft Agent Framework kullanıldı; eski
  executor ve araştırma projesi eğitimlerinin yerini Foundry Models, yönetilen aracı
  yaşam döngüleri, araç izinleri, gözlemlenebilirlik ve bir eğitim girişimi iş akışı aldı&#46;
- Entra ID, tür güvenli araçlar
  ve kalıcı oturumlar kullanan sabitlenmiş Python 3&#46;11&#43; örnekleri ve eşdeğer bir &#46;NET örneği eklendi; ortak kurulum yönergeleri ve görsel alternatif metinleri güncellendi&#46;
- Oluşturulan çeviriler ve görsel meta verileri iş akışında yeniden oluşturulacak şekilde işaretlendi;
  çevrilmiş dosyalar değiştirilmeden bırakıldı&#46;

## [2026-11-03] — Kullanımdan kaldırılan Azure AI Inference SDK&#39;dan geçiş

### Değiştirildi

- Beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK&#39;sı
  [2026&#45;08&#45;26 tarihinde kullanımdan kaldırıldı](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  04, 06, 07, 08, 11 ve 21&#46; derslerdeki Microsoft Foundry Models örnekleri (`githubmodels-*` ve
  `js-githubmodels`) artık kararlı `openai` SDK&#39;sını Foundry `/openai/v1/` uç noktasında kullanıyor&#58;
  `client.responses.create()` için `gpt-5-mini`, ve `client.chat.completions.create()` için
  Llama `temperature` demoları ve 21&#46; dersteki Llama modelleri&#46; 11&#46; dersteki JS araç çağırma örneği artık
  Responses API `function_call` / `function_call_output` öğelerini kullanıyor&#46;
- `AZURE_INFERENCE_ENDPOINT` artık Foundry kaynak temel URL&#39;si
  (`https://<resource-name>.services.ai.azure.com`, sonek `/models` yok); örnekler ekliyor `/openai/v1/`.
- Kaldırıldı `azure-ai-inference` şuradan `requirements.txt`, `pyproject.toml`ve geliştirme kapsayıcısı
  ortamından, ayrıca `@azure-rest/ai-inference` / `@azure/core-auth` kök dizinden ve
  `js-githubmodels` `package.json` dosyalarından&#46; Python `openai` alt sınırı yükseltildi&#58; `>=1.66.0` (Responses API).

## [2026-07-16] — İçerik Doğrulaması &#43; 09&#46; Ders Görsel Varlıkları

### Değiştirildi

- **10&#46; Dersin (düşük kodlu yapay zekâ uygulamaları):** bölümünde kullanım dışı kalmış iki `docs.microsoft.com/powerapps/...` Dataverse
  bağlantısı güncel ve `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (çalıştığı doğrulanmış bağlantılarla değiştirildi&#46;).
- **17&#46; Dersin (yapay zekâ aracıları):** bölümündeki eski bir model örneği (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) ve Agent Framework örneğindeki yer tutucu dağıtım adı güncellendi&#46;
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Kök dizine `README.md`:** eksik olan `?WT.mc_id=academic-105485-koreyst` izleme kimliği eklendi&#58;
  *Microsoft for Startups* bağlantısına&#46;
- **09&#46; Dersin görsel varlıkları** şu modelle yeniden oluşturuldu&#58; `gpt-image` model: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`ve
  `images/startup.png` (düzenleme örneğinin önceki/ve sonraki görselleri gerçek bir
  `client.images.edit` çağrısıyla oluşturulmuş bir maske kullanılarak üretildi&#46;).

### Doğrulandı

- 01, 03, 05, 12, 14 ve 16&#46; derslerin README dosyaları denetlendi — tümü güncel (Microsoft Foundry adlandırması ve bağlantıları kullanıyor
  doğru); değişiklik gerekmiyor&#46;
- Depodaki 41 Markdown dosyasının tamamında doğrulama çalıştırıldı (çeviriler hariç) şunlar için&#58;
  kullanımdan kaldırılmış belge yolları, `/en-us/` Microsoft yerel ayarları, güncelliğini yitirmiş ürün/ve model adları, eksik izleme
  kimlikleri ve bozuk göreli bağlantılar/ile görseller&#46; Yalnızca tek bir *Microsoft for Startups* izleme kimliği eksiği
  düzeltilebilir bulundu; diğer tüm uyarıların yanlış pozitif olduğu doğrulandı&#58; (otomatik oluşturulan çeviri bağlantıları,
  yorum satırına alınmış yer tutucular ve üçüncü taraf `/en/` yapısal URL&#39;ler).

## [2026-07-15] — 09&#46; Ders (Görüntü Uygulamaları) GPT Image Modelleri için Yeniden Yazım

### Değiştirildi

- **09&#46; ders, &#34;Görüntü Oluşturma Uygulamaları Geliştirme&#34; baştan yazıldı"** güncel **`gpt-image`**
  model ailesi temel alınarak (varsayılan **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` da genel kullanıma sunuldu), eski içerik yerine
  DALL·E 2/ve 3 içeriği&#46; Temel düzeltmeler&#58;
  - `gpt-image` modeller görüntüyü şu biçimde döndürüyor&#58; **base64 (`b64_json`)**, URL değil&#46; Tüm örnekler, bir
    `base64.b64decode(...)` indirmek yerine `url` ile güncellendi&#46; `requests`.
  - Görüntü API&#39;si sürümü şu değere yükseltildi&#58; `2025-04-01-preview`.
  - Uydurma &#34;temperature&#34; bölümü kaldırıldı (görüntü modelleri `temperature`) kabul etmiyor ve
    yalnızca DALL·E&#45;2&#39;ye özgü görüntü **varyasyonları** içeriğinin yerine **görüntü düzenleme** (maskesi/ile görüntü içi doldurma) bölümü eklendi&#46;
  - Güncellendi `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, her iki
    ödev not defteri (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)ve &#46;NET `.dib` not defteri&#46;

### Kaldırıldı

- Kullanım dışı kalmış `python/aoai-app-variation.py` ve `python/oai-app-variation.py` örnekleri silindi
  (`images.create_variation` DALL·E&#45;2&#39;ye özgüdür ve tarafından desteklenmez `gpt-image`).
- Kaldırılan sıcaklık karşılaştırma bölümüyle ilişkili, kullanılmayan 4 görsel varlık silindi
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Gereksiz `requests` bağımlılığı dersin Python örneklerinden ve requirements dosyalarından kaldırıldı&#46;

### Doğrulandı

- Dağıtılmış bir `aoai-app.py` modele karşı uçtan uca çalıştırıldı ve base64 `gpt-image-1.5` kod çözme
  ve kaydetme akışının/bir PNG oluşturduğu doğrulandı&#46; Not defterlerinin geçerli JSON olduğu onaylandı&#46;

## [2026-07-14] — Varsayılan Model Güncellemesi &#43; Akıl Yürütme Modelleri Rehberi

### Değiştirildi

- **Varsayılan sohbet modeli `gpt-4o-mini` → `gpt-5-mini`** müfredatın çalıştırılabilir örnekleri genelinde,
  belgelerde ve yapılandırmada güncellendi&#46; Bu değişikliğin nedeni model yaşam döngüsü durumuydu&#58; Microsoft Foundry&#39;de,
  `gpt-4o-mini` (2026&#45;10&#45;01 tarihinde kullanımdan kaldırılıyor) ve tüm `gpt-4.1` ailesi (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, 2026&#45;10&#45;14 tarihinde kullanımdan kaldırılıyor) iken **Kullanımdan Kaldırılıyor**, ve **GPT&#45;5 ailesi
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) Genel Kullanıma Açık** (2027&#45;02&#45;06 tarihinde kullanımdan kaldırılıyor)&#46; Güncellenenler&#58;
  - `.env.copy`, `00-course-setup/03-providers.md` (önerilen dağıtım ve `az cognitiveservices`
    dağıtım komutları)ve 04, 06, 07 ve 15&#46; derslerin README dosyaları&#46;
  - 06&#46; dersteki Python örnekleri (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) ve 08&#46; dersin betikleri&#46;
  - TypeScript / 06, 07 ve 11&#46; derslerdeki JavaScript örnekleri ve `.dib` şu &#46;NET not defterleri&#58;
    06&#46; ve 07&#46; dersler&#46;
  - 04, 06, 07 ve 11&#46; derslerdeki ödev not defterlerinin (kod hücreleri)ve `shared/python/api_utils.py`
    dokümantasyon dizgesi örnekleri&#46;
- **Akıl yürütme modeli parametreleriyle ilgili yönergeler (yeni).** `gpt-5-mini` bir *akıl yürütme* modelidir&#58; şunları **desteklemez**
  ve bunun yerine `temperature`/`top_p`kullanır `max_completion_tokens` (sohbet tamamlama işlemlerini) /
  `max_output_tokens` (Responses API&#39;yi) kullanmak yerine `max_tokens`&#46; Buna göre&#58;
  - Şu kaldırıldı&#58; `temperature`/`top_p`/`max_tokens` artık varsayılan olarak kullanan örneklerden `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`ve 15&#46; dersin RAG README dosyasından).
  - Şu eklendi&#58; **"Akıl yürütme modelleri şunu kullanmaz&#58; `temperature`"** 06&#46; derse, şunu açıklayan bir not eklendi&#58;
    akıl yürütme modelleri şu yöntemlerle yönlendirilir&#58; **istem mühendisliği &#43; akıl yürütme denetimleri** yerine
    örnekleme ayarları kullanılır; ancak `temperature`/`top_p` akıl yürütme yapmayan modellerde geçerliliğini korur
    (GPT&#45;4&#46;x, Mistral, Llama, Phi, açık modeller).
- **`gpt-5-mini` ince ayar eğitiminde kullanılmıyor (18&#46; ders).** Yalnızca GPT&#45;5, şunu destekliyor&#58;
  pekiştirmeli ince ayar (RFT); 18&#46; dersteki denetimli ince ayar (SFT) eğitimi, şunları destekleyen
  `gpt-4.1-mini`ile devam ediyor&#58; SFT/DPO.
- **Sıcaklık demolarında bir Llama modeli kullanılıyor.** Akıl yürütme modellerinin `temperature` (hangi parametreleri
  reddettiğini)öğretmeye devam etmek için bir `Llama-3.3-70B-Instruct` model Foundry Models uç noktası üzerinden kullanılıyor&#46; Yeni bir
  `AZURE_INFERENCE_CHAT_MODEL` değişkeni eklendi `.env.copy`; 04&#46; dersin/06 `githubmodels` not defterleri ve
  örneği `06` `js-githubmodels` bu değişkeni okuyor (şuna geri dönerek&#58; `Llama-3.3-70B-Instruct`) ve kendi
  `temperature`/`top_p`/`max_tokens` demolarını koruyor&#46;
- **JS / ve &#46;NET örnekleri GPT&#45;5 için güncellendi.** Kaldırıldı `temperature`/`top_p`/`max_tokens` GPT&#45;5
  örneklerinden (`06` `recipe-app` TypeScript, `06` `.dib` &#46;NET örneklerinden — bu aynı zamanda `MaxOutputTokenCount`
  akıl yürütme çıktısının kesilmesini önlüyor)&#46; `06` `js-githubmodels` örneği artık Llama kullanıyor; böylece
  sıcaklık demosunu koruyor&#46; Şu `.dib` notunda, `Azure.AI.Inference` &#43; Llama modelinin
  göstermek için uygun yöntem olduğu belirtiliyor `Temperature` &#46;NET&#39;te&#46;
- Doğru oldukları yerlerde bırakıldı&#58; `gpt-4o-mini` / `gpt-5-mini` şurada&#58; `tiktoken` token kodlaması
  başvuruları, model kataloğu kullanılabilirlik listeleri ve 02&#46; dersin konuşma modelleri (`gpt-4o-transcribe`).
- 20&#46; dersin (Mistral) ve 21&#46; dersin (Meta) örnekleri şunu kullanmaya devam ediyor&#58; `temperature`/`max_tokens` çünkü hedefleri
  Mistral/bu parametreleri destekleyen Llama modelleri&#46;

## [2026-07-06] — İçerik Modernizasyonu Yenilemesi

Müfredatı 2026 için doğru tutmaya yönelik kapsamlı bir yenileme&#58; modern API&#39;ler, güncel ürün ve
model adları, güncellenmiş sağlayıcı yönergeleri ve yeni geliştirici deneyimi araçları&#46;

### Eklendi

- **Microsoft Agent Framework** bölümü, `17-ai-agents` tekli sohbet aracılarını,
  araçları,/Azure OpenAI işlev çağırmayı, (Microsoft Foundry) yapılandırmasını ve çok aracılı
  iş akışı düzenlemesini kapsıyor (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** çevrimdışı, / cihaz üzerinde çalışan bir sağlayıcı olarak (Ollama&#39;nın yanında) şu bölümde belgelendi&#58;
  `00-course-setup/03-providers.md` ve ders `19-slm`.
- **Sürekli tümleştirme iş akışları**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (bakımı yapılan modülde zorunlu kılındı `shared/`
    müfredatın geri kalanında bilgilendirme amaçlı), bilgilendirme amaçlı ESLint denetimi ve pytest işi eklendi&#46;
  - `.github/workflows/security.yml` — CodeQL analizi (Python + JavaScript/TypeScript) ve
    çekme isteklerinde bağımlılık incelemesi&#46;
- **Test paketi** şu dizinde&#58; `tests/` — Ortak yardımcı program modülünü kapsayan 41 pytest testi&#46;
- **Azure OpenAI → Responses API geçiş becerisi** şu dizinde&#58;
  `.github/skills/azure-openai-to-responses/` API geçişine rehberlik etmek için kullanıldı&#46;

### Değiştirildi

- **Chat Completions API → Responses API** tüm Python ve TypeScript sohbet örneklerinde
  (`client.responses.create(...)` → `response.output_text`), 04, 06, 07, 11&#46; dersler dahil,
  15&#46; ve 18&#46; derslerin yanı sıra bunların README dosyalarında&#46;
- **GitHub Models → Microsoft Foundry Models** düzyazı, bağlantılar ve örnekler genelinde. GitHub Models
  Temmuz 2026'nın sonunda kullanımdan kaldırılıyor; örnekler artık Microsoft Foundry model kataloğunu gösteriyor ve kullanımı için
  gerekli `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` ortam değişkenlerini.
- **`.env.copy`, `AGENTS.md`, sağlayıcı belgeleri de** Azure OpenAI'nin artık Microsoft Foundry'nin bir parçası olduğunu yansıtacak şekilde güncellendi ve varsayılan API sürümü
  olarak yükseltildi `2024-10-21`.
- **TypeScript örnekleri** (06, 07, 08 ve 11. derslerdeki) kullanımdan kaldırılan beta SDK'dan `@azure/openai`
  şu `openai` paketine geçirildi (sohbet uygulamaları Responses API'yi, arama uygulaması ise
  ekleme istemcisini kullanıyor).
- **..NET not defterleri** (`dotnet/*.dib`) standartlaştırıldı `Azure.AI.OpenAI` **2.1.0**: 06 ve 07. dersler
  şu `ChatClient` API'sini, 08. ders ise `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)kullanıyor;
  09. ders `ImageClient` (`GenerateImage`) şunu `gpt-image-1`kullanıyor ve eski
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` sürümün yerine geçiyor `1.0.0-beta.9`.
- **Ürün adlarının güncellenmesi**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (14, 16 ve 17. derslerde) ve "Bing" → **Microsoft Copilot** (12. dersde)bu adların
  güncel ürünleri ifade ettiği yerlerde.
- **DevContainer** (`.devcontainer/`) artık Pylance, Black, Ruff, ESLint, Prettier ve Copilot uzantılarını içeriyor
  uzantılarını, kaydetme sırasında biçimlendirmeyi etkinleştiriyor ve `ruff`, `black`, `mypy`, ayrıca `pytest` CI
  denetimlerinin yerel ortamda yeniden yürütülebilmesini sağlıyor.
- **Görsel oluşturma** (09. ders) öneriyor `gpt-image-1` Azure için (Azure kataloğundan kaldırıldı
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** tamamlanan çalışmaları yansıtacak şekilde güncellendi (API geçişi, CI,
  DevContainer, testler) ve güncel bilgiler (çeviriler otomatik olarak şu araçla üretiliyor:
  Azure Co-op Translator; Assistants API'nin yerini Responses API aldı).

### Düzeltildi

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` artık
  yalnızca boşluklardan oluşan girdi için "çok kısa" hatası vermek yerine boş bir dize döndürüyor (şu durumla tutarlı:
  `None` durum). Yeni test paketiyle bulundu ve kapsam altına alındı.
- **09. dersin görsel örnekleri** — gerçek hatalar düzeltildi: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  ve şu öğeyi gölgeleyen bir değişken: `openai` modül.
- **15. dersin RAG not defteri** — istemci kurulumu onarıldı, kaldırılan `DataFrame.append`
  yerine `pd.concat`kullanıldı ve eski SDK kullanımı modernleştirildi.
- Kullanımdan kaldırılmış / artık kullanılmayan model adları (`gpt-3.5-turbo`, `gpt-35-turbo`) şunlarla değiştirildi: `gpt-4o-mini`
  etkin örneklerde; 18. dersteki geçmişe ait ince ayar çıktıları korundu ve açıklandı
  yeniden yazılmak yerine.

### Kullanımdan kaldırılmış / Notlar

- **Microsoft Foundry Models örnekleri** şu `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK'sını kullanan (`client.complete()`) — `githubmodels-*` ve `js-githubmodels` örnekleri ile 19., 20.
  ve 21. dersler, Responses API'yi **desteklemeyen Model Inference API'sini kullanmaya devam ediyor. Bunlar** Responses API'yi desteklemez. Bu örnekler
  bilerek bu SDK'da bırakıldı.
- `AzureOpenAI()` hâlâ uygun olduğu yerlerde bilerek korunuyor (eklemeler ve görsel oluşturma),
  çünkü bu iş akışları Responses API geçişinin kapsamında değil.
- `text-embedding-ada-002` önceden hesaplanmış bir gömme dizininin bunlara bağlı olduğu yerlerde korunuyor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->