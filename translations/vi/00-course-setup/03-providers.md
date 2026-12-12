# Chọn và cấu hình nhà cung cấp LLM 🔑

Bài tập **cũng có thể** được thiết lập để sử dụng một hoặc nhiều mô hình Ngôn ngữ Lớn (LLM) thông qua nhà cung cấp dịch vụ được hỗ trợ như OpenAI, Azure hoặc Hugging Face. Các dịch vụ này cung cấp _điểm cuối được lưu trữ_ (API) mà chúng ta có thể truy cập bằng chương trình với thông tin xác thực phù hợp (khóa API hoặc token). Trong khóa học này, chúng ta sẽ tìm hiểu các nhà cung cấp sau:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) với nhiều mô hình khác nhau, bao gồm dòng GPT cốt lõi.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) dành cho các mô hình OpenAI, tập trung vào khả năng sẵn sàng cho doanh nghiệp
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) dành cho các mô hình của OpenAI, Meta, Mistral, Cohere, Microsoft và nhiều hãng khác, hỗ trợ xác thực bằng Microsoft Entra ID hoặc khóa API tài nguyên tùy theo điểm cuối
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) dành cho các mô hình nguồn mở và máy chủ suy luận
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) hoặc [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) nếu bạn muốn chạy mô hình hoàn toàn ngoại tuyến trên thiết bị của mình mà không cần đăng ký dịch vụ đám mây

**Bạn cần sử dụng tài khoản của riêng mình cho các bài tập này**. Các bài tập là tùy chọn, vì vậy bạn có thể chọn thiết lập một, tất cả hoặc không nhà cung cấp nào tùy theo sở thích. Dưới đây là một số hướng dẫn đăng ký:

| Đăng ký | Chi phí | Khóa API | Sân chơi | Ghi chú |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Bảng giá](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Dựa trên dự án](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Không cần mã, trên web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Có nhiều mô hình |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Bảng giá](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Hướng dẫn bắt đầu nhanh SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Hướng dẫn bắt đầu nhanh Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Phải đăng ký quyền truy cập trước](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Bảng giá](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Thiết lập dự án](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Cần đăng ký Azure; kiểm tra mô hình/phí sử dụng công cụ, điều kiện dùng thử và hạn mức |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Bảng giá](https://huggingface.co/pricing) | [Mã thông báo truy cập](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat có số lượng mô hình hạn chế](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Miễn phí (chạy trên thiết bị của bạn) | Không bắt buộc | [CLI cục bộ/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | Hoàn toàn ngoại tuyến, điểm cuối tương thích với OpenAI |
| | | | | |

Làm theo hướng dẫn bên dưới để _cấu hình_ kho lưu trữ này để sử dụng với các nhà cung cấp khác nhau. Tên tệp của các bài tập yêu cầu nhà cung cấp cụ thể sẽ có một trong các thẻ sau:

- `aoai` - yêu cầu điểm cuối và khóa Azure OpenAI
- `oai` - yêu cầu điểm cuối và khóa OpenAI
- `hf` - yêu cầu token Hugging Face
- `githubmodels` - tiền tố tên tệp cũ; các mẫu đã di chuyển này yêu cầu điểm cuối và khóa Microsoft Foundry Models

Bạn có thể cấu hình một, không hoặc tất cả các nhà cung cấp. Các bài tập liên quan sẽ báo lỗi nếu thiếu thông tin xác thực.

## Tạo `.env` tệp

Chúng tôi giả định rằng bạn đã đọc hướng dẫn ở trên, đăng ký với nhà cung cấp phù hợp và nhận được thông tin xác thực cần thiết (API_KEY hoặc token). Với Azure OpenAI, chúng tôi cũng giả định rằng bạn có một triển khai Azure OpenAI Service hợp lệ (điểm cuối) với ít nhất một mô hình GPT được triển khai để hoàn tất trò chuyện.

Bước tiếp theo là cấu hình **các biến môi trường cục bộ** như sau:

1. Tìm trong thư mục gốc `.env.copy` tệp có nội dung tương tự như sau:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Sao chép tệp đó thành `.env` bằng lệnh bên dưới. Tệp này được _đưa vào gitignore_, để bảo vệ bí mật.

   ```bash
   cp .env.copy .env
   ```

3. Điền các giá trị (thay thế phần giữ chỗ ở bên phải của `=`) theo mô tả trong phần tiếp theo.

4. (Tùy chọn) Nếu dùng GitHub Codespaces, bạn có thể lưu các biến môi trường dưới dạng _bí mật Codespaces_ được liên kết với kho lưu trữ này. Trong trường hợp đó, bạn không cần thiết lập tệp .env cục bộ. **Tuy nhiên, lưu ý rằng tùy chọn này chỉ hoạt động nếu bạn dùng GitHub Codespaces.** Bạn vẫn cần thiết lập tệp .env nếu dùng Docker Desktop.

## Điền `.env` tệp

Hãy xem nhanh tên các biến để hiểu ý nghĩa của chúng:

| Biến  | Mô tả  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Đây là token truy cập người dùng mà bạn đã thiết lập trong hồ sơ của mình |
| OPENAI_API_KEY | Đây là khóa xác thực để sử dụng dịch vụ cho các điểm cuối OpenAI không thuộc Azure |
| AZURE_OPENAI_API_KEY | Đây là khóa xác thực để sử dụng dịch vụ đó |
| AZURE_OPENAI_ENDPOINT | Đây là điểm cuối đã triển khai cho tài nguyên Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Đây là _mô hình tạo văn bản_ điểm cuối triển khai mô hình |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Đây là _mô hình tạo embedding văn bản_ điểm cuối triển khai mô hình |
| AZURE_INFERENCE_ENDPOINT | Đây là điểm cuối cơ sở của tài nguyên Microsoft Foundry (ví dụ: `https://<resource-name>.services.ai.azure.com`), được dùng cho Microsoft Foundry Models. Các mẫu sẽ nối thêm `/openai/v1/` vào đó |
| AZURE_INFERENCE_CREDENTIAL | Đây là khóa API cho dự án Microsoft Foundry của bạn |
| | |

Lưu ý: Hai biến Azure OpenAI cuối cùng phản ánh mô hình mặc định dùng cho chức năng hoàn tất trò chuyện (tạo văn bản) và tìm kiếm vector (embedding) theo thứ tự tương ứng. Hướng dẫn thiết lập chúng sẽ được nêu trong các bài tập liên quan.

## Cấu hình Azure OpenAI: Từ Portal

> **Lưu ý:** Azure OpenAI Service hiện là một phần của [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Tài nguyên và triển khai vẫn xuất hiện trong Azure Portal, nhưng việc quản lý mô hình hằng ngày (triển khai, sân chơi, giám sát) hiện được thực hiện trong Foundry portal thay vì "Azure OpenAI Studio" độc lập trước đây.

Bạn sẽ tìm thấy giá trị điểm cuối và khóa Azure OpenAI trong [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) vì vậy hãy bắt đầu tại đó.

1. Truy cập [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Nhấp vào tùy chọn **Keys and Endpoint** trong thanh bên (ở menu bên trái).
1. Nhấp vào **Show Keys** - bạn sẽ thấy các mục sau: KEY 1, KEY 2 và Endpoint.
1. Dùng giá trị KEY 1 cho AZURE_OPENAI_API_KEY
1. Dùng giá trị Endpoint cho AZURE_OPENAI_ENDPOINT

Tiếp theo, chúng ta cần các điểm cuối cho những mô hình cụ thể đã triển khai.

1. Nhấp vào tùy chọn **Model deployments** trong thanh bên (menu bên trái) của tài nguyên Azure OpenAI.
1. Trên trang đích, nhấp vào **Go to Microsoft Foundry portal** (hoặc **Manage Deployments**, tùy theo loại tài nguyên)

Thao tác này sẽ đưa bạn đến Microsoft Foundry portal, nơi chúng ta sẽ tìm các giá trị còn lại như mô tả bên dưới.

## Cấu hình Azure OpenAI: Từ Microsoft Foundry portal

1. Đi đến [Microsoft Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **từ tài nguyên của bạn** như mô tả ở trên.
1. Nhấp vào thẻ **Deployments** ở (thanh bên trái) để xem các mô hình hiện được triển khai.
1. Nếu mô hình bạn muốn chưa được triển khai, hãy dùng **Deploy model** để triển khai mô hình đó từ [danh mục mô hình](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Bạn sẽ cần một mô hình _tạo văn bản_ - chúng tôi khuyên dùng: **gpt-5-mini**
1. Bạn sẽ cần một mô hình _tạo embedding văn bản_ - chúng tôi khuyên dùng **text-embedding-3-small**

Bây giờ hãy cập nhật các biến môi trường để phản ánh _tên triển khai_ được sử dụng. Tên này thường giống tên mô hình, trừ khi bạn chủ động đổi tên. Ví dụ, bạn có thể có:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Đừng quên lưu tệp .env khi hoàn tất**. Giờ bạn có thể thoát khỏi tệp và quay lại hướng dẫn chạy notebook.

## Cấu hình OpenAI: Từ hồ sơ

Bạn có thể tìm khóa API OpenAI trong [tài khoản OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Nếu chưa có, bạn có thể đăng ký tài khoản và tạo khóa API. Sau khi có khóa, bạn có thể dùng khóa đó để điền vào biến `OPENAI_API_KEY` trong `.env` tệp.

## Cấu hình Hugging Face: Từ hồ sơ

Bạn có thể tìm token Hugging Face trong hồ sơ, bên dưới mục [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Đừng đăng hoặc chia sẻ token này công khai. Thay vào đó, hãy tạo token mới cho dự án này và sao chép token đó vào `.env` tệp, tại biến `HUGGING_FACE_API_KEY` . _Lưu ý:_ Về mặt kỹ thuật, đây không phải là khóa API mà được dùng để xác thực; chúng tôi giữ nguyên cách gọi này để nhất quán.

## Cấu hình Microsoft Foundry Models: Từ Portal

> **Lưu ý:** Microsoft Foundry Models cung cấp danh mục mô hình từ nhiều nhà cung cấp. Việc sử dụng không nhất thiết miễn phí: hãy kiểm tra hóa đơn đăng ký, giá mô hình và hạn mức. Các mẫu hiện có trong khóa học sử dụng OpenAI SDK tiêu chuẩn thông qua `/openai/v1/` điểm cuối của tài nguyên.

1. Truy cập [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) và tạo (hoặc mở) một dự án Foundry.
1. Duyệt qua [danh mục mô hình](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) và triển khai một mô hình, chẳng hạn như `gpt-5-mini`.
1. Trên trang **Overview** của dự án, sao chép **điểm cuối** và **khóa API**.
1. Dùng giá trị khóa cho `AZURE_INFERENCE_CREDENTIAL` và URL cơ sở của tài nguyên cho `AZURE_INFERENCE_ENDPOINT` trong `.env` tệp của bạn - chỉ cần `https://<resource-name>.services.ai.azure.com`, không có hậu tố `/models` hoặc `/api/projects/...` . Các mẫu sẽ nối thêm `/openai/v1/` vào đó và sử dụng `openai` SDK, vì vậy cùng một điểm cuối hoạt động với các mô hình OpenAI (ví dụ: `gpt-5-mini`) và các mô hình khác trong danh mục (ví dụ: `Llama-3.3-70B-Instruct`).

### Bài học 17: thiết lập agent không cần khóa

[Bài học 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) sử dụng **điểm cuối dự án
thay vì URL cơ sở tài nguyên ở trên. Bài học này yêu cầu Python 3.12+**, hoặc .NET 8 (SDK
, một mô hình đã triển khai và danh tính Entra có vai trò)Foundry User **trước đây là** Azure AI User
(ở **phạm vi phù hợp. Việc tạo tài nguyên**) và triển khai
đòi hỏi thêm quyền./Làm theo
hướng dẫn bắt đầu nhanh về tài nguyên Foundry [.](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Chạy `az login`, chọn đăng ký của bạn, sau đó sao chép
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) của Bài học 17 vào `.env` trong thư mục bài học đó:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

Cài đặt các gói phụ thuộc được ghim phiên bản của bài học thay vì thêm Agent Framework vào môi trường chung của khóa học. Các ví dụ sử dụng
trong Python và `AzureCliCredential` trong .NET. Với các ứng dụng đã triển khai, hãy cấu hình danh tính được quản lý một cách rõ ràng. Không cần khóa API mô hình hoặc thông tin xác thực GitHub.
`DefaultAzureCredential` Đối với các ứng dụng đã triển khai, hãy cấu hình danh tính được quản lý một cách rõ ràng. Không cần khóa API mô hình hoặc thông tin xác thực GitHub.
Không cần khóa API mô hình hoặc thông tin xác thực GitHub.

## Ngoại tuyến / Nhà cung cấp cục bộ

Nếu không muốn dùng đăng ký dịch vụ đám mây, bạn có thể chạy trực tiếp các mô hình mở tương thích trên thiết bị của mình:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** - môi trường chạy trên thiết bị của Microsoft. Công cụ này tự động chọn bộ xử lý thực thi phù hợp nhất (NPU, GPU hoặc CPU) và cung cấp điểm cuối tương thích với OpenAI, do đó bạn có thể dùng lại phần lớn mã mẫu trong khóa học này với rất ít thay đổi. Xem [tài liệu Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) để bắt đầu, hoặc cài đặt bằng `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** - một lựa chọn phổ biến để chạy cục bộ các mô hình mở như Llama, Phi, Mistral và Gemma.

Xem [Bài học 19: Xây dựng với SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) để thực hành với cả hai tùy chọn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->