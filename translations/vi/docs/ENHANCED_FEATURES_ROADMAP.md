# Lộ trình các tính năng nâng cao và cải tiến

Tài liệu này trình bày các cải tiến và nâng cấp được đề xuất cho chương trình học Generative AI for Beginners, dựa trên đánh giá mã toàn diện và phân tích các phương pháp hay nhất trong ngành.

## Tóm tắt điều hành

Cơ sở mã đã được phân tích về bảo mật, chất lượng mã và hiệu quả giảng dạy. Tài liệu này đưa ra các đề xuất cho những sửa lỗi cần thực hiện ngay, các cải tiến trong ngắn hạn và những nâng cấp trong tương lai.

---

## 1. Cải tiến bảo mật (Mức ưu tiên: Nghiêm trọng)

### 1.1 Sửa lỗi ngay lập tức (Đã hoàn tất)

| Vấn đề | Các tệp bị ảnh hưởng | Trạng thái |
|-------|----------------|--------|
| SECRET_KEY được mã hóa cứng | `05-advanced-prompts/python/aoai-solution.py` | Đã sửa |
| Thiếu xác thực env | Nhiều tệp JS/TS | Đã sửa |
| Lời gọi hàm không an toàn | `11-integrating-with-function-calling/js-githubmodels/app.js` | Đã sửa |
| Rò rỉ handle tệp | `08-building-search-applications/scripts/` | Đã sửa |
| Thiếu thời gian chờ yêu cầu | `09-building-image-applications/python/` | Đã sửa |

### 1.2 Các tính năng bảo mật bổ sung được đề xuất

1. **Ví dụ về giới hạn tốc độ**
   - Thêm mã ví dụ minh họa cách triển khai giới hạn tốc độ cho các lệnh gọi API
   - Minh họa các mẫu tăng thời gian chờ theo cấp số nhân

2. **Xoay vòng khóa API**
   - Thêm tài liệu về các phương pháp hay nhất để xoay vòng khóa API
   - Bao gồm ví dụ sử dụng Azure Key Vault hoặc các dịch vụ tương tự

3. **Tích hợp an toàn nội dung**
   - Thêm ví dụ sử dụng Azure Content Safety API
   - Minh họa các mẫu kiểm duyệt đầu vào/đầu ra

---

## 2. Cải thiện chất lượng mã

### 2.1 Đã thêm các tệp cấu hình

| Tệp | Mục đích |
|------|---------|
| `.eslintrc.json` | Quy tắc lint cho JavaScript/TypeScript |
| `.prettierrc` | Tiêu chuẩn định dạng mã |
| `pyproject.toml` | Cấu hình công cụ Python (Black, Ruff, mypy) |

### 2.2 Đã tạo các tiện ích dùng chung

Mô-đun `shared/python/` mới bao gồm:
- `env_utils.py` - Xử lý biến môi trường
- `input_validation.py` - Xác thực và làm sạch dữ liệu đầu vào
- `api_utils.py` - Các trình bao bọc yêu cầu API an toàn

### 2.3 Các cải tiến mã được đề xuất

1. **Phạm vi bao phủ gợi ý kiểu**
   - Thêm gợi ý kiểu vào tất cả các tệp Python
   - Bật chế độ TypeScript nghiêm ngặt trong tất cả các dự án TS

2. **Tiêu chuẩn tài liệu**
   - Thêm docstring cho tất cả các hàm Python
   - Thêm chú thích JSDoc cho tất cả các hàm JavaScript/TypeScript

3. **Khung kiểm thử**
   - Thêm cấu hình pytest và các bài kiểm thử ví dụ _(đã hoàn tất: cấu hình pytest trong `pyproject.toml`; các bài kiểm thử ví dụ cho tiện ích dùng chung trong [`tests/`](../../../tests) chạy trong CI)_
   - Thêm cấu hình Jest cho JavaScript/TypeScript

---

## 3. Cải tiến nội dung giáo dục

### 3.1 Các chủ đề bài học mới

