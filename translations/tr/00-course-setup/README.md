# Bu kursa başlarken

Bu kursa başlayacak ve Üretken Yapay Zeka ile neler üretmekten ilham alacağınızı görecek olmanız bizi çok heyecanlandırıyor!

Başarıya ulaşmanıza yardımcı olmak için bu sayfada kurulum adımları, teknik gereksinimler ve gerektiğinde nereden yardım alabileceğiniz açıklanmaktadır.

## Kurulum Adımları

Bu kursa başlamak için aşağıdaki adımları tamamlamanız gerekir.

### 1. Bu depoyu çatallayın

[Bu deponun tamamını çatallayarak](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) kendi GitHub hesabınıza aktarın; böylece kodları değiştirebilir ve alıştırmaları tamamlayabilirsiniz. Ayrıca [yıldızlayarak (🌟) bu depoyu](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) onu ve ilgili depoları daha kolay bulabilirsiniz.

### 2. Bir codespace oluşturun

Kodu çalıştırırken bağımlılık sorunlarını önlemek için bu kursu şu ortamda çalıştırmanızı öneririz: [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Çatalladığınız depoda: **Code -> Codespaces -> New on main**

![Codespace oluşturma düğmelerini gösteren iletişim kutusu](../../../translated_images/tr/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI örnekleri için bir gizli anahtar ekleyin

1. ⚙️ Dişli simgesi -> Command Palette -> Codespaces : Manage user secret -> Add a new secret.
2. Ad olarak şunu girin: OPENAI_API_KEY, anahtarınızı yapıştırın ve kaydedin.

Şu ders için: [Ders 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), bu API anahtarı adımını atlayın. Dersin Python ve .NET örnekleri, bir Foundry projesiyle Microsoft Entra ID oturum açma yöntemini kullanır. Python 3.11+ veya .NET 8 SDK ya da daha yeni bir sürüm dahil olmak üzere dersin kendi bağımlılık ve ortam kurulumunu izleyin.

### 3. Sırada ne var?

| Şunu yapmak istiyorum…          | Şuraya gidin…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Ders 1'e başlamak      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Çevrimdışı çalışmak        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Bir LLM sağlayıcısı kurmak | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Diğer öğrencilerle tanışmak | [Discord sunucumuza katılın](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Sorun giderme


| Belirti                                   | Çözüm                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Kapsayıcı derlemesi takıldı > 10 dk            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | Terminal bağlanmadı; şuna tıklayın: **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI'den            | Yanlış / süresi dolmuş `OPENAI_API_KEY`                                |
| VS Code “Dev container mounting…” gösteriyor   | Tarayıcı sekmesini yenileyin; Codespaces bazen bağlantıyı kaybeder   |
| Notebook çekirdeği eksik                   | Notebook menüsü ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix tabanlı sistemler:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Şu dosyayı `.env` düzenleyin**: Şu `.env` dosyasını bir metin düzenleyicide açın (ör. VS Code, Notepad++ veya başka bir düzenleyici). Yer tutucuları gerçek Microsoft Foundry Models uç noktanız ve anahtarınızla değiştirerek aşağıdaki satırları dosyaya ekleyin (bkz. [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) bunları nasıl alacağınızı öğrenmek için):

   > **Not:** Barındırılan modeller için şunu kullanın: [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) . [Ders 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) model API anahtarları yerine Microsoft Entra ID kullanır; dersin kendi kurulumunu izleyin.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Dosyayı kaydedin**: Değişiklikleri kaydedin ve metin düzenleyiciyi kapatın.

5. **Şunu yükleyin: `python-dotenv`**: Henüz yapmadıysanız, ortam değişkenlerini şu `python-dotenv` dosyasından Python uygulamanıza yüklemek için şu paketi `.env` yüklemeniz gerekir. Şu komutla yükleyebilirsiniz: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Python betiğinizde ortam değişkenlerini yükleyin**: Python betiğinizde, ortam değişkenlerini şu `python-dotenv` dosyasından yüklemek için şu paketi `.env` kullanın:

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

İşte bu kadar! Başarıyla bir `.env` dosyası oluşturdunuz, Microsoft Foundry Models kimlik bilgilerinizi eklediniz ve bunları Python uygulamanıza yüklediniz.

## Kendi bilgisayarınızda yerel olarak çalıştırma

Python örneklerini yerel olarak çalıştırmak için [Python'u yükleyin](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) ve dersinizin gereksinimlerini kontrol edin. Ders 17, Python 3.11+ ve kendine özgü bağımlılıklarını gerektirir; .NET alternatifi ise .NET 8 SDK veya daha yeni bir sürüm gerektirir.

Ardından depoyu kullanmak için klonlamanız gerekir:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Her şeyi aldıktan sonra başlayabilirsiniz!

## İsteğe Bağlı Adımlar

### Miniconda kurulumu

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) şunları yüklemek için hafif bir yükleyicidir: [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ve birkaç paket.
Conda ise farklı Python sanal ortamlarını ve paketlerini kurmayı ve bunlar arasında geçiş yapmayı kolaylaştıran bir paket yöneticisidir. Ayrıca şu yöntemle bulunamayan paketleri yüklemek için de kullanışlıdır: [**sanal ortamlar**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ve paketler arasında geçiş yapmayı kolaylaştırır. Ayrıca şu yöntemle bulunamayan paketleri yüklemek için de kullanışlıdır: `pip`.

Kurulum için şu kılavuzu [MiniConda kurulum kılavuzu](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) izleyebilirsiniz.

Miniconda'yı yükledikten sonra şu depoyu klonlamanız gerekir: [depo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (henüz yapmadıysanız)

Ardından bir sanal ortam oluşturmanız gerekir. Bunu Conda ile yapmak için yeni bir ortam dosyası oluşturun (_environment.yml_). Codespaces kullanarak takip ediyorsanız bu dosyayı şu `.devcontainer` dizinde oluşturun, yani `.devcontainer/environment.yml`.

Ortam dosyanızı aşağıdaki kod parçasıyla doldurun:

```yml
name: <environment-name>
channels:
  - defaults
  - microsoft
dependencies:
  - python=<python-version>
  - openai
  - python-dotenv
  - pip
  - pip:
      - azure-ai-ml
```

Conda kullanırken hatalarla karşılaşırsanız Microsoft AI Libraries paketlerini bir terminalde aşağıdaki komutu kullanarak elle yükleyebilirsiniz.

```
conda install -c microsoft azure-ai-ml
```

Ortam dosyası, ihtiyaç duyduğumuz bağımlılıkları belirtir. `<environment-name>` Conda ortamınız için kullanmak istediğiniz adı ifade eder ve `<python-version>` kullanmak istediğiniz Python sürümüdür. Ders 17 için `3.11` veya daha yeni bir sürüm seçin ve yalnızca bu genel ortama güvenmek yerine dersin kendine özgü gereksinimlerini yükleyin.

Bunu yaptıktan sonra aşağıdaki komutları komut satırınızda/terminalinizde çalıştırarak Conda ortamınızı oluşturabilirsiniz

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Herhangi bir sorunla karşılaşırsanız şu kılavuza [Conda ortamları kılavuzu](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) başvurun.

### Visual Studio Code'u Python destek uzantısıyla kullanma

Bu kurs için şu düzenleyiciyi [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) şu uzantı yüklü olarak [Python destek uzantısı](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) kullanmanızı öneririz. Ancak bu yalnızca bir öneridir, kesin bir gereklilik değildir

> **Not**: Kurs deposunu VS Code'da açtığınızda projeyi bir kapsayıcı içinde kurma seçeneğiniz vardır. Bu, kurs deposunda bulunan [özel `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) dizini sayesinde mümkündür. Bu konuya daha sonra değineceğiz.

> **Not**: Dizini klonlayıp VS Code'da açtığınızda, bir Python destek uzantısı yüklemeniz otomatik olarak önerilir.

> **Not**: VS Code depoyu bir kapsayıcıda yeniden açmanızı önerirse, yerel olarak yüklenmiş Python sürümünü kullanmak için bu isteği reddedin.

### Jupyter'ı tarayıcıda kullanma

Proje üzerinde doğrudan tarayıcınızda şu ortamı kullanarak da çalışabilirsiniz: [Jupyter ortamı](https://jupyter.org?WT.mc_id=academic-105485-koreyst) . Hem klasik Jupyter hem de [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) otomatik tamamlama, kod vurgulama gibi özelliklerle oldukça kullanışlı bir geliştirme ortamı sunar.

Jupyter'ı yerel olarak başlatmak için terminale/komut satırına gidin, kurs dizinine geçin ve şu komutu çalıştırın:

```bash
jupyter notebook
```

veya

```bash
jupyterhub
```

Bu, bir Jupyter örneği başlatır ve erişim URL'si komut satırı penceresinde gösterilir.

URL'ye eriştiğinizde kurs içeriğini görmeli ve herhangi bir `*.ipynb` dosyasına gidebilmelisiniz. Örneğin, `08-building-search-applications/python/oai-solution.ipynb`.

### Bir kapsayıcıda çalıştırma

Her şeyi bilgisayarınızda veya Codespace ortamında kurmaya alternatif olarak bir [kapsayıcı](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)kullanabilirsiniz. Özel `.devcontainer` klasörü, VS Code'un projeyi bir kapsayıcı içinde kurmasını sağlar. Codespaces dışında bu işlem Docker kurulumunu gerektirir ve açıkçası biraz uğraştırıcıdır; bu nedenle yalnızca kapsayıcılarla çalışma deneyimi olanlara öneriyoruz.

GitHub Codespaces kullanırken API anahtarlarınızı güvende tutmanın en iyi yollarından biri Codespace Secrets kullanmaktır. Daha fazla bilgi için şu kılavuzu [Codespaces gizli anahtar yönetimi](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) izleyin.


## Dersler ve Teknik Gereksinimler

Kurs, Üretken Yapay Zeka kavramlarını açıklayan “Öğren” dersleri ve mümkün olduğunda hem **Python** hem de **TypeScript** ile uygulamalı kod örnekleri içeren “Oluştur” dersleri içerir.

Kodlama derslerinde Microsoft Foundry içindeki Azure OpenAI'yi kullanıyoruz. Bir Azure aboneliğine ve API anahtarına ihtiyacınız olacak. Erişim herkese açıktır; başvuru gerekmez. Bu nedenle [bir Microsoft Foundry kaynağı oluşturup bir model dağıtabilirsiniz](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ve böylece uç noktanızı ve anahtarınızı alabilirsiniz.

Her kodlama dersi ayrıca hiçbir şey çalıştırmadan kodu ve çıktıları görüntüleyebileceğiniz bir `README.md` dosyası içerir.

## Azure OpenAI Service'i ilk kez kullanma

Azure OpenAI hizmetiyle ilk kez çalışıyorsanız lütfen şu işlemi açıklayan kılavuzu izleyin: [Azure OpenAI Service kaynağı oluşturma ve dağıtma.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API'yi ilk kez kullanma

OpenAI API ile ilk kez çalışıyorsanız lütfen şu işlemi açıklayan kılavuzu izleyin: [Arayüz oluşturma ve kullanma.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Diğer Öğrencilerle Tanışın

Diğer öğrencilerle tanışmanız için resmi [AI Community Discord sunucumuzda](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) kanallar oluşturduk. Bu, benzer düşünen diğer girişimciler, üreticiler, öğrenciler ve Üretken Yapay Zeka alanında kendini geliştirmek isteyen herkesle bağlantı kurmanın harika bir yoludur.

[![Discord kanalına katılın](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Proje ekibi de öğrencilere yardımcı olmak için bu Discord sunucusunda bulunacak.

## Katkıda Bulunun

Bu kurs açık kaynaklı bir girişimdir. İyileştirilebilecek alanlar veya sorunlar görürseniz lütfen bir [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) oluşturun veya bir [GitHub issue kaydı açın](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Proje ekibi tüm katkıları takip edecektir. Açık kaynağa katkıda bulunmak, Üretken Yapay Zeka alanındaki kariyerinizi geliştirmenin harika bir yoludur.

Çoğu katkı için, Katkıda Bulunan Lisans Sözleşmesi'ni (CLA) kabul ederek katkınızı kullanma haklarını bize verme yetkisine sahip olduğunuzu ve bu hakları gerçekten verdiğinizi beyan etmeniz gerekir. Ayrıntılar için şu adresi ziyaret edin: [CLA, Katkıda Bulunan Lisans Sözleşmesi web sitesi](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Önemli: Bu depodaki metinleri çevirirken lütfen makine çevirisi kullanmadığınızdan emin olun. Çevirileri topluluk aracılığıyla doğrulayacağız; bu nedenle lütfen yalnızca yetkin olduğunuz dillere çeviri yapmak için gönüllü olun.

Bir pull request gönderdiğinizde CLA botu, bir CLA sağlamanız gerekip gerekmediğini otomatik olarak belirler ve PR'yi uygun şekilde işaretler (ör. etiket veya yorum). Botun sağladığı talimatları izlemeniz yeterlidir. CLA'mızı kullanan tüm depolar için bunu yalnızca bir kez yapmanız gerekir.

Bu proje, şu davranış kurallarını benimsemiştir: [Microsoft Açık Kaynak Davranış Kuralları](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Daha fazla bilgi için Davranış Kuralları SSS bölümünü okuyun veya [opencode adresine e-posta gönderin](mailto:opencode@microsoft.com) ve diğer sorularınızı ya da yorumlarınızı iletin.

## Haydi Başlayalım

Artık bu kurs için gerekli adımları tamamladığınıza göre, şu konuyla başlayalım: [Üretken Yapay Zeka ve LLM'lere giriş](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->