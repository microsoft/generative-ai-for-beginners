# AGENTS.md

## Tổng quan dự án

Kho lưu trữ này chứa chương trình học toàn diện gồm 21 bài học, giảng dạy các kiến thức nền tảng về AI tạo sinh và phát triển ứng dụng. Khóa học được thiết kế cho người mới bắt đầu, bao quát mọi thứ từ các khái niệm cơ bản đến xây dựng ứng dụng sẵn sàng đưa vào môi trường thực tế.

**Công nghệ chính:**
- Python 3.12 trở lên (Khuyến nghị dùng Python 3.14.11) với các thư viện: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript với Node.js và các thư viện: `openai` (Azure OpenAI và Microsoft Foundry Models, cả hai đều thông qua `/openai/v1/` endpoint)
- Bản beta của SDK `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) đã ngừng hoạt động vào ngày 2026-08-26; không sử dụng - hãy dùng `openai` SDK với Foundry `/openai/v1/` endpoint thay thế
- Azure OpenAI Service, OpenAI API và Microsoft Foundry Models (GitHub Models đã ngừng hoạt động vào cuối tháng 7 năm 2026)
- Jupyter Notebooks để học tương tác
- Dev Containers để có môi trường phát triển nhất quán

**Cấu trúc kho lưu trữ:**
- 21 thư mục bài học được đánh số (00-21) chứa README, ví dụ mã và bài tập
- Nhiều cách triển khai: ví dụ bằng Python, TypeScript và đôi khi cả .NET
- Thư mục bản dịch với hơn 40 phiên bản ngôn ngữ
- Cấu hình tập trung thông qua tệp `.env` tệp (dùng `.env.copy` làm mẫu)

## Lệnh thiết lập

### Thiết lập kho lưu trữ ban đầu

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### Thiết lập môi trường Python

Dùng Python 3.14.11 cho các môi trường mới. Phiên bản Python tối thiểu được hỗ trợ là 3.12.
Tạo một môi trường riêng cho các bài học có tệp requirements riêng.

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/Thiết lập TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### Thiết lập Dev Container (Được khuyến nghị)

Kho lưu trữ có kèm một `.devcontainer` cấu hình dành cho GitHub Codespaces hoặc VS Code Dev Containers:

1. Mở kho lưu trữ trong GitHub Codespaces hoặc VS Code có phần mở rộng Dev Containers
2. Dev Container sẽ tự động:
   - Cài đặt các phần phụ thuộc Python từ `requirements.txt`
   - Chạy tập lệnh sau khi tạo (`.devcontainer/post-create.sh`)
   - Thiết lập kernel Jupyter

## Quy trình phát triển

### Biến môi trường

Tất cả bài học cần truy cập API đều sử dụng các biến môi trường được định nghĩa trong `.env`:

- `OPENAI_API_KEY` - Dành cho OpenAI API
- `AZURE_OPENAI_API_KEY` - Dành cho Azure OpenAI trong Microsoft Foundry (Azure OpenAI Service hiện là một phần của Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL endpoint của Azure OpenAI (Endpoint tài nguyên Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Tên triển khai mô hình hoàn thành trò chuyện (mặc định của khóa học: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Tên triển khai mô hình embedding (mặc định của khóa học: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Phiên bản API (mặc định: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Dành cho các mô hình Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL cơ sở của tài nguyên Microsoft Foundry (ví dụ: `https://<resource-name>.services.ai.azure.com`, không có `/models` hậu tố) cho danh mục mô hình đa nhà cung cấp; các ví dụ thêm `/openai/v1/` và sử dụng `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Khóa API Microsoft Foundry Models (thay thế khóa đã ngừng hỗ trợ `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Một mô hình không suy luận (ví dụ: `Llama-3.3-70B-Instruct`) được dùng trong các ví dụ `temperature` vì các mô hình suy luận không hỗ trợ điều khiển lấy mẫu

### Quy ước về mô hình (quan trọng)

