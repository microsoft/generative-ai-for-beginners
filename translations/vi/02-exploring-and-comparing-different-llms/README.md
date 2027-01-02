# Khám phá và so sánh các mô hình LLM khác nhau

[![Khám phá và so sánh các mô hình LLM khác nhau](../../../translated_images/vi/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Nhấp vào hình ảnh phía trên để xem video của bài học này_

Trong bài học trước, chúng ta đã thấy AI tạo sinh đang thay đổi bối cảnh công nghệ như thế nào, các Mô hình ngôn ngữ lớn (LLM) hoạt động ra sao và một doanh nghiệp — chẳng hạn như công ty khởi nghiệp của chúng ta — có thể áp dụng chúng vào các trường hợp sử dụng và phát triển như thế nào! Trong chương này, chúng ta sẽ so sánh và đối chiếu các loại mô hình ngôn ngữ lớn khác nhau (LLM) để hiểu ưu và nhược điểm của chúng.

Bước tiếp theo trong hành trình của công ty khởi nghiệp là khám phá bối cảnh LLM hiện tại và tìm hiểu mô hình nào phù hợp với trường hợp sử dụng của chúng ta.

## Giới thiệu

Bài học này sẽ đề cập đến:

- Các loại LLM khác nhau trong bối cảnh hiện nay.
- Kiểm thử, lặp lại và so sánh các mô hình khác nhau cho trường hợp sử dụng của bạn trong Azure.
- Cách triển khai LLM.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Chọn mô hình phù hợp cho trường hợp sử dụng của bạn.
- Hiểu cách kiểm thử, lặp lại và cải thiện hiệu suất của mô hình.
- Biết cách các doanh nghiệp triển khai mô hình.

## Tìm hiểu các loại LLM khác nhau

LLM có thể được phân loại theo nhiều cách dựa trên kiến trúc, dữ liệu huấn luyện và trường hợp sử dụng. Hiểu được những khác biệt này sẽ giúp công ty khởi nghiệp của chúng ta chọn mô hình phù hợp cho từng tình huống, đồng thời hiểu cách kiểm thử, lặp lại và cải thiện hiệu suất.

Có nhiều loại mô hình LLM khác nhau; việc chọn mô hình nào phụ thuộc vào mục đích sử dụng, dữ liệu của bạn, mức chi phí bạn sẵn sàng trả và nhiều yếu tố khác.

Tùy thuộc vào việc bạn muốn sử dụng mô hình cho văn bản, âm thanh, video, tạo ảnh, v.v., bạn có thể chọn một loại mô hình khác nhau.

- **Nhận dạng âm thanh và giọng nói**. Các mô hình kiểu Whisper vẫn hữu ích cho mục đích nhận dạng giọng nói tổng quát, nhưng hiện nay những lựa chọn dùng trong môi trường sản xuất còn bao gồm các mô hình chuyển giọng nói thành văn bản mới hơn, chẳng hạn như `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, cùng các biến thể có khả năng phân tách người nói. Hãy đánh giá mức độ hỗ trợ ngôn ngữ, khả năng phân tách người nói, hỗ trợ thời gian thực, độ trễ và chi phí cho tình huống của bạn. Tìm hiểu thêm trong [tài liệu chuyển giọng nói thành văn bản của OpenAI](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Tạo ảnh**. DALL-E và Midjourney là những lựa chọn tạo ảnh nổi tiếng, nhưng các API tạo ảnh hiện tại của OpenAI chủ yếu sử dụng những mô hình GPT Image như `gpt-image-2`, trong khi Stable Diffusion, Imagen, Flux và các họ mô hình khác cũng là những lựa chọn phổ biến. Hãy so sánh mức độ tuân thủ câu lệnh, khả năng chỉnh sửa, kiểm soát phong cách, yêu cầu về an toàn và điều khoản cấp phép. Tìm hiểu thêm trong [hướng dẫn tạo ảnh của OpenAI](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) và Chương 9 của chương trình học này.

- **Tạo văn bản**. Các mô hình văn bản hiện nay bao gồm mô hình tiên tiến nhất, mô hình suy luận, mô hình nhỏ có độ trễ thấp và mô hình có trọng số mở. Những ví dụ hiện tại gồm các mô hình OpenAI GPT-5.x, Anthropic Claude 4.x, Google Gemini 3.x, Meta Llama 4 và Mistral. Đừng chỉ chọn dựa trên ngày phát hành hoặc giá; hãy so sánh chất lượng thực hiện tác vụ, độ trễ, cửa sổ ngữ cảnh, khả năng sử dụng công cụ, hành vi an toàn, khả năng cung cấp theo khu vực và tổng chi phí. Một nơi hữu ích để so sánh là [danh mục mô hình Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) để xem các mô hình có sẵn trên Azure.

- **Đa phương thức**. Nhiều mô hình hiện nay có thể xử lý nhiều loại dữ liệu chứ không chỉ văn bản. Một số mô hình nhận đầu vào là hình ảnh, âm thanh hoặc video; một số có thể gọi công cụ; và các mô hình chuyên biệt có thể tạo hình ảnh, âm thanh hoặc video. Ví dụ, các mô hình OpenAI hiện nay hỗ trợ đầu vào văn bản và hình ảnh; các mô hình Gemini có thể hỗ trợ đầu vào văn bản, mã, hình ảnh, âm thanh và video tùy theo biến thể; còn Llama 4 Scout và Maverick là các mô hình đa phương thức nguyên bản có trọng số mở. Trước khi xây dựng quy trình dựa trên một mô hình, hãy luôn kiểm tra thẻ mô hình để biết các phương thức đầu vào và đầu ra được hỗ trợ.

Việc chọn một mô hình đồng nghĩa với việc bạn có được một số khả năng cơ bản, nhưng có thể những khả năng đó chưa đủ. Thông thường, doanh nghiệp có dữ liệu riêng mà bạn cần tìm cách cung cấp cho LLM. Có một số cách khác nhau để thực hiện việc này; các phần tiếp theo sẽ trình bày thêm.

### Mô hình nền tảng và LLM

Thuật ngữ Mô hình nền tảng được [các nhà nghiên cứu Stanford đặt ra](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) và định nghĩa là một mô hình AI đáp ứng một số tiêu chí, chẳng hạn như:

- **Được huấn luyện bằng phương pháp học không giám sát hoặc học tự giám sát**, nghĩa là chúng được huấn luyện trên dữ liệu đa phương thức chưa gắn nhãn và không cần con người chú thích hoặc gắn nhãn dữ liệu trong quá trình huấn luyện.
- **Là các mô hình có quy mô rất lớn**, dựa trên mạng nơ-ron rất sâu được huấn luyện với hàng tỷ tham số.
- **Thông thường được dùng làm “nền tảng” cho các mô hình khác**, nghĩa là chúng có thể được dùng làm điểm khởi đầu để xây dựng các mô hình khác, chẳng hạn bằng cách tinh chỉnh.

![Mô hình nền tảng và LLM](../../../translated_images/vi/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Nguồn hình ảnh: [Hướng dẫn thiết yếu về Mô hình nền tảng và Mô hình ngôn ngữ lớn | của Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Để làm rõ hơn sự khác biệt này, hãy lấy ChatGPT làm ví dụ lịch sử. Các phiên bản đầu tiên của ChatGPT sử dụng GPT-3.5 làm mô hình nền tảng. Sau đó, OpenAI dùng dữ liệu dành riêng cho hội thoại và các kỹ thuật điều chỉnh để tạo ra một phiên bản được tinh chỉnh, hoạt động tốt hơn trong các tình huống hội thoại như chatbot. Các dịch vụ AI hiện đại thường chuyển hướng giữa nhiều biến thể mô hình, vì vậy tên dịch vụ và tên mô hình nền tảng không phải lúc nào cũng giống nhau.

![Mô hình nền tảng](../../../translated_images/vi/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Nguồn hình ảnh: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Mô hình có trọng số mở/so với mô hình nguồn mở và mô hình độc quyền

Một cách khác để phân loại LLM là xem chúng có trọng số mở, là mã nguồn mở hay độc quyền.

Các mô hình nguồn mở và mô hình có trọng số mở cho phép kiểm tra, tải xuống hoặc tùy chỉnh các cấu phần của mô hình, nhưng điều khoản cấp phép của chúng khác nhau. Một số hoàn toàn là mã nguồn mở, trong khi những mô hình khác có trọng số mở nhưng bị hạn chế cách sử dụng. Chúng có thể hữu ích khi doanh nghiệp cần kiểm soát nhiều hơn đối với việc triển khai, vị trí lưu trữ dữ liệu, chi phí hoặc khả năng tùy chỉnh. Tuy nhiên, trước khi sử dụng trong môi trường sản xuất, các nhóm vẫn cần xem xét điều khoản cấp phép, chi phí phục vụ mô hình, bảo trì, bản cập nhật bảo mật và chất lượng đánh giá. Ví dụ gồm [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), một số [mô hình Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst), và nhiều mô hình được lưu trữ trên [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Mô hình độc quyền thuộc sở hữu và được lưu trữ bởi một nhà cung cấp. Những mô hình này thường được tối ưu hóa để sử dụng trong môi trường sản xuất có dịch vụ quản lý, đồng thời có thể cung cấp hỗ trợ tốt, hệ thống an toàn, tích hợp công cụ và khả năng mở rộng. Tuy nhiên, khách hàng thường không thể kiểm tra hoặc sửa đổi trọng số mô hình, đồng thời cần xem xét các điều khoản của nhà cung cấp về quyền riêng tư, lưu giữ dữ liệu, tuân thủ và sử dụng được chấp nhận. Ví dụ gồm [các mô hình OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst), và [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Mô hình nhúng, mô hình tạo ảnh, mô hình tạo văn bản và mã

LLM cũng có thể được phân loại theo loại đầu ra mà chúng tạo ra.

Mô hình nhúng là các mô hình có thể chuyển văn bản thành dạng số, gọi là embedding, tức là biểu diễn dạng số của văn bản đầu vào. Embedding giúp máy móc hiểu mối quan hệ giữa các từ hoặc câu dễ dàng hơn và có thể được dùng làm đầu vào cho các mô hình khác, chẳng hạn như mô hình phân loại hoặc mô hình phân cụm vốn hoạt động tốt hơn với dữ liệu dạng số. Mô hình nhúng thường được dùng trong học chuyển giao, trong đó mô hình được xây dựng cho một tác vụ thay thế có nhiều dữ liệu, sau đó trọng số của mô hình (embedding) được tái sử dụng cho các tác vụ tiếp theo khác. Một ví dụ thuộc nhóm này là [mô hình nhúng của OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Mô hình nhúng](../../../translated_images/vi/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Mô hình tạo ảnh là các mô hình tạo ra hình ảnh. Những mô hình này thường được dùng để chỉnh sửa ảnh, tổng hợp ảnh và chuyển đổi ảnh. Mô hình tạo ảnh thường được huấn luyện trên các tập dữ liệu hình ảnh lớn, chẳng hạn như [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), và có thể được dùng để tạo ảnh mới hoặc chỉnh sửa ảnh hiện có bằng các kỹ thuật tô lấp, siêu phân giải và tô màu. Ví dụ gồm [các mô hình GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [các mô hình Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst), và các mô hình Imagen.

![Tạo ảnh](../../../translated_images/vi/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Mô hình tạo văn bản và mã là các mô hình tạo ra văn bản hoặc mã. Những mô hình này thường được dùng để tóm tắt văn bản, dịch thuật và trả lời câu hỏi. Mô hình tạo văn bản thường được huấn luyện trên các tập dữ liệu văn bản lớn, chẳng hạn như [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), và có thể được dùng để tạo văn bản mới hoặc trả lời câu hỏi. Các mô hình tạo mã như [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), thường được huấn luyện trên các tập dữ liệu mã lớn như GitHub và có thể được dùng để tạo mã mới hoặc sửa lỗi trong mã hiện có.

![Tạo văn bản và mã](../../../translated_images/vi/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Mô hình mã hóa-giải mã so với mô hình chỉ giải mã

Để nói về các loại kiến trúc LLM khác nhau, hãy dùng một phép so sánh.

Hãy tưởng tượng người quản lý giao cho bạn nhiệm vụ viết một bài kiểm tra cho học sinh. Bạn có hai đồng nghiệp; một người phụ trách tạo nội dung, người còn lại phụ trách duyệt nội dung.

Người tạo nội dung giống như mô hình chỉ giải mã: họ có thể xem chủ đề, xem những gì bạn đã viết rồi tiếp tục tạo nội dung dựa trên ngữ cảnh đó. Họ rất giỏi viết nội dung hấp dẫn và giàu thông tin, nhưng không phải lúc nào cũng là lựa chọn tốt nhất khi nhiệm vụ chỉ là phân loại, truy xuất hoặc mã hóa thông tin. Các họ mô hình chỉ giải mã bao gồm GPT và Llama.

Người duyệt giống như mô hình chỉ mã hóa: họ xem nội dung khóa học đã viết và các câu trả lời, nhận ra mối quan hệ giữa chúng và hiểu ngữ cảnh, nhưng không giỏi tạo nội dung. BERT là một ví dụ về mô hình chỉ mã hóa.

Hãy tưởng tượng chúng ta có thêm một người vừa tạo vừa duyệt bài kiểm tra; đó là mô hình mã hóa-giải mã. Một số ví dụ là BART và T5.

### Dịch vụ và mô hình

Bây giờ, hãy cùng tìm hiểu sự khác biệt giữa dịch vụ và mô hình. Dịch vụ là sản phẩm do nhà cung cấp dịch vụ đám mây cung cấp, thường là sự kết hợp giữa các mô hình, dữ liệu và thành phần khác. Mô hình là thành phần cốt lõi của dịch vụ và thường là mô hình nền tảng, chẳng hạn như LLM.

Dịch vụ thường được tối ưu hóa để sử dụng trong môi trường sản xuất và thường dễ sử dụng hơn mô hình nhờ giao diện người dùng đồ họa. Tuy nhiên, dịch vụ không phải lúc nào cũng miễn phí và có thể yêu cầu đăng ký hoặc thanh toán để sử dụng, đổi lại người dùng có thể tận dụng thiết bị và tài nguyên của chủ sở hữu dịch vụ, tối ưu hóa chi phí và dễ dàng mở rộng quy mô. Một ví dụ về dịch vụ là [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), cung cấp gói tính phí theo mức sử dụng, nghĩa là người dùng bị tính phí tỷ lệ thuận với mức độ sử dụng dịch vụ. Azure OpenAI Service cũng cung cấp bảo mật cấp doanh nghiệp và một khuôn khổ AI có trách nhiệm bên cạnh các khả năng của mô hình.

Mô hình là các cấu phần mạng nơ-ron: tham số, trọng số, kiến trúc, bộ mã hóa và cấu hình hỗ trợ. Việc chạy mô hình cục bộ hoặc trong môi trường riêng tư cần có phần cứng phù hợp, cơ sở hạ tầng phục vụ mô hình, khả năng giám sát và giấy phép nguồn mở tương thích/hoặc giấy phép thương mại. Các mô hình có trọng số mở như Llama 4 hoặc Mistral có thể được tự lưu trữ, nhưng vẫn cần năng lực tính toán và chuyên môn vận hành.

## Cách kiểm thử và lặp lại với các mô hình khác nhau để tìm hiểu hiệu suất trên Azure

Sau khi nhóm của chúng ta đã khám phá bối cảnh LLM hiện tại và xác định được một số ứng viên phù hợp với các tình huống của mình, bước tiếp theo là kiểm thử chúng trên dữ liệu và khối lượng công việc thực tế. Đây là một quá trình lặp đi lặp lại, được thực hiện bằng các thử nghiệm và phép đo.
Hầu hết các mô hình được đề cập trong những đoạn trước (các mô hình OpenAI, mô hình có trọng số mở như Llama 4 và Mistral, cùng các mô hình Hugging Face) đều có sẵn trong [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), trước đây là Azure AI Studio/Azure AI Foundry là một nền tảng Azure hợp nhất để xây dựng ứng dụng và tác nhân AI. Nền tảng này giúp nhà phát triển quản lý toàn bộ vòng đời, từ thử nghiệm và đánh giá đến triển khai, giám sát và quản trị. Danh mục mô hình trong Microsoft Foundry cho phép người dùng:

- Tìm mô hình nền tảng mình quan tâm trong danh mục, bao gồm các mô hình do Azure bán và các mô hình từ đối tác cũng như nhà cung cấp cộng đồng. Người dùng có thể lọc theo tác vụ, nhà cung cấp, giấy phép, tùy chọn triển khai hoặc tên.

![Danh mục mô hình](../../../translated_images/vi/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Xem thẻ mô hình, bao gồm mô tả chi tiết về mục đích sử dụng và dữ liệu huấn luyện, mẫu mã và kết quả đánh giá trong thư viện đánh giá nội bộ.

![Thẻ mô hình](../../../translated_images/vi/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- So sánh các điểm chuẩn giữa những mô hình và tập dữ liệu hiện có trong ngành để đánh giá mô hình nào đáp ứng tình huống kinh doanh, thông qua ngăn [Điểm chuẩn mô hình](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) .

![Điểm chuẩn mô hình](../../../translated_images/vi/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Tinh chỉnh các mô hình được hỗ trợ bằng dữ liệu huấn luyện tùy chỉnh để cải thiện hiệu suất mô hình trong một khối lượng công việc cụ thể, tận dụng các khả năng thử nghiệm và theo dõi của Microsoft Foundry.

![Tinh chỉnh mô hình](../../../translated_images/vi/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Triển khai mô hình đã tiền huấn luyện ban đầu hoặc phiên bản đã tinh chỉnh lên điểm cuối suy luận thời gian thực từ xa, sử dụng tài nguyên điện toán được quản lý hoặc tùy chọn triển khai phi máy chủ, để ứng dụng có thể sử dụng mô hình.

![Triển khai mô hình](../../../translated_images/vi/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Không phải tất cả mô hình trong danh mục hiện đều khả dụng để tinh chỉnh và/hoặc triển khai theo hình thức trả tiền theo mức sử dụng. Hãy xem thẻ mô hình để biết chi tiết về khả năng và giới hạn của mô hình.

## Cải thiện kết quả của LLM

Nhóm khởi nghiệp của chúng tôi đã tìm hiểu nhiều loại LLM khác nhau và một nền tảng đám mây (Microsoft Foundry) cho phép chúng tôi so sánh các mô hình khác nhau, đánh giá chúng trên dữ liệu kiểm thử, cải thiện hiệu suất và triển khai chúng trên các điểm cuối suy luận.

Nhưng khi nào họ nên cân nhắc tinh chỉnh một mô hình thay vì sử dụng mô hình đã được huấn luyện trước? Có những cách nào khác để cải thiện hiệu suất mô hình trên các khối lượng công việc cụ thể không?

Doanh nghiệp có thể áp dụng một số cách để đạt được kết quả mong muốn từ LLM. Khi triển khai LLM vào môi trường sản xuất, bạn có thể chọn các loại mô hình khác nhau với mức độ huấn luyện khác nhau, cùng độ phức tạp, chi phí và chất lượng khác nhau. Sau đây là một số cách tiếp cận:

- **Kỹ thuật tạo câu lệnh kèm ngữ cảnh**. Ý tưởng là cung cấp đủ ngữ cảnh trong câu lệnh để đảm bảo bạn nhận được câu trả lời mình cần.

- **Tạo sinh tăng cường truy xuất, RAG**. Ví dụ: dữ liệu của bạn có thể nằm trong cơ sở dữ liệu hoặc điểm cuối web. Để đảm bảo dữ liệu này, hoặc một phần dữ liệu, được đưa vào câu lệnh, bạn có thể truy xuất dữ liệu liên quan và thêm dữ liệu đó vào câu lệnh của người dùng.

- **Mô hình được tinh chỉnh**. Ở đây, bạn huấn luyện thêm mô hình bằng dữ liệu của riêng mình, giúp mô hình đưa ra kết quả chính xác hơn và đáp ứng tốt hơn nhu cầu của bạn, nhưng có thể tốn kém.

![Triển khai LLM](../../../translated_images/vi/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Nguồn ảnh: [Bốn cách doanh nghiệp triển khai LLM | Blog Fiddler AI](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Kỹ thuật tạo câu lệnh kèm ngữ cảnh

LLM được huấn luyện trước hoạt động rất tốt với các tác vụ ngôn ngữ tự nhiên tổng quát, ngay cả khi chỉ được đưa ra một câu lệnh ngắn, chẳng hạn như một câu cần hoàn thành hoặc một câu hỏi — đây được gọi là phương pháp học “zero-shot”.

Tuy nhiên, người dùng càng định hướng rõ yêu cầu của mình bằng một đề bài chi tiết và các ví dụ — tức Ngữ cảnh — thì câu trả lời càng chính xác và sát với mong đợi của họ. Trong trường hợp này, ta gọi là học “one-shot” nếu câu lệnh chỉ có một ví dụ, và “few-shot” nếu câu lệnh có nhiều ví dụ.
Kỹ thuật tạo câu lệnh kèm ngữ cảnh là cách tiếp cận tiết kiệm chi phí nhất để bắt đầu.

### Tạo sinh tăng cường truy xuất (RAG)

LLM có hạn chế là chỉ có thể sử dụng dữ liệu đã được dùng trong quá trình huấn luyện để tạo câu trả lời. Điều này có nghĩa là chúng không biết các sự kiện xảy ra sau quá trình huấn luyện và không thể truy cập thông tin không công khai (chẳng hạn như dữ liệu công ty).
Có thể khắc phục điều này bằng RAG, một kỹ thuật bổ sung dữ liệu bên ngoài vào câu lệnh dưới dạng các đoạn tài liệu, có xét đến giới hạn độ dài câu lệnh. Kỹ thuật này được hỗ trợ bởi các công cụ cơ sở dữ liệu vectơ (chẳng hạn như [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) để truy xuất các đoạn hữu ích từ nhiều nguồn dữ liệu được xác định trước và thêm chúng vào Ngữ cảnh của câu lệnh.

Kỹ thuật này rất hữu ích khi doanh nghiệp không có đủ dữ liệu, thời gian hoặc nguồn lực để tinh chỉnh LLM, nhưng vẫn muốn cải thiện hiệu suất trên một khối lượng công việc cụ thể và giảm rủi ro câu trả lời bị bịa đặt, lỗi thời hoặc không có căn cứ.

### Mô hình được tinh chỉnh

Tinh chỉnh là một quy trình tận dụng học chuyển giao để “thích nghi” mô hình với một tác vụ tiếp theo hoặc giải quyết một vấn đề cụ thể. Khác với học few-shot và RAG, phương pháp này tạo ra một mô hình mới với các trọng số và độ chệch được cập nhật. Quy trình này cần một tập hợp ví dụ huấn luyện gồm một đầu vào duy nhất (câu lệnh) và đầu ra tương ứng (phần hoàn thành).
Đây sẽ là cách tiếp cận ưu tiên nếu:

- **Sử dụng các mô hình nhỏ hơn dành riêng cho tác vụ**. Doanh nghiệp muốn tinh chỉnh một mô hình nhỏ hơn cho một tác vụ hẹp, thay vì liên tục đưa câu lệnh vào một mô hình biên lớn hơn, nhờ đó có được giải pháp tiết kiệm chi phí và nhanh hơn.

- **Cân nhắc độ trễ**. Độ trễ là yếu tố quan trọng đối với một trường hợp sử dụng cụ thể, vì vậy không thể dùng các câu lệnh quá dài; hoặc số lượng ví dụ cần để mô hình học không phù hợp với giới hạn độ dài câu lệnh.

- **Điều chỉnh hành vi ổn định**. Doanh nghiệp có nhiều ví dụ chất lượng cao và muốn mô hình nhất quán tuân theo một khuôn mẫu tác vụ, định dạng đầu ra, giọng điệu hoặc phong cách chuyên biệt theo lĩnh vực. Nếu vấn đề chính là các dữ kiện mới hoặc kiến thức riêng tư thường xuyên thay đổi, hãy dùng RAG thay vì chỉ dựa vào tinh chỉnh.

### Mô hình được huấn luyện

Không nghi ngờ gì, huấn luyện LLM từ đầu là cách tiếp cận khó khăn và phức tạp nhất, đòi hỏi lượng dữ liệu khổng lồ, nguồn nhân lực có chuyên môn và năng lực tính toán phù hợp. Chỉ nên cân nhắc lựa chọn này khi doanh nghiệp có trường hợp sử dụng chuyên biệt theo lĩnh vực và lượng lớn dữ liệu tập trung vào lĩnh vực đó.

## Kiểm tra kiến thức

Cách nào có thể giúp cải thiện kết quả hoàn thành của LLM?

1. Kỹ thuật tạo câu lệnh kèm ngữ cảnh
1. RAG
1. Mô hình được tinh chỉnh

Đáp án: Cả ba cách đều có thể hữu ích. Hãy bắt đầu bằng kỹ thuật tạo câu lệnh kèm ngữ cảnh để nhanh chóng cải thiện kết quả, rồi dùng RAG khi mô hình cần dữ kiện cập nhật hoặc dữ liệu kinh doanh riêng tư. Chọn tinh chỉnh khi bạn có đủ ví dụ chất lượng cao và cần mô hình nhất quán tuân theo một tác vụ, định dạng, giọng điệu hoặc khuôn mẫu lĩnh vực.

## 🚀 Thử thách

Tìm hiểu thêm về cách bạn có thể [sử dụng RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) cho doanh nghiệp của mình.

## Làm tốt lắm, hãy tiếp tục học tập

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập bài học về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh!

Hãy chuyển đến Bài học 3, nơi chúng ta sẽ tìm hiểu cách [xây dựng một cách có trách nhiệm với AI tạo sinh](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->