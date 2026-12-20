# Yerel Kurulum 🖥️

**Her şeyi kendi dizüstü bilgisayarınızda çalıştırmayı tercih ediyorsanız bu kılavuzu kullanın.**   
İki yolunuz var: **(A) yerel Python + sanal ortam** veya **(B) Docker ile VS Code Dev Container**.  
Size daha kolay geleni seçin; her ikisi de aynı derslere götürür.

**Yerel kod ve yerel çıkarım farklıdır.** Aşağıdaki seçenekler kursun
araçlarını bilgisayarınıza yükler; bulut örnekleri için yine de ilgili sağlayıcı gerekir. Cihaz üzerinde
çıkarım için yerel ortamı ve [Foundry Local tanılama aracını](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
kullanın. Codespaces, dizüstü bilgisayarınızın loopback adresine erişemez ve bir kapsayıcının
`localhost` ifadesi ana bilgisayarı değil, o kapsayıcıyı belirtir.

## 1. Ön koşullar

| Araç               | Sürüm / Notlar                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) önerilir; en az Python 3.12 gerekir |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) 6–9 ve 11. derslerdeki TypeScript örnekleri için |
| **Git**            | En son sürüm (Xcode ile birlikte gelir / Windows için Git / Linux paket yöneticisi)                   |
| **VS Code**        | İsteğe bağlı ancak önerilir <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Yalnızca* B seçeneği için. Ücretsiz kurulum: <https://docs.docker.com/desktop/>                |

> 💡 **İpucu** – Araçları bir terminalde doğrulayın:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

TypeScript örnekleri için, bağımlılıkları yüklemeden önce `node --version` kontrol edin. Her örnek dizininde şunu çalıştırın: `npm ci`, `npm run build`ve `npm start`. Dahil edilen TypeScript 5 derleyicisini kullanmaya devam edin: örnekler `ts-node`kullanır; bunun için TypeScript 7'nin sağlamadığı bir derleyici API'si gerekir.

