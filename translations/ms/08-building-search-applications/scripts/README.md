# Persediaan data transkripsi

Skrip persediaan data transkripsi memuat turun transkrip video YouTube dan menyediakannya untuk digunakan dengan contoh Carian Semantik menggunakan OpenAI Embeddings dan Functions.

Skrip persediaan data transkripsi telah diuji pada keluaran terkini Windows 11, macOS Ventura dan Ubuntu 22.04 (dan ke atas).

## Cipta sumber Azure OpenAI Service yang diperlukan

> [!IMPORTANT]
> Kami mencadangkan anda mengemas kini Azure CLI kepada versi terkini untuk memastikan keserasian dengan OpenAI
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
   - `text-embedding-3-small` versi `1`, bernama `text-embedding-3-small`
   - `gpt-5-mini` bernama `gpt-5-mini`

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

## Perisian yang diperlukan

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) atau lebih tinggi

## Pemboleh ubah persekitaran

Pemboleh ubah persekitaran berikut diperlukan untuk menjalankan skrip persediaan data transkripsi YouTube.

### Pada Windows

Disyorkan supaya pemboleh ubah ditambahkan pada pemboleh ubah persekitaran `user` anda.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` untuk [USER] > `New`.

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

### Pada Linux dan macOS

Disyorkan supaya eksport berikut ditambahkan pada fail `~/.bashrc` atau `~/.zshrc` anda.

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## Pasang pustaka Python yang diperlukan

1. Pasang [klien git](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst) jika belum dipasang.
1. Dari tetingkap `Terminal`, klon sampel ke folder repo pilihan anda.

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. Navigasi ke folder `data_prep`.

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. Cipta persekitaran maya Python.

    Pada Windows:

    ```powershell
    python -m venv .venv
    ```

    Pada macOS dan Linux:

    ```bash
    python3 -m venv .venv
    ```

1. Aktifkan persekitaran maya Python.

   Pada Windows:

   ```powershell
   .venv\Scripts\activate
   ```

   Pada macOS dan Linux:

   ```bash
   source .venv/bin/activate
   ```

1. Pasang pustaka yang diperlukan.

   Pada Windows:

   ```powershell
   pip install -r requirements.txt
   ```

   Pada macOS dan Linux:

   ```bash
   pip3 install -r requirements.txt
   ```

## Jalankan skrip persediaan data transkripsi YouTube

### Pada Windows

```powershell
.\transcripts_prepare.ps1
```

### Pada macOS dan Linux

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->