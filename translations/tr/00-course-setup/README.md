# Bu kursa Başlarken

Bu kursa başlamanız ve Üretken Yapay Zekâ ile neler geliştirmek için ilham alacağınızı görmeniz bizi çok heyecanlandırıyor!

Başarılı olmanız için bu sayfada kurulum adımları, teknik gereksinimler ve gerektiğinde nereden yardım alabileceğiniz açıklanmaktadır.

## Kurulum Adımları

Bu kursa başlamak için aşağıdaki adımları tamamlamanız gerekir.

Önce **modelinizin** nerede çalışacağını seçin. Python'ı dizüstü bilgisayarınızda çalıştırmak
bir dersi otomatik olarak çevrimdışı hâle getirmez: bulut örnekleri hâlâ istekleri
yapılandırılmış sağlayıcılarına gönderir. Model seçmeden veya dağıtım için ödeme yapmadan önce [sağlayıcı ve yaşam döngüsü kılavuzunu](./03-providers.md?WT.mc_id=academic-105485-koreyst)
inceleyin.

| Hedefiniz | Başlangıç noktası |
| --- | --- |
| Microsoft Foundry bulut modellerini kullanma | Şu adımları izleyin: [bulut sağlayıcısı kurulumu](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Her model için bir dağıtım, izin verilen bir kimlik doğrulama yöntemi ve yaşam döngüsü denetimi gerekir. |
| API anahtarları devre dışı bırakılmış bir Foundry kaynağı kullanma | Şunu kullanın: [anahtarsız Lesson 06 Python örneği](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) veya Lesson 17'nin kendi kurulumunu. Anahtar tabanlı diğer örneklerin uyarlanması gerekir; yalnızca CLI'da oturum açmak kimlik doğrulama yöntemlerini değiştirmez. |
| İndirilmiş bir modeli kendi cihazınızda inceleme | Şu adımları izleyin: [Foundry Local metin tanılaması](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Bu, isteğe bağlı bir önizleme denetimidir; altı ay boyunca onaylanmış bulut laboratuvarlarının yerine geçmez. Codespaces dışında, yerel olarak çalıştırın. |

### 1. Bu depoyu çatallayın

[Kodları değiştirebilmek ve alıştırmaları tamamlayabilmek için deponun tamamını](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) kendi GitHub hesabınıza çatallayın. Ayrıca [bu depoya yıldız verebilir (🌟) ve](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) onu ve ilgili depoları daha kolay bulabilirsiniz.

### 2. Bir codespace oluşturun

Kodu çalıştırırken bağımlılık sorunları yaşamamak için bu kursu şu ortamda çalıştırmanızı öneririz: [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Çatalladığınız depoda: **Code -> Codespaces -> main dalında yeni**

![Codespace oluşturma düğmelerini gösteren iletişim kutusu](../../../translated_images/tr/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 OpenAI örnekleri için bir gizli dizi ekleyin

1. ⚙️ Dişli simgesi -> Komut Paleti-> Codespaces : Kullanıcı gizli dizilerini yönet -> Yeni bir gizli dizi ekleyin.
2. Ad OPENAI_API_KEY, anahtarınızı yapıştırın ve Save'e tıklayın.

Lesson 17 için [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), bu API anahtarı adımını atlayın. Python ve .NET örneklerinde Foundry projesiyle Microsoft Entra ID oturum açma kullanılır. Python 3.12+ dâhil, dersin kendi bağımlılık ve ortam kurulumunu izleyin (3.14.11 önerilir) veya .NET 8 SDK ya da üzeri.

### 3. Sırada ne var?

| Şunu yapmak istiyorum…          | Şuraya git…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Lesson 1'e başla      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Çevrimdışı çalış        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Bir LLM sağlayıcısı kur | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Diğer öğrencilerle tanış | [Discord'umuza katıl](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Sorun Giderme


| Belirti                                   | Çözüm                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Kapsayıcı derlemesi takıldı > 10 dk.            | **Codespaces ➜ “Kapsayıcıyı yeniden oluştur””**                            |
| `python: command not found`               | Terminal bağlanmadı; tıklayın **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI'dan            | Yanlış / süresi dolmuş `OPENAI_API_KEY`                                |
| VS Code'da “Dev container mounting…” gösteriliyor   | Tarayıcı sekmesini yenileyin—Codespaces bazen bağlantıyı kaybedebilir   |
| Notebook çekirdeği yok                   | Notebook menüsü ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix tabanlı sistemler:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Dosyayı düzenleyin: `.env` Dosya**: Dosyayı bir `.env` metin düzenleyicide açın ((ör. VS Code, Notepad++ veya başka bir düzenleyici)). Aşağıdaki satırları dosyaya ekleyin ve yer tutucuları kendi Microsoft Foundry Models uç noktanız ve anahtarınızla değiştirin (bunları nasıl alacağınızı öğrenmek için bkz. [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) :):

   > **Not:** Barındırılan modeller için [Microsoft Foundry Models'i](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) kullanın. [Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) model API anahtarları yerine Microsoft Entra ID kullanır; dersin kendi kurulum adımlarını izleyin.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Dosyayı kaydedin**: Değişiklikleri kaydedin ve metin düzenleyiciyi kapatın.

5. **Yükleyin `python-dotenv`**: Henüz yüklemediyseniz, ortam değişkenlerini `python-dotenv` dosyasından Python uygulamanıza yüklemek için `.env` paketini yüklemeniz gerekir. Şu komutu kullanarak yükleyebilirsiniz: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Python Betiğinizde Ortam Değişkenlerini Yükleme**: Python betiğinizde, `python-dotenv` dosyasındaki ortam değişkenlerini yüklemek için `.env` paketini kullanın:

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

İşte bu kadar! Bir `.env` dosyası oluşturdunuz, Microsoft Foundry Models kimlik bilgilerinizi eklediniz ve bunları Python uygulamanıza yüklediniz.

## Bilgisayarınızda Yerel Olarak Çalıştırma

Python örneklerini yerel olarak çalıştırmak için [Python 3.14.11'i yükleyin](https://www.python.org/downloads/release/python-31411/) ve [yerel kurulum kılavuzunu](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)izleyin. Python 3.12, kurs için gereken en düşük sürümdür. Lesson 17'nin kendine özgü bağımlılıkları vardır; .NET seçeneği için .NET 8 SDK veya üzeri gerekir.

Ardından depoyu kullanmak için onu klonlamanız gerekir:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Depoyu aldıktan sonra başlayabilirsiniz!

## İsteğe Bağlı Adımlar

### Miniconda'yı yükleme

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) yüklemek için kullanılan hafif bir yükleyicidir: [Conda'yı](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python'ı ve birkaç paketi.
Conda, farklı Python [**sanal ortamları**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ve paketleri kurup bunlar arasında geçiş yapmayı kolaylaştıran bir paket yöneticisidir. Ayrıca şu yolla bulunmayan paketleri yüklemek için de kullanışlıdır: `pip`.

Kurulumu yapmak için [MiniConda kurulum kılavuzunu](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) izleyebilirsiniz.

Miniconda'yı yükledikten sonra, henüz yapmadıysanız [deposunu](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (klonlamanız gerekir)

Sağlanan `.devcontainer/environment.yml` dosyasını kullanın. Bu dosya, Conda'nın
kanalında bulunan en son Python `defaults` 3.14 yama sürümünü seçer:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Conda sürümleri Python.org'un gerisinde kalabilir. Tam olarak Python 3.14.11 sürümünü kullanmak için
yerel kurulum kılavuzundaki [yerel Python seçeneğini izleyin](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Kendine ait gereksinim dosyası olan bir ders için ayrı bir ortam oluşturun ve
SDK yığınlarını karıştırmak yerine o dosyadaki gereksinimleri yükleyin.

Bunları yaptıktan sonra komut satırınızda aşağıdaki komutları çalıştırarak Conda ortamınızı oluşturabilirsiniz/terminalinde

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Herhangi bir sorunla karşılaşırsanız [Conda ortamları kılavuzuna](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) bakın.

### Python destek uzantısıyla Visual Studio Code kullanma

Bu kursta [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) düzenleyicisini ve [Python destek uzantısını](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) kullanmanızı öneririz. Ancak bu bir öneridir; kesin bir gereklilik değildir.

> **Not**: Kurs deposunu VS Code'da açtığınızda projeyi bir kapsayıcı içinde kurma seçeneğiniz vardır. Bunun nedeni, kurs deposunda bulunan [özel `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) dizindir. Bu konuya daha sonra değineceğiz.

> **Not**: Depoyu klonlayıp VS Code'da açtığınızda Python destek uzantısını yüklemeniz otomatik olarak önerilir.

> **Not**: VS Code depoyu bir kapsayıcıda yeniden açmanızı önerirse, Python'ın yerel olarak yüklenmiş sürümünü kullanmak için bu isteği reddedin.

### Tarayıcıda Jupyter kullanma

Proje üzerinde şu ortamı kullanarak da çalışabilirsiniz: [Jupyter ortamında](https://jupyter.org?WT.mc_id=academic-105485-koreyst) doğrudan tarayıcınızda. Hem klasik Jupyter hem de [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) otomatik tamamlama, kod vurgulama gibi özelliklerle oldukça kullanışlı bir geliştirme ortamı sunar.

Jupyter'ı yerel olarak başlatmak için terminali açın/komut satırında kurs dizinine gidin ve şu komutu çalıştırın:

```bash
jupyter notebook
```

veya

```bash
jupyterhub
```

Bu işlem bir Jupyter örneği başlatır; erişim URL'si komut satırı penceresinde gösterilir.

URL'ye eriştiğinizde kursun ana hatlarını görmeniz ve istediğiniz `*.ipynb` dosyaya gidebilmeniz gerekir. Örneğin, `08-building-search-applications/python/oai-solution.ipynb`.

### Kapsayıcıda çalıştırma

Her şeyi bilgisayarınızda veya Codespace'inizde kurmaya alternatif olarak bir [kapsayıcı](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)kullanabilirsiniz. Kurs deposundaki özel `.devcontainer` klasör, VS Code'un projeyi bir kapsayıcı içinde kurmasını sağlar. Codespaces dışında bunun için Docker yüklemeniz gerekir ve açıkçası biraz uğraştırıcıdır; bu nedenle yalnızca kapsayıcılarla çalışma deneyimi olanlara öneririz.

GitHub Codespaces kullanırken API anahtarlarınızı güvende tutmanın en iyi yollarından biri Codespace Gizli Dizileri kullanmaktır. Daha fazla bilgi edinmek için lütfen [Codespaces gizli dizileri yönetimi](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) kılavuzunu izleyin.


## Dersler ve Teknik Gereksinimler

Kursta, Üretken Yapay Zekâ kavramlarını açıklayan “Learn” dersleri ve uygulamalı kod örnekleri içeren “Build” dersleri bulunur; mümkün olduğunda örnekler hem **Python** hem de **TypeScript** ile sunulur.

Birçok kodlama dersi Microsoft Foundry'deki Azure OpenAI'ı kullanır. Bir Azure
aboneliğine, uygun bir model dağıtımına ve örneğin desteklediği kimlik doğrulama yöntemine ihtiyacınız vardır. Model erişimi, bölge, kota ve yaşam döngüsü değişiklik gösterebilir. Her kaynağın API anahtarlarına izin verdiğini veya katalogdaki her modelin dağıtılabildiğini
varsaymak yerine
[sağlayıcı kurulumunu](./03-providers.md?WT.mc_id=academic-105485-koreyst) izleyin
.

Her kodlama dersinde ayrıca kodu ve çıktıları hiçbir şey çalıştırmadan görüntüleyebileceğiniz bir `README.md` dosyası bulunur.

## Azure OpenAI Service'i ilk kez kullanma

Azure OpenAI hizmetini ilk kez kullanıyorsanız, Azure OpenAI Service kaynağının nasıl [oluşturulup dağıtılacağını öğrenmek için lütfen bu kılavuzu izleyin.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## OpenAI API'sini ilk kez kullanma

OpenAI API'sini ilk kez kullanıyorsanız, arayüzün nasıl [oluşturulup kullanılacağını öğrenmek için lütfen kılavuzu izleyin.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Diğer Öğrencilerle Tanışın

Resmî [AI Community Discord sunucumuzda](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) diğer öğrencilerle tanışabileceğiniz kanallar oluşturduk. Burası benzer düşüncelere sahip girişimcilerle, geliştiricilerle, öğrencilerle ve Üretken Yapay Zekâ alanında kendini geliştirmek isteyen herkesle bağlantı kurmak için harika bir yerdir.

[![Discord kanalına katılın](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Proje ekibi de öğrencilere yardımcı olmak için bu Discord sunucusunda bulunacaktır.

## Katkıda Bulunun

Bu kurs, açık kaynaklı bir girişimdir. İyileştirilmesi gereken alanlar veya sorunlar görürseniz lütfen bir [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) oluşturun veya bir [GitHub sorunu](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

bildirin. Proje ekibi tüm katkıları takip edecektir. Açık kaynağa katkıda bulunmak, Üretken Yapay Zekâ alanında kariyerinizi geliştirmek için harika bir yoldur.

Çoğu katkı için, Katılımcı Lisans Sözleşmesi'ni kabul etmeniz gerekir (CLA) ; bu sözleşmede katkınızı kullanma haklarına sahip olduğunuzu ve bu hakları bize verdiğinizi beyan edersiniz. Ayrıntılar için şu adresi ziyaret edin: [CLA, Katılımcı Lisans Sözleşmesi web sitesi](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Önemli: Bu depodaki metinleri çevirirken lütfen makine çevirisi kullanmayın. Çevirileri topluluk aracılığıyla doğrulayacağız; bu nedenle lütfen yalnızca yeterli düzeyde bildiğiniz diller için çeviri yapmayı üstlenin.

Bir pull request gönderdiğinizde CLA botu, CLA sağlamanız gerekip gerekmediğini otomatik olarak belirler ve PR'ı uygun şekilde işaretler ((ör. etiket, yorum)). Botun sağladığı talimatları izlemeniz yeterlidir. CLA'yı kullanan tüm depolar için bunu yalnızca bir kez yapmanız gerekir.

Bu proje, [Microsoft Açık Kaynak Davranış Kuralları'nı](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)benimsemiştir. Daha fazla bilgi için Davranış Kuralları SSS'sini okuyun veya [opencode e-posta adresiyle](mailto:opencode@microsoft.com) ek soru veya yorumlarınız için iletişime geçin.

## Haydi Başlayalım

Bu kursu tamamlamak için gereken adımları tamamladığınıza göre, şimdi başlangıç olarak bir [Üretken Yapay Zekâ ve LLM'lere giriş](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->