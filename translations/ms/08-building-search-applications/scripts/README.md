# Persediaan data transkripsi

Skrip persediaan data transkripsi memuat turun transkrip video YouTube dan menyediakannya untuk digunakan dengan contoh Carian Semantik menggunakan Pembenaman dan Fungsi OpenAI.

Skrip persediaan data transkripsi telah diuji pada keluaran terkini Windows 11, macOS Ventura dan Ubuntu 22.04 (dan ke atas).

## Cipta sumber Azure OpenAI Service yang diperlukan

> [!IMPORTANT]
> Kami mengesyorkan anda mengemas kini Azure CLI kepada versi terkini untuk memastikan keserasian dengan OpenAI
> Lihat [Dokumentasi](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Cipta kumpulan sumber

> [!NOTE]
> Untuk arahan ini, kami menggunakan kumpulan sumber bernama "semantic-video-search" di East US.
> Anda boleh menukar nama kumpulan sumber, tetapi apabila menukar lokasi sumber, 
> semak [jadual ketersediaan model](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Cipta sumber Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Dapatkan titik akhir dan kunci untuk digunakan dalam aplikasi ini

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Sebarkan model berikut:
   - `text-embedding-3-small` versi `1`bernama `text-embedding-3-small`
   - `gpt-6-luna` versi `2026-09-22`bernama `gpt-6-luna`; semak [semakan kitar hayat penyedia](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) dan ketersediaan rantau terlebih dahulu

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

## Perisian yang diperlukan

- [Python 3.12 atau lebih baharu](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); Python 3.14.11 disyorkan untuk persekitaran baharu.

## Pemboleh ubah persekitaran

Pemboleh ubah persekitaran berikut diperlukan untuk menjalankan skrip persediaan data transkripsi YouTube.

### Pada Windows

Kami mengesyorkan agar anda menambahkan pemboleh ubah pada `user` pemboleh ubah persekitaran.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` untuk [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Pada Linux dan macOS

Kami mengesyorkan agar anda menambahkan perintah eksport berikut pada `~/.bashrc` atau `~/.zshrc` fail.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Pasang pustaka Python yang diperlukan

Skrip penyediaan data disertakan dalam repositori ini; anda tidak perlu mengklon repositori contoh yang berasingan. Dari akar repositori, buka folder scripts dan cipta persekitaran maya.

Pada Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pada macOS dan Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Jalankan skrip persediaan data transkripsi YouTube

Jalankan perintah untuk sistem pengendalian anda dari folder `08-building-search-applications/scripts` . Skrip ini memanggil YouTube Data API dan Azure OpenAI, yang mungkin dikenakan caj.

### Pada Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### Pada macOS dan Linux

```bash
./prepare_transcripts_ai_show.sh
```

Indeks carian tiga minit ditulis ke `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->