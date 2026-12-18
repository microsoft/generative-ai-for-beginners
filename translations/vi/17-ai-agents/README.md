[![Video bài học về tác tử AI (được ghi hình trước bản cập nhật tháng 12 năm 2026 này)](../../../translated_images/vi/17-lesson-banner.a5b918fb0920e4e6.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/yAXVW-lUINc)

# Xây dựng tác tử AI

## Giới thiệu

Tác tử AI kết hợp mô hình ngôn ngữ với các công cụ và trạng thái hội thoại. Thay vì chỉ
đề xuất việc cần làm, một tác tử có thể chọn một công cụ khả dụng, kiểm tra kết quả và
quyết định việc tiếp theo. Bạn, với tư cách nhà phát triển, quyết định những hành động mà tác tử được phép thực hiện.

Bài học này trình bày ba khối xây dựng bổ trợ cho nhau trên nền tảng của Microsoft:

- **Microsoft Agent Framework**: viết và điều phối tác tử bằng Python hoặc .NET.
- **Foundry Agent Service**: sử dụng dịch vụ được quản lý cho các định nghĩa tác tử, cuộc hội thoại và công cụ.
- **Microsoft Foundry Models**: khám phá và triển khai các mô hình mà tác tử của bạn gọi.

Video gốc giới thiệu các framework trước đây. Hãy làm theo những ví dụ dưới đây để xem
cách triển khai hiện tại. Thông tin về sản phẩm và gói đã được kiểm tra vào **ngày 4 tháng 12 năm 2026**.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Giải thích **LLM + trạng thái + công cụ** là định nghĩa của một tác tử.
- Xây dựng tác tử Agent Framework với công cụ hàm có kiểu và xác thực Microsoft Entra ID.
- Duy trì trạng thái hội thoại và phối hợp nhiều tác tử.
- Chọn giữa việc chạy ứng dụng tác tử của riêng bạn và sử dụng Foundry Agent Service.
- Đánh giá hành vi của tác tử và bảo vệ công cụ bằng quyền hạn cùng sự phê duyệt của con người.

## Tác tử AI là gì?

**Tác tử AI cho phép mô hình ngôn ngữ lớn (LLM) thực hiện tác vụ bằng cách cấp cho chúng quyền truy cập
vào trạng thái và công cụ.**

![Tác tử kết hợp mô hình ngôn ngữ, trạng thái hội thoại và công cụ để thực hiện yêu cầu của người dùng.](../../../translated_images/vi/what-agent.21f2893bdfd01e6a.webp?WT.mc_id=academic-105485-koreyst)

**Mô hình ngôn ngữ lớn** - Mô hình diễn giải yêu cầu và đề xuất hành động tiếp theo.
Các ví dụ trong danh mục Foundry bao gồm `gpt-5-mini` (phiên bản `2025-08-07`),
`gpt-5.4-mini` (phiên bản `2026-03-17`) và `Llama-3.3-70B-Instruct`. Đây là các mô hình
được cung cấp rộng rãi (GA) theo
[bảng vòng đời mô hình](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst).
GA không có nghĩa là khả dụng ở mọi khu vực hoặc tương thích với mọi công cụ. Bài học này
sử dụng mặc định của khóa học, `gpt-5-mini`, được triển khai với tên do bạn chọn.

**Trạng thái** - Lịch sử hội thoại, kết quả từ công cụ và dữ liệu ứng dụng cung cấp ngữ cảnh
cho lượt tiếp theo. Trạng thái không giống với việc huấn luyện mô hình và không
tự động được duy trì sau khi tiến trình khởi động lại.

**Công cụ** - Hàm, dịch vụ tìm kiếm, API hoặc tác tử khác thực hiện các tác vụ cụ thể.
Mô hình yêu cầu gọi công cụ; ứng dụng hoặc dịch vụ của bạn thực thi yêu cầu đó.
Cấp công cụ cho mô hình không đồng nghĩa với việc cho phép mô hình vượt qua các biện pháp kiểm soát quyền truy cập của ứng dụng.

## Khi nào nên sử dụng tác tử

Tác tử hữu ích khi bước tiếp theo phụ thuộc vào thông tin được phát hiện trong quá trình thực hiện tác vụ.
Một trợ lý giáo dục có thể truy xuất hướng dẫn khóa học, kiểm tra điều kiện tiên quyết của bài học và
đặt câu hỏi làm rõ cho người học. Một tác tử hỗ trợ có thể chẩn đoán vấn đề và soạn
phiếu yêu cầu để một người phê duyệt.

Dùng mã thông thường cho phép tính cố định hoặc chuỗi thao tác có thể dự đoán. Dùng truy xuất và một
lần gọi mô hình nếu bạn chỉ cần câu trả lời dựa trên tài liệu. Nhiều tác tử
làm tăng độ trễ, chi phí và khả năng xảy ra lỗi: hãy bắt đầu với một tác tử và chỉ thêm tác tử khác khi có lý do rõ ràng.

| Nhu cầu của bạn | Điểm khởi đầu phù hợp | Những gì bạn vận hành |
| --- | --- | --- |
| Logic Python tùy chỉnh/hoặc .NET, quy trình rõ ràng và công cụ cục bộ | Microsoft Agent Framework | Ứng dụng, nơi lưu trữ, kho lưu trạng thái và đo từ xa của bạn |
| Định nghĩa tác tử, công cụ phía dịch vụ và hội thoại được quản lý | Foundry Agent Service | Cấu hình tác tử, quyền truy cập, đánh giá và tài nguyên được kết nối; Foundry vận hành dịch vụ tác tử |
| Ứng dụng hiện có dựa trên đồ thị hoặc một hệ sinh thái khác | Các framework khác, chẳng hạn như LangGraph | Ứng dụng và tích hợp framework của bạn; Foundry vẫn có thể cung cấp mô hình |

Các lựa chọn này không loại trừ lẫn nhau. Agent Framework có thể gọi Foundry Agent Service,
và mã Agent Framework có thể được đóng gói thành tác tử được lưu trữ trên Foundry.

## Microsoft Foundry Models

[Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst)
cung cấp danh mục mô hình từ Microsoft, OpenAI và các nhà cung cấp khác. Hãy xem thẻ
mô hình để biết giấy phép, vòng đời, API được hỗ trợ, khả năng gọi công cụ, khu vực và giá cả.
Đừng cho rằng việc đổi tên mô hình sẽ giữ nguyên hành vi của tác tử.

### Triển khai mô hình và xác thực

1. Làm theo hướng dẫn [thiết lập nhà cung cấp của khóa học](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
   và [hướng dẫn bắt đầu nhanh về tài nguyên Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)
   để tạo tài nguyên và dự án Foundry trong gói đăng ký Azure của bạn.
2. Trong [danh mục Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst),
   chọn `gpt-5-mini` và triển khai bằng **Global Standard** triển khai khả dụng.
   Ghi lại **tên triển khai**, chứ không chỉ ID mô hình trong danh mục.
3. Sao chép **điểm cuối dự án** từ trang tổng quan chào mừng của dự án. Định dạng của nó giống như/trang tổng quan dự án. Nó có dạng
   `https://<resource>.services.ai.azure.com/api/projects/<project>`.
4. Yêu cầu quản trị viên cấp cho bạn vai trò **Foundry User** vai trò (trước đây là **Azure AI User**) ở phạm vi Foundry thích hợp
   để gọi mô hình và tác tử. Việc tạo tài nguyên hoặc triển khai cần thêm
   quyền; xem [các điều kiện tiên quyết của hướng dẫn bắt đầu nhanh](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst).
5. Cài đặt [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli?WT.mc_id=academic-105485-koreyst),
   chạy `az login`, rồi chọn gói đăng ký dự định sử dụng bằng `az account set --subscription <subscription-id>`.
   Các ví dụ sử dụng `AzureCliCredential` trên máy cục bộ. Trên Azure, hãy ưu tiên dùng
   danh tính được quản lý cấu hình rõ ràng thay vì phiên CLI của nhà phát triển.

> [!IMPORTANT]
> Foundry là cách dễ dàng để khám phá mô hình, **không phải lời hứa rằng suy luận sẽ miễn phí**.
> Kiểm tra điều kiện dùng thử, thanh toán gói đăng ký, phí mô hình và công cụ cũng như hạn mức trước khi
> chạy ví dụ. Đặt ngân sách và xóa các tài nguyên bạn không còn cần.

### Tìm hiểu các lựa chọn triển khai

**API không máy chủ** có nghĩa là Microsoft vận hành hạ tầng suy luận. Trong
lựa chọn này, **Standard** triển khai tính phí theo token, còn **Provisioned** triển khai
với phạm vi Global, Data Zone và theo địa lý ảnh hưởng đến nơi xử lý suy luận. Thông thường, bài tập này không cần năng lực Provisioned.
Năng lực Provisioned thường không cần thiết cho bài tập này.
Tính toán được quản lý là một lựa chọn riêng dành cho các mô hình cần năng lực tính toán chuyên dụng.
Xem [bảng so sánh loại hình triển khai](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types?WT.mc_id=academic-105485-koreyst).

**Model router**, phiên bản `2025-11-18`, đã đạt GA và lựa chọn giữa các mô hình nền tảng được hỗ trợ
. Đây không phải giải pháp thay thế cho việc kiểm tra tính tương thích với công cụ hoặc đánh giá kết quả.
Hãy dùng một triển khai cụ thể cho bài học này để dễ diễn giải các so sánh hơn.

> [!NOTE]
> **Trước đây bạn dùng GitHub Models? Đây là cách chuyển đổi.** Dịch vụ này đã ngừng hoạt động vào
> **ngày 30 tháng 7 năm 2026**, bao gồm cả API suy luận. Hãy tạo một dự án Foundry, triển khai một
> mô hình, thay điểm cuối và thay token truy cập mô hình cũ bằng xác thực Entra ID.
> Xóa bí mật truy cập mô hình cũ khỏi môi trường của bạn.
> Xem [hướng dẫn di chuyển chính thức](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/quickstart-github-models?WT.mc_id=academic-105485-koreyst).

Phần sau là bảng so sánh quá trình di chuyển, **không phải ví dụ cũ có thể thực thi**:

```diff
- client = OpenAI(base_url=legacy_endpoint, api_key=legacy_model_access_token)
+ credential = AzureCliCredential()
+ project = AIProjectClient(endpoint=os.environ["FOUNDRY_PROJECT_ENDPOINT"], credential=credential)
+ client = project.get_openai_client()
```

Ví dụ đầy đủ về [truy cập mô hình](../../../17-ai-agents/python/models.py?WT.mc_id=academic-105485-koreyst) tải `.env`, xác thực,
gọi mô hình đã triển khai và đóng các máy khách. Điểm cuối dự án và điểm cuối
tài nguyên là hai loại khác nhau: đừng tùy tiện thêm đường dẫn dự án vào điểm cuối tài nguyên.

**Lựa chọn thay thế bằng khóa API:** các mẫu hiện có của khóa học có thể dùng điểm cuối của tài nguyên `/openai/v1/`
để truyền khóa lấy từ `AZURE_INFERENCE_CREDENTIAL` cho máy khách OpenAI.
Đây không phải lựa chọn mặc định ở đây. Đừng truyền khóa làm thông tin xác thực Entra hoặc cho rằng
khóa tài nguyên cấp quyền truy cập vào API quản lý tác tử của dự án.

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/overview/?WT.mc_id=academic-105485-koreyst)
là framework mã nguồn mở của Microsoft dành cho tác tử và quy trình nhiều tác tử bằng Python và
.NET. Đây là điểm khởi đầu theo hướng viết mã được Microsoft khuyến nghị cho bài học này.
Framework chạy trong ứng dụng của bạn; chọn framework này không tự động lưu trữ
mã hoặc duy trì trạng thái của bạn.

### Thiết lập bài học này

Sử dụng **Python 3.14.11** cho môi trường mới; **Python 3.12** là phiên bản tối thiểu của khóa học.
Giữ các gói Agent Framework được ghim phiên bản của bài học này trong môi trường ảo
riêng, thay vì trộn chúng với các phần phụ thuộc ở thư mục gốc của khóa học.

Từ `17-ai-agents`, tạo và kích hoạt môi trường ảo theo
[hướng dẫn thiết lập cục bộ](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst), sau đó chạy:

```bash
python -m pip install -r python/requirements.txt
```

Sao chép [`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) vào `.env` **trong thư mục bài học này**, rồi đặt
`FOUNDRY_PROJECT_ENDPOINT` và `FOUNDRY_MODEL` thành điểm cuối dự án và tên triển khai của bạn
tên. Không cần khóa API mô hình. Các tập lệnh Python tải chính xác tệp này mà không
ghi đè các biến môi trường hiện có.

Các ví dụ ghim phiên bản `agent-framework-core==1.26.0`,
`agent-framework-foundry==1.16.2`, `agent-framework-orchestrations==1.4.2`,
`azure-ai-projects==2.11.0`, `azure-identity==1.27.1`, `openai==3.60.0` và
`python-dotenv==1.2.4`. Hãy kiểm tra
[gói trên PyPI](https://pypi.org/project/agent-framework-foundry/1.16.2/)
và [kho lưu trữ thượng nguồn](https://github.com/microsoft/agent-framework?WT.mc_id=academic-105485-koreyst)
trước khi nâng cấp: phiên bản các gói không phải lúc nào cũng giống nhau.

### Một tác tử đơn với công cụ hàm có kiểu

Chạy ví dụ [Python đầy đủ](../../../17-ai-agents/python/agent.py?WT.mc_id=academic-105485-koreyst):

```bash
python python/agent.py
```

Hàm `get_course_policy(topic: str) -> str` trả về một chính sách giáo dục hư cấu, được ghi nhãn rõ ràng. Trình trang trí
The `@tool` trình trang trí, chú thích tham số và chuỗi tài liệu
mô tả công cụ cho mô hình. `FoundryChatClient` kết nối với dự án của bạn bằng
`AzureCliCredential`; `Agent` xử lý vòng lặp gọi công cụ.

Đây là công cụ chỉ đọc với nội dung cố định, không phải dịch vụ chính sách trường học trực tuyến.
Trong ứng dụng thực tế, hãy xác thực đối số của công cụ và thực thi quyền hạn của
người dùng đã đăng nhập bên trong công cụ, độc lập với chỉ dẫn của mô hình.

Đối với ví dụ .NET tương ứng, hãy cài đặt **.NET 8 SDK hoặc phiên bản mới hơn**, sau đó, từ
`17-ai-agents`, chạy:

```bash
dotnet restore dotnet/Agents.csproj
dotnet run --project dotnet/Agents.csproj
```

[Program.cs](../../../17-ai-agents/dotnet/Program.cs?WT.mc_id=academic-105485-koreyst) sử dụng `AIProjectClient.AsAIAgent`,
`AIFunctionFactory.Create` và `DefaultAzureCredential`, đồng thời tải cùng một bài học `.env`.
Tệp [dự án](../../../17-ai-agents/dotnet/Agents.csproj?WT.mc_id=academic-105485-koreyst) ghim phiên bản `Microsoft.Agents.AI.Foundry` 1.5.0,
`Azure.AI.Projects` 3.0.0, `Azure.Identity` 1.21.0 và `dotenv.net` 4.2.0.
Tệp [gói NuGet](https://www.nuget.org/packages/Microsoft.Agents.AI.Foundry/1.5.0)
đưa vào các phần phụ thuộc cốt lõi của Agent Framework.

### Luồng, phiên và lưu trữ

Các hướng dẫn cũ gọi vùng chứa hội thoại là *thread*. Trong API Agent
Framework hiện tại, đó là **AgentSession**. Hãy dùng lại một phiên qua các lượt; nếu không,
lượt tiếp theo có thể không có ngữ cảnh.

Ví dụ Python tạo một phiên bằng `agent.create_session()`, chạy hai lượt,
tuần tự hóa phiên bằng `session.to_dict()` và khôi phục bằng `AgentSession.from_dict()`.
Chạy lại để tiếp tục phiên đã lưu. Ví dụ .NET tương ứng tạo một phiên bằng
`CreateSessionAsync()`, tuần tự hóa bằng `SerializeSessionAsync()` và khôi phục bằng
`DeserializeSessionAsync()`.

Các ví dụ lưu trạng thái trong thư mục `.state` được bỏ qua của bài học. Đây là
tiện ích phục vụ giảng dạy, **không phải thiết kế lưu trữ cho nhiều người dùng**. Hãy bảo vệ và mã hóa
kho lưu trữ dùng trong môi trường thực tế, đặt giới hạn lưu giữ và kiểm tra/quyền sở hữu đối tượng thuê của người dùng trước khi
tiếp tục hội thoại. Một phiên cục bộ có thể tham chiếu lịch sử phía máy chủ; lưu
tham chiếu đó không phải là bản sao lưu độc lập dữ liệu của dịch vụ.
Xem [hướng dẫn lưu trữ phiên](https://learn.microsoft.com/agent-framework/concepts/agents/conversations/session?WT.mc_id=academic-105485-koreyst).

### MCP và công cụ được lưu trữ

Ví dụ [công cụ tùy chọn](../../../17-ai-agents/python/hosted_tools.py?WT.mc_id=academic-105485-koreyst) minh họa hai lựa chọn riêng biệt:

```bash
python python/hosted_tools.py code
python python/hosted_tools.py mcp
```

**Trình thông dịch mã** thực thi Python trong môi trường do dịch vụ quản lý, không phải trên
máy tính xách tay của bạn. Công cụ có thể tính toán thống kê hoặc tạo biểu đồ và có phí công cụ riêng.
Ví dụ sử dụng `FoundryChatClient.get_code_interpreter_tool()`.

**Model Context Protocol (MCP)** cung cấp công cụ thông qua một giao diện tiêu chuẩn.
`FoundryChatClient.get_mcp_tool()` chỉ thị Foundry gọi một máy chủ MCP từ xa.
Ví dụ chỉ cho phép `microsoft_docs_search` trên máy chủ Microsoft Learn công khai
và cho phép rõ ràng việc tự động thực thi thao tác tìm kiếm chỉ đọc đó. Ví dụ không
cấp quyền truy cập vào công cụ tùy ý hoặc dữ liệu riêng tư. Máy chủ MCP từ xa vẫn cần
một bên vận hành: việc thực thi công cụ *được lưu trữ* không có nghĩa là Foundry lưu trữ mọi máy chủ MCP
của bên thứ ba.

Với công cụ có tác dụng phụ, hãy yêu cầu phê duyệt và triển khai quy trình phê duyệt khứ hồi
trước khi thực thi. Không bao giờ bật phê duyệt tự động toàn diện cho máy chủ MCP không đáng tin cậy.
Xem [công cụ MCP được lưu trữ](https://learn.microsoft.com/agent-framework/agents/tools/hosted-mcp-tools?WT.mc_id=academic-105485-koreyst).

### Quy trình nhiều tác tử

Các trình dựng điều phối Python hiện tại là `SequentialBuilder`, `ConcurrentBuilder`,
`HandoffBuilder` và `GroupChatBuilder` trong `agent_framework.orchestrations`.
Xử lý tuần tự chuyển ngữ cảnh dọc theo quy trình; xử lý đồng thời phân tán công việc;
chuyển giao trao quyền điều khiển; trò chuyện nhóm điều phối một cuộc thảo luận chung.
Xem [hướng dẫn quy trình tuần tự](https://learn.microsoft.com/agent-framework/workflows/orchestrations/sequential?WT.mc_id=academic-105485-koreyst)
trước khi thêm các mẫu phức tạp hơn.

Toàn bộ [ví dụ về cuộc họp kinh doanh](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) sử dụng quy trình
tuần tự: trưởng nhóm giảng dạy, trưởng nhóm kỹ thuật, rồi đến chủ tọa. Mỗi người tham gia đều thấy
phần thảo luận trước đó, và chủ tọa tóm tắt những câu hỏi chưa được giải quyết thay vì
giả vờ rằng một quyết định kinh doanh đã được thông qua.

```bash
python python/meeting.py "A revision tutor for adult learners"
```

### Khả năng quan sát OpenTelemetry

tác tử Python và quy trình gọi `configure_otel_providers()`. Để kiểm tra dấu vết
trên máy cục bộ, hãy đặt `ENABLE_CONSOLE_EXPORTERS=true` trong bài học `.env`. Đối với bộ thu thập,
hãy cấu hình `OTEL_EXPORTER_OTLP_ENDPOINT` và xác thực phù hợp cho trình xuất dữ liệu.
Tắt tính năng thu thập nội dung nhạy cảm: lời nhắc, dữ liệu người học và kết quả công cụ
có thể chứa thông tin cá nhân.

Việc kết nối Application Insights với một dự án Foundry không **tự động** đo đạc ứng dụng
cục bộ của bạn. Hãy cấu hình trình xuất dữ liệu của ứng dụng để gửi
dấu vết, và sử dụng tính năng truy vết của Foundry/để đánh giá nhằm kiểm tra lựa chọn công cụ, lỗi, độ trễ,
chi phí và chất lượng câu trả lời. Hãy làm theo hướng dẫn [về khả năng quan sát cho Python và .NET](https://learn.microsoft.com/agent-framework/agents/observability?WT.mc_id=academic-105485-koreyst).

## Dịch vụ tác tử Foundry

[Dịch vụ tác tử Foundry](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
là nền tảng được quản lý để xây dựng, triển khai và vận hành tác tử. Một tác tử **dựa trên lời nhắc
lưu trữ định nghĩa có phiên bản** trong Foundry. (mô hình, hướng dẫn và công cụ) tại Foundry.
Một **tác tử được lưu trữ** đóng gói mã của riêng bạn để chạy trên cơ sở hạ tầng do Foundry quản lý.
Một **tác tử tạm thời**, chẳng hạn như ví dụ về Agent Framework của chúng ta, giữ định nghĩa
trong ứng dụng của bạn, đồng thời gọi API Responses của dự án Foundry.

Hãy chọn tác tử lời nhắc được quản lý khi mô hình, hướng dẫn và công cụ được quản lý là
đủ dùng. Hãy chọn quy trình Agent Framework của riêng bạn khi cần logic ứng dụng tùy chỉnh,
công cụ cục bộ hoặc quyền kiểm soát việc lưu trữ. Các hướng này có thể dùng chung mô hình và
công cụ phía dịch vụ; chúng không phải là các SDK cạnh tranh với nhau.

### Tạo tác tử trong dự án

Trong cổng thông tin Foundry, hãy mở dự án và trang **Agents** của dự án, tạo một tác tử lời nhắc,
chọn bản triển khai, thêm hướng dẫn rồi thử trong sân chơi.
Chỉ thêm những công cụ và kết nối mà tác tử cần. Nhãn trong cổng thông tin có thể thay đổi;
[hướng dẫn bắt đầu nhanh về tác tử lời nhắc](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent?WT.mc_id=academic-105485-koreyst)
có các bước mới nhất.

Cách thực hiện tương đương bằng SDK:

```bash
python python/managed_agent.py
```

Ví dụ [hoàn chỉnh](../../../17-ai-agents/python/managed_agent.py?WT.mc_id=academic-105485-koreyst) sử dụng `AIProjectClient`,
`PromptAgentDefinition` và `project.agents.create_version()`. Ví dụ này tạo một
tác tử giảng dạy có tên duy nhất, định tuyến rõ ràng điểm cuối Responses của tác tử đến phiên bản mới,
thực hiện hai lượt rồi xóa cuộc hội thoại, các phản hồi và tác tử tạm thời sau đó.
Ví dụ không triển khai công cụ hàm cục bộ của bạn:
mã cục bộ phải nằm trong bên gọi hoặc được lưu trữ riêng.

### Tin nhắn và vòng đời thực thi

Đối với **tác tử mới,**, hãy tạo phiên bản tác tử, tạo một **cuộc hội thoại**, và gửi
đầu vào bằng **Responses**. Cuộc hội thoại lưu trữ tin nhắn và các mục khác, bao gồm
lượt gọi công cụ/và kết quả; phản hồi biểu thị một lần thực thi và đầu ra của lần đó. Dùng lại
ID cuộc hội thoại cho lượt tiếp theo. Phản hồi cần một công cụ cục bộ hoặc sự phê duyệt sẽ chưa
hoàn tất cho đến khi bên gọi cung cấp kết quả hoặc sự phê duyệt được yêu cầu.

Bạn vẫn có thể gặp **các luồng, tin nhắn và lần chạy** trong *Foundry (cổ điển)*:
hãy tạo một luồng, thêm tin nhắn của người dùng, tạo một lần chạy, xử lý các hành động bắt buộc và
kiểm tra trạng thái hoàn tất/hoặc thất bại trước khi đọc các tin nhắn của trợ lý. Đừng trộn lẫn những đối tượng SDK
hoặc lệnh vòng đời đó với các ví dụ hiện tại về/cuộc hội thoại và Responses.
Phát triển mới tại đây sử dụng
[hướng dẫn bắt đầu nhanh cho API Responses của dự án](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api?WT.mc_id=academic-105485-koreyst).

### Công cụ tích hợp sẵn và kết nối

Các cách sử dụng công cụ dưới đây hiện được cung cấp rộng rãi (GA), trừ những trường hợp được ghi rõ
là bản xem trước. Hãy kiểm tra yêu cầu về
mô hình của công cụ/và khu vực cũng như quyền kết nối; việc dịch vụ được cung cấp rộng rãi
không có nghĩa là mọi tính năng liên quan đều đã được cung cấp rộng rãi.

| Công cụ | Mục đích và giới hạn khả dụng |
| --- | --- |
| [Tìm kiếm tệp](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/file-search?WT.mc_id=academic-105485-koreyst) | Truy xuất dữ liệu từ các tệp đã tải lên/trong kho vector; quản lý quyền tải lên và chi phí lưu trữ. |
| [Trình thông dịch mã](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/code-interpreter?WT.mc_id=academic-105485-koreyst) | Thực thi Python trong môi trường được quản lý; có thể phát sinh thêm phí. |
| [Tìm kiếm bằng Bing để lấy thông tin làm căn cứ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools?WT.mc_id=academic-105485-koreyst) | Dựa câu trả lời trên thông tin web công khai và giữ lại trích dẫn. Bing Custom Search đang ở **(bản xem trước)** và không được sử dụng ở đây. |
| [Azure AI Search / Foundry IQ](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/ai-search?WT.mc_id=academic-105485-koreyst) | Truy xuất dữ liệu từ chỉ mục tìm kiếm đã kết nối; bạn vẫn chịu trách nhiệm về tài nguyên tìm kiếm và quyền truy cập dữ liệu. |
| [OpenAPI](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/openapi?WT.mc_id=academic-105485-koreyst) | Cung cấp các thao tác từ đặc tả OpenAPI được hỗ trợ; cấu hình xác thực và giới hạn các thao tác. |
| [MCP](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/model-context-protocol?WT.mc_id=academic-105485-koreyst) | Kết nối với máy chủ công cụ từ xa bằng danh sách cho phép rõ ràng và chính sách phê duyệt. |
| [Azure Functions](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/azure-functions?WT.mc_id=academic-105485-koreyst) | Kết nối logic nghiệp vụ được lưu trữ của bạn thông qua công cụ dựa trên hàng đợi được tài liệu hướng dẫn hoặc máy chủ MCP; hãy triển khai và bảo mật hàm riêng. |

[Loại công cụ A2A `a2a`](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent?WT.mc_id=academic-105485-koreyst)
hỗ trợ giao thức 1.0 và được cung cấp rộng rãi. Tích hợp `a2a_preview` cũ hơn vẫn đang ở
**(bản xem trước)**. Việc kết nối một tác tử khác sẽ giao việc qua một điểm cuối; điều đó
không mang lại ngữ nghĩa thực thi như trong quy trình tuần tự chạy trong cùng một tiến trình.
Hãy thực hiện bài tập đa tác tử của bài học này bằng Agent Framework thay vì sao chép
các ví dụ về tác tử được kết nối kiểu cổ điển vào SDK mới.

### Danh tính, an toàn và đánh giá

Sử dụng Entra ID, vai trò có phạm vi giới hạn và danh tính được quản lý cho các khối lượng công việc. Quyền
gọi một tác tử của bên gọi không tự động cho phép truy cập vào dữ liệu ở các dịch vụ phía sau.
Hãy chủ động cấu hình danh tính kết nối công cụ và quyền truy cập dữ liệu.

Foundry cung cấp các biện pháp kiểm soát an toàn nội dung và khả năng truy vết/cùng các khả năng đánh giá.
Đánh giá mức độ hoàn thành nhiệm vụ, tính xác thực dựa trên nguồn, việc tiết lộ thông tin không phù hợp, lựa chọn công cụ và
khả năng khôi phục sau lỗi, chứ không chỉ đánh giá câu trả lời trôi chảy. Bộ lọc nội dung không thay thế cho việc
cấp quyền cho công cụ hoặc sự giám sát của con người.

Agent Framework tích hợp với dịch vụ này thông qua `FoundryChatClient` và các tích hợp tác tử
được quản lý của dịch vụ. Nếu cần một điểm cuối được quản lý cho quy trình của riêng mình,
hãy làm theo [hướng dẫn về tác tử được lưu trữ trên Foundry](https://learn.microsoft.com/agent-framework/hosting/foundry-hosted-agent?WT.mc_id=academic-105485-koreyst);
đừng cho rằng việc tạo định nghĩa tác tử lời nhắc sẽ tải mã Python hoặc .NET lên.

## Các khung làm việc khác mà bạn có thể gặp

**[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview)** cung cấp
đồ thị có trạng thái, thực thi bền vững và khả năng kiểm soát với sự tham gia của con người. Đây là
lựa chọn dựa trên đồ thị để tìm hiểu thay cho hướng dẫn cũ về trình thực thi LangChain trước đây của bài học.
Nó có thể gọi Foundry Models thông qua tích hợp mô hình phù hợp.

**[OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)** cung cấp tác tử,
công cụ và chuyển giao. SDK này có thể dùng các điểm cuối Foundry Models tương thích, nhưng bạn cần
kiểm tra khả năng hỗ trợ API của mô hình đã chọn và cấu hình riêng tính năng truy vết, thay vì
cho rằng mọi khả năng được lưu trữ trên OpenAI đều có trên một điểm cuối khác.

## AI có trách nhiệm: để con người nắm quyền kiểm soát

- **Phê duyệt có sự tham gia của con người**: yêu cầu phê duyệt rõ ràng trước khi gửi tin nhắn,
  thay đổi hồ sơ, chi tiền hoặc đưa ra lời khuyên. Thực thi việc phê duyệt trong mã,
  không chỉ trong lời nhắc hệ thống.
- **Quyền của công cụ**: ban đầu chỉ nên cho phép đọc; hãy lập danh sách cho phép các công cụ và thao tác, xác thực
  đối số và áp dụng nguyên tắc đặc quyền tối thiểu. Không để bí mật trong lời nhắc và đầu ra của công cụ.
- **Chèn lời nhắc**: tài liệu, trang web và kết quả MCP đều là dữ liệu không đáng tin cậy.
  Bỏ qua chỉ dẫn được nhúng nhằm tiết lộ bí mật, thay đổi chính sách hoặc gọi các
  công cụ không liên quan. Hãy kiểm tra những cuộc tấn công này và hạn chế tác động ngay cả khi mô hình bị đánh lừa.
- **Đánh giá**: hãy xây dựng một tập hợp nhỏ gồm các tác vụ thực tế và đối kháng, kiểm tra dấu vết,
  đo lường kết quả thành công và đặt giới hạn về thời gian,/lượt gọi công cụ và/chi phí. Đánh giá lại sau khi
  thay đổi phiên bản mô hình, lời nhắc, công cụ hoặc khung làm việc.

## Bài tập

Xây dựng một ứng dụng mô phỏng cuộc họp kinh doanh giữa các phòng ban của một
công ty khởi nghiệp trong lĩnh vực giáo dục. Bắt đầu với [meeting.py](../../../17-ai-agents/python/meeting.py?WT.mc_id=academic-105485-koreyst) và bản triển khai mô hình Foundry của bạn.

1. Đề xuất ý tưởng sản phẩm. Giao cho bộ phận giảng dạy, kỹ thuật và tài chính các ưu tiên khác nhau.
2. Dùng điều phối tuần tự của Agent Framework để mỗi bộ phận đặt những
   câu hỏi tiếp nối hữu ích. Yêu cầu chủ tọa giữ nguyên các ý kiến bất đồng và liệt kê câu hỏi chưa có lời giải.
3. Thêm một công cụ hàm có kiểu chỉ đọc, chẳng hạn công cụ tra cứu chính sách khóa học giả định.
   Lưu và tiếp tục một cuộc hội thoại, rồi kiểm tra dấu vết của cuộc hội thoại.
4. Đánh giá ít nhất ba đề xuất, trong đó có một đề xuất có ngân sách phi thực tế và yêu cầu
   liên quan đến dữ liệu nhạy cảm của người học. Các quyết định chỉ mang tính tư vấn: tác tử không thể
   phê duyệt chi tiêu hoặc liên hệ với người học.

**Mục tiêu nâng cao:** triển khai quy trình cuộc họp dưới dạng tác tử được lưu trữ trên Foundry bằng
hướng dẫn lưu trữ ở trên, hoặc tạo một tác tử lời nhắc được quản lý để tóm tắt cuộc họp.
Ghi rõ phần mã nào chạy trong ứng dụng của bạn và phần nào chạy trong Foundry. Xóa
các tác tử thử nghiệm, cuộc hội thoại đã lưu và tài nguyên tính phí không còn dùng đến khi hoàn tất.

## Điểm chính cần ghi nhớ

- Tác tử là mô hình kết hợp với trạng thái và công cụ, được giới hạn bởi quyền của ứng dụng.
- Bắt đầu với một tác tử Agent Framework và Entra ID; chỉ thêm quy trình khi cần.
- Foundry Models cung cấp các bản triển khai; Foundry Agent Service bổ sung khả năng tác tử được quản lý.
- Chủ động duy trì trạng thái, quan sát các lượt gọi công cụ và đánh giá cả chất lượng lẫn độ an toàn.
- Ưu tiên dùng các API/conversations và Responses hiện tại cho tác tử Foundry mới.

## Tiếp tục tìm hiểu

- [AI Agents dành cho người mới bắt đầu](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)
- [Tài liệu Microsoft Agent Framework](https://learn.microsoft.com/agent-framework/?WT.mc_id=academic-105485-koreyst)
- [Tài liệu Foundry Agent Service](https://learn.microsoft.com/azure/foundry/agents/overview?WT.mc_id=academic-105485-koreyst)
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