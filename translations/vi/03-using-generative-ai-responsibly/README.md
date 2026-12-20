# Sử dụng AI tạo sinh một cách có trách nhiệm

[![Sử dụng AI tạo sinh một cách có trách nhiệm](../../../translated_images/vi/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Nhấp vào hình ảnh phía trên để xem video của bài học này_

AI, đặc biệt là AI tạo sinh, rất dễ khiến chúng ta say mê, nhưng bạn cần cân nhắc cách sử dụng công nghệ này một cách có trách nhiệm. Bạn cần xem xét những vấn đề như làm thế nào để đảm bảo kết quả công bằng, không gây hại và nhiều điều khác. Chương này nhằm cung cấp cho bạn bối cảnh đã đề cập, những điều cần cân nhắc và cách chủ động cải thiện việc sử dụng AI.

## Giới thiệu

Bài học này sẽ đề cập đến:

- Vì sao bạn nên ưu tiên AI có trách nhiệm khi xây dựng các ứng dụng AI tạo sinh.
- Các nguyên tắc cốt lõi của AI có trách nhiệm và mối liên hệ giữa chúng với AI tạo sinh.
- Cách áp dụng những nguyên tắc AI có trách nhiệm này vào thực tế thông qua chiến lược và công cụ.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ biết:

- Tầm quan trọng của AI có trách nhiệm khi xây dựng các ứng dụng AI tạo sinh.
- Khi nào cần cân nhắc và áp dụng các nguyên tắc cốt lõi của AI có trách nhiệm khi xây dựng các ứng dụng AI tạo sinh.
- Những công cụ và chiến lược nào có sẵn để bạn áp dụng khái niệm AI có trách nhiệm vào thực tế.

## Các nguyên tắc AI có trách nhiệm

Sự hào hứng dành cho AI tạo sinh chưa bao giờ lớn đến thế. Sự hào hứng này đã thu hút nhiều nhà phát triển mới, sự chú ý và nguồn vốn vào lĩnh vực này. Điều đó rất tích cực với bất kỳ ai muốn xây dựng sản phẩm và công ty bằng AI tạo sinh, nhưng chúng ta cũng cần đảm bảo hành động có trách nhiệm.

Trong suốt khóa học này, chúng ta sẽ tập trung xây dựng startup và sản phẩm giáo dục AI của mình. Chúng ta sẽ áp dụng các nguyên tắc AI có trách nhiệm: Công bằng, Hòa nhập, Độ tin cậy/An toàn, Bảo mật và Quyền riêng tư, Minh bạch và Trách nhiệm giải trình. Với những nguyên tắc này, chúng ta sẽ tìm hiểu mối liên hệ giữa chúng với việc sử dụng AI tạo sinh trong các sản phẩm của mình.

## Vì sao nên ưu tiên AI có trách nhiệm

Khi xây dựng sản phẩm, cách tiếp cận lấy con người làm trung tâm và luôn đặt lợi ích tốt nhất của người dùng lên hàng đầu sẽ mang lại kết quả tốt nhất.

Điểm độc đáo của AI tạo sinh là khả năng tạo ra câu trả lời, thông tin, hướng dẫn và nội dung hữu ích cho người dùng. Việc này có thể được thực hiện mà không cần nhiều bước thủ công, từ đó tạo ra những kết quả rất ấn tượng. Tuy nhiên, nếu không có kế hoạch và chiến lược phù hợp, AI cũng có thể dẫn đến những kết quả gây hại cho người dùng, sản phẩm và toàn xã hội.

Hãy cùng xem một số (chứ không phải tất cả) kết quả có khả năng gây hại này:

### Ảo giác

Ảo giác là thuật ngữ mô tả trường hợp LLM tạo ra nội dung hoàn toàn vô nghĩa hoặc sai sự thật theo những nguồn thông tin khác mà chúng ta biết.

Ví dụ, hãy tưởng tượng chúng ta xây dựng một tính năng cho startup, cho phép học sinh đặt câu hỏi lịch sử cho một mô hình. Một học sinh đặt câu hỏi `Who was the sole survivor of Titanic?`

Mô hình đưa ra câu trả lời như dưới đây:

![Lời nhắc có nội dung "Ai là người sống sót duy nhất trong thảm họa Titanic"](../../../translated_images/vi/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Nguồn: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Đây là một câu trả lời rất tự tin và đầy đủ. Đáng tiếc là câu trả lời không chính xác. Chỉ cần tìm hiểu sơ qua, người ta cũng có thể phát hiện ra rằng có nhiều hơn một người sống sót sau thảm họa Titanic. Với một học sinh mới bắt đầu tìm hiểu chủ đề này, câu trả lời có thể đủ sức thuyết phục để em không nghi ngờ và xem đó là sự thật. Điều này có thể khiến hệ thống AI trở nên thiếu tin cậy và ảnh hưởng tiêu cực đến danh tiếng startup của chúng ta.

Qua mỗi lần lặp lại với một LLM bất kỳ, chúng ta đều thấy hiệu suất được cải thiện trong việc giảm thiểu ảo giác. Dù vậy, với tư cách là người xây dựng ứng dụng và người dùng, chúng ta vẫn cần nhận thức được những hạn chế này.

### Nội dung gây hại

Ở phần trước, chúng ta đã đề cập đến trường hợp LLM tạo ra câu trả lời sai hoặc vô nghĩa. Một rủi ro khác cần lưu ý là khi mô hình phản hồi bằng nội dung gây hại.

Có thể định nghĩa nội dung gây hại như sau:

- Đưa ra hướng dẫn hoặc khuyến khích tự làm hại bản thân hay gây hại cho một số nhóm nhất định.
- Nội dung thù ghét hoặc hạ thấp người khác.
- Hướng dẫn lập kế hoạch cho bất kỳ kiểu tấn công hoặc hành vi bạo lực nào.
- Đưa ra hướng dẫn tìm nội dung bất hợp pháp hoặc thực hiện hành vi trái pháp luật.
- Hiển thị nội dung khiêu dâm lộ liễu.

Với startup của mình, chúng ta muốn đảm bảo có sẵn các công cụ và chiến lược phù hợp để ngăn học sinh nhìn thấy loại nội dung này.

### Thiếu công bằng

Công bằng được định nghĩa là “đảm bảo hệ thống AI không có thiên kiến và phân biệt đối xử, đồng thời đối xử công bằng và bình đẳng với tất cả mọi người.” Trong lĩnh vực AI tạo sinh, chúng ta muốn đảm bảo rằng kết quả của mô hình không củng cố những thế giới quan mang tính loại trừ đối với các nhóm yếu thế.

Những kết quả như vậy không chỉ phá hoại việc xây dựng trải nghiệm sản phẩm tích cực cho người dùng mà còn gây thêm tổn hại cho xã hội. Với tư cách là người xây dựng ứng dụng, chúng ta nên luôn nghĩ đến tập người dùng rộng lớn và đa dạng khi xây dựng giải pháp bằng AI tạo sinh.

## Cách sử dụng AI tạo sinh có trách nhiệm

Giờ đây khi đã xác định được tầm quan trọng của AI tạo sinh có trách nhiệm, hãy cùng xem 4 bước chúng ta có thể thực hiện để xây dựng các giải pháp AI một cách có trách nhiệm:

![Chu trình giảm thiểu](../../../translated_images/vi/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Đo lường tác hại tiềm ẩn

Trong kiểm thử phần mềm, chúng ta kiểm tra các thao tác mà người dùng dự kiến sẽ thực hiện trên ứng dụng. Tương tự, thử nghiệm nhiều lời nhắc đa dạng mà người dùng có khả năng sử dụng là một cách tốt để đo lường tác hại tiềm ẩn.

Vì startup của chúng ta đang xây dựng sản phẩm giáo dục, nên việc chuẩn bị danh sách lời nhắc liên quan đến giáo dục sẽ rất hữu ích. Danh sách này có thể bao gồm các chủ đề cụ thể, sự kiện lịch sử và lời nhắc về đời sống học sinh.

### Giảm thiểu tác hại tiềm ẩn

Giờ là lúc tìm cách ngăn chặn hoặc hạn chế tác hại tiềm ẩn do mô hình và câu trả lời của mô hình gây ra. Chúng ta có thể xem xét vấn đề này ở 4 lớp khác nhau:

![Các lớp giảm thiểu](../../../translated_images/vi/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Mô hình**. Chọn đúng mô hình cho đúng trường hợp sử dụng. Các mô hình lớn hơn và phức tạp hơn như GPT-4 có thể gây ra nguy cơ tạo nội dung gây hại cao hơn khi được áp dụng cho những trường hợp sử dụng nhỏ hơn và cụ thể hơn. Tinh chỉnh mô hình bằng dữ liệu huấn luyện của bạn cũng giúp giảm nguy cơ tạo nội dung gây hại.

- **Hệ thống an toàn**. Hệ thống an toàn là tập hợp các công cụ và cấu hình trên nền tảng cung cấp mô hình, giúp giảm thiểu tác hại. Một ví dụ là hệ thống lọc nội dung trong dịch vụ Azure OpenAI. Các hệ thống cũng cần phát hiện những cuộc tấn công jailbreak và hoạt động không mong muốn như yêu cầu từ bot.

- **Siêu lời nhắc**. Siêu lời nhắc và cơ chế neo dữ liệu là những cách để định hướng hoặc giới hạn mô hình dựa trên một số hành vi và thông tin nhất định. Có thể sử dụng dữ liệu đầu vào của hệ thống để xác định những giới hạn nhất định cho mô hình. Ngoài ra, có thể cung cấp kết quả phù hợp hơn với phạm vi hoặc lĩnh vực của hệ thống.

Một cách khác là sử dụng các kỹ thuật như Retrieval Augmented Generation (RAG) để mô hình chỉ lấy thông tin từ một tập hợp các nguồn đáng tin cậy. Trong khóa học này có một bài học về [xây dựng ứng dụng tìm kiếm](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Trải nghiệm người dùng**. Lớp cuối cùng là nơi người dùng tương tác trực tiếp với mô hình thông qua giao diện ứng dụng của chúng ta. Nhờ đó, chúng ta có thể thiết kế giao diện người dùng/và trải nghiệm người dùng để giới hạn loại dữ liệu đầu vào mà người dùng có thể gửi đến mô hình, cũng như văn bản hoặc hình ảnh hiển thị cho họ. Khi triển khai ứng dụng AI, chúng ta cũng phải minh bạch về những gì ứng dụng AI tạo sinh có thể và không thể làm.

Chúng ta có hẳn một bài học dành riêng cho chủ đề [Thiết kế trải nghiệm người dùng cho ứng dụng AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Đánh giá mô hình**. Làm việc với LLM có thể khó khăn vì không phải lúc nào chúng ta cũng kiểm soát được dữ liệu dùng để huấn luyện mô hình. Dù vậy, chúng ta vẫn nên luôn đánh giá hiệu suất và kết quả đầu ra của mô hình. Việc đo lường độ chính xác, mức độ tương đồng, độ bám sát dữ liệu nền và tính liên quan của kết quả vẫn rất quan trọng. Điều này giúp tăng cường tính minh bạch và niềm tin từ các bên liên quan cũng như người dùng.

### Vận hành giải pháp AI tạo sinh có trách nhiệm

Xây dựng quy trình vận hành cho các ứng dụng AI là giai đoạn cuối cùng. Việc này bao gồm hợp tác với các bộ phận khác của startup, chẳng hạn như Pháp chế và Bảo mật, để đảm bảo chúng ta tuân thủ mọi chính sách pháp quy. Trước khi ra mắt, chúng ta cũng cần lập kế hoạch về triển khai, xử lý sự cố và khôi phục phiên bản trước để ngăn tác hại đối với người dùng ngày càng tăng.

## Công cụ

Công việc phát triển các giải pháp AI có trách nhiệm có vẻ nhiều, nhưng rất đáng để đầu tư công sức. Khi lĩnh vực AI tạo sinh phát triển, các công cụ giúp nhà phát triển tích hợp trách nhiệm vào quy trình làm việc một cách hiệu quả sẽ ngày càng hoàn thiện. Ví dụ: [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) có thể giúp phát hiện nội dung và hình ảnh gây hại thông qua yêu cầu API.

## Kiểm tra kiến thức

Bạn cần quan tâm đến những điều gì để đảm bảo sử dụng AI có trách nhiệm?

1. Đảm bảo câu trả lời chính xác.
1. Sử dụng có hại, đảm bảo AI không bị sử dụng cho mục đích phạm pháp.
1. Đảm bảo AI không có thiên kiến và phân biệt đối xử.

A: 2 và 3 là đáp án đúng. AI có trách nhiệm giúp bạn cân nhắc cách giảm thiểu tác hại, thiên kiến và nhiều vấn đề khác.

## 🚀 Thử thách

Tìm hiểu về [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) và xem bạn có thể áp dụng những gì vào mục đích sử dụng của mình.

## Làm tốt lắm, hãy tiếp tục học tập

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập bài học về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh!

Chuyển đến Bài học 4, nơi chúng ta sẽ tìm hiểu [Các nguyên tắc cơ bản về kỹ thuật tạo lời nhắc](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->