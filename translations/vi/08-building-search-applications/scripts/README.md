# Chuẩn bị dữ liệu phiên âm

Các tập lệnh chuẩn bị dữ liệu phiên âm tải bản chép lời video YouTube xuống và chuẩn bị chúng để sử dụng với mẫu Tìm kiếm ngữ nghĩa bằng OpenAI Embeddings và Functions.

Các tập lệnh chuẩn bị dữ liệu phiên âm đã được kiểm thử trên các phiên bản mới nhất của Windows 11, macOS Ventura và Ubuntu 22.04 (trở lên).

## Tạo các tài nguyên Azure OpenAI Service cần thiết

> [!IMPORTANT]
> Chúng tôi khuyên bạn nên cập nhật Azure CLI lên phiên bản mới nhất để đảm bảo khả năng tương thích với OpenAI
> Xem [tài liệu](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. Tạo nhóm tài nguyên

> [!NOTE]
> Trong hướng dẫn này, chúng tôi sử dụng nhóm tài nguyên có tên "semantic-video-search" ở East US.
> Bạn có thể thay đổi tên nhóm tài nguyên, nhưng nếu thay đổi vị trí của các tài nguyên, 
> hãy kiểm tra [bảng về tính khả dụng của mô hình](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Tạo tài nguyên Azure OpenAI Service.

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. Lấy endpoint và khóa để sử dụng trong ứng dụng này

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. Triển khai các mô hình sau:
   - `text-embedding-3-small` phiên bản `1`, có tên là `text-embedding-3-small`
   - `gpt-6-luna` phiên bản `2026-09-22`, có tên là `gpt-6-luna`; trước tiên, hãy kiểm tra [đánh giá vòng đời của nhà cung cấp](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) và tính khả dụng theo khu vực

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

## Phần mềm cần thiết

- [Python 3.12 trở lên](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); nên dùng Python 3.14.11 cho môi trường mới.

## Biến môi trường

Cần có các biến môi trường sau để chạy tập lệnh chuẩn bị dữ liệu phiên âm YouTube.

### Trên Windows

Bạn nên thêm các biến vào `user` biến môi trường của mình.
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` cho [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Trên Linux và macOS

Bạn nên thêm các lệnh export sau vào `~/.bashrc` hoặc `~/.zshrc` tệp.

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## Cài đặt các thư viện Python cần thiết

Các tập lệnh chuẩn bị dữ liệu được cung cấp trong kho lưu trữ này; bạn không cần sao chép một kho lưu trữ mẫu riêng. Từ thư mục gốc của kho lưu trữ, hãy vào thư mục scripts và tạo môi trường ảo.

Trên Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Trên macOS và Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Chạy các tập lệnh chuẩn bị dữ liệu phiên âm YouTube

Chạy lệnh dành cho hệ điều hành của bạn từ thư mục `08-building-search-applications/scripts` . Các tập lệnh gọi YouTube Data API và Azure OpenAI, có thể phát sinh phí.

### Trên Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### Trên macOS và Linux

```bash
./prepare_transcripts_ai_show.sh
```

Chỉ mục tìm kiếm dài ba phút được ghi vào `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->