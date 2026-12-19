# Nhật ký thay đổi

Tất cả thay đổi đáng chú ý đối với chương trình học Generative AI for Beginners được ghi lại trong tệp này.

Định dạng dựa trên [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Vì đây là
chương trình học chứ không phải gói phần mềm có phiên bản, các mục được nhóm theo ngày.

## [2026-12-04] — Làm mới bài học 17 về phát triển tác tử

### Đã thay đổi

- Đưa Microsoft Agent Framework thành framework chính của bài học 17, thay thế các hướng dẫn cũ về
  executor và dự án nghiên cứu bằng Foundry Models, vòng đời tác tử được quản lý,
  quyền sử dụng công cụ, khả năng quan sát và quy trình làm việc cho công ty khởi nghiệp giáo dục.
- Bổ sung các mẫu Python 3.11+ được ghim phiên bản và phiên bản .NET tương đương sử dụng Entra ID, công cụ có kiểu
  và phiên làm việc được lưu trữ; cập nhật hướng dẫn thiết lập dùng chung và văn bản thay thế hình ảnh.
- Đánh dấu các bản dịch được tạo tự động và siêu dữ liệu hình ảnh cần tạo lại theo quy trình;
  các tệp đã dịch không thay đổi.

## [2026-11-03] — Chuyển đổi khỏi Azure AI Inference SDK đã ngừng hoạt động

### Đã thay đổi

- SDK beta `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) đã
  [ngừng hoạt động vào 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Các mẫu Microsoft Foundry Models trong bài học 04, 06, 07, 08, 11 và 21 (`githubmodels-*` và
  `js-githubmodels`) hiện sử dụng SDK ổn định `openai` với Foundry `/openai/v1/` endpoint:
  `client.responses.create()` cho `gpt-5-mini`, và `client.chat.completions.create()` cho các
  bản minh họa `temperature` Llama và các mô hình Llama trong bài học 21. Mẫu gọi công cụ bằng JS trong bài học 11 hiện sử dụng
  Responses API `function_call` / `function_call_output` items.
- `AZURE_INFERENCE_ENDPOINT` hiện là URL cơ sở tài nguyên Foundry
  (`https://<resource-name>.services.ai.azure.com`, không có `/models` hậu tố); các mẫu nối thêm `/openai/v1/`.
- Đã loại bỏ `azure-ai-inference` khỏi `requirements.txt`, `pyproject.toml`, và môi trường dev container
  và môi trường, cũng như `@azure-rest/ai-inference` / `@azure/core-auth` khỏi thư mục gốc và các tệp
  `js-githubmodels` `package.json` được nâng mức Python tối thiểu lên `openai` tối thiểu `>=1.66.0` (Responses API).

## [2026-07-16] — Xác thực nội dung + tài nguyên hình ảnh bài học 09

### Đã thay đổi

- **Bài học 10 (ứng dụng AI ít mã):** đã cập nhật hai `docs.microsoft.com/powerapps/...` Dataverse
  liên kết lỗi thời sang liên kết hiện tại đã `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (xác minh còn hoạt động).
- **Bài học 17 (tác tử AI):** đã hiện đại hóa một ví dụ mô hình lỗi thời (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) và tên triển khai giữ chỗ trong mẫu Agent Framework
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Thư mục gốc `README.md`:** đã bổ sung mã theo dõi còn thiếu `?WT.mc_id=academic-105485-koreyst` vào liên kết
  *Microsoft for Startups* .
- **Tài nguyên hình ảnh bài học 09** được tạo lại bằng `gpt-image` mô hình: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, và
  `images/startup.png` (ví dụ chỉnh sửa hình ảnh trước/sau được tạo thông qua một
  `client.images.edit` lệnh gọi thực tế với mặt nạ được tạo).

### Đã xác thực

- Đã kiểm tra README của các bài học 01, 03, 05, 12, 14 và 16 — tất cả đều hiện hành (với cách đặt tên và liên kết Microsoft Foundry chính xác
  và liên kết); không cần thay đổi.
- Đã chạy xác thực markdown toàn diện trên cả 41 tệp markdown trong kho lưu trữ (không bao gồm bản dịch) để tìm
  đường dẫn tài liệu lỗi thời, `/en-us/` khu vực Microsoft, tên sản phẩm/và mô hình lỗi thời, mã theo dõi bị thiếu
  ID và liên kết tương đối bị hỏng/đến hình ảnh. Chỉ có một *Microsoft for Startups* thiếu mã theo dõi cần
  xử lý; tất cả cảnh báo khác đều được xác nhận là dương tính giả (liên kết bản dịch được tạo tự động,
  chỗ giữ chỗ đã chú thích và URL cấu trúc `/en/` của bên thứ ba).

## [2026-07-15] — Bài học 09 (Ứng dụng hình ảnh) Viết lại cho các mô hình GPT Image

### Đã thay đổi

- **Viết lại bài học 09 "Xây dựng ứng dụng tạo hình ảnh"** dựa trên dòng **`gpt-image`**
  mô hình hiện tại (mặc định **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` cũng đã GA)và thay thế nội dung
  DALL·E 2/3 lỗi thời. Các điều chỉnh chính:
  - `gpt-image` các mô hình trả về hình ảnh dưới dạng **base64 (`b64_json`)**, không phải URL. Đã cập nhật tất cả mẫu để
    `base64.b64decode(...)` thay vì tải xuống `url` bằng `requests`.
  - Đã nâng phiên bản API hình ảnh lên `2025-04-01-preview`.
  - Đã thay phần "temperature" bịa đặt (các mô hình hình ảnh không nhận `temperature`) và phần
    chỉ dành cho DALL·E-2 về **biến thể** thành phần **chỉnh sửa hình ảnh** (mặt nạ/inpainting) .
  - Đã cập nhật `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, cả hai
    sổ tay bài tập (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)và sổ tay .NET `.dib` .

### Đã xóa

- Đã xóa các mẫu `python/aoai-app-variation.py` và `python/oai-app-variation.py` lỗi thời
  (`images.create_variation` chỉ dành cho DALL·E-2 và không được `gpt-image`).
- Đã xóa 4 tài nguyên hình ảnh mồ côi gắn với phần so sánh nhiệt độ đã bị loại bỏ
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Đã loại bỏ `requests` phụ thuộc không cần thiết khỏi các mẫu Python và requirements của bài học.

### Đã xác thực

- Đã chạy `aoai-app.py` đầu cuối với một mô hình đã triển khai và xác nhận quá trình giải mã `gpt-image-1.5` base64
  và lưu tạo ra tệp PNG. Sổ tay đã được xác nhận là JSON hợp lệ./Đã xác nhận sổ tay là JSON hợp lệ.

## [2026-07-14] — Cập nhật mô hình mặc định + hướng dẫn về mô hình suy luận

### Đã thay đổi

- **Mô hình trò chuyện mặc định `gpt-4o-mini` → `gpt-5-mini`** trong các mẫu có thể chạy của chương trình học,
  tài liệu và cấu hình. Thay đổi này dựa trên trạng thái vòng đời mô hình: trên Microsoft Foundry,
  `gpt-4o-mini` (ngừng hoạt động vào 2026-10-01) và toàn bộ dòng `gpt-4.1` mô hình (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, ngừng hoạt động vào 2026-10-14) đang **bị ngừng hỗ trợ**, trong khi dòng **GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) đã được phát hành rộng rãi** (ngừng hoạt động vào 2027-02-06). Đã cập nhật:
  - `.env.copy`, `00-course-setup/03-providers.md` (triển khai được khuyến nghị và các lệnh `az cognitiveservices`
    triển khai), cùng README của các bài học 04, 06, 07 và 15.
  - Các mẫu Python trong bài học 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) và tập lệnh bài học 08.
  - TypeScript / Các mẫu JavaScript trong bài học 06, 07 và 11, cùng `.dib` sổ tay .NET cho
    bài học 06 và 07.
  - Sổ tay bài tập trong bài học 04, 06, 07 và 11 (các ô mã), cùng `shared/python/api_utils.py`
    ví dụ docstring.
- **Hướng dẫn tham số cho mô hình suy luận (mới).** `gpt-5-mini` là mô hình *suy luận* : mô hình này **không**
  hỗ trợ `temperature`/`top_p`, và sử dụng `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) thay vì `max_tokens`. Theo đó:
  - Đã xóa `temperature`/`top_p`/`max_tokens` khỏi các mẫu hiện mặc định dùng `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, README RAG của bài học 15).
  - Đã thêm một **"Các mô hình suy luận không sử dụng `temperature`"** ghi chú vào bài học 06, giải thích rằng
    các mô hình suy luận được điều khiển bằng **kỹ thuật thiết kế prompt + các điều khiển suy luận** thay vì
    các tham số lấy mẫu, trong khi `temperature`/`top_p` vẫn hợp lệ với các mô hình không suy luận
    (GPT-4.x, Mistral, Llama, Phi, các mô hình mở).
- **`gpt-5-mini` không được sử dụng cho hướng dẫn tinh chỉnh (bài học 18).** GPT-5 chỉ hỗ trợ
  tinh chỉnh tăng cường (RFT); hướng dẫn tinh chỉnh có giám sát của bài học 18 (SFT) vẫn giữ
  `gpt-4.1-mini`, vốn hỗ trợ SFT/DPO.
- **Bản minh họa Temperature sử dụng mô hình Llama.** Để tiếp tục hướng dẫn về `temperature` (những gì các mô hình suy luận
  từ chối), một mô hình `Llama-3.3-70B-Instruct` được sử dụng thông qua endpoint Foundry Models. Đã thêm biến mới
  `AZURE_INFERENCE_CHAT_MODEL` vào `.env.copy`; các sổ tay bài học 04/06 `githubmodels` và
  mẫu `06` `js-githubmodels` đọc biến đó (với giá trị dự phòng là `Llama-3.3-70B-Instruct`) và giữ nguyên các
  `temperature`/`top_p`/`max_tokens` bản minh họa.
- **JS / Các mẫu .NET được cập nhật cho GPT-5.** Đã xóa `temperature`/`top_p`/`max_tokens` khỏi các mẫu GPT-5
  mẫu (`06` `recipe-app` TypeScript, `06` `.dib` .NET — điều này cũng nâng `MaxOutputTokenCount`
  để đầu ra suy luận không bị cắt cụt). Mẫu `06` `js-githubmodels` hiện sử dụng Llama để giữ lại bản
  minh họa temperature. Ghi chú `.dib` nêu rằng `Azure.AI.Inference` + mô hình Llama là cách để
  minh họa `Temperature` trong .NET.
- Giữ nguyên `gpt-4o-mini` / `gpt-5-mini` ở những nơi chúng vẫn chính xác: `tiktoken` tham chiếu mã hóa token
  danh sách khả dụng trong danh mục mô hình và các mô hình giọng nói của bài học 02 (`gpt-4o-transcribe`).
- Bài học 20 về (Mistral) và bài học 21 về (Meta) giữ lại các mẫu `temperature`/`max_tokens` vì chúng nhắm đến
  các mô hình Mistral/và Llama, vốn hỗ trợ các tham số đó.

## [2026-07-06] — Làm mới hiện đại hóa nội dung

Một đợt làm mới toàn diện để chương trình học chính xác với năm 2026: API hiện đại, tên sản phẩm và
tên mô hình hiện hành, hướng dẫn nhà cung cấp được cập nhật và công cụ trải nghiệm nhà phát triển mới.

### Đã thêm

- **Microsoft Agent Framework** phần trong bài học `17-ai-agents` đề cập đến tác tử trò chuyện đơn,
  công cụ/gọi hàm, Azure OpenAI (Microsoft Foundry) cấu hình và điều phối quy trình làm việc đa tác tử
  quy trình làm việc (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** được ghi lại là nhà cung cấp ngoại tuyến / trên thiết bị (bên cạnh Ollama) trong
  `00-course-setup/03-providers.md` và bài học `19-slm`.
- **Quy trình tích hợp liên tục**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (được áp dụng bắt buộc trên `shared/`
    mô-đun được duy trì, mang tính khuyến nghị trên phần còn lại của chương trình học), bước kiểm tra ESLint mang tính khuyến nghị và tác vụ pytest.
  - `.github/workflows/security.yml` — Phân tích CodeQL (Python + JavaScript/TypeScript) và
    đánh giá phụ thuộc trên các yêu cầu kéo.
- **Bộ kiểm thử** dưới `tests/` — 41 bài kiểm thử pytest bao phủ mô-đun tiện ích dùng chung.
- **Kỹ năng di chuyển Azure OpenAI → Responses API** trong
  `.github/skills/azure-openai-to-responses/` được dùng để hướng dẫn quá trình di chuyển API.

### Đã thay đổi

- **Chat Completions API → Responses API** trên tất cả mẫu trò chuyện Python và TypeScript
  (`client.responses.create(...)` → `response.output_text`), bao gồm các bài học 04, 06, 07, 11,
  15 và 18, cùng với README tương ứng.
- **GitHub Models → Microsoft Foundry Models** xuyên suốt phần văn xuôi, liên kết và ví dụ. GitHub Models
  sẽ ngừng hoạt động vào cuối tháng 7 năm 2026; các ví dụ hiện trỏ đến danh mục mô hình Microsoft Foundry và sử dụng
  các `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` biến môi trường.
- **`.env.copy`, `AGENTS.md`, và tài liệu về nhà cung cấp** được cập nhật để phản ánh rằng Azure OpenAI hiện là một phần
  của Microsoft Foundry, và phiên bản API mặc định được nâng lên `2024-10-21`.
- **Các ví dụ TypeScript** (bài học 06, 07, 08, 11) đã chuyển khỏi `@azure/openai`
  SDK beta lỗi thời sang `openai` gói (các ứng dụng trò chuyện sử dụng Responses API; ứng dụng tìm kiếm sử dụng
  client embeddings).
- **.sổ tay .NET** (`dotnet/*.dib`) đã chuẩn hóa theo `Azure.AI.OpenAI` **2.1.0**: bài học 06 và 07
  sử dụng `ChatClient` API, bài học 08 sử dụng `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), còn
  bài học 09 sử dụng `ImageClient` (`GenerateImage`) với `gpt-image-1`, thay thế
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` từ `1.0.0-beta.9`.
- **Hiện đại hóa tên sản phẩm**: "Azure AI Studio” / “Azure AI Foundry” → **Microsoft Foundry**
  (bài học 14, 16, 17) và “Bing” → **Microsoft Copilot** (bài học 12), trong đó những tên này chỉ
  các sản phẩm hiện tại.
- **DevContainer** (`.devcontainer/`) hiện đi kèm Pylance, Black, Ruff, ESLint, Prettier và Copilot
  phần mở rộng, bật tính năng định dạng khi lưu và cài đặt `ruff`, `black`, `mypy`, cùng với `pytest` để các bước kiểm tra CI
  có thể được tái hiện cục bộ.
- **Tạo ảnh** (bài học 09) đề xuất `gpt-image-1` cho Azure (danh mục Azure đã loại bỏ
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** được cập nhật để phản ánh công việc đã hoàn tất (việc chuyển đổi API, CI,
  DevContainer, kiểm thử) và thông tin hiện tại (các bản dịch được tạo tự động bởi
  Azure Co-op Translator; Assistants API được thay thế bằng Responses API).

### Đã sửa

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` hiện trả về một
  chuỗi rỗng khi đầu vào chỉ chứa khoảng trắng thay vì báo lỗi “quá ngắn” (phù hợp với
  `None` trường hợp). Đã phát hiện và bổ sung kiểm thử trong bộ kiểm thử mới.
- **Các ví dụ hình ảnh trong bài học 09** — đã sửa các lỗi thực tế: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  và một biến đã che khuất `openai` mô-đun.
- **Sổ tay RAG trong bài học 15** — đã sửa thiết lập client, thay thế `DataFrame.append`
  bằng `pd.concat`, và hiện đại hóa cách sử dụng SDK cũ.
- Đã ngừng dùng / các tên mô hình đã ngừng hoạt động (`gpt-3.5-turbo`, `gpt-35-turbo`) được thay bằng `gpt-4o-mini`
  trong các ví dụ đang hoạt động; các đầu ra tinh chỉnh mô hình trong bài học 18 được giữ nguyên và chú thích
  thay vì viết lại.

### Đã ngừng dùng / Ghi chú

- **Các ví dụ Microsoft Foundry Models** sử dụng `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — các `githubmodels-*` và `js-githubmodels` ví dụ và bài học 19, 20,
  và 21 — vẫn sử dụng Model Inference API, vốn **không** hỗ trợ Responses API. Những nội dung này
  được cố ý giữ nguyên SDK đó.
- `AzureOpenAI()` được cố ý giữ lại khi vẫn còn phù hợp (embeddings và tạo ảnh),
  vì các quy trình này không thuộc phạm vi chuyển đổi sang Responses API.
- `text-embedding-ada-002` các tham chiếu được giữ lại khi chỉ mục embedding được tính toán trước phụ thuộc vào chúng.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->