# Transkripsiyon verilerini hazırlama

Transkripsiyon verilerini hazırlama betikleri, YouTube video transkriptlerini indirir ve OpenAI Embeddings ve Functions ile Anlamsal Arama örneğinde kullanılmak üzere hazırlar.

Transkripsiyon verilerini hazırlama betikleri, Windows 11, macOS Ventura ve Ubuntu 22.04'ün en son sürümlerinde test edilmiştir (ve üzeri).

## Gerekli Azure OpenAI Service kaynaklarını oluşturma

> [!IMPORTANT]
> OpenAI ile uyumluluğu sağlamak için Azure CLI'yi en son sürüme güncellemenizi öneririz
> Bkz. [Belgeler](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Bir kaynak grubu oluşturun

> [!NOTE]
> Bu yönergelerde, Doğu ABD'de "semantic-video-search" adlı kaynak grubunu kullanıyoruz.
> Kaynak grubunun adını değiştirebilirsiniz; ancak kaynakların konumunu değiştirirken 
> şunu kontrol edin: [model kullanılabilirlik tablosu](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Bir Azure OpenAI Service kaynağı oluşturun.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Bu uygulamada kullanmak üzere uç noktayı ve anahtarları alın

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Aşağıdaki modelleri dağıtın:
   - `text-embedding-3-small` sürüm `1`, adı `text-embedding-3-small`
   - `gpt-6-luna` sürüm `2026-09-22`, adı `gpt-6-luna`; önce [sağlayıcı yaşam döngüsü incelemesini](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) ve bölgesel kullanılabilirliği kontrol edin

```console
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --scale-settings-scale-type "Standard"
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name gpt-6-luna \
    --model-name gpt-6-luna \
    --model-version "2026-09-22" \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "GlobalStandard"
```

## Gerekli yazılımlar

- [Python 3.12 veya üzeri](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); yeni bir ortam için Python 3.14.11 önerilir.

## Ortam değişkenleri

YouTube transkripsiyon verilerini hazırlama betiklerini çalıştırmak için aşağıdaki ortam değişkenleri gereklidir.

### Windows'ta

Değişkenleri şu ortama eklemeniz önerilir: `user` ortam değişkenleri.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` için [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linux ve macOS'te

Aşağıdaki dışa aktarma komutlarını şu dosyaya eklemeniz önerilir: `~/.bashrc` veya `~/.zshrc` dosyası.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Gerekli Python kitaplıklarını yükleme

Veri hazırlama betikleri bu depoda yer alır; ayrı bir örnek depoyu klonlamanız gerekmez. Depo kök dizininden betikler klasörüne girin ve bir sanal ortam oluşturun.

Windows'ta:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS ve Linux'ta:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## YouTube transkripsiyon verilerini hazırlama betiklerini çalıştırma

İşletim sisteminize uygun komutu şu klasörden çalıştırın: `08-building-search-applications/scripts` Betikler YouTube Data API'yi ve Azure OpenAI'yi çağırır; bu işlemler ücretlendirmeye neden olabilir.

### Windows'ta

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS ve Linux'ta

```bash
./prepare_transcripts_ai_show.sh
```

Üç dakikalık arama dizini şuraya yazılır: `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->