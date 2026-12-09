# Khám phá và so sánh các LLM khác nhau

[![Khám phá và so sánh các LLM khác nhau](../../../translated_images/vi/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Nhấp vào hình ảnh phía trên để xem video của bài học này_

Trong bài học trước, chúng ta đã thấy AI tạo sinh đang thay đổi bối cảnh công nghệ như thế nào, cách các Mô hình Ngôn ngữ Lớn (LLM) hoạt động và cách một doanh nghiệp — như startup của chúng ta — có thể áp dụng chúng vào các trường hợp sử dụng và phát triển! Trong chương này, chúng ta sẽ so sánh và đối chiếu các loại mô hình ngôn ngữ lớn (LLM) khác nhau để hiểu ưu và nhược điểm của chúng.

Bước tiếp theo trong hành trình của startup là khám phá bối cảnh LLM hiện nay và tìm hiểu những mô hình nào phù hợp với trường hợp sử dụng của chúng ta.

## Giới thiệu

Bài học này sẽ đề cập đến:

- Các loại LLM khác nhau trong bối cảnh hiện nay.
- Kiểm thử, lặp lại và so sánh các mô hình khác nhau cho trường hợp sử dụng của bạn trên Azure.
- Cách triển khai một LLM.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Chọn mô hình phù hợp cho trường hợp sử dụng của bạn.
- Hiểu cách kiểm thử, lặp lại và cải thiện hiệu suất của mô hình.
- Biết cách các doanh nghiệp triển khai mô hình.

## Tìm hiểu các loại LLM khác nhau

LLM có thể được phân loại theo nhiều cách dựa trên kiến trúc, dữ liệu huấn luyện và trường hợp sử dụng. Hiểu được những khác biệt này sẽ giúp startup của chúng ta chọn mô hình phù hợp cho từng tình huống, đồng thời hiểu cách kiểm thử, lặp lại và cải thiện hiệu suất.

Có nhiều loại mô hình LLM khác nhau; việc chọn mô hình nào phụ thuộc vào mục đích sử dụng, dữ liệu của bạn, mức chi phí bạn sẵn sàng trả và nhiều yếu tố khác.

Tùy thuộc vào việc bạn muốn sử dụng mô hình cho văn bản, âm thanh, video, tạo ảnh, v.v., bạn có thể chọn một loại mô hình khác.

- **Nhận dạng âm thanh và giọng nói**. Các mô hình dạng Whisper vẫn hữu ích cho mục đích nhận dạng giọng nói đa dụng, nhưng hiện nay các lựa chọn dùng trong môi trường sản xuất còn bao gồm những mô hình chuyển giọng nói thành văn bản mới hơn như `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` và các biến thể có khả năng phân tách người nói. Hãy đánh giá mức độ hỗ trợ ngôn ngữ, khả năng phân tách người nói, hỗ trợ thời gian thực, độ trễ và chi phí cho tình huống của bạn. Tìm hiểu thêm trong [tài liệu chuyển giọng nói thành văn bản của OpenAI](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Tạo ảnh**. DALL-E và Midjourney là những lựa chọn tạo ảnh nổi tiếng, nhưng các API hình ảnh hiện tại của OpenAI tập trung vào các mô hình GPT Image như `gpt-image-2`, trong khi Stable Diffusion, Imagen, Flux và các dòng mô hình khác cũng là những lựa chọn phổ biến. Hãy so sánh khả năng tuân theo lời nhắc, hỗ trợ chỉnh sửa, kiểm soát phong cách, yêu cầu an toàn và điều khoản cấp phép. Tìm hiểu thêm trong [hướng dẫn tạo ảnh của OpenAI](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) và Chương 9 của chương trình học này.

- **Tạo văn bản**. Các mô hình văn bản hiện nay bao gồm mô hình tiên tiến nhất, mô hình suy luận, mô hình nhỏ hơn có độ trễ thấp và mô hình có trọng số mở. Các ví dụ hiện nay bao gồm các mô hình OpenAI GPT-5.x, Anthropic Claude 4.x, Google Gemini 3.x, Meta Llama 4 và Mistral. Đừng chỉ lựa chọn dựa trên ngày phát hành hoặc giá; hãy so sánh chất lượng theo tác vụ, độ trễ, cửa sổ ngữ cảnh, khả năng sử dụng công cụ, hành vi an toàn, mức độ sẵn có theo khu vực và tổng chi phí. [Danh mục mô hình Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) là nơi phù hợp để so sánh các mô hình có trên Azure.

- **Đa phương thức**. Nhiều mô hình hiện nay có thể xử lý nhiều loại dữ liệu hơn là chỉ văn bản. Một số mô hình nhận đầu vào là hình ảnh, âm thanh hoặc video; một số có thể gọi công cụ; và các mô hình chuyên biệt có thể tạo hình ảnh, âm thanh hoặc video. Ví dụ, các mô hình OpenAI hiện nay hỗ trợ đầu vào văn bản và hình ảnh; các mô hình Gemini có thể hỗ trợ đầu vào văn bản, mã, hình ảnh, âm thanh và video tùy theo biến thể; còn Llama 4 Scout và Maverick là các mô hình đa phương thức gốc có trọng số mở. Luôn kiểm tra thẻ mô hình của từng mô hình để biết các phương thức đầu vào và đầu ra được hỗ trợ trước khi xây dựng quy trình xoay quanh mô hình đó.

Việc chọn một mô hình sẽ cung cấp cho bạn một số khả năng cơ bản, tuy nhiên có thể vẫn chưa đủ. Thông thường, bạn có dữ liệu riêng của công ty và cần tìm cách cung cấp dữ liệu đó cho LLM. Có một vài cách tiếp cận khác nhau; các phần tiếp theo sẽ nói thêm về vấn đề này.

### Mô hình nền tảng và LLM

Thuật ngữ Mô hình Nền tảng được [các nhà nghiên cứu Stanford đặt ra](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) và được định nghĩa là một mô hình AI đáp ứng một số tiêu chí, chẳng hạn như:

- **Chúng được huấn luyện bằng phương pháp học không giám sát hoặc học tự giám sát**, nghĩa là chúng được huấn luyện trên dữ liệu đa phương thức chưa gán nhãn và không cần con người chú giải hoặc gán nhãn dữ liệu trong quá trình huấn luyện.
- **Chúng là các mô hình rất lớn**, dựa trên những mạng nơ-ron rất sâu được huấn luyện với hàng tỷ tham số.
- **Chúng thường được thiết kế để làm “nền tảng” cho các mô hình khác**, nghĩa là chúng có thể được dùng làm điểm khởi đầu để xây dựng các mô hình khác dựa trên chúng, thông qua quá trình tinh chỉnh.

![Mô hình nền tảng và LLM](../../../translated_images/vi/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Nguồn ảnh: [Hướng dẫn thiết yếu về mô hình nền tảng và mô hình ngôn ngữ lớn | của Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Để làm rõ hơn sự khác biệt này, hãy lấy ChatGPT làm ví dụ lịch sử. Các phiên bản ChatGPT đầu tiên sử dụng GPT-3.5 làm mô hình nền tảng. Sau đó, OpenAI đã sử dụng dữ liệu dành riêng cho hội thoại và các kỹ thuật căn chỉnh để tạo ra một phiên bản đã tinh chỉnh, hoạt động tốt hơn trong các tình huống trò chuyện như chatbot. Các dịch vụ AI hiện đại thường định tuyến giữa nhiều biến thể mô hình, vì vậy tên dịch vụ và tên mô hình bên dưới không phải lúc nào cũng giống nhau.

![Mô hình nền tảng](../../../translated_images/vi/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Nguồn ảnh: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Mô hình có trọng số mở/mã nguồn mở và mô hình độc quyền

Một cách khác để phân loại LLM là xem chúng có trọng số mở, mã nguồn mở hay độc quyền.

Các mô hình mã nguồn mở và có trọng số mở cung cấp các cấu phần mô hình để kiểm tra, tải xuống hoặc tùy chỉnh, nhưng giấy phép của chúng khác nhau. Một số hoàn toàn là mã nguồn mở, trong khi những mô hình khác có trọng số mở nhưng bị hạn chế về cách sử dụng. Chúng có thể hữu ích khi doanh nghiệp cần kiểm soát nhiều hơn về triển khai, vị trí lưu trữ dữ liệu, chi phí hoặc khả năng tùy chỉnh. Tuy nhiên, trước khi sử dụng trong môi trường sản xuất, các nhóm vẫn cần xem xét điều khoản cấp phép, chi phí phục vụ, bảo trì, cập nhật bảo mật và chất lượng đánh giá. Ví dụ gồm [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), một số [mô hình Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst) và nhiều mô hình được lưu trữ trên [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Các mô hình độc quyền thuộc sở hữu và được lưu trữ bởi một nhà cung cấp. Những mô hình này thường được tối ưu hóa để sử dụng trong môi trường sản xuất được quản lý và có thể cung cấp dịch vụ hỗ trợ mạnh, hệ thống an toàn, tích hợp công cụ và khả năng mở rộng. Tuy nhiên, khách hàng thường không thể kiểm tra hoặc sửa đổi trọng số mô hình và cần xem xét điều khoản của nhà cung cấp về quyền riêng tư, lưu giữ dữ liệu, tuân thủ và sử dụng được chấp nhận. Ví dụ gồm [các mô hình OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst) và [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Tạo embedding, tạo ảnh, tạo văn bản và mã

LLM cũng có thể được phân loại theo loại đầu ra mà chúng tạo ra.

Embedding là một nhóm mô hình có thể chuyển văn bản thành dạng số, gọi là embedding, tức biểu diễn dạng số của văn bản đầu vào. Embedding giúp máy tính dễ hiểu mối quan hệ giữa các từ hoặc câu hơn và có thể được dùng làm đầu vào cho các mô hình khác, chẳng hạn như mô hình phân loại hoặc mô hình phân cụm vốn hoạt động tốt hơn với dữ liệu dạng số. Các mô hình embedding thường được dùng cho học chuyển giao, trong đó một mô hình được xây dựng cho một tác vụ thay thế có nhiều dữ liệu, sau đó trọng số mô hình (embedding) được tái sử dụng cho các tác vụ tiếp theo khác. Một ví dụ thuộc nhóm này là [embedding của OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Embedding](../../../translated_images/vi/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Mô hình tạo ảnh là các mô hình tạo ra hình ảnh. Những mô hình này thường được dùng để chỉnh sửa, tổng hợp và chuyển đổi hình ảnh. Mô hình tạo ảnh thường được huấn luyện trên các tập dữ liệu hình ảnh lớn, chẳng hạn như [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), và có thể được dùng để tạo ảnh mới hoặc chỉnh sửa ảnh hiện có bằng các kỹ thuật tô khuyết, siêu phân giải và tô màu. Ví dụ gồm [các mô hình GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [các mô hình Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst) và các mô hình Imagen.

![Tạo ảnh](../../../translated_images/vi/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Mô hình tạo văn bản và mã là các mô hình tạo ra văn bản hoặc mã. Những mô hình này thường được dùng để tóm tắt văn bản, dịch thuật và trả lời câu hỏi. Mô hình tạo văn bản thường được huấn luyện trên các tập dữ liệu văn bản lớn, chẳng hạn như [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), và có thể được dùng để tạo văn bản mới hoặc trả lời câu hỏi. Các mô hình tạo mã như [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst) thường được huấn luyện trên các tập dữ liệu mã lớn, chẳng hạn như GitHub, và có thể được dùng để tạo mã mới hoặc sửa lỗi trong mã hiện có.

![Tạo văn bản và mã](../../../translated_images/vi/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Encoder-Decoder và chỉ Decoder

Để nói về các loại kiến trúc LLM khác nhau, hãy cùng dùng một phép so sánh.

Hãy tưởng tượng quản lý giao cho bạn nhiệm vụ viết một bài kiểm tra cho học sinh. Bạn có hai đồng nghiệp; một người phụ trách tạo nội dung và người còn lại phụ trách rà soát nội dung đó.

Người tạo nội dung giống như mô hình chỉ Decoder: họ có thể xem chủ đề, xem những gì bạn đã viết rồi tiếp tục tạo nội dung dựa trên ngữ cảnh đó. Họ rất giỏi viết nội dung hấp dẫn và giàu thông tin, nhưng không phải lúc nào cũng là lựa chọn tốt nhất khi nhiệm vụ chỉ là phân loại, truy xuất hoặc mã hóa thông tin. Các dòng mô hình chỉ Decoder gồm các mô hình GPT và Llama.

Người rà soát giống như mô hình chỉ Encoder: họ xem nội dung khóa học và các câu trả lời, nhận thấy mối quan hệ giữa chúng và hiểu ngữ cảnh, nhưng không giỏi tạo nội dung. Một ví dụ về mô hình chỉ Encoder là BERT.

Hãy tưởng tượng chúng ta cũng có một người có thể vừa tạo vừa rà soát bài kiểm tra; đó là mô hình Encoder-Decoder. Một số ví dụ là BART và T5.

### Dịch vụ và mô hình

Bây giờ, hãy cùng tìm hiểu sự khác biệt giữa dịch vụ và mô hình. Dịch vụ là một sản phẩm do Nhà cung cấp Dịch vụ Đám mây cung cấp, thường là sự kết hợp giữa các mô hình, dữ liệu và các thành phần khác. Mô hình là thành phần cốt lõi của dịch vụ và thường là một mô hình nền tảng, chẳng hạn như LLM.

Dịch vụ thường được tối ưu hóa để sử dụng trong môi trường sản xuất và thường dễ dùng hơn mô hình nhờ có giao diện người dùng đồ họa. Tuy nhiên, dịch vụ không phải lúc nào cũng miễn phí và có thể yêu cầu đăng ký hoặc thanh toán để sử dụng, đổi lại người dùng có thể tận dụng thiết bị và tài nguyên của chủ sở hữu dịch vụ, tối ưu hóa chi phí và dễ dàng mở rộng quy mô. Một ví dụ về dịch vụ là [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), cung cấp gói giá thanh toán theo mức sử dụng, nghĩa là người dùng bị tính phí tương ứng với mức độ sử dụng dịch vụ. Azure OpenAI Service cũng cung cấp bảo mật cấp doanh nghiệp và khuôn khổ AI có trách nhiệm bên cạnh các khả năng của mô hình.

Mô hình là các cấu phần mạng nơ-ron: tham số, trọng số, kiến trúc, bộ mã hóa và cấu hình hỗ trợ. Để chạy mô hình cục bộ hoặc trong môi trường riêng, cần có phần cứng phù hợp, cơ sở hạ tầng phục vụ, khả năng giám sát và giấy phép mã nguồn mở/trọng số mở tương thích hoặc giấy phép thương mại. Các mô hình có trọng số mở như Llama 4 hoặc Mistral có thể được tự lưu trữ, nhưng vẫn cần năng lực tính toán và chuyên môn vận hành.

## Cách kiểm thử và lặp lại với các mô hình khác nhau để hiểu hiệu suất trên Azure

Sau khi nhóm của chúng ta đã khám phá bối cảnh LLM hiện nay và xác định được một số ứng viên phù hợp với các tình huống của họ, bước tiếp theo là kiểm thử chúng trên dữ liệu và khối lượng công việc của họ. Đây là một quy trình lặp lại, được thực hiện thông qua các thử nghiệm và phép đo.
Hầu hết các mô hình được nhắc đến trong các đoạn trước (mô hình OpenAI, các mô hình có trọng số mở như Llama 4 và Mistral, cùng các mô hình Hugging Face) đều có trên [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), trước đây là Azure AI Studio/Azure AI Foundry, là nền tảng Azure hợp nhất để xây dựng ứng dụng và tác tử AI. Nền tảng này giúp nhà phát triển quản lý vòng đời từ thử nghiệm và đánh giá đến triển khai, giám sát và quản trị. Danh mục mô hình trong Microsoft Foundry cho phép người dùng:

- Tìm mô hình nền tảng mong muốn trong danh mục, bao gồm các mô hình do Azure bán và các mô hình từ đối tác cũng như nhà cung cấp cộng đồng. Người dùng có thể lọc theo tác vụ, nhà cung cấp, giấy phép, tùy chọn triển khai hoặc tên.

![Danh mục mô hình](../../../translated_images/vi/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Xem thẻ mô hình, bao gồm mô tả chi tiết về mục đích sử dụng và dữ liệu huấn luyện, các mẫu mã và kết quả đánh giá trong thư viện đánh giá nội bộ.

![Thẻ mô hình](../../../translated_images/vi/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- So sánh điểm chuẩn giữa các mô hình và tập dữ liệu có trong ngành để đánh giá mô hình nào phù hợp với tình huống kinh doanh, thông qua ngăn [Điểm chuẩn mô hình](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst).

![Điểm chuẩn mô hình](../../../translated_images/vi/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Tinh chỉnh các mô hình được hỗ trợ bằng dữ liệu huấn luyện tùy chỉnh để cải thiện hiệu suất mô hình trong một khối lượng công việc cụ thể, tận dụng các khả năng thử nghiệm và theo dõi của Microsoft Foundry.

![Tinh chỉnh mô hình](../../../translated_images/vi/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Triển khai mô hình đã được huấn luyện trước ban đầu hoặc phiên bản đã tinh chỉnh đến một điểm cuối suy luận từ xa theo thời gian thực, bằng cách sử dụng các tùy chọn triển khai điện toán được quản lý hoặc phi máy chủ, để các ứng dụng có thể sử dụng mô hình.

![Triển khai mô hình](../../../translated_images/vi/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Hiện tại, không phải tất cả các mô hình trong danh mục đều có thể tinh chỉnh và/hoặc triển khai theo hình thức trả tiền theo mức sử dụng. Hãy xem thẻ mô hình để biết chi tiết về các khả năng và hạn chế của mô hình.

## Cải thiện kết quả LLM

Chúng tôi đã cùng nhóm khởi nghiệp khám phá nhiều loại LLM và một nền tảng đám mây (Microsoft Foundry) cho phép chúng tôi so sánh các mô hình khác nhau, đánh giá chúng trên dữ liệu kiểm thử, cải thiện hiệu suất và triển khai chúng trên các điểm cuối suy luận.

Nhưng khi nào họ nên cân nhắc tinh chỉnh một mô hình thay vì sử dụng mô hình đã được huấn luyện trước? Có phương pháp nào khác để cải thiện hiệu suất mô hình trên các khối lượng công việc cụ thể không?

Doanh nghiệp có thể sử dụng một số phương pháp để nhận được kết quả mong muốn từ LLM. Khi triển khai LLM trong môi trường sản xuất, bạn có thể chọn các loại mô hình khác nhau với mức độ huấn luyện khác nhau, đi kèm các mức độ phức tạp, chi phí và chất lượng khác nhau. Dưới đây là một số phương pháp:

- **Kỹ thuật prompt có ngữ cảnh**. Ý tưởng là cung cấp đủ ngữ cảnh khi viết prompt để đảm bảo bạn nhận được câu trả lời mong muốn.

- **Tạo sinh tăng cường bằng truy xuất, RAG**. Ví dụ: dữ liệu của bạn có thể nằm trong cơ sở dữ liệu hoặc trên điểm cuối web. Để đảm bảo dữ liệu này, hoặc một phần trong đó, được đưa vào prompt, bạn có thể truy xuất dữ liệu liên quan và thêm phần đó vào prompt của người dùng.

- **Mô hình được tinh chỉnh**. Ở đây, bạn huấn luyện mô hình thêm bằng dữ liệu của riêng mình, giúp mô hình chính xác hơn và đáp ứng tốt hơn nhu cầu của bạn, nhưng có thể tốn kém.

![Triển khai LLM](../../../translated_images/vi/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Nguồn ảnh: [Bốn cách doanh nghiệp triển khai LLM | Blog Fiddler AI](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Kỹ thuật prompt có ngữ cảnh

LLM được huấn luyện trước hoạt động rất tốt với các tác vụ ngôn ngữ tự nhiên tổng quát, ngay cả khi gọi chúng bằng một prompt ngắn, chẳng hạn như một câu cần hoàn thành hoặc một câu hỏi – hình thức học được gọi là “zero-shot”.

Tuy nhiên, người dùng càng diễn đạt truy vấn rõ ràng hơn bằng yêu cầu chi tiết và ví dụ – tức Ngữ cảnh – thì câu trả lời càng chính xác và sát với kỳ vọng của người dùng. Trong trường hợp này, ta gọi là học “one-shot” nếu prompt chỉ bao gồm một ví dụ và “few-shot” nếu prompt bao gồm nhiều ví dụ.
Kỹ thuật prompt có ngữ cảnh là phương pháp tiết kiệm chi phí nhất để bắt đầu.

### Tạo sinh tăng cường bằng truy xuất (RAG)

LLM có hạn chế là chỉ có thể sử dụng dữ liệu đã được dùng trong quá trình huấn luyện để tạo câu trả lời. Điều này có nghĩa là chúng không biết về các sự kiện xảy ra sau quá trình huấn luyện và không thể truy cập thông tin không công khai (như dữ liệu công ty).
Có thể khắc phục hạn chế này bằng RAG, một kỹ thuật bổ sung dữ liệu bên ngoài vào prompt dưới dạng các đoạn tài liệu, đồng thời tính đến giới hạn độ dài prompt. Kỹ thuật này được hỗ trợ bởi các công cụ cơ sở dữ liệu vector (như [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)), giúp truy xuất các đoạn hữu ích từ nhiều nguồn dữ liệu được xác định trước và thêm chúng vào Ngữ cảnh của prompt.

Kỹ thuật này rất hữu ích khi doanh nghiệp không có đủ dữ liệu, thời gian hoặc nguồn lực để tinh chỉnh LLM, nhưng vẫn muốn cải thiện hiệu suất trên một khối lượng công việc cụ thể và giảm nguy cơ câu trả lời bịa đặt, lỗi thời hoặc không có cơ sở.

### Mô hình được tinh chỉnh

Tinh chỉnh là một quy trình tận dụng học chuyển giao để ‘điều chỉnh’ mô hình cho phù hợp với một tác vụ tiếp nối hoặc để giải quyết một vấn đề cụ thể. Khác với học few-shot và RAG, phương pháp này tạo ra một mô hình mới với các trọng số và độ chệch được cập nhật. Phương pháp này yêu cầu một tập hợp ví dụ huấn luyện, mỗi ví dụ gồm một đầu vào (prompt) và đầu ra tương ứng (phần hoàn thành).
Đây sẽ là phương pháp ưu tiên nếu:

- **Sử dụng các mô hình nhỏ hơn, dành riêng cho tác vụ**. Doanh nghiệp muốn tinh chỉnh một mô hình nhỏ hơn cho một tác vụ hẹp thay vì liên tục viết prompt cho một mô hình tiên phong lớn hơn, từ đó tạo ra giải pháp tiết kiệm chi phí và nhanh hơn.

- **Cân nhắc độ trễ**. Độ trễ rất quan trọng đối với một trường hợp sử dụng cụ thể, vì vậy không thể sử dụng prompt quá dài, hoặc số lượng ví dụ cần để mô hình học không phù hợp với giới hạn độ dài prompt.

- **Điều chỉnh hành vi ổn định**. Doanh nghiệp có nhiều ví dụ chất lượng cao và muốn mô hình luôn tuân theo một mẫu tác vụ, định dạng đầu ra, giọng điệu hoặc phong cách chuyên ngành cụ thể. Nếu vấn đề chính là thông tin mới hoặc kiến thức riêng tư thường xuyên thay đổi, hãy dùng RAG thay vì chỉ dựa vào tinh chỉnh.

### Mô hình được huấn luyện

Huấn luyện LLM từ đầu chắc chắn là phương pháp khó khăn và phức tạp nhất để áp dụng, đòi hỏi lượng dữ liệu khổng lồ, nguồn nhân lực có chuyên môn và năng lực tính toán phù hợp. Chỉ nên cân nhắc lựa chọn này khi doanh nghiệp có trường hợp sử dụng chuyên biệt theo lĩnh vực và lượng lớn dữ liệu tập trung vào lĩnh vực đó.

## Kiểm tra kiến thức

Phương pháp nào có thể giúp cải thiện kết quả hoàn thành của LLM?

1. Kỹ thuật prompt có ngữ cảnh
1. RAG
1. Mô hình được tinh chỉnh

Đ: Cả ba phương pháp đều có thể hữu ích. Hãy bắt đầu bằng kỹ thuật prompt có ngữ cảnh để nhanh chóng cải thiện kết quả, và sử dụng RAG khi mô hình cần thông tin mới nhất hoặc dữ liệu doanh nghiệp riêng tư. Chọn tinh chỉnh khi bạn có đủ ví dụ chất lượng cao và cần mô hình luôn tuân theo một tác vụ, định dạng, giọng điệu hoặc mẫu chuyên ngành.

## 🚀 Thử thách

Tìm hiểu thêm về cách bạn có thể [sử dụng RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) cho doanh nghiệp của mình.

## Làm tốt lắm, hãy tiếp tục học hỏi

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập bài học về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) của chúng tôi để tiếp tục nâng cao kiến thức về AI tạo sinh!

Hãy chuyển đến Bài học 3, nơi chúng ta sẽ tìm hiểu cách [xây dựng một cách có trách nhiệm với AI tạo sinh](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->