- **Mô hình trò chuyện mặc định là `gpt-5-mini`** - một mô hình hiện hành, không bị ngừng hỗ trợ **suy luận** Các mô hình "mini" cũ hỗ trợ temperature. Tính đến năm 2026, chúng (`gpt-4o-mini`, `gpt-4.1-mini`) đang *bị ngừng hỗ trợ*, vì vậy chương trình học thống nhất dùng dòng GPT-5.
- **Các mô hình suy luận từ chối `temperature` và `top_p`**, và sử dụng `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) thay cho `max_tokens`. Đừng **thêm** vào `temperature`/`top_p`/`max_tokens` các ví dụ gọi `gpt-5-mini`.
- **Để minh họa `temperature`**, các ví dụ dùng mô hình **Llama** thông qua endpoint Microsoft Foundry Models (`Llama-3.3-70B-Instruct`) . Hãy điều hướng mô hình suy luận bằng kỹ thuật thiết kế lời nhắc và các tùy chọn điều khiển suy luận thay vì các thông số lấy mẫu. (`AZURE_INFERENCE_CHAT_MODEL`)Fine-tuning
- **bài học 18 (chỉ đề cập)** : GPT-5 chỉ hỗ trợ fine-tuning tăng cường `gpt-4.1-mini`RFT (, không hỗ trợ fine-tuning có giám sát)SFT (được trình bày ở đó.) Các bài học 20
- Mistral (và 21) Meta (vẫn giữ) vì chúng hướng đến các mô hình Mistral `temperature`/`max_tokens` và/Llama, vốn hỗ trợ các tùy chọn này.

### Chạy ví dụ Python

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Chạy ví dụ TypeScript

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### Chạy Jupyter Notebooks

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### Làm việc với các loại bài học khác nhau

- **"Bài học "Tìm hiểu"**: Tập trung vào tài liệu README.md và các khái niệm
- **"Bài học "Thực hành xây dựng"**: Bao gồm các ví dụ mã hoạt động bằng Python và TypeScript
- Mỗi bài học có README.md trình bày lý thuyết, hướng dẫn từng bước về mã và liên kết đến nội dung video

## Hướng dẫn về kiểu mã

### Python

- Dùng `python-dotenv` để quản lý biến môi trường
- Nhập `openai` thư viện để tương tác với API
- Dùng `pylint` để kiểm tra kiểu mã (một số ví dụ có `# pylint: disable=all` để đơn giản hóa)
- Tuân theo quy ước đặt tên PEP 8
- Lưu thông tin xác thực API trong tệp `.env` , không bao giờ đưa vào mã

### TypeScript

- Dùng `dotenv` gói để quản lý biến môi trường
- Cấu hình TypeScript trong `tsconfig.json` cho từng ứng dụng
- Dùng gói `openai` cho cả Azure OpenAI và Microsoft Foundry Models (trỏ ứng dụng khách đến `/openai/v1/` endpoint). Gọi `client.responses.create` cho các mô hình OpenAI như `gpt-5-mini`; dùng `client.chat.completions.create` cho các mô hình không phải OpenAI (ví dụ: Llama, Mistral) và cho các bản minh họa `temperature` dùng thử
- Dùng `nodemon` để phát triển với tính năng tự tải lại
- Biên dịch trước khi chạy: `npm run build` sau đó `npm start`

### Quy ước chung

- Giữ cho các ví dụ mã đơn giản và có tính giáo dục
- Thêm chú thích giải thích các khái niệm chính
- Mã trong mỗi bài học cần độc lập và có thể chạy được
- Dùng quy ước đặt tên nhất quán: `aoai-` tiền tố cho Azure OpenAI, `oai-` cho OpenAI API, `githubmodels-` cho Microsoft Foundry Models (tiền tố cũ được giữ lại từ thời GitHub Models)

## Hướng dẫn tài liệu

### Kiểu Markdown

