# Yerel Kurulum 🖥️

**Her şeyi kendi dizüstü bilgisayarınızda çalıştırmayı tercih ediyorsanız bu kılavuzu kullanın.**   
İki seçeneğiniz var&#58; **(A) yerel Python &#43; sanal ortam** veya **(B) Docker ile VS Code Dev Container**.  
Hangisi daha kolay geliyorsa onu seçin; ikisi de aynı derslere ulaşmanızı sağlar&#46;

## 1&#46; Ön koşullar

| Araç               | Sürüm / Notlar                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) önerilen; en az Python 3&#46;12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) 6&#45;9 ve 11&#46; derslerdeki TypeScript örnekleri için |
| **Git**            | En son sürüm (Xcode ile birlikte gelir / Git for Windows / Linux paket yöneticisi)                   |
| **VS Code**        | İsteğe bağlı ancak önerilir <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Yalnızca* B Seçeneği için&#46; Ücretsiz kurulum&#58; <https://docs.docker.com/desktop/>                |

> 💡 **İpucu** – Araçları bir terminalde doğrulayın&#58;  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript örnekleri için bağımlılıkları yüklemeden önce şunu kontrol edin&#58; `node --version` &#46; Her örnek dizininde şunları çalıştırın&#58; `npm ci`, `npm run build`, ve `npm start`&#46; Birlikte verilen TypeScript 5 derleyicisini kullanmaya devam edin&#58; örnekler şunu kullanır&#58; `ts-node`, bu da TypeScript 7&#39;nin sağlamadığı bir derleyici API&#39;si gerektirir&#46;

Python 3&#46;14, Python projesinden hata ve güvenlik düzeltmeleri alır&#46; Python
3&#46;12 ve 3&#46;13 güvenlik düzeltmeleri açısından desteklenmeye devam eder, ancak yeni bir ortam için önerilen
başlangıç noktası değildir&#46; Yorumlayıcı seçerken [Python sürüm durumunu](https://devguide.python.org/versions/)
kontrol edin&#46;

Daha yeni bir Python sürümünde her ders için paket bulunduğunu varsaymak yerine
önerilen sürümle başlayın&#46; Özellikle 20&#46; Derste kullanılan FAISS kitaplığı,
Python sürümünüz ve işletim sisteminiz için bir derleme gerektirir&#46;

## 2&#46; A Seçeneği – Yerel Python (en hızlı)

### Adım 1 Bu depoyu klonlayın

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Adım 2 Sanal ortam oluşturun ve etkinleştirin

Öncelikle terminalinizin hangi yorumlayıcıyı kullandığını kontrol etmek için `python --version` çalıştırın&#46;
Mevcut bir ortamı yükseltiyorsanız eski ortamı kopyalamak yerine daha yeni
Python kurulumu ile yeni bir ortam oluşturun&#46; Sanal ortam,
bu kursun paketlerini diğer projelerden ayrı tutar&#46;

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Komut istemi artık şununla başlamalıdır&#58; (.venv)—bu, ortamın içinde olduğunuz anlamına gelir&#46;

### Adım 3 Bağımlılıkları yükleyin

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Bir dersin kendine ait bir `requirements.txt`dosyası varsa o ders için ayrı bir sanal ortam
oluşturun ve bunun yerine o dosyayı kullanarak yükleme yapın&#46; Böylece dersin SDK sürümleri bir arada tutulur;
örneğin 17&#46; Ders, sürümleri ayrıca sabitlenmiş bir Agent Framework yığını kullanır&#46;

3&#46; Bölüme geçin&#58; [API anahtarları](#3-add-your-api-keys)

## 2&#46; B Seçeneği – VS Code Dev Container (Docker)

