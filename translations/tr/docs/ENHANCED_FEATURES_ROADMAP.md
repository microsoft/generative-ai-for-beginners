# Geliştirilmiş Özellikler ve İyileştirmeler Yol Haritası

Bu belge, kapsamlı bir kod incelemesi ve sektörün en iyi uygulamalarının analizine dayanarak Yeni Başlayanlar için Üretken Yapay Zekâ müfredatında önerilen geliştirmeleri ve iyileştirmeleri ana hatlarıyla belirtir.

## Yönetici Özeti

Kod tabanı güvenlik, kod kalitesi ve eğitim etkinliği açısından analiz edilmiştir. Bu belge, acil düzeltmeler, kısa vadeli iyileştirmeler ve gelecekteki geliştirmeler için öneriler sunar.

---

## 1. Güvenlik İyileştirmeleri (Öncelik: Kritik)

### 1.1 Acil Düzeltmeler (Tamamlandı)

| Sorun | Etkilenen Dosyalar | Durum |
|-------|----------------|--------|
| Sabit kodlanmış SECRET_KEY | `05-advanced-prompts/python/aoai-solution.py` | Düzeltildi |
| Eksik ortam değişkeni doğrulaması | Birden çok JS/TS dosyası | Düzeltildi |
| Güvensiz işlev çağrıları | `11-integrating-with-function-calling/js-githubmodels/app.js` | Düzeltildi |
| Dosya tanıtıcısı sızıntıları | `08-building-search-applications/scripts/` | Düzeltildi |
| Eksik istek zaman aşımları | `09-building-image-applications/python/` | Düzeltildi |

### 1.2 Önerilen Ek Güvenlik Özellikleri

1. **Hız Sınırlama Örnekleri**
   - API çağrıları için hız sınırlamanın nasıl uygulanacağını gösteren örnek kod ekleyin
   - Üstel geri çekilme kalıplarını gösterin

2. **API Anahtarı Döndürme**
   - API anahtarlarını döndürmeye yönelik en iyi uygulamaları belgeleyin
   - Azure Key Vault veya benzeri hizmetlerin kullanımına ilişkin örnekler ekleyin

3. **İçerik Güvenliği Entegrasyonu**
   - Azure Content Safety API'sini kullanan örnekler ekleyin
   - Girdi/çıktı denetimi kalıplarını gösterin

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
- `env_utils.py` Ortam değişkeni yönetimi
- `input_validation.py` Girdi doğrulama ve temizleme
- `api_utils.py` Güvenli API istek sarmalayıcıları

### 2.3 Önerilen Kod İyileştirmeleri

1. **Tür İpuçlarının Kapsamı**
   - Tüm Python dosyalarına tür ipuçları ekleyin
   - Tüm TS projelerinde katı TypeScript modunu etkinleştirin

2. **Belgelendirme Standartları**
   - Tüm Python işlevlerine docstring ekleyin
   - Tüm JavaScript işlevlerine JSDoc yorumları ekleyin/TypeScript işlevleri

3. **Test Çerçevesi**
   - pytest yapılandırması ve örnek testler ekleyin _(tamamlandı: pytest yapılandırması `pyproject.toml`içinde [`tests/`](../../../tests) CI'da çalıştırılır)_
   - JavaScript için Jest yapılandırması ekleyin/TypeScript

---

## 3. Eğitimsel Geliştirmeler

### 3.1 Yeni Ders Konuları

1. **Yapay Zekâ Uygulamalarında Güvenlik** (Önerilen Ders 22)
   - Prompt enjeksiyonu saldırıları ve savunmaları
   - API anahtarı yönetimi
   - İçerik denetimi
   - Hız sınırlama ve kötüye kullanımın önlenmesi

2. **Üretim Ortamına Dağıtım** (Önerilen Ders 23)
   - Docker ile kapsayıcılaştırma
   - CI/CD iş akışları
   - İzleme ve günlük kaydı
   - Maliyet yönetimi

3. **Gelişmiş RAG Teknikleri** (Önerilen Ders 24)
   - Hibrit arama (anahtar kelime + anlamsal)
   - Yeniden sıralama stratejileri
   - Çok modlu RAG
   - Değerlendirme ölçütleri

### 3.2 Mevcut Derslerde İyileştirmeler

| Ders | Önerilen İyileştirme |
|--------|------------------------|
| 06 - Metin Üretimi | Akışlı yanıt örnekleri ekleyin |
| 07 - Sohbet Uygulamaları | Konuşma belleği kalıpları ekleyin |
| 08 - Arama Uygulamaları | Vektör veritabanı karşılaştırması ekleyin |
| 09 - Görüntü Üretimi | Görüntü düzenleme/ve varyasyon örnekleri ekleyin |
| 11 - İşlev Çağırma | Paralel işlev çağırma ekleyin |
| 15 - RAG | Parçalama stratejisi karşılaştırması ekleyin |
| 17 - Yapay Zekâ Aracıları | Çoklu aracı orkestrasyonu ekleyin |

---

## 4. API Modernizasyonu

### 4.1 Kullanımdan Kaldırılan API Kalıpları (Geçiş Tamamlandı)

Tüm Python ve TypeScript **chat** örnekleri Chat Completions API'sinden **Responses API'ye** (`client.responses.create(...)` → `response.output_text`).

| Eski Kalıp | Yeni Kalıp | Durum |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (chat) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Tamamlandı |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Tamamlandı |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | `openai` paketi `client.responses.create()` → `response.output_text` | Tamamlandı |
| `df.append()` (pandas) | `pd.concat()` | Tamamlandı |

> **Not:** beta `azure-ai-inference` / `@azure-rest/ai-inference` SDK'si (`client.complete()`) 26.08.2026 tarihinde kullanımdan kaldırıldı. Microsoft Foundry Models örnekleri artık `openai` SDK'sini Foundry `/openai/v1/` uç noktasıyla kullanıyor: `client.responses.create()` OpenAI modelleri için, örneğin `gpt-5-mini`ve `client.chat.completions.create()` OpenAI dışı modeller için (ör. Llama) ve `temperature` demoları. `AzureOpenAI()` hâlâ geçerli olduğu yerlerde bilerek korunmuştur (gömme ve görüntü oluşturma).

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
   - Web araması ve özel araçlar

---

## 5. Altyapı İyileştirmeleri

### 5.1 CI/CD İyileştirmeleri

Şurada uygulandı [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): Python lint/biçimlendirme (Ruff + Black) uygulanır **zorunlu tutulur** bakımı yapılan `shared/` yardımcı programlar modülünde uygulanır ve çalıştırılır **tavsiye niteliğinde** müfredatın geri kalanında, ayrıca JavaScript/TypeScript için tavsiye niteliğinde bir ESLint denetimi yapılır. Örnek temel yapılandırma şöyleydi:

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

Şurada uygulandı [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): Python ve JavaScript için CodeQL analizi/TypeScript (push, pull request ve haftalık zamanlamada) ayrıca pull request'lerde bağımlılık incelemesi yapılır. Örnek temel yapılandırma şöyleydi:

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

Şurada uygulandı [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) ve [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): kapsayıcı artık Pylance, Black biçimlendiricisi, Ruff, ESLint, Prettier ve Copilot uzantılarıyla birlikte gelir; depodaki Black/Prettier yapılandırmasına bağlı kaydetme sırasında biçimlendirmeyi etkinleştirir ve geliştirici araçlarını yükler (`ruff`, `black`, `mypy`, `pytest`) böylece [kod kalitesi iş akışı](../../../.github/workflows/code-quality.yml) yerel olarak yeniden üretilebilir. Temel `mcr.microsoft.com/devcontainers/universal` görüntüde Python ve Node zaten bulunduğundan ek özellik gerekmez. Örnek temel yapılandırma şöyleydi:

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
- API anahtarları önceden doldurulmuş Jupyter not defterleri (ortam değişkenleri aracılığıyla)
- Gradio/görsel öğrenenler için Streamlit demoları
- bilgi değerlendirmesi için etkileşimli testler

---

## 7. Çok Dilli Destek

### 7.1 Mevcut Dil Kapsamı

| Teknoloji | Kapsanan Dersler | Durum |
|------------|-----------------|--------|
| Python | Tümü | Tamamlandı |
| TypeScript | 06-09, 11 | Kısmi |
| JavaScript | 06-08, 11 | Kısmi |
| .NET/C# | Bazıları | Kısmi |

### 7.2 Önerilen Eklemeler

1. **Go** - Yapay zekâ alanındaki/ML araçları
2. **Rust** - Performans açısından kritik uygulamalar
3. **Java/Kotlin** - Kurumsal uygulamalar

---

## 8. Performans İyileştirmeleri

### 8.1 Kod Düzeyinde İyileştirmeler

1. **Asenkron/Await Kalıpları**
   - Toplu işleme için asenkron örnekler ekleyin
   - Eşzamanlı API çağrılarını gösterin

2. **Önbelleğe Alma Stratejileri**
   - Gömme önbelleğe alma örnekleri ekleyin
   - Yanıt önbelleğe alma kalıplarını gösterin

3. **Token Optimizasyonu**
   - tiktoken kullanım örnekleri ekleyin
   - İstem sıkıştırma tekniklerini gösterin

### 8.2 Maliyet Optimizasyonu Örnekleri

Şunları gösteren örnekler ekleyin:
- Görev karmaşıklığına göre model seçimi
- Token verimliliği için istem mühendisliği
- Toplu işlemler için toplu işleme

---

## 9. Erişilebilirlik ve Uluslararasılaştırma

### 9.1 Mevcut Çeviri Durumu

Tüm çeviriler **tamamlanmıştır** ve otomatik olarak [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst)tarafından üretilir; bu araç, müfredatın 50'den fazla dildeki sürümünü İngilizce kaynakla eşzamanlı tutar. Çevrilmiş içerik şu konumda bulunur: `translations/` yerelleştirilmiş görseller ise şu konumdadır: `translated_images/`kullanılabilir dillerin tam listesi depo README dosyasının üst kısmında yayımlanmıştır.

| Öğe | Durum |
|--------|--------|
| Çeviri kapsamı | Tamamlandı — 50'den fazla dil, tüm dersler |
| Çeviri yöntemi | Otomatik olarak [Azure Co-op Translator aracılığıyla](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| İngilizce kaynakla eşzamanlı tutulur | Evet — otomatik olarak yeniden oluşturulur |

### 9.2 Erişilebilirlik İyileştirmeleri

1. Tüm görüntülere alternatif metin ekleyin
2. Kod örneklerinin uygun sözdizimi vurgulamasına sahip olduğundan emin olun
3. Tüm video içerikleri için video dökümleri ekleyin
4. Renk karşıtlığının WCAG yönergelerine uygun olduğundan emin olun

---

## 10. Uygulama Önceliği

### Aşama 1: Acil (1-2. Hafta)
- [x] Kritik güvenlik sorunlarını düzeltin
- [x] Kod kalitesi yapılandırması ekleyin
- [x] Paylaşılan yardımcı programlar oluşturun
- [x] Güvenlik yönergelerini belgeleyin

### Aşama 2: Kısa Vadeli (3-4. Hafta)
- [x] Kullanımdan kaldırılan API kalıplarını güncelleyin (Chat Completions → Responses API, Python + TypeScript)
- [ ] Tüm Python dosyalarına tür ipuçları ekleyin (bakımı yapılan `shared/` modül için tamamlandı; ders örnekleri basit tutuldu)
- [x] CI/kod kalitesi için CD iş akışları ekleyin
- [x] Güvenlik tarama iş akışı oluşturun

### Aşama 3: Orta Vadeli (2-3. Ay)
- [ ] Yeni bir güvenlik dersi ekleyin
- [ ] Üretim ortamına dağıtım dersi ekleyin
- [x] DevContainer kurulumunu iyileştirin
- [ ] Etkileşimli demolar ekleyin

### Aşama 4: Uzun Vadeli (4. Ay ve sonrası)
- [ ] Gelişmiş RAG dersi ekleyin
- [ ] Dil kapsamını genişletin
- [ ] Kapsamlı bir test paketi ekleyin
- [ ] Sertifika programı oluşturun

---

## Sonuç

Bu yol haritası, Yeni Başlayanlar için Üretken Yapay Zekâ müfredatını iyileştirmeye yönelik yapılandırılmış bir yaklaşım sunar. Güvenlik kaygılarını ele alarak, API'leri modernleştirerek ve eğitim içeriği ekleyerek kurs, öğrencileri gerçek dünyadaki yapay zekâ uygulamalarını geliştirmeye daha iyi hazırlayacaktır.

Sorularınız veya katkılarınız için lütfen GitHub deposunda bir sorun açın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->