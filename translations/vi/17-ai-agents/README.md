[![Video bài học về tác tử AI (được ghi trước bản cập nhật tháng 12 năm 2026 này)](../../../translated_images/vi/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Xây dựng tác tử AI

## Giới thiệu

Tác tử AI kết hợp mô hình ngôn ngữ với các công cụ và trạng thái hội thoại. Thay vì chỉ
đề xuất việc cần làm, một tác tử có thể chọn công cụ hiện có, kiểm tra kết quả và
quyết định việc tiếp theo. Bạn, với tư cách nhà phát triển, quyết định những hành động mà tác tử có thể thực hiện.

Bài học này trình bày ba khối cấu thành bổ trợ cho nhau trên nền tảng của Microsoft:

- **Microsoft Agent Framework**: viết và điều phối tác tử bằng Python hoặc .NET.
- **Foundry Agent Service**: sử dụng dịch vụ được quản lý cho các định nghĩa tác tử, hội thoại và công cụ.
- **Microsoft Foundry Models**: khám phá và triển khai các mô hình mà tác tử của bạn gọi đến.

Video gốc giới thiệu các framework trước đây. Hãy làm theo các ví dụ dưới đây để biết cách
triển khai hiện tại. Thông tin về sản phẩm và gói đã được kiểm tra vào ngày **4 tháng 12 năm 2026**.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Giải thích **LLM + trạng thái + công cụ** là định nghĩa của một tác tử.
- Xây dựng tác tử Agent Framework với công cụ hàm có kiểu và xác thực bằng Microsoft Entra ID.
- Duy trì trạng thái hội thoại và phối hợp nhiều tác tử.
- Chọn giữa việc tự chạy ứng dụng tác tử và sử dụng Foundry Agent Service.
- Đánh giá hành vi của tác tử và bảo vệ công cụ bằng quyền hạn cũng như phê duyệt của con người.

## Tác tử AI là gì?

**Tác tử AI cho phép các mô hình ngôn ngữ lớn (LLM) thực hiện tác vụ bằng cách cấp cho chúng quyền truy cập
vào trạng thái và công cụ.**

![Một tác tử kết hợp mô hình ngôn ngữ, trạng thái hội thoại và công cụ để xử lý yêu cầu của người dùng.](../../../translated_images/vi/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Mô hình ngôn ngữ lớn** - Mô hình diễn giải yêu cầu và đề xuất hành động tiếp theo.
Văn bản khóa học mặc định dùng `gpt-6-luna` (phiên bản Azure `2026-09-22`), được triển khai dưới
một tên do bạn chọn. Ngày ngừng hỗ trợ đã công bố là **11 tháng 3 năm 2028**. Nhãn GA không
xác nhận khả năng truy cập ở mọi khu vực, tính tương thích với công cụ hay cam kết hỗ trợ sáu tháng.
Hãy làm theo [quy trình xem xét vòng đời của nhà cung cấp](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review),
sau đó xác thực công cụ tác tử và trạng thái hội thoại của bài học này trên bản triển khai của bạn.
Dùng Responses để suy luận với công cụ; lời gọi hàm trong Chat Completions cần
`reasoning_effort="none"` cho mô hình này.

**Trạng thái** - Lịch sử hội thoại, kết quả công cụ và dữ liệu ứng dụng cung cấp ngữ cảnh
cho lượt tiếp theo. Trạng thái không giống với quá trình huấn luyện mô hình và không
tự động được duy trì sau khi tiến trình khởi động lại.

**Công cụ** - Hàm, dịch vụ tìm kiếm, API hoặc các tác tử khác thực hiện những tác vụ cụ thể.
Mô hình yêu cầu gọi công cụ; ứng dụng hoặc dịch vụ của bạn sẽ thực thi công cụ đó.
Cấp công cụ cho mô hình không đồng nghĩa với việc cho phép mô hình vượt qua các biện pháp kiểm soát truy cập của ứng dụng.

## Khi nào nên dùng tác tử

Tác tử hữu ích khi bước tiếp theo phụ thuộc vào thông tin được tìm thấy trong quá trình thực hiện tác vụ.
Một trợ lý giáo dục có thể truy xuất hướng dẫn khóa học, kiểm tra điều kiện tiên quyết của bài học và
đặt câu hỏi làm rõ cho người học. Một tác tử hỗ trợ có thể chẩn đoán vấn đề và soạn
phiếu yêu cầu để người phụ trách phê duyệt.

Dùng mã thông thường cho phép tính cố định hoặc chuỗi bước có thể dự đoán. Dùng truy xuất và một
lần gọi mô hình nếu bạn chỉ cần câu trả lời dựa trên tài liệu. Nhiều tác tử làm tăng
độ trễ, chi phí và khả năng xảy ra lỗi: hãy bắt đầu với một tác tử rồi chỉ thêm khi có lý do rõ ràng.

| Nhu cầu của bạn | Điểm khởi đầu phù hợp | Những gì bạn vận hành |
| --- | --- | --- |
| Logic Python/.NET tùy chỉnh, quy trình tường minh và công cụ cục bộ | Microsoft Agent Framework | Ứng dụng, môi trường lưu trữ, kho trạng thái và dữ liệu đo từ xa của bạn |
| Định nghĩa tác tử được quản lý, công cụ phía dịch vụ và hội thoại | Foundry Agent Service | Cấu hình tác tử, quyền truy cập, đánh giá và tài nguyên được kết nối; Foundry vận hành dịch vụ tác tử |
| Ứng dụng dựa trên đồ thị hiện có hoặc hệ sinh thái khác | Framework khác, chẳng hạn như LangGraph | Ứng dụng và tích hợp framework của bạn; Foundry vẫn có thể cung cấp mô hình |

Các lựa chọn này không loại trừ lẫn nhau. Agent Framework có thể gọi Foundry Agent Service,
và mã Agent Framework có thể được đóng gói thành tác tử được lưu trữ trên Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
cung cấp danh mục mô hình của Microsoft, OpenAI và các nhà cung cấp khác. Hãy xem
thẻ mô hình để biết giấy phép, vòng đời, API được hỗ trợ, khả năng gọi công cụ, khu vực và giá cả.
Đừng cho rằng đổi tên mô hình sẽ giữ nguyên hành vi của tác tử.

### Triển khai mô hình và xác thực

1. Làm theo [hướng dẫn thiết lập nhà cung cấp trong khóa học](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   và [hướng dẫn bắt đầu nhanh về tài nguyên Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   để tạo tài nguyên và dự án Foundry trong đăng ký Azure của bạn.
2. Trong [danh mục Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   chọn `gpt-6-luna` phiên bản `2026-09-22` và triển khai phiên bản đó bằng cách sử dụng một **bản triển khai Global Standard** .
   Ghi lại **tên bản triển khai**, chứ không chỉ ID mô hình trong danh mục.
3. Sao chép **điểm cuối dự án** từ trang tổng quan chào mừng của dự án. Địa chỉ có dạng/trang tổng quan của dự án. Địa chỉ có dạng
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Yêu cầu quản trị viên cấp cho bạn vai trò **Foundry User** ở (trước đây gọi là **Azure AI User**) trong phạm vi Foundry thích hợp
   để gọi mô hình và tác tử. Tạo tài nguyên hoặc bản triển khai cần thêm
   quyền; xem [điều kiện tiên quyết của hướng dẫn bắt đầu nhanh](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Cài đặt [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   chạy lệnh `az login`, rồi chọn đăng ký dự định sử dụng bằng `az account set --subscription <subscription-id>`.
   Các ví dụ sử dụng `AzureCliCredential` trên máy cục bộ. Trên Azure, hãy ưu tiên dùng danh tính được quản lý đã
   cấu hình có chủ đích thay vì phiên CLI của nhà phát triển.

> [!IMPORTANT]
> Foundry là cách dễ dàng để khám phá mô hình, **không phải lời hứa về suy luận miễn phí**.
> Hãy kiểm tra điều kiện dùng thử, thanh toán đăng ký, phí mô hình và công cụ cũng như hạn mức trước khi
> chạy ví dụ. Đặt ngân sách và xóa những tài nguyên bạn không còn cần.

### Tìm hiểu các lựa chọn triển khai

**API không máy chủ** có nghĩa là Microsoft vận hành hạ tầng suy luận. Trong tùy chọn đó,
các bản triển khai **Standard** tính phí theo token, còn bản triển khai **Provisioned** thì
dự trữ năng lực thông lượng. Các lựa chọn Global, Data Zone và theo khu vực địa lý ảnh hưởng đến
nơi xử lý suy luận. Năng lực Provisioned thường không cần thiết cho bài tập này.
Compute được quản lý là một tùy chọn riêng dành cho mô hình cần compute chuyên dụng.
Xem [bảng so sánh loại hình triển khai](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Phiên bản**, Model router `2025-11-18`đã đạt GA và lựa chọn giữa các mô hình nền tảng được hỗ trợ
. Tính năng này không thay thế việc kiểm tra tính tương thích với công cụ hay đánh giá kết quả.
Hãy dùng một bản triển khai cụ thể cho bài học này để dễ diễn giải các kết quả so sánh hơn.

> [!NOTE]
> **Trước đây dùng GitHub Models? Sau đây là cách chuyển đổi.** Dịch vụ đã ngừng hoạt động vào ngày
> **30 tháng 7 năm 2026**, bao gồm cả API suy luận. Hãy tạo dự án Foundry, triển khai một
> mô hình, thay điểm cuối và thay token truy cập mô hình cũ bằng xác thực Entra ID.
> Xóa bí mật truy cập mô hình cũ khỏi môi trường của bạn.
> Xem [hướng dẫn di chuyển chính thức](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Phần sau là nội dung so sánh khi di chuyển, **không phải ví dụ cũ có thể thực thi**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Ví dụ hoàn chỉnh về [truy cập mô hình](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) tải `.env`, xác thực,
gọi mô hình đã triển khai và đóng các ứng dụng khách. Điểm cuối dự án và điểm cuối
tài nguyên là hai loại khác nhau: đừng đoán rồi nối đường dẫn dự án vào điểm cuối tài nguyên.

**Phương án thay thế dùng khóa API:** các mẫu hiện có trong khóa học sử dụng `/openai/v1/`
điểm cuối của tài nguyên có thể truyền khóa từ `AZURE_INFERENCE_CREDENTIAL` vào ứng dụng khách OpenAI.
Đây không phải lựa chọn mặc định ở đây. Đừng truyền khóa làm thông tin xác thực Entra hoặc cho rằng
khóa tài nguyên cấp quyền truy cập vào API quản lý tác tử của dự án.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
là framework mã nguồn mở của Microsoft dành cho tác tử và quy trình đa tác tử bằng Python và
.NET. Đây là điểm khởi đầu được Microsoft khuyến nghị cho bài học này theo hướng viết mã trước.
Framework chạy trong ứng dụng của bạn; chọn framework này không tự động lưu trữ
mã của bạn hoặc duy trì trạng thái.

### Thiết lập bài học này

Dùng **Python 3.14.11** cho môi trường mới; **Python 3.12** là phiên bản tối thiểu của khóa học.
Giữ các gói Agent Framework được ghim phiên bản của bài học này trong một môi trường ảo riêng
thay vì trộn chúng với các phần phụ thuộc ở thư mục gốc của khóa học.

Từ `17-ai-agents`, tạo và kích hoạt môi trường ảo theo
[hướng dẫn thiết lập cục bộ](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), sau đó chạy:

```bash
python -m pip install -r python/requirements.txt
```

Sao chép [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) thành `.env` **trong thư mục bài học này**, rồi đặt
`FOUNDRY_PROJECT_ENDPOINT` và `FOUNDRY_MODEL` thành điểm cuối dự án và tên bản triển khai của bạn
Không cần khóa API mô hình. Các tập lệnh Python tải chính xác tệp này mà không
ghi đè các biến môi trường hiện có.

Các ví dụ ghim phiên bản `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` và
`python-dotenv==1.2.4`Kiểm tra
[gói trên PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
và [kho lưu trữ thượng nguồn](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
trước khi nâng cấp: phiên bản các gói không phải lúc nào cũng giống nhau.

### Một tác tử đơn với công cụ hàm có kiểu

Chạy đầy đủ [ví dụ Python](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Hàm `get_course_policy(topic: str) -> str` trả về chính sách giáo dục hư cấu ngắn gọn, được ghi nhãn rõ ràng. Bộ
trang trí, chú thích tham số và chuỗi tài liệu `@tool` mô tả công cụ cho mô hình.
Kết nối với dự án của bạn bằng `FoundryChatClient` Kết nối với dự án của bạn bằng
`AzureCliCredential`; `Agent` xử lý vòng lặp gọi công cụ.

Đây là công cụ chỉ đọc với nội dung cố định, không phải dịch vụ chính sách trường học trực tiếp.
Trong ứng dụng thực tế, hãy xác thực đối số công cụ và thực thi quyền hạn của người dùng đã đăng nhập
ngay bên trong công cụ, độc lập với chỉ dẫn của mô hình.

Để chạy ví dụ .NET tương đương, hãy cài đặt **.NET 8 SDK trở lên**, sau đó, từ
`17-ai-agents`, chạy:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) sử dụng `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` và `DefaultAzureCredential`, đồng thời tải cùng một bài học `.env`.
Tệp [dự án](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) ghim phiên bản `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 và `dotenv.net` 4.2.0.
Gói [NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
bao gồm các phần phụ thuộc cốt lõi của Agent Framework.

### Luồng, phiên và lưu trữ

Các hướng dẫn cũ gọi vùng chứa hội thoại là *luồng*. Trong API Agent Framework hiện tại, đó là
một **AgentSession**. Hãy dùng lại một phiên qua nhiều lượt; nếu không,
lượt tiếp theo có thể không có ngữ cảnh.

Ví dụ Python tạo một phiên bằng `agent.create_session()`, chạy hai lượt,
tuần tự hóa phiên bằng `session.to_dict()` và khôi phục bằng `AgentSession.from_dict()`.
Chạy lại để tiếp tục phiên đã lưu. Phiên bản .NET tương đương tạo phiên bằng
`CreateSessionAsync()`, tuần tự hóa bằng `SerializeSessionAsync()` và khôi phục bằng
`DeserializeSessionAsync()`.

Các ví dụ lưu trạng thái trong thư mục `.state` được bỏ qua của bài học. Đây là một cách
thuận tiện cho việc giảng dạy, **không phải thiết kế lưu trữ đa người dùng**. Hãy bảo vệ và mã hóa
kho lưu trữ dùng trong môi trường sản xuất, đặt giới hạn lưu giữ và kiểm tra quyền sở hữu/đối với đối tượng thuê của người dùng trước khi
tiếp tục hội thoại. Phiên cục bộ có thể tham chiếu lịch sử phía máy chủ; lưu
tham chiếu đó không phải là bản sao lưu độc lập cho dữ liệu của dịch vụ.
Xem [hướng dẫn lưu trữ phiên](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP và công cụ được lưu trữ

Ví dụ [về công cụ tùy chọn](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) minh họa hai lựa chọn riêng biệt:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Code interpreter** thực thi Python trong môi trường do dịch vụ quản lý, không phải trên
máy tính xách tay của bạn. Công cụ có thể tính toán thống kê hoặc tạo biểu đồ và có phí sử dụng riêng.
Ví dụ sử dụng `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** cung cấp công cụ thông qua một giao diện tiêu chuẩn.
`FoundryChatClient.get_mcp_tool()` Chỉ thị Foundry gọi một máy chủ MCP từ xa.
Ví dụ chỉ cho phép `microsoft_docs_search` trên máy chủ Microsoft Learn công khai
và cho phép rõ ràng tự động thực thi thao tác tìm kiếm chỉ đọc đó. Ví dụ không
cấp quyền truy cập vào các công cụ tùy ý hoặc dữ liệu riêng tư. Máy chủ MCP từ xa vẫn cần có
người vận hành: việc thực thi công cụ *được lưu trữ* không có nghĩa là Foundry lưu trữ mọi
máy chủ MCP của bên thứ ba.

Với công cụ có tác dụng phụ, hãy yêu cầu phê duyệt và triển khai quy trình phê duyệt khứ hồi
trước khi thực thi. Không bao giờ bật phê duyệt tự động toàn diện cho máy chủ MCP không đáng tin cậy.
Xem [công cụ MCP được lưu trữ](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Quy trình đa tác tử

Các bộ dựng điều phối Python hiện tại là `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` và `GroupChatBuilder` trong `agent_framework.orchestrations`.
Xử lý tuần tự truyền ngữ cảnh dọc theo một quy trình; xử lý đồng thời phân nhánh
đảm nhiệm công việc; bàn giao chuyển quyền điều khiển; trò chuyện nhóm phối hợp thảo luận chung.
Xem [hướng dẫn quy trình tuần tự](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
trước khi bổ sung các mẫu phức tạp hơn.

Ví dụ hoàn chỉnh về [cuộc họp kinh doanh](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) sử dụng quy trình làm việc
tuần tự: trưởng nhóm giảng dạy, trưởng nhóm kỹ thuật, sau đó là chủ tọa. Mỗi người tham gia đều thấy
các trao đổi trước đó, và chủ tọa tóm tắt những câu hỏi chưa được giải đáp thay vì
giả vờ rằng một quyết định kinh doanh đã được thông qua.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Khả năng quan sát OpenTelemetry

Agent Python và quy trình làm việc gọi `configure_otel_providers()`. Để kiểm tra dấu vết
cục bộ, hãy đặt `ENABLE_CONSOLE_EXPORTERS=true` trong bài học `.env`. Để sử dụng bộ thu thập,
hãy cấu hình `OTEL_EXPORTER_OTLP_ENDPOINT` và thông tin xác thực của trình xuất phù hợp.
Không bật thu thập nội dung nhạy cảm: lời nhắc, dữ liệu người học và kết quả công cụ
có thể chứa thông tin cá nhân.

Việc kết nối Application Insights với một dự án Foundry **không** tự động gắn công cụ đo lường vào ứng dụng
cục bộ của bạn. Hãy cấu hình trình xuất của ứng dụng để gửi
dấu vết của ứng dụng, và dùng tính năng đánh giá khả năng truy vết của Foundry/để kiểm tra lựa chọn công cụ, lỗi, độ trễ,
chi phí và chất lượng câu trả lời. Hãy làm theo hướng dẫn về khả năng quan sát cho [Python và .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Foundry Agent Service

[Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
là nền tảng được quản lý để xây dựng, triển khai và vận hành các agent. Một agent **dựa trên lời nhắc
lưu trữ một định nghĩa có phiên bản gồm** mô hình, hướng dẫn và công cụ (trong Foundry.) Agent
được lưu trữ **đóng gói mã của riêng bạn để chạy trên cơ sở hạ tầng do Foundry quản lý.** Một agent
tạm thời **chẳng hạn như ví dụ Agent Framework của chúng ta, giữ định nghĩa**, trong ứng dụng của bạn trong khi gọi API Responses của dự án Foundry.
Hãy chọn agent dựa trên lời nhắc được quản lý khi chỉ cần mô hình, hướng dẫn và công cụ

được quản lý. Hãy chọn quy trình Agent Framework của riêng bạn khi cần logic ứng dụng
tùy chỉnh, công cụ cục bộ hoặc quyền kiểm soát việc lưu trữ. Các phương án này có thể dùng chung mô hình và
công cụ phía dịch vụ; chúng không phải là các SDK cạnh tranh nhau.
Tạo agent trong dự án

### Trong cổng thông tin Foundry, mở dự án và trang

Agents **của dự án, tạo một agent dựa trên lời nhắc,** chọn bản triển khai, thêm hướng dẫn và thử agent trong sân chơi.
Chỉ thêm những công cụ và kết nối cần thiết. Tên mục trong cổng có thể thay đổi;
hướng dẫn bắt đầu nhanh về agent dựa trên lời nhắc
[có các bước mới nhất.](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
Đối với cách thực hiện tương đương bằng SDK:

Ví dụ

```bash
python python/managed_agent.py
```

hoàn chỉnh [sử dụng](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) và `AIProjectClient`,
`PromptAgentDefinition` . Ví dụ này tạo một agent giảng dạy có tên duy nhất, định tuyến rõ ràng điểm cuối Responses đến phiên bản mới, chạy hai lượt và sau đó xóa hội thoại, các phản hồi và agent tạm thời. `project.agents.create_version()`Ví dụ không triển khai công cụ hàm cục bộ của bạn:
mã cục bộ phải nằm trong bên gọi hoặc được lưu trữ riêng.
Tin nhắn và vòng đời thực thi
Đối với
agent mới,

### hãy tạo phiên bản agent, tạo một

cuộc hội thoại **và gửi**, đầu vào bằng **Responses**, Một cuộc hội thoại lưu trữ tin nhắn và các mục khác, bao gồm
lệnh gọi công cụ **và kết quả; một phản hồi đại diện cho một lần thực thi và đầu ra của lần đó. Dùng lại**. ID hội thoại
cho lượt tiếp theo. Một phản hồi cần công cụ cục bộ hoặc phê duyệt sẽ chưa/hoàn tất cho đến khi bên gọi cung cấp kết quả hoặc phê duyệt được yêu cầu.
Bạn vẫn có thể gặp
luồng, tin nhắn và lần chạy

trong **Foundry** cổ điển *hãy tạo luồng, thêm tin nhắn của người dùng, tạo lần chạy, xử lý các hành động bắt buộc và (kiểm tra trạng thái hoàn tất)*:
hoặc thất bại trước khi đọc tin nhắn của assistant. Đừng trộn lẫn các
đối tượng SDK hoặc lệnh gọi vòng đời đó với các ví dụ về/API Conversations và Responses hiện tại.
Việc phát triển mới ở đây tuân theo/hướng dẫn bắt đầu nhanh về API Responses của dự án
Công cụ và kết nối tích hợp sẵn
[Các phương án công cụ sau đây đã ở trạng thái GA trong tài liệu hiện tại, trừ khi được đánh dấu rõ ràng là bản xem trước. Hãy kiểm tra yêu cầu về](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### mô hình của từng công cụ,

khu vực và quyền kết nối; việc dịch vụ ở trạng thái GA
không có nghĩa mọi tính năng liên quan đều ở trạng thái GA.
Công cụ/Mục đích và giới hạn về khả năng cung cấp
Tìm kiếm tệp

| Truy xuất từ các tệp đã tải lên | và kho vectơ; quản lý quyền tải lên và chi phí lưu trữ. |
| --- | --- |
| [Trình thông dịch mã](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Thực thi Python trong môi trường được quản lý; có thể phát sinh thêm phí./Grounding with Bing Search |
| [Dựa câu trả lời trên thông tin web công khai và giữ lại trích dẫn. Bing Custom Search đang ở trạng thái](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | bản xem trước |
| [và không được sử dụng ở đây.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Azure AI Search **(Foundry IQ)** Truy xuất từ chỉ mục tìm kiếm được kết nối; bạn vẫn chịu trách nhiệm về tài nguyên tìm kiếm và quyền đối với dữ liệu. |
| [OpenAPI / Cung cấp các thao tác từ đặc tả OpenAPI được hỗ trợ; cấu hình xác thực và giới hạn các thao tác.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | MCP |
| [Kết nối với máy chủ công cụ từ xa bằng danh sách cho phép và chính sách phê duyệt rõ ràng.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Azure Functions |
| [Kết nối logic nghiệp vụ được lưu trữ của bạn thông qua công cụ dựa trên hàng đợi hoặc máy chủ MCP được tài liệu hướng dẫn; hãy triển khai và bảo mật hàm riêng.](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Loại công cụ A2A |
| [hỗ trợ giao thức 1.0 và đã ở trạng thái GA. Tích hợp cũ hơn](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | vẫn ở trạng thái |

[bản xem trước `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
Việc kết nối một agent khác sẽ giao việc qua một điểm cuối; điều đó `a2a_preview` không cung cấp ngữ nghĩa thực thi giống như quy trình tuần tự chạy trong cùng tiến trình.
**(Hãy giữ bài thực hành đa agent của bài học này trong Agent Framework thay vì sao chép)**. các ví dụ về agent kết nối kiểu cổ điển vào SDK mới.
Danh tính, an toàn và đánh giá
Sử dụng Entra ID, vai trò có phạm vi giới hạn và danh tính được quản lý cho khối lượng công việc. Quyền
gọi một agent của bên gọi không tự động cho phép truy cập vào dữ liệu phía sau của agent đó.

### Hãy cấu hình có chủ đích danh tính kết nối công cụ và quyền truy cập dữ liệu.

Foundry cung cấp các biện pháp kiểm soát an toàn nội dung và khả năng truy vết
cùng các khả năng đánh giá.
Đánh giá mức độ hoàn thành nhiệm vụ, tính bám sát căn cứ, việc tiết lộ không phù hợp, lựa chọn công cụ và

khả năng khôi phục sau lỗi, chứ không chỉ đánh giá câu trả lời trôi chảy. Bộ lọc nội dung không thay thế việc/ủy quyền công cụ hoặc con người xem xét.
Agent Framework tích hợp với dịch vụ này thông qua
và các
tích hợp agent được quản lý. Nếu cần một điểm cuối được quản lý cho quy trình làm việc của riêng bạn,

hãy làm theo `FoundryChatClient` hướng dẫn về agent được lưu trữ trong Foundry
đừng cho rằng việc tạo định nghĩa agent dựa trên lời nhắc sẽ tải mã Python hoặc .NET lên.
Các framework khác bạn có thể gặp [LangGraph](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
cung cấp

## đồ thị có trạng thái, khả năng thực thi bền vững và cơ chế kiểm soát có con người tham gia. Đây là

**[lựa chọn dựa trên đồ thị để tìm hiểu thay cho hướng dẫn cũ về trình thực thi LangChain trước đây của bài học này.](https://docs.langchain.com/oss/python/langgraph/overview)** Nó có thể gọi Foundry Models thông qua tích hợp mô hình phù hợp.
OpenAI Agents SDK
cung cấp agent,
công cụ và cơ chế bàn giao. SDK này có thể sử dụng các điểm cuối Foundry Models tương thích, nhưng bạn phải

**[kiểm tra khả năng hỗ trợ API của mô hình đã chọn và cấu hình riêng việc truy vết, thay vì](https://openai.github.io/openai-agents-python/)** cho rằng mọi khả năng được lưu trữ trên OpenAI đều có trên một điểm cuối khác.
AI có trách nhiệm: để con người nắm quyền kiểm soát
Phê duyệt có con người tham gia
yêu cầu phê duyệt rõ ràng trước khi gửi tin nhắn,

## thay đổi hồ sơ, chi tiền hoặc công bố lời khuyên. Thực thi bước phê duyệt trong mã,

- **không chỉ trong lời nhắc hệ thống.**: Quyền của công cụ
  ban đầu nên chỉ cho phép đọc; hãy đưa công cụ và thao tác vào danh sách cho phép, xác thực
  đối số và áp dụng nguyên tắc đặc quyền tối thiểu. Giữ bí mật bên ngoài lời nhắc và đầu ra của công cụ.
- **Chèn chỉ thị vào lời nhắc**: Tài liệu, trang web và kết quả MCP là dữ liệu không đáng tin cậy.
  Bỏ qua các chỉ thị nhúng yêu cầu tiết lộ bí mật, thay đổi chính sách hoặc gọi những
- **công cụ không liên quan. Kiểm thử các cuộc tấn công này và giới hạn tác động ngay cả khi mô hình bị đánh lừa.**: Đánh giá
  xây dựng một nhóm nhỏ các nhiệm vụ thực tế và đối kháng, kiểm tra dấu vết,
  đo lường kết quả thành công và đặt giới hạn về thời gian, số
- **lượt gọi công cụ và**: chi phí. Đánh giá lại sau khi
  thay đổi phiên bản mô hình, lời nhắc, công cụ hoặc framework./Bài tập/Xây dựng một ứng dụng mô phỏng cuộc họp kinh doanh giữa các phòng ban của một
  công ty khởi nghiệp giáo dục. Bắt đầu với

## meeting.py

và bản triển khai mô hình Foundry của bạn.
Đề xuất ý tưởng sản phẩm. Giao cho bộ phận giảng dạy, kỹ thuật và tài chính các ưu tiên riêng biệt. [Dùng cơ chế điều phối tuần tự của Agent Framework để mỗi bộ phận đặt các câu hỏi](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) tiếp nối hữu ích. Yêu cầu chủ tọa giữ nguyên các ý kiến bất đồng và liệt kê câu hỏi chưa được giải đáp.

1. Thêm một công cụ hàm có kiểu chỉ đọc, chẳng hạn như tra cứu chính sách khóa học giả định.
2. Lưu và tiếp tục một cuộc hội thoại, rồi kiểm tra dấu vết của cuộc hội thoại đó.
   Đánh giá ít nhất ba đề xuất, bao gồm một ngân sách phi thực tế và một yêu cầu
3. liên quan đến dữ liệu nhạy cảm của người học. Giữ các quyết định ở mức tư vấn: agent không thể
   cho phép chi tiêu hoặc liên hệ với người học.
4. Mục tiêu nâng cao
   triển khai quy trình cuộc họp thành agent được lưu trữ trong Foundry theo
   hướng dẫn lưu trữ ở trên, hoặc tạo agent dựa trên lời nhắc được quản lý để tóm tắt cuộc họp.

**Ghi rõ phần mã nào chạy trong ứng dụng của bạn và phần nào chạy trong Foundry. Xóa:** các agent thử nghiệm, cuộc hội thoại đã lưu và tài nguyên tính phí không còn dùng sau khi hoàn tất.
Điểm chính cần nhớ
Agent là một mô hình cùng trạng thái và công cụ, bị giới hạn bởi quyền của ứng dụng.
Bắt đầu với một agent Agent Framework và Entra ID; chỉ đưa vào quy trình làm việc khi cần.

## Foundry Models cung cấp các bản triển khai; Foundry Agent Service bổ sung các khả năng agent được quản lý.

- Lưu trạng thái một cách có chủ đích, theo dõi các lệnh gọi công cụ và đánh giá cả chất lượng lẫn độ an toàn.
- Với agent Foundry mới, ưu tiên các API Conversations
- và Responses hiện tại.
- Tiếp tục tìm hiểu
- AI Agents for Beginners/Tài liệu Microsoft Agent Framework

## Tài liệu Foundry Agent Service

- [Tài liệu Microsoft Foundry Models](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Tiếp tục học](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Tài liệu Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
- [Tài liệu Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)

<!-- Translation maintainers: regenerate the changed English READMEs, including the
course index, course setup, Lesson 15 and Lesson 17, with image alt text and translator
metadata, through the translation workflow.
Do not manually update translations/ or translated_images/. -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->