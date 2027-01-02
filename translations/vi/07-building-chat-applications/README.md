# Xây dựng ứng dụng trò chuyện hỗ trợ bởi AI tạo sinh

[![Xây dựng ứng dụng trò chuyện hỗ trợ bởi AI tạo sinh](../../../translated_images/vi/07-lesson-banner.a279b937f2843833.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/R9V0ZY1BEQo?si=IHuU-fS9YWT8s4sA)

> _(Nhấp vào hình phía trên để xem video bài học này)_

Giờ đây, khi đã thấy cách xây dựng các ứng dụng tạo văn bản, hãy cùng tìm hiểu các ứng dụng trò chuyện.

Các ứng dụng trò chuyện đã trở thành một phần trong cuộc sống hằng ngày, không chỉ đơn thuần là phương tiện trò chuyện thông thường. Chúng là thành phần thiết yếu của dịch vụ khách hàng, hỗ trợ kỹ thuật và cả các hệ thống tư vấn phức tạp. Có lẽ không lâu trước đây bạn đã từng nhận được sự trợ giúp từ một ứng dụng trò chuyện. Khi tích hợp các công nghệ tiên tiến hơn như AI tạo sinh vào những nền tảng này, độ phức tạp cũng như các thách thức sẽ tăng lên.

Có một số câu hỏi cần được giải đáp:

- **Xây dựng ứng dụng**. Làm thế nào để xây dựng hiệu quả và tích hợp liền mạch các ứng dụng hỗ trợ bởi AI này cho những trường hợp sử dụng cụ thể?
- **Giám sát**. Sau khi triển khai, làm thế nào để giám sát và đảm bảo các ứng dụng hoạt động với chất lượng cao nhất, cả về chức năng lẫn việc tuân thủ [sáu nguyên tắc AI có trách nhiệm](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst)?

Khi bước sâu hơn vào kỷ nguyên được định hình bởi tự động hóa và tương tác liền mạch giữa con người với máy móc, việc hiểu cách AI tạo sinh thay đổi phạm vi, chiều sâu và khả năng thích ứng của các ứng dụng trò chuyện trở nên thiết yếu. Bài học này sẽ tìm hiểu các khía cạnh kiến trúc hỗ trợ những hệ thống phức tạp đó, đi sâu vào các phương pháp tinh chỉnh chúng cho những tác vụ chuyên biệt theo lĩnh vực, đồng thời đánh giá các chỉ số và yếu tố cần cân nhắc để đảm bảo triển khai AI có trách nhiệm.

## Giới thiệu

Bài học này bao gồm:

- Các kỹ thuật xây dựng và tích hợp ứng dụng trò chuyện hiệu quả.
- Cách áp dụng tùy chỉnh và tinh chỉnh cho ứng dụng.
- Các chiến lược và yếu tố cần cân nhắc để giám sát hiệu quả ứng dụng trò chuyện.

## Mục tiêu học tập

Khi hoàn thành bài học này, bạn sẽ có thể:

- Mô tả các yếu tố cần cân nhắc khi xây dựng và tích hợp ứng dụng trò chuyện vào các hệ thống hiện có.
- Tùy chỉnh ứng dụng trò chuyện cho các trường hợp sử dụng cụ thể.
- Xác định các chỉ số chính và yếu tố cần cân nhắc để giám sát và duy trì hiệu quả chất lượng của ứng dụng trò chuyện hỗ trợ bởi AI.
- Đảm bảo ứng dụng trò chuyện sử dụng AI một cách có trách nhiệm.

## Tích hợp AI tạo sinh vào ứng dụng trò chuyện

Nâng cấp ứng dụng trò chuyện bằng AI tạo sinh không chỉ nhằm giúp chúng thông minh hơn; mục tiêu còn là tối ưu hóa kiến trúc, hiệu năng và giao diện người dùng để mang lại trải nghiệm chất lượng. Việc này bao gồm tìm hiểu nền tảng kiến trúc, tích hợp API và các yếu tố về giao diện người dùng. Phần này nhằm cung cấp cho bạn lộ trình toàn diện để khám phá những lĩnh vực phức tạp đó, dù bạn đang tích hợp ứng dụng vào các hệ thống hiện có hay xây dựng chúng thành nền tảng độc lập.

Khi kết thúc phần này, bạn sẽ có đủ chuyên môn cần thiết để xây dựng và tích hợp ứng dụng trò chuyện một cách hiệu quả.

### Chatbot hay ứng dụng trò chuyện?

Trước khi bắt tay xây dựng ứng dụng trò chuyện, hãy so sánh “chatbot” với “ứng dụng trò chuyện hỗ trợ bởi AI”, vốn có vai trò và chức năng riêng biệt. Mục đích chính của chatbot là tự động hóa các tác vụ hội thoại cụ thể, chẳng hạn như trả lời câu hỏi thường gặp hoặc theo dõi bưu kiện. Chatbot thường hoạt động theo logic dựa trên quy tắc hoặc các thuật toán AI phức tạp. Ngược lại, ứng dụng trò chuyện hỗ trợ bởi AI là một môi trường rộng hơn nhiều, được thiết kế để hỗ trợ nhiều hình thức giao tiếp số, chẳng hạn như trò chuyện bằng văn bản, giọng nói và video giữa người dùng. Đặc điểm nổi bật của ứng dụng này là tích hợp mô hình AI tạo sinh có khả năng mô phỏng các cuộc hội thoại tinh tế như con người, tạo câu trả lời dựa trên nhiều loại đầu vào và tín hiệu ngữ cảnh. Ứng dụng trò chuyện hỗ trợ bởi AI tạo sinh có thể tham gia thảo luận ở nhiều chủ đề mở, thích ứng với bối cảnh hội thoại thay đổi và thậm chí tạo ra nội dung đối thoại sáng tạo hoặc phức tạp.

Bảng dưới đây nêu những điểm khác biệt và tương đồng chính, giúp chúng ta hiểu vai trò riêng của từng loại trong giao tiếp số.

| Chatbot                               | Ứng dụng trò chuyện hỗ trợ bởi AI tạo sinh |
| ------------------------------------- | -------------------------------------- |
| Tập trung vào tác vụ và dựa trên quy tắc           | Nhận biết ngữ cảnh                          |
| Thường được tích hợp vào các hệ thống lớn hơn  | Có thể lưu trữ một hoặc nhiều chatbot      |
| Giới hạn trong các chức năng đã lập trình       | Tích hợp các mô hình AI tạo sinh      |
| Tương tác chuyên biệt và có cấu trúc | Có khả năng thảo luận về nhiều chủ đề mở     |

### Tận dụng các chức năng có sẵn thông qua SDK và API

Khi xây dựng ứng dụng trò chuyện, bước đầu tiên hữu ích là đánh giá những gì đã có. Sử dụng SDK và API để xây dựng ứng dụng trò chuyện là một chiến lược mang lại nhiều lợi ích. Bằng cách tích hợp các SDK và API được tài liệu hóa đầy đủ, bạn đang tạo nền tảng chiến lược cho thành công lâu dài của ứng dụng, đồng thời giải quyết các vấn đề về khả năng mở rộng và bảo trì.

- **Đẩy nhanh quá trình phát triển và giảm chi phí vận hành**: Dựa vào các chức năng có sẵn thay vì tốn kém công sức tự xây dựng cho phép bạn tập trung vào những khía cạnh khác của ứng dụng mà bạn cho là quan trọng hơn, chẳng hạn như logic nghiệp vụ.
- **Hiệu năng tốt hơn**: Khi tự xây dựng chức năng từ đầu, sớm muộn gì bạn cũng sẽ tự hỏi: “Khả năng mở rộng của nó ra sao? Ứng dụng này có thể xử lý lượng người dùng tăng đột biến không?” Các SDK và API được bảo trì tốt thường có sẵn giải pháp cho những vấn đề này.
- **Dễ bảo trì hơn**: Việc quản lý các bản cập nhật và cải tiến trở nên dễ dàng hơn, vì hầu hết API và SDK chỉ cần cập nhật thư viện khi có phiên bản mới.
- **Tiếp cận công nghệ tiên tiến**: Tận dụng các mô hình đã được tinh chỉnh và huấn luyện trên những tập dữ liệu lớn giúp ứng dụng của bạn có được khả năng xử lý ngôn ngữ tự nhiên.

Để sử dụng chức năng của SDK hoặc API, thông thường bạn cần được cấp quyền truy cập vào các dịch vụ được cung cấp, thường thông qua một khóa riêng hoặc mã thông báo xác thực. Chúng ta sẽ dùng OpenAI Python Library để tìm hiểu cách thức này. Bạn cũng có thể tự thực hành trong [notebook dành cho OpenAI](./python/oai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) hoặc [notebook dành cho Azure OpenAI Services](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreys) trong bài học này.

```python
import os
from openai import OpenAI

API_KEY = os.getenv("OPENAI_API_KEY","")

client = OpenAI(
    api_key=API_KEY
    )

response = client.responses.create(model="gpt-6-luna", input="Suggest two titles for an instructional lesson on chat applications for generative AI.", store=False)
print(response.output_text)
```

Ví dụ trên sử dụng mô hình GPT-5 mini cùng Responses API để hoàn thành lời nhắc, nhưng hãy lưu ý rằng khóa API được thiết lập trước khi thực hiện. Nếu không thiết lập khóa, bạn sẽ nhận được lỗi.

## Trải nghiệm người dùng (UX)

Các nguyên tắc UX nói chung cũng áp dụng cho ứng dụng trò chuyện, nhưng dưới đây là một số yếu tố cần chú ý hơn do có sự tham gia của các thành phần học máy.

- **Cơ chế xử lý sự mơ hồ**: Các mô hình AI tạo sinh đôi khi tạo ra câu trả lời mơ hồ. Một tính năng cho phép người dùng yêu cầu giải thích rõ hơn có thể hữu ích khi họ gặp phải vấn đề này.
- **Duy trì ngữ cảnh**: Các mô hình AI tạo sinh tiên tiến có khả năng ghi nhớ ngữ cảnh trong một cuộc hội thoại, đây có thể là yếu tố thiết yếu đối với trải nghiệm người dùng. Cho phép người dùng kiểm soát và quản lý ngữ cảnh sẽ cải thiện trải nghiệm, nhưng cũng tạo ra nguy cơ lưu giữ thông tin nhạy cảm của người dùng. Các yếu tố như thời gian lưu trữ thông tin, chẳng hạn như việc đưa ra chính sách lưu giữ, có thể giúp cân bằng nhu cầu duy trì ngữ cảnh với quyền riêng tư.
- **Cá nhân hóa**: Nhờ khả năng học hỏi và thích ứng, các mô hình AI mang đến trải nghiệm riêng cho từng người dùng. Cá nhân hóa trải nghiệm người dùng thông qua các tính năng như hồ sơ người dùng không chỉ giúp họ cảm thấy được thấu hiểu mà còn hỗ trợ họ tìm câu trả lời cụ thể, từ đó tạo ra tương tác hiệu quả và hài lòng hơn.

Một ví dụ về cá nhân hóa là phần cài đặt “Hướng dẫn tùy chỉnh” trong ChatGPT của OpenAI. Tính năng này cho phép bạn cung cấp thông tin về bản thân, có thể là ngữ cảnh quan trọng cho các lời nhắc. Dưới đây là ví dụ về hướng dẫn tùy chỉnh.

![Cài đặt Hướng dẫn tùy chỉnh trong ChatGPT](../../../translated_images/vi/custom-instructions.b96f59aa69356fcf.webp?WT.mc_id=academic-105485-koreyst)

“Hồ sơ” này nhắc ChatGPT tạo giáo án về danh sách liên kết. Hãy chú ý cách ChatGPT tính đến việc người dùng có thể muốn một giáo án chuyên sâu hơn dựa trên kinh nghiệm của cô ấy.

![Lời nhắc trong ChatGPT yêu cầu soạn giáo án về danh sách liên kết](../../../translated_images/vi/lesson-plan-prompt.cc47c488cf1343df.webp?WT.mc_id=academic-105485-koreyst)

### Khung thông điệp hệ thống của Microsoft dành cho mô hình ngôn ngữ lớn

[Microsoft đã đưa ra hướng dẫn](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/system-message#define-the-models-output-format?WT.mc_id=academic-105485-koreyst) về cách viết thông điệp hệ thống hiệu quả khi tạo phản hồi từ LLM, được chia thành 4 lĩnh vực:

1. Xác định đối tượng sử dụng mô hình, cũng như khả năng và giới hạn của mô hình.
2. Xác định định dạng đầu ra của mô hình.
3. Đưa ra ví dụ cụ thể thể hiện hành vi mong muốn của mô hình.
4. Đưa ra các nguyên tắc bảo vệ bổ sung cho hành vi.

### Khả năng tiếp cận

Dù người dùng có khiếm khuyết về thị giác, thính giác, vận động hay nhận thức, một ứng dụng trò chuyện được thiết kế tốt vẫn phải dễ sử dụng với tất cả mọi người. Danh sách sau đây nêu các tính năng cụ thể nhằm cải thiện khả năng tiếp cận cho người dùng có những dạng khiếm khuyết khác nhau.

- **Tính năng hỗ trợ người khiếm thị**: Chủ đề có độ tương phản cao và văn bản có thể thay đổi kích thước, tương thích với trình đọc màn hình.
- **Tính năng hỗ trợ người khiếm thính**: Chức năng chuyển văn bản thành giọng nói và chuyển giọng nói thành văn bản, tín hiệu trực quan cho thông báo âm thanh.
- **Tính năng hỗ trợ người gặp khó khăn về vận động**: Hỗ trợ điều hướng bằng bàn phím, lệnh thoại.
- **Tính năng hỗ trợ người gặp khó khăn về nhận thức**: Các tùy chọn ngôn ngữ đơn giản hóa.

## Tùy chỉnh và tinh chỉnh mô hình ngôn ngữ cho lĩnh vực cụ thể

Hãy hình dung một ứng dụng trò chuyện hiểu biệt ngữ của công ty bạn và dự đoán những câu hỏi cụ thể mà người dùng thường đặt ra. Có một vài phương pháp đáng chú ý:

- **Tận dụng mô hình DSL**. DSL là viết tắt của ngôn ngữ chuyên biệt theo lĩnh vực. Bạn có thể tận dụng một mô hình DSL được huấn luyện trong một lĩnh vực cụ thể để hiểu các khái niệm và tình huống trong lĩnh vực đó.
- **Áp dụng tinh chỉnh**. Tinh chỉnh là quá trình tiếp tục huấn luyện mô hình bằng dữ liệu cụ thể.

## Tùy chỉnh: Sử dụng DSL

Tận dụng mô hình ngôn ngữ chuyên biệt theo lĩnh vực (Mô hình DSL) có thể tăng mức độ tương tác của người dùng bằng cách cung cấp các tương tác chuyên biệt, phù hợp với ngữ cảnh. Đây là mô hình được huấn luyện hoặc tinh chỉnh để hiểu và tạo văn bản liên quan đến một lĩnh vực, ngành nghề hoặc chủ đề cụ thể. Có nhiều lựa chọn sử dụng mô hình DSL, từ tự huấn luyện mô hình từ đầu đến sử dụng mô hình có sẵn thông qua SDK và API. Một lựa chọn khác là tinh chỉnh, tức sử dụng mô hình đã được huấn luyện trước và điều chỉnh mô hình đó cho một lĩnh vực cụ thể.

## Tùy chỉnh: Áp dụng tinh chỉnh

Tinh chỉnh thường được cân nhắc khi mô hình đã huấn luyện trước không đáp ứng tốt trong một lĩnh vực chuyên biệt hoặc cho một tác vụ cụ thể.

Ví dụ, các câu hỏi y khoa rất phức tạp và đòi hỏi nhiều ngữ cảnh. Khi chẩn đoán bệnh nhân, chuyên gia y tế dựa trên nhiều yếu tố như lối sống hoặc các bệnh nền, thậm chí có thể tham khảo các tạp chí y khoa gần đây để xác thực chẩn đoán. Trong những tình huống tinh tế như vậy, ứng dụng trò chuyện AI đa dụng không thể là nguồn thông tin đáng tin cậy.

### Tình huống: ứng dụng y tế

Hãy xem xét một ứng dụng trò chuyện được thiết kế để hỗ trợ chuyên gia y tế bằng cách cung cấp thông tin tra cứu nhanh về hướng dẫn điều trị, tương tác thuốc hoặc kết quả nghiên cứu mới nhất.

Mô hình đa dụng có thể phù hợp để trả lời các câu hỏi y tế cơ bản hoặc đưa ra lời khuyên chung, nhưng có thể gặp khó khăn với những trường hợp sau:

- **Các trường hợp rất cụ thể hoặc phức tạp**. Ví dụ, một bác sĩ thần kinh có thể hỏi ứng dụng: “Những phương pháp tốt nhất hiện nay để kiểm soát bệnh động kinh kháng thuốc ở bệnh nhi là gì?”
- **Thiếu các tiến bộ mới nhất**. Mô hình đa dụng có thể gặp khó khăn khi đưa ra câu trả lời cập nhật, có tính đến những tiến bộ mới nhất trong thần kinh học và dược lý học.

Trong những trường hợp như vậy, tinh chỉnh mô hình bằng tập dữ liệu y khoa chuyên biệt có thể cải thiện đáng kể khả năng xử lý các câu hỏi y khoa phức tạp này một cách chính xác và đáng tin cậy hơn. Việc này đòi hỏi quyền truy cập vào một tập dữ liệu lớn và phù hợp, phản ánh những thách thức và câu hỏi đặc thù của lĩnh vực cần giải quyết.

## Các yếu tố cần cân nhắc để có trải nghiệm trò chuyện chất lượng cao dựa trên AI

Phần này trình bày các tiêu chí của ứng dụng trò chuyện “chất lượng cao”, bao gồm việc thu thập các chỉ số có thể hành động và tuân thủ một khuôn khổ khai thác công nghệ AI một cách có trách nhiệm.

### Các chỉ số chính

Để duy trì hiệu năng chất lượng cao của ứng dụng, việc theo dõi các chỉ số và yếu tố chính cần cân nhắc là vô cùng cần thiết. Những phép đo này không chỉ đảm bảo ứng dụng hoạt động đúng chức năng mà còn đánh giá chất lượng của mô hình AI và trải nghiệm người dùng. Dưới đây là danh sách các chỉ số cơ bản, chỉ số AI và chỉ số trải nghiệm người dùng cần xem xét.

| Chỉ số                        | Định nghĩa                                                                                                             | Yếu tố dành cho nhà phát triển ứng dụng trò chuyện cần cân nhắc                                         |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Thời gian hoạt động**                    | Đo khoảng thời gian ứng dụng hoạt động và người dùng có thể truy cập.                                              | Bạn sẽ giảm thiểu thời gian ngừng hoạt động bằng cách nào?                                           |
| **Thời gian phản hồi**             | Thời gian ứng dụng cần để trả lời truy vấn của người dùng.                                                          | Làm thế nào để tối ưu hóa quá trình xử lý truy vấn nhằm cải thiện thời gian phản hồi?           |
| **Độ chính xác**                 | Tỷ lệ giữa số dự đoán dương tính thật và tổng số dự đoán dương tính                                     | Bạn sẽ xác thực độ chính xác của mô hình như thế nào?                        |
| **Độ bao phủ (Độ nhạy)**      | Tỷ lệ giữa số dự đoán dương tính thật và tổng số trường hợp dương tính thực tế                                               | Bạn sẽ đo lường và cải thiện độ bao phủ như thế nào?                                  |
| **Điểm F1**                  | Trung bình điều hòa của độ chính xác và độ bao phủ, giúp cân bằng sự đánh đổi giữa hai chỉ số này.                                   | Mục tiêu điểm F1 của bạn là bao nhiêu? Bạn sẽ cân bằng độ chính xác và độ bao phủ như thế nào?  |
| **Độ nhiễu**                | Đo mức độ phân phối xác suất mà mô hình dự đoán khớp với phân phối thực tế của dữ liệu. | Bạn sẽ giảm thiểu độ nhiễu như thế nào?                                         |
| **Chỉ số mức độ hài lòng của người dùng** | Đo lường cảm nhận của người dùng về ứng dụng. Thường được thu thập thông qua khảo sát.                                     | Bạn sẽ thu thập phản hồi của người dùng bao lâu một lần? Bạn sẽ điều chỉnh dựa trên phản hồi đó như thế nào? |
| **Tỷ lệ lỗi**                | Tỷ lệ mô hình mắc lỗi khi hiểu hoặc tạo đầu ra.                                                 | Bạn có những chiến lược nào để giảm tỷ lệ lỗi?               |
| **Chu kỳ huấn luyện lại**         | Tần suất cập nhật mô hình để bổ sung dữ liệu và thông tin mới.                                    | Bạn sẽ huấn luyện lại mô hình bao lâu một lần? Điều gì sẽ kích hoạt một chu kỳ huấn luyện lại?   |
| **Phát hiện bất thường**         | Các công cụ và kỹ thuật giúp xác định những mẫu bất thường không phù hợp với hành vi dự kiến.                        | Bạn sẽ ứng phó với các bất thường như thế nào?                                        |

### Triển khai các phương pháp AI có trách nhiệm trong ứng dụng trò chuyện

Phương pháp tiếp cận AI có trách nhiệm của Microsoft đã xác định sáu nguyên tắc cần định hướng việc phát triển và sử dụng AI. Dưới đây là các nguyên tắc, định nghĩa của chúng, cũng như những điều nhà phát triển ứng dụng trò chuyện cần cân nhắc và lý do cần nghiêm túc xem xét các nguyên tắc này.

| Nguyên tắc             | Định nghĩa của Microsoft                                | Yếu tố dành cho nhà phát triển ứng dụng trò chuyện cần cân nhắc                                      | Tầm quan trọng                                                                     |
| ---------------------- | ----------------------------------------------------- | ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Sự công bằng               | Các hệ thống AI nên đối xử công bằng với tất cả mọi người.            | Đảm bảo ứng dụng trò chuyện không phân biệt đối xử dựa trên dữ liệu người dùng.  | Xây dựng lòng tin và tính hòa nhập giữa người dùng; tránh các hệ quả pháp lý.                |
| Độ tin cậy và an toàn | Các hệ thống AI nên hoạt động đáng tin cậy và an toàn.        | Triển khai thử nghiệm và các biện pháp dự phòng để giảm thiểu lỗi và rủi ro.         | Đảm bảo sự hài lòng của người dùng và ngăn ngừa những tổn hại tiềm ẩn.                                 |
| Quyền riêng tư và bảo mật   | Các hệ thống AI nên được bảo mật và tôn trọng quyền riêng tư.      | Triển khai các biện pháp mã hóa mạnh và bảo vệ dữ liệu.              | Bảo vệ dữ liệu nhạy cảm của người dùng và tuân thủ luật về quyền riêng tư.                         |
| Tính toàn diện          | Các hệ thống AI nên trao quyền cho tất cả mọi người và thu hút mọi người tham gia. | Thiết kế giao diện/và trải nghiệm người dùng dễ tiếp cận, dễ sử dụng với nhiều đối tượng khác nhau. | Đảm bảo nhiều người có thể sử dụng ứng dụng một cách hiệu quả.                   |
| Tính minh bạch           | Các hệ thống AI nên dễ hiểu.                  | Cung cấp tài liệu rõ ràng và giải thích cơ sở cho các phản hồi của AI.            | Người dùng có nhiều khả năng tin tưởng một hệ thống hơn nếu họ hiểu được cách đưa ra quyết định. |
| Trách nhiệm giải trình         | Con người nên chịu trách nhiệm về các hệ thống AI.          | Thiết lập quy trình rõ ràng để kiểm tra và cải thiện các quyết định của AI.     | Cho phép cải tiến liên tục và áp dụng biện pháp khắc phục khi có sai sót.               |

## Bài tập

Xem [bài tập](../../../07-building-chat-applications/python?WT.mc_id=academic-105485-koreyst). Bài tập sẽ hướng dẫn bạn thực hiện một loạt hoạt động, từ chạy các câu lệnh trò chuyện đầu tiên đến phân loại và tóm tắt văn bản, cùng nhiều nội dung khác. Lưu ý rằng bài tập có sẵn bằng nhiều ngôn ngữ lập trình khác nhau!

## Làm tốt lắm! Tiếp tục hành trình

Sau khi hoàn thành bài học này, hãy khám phá [bộ sưu tập tài liệu học về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh!

Hãy chuyển đến Bài học 8 để xem cách bạn có thể bắt đầu [xây dựng các ứng dụng tìm kiếm](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->