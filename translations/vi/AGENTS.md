# AGENTS.md

## Tổng quan dự án

Kho lưu trữ này chứa chương trình học toàn diện gồm 21 bài về kiến thức cơ bản của Generative AI và phát triển ứng dụng. Khóa học dành cho người mới bắt đầu, bao quát từ các khái niệm cơ bản đến xây dựng ứng dụng sẵn sàng triển khai thực tế.

**Công nghệ chính:**
- Python 3.9+ với các thư viện: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript với Node.js và các thư viện: `openai` (Azure OpenAI và Microsoft Foundry Models, cả hai đều thông qua endpoint `/openai/v1/` này)
- SDK beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) đã ngừng hoạt động vào ngày 2026-08-26; không sử dụng SDK đó - hãy dùng SDK `openai` với endpoint `/openai/v1/` của Foundry thay thế
- Azure OpenAI Service, OpenAI API và Microsoft Foundry Models (GitHub Models đã ngừng hoạt động vào cuối tháng 7 năm 2026)
- Jupyter Notebooks để học tập tương tác
- Dev Containers để có môi trường phát triển nhất quán

**Cấu trúc kho lưu trữ:**
- 21 thư mục bài học được đánh số (00-21) chứa README, ví dụ mã và bài tập
- Nhiều phiên bản triển khai: Python, TypeScript và đôi khi có ví dụ .NET
- Thư mục bản dịch với hơn 40 phiên bản ngôn ngữ
- Cấu hình tập trung qua tệp `.env` này (dùng `.env.copy` làm mẫu)

## Các lệnh thiết lập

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

### Thiết lập Dev Container (Khuyến nghị)

Kho lưu trữ bao gồm cấu hình `.devcontainer` cho GitHub Codespaces hoặc VS Code Dev Containers:

1. Mở kho lưu trữ trong GitHub Codespaces hoặc VS Code có tiện ích Dev Containers
2. Dev Container sẽ tự động:
   - Cài đặt các thư viện Python phụ thuộc từ `requirements.txt`
   - Chạy tập lệnh sau khi tạo (`.devcontainer/post-create.sh`)
   - Thiết lập kernel Jupyter

## Quy trình phát triển

### Biến môi trường

Tất cả bài học yêu cầu truy cập API đều sử dụng các biến môi trường được định nghĩa trong `.env`:

- `OPENAI_API_KEY` - Dùng cho OpenAI API
- `AZURE_OPENAI_API_KEY` - Dùng cho Azure OpenAI trong Microsoft Foundry (Azure OpenAI Service hiện là một phần của Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL endpoint của Azure OpenAI (endpoint tài nguyên Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Tên triển khai mô hình hoàn thành hội thoại (mặc định của khóa học: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Tên triển khai mô hình embedding (mặc định của khóa học: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - Phiên bản API (mặc định: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Dùng cho các mô hình Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL cơ sở của tài nguyên Microsoft Foundry (ví dụ `https://<resource-name>.services.ai.azure.com`, không có `/models` ở cuối) dùng cho danh mục mô hình đa nhà cung cấp; các ví dụ nối thêm `/openai/v1/` và sử dụng SDK `openai` này
- `AZURE_INFERENCE_CREDENTIAL` - Khóa API của Microsoft Foundry Models (thay thế khóa đã ngừng hoạt động `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - Một mô hình không suy luận (ví dụ `Llama-3.3-70B-Instruct`) được các ví dụ `temperature` sử dụng, vì mô hình suy luận không hỗ trợ các tùy chọn điều khiển lấy mẫu

### Quy ước về mô hình (quan trọng)

- **Mô hình hội thoại mặc định là `gpt-5-mini`** - một mô hình **suy luận** hiện hành, chưa bị đánh dấu ngừng hỗ trợ. Tính đến năm 2026, các mô hình "mini" cũ có hỗ trợ điều chỉnh temperature (`gpt-4o-mini`, `gpt-4.1-mini`) đang *bị loại bỏ*, vì vậy chương trình học thống nhất sử dụng họ GPT-5.
- **Các mô hình suy luận không chấp nhận `temperature` và `top_p`**, và sử dụng `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) thay vì `max_tokens`. **Không** thêm `temperature`/`top_p`/`max_tokens` vào các ví dụ gọi `gpt-5-mini`.
- **Để minh họa `temperature`**, các ví dụ sử dụng mô hình **Llama** này (`Llama-3.3-70B-Instruct`) qua endpoint Microsoft Foundry Models (`AZURE_INFERENCE_CHAT_MODEL`). Hãy định hướng các mô hình suy luận bằng kỹ thuật thiết kế prompt và các tùy chọn điều khiển suy luận thay vì các tham số lấy mẫu.
- **Tinh chỉnh (bài 18)** giữ nguyên `gpt-4.1-mini`: GPT-5 chỉ hỗ trợ tinh chỉnh tăng cường (RFT), không hỗ trợ tinh chỉnh có giám sát (SFT) được trình bày ở đó.
- Bài 20 (Mistral) và 21 (Meta) giữ nguyên `temperature`/`max_tokens` vì chúng nhắm đến các mô hình Mistral/Llama có hỗ trợ các tham số này.

### Chạy các ví dụ Python

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### Chạy các ví dụ TypeScript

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

- **"Bài học Learn"**: Tập trung vào tài liệu README.md và các khái niệm
- **"Bài học Build"**: Bao gồm các ví dụ mã chạy được bằng Python và TypeScript
- Mỗi bài học có một README.md chứa lý thuyết, hướng dẫn từng bước về mã và liên kết đến nội dung video

## Hướng dẫn phong cách viết mã

### Python

- Sử dụng `python-dotenv` để quản lý biến môi trường
- Nhập thư viện `openai` để tương tác với API
- Sử dụng `pylint` để kiểm tra mã (một số ví dụ có `# pylint: disable=all` để đơn giản hóa)
- Tuân thủ quy ước đặt tên PEP 8
- Lưu thông tin xác thực API trong tệp `.env` không bao giờ lưu trong mã

### TypeScript

- Sử dụng gói `dotenv` cho các biến môi trường
- Cấu hình TypeScript nằm trong `tsconfig.json` của từng ứng dụng
- Sử dụng gói `openai` cho cả Azure OpenAI và Microsoft Foundry Models (trỏ client đến endpoint `/openai/v1/` này). Gọi `client.responses.create` cho các mô hình OpenAI như `gpt-5-mini`; dùng `client.chat.completions.create` cho các mô hình không thuộc OpenAI (ví dụ Llama, Mistral) và cho các bản minh họa `temperature` này
- Sử dụng `nodemon` để phát triển với tính năng tự tải lại
- Biên dịch trước khi chạy: `npm run build` sau đó `npm start`

### Quy ước chung

- Giữ các ví dụ mã đơn giản và mang tính giáo dục
- Thêm chú thích giải thích các khái niệm chính
- Mã của mỗi bài học phải độc lập và chạy được
- Sử dụng cách đặt tên nhất quán: `aoai-` là tiền tố cho Azure OpenAI, `oai-` cho OpenAI API, `githubmodels-` cho Microsoft Foundry Models (tiền tố cũ được giữ lại từ thời GitHub Models)

## Hướng dẫn viết tài liệu

### Phong cách Markdown

- Tất cả URL phải được bao theo định dạng `[text](../../url)` không có khoảng trắng thừa
- Liên kết tương đối phải bắt đầu bằng `./` hoặc `../`
- Tất cả liên kết đến miền của Microsoft phải có mã theo dõi: `?WT.mc_id=academic-105485-koreyst`
- Không dùng mã ngôn ngữ theo quốc gia trong URL (tránh `/en-us/`)
- Hình ảnh được lưu trong thư mục `./images` với tên mang tính mô tả
- Sử dụng ký tự tiếng Anh, chữ số và dấu gạch ngang trong tên tệp

### Hỗ trợ dịch thuật

- Kho lưu trữ hỗ trợ hơn 40 ngôn ngữ thông qua GitHub Actions tự động
- Bản dịch được lưu trong thư mục `translations/` này
- Không gửi bản dịch chưa hoàn chỉnh
- Không chấp nhận bản dịch máy
- Hình ảnh đã dịch được lưu trong thư mục `translated_images/` này

## Kiểm thử và xác thực

### Kiểm tra trước khi gửi

Kho lưu trữ này sử dụng GitHub Actions để xác thực. Trước khi gửi PR:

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
   - Kiểm thử các ví dụ Python: Kích hoạt venv và chạy các tập lệnh
   - Kiểm thử các ví dụ TypeScript: `npm install`, `npm run build`, `npm start`
   - Xác minh các biến môi trường được cấu hình đúng
   - Kiểm tra xem các khóa API có hoạt động với các ví dụ mã không

3. **Ví dụ mã**:
   - Đảm bảo tất cả mã chạy không có lỗi
   - Kiểm thử với cả Azure OpenAI và OpenAI API khi phù hợp
   - Xác minh các ví dụ hoạt động với Microsoft Foundry Models ở những nơi được hỗ trợ

### Không có kiểm thử tự động

Đây là kho lưu trữ giáo dục tập trung vào hướng dẫn và ví dụ. Không có kiểm thử đơn vị hay kiểm thử tích hợp để chạy. Việc xác thực chủ yếu gồm:
- Kiểm thử thủ công các ví dụ mã
- Dùng GitHub Actions để xác thực Markdown
- Cộng đồng đánh giá nội dung giáo dục

## Hướng dẫn Pull Request

### Trước khi gửi

1. Kiểm thử các thay đổi mã trong cả Python và TypeScript khi phù hợp
2. Chạy xác thực Markdown (được kích hoạt tự động khi tạo PR)
3. Đảm bảo tất cả URL của Microsoft đều có mã theo dõi
4. Kiểm tra các liên kết tương đối hợp lệ
5. Xác minh hình ảnh được tham chiếu đúng

### Định dạng tiêu đề PR

- Sử dụng tiêu đề có tính mô tả: `[Lesson 06] Fix Python example typo` hoặc `Update README for lesson 08`
- Dẫn số issue khi phù hợp: `Fixes #123`

### Mô tả PR

- Giải thích những gì đã thay đổi và lý do
- Liên kết đến các issue liên quan
- Với thay đổi mã, nêu rõ những ví dụ đã được kiểm thử
- Với PR dịch thuật, đưa vào tất cả tệp để tạo bản dịch hoàn chỉnh

### Yêu cầu đóng góp

- Ký Microsoft CLA (tự động trong PR đầu tiên)
- Fork kho lưu trữ về tài khoản của bạn trước khi thay đổi
- Một PR cho mỗi thay đổi logic (không gộp các sửa lỗi không liên quan)
- Giữ PR tập trung và nhỏ gọn khi có thể

## Các quy trình phổ biến

### Thêm ví dụ mã mới

1. Đi đến thư mục bài học thích hợp
2. Tạo ví dụ trong thư mục con `python/` hoặc `typescript/` này
3. Tuân theo quy ước đặt tên: `{provider}-{example-name}.{py|ts|js}`
4. Kiểm thử bằng thông tin xác thực API thực tế
5. Ghi lại mọi biến môi trường mới trong README của bài học

### Cập nhật tài liệu

1. Chỉnh sửa README.md trong thư mục bài học
2. Tuân theo hướng dẫn Markdown (mã theo dõi, liên kết tương đối)
3. Việc cập nhật bản dịch do GitHub Actions xử lý (không chỉnh sửa thủ công)
4. Kiểm tra tất cả liên kết đều hợp lệ

### Làm việc với Dev Containers

1. Kho lưu trữ bao gồm `.devcontainer/devcontainer.json`
2. Tập lệnh sau khi tạo tự động cài đặt các thư viện Python phụ thuộc
3. Các tiện ích cho Python và Jupyter đã được cấu hình sẵn
4. Môi trường dựa trên `mcr.microsoft.com/devcontainers/universal:2.11.2`

## Triển khai và xuất bản

Đây là kho lưu trữ học tập - không có quy trình triển khai. Chương trình học được sử dụng qua:

1. **Kho lưu trữ GitHub**: Truy cập trực tiếp mã và tài liệu
2. **GitHub Codespaces**: Môi trường phát triển tức thời với cấu hình sẵn
3. **Microsoft Learn**: Nội dung có thể được phân phối trên nền tảng học tập chính thức
4. **docsify**: Trang tài liệu được xây dựng từ Markdown (xem `docsifytopdf.js` và `package.json`)

### Xây dựng trang tài liệu

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## Khắc phục sự cố

### Các vấn đề thường gặp

**Lỗi nhập thư viện Python**:
- Đảm bảo môi trường ảo đã được kích hoạt
- Chạy `pip install -r requirements.txt`
- Kiểm tra phiên bản Python là 3.9 trở lên

**Lỗi biên dịch TypeScript**:
- Chạy `npm install` trong thư mục ứng dụng cụ thể
- Kiểm tra phiên bản Node.js có tương thích không
- Xóa `node_modules` và cài đặt lại nếu cần

**Lỗi xác thực API**:
- Xác minh tệp `.env` tồn tại và có các giá trị chính xác
- Kiểm tra các khóa API hợp lệ và chưa hết hạn
- Đảm bảo URL endpoint phù hợp với khu vực của bạn

**Thiếu biến môi trường**:
- Sao chép `.env.copy` sang `.env`
- Điền tất cả giá trị bắt buộc cho bài học bạn đang thực hiện
- Khởi động lại ứng dụng sau khi cập nhật `.env`

## Tài nguyên bổ sung

- [Hướng dẫn thiết lập khóa học](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Hướng dẫn đóng góp](./CONTRIBUTING.md)
- [Quy tắc ứng xử](./CODE_OF_CONDUCT.md)
- [Chính sách bảo mật](./SECURITY.md)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Bộ sưu tập ví dụ mã nâng cao](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Lưu ý riêng cho dự án

- Đây là một **kho lưu trữ giáo dục** tập trung vào học tập, không phải mã dùng trong môi trường thực tế
- Các ví dụ được cố ý giữ đơn giản và tập trung vào việc giảng dạy khái niệm
- Chất lượng mã được cân bằng với tính rõ ràng trong giáo dục
- Mỗi bài học độc lập và có thể hoàn thành riêng
- Kho lưu trữ hỗ trợ nhiều nhà cung cấp API: Azure OpenAI, OpenAI, Microsoft Foundry Models và các nhà cung cấp ngoại tuyến như Foundry Local và Ollama
- Nội dung đa ngôn ngữ với quy trình dịch tự động
- Cộng đồng Discord hoạt động tích cực để giải đáp và hỗ trợ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->