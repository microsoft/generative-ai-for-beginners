# Geliştirilmiş Özellikler ve İyileştirmeler Yol Haritası

Bu belge, kapsamlı bir kod incelemesi ve sektördeki en iyi uygulamaların analizine dayanarak Üretken Yapay Zekâya Başlangıç müfredatı için önerilen geliştirmeleri ve iyileştirmeleri özetlemektedir.

## Yönetici Özeti

Kod tabanı güvenlik, kod kalitesi ve eğitim etkinliği açısından incelenmiştir. Bu belge; acil düzeltmeler, yakın vadeli iyileştirmeler ve gelecekteki geliştirmeler için öneriler sunmaktadır.

---

## 1. Güvenlik İyileştirmeleri (Öncelik: Kritik)

### 1.1 Acil Düzeltmeler (Tamamlandı)

| Sorun | Etkilenen Dosyalar | Durum |
|-------|----------------|--------|
| Sabit kodlanmış SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Düzeltildi |
| Eksik ortam doğrulaması | Birden çok JS/TS dosyası | Düzeltildi |
| Güvenli olmayan işlev çağrıları | `11-integrating-with-function-calling/js-githubmodels/app.js` | Düzeltildi |
| Dosya tanıtıcısı sızıntıları | `08-building-search-applications/scripts/` | Düzeltildi |
| Eksik istek zaman aşımı | `09-building-image-applications/python/` | Düzeltildi |

### 1.2 Önerilen Ek Güvenlik Özellikleri

1. **Hız Sınırlama Örnekleri**
   - API çağrıları için hız sınırlamanın nasıl uygulanacağını gösteren örnek kod ekleyin
   - Üstel geri çekilme kalıplarını gösterin

2. **API Anahtarı Döndürme**
   - API anahtarlarını döndürmeye yönelik en iyi uygulamalar hakkında belgeler ekleyin
   - Azure Key Vault veya benzeri hizmetlerin kullanımına ilişkin örnekler ekleyin

3. **İçerik Güvenliği Entegrasyonu**
   - Azure Content Safety API'sini kullanan örnekler ekleyin
   - Girdi/ve çıktı denetleme kalıplarını gösterin

---

## 2. Kod Kalitesi İyileştirmeleri

### 2.1 Eklenen Yapılandırma Dosyaları

| Dosya | Amaç |
|------|---------|
| `.eslintrc.json` | JavaScript/TypeScript lint kuralları |
| `.prettierrc` | Kod biçimlendirme standartları |
| `pyproject.toml` | Python araç yapılandırması (Black, Ruff, mypy) |

### 2.2 Oluşturulan Paylaşılan Yardımcı Programlar

Yeni `shared/python/` modül şunları içerir:
- `env_utils.py` - Ortam değişkeni işleme
- `input_validation.py` - Girdi doğrulama ve temizleme
- `api_utils.py` - Güvenli API istek sarmalayıcıları

### 2.3 Önerilen Kod İyileştirmeleri

1. **Tür İpuçları Kapsamı**
   - Tüm Python dosyalarına tür ipuçları ekleyin
   - Tüm TS projelerinde katı TypeScript modunu etkinleştirin

2. **Belgelendirme Standartları**
   - Tüm Python işlevlerine docstring ekleyin
   - Tüm JavaScript/ve TypeScript işlevlerine JSDoc yorumları ekleyin