1. **Bảo mật trong ứng dụng AI** (Bài học 22 đề xuất)
   - Tấn công chèn lời nhắc và biện pháp phòng vệ
   - Quản lý khóa API
   - Kiểm duyệt nội dung
   - Giới hạn tốc độ và ngăn chặn lạm dụng

2. **Triển khai trong môi trường sản xuất** (Bài học 23 đề xuất)
   - Đóng gói bằng Docker
   - Quy trình CI/CD
   - Giám sát và ghi nhật ký
   - Quản lý chi phí

3. **Các kỹ thuật RAG nâng cao** (Bài học 24 đề xuất)
   - Tìm kiếm kết hợp (từ khóa + ngữ nghĩa)
   - Chiến lược xếp hạng lại
   - RAG đa phương thức
   - Chỉ số đánh giá

### 3.2 Cải tiến các bài học hiện có

| Bài học | Cải tiến được đề xuất |
|--------|------------------------|
| 06 - Tạo văn bản | Thêm ví dụ về phản hồi truyền trực tuyến |
| 07 - Ứng dụng trò chuyện | Thêm các mẫu ghi nhớ hội thoại |
| 08 - Ứng dụng tìm kiếm | Thêm phần so sánh cơ sở dữ liệu vector |
| 09 - Tạo hình ảnh | Thêm ví dụ về chỉnh sửa/biến thể hình ảnh |
| 11 - Gọi hàm | Thêm cách gọi hàm song song |
| 15 - RAG | Thêm phần so sánh chiến lược chia đoạn |
| 17 - Tác nhân AI | Thêm điều phối đa tác nhân |

---

## 4. Hiện đại hóa API

### 4.1 Các mẫu API đã lỗi thời (Đã hoàn tất di chuyển)

Tất cả các mẫu **trò chuyện** bằng Python và TypeScript đã được chuyển từ Chat Completions API sang **Responses API** (`client.responses.create(...)` → `response.output_text`).

| Mẫu cũ | Mẫu mới | Trạng thái |
|-------------|-------------|--------|
| `openai.api_type = "azure"` / `AzureOpenAI()` (trò chuyện) | `OpenAI(base_url="<endpoint>/openai/v1/")` (Responses API) | Đã hoàn tất |
| `openai.ChatCompletion.create()` / `client.chat.completions.create()` | `client.responses.create(input=...)` → `response.output_text` | Đã hoàn tất |
| `@azure/openai` `OpenAIClient.getChatCompletions()` (TypeScript) | gói `openai` `client.responses.create()` → `response.output_text` | Đã hoàn tất |
| `df.append()` (pandas) | `pd.concat()` | Đã hoàn tất |

> **Lưu ý:** SDK beta `azure-ai-inference` / `@azure-rest/ai-inference` (`client.complete()`) đã ngừng hoạt động vào ngày 2026-08-26. Các mẫu Microsoft Foundry Models hiện sử dụng SDK `openai` với endpoint Foundry `/openai/v1/`: `client.responses.create()` dành cho các mô hình OpenAI như `gpt-5-mini`, và `client.chat.completions.create()` dành cho các mô hình không phải OpenAI (ví dụ: Llama) cùng các bản minh họa `temperature`. `AzureOpenAI()` vẫn được giữ lại có chủ đích ở những nơi còn hợp lệ (embedding và tạo hình ảnh).

### 4.2 Các tính năng API mới cần minh họa

1. **Đầu ra có cấu trúc** (OpenAI)
   - Chế độ JSON
   - Gọi hàm với lược đồ nghiêm ngặt

2. **Khả năng thị giác**
   - Phân tích hình ảnh bằng GPT-4o (thị giác)
   - Lời nhắc đa phương thức

3. **Các công cụ tích hợp sẵn của Responses API** (thay thế Assistants API cũ)
   - Trình thông dịch mã
   - Tìm kiếm tệp
   - Tìm kiếm web và công cụ tùy chỉnh

---

## 5. Cải tiến cơ sở hạ tầng

### 5.1 Cải tiến CI/CD

