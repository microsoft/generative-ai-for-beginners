# Nhật ký thay đổi

Tất cả các thay đổi đáng chú ý đối với chương trình học Generative AI for Beginners đều được ghi lại trong tệp này.

Định dạng dựa trên [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Vì đây là một
chương trình học chứ không phải gói phần mềm có phiên bản, các mục được nhóm theo ngày.

## [2026-12-04] — Làm mới bài học 17 về phát triển tác tử

### Đã thay đổi

- Đặt Microsoft Agent Framework làm framework chính cho bài học 17, thay thế các hướng dẫn cũ về
  executor và dự án nghiên cứu bằng Foundry Models, vòng đời tác tử được quản lý,
  quyền công cụ, khả năng quan sát và quy trình làm việc cho một công ty khởi nghiệp trong lĩnh vực giáo dục.
- Bổ sung các mẫu Python 3.11+ được ghim phiên bản và một phiên bản tương đương .NET sử dụng Entra ID, công cụ có kiểu
  và phiên làm việc được lưu giữ; cập nhật hướng dẫn thiết lập dùng chung và văn bản thay thế của hình ảnh.
- Đánh dấu các bản dịch được tạo và siêu dữ liệu hình ảnh để tạo lại theo quy trình;
  các tệp đã dịch được giữ nguyên.

## [2026-11-03] — Chuyển đổi khỏi Azure AI Inference SDK đã ngừng hỗ trợ

### Đã thay đổi

- SDK beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) đã ngừng hỗ trợ vào
  [đã ngừng hỗ trợ vào 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Các mẫu Microsoft Foundry Models trong bài học 04, 06, 07, 08, 11 và 21 (`githubmodels-*` và
  `js-githubmodels`) hiện sử dụng SDK ổn định `openai` với endpoint Foundry: `/openai/v1/` cho
  `client.responses.create()` cho `gpt-5-mini`, và `client.chat.completions.create()` cho các
  Llama `temperature` bản demo và các mô hình Llama trong bài học 21. Mẫu gọi công cụ JS ở bài học 11 hiện sử dụng
  Responses API `function_call` / `function_call_output` các mục.
- `AZURE_INFERENCE_ENDPOINT` hiện là URL cơ sở của tài nguyên Foundry
  (`https://<resource-name>.services.ai.azure.com`, không có `/models` hậu tố); các mẫu sẽ nối thêm `/openai/v1/`.
- Đã loại bỏ `azure-ai-inference` khỏi `requirements.txt`, `pyproject.toml`, và khỏi môi trường dev container
  môi trường, và `@azure-rest/ai-inference` / `@azure/core-auth` khỏi thư mục gốc và các tệp
  `js-githubmodels` `package.json` Nâng mức tối thiểu của Python `openai` lên `>=1.66.0` (Responses API).

## [2026-07-16] — Xác thực nội dung + tài nguyên hình ảnh bài học 09

### Đã thay đổi

- **Bài học 10 (ứng dụng AI low-code):** đã cập nhật hai `docs.microsoft.com/powerapps/...` Dataverse
  liên kết đã ngừng hoạt động thành các liên kết hiện tại `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (đã xác minh là còn hoạt động).
- **Bài học 17 (tác tử AI):** đã hiện đại hóa một ví dụ mô hình lỗi thời (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) và tên triển khai giữ chỗ trong mẫu Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Thư mục gốc `README.md`:** đã bổ sung `?WT.mc_id=academic-105485-koreyst` ID theo dõi còn thiếu vào liên kết
  *Microsoft for Startups* .
- **Tài nguyên hình ảnh bài học 09** được tạo lại bằng `gpt-image` mô hình: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, và
  `images/startup.png` (cặp hình ảnh trước/sau của ví dụ chỉnh sửa được tạo bằng một
  `client.images.edit` lệnh gọi thực tế với mặt nạ được tạo).

### Đã xác thực

- Đã kiểm tra README của các bài học 01, 03, 05, 12, 14 và 16 — tất cả đều cập nhật (với cách đặt tên và liên kết Microsoft Foundry chính xác
  ; không cần thay đổi.); không cần thay đổi.
- Đã chạy xác thực Markdown toàn diện trên cả 41 tệp Markdown trong kho lưu trữ (không bao gồm bản dịch) để tìm
  đường dẫn tài liệu đã lỗi thời, `/en-us/` địa phương Microsoft, tên sản phẩm/mô hình lỗi thời, ID theo dõi còn thiếu
  và liên kết tương đối đến hình ảnh bị hỏng/. Chỉ có một trường hợp *thiếu ID theo dõi của Microsoft for Startups* có thể xử lý; mọi cảnh báo khác đều được xác nhận là dương tính giả
  có thể xử lý; mọi cảnh báo khác đều được xác nhận là dương tính giả (các liên kết bản dịch được tạo tự động,
  các phần giữ chỗ đã chú thích và URL cấu trúc của bên thứ ba `/en/` URL cấu trúc).

## [2026-07-15] — Bài học 09 (Ứng dụng hình ảnh) Viết lại cho các mô hình GPT Image

### Đã thay đổi

- **Viết lại bài học 09 “Xây dựng ứng dụng tạo hình ảnh"** dựa trên họ mô hình hiện tại **`gpt-image`**
  mô hình (mặc định **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` cũng đã được cung cấp rộng rãi), thay thế nội dung
  DALL·E 2/3 đã lỗi thời. Các chỉnh sửa chính:
  - `gpt-image` các mô hình trả về hình ảnh dưới dạng **base64 (`b64_json`)**, thay vì tải xuống một
    `base64.b64decode(...)` thay vì tải xuống một `url` với `requests`.
  - Nâng phiên bản API hình ảnh lên `2025-04-01-preview`.
  - Thay thế phần “temperature” được dựng lên (các mô hình hình ảnh không nhận `temperature`) và phần nội dung chỉ dành cho
    biến thể hình ảnh DALL·E-2 **biến thể** bằng phần **chỉnh sửa hình ảnh** (mặt nạ/inpainting) .
  - Đã cập nhật `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, cả hai
    sổ tay bài tập (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)và sổ tay .NET `.dib` .

### Đã xóa

- Đã xóa phần `python/aoai-app-variation.py` và `python/oai-app-variation.py` mẫu
  (`images.create_variation` chỉ dành cho DALL·E-2 và không được `gpt-image`).
- Đã xóa 4 tài nguyên hình ảnh không còn được tham chiếu, gắn với phần so sánh temperature đã bị xóa
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Đã loại bỏ `requests` phần phụ thuộc không cần thiết khỏi các mẫu Python và requirements của bài học.

### Đã xác thực

- Đã chạy `aoai-app.py` đầu cuối với một mô hình đã triển khai `gpt-image-1.5` và xác nhận luồng giải mã
  và lưu/tạo ra tệp PNG. Đã xác nhận các sổ tay là JSON hợp lệ.

## [2026-07-14] — Cập nhật mô hình mặc định + hướng dẫn về mô hình suy luận

### Đã thay đổi

- **Mô hình chat mặc định `gpt-4o-mini` → `gpt-5-mini`** trong các mẫu có thể chạy của chương trình học,
  tài liệu và cấu hình. Thay đổi này xuất phát từ trạng thái vòng đời mô hình: trên Microsoft Foundry,
  `gpt-4o-mini` (ngừng hoạt động vào 2026-10-01) và toàn bộ `gpt-4.1` họ mô hình (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, ngừng hoạt động vào 2026-10-14) đang **bị ngừng hỗ trợ**, trong khi **họ GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) đã được cung cấp rộng rãi** (ngừng hoạt động vào 2027-02-06). Đã cập nhật:
  - `.env.copy`, `00-course-setup/03-providers.md` (triển khai được đề xuất và `az cognitiveservices`
    các lệnh triển khai), cùng README của bài học 04, 06, 07 và 15.
  - Các mẫu Python trong bài học 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) và tập lệnh bài học 08.
  - TypeScript / Các mẫu JavaScript trong bài học 06, 07 và 11, cùng `.dib` các sổ tay .NET cho
    bài học 06 và 07.
  - Sổ tay bài tập trong bài học 04, 06, 07 và 11 (các ô mã), cùng `shared/python/api_utils.py`
    các ví dụ trong docstring.
- **Hướng dẫn về tham số mô hình suy luận (mới).** `gpt-5-mini` là một *mô hình suy luận* : mô hình này không **hỗ trợ**
  tham số này `temperature`/`top_p`, và sử dụng `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) thay cho `max_tokens`. Theo đó:
  - Đã xóa `temperature`/`top_p`/`max_tokens` khỏi các mẫu hiện mặc định sử dụng `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, và README RAG của bài học 15).
  - Đã thêm ghi chú **"Mô hình suy luận không sử dụng `temperature`"** vào bài học 06, giải thích rằng
    các mô hình suy luận được điều khiển bằng **kỹ thuật viết lời nhắc + các tùy chọn điều khiển suy luận** thay vì
    các tham số lấy mẫu, trong khi `temperature`/`top_p` vẫn phù hợp với các mô hình không suy luận
    (GPT-4.x, Mistral, Llama, Phi, các mô hình mở).
- **`gpt-5-mini` không được dùng cho hướng dẫn tinh chỉnh (bài học 18).** GPT-5 chỉ hỗ trợ
  tinh chỉnh tăng cường (RFT); hướng dẫn tinh chỉnh có giám sát của bài học 18 (SFT) vẫn giữ
  `gpt-4.1-mini`, vốn hỗ trợ SFT/DPO.
- **Các bản demo Temperature sử dụng mô hình Llama.** Để tiếp tục hướng dẫn về `temperature` (những mô hình suy luận
  từ chối), một mô hình `Llama-3.3-70B-Instruct` được dùng thông qua endpoint Foundry Models. Đã thêm biến mới
  `AZURE_INFERENCE_CHAT_MODEL` để `.env.copy`; các sổ tay bài học 04 và/06 `githubmodels` đã đọc biến đó
  và `06` `js-githubmodels` mẫu đọc biến đó (dùng giá trị dự phòng là `Llama-3.3-70B-Instruct`) và giữ nguyên các
  `temperature`/`top_p`/`max_tokens` bản demo.
- **JS / Các mẫu .NET được cập nhật cho GPT-5.** Đã xóa `temperature`/`top_p`/`max_tokens` khỏi các mẫu GPT-5
  các mẫu (`06` `recipe-app` TypeScript, `06` `.dib` .NET — đồng thời tăng `MaxOutputTokenCount`
  để đầu ra suy luận không bị cắt cụt). Mẫu `06` `js-githubmodels` hiện sử dụng Llama để giữ lại phần
  bản demo temperature. Phần ghi chú `.dib` nêu rằng `Azure.AI.Inference` + mô hình Llama là cách để
  minh họa `Temperature` trong .NET.
- Giữ nguyên `gpt-4o-mini` / `gpt-5-mini` ở những nơi chúng vẫn còn chính xác: `tiktoken` tham chiếu đến mã hóa token
  danh sách tính khả dụng của mô hình trong danh mục và các mô hình giọng nói của bài học 02 (`gpt-4o-transcribe`).
- Các mẫu Mistral của bài học 20 (Mistral) và Meta của bài học 21 (Meta) vẫn giữ `temperature`/`max_tokens` vì chúng nhắm đến
  các mô hình Mistral/và Llama, vốn hỗ trợ các tham số đó.

## [2026-07-06] — Làm mới và hiện đại hóa nội dung

Một đợt làm mới toàn diện để chương trình học chính xác với năm 2026: API hiện đại, tên sản phẩm và
tên mô hình hiện tại, hướng dẫn nhà cung cấp được cập nhật và công cụ cải thiện trải nghiệm nhà phát triển mới.

### Đã thêm

- **Microsoft Agent Framework** mục trong bài học `17-ai-agents` về tác tử chat đơn,
  công cụ/gọi hàm, Azure OpenAI (Microsoft Foundry) cấu hình và điều phối quy trình làm việc nhiều tác tử
  điều phối quy trình làm việc (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** được mô tả là nhà cung cấp ngoại tuyến / trên thiết bị (cùng với Ollama) trong
  `00-course-setup/03-providers.md` và bài học `19-slm`.
- **Quy trình tích hợp liên tục**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (được áp dụng bắt buộc cho `shared/`
    mô-đun được duy trì, khuyến nghị cho phần còn lại của chương trình học), một lượt chạy ESLint mang tính khuyến nghị và một tác vụ pytest.
  - `.github/workflows/security.yml` — Phân tích CodeQL (Python + JavaScript/TypeScript) và
    kiểm tra phụ thuộc trên các yêu cầu kéo.
- **Bộ kiểm thử** dùng `tests/` — 41 bài kiểm thử pytest cho mô-đun tiện ích dùng chung.
- **Kỹ năng chuyển đổi Azure OpenAI → Responses API** dùng
  `.github/skills/azure-openai-to-responses/` để hướng dẫn quá trình chuyển đổi API.

### Đã thay đổi

- **Chat Completions API → Responses API** trên tất cả các mẫu chat Python và TypeScript
  (`client.responses.create(...)` → `response.output_text`), bao gồm bài học 04, 06, 07, 11,
  15 và 18, cùng các README tương ứng.
- **GitHub Models → Microsoft Foundry Models** trong nội dung, liên kết và mẫu. GitHub Models
  sẽ ngừng hoạt động vào cuối tháng 7 năm 2026; các mẫu hiện trỏ đến danh mục mô hình Microsoft Foundry và sử dụng
  các `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` biến môi trường.
- **`.env.copy`, `AGENTS.md`, và tài liệu về nhà cung cấp** đã được cập nhật để phản ánh rằng Azure OpenAI hiện là một phần
  của Microsoft Foundry, đồng thời phiên bản API mặc định được nâng lên `2024-10-21`.
- **Các mẫu TypeScript** (bài học 06, 07, 08, 11) đã chuyển khỏi `@azure/openai`
  SDK beta không còn được dùng nữa sang gói `openai` mới (các ứng dụng trò chuyện sử dụng Responses API; ứng dụng tìm kiếm sử dụng
  ứng dụng khách embeddings).
- **.Sổ tay .NET** (`dotnet/*.dib`) đã được chuẩn hóa theo `Azure.AI.OpenAI` **2.1.0**: bài học 06 và 07
  sử dụng API `ChatClient` API, bài học 08 sử dụng `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), và
  bài học 09 sử dụng `ImageClient` (`GenerateImage`) cùng với `gpt-image-1`, thay thế phiên bản cũ
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` từ `1.0.0-beta.9`.
- **Hiện đại hóa tên sản phẩm**: "Azure AI Studio” / “Azure AI Foundry” → **Microsoft Foundry**
  (bài học 14, 16, 17) và “Bing” → **Microsoft Copilot** (bài học 12), trong đó các tên này chỉ đến
  các sản phẩm hiện tại.
- **DevContainer** (`.devcontainer/`) hiện đi kèm Pylance, Black, Ruff, ESLint, Prettier và Copilot
  các tiện ích mở rộng, bật tính năng định dạng khi lưu và cài đặt `ruff`, `black`, `mypy`, và `pytest` để các bước kiểm tra CI
  có thể được chạy lại cục bộ.
- **Tạo ảnh** (bài học 09) đề xuất `gpt-image-1` cho Azure (danh mục Azure đã loại bỏ
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** đã được cập nhật để phản ánh công việc đã hoàn tất (việc di chuyển API, CI,
  DevContainer, kiểm thử) và thông tin hiện tại (bản dịch được tạo tự động bởi
  Azure Co-op Translator; Assistants API đã được thay thế bằng Responses API).

### Đã sửa lỗi

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` hiện trả về một
  chuỗi rỗng khi đầu vào chỉ chứa khoảng trắng, thay vì báo lỗi “quá ngắn” (phù hợp với
  `None` trường hợp này). Đã phát hiện và bổ sung kiểm thử trong bộ kiểm thử mới.
- **Các mẫu hình ảnh của bài học 09** — đã sửa các lỗi thực tế: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  và một biến che khuất `openai` mô-đun.
- **Sổ tay RAG của bài học 15** — đã sửa cấu hình ứng dụng khách, thay thế `DataFrame.append`
  đã bị gỡ bỏ bằng `pd.concat`, và hiện đại hóa cách sử dụng SDK cũ.
- Các tên mô hình / đã ngừng hoạt động (`gpt-3.5-turbo`, `gpt-35-turbo`) được thay thế bằng `gpt-4o-mini`
  trong các mẫu đang hoạt động; các kết quả tinh chỉnh mô hình trong quá khứ ở bài học 18 được giữ nguyên và chú thích
  thay vì viết lại.

### Các ghi chú / không còn được dùng

- **Các mẫu Microsoft Foundry Models** sử dụng `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` các `js-githubmodels` mẫu và bài học 19, 20,
  và 21 — vẫn sử dụng Model Inference API, vốn không **hỗ trợ** Responses API. Các mẫu này
  được giữ nguyên trên SDK đó theo chủ ý.
- `AzureOpenAI()` được giữ lại theo chủ ý khi vẫn phù hợp (embeddings và tạo ảnh),
  vì các quy trình đó không thuộc phạm vi di chuyển sang Responses API.
- `text-embedding-ada-002` các tham chiếu được giữ lại khi chỉ mục embedding được tính toán trước phụ thuộc vào chúng.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->