- Dùng liên kết Markdown có nội dung mô tả, với văn bản liên kết trong dấu ngoặc vuông và URL trong dấu ngoặc đơn
- Các liên kết tương đối phải bắt đầu bằng `./` hoặc `../`
- Tất cả liên kết đến miền Microsoft phải có tracking ID: `?WT.mc_id=academic-105485-koreyst`
- Các liên kết đến thư mục `translations/` được tạo không cần tracking ID; tuy nhiên, các tệp đích phải tồn tại
- Không dùng mã vùng/quốc gia trong URL (tránh dùng `/en-us/`)
- Hình ảnh được lưu trong thư mục `./images` với tên mô tả
- Dùng chữ cái tiếng Anh, chữ số và dấu gạch ngang trong tên tệp

### Hỗ trợ bản dịch

- Kho lưu trữ hỗ trợ hơn 40 ngôn ngữ thông qua GitHub Actions tự động
- Bản dịch được lưu trong thư mục `translations/` thư mục
- Không gửi bản dịch chưa hoàn chỉnh
- Không chấp nhận bản dịch máy
- Hình ảnh đã dịch được lưu trong thư mục `translated_images/` thư mục

## Kiểm thử và xác thực

### Kiểm tra trước khi gửi

Kho lưu trữ này dùng GitHub Actions để xác thực. Trước khi gửi PR:

1. **Kiểm tra liên kết Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **Kiểm thử thủ công**:
   - Kiểm thử ví dụ Python: Kích hoạt venv và chạy các tập lệnh
   - Kiểm thử ví dụ TypeScript: `npm install`, `npm run build`, `npm start`
   - Xác minh các biến môi trường được cấu hình chính xác
   - Kiểm tra để đảm bảo khóa API hoạt động với các ví dụ mã

3. **Ví dụ mã**:
   - Đảm bảo tất cả mã chạy không lỗi
   - Khi phù hợp, hãy kiểm thử với cả Azure OpenAI và OpenAI API
   - Xác minh các ví dụ hoạt động với Microsoft Foundry Models nếu được hỗ trợ

### Kiểm thử tự động

Chạy các bài kiểm thử tiện ích dùng chung và kiểm tra hồi quy mẫu khoa học từ thư mục gốc của kho lưu trữ:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Các bước kiểm tra khoa học chạy mã notebook với các thư viện số thực và phản hồi tổng hợp từ
nhà cung cấp. Chúng không xác thực tính khả dụng của mô hình trực tiếp, thông tin xác thực hoặc
hành vi dịch vụ. Hãy tách riêng các bước kiểm tra nhà cung cấp trực tiếp và tuyệt đối không đưa bí mật vào kho lưu trữ.

## Hướng dẫn tạo Pull Request

### Trước khi gửi

1. Khi phù hợp, hãy kiểm thử các thay đổi mã bằng cả Python và TypeScript
2. Chạy xác thực Markdown (tự động kích hoạt khi tạo PR)
3. Đảm bảo có tracking ID trong tất cả URL Microsoft
4. Kiểm tra các liên kết tương đối hợp lệ
5. Xác minh hình ảnh được tham chiếu chính xác

### Định dạng tiêu đề PR

- Dùng tiêu đề mô tả: `[Lesson 06] Fix Python example typo` hoặc `Update README for lesson 08`
- Khi phù hợp, hãy tham chiếu số issue: `Fixes #123`

### Mô tả PR

- Giải thích những gì đã thay đổi và lý do
- Liên kết đến các issue liên quan
- Với các thay đổi mã, nêu rõ những ví dụ nào đã được kiểm thử
- Với PR bản dịch, hãy bao gồm tất cả các tệp để có bản dịch hoàn chỉnh

### Yêu cầu đóng góp

- Ký Microsoft CLA (tự động ở PR đầu tiên)
- Fork kho lưu trữ vào tài khoản của bạn trước khi thực hiện thay đổi
- Mỗi thay đổi hợp lý tương ứng với một PR (không gộp các sửa lỗi không liên quan)
- Khi có thể, hãy giữ PR tập trung và có phạm vi nhỏ

## Quy trình làm việc thường gặp

### Thêm ví dụ mã mới

