# Bir LLM Sağlayıcısı Seçme ve Yapılandırma 🔑

Atamalar **da** bir veya daha fazla Büyük Dil Modeliyle çalışacak şekilde ayarlanabilir (LLM) OpenAI, Azure veya Hugging Face gibi desteklenen bir hizmet sağlayıcı üzerinden dağıtımlar. Bunlar, doğru kimlik bilgileriyle programatik olarak erişebileceğimiz bir _barındırılan uç nokta_ (API) sağlar (API anahtarı veya belirteç). Bu kursta şu sağlayıcıları ele alıyoruz:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) çekirdek GPT serisi de dahil olmak üzere çeşitli modellerle.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) kurumsal kullanıma hazır OpenAI modelleri için
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) uç noktanın desteklediği şekilde Microsoft Entra ID veya kaynak API anahtarı kimlik doğrulamasıyla OpenAI, Meta, Mistral, Cohere, Microsoft ve diğerlerinin modelleri için
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) açık kaynaklı modeller ve çıkarım sunucusu için
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) veya [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ilk indirmelerden sonra cihaz üzerinde çıkarım için; ayrı model/çalışma zamanı desteği denetimleriyle

**Bu alıştırmalar için kendi hesaplarınızı kullanmanız gerekir**. Atamalar isteğe bağlıdır; ilgi alanlarınıza göre sağlayıcılardan birini, hepsini veya hiçbirini ayarlayabilirsiniz. Kaydolma hakkında bazı yönergeler:

| Kayıt | Ücret | API Anahtarı | Oyun Alanı | Yorumlar |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Fiyatlandırma](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Proje tabanlı](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Kodsuz, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Birden Fazla Model Mevcut |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Fiyatlandırma](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK Hızlı Başlangıç](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio Hızlı Başlangıç](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Erişim İçin Önceden Başvurulmalı](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Fiyatlandırma](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Proje kurulumu](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Oyun Alanı](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure aboneliği gerekir; model ücretlerini/ve araç ücretlerini, deneme uygunluğunu ve kotaları kontrol edin |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Fiyatlandırma](https://huggingface.co/pricing) | [Erişim Belirteçleri](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat'te sınırlı sayıda model vardır](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Cihazınızda çalışır; donanım/ve depolama alanı gerekir | Gerekmez | [Yerel CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Önizleme; indirmelerden sonra çevrimdışı çıkarım, bulut API'siyle eşdeğer değil |
| | | | | |

Bu depoyu farklı sağlayıcılarla kullanmak üzere _yapılandırmak_ için aşağıdaki yönergeleri izleyin. Belirli bir sağlayıcı gerektiren atamaların dosya adlarında şu etiketlerden biri bulunur:

- `aoai` - Azure OpenAI uç noktası ve anahtarı gerekir
- `oai` - OpenAI uç noktası ve anahtarı gerekir
- `hf` - Hugging Face belirteci gerekir
- `githubmodels` - eski dosya adı öneki; bu örneklerde Microsoft Foundry Models kullanılır. Çoğu anahtar gerektirir; bağımsız Lesson 06 Python tarif betiği Entra ID'yi de destekler.

Bir, hiçbir veya tüm sağlayıcıları yapılandırabilirsiniz. İlgili atamalar, kimlik bilgileri eksik olduğunda hata verir.

## Model yaşam döngüsünü gözden geçirme

Dağıtımdan önce, seçtiğiniz modelin ihtiyaç duyduğunuz süre boyunca kullanılabilir kalacağını kontrol edin. **Kullanımdan kaldırma** mevcut dağıtımlar çalışmayı sürdürse bile yeni öğrencilerin model dağıtmasını engelleyebilir; **emekliye ayırma** çıkarımı durdurur. Bu inceleme şu tarihte kontrol edilmiştir: **11 Aralık 2026** ve öğrenme dönemi şu tarihte sona eriyor: **11 Haziran 2027**.

Aşağıdaki seçimler, sağlayıcıların yeni duyurular yapmayacağına dair bir vaat değil, yayımlanmış güncel bilgilere dayanır. Azure ve doğrudan OpenAI'nin takvimleri farklıdır. Yalnızca model adına güvenmek yerine, tam model **sürümünü**, barındırma hizmetini, bölgeyi ve dağıtım türünü (Azure'ın modelinizi sunma ve ücretlendirme biçimini)kontrol edin.

