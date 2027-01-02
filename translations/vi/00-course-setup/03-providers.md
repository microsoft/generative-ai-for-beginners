# Chọn và cấu hình nhà cung cấp LLM 🔑

Bài tập **có thể** cũng được thiết lập để hoạt động với một hoặc nhiều triển khai Mô hình Ngôn ngữ Lớn (LLM) thông qua nhà cung cấp dịch vụ được hỗ trợ như OpenAI, Azure hoặc Hugging Face. Các dịch vụ này cung cấp _điểm cuối được lưu trữ_ (API) mà chúng ta có thể truy cập theo cách lập trình bằng thông tin xác thực phù hợp (khóa hoặc mã thông báo API). Trong khóa học này, chúng ta sẽ tìm hiểu các nhà cung cấp sau:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) với nhiều mô hình, bao gồm dòng GPT cốt lõi.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) dành cho các mô hình OpenAI, tập trung vào khả năng đáp ứng nhu cầu doanh nghiệp
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) dành cho các mô hình của OpenAI, Meta, Mistral, Cohere, Microsoft và nhiều hãng khác, với xác thực bằng Microsoft Entra ID hoặc khóa API tài nguyên nếu điểm cuối hỗ trợ
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) dành cho các mô hình nguồn mở và máy chủ suy luận
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) hoặc [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) để suy luận trên thiết bị sau khi tải xuống lần đầu, với các bước kiểm tra hỗ trợ/thời gian chạy mô hình riêng

**Bạn sẽ cần sử dụng tài khoản của riêng mình cho các bài tập này**. Các bài tập là tùy chọn, vì vậy bạn có thể chọn thiết lập một, tất cả hoặc không nhà cung cấp nào, tùy theo nhu cầu. Một số hướng dẫn đăng ký:

| Đăng ký | Chi phí | Khóa API | Sân chơi | Nhận xét |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Bảng giá](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Theo dự án](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Không cần mã, trên web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Có nhiều mô hình |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Bảng giá](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Hướng dẫn bắt đầu nhanh SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Hướng dẫn bắt đầu nhanh Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Phải đăng ký quyền truy cập trước](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Bảng giá](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Thiết lập dự án](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Cần đăng ký Azure; hãy kiểm tra phí/công cụ, điều kiện dùng thử và hạn mức |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Bảng giá](https://huggingface.co/pricing) | [Mã thông báo truy cập](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat có số lượng mô hình giới hạn](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Chạy trên thiết bị của bạn; cần phần cứng và/dung lượng lưu trữ | Không cần | [CLI cục bộ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Bản xem trước; suy luận ngoại tuyến sau khi tải xuống, không tương đương API đám mây |
| | | | | |

Làm theo hướng dẫn bên dưới để _cấu hình_ kho lưu trữ này để sử dụng với các nhà cung cấp khác nhau. Các bài tập yêu cầu một nhà cung cấp cụ thể sẽ có một trong các thẻ sau trong tên tệp:

- `aoai` - yêu cầu điểm cuối và khóa Azure OpenAI
- `oai` - yêu cầu điểm cuối và khóa OpenAI
- `hf` - yêu cầu mã thông báo Hugging Face
- `githubmodels` - tiền tố tên tệp cũ; các mẫu này sử dụng Microsoft Foundry Models. Hầu hết đều cần khóa; tập lệnh công thức Python độc lập của Bài học 06 cũng hỗ trợ Entra ID.

Bạn có thể cấu hình một, không hoặc tất cả các nhà cung cấp. Các bài tập liên quan sẽ chỉ báo lỗi nếu thiếu thông tin xác thực.

## Đánh giá vòng đời mô hình

Trước khi triển khai, hãy kiểm tra xem mô hình bạn chọn có còn khả dụng trong khoảng thời gian cần thiết hay không. **Ngừng cung cấp** có thể ngăn người học mới triển khai mô hình ngay cả khi các triển khai hiện có vẫn hoạt động; **ngừng hoạt động** sẽ chấm dứt suy luận. Đánh giá này được kiểm tra vào **ngày 11 tháng 12 năm 2026** cho khoảng thời gian học kết thúc vào **ngày 11 tháng 6 năm 2027**.

Các lựa chọn bên dưới dựa trên thông tin hiện được công bố, không phải lời hứa rằng nhà cung cấp sẽ không đưa ra thông báo mới. Azure và OpenAI trực tiếp có lịch trình khác nhau. Hãy kiểm tra chính xác **phiên bản**, dịch vụ lưu trữ, khu vực và loại triển khai (cách Azure cung cấp và tính phí cho mô hình của bạn), thay vì chỉ dựa vào tên mô hình.

| Đường dẫn mẫu | Lựa chọn hoặc hạn chế hiện có | Kết quả đánh giá |
| --- | --- | --- |
| Azure/Foundry văn bản, Responses API | `gpt-6-luna`, phiên bản `2026-09-22` | **Được hỗ trợ trong khoảng thời gian theo chính sách thông thường; các kiểm tra văn bản trực tiếp có giới hạn đã đạt.** Ngày phát hành GA đã xác minh là **ngày 22 tháng 9 năm 2026** cộng với chính sách 12 tháng của Azure tạo ra **mốc ngừng cung cấp theo chính sách là ngày 22 tháng 9 năm 2027**. Riêng lịch ngừng hoạt động đã lên lịch là **ngày 11 tháng 3 năm 2028**, được xác nhận bằng lịch trình và Models API. Cả hai đều sau mốc thời gian đánh giá; ngày vòng đời không xác nhận toàn bộ bài thực hành. Xem phạm vi kiểm tra nhanh bên dưới. |
| Bài tập về Temperature, bài học 04/06 | `gpt-6-luna` thông qua Chat Completions | Đặt `reasoning_effort="none"` và sử dụng `max_completion_tokens`. Các điều khiển lấy mẫu vẫn là một phần của bài tập; đây không phải quy tắc chung cho mọi mô hình suy luận. |
| Văn bản OpenAI trực tiếp, Responses API | `gpt-6-luna` | Đang hoạt động và chưa có thông báo ngừng hoạt động trong lịch trình đã kiểm tra; chỉ điều này thôi **không xác nhận rằng mô hình sẽ không bị ngừng cung cấp trong sáu tháng**. OpenAI trực tiếp `gpt-5-mini` ngừng hoạt động vào **ngày 11 tháng 12 năm 2026**, khác với lịch trình của Azure. |
| Azure embeddings, bao gồm bài học 20 | `text-embedding-3-small`, phiên bản `1` | Hiện đang ở trạng thái GA; lịch ngừng hoạt động **ngày 9 tháng 2 năm 2028** hỗ trợ khoảng thời gian suy luận cho các gói đăng ký triển khai khi còn đủ điều kiện. **Chưa xác minh khả năng cung cấp cho các gói đăng ký mới trong toàn bộ khoảng thời gian học.** Ngày ngừng hoạt động được gia hạn không kéo dài quyền truy cập của khách hàng mới. Sử dụng một triển khai và cùng kích thước cho tài liệu và truy vấn; xây dựng lại mọi vectơ và chỉ mục đã lưu khi đổi mô hình. |
| Tạo ảnh, bài học 09 | Python/TypeScript: `gpt-image-2.5-flare` thông qua Images API v1 | **Không đáp ứng khoảng thời gian vòng đời nghiêm ngặt; chỉ có thể di chuyển ngoại tuyến.** Lịch trình của Azure liệt kê phiên bản `2026-09-09` và ngày ngừng hoạt động là **ngày 9 tháng 9 năm 2027**, trong khi tài liệu tham khảo API liệt kê ảnh chụp phiên bản `2026-09-08`; hai thông tin này không thể thay thế cho nhau. Không có mục Flare nào được trả về trong danh mục khu vực của tài nguyên đã kiểm tra. OpenAI trực tiếp liệt kê ảnh chụp phiên bản `gpt-image-2.5-flare-2026-09-08` mà chưa thông báo ngừng hoạt động, nhưng các mô hình tạo ảnh chỉ có thời hạn báo trước ngừng hoạt động tối thiểu ba tháng. Đường dẫn SDK .NET vẫn chưa được xác thực. |
| Huấn luyện SFT, bài học 18 | Bài tập `gpt-4.1-mini` hiện có | **Bị chặn.** OpenAI trực tiếp đóng tính năng tinh chỉnh tự phục vụ vào **ngày 15 tháng 12 năm 2026**. Azure cho biết việc ngừng huấn luyện không sớm hơn **ngày 14 tháng 4 năm 2027** (đối với khách hàng hiện tại) và việc ngừng triển khai mô hình đã tinh chỉnh vào **ngày 14 tháng 10 năm 2027**; đây là những đảm bảo khác nhau. Mô hình chỉ dùng để suy luận không thể thay thế SFT. |
| Tạo văn bản bằng Mistral, bài học 20 | Các bài tập Mistral Small/và Large hiện có | **Bị chặn.** `mistral-small-2503` đã bị ngừng cung cấp và sẽ ngừng hoạt động vào **ngày 15 tháng 2 năm 2027**. `Mistral-Large-3` là bản xem trước và chưa có ngày ngừng hoạt động được công bố. Phương án thay thế Small được đề xuất sử dụng tài nguyên điện toán được quản lý và chưa được xác minh là có thể thay thế trực tiếp. |
| Suy luận lưu trữ của Meta, bài học 21 | Các đề xuất Llama 3.3/4 hiện có | **Bị chặn.** Các đề xuất lưu trữ này sẽ ngừng hoạt động vào **ngày 3 tháng 2 năm 2027**. Thay Meta bằng nhà phát hành khác sẽ làm thay đổi mục tiêu của bài học. |
| Các ví dụ khác về danh mục mô hình lưu trữ | họ Phi-4; Cohere v3 embeddings | **Không phải lựa chọn thay thế trong khoảng thời gian này.** Các đề xuất Phi-4 được lưu trữ sẽ ngừng hoạt động vào **ngày 17 tháng 1 năm 2027**; Các đề xuất Cohere v3 embedding sẽ ngừng hoạt động vào **ngày 15 tháng 2 năm 2027**. Các ngày này không áp dụng cho trọng số đã tải xuống cục bộ. |
| Các mô hình đã tải xuống/tokenizer, bài học 19 và các phần cục bộ của bài 20/21 | Các tệp trọng số và tokenizer cục bộ | Việc một đề xuất lưu trữ ngừng hoạt động sẽ **không** làm các bản tải xuống này ngừng hoạt động. Hãy kiểm tra riêng giấy phép, phần cứng và thời gian chạy cục bộ; ở đây không xác nhận việc tiếp tục cung cấp bản tải xuống. |
| Chẩn đoán Foundry Local, bài học 19 | CLI `0.14.0`, đã lưu vào bộ nhớ đệm `Phi-4-mini-instruct-generic-cpu:5` | Các yêu cầu văn bản qua CLI và OpenAI SDK đã trả về phản hồi không rỗng. **Chưa thể phê duyệt hỗ trợ trong sáu tháng:** CLI/REST API đang ở bản xem trước và tài liệu cho phép có thay đổi gây lỗi mà không cần thông báo. Đây là bằng chứng về đường dẫn văn bản hiện tại, không phải cam kết về vòng đời hay xác nhận toàn bộ bài học. |

Để so sánh, Azure `gpt-5-mini` phiên bản `2025-08-07` hiện đang ở trạng thái GA với
lịch ngừng suy luận vào **ngày 13 tháng 7 năm 2027**. Ngày đó sau mốc thời gian đánh giá,
nhưng không xác định thời điểm bắt đầu ngừng cung cấp cho khách hàng mới. OpenAI trực tiếp
đã thông báo ngừng cung cấp `gpt-5-mini` / `gpt-5-mini-2025-08-07` vào **ngày 11 tháng 6 năm 2026**
và liệt kê thời điểm ngừng hoạt động là **ngày 11 tháng 12 năm 2026**. Không thể thay lịch trình này
bằng lịch trình kia. Các mô hình đa dụng đang hoạt động của OpenAI có thời hạn báo trước ngừng hoạt động tối thiểu sáu tháng, tùy thuộc vào các ngoại lệ về an toàn và
tuân thủ; đây không phải lời hứa/rằng sẽ không có thông báo ngừng cung cấp nào.
Lần kiểm tra chỉ đọc ban đầu không tìm thấy triển khai mô hình nào. Sau khi được phê duyệt riêng,

đã vượt qua 7 yêu cầu văn bản và 4 yêu cầu embedding
**trong các lần kiểm tra trực tiếp có giới hạn, sử dụng các triển khai tạm thời** Azure
và `gpt-6-luna` Một lần `text-embedding-3-small` kiểm tra nhanh **là một** bài kiểm tra nhỏ, có giới hạn thời gian về một số hành vi được chọn, không phải toàn bộ quá trình chạy bài học. Cả hai
triển khai tạm thời đều đã bị xóa sau khi kiểm tra.
Các lần kiểm tra này đã thử công thức không cần khóa của Bài học 06, một số hàm trợ giúp trong Bài học 04, phần so sánh embedding của Bài học 08 và các phép thăm dò API chat

gọi hàm quy mô nhỏ.
Chúng không/xác thực
mọi đường dẫn trong một mẫu, toàn bộ sổ tay, các mẫu TypeScript **hoặc toàn bộ khóa học. Các lần kiểm tra hàm trợ giúp trong sổ tay sử dụng ứng dụng Entra ID** do trình chạy kiểm thử cung cấp, chứ không dùng các ô thiết lập dựa trên khóa. Các cấu hình
dựa trên khóa vẫn không tương thích với tài nguyên đã tắt khóa API, trừ khi được
điều chỉnh riêng. Khi chia sẻ kết quả, hãy giữ kín thông tin tài khoản, tài nguyên và
điểm cuối thực tế.
Hãy sử dụng chung
lịch trình ngừng hoạt động của Foundry

chính sách vòng đời [, và](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [các thông báo ngừng cung cấp của OpenAI trực tiếp](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)cùng nhau. Chính sách tiêu chuẩn của Azure bắt đầu ngừng cung cấp sau 12 tháng và ngừng hoạt động sau 18 tháng, với các ngoại lệ tùy nhà phát hành. Đừng tính ngày ngừng cung cấp chính xác từ chuỗi phiên bản mô hình hoặc cho rằng ngày ngừng hoạt động được gia hạn sẽ kéo dài quyền truy cập của khách hàng mới. [Đối với Azure Luna,](https://developers.openai.com/api/docs/deprecations) thông báo chính thức về việc phát hành GA

xác lập ngày [22 tháng 9 năm 2026](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) một cách độc lập với chuỗi phiên bản. Cộng thêm 12 tháng theo chính sách sẽ cho ra **ngày 22 tháng 9 năm 2027** Đây là mốc thời gian suy ra từ chính sách, không phải ngày ngừng cung cấp riêng cho mô hình được công bố. Hãy giữ riêng ngày ngừng hoạt động đã lên lịch là **ngày 11 tháng 3 năm 2028**. thay vì tính lại ngày này. Các cam kết theo chính sách thông thường là bằng chứng đủ để lập kế hoạch cho đánh giá này; chúng không loại bỏ giới hạn về năng lực theo khu vực hoặc việc ngừng hoạt động ngoại lệ vì lý do bảo mật. **Azure xác định khách hàng hiện tại ở cấp độ** gói đăng ký và phiên bản mô hình chính xác: gói đăng ký đó phải triển khai phiên bản trước thời điểm này. Một gói đăng ký mới trong cùng tenant không được kế thừa quyền truy cập. Điều này quan trọng với embeddings: triển khai phiên bản hiện đủ điều kiện hỗ trợ việc tiếp tục sử dụng đến ngày ngừng hoạt động đã lên lịch, nhưng không xác định thời điểm người học mới có thể triển khai phiên bản đó lần đầu bằng gói đăng ký mới.

Kiểm tra triển khai của bạn **Kiểm tra** và từng SKU trong

• **Models API**: . Bản `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` ánh xạ API trong chính sách vòng đời đầy đủ `deprecationDate` xác định rõ [là GA,](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst)là đã ngừng cung cấp nhưng vẫn phục vụ khách hàng hiện tại, và [là đã ngừng hoạt động. Hãy xem xét trạng thái và ngày tháng cùng nhau:](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) là mốc ngừng suy luận, không phải thời điểm bắt đầu ngừng cung cấp cho khách hàng mới. So sánh với lịch trình hiện tại và phân biệt ngày đã công bố, mốc suy ra từ chính sách và ngày chưa được xác định. `GenerallyAvailable` Kiểm tra yêu cầu `Deprecating` Xác nhận khả năng hỗ trợ Responses `Deprecated` các tham số suy luận và lấy mẫu `deprecation.inference` , cùng với
• **hướng dẫn di chuyển GPT-6**: . Các ví dụ ngắn, giới hạn token của chúng tôi tắt suy luận để ngân sách nhỏ có thể tạo ra văn bản hiển thị. Đừng thay thế [bằng](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [Thử một ví dụ nhỏ](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)Kiểm tra các lời nhắc tiêu biểu, lệnh gọi hàm, embeddings và đầu ra hình ảnh trên triển khai của riêng bạn trước khi chạy toàn bộ bài học. Kiểm tra cú pháp cục bộ hoặc yêu cầu giả lập không thể chứng minh dịch vụ khả dụng, chất lượng câu trả lời hay chi phí. Thẻ mô hình [GPT-6 Luna](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra)mô tả đây là lựa chọn tiết kiệm chi phí; hãy kiểm tra giá và hạn mức thực tế của nhà cung cấp. `max_tokens` Giữ kín cấu hình `max_output_tokens`.
• **Chỉ đưa khóa và điểm cuối thực tế vào tệp bị bỏ qua**: . Hãy dùng giá trị giữ chỗ trong mã nguồn, ảnh chụp màn hình và đầu ra sổ tay. Kiểm tra lại ngày vòng đời trước mỗi lần chạy khóa học và theo dõi thông báo của nhà cung cấp. [Tạo](https://developers.openai.com/api/docs/models/gpt-6-luna) tệp
• **Ghi chú: các mục bên dưới phải tiếp nối nguyên văn các phần tương ứng theo đúng thứ tự ID.**: Chỉ đưa khóa và điểm cuối thực tế vào tệp bị bỏ qua `.env`. Hãy dùng giá trị giữ chỗ trong mã nguồn, ảnh chụp màn hình và đầu ra sổ tay. Kiểm tra lại ngày vòng đời trước mỗi lần chạy khóa học và theo dõi thông báo của nhà cung cấp.

## Tạo `.env` tệp

Chúng tôi giả định rằng bạn đã đọc hướng dẫn ở trên, đăng ký với nhà cung cấp phù hợp và lấy thông tin xác thực cần thiết (API_KEY hoặc mã thông báo). Với Azure OpenAI, chúng tôi cũng giả định bạn có một triển khai Azure OpenAI Service hợp lệ (điểm cuối) với ít nhất một mô hình GPT được triển khai để hoàn thành hội thoại.

Bước tiếp theo là cấu hình **các biến môi trường cục bộ** như sau:

1. Tìm trong thư mục gốc một tệp `.env.copy` có nội dung tương tự như sau:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Sao chép tệp đó thành `.env` bằng lệnh dưới đây. Tệp này được _đưa vào gitignore_, để bảo vệ bí mật.

   ```bash
   cp .env.copy .env
   ```

3. Điền các giá trị (thay thế các phần giữ chỗ ở bên phải của `=`) theo mô tả trong phần tiếp theo.

4. (Tùy chọn) Nếu bạn dùng GitHub Codespaces, bạn có thể lưu các biến môi trường dưới dạng _bí mật của Codespaces_ được liên kết với kho lưu trữ này. Khi đó, bạn sẽ không cần thiết lập tệp .env cục bộ. **Tuy nhiên, lưu ý rằng tùy chọn này chỉ hoạt động nếu bạn dùng GitHub Codespaces.** Nếu thay vào đó bạn dùng Docker Desktop, bạn vẫn cần thiết lập tệp .env.

## Điền vào `.env` tệp

Hãy xem nhanh tên các biến để hiểu chúng đại diện cho điều gì:

| Biến  | Mô tả  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Đây là mã thông báo truy cập người dùng mà bạn thiết lập trong hồ sơ của mình |
| OPENAI_API_KEY | Đây là khóa xác thực để sử dụng dịch vụ cho các điểm cuối không phải Azure OpenAI |
| OPENAI_IMAGE_MODEL | Tùy chọn ghi đè ảnh chụp nhanh cho tập lệnh OpenAI trực tiếp; hãy xem xét vòng đời của nó riêng với Azure |
| AZURE_OPENAI_API_KEY | Đây là khóa xác thực để sử dụng dịch vụ đó |
| AZURE_OPENAI_ENDPOINT | Đây là điểm cuối đã triển khai của tài nguyên Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | Đây là _tạo văn bản_ điểm cuối triển khai mô hình |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Đây là _nhúng văn bản_ điểm cuối triển khai mô hình |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Đây là tên triển khai _tạo ảnh_ riêng biệt được bài học 09 sử dụng |
| AZURE_INFERENCE_ENDPOINT | Đây là điểm cuối cơ sở của tài nguyên Microsoft Foundry của bạn (ví dụ: `https://<resource-name>.services.ai.azure.com`), được dùng cho Microsoft Foundry Models. Các ví dụ thêm `/openai/v1/` vào đó |
| AZURE_INFERENCE_CREDENTIAL | Khóa API tài nguyên cho các ví dụ Microsoft Foundry dùng khóa, chỉ khi được cho phép |
| AZURE_INFERENCE_AUTH | Chỉ ví dụ Python độc lập của Bài học 06 đọc công tắc tùy chọn này: `key` (mặc định) hoặc `entra`. Thiết lập này không thay đổi các sổ tay hay ứng dụng khác. |
| AZURE_INFERENCE_CHAT_MODEL | Tên triển khai cho các bài tập về temperature và tập lệnh công thức độc lập của Bài học 06 sử dụng `gpt-6-luna` khi tắt khả năng suy luận |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Tên triển khai cho embeddings của bài học 20; hãy dùng cùng một mô hình cho tài liệu và truy vấn |
| | |

Lưu ý: Các biến triển khai Azure OpenAI tách riêng mô hình văn bản, embeddings và hình ảnh. Khi thiết lập, hãy làm theo hướng dẫn về mô hình và vòng đời của từng bài tập; một triển khai văn bản không thể tạo hình ảnh.

## Cấu hình Azure OpenAI: Từ Portal

> **Lưu ý:** Azure OpenAI Service hiện là một phần của [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Tài nguyên và triển khai vẫn xuất hiện trong Azure Portal, nhưng việc quản lý mô hình hằng ngày (triển khai, playground, giám sát) hiện được thực hiện trong cổng Foundry thay vì "Azure OpenAI Studio" độc lập trước đây.

Bạn có thể tìm các giá trị điểm cuối và khóa Azure OpenAI trong [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) vì vậy hãy bắt đầu từ đó.

1. Truy cập [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Nhấp vào tùy chọn **Keys and Endpoint** trong thanh bên (bên trái).
1. Nhấp vào **Show Keys** - bạn sẽ thấy các mục sau: KEY 1, KEY 2 và Endpoint.
1. Dùng giá trị KEY 1 cho AZURE_OPENAI_API_KEY
1. Dùng giá trị Endpoint cho AZURE_OPENAI_ENDPOINT

Tiếp theo, chúng ta cần điểm cuối cho các mô hình cụ thể đã triển khai.

1. Nhấp vào tùy chọn **Model deployments** trong thanh bên (bên trái) của tài nguyên Azure OpenAI.
1. Trên trang đích, nhấp vào **Go to Microsoft Foundry portal** (hoặc **Manage Deployments**, tùy theo loại tài nguyên)

Thao tác này sẽ đưa bạn đến cổng Microsoft Foundry, nơi chúng ta sẽ tìm các giá trị còn lại như mô tả bên dưới.

## Cấu hình Azure OpenAI: Từ cổng Microsoft Foundry

1. Đi đến [cổng Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **từ tài nguyên của bạn** như mô tả ở trên.
1. Nhấp vào thẻ **Deployments** trong (thanh bên bên trái) để xem các mô hình hiện được triển khai.
1. Nếu mô hình bạn muốn chưa được triển khai, hãy dùng **Deploy model** để triển khai mô hình đó từ [danh mục mô hình](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Bạn cần một mô hình _tạo văn bản_ - hãy dùng **gpt-6-luna**, phiên bản **2026-09-22**, sau khi hoàn tất các bước kiểm tra vòng đời ở trên.
1. Bạn cần một mô hình _nhúng văn bản_ - chúng tôi đề xuất **text-embedding-3-small**

Bây giờ hãy cập nhật các biến môi trường để phản ánh _Tên triển khai_ đã dùng. Thông thường tên này sẽ giống tên mô hình, trừ khi bạn đã chủ động thay đổi. Ví dụ, bạn có thể có:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Đừng quên lưu tệp .env khi hoàn tất**. Giờ bạn có thể thoát khỏi tệp và quay lại hướng dẫn chạy sổ tay.

## Cấu hình OpenAI: Từ Hồ sơ

Bạn có thể tìm khóa API OpenAI trong [tài khoản OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Nếu chưa có, bạn có thể đăng ký tài khoản và tạo khóa API. Sau khi có khóa, bạn có thể dùng khóa đó để điền vào biến `OPENAI_API_KEY` trong tệp `.env` .

## Cấu hình Hugging Face: Từ Hồ sơ

Bạn có thể tìm mã thông báo Hugging Face trong hồ sơ, tại mục [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Đừng đăng hoặc chia sẻ công khai các mã này. Thay vào đó, hãy tạo một mã thông báo mới dùng cho dự án này và sao chép vào tệp `.env` ở mục `HUGGING_FACE_API_KEY` biến. _Lưu ý:_ Về mặt kỹ thuật, đây không phải khóa API mà được dùng để xác thực, nhưng chúng tôi giữ cách đặt tên này để nhất quán.

## Cấu hình Microsoft Foundry Models: Từ Portal

> **Lưu ý:** Microsoft Foundry Models cung cấp danh mục mô hình đa nhà cung cấp. Việc sử dụng không nhất thiết miễn phí: hãy kiểm tra thanh toán theo gói đăng ký, giá mô hình và hạn mức. Các ví dụ hiện có trong khóa học dùng OpenAI SDK tiêu chuẩn thông qua `/openai/v1/` điểm cuối của tài nguyên.

1. Truy cập [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) và tạo (hoặc mở) một dự án Foundry.
1. Duyệt [danh mục mô hình](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) và triển khai `gpt-6-luna` phiên bản `2026-09-22` trong khu vực và loại triển khai được hỗ trợ.
1. Sao chép **URL cơ sở của tài nguyên** cho `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, không kèm `/models` hoặc `/api/projects/...`.
1. Đối với ví dụ dùng khóa, chỉ lấy khóa tài nguyên nếu tổ chức của bạn cho phép xác thực/bằng khóa, rồi đặt `AZURE_INFERENCE_CREDENTIAL`. Nếu khóa bị vô hiệu hóa, hãy dùng ví dụ không cần khóa bên dưới thay vì thay đổi cài đặt bảo mật của tài nguyên. Các ví dụ thêm `/openai/v1/`; mỗi mô hình vẫn cần triển khai riêng và cần kiểm tra tính tương thích.

### Bài học 06: tạo văn bản không cần khóa

Ví dụ [công thức độc lập](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
hỗ trợ **Microsoft Entra ID**, sử dụng danh tính bạn đã đăng nhập thay vì
khóa mô hình được lưu trữ. Nhờ đó, bài tập công thức vẫn có thể thực hiện trên tài nguyên đã
vô hiệu hóa khóa. Các ví dụ `githubmodels-*` khác vẫn cần những khóa được nêu trong tài liệu;
công tắc này không tự động chuyển đổi chúng.

Dùng danh tính có quyền gọi mô hình, chẳng hạn như vai trò **Cognitive Services
OpenAI User** ở phạm vi tài nguyên phù hợp, và làm theo
[ví dụ yêu cầu không cần khóa](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Đăng nhập bằng `az login` nếu cần và chọn gói đăng ký của bạn. Quản trị viên
phải xử lý mọi quyền truy cập còn thiếu; ví dụ này không tạo vai trò, tài nguyên hoặc
triển khai.

Trong tệp bị bỏ qua của kho lưu trữ `.env`, hãy đặt:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Giá trị đầu tiên chọn phương thức xác thực. Giá trị thứ hai là địa chỉ tài nguyên, không phải
địa chỉ dự án. Giá trị thứ ba là tên **triển khai hiện có**, có thể khác
với tên mô hình trong danh mục. `AZURE_INFERENCE_CREDENTIAL` bị bỏ qua ở chế độ Entra.

Tạo môi trường Python riêng cho Bài học 06 như mô tả trong hướng dẫn thiết lập cục bộ
rồi chạy các lệnh sau từ thư mục gốc của kho lưu trữ:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Ví dụ này sử dụng `AzureCliCredential` và một nhà cung cấp mã thông báo có thể làm mới cho phạm vi
`https://cognitiveservices.azure.com/.default` . Ví dụ gửi một yêu cầu Responses tính phí
với ngân sách đầu ra được giới hạn. Hãy giữ mặc định dùng khóa nếu
bạn đang dùng cấu hình khóa hiện có được cho phép. Lựa chọn xác thực không hợp lệ sẽ gây lỗi
rõ ràng thay vì chuyển sang một danh tính khác.

### Bài học 17: thiết lập tác tử không cần khóa

[Bài học 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) sử dụng **điểm cuối của dự án
chứ không phải URL cơ sở tài nguyên ở trên. Yêu cầu Python 3.12+**, hoặc .NET 8 (SDK
, một triển khai mô hình và danh tính Entra có vai trò)Foundry User **trước đó** Azure AI User
(ở **phạm vi phù hợp. Việc tạo tài nguyên**) và triển khai
cần thêm quyền./Hãy làm theo
hướng dẫn bắt đầu nhanh về tài nguyên Foundry [Chạy](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

, chọn gói đăng ký của bạn, rồi sao chép `az login`của Bài học 17 vào
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) trong thư mục bài học đó: `.env` Cài đặt các yêu cầu đã ghim của bài học thay vì thêm Agent Framework vào

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

môi trường chung của khóa học. Các ví dụ dùng
trong Python và `AzureCliCredential` trong .NET. Với các ứng dụng đã triển khai, hãy cấu hình danh tính
`DefaultAzureCredential` được quản lý một cách rõ ràng. Không cần khóa API mô hình hay thông tin xác thực GitHub.
Ngoại tuyến

## Nhà cung cấp cục bộ / Suy luận trên thiết bị nghĩa là mô hình xử lý câu lệnh trên máy tính của bạn thay

vì gửi đến tài nguyên đám mây. Điều này có thể hữu ích khi khám phá các mô hình
ngôn ngữ nhỏ, nhưng việc cài đặt môi trường chạy cục bộ không khiến mọi bài tập
trong khóa học đều tương thích với nó.
Hãy bắt đầu với

bài kiểm tra chẩn đoán văn bản của Bài học 19 [trên máy tính của bạn. Foundry Local cần truy cập Internet để tải mô hình và](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
nhà cung cấp thực thi ban đầu. Các thành phần
CLI [và](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
REST API [vẫn đang ở bản xem trước; chưa xác lập thời hạn hỗ trợ sáu tháng.](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
Mục tiêu khóa học

| Trạng thái Foundry Local trong lần đánh giá này | Tạo văn bản cơ bản và câu lệnh đơn giản |
| --- | --- |
| Bài kiểm tra chẩn đoán văn bản Phi đã lưu trong bộ nhớ đệm chạy thành công qua CLI và OpenAI Chat Completions; chỉ là đường dẫn xem trước tùy chọn. | So sánh temperature trong các bài học 04 |
| Một phản hồi cục bộ không phải là bài tập so sánh hay kiểm định chất lượng mô hình. Quy trình lấy mẫu GPT-6 trên đám mây vẫn tách biệt./06 | Embeddings và RAG trong các bài học 07 |
| Chưa được xác thực cục bộ. Hãy kiểm tra một mô hình embedding thực tế và tạo lại toàn bộ vector đã lưu; chỉ hỗ trợ tạo văn bản là chưa đủ./08/15/20 | Tạo hình ảnh |
| chỉnh sửa trong bài học 09/Chưa xác thực phòng thực hành tạo hình ảnh cục bộ tương đương. Đầu vào hình ảnh trên mô hình thị giác không phải là đầu ra hình ảnh. | Công cụ hàm và tác tử được lưu trữ trong các bài học 11 |
| Chưa được xác thực cục bộ. Một cờ trong danh mục/17 | không chứng minh rằng các lệnh gọi công cụ hoạt động. Trong lần đánh giá này, `supportsToolCalling` có cờ đó, nhưng Foundry Local trả về lỗi máy chủ khi yêu cầu có kèm công cụ hàm. Không có vòng lặp công cụ cục bộ, dịch vụ được lưu trữ hay bài kiểm tra quản lý trạng thái nào thành công. `mistral-nemo-12b-instruct-generic-cpu:1` SFT trong bài học 18 |
| Không được cung cấp bởi bài kiểm tra chẩn đoán văn bản cục bộ; đừng thay thế huấn luyện bằng suy luận. | Tạo văn bản Mistral trong bài học 20 |
| Biến thể | đã tải xuống `mistral-nemo-12b-instruct-generic-cpu:1` khoảng 7 GB (đã trả lời một câu lệnh ngắn và một yêu cầu dịch sang tiếng Tây Ban Nha. Yêu cầu dùng công cụ hàm thất bại. Những kiểm tra này không thể chứng nhận bài tập so sánh Large) Small hoặc RAG./Công cụ Meta |
| thị giác trong bài học 21/Không có mục Meta | Llama nào được trả về từ danh mục cục bộ đã kiểm tra. Không khẳng định Foundry Local là giải pháp thay thế./Ollama |

[là một môi trường chạy cục bộ riêng](https://ollama.com/?WT.mc_id=academic-105485-koreyst) được thảo luận trong Bài học 19. Việc hỗ trợ mô hình và vòng đời của nó cần được
kiểm tra riêng; đây không phải là phương án dự phòng được tự động phê duyệt cho các phòng thực hành Foundry bị chặn.
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->