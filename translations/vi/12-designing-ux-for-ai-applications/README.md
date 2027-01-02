# Thiết kế trải nghiệm người dùng cho ứng dụng AI

[![Thiết kế trải nghiệm người dùng cho ứng dụng AI](../../../translated_images/vi/12-lesson-banner.c53c3c7c802e8f56.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/VKbCejSICA8?si=MKj7GQYHfXRZyWW6)

> _(Nhấp vào hình ảnh phía trên để xem video bài học này)_

Trải nghiệm người dùng là một khía cạnh rất quan trọng khi xây dựng ứng dụng. Người dùng cần có thể sử dụng ứng dụng của bạn một cách hiệu quả để hoàn thành công việc. Hiệu quả là một chuyện, nhưng bạn cũng cần thiết kế ứng dụng sao cho mọi người đều có thể sử dụng, để ứng dụng trở nên _dễ tiếp cận_. Chương này sẽ tập trung vào khía cạnh đó, để hy vọng bạn có thể thiết kế một ứng dụng mà mọi người có thể và muốn sử dụng.

## Giới thiệu

Trải nghiệm người dùng là cách người dùng tương tác và sử dụng một sản phẩm hoặc dịch vụ cụ thể, dù đó là hệ thống, công cụ hay thiết kế. Khi phát triển ứng dụng AI, các nhà phát triển không chỉ tập trung vào việc đảm bảo trải nghiệm người dùng hiệu quả mà còn phải có đạo đức. Trong bài học này, chúng ta sẽ tìm hiểu cách xây dựng các ứng dụng Trí tuệ nhân tạo (AI) đáp ứng nhu cầu của người dùng.

Bài học sẽ đề cập đến các nội dung sau:

- Giới thiệu về trải nghiệm người dùng và tìm hiểu nhu cầu của người dùng
- Thiết kế ứng dụng AI để tạo dựng niềm tin và tính minh bạch
- Thiết kế ứng dụng AI để thúc đẩy sự cộng tác và phản hồi

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Hiểu cách xây dựng ứng dụng AI đáp ứng nhu cầu của người dùng.
- Thiết kế ứng dụng AI thúc đẩy niềm tin và sự cộng tác.

### Điều kiện tiên quyết

Hãy dành chút thời gian đọc thêm về [trải nghiệm người dùng và tư duy thiết kế.](https://learn.microsoft.com/training/modules/ux-design?WT.mc_id=academic-105485-koreyst)

## Giới thiệu về trải nghiệm người dùng và tìm hiểu nhu cầu của người dùng

Trong công ty khởi nghiệp giáo dục hư cấu của chúng ta, có hai nhóm người dùng chính: giáo viên và học sinh. Mỗi nhóm có những nhu cầu riêng. Thiết kế lấy người dùng làm trung tâm ưu tiên người dùng, đảm bảo sản phẩm phù hợp và hữu ích với những người mà sản phẩm hướng đến.

Ứng dụng cần phải **hữu ích, đáng tin cậy, dễ tiếp cận và dễ chịu** để mang lại trải nghiệm người dùng tốt.

### Tính hữu dụng

Hữu ích nghĩa là ứng dụng có các chức năng phù hợp với mục đích sử dụng, chẳng hạn như tự động hóa quy trình chấm điểm hoặc tạo thẻ ghi nhớ để ôn tập. Một ứng dụng tự động hóa quy trình chấm điểm cần có khả năng chấm điểm bài làm của học sinh một cách chính xác và hiệu quả dựa trên các tiêu chí đã xác định trước. Tương tự, ứng dụng tạo thẻ ghi nhớ ôn tập cần có khả năng tạo ra các câu hỏi đa dạng và phù hợp dựa trên dữ liệu của mình.

### Độ tin cậy

Đáng tin cậy nghĩa là ứng dụng có thể thực hiện nhiệm vụ một cách nhất quán và không mắc lỗi. Tuy nhiên, AI cũng như con người, không hoàn hảo và có thể mắc lỗi. Ứng dụng có thể gặp lỗi hoặc tình huống bất ngờ cần con người can thiệp hoặc khắc phục. Bạn xử lý lỗi như thế nào? Trong phần cuối của bài học này, chúng ta sẽ tìm hiểu cách thiết kế hệ thống và ứng dụng AI để cộng tác và tiếp nhận phản hồi.

### Khả năng tiếp cận

Dễ tiếp cận nghĩa là mở rộng trải nghiệm người dùng cho những người có năng lực khác nhau, kể cả người khuyết tật, để đảm bảo không ai bị bỏ lại phía sau. Bằng cách tuân theo các hướng dẫn và nguyên tắc về khả năng tiếp cận, các giải pháp AI trở nên toàn diện, dễ sử dụng và hữu ích hơn cho tất cả người dùng.

### Tính dễ chịu

Dễ chịu nghĩa là ứng dụng mang lại trải nghiệm thú vị khi sử dụng. Trải nghiệm người dùng hấp dẫn có thể tác động tích cực đến người dùng, khuyến khích họ quay lại ứng dụng và làm tăng doanh thu kinh doanh.

![hình ảnh minh họa các yếu tố cần cân nhắc về UX trong AI](../../../translated_images/vi/uxinai.d5b4ed690f5cefff.webp?WT.mc_id=academic-105485-koreyst)

Không phải thử thách nào cũng có thể giải quyết bằng AI. AI giúp tăng cường trải nghiệm người dùng, chẳng hạn bằng cách tự động hóa các tác vụ thủ công hoặc cá nhân hóa trải nghiệm người dùng.

## Thiết kế ứng dụng AI để tạo dựng niềm tin và tính minh bạch

Xây dựng niềm tin là yếu tố then chốt khi thiết kế ứng dụng AI. Niềm tin giúp người dùng tin tưởng rằng ứng dụng sẽ hoàn thành công việc, cung cấp kết quả nhất quán và đưa ra kết quả đáp ứng nhu cầu của họ. Một rủi ro trong lĩnh vực này là thiếu niềm tin và tin tưởng quá mức. Thiếu niềm tin xảy ra khi người dùng ít hoặc không tin tưởng hệ thống AI, khiến họ từ chối sử dụng ứng dụng của bạn. Tin tưởng quá mức xảy ra khi người dùng đánh giá quá cao khả năng của hệ thống AI, dẫn đến việc họ đặt quá nhiều niềm tin vào hệ thống. Ví dụ, nếu quá tin tưởng vào hệ thống chấm điểm tự động, giáo viên có thể không kiểm tra lại một số bài làm để đảm bảo hệ thống chấm điểm chính xác. Điều này có thể dẫn đến điểm số thiếu công bằng hoặc không chính xác cho học sinh, hoặc bỏ lỡ cơ hội đưa ra phản hồi và giúp các em tiến bộ.

Hai cách để đảm bảo niềm tin được đặt ở vị trí trung tâm trong thiết kế là tính dễ giải thích và khả năng kiểm soát.

### Tính dễ giải thích

Khi AI hỗ trợ đưa ra các quyết định, chẳng hạn như truyền đạt kiến thức cho thế hệ tương lai, giáo viên và phụ huynh cần hiểu rõ cách AI đưa ra quyết định. Đó chính là tính dễ giải thích — hiểu được cách ứng dụng AI đưa ra quyết định. Thiết kế để dễ giải thích bao gồm việc bổ sung chi tiết làm rõ cách AI tạo ra kết quả. Người xem cần biết rằng kết quả do AI tạo ra chứ không phải con người. Ví dụ, thay vì nói “Bắt đầu trò chuyện với gia sư của bạn ngay”, hãy nói “Sử dụng gia sư AI thích ứng với nhu cầu của bạn và giúp bạn học theo tốc độ của riêng mình.”

![trang đích của ứng dụng với hình minh họa rõ ràng về tính dễ giải thích trong ứng dụng AI](../../../translated_images/vi/explanability-in-ai.134426a96b498fbf.webp?WT.mc_id=academic-105485-koreyst)

Một ví dụ khác là cách AI sử dụng dữ liệu người dùng và dữ liệu cá nhân. Chẳng hạn, người dùng có hồ sơ là học sinh có thể bị giới hạn tùy theo hồ sơ đó. AI có thể không tiết lộ đáp án cho các câu hỏi, nhưng có thể hướng dẫn người dùng suy nghĩ về cách giải quyết vấn đề.

![AI trả lời câu hỏi dựa trên hồ sơ người dùng](../../../translated_images/vi/solving-questions.b7dea1604de0cbd2.webp?WT.mc_id=academic-105485-koreyst)

Một khía cạnh quan trọng cuối cùng của tính dễ giải thích là đơn giản hóa lời giải thích. Học sinh và giáo viên có thể không phải là chuyên gia AI, vì vậy cần giải thích đơn giản, dễ hiểu về những gì ứng dụng có thể hoặc không thể làm.

![lời giải thích đơn giản về các khả năng của AI](../../../translated_images/vi/simplified-explanations.4679508a406c3621.webp?WT.mc_id=academic-105485-koreyst)

### Khả năng kiểm soát

AI tạo sinh tạo điều kiện cho AI và người dùng cộng tác, chẳng hạn như người dùng có thể chỉnh sửa câu lệnh để nhận được các kết quả khác nhau. Ngoài ra, sau khi tạo kết quả, người dùng cần có thể chỉnh sửa kết quả để cảm thấy mình có quyền kiểm soát. Ví dụ, khi sử dụng Microsoft Copilot (trước đây là Bing Chat), bạn có thể điều chỉnh câu lệnh theo định dạng, giọng điệu và độ dài. Ngoài ra, bạn có thể thay đổi kết quả đầu ra như minh họa bên dưới:

![kết quả tìm kiếm Bing với các tùy chọn chỉnh sửa câu lệnh và kết quả đầu ra](../../../translated_images/vi/bing1.293ae8527dbe2789.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

Một tính năng khác trong Microsoft Copilot giúp người dùng kiểm soát ứng dụng là khả năng chọn tham gia hoặc từ chối việc sử dụng dữ liệu của họ cho AI. Khi sử dụng ứng dụng trong trường học, học sinh có thể muốn dùng ghi chú của mình cùng với tài liệu của giáo viên làm tài liệu ôn tập.

![kết quả tìm kiếm Bing với các tùy chọn chỉnh sửa câu lệnh và kết quả đầu ra](../../../translated_images/vi/bing2.309f4845528a88c2.webp?WT.mc_id=academic-105485-koreyst "Bing search results with options to modify the prompt and output")

> Khi thiết kế ứng dụng AI, chủ đích là yếu tố then chốt để đảm bảo người dùng không quá tin tưởng và không hình thành kỳ vọng thiếu thực tế về các khả năng của ứng dụng. Một cách để làm điều này là tạo ra khoảng ngắt giữa câu lệnh và kết quả. Hãy nhắc người dùng rằng đây là AI, không phải một con người

## Thiết kế ứng dụng AI để cộng tác và tiếp nhận phản hồi

Như đã đề cập trước đó, AI tạo sinh tạo điều kiện cho người dùng và AI cộng tác. Hầu hết các tương tác đều diễn ra khi người dùng nhập câu lệnh và AI tạo ra kết quả. Nhưng điều gì xảy ra nếu kết quả không chính xác? Ứng dụng xử lý lỗi như thế nào nếu xảy ra lỗi? AI đổ lỗi cho người dùng hay dành thời gian giải thích lỗi?

Ứng dụng AI cần được xây dựng để tiếp nhận và đưa ra phản hồi. Điều này không chỉ giúp cải thiện hệ thống AI mà còn xây dựng niềm tin với người dùng. Cần đưa vòng lặp phản hồi vào thiết kế; chẳng hạn, có thể dùng biểu tượng thích hoặc không thích đơn giản trên kết quả.

Một cách khác để xử lý vấn đề này là truyền đạt rõ ràng các khả năng và giới hạn của hệ thống. Khi người dùng mắc lỗi vì yêu cầu điều gì đó vượt quá khả năng của AI, ứng dụng cũng cần có cách xử lý, như minh họa bên dưới.

![Đưa ra phản hồi và xử lý lỗi](../../../translated_images/vi/feedback-loops.7955c134429a9466.webp?WT.mc_id=academic-105485-koreyst)

Lỗi hệ thống thường xảy ra với các ứng dụng, chẳng hạn khi người dùng cần trợ giúp về thông tin nằm ngoài phạm vi của AI hoặc ứng dụng giới hạn số lượng câu hỏi/về các môn học mà người dùng có thể yêu cầu tạo bản tóm tắt. Ví dụ, ứng dụng AI được huấn luyện bằng dữ liệu chỉ thuộc một số môn học nhất định, chẳng hạn như Lịch sử và Toán, có thể không xử lý được các câu hỏi về Địa lý. Để giảm thiểu vấn đề này, hệ thống AI có thể trả lời như sau: “Xin lỗi, sản phẩm của chúng tôi được huấn luyện bằng dữ liệu thuộc các môn học sau: … Tôi không thể trả lời câu hỏi bạn vừa đặt.”

Ứng dụng AI không hoàn hảo, vì vậy chắc chắn sẽ mắc lỗi. Khi thiết kế ứng dụng, bạn cần tạo điều kiện để người dùng gửi phản hồi và xử lý lỗi theo cách đơn giản, dễ giải thích.

## Bài tập

Hãy xem xét các ứng dụng AI mà bạn đã xây dựng và cân nhắc triển khai các bước sau trong ứng dụng:

- **Tính dễ chịu:** Hãy cân nhắc cách làm cho ứng dụng dễ chịu hơn. Bạn có đang thêm lời giải thích ở khắp nơi không? Bạn có khuyến khích người dùng khám phá không? Bạn diễn đạt thông báo lỗi như thế nào?

- **Tính hữu dụng:** Xây dựng ứng dụng web. Hãy đảm bảo có thể điều hướng ứng dụng bằng cả chuột lẫn bàn phím.

- **Niềm tin và tính minh bạch:** Đừng hoàn toàn tin tưởng AI và kết quả đầu ra của AI; hãy cân nhắc cách đưa con người vào quy trình để xác minh kết quả. Đồng thời, hãy xem xét và triển khai những cách khác để tạo dựng niềm tin và tính minh bạch.

- **Khả năng kiểm soát:** Hãy để người dùng kiểm soát dữ liệu họ cung cấp cho ứng dụng. Triển khai cách để người dùng chọn tham gia hoặc từ chối việc thu thập dữ liệu trong ứng dụng AI.

<!-- ## [Post-lecture quiz](../../../12-designing-ux-for-ai-applications/quiz-url) -->

## Tiếp tục học tập!

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập bài học về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh!

Hãy chuyển sang Bài học 13, nơi chúng ta sẽ tìm hiểu cách [bảo mật các ứng dụng AI](../13-securing-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->