1. Đi đến thư mục bài học phù hợp
2. Tạo ví dụ trong thư mục `python/` hoặc `typescript/` thư mục con
3. Tuân theo quy ước đặt tên: `{provider}-{example-name}.{py|ts|js}`
4. Kiểm thử bằng thông tin xác thực API thực tế
5. Ghi lại mọi biến môi trường mới trong README của bài học

### Cập nhật tài liệu

1. Chỉnh sửa README.md trong thư mục bài học
2. Tuân theo hướng dẫn Markdown (tracking ID, liên kết tương đối)
3. Các bản dịch cập nhật được GitHub Actions xử lý (không chỉnh sửa thủ công)
4. Kiểm tra để đảm bảo tất cả liên kết đều hợp lệ

### Làm việc với Dev Containers

1. Kho lưu trữ có bao gồm `.devcontainer/devcontainer.json`
2. Tập lệnh sau khi tạo sẽ tự động cài đặt các phần phụ thuộc Python
3. Các phần mở rộng cho Python và Jupyter được cấu hình sẵn
4. Môi trường dựa trên `mcr.microsoft.com/devcontainers/universal:2.13`, với Python 3.14.11 được chọn thông qua tính năng Python

## Triển khai và xuất bản

Đây là kho lưu trữ phục vụ học tập - không có quy trình triển khai. Người học sử dụng chương trình học thông qua:

1. **Kho lưu trữ GitHub**: Truy cập trực tiếp vào mã và tài liệu
2. **GitHub Codespaces**: Môi trường phát triển tức thì với thiết lập được cấu hình sẵn
3. **Microsoft Learn**: Nội dung có thể được phân phối lại trên nền tảng học tập chính thức
4. **docsify**: Trang tài liệu được tạo từ Markdown (xem `docsifytopdf.js` và `package.json`)

### Xây dựng trang tài liệu

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Khắc phục sự cố

### Các vấn đề thường gặp

**Lỗi nhập Python**:
- Đảm bảo môi trường ảo đã được kích hoạt
- Chạy `pip install -r requirements.txt`
- Kiểm tra phiên bản Python là 3.12 trở lên (Khuyến nghị dùng 3.14.11)

**Lỗi biên dịch TypeScript**:
- Chạy `npm install` trong thư mục ứng dụng cụ thể
- Kiểm tra phiên bản Node.js tương thích
- Xóa `node_modules` và cài đặt lại nếu cần

**Lỗi xác thực API**:
- Xác minh `.env` tệp tồn tại và có các giá trị chính xác
- Kiểm tra khóa API hợp lệ và chưa hết hạn
- Đảm bảo URL endpoint chính xác cho khu vực của bạn

**Thiếu biến môi trường**:
- Sao chép `.env.copy` sang `.env`
- Điền tất cả giá trị bắt buộc cho bài học bạn đang thực hiện
- Khởi động lại ứng dụng sau khi cập nhật `.env`

## Tài nguyên bổ sung

- [Hướng dẫn thiết lập khóa học](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Hướng dẫn đóng góp](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Quy tắc ứng xử](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Chính sách bảo mật](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Bộ sưu tập ví dụ mã nâng cao](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Ghi chú riêng cho dự án

- Đây là kho lưu trữ **phục vụ giáo dục** tập trung vào việc học, không phải mã dành cho môi trường sản xuất
- Các ví dụ được cố ý giữ đơn giản và tập trung vào việc giảng dạy khái niệm
- Chất lượng mã được cân bằng với tính rõ ràng trong giảng dạy
- Mỗi bài học độc lập và có thể hoàn thành riêng
- Kho lưu trữ hỗ trợ nhiều nhà cung cấp API: Azure OpenAI, OpenAI, Microsoft Foundry Models và các nhà cung cấp ngoại tuyến như Foundry Local và Ollama
- Nội dung đa ngôn ngữ với quy trình dịch tự động
- Cộng đồng hoạt động trên Discord để hỏi đáp và hỗ trợ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->