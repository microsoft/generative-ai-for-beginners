# Yerel Kurulum 🖥️

**Her şeyi kendi dizüstü bilgisayarınızda çalıştırmayı tercih ediyorsanız bu kılavuzu kullanın.**   
İki yolunuz var: **(A) yerel Python + sanal ortam** veya **(B) Docker ile VS Code Dev Container**.  
Size en kolay geleni seçin; ikisi de aynı derslere götürür.

## 1. Önkoşullar

| Araç               | Sürüm / Notlar                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (buradan edinin <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) 6-9 ve 11. derslerdeki TypeScript örnekleri için |
| **Git**            | En güncel sürüm (Xcode ile birlikte gelir / Windows için Git / Linux paket yöneticisi)                   |
| **VS Code**        | İsteğe bağlı ancak önerilir <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Yalnızca* B seçeneği için. Ücretsiz yükleme: <https://docs.docker.com/desktop/>                |

> 💡 **İpucu** – Araçları terminalde doğrulayın:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript örnekleri için kontrol edin `node --version` bağımlılıkları yüklemeden önce. Her örnek dizininde şunu çalıştırın `npm ci`, `npm run build`ve `npm start`. Dahil edilen TypeScript 5 derleyicisini kullanmaya devam edin: örnekler `ts-node`kullanıyor ve bu, TypeScript 7'nin sağlamadığı bir derleyici API'si gerektiriyor.

## 2. A Seçeneği – Yerel Python (en hızlı)

### 1. Adım: Bu depoyu klonlayın

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2. Adım: Sanal ortam oluşturun ve etkinleştirin

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ İstem artık şununla başlamalıdır (.venv)—bu, ortamın içindesiniz demektir.

### 3. Adım: Bağımlılıkları yükleyin

```bash
pip install -r requirements.txt
```

