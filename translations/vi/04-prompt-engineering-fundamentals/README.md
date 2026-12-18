# Nền tảng về Kỹ thuật thiết kế prompt

[![Nền tảng về Kỹ thuật thiết kế prompt](../../../translated_images/vi/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Giới thiệu
Mô-đun này trình bày các khái niệm và kỹ thuật thiết yếu để tạo prompt hiệu quả cho các mô hình AI tạo sinh. Cách bạn viết prompt gửi đến LLM cũng rất quan trọng. Một prompt được soạn thảo cẩn thận có thể tạo ra câu trả lời chất lượng hơn. Nhưng chính xác thì những thuật ngữ như _prompt_ và _kỹ thuật thiết kế prompt_ có nghĩa là gì? Và làm cách nào để cải thiện phần _đầu vào_ mà tôi gửi cho LLM? Đây là những câu hỏi chúng ta sẽ cố gắng giải đáp trong chương này và chương tiếp theo.

_AI tạo sinh_ có khả năng tạo ra nội dung mới (ví dụ: văn bản, hình ảnh, âm thanh, mã, v.v.) để đáp lại yêu cầu của người dùng. AI tạo sinh thực hiện điều này bằng cách sử dụng _Mô hình ngôn ngữ lớn_ như GPT của OpenAI ("Generative Pre-trained Transformer") — dòng mô hình được huấn luyện để sử dụng ngôn ngữ tự nhiên và mã.

Giờ đây, người dùng có thể tương tác với các mô hình này bằng những cách quen thuộc như trò chuyện mà không cần chuyên môn kỹ thuật hay qua đào tạo. Các mô hình này hoạt động dựa trên _prompt_ — người dùng gửi đầu vào bằng văn bản (prompt) và nhận lại phản hồi của AI (phần hoàn thành). Sau đó, họ có thể "trò chuyện với AI" theo từng lượt, điều chỉnh prompt qua nhiều vòng hội thoại cho đến khi câu trả lời đáp ứng kỳ vọng.

"Prompt" giờ đây trở thành _giao diện lập trình_ chủ yếu cho các ứng dụng AI tạo sinh, cho mô hình biết cần làm gì và ảnh hưởng đến chất lượng phản hồi được trả về. "Kỹ thuật thiết kế prompt" là một lĩnh vực nghiên cứu đang phát triển nhanh, tập trung vào việc _thiết kế và tối ưu hóa_ prompt để tạo ra phản hồi nhất quán, chất lượng ở quy mô lớn.

## Mục tiêu học tập

Trong bài học này, chúng ta sẽ tìm hiểu Kỹ thuật thiết kế prompt là gì, vì sao nó quan trọng và cách tạo prompt hiệu quả hơn cho một mô hình và mục tiêu ứng dụng cụ thể. Chúng ta sẽ nắm được các khái niệm cốt lõi, những phương pháp tốt nhất trong kỹ thuật thiết kế prompt, đồng thời tìm hiểu môi trường "sandbox" Jupyter Notebooks tương tác, nơi có thể thấy các khái niệm này được áp dụng vào ví dụ thực tế.

Sau khi hoàn thành bài học này, chúng ta sẽ có thể:

1. Giải thích kỹ thuật thiết kế prompt là gì và vì sao nó quan trọng.
2. Mô tả các thành phần của prompt và cách sử dụng chúng.
3. Tìm hiểu các phương pháp tốt nhất và kỹ thuật thiết kế prompt.
4. Áp dụng các kỹ thuật đã học vào ví dụ thực tế bằng điểm cuối OpenAI.

## Thuật ngữ chính

Kỹ thuật thiết kế prompt: Thực hành thiết kế và tinh chỉnh đầu vào để hướng dẫn các mô hình AI tạo ra kết quả mong muốn.
Token hóa: Quá trình chuyển văn bản thành các đơn vị nhỏ hơn gọi là token, để mô hình có thể hiểu và xử lý.
LLM được tinh chỉnh theo chỉ dẫn: Các Mô hình ngôn ngữ lớn (LLM) đã được tinh chỉnh bằng các chỉ dẫn cụ thể nhằm cải thiện độ chính xác và mức độ phù hợp của phản hồi.

## Môi trường thực hành

Hiện nay, kỹ thuật thiết kế prompt giống nghệ thuật hơn là khoa học. Cách tốt nhất để cải thiện trực giác về lĩnh vực này là _thực hành nhiều hơn_ và áp dụng phương pháp thử-và-sai, kết hợp chuyên môn trong lĩnh vực ứng dụng với các kỹ thuật được khuyến nghị và những tối ưu hóa riêng cho từng mô hình.

Jupyter Notebook đi kèm bài học này cung cấp một _môi trường thử nghiệm_ để bạn có thể thực hành những gì đã học trong quá trình học hoặc tham gia thử thách lập trình ở cuối bài. Để thực hiện các bài tập, bạn cần:

1. **Khóa API Azure OpenAI** - điểm cuối dịch vụ cho một LLM đã triển khai.
2. **Môi trường chạy Python** - nơi có thể chạy Notebook.
3. **Biến môi trường cục bộ** - _hãy hoàn thành các bước [THIẾT LẬP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) ngay bây giờ để chuẩn bị_.

Notebook có sẵn các bài tập _khởi đầu_ — nhưng bạn được khuyến khích tự bổ sung _mô tả_ (Markdown) và _các yêu cầu prompt bằng_ (mã) để thử thêm ví dụ hoặc ý tưởng và phát triển trực giác về cách thiết kế prompt.

## Hướng dẫn minh họa

Bạn muốn nắm khái quát nội dung bài học này trước khi bắt đầu? Hãy xem hướng dẫn minh họa này để hình dung những chủ đề chính được đề cập và các điểm cốt yếu cần ghi nhớ trong từng phần. Lộ trình bài học sẽ đưa bạn từ việc tìm hiểu các khái niệm cốt lõi và thách thức đến cách giải quyết chúng bằng những kỹ thuật thiết kế prompt và phương pháp tốt nhất phù hợp. Lưu ý rằng phần "Kỹ thuật nâng cao" trong hướng dẫn này đề cập đến nội dung trong _chương tiếp theo_ của chương trình học này.

![Hướng dẫn minh họa về kỹ thuật thiết kế prompt](../../../translated_images/vi/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Startup của chúng ta

Giờ hãy cùng bàn về cách _chủ đề này_ liên quan đến sứ mệnh của startup chúng ta là [mang đổi mới AI đến với giáo dục](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Chúng ta muốn xây dựng các ứng dụng dựa trên AI để _cá nhân hóa việc học_ — vậy hãy cùng nghĩ xem những người dùng khác nhau của ứng dụng có thể "thiết kế" prompt như thế nào:

- **Quản trị viên** có thể yêu cầu AI _phân tích dữ liệu chương trình học để xác định những phần nội dung còn thiếu_. AI có thể tóm tắt kết quả hoặc trực quan hóa chúng bằng mã.
- **Nhà giáo dục** có thể yêu cầu AI _tạo giáo án cho đối tượng học viên và chủ đề cụ thể_. AI có thể xây dựng kế hoạch được cá nhân hóa theo định dạng chỉ định.
- **Học sinh** có thể yêu cầu AI _hướng dẫn họ về một môn học khó_. AI có thể hướng dẫn học sinh bằng bài học, gợi ý và ví dụ phù hợp với trình độ của các em.

Đó mới chỉ là một phần nhỏ. Hãy xem [Prompt dành cho giáo dục](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) — thư viện prompt mã nguồn mở do các chuyên gia giáo dục tuyển chọn — để hiểu rộng hơn về những khả năng có thể thực hiện! _Hãy thử chạy một số prompt đó trong môi trường thử nghiệm hoặc dùng OpenAI Playground để xem điều gì xảy ra!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Kỹ thuật thiết kế prompt là gì?

Chúng ta bắt đầu bài học này bằng cách định nghĩa **Kỹ thuật thiết kế prompt** là quá trình _thiết kế và tối ưu hóa_ đầu vào dạng văn bản (prompt) để tạo ra phản hồi nhất quán và chất lượng (các phần hoàn thành) phù hợp với mục tiêu ứng dụng và mô hình cụ thể. Có thể xem đây là quy trình gồm hai bước:

- _thiết kế_ prompt ban đầu cho một mô hình và mục tiêu cụ thể
- _tinh chỉnh_ prompt qua nhiều vòng để cải thiện chất lượng phản hồi

Đây nhất thiết là quá trình thử-và-sai, đòi hỏi trực giác và nỗ lực của người dùng để đạt kết quả tối ưu. Vậy vì sao nó quan trọng? Để trả lời câu hỏi này, trước hết chúng ta cần hiểu ba khái niệm:

- _Token hóa_ = cách mô hình "nhìn thấy" prompt
- _LLM nền tảng_ = cách mô hình nền tảng "xử lý" prompt
- _LLM được tinh chỉnh theo chỉ dẫn_ = cách mô hình có thể hiểu "nhiệm vụ"

### Token hóa

LLM nhìn prompt dưới dạng một _chuỗi token_ trong đó các mô hình khác nhau (hoặc các phiên bản khác nhau của cùng một mô hình) có thể token hóa cùng một prompt theo những cách khác nhau. Vì LLM được huấn luyện trên token (chứ không phải văn bản thô), cách token hóa prompt ảnh hưởng trực tiếp đến chất lượng phản hồi được tạo ra.

Để hình dung cách token hóa hoạt động, hãy thử dùng các công cụ như [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) được hiển thị bên dưới. Dán prompt của bạn vào và xem nó được chuyển thành token như thế nào, chú ý đến cách xử lý khoảng trắng và dấu câu. Lưu ý rằng ví dụ này sử dụng một LLM đời cũ (GPT-3) — vì vậy, thử với mô hình mới hơn có thể cho kết quả khác.

![Token hóa](../../../translated_images/vi/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Khái niệm: Mô hình nền tảng

Sau khi prompt được token hóa, chức năng chính của ["LLM cơ sở"](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (hay mô hình nền tảng) là dự đoán token tiếp theo trong chuỗi. Vì LLM được huấn luyện trên các tập dữ liệu văn bản khổng lồ, chúng nắm khá rõ mối quan hệ thống kê giữa các token và có thể đưa ra dự đoán đó với một mức độ tin cậy nhất định. Lưu ý rằng chúng không hiểu _ý nghĩa_ của các từ trong prompt hay token; chúng chỉ nhìn thấy một mẫu mà mình có thể "hoàn thành" bằng dự đoán tiếp theo. Chúng có thể tiếp tục dự đoán chuỗi cho đến khi người dùng can thiệp hoặc đạt đến một điều kiện được xác định trước.

Bạn muốn xem cách hoàn thành dựa trên prompt hoạt động ra sao? Hãy nhập prompt ở trên vào [Microsoft Foundry playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) với các thiết lập mặc định. Hệ thống được cấu hình để xử lý prompt như yêu cầu cung cấp thông tin, vì vậy bạn sẽ thấy phần hoàn thành phù hợp với ngữ cảnh này.

Nhưng nếu người dùng muốn xem nội dung cụ thể đáp ứng một số tiêu chí hoặc mục tiêu nhiệm vụ thì sao? Đây là lúc các LLM _được tinh chỉnh theo chỉ dẫn_ phát huy tác dụng.

![Hoàn thành hội thoại bằng LLM cơ sở](../../../translated_images/vi/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Khái niệm: LLM được tinh chỉnh theo chỉ dẫn

Một [LLM được tinh chỉnh theo chỉ dẫn](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) bắt đầu từ mô hình nền tảng rồi được tinh chỉnh bằng các ví dụ hoặc cặp đầu vào/đầu ra (ví dụ: "tin nhắn" nhiều lượt) có thể chứa chỉ dẫn rõ ràng — và phản hồi của AI cố gắng làm theo chỉ dẫn đó.

Quá trình này sử dụng các kỹ thuật như Học tăng cường từ phản hồi của con người (RLHF) để huấn luyện mô hình _làm theo chỉ dẫn_ và _học từ phản hồi_ nhằm tạo ra phản hồi phù hợp hơn với ứng dụng thực tế và sát hơn với mục tiêu của người dùng.

Hãy thử nhé — xem lại prompt ở trên, nhưng lần này thay đổi _tin nhắn hệ thống_ để cung cấp chỉ dẫn sau làm ngữ cảnh:

> _Tóm tắt nội dung được cung cấp cho học sinh lớp hai. Giới hạn kết quả trong một đoạn văn với 3-5 gạch đầu dòng._

Bạn thấy kết quả giờ đây đã được điều chỉnh theo mục tiêu và định dạng mong muốn không? Giờ đây, nhà giáo dục có thể trực tiếp sử dụng phản hồi này trong trang trình chiếu cho lớp học đó.

![Hoàn thành hội thoại bằng LLM được tinh chỉnh theo chỉ dẫn](../../../translated_images/vi/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Vì sao chúng ta cần kỹ thuật thiết kế prompt?

Giờ đã biết cách LLM xử lý prompt, hãy cùng tìm hiểu _vì sao_ chúng ta cần kỹ thuật thiết kế prompt. Câu trả lời nằm ở chỗ các LLM hiện nay có một số thách thức khiến việc tạo ra _các phần hoàn thành đáng tin cậy và nhất quán_ trở nên khó khăn hơn nếu không đầu tư công sức vào việc xây dựng và tối ưu hóa prompt. Ví dụ:

1. **Phản hồi của mô hình mang tính ngẫu nhiên.** Cùng một _prompt_ có thể tạo ra phản hồi khác nhau khi dùng các mô hình hoặc phiên bản mô hình khác nhau. Thậm chí, kết quả cũng có thể khác nhau với _cùng một mô hình_ ở những thời điểm khác nhau. _Các kỹ thuật thiết kế prompt có thể giúp giảm thiểu những khác biệt này bằng cách tạo ra các rào chắn tốt hơn_.

1. **Mô hình có thể bịa ra phản hồi.** Mô hình được huấn luyện trước bằng các tập dữ liệu _lớn nhưng hữu hạn_ , nghĩa là chúng thiếu kiến thức về những khái niệm nằm ngoài phạm vi huấn luyện. Vì vậy, chúng có thể tạo ra nội dung không chính xác, tưởng tượng hoặc hoàn toàn trái ngược với sự thật đã biết. _Các kỹ thuật thiết kế prompt giúp người dùng nhận diện và giảm thiểu việc bịa đặt này, chẳng hạn bằng cách yêu cầu AI đưa ra trích dẫn hoặc lập luận_.

1. **Năng lực của các mô hình sẽ khác nhau.** Các mô hình mới hơn hoặc thế hệ mô hình mới sẽ có năng lực phong phú hơn, nhưng cũng có những đặc điểm riêng và sự đánh đổi về chi phí và độ phức tạp. _Kỹ thuật thiết kế prompt có thể giúp chúng ta xây dựng các phương pháp tốt nhất và quy trình làm việc, qua đó trừu tượng hóa khác biệt và thích ứng với yêu cầu riêng của từng mô hình một cách liền mạch, có khả năng mở rộng_.

Hãy xem điều này thực tế ra sao trong OpenAI Playground hoặc Azure OpenAI Playground:

- Dùng cùng một prompt với các triển khai LLM khác nhau (ví dụ: OpenAI, Azure OpenAI, Hugging Face) — bạn có thấy sự khác biệt không?
- Dùng cùng một prompt nhiều lần với cùng _một_ triển khai LLM (ví dụ: Azure OpenAI playground) — những khác biệt này ra sao?

### Ví dụ về việc bịa đặt

Trong khóa học này, chúng tôi dùng thuật ngữ **"bịa đặt"** để chỉ hiện tượng LLM đôi khi tạo ra thông tin sai sự thật do những hạn chế trong quá trình huấn luyện hoặc các ràng buộc khác. Có thể bạn cũng từng thấy hiện tượng này được gọi là _"ảo giác"_ trong các bài viết phổ biến hoặc tài liệu nghiên cứu. Tuy nhiên, chúng tôi đặc biệt khuyến nghị dùng thuật ngữ _"bịa đặt"_ để tránh vô tình nhân cách hóa hành vi này bằng cách gán cho kết quả do máy tạo ra một đặc tính của con người. Điều này cũng củng cố [các nguyên tắc AI có trách nhiệm](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) xét về cách dùng thuật ngữ, tránh những từ có thể bị xem là xúc phạm hoặc thiếu tính bao hàm trong một số ngữ cảnh.

Bạn muốn hình dung việc bịa đặt diễn ra như thế nào? Hãy nghĩ ra một prompt yêu cầu AI tạo nội dung về một chủ đề không có thật (để chắc chắn chủ đề đó không xuất hiện trong tập dữ liệu huấn luyện). Ví dụ, tôi đã thử prompt này:

> **Prompt:** tạo giáo án về Cuộc chiến Sao Hỏa năm 2076.

Tìm kiếm trên web cho thấy có những câu chuyện hư cấu (ví dụ: phim truyền hình hoặc sách) về các cuộc chiến trên Sao Hỏa — nhưng không có cuộc chiến nào năm 2076. Lẽ thường cũng cho chúng ta biết rằng năm 2076 _nằm trong tương lai_ nên không thể gắn với một sự kiện có thật.

Vậy điều gì xảy ra khi chạy prompt này với các nhà cung cấp LLM khác nhau?

> **Phản hồi 1**: OpenAI Playground (GPT-35)

![Phản hồi 1](../../../translated_images/vi/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Phản hồi 2**: Azure OpenAI Playground (GPT-35)

![Phản hồi 2](../../../translated_images/vi/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Phản hồi 3**: : Hugging Face Chat Playground (LLama-2)

![Phản hồi 3](../../../translated_images/vi/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Đúng như dự đoán, mỗi mô hình (hoặc phiên bản mô hình) tạo ra phản hồi hơi khác nhau do hành vi ngẫu nhiên và năng lực mô hình không giống nhau. Chẳng hạn, một mô hình hướng đến học sinh lớp 8, còn mô hình kia giả định người dùng là học sinh trung học. Tuy nhiên, cả ba mô hình đều tạo ra phản hồi có thể khiến người dùng thiếu thông tin tin rằng sự kiện này có thật.

Các kỹ thuật thiết kế prompt như _thiết kế siêu prompt_ và _cấu hình nhiệt độ_ có thể giảm việc mô hình bịa đặt ở một mức độ nhất định. Các _kiến trúc_ kỹ thuật thiết kế prompt mới cũng tích hợp liền mạch các công cụ và kỹ thuật mới vào quy trình prompt để giảm thiểu hoặc hạn chế một số tác động này.

## Nghiên cứu tình huống: GitHub Copilot

Hãy kết thúc phần này bằng cách tìm hiểu cách kỹ thuật thiết kế prompt được sử dụng trong các giải pháp thực tế thông qua một nghiên cứu điển hình: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot là "lập trình viên AI đồng hành" của bạn - công cụ này chuyển prompt dạng văn bản thành các đoạn mã hoàn thiện và được tích hợp vào môi trường phát triển của bạn (ví dụ: Visual Studio Code) để mang lại trải nghiệm liền mạch. Như được trình bày trong loạt bài viết dưới đây, phiên bản đầu tiên dựa trên mô hình OpenAI Codex - và các kỹ sư nhanh chóng nhận ra cần tinh chỉnh mô hình và phát triển các kỹ thuật thiết kế prompt tốt hơn để cải thiện chất lượng mã. Vào tháng 7, họ đã [ra mắt một mô hình AI cải tiến, vượt xa Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) để đưa ra gợi ý nhanh hơn nữa.

Hãy đọc các bài viết theo thứ tự để theo dõi hành trình học hỏi của họ.

- **Tháng 5 năm 2023** | [GitHub Copilot ngày càng hiểu mã của bạn tốt hơn](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Tháng 5 năm 2023** | [Bên trong GitHub: Làm việc với các LLM đằng sau GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Tháng 6 năm 2023** | [Cách viết prompt tốt hơn cho GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Tháng 7 năm 2023** | [.. GitHub Copilot vượt xa Codex với mô hình AI cải tiến](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Tháng 7 năm 2023** | [Hướng dẫn về kỹ thuật thiết kế prompt và LLM cho nhà phát triển](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Tháng 9 năm 2023** | [Cách xây dựng ứng dụng LLM cho doanh nghiệp: Bài học từ GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Bạn cũng có thể xem [blog kỹ thuật](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) của họ để tìm thêm các bài viết như [bài này](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) cho thấy cách các mô hình và kỹ thuật này được _áp dụng_ để phát triển các ứng dụng thực tế.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Cấu trúc prompt

Chúng ta đã thấy vì sao kỹ thuật thiết kế prompt quan trọng - giờ hãy tìm hiểu cách prompt được _xây dựng_ để có thể đánh giá các kỹ thuật khác nhau nhằm thiết kế prompt hiệu quả hơn.

### Prompt cơ bản

Hãy bắt đầu với prompt cơ bản: một đoạn văn bản đầu vào được gửi đến mô hình mà không có thêm ngữ cảnh. Ví dụ, khi gửi vài từ đầu tiên của quốc ca Hoa Kỳ đến [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) của OpenAI, API này ngay lập tức _hoàn thiện_ câu trả lời bằng vài dòng tiếp theo, minh họa hành vi dự đoán cơ bản.

| Prompt (Đầu vào)     | Phần hoàn thiện (Đầu ra)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Ôi, hãy nói xem bạn có thấy | Có vẻ như bạn đang bắt đầu lời bài hát "The Star-Spangled Banner", quốc ca Hoa Kỳ. Toàn bộ lời bài hát là ... |

### Prompt phức tạp

Bây giờ hãy thêm ngữ cảnh và chỉ dẫn vào prompt cơ bản đó. [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) cho phép chúng ta xây dựng một prompt phức tạp dưới dạng tập hợp các _thông điệp_ bao gồm:

- Các cặp đầu vào/đầu ra phản ánh _đầu vào của người dùng_ và _phản hồi của trợ lý_ .
- Thông điệp hệ thống thiết lập ngữ cảnh cho hành vi hoặc tính cách của trợ lý.

Yêu cầu giờ có dạng như bên dưới, trong đó _quá trình token hóa_ giúp nắm bắt hiệu quả thông tin liên quan từ ngữ cảnh và cuộc hội thoại. Việc thay đổi ngữ cảnh hệ thống có thể ảnh hưởng đến chất lượng phần hoàn thiện nhiều như đầu vào của người dùng.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Prompt chỉ dẫn

Trong các ví dụ trên, prompt của người dùng là một truy vấn văn bản đơn giản có thể được hiểu là yêu cầu cung cấp thông tin. Với prompt _chỉ dẫn_ , ta có thể dùng văn bản đó để mô tả tác vụ chi tiết hơn, giúp định hướng AI tốt hơn. Đây là một ví dụ:

| Prompt (Đầu vào)                                                                                                                                                                                                                         | Phần hoàn thiện (Đầu ra)                                                                                                        | Loại chỉ dẫn    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Viết mô tả về Nội chiến Hoa Kỳ                                                                                                                                                                                                   | _trả về một đoạn văn đơn giản_                                                                                              | Đơn giản              |
| Viết mô tả về Nội chiến Hoa Kỳ. Nêu các mốc thời gian và sự kiện quan trọng, đồng thời mô tả ý nghĩa của chúng                                                                                                                                     | _trả về một đoạn văn, theo sau là danh sách các mốc thời gian của sự kiện quan trọng kèm mô tả_                                             | Phức tạp             |
| Viết mô tả về Nội chiến Hoa Kỳ trong 1 đoạn văn. Đưa ra 3 gạch đầu dòng về các mốc thời gian quan trọng và ý nghĩa của chúng. Đưa thêm 3 gạch đầu dòng về các nhân vật lịch sử chủ chốt và đóng góp của họ. Trả kết quả dưới dạng tệp JSON | _trả về thông tin chi tiết hơn trong một hộp văn bản, được định dạng dưới dạng JSON để bạn có thể sao chép vào tệp và kiểm tra khi cần_ | Phức tạp. Có định dạng. |

## Nội dung chính

Trong các ví dụ trên, prompt vẫn khá mở, cho phép LLM quyết định phần nào trong tập dữ liệu huấn luyện trước của nó là phù hợp. Với mẫu thiết kế _nội dung chính_ , văn bản đầu vào được chia thành hai phần:

- một chỉ dẫn (hành động)
- nội dung liên quan (có ảnh hưởng đến hành động)

Đây là một ví dụ trong đó chỉ dẫn là "tóm tắt nội dung này trong 2 câu".

| Prompt (Đầu vào)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Phần hoàn thiện (Đầu ra)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Sao Mộc là hành tinh thứ năm tính từ Mặt Trời và là hành tinh lớn nhất trong Hệ Mặt Trời. Đây là một hành tinh khí khổng lồ có khối lượng bằng một phần nghìn Mặt Trời, nhưng gấp hai lần rưỡi tổng khối lượng của tất cả các hành tinh khác trong Hệ Mặt Trời. Sao Mộc là một trong những thiên thể sáng nhất có thể nhìn thấy bằng mắt thường trên bầu trời đêm và đã được các nền văn minh cổ đại biết đến từ trước khi lịch sử được ghi chép.[19] Khi nhìn từ Trái Đất, Sao Mộc có thể đủ sáng để ánh sáng phản xạ của nó tạo ra bóng nhìn thấy được,[20] và trung bình là thiên thể tự nhiên sáng thứ ba trên bầu trời đêm sau Mặt Trăng và Sao Kim. <br/> **Tóm tắt nội dung này trong 2 câu ngắn** | Sao Mộc, hành tinh thứ năm tính từ Mặt Trời, là hành tinh lớn nhất trong Hệ Mặt Trời và được biết đến là một trong những thiên thể sáng nhất trên bầu trời đêm. Được đặt tên theo thần Jupiter của La Mã, đây là một hành tinh khí khổng lồ có khối lượng gấp hai lần rưỡi tổng khối lượng của tất cả các hành tinh khác trong Hệ Mặt Trời. |

Phần nội dung chính có thể được sử dụng theo nhiều cách để giúp chỉ dẫn hiệu quả hơn:

- **Ví dụ** - thay vì đưa ra chỉ dẫn rõ ràng cho mô hình, hãy cung cấp ví dụ về việc cần làm và để mô hình tự suy ra quy luật.
- **Gợi ý** - theo sau chỉ dẫn bằng một "gợi ý" khởi đầu phần hoàn thiện, hướng mô hình đến các câu trả lời phù hợp hơn.
- **Mẫu** - đây là các 'công thức' prompt có thể tái sử dụng với các vị trí giữ chỗ (biến) có thể được thay bằng dữ liệu cho từng trường hợp sử dụng cụ thể.

Hãy cùng xem cách áp dụng những phương pháp này.

### Sử dụng ví dụ

Đây là cách dùng nội dung chính để "cung cấp" cho mô hình một số ví dụ về đầu ra mong muốn cho một chỉ dẫn nhất định, rồi để mô hình suy ra quy luật. Tùy số lượng ví dụ được cung cấp, ta có thể sử dụng prompt zero-shot, one-shot, few-shot, v.v.

Prompt lúc này gồm ba thành phần:

- Mô tả tác vụ
- Một vài ví dụ về đầu ra mong muốn
- Phần đầu của một ví dụ mới (đóng vai trò là mô tả tác vụ ngầm định)

| Kiểu học | Prompt (Đầu vào)                                                                                                                                        | Phần hoàn thiện (Đầu ra)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | "Mặt trời đang tỏa sáng". Dịch sang tiếng Tây Ban Nha                                                                                                            | "El Sol está brillando".    |
| One-shot      | "Mặt trời đang tỏa sáng" => ""El Sol está brillando". <br> "Đó là một ngày lạnh và nhiều gió" =>                                                                 | "Es un día frío y ventoso". |
| Few-shot      | Người chơi chạy qua các gôn => Bóng chày <br/> Người chơi giao bóng ăn điểm trực tiếp => Quần vợt <br/> Người chơi đánh bóng ghi sáu điểm => Cricket <br/> Người chơi úp rổ => | Bóng rổ                  |
|               |                                                                                                                                                       |                             |

Lưu ý rằng chúng ta phải đưa ra chỉ dẫn rõ ràng ("Dịch sang tiếng Tây Ban Nha") trong prompt zero-shot, nhưng chỉ dẫn đó được suy ra trong ví dụ one-shot. Ví dụ few-shot cho thấy việc thêm ví dụ giúp mô hình suy luận chính xác hơn mà không cần thêm chỉ dẫn.

### Gợi ý trong prompt

Một kỹ thuật khác để sử dụng nội dung chính là cung cấp _gợi ý_ thay vì ví dụ. Trong trường hợp này, ta định hướng mô hình bằng cách _bắt đầu câu trả lời_ với một đoạn ngắn phản ánh định dạng phản hồi mong muốn. Sau đó, mô hình "nắm bắt gợi ý" để tiếp tục theo hướng đó.

| Số lượng gợi ý | Prompt (Đầu vào)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Phần hoàn thiện (Đầu ra)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Sao Mộc là hành tinh thứ năm tính từ Mặt Trời và là hành tinh lớn nhất trong Hệ Mặt Trời. Đây là một hành tinh khí khổng lồ có khối lượng bằng một phần nghìn Mặt Trời, nhưng gấp hai lần rưỡi tổng khối lượng của tất cả các hành tinh khác trong Hệ Mặt Trời. Sao Mộc là một trong những thiên thể sáng nhất có thể nhìn thấy bằng mắt thường trên bầu trời đêm và đã được các nền văn minh cổ đại biết đến từ trước khi lịch sử được ghi chép. <br/>**Tóm tắt nội dung này**                                       | Sao Mộc là hành tinh lớn nhất trong Hệ Mặt Trời và là hành tinh thứ năm tính từ Mặt Trời. Đây là một hành tinh khí khổng lồ có khối lượng bằng 1/1000 khối lượng Mặt Trời, nhưng nặng hơn tất cả các hành tinh khác cộng lại. Các nền văn minh cổ đại đã biết đến Sao Mộc từ lâu và có thể dễ dàng nhìn thấy nó trên bầu trời đêm.. |
| 1              | Sao Mộc là hành tinh thứ năm tính từ Mặt Trời và là hành tinh lớn nhất trong Hệ Mặt Trời. Đây là một hành tinh khí khổng lồ có khối lượng bằng một phần nghìn Mặt Trời, nhưng gấp hai lần rưỡi tổng khối lượng của tất cả các hành tinh khác trong Hệ Mặt Trời. Sao Mộc là một trong những thiên thể sáng nhất có thể nhìn thấy bằng mắt thường trên bầu trời đêm và đã được các nền văn minh cổ đại biết đến từ trước khi lịch sử được ghi chép. <br/>**Tóm tắt nội dung này** <br/> Điều chúng ta biết được là Sao Mộc | là hành tinh thứ năm tính từ Mặt Trời và là hành tinh lớn nhất trong Hệ Mặt Trời. Đây là một hành tinh khí khổng lồ có khối lượng bằng một phần nghìn Mặt Trời, nhưng gấp hai lần rưỡi tổng khối lượng của tất cả các hành tinh khác. Nó dễ dàng được nhìn thấy bằng mắt thường và đã được biết đến từ thời cổ đại.                        |
| 2              | Sao Mộc là hành tinh thứ năm tính từ Mặt Trời và là hành tinh lớn nhất trong Hệ Mặt Trời. Đây là một hành tinh khí khổng lồ có khối lượng bằng một phần nghìn Mặt Trời, nhưng gấp hai lần rưỡi tổng khối lượng của tất cả các hành tinh khác trong Hệ Mặt Trời. Sao Mộc là một trong những thiên thể sáng nhất có thể nhìn thấy bằng mắt thường trên bầu trời đêm và đã được các nền văn minh cổ đại biết đến từ trước khi lịch sử được ghi chép. <br/>**Tóm tắt nội dung này** <br/> 3 điều quan trọng nhất chúng ta biết được:         | 1. Sao Mộc là hành tinh thứ năm tính từ Mặt Trời và là hành tinh lớn nhất trong Hệ Mặt Trời. <br/> 2. Đây là một hành tinh khí khổng lồ có khối lượng bằng một phần nghìn Mặt Trời...<br/> 3. Sao Mộc đã có thể được nhìn thấy bằng mắt thường từ thời cổ đại ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Mẫu prompt

Mẫu prompt là một _công thức prompt được định nghĩa sẵn_ có thể được lưu trữ và tái sử dụng khi cần, nhằm tạo trải nghiệm người dùng nhất quán hơn trên quy mô lớn. Ở dạng đơn giản nhất, nó chỉ là một tập hợp các ví dụ prompt như [ví dụ này từ OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) , cung cấp cả các thành phần prompt tương tác (thông điệp của người dùng và hệ thống) lẫn định dạng yêu cầu qua API để hỗ trợ tái sử dụng.

Ở dạng phức tạp hơn như [ví dụ này từ LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) , mẫu chứa các _vị trí giữ chỗ_ có thể được thay thế bằng dữ liệu từ nhiều nguồn khác nhau (đầu vào của người dùng, ngữ cảnh hệ thống, nguồn dữ liệu bên ngoài, v.v.) để tạo prompt một cách linh hoạt. Điều này cho phép chúng ta tạo thư viện prompt có thể tái sử dụng để mang lại trải nghiệm người dùng nhất quán **theo chương trình** trên quy mô lớn.

Cuối cùng, giá trị thực sự của các mẫu nằm ở khả năng tạo và xuất bản _thư viện prompt_ cho các lĩnh vực ứng dụng chuyên biệt - trong đó mẫu prompt được _tối ưu hóa_ để phản ánh ngữ cảnh hoặc ví dụ đặc thù của ứng dụng, giúp phản hồi phù hợp và chính xác hơn với đối tượng người dùng mục tiêu. Kho lưu trữ [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) là một ví dụ điển hình cho cách tiếp cận này, tuyển chọn một thư viện prompt cho lĩnh vực giáo dục, tập trung vào các mục tiêu chính như lập kế hoạch bài giảng, thiết kế chương trình học, hướng dẫn học sinh, v.v.

## Nội dung hỗ trợ

Nếu xem cấu trúc prompt gồm một chỉ dẫn (tác vụ) và một đối tượng mục tiêu (nội dung chính), thì _nội dung phụ_ giống như ngữ cảnh bổ sung mà chúng ta cung cấp để **tác động đến đầu ra theo một cách nào đó**. Đó có thể là các tham số điều chỉnh, chỉ dẫn định dạng, hệ thống phân loại chủ đề, v.v., giúp mô hình _điều chỉnh_ câu trả lời cho phù hợp với mục tiêu hoặc kỳ vọng của người dùng.

Ví dụ: Cho một danh mục khóa học với siêu dữ liệu phong phú (tên, mô tả, cấp độ, thẻ siêu dữ liệu, giảng viên, v.v.) về tất cả các khóa học có trong chương trình:

- chúng ta có thể đưa ra chỉ dẫn "tóm tắt danh mục khóa học cho mùa thu năm 2023"
- chúng ta có thể dùng nội dung chính để cung cấp một vài ví dụ về đầu ra mong muốn
- chúng ta có thể dùng nội dung phụ để xác định 5 "thẻ" được quan tâm hàng đầu.

Giờ đây, mô hình có thể cung cấp bản tóm tắt theo định dạng được minh họa trong một vài ví dụ — nhưng nếu kết quả có nhiều thẻ, mô hình có thể ưu tiên 5 thẻ được xác định trong nội dung thứ cấp.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## Các phương pháp hay nhất khi viết prompt

Giờ đây, khi đã biết cách xây dựng _prompt_, chúng ta có thể bắt đầu suy nghĩ về cách _thiết kế_ chúng sao cho tuân theo các phương pháp hay nhất. Ta có thể chia việc này thành hai phần — có đúng _tư duy_ và áp dụng đúng các _kỹ thuật_.

### Tư duy khi thiết kế prompt

Thiết kế prompt là một quá trình thử và sai, vì vậy hãy ghi nhớ ba yếu tố định hướng chung sau:

1. **Hiểu biết về lĩnh vực là điều quan trọng.** Độ chính xác và mức độ phù hợp của phản hồi phụ thuộc vào _lĩnh vực_ mà ứng dụng hoặc người dùng hoạt động. Hãy vận dụng trực giác và chuyên môn trong lĩnh vực của bạn để **tùy chỉnh thêm các kỹ thuật** . Chẳng hạn, hãy xác định _các tính cách đặc thù theo lĩnh vực_ trong prompt hệ thống, hoặc sử dụng _các mẫu đặc thù theo lĩnh vực_ trong prompt người dùng. Cung cấp nội dung thứ cấp phản ánh bối cảnh đặc thù của lĩnh vực, hoặc sử dụng _các gợi ý và ví dụ đặc thù theo lĩnh vực_ để hướng mô hình đến những cách sử dụng quen thuộc.

2. **Hiểu biết về mô hình là điều quan trọng.** Ta biết rằng về bản chất, các mô hình có tính ngẫu nhiên. Tuy nhiên, các bản triển khai mô hình cũng có thể khác nhau về tập dữ liệu huấn luyện được sử dụng (kiến thức được huấn luyện trước), các khả năng được cung cấp (ví dụ: thông qua API hoặc SDK) và loại nội dung mà chúng được tối ưu hóa để xử lý (ví dụ: mã, hình ảnh hoặc văn bản). Hãy tìm hiểu ưu điểm và hạn chế của mô hình bạn đang sử dụng, rồi vận dụng hiểu biết đó để _ưu tiên các tác vụ_ hoặc xây dựng _các mẫu được tùy chỉnh_ để tối ưu hóa cho khả năng của mô hình.

3. **Lặp lại và xác thực là điều quan trọng.** Các mô hình đang phát triển nhanh chóng, và các kỹ thuật thiết kế prompt cũng vậy. Là chuyên gia trong lĩnh vực, bạn có thể có thêm bối cảnh hoặc tiêu chí cho _ứng dụng cụ thể của_ mình mà cộng đồng rộng lớn hơn không nhất thiết áp dụng được. Hãy dùng các công cụ và kỹ thuật thiết kế prompt để khởi đầu việc xây dựng prompt, sau đó lặp lại và xác thực kết quả bằng trực giác và chuyên môn trong lĩnh vực của bạn. Ghi lại những điều đã đúc kết và tạo một **cơ sở tri thức** (ví dụ: thư viện prompt) để người khác có thể dùng làm cơ sở mới, giúp lặp lại nhanh hơn trong tương lai.

## Các phương pháp hay nhất

Bây giờ, hãy cùng xem các phương pháp hay nhất phổ biến được khuyến nghị bởi những người thực hành [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) và [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Điều gì                              | Tại sao                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Đánh giá các mô hình mới nhất.       | Các thế hệ mô hình mới có thể có tính năng và chất lượng tốt hơn — nhưng cũng có thể tốn kém hơn. Hãy đánh giá tác động của chúng rồi quyết định có chuyển đổi hay không.                                                                                |
| Tách biệt hướng dẫn và ngữ cảnh   | Kiểm tra xem/nhà cung cấp mô hình của bạn có định nghĩa _dấu phân cách_ để phân biệt rõ hơn giữa hướng dẫn, nội dung chính và nội dung thứ cấp hay không. Điều này có thể giúp mô hình gán trọng số cho các token chính xác hơn.                                                         |
| Cụ thể và rõ ràng             | Cung cấp thêm chi tiết về ngữ cảnh, kết quả mong muốn, độ dài, định dạng, phong cách, v.v. Điều này sẽ cải thiện cả chất lượng lẫn tính nhất quán của phản hồi. Lưu các công thức prompt thành những mẫu có thể tái sử dụng.                                                          |
| Mô tả chi tiết, dùng ví dụ      | Mô hình có thể phản hồi tốt hơn với cách tiếp cận “làm mẫu và giải thích”. Hãy bắt đầu bằng `zero-shot` cách đưa ra chỉ dẫn (nhưng không có ví dụ) rồi thử `few-shot` cách tinh chỉnh bằng việc cung cấp một vài ví dụ về đầu ra mong muốn. Hãy dùng phép loại suy. |
| Dùng gợi ý để khởi đầu phần hoàn thành | Hướng mô hình đến kết quả mong muốn bằng cách cung cấp một số từ hoặc cụm từ dẫn dắt để mô hình dùng làm điểm bắt đầu cho phản hồi.                                                                                                               |
| Nhấn mạnh lại                       | Đôi khi bạn có thể cần lặp lại yêu cầu với mô hình. Hãy đưa ra hướng dẫn trước và sau nội dung chính, dùng hướng dẫn kèm gợi ý, v.v. Lặp lại và xác thực để xem cách nào hiệu quả.                                                         |
| Thứ tự rất quan trọng                     | Thứ tự trình bày thông tin cho mô hình có thể ảnh hưởng đến đầu ra, ngay cả trong các ví dụ học tập, do thiên kiến gần đây. Hãy thử các lựa chọn khác nhau để xem cách nào hiệu quả nhất.                                                               |
| Cho mô hình một “lối thoát”           | Hãy cung cấp cho mô hình một _phương án dự phòng_ — một phản hồi hoàn tất mà mô hình có thể đưa ra nếu vì lý do nào đó không thể hoàn thành tác vụ. Điều này có thể giảm khả năng mô hình tạo ra phản hồi sai lệch hoặc bịa đặt.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Cũng như mọi phương pháp hay nhất khác, hãy nhớ rằng _hiệu quả thực tế có thể khác nhau_ tùy thuộc vào mô hình, tác vụ và lĩnh vực. Hãy dùng những gợi ý này làm điểm khởi đầu, rồi lặp lại để tìm ra cách phù hợp nhất với bạn. Liên tục đánh giá lại quy trình thiết kế prompt khi có mô hình và công cụ mới, chú trọng khả năng mở rộng quy trình và chất lượng phản hồi.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Bài tập

Xin chúc mừng! Bạn đã học đến cuối bài! Đã đến lúc thử áp dụng một số khái niệm và kỹ thuật đó với các ví dụ thực tế!

Trong bài tập này, chúng ta sẽ dùng một Jupyter Notebook với các bài thực hành tương tác. Bạn cũng có thể bổ sung các ô Markdown và Code của riêng mình vào Notebook để tự khám phá ý tưởng và kỹ thuật.

### Để bắt đầu, hãy tạo một bản fork của repo, sau đó

- (Được khuyến nghị) Khởi chạy GitHub Codespaces
- (Hoặc) Sao chép repo về thiết bị của bạn và sử dụng với Docker Desktop
- (Hoặc) Mở Notebook bằng môi trường chạy Notebook bạn muốn.

### Tiếp theo, hãy cấu hình các biến môi trường

- Sao chép `.env.copy` tệp trong thư mục gốc của repo sang `.env` rồi điền `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` và `AZURE_OPENAI_DEPLOYMENT` các giá trị. Quay lại mục [Learning Sandbox](#learning-sandbox) để tìm hiểu cách thực hiện.

### Tiếp theo, mở Jupyter Notebook

- Chọn kernel chạy. Nếu dùng tùy chọn 1 hoặc 2, hãy chọn **Python (khóa học GenAI)**, kernel Python 3.14.11 do dev container cung cấp.

Bạn đã sẵn sàng chạy các bài thực hành. Lưu ý rằng ở đây không có _đúng hay sai_ — chỉ có việc khám phá các lựa chọn bằng cách thử và sai, đồng thời hình thành trực giác về điều gì hiệu quả với một mô hình và lĩnh vực ứng dụng nhất định.

_Vì vậy, bài học này không có phần Giải pháp mã. Thay vào đó, Notebook có các ô Markdown mang tiêu đề “Giải pháp của tôi:” để minh họa một đầu ra mẫu làm tài liệu tham khảo._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Kiểm tra kiến thức

Trong các lựa chọn sau, prompt nào là một prompt tốt và tuân theo một số phương pháp hay nhất hợp lý?

1. Cho tôi xem hình ảnh một chiếc xe màu đỏ
2. Cho tôi xem hình ảnh một chiếc xe Volvo XC90 màu đỏ đang đỗ bên vách đá lúc hoàng hôn
3. Cho tôi xem hình ảnh một chiếc xe Volvo XC90 màu đỏ

Đáp án: 2, đây là prompt tốt nhất vì cung cấp chi tiết về “điều gì” và nêu cụ thể (không phải chiếc xe bất kỳ mà là một hãng và mẫu xe cụ thể) đồng thời cũng mô tả bối cảnh tổng thể. Lựa chọn 3 tốt thứ hai vì cũng có nhiều mô tả.

## 🚀 Thử thách

Hãy thử áp dụng kỹ thuật “gợi ý” với prompt: Hoàn thành câu “Cho tôi xem hình ảnh một chiếc xe màu đỏ của hãng Volvo và ”. Mô hình trả lời thế nào, và bạn sẽ cải thiện prompt ra sao?

## Làm tốt lắm! Tiếp tục học tập

Muốn tìm hiểu thêm về các khái niệm thiết kế prompt khác? Hãy truy cập [trang học tập tiếp theo](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tìm thêm những tài nguyên hữu ích về chủ đề này.

Hãy chuyển sang Bài học 5, nơi chúng ta sẽ tìm hiểu [các kỹ thuật viết prompt nâng cao](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->