Đã triển khai trong [`.github/workflows/code-quality.yml`](../../../.github/workflows/code-quality.yml): lint/định dạng Python (Ruff + Black) được **bắt buộc** áp dụng cho mô-đun tiện ích `shared/` được duy trì và chạy ở chế độ **tham khảo** trên phần còn lại của chương trình học, đồng thời có một lượt chạy ESLint tham khảo cho JavaScript/TypeScript. Cấu hình cơ sở minh họa như sau:

```yaml
# .github/workflows/code-quality.yml
name: Code Quality

on: [push, pull_request]

jobs:
  python-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.10'
      - run: pip install ruff black mypy
      - run: ruff check .
      - run: black --check .

  js-lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npx eslint .
```

### 5.2 Quét bảo mật

Đã triển khai trong [`.github/workflows/security.yml`](../../../.github/workflows/security.yml): phân tích CodeQL cho Python và JavaScript/TypeScript (khi push, tạo pull request và theo lịch hằng tuần), cùng với việc rà soát phần phụ thuộc trên các pull request. Cấu hình cơ sở minh họa như sau:

```yaml
# .github/workflows/security.yml
name: Security Scan

on: [push, pull_request]

jobs:
  codeql:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: github/codeql-action/init@v3
        with:
          languages: javascript, python
      - uses: github/codeql-action/analyze@v3

  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/dependency-review-action@v4
```

---

## 6. Cải thiện trải nghiệm nhà phát triển

### 6.1 Cải tiến DevContainer

Đã triển khai trong [`.devcontainer/devcontainer.json`](../../../.devcontainer/devcontainer.json) và [`.devcontainer/post-create.sh`](../../../.devcontainer/post-create.sh): container hiện đi kèm Pylance, trình định dạng Black, Ruff, ESLint, Prettier và các tiện ích mở rộng Copilot; bật tính năng định dạng khi lưu được cấu hình theo cấu hình Black/Prettier của kho lưu trữ; đồng thời cài đặt các công cụ dành cho nhà phát triển (`ruff`, `black`, `mypy`, `pytest`) để có thể tái tạo [quy trình chất lượng mã](../../../.github/workflows/code-quality.yml) cục bộ. Hình ảnh cơ sở `mcr.microsoft.com/devcontainers/universal` đã tích hợp Python và Node, vì vậy không cần thêm tính năng nào. Cấu hình cơ sở minh họa như sau:

```json
{
  "name": "Generative AI for Beginners",
  "image": "mcr.microsoft.com/devcontainers/universal:2",
  "features": {
    "ghcr.io/devcontainers/features/python:1": {
      "version": "3.11"
    },
    "ghcr.io/devcontainers/features/node:1": {
      "version": "20"
    }
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance",
        "ms-toolsai.jupyter",
        "dbaeumer.vscode-eslint",
        "esbenp.prettier-vscode",
        "github.copilot"
      ],
      "settings": {
        "python.formatting.provider": "black",
        "editor.formatOnSave": true
      }
    }
  },
  "postCreateCommand": "pip install -e .[dev] && npm install"
}
```

### 6.2 Sân chơi tương tác

Cân nhắc bổ sung:
- Notebook Jupyter có sẵn khóa API (thông qua môi trường)
- Bản minh họa Gradio/Streamlit dành cho người học bằng hình ảnh
- Câu đố tương tác để đánh giá kiến thức

---

## 7. Hỗ trợ đa ngôn ngữ

### 7.1 Phạm vi hỗ trợ ngôn ngữ hiện tại

| Công nghệ | Các bài học được đề cập | Trạng thái |
|------------|-----------------|--------|
| Python | Tất cả | Hoàn tất |
| TypeScript | 06-09, 11 | Một phần |
| JavaScript | 06-08, 11 | Một phần |
| .NET/C# | Một số | Một phần |

### 7.2 Các đề xuất bổ sung

1. **Go** - Đang ngày càng phổ biến trong các công cụ AI/ML
2. **Rust** - Ứng dụng đòi hỏi hiệu năng cao
3. **Java/Kotlin** - Ứng dụng doanh nghiệp

---

## 8. Tối ưu hóa hiệu năng

### 8.1 Tối ưu hóa ở cấp độ mã

1. **Mẫu Async/Await**
   - Thêm ví dụ bất đồng bộ cho xử lý theo lô
   - Minh họa các lệnh gọi API đồng thời