API anahtarlarıyla ilgili [Bölüm 3'e geçin](#3-add-your-api-keys)

## 2. B Seçeneği – VS Code Dev Container (Docker)

Bu depoyu ve kursu bir [geliştirme kapsayıcısı](https://containers.dev?WT.mc_id=academic-105485-koreyst) ile kurduk. Bu kapsayıcı, Python 3, .NET, Node.js ve Java geliştirmeyi destekleyebilen Evrensel bir çalışma ortamına sahiptir. İlgili yapılandırma, depomuzun kökündeki `devcontainer.json` klasöründe bulunan `.devcontainer/` dosyada tanımlanmıştır.

>**Bunu neden seçmelisiniz?**
>Codespaces ile aynı ortam; bağımlılık farklılıkları yok.

### 0. Adım: Ek bileşenleri yükleyin

Docker Desktop'ın ```docker --version``` çalıştığını doğrulayın.
VS Code Remote – Containers uzantısı (Kimlik: ms-vscode-remote.remote-containers).

### 1. Adım: Depoyu VS Code'da açın

Dosya ▸ Klasör Aç… → generative-ai-for-beginners

VS Code, .devcontainer'ı algılar/ ve bir istem gösterir.

### 2. Adım: Kapsayıcıda yeniden açın

“Kapsayıcıda Yeniden Aç”a tıklayın. Docker görüntüyü oluşturur (ilk seferinde yaklaşık 3 dakika).
Terminal istemi göründüğünde kapsayıcının içindesiniz demektir.

## 2. C Seçeneği – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) yükleme için kullanılan hafif bir yükleyicidir [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python'ın yanı sıra birkaç paketi de yükler.
Conda'nın kendisi, farklı Python [**sanal ortamlarını**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ve paketlerini kurmayı ve bunlar arasında geçiş yapmayı kolaylaştıran bir paket yöneticisidir. Ayrıca şu yolla kullanılamayan paketleri yüklemek için de kullanışlıdır: `pip`.

### 0. Adım: Miniconda'yı yükleyin

Şu kılavuzu izleyin: [MiniConda yükleme kılavuzu](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) kurulumu tamamlamak için.

```bash
conda --version
```

### 1. Adım: Sanal ortam oluşturun

Yeni bir ortam dosyası oluşturun (*environment.yml*). Codespaces kullanarak takip ediyorsanız bunu şu dizinde oluşturun: `.devcontainer` yani `.devcontainer/environment.yml`.

### 2. Adım: Ortam dosyanızı doldurun

Aşağıdaki kod parçasını dosyanıza ekleyin:  `environment.yml`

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

### 3. Adım: Conda ortamınızı oluşturun

Aşağıdaki komutları komut satırınızda çalıştırın/terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Herhangi bir sorunla karşılaşırsanız [Conda ortamları kılavuzuna](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) bakın.

## 2. D Seçeneği – Klasik Jupyter / Jupyter Lab (tarayıcınızda)

> **Bu kimler için?**  
> Klasik Jupyter arayüzünü seven veya not defterlerini VS Code olmadan çalıştırmak isteyen herkes için.  

### 1. Adım: Jupyter'ın yüklü olduğundan emin olun

Jupyter'ı yerel olarak başlatmak için terminali açın/komut satırında kurs dizinine gidin ve şu komutu çalıştırın:

```bash
jupyter notebook
```

veya

```bash
jupyterhub
```

Bu işlem bir Jupyter örneği başlatır ve erişim URL'si komut satırı penceresinde gösterilir.

URL'ye eriştiğinizde kursun ana hatlarını görmeli ve istediğiniz herhangi bir `*.ipynb` dosyaya gidebilmelisiniz. Örneğin, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. API Anahtarlarınızı Ekleyin

Her tür uygulamayı geliştirirken API anahtarlarınızı güvende tutmanız önemlidir. API anahtarlarını doğrudan kodunuzda saklamamanızı öneririz. Bu bilgileri herkese açık bir depoya göndermek güvenlik sorunlarına, hatta kötü niyetli bir kişi tarafından kullanılırsa istenmeyen maliyetlere yol açabilir.
Python için bir `.env` dosyasının nasıl oluşturulacağını ve Microsoft Foundry Models kimlik bilgilerinizin nasıl ekleneceğini adım adım anlatan kılavuz:

> **Not:** Bu kılavuzda [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [kullanılır. 17. Ders](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) Python 3.11 veya üzerini gerektirir ve model API anahtarları yerine Microsoft Entra ID kimlik doğrulamasını kullanır; o derse özel kurulum adımlarını izleyin. Tamamen çevrimdışı çalışmayı mı tercih ediyorsunuz? Şuraya bakın: [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Proje Dizininize Gidin**: Terminali veya komut istemini açın ve dosyayı oluşturmak istediğiniz projenizin kök dizinine gidin `.env` dosyasını.

   ```bash
   cd path/to/your/project
   ```

2. **Oluşturun `.env` Dosyasını**: Tercih ettiğiniz metin düzenleyicisini kullanarak şu adla yeni bir dosya oluşturun: `.env`. Komut satırını kullanıyorsanız şunu kullanabilirsiniz: `touch` (Unix tabanlı sistemlerde) veya `echo` (Windows'ta):

   Unix tabanlı sistemler:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Düzenleyin `.env` Dosyasını**: dosyasını açın `.env` bir metin düzenleyicisinde ((ör. VS Code, Notepad++ veya başka bir düzenleyici)). Yer tutucuları gerçek Microsoft Foundry proje uç noktanız ve API anahtarınızla değiştirerek aşağıdaki satırları dosyaya ekleyin:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Dosyayı Kaydedin**: Değişiklikleri kaydedin ve metin düzenleyicisini kapatın.

5. **Yükleyin `python-dotenv`**: Henüz yüklemediyseniz, ortam değişkenlerini `python-dotenv` dosyasından Python uygulamanıza yüklemek için `.env` paketini yüklemeniz gerekir. Şunu kullanarak yükleyebilirsiniz: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Python Betiğinizde Ortam Değişkenlerini Yükleyin**: Python betiğinizde, `python-dotenv` dosyasındaki ortam değişkenlerini yüklemek için `.env` paketini kullanın:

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

Hepsi bu kadar!! Bir `.env` dosyasını başarıyla oluşturdunuz, Microsoft Foundry Models kimlik bilgilerinizi eklediniz ve bunları Python uygulamanıza yüklediniz.

🔐 .env dosyasını asla depoya göndermeyin; .gitignore dosyasında zaten yer alıyor.
Sağlayıcıya ilişkin tüm talimatlar şurada: [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Sırada ne var?

| Şunu yapmak istiyorum…          | Şuraya gidin…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| 1. Derse Başla      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Bir LLM Sağlayıcısı Kur | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Diğer öğrencilerle tanış | [Discord'umuza Katıl](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Sorun Giderme

| Belirti                                   | Çözüm                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python'ı PATH'e ekleyin veya yüklemeden sonra terminali yeniden açın            |
| `pip` wheel derlemesi yapılamıyor (Windows)       | `pip install --upgrade pip setuptools wheel` ardından yeniden deneyin.        |
| `ModuleNotFoundError: dotenv`             | Çalıştırın `pip install -r requirements.txt` (env yüklenmemiş).   |
| Docker derlemesi başarısız oluyor *Yeterli boş alan yok*        | Docker Desktop ▸ *Ayarlar* ▸ *Kaynaklar* → disk boyutunu artırın. |
| VS Code sürekli yeniden açmanızı istiyor         | İki seçeneği de etkinleştirmiş olabilirsiniz; birini seçin (venv **veya** kapsayıcı)|
| OpenAI 401 / 429 hataları                   | Kontrol edin: `OPENAI_API_KEY` değerini / istek hızı sınırlarını.             |
| Conda kullanırken hatalar                        | Microsoft AI kitaplıklarını şu komutla yükleyin `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->