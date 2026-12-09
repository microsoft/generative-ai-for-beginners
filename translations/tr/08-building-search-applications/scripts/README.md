# Transkripsiyon verilerini hazırlama

Transkripsiyon verilerini hazırlama betikleri, YouTube video dökümlerini indirir ve bunları OpenAI Embeddings ve Functions ile Semantik Arama örneğinde kullanılmak üzere hazırlar.

Transkripsiyon verilerini hazırlama betikleri, Windows 11, macOS Ventura ve Ubuntu 22.04'ün (ve üzeri sürümlerin) en son sürümlerinde test edilmiştir.

## Gerekli Azure OpenAI Service kaynaklarını oluşturma

> [!IMPORTANT]
> OpenAI ile uyumluluğu sağlamak için Azure CLI'yi en son sürüme güncellemenizi öneririz
> [Belgeler](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst) bölümüne bakın

1. Bir kaynak grubu oluşturun

> [!NOTE]
> Bu yönergelerde, Doğu ABD'de bulunan "semantic-video-search" adlı kaynak grubunu kullanıyoruz.
> Kaynak grubunun adını değiştirebilirsiniz; ancak kaynakların konumunu değiştirirken,
> [model kullanılabilirliği tablosunu](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst) kontrol edin.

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
   - `gpt-5-mini` adı `gpt-5-mini`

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
    --deployment-name gpt-5-mini \
    --model-name gpt-5-mini \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "Standard"
```

## Gerekli yazılımlar

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) veya üzeri

## Ortam değişkenleri

YouTube transkripsiyon verilerini hazırlama betiklerini çalıştırmak için aşağıdaki ortam değişkenleri gereklidir.

### Windows'ta

Değişkenleri `user` ortam değişkenlerinize eklemeniz önerilir.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` for [USER] > `New`.

```text
AZURE_OPENAI_API_KEY  \<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT \<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME \<your Azure OpenAI Service model deployment name>
GOOGLE_DEVELOPER_API_KEY = \<your Google developer API key>
```

<!-- You can add the environment variables to your PowerShell profile.

```powershell
$env:AZURE_OPENAI_API_KEY = "<your Azure OpenAI Service API key>"
$env:AZURE_OPENAI_ENDPOINT = "<your Azure OpenAI Service endpoint>"
$env:AZURE_OPENAI_MODEL_DEPLOYMENT_NAME = "<your Azure OpenAI Service model deployment name>"
$env:GOOGLE_DEVELOPER_API_KEY = "<your Google developer API key>"
``` -->

### Linux ve macOS'ta

Aşağıdaki dışa aktarma komutlarını `~/.bashrc` veya `~/.zshrc` dosyanıza eklemeniz önerilir.

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## Gerekli Python kitaplıklarını yükleme

1. Henüz yüklenmemişse [git istemcisini](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst) yükleyin.
1. Bir `Terminal` penceresinde örneği tercih ettiğiniz depo klasörüne klonlayın.

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. `data_prep` klasörüne gidin.

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. Bir Python sanal ortamı oluşturun.

    Windows'ta:

    ```powershell
    python -m venv .venv
    ```

    macOS ve Linux'ta:

    ```bash
    python3 -m venv .venv
    ```

1. Python sanal ortamını etkinleştirin.

   Windows'ta:

   ```powershell
   .venv\Scripts\activate
   ```

   macOS ve Linux'ta:

   ```bash
   source .venv/bin/activate
   ```

1. Gerekli kitaplıkları yükleyin.

   Windows'ta:

   ```powershell
   pip install -r requirements.txt
   ```

   macOS ve Linux'ta:

   ```bash
   pip3 install -r requirements.txt
   ```

## YouTube transkripsiyon verilerini hazırlama betiklerini çalıştırma

### Windows'ta

```powershell
.\transcripts_prepare.ps1
```

### macOS ve Linux'ta

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->