Python 3.14, Python projesinden hata düzeltmeleri ve güvenlik güncellemeleri alır. Python
3.12 ve 3.13 güvenlik güncellemeleri almaya devam eder, ancak yeni bir ortam için önerilen
başlangıç sürümleri değildir. Bir yorumlayıcı seçerken [Python sürüm durumunu](https://devguide.python.org/versions/)
kontrol edin.

Daha yeni bir Python sürümünün her ders için paketleri olduğunu varsaymak yerine önerilen sürümle başlayın. Özellikle 20. Derste kullanılan FAISS kitaplığı
Python sürümünüz ve işletim sisteminiz için derlenmiş bir sürüm
gerektirir.

## 2. A Seçeneği – Yerel Python (en hızlı)

### 1. Adım Bu depoyu klonlayın

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2. Adım Sanal ortam oluşturup etkinleştirin

Önce şunu çalıştırarak `python --version` terminalinizin hangi yorumlayıcıyı kullandığını kontrol edin.
Mevcut bir ortamı yükseltiyorsanız eski ortamı kopyalamak yerine daha yeni
Python kurulumuyla yeni bir ortam oluşturun. Sanal ortam, bu kursun paketlerini
diğer projelerden ayrı tutar.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ İstem artık şu ifadeyle başlamalıdır: (.venv)—bu, ortamın içinde olduğunuz anlamına gelir.

### 3. Adım Bağımlılıkları yükleyin

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Bir dersin kendine ait bir `requirements.txt`dosyası varsa o ders için ayrı bir sanal ortam oluşturun
ve bunun yerine o dosyayı yükleyin. Böylece SDK sürümleri bir arada tutulur;
örneğin 17. Derste ayrı olarak sabitlenmiş bir Agent Framework yığını kullanılır.

API anahtarları hakkındaki [3. Bölüme geçin](#3-add-your-api-keys)

## 2. B Seçeneği – VS Code Dev Container (Docker)

Bu depoyu ve kursu, Universal imajının .NET, Node.js ve Java araçlarını koruyan ve Python 3.14.11'i seçen bir [geliştirme kapsayıcısıyla](https://containers.dev?WT.mc_id=academic-105485-koreyst) kurduk. Yapılandırma şurada bulunur: `.devcontainer/devcontainer.json`. Bir not defteri açarken **Python (GenAI kursu)** çekirdeğini seçin.

>**Bunu neden seçmeli?**
>Codespaces ile aynı ortam; bağımlılık sapması yok.

### 0. Adım Ek bileşenleri yükleyin

Docker Desktop'ın çalıştığını ```docker --version``` doğrulayın.
VS Code Remote – Containers uzantısı (Kimlik: ms-vscode-remote.remote-containers).

### 1. Adım Depoyu VS Code'da açın

Dosya ▸ Klasör Aç… → generative-ai-for-beginners

VS Code, .devcontainer'ı algılar/ ve bir istem açar.

### 2. Adım Kapsayıcıda yeniden açın

“Kapsayıcıda Yeniden Aç” seçeneğine tıklayın. İlk derleme sırasında Python ve kurs paketleri yüklenirken birkaç dakika beklemeniz gerekebilir.
Terminal istemi göründüğünde kapsayıcının içindesiniz demektir.

## 2. C Seçeneği – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) yükleme için kullanılan hafif bir yükleyicidir [Conda'yı](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python'ı ve birkaç paketi kurar.
Conda'nın kendisi, farklı Python [**sanal ortamlarını**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) ve paketlerini kurmayı ve bunlar arasında geçiş yapmayı kolaylaştıran bir paket yöneticisidir. Ayrıca şu yolla kullanılamayan paketleri yüklemek için de kullanışlıdır: `pip`.

### 0. Adım Miniconda'yı yükleyin

Kurulum için [MiniConda kurulum kılavuzunu](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) izleyin.

```bash
conda --version
```

### 1. Adım Sanal ortam oluşturun

Depo kök dizinindeki `.devcontainer/environment.yml` dosyayı kullanın.

### 2. Adım Ortam dosyanızı hazırlayın

Dosya, Conda'nın `defaults`
kanalında bulunan en yeni Python 3.14 yama sürümünü seçer. Conda paketleri, Python.org'daki bir sürümden daha geç yayımlanabilir; Python 3.14.11 yorumlayıcısına hemen ihtiyacınız varsa
A seçeneğini kullanın.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### 3. Adım Conda ortamınızı oluşturun

Aşağıdaki komutları komut satırı/terminalinizde

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

çalıştırın. Herhangi bir sorunla karşılaşırsanız [Conda ortamları kılavuzuna](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) başvurun.

## 2. D Seçeneği – Klasik Jupyter / Jupyter Lab'ı (tarayıcınızda)

> **Kimler için?**  
> Klasik Jupyter arayüzünü seven veya not defterlerini VS Code olmadan çalıştırmak isteyen herkes.  

### 1. Adım Jupyter'ın yüklü olduğundan emin olun

Jupyter'ı yerel olarak başlatmak için terminali/açın, komut satırında kurs dizinine gidin ve şunu çalıştırın:

```bash
jupyter notebook
```

veya

```bash
jupyterhub
```

Bu işlem bir Jupyter örneği başlatır; erişim URL'si komut satırı penceresinde gösterilir.

URL'ye eriştiğinizde kursun taslağını görmeniz ve istediğiniz `*.ipynb` dosyaya gidebilmeniz gerekir. Örneğin, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. API Anahtarlarınızı Ekleyin

Her tür uygulamayı geliştirirken API anahtarlarınızı güvende tutmanız önemlidir. API anahtarlarını doğrudan kodunuzda saklamamanızı öneririz. Bu bilgileri herkese açık bir depoya kaydetmek, kötü niyetli biri tarafından kullanılması hâlinde güvenlik sorunlarına ve istenmeyen maliyetlere yol açabilir.
Python için bir `.env` dosyası oluşturup Microsoft Foundry Models kimlik bilgilerinizi eklemeye ilişkin adım adım kılavuz:

> **Not:** Bu bölüm, anahtar tabanlı [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) örneklerini yapılandırır. Kaynağınız API anahtarlarını devre dışı bırakıyorsa sırf kurs için anahtarları etkinleştirmeyin: bunun yerine [06. Ders'teki anahtarsız kurulumu](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) veya [17. Dersi](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)kullanın. Foundry Local için bulut anahtarı gerekmez, ancak ilk model/çalışma zamanı indirmeleri ağ bağlantısı gerektirir ve önizleme desteğinin ne zamana kadar devam edeceği doğrulanmamıştır.

1. **Proje Dizininize Gidin**: Terminalinizi veya komut isteminizi açın ve `.env` dosyasını oluşturmak istediğiniz projenizin kök dizinine gidin.

   ```bash
   cd path/to/your/project
   ```

2. **Dosyayı `.env` Oluşturun**: Tercih ettiğiniz metin düzenleyicisini kullanarak şu adla yeni bir dosya oluşturun: `.env`. Komut satırını kullanıyorsanız `touch` (Unix tabanlı sistemlerde) veya `echo` (Windows'ta):

   şunu kullanabilirsiniz:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Dosyayı `.env` Düzenleyin**: dosyasını bir metin düzenleyicide açın `.env` . Örneğin VS Code, Notepad++ veya başka bir düzenleyici (kullanabilirsiniz. Aşağıdaki satırları dosyaya ekleyin ve yer tutucuları gerçek Microsoft Foundry proje uç noktanız ve API anahtarınızla değiştirin:)Dosyayı kaydedin

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Dosyayı Kaydedin**: Değişiklikleri kaydedin ve metin düzenleyicisini kapatın.

5. **Yükleyin `python-dotenv`**: Henüz yüklemediyseniz ortam değişkenlerini `python-dotenv` dosyasından Python uygulamanıza yüklemek için `.env` paketini yüklemeniz gerekir. Şunu kullanarak yükleyebilirsiniz: `pip`:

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

İşlem tamam!! Bir `.env` dosyasını başarıyla oluşturdunuz, Microsoft Foundry Models kimlik bilgilerinizi eklediniz ve bunları Python uygulamanıza yüklediniz.

🔐 .env dosyasını asla depoya kaydetmeyin; zaten .gitignore içindedir.
Sağlayıcıların tüm talimatları şurada: [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Sırada ne var?

| Şunu yapmak istiyorum…          | Şuraya git…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| 1. Derse Başla      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Bir LLM Sağlayıcısı Kur | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Diğer öğrencilerle tanış | [Discord'a katıl](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Sorun Giderme

| Belirti                                   | Çözüm                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Python'ı PATH'e ekleyin veya kurulumdan sonra terminali yeniden açın            |
| `pip` wheel derlenemiyor (Windows)       | `pip install --upgrade pip setuptools wheel` ve sonra yeniden deneyin.        |
| `ModuleNotFoundError: dotenv`             | Şunu çalıştırın: `pip install -r requirements.txt` (ortam yüklenmemiş).   |
| Docker derlemesi başarısız oluyor *Boş alan kalmadı*        | Docker Desktop ▸ *Ayarlar* ▸ *Kaynaklar* → disk boyutunu artırın. |
| VS Code sürekli yeniden açmanızı istiyor         | Her iki Seçeneği de etkinleştirmiş olabilirsiniz; birini seçin: (venv **veya** kapsayıcı)|
| OpenAI 401 / 429 hataları                   | Şunu kontrol edin: `OPENAI_API_KEY` değer / istek hız sınırları.             |
| Conda istenen Python sürümünü bulamıyor    | Seçilen kanalda kullanılabilir sürümleri kontrol edin veya Python.org sürümü için A Seçeneği'ni kullanın. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->