| Örnek yolu | Seçim veya mevcut sınırlama | İnceleme sonucu |
| --- | --- | --- |
| Azure/Foundry metin, Responses API | `gpt-6-luna`, sürüm `2026-09-22` | **Standart politika yaşam döngüsü aralığı destekleniyor; sınırlı canlı metin denetimleri başarılı oldu.** Doğrulanmış GA başlangıcı **22 Eylül 2026** ve Azure'ın on iki aylık politikası, **politikaya dayalı 22 Eylül 2027 kullanım dışı bırakma sınırı**. Sağlanan takvim ve Models API'de ayrıca belirtilen emekliye ayırma tarihi **11 Mart 2028**, olarak doğrulanmıştır. Her iki tarih de inceleme bitiş tarihinden sonradır; yaşam döngüsü tarihleri tüm laboratuvarı doğrulamaz. Aşağıdaki duman testi kapsamına bakın. |
| Sıcaklık alıştırmaları, 04. ders/06 | `gpt-6-luna` Chat Completions üzerinden | Ayarı belirleyin `reasoning_effort="none"` ve kullanın `max_completion_tokens`. Örnekleme denetimleri alıştırmanın bir parçası olmaya devam eder; bu, tüm akıl yürütme modelleri için geçerli genel bir kural değildir. |
| Doğrudan OpenAI metni, Responses API | `gpt-6-luna` | Kontrol edilen takvimde duyurulmuş bir kapatma olmadan etkin; tek başına bu durum **altı ay boyunca kullanım dışı bırakılmayacağını belgelemez**. Doğrudan OpenAI `gpt-5-mini` şu tarihte kapatılır: **11 Aralık 2026**, Azure'ın takviminden farklı olarak. |
| 20. ders de dahil olmak üzere Azure gömmeleri | `text-embedding-3-small`, sürüm `1` | Şu anda GA; planlanan emekliye ayırma tarihi **9 Şubat 2028** uygun olduğu dönemde dağıtım yapan abonelikler için çıkarım süresini destekler. **Öğrenme dönemi boyunca yeni aboneliklere sunulacağı doğrulanmamıştır.** Emekliye ayırma tarihinin uzatılması, yeni müşterilerin erişim süresini uzatmaz. Belgeler ve sorgular için tek bir dağıtım ve eşleşen boyutlar kullanın; modeli değiştirirken depolanmış tüm vektörleri ve dizini yeniden oluşturun. |
| Görsel oluşturma, 09. ders | Python/TypeScript: `gpt-image-2.5-flare` v1 Images API üzerinden | **Katı yaşam döngüsü aralığı için engellendi; yalnızca çevrimdışı geçiş mümkün.** Azure takviminde sürüm `2026-09-09` ve emekliye ayırma tarihi **9 Eylül 2027**, olarak listelenirken API başvurusunda anlık görüntü `2026-09-08`listelenir; bunlar birbirinin yerine kullanılamaz. Kontrol edilen kaynağın bölgesel kataloğunda Flare girdisi bulunamadı. Doğrudan OpenAI, anlık görüntüyü `gpt-image-2.5-flare-2026-09-08` duyurulmuş bir kapatma tarihi olmadan listeliyor; ancak görsel modeller için asgari emekliye ayırma bildirimi yalnızca üç aydır. .NET SDK yolu henüz doğrulanmamıştır. |
| SFT eğitimi, 18. ders | Mevcut `gpt-4.1-mini` alıştırma | **Engellendi.** Doğrudan OpenAI'nin self servis ince ayar hizmeti şu tarihte kapanıyor: **15 Aralık 2026**. Azure, eğitim için emekliye ayırma tarihinin en erken **14 Nisan 2027** (mevcut müşteriler) ve ince ayarlı dağıtımlar için emekliye ayırma tarihinin **14 Ekim 2027**; olacağını listeliyor; bunlar farklı güvencelerdir. Yalnızca çıkarım yapan bir model, SFT'nin yerine geçmez. |
| Mistral metin oluşturma, 20. ders | Mevcut Mistral Small/Large alıştırmaları | **Engellendi.** `mistral-small-2503` kullanımdan kaldırılmıştır ve şu tarihte emekliye ayrılır: **15 Şubat 2027**. `Mistral-Large-3` önizleme aşamasındadır ve yayımlanmış bir emekliye ayırma tarihi yoktur. Önerilen Small alternatifi yönetilen işlem kullanır ve doğrulanmış, doğrudan yerine kullanılabilir bir alternatif değildir. |
| Meta barındırılan çıkarımı, 21. ders | Mevcut Llama 3.3/4 teklifi | **Engellendi.** Bu barındırılan teklifler şu tarihte emekliye ayrılır: **3 Şubat 2027**. Meta'yı başka bir yayıncıyla değiştirmek dersin amacını değiştirir. |
| Diğer barındırılan katalog örnekleri | Phi-4 ailesi; Cohere v3 gömmeleri | **Bu dönem için alternatif değiller.** Barındırılan Phi-4 teklifleri şu tarihte emekliye ayrılır: **17 Ocak 2027**; Cohere v3 gömme teklifleri şu tarihte emekliye ayrılır: **15 Şubat 2027**. Bu tarihler yerel olarak indirilen ağırlıklar için geçerli değildir. |
| İndirilen modeller/belirteç oluşturucular, 19. ders ve 20. dersin yerel bölümleri/21 | Yerel ağırlıklar ve belirteç oluşturucu dosyaları | Barındırılan bir teklifin emekliye ayrılması bu indirmeleri **emekliye** ayırmaz. Lisansı, donanımı ve yerel çalışma zamanını ayrıca doğrulayın; indirmelerin kullanılabilirliğini sürdürdüğü burada onaylanmamıştır. |
| Foundry Local, 19. ders tanılama | CLI `0.14.0`, önbelleğe alınmış `Phi-4-mini-instruct-generic-cpu:5` | CLI ve OpenAI SDK metin istekleri boş olmayan yanıtlar döndürdü. **Altı aylık destek onayı hâlâ engellendi:** CLI/REST API'si önizleme aşamasındadır ve belgeleri, önceden bildirimde bulunmadan geriye dönük uyumsuz değişikliklere izin verir. Bu, bugünkü metin yolunun kanıtıdır; yaşam döngüsü vaadi ya da dersin tamamının doğrulanması değildir. |