2. **Chiến lược bộ nhớ đệm**
   - Thêm ví dụ lưu bộ nhớ đệm embedding
   - Minh họa các mẫu lưu bộ nhớ đệm phản hồi

3. **Tối ưu hóa token**
   - Thêm ví dụ sử dụng tiktoken
   - Minh họa các kỹ thuật nén lời nhắc

### 8.2 Ví dụ tối ưu hóa chi phí

Thêm các ví dụ minh họa:
- Lựa chọn mô hình dựa trên độ phức tạp của tác vụ
- Kỹ thuật tạo lời nhắc để sử dụng token hiệu quả
- Xử lý theo lô cho các thao tác hàng loạt

---

## 9. Khả năng tiếp cận và quốc tế hóa

### 9.1 Trạng thái bản dịch hiện tại

Tất cả bản dịch đã **hoàn tất** và được tạo tự động bởi [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst), công cụ tạo và đồng bộ hơn 50 phiên bản ngôn ngữ của chương trình học với bản tiếng Anh. Nội dung đã dịch nằm trong `translations/` và hình ảnh bản địa hóa nằm trong `translated_images/`; danh sách đầy đủ các ngôn ngữ hiện có được công bố ở đầu README của kho lưu trữ.

| Khía cạnh | Trạng thái |
|--------|--------|
| Phạm vi bản dịch | Hoàn tất — hơn 50 ngôn ngữ, tất cả bài học |
| Phương thức dịch | Tự động bằng [Azure Co-op Translator](https://github.com/Azure/co-op-translator?WT.mc_id=academic-105485-koreyst) |
| Đồng bộ với bản tiếng Anh | Có — tự động tạo lại |

### 9.2 Cải thiện khả năng tiếp cận

1. Thêm văn bản thay thế cho tất cả hình ảnh
2. Đảm bảo các mẫu mã có tô sáng cú pháp phù hợp
3. Thêm bản chép lời cho tất cả nội dung video
4. Đảm bảo độ tương phản màu sắc đáp ứng các nguyên tắc WCAG

---

## 10. Ưu tiên triển khai

### Giai đoạn 1: Ngay lập tức (Tuần 1-2)
- [x] Khắc phục các vấn đề bảo mật nghiêm trọng
- [x] Thêm cấu hình chất lượng mã
- [x] Tạo các tiện ích dùng chung
- [x] Tài liệu hóa các hướng dẫn bảo mật

### Giai đoạn 2: Ngắn hạn (Tuần 3-4)
- [x] Cập nhật các mẫu API lỗi thời (Chat Completions → Responses API, Python + TypeScript)
- [ ] Thêm gợi ý kiểu vào tất cả các tệp Python (đã hoàn tất cho mô-đun `shared/` được duy trì; các mẫu trong bài học được giữ đơn giản)
- [x] Thêm quy trình CI/CD cho chất lượng mã
- [x] Tạo quy trình quét bảo mật

### Giai đoạn 3: Trung hạn (Tháng 2-3)
- [ ] Thêm bài học bảo mật mới
- [ ] Thêm bài học triển khai trong môi trường sản xuất
- [x] Cải tiến thiết lập DevContainer
- [ ] Thêm bản minh họa tương tác

### Giai đoạn 4: Dài hạn (Từ tháng 4 trở đi)
- [ ] Thêm bài học RAG nâng cao
- [ ] Mở rộng phạm vi hỗ trợ ngôn ngữ
- [ ] Thêm bộ kiểm thử toàn diện
- [ ] Tạo chương trình cấp chứng chỉ

---

## Kết luận

Lộ trình này đưa ra một phương pháp có cấu trúc để cải thiện chương trình học Generative AI for Beginners. Bằng cách giải quyết các vấn đề bảo mật, hiện đại hóa API và bổ sung nội dung giáo dục, khóa học sẽ giúp học viên chuẩn bị tốt hơn cho việc phát triển ứng dụng AI trong thực tế.

Nếu có câu hỏi hoặc muốn đóng góp, vui lòng tạo issue trong kho lưu trữ GitHub.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->