Bu depoyu ve kursu bir [geliştirme kapsayıcısıyla](https://containers.dev?WT.mc_id=academic-105485-koreyst) kurduk&#46; Bu kapsayıcı Universal imajının &#46;NET, Node&#46;js ve Java araçlarını korur ve Python 3&#46;14&#46;11&#39;i seçer&#46; Yapılandırma şurada bulunur&#58; `.devcontainer/devcontainer.json`&#46; Bir not defteri açarken şu çekirdeği seçin&#58; **Python (GenAI course)** &#46;

>**Neden bunu seçmelisiniz?**
>Codespaces ile aynı ortam; bağımlılıklarda sürüm sapması yok&#46;

### Adım 0 Ek araçları yükleyin

Docker Desktop – şunun çalıştığını doğrulayın&#58; ```docker --version``` &#46;
VS Code Remote – Containers uzantısı (Kimlik&#58; ms&#45;vscode&#45;remote&#46;remote&#45;containers).

### Adım 1 Depoyu VS Code&#39;da açın

Dosya ▸ Klasör Aç… → generative&#45;ai&#45;for&#45;beginners

VS Code &#46;devcontainer dizinini algılar/ ve bir istem gösterir&#46;

### Adım 2 Kapsayıcıda yeniden açın

“Reopen in Container” seçeneğine tıklayın&#46; Python ve kurs paketleri yüklenirken ilk derleme birkaç dakika sürebilir&#46;
Terminal istemi göründüğünde kapsayıcının içindesiniz demektir&#46;

## 2&#46; C Seçeneği – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) şunları yüklemek için kullanılan hafif bir yükleyicidir&#58; [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python ve birkaç paket&#46;
Conda ise farklı Python [**sanal ortamlarını**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ve paketlerini kurmayı ve bunlar arasında geçiş yapmayı kolaylaştıran bir paket yöneticisidir&#46; Ayrıca şu yolla kullanılamayan paketleri yüklemek için de yararlıdır&#58; `pip`.

### Adım 0 Miniconda&#39;yı yükleyin

Kurulum için [MiniConda kurulum kılavuzunu](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) izleyin&#46;

```bash
conda --version
```

### Adım 1 Sanal ortam oluşturun

Depo kökündeki `.devcontainer/environment.yml` dosyasını kullanın&#46;

### Adım 2 Ortam dosyanızı doldurun

Dosya, Conda&#39;nın şu kanalında bulunan en son Python 3&#46;14 yama sürümünü seçer&#58; `defaults`
&#46; Conda paketleri bir Python&#46;org sürümünden daha sonra sunulabilir;
tam olarak Python 3&#46;14&#46;11 yorumlayıcısına hemen ihtiyacınız varsa A Seçeneğini kullanın&#46;

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Adım 3 Conda ortamınızı oluşturun

Aşağıdaki komutları komut satırınızda/terminalinizde çalıştırın

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Herhangi bir sorunla karşılaşırsanız [Conda ortamları kılavuzuna](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) başvurun&#46;

## 2&#46; D Seçeneği – Klasik Jupyter / Jupyter Lab (tarayıcınızda)

> **Bu seçenek kimler için?**  
> Klasik Jupyter arayüzünü seven veya not defterlerini VS Code olmadan çalıştırmak isteyen herkes için&#46;  

### Adım 1 Jupyter&#39;in yüklü olduğundan emin olun

Jupyter&#39;i yerel olarak başlatmak için terminale/komut satırına gidin, kurs dizinine geçin ve şu komutu çalıştırın&#58;

```bash
jupyter notebook
```

veya

```bash
jupyterhub
```

Bu, bir Jupyter örneği başlatır ve erişim URL&#39;si komut satırı penceresinde gösterilir&#46;

URL&#39;ye eriştiğinizde kurs içeriğini görmeli ve herhangi bir `*.ipynb` dosyasına gidebilmelisiniz&#46; Örneğin, `08-building-search-applications/python/oai-solution.ipynb`.

## 3&#46; API Anahtarlarınızı Ekleyin

Her tür uygulamayı geliştirirken API anahtarlarınızı güvende tutmak önemlidir&#46; API anahtarlarını doğrudan kodunuzda saklamamanızı öneririz&#46; Bu bilgileri herkese açık bir depoya commit etmek, kötü niyetli bir kişi tarafından kullanılmaları halinde güvenlik sorunlarına ve hatta istenmeyen maliyetlere yol açabilir&#46;
Python için bir `.env` dosyası oluşturup Microsoft Foundry Models kimlik bilgilerinizi eklemeye yönelik adım adım kılavuz&#58;

> **Not:** Bu kılavuz şunu kullanır&#58; [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [17&#46; Ders](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) aynı asgari Python sürümünü ve model API anahtarları yerine Microsoft Entra ID kimlik doğrulamasını kullanır; dersin kendi kurulum adımlarını izleyin&#46; Tamamen çevrimdışı çalışmayı mı tercih ediyorsunuz? Şuraya bakın&#58; [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Proje Dizininize Gidin**: Terminalinizi veya komut isteminizi açın ve `.env` dosyasını oluşturmak istediğiniz projenizin kök dizinine gidin&#46;

   ```bash
   cd path/to/your/project
   ```

2. **Şu dosyayı oluşturun&#58; `.env` dosyası**: Tercih ettiğiniz metin düzenleyiciyi kullanarak şu adda yeni bir dosya oluşturun&#58; `.env`&#46; Komut satırını kullanıyorsanız şunu kullanabilirsiniz&#58; `touch` (Unix tabanlı sistemlerde) veya `echo` (Windows&#39;ta):

   Unix tabanlı sistemler&#58;

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Şu dosyayı düzenleyin&#58; `.env` dosyası**: Şu dosyayı `.env` bir metin düzenleyicide açın (ör&#46; VS Code, Notepad&#43;&#43; veya başka bir düzenleyici)&#46; Yer tutucuları gerçek Microsoft Foundry proje uç noktanız ve API anahtarınızla değiştirerek aşağıdaki satırları dosyaya ekleyin&#58;

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Dosyayı Kaydedin**: Değişiklikleri kaydedin ve metin düzenleyiciyi kapatın&#46;

5. **Şunu yükleyin&#58; `python-dotenv`**: Henüz yapmadıysanız ortam değişkenlerini şu dosyadan `python-dotenv` Python uygulamanıza yüklemek için şu paketi yüklemeniz gerekir&#58; `.env` &#46; Şunu kullanarak yükleyebilirsiniz&#58; `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Python Betiğinizde Ortam Değişkenlerini Yükleyin**: Python betiğinizde, ortam değişkenlerini şu dosyadan `python-dotenv` yüklemek için şu paketi kullanın&#58; `.env` &#58;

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

İşte bu kadar! Başarıyla bir `.env` dosyası oluşturdunuz, Microsoft Foundry Models kimlik bilgilerinizi eklediniz ve bunları Python uygulamanıza yüklediniz&#46;

🔐 &#46;env dosyasını asla commit etmeyin; zaten &#46;gitignore içinde yer alıyor&#46;
Sağlayıcıya ilişkin tüm talimatlar şurada bulunur&#58; [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4&#46; Sırada ne var?

| Yapmak istediğim…          | Gidilecek yer…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| 1&#46; Derse başlamak      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Bir LLM Sağlayıcısı Kurmak | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Diğer öğrencilerle tanışmak | [Discord sunucumuza katılın](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5&#46; Sorun Giderme

| Belirti                                   | Çözüm                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python&#39;ı PATH&#39;e ekleyin veya kurulumdan sonra terminali yeniden açın            |
| `pip` wheel paketleri derlenemiyor (Windows)       | `pip install --upgrade pip setuptools wheel` ardından yeniden deneyin&#46;        |
| `ModuleNotFoundError: dotenv`             | Şunu çalıştırın&#58; `pip install -r requirements.txt` (ortam yüklenmemiş).   |
| Docker derlemesi başarısız oluyor *Yer kalmadı*        | Docker Desktop ▸ *Ayarlar* ▸ *Kaynaklar* → disk boyutunu artırın&#46; |
| VS Code sürekli yeniden açma istemi gösteriyor         | Her iki seçenek de etkin olabilir; birini seçin (venv **veya** kapsayıcı)|
| OpenAI 401 / 429 hataları                   | Şunu kontrol edin&#58; `OPENAI_API_KEY` değeri / istek hızı sınırları&#46;             |
| Conda istenen Python sürümünü bulamıyor    | Seçilen kanalın kullanılabilir sürümlerini kontrol edin veya Python&#46;org sürümü için A Seçeneğini kullanın&#46; |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->