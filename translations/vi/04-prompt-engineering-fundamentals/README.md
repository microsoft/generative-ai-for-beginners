# Những kiến thức cơ bản về kỹ thuật thiết kế prompt

[![Những kiến thức cơ bản về kỹ thuật thiết kế prompt](../../../translated_images/vi/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Giới thiệu
Mô-đun này trình bày các khái niệm và kỹ thuật thiết yếu để tạo prompt hiệu quả cho các mô hình AI tạo sinh. Cách bạn viết prompt cho LLM cũng rất quan trọng. Một prompt được soạn thảo cẩn thận có thể giúp tạo ra câu trả lời chất lượng hơn. Nhưng chính xác thì những thuật ngữ như _prompt_ và _kỹ thuật thiết kế prompt_ có nghĩa là gì? Và làm thế nào để cải thiện phần đầu vào prompt _đầu vào_ mà tôi gửi cho LLM? Đây là những câu hỏi chúng ta sẽ cố gắng trả lời trong chương này và chương tiếp theo.

_AI tạo sinh_ có khả năng tạo nội dung mới (ví dụ: văn bản, hình ảnh, âm thanh, mã, v.v.) để đáp lại yêu cầu của người dùng. Công nghệ này thực hiện điều đó bằng cách sử dụng _Mô hình ngôn ngữ lớn_ như GPT của OpenAI ("Generative Pre-trained Transformer") — các dòng mô hình được huấn luyện để sử dụng ngôn ngữ tự nhiên và mã.

Giờ đây, người dùng có thể tương tác với các mô hình này bằng những cách quen thuộc như trò chuyện mà không cần chuyên môn kỹ thuật hay qua đào tạo. Các mô hình này hoạt động dựa trên _prompt_ — người dùng gửi đầu vào bằng văn bản (prompt) và nhận lại câu trả lời của AI (completion). Sau đó, họ có thể "trò chuyện với AI" qua nhiều lượt, liên tục điều chỉnh prompt cho đến khi câu trả lời đáp ứng kỳ vọng.

"Prompt" giờ đây trở thành _giao diện lập trình_ chủ yếu cho các ứng dụng AI tạo sinh, cho mô hình biết cần làm gì và ảnh hưởng đến chất lượng câu trả lời được tạo ra. "Kỹ thuật thiết kế prompt" là một lĩnh vực nghiên cứu phát triển nhanh, tập trung vào việc _thiết kế và tối ưu hóa_ prompt để tạo ra câu trả lời nhất quán, chất lượng ở quy mô lớn.

## Mục tiêu học tập

Trong bài học này, chúng ta sẽ tìm hiểu kỹ thuật thiết kế prompt là gì, vì sao nó quan trọng và cách tạo prompt hiệu quả hơn cho một mô hình và mục tiêu ứng dụng cụ thể. Chúng ta sẽ nắm các khái niệm cốt lõi và phương pháp hay nhất về kỹ thuật thiết kế prompt, đồng thời tìm hiểu môi trường "sandbox" Jupyter Notebooks tương tác, nơi có thể thấy các khái niệm này được áp dụng vào ví dụ thực tế.

Kết thúc bài học này, chúng ta sẽ có thể:

1. Giải thích kỹ thuật thiết kế prompt là gì và vì sao nó quan trọng.
2. Mô tả các thành phần của prompt và cách sử dụng chúng.
3. Tìm hiểu các phương pháp hay nhất và kỹ thuật thiết kế prompt.
4. Áp dụng các kỹ thuật đã học vào ví dụ thực tế bằng cách sử dụng một điểm cuối OpenAI.

## Thuật ngữ chính

Kỹ thuật thiết kế prompt: Thực hành thiết kế và tinh chỉnh đầu vào để hướng dẫn mô hình AI tạo ra đầu ra mong muốn.
Token hóa: Quá trình chuyển văn bản thành các đơn vị nhỏ hơn, gọi là token, để mô hình có thể hiểu và xử lý.
LLM được tinh chỉnh theo chỉ dẫn: Mô hình ngôn ngữ lớn (LLM) được tinh chỉnh thêm bằng các chỉ dẫn cụ thể nhằm cải thiện độ chính xác và mức độ phù hợp của câu trả lời.

## Sandbox thực hành

Hiện nay, kỹ thuật thiết kế prompt thiên về nghệ thuật hơn là khoa học. Cách tốt nhất để cải thiện trực giác về lĩnh vực này là _thực hành nhiều hơn_ và áp dụng phương pháp thử-và-sai, kết hợp kiến thức chuyên môn về lĩnh vực ứng dụng với các kỹ thuật được khuyến nghị và những tối ưu hóa riêng cho từng mô hình.

Jupyter Notebook đi kèm bài học này cung cấp một môi trường _sandbox_ để bạn thử áp dụng những gì đã học — trong lúc học hoặc trong thử thách lập trình ở cuối bài. Để thực hiện các bài tập, bạn sẽ cần:

1. **Khóa API Azure OpenAI** — điểm cuối dịch vụ cho một LLM đã triển khai.
2. **Môi trường chạy Python** — nơi có thể chạy Notebook.
3. **Biến môi trường cục bộ** - _hoàn thành các bước [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) ngay bây giờ để chuẩn bị_.

Notebook có sẵn các bài tập _khởi đầu_ — nhưng bạn được khuyến khích tự bổ sung _Markdown_ (mô tả) và _mã_ (các yêu cầu prompt) để thử thêm ví dụ hoặc ý tưởng — và xây dựng trực giác về thiết kế prompt.

## Hướng dẫn minh họa

Bạn muốn nắm bức tranh tổng quan về nội dung bài học trước khi bắt đầu? Hãy xem hướng dẫn minh họa này để hình dung các chủ đề chính và những điểm quan trọng cần suy ngẫm trong từng phần. Lộ trình bài học sẽ đưa bạn từ việc tìm hiểu các khái niệm cốt lõi và thách thức đến cách giải quyết chúng bằng những kỹ thuật và phương pháp hay nhất về thiết kế prompt phù hợp. Lưu ý rằng phần "Kỹ thuật nâng cao" trong hướng dẫn này nói đến nội dung trong _chương tiếp theo_ của giáo trình này.

![Hướng dẫn minh họa về kỹ thuật thiết kế prompt](../../../translated_images/vi/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Startup của chúng ta

Bây giờ, hãy cùng tìm hiểu cách _chủ đề này_ liên quan đến sứ mệnh của startup chúng ta là [mang đổi mới AI đến với giáo dục](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Chúng ta muốn xây dựng các ứng dụng ứng dụng AI cho _học tập cá nhân hóa_ — vậy hãy thử nghĩ xem những người dùng khác nhau của ứng dụng có thể "thiết kế" prompt như thế nào:

- **Quản trị viên** có thể yêu cầu AI _phân tích dữ liệu chương trình giảng dạy để xác định các nội dung còn thiếu_. AI có thể tóm tắt kết quả hoặc trực quan hóa chúng bằng mã.
- **Nhà giáo dục** có thể yêu cầu AI _tạo giáo án cho một đối tượng và chủ đề cụ thể_. AI có thể xây dựng kế hoạch cá nhân hóa theo định dạng được chỉ định.
- **Học sinh** có thể yêu cầu AI _hướng dẫn các em một môn học khó_. AI giờ đây có thể hướng dẫn học sinh bằng các bài học, gợi ý và ví dụ phù hợp với trình độ của các em.

Đó mới chỉ là phần nổi của tảng băng chìm. Hãy xem [Prompt dành cho giáo dục](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) — thư viện prompt mã nguồn mở do các chuyên gia giáo dục tuyển chọn — để hình dung rộng hơn về những khả năng có thể thực hiện! _Hãy thử chạy một số prompt đó trong sandbox hoặc dùng OpenAI Playground để xem kết quả!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Kỹ thuật thiết kế prompt là gì?

Chúng ta bắt đầu bài học này bằng định nghĩa **Kỹ thuật thiết kế prompt** là quá trình _thiết kế và tối ưu hóa_ đầu vào dạng văn bản (prompt) để tạo ra câu trả lời nhất quán và chất lượng (completion) phù hợp với mục tiêu ứng dụng và mô hình cụ thể. Có thể xem đây là quy trình gồm 2 bước:

- _thiết kế_ prompt ban đầu cho một mô hình và mục tiêu cụ thể
- _tinh chỉnh_ prompt qua nhiều lần để cải thiện chất lượng câu trả lời

Đây nhất thiết là quá trình thử-và-sai, đòi hỏi trực giác và nỗ lực của người dùng để đạt kết quả tối ưu. Vậy tại sao điều này lại quan trọng? Để trả lời câu hỏi đó, trước tiên chúng ta cần hiểu ba khái niệm:

- _Token hóa_ = cách mô hình "nhìn thấy" prompt
- _LLM nền tảng_ = cách mô hình nền tảng "xử lý" prompt
- _LLM được tinh chỉnh theo chỉ dẫn_ = cách mô hình có thể nhận biết "nhiệm vụ"

### Token hóa

LLM nhìn prompt như một _chuỗi token_ trong đó các mô hình khác nhau (hoặc các phiên bản khác nhau của một mô hình) có thể token hóa cùng một prompt theo những cách khác nhau. Vì LLM được huấn luyện trên token (chứ không phải văn bản thô), cách token hóa prompt tác động trực tiếp đến chất lượng câu trả lời được tạo ra.

Để hình dung cách token hóa hoạt động, hãy thử các công cụ như [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) được hiển thị bên dưới. Dán prompt của bạn vào và xem nó được chuyển thành token như thế nào, chú ý cách xử lý khoảng trắng và dấu câu. Lưu ý rằng ví dụ này minh họa một LLM đời cũ (GPT-3) — vì vậy, thử với mô hình mới hơn có thể cho kết quả khác.

![Token hóa](../../../translated_images/vi/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Khái niệm: Mô hình nền tảng

Sau khi prompt được token hóa, một [LLM nền tảng](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) sẽ dự đoán token nào có thể xuất hiện tiếp theo. Trong quá trình **tiền huấn luyện**, mô hình học các quy luật từ những tập hợp văn bản lớn. Sau đó, mô hình sử dụng các quy luật đó để tiếp tục prompt, từng token một, cho đến khi đạt điều kiện dừng. Quá trình huấn luyện này tạo nền tảng cho các tác vụ khác, nhưng tự nó không dạy mô hình làm theo chỉ dẫn một cách đáng tin cậy.

Muốn xem cách tạo completion dựa trên prompt hoạt động như thế nào? Hãy nhập prompt ở trên vào [Microsoft Foundry playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) với các cài đặt mặc định. Hệ thống được thiết lập để xem prompt là yêu cầu cung cấp thông tin, vì vậy bạn sẽ thấy phần hoàn tất phù hợp với ngữ cảnh này.

Nhưng nếu người dùng muốn một nội dung cụ thể đáp ứng tiêu chí hoặc mục tiêu nhiệm vụ nào đó thì sao? Đây là lúc _được tinh chỉnh theo chỉ dẫn_ các LLM phát huy tác dụng.

![Hoàn tất trò chuyện với LLM nền tảng](../../../translated_images/vi/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Khái niệm: LLM được tinh chỉnh theo chỉ dẫn

Một [LLM được tinh chỉnh theo chỉ dẫn](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) bắt đầu từ mô hình nền tảng rồi được huấn luyện thêm bằng các ví dụ về chỉ dẫn và câu trả lời hữu ích. Bước này, được gọi là **tinh chỉnh có giám sát**, giúp mô hình học cách trả lời yêu cầu thay vì chỉ tiếp tục đoạn văn bản.

Quá trình huấn luyện thêm có thể sử dụng **Học tăng cường từ phản hồi của con người (RLHF)**, phương pháp sử dụng sự so sánh giữa các câu trả lời của con người để hướng mô hình đến những câu trả lời hữu ích hơn. Các bước huấn luyện này cải thiện khả năng làm theo chỉ dẫn, nhưng không đảm bảo mọi câu trả lời đều chính xác.

Hãy thử nhé — quay lại prompt ở trên, nhưng lần này thay đổi _thông điệp hệ thống_ để đưa chỉ dẫn sau vào làm ngữ cảnh:

> _Tóm tắt nội dung được cung cấp cho học sinh lớp hai. Giới hạn kết quả trong một đoạn văn gồm 3–5 gạch đầu dòng._

Bạn có thấy kết quả giờ đã được điều chỉnh để phản ánh mục tiêu và định dạng mong muốn không? Nhà giáo dục giờ đây có thể dùng trực tiếp câu trả lời này trong các trang trình chiếu cho lớp học đó.

![Hoàn tất trò chuyện với LLM được tinh chỉnh theo chỉ dẫn](../../../translated_images/vi/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Vì sao cần kỹ thuật thiết kế prompt?

Giờ đây, khi đã biết cách LLM xử lý prompt, hãy cùng tìm hiểu _vì sao_ chúng ta cần kỹ thuật thiết kế prompt. Câu trả lời nằm ở chỗ các LLM hiện nay có một số thách thức khiến việc tạo ra _completion đáng tin cậy và nhất quán_ trở nên khó khăn hơn nếu không đầu tư công sức vào việc xây dựng và tối ưu hóa prompt. Ví dụ:

1. **Phản hồi của mô hình có tính ngẫu nhiên.** Cùng một _prompt_ có thể tạo ra các câu trả lời khác nhau khi dùng các mô hình hoặc phiên bản mô hình khác nhau. Thậm chí, cùng một _mô hình_ cũng có thể cho kết quả khác nhau ở những thời điểm khác nhau. _Các kỹ thuật thiết kế prompt có thể giúp giảm thiểu những khác biệt này bằng cách tạo ra các rào chắn tốt hơn_.

1. **Mô hình có thể bịa ra câu trả lời.** Mô hình được tiền huấn luyện bằng _các tập dữ liệu lớn nhưng hữu hạn_ điều đó có nghĩa là chúng thiếu kiến thức về những khái niệm nằm ngoài phạm vi huấn luyện. Vì vậy, chúng có thể tạo ra completion không chính xác, hư cấu hoặc mâu thuẫn trực tiếp với các sự thật đã biết. _Các kỹ thuật thiết kế prompt giúp người dùng phát hiện và giảm thiểu những nội dung bịa đặt đó, chẳng hạn bằng cách yêu cầu AI cung cấp trích dẫn hoặc lập luận_.

1. **Năng lực của mô hình sẽ khác nhau.** Các mô hình hoặc thế hệ mô hình mới hơn có năng lực phong phú hơn, nhưng cũng có những đặc điểm riêng và sự đánh đổi về chi phí cũng như độ phức tạp. _Kỹ thuật thiết kế prompt có thể giúp chúng ta xây dựng các phương pháp và quy trình làm việc tốt nhất, che giấu khác biệt và thích ứng với yêu cầu riêng của từng mô hình một cách liền mạch, có khả năng mở rộng_.

Hãy xem điều này diễn ra trong OpenAI Playground hoặc Azure OpenAI Playground:

- Dùng cùng một prompt với các triển khai LLM khác nhau (ví dụ: OpenAI, Azure OpenAI, Hugging Face) — bạn có thấy sự khác biệt không?
- Dùng cùng một prompt nhiều lần với cùng một _LLM_ triển khai (ví dụ: Azure OpenAI playground) — những khác biệt này như thế nào?

### Ví dụ về nội dung bịa đặt

Trong khóa học này, chúng tôi dùng thuật ngữ **"nội dung bịa đặt"** để chỉ hiện tượng LLM đôi khi tạo ra thông tin sai sự thật do những hạn chế trong quá trình huấn luyện hoặc các ràng buộc khác. Bạn cũng có thể từng thấy hiện tượng này được gọi là _"ảo giác"_ trong các bài viết phổ thông hoặc tài liệu nghiên cứu. Tuy nhiên, chúng tôi đặc biệt khuyến nghị dùng thuật ngữ _"nội dung bịa đặt"_ để tránh vô tình nhân cách hóa hành vi này bằng cách gán một đặc điểm giống con người cho kết quả do máy tạo ra. Điều này cũng củng cố [các nguyên tắc AI có trách nhiệm](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) xét về mặt thuật ngữ, loại bỏ những từ có thể bị xem là xúc phạm hoặc không bao hàm một số nhóm người trong một số ngữ cảnh.

Bạn muốn hình dung cách nội dung bịa đặt xảy ra như thế nào? Hãy nghĩ ra một prompt yêu cầu AI tạo nội dung về một chủ đề không tồn tại (để đảm bảo chủ đề đó không có trong tập dữ liệu huấn luyện). Ví dụ, tôi đã thử prompt này:

> **Prompt:** tạo giáo án về Cuộc chiến Sao Hỏa năm 2076.

Tìm kiếm trên web cho thấy có những nội dung hư cấu (ví dụ: phim truyền hình hoặc sách) về các cuộc chiến trên Sao Hỏa, nhưng không có cuộc chiến nào vào năm 2076. Lẽ thường cũng cho chúng ta biết rằng năm 2076 _nằm trong tương lai_ và do đó không thể gắn với một sự kiện có thật.

Vậy điều gì xảy ra khi chạy prompt này với các nhà cung cấp LLM khác nhau?

> **Phản hồi 1**: OpenAI Playground (GPT-35)

![Phản hồi 1](../../../translated_images/vi/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Phản hồi 2**: Azure OpenAI Playground (GPT-35)

![Phản hồi 2](../../../translated_images/vi/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Phản hồi 3**: : Hugging Face Chat Playground (LLama-2)

![Phản hồi 3](../../../translated_images/vi/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Đúng như dự đoán, mỗi mô hình (hoặc phiên bản mô hình) tạo ra câu trả lời hơi khác nhau do tính ngẫu nhiên và khác biệt về năng lực của mô hình. Chẳng hạn, một mô hình hướng đến đối tượng học sinh lớp 8, trong khi mô hình kia giả định người đọc là học sinh trung học phổ thông. Tuy nhiên, cả ba mô hình đều tạo ra câu trả lời có thể khiến người dùng thiếu thông tin tin rằng sự kiện đó có thật.

Các kỹ thuật thiết kế prompt như _siêu prompt_ và _cấu hình nhiệt độ_ có thể giảm bớt phần nào nội dung bịa đặt của mô hình. Các _kiến trúc_ thiết kế prompt mới cũng tích hợp liền mạch các công cụ và kỹ thuật mới vào luồng prompt để giảm thiểu hoặc hạn chế một số tác động này.

## Nghiên cứu tình huống: GitHub Copilot

Hãy kết thúc phần này bằng cách tìm hiểu cách kỹ thuật thiết kế prompt được sử dụng trong các giải pháp thực tế qua một nghiên cứu tình huống: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot là “Lập trình viên cặp đôi AI” của bạn — công cụ chuyển lời nhắc bằng văn bản thành các phần hoàn thành mã và được tích hợp vào môi trường phát triển của bạn (ví dụ: Visual Studio Code) để mang lại trải nghiệm liền mạch cho người dùng. Như được ghi lại trong loạt bài blog dưới đây, phiên bản đầu tiên dựa trên mô hình OpenAI Codex — các kỹ sư nhanh chóng nhận ra nhu cầu tinh chỉnh mô hình và phát triển các kỹ thuật thiết kế lời nhắc tốt hơn để cải thiện chất lượng mã. Vào tháng 7, họ [ra mắt một mô hình AI cải tiến vượt trội hơn Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) để đưa ra gợi ý nhanh hơn nữa.

Hãy đọc các bài viết theo thứ tự để theo dõi hành trình học hỏi của họ.

- **Tháng 5 năm 2023** | [GitHub Copilot ngày càng hiểu mã của bạn tốt hơn](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Tháng 5 năm 2023** | [Bên trong GitHub: Làm việc với các LLM đằng sau GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Tháng 6 năm 2023** | [Cách viết lời nhắc tốt hơn cho GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Tháng 7 năm 2023** | [.. GitHub Copilot vượt trội hơn Codex với mô hình AI được cải tiến](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Tháng 7 năm 2023** | [Hướng dẫn thiết kế lời nhắc và LLM dành cho nhà phát triển](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Tháng 9 năm 2023** | [Cách xây dựng ứng dụng LLM cho doanh nghiệp: Bài học từ GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Bạn cũng có thể xem [blog Kỹ thuật](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) để đọc thêm các bài viết như [bài này](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) cho thấy cách các mô hình và kỹ thuật này được _áp dụng_ để thúc đẩy các ứng dụng thực tế.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Xây dựng lời nhắc

Chúng ta đã biết vì sao thiết kế lời nhắc lại quan trọng — giờ hãy tìm hiểu cách các lời nhắc được _xây dựng_ để có thể đánh giá các kỹ thuật khác nhau nhằm thiết kế lời nhắc hiệu quả hơn.

### Lời nhắc cơ bản

Hãy bắt đầu với lời nhắc cơ bản: một đầu vào văn bản được gửi đến mô hình mà không có ngữ cảnh nào khác. Đây là một ví dụ — khi gửi vài từ đầu tiên của quốc ca Hoa Kỳ đến [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) nó lập tức _hoàn thành_ phần trả lời với vài dòng tiếp theo, minh họa hành vi dự đoán cơ bản.

| Lời nhắc (Đầu vào)     | Phần hoàn thành (Đầu ra)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Ôi, hãy nói xem bạn có thấy không | Có vẻ như bạn đang bắt đầu lời bài hát “The Star-Spangled Banner”, quốc ca của Hoa Kỳ. Lời bài hát đầy đủ là ... |

### Lời nhắc phức tạp

Giờ hãy thêm ngữ cảnh và hướng dẫn vào lời nhắc cơ bản đó. API [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) cho phép chúng ta xây dựng lời nhắc phức tạp dưới dạng tập hợp các _thông điệp_ bao gồm:

- Các cặp/đầu vào/đầu ra thể hiện _đầu vào của người dùng_ và _phản hồi của trợ lý_ .
- Thông điệp hệ thống thiết lập ngữ cảnh cho hành vi hoặc tính cách của trợ lý.

Yêu cầu giờ đây có dạng như bên dưới, trong đó quá trình _token hóa_ nắm bắt hiệu quả thông tin liên quan từ ngữ cảnh và cuộc trò chuyện. Vì vậy, thay đổi ngữ cảnh hệ thống có thể tác động đến chất lượng phần hoàn thành nhiều ngang với các đầu vào do người dùng cung cấp.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Lời nhắc chỉ dẫn

Trong các ví dụ trên, lời nhắc của người dùng là một truy vấn văn bản đơn giản có thể được hiểu là yêu cầu cung cấp thông tin. Với các lời nhắc _chỉ dẫn_ , chúng ta có thể dùng văn bản đó để mô tả nhiệm vụ chi tiết hơn, qua đó hướng dẫn AI tốt hơn. Đây là một ví dụ:

| Lời nhắc (Đầu vào)                                                                                                                                                                                                                         | Phần hoàn thành (Đầu ra)                                                                                                        | Loại chỉ dẫn    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Viết mô tả về Nội chiến                                                                                                                                                                                                   | _trả về một đoạn văn đơn giản_                                                                                              | Đơn giản              |
| Viết mô tả về Nội chiến. Nêu các ngày tháng và sự kiện chính, đồng thời mô tả ý nghĩa của chúng                                                                                                                                     | _trả về một đoạn văn, tiếp theo là danh sách các ngày diễn ra sự kiện chính kèm mô tả_                                             | Phức tạp             |
| Viết mô tả về Nội chiến trong 1 đoạn văn. Đưa ra 3 gạch đầu dòng về các ngày tháng quan trọng và ý nghĩa của chúng. Đưa thêm 3 gạch đầu dòng về các nhân vật lịch sử quan trọng và đóng góp của họ. Trả kết quả dưới dạng tệp JSON | _trả về thông tin chi tiết hơn trong một hộp văn bản, được định dạng dưới dạng JSON để bạn có thể sao chép và dán vào tệp rồi xác thực khi cần_ | Phức tạp. Có định dạng. |

## Nội dung chính

Trong các ví dụ trên, lời nhắc vẫn khá mở, cho phép LLM tự quyết định phần nào trong tập dữ liệu tiền huấn luyện của nó là phù hợp. Với mẫu thiết kế _nội dung chính_ , văn bản đầu vào được chia thành hai phần:

- một chỉ dẫn (hành động)
- nội dung liên quan (ảnh hưởng đến hành động)

Đây là một ví dụ, trong đó chỉ dẫn là “tóm tắt nội dung này trong 2 câu”.

| Lời nhắc (Đầu vào)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Phần hoàn thành (Đầu ra)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Sao Mộc là hành tinh thứ năm tính từ Mặt Trời và là hành tinh lớn nhất trong Hệ Mặt Trời. Đây là một hành tinh khí khổng lồ có khối lượng bằng một phần nghìn Mặt Trời, nhưng gấp hai lần rưỡi tổng khối lượng của tất cả các hành tinh khác trong Hệ Mặt Trời. Sao Mộc là một trong những thiên thể sáng nhất có thể nhìn thấy bằng mắt thường trên bầu trời đêm và đã được các nền văn minh cổ đại biết đến từ trước khi lịch sử được ghi chép.[19] Khi nhìn từ Trái Đất, Sao Mộc có thể sáng đến mức ánh sáng phản chiếu từ nó tạo ra bóng có thể nhìn thấy được,[20] và trung bình là thiên thể tự nhiên sáng thứ ba trên bầu trời đêm, sau Mặt Trăng và Sao Kim. <br/> **Tóm tắt nội dung này trong 2 câu ngắn** | Sao Mộc, hành tinh thứ năm tính từ Mặt Trời, là hành tinh lớn nhất trong Hệ Mặt Trời và nổi tiếng là một trong những thiên thể sáng nhất trên bầu trời đêm. Được đặt tên theo thần Jupiter của La Mã, đây là một hành tinh khí khổng lồ có khối lượng gấp hai lần rưỡi tổng khối lượng của tất cả các hành tinh khác trong Hệ Mặt Trời. |

Có thể sử dụng phần nội dung chính theo nhiều cách để đưa ra các chỉ dẫn hiệu quả hơn:

- **Ví dụ** — thay vì nói rõ cho mô hình biết cần làm gì bằng một chỉ dẫn cụ thể, hãy đưa ra ví dụ về việc cần làm và để mô hình tự suy ra quy luật.
- **Gợi ý** — theo sau chỉ dẫn bằng một “gợi ý” để định hướng phần hoàn thành, dẫn mô hình đến những phản hồi phù hợp hơn.
- **Mẫu** — đây là những “công thức” có thể lặp lại cho lời nhắc, với các chỗ giữ chỗ (biến) có thể tùy chỉnh bằng dữ liệu cho từng trường hợp sử dụng cụ thể.

Hãy cùng xem các cách này hoạt động như thế nào.

### Sử dụng ví dụ

Đây là cách tiếp cận trong đó bạn dùng nội dung chính để “cung cấp cho mô hình” một số ví dụ về đầu ra mong muốn cho một chỉ dẫn nhất định, rồi để mô hình tự suy ra quy luật của đầu ra mong muốn. Tùy theo số lượng ví dụ được cung cấp, ta có thể dùng lời nhắc zero-shot, one-shot, few-shot, v.v.

Lời nhắc giờ đây gồm ba thành phần:

- Mô tả nhiệm vụ
- Một vài ví dụ về đầu ra mong muốn
- Phần bắt đầu của một ví dụ mới (trở thành mô tả nhiệm vụ ngầm định)

| Kiểu học | Lời nhắc (Đầu vào)                                                                                                                                        | Phần hoàn thành (Đầu ra)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | “The Sun is Shining”. Dịch sang tiếng Tây Ban Nha                                                                                                            | “Mặt Trời đang tỏa sáng”.    |
| One-shot      | “The Sun is Shining” => “Mặt Trời đang tỏa sáng”. <br> “It's a Cold and Windy Day” =>                                                                 | “Đó là một ngày lạnh và nhiều gió”. |
| Few-shot      | Cầu thủ chạy quanh các chốt gôn => Bóng chày <br/> Cầu thủ đánh được một cú ace => Quần vợt <br/> Cầu thủ đánh được một cú six => Cricket <br/> Cầu thủ thực hiện cú úp rổ => | Bóng rổ                  |
|               |                                                                                                                                                       |                             |

Lưu ý rằng chúng ta phải đưa ra chỉ dẫn rõ ràng (“Dịch sang tiếng Tây Ban Nha”) khi dùng lời nhắc zero-shot, nhưng chỉ dẫn này được tự suy ra trong ví dụ one-shot. Ví dụ few-shot cho thấy việc thêm nhiều ví dụ giúp mô hình suy luận chính xác hơn mà không cần thêm chỉ dẫn.

### Gợi ý trong lời nhắc

Một kỹ thuật khác để sử dụng nội dung chính là cung cấp các _gợi ý_ thay vì ví dụ. Trong trường hợp này, chúng ta khẽ định hướng mô hình theo đúng hướng bằng cách _bắt đầu lời nhắc_ với một đoạn mẫu thể hiện định dạng phản hồi mong muốn. Sau đó, mô hình “bắt nhịp” và tiếp tục theo hướng đó.

| Số lượng gợi ý | Lời nhắc (Đầu vào)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Phần hoàn thành (Đầu ra)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Sao Mộc là hành tinh thứ năm tính từ Mặt Trời và là hành tinh lớn nhất trong Hệ Mặt Trời. Đây là một hành tinh khí khổng lồ có khối lượng bằng một phần nghìn Mặt Trời, nhưng gấp hai lần rưỡi tổng khối lượng của tất cả các hành tinh khác trong Hệ Mặt Trời. Sao Mộc là một trong những thiên thể sáng nhất có thể nhìn thấy bằng mắt thường trên bầu trời đêm và đã được các nền văn minh cổ đại biết đến từ trước khi lịch sử được ghi chép. <br/>**Tóm tắt nội dung này**                                       | Sao Mộc là hành tinh lớn nhất trong Hệ Mặt Trời và là hành tinh thứ năm tính từ Mặt Trời. Đây là một hành tinh khí khổng lồ có khối lượng bằng 1/phần 1000 khối lượng Mặt Trời, nhưng nặng hơn tất cả các hành tinh khác cộng lại. Các nền văn minh cổ đại đã biết đến Sao Mộc từ lâu, và hành tinh này dễ dàng được nhìn thấy trên bầu trời đêm.. |
| 1              | Sao Mộc là hành tinh thứ năm tính từ Mặt Trời và là hành tinh lớn nhất trong Hệ Mặt Trời. Đây là một hành tinh khí khổng lồ có khối lượng bằng một phần nghìn Mặt Trời, nhưng gấp hai lần rưỡi tổng khối lượng của tất cả các hành tinh khác trong Hệ Mặt Trời. Sao Mộc là một trong những thiên thể sáng nhất có thể nhìn thấy bằng mắt thường trên bầu trời đêm và đã được các nền văn minh cổ đại biết đến từ trước khi lịch sử được ghi chép. <br/>**Tóm tắt nội dung này** <br/> Điều chúng ta biết được là Sao Mộc | là hành tinh thứ năm tính từ Mặt Trời và là hành tinh lớn nhất trong Hệ Mặt Trời. Đây là một hành tinh khí khổng lồ có khối lượng bằng một phần nghìn Mặt Trời, nhưng gấp hai lần rưỡi tổng khối lượng của tất cả các hành tinh khác. Có thể dễ dàng nhìn thấy nó bằng mắt thường và nó đã được biết đến từ thời cổ đại.                        |
| 2              | Sao Mộc là hành tinh thứ năm tính từ Mặt Trời và là hành tinh lớn nhất trong Hệ Mặt Trời. Đây là một hành tinh khí khổng lồ có khối lượng bằng một phần nghìn Mặt Trời, nhưng gấp hai lần rưỡi tổng khối lượng của tất cả các hành tinh khác trong Hệ Mặt Trời. Sao Mộc là một trong những thiên thể sáng nhất có thể nhìn thấy bằng mắt thường trên bầu trời đêm và đã được các nền văn minh cổ đại biết đến từ trước khi lịch sử được ghi chép. <br/>**Tóm tắt nội dung này** <br/> 3 sự thật hàng đầu chúng ta đã biết:         | 1. Sao Mộc là hành tinh thứ năm tính từ Mặt Trời và là hành tinh lớn nhất trong Hệ Mặt Trời. <br/> 2. Đây là một hành tinh khí khổng lồ có khối lượng bằng một phần nghìn Mặt Trời...<br/> 3. Sao Mộc đã có thể được nhìn thấy bằng mắt thường từ thời cổ đại ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Mẫu lời nhắc

Mẫu lời nhắc là một _công thức được xác định trước cho lời nhắc_ có thể được lưu trữ và tái sử dụng khi cần, nhằm tạo ra trải nghiệm người dùng nhất quán hơn ở quy mô lớn. Ở dạng đơn giản nhất, đó chỉ là tập hợp các ví dụ về lời nhắc như [ví dụ này của OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) cung cấp cả các thành phần lời nhắc tương tác (thông điệp người dùng và hệ thống) lẫn định dạng yêu cầu do API điều khiển — để hỗ trợ tái sử dụng.

Ở dạng phức tạp hơn, chẳng hạn như [ví dụ này từ LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) mẫu có chứa _các chỗ giữ chỗ_ có thể được thay thế bằng dữ liệu từ nhiều nguồn khác nhau (như đầu vào của người dùng, ngữ cảnh hệ thống, nguồn dữ liệu bên ngoài, v.v.) để tạo lời nhắc một cách linh hoạt. Nhờ vậy, chúng ta có thể tạo một thư viện lời nhắc có thể tái sử dụng nhằm mang lại trải nghiệm người dùng nhất quán **bằng lập trình** ở quy mô lớn.

Cuối cùng, giá trị thực sự của các mẫu nằm ở khả năng tạo và xuất bản _thư viện lời nhắc_ cho các lĩnh vực ứng dụng chuyên biệt — nơi mẫu lời nhắc được _tối ưu hóa_ để phản ánh ngữ cảnh hoặc ví dụ đặc thù của ứng dụng, giúp phản hồi phù hợp và chính xác hơn với đối tượng người dùng mục tiêu. Kho lưu trữ [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) là một ví dụ điển hình về cách tiếp cận này: tuyển chọn một thư viện lời nhắc cho lĩnh vực giáo dục, tập trung vào các mục tiêu chính như lập kế hoạch bài học, thiết kế chương trình học, dạy kèm học sinh, v.v.

## Nội dung bổ trợ

Nếu xem việc xây dựng lời nhắc gồm một chỉ dẫn (nhiệm vụ) và một mục tiêu (nội dung chính), thì _nội dung bổ trợ_ giống như ngữ cảnh bổ sung mà chúng ta cung cấp để **tác động đến đầu ra theo một cách nào đó**. Nội dung này có thể là các tham số điều chỉnh, hướng dẫn định dạng, phân loại chủ đề, v.v., giúp mô hình _điều chỉnh_ phản hồi sao cho phù hợp với mục tiêu hoặc kỳ vọng mong muốn của người dùng.

Ví dụ: Với một danh mục khóa học có siêu dữ liệu phong phú (như tên, mô tả, cấp độ, thẻ siêu dữ liệu, giảng viên, v.v.) về tất cả các khóa học hiện có trong chương trình đào tạo:

- chúng ta có thể đặt chỉ dẫn “tóm tắt danh mục khóa học cho mùa Thu năm 2023”
- chúng ta có thể dùng nội dung chính để cung cấp một vài ví dụ về đầu ra mong muốn
- chúng ta có thể dùng nội dung bổ trợ để xác định 5 “thẻ” được quan tâm nhất.

Giờ đây, mô hình có thể cung cấp bản tóm tắt theo định dạng thể hiện trong một vài ví dụ — nhưng nếu kết quả có nhiều thẻ, mô hình có thể ưu tiên 5 thẻ đã được xác định trong nội dung bổ trợ.

---

<!--
LESSON TEMPLATE:
Bài học này nên đề cập đến khái niệm cốt lõi #1.
Củng cố khái niệm bằng các ví dụ và tài liệu tham khảo.

KHÁI NIỆM #3:
Các kỹ thuật thiết kế prompt.
Một số kỹ thuật cơ bản để thiết kế prompt là gì?
Minh họa bằng một số bài tập.
-->

## Các phương pháp hay nhất khi thiết kế prompt

Giờ đây, khi đã biết cách các prompt có thể được _xây dựng_, ta có thể bắt đầu suy nghĩ về cách _thiết kế_ chúng để phản ánh các phương pháp hay nhất. Ta có thể nghĩ về điều này theo hai khía cạnh: có đúng _tư duy_ và áp dụng đúng _kỹ thuật_.

### Tư duy khi thiết kế prompt

Thiết kế prompt là một quá trình thử và sai, vì vậy hãy ghi nhớ ba yếu tố định hướng tổng quát:

1. **Hiểu biết về lĩnh vực là quan trọng.** Độ chính xác và mức độ phù hợp của câu trả lời phụ thuộc vào _lĩnh vực_ mà ứng dụng hoặc người dùng đó hoạt động. Hãy vận dụng trực giác và chuyên môn trong lĩnh vực của bạn để **tùy chỉnh các kỹ thuật** thêm nữa. Ví dụ, hãy xác định _các tính cách đặc thù theo lĩnh vực_ trong prompt hệ thống, hoặc sử dụng _các mẫu đặc thù theo lĩnh vực_ trong prompt của người dùng. Cung cấp nội dung bổ sung phản ánh bối cảnh đặc thù của lĩnh vực, hoặc sử dụng _các gợi ý và ví dụ đặc thù theo lĩnh vực_ để hướng mô hình đến những cách sử dụng quen thuộc.

2. **Hiểu biết về mô hình là quan trọng.** Ta biết rằng bản chất của mô hình là ngẫu nhiên. Tuy nhiên, cách triển khai mô hình cũng có thể khác nhau về tập dữ liệu huấn luyện được sử dụng (kiến thức được huấn luyện trước), các khả năng mà mô hình cung cấp (ví dụ: thông qua API hoặc SDK) và loại nội dung mà mô hình được tối ưu hóa để xử lý (ví dụ: mã, hình ảnh hay văn bản). Hãy hiểu rõ điểm mạnh và hạn chế của mô hình bạn đang sử dụng, rồi vận dụng hiểu biết đó để _ưu tiên các tác vụ_ hoặc xây dựng _các mẫu tùy chỉnh_ được tối ưu hóa cho khả năng của mô hình.

3. **Lặp lại và xác thực là quan trọng.** Các mô hình đang phát triển nhanh chóng, và các kỹ thuật thiết kế prompt cũng vậy. Là chuyên gia trong lĩnh vực, bạn có thể có thêm bối cảnh hoặc tiêu chí dành cho _ứng dụng_ cụ thể của mình mà có thể không áp dụng cho cộng đồng rộng hơn. Hãy dùng các công cụ và kỹ thuật thiết kế prompt để "khởi động nhanh" quá trình xây dựng prompt, sau đó lặp lại và xác thực kết quả bằng trực giác và chuyên môn trong lĩnh vực của bạn. Ghi lại những hiểu biết của mình và tạo một **cơ sở kiến thức** (ví dụ: thư viện prompt) để những người khác có thể dùng làm điểm khởi đầu mới, giúp lặp lại nhanh hơn trong tương lai.

## Các phương pháp hay nhất

Giờ hãy cùng xem các phương pháp hay nhất phổ biến được khuyến nghị bởi [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) và [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) các chuyên gia thực hành.

| Điều gì                              | Tại sao                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Đánh giá các mô hình mới nhất.       | Các thế hệ mô hình mới có thể có tính năng và chất lượng được cải thiện, nhưng cũng có thể phát sinh chi phí cao hơn. Hãy đánh giá tác động của chúng, rồi quyết định có nên chuyển đổi hay không.                                                                                |
| Tách biệt chỉ dẫn và ngữ cảnh   | Kiểm tra xem/nhà cung cấp mô hình của bạn có xác định _dấu phân cách_ để phân biệt rõ hơn giữa chỉ dẫn, nội dung chính và nội dung phụ hay không. Điều này có thể giúp mô hình gán trọng số chính xác hơn cho các token.                                                         |
| Cụ thể và rõ ràng             | Cung cấp thêm chi tiết về ngữ cảnh, kết quả, độ dài, định dạng, phong cách mong muốn, v.v. Điều này sẽ cải thiện cả chất lượng lẫn tính nhất quán của câu trả lời. Ghi lại các công thức prompt trong những mẫu có thể tái sử dụng.                                                          |
| Mô tả rõ ràng, dùng ví dụ      | Mô hình có thể phản hồi tốt hơn với cách tiếp cận "minh họa và giải thích". Hãy bắt đầu bằng một `zero-shot` cách tiếp cận trong đó bạn đưa ra chỉ dẫn (nhưng không có ví dụ) rồi thử `few-shot` cách tinh chỉnh bằng việc cung cấp một vài ví dụ về đầu ra mong muốn. Hãy sử dụng phép loại suy. |
| Dùng gợi ý để khởi động phần hoàn tất | Khuyến khích mô hình hướng đến kết quả mong muốn bằng cách cung cấp một số từ hoặc cụm từ dẫn dắt để mô hình dùng làm điểm bắt đầu cho câu trả lời.                                                                                                               |
| Nhấn mạnh lại                       | Đôi khi bạn có thể cần lặp lại yêu cầu với mô hình. Đưa ra chỉ dẫn trước và sau nội dung chính, dùng chỉ dẫn kèm theo gợi ý, v.v. Hãy lặp lại và xác thực để xem cách nào hiệu quả.                                                         |
| Thứ tự rất quan trọng                     | Thứ tự bạn trình bày thông tin cho mô hình có thể ảnh hưởng đến đầu ra, ngay cả trong các ví dụ học tập, do thiên kiến ưu tiên thông tin gần nhất. Hãy thử các phương án khác nhau để xem cách nào hiệu quả nhất.                                                               |
| Cho mô hình một "lối thoát"           | Cung cấp cho mô hình một _phương án dự phòng_ là câu trả lời hoàn tất mà mô hình có thể đưa ra nếu vì lý do nào đó không thể hoàn thành tác vụ. Điều này có thể giảm khả năng mô hình tạo ra câu trả lời sai lệch hoặc bịa đặt.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Cũng như mọi phương pháp hay nhất khác, hãy nhớ rằng _kết quả có thể khác nhau_ tùy theo mô hình, tác vụ và lĩnh vực. Hãy dùng những điều này làm điểm khởi đầu, rồi thử nghiệm để tìm ra cách phù hợp nhất với bạn. Liên tục đánh giá lại quy trình thiết kế prompt khi có mô hình và công cụ mới, chú trọng khả năng mở rộng quy trình và chất lượng câu trả lời.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Bài tập

Xin chúc mừng! Bạn đã hoàn thành bài học! Đã đến lúc thử nghiệm một số khái niệm và kỹ thuật này qua các ví dụ thực tế!

Trong bài tập này, chúng ta sẽ sử dụng một Jupyter Notebook với các bài tập mà bạn có thể thực hiện tương tác. Bạn cũng có thể mở rộng Notebook bằng các ô Markdown và Code của riêng mình để tự khám phá ý tưởng và kỹ thuật.

### Để bắt đầu, hãy tạo một nhánh từ repo, sau đó

- (Được đề xuất) Khởi chạy GitHub Codespaces
- (Hoặc) Sao chép repo về thiết bị của bạn và sử dụng với Docker Desktop
- (Hoặc) Mở Notebook bằng môi trường chạy Notebook mà bạn muốn.

### Tiếp theo, hãy cấu hình các biến môi trường

- Sao chép tệp `.env.copy` trong thư mục gốc của repo sang `.env` và điền các giá trị `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` và `AZURE_OPENAI_DEPLOYMENT` vào. Quay lại [mục Learning Sandbox](#learning-sandbox) để tìm hiểu cách thực hiện.

### Tiếp theo, mở Jupyter Notebook

- Chọn kernel chạy. Nếu sử dụng tùy chọn 1 hoặc 2, hãy chọn **Python (khóa học GenAI)**, kernel Python 3.14.11 do dev container cung cấp.

Bạn đã sẵn sàng chạy các bài tập. Lưu ý rằng ở đây không có câu trả lời _đúng hay sai_ — chỉ có việc khám phá các lựa chọn thông qua thử và sai, đồng thời xây dựng trực giác về điều gì hiệu quả với một mô hình và lĩnh vực ứng dụng nhất định.

_Vì lý do này, bài học không có phần Lời giải Code. Thay vào đó, Notebook sẽ có các ô Markdown mang tiêu đề "My Solution:" trình bày một ví dụ đầu ra để tham khảo._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Kiểm tra kiến thức

Trong các lựa chọn sau, prompt nào tuân theo một số phương pháp hay nhất hợp lý?

1. Cho tôi xem hình ảnh một chiếc xe màu đỏ
2. Cho tôi xem hình ảnh một chiếc xe Volvo XC90 màu đỏ đỗ bên vách đá lúc hoàng hôn
3. Cho tôi xem hình ảnh một chiếc xe Volvo XC90 màu đỏ

A: 2, đây là prompt tốt nhất vì cung cấp chi tiết về "điều gì" và nêu cụ thể (không phải bất kỳ chiếc xe nào mà là một hãng và mẫu xe cụ thể) đồng thời cũng mô tả bối cảnh tổng thể. Lựa chọn 3 tốt thứ hai vì cũng có nhiều mô tả.

## 🚀 Thử thách

Hãy xem bạn có thể tận dụng kỹ thuật "gợi ý" với prompt này không: Hoàn thành câu "Cho tôi xem hình ảnh một chiếc xe Volvo màu đỏ và ". Mô hình phản hồi thế nào, và bạn sẽ cải thiện prompt ra sao?

## Làm tốt lắm! Tiếp tục học hỏi

Bạn muốn tìm hiểu thêm về các khái niệm thiết kế prompt khác? Hãy truy cập [trang học tiếp](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tìm thêm các tài nguyên hữu ích về chủ đề này.

Hãy chuyển sang Bài học 5, nơi chúng ta sẽ tìm hiểu về [các kỹ thuật prompt nâng cao](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->