3. **Test Çerçevesi**
   - pytest yapılandırması ve örnek testler ekleyin _(tamamlandı: pytest yapılandırması `pyproject.toml`; paylaşılan yardımcı programlar için örnek testler [`tests/`](../../../tests) CI'da çalıştırılır)_
   - JavaScript için Jest yapılandırması ekleyin/ve TypeScript

---

## 3. Eğitimsel Geliştirmeler

### 3.1 Yeni Ders Konuları

1. **Yapay Zekâ Uygulamalarında Güvenlik** (Önerilen Ders 22)
   - İstem enjeksiyonu saldırıları ve savunmaları
   - API anahtarı yönetimi
   - İçerik denetimi
   - Hız sınırlama ve kötüye kullanımı önleme

2. **Üretim Dağıtımı** (Önerilen Ders 23)
   - Docker ile kapsayıcılaştırma
   - CI/CD işlem hatları
   - İzleme ve günlük kaydı
   - Maliyet yönetimi

3. **İleri Düzey RAG Teknikleri** (Önerilen Ders 24)
   - Hibrit arama (anahtar sözcük + anlamsal)
   - Yeniden sıralama stratejileri
   - Çok modlu RAG
   - Değerlendirme ölçütleri

### 3.2 Mevcut Derslerde İyileştirmeler

| Ders | Önerilen İyileştirme |
|--------|------------------------|
| 06 - Metin Oluşturma | Akış yanıtı örnekleri ekleyin |
| 07 - Sohbet Uygulamaları | Konuşma belleği kalıpları ekleyin |
| 08 - Arama Uygulamaları | Vektör veritabanı karşılaştırması ekleyin |
| 09 - Görüntü Oluşturma | Görüntü düzenleme/ve varyasyon örnekleri ekleyin |
| 11 - İşlev Çağırma | Paralel işlev çağırma ekleyin |
| 15 - RAG | Parçalama stratejisi karşılaştırması ekleyin |
| 17 - Yapay Zekâ Aracıları | Çok aracılı orkestrasyon ekleyin |

---

## 4. API Modernizasyonu

### 4.1 Kullanımdan Kaldırılmış API Kalıpları (Geçiş Tamamlandı)

Tüm Python ve TypeScript **chat** örnekleri, Chat Completions API'sinden **Responses API'sine geçirildi** (`client.responses.create(...)` → `response.output_text`).

| Eski Kalıp | Yeni Kalıp | Durum |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Tamamlandı |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Tamamlandı |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` paketi `client.responses.create()` → `response.output_text` | Tamamlandı |
| `df.append()` (pandas) | `pd.concat()` | Tamamlandı |

> **Not:** beta `azure-ai-inference` / `@azure-rest/ai-inference` SDK (`client.complete()`) 2026-08-26 tarihinde kullanımdan kaldırıldı. Microsoft Foundry Models örnekleri artık `openai` SDK'sini Foundry `/openai/v1/` uç noktasıyla kullanıyor: `client.responses.create()` OpenAI modelleri gibi `gpt-5-mini`ve `client.chat.completions.create()` OpenAI dışındaki modeller için (ör. Llama) ve `temperature` demoları. `AzureOpenAI()` geçerliliğini koruduğu yerlerde bilerek tutulmuştur (gömme ve görüntü oluşturma).

### 4.2 Gösterilecek Yeni API Özellikleri

1. **Yapılandırılmış Çıktılar** (OpenAI)
   - JSON modu
   - Katı şemalarla işlev çağırma

2. **Görme Yetenekleri**
   - GPT-4o ile görüntü analizi (görme)
   - Çok modlu istemler

3. **Responses API Yerleşik Araçları** (eski Assistants API'nin yerini alır)
   - Kod yorumlayıcı
   - Dosya arama
   - Web arama ve özel araçlar

---

## 5. Altyapı İyileştirmeleri

### 5.1 CI/CD İyileştirmeleri

Uygulanan [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Python lint/ve biçimlendirme (Ruff + Black) zorunlu **tutulur** bakımı yapılan `shared/` yardımcı programlar modülünde uygulanır ve çalıştırılır **tavsiye niteliğindedir** müfredatın geri kalanında; ayrıca JavaScript için tavsiye niteliğinde bir ESLint denetimi/TypeScript genelinde uygulanır. Örnek temel yapılandırma şöyleydi:

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  python-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - run: pip install ruff black mypy
      - run: ruff check .
      - run: black --check .

  js-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx eslint .
```

### 5.2 Güvenlik Taraması

Uygulanan [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): Python ve JavaScript için CodeQL analizi/ve TypeScript (push, pull request ve haftalık bir zamanlamada) pull request'lerde bağımlılık incelemesine ek olarak uygulanır. Örnek temel yapılandırma şöyleydi:

```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  codeql:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript, python
      - uses: github/codeql-action/analyze@v3

  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4
```

---

## 6. Geliştirici Deneyimi İyileştirmeleri

### 6.1 DevContainer İyileştirmeleri

Uygulanan [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) ve [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kapsayıcı artık Pylance, Black biçimlendiricisi, Ruff, ESLint, Prettier ve Copilot uzantılarını içeriyor; depodaki Black/ve Prettier yapılandırmalarına bağlı kaydetme sırasında biçimlendirmeyi etkinleştiriyor ve geliştirici araçlarını yüklüyor (`ruff`, `black`, `mypy`, `pytest`) böylece [kod kalitesi iş akışı](../../../.github/workflows/code-quality.yml) yerel ortamda yeniden oluşturulabilir. Temel `mcr.microsoft.com/devcontainers/universal` görüntü Python ve Node'u zaten içerdiğinden ek özellik gerekmez. Örnek temel yapılandırma şöyleydi:

```json
{
  "name": "Generative AI for Beginners",
  "image": "mcr.microsoft.com/devcontainers/universal:2",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "20"
    }
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-toolsai.jupyter",
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode",
        "github.copilot"
      ],
      "settings": {
        "python.formatting.provider": "black",
        "editor.formatOnSave": true
      }
    }
  },
  "postCreateCommand": "pip install -e .[dev] && npm install"
}
```

### 6.2 Etkileşimli Oyun Alanı

Şunları eklemeyi değerlendirin:
- Önceden doldurulmuş API anahtarlarına sahip Jupyter not defterleri (ortam değişkenleri aracılığıyla)
- Görsel öğrenenler için/Gradio/Streamlit demoları
- Bilgi değerlendirmesi için etkileşimli testler

---

## 7. Çok Dilli Destek

### 7.1 Mevcut Dil Kapsamı

| Teknoloji | Kapsanan Dersler | Durum |
|------------|-----------------|--------|
| Python | Tümü | Tamamlandı |
| TypeScript | 06-09, 11 | Kısmi |
| JavaScript | 06-08, 11 | Kısmi |
| .NET/C# | Bazı | Kısmi |

### 7.2 Önerilen Eklemeler

1. **Go** - Yapay zekâda gelişen/ve makine öğrenimi araçları
2. **Rust** - Performans açısından kritik uygulamalar
3. **Java/Kotlin** - Kurumsal uygulamalar

---

## 8. Performans İyileştirmeleri

### 8.1 Kod Düzeyinde İyileştirmeler

1. **Async/Await Kalıpları**
   - Toplu işlem için async örnekleri ekleyin
   - Eşzamanlı API çağrılarını gösterin

2. **Önbelleğe Alma Stratejileri**
   - Gömme önbelleğe alma örnekleri ekleyin
   - Yanıt önbelleğe alma kalıplarını gösterin

3. **Belirteç Optimizasyonu**
   - tiktoken kullanım örnekleri ekleyin
   - İstem sıkıştırma tekniklerini gösterin

### 8.2 Maliyet Optimizasyonu Örnekleri

Şunları gösteren örnekler ekleyin:
- Görev karmaşıklığına göre model seçimi
- Belirteç verimliliği için istem mühendisliği
- Toplu işlemler için toplu işleme

---

## 9. Erişilebilirlik ve Uluslararasılaştırma

### 9.1 Mevcut Çeviri Durumu

Tüm çeviriler **tamamlanmıştır** ve otomatik olarak [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst)tarafından üretilir ve müfredatın 50'den fazla dil sürümünü İngilizce kaynakla eşzamanlı tutar. Çevrilmiş içerik şu dizinde bulunur: `translations/` yerelleştirilmiş görseller ise şu dizindedir: `translated_images/`kullanılabilir dillerin tam listesi deponun README dosyasının en üstünde yayımlanmıştır.

| Özellik | Durum |
|--------|--------|
| Çeviri kapsamı | Tamamlandı — 50'den fazla dil, tüm dersler |
| Çeviri yöntemi | Otomatik olarak [Azure Co-op Translator aracılığıyla](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| İngilizce kaynakla eşzamanlı tutuluyor | Evet — otomatik olarak yeniden oluşturuluyor |

### 9.2 Erişilebilirlik İyileştirmeleri

1. Tüm görsellere alternatif metin ekleyin
2. Kod örneklerinde uygun sözdizimi vurgulaması olduğundan emin olun
3. Tüm video içerikleri için video dökümleri ekleyin
4. Renk karşıtlığının WCAG yönergelerini karşıladığından emin olun

---

## 10. Uygulama Önceliği

### Aşama 1: Acil (1-2. Hafta)
- [x] Kritik güvenlik sorunlarını düzeltin
- [x] Kod kalitesi yapılandırmasını ekleyin
- [x] Paylaşılan yardımcı programlar oluşturun
- [x] Güvenlik yönergelerini belgelendirin

### Aşama 2: Kısa Vadeli (3-4. Hafta)
- [x] Kullanımdan kaldırılmış API kalıplarını güncelleyin (Chat Completions → Responses API, Python + TypeScript)
- [ ] Tüm Python dosyalarına tür ipuçları ekleyin (bakımı yapılan `shared/` modül için tamamlandı; ders örnekleri basit tutuldu)
- [x] CI/Kod kalitesi için CD iş akışları ekleyin
- [x] Güvenlik tarama iş akışı oluşturun

### Aşama 3: Orta Vadeli (2-3. Ay)
- [ ] Yeni bir güvenlik dersi ekleyin
- [ ] Üretim dağıtımı dersi ekleyin
- [x] DevContainer kurulumunu iyileştirin
- [ ] Etkileşimli demolar ekleyin

### Aşama 4: Uzun Vadeli (4. Ay ve sonrası)
- [ ] İleri düzey RAG dersi ekleyin
- [ ] Dil kapsamını genişletin
- [ ] Kapsamlı bir test paketi ekleyin
- [ ] Sertifika programı oluşturun

---

## Sonuç

Bu yol haritası, Üretken Yapay Zekâya Başlangıç müfredatını iyileştirmek için yapılandırılmış bir yaklaşım sunar. Güvenlik kaygılarını ele alarak, API'leri modernleştirerek ve eğitim içeriği ekleyerek kurs, öğrencileri gerçek dünyadaki yapay zekâ uygulamalarının geliştirilmesine daha iyi hazırlayacaktır.

Sorularınız veya katkılarınız için lütfen GitHub deposunda bir issue açın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->