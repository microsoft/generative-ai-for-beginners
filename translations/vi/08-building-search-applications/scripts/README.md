# Chuẩn bị dữ liệu bản chép lời

Các tập lệnh chuẩn bị dữ liệu bản chép lời tải xuống bản chép lời video YouTube và chuẩn bị chúng để sử dụng với mẫu Tìm kiếm ngữ nghĩa bằng OpenAI Embeddings và Functions.

Các tập lệnh chuẩn bị dữ liệu bản chép lời đã được kiểm thử trên các bản phát hành mới nhất của Windows 11, macOS Ventura và Ubuntu 22.04 (trở lên).

## Tạo các tài nguyên Azure OpenAI Service cần thiết

> [!IMPORTANT]
> Chúng tôi khuyên bạn nên cập nhật Azure CLI lên phiên bản mới nhất để đảm bảo khả năng tương thích với OpenAI
> Xem [Tài liệu](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Tạo một nhóm tài nguyên

> [!NOTE]
> Trong hướng dẫn này, chúng tôi sử dụng nhóm tài nguyên có tên "semantic-video-search" ở East US.
> Bạn có thể thay đổi tên nhóm tài nguyên, nhưng khi thay đổi vị trí của tài nguyên, 
> hãy kiểm tra [bảng tình trạng khả dụng của mô hình](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Tạo tài nguyên Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Lấy điểm cuối và khóa để sử dụng trong ứng dụng này

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Triển khai các mô hình sau:
   - `text-embedding-3-small` phiên bản `1`, có tên `text-embedding-3-small`
   - `gpt-5-mini` có tên `gpt-5-mini`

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

## Phần mềm cần thiết

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) trở lên

## Biến môi trường

Cần có các biến môi trường sau để chạy các tập lệnh chuẩn bị dữ liệu bản chép lời YouTube.

### Trên Windows

Nên thêm các biến vào biến môi trường `user` của bạn.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` cho [USER] > `New`.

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

### Trên Linux và macOS

Nên thêm các lệnh export sau vào tệp `~/.bashrc` hoặc `~/.zshrc` của bạn.

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## Cài đặt các thư viện Python cần thiết

1. Cài đặt [ứng dụng khách git](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst) nếu chưa được cài đặt.
1. Từ cửa sổ `Terminal`, sao chép mẫu vào thư mục kho lưu trữ mà bạn muốn.

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. Điều hướng đến thư mục `data_prep`.

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. Tạo môi trường ảo Python.

    Trên Windows:

    ```powershell
    python -m venv .venv
    ```

    Trên macOS và Linux:

    ```bash
    python3 -m venv .venv
    ```

1. Kích hoạt môi trường ảo Python.

   Trên Windows:

   ```powershell
   .venv\Scripts\activate
   ```

   Trên macOS và Linux:

   ```bash
   source .venv/bin/activate
   ```

1. Cài đặt các thư viện cần thiết.

   Trên Windows:

   ```powershell
   pip install -r requirements.txt
   ```

   Trên macOS và Linux:

   ```bash
   pip3 install -r requirements.txt
   ```

## Chạy các tập lệnh chuẩn bị dữ liệu bản chép lời YouTube

### Trên Windows

```powershell
.\transcripts_prepare.ps1
```

### Trên macOS và Linux

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->