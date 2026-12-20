# Giới thiệu về AI tạo sinh và Mô hình ngôn ngữ lớn

[![Giới thiệu về AI tạo sinh và Mô hình ngôn ngữ lớn](../../../translated_images/vi/01-lesson-banner.2424cfd092f43366.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/lFXQkBvEe0o?si=6ZBcQTwLJJDpnX0K)

_(Nhấp vào hình ảnh phía trên để xem video của bài học này)_

AI tạo sinh là trí tuệ nhân tạo có khả năng tạo ra văn bản, hình ảnh và các loại nội dung khác. Điều khiến công nghệ này tuyệt vời là nó dân chủ hóa AI: bất kỳ ai cũng có thể sử dụng, chỉ cần một lời nhắc bằng văn bản, tức một câu viết bằng ngôn ngữ tự nhiên. Bạn không cần học một ngôn ngữ như Java hay SQL để làm được điều gì đó hữu ích; tất cả những gì bạn cần làm là dùng ngôn ngữ của mình, nêu rõ điều bạn muốn và nhận đề xuất từ một mô hình AI. Các ứng dụng và tác động của công nghệ này vô cùng to lớn: chỉ trong vài giây, bạn có thể viết hoặc hiểu báo cáo, viết ứng dụng và làm được nhiều việc khác.

Trong chương trình học này, chúng ta sẽ tìm hiểu cách công ty khởi nghiệp của chúng ta tận dụng AI tạo sinh để mở ra những khả năng mới trong lĩnh vực giáo dục, cũng như cách chúng ta giải quyết những thách thức tất yếu liên quan đến tác động xã hội khi ứng dụng công nghệ này và các hạn chế của bản thân công nghệ.

## Giới thiệu

Bài học này sẽ đề cập đến:

- Giới thiệu về bối cảnh kinh doanh: ý tưởng và sứ mệnh của công ty khởi nghiệp chúng ta.
- AI tạo sinh và cách chúng ta đi đến bối cảnh công nghệ hiện nay.
- Cơ chế hoạt động bên trong của mô hình ngôn ngữ lớn.
- Các khả năng chính và trường hợp sử dụng thực tế của Mô hình ngôn ngữ lớn.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ hiểu:

- AI tạo sinh là gì và Mô hình ngôn ngữ lớn hoạt động như thế nào.
- Cách bạn có thể tận dụng mô hình ngôn ngữ lớn cho nhiều trường hợp sử dụng khác nhau, tập trung vào các tình huống trong giáo dục.

## Tình huống: công ty khởi nghiệp giáo dục của chúng ta

Trí tuệ nhân tạo tạo sinh (AI) đại diện cho đỉnh cao của công nghệ AI, vượt qua những giới hạn từng được cho là không thể. Các mô hình AI tạo sinh có nhiều khả năng và ứng dụng, nhưng trong chương trình học này, chúng ta sẽ khám phá cách công nghệ này đang cách mạng hóa giáo dục thông qua một công ty khởi nghiệp giả tưởng. Chúng ta sẽ gọi công ty khởi nghiệp này là _công ty khởi nghiệp của chúng ta_. Công ty khởi nghiệp của chúng ta hoạt động trong lĩnh vực giáo dục, với tuyên bố sứ mệnh đầy tham vọng là

> _cải thiện khả năng tiếp cận việc học trên toàn cầu, bảo đảm mọi người đều có cơ hội tiếp cận giáo dục bình đẳng và mang đến trải nghiệm học tập cá nhân hóa cho mỗi người học, tùy theo nhu cầu của họ_.

Đội ngũ công ty khởi nghiệp của chúng ta hiểu rằng sẽ không thể đạt được mục tiêu này nếu không tận dụng một trong những công cụ mạnh mẽ nhất của thời đại hiện nay – Mô hình ngôn ngữ lớn (LLM).

AI tạo sinh được kỳ vọng sẽ cách mạng hóa cách chúng ta học tập và giảng dạy ngày nay. Học sinh có thể sử dụng giáo viên ảo suốt 24 giờ mỗi ngày để cung cấp lượng lớn thông tin và ví dụ, còn giáo viên có thể tận dụng các công cụ tiên tiến để đánh giá học sinh và đưa ra phản hồi.

![Năm học sinh trẻ đang nhìn vào màn hình - hình ảnh do DALLE2 tạo](../../../translated_images/vi/students-by-DALLE2.b70fddaced1042ee.webp?WT.mc_id=academic-105485-koreyst)

Trước tiên, hãy cùng xác định một số khái niệm và thuật ngữ cơ bản sẽ được sử dụng xuyên suốt chương trình học này.

## AI tạo sinh hình thành như thế nào?

Bất chấp _sự thổi phồng_ đáng kể gần đây sau thông báo về các mô hình AI tạo sinh, công nghệ này đã được phát triển trong nhiều thập kỷ, với những nỗ lực nghiên cứu đầu tiên bắt đầu từ thập niên 60. Giờ đây, AI đã có các khả năng nhận thức như con người, chẳng hạn như khả năng trò chuyện, thể hiện qua [OpenAI ChatGPT](https://openai.com/chatgpt) hoặc [Microsoft Copilot](https://copilot.microsoft.com/?WT.mc_id=academic-105485-koreyst), công cụ này cũng sử dụng mô hình GPT cho trải nghiệm tìm kiếm trên web bằng hội thoại.

Nhìn lại một chút, những nguyên mẫu AI đầu tiên là các chatbot hoạt động bằng cách nhập văn bản, dựa vào cơ sở tri thức được thu thập từ một nhóm chuyên gia và biểu diễn trong máy tính. Các câu trả lời trong cơ sở tri thức được kích hoạt bởi những từ khóa xuất hiện trong văn bản đầu vào.
Tuy nhiên, chẳng bao lâu sau, người ta nhận ra rằng cách tiếp cận dùng chatbot nhập văn bản như vậy không thể mở rộng hiệu quả.

### Cách tiếp cận thống kê đối với AI: Học máy

Bước ngoặt đến vào thập niên 90, khi cách tiếp cận thống kê được áp dụng vào phân tích văn bản. Điều này dẫn đến sự phát triển của các thuật toán mới – gọi là học máy – có khả năng học các quy luật từ dữ liệu mà không cần được lập trình tường minh. Cách tiếp cận này cho phép máy móc mô phỏng khả năng hiểu ngôn ngữ của con người: một mô hình thống kê được huấn luyện trên các cặp văn bản-nhãn, giúp mô hình phân loại văn bản đầu vào chưa biết bằng một nhãn xác định trước, đại diện cho ý định của thông điệp.

### Mạng nơ-ron và trợ lý ảo hiện đại

Trong những năm gần đây, sự phát triển công nghệ phần cứng, cho phép xử lý lượng dữ liệu lớn hơn và các phép tính phức tạp hơn, đã thúc đẩy nghiên cứu AI, dẫn đến sự phát triển của các thuật toán học máy tiên tiến được gọi là mạng nơ-ron hoặc thuật toán học sâu.

Mạng nơ-ron (và đặc biệt là Mạng nơ-ron hồi quy – RNN) đã cải thiện đáng kể khả năng xử lý ngôn ngữ tự nhiên, cho phép biểu diễn ý nghĩa của văn bản theo cách có ý nghĩa hơn bằng cách xem xét ngữ cảnh của một từ trong câu.

Đây là công nghệ vận hành các trợ lý ảo ra đời trong thập niên đầu tiên của thế kỷ mới. Chúng rất thành thạo trong việc diễn giải ngôn ngữ con người, xác định nhu cầu và thực hiện hành động để đáp ứng nhu cầu đó – chẳng hạn như trả lời bằng một kịch bản được định sẵn hoặc sử dụng dịch vụ của bên thứ ba.

### AI tạo sinh ngày nay

Vậy là chúng ta đã đi đến AI tạo sinh ngày nay, có thể được xem là một nhánh của học sâu.

![AI, ML, DL và AI tạo sinh](../../../translated_images/vi/AI-diagram.c391fa518451a40d.webp?WT.mc_id=academic-105485-koreyst)

Sau nhiều thập kỷ nghiên cứu trong lĩnh vực AI, một kiến trúc mô hình mới – được gọi là _Transformer_ – đã vượt qua những hạn chế của RNN, có thể tiếp nhận các chuỗi văn bản đầu vào dài hơn nhiều. Transformer dựa trên cơ chế chú ý, cho phép mô hình gán trọng số khác nhau cho các đầu vào mà nó nhận được, “chú ý nhiều hơn” đến nơi tập trung thông tin liên quan nhất, bất kể vị trí của thông tin đó trong chuỗi văn bản.

Phần lớn các mô hình AI tạo sinh gần đây – còn được gọi là Mô hình ngôn ngữ lớn (LLM), vì chúng xử lý đầu vào và đầu ra dạng văn bản – thực sự dựa trên kiến trúc này. Điều thú vị ở các mô hình này – được huấn luyện trên lượng dữ liệu khổng lồ chưa gán nhãn từ nhiều nguồn khác nhau như sách, bài báo và trang web – là chúng có thể được điều chỉnh cho nhiều loại tác vụ và tạo ra văn bản đúng ngữ pháp với vẻ sáng tạo nhất định. Nhờ đó, chúng không chỉ nâng cao đáng kể khả năng “hiểu” văn bản đầu vào của máy móc, mà còn giúp máy móc có khả năng tạo ra câu trả lời nguyên bản bằng ngôn ngữ của con người.

## Mô hình ngôn ngữ lớn hoạt động như thế nào?

Trong chương tiếp theo, chúng ta sẽ khám phá các loại mô hình AI tạo sinh khác nhau, nhưng trước mắt hãy cùng xem cách mô hình ngôn ngữ lớn hoạt động, tập trung vào GPT của OpenAI (Transformer tạo sinh được huấn luyện trước) .

- **Bộ tách token: chuyển văn bản thành số**: Mô hình ngôn ngữ lớn nhận văn bản làm đầu vào và tạo văn bản làm đầu ra. Tuy nhiên, vì là các mô hình thống kê nên chúng xử lý số tốt hơn nhiều so với chuỗi văn bản. Đó là lý do mọi đầu vào của mô hình đều được xử lý bằng bộ tách token trước khi đưa vào mô hình cốt lõi. Token là một đoạn văn bản – gồm số lượng ký tự thay đổi; vì vậy, nhiệm vụ chính của bộ tách token là chia đầu vào thành một mảng token. Sau đó, mỗi token được ánh xạ với một chỉ số token, tức giá trị số nguyên mã hóa đoạn văn bản ban đầu.

![Ví dụ về quá trình tách token](../../../translated_images/vi/tokenizer-example.80a5c151ee7d1bd4.webp?WT.mc_id=academic-105485-koreyst)

- **Dự đoán token đầu ra**: Với n token làm đầu vào (trong đó giá trị n tối đa thay đổi tùy theo từng mô hình), mô hình có thể dự đoán một token làm đầu ra. Token này sau đó được đưa vào đầu vào của lần lặp tiếp theo theo kiểu cửa sổ mở rộng, giúp cải thiện trải nghiệm người dùng bằng cách tạo ra từng (hoặc nhiều) câu làm câu trả lời. Điều này giải thích vì sao nếu từng dùng ChatGPT, bạn có thể nhận thấy đôi khi nó dường như dừng lại giữa chừng trong một câu.

- **Quá trình lựa chọn, phân phối xác suất**: Mô hình chọn token đầu ra dựa trên xác suất token đó xuất hiện sau chuỗi văn bản hiện tại. Lý do là mô hình dự đoán một phân phối xác suất trên tất cả các “token tiếp theo” có thể có, được tính toán dựa trên quá trình huấn luyện. Tuy nhiên, token có xác suất cao nhất trong phân phối thu được không phải lúc nào cũng được chọn. Một mức độ ngẫu nhiên được đưa vào lựa chọn này, khiến mô hình hoạt động theo cách không mang tính xác định – cùng một đầu vào không phải lúc nào cũng tạo ra chính xác cùng một đầu ra. Mức độ ngẫu nhiên này được thêm vào để mô phỏng quá trình tư duy sáng tạo và có thể được điều chỉnh bằng một tham số của mô hình gọi là temperature.

## Công ty khởi nghiệp của chúng ta có thể tận dụng Mô hình ngôn ngữ lớn như thế nào?

Giờ đây, khi đã hiểu rõ hơn về cơ chế hoạt động bên trong của mô hình ngôn ngữ lớn, hãy cùng xem một số ví dụ thực tế về những tác vụ phổ biến nhất mà chúng có thể thực hiện khá tốt, xét trong bối cảnh kinh doanh của chúng ta.
Chúng ta đã nói rằng khả năng chính của Mô hình ngôn ngữ lớn là _tạo văn bản từ đầu, bắt đầu từ đầu vào dạng văn bản được viết bằng ngôn ngữ tự nhiên_.

Nhưng đầu vào và đầu ra dạng văn bản có thể là những loại nào?
Đầu vào của mô hình ngôn ngữ lớn được gọi là lời nhắc, còn đầu ra được gọi là phần hoàn tất; thuật ngữ này nói đến cơ chế mô hình tạo ra token tiếp theo để hoàn tất đầu vào hiện tại. Chúng ta sẽ tìm hiểu sâu về lời nhắc là gì và cách thiết kế lời nhắc để khai thác tối đa mô hình. Nhưng hiện tại, chỉ cần biết rằng lời nhắc có thể bao gồm:

- Một **chỉ dẫn** nêu rõ loại đầu ra mà chúng ta mong đợi từ mô hình. Đôi khi, chỉ dẫn này có thể bao gồm một số ví dụ hoặc dữ liệu bổ sung.

  1. Tóm tắt bài báo, sách, đánh giá sản phẩm và nhiều nội dung khác, đồng thời trích xuất thông tin chuyên sâu từ dữ liệu phi cấu trúc.
    
    ![Ví dụ về tóm tắt](../../../translated_images/vi/summarization-example.7b7ff97147b3d790.webp?WT.mc_id=academic-105485-koreyst)
  
  2. Sáng tạo ý tưởng và thiết kế bài báo, bài luận, bài tập hoặc nội dung khác.
      
     ![Ví dụ về viết sáng tạo](../../../translated_images/vi/creative-writing-example.e24a685b5a543ad1.webp?WT.mc_id=academic-105485-koreyst)

- Một **câu hỏi**, được đặt dưới dạng cuộc trò chuyện với một tác nhân.
  
  ![Ví dụ về hội thoại](../../../translated_images/vi/conversation-example.60c2afc0f595fa59.webp?WT.mc_id=academic-105485-koreyst)

- Một đoạn **văn bản cần hoàn tất**, ngầm yêu cầu hỗ trợ viết.
  
  ![Ví dụ về hoàn tất văn bản](../../../translated_images/vi/text-completion-example.cbb0f28403d42752.webp?WT.mc_id=academic-105485-koreyst)

- Một đoạn **mã** kèm theo yêu cầu giải thích và ghi tài liệu cho đoạn mã đó, hoặc một nhận xét yêu cầu tạo một đoạn mã thực hiện một tác vụ cụ thể.
  
  ![Ví dụ về lập trình](../../../translated_images/vi/coding-example.50ebabe8a6afff20.webp?WT.mc_id=academic-105485-koreyst)

Các ví dụ trên khá đơn giản và không nhằm thể hiện toàn diện các khả năng của Mô hình ngôn ngữ lớn. Chúng được đưa ra để cho thấy tiềm năng của AI tạo sinh, đặc biệt nhưng không chỉ giới hạn trong bối cảnh giáo dục.

Ngoài ra, đầu ra của mô hình AI tạo sinh không hoàn hảo, và đôi khi sự sáng tạo của mô hình có thể phản tác dụng, tạo ra đầu ra gồm những từ ngữ mà người dùng có thể hiểu là sự bóp méo thực tế hoặc có nội dung xúc phạm. AI tạo sinh không thông minh – ít nhất là không theo định nghĩa toàn diện hơn về trí thông minh, bao gồm tư duy phản biện, sáng tạo hoặc trí tuệ cảm xúc; nó không mang tính xác định và không đáng tin cậy, vì những thông tin bịa đặt như tài liệu tham khảo, nội dung và phát biểu sai lệch có thể được trộn lẫn với thông tin chính xác rồi trình bày một cách thuyết phục và tự tin. Trong các bài học tiếp theo, chúng ta sẽ tìm hiểu tất cả những hạn chế này và xem có thể làm gì để giảm thiểu chúng.

## Bài tập

Bài tập của bạn là tìm hiểu thêm về [AI tạo sinh](https://en.wikipedia.org/wiki/Generative_artificial_intelligence?WT.mc_id=academic-105485-koreyst) và thử xác định một lĩnh vực mà ngày nay bạn sẽ áp dụng AI tạo sinh nhưng lĩnh vực đó hiện chưa sử dụng công nghệ này. Tác động sẽ khác thế nào so với cách làm “truyền thống”? Bạn có thể làm được điều gì trước đây không thể, hay làm nhanh hơn không? Hãy viết bản tóm tắt dài 300 từ về hình dung của bạn đối với công ty khởi nghiệp AI trong mơ, bao gồm các tiêu đề như “Vấn đề”, “Cách tôi sẽ sử dụng AI”, “Tác động” và có thể thêm kế hoạch kinh doanh.

Nếu hoàn thành bài tập này, bạn thậm chí có thể sẵn sàng nộp đơn vào chương trình ươm tạo của Microsoft, [Microsoft for Startups Founders Hub](https://www.microsoft.com/startups?WT.mc_id=academic-105485-koreyst) chúng tôi cung cấp tín dụng cho Azure, OpenAI, hoạt động cố vấn và nhiều dịch vụ khác; hãy tìm hiểu ngay!

## Kiểm tra kiến thức

Điều nào sau đây đúng về mô hình ngôn ngữ lớn?

1. Mỗi lần, bạn đều nhận được chính xác cùng một câu trả lời.
1. Nó thực hiện mọi việc hoàn hảo, rất giỏi cộng số, tạo mã hoạt động tốt, v.v.
1. Câu trả lời có thể khác nhau dù sử dụng cùng một lời nhắc. Công cụ này cũng rất hữu ích để tạo bản nháp đầu tiên cho nội dung nào đó, dù là văn bản hay mã. Nhưng bạn cần cải thiện kết quả.

Đáp án: 3. LLM không mang tính xác định nên câu trả lời có thể thay đổi; tuy nhiên, bạn có thể kiểm soát mức độ biến thiên bằng cách điều chỉnh temperature. Bạn cũng không nên mong đợi nó làm mọi việc hoàn hảo; công cụ này giúp bạn đảm nhận phần việc nặng nhọc, thường là tạo ra một bản thử đầu tiên tốt để bạn dần cải thiện.

## Làm tốt lắm! Tiếp tục hành trình

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập học tập về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh!

Hãy chuyển đến Bài học 2, nơi chúng ta sẽ tìm hiểu cách [khám phá và so sánh các loại LLM khác nhau](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->