Karşılaştırma için Azure `gpt-5-mini` sürümü `2025-08-07` şu anda GA durumundadır ve
planlanmış çıkarım emekliye ayırma tarihi **13 Temmuz 2027**. olan tarih inceleme bitiş tarihinden sonradır,
ancak yeni müşteri kullanımının ne zaman kullanımdan kaldırılmaya başlanacağını belirlemez. Doğrudan OpenAI,
kullanımdan kaldırılacağını duyurdu: `gpt-5-mini` / `gpt-5-mini-2025-08-07` tarihinde **11 Haziran 2026**
ve kapatılma tarihini şu şekilde listeliyor: **11 Aralık 2026**. Birinin takvimi diğerinin yerine kullanılamaz
OpenAI'nin etkin genel amaçlı modelleri en az altı ay
emekliye ayırma bildirimi alır; güvenlik ve uyumluluk istisnaları buna dahildir/bu, kullanım dışı bırakmanın duyurulmayacağına dair bir vaat değildir
.

İlk salt okunur denetimde model dağıtımı bulunmadı. Ayrı onayın ardından,
**sınırlı canlı denetimlerde geçici dağıtımlar kullanılarak 7 metin ve 4 gömme isteği başarılı oldu** geçici
Azure `gpt-6-luna` ve `text-embedding-3-small` dağıtımları kullanıldı. Bir **duman testi** şunlardan biridir:
seçilmiş davranışların küçük ve zamanla sınırlı bir testi; dersin tamamının çalıştırılması değildir. Her iki
geçici dağıtım da testten sonra silindi.

Bu denetimler, anahtarsız Lesson 06 tarifini, seçili Lesson 04
yardımcılarını, Lesson 08 gömme karşılaştırmasını ve küçük sohbet/işlev API'si yoklamalarını kapsadı.
Bunlar **doğrulamaz** bir örneğin tüm yollarını, not defterlerinin tamamını, TypeScript
örneklerini veya kursun tamamını. Not defteri yardımcılarının denetimlerinde test çalıştırıcısının sağladığı bir Entra ID istemcisi kullanıldı
anahtar tabanlı kurulum hücreleri değil. Anahtar tabanlı kurulumlar, API anahtarlarının devre dışı bırakıldığı kaynaklarla ayrıca
uyarlanmadıkça uyumlu değildir. Paylaşım yaparken gerçek hesap, kaynak ve uç nokta bilgilerini gizli tutun
.
Sonuçlar.

Birlikte kullanın: [Foundry emekliye ayırma takvimi](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [yaşam döngüsü politikası](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)ve [doğrudan OpenAI kullanımdan kaldırma duyuruları](https://developers.openai.com/api/docs/deprecations) . Azure'ın standart politikası, yayıncıya özgü istisnalar dışında, kullanımdan kaldırmayı 12 ayda ve emekliye ayırmayı 18 ayda başlatır. Bir model sürüm dizgesinden kesin bir kullanımdan kaldırma tarihi hesaplamayın veya uzatılmış emekliye ayırma tarihinin yeni müşterilerin erişim süresini uzattığını varsaymayın.

Azure Luna için [resmî GA başlangıç duyurusu](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) şu tarihi doğrular: **22 Eylül 2026** Sürüm dizgesinden bağımsız olarak. Politikadaki on iki ayı eklemek, şu tarihi verir: **22 Eylül 2027**. Bu, modele özgü olarak ayrıca yayımlanmış bir kullanımdan kaldırma tarihi değil, politikaya dayalı bir sınırdır. Planlanmış emekliye ayırma tarihi olan **11 Mart 2028** tarihini yeniden hesaplamak yerine ayrı tutun. Standart politika taahhütleri bu inceleme için yeterli planlama kanıtıdır; bölgesel kapasite sınırlamalarını veya güvenlik kaynaklı olağanüstü emekliye ayırmaları ortadan kaldırmaz.

Azure, mevcut müşteriyi **abonelik ve tam model sürümü** düzeyinde tanımlar: söz konusu abonelik, sürümü daha önce dağıtmış olmalıdır. Aynı kiracıdaki yeni bir abonelik erişimi devralmaz. Bu, gömmeler açısından önemlidir: şu anda uygun olan sürümün dağıtılması, planlanan emekliye ayırma tarihine kadar kullanımı sürdürmeyi destekler; ancak yeni bir öğrencinin aboneliğinin bu sürümü ilk kez ne zaman dağıtabileceğini göstermez.

• **Dağıtımınızı kontrol edin**: Şunları inceleyin: `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` ve her SKU'yu `deprecationDate` içinde [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). [Yaşam döngüsü politikasının API eşlemesi](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) açıkça şunları tanımlar: `GenerallyAvailable` GA olarak, `Deprecating` kullanımdan kaldırılmış ancak mevcut müşterilere hizmet vermeyi sürdüren olarak ve `Deprecated` emekliye ayrılmış olarak. Durum ve tarihleri birlikte değerlendirin: `deprecation.inference` çıkarımın emekliye ayrılma sınırıdır; yeni müşteriler için kullanımdan kaldırma başlangıcı değildir. Güncel takvimle karşılaştırın ve yayımlanmış tarihleri, politikaya dayalı sınırları ve çözümlenmemiş tarihleri birbirinden ayırın.
• **İsteği kontrol edin**: Şunları doğrulayın: [Responses desteği](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [akıl yürütme ve örnekleme parametreleri](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)ve [GPT-6 geçiş yönergeleri](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). Kısa ve belirteç sınırı konmuş örneklerimizde, küçük bütçenin görünür metin üretebilmesi için akıl yürütme devre dışı bırakılır. Yerine `max_tokens` şunu koymayın: `max_output_tokens`.
• **Küçük bir örnek deneyin**: Dersin tamamını çalıştırmadan önce kendi dağıtımınızda temsili istemleri, işlev çağrılarını, gömmeleri ve görsel çıktılarını kontrol edin. Yerel sözdizimi veya sahte istek testleri, hizmet kullanılabilirliğini, yanıt kalitesini ya da maliyeti kanıtlayamaz. Şu kaynak: [GPT-6 Luna model kartı](https://developers.openai.com/api/docs/models/gpt-6-luna) bunu maliyet açısından verimli bir seçenek olarak tanımlar; sağlayıcınızın gerçek fiyatlarını ve kotalarını kontrol edin.
• **Yapılandırma bilgilerini gizli tutun**: Gerçek anahtarları ve uç noktaları yalnızca yok sayılan dosyanıza koyun `.env`. Kaynak kodunda, ekran görüntülerinde ve not defteri çıktılarında yer tutucular paylaşın. Her kurs çalıştırmasından önce yaşam döngüsü tarihlerini yeniden kontrol edin ve sağlayıcı duyurularını izleyin.

## Oluştur `.env` dosyası

Yukarıdaki yönergeleri zaten okuduğunuzu, ilgili sağlayıcıya kaydolduğunuzu ve gerekli kimlik doğrulama kimlik bilgilerini edindiğinizi varsayıyoruz (API_KEY veya belirteci). Azure OpenAI için, sohbet tamamlamada kullanılmak üzere en az bir GPT modelinin dağıtıldığı geçerli bir Azure OpenAI Service dağıtımınız olduğunu da varsayıyoruz (uç noktası) ile.

Bir sonraki adım, aşağıdaki gibi **yerel ortam değişkenlerinizi** yapılandırmaktır:

1. Kök klasörde, içeriği aşağıdakine benzeyen bir `.env.copy` dosyası arayın:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Bu dosyayı `.env` aşağıdaki komutu kullanarak kopyalayın. Bu dosya _gitignore kapsamındadır_, ve sırlarınızı güvende tutar.

   ```bash
   cp .env.copy .env
   ```

3. Değerleri doldurun (sağ taraftaki yer tutucuları değiştirerek `=`) bir sonraki bölümde açıklandığı şekilde.

4. (Seçenek) GitHub Codespaces kullanıyorsanız, ortam değişkenlerini bu depoyla ilişkili _Codespaces secrets_ olarak kaydetme seçeneğiniz vardır. Bu durumda yerel bir .env dosyası ayarlamanız gerekmez. **Ancak bu seçeneğin yalnızca GitHub Codespaces kullanıyorsanız işe yaradığını unutmayın.** Bunun yerine Docker Desktop kullanıyorsanız .env dosyasını yine de ayarlamanız gerekir.

## Doldurun `.env` dosyasını

Değişken adlarının neyi temsil ettiğini anlamak için hızlıca göz atalım:

| Değişken  | Açıklama  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Bu, profilinizde ayarladığınız kullanıcı erişim belirtecidir |
| OPENAI_API_KEY | Bu, Azure dışı OpenAI uç noktaları için hizmeti kullanma yetkilendirme anahtarıdır |
| OPENAI_IMAGE_MODEL | Doğrudan OpenAI betiği için isteğe bağlı görüntü anlık görüntüsü geçersiz kılmasıdır; yaşam döngüsünü Azure'dan ayrı olarak gözden geçirin |
| AZURE_OPENAI_API_KEY | Bu, söz konusu hizmeti kullanma yetkilendirme anahtarıdır |
| AZURE_OPENAI_ENDPOINT | Bu, bir Azure OpenAI kaynağı için dağıtılmış uç noktadır |
| AZURE_OPENAI_DEPLOYMENT | Bu, _metin oluşturma_ model dağıtım uç noktasıdır |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Bu, _metin gömme_ model dağıtım uç noktasıdır |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Bu, 09. derste kullanılan ayrı _görüntü oluşturma_ dağıtım adıdır |
| AZURE_INFERENCE_ENDPOINT | Bu, Microsoft Foundry kaynağınızın temel uç noktasıdır (ör. `https://<resource-name>.services.ai.azure.com`), Microsoft Foundry Models için kullanılır. Örnekler buna `/openai/v1/` ekler |
| AZURE_INFERENCE_CREDENTIAL | Yalnızca izin verilen anahtar tabanlı Microsoft Foundry örnekleri için kaynak API anahtarı |
| AZURE_INFERENCE_AUTH | Yalnızca bağımsız 06. Ders Python örneği bu isteğe bağlı anahtarı okur: `key` (varsayılan) veya `entra`. Diğer not defterlerini veya uygulamaları değiştirmez. |
| AZURE_INFERENCE_CHAT_MODEL | Sıcaklık alıştırmaları ve `gpt-6-luna` akıl yürütme devre dışı olarak |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | 20. ders yerleştirmeleri için dağıtım adı; belgeler ve sorgular için aynı modeli kullanın |
| | |

Not: Azure OpenAI dağıtım değişkenleri metin, yerleştirme ve görüntü modellerini birbirinden ayrı tutar. Bunları ayarlarken her atamanın model ve yaşam döngüsü yönergelerine uyun; metin dağıtımı görüntü oluşturamaz.

## Azure OpenAI'ı yapılandırma: Portal üzerinden

> **Not:** Azure OpenAI Service artık [Microsoft Foundry'nin](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)bir parçasıdır. Kaynaklar ve dağıtımlar Azure Portal'da görünmeye devam eder, ancak günlük model yönetimi ((dağıtımlar, oyun alanı, izleme)) artık eski bağımsız "Azure OpenAI Studio" yerine Foundry portalında yapılır.

Azure OpenAI uç noktası ve anahtar değerlerini [Azure Portal'da](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) bulabilirsiniz; bu yüzden oradan başlayalım.

1. Şuraya gidin: [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Tıklayın: **Keys and Endpoint** kenar çubuğundaki (soldaki menüdeki).
1. öğesine tıklayın **Show Keys** — aşağıdakileri görmeniz gerekir: KEY 1, KEY 2 ve Endpoint.
1. Şu değer için KEY 1'i kullanın: AZURE_OPENAI_API_KEY
1. Şu değer için Endpoint'i kullanın: AZURE_OPENAI_ENDPOINT

Sonraki olarak, dağıttığımız belirli modeller için uç noktaları bulmamız gerekiyor.

1. Tıklayın: **Model deployments** kenar çubuğundaki (sol menüdeki) Azure OpenAI kaynağı için seçeneğine.
1. Açılan sayfada şuna tıklayın: **Go to Microsoft Foundry portal** (veya **Manage Deployments**, kaynak türünüze bağlı olarak)

Bu işlem sizi, aşağıda açıklanan diğer değerleri bulacağımız Microsoft Foundry portalına götürür.

## Azure OpenAI'ı yapılandırma: Microsoft Foundry portalı üzerinden

1. Şuraya gidin: [Microsoft Foundry portalı](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **kaynağınızdan** yukarıda açıklandığı şekilde.
1. Tıklayın: **Deployments** sekmesi (soldaki kenar çubuğunda) şu anda dağıtılmış modelleri görüntülemek için.
1. İstediğiniz model dağıtılmamışsa, **Deploy model** seçeneğini kullanarak [model kataloğundan](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. dağıtın. Bir _metin oluşturma_ modeline ihtiyacınız olacak; şunu kullanın: **gpt-6-luna**, sürümünü **2026-09-22**, yukarıdaki yaşam döngüsü kontrollerini tamamladıktan sonra.
1. Bir _metin gömme_ modeline ihtiyacınız olacak; şunu öneriyoruz: **text-embedding-3-small**

Şimdi ortam değişkenlerini kullanılan _dağıtım adını_ yansıtacak şekilde güncelleyin. Açıkça değiştirmediğiniz sürece bu ad genellikle model adıyla aynı olur. Örneğin şöyle bir değeriniz olabilir:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**.env dosyasını bitirdiğinizde kaydetmeyi unutmayın**. Artık dosyadan çıkabilir ve not defterini çalıştırma yönergelerine dönebilirsiniz.

## OpenAI'ı yapılandırma: Profil üzerinden

OpenAI API anahtarınızı [OpenAI hesabınızda](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)bulabilirsiniz. Hesabınız yoksa kaydolup bir API anahtarı oluşturabilirsiniz. Anahtarı aldıktan sonra bunu şu dosyadaki `OPENAI_API_KEY` değişkenini `.env` doldurmak için kullanabilirsiniz.

## Hugging Face'i yapılandırma: Profil üzerinden

Hugging Face belirtecinizi profilinizdeki [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)bölümünde bulabilirsiniz. Bunları herkese açık şekilde paylaşmayın. Bunun yerine bu projede kullanmak üzere yeni bir belirteç oluşturun ve bunu `.env` dosyasında `HUGGING_FACE_API_KEY` değişkeninin altına kopyalayın. _Not:_ Teknik olarak bu bir API anahtarı değildir, ancak kimlik doğrulama için kullanılır; tutarlılık adına bu adlandırma kuralını koruyoruz.

## Microsoft Foundry Models'ı yapılandırma: Portal üzerinden

> **Not:** Microsoft Foundry Models, birden çok sağlayıcılı bir model kataloğu sunar. Kullanım mutlaka ücretsiz değildir: abonelik faturalandırmasını, model fiyatlandırmasını ve kotaları kontrol edin. Mevcut kurs örnekleri, bir kaynağın `/openai/v1/` uç noktası üzerinden standart OpenAI SDK'sını kullanır.

1. Şuraya gidin: [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ve bir Foundry projesi (oluşturun) veya açın.
1. Göz atın: [model kataloğuna](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ve dağıtın: `gpt-6-luna` desteklenen bir bölge ve dağıtım türünde `2026-09-22` sürümünü.
1. Şunu kopyalayın: **kaynak temel URL'sini** şunun için: `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, şunlar olmadan: `/models` veya `/api/projects/...`.
1. Anahtar tabanlı bir örnek için, yalnızca kuruluşunuz yerel/anahtar kimlik doğrulamasına izin veriyorsa kaynak anahtarını alın ve şunu ayarlayın: `AZURE_INFERENCE_CREDENTIAL`. Anahtarlar devre dışıysa kaynağın güvenlik ayarlarını değiştirmek yerine aşağıdaki anahtarsız örneği kullanın. Örnekler şunu ekler: `/openai/v1/`; her modelin yine de kendi dağıtımına ve uyumluluk kontrolüne ihtiyacı vardır.

### 06. Ders: anahtarsız metin oluşturma

Bu [bağımsız tarif örneği](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
şunu destekler: **Microsoft Entra ID**, ve depolanmış bir model anahtarı yerine oturum açmış kimliğinizi kullanır. Böylece anahtarların
devre dışı olduğu bir kaynakta tarif alıştırması olduğu gibi kalır. Diğer
örnekler yine belgelerinde belirtilen anahtarları gerektirir; `githubmodels-*` bu anahtar, onları sessizce geçirmez.
Modeli çağırma izni olan bir kimlik kullanın; örneğin uygun kaynak kapsamındaki

Cognitive Services **OpenAI User
rolü ve şu yönergeleri izleyin:** anahtarsız istek örneğini
[. Gerekirse](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
ile oturum açın ve aboneliğinizi seçin. Bir yönetici `az login` eksik erişimi sağlamalıdır; bu örnek roller, kaynaklar veya
dağıtımlar oluşturmaz.
Depodaki yoksayılan

dosyada şunu ayarlayın: `.env`İlk değer kimlik doğrulama yöntemini seçer. İkincisi proje adresi değil, kaynak adresidir. Üçüncüsü mevcut bir

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

dağıtım adıdır
ve katalogdaki model adından farklı **olabilir.**, Entra kipinde yoksayılır.
Yerel kurulum kılavuzunda açıklanan ayrı 06. Ders Python ortamını oluşturun, ardından şu komutları depo kök dizininden çalıştırın: `AZURE_INFERENCE_CREDENTIAL` Örnek,

ve
kapsamı için yenilenebilir bir belirteç sağlayıcısı kullanır. Sınırlandırılmış bir çıktı bütçesiyle ücretlendirilen tek bir

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Responses isteği gönderir. Mevcut ve izin verilen bir anahtar kurulumunu kullanırken anahtar tabanlı varsayılanı koruyun. Geçersiz kimlik doğrulama seçenekleri, başka bir kimliğe geri dönmek yerine `AzureCliCredential` açıkça hata verir.
`https://cognitiveservices.azure.com/.default` 17. Ders: anahtarsız aracı kurulumu
17. Ders
yukarıdaki kaynak temel URL'sini değil,
proje

### uç noktasını kullanır. Python 3.12+

[veya .NET 8](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) SDK'sı **, bir model dağıtımı ve şu role sahip Entra kimliği gerektirir:
Foundry User**, rolü; daha önce (uygun kapsamda
Azure AI User). Kaynak ve dağıtım oluşturmak için ek izinler gerekir. **Şunu izleyin:** Foundry kaynağı hızlı başlangıç kılavuzunu
(. **Komutunu çalıştırın, aboneliğinizi seçin, ardından 17. Ders'in**) değerini kopyalayarak
o dersin dizinindeki/dosyasına ekleyin:
Kurs genelindeki ortama Agent Framework eklemek yerine dersin sabitlenmiş gereksinimlerini yükleyin. Örnekler Python'da [ve .NET'te](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

kullanır. Dağıtılmış uygulamalar için yönetilen bir `az login`kimliği
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) açıkça yapılandırın. Model API anahtarı veya GitHub kimlik bilgisi gerekmez. `.env` Çevrimdışı

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Yerel sağlayıcılar
Cihaz içi çıkarım, modelin istemi bir bulut kaynağına göndermek yerine bilgisayarınızda işlemesi anlamına gelir. Bu, küçük dil modellerini keşfetmek için yararlı olabilir; ancak yerel bir çalışma zamanı kurmak, kurstaki her atamayı onunla uyumlu hâle getirmez. `AzureCliCredential` Şununla başlayın:
`DefaultAzureCredential` Yerel makinenizde 19. Ders metin tanılama aracı
. Foundry Local, ilk model ve yürütme sağlayıcısı indirmeleri için internet erişimi gerektirir. CLI'si

## ve / REST API'si

önizleme aşamasındadır; altı aylık bir destek süresi belirlenmemiştir.
Kurs hedefi
Bu incelemede Foundry Local durumu
Temel metin oluşturma ve basit bir istem

Önbelleğe alınmış Phi metin tanılaması, CLI ve OpenAI Chat Completions üzerinden başarılı oldu; yalnızca isteğe bağlı bir önizleme yolu. [04. dersteki sıcaklık karşılaştırmaları](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
Tek bir yerel yanıt, karşılaştırma alıştırması veya model kalitesi doğrulaması değildir. Buluttaki GPT-6 örnekleme yolu ayrı kalır.
07. dersteki yerleştirmeler ve RAG [Yerel olarak doğrulanmadı. Gerçek bir yerleştirme modelini kontrol edin ve depolanmış tüm vektörleri yeniden oluşturun; metin oluşturma desteği yeterli değildir.](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
Görüntü oluşturma [09. dersteki düzenleme](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
Eşdeğer bir yerel görüntü oluşturma laboratuvarı doğrulanmadı. Görüntü görebilen bir modelde görüntü girdisi, görüntü çıktısı anlamına gelmez.

| 11. dersteki işlev araçları ve barındırılan aracılar | Yerel olarak doğrulanmadı. Katalogdaki bir |
| --- | --- |
| bayrak, araç çağrılarının çalıştığını kanıtlamaz. Bu incelemede | bu bayrağa sahipti, ancak istek bir işlev aracı sunduğunda Foundry Local sunucu hatası döndürdü. Yerel araç döngüsü, barındırılan hizmet veya durum yönetimi testi başarılı olmadı. |
| 18. derste SFT/06 | Yerel metin tanılama aracı tarafından sağlanmıyor; eğitimi çıkarımla değiştirmeyin. |
| 20. derste Mistral oluşturma/08/15/20 | İndirilen |
| varyantı/yaklaşık 7 GB | bir kısa istemi ve bir İspanyolca çeviriyi yanıtladı. İşlev aracı isteği başarısız oldu. Bu kontroller Large |
| Small karşılaştırmasını veya RAG alıştırmasını doğrulayamaz./17 | 21. derste Meta araçları `supportsToolCalling` ve `mistral-nemo-12b-instruct-generic-cpu:1` görüntü |
| Kontrol edilen yerel katalogda Meta | Llama girdisi bulunmadı. Foundry Local için herhangi bir alternatif olduğu iddia edilmiyor. |
| Ollama | 19. Derste ele alınan ayrı bir yerel `mistral-nemo-12b-instruct-generic-cpu:1` çalışma zamanıdır. Model desteği ve yaşam döngüsü ayrıca (kontrol edilmelidir; engellenen Foundry laboratuvarları için otomatik olarak onaylanmış bir yedek değildir.) anahtarsız örneği aşağıda kullanın./işlev aracı işaretine sahipti, ancak bu incelemede Foundry Local, istek bir işlev aracı sunduğunda sunucu hatası döndürdü. Yerel araç döngüsü, barındırılan hizmet veya durum yönetimi testi başarılı olmadı. |
| Bu, kaynak adresidir; proje adresi değildir./kapsamını kullanır. | ve/için |

[konusundaki](https://ollama.com/?WT.mc_id=academic-105485-koreyst) değişkenini kullanın.
Komutunu çalıştırın, aboneliğinizi seçin, ardından 17. Ders'in
değerini kopyalayın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->