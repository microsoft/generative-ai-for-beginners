# AGENTS.md

## Projeye Genel Bakış

Bu depo, Üretken Yapay Zekâ temellerini ve uygulama geliştirmeyi öğreten kapsamlı, 21 derslik bir müfredat içerir&#46; Yeni başlayanlar için tasarlanan kurs, temel kavramlardan üretime hazır uygulamalar oluşturmaya kadar her şeyi kapsar&#46;

**Temel Teknolojiler:**
- Kitaplıklarla birlikte Python 3&#46;9&#43;&#58; `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/Node&#46;js ve kitaplıklarla birlikte JavaScript&#58; `openai` (Azure OpenAI ve Microsoft Foundry Models, her ikisi de şu uç nokta üzerinden&#58; `/openai/v1/` uç noktası)
- Beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK&#39;sı 2026&#45;08&#45;26 tarihinde kullanımdan kaldırıldı; onu kullanmayın&#46; Bunun yerine şu SDK&#39;yı kullanın&#58; `openai` SDK&#39;sını Foundry&#39;nin şu uç noktasına karşı kullanın&#58; `/openai/v1/` uç noktası
- Azure OpenAI Service, OpenAI API ve Microsoft Foundry Models (GitHub Models, Temmuz 2026 sonunda kullanımdan kaldırıldı)
- Etkileşimli öğrenme için Jupyter Notebook&#39;ları
- Tutarlı bir geliştirme ortamı için Dev Container&#39;lar

**Depo Yapısı:**
- Numaralandırılmış 21 ders dizini (00-21) README dosyaları, kod örnekleri ve ödevler içerir
- Birden fazla uygulama&#58; Python, TypeScript ve bazen &#46;NET örnekleri
- 40&#39;tan fazla dil sürümü içeren çeviriler dizini
- Merkezi yapılandırma için `.env` dosyası (şunu kullanın&#58; `.env.copy` şablon olarak)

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

Depo, şu yapılandırmayı içerir&#58; `.devcontainer` GitHub Codespaces veya VS Code Dev Container&#39;ları için yapılandırma&#58;

1. Depoyu GitHub Codespaces&#39;te veya Dev Containers uzantısının yüklü olduğu VS Code&#39;da açın
2. Dev Container otomatik olarak şunları yapacaktır&#58;
   - Python bağımlılıklarını şu kaynaktan yükler&#58; `requirements.txt`
   - Oluşturma sonrası betiğini çalıştırır (`.devcontainer/post-create.sh`)
   - Jupyter çekirdeğini kurar

## Geliştirme İş Akışı

### Ortam Değişkenleri

API erişimi gerektiren tüm dersler, şu dosyada tanımlanan ortam değişkenlerini kullanır&#58; `.env`:

- `OPENAI_API_KEY` &#45; OpenAI API için
- `AZURE_OPENAI_API_KEY` &#45; Microsoft Foundry&#39;deki Azure OpenAI için (Azure OpenAI Service artık Microsoft Foundry&#39;nin bir parçasıdır&#58; https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` &#45; Azure OpenAI uç nokta URL&#39;si (Foundry kaynağının uç noktası)
- `AZURE_OPENAI_DEPLOYMENT` &#45; Sohbet tamamlama modeli dağıtım adı (kursun varsayılanı&#58; `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` &#45; Gömme modeli dağıtım adı (kursun varsayılanı&#58; `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` &#45; API sürümü (varsayılan&#58; `2024-10-21`)
- `HUGGING_FACE_API_KEY` &#45; Hugging Face modelleri için
- `AZURE_INFERENCE_ENDPOINT` &#45; Microsoft Foundry kaynağının temel URL&#39;si (ör&#46; `https://<resource-name>.services.ai.azure.com`, şu olmadan&#58; `/models` son eki) çok sağlayıcılı model kataloğu için; örnekler şunu ekler&#58; `/openai/v1/` ve şu SDK&#39;yı kullanır&#58; `openai` SDK&#39;sı
- `AZURE_INFERENCE_CREDENTIAL` &#45; Microsoft Foundry Models API anahtarı (kullanımdan kaldırılan şunun yerini alır&#58; `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` &#45; Akıl yürütme yapmayan bir model (ör&#46; `Llama-3.3-70B-Instruct`) şu örneklerde kullanılır&#58; `temperature` örnekleri; çünkü akıl yürütme modelleri örnekleme denetimlerini desteklemez

### Model kuralları (önemli)

- **Varsayılan sohbet modeli şudur&#58; `gpt-5-mini`** &#45; güncel, kullanımdan kaldırılmamış bir **akıl yürütme** modeli&#46; 2026 itibarıyla, sıcaklık parametresini destekleyen eski &#34;mini&#34; modeller (`gpt-4o-mini`, `gpt-4.1-mini`) şu durumdadır&#58; *kullanımdan kaldırılıyor*, bu nedenle müfredat GPT&#45;5 ailesini standart olarak kullanır&#46;
- **Akıl yürütme modelleri şunu kabul etmez&#58; `temperature` ve `top_p`**, ve şunu kullanır&#58; `max_output_tokens` (Responses API) / `max_completion_tokens` (sohbet tamamlamaları) şunun yerine&#58; `max_tokens`&#46; Şunu **eklemeyin** şu örneklere&#58; `temperature`/`top_p`/`max_tokens` şunu çağıran örneklere&#58; `gpt-5-mini`.
- **Şunu göstermek için&#58; `temperature`**, örnekler şu modeli kullanır&#58; **Llama** modeli (`Llama-3.3-70B-Instruct`) Microsoft Foundry Models uç noktası üzerinden (`AZURE_INFERENCE_CHAT_MODEL`)&#46; Akıl yürütme modellerini örnekleme ayarları yerine istem mühendisliği ve akıl yürütme denetimleriyle yönlendirin&#46;
- **İnce ayar (18&#46; ders)** şunu korur&#58; `gpt-4.1-mini`&#58; GPT&#45;5 yalnızca pekiştirmeli ince ayarı destekler (RFT), denetimli ince ayarı değil (SFT) burada gösterilen&#46;
- 20&#46; ders (Mistral) ve 21&#46; ders (Meta) şunları korur&#58; `temperature`/`max_tokens` çünkü bunları destekleyen Mistral/Llama modellerini hedeflerler&#46;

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

### Jupyter Notebook&#39;larını Çalıştırma

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Farklı Ders Türleriyle Çalışma

- **"Öğren&#34; dersleri**: README&#46;md belgelerine ve kavramlara odaklanır
- **"Oluştur&#34; dersleri**: Python ve TypeScript ile çalışan kod örnekleri içerir
- Her derste teori, kod açıklamaları ve video içeriklerine bağlantılar içeren bir README&#46;md bulunur

## Kod Stili Yönergeleri

### Python

- Şunu kullanın&#58; `python-dotenv` ortam değişkenlerini yönetmek için
- Şunu içe aktarın&#58; `openai` API etkileşimleri için kitaplık
- Şunu kullanın&#58; `pylint` kod denetimi için (bazı örnekler şunu içerir&#58; `# pylint: disable=all` basitlik için)
- PEP 8 adlandırma kurallarına uyun
- API kimlik bilgilerini şurada saklayın&#58; `.env` dosyası, asla kodda değil

### TypeScript

- Şunu kullanın&#58; `dotenv` ortam değişkenleri için paketi
- TypeScript yapılandırması şurada bulunur&#58; `tsconfig.json` her uygulama için
- Şunu kullanın&#58; `openai` hem Azure OpenAI hem de Microsoft Foundry Models için paketi (istemciyi şu uç noktaya yönlendirin&#58; `/openai/v1/` uç noktası)&#46; Şunu çağırın&#58; `client.responses.create` şunun gibi OpenAI modelleri için&#58; `gpt-5-mini`; şunu kullanın&#58; `client.chat.completions.create` OpenAI dışındaki modeller için (ör&#46; Llama, Mistral) ve şu demolar için&#58; `temperature` demolar
- Şunu kullanın&#58; `nodemon` otomatik yeniden yüklemeyle geliştirme için
- Çalıştırmadan önce derleyin&#58; `npm run build` ardından `npm start`

### Genel Kurallar

- Kod örneklerini basit ve öğretici tutun
- Temel kavramları açıklayan yorumlar ekleyin
- Her dersin kodu bağımsız ve çalıştırılabilir olmalıdır
- Tutarlı adlandırma kullanın&#58; `aoai-` Azure OpenAI için ön ek, `oai-` OpenAI API için, `githubmodels-` Microsoft Foundry Models için (GitHub Models döneminden korunan eski ön ek)

## Belgelendirme Yönergeleri

### Markdown Stili

- Tüm URL&#39;ler şu biçimde olmalıdır&#58; `[text](../../url)` fazladan boşluk içermeyen biçim
- Göreli bağlantılar şununla başlamalıdır&#58; `./` veya `../`
- Microsoft etki alanlarına verilen tüm bağlantılar izleme kimliği içermelidir&#58; `?WT.mc_id=academic-105485-koreyst`
- URL&#39;lerde ülkeye özgü yerel ayarlar kullanmayın (şundan kaçının&#58; `/en-us/`)
- Görseller şurada saklanır&#58; `./images` açıklayıcı adlarla klasörde
- Dosya adlarında İngilizce karakterler, rakamlar ve kısa çizgiler kullanın

### Çeviri Desteği

- Depo, otomatik GitHub Actions aracılığıyla 40&#39;tan fazla dili destekler
- Çeviriler şurada saklanır&#58; `translations/` dizini
- Kısmi çeviriler göndermeyin
- Makine çevirileri kabul edilmez
- Çevrilmiş görseller şurada saklanır&#58; `translated_images/` dizini

## Test ve Doğrulama

### Gönderim Öncesi Kontroller

Bu depo, doğrulama için GitHub Actions kullanır&#46; PR göndermeden önce&#58;

1. **Markdown Bağlantılarını Kontrol Edin**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Elle Test**:
   - Python örneklerini test edin&#58; venv&#39;i etkinleştirin ve betikleri çalıştırın
   - TypeScript örneklerini test edin&#58; `npm install`, `npm run build`, `npm start`
   - Ortam değişkenlerinin doğru yapılandırıldığını doğrulayın
   - API anahtarlarının kod örnekleriyle çalıştığını kontrol edin

3. **Kod Örnekleri**:
   - Tüm kodun hatasız çalıştığından emin olun
   - Uygun olduğunda hem Azure OpenAI hem de OpenAI API ile test edin
   - Desteklenen durumlarda örneklerin Microsoft Foundry Models ile çalıştığını doğrulayın

### Otomatik Test Yok

Bu, eğitimlere ve örneklere odaklanan bir eğitim deposudur&#46; Çalıştırılacak birim veya entegrasyon testleri yoktur&#46; Doğrulama öncelikle şunlardan oluşur&#58;
- Kod örneklerinin elle test edilmesi
- Markdown doğrulaması için GitHub Actions
- Eğitim içeriğinin topluluk tarafından incelenmesi

## Pull Request Yönergeleri

### Göndermeden Önce

1. Uygun olduğunda kod değişikliklerini hem Python hem de TypeScript&#39;te test edin
2. Markdown doğrulamasını çalıştırın (PR&#39;da otomatik olarak tetiklenir)
3. Tüm Microsoft URL&#39;lerinde izleme kimliklerinin bulunduğundan emin olun
4. Göreli bağlantıların geçerli olduğunu kontrol edin
5. Görsellere doğru şekilde başvurulduğunu doğrulayın

### PR Başlığı Biçimi

- Açıklayıcı başlıklar kullanın&#58; `[Lesson 06] Fix Python example typo` veya `Update README for lesson 08`
- Uygun olduğunda issue numaralarına başvurun&#58; `Fixes #123`

### PR Açıklaması

- Neyin neden değiştirildiğini açıklayın
- İlgili issue&#39;lara bağlantı verin
- Kod değişikliklerinde hangi örneklerin test edildiğini belirtin
- Çeviri PR&#39;larında eksiksiz bir çeviri için tüm dosyaları ekleyin

### Katkı Gereklilikleri

- Microsoft CLA&#39;yı imzalayın (ilk PR&#39;da otomatik olarak yapılır)
- Değişiklik yapmadan önce depoyu hesabınıza forklayın
- Her mantıksal değişiklik için bir PR açın (ilgisiz düzeltmeleri birleştirmeyin)
- Mümkün olduğunda PR&#39;ları odaklı ve küçük tutun

## Yaygın İş Akışları

### Yeni Kod Örneği Ekleme

1. İlgili ders dizinine gidin
2. Örneği şu konumda oluşturun&#58; `python/` veya `typescript/` alt dizini
3. Adlandırma kuralına uyun&#58; `{provider}-{example-name}.{py|ts|js}`
4. Gerçek API kimlik bilgileriyle test edin
5. Yeni ortam değişkenlerini dersin README dosyasında belgeleyin

### Belgeleri Güncelleme

1. Ders dizinindeki README&#46;md dosyasını düzenleyin
2. Markdown yönergelerine uyun (izleme kimlikleri, göreli bağlantılar)
3. Çeviri güncellemeleri GitHub Actions tarafından gerçekleştirilir (elle düzenlemeyin)
4. Tüm bağlantıların geçerli olduğunu test edin

### Dev Container&#39;larla Çalışma

1. Depo şunu içerir&#58; `.devcontainer/devcontainer.json`
2. Oluşturma sonrası betiği Python bağımlılıklarını otomatik olarak yükler
3. Python ve Jupyter uzantıları önceden yapılandırılmıştır
4. Ortam şuna dayanır&#58; `mcr.microsoft.com/devcontainers/universal:2.11.2`

## Dağıtım ve Yayımlama

Bu bir öğrenme deposudur; dağıtım süreci yoktur&#46; Müfredata şu yollarla erişilir&#58;

1. **GitHub Deposu**: Koda ve belgelere doğrudan erişim
2. **GitHub Codespaces**: Önceden yapılandırılmış, kullanıma hazır geliştirme ortamı
3. **Microsoft Learn**: İçerik resmi öğrenme platformunda da yayımlanabilir
4. **docsify**: Markdown&#39;dan oluşturulan belge sitesi (bkz&#46; `docsifytopdf.js` ve `package.json`)

### Belge Sitesini Oluşturma

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Sorun Giderme

### Yaygın Sorunlar

**Python İçe Aktarma Hataları**:
- Sanal ortamın etkinleştirildiğinden emin olun
- Şunu çalıştırın&#58; `pip install -r requirements.txt`
- Python sürümünün 3&#46;9&#43; olduğunu kontrol edin

**TypeScript Derleme Hataları**:
- Şunu çalıştırın&#58; `npm install` ilgili uygulama dizininde
- Node&#46;js sürümünün uyumlu olduğunu kontrol edin
- Şunu temizleyin&#58; `node_modules` ve gerekirse yeniden yükleyin

**API Kimlik Doğrulama Hataları**:
- Şunu doğrulayın&#58; `.env` dosyanın var olduğunu ve doğru değerleri içerdiğini
- API anahtarlarının geçerli olduğunu ve sürelerinin dolmadığını kontrol edin
- Uç nokta URL&#39;lerinin bölgeniz için doğru olduğundan emin olun

**Eksik Ortam Değişkenleri**:
- Şunu kopyalayın&#58; `.env.copy` şu konuma&#58; `.env`
- Üzerinde çalıştığınız ders için gerekli tüm değerleri doldurun
- Güncelledikten sonra uygulamanızı yeniden başlatın `.env`

## Ek Kaynaklar

- [Kurs Kurulum Kılavuzu](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Katkıda Bulunma Yönergeleri](./CONTRIBUTING.md)
- [Davranış Kuralları](./CODE_OF_CONDUCT.md)
- [Güvenlik Politikası](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Gelişmiş Kod Örnekleri Koleksiyonu](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Projeye Özgü Notlar

- Bu bir **eğitim deposudur** üretim koduna değil, öğrenmeye odaklanır
- Örnekler bilerek basit tutulmuş ve kavramları öğretmeye odaklanmıştır
- Kod kalitesi ile eğitim açısından anlaşılırlık arasında denge kurulur
- Her ders kendi içinde yeterlidir ve bağımsız olarak tamamlanabilir
- Depo birden fazla API sağlayıcısını destekler&#58; Azure OpenAI, OpenAI, Microsoft Foundry Models ve Foundry Local ile Ollama gibi çevrimdışı sağlayıcılar
- İçerik çok dillidir ve otomatik çeviri iş akışları kullanır
- Sorular ve destek için Discord&#39;da aktif bir topluluk vardır

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->