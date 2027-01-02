# AGENTS.md

## Tổng quan dự án

Kho lưu trữ này chứa chương trình học toàn diện gồm 21 bài, giảng dạy các kiến thức cơ bản về Generative AI và phát triển ứng dụng. Khóa học dành cho người mới bắt đầu, bao quát mọi thứ từ các khái niệm cơ bản đến xây dựng ứng dụng sẵn sàng đưa vào môi trường sản xuất.

**Công nghệ chính:**
- Python 3.12 trở lên (khuyến nghị dùng Python 3.14.11) với các thư viện: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript với Node.js và các thư viện: `openai` (Azure OpenAI và Microsoft Foundry Models, cả hai đều thông qua `/openai/v1/` điểm cuối)
- Bản beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK đã ngừng hoạt động vào ngày 2026-08-26; không sử dụng SDK này — hãy dùng `openai` SDK với điểm cuối Foundry `/openai/v1/` thay vào đó
- Azure OpenAI Service, OpenAI API và Microsoft Foundry Models (GitHub Models đã ngừng hoạt động vào cuối tháng 7 năm 2026)
- Jupyter Notebooks để học tương tác
- Dev Containers để có môi trường phát triển nhất quán

**Cấu trúc kho lưu trữ:**
- 21 thư mục bài học được đánh số (00-21) chứa README, ví dụ mã và bài tập
- Nhiều cách triển khai: ví dụ bằng Python, TypeScript và đôi khi cả .NET
- Thư mục bản dịch với hơn 40 phiên bản ngôn ngữ
- Cấu hình tập trung thông qua tệp `.env` tệp (dùng `.env.copy` làm mẫu)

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

Dùng Python 3.14.11 cho môi trường mới. Phiên bản tối thiểu được hỗ trợ là Python 3.12.
Tạo môi trường riêng cho những bài học có tệp yêu cầu riêng.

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

Kho lưu trữ có kèm cấu hình `.devcontainer` cho GitHub Codespaces hoặc VS Code Dev Containers:

1. Mở kho lưu trữ trong GitHub Codespaces hoặc VS Code có tiện ích Dev Containers
2. Dev Container sẽ tự động:
   - Cài đặt các phần phụ thuộc Python từ `requirements.txt`
   - Chạy tập lệnh sau khi tạo (`.devcontainer/post-create.sh`)
   - Thiết lập kernel Jupyter

## Quy trình phát triển

### Biến môi trường

Tất cả bài học cần truy cập API đều sử dụng các biến môi trường được định nghĩa trong `.env`:

- `OPENAI_API_KEY` - Dành cho OpenAI API
- `OPENAI_IMAGE_MODEL` - Tùy chọn ghi đè trực tiếp ảnh chụp nhanh OpenAI (mặc định: `gpt-image-2.5-flare-2026-09-08`; cổng kiểm soát vòng đời vẫn đang mở)
- `AZURE_OPENAI_API_KEY` - Dành cho Azure OpenAI trong Microsoft Foundry (Azure OpenAI Service hiện là một phần của Microsoft Foundry: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL điểm cuối Azure OpenAI (điểm cuối tài nguyên Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - Tên triển khai mô hình văn bản (ứng viên cho khóa học: `gpt-6-luna`; phiên bản Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - Tên triển khai mô hình embedding (mặc định của khóa học: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - Triển khai hình ảnh riêng cho bài học 09; không bao giờ dùng triển khai văn bản
- `AZURE_OPENAI_API_VERSION` - Phiên bản API (mặc định: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - Dành cho các mô hình Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL cơ sở của tài nguyên Microsoft Foundry (ví dụ: `https://<resource-name>.services.ai.azure.com`, không có `/models` hậu tố) cho danh mục mô hình đa nhà cung cấp; các ví dụ thêm `/openai/v1/` và dùng SDK `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - Khóa API Microsoft Foundry Models (thay thế khóa đã ngừng hoạt động `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - Chỉ dành cho mẫu công thức Python độc lập của Bài học 06: `key` (mặc định) hoặc `entra` bằng thông tin xác thực Azure CLI. Các mẫu khác dùng khóa không đọc tùy chọn này.
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` triển khai được dùng cho công thức độc lập của Bài học 06 và `temperature` các ví dụ đã tắt khả năng suy luận
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` triển khai được dùng cho cả embedding tài liệu lẫn truy vấn trong bài học 20

### Quy ước về mô hình (quan trọng)

- **Xem xét riêng việc ngừng hỗ trợ và ngừng hoạt động.** Đợt xem xét ngày **2026-12-11** nhắm đến **2027-06-11**. Ghi lại nhà cung cấp, đường dẫn lưu trữ, phiên bản chính xác, loại triển khai, giai đoạn vòng đời và ngày tháng. Nhãn GA hoặc việc thiếu ngày tháng không đảm bảo được hỗ trợ. Xem [danh sách kiểm tra vòng đời của nhà cung cấp](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **Ứng viên chuyển đổi mô hình văn bản là `gpt-6-luna`**, dùng Responses API. Ngày ra mắt GA của Azure đã được xác minh là `2026-09-22` cộng với chính sách thông thường 12 tháng, tạo ra mốc ngừng hỗ trợ suy ra từ chính sách là `2027-09-22`; ngày ngừng hoạt động theo lịch được xác định riêng là `2028-03-11`. Điều này hỗ trợ khoảng thời gian xem xét, không phải việc hoàn thành phòng thực hành trực tiếp. Không suy ra ngày tháng chỉ từ chuỗi phiên bản. Ngày ngừng hoạt động của embedding phiên bản 1 không chứng minh dịch vụ sẽ khả dụng cho các gói đăng ký mới trong toàn bộ khoảng thời gian này. OpenAI trực tiếp có vòng đời riêng.
- **Hỗ trợ lấy mẫu tùy thuộc vào từng mô hình.** Các bài tập 04/và 06 sử dụng `gpt-6-luna` thông qua Chat Completions với `reasoning_effort="none"`, `temperature`/`top_p` và `max_completion_tokens`. Không gửi `max_tokens` hoặc cho rằng các mô hình suy luận khác chấp nhận những thiết lập này.
- **Giữ cho ngân sách đầu ra nhỏ vẫn sử dụng được.** Các bài tập văn bản đơn giản có giới hạn token thấp sẽ tắt khả năng suy luận (`reasoning={"effort": "none"}` đối với Responses). Với bài tập cần suy luận, hãy dự trù token cho cả suy luận lẫn đầu ra hiển thị. Giữ lại tất cả các mục đầu ra phản hồi khi trả về kết quả hàm.
- **Giữ nguyên các mục tiêu đang bị chặn.** Bài tập SFT của Bài học 18 và các bài học 20/và 21 về tạo sinh Mistral/Meta vẫn bị chặn trong khoảng thời gian xem xét. Hỗ trợ suy luận hoặc RFT không thể thay thế SFT; nhà phát hành khác không phải là lựa chọn tương đương cho phòng thực hành Mistral/Meta. Bài học 20 tạo lại toàn bộ vector tài liệu/và truy vấn cùng chỉ mục FAISS bằng cùng một triển khai embedding.
- **Hình ảnh sử dụng triển khai và API riêng.** Ứng viên Python của Bài học 09/bản chuyển đổi TypeScript sử dụng `gpt-image-2.5-flare` với Images API v1, chất lượng trung bình và đầu ra PNG/dạng base64, không có phiên bản API được định ngày hoặc API cũ `response_format`. Vòng đời chính xác và việc xác thực hình ảnh trực tiếp vẫn bị chặn; đường dẫn .NET chưa được xác thực.
- **Foundry Local không phải là điểm cuối đám mây có thể thay thế trực tiếp.** Chẩn đoán văn bản đã xác minh với CLI 0.14.0 sử dụng `/v1/chat/completions`, không phải `/openai/v1/responses`đám mây. Thời hạn hỗ trợ bản xem trước chưa được xác định. Phản hồi văn bản Phi được lưu trong bộ nhớ đệm không xác thực embedding, hình ảnh, tác tử được lưu trữ, SFT, Mistral hoặc Meta. Không áp dụng ngày ngừng hoạt động của dịch vụ Azure-hosted cho các trọng số đã tải xuống.
- **Giới hạn phạm vi chẩn đoán cục bộ.** `19-slm/python/foundrylocal-chat.py` phát hiện cổng động của máy chủ hiện có và ID mô hình được lưu trong bộ nhớ đệm mà không khởi động máy chủ hoặc tải mô hình xuống. Hãy dùng máy chủ gốc, không dùng giao diện loopback của Codespace hoặc container.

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

- **"bài học “Learn”**: Tập trung vào tài liệu README.md và các khái niệm
- **"bài học “Build”**: Bao gồm các ví dụ mã hoạt động bằng Python và TypeScript
- Mỗi bài học có README.md trình bày lý thuyết, hướng dẫn từng bước về mã và liên kết đến nội dung video

## Hướng dẫn về kiểu mã

### Python

- Sử dụng `python-dotenv` để quản lý biến môi trường
- Nhập `openai` thư viện để tương tác với API
- Sử dụng `pylint` để lint mã (một số ví dụ có dùng `# pylint: disable=all` để đơn giản hóa)
- Tuân theo quy ước đặt tên PEP 8
- Lưu thông tin xác thực API trong tệp `.env` , tuyệt đối không đưa vào mã

### TypeScript

- Sử dụng `dotenv` gói để quản lý biến môi trường
- Cấu hình TypeScript trong `tsconfig.json` cho từng ứng dụng
- Sử dụng gói `openai` cho Azure OpenAI và Microsoft Foundry Models (trỏ máy khách đến `/openai/v1/` điểm cuối). Gọi `client.responses.create` cho các ví dụ về văn bản và gọi hàm sử dụng `gpt-6-luna`; dùng `client.chat.completions.create` cho các mô hình đặc thù của nhà cung cấp và các bản minh họa nhiệt độ được cấu hình rõ ràng
- Sử dụng `nodemon` để phát triển với tính năng tự tải lại
- Biên dịch trước khi chạy: `npm run build` sau đó `npm start`

### Quy ước chung

- Giữ cho ví dụ mã đơn giản và mang tính giáo dục
- Thêm chú thích giải thích các khái niệm chính
- Mã trong mỗi bài học phải độc lập và có thể chạy được
- Dùng cách đặt tên nhất quán: `aoai-` tiền tố cho Azure OpenAI, `oai-` cho OpenAI API, `githubmodels-` cho Microsoft Foundry Models (tiền tố cũ được giữ lại từ thời GitHub Models)

## Hướng dẫn viết tài liệu

### Phong cách Markdown

- Dùng liên kết Markdown có nội dung mô tả, với văn bản liên kết đặt trong dấu ngoặc vuông và URL trong dấu ngoặc đơn
- Liên kết tương đối phải bắt đầu bằng `./` hoặc `../`
- Tất cả liên kết đến miền Microsoft phải có ID theo dõi: `?WT.mc_id=academic-105485-koreyst`
- Liên kết đến thư mục `translations/` được tạo không cần ID theo dõi; tuy nhiên, các tệp đích vẫn phải tồn tại
- Không dùng locale theo quốc gia trong URL (tránh dùng `/en-us/`)
- Hình ảnh được lưu trong thư mục `./images` với tên mô tả
- Dùng ký tự tiếng Anh, chữ số và dấu gạch ngang trong tên tệp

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
   - Xác minh cấu hình biến môi trường chính xác
   - Kiểm tra để đảm bảo khóa API hoạt động với các ví dụ mã

3. **Ví dụ mã**:
   - Đảm bảo tất cả mã chạy không có lỗi
   - Khi phù hợp, hãy kiểm thử với cả Azure OpenAI và OpenAI API
   - Xác minh các ví dụ hoạt động với Microsoft Foundry Models nếu được hỗ trợ

### Kiểm thử tự động

Chạy các bài kiểm thử tiện ích dùng chung và kiểm tra hồi quy mẫu khoa học từ thư mục gốc của kho lưu trữ:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

Các bước kiểm tra khoa học chạy mã trong notebook với những thư viện số học thực tế và phản hồi tổng hợp từ
nhà cung cấp. Chúng không xác thực khả năng cung cấp mô hình trực tiếp, thông tin xác thực hoặc
hành vi dịch vụ. Hãy tách riêng các bước kiểm tra nhà cung cấp trực tiếp và tuyệt đối không gửi bí mật lên kho lưu trữ.
Các bài kiểm thử yêu cầu mô hình sử dụng OpenAI SDK Python thực tế với một phương thức truyền tải HTTP giả lập;
chúng xác thực quá trình tuần tự hóa yêu cầu và xử lý phản hồi, không xác thực suy luận được lưu trữ.

## Hướng dẫn về Pull Request

### Trước khi gửi

1. Khi phù hợp, hãy kiểm thử các thay đổi mã bằng cả Python và TypeScript
2. Chạy kiểm tra Markdown (được tự động kích hoạt khi tạo PR)
3. Đảm bảo tất cả URL Microsoft đều có ID theo dõi
4. Kiểm tra tính hợp lệ của các liên kết tương đối
5. Xác minh hình ảnh được tham chiếu đúng cách

### Định dạng tiêu đề PR

- Dùng tiêu đề mô tả: `[Lesson 06] Fix Python example typo` hoặc `Update README for lesson 08`
- Khi phù hợp, hãy tham chiếu số issue: `Fixes #123`

### Mô tả PR

- Giải thích nội dung đã thay đổi và lý do
- Liên kết đến các issue liên quan
- Với thay đổi mã, nêu rõ những ví dụ nào đã được kiểm thử
- Với PR bản dịch, hãy bao gồm tất cả các tệp để hoàn thành bản dịch

### Yêu cầu đóng góp

- Ký Microsoft CLA (tự động thực hiện trong PR đầu tiên)
- Fork kho lưu trữ về tài khoản của bạn trước khi thực hiện thay đổi
- Mỗi thay đổi hợp lý chỉ nên có một PR (không gộp các sửa lỗi không liên quan)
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
2. Tuân theo hướng dẫn Markdown (ID theo dõi, liên kết tương đối)
3. Việc cập nhật bản dịch do GitHub Actions xử lý (không chỉnh sửa thủ công)
4. Kiểm tra để đảm bảo tất cả liên kết đều hợp lệ

### Làm việc với Dev Containers

1. Kho lưu trữ có chứa `.devcontainer/devcontainer.json`
2. Tập lệnh sau khi tạo sẽ tự động cài đặt các phần phụ thuộc Python
3. Các tiện ích mở rộng cho Python và Jupyter được cấu hình sẵn
4. Môi trường dựa trên `mcr.microsoft.com/devcontainers/universal:2.13`, với Python 3.14.11 được chọn bởi tính năng Python

## Triển khai và phát hành

Đây là kho lưu trữ phục vụ học tập — không có quy trình triển khai. Chương trình học được sử dụng thông qua:

1. **Kho lưu trữ GitHub**: Truy cập trực tiếp vào mã và tài liệu
2. **GitHub Codespaces**: Môi trường phát triển tức thì với cấu hình được thiết lập sẵn
3. **Microsoft Learn**: Nội dung có thể được phân phối đến nền tảng học tập chính thức
4. **docsify**: Trang tài liệu được xây dựng từ Markdown (xem `docsifytopdf.js` và `package.json`)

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
- Kiểm tra phiên bản Node.js có tương thích không
- Xóa `node_modules` và cài đặt lại nếu cần

**Lỗi xác thực API**:
- Xác minh `.env` tệp tồn tại và có các giá trị chính xác
- Kiểm tra khóa API còn hiệu lực và chưa hết hạn
- Đảm bảo URL điểm cuối chính xác cho khu vực của bạn

**Thiếu biến môi trường**:
- Sao chép `.env.copy` thành `.env`
- Điền tất cả giá trị bắt buộc cho bài học bạn đang thực hiện
- Khởi động lại ứng dụng sau khi cập nhật `.env`

## Tài nguyên bổ sung

- [Hướng dẫn thiết lập khóa học](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [Hướng dẫn đóng góp](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [Quy tắc ứng xử](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [Chính sách bảo mật](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [Bộ sưu tập mẫu mã nâng cao](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## Ghi chú riêng cho dự án

- Đây là một **kho lưu trữ phục vụ giáo dục** tập trung vào việc học, không phải mã dùng trong môi trường thực tế
- Các ví dụ được cố ý thiết kế đơn giản và tập trung vào việc giảng dạy các khái niệm
- Chất lượng mã được cân bằng với tính rõ ràng trong giáo dục
- Mỗi bài học độc lập và có thể hoàn thành riêng
- Kho lưu trữ hỗ trợ nhiều nhà cung cấp API: Azure OpenAI, OpenAI, Microsoft Foundry Models và các nhà cung cấp ngoại tuyến như Foundry Local và Ollama
- Nội dung đa ngôn ngữ với quy trình dịch tự động
- Cộng đồng năng động trên Discord để đặt câu hỏi và nhận hỗ trợ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->