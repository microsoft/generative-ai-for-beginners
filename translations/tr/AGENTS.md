# AGENTS.md

## Projeye Genel Bakış

Bu depo, Üretken Yapay Zekânın temellerini ve uygulama geliştirmeyi öğreten kapsamlı, 21 derslik bir müfredat içerir. Kurs yeni başlayanlar için tasarlanmıştır ve temel kavramlardan üretime hazır uygulamalar oluşturmaya kadar her şeyi kapsar.

**Temel Teknolojiler:**
- Python 3.12+ (Python 3.14.11 önerilir) şu kütüphanelerle: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node.js ve şu kütüphanelerle JavaScript: `openai` (Azure OpenAI ve Microsoft Foundry Models, her ikisi de `/openai/v1/` uç noktası üzerinden)
- beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK'si 2026-08-26 tarihinde kullanımdan kaldırıldı; kullanmayın, bunun yerine Foundry `openai` uç noktasıyla `/openai/v1/` SDK's'sini kullanın
- Azure OpenAI Service, OpenAI API ve Microsoft Foundry Models (GitHub Models, Temmuz 2026'nın sonunda kullanımdan kaldırıldı)
- Etkileşimli öğrenme için Jupyter Notebooks
- Tutarlı bir geliştirme ortamı için Dev Containers

**Depo Yapısı:**
- Numaralandırılmış 21 ders dizini (00-21) README'ler, kod örnekleri ve ödevler içerir
- Birden çok uygulama: Python, TypeScript ve bazen .NET örnekleri
- 40'tan fazla dil sürümünü içeren çeviriler dizini
- Merkezi yapılandırma: `.env` dosyası üzerinden (şunu kullanın: `.env.copy` şablon olarak)

## Kurulum Komutları

### İlk Depo Kurulumu

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Python Ortamı Kurulumu

Yeni ortamlar için Python 3.14.11 kullanın. Desteklenen en düşük sürüm Python 3.12'dir.
Kendi requirements dosyaları olan dersler için ayrı bir ortam oluşturun.

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/TypeScript Kurulumu

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Dev Container Kurulumu (Önerilen)

Depoda bir `.devcontainer` GitHub Codespaces veya VS Code Dev Containers yapılandırması bulunur:

1. Depoyu GitHub Codespaces'te veya Dev Containers uzantısı yüklü VS Code'da açın
2. Dev Container otomatik olarak şunları yapar:
   - Python bağımlılıklarını şuradan yükler: `requirements.txt`
   - Oluşturma sonrası betiğini çalıştırır (`.devcontainer/post-create.sh`)
   - Jupyter çekirdeğini kurar

## Geliştirme İş Akışı

### Ortam Değişkenleri

API erişimi gerektiren tüm dersler, şurada tanımlanan ortam değişkenlerini kullanır: `.env`:

- `OPENAI_API_KEY` - OpenAI API için
- `OPENAI_IMAGE_MODEL` - İsteğe bağlı doğrudan OpenAI görüntü anlık görüntüsü geçersiz kılması (varsayılan: `gpt-image-2.5-flare-2026-09-08`; yaşam döngüsü kapısı açık kalır)
- `AZURE_OPENAI_API_KEY` - Microsoft Foundry'de Azure OpenAI için (Azure OpenAI Service artık Microsoft Foundry'nin bir parçasıdır: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - Azure OpenAI uç nokta URL'si (Foundry kaynak uç noktası)
- `AZURE_OPENAI_DEPLOYMENT` - Metin modeli dağıtım adı (kurs adayı: `gpt-6-luna`, Azure sürümü `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Gömme modeli dağıtım adı (kurs varsayılanı: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - 09. ders için ayrı görüntü dağıtımı; metin dağıtımını asla kullanmayın
- `AZURE_OPENAI_API_VERSION` - API sürümü (varsayılan: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Hugging Face modelleri için
- `AZURE_INFERENCE_ENDPOINT` - Microsoft Foundry kaynak temel URL'si (ör. `https://<resource-name>.services.ai.azure.com`, `/models` son eki olmadan) çok sağlayıcılı model kataloğu için; örnekler şunları ekler: `/openai/v1/` ve `openai` SDK'sini kullanır
- `AZURE_INFERENCE_CREDENTIAL` - Microsoft Foundry Models API anahtarı (kullanımdan kaldırılanın yerini alır: `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Yalnızca bağımsız 06. Ders Python tarif örneği: `key` (varsayılan) veya `entra` Azure CLI kimlik bilgilerini kullanarak. Diğer anahtar tabanlı örnekler bu anahtarı okumaz.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` bağımsız 06. Ders tarifinde kullanılan dağıtım ve `temperature` akıl yürütmesi devre dışı bırakılmış örnekler
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` 20. derste hem belge hem de sorgu gömmeleri için kullanılan dağıtım

### Model kuralları (önemli)

- **Kullanımdan kaldırılma ve hizmetten çekilme durumlarını ayrı ayrı inceleyin.** Tarihi şu olan inceleme **2026-12-11** şunları hedefler: **2027-06-11**. Sağlayıcıyı, barındırma yolunu, tam sürümü, dağıtım türünü, yaşam döngüsü aşamasını ve tarihleri kaydedin. GA etiketi veya tarihin belirtilmemiş olması destek garantisi değildir. Bkz. [sağlayıcının yaşam döngüsü kontrol listesi](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Metin geçişi adayı `gpt-6-luna`**, Responses API'sini kullanıyor. Azure için doğrulanmış GA lansman tarihi `2026-09-22` ve olağan on iki aylık politika, politikaya dayalı kullanımdan kaldırma sınırını `2027-09-22`olarak belirler; planlanan hizmetten çekilme tarihi ayrıca `2028-03-11`olarak belirlenmiştir. Bu, inceleme dönemini destekler; canlı laboratuvarın tamamlandığını göstermez. Tarihleri yalnızca sürüm dizelerinden çıkarsamayın. Gömme sürüm 1'in hizmetten çekilme tarihi, bu dönem boyunca yeni abonelikler için kullanılabilir olduğunu kanıtlamaz. Doğrudan OpenAI'nin ayrı bir yaşam döngüsü vardır.
- **Örnekleme desteği modele özeldir.** 04. Ders/06. ders alıştırmaları şunu kullanır: `gpt-6-luna` Chat Completions üzerinden `reasoning_effort="none"`, `temperature`/`top_p` ile `max_completion_tokens`. Şunu göndermeyin: `max_tokens` veya diğer akıl yürütme modellerinin bu ayarları kabul ettiğini varsaymayın.
- **Küçük çıktı bütçelerini kullanılabilir tutun.** Sıkı belirteç sınırlarına sahip basit metin alıştırmalarında akıl yürütme devre dışı bırakılır (`reasoning={"effort": "none"}` Responses için). Akıl yürütme gerektiren alıştırmalarda, görünür çıktının yanı sıra akıl yürütme belirteçleri için de bütçe ayırın. İşlev sonuçlarını döndürürken tüm yanıt çıktı öğelerini koruyun.
- **Engellenen hedefleri koruyun.** 18. dersin SFT alıştırması ve 20./21. derslerin Mistral/Meta üretimi inceleme dönemi boyunca engellenmiş durumdadır. Çıkarım desteği veya RFT, SFT'nin yerini tutmaz; başka bir yayıncı da eşdeğer bir Mistral/Meta laboratuvarı değildir. 20. ders tüm belge/sorgu vektörlerini ve FAISS dizinini aynı gömme dağıtımıyla yeniden oluşturur.
- **Görüntüler ayrı bir dağıtım ve API kullanır.** 09. ders için aday Python/TypeScript geçişi şunu kullanır: `gpt-image-2.5-flare` v1 Images API'siyle, orta kalite ve PNG/base64 çıktısıyla; tarihli bir API sürümü veya eski `response_format`kullanmadan. Tam yaşam döngüsü ve canlı görüntü doğrulaması hâlâ engellenmiştir; .NET yolu doğrulanmamıştır.
- **Foundry Local, bulut uç noktasının doğrudan yerine kullanılamaz.** Doğrulanmış CLI 0.14.0 metin tanılaması şunu kullanır: `/v1/chat/completions`, bulut `/openai/v1/responses`değil. Önizleme desteğinin süresi belirsizdir. Önbelleğe alınmış bir Phi metin yanıtı; gömmeleri, görüntüleri, barındırılan aracıları, SFT'yi, Mistral'i veya Meta'yı doğrulamaz. Azure'da barındırılan hizmetin çekilme tarihlerini indirilen ağırlıklara asla uygulamayın.
- **Yerel tanılamaları sınırlı tutun.** `19-slm/python/foundrylocal-chat.py` sunucu başlatmadan veya model indirmeden, mevcut sunucunun dinamik bağlantı noktasını ve önbelleğe alınmış bir model kimliğini bulur. Codespace'in veya kapsayıcının loopback arayüzü yerine yerel makine ana makinesini kullanın.

### Python Örneklerini Çalıştırma

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### TypeScript Örneklerini Çalıştırma

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Jupyter Notebooks'ları Çalıştırma

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Farklı Ders Türleriyle Çalışma

- **""Öğren" dersleri**: README.md belgelerine ve kavramlara odaklanır
- **""Oluştur" dersleri**: Python ve TypeScript'te çalışan kod örnekleri içerir
- Her derste teori, kod açıklamaları ve video içeriğine bağlantılar içeren bir README.md bulunur

## Kod Stili Yönergeleri

### Python

- Kullanın: `python-dotenv` ortam değişkenlerini yönetmek için
- İçe aktarın: `openai` API etkileşimleri için kütüphane
- Kullanın: `pylint` lint işlemi için (bazı örneklerde `# pylint: disable=all` basitlik için kullanılır)
- PEP 8 adlandırma kurallarına uyun
- API kimlik bilgilerini şurada saklayın: `.env` dosyasında; asla koda koymayın

### TypeScript

- Kullanın: `dotenv` ortam değişkenleri için paketi
- Her uygulama için TypeScript yapılandırmasını `tsconfig.json` içinde tutun
- Kullanın: `openai` Azure OpenAI ve Microsoft Foundry Models için paketi (istemciyi `/openai/v1/` uç noktasına yönlendirin). Metin ve işlev çağırma örnekleri için `client.responses.create` kullanan `gpt-6-luna`kullanın; sağlayıcıya özel modeller ve açıkça yapılandırılmış sıcaklık demoları için `client.chat.completions.create` kullanın
- Kullanın: `nodemon` otomatik yeniden yüklemeyle geliştirme için
- Çalıştırmadan önce derleyin: `npm run build` ardından `npm start`

### Genel Kurallar

- Kod örneklerini basit ve öğretici tutun
- Temel kavramları açıklayan yorumlar ekleyin
- Her dersin kodu kendi başına yeterli ve çalıştırılabilir olmalıdır
- Tutarlı adlandırma kullanın: `aoai-` Azure OpenAI için ön ek, `oai-` OpenAI API için, `githubmodels-` Microsoft Foundry Models için (GitHub Models döneminden kalan eski ön ek)

## Belgelendirme Yönergeleri

### Markdown Stili

- Açıklayıcı Markdown bağlantıları kullanın; bağlantı metnini köşeli ayraçlara, URL'yi parantezlere yazın
- Göreli bağlantılar şununla başlamalıdır: `./` veya `../`
- Microsoft etki alanlarına verilen tüm bağlantılar izleme kimliğini içermelidir: `?WT.mc_id=academic-105485-koreyst`
- Oluşturulan `translations/` dizinine giden bağlantılar izleme kimliği gerektirmez; ancak hedef dosyalar mevcut olmalıdır
- URL'lerde ülkeye özgü yerel ayarlar kullanmayın (şunlardan kaçının: `/en-us/`)
- Görüntüler, açıklayıcı adlarla `./images` klasöründe saklanır
- Dosya adlarında İngilizce karakterler, sayılar ve tireler kullanın

### Çeviri Desteği

- Depo, otomatik GitHub Actions iş akışları aracılığıyla 40'tan fazla dili destekler
- Çeviriler şurada saklanır: `translations/` dizini
- Kısmi çeviri göndermeyin
- Makine çevirileri kabul edilmez
- Çevrilmiş görüntüler şurada saklanır: `translated_images/` dizini

## Test ve Doğrulama

### Gönderim Öncesi Kontroller

Bu depo, doğrulama için GitHub Actions kullanır. PR göndermeden önce:

1. **Markdown Bağlantılarını Denetleyin**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Elle Test Etme**:
   - Python örneklerini test edin: venv'yi etkinleştirin ve betikleri çalıştırın
   - TypeScript örneklerini test edin: `npm install`, `npm run build`, `npm start`
   - Ortam değişkenlerinin doğru yapılandırıldığını doğrulayın
   - API anahtarlarının kod örnekleriyle çalıştığını denetleyin

3. **Kod Örnekleri**:
   - Tüm kodların hatasız çalıştığından emin olun
   - Uygun olduğunda hem Azure OpenAI hem de OpenAI API ile test edin
   - Desteklenen yerlerde örneklerin Microsoft Foundry Models ile çalıştığını doğrulayın

### Otomatik Testler

Paylaşılan yardımcı program testlerini ve bilimsel örnek regresyon kontrollerini deponun kök dizininden çalıştırın:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Bilimsel kontroller, gerçek sayısal kütüphaneler ve sentetik
sağlayıcı yanıtlarıyla not defteri kodunu çalıştırır. Canlı model kullanılabilirliğini, kimlik bilgilerini veya
hizmet davranışını doğrulamazlar. Canlı sağlayıcı kontrollerini ayrı tutun ve gizli bilgileri asla depoya işlemeyin.
Model isteği testleri, sahte HTTP aktarımıyla gerçek Python OpenAI SDK'sini kullanır;
istek serileştirmesini ve yanıt işlemeyi doğrular, barındırılan çıkarımı değil.

## Çekme İsteği Yönergeleri

### Göndermeden Önce

1. Uygun olduğunda kod değişikliklerini hem Python hem de TypeScript'te test edin
2. Markdown doğrulamasını çalıştırın (PR'de otomatik olarak tetiklenir)
3. Tüm Microsoft URL'lerinde izleme kimliklerinin bulunduğundan emin olun
4. Göreli bağlantıların geçerli olduğunu denetleyin
5. Görüntülerin doğru şekilde referans verildiğini doğrulayın

### PR Başlık Biçimi

- Açıklayıcı başlıklar kullanın: `[Lesson 06] Fix Python example typo` veya `Update README for lesson 08`
- Uygun olduğunda sorun numaralarına başvurun: `Fixes #123`

### PR Açıklaması

- Nelerin ve neden değiştirildiğini açıklayın
- İlgili sorunlara bağlantı verin
- Kod değişikliklerinde hangi örneklerin test edildiğini belirtin
- Çeviri PR'lerinde eksiksiz bir çeviri için tüm dosyaları ekleyin

### Katkı Gereksinimleri

- Microsoft CLA'yı imzalayın (ilk PR'de otomatik olarak)
- Değişiklik yapmadan önce depoyu hesabınıza çatallayın
- Her mantıksal değişiklik için bir PR (İlgisiz düzeltmeleri birleştirmeyin)
- Mümkün olduğunda PR'leri odaklı ve küçük tutun

## Yaygın İş Akışları

### Yeni Bir Kod Örneği Ekleme

1. Uygun ders dizinine gidin
2. Örneği şurada oluşturun: `python/` veya `typescript/` alt dizininde
3. Adlandırma kuralına uyun: `{provider}-{example-name}.{py|ts|js}`
4. Gerçek API kimlik bilgileriyle test edin
5. Yeni ortam değişkenlerini ders README'sinde belgelendirin

### Belgeleri Güncelleme

1. Ders dizinindeki README.md dosyasını düzenleyin
2. Markdown yönergelerine uyun (izleme kimlikleri, göreli bağlantılar)
3. Çeviri güncellemeleri GitHub Actions tarafından işlenir (elle düzenlemeyin)
4. Tüm bağlantıların geçerli olduğunu test edin

### Dev Containers ile Çalışma

1. Depoda şunlar bulunur: `.devcontainer/devcontainer.json`
2. Oluşturma sonrası betiği Python bağımlılıklarını otomatik olarak yükler
3. Python ve Jupyter uzantıları önceden yapılandırılmıştır
4. Ortam şunu temel alır: `mcr.microsoft.com/devcontainers/universal:2.13`, Python özelliği tarafından Python 3.14.11 seçilmiştir

## Dağıtım ve Yayınlama

Bu bir öğrenme deposudur; dağıtım süreci yoktur. Müfredat şu yollarla kullanılır:

1. **GitHub Deposu**: Kod ve belgelere doğrudan erişim
2. **GitHub Codespaces**: Önceden yapılandırılmış kurulumla anında geliştirme ortamı
3. **Microsoft Learn**: İçerik, resmî öğrenme platformunda yayımlanabilir
4. **docsify**: Markdown ile oluşturulmuş dokümantasyon sitesi (bkz. `docsifytopdf.js` ve `package.json`)

### Dokümantasyon Sitesi Oluşturma

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Sorun Giderme

### Yaygın Sorunlar

**Python İçe Aktarma Hataları**:
- Sanal ortamın etkin olduğundan emin olun
- Çalıştırın `pip install -r requirements.txt`
- Python sürümünün 3.12 veya üzeri olduğunu kontrol edin (3.14.11 önerilir)

**TypeScript Derleme Hataları**:
- Çalıştırın `npm install` ilgili uygulama dizininde
- Node.js sürümünün uyumlu olduğunu kontrol edin
- Temizleyin `node_modules` ve gerekirse yeniden yükleyin

**API Kimlik Doğrulama Hataları**:
- Doğrulayın `.env` dosyanın mevcut olduğunu ve doğru değerleri içerdiğini
- API anahtarlarının geçerli ve süresinin dolmamış olduğunu kontrol edin
- Uç nokta URL'lerinin bölgeniz için doğru olduğundan emin olun

**Eksik Ortam Değişkenleri**:
- Kopyalayın `.env.copy` konumuna `.env`
- Üzerinde çalıştığınız ders için gerekli tüm değerleri doldurun
- Güncelleme yaptıktan sonra uygulamanızı yeniden başlatın `.env`

## Ek Kaynaklar

- [Kurs Kurulum Kılavuzu](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Katkıda Bulunma Yönergeleri](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Davranış Kuralları](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Güvenlik Politikası](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Gelişmiş Kod Örnekleri Koleksiyonu](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Projeye Özel Notlar

- Bu, bir **eğitim deposudur** üretim kodundan ziyade öğrenmeye odaklanır
- Örnekler, kavramları öğretmeye odaklanacak şekilde kasıtlı olarak basit tutulmuştur
- Kod kalitesi ile öğretici anlatımın açıklığı arasında denge gözetilmiştir
- Her ders kendi içinde bağımsızdır ve tek başına tamamlanabilir
- Depo birden çok API sağlayıcısını destekler: Azure OpenAI, OpenAI, Microsoft Foundry Models ve Foundry Local ile Ollama gibi çevrimdışı sağlayıcılar
- İçerik, otomatik çeviri iş akışlarıyla çok dillidir
- Sorular ve destek için Discord'da aktif bir topluluk bulunmaktadır

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->