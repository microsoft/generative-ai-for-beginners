# Bu kursa Başlarken

Bu kursa başlamanız ve Üretken Yapay Zekâ ile neler geliştirmek için ilham alacağınızı görmeniz bizi çok heyecanlandırıyor!

Başarılı olmanızı sağlamak için bu sayfada kurulum adımları, teknik gereksinimler ve ihtiyaç duyduğunuzda yardım alabileceğiniz yerler açıklanmaktadır.

## Kurulum Adımları

Bu kursa başlamak için aşağıdaki adımları tamamlamanız gerekir.

### 1. Bu depoyu çatallayın

[Bu deponun tamamını çatallayın](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) Kodu değiştirebilmek ve alıştırmaları tamamlayabilmek için kendi GitHub hesabınıza. Ayrıca [yıldız verebilir (🌟) bu depoya](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) onu ve ilgili depoları daha kolay bulmak için.

### 2. Bir Codespace oluşturun

Kodu çalıştırırken bağımlılık sorunları yaşamamak için bu kursu bir [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Çatalladığınız depoda: **Kod -> Codespaces -> main üzerinde yeni**

![Bir codespace oluşturma düğmelerini gösteren iletişim kutusu](../../../translated_images/tr/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI örnekleri için bir gizli anahtar ekleyin

1. ⚙️ Dişli simgesi -> Komut paleti-> Codespaces: Kullanıcı gizli anahtarını yönet -> Yeni bir gizli anahtar ekle.
2. Ad OPENAI_API_KEY, anahtarınızı yapıştırın ve Kaydet'e tıklayın.

Şunun için [Ders 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), bu API anahtarı adımını atlayın. Python ve .NET örneklerinde Foundry projesiyle Microsoft Entra ID oturum açma kullanılır. Python 3.12+ dahil olmak üzere dersin kendi bağımlılık ve ortam kurulum adımlarını izleyin (3.14.11 önerilir) veya .NET 8 SDK ya da üzeri.

### 3. Sırada ne var?

| Şunu yapmak istiyorum…          | Şuraya git…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Ders 1'e Başla      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Çevrimdışı çalış        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Bir LLM sağlayıcısı kur | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Diğer öğrencilerle tanış | [Discord'umuza katıl](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Sorun Giderme


| Belirti                                   | Çözüm                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Kapsayıcı derlemesi takıldı > 10 dakika            | **Codespaces ➜ “Kapsayıcıyı yeniden oluştur””**                            |
| `python: command not found`               | Terminal bağlanmadı; tıklayın **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI'dan            | Yanlış / süresi dolmuş `OPENAI_API_KEY`                                |
| VS Code'da “Geliştirme kapsayıcısı bağlanıyor…” görüntüleniyor   | Tarayıcı sekmesini yenileyin—Codespaces bazen bağlantıyı kaybedebilir   |
| Not defteri çekirdeği eksik                   | Not defteri menüsü ➜ **Çekirdek ▸ Çekirdek Seç ▸ Python 3**           |

   Unix tabanlı sistemler:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Dosyayı düzenleyin `.env` Dosya**: Dosyayı açın `.env` bir metin düzenleyicide (ör. VS Code, Notepad++ veya başka bir düzenleyici). Yer tutucuları Microsoft Foundry Models uç noktanız ve anahtarınızla değiştirerek aşağıdaki satırları dosyaya ekleyin (nasıl edinebileceğinizi öğrenmek için bkz. [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) bunları):

   > **Not:** Kullanım [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) barındırılan modeller için. [Ders 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) model API anahtarları yerine Microsoft Entra ID kullanır; dersin kendi kurulum adımlarını izleyin.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Dosyayı Kaydedin**: Değişiklikleri kaydedin ve metin düzenleyiciyi kapatın.

5. **Yükleyin `python-dotenv`**: Henüz yüklemediyseniz, aşağıdakileri yüklemeniz gerekir: `python-dotenv` paketi; ortam değişkenlerini `.env` dosyasından Python uygulamanıza yüklemek için. Aşağıdaki komutu kullanarak yükleyebilirsiniz: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Python Betiğinizde Ortam Değişkenlerini Yükleyin**: Python betiğinizde, `python-dotenv` paketini kullanarak ortam değişkenlerini `.env` dosyasından yükleyin:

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

Hepsi bu kadar! Başarıyla bir `.env` dosyası oluşturdunuz, Microsoft Foundry Models kimlik bilgilerinizi eklediniz ve bunları Python uygulamanıza yüklediniz.

## Bilgisayarınızda Yerel Olarak Çalıştırma

Python örneklerini yerel olarak çalıştırmak için [Python 3.14.11'i yükleyin](https://www.python.org/downloads/release/python-31411/) ve [yerel kurulum kılavuzunu](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)izleyin. Python 3.12, kurs için gereken en düşük sürümdür. Ders 17'nin kendine özgü bağımlılıkları vardır; .NET alternatifi için .NET 8 SDK ya da üzeri gerekir.

Ardından depoyu kullanmak için klonlamanız gerekir:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Tüm dosyaları aldıktan sonra başlayabilirsiniz!

## İsteğe Bağlı Adımlar

### Miniconda'yı yükleme

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) yükleme amacıyla kullanılan hafif bir yükleyicidir: [Conda'yı](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python'ı ve birkaç paketi.
Conda'nın kendisi, farklı Python ortamları arasında kurulum yapmayı ve geçiş yapmayı kolaylaştıran bir paket yöneticisidir [**sanal ortamlar**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ve paketler. Ayrıca, üzerinden edinilemeyen paketleri yüklemek için de kullanışlıdır `pip`.

Kurulum için [MiniConda kurulum kılavuzunu](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) izleyebilirsiniz.

Miniconda yüklendikten sonra, [deposunu](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (henüz yapmadıysanız klonlamanız gerekir)

Sağlanan `.devcontainer/environment.yml` dosyasını kullanın. Bu dosya, Conda'nın
kanalında bulunan en yeni Python `defaults` 3.14 yama sürümünü seçer:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda sürümleri Python.org'daki sürümlerin gerisinde kalabilir. Tam olarak Python 3.14.11 sürümünü kullanmak için
yerel kurulum kılavuzundaki yerel Python seçeneğini [izleyin](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Kendine ait gereksinimler dosyası olan bir ders için ayrı bir ortam oluşturun ve
SDK yığınlarını karıştırmak yerine bu gereksinimleri yükleyin.

Bunları yaptıktan sonra aşağıdaki komutları komut satırınızda çalıştırarak Conda ortamınızı oluşturabilirsiniz/terminalinde

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Herhangi bir sorunla karşılaşırsanız [Conda ortamları kılavuzuna](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) başvurun.

### Python destek uzantısıyla Visual Studio Code kullanımı

Bu kursta aşağıdaki uygulamayı kullanmanızı öneririz: [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) düzenleyicisinde [Python destek uzantısı](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) yüklü olmalıdır. Ancak bu bir öneridir; kesin bir gereklilik değildir

> **Not**: Kurs deposunu VS Code'da açarak projeyi bir kapsayıcı içinde kurabilirsiniz. Bunun nedeni, kurs deposunda bulunan [özel `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) dizindir. Bu konuyla ilgili ayrıntılar ileride.

> **Not**: Dizini VS Code'da klonlayıp açtıktan sonra Python destek uzantısı yüklemeniz otomatik olarak önerilir.

> **Not**: VS Code depoyu bir kapsayıcıda yeniden açmanızı önerirse, Python'ın yerel olarak yüklenmiş sürümünü kullanmak için bu isteği reddedin.

### Tarayıcıda Jupyter kullanımı

Projede ayrıca [Jupyter ortamını](https://jupyter.org?WT.mc_id=academic-105485-koreyst) doğrudan tarayıcınızda kullanabilirsiniz. Hem klasik Jupyter hem de [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) otomatik tamamlama, kod vurgulama ve benzeri özelliklerle oldukça kullanışlı bir geliştirme ortamı sunar.

Jupyter'ı yerel olarak başlatmak için terminale gidin/komut satırını açın, kurs dizinine gidin ve şu komutu çalıştırın:

```bash
jupyter notebook
```

veya

```bash
jupyterhub
```

Bu işlem bir Jupyter örneği başlatır ve erişim URL'si komut satırı penceresinde gösterilir.

URL'ye eriştiğinizde kursun içindekiler bölümünü görmeniz ve istediğiniz `*.ipynb` dosyaya gidebilmeniz gerekir. Örneğin, `08-building-search-applications/python/oai-solution.ipynb`.

### Bir kapsayıcıda çalıştırma

Her şeyi bilgisayarınızda veya Codespace'inizde kurmanın bir alternatifi de [kapsayıcı](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)kullanmaktır. Kurs deposundaki özel `.devcontainer` klasör, VS Code'un projeyi bir kapsayıcı içinde kurmasını sağlar. Codespaces dışında bu işlem için Docker yüklemeniz gerekir ve açıkçası biraz uğraştırıcıdır; bu nedenle yalnızca kapsayıcılarla çalışma deneyimi olanlara öneriyoruz.

GitHub Codespaces kullanırken API anahtarlarınızı güvende tutmanın en iyi yollarından biri Codespace Secrets kullanmaktır. Daha fazla bilgi edinmek için lütfen [Codespaces gizli anahtar yönetimi](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) kılavuzunu izleyin.


## Dersler ve Teknik Gereksinimler

Kursta, Üretken Yapay Zekâ kavramlarını açıklayan “Öğren” dersleri ve uygulamalı kod örnekleri içeren “Oluştur” dersleri bulunur. Mümkün olduğunda her iki dilde de örnekler sunulur: **Python** ve **TypeScript** dillerinde.

Kodlama derslerinde Microsoft Foundry'de Azure OpenAI kullanıyoruz. Bir Azure aboneliğine ve API anahtarına ihtiyacınız olacak. Erişim herkese açıktır; başvuru gerekmez. Böylece [bir Microsoft Foundry kaynağı oluşturup model dağıtabilir](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ve uç noktanızla anahtarınızı edinebilirsiniz.

Her kodlama dersinde ayrıca bir `README.md` dosya bulunur; burada kodu ve çıktıları herhangi bir şey çalıştırmadan inceleyebilirsiniz.

## Azure OpenAI Service'i ilk kez kullanma

Azure OpenAI hizmetiyle ilk kez çalışıyorsanız, Azure OpenAI Service kaynağını nasıl [oluşturup dağıtacağınızı öğrenmek için lütfen bu kılavuzu izleyin.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API'sini ilk kez kullanma

OpenAI API'sini ilk kez kullanıyorsanız, arayüzü nasıl [oluşturup kullanacağınızı öğrenmek için lütfen kılavuzu izleyin.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Diğer Öğrencilerle Tanışın

Resmî [AI Community Discord sunucumuzda](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) diğer öğrencilerle tanışabileceğiniz kanallar oluşturduk. Burası, benzer düşünen girişimcilerle, geliştiricilerle, öğrencilerle ve Üretken Yapay Zekâ alanında kendini geliştirmek isteyen herkesle bağlantı kurmak için harika bir yerdir.

[![Discord kanalına katılın](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Proje ekibi de öğrencilere yardımcı olmak için bu Discord sunucusunda olacak.

## Katkıda Bulunun

Bu kurs, açık kaynaklı bir girişimdir. Geliştirilmesi gereken alanlar veya sorunlar görürseniz lütfen bir [Çekme İsteği](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) oluşturun ya da bir [GitHub sorunu](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

bildirin. Proje ekibi tüm katkıları takip edecektir. Açık kaynağa katkıda bulunmak, Üretken Yapay Zekâ alanında kariyerinizi geliştirmek için harika bir yoldur.

Çoğu katkı için Katkıda Bulunan Lisans Sözleşmesi'ni kabul etmeniz gerekir (CLA) ; bu sözleşmede, katkınızı kullanma haklarını bize verme yetkisine sahip olduğunuzu ve bu hakları gerçekten verdiğinizi beyan edersiniz. Ayrıntılar için şu adresi ziyaret edin: [CLA, Katkıda Bulunan Lisans Sözleşmesi web sitesi](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Önemli: Bu depodaki metinleri çevirirken lütfen makine çevirisi kullanmayın. Çevirileri topluluk aracılığıyla doğrulayacağız; bu nedenle lütfen yalnızca yeterli düzeyde bildiğiniz diller için çeviri gönüllüsü olun.

Bir çekme isteği gönderdiğinizde CLA-bot, CLA sunmanız gerekip gerekmediğini otomatik olarak belirler ve PR'ı uygun şekilde etiketler (ör. etiket, yorum). Botun verdiği talimatları izleyin. CLA'yı kullanan tüm depolarda bunu yalnızca bir kez yapmanız yeterlidir.

Bu projede [Microsoft Açık Kaynak Davranış Kuralları](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)benimsenmiştir. Daha fazla bilgi için Davranış Kuralları SSS'sini okuyun veya şu kişiyle iletişime geçin: [opencode'a e-posta gönderin](mailto:opencode@microsoft.com) ek sorularınız veya yorumlarınız için.

## Başlayalım

Bu kursu tamamlamak için gereken adımları tamamladığınıza göre, şimdi [Üretken Yapay Zekâ ve LLM'lere girişle başlayalım.](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->