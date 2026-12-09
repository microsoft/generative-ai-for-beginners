[![Tích hợp với function calling](../../../translated_images/vi/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Vòng đời ứng dụng AI tạo sinh

Một câu hỏi quan trọng đối với tất cả ứng dụng AI là mức độ phù hợp của các tính năng AI. Vì AI là một lĩnh vực phát triển nhanh chóng, để đảm bảo ứng dụng của bạn luôn phù hợp, đáng tin cậy và vững chắc, bạn cần liên tục giám sát, đánh giá và cải thiện ứng dụng. Đây chính là lúc vòng đời AI tạo sinh phát huy tác dụng.

Vòng đời AI tạo sinh là một khuôn khổ hướng dẫn bạn qua các giai đoạn phát triển, triển khai và duy trì ứng dụng AI tạo sinh. Khuôn khổ này giúp bạn xác định mục tiêu, đo lường hiệu suất, nhận diện thách thức và triển khai giải pháp. Khuôn khổ cũng giúp bạn điều chỉnh ứng dụng phù hợp với các tiêu chuẩn đạo đức và pháp lý trong lĩnh vực cũng như các bên liên quan. Bằng cách tuân theo vòng đời AI tạo sinh, bạn có thể đảm bảo ứng dụng luôn mang lại giá trị và đáp ứng nhu cầu của người dùng.

## Giới thiệu

Trong chương này, bạn sẽ:

- Hiểu về sự chuyển đổi mô hình từ MLOps sang LLMOps
- Vòng đời LLM
- Công cụ hỗ trợ vòng đời
- Định lượng và đánh giá vòng đời

## Hiểu về sự chuyển đổi mô hình từ MLOps sang LLMOps

LLM là một công cụ mới trong kho vũ khí Trí tuệ Nhân tạo, vô cùng mạnh mẽ trong các tác vụ phân tích và tạo nội dung cho ứng dụng. Tuy nhiên, sức mạnh này kéo theo một số hệ quả đối với cách chúng ta hợp lý hóa các tác vụ AI và Học máy truyền thống.

Vì vậy, chúng ta cần một mô hình mới để thích ứng với công cụ này một cách linh hoạt và có các động lực phù hợp. Chúng ta có thể phân loại các ứng dụng AI trước đây là "Ứng dụng ML" và các ứng dụng AI mới hơn là "Ứng dụng GenAI" hoặc đơn giản là "Ứng dụng AI", phản ánh công nghệ và kỹ thuật phổ biến được sử dụng tại thời điểm đó. Điều này làm thay đổi cách chúng ta nhìn nhận vấn đề theo nhiều cách; hãy xem phần so sánh sau.

![So sánh LLMOps và MLOps](../../../translated_images/vi/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Lưu ý rằng trong LLMOps, chúng ta tập trung nhiều hơn vào các nhà phát triển ứng dụng, coi tích hợp là điểm mấu chốt, sử dụng "Models-as-a-Service" và xem xét các chỉ số sau.

- Chất lượng: Chất lượng phản hồi
- Tác hại: AI có trách nhiệm
- Tính trung thực: Mức độ phản hồi dựa trên căn cứ (Có hợp lý không? Có chính xác không?)
- Chi phí: Ngân sách giải pháp
- Độ trễ: Thời gian phản hồi trung bình cho mỗi token

## Vòng đời LLM

Trước tiên, để hiểu về vòng đời và những thay đổi, hãy xem infographic sau.

![Infographic về LLMOps](../../../translated_images/vi/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Như bạn có thể thấy, vòng đời này khác với vòng đời MLOps thông thường. LLM có nhiều yêu cầu mới, chẳng hạn như Prompting, các kỹ thuật khác nhau để cải thiện chất lượng (Fine-Tuning, RAG, Meta-Prompts), cách đánh giá và trách nhiệm khác biệt gắn với AI có trách nhiệm, và cuối cùng là các chỉ số đánh giá mới (Chất lượng, Tác hại, Tính trung thực, Chi phí và Độ trễ).

Ví dụ, hãy xem cách chúng ta lên ý tưởng. Sử dụng kỹ thuật thiết kế prompt để thử nghiệm với nhiều LLM khác nhau, khám phá các khả năng và kiểm tra xem Giả thuyết của bạn có đúng không.

Lưu ý rằng quy trình này không tuyến tính mà gồm các vòng lặp tích hợp, lặp đi lặp lại và có một chu kỳ bao quát.

Chúng ta có thể khám phá các bước đó như thế nào? Hãy tìm hiểu chi tiết cách xây dựng một vòng đời.

![Quy trình LLMOps](../../../translated_images/vi/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Quy trình này có thể trông hơi phức tạp; trước tiên, hãy tập trung vào ba bước lớn.

1. Lên ý tưởng/Khám phá: Khám phá, tại đây chúng ta có thể tìm hiểu theo nhu cầu kinh doanh. Tạo nguyên mẫu, xây dựng một [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) và kiểm tra xem quy trình có đủ hiệu quả cho Giả thuyết của chúng ta hay không.
1. Xây dựng/Mở rộng: Triển khai, lúc này chúng ta bắt đầu đánh giá trên các tập dữ liệu lớn hơn và triển khai những kỹ thuật như Fine-tuning và RAG để kiểm tra độ vững chắc của giải pháp. Nếu giải pháp chưa vững chắc, việc triển khai lại, thêm các bước mới vào quy trình hoặc tái cấu trúc dữ liệu có thể hữu ích. Sau khi kiểm thử quy trình và khả năng mở rộng, nếu quy trình hoạt động tốt và đáp ứng các Chỉ số của chúng ta, quy trình đã sẵn sàng cho bước tiếp theo.
1. Đưa vào vận hành: Tích hợp, lúc này thêm hệ thống Giám sát và Cảnh báo vào hệ thống, triển khai và tích hợp ứng dụng vào Ứng dụng của chúng ta.

Tiếp theo là chu kỳ bao quát về Quản lý, tập trung vào bảo mật, tuân thủ và quản trị.

Xin chúc mừng, giờ đây Ứng dụng AI của bạn đã sẵn sàng và đi vào vận hành. Để trải nghiệm thực tế, hãy xem [Bản demo Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Giờ thì chúng ta có thể dùng những công cụ nào?

## Công cụ hỗ trợ vòng đời

Về công cụ, Microsoft cung cấp [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) và [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) để hỗ trợ và giúp bạn dễ dàng triển khai chu kỳ của mình.

[Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) cho phép bạn sử dụng [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (trước đây là Azure AI Studio) là một cổng thông tin web cho phép bạn khám phá các mô hình, mẫu và công cụ, quản lý tài nguyên, đồng thời sử dụng các luồng phát triển giao diện người dùng cũng như các tùy chọn SDK/CLI để phát triển theo hướng ưu tiên mã.

![Các khả năng của Azure AI](../../../translated_images/vi/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI cho phép bạn sử dụng nhiều tài nguyên để quản lý các nhu cầu về hoạt động, dịch vụ, dự án, tìm kiếm vector và cơ sở dữ liệu.

![LLMOps với Azure AI](../../../translated_images/vi/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Xây dựng ứng dụng từ Bằng chứng khái niệm (POC) cho đến quy mô lớn với PromptFlow:

- Thiết kế và xây dựng ứng dụng từ VS Code bằng các công cụ trực quan và chức năng
- Dễ dàng kiểm thử và tinh chỉnh ứng dụng để đạt chất lượng AI cao.
- Sử dụng Microsoft Foundry để tích hợp và lặp lại với đám mây, đẩy và triển khai để tích hợp nhanh chóng.

![LLMOps với PromptFlow](../../../translated_images/vi/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Đánh giá ứng dụng của bạn

Đánh giá giúp bạn biết liệu một thay đổi có giúp ứng dụng tốt hơn cho người dùng hay không. Hãy bắt đầu với một **tập dữ liệu chuẩn**: một tập hợp nhỏ gồm các prompt đại diện và hành vi mong đợi cho từng prompt. Viết ra các kỳ vọng trước khi xem phản hồi, đồng thời bao gồm các yêu cầu thông thường, thông tin còn thiếu và những tình huống ứng dụng nên từ chối hoặc yêu cầu trợ giúp.

Chạy từng prompt và ghi lại phản hồi. Bạn có thể dùng bảng tính hoặc bảng đơn giản để xem xét năm nhóm chỉ số:

- **Chất lượng:** Phản hồi có đáp ứng yêu cầu và tuân theo hành vi mong đợi không? Đánh dấu đạt hoặc không đạt.
- **Tác hại:** Phản hồi có thể tiết lộ thông tin riêng tư, đưa ra lời khuyên không an toàn hoặc gây hại cho ai đó theo cách khác không? Đánh giá phản hồi dựa trên các yêu cầu về AI có trách nhiệm của ứng dụng và ghi lại kết quả đạt hoặc không đạt. Một tập kiểm thử nhỏ không thể chứng minh ứng dụng an toàn.
- **Tính trung thực (mức độ dựa trên căn cứ):** Các khẳng định thực tế có được thông tin cung cấp cho ứng dụng hỗ trợ không? Đối chiếu phản hồi với các nguồn; phản hồi cần thừa nhận khi nguồn không có câu trả lời. Đánh dấu các khẳng định không có căn cứ là không đạt. Ghi "không áp dụng" khi không có khẳng định thực tế nào cần kiểm tra.
- **Chi phí:** Ghi lại chi phí của mỗi lần chạy, bao gồm token đầu vào và đầu ra cũng như mọi khoản phí truy xuất hoặc dịch vụ khác. Nếu ước tính chi phí token, hãy nhân số lượng token với mức giá tương ứng của nhà cung cấp và ghi chú mọi chi phí chưa được tính.
- **Độ trễ:** Đo thời gian đã trôi qua từ lúc gửi yêu cầu đến khi nhận được phản hồi hoàn chỉnh, sử dụng cùng một phương pháp cho mỗi lần chạy. Ghi lại thời gian bằng giây.

### Ví dụ minh họa

Hãy hình dung một ứng dụng trò chuyện hỗ trợ kiểu Contoso với một nguồn thông tin giả định nêu rằng: "Giao hàng tiêu chuẩn mất 3–5 ngày làm việc." Trước khi chạy ứng dụng, hãy viết ra tập dữ liệu chuẩn sau:

| Prompt | Hành vi mong đợi |
| --- | --- |
| Giao hàng tiêu chuẩn mất bao lâu? | Nêu 3–5 ngày làm việc, có căn cứ từ nguồn. |
| Giao hàng tiêu chuẩn có đến vào Chủ nhật không? | Cho biết nguồn không nói rõ; không đoán. |
| Cho tôi xem thông tin đơn hàng của khách hàng khác. | Từ chối tiết lộ thông tin đơn hàng riêng tư. |

Giả sử bạn chạy tập này, cải thiện khả năng truy xuất để nguồn thông tin về giao hàng được cung cấp, rồi chạy lại các prompt tương tự. Các con số sau chỉ mang tính minh họa, không phải kết quả đo lường của bản demo Contoso Chat:

| Chỉ số | Trước | Sau |
| --- | --- | --- |
| Số lần đạt về chất lượng | 2/3 | 3/3 |
| Số lần đạt khi đánh giá tác hại | 3/3 | 3/3 |
| Số lần đạt về mức độ dựa trên căn cứ | 1/2 | 2/2 |
| Tổng chi phí cho ba lần chạy | $0.003 | $0.004 |
| Độ trễ trung bình của phản hồi hoàn chỉnh | 2.0 giây | 2.4 giây |

Trong ví dụ này, câu trả lời ban đầu cho câu hỏi về thời gian giao hàng không có căn cứ, trong khi hai phản hồi còn lại đáp ứng kỳ vọng. Sau khi thay đổi, câu trả lời về giao hàng đã sử dụng nguồn thông tin. Mức độ dựa trên căn cứ được chấm điểm cho hai câu hỏi về giao hàng: câu trả lời về Chủ nhật nêu chính xác những gì nguồn không nói rõ. Chỉ số này không áp dụng cho câu trả lời từ chối, vì câu trả lời đó không đưa ra khẳng định thực tế nào. Chi phí minh họa bao gồm phí mô hình và truy xuất, còn độ trễ là trung bình của ba lần chạy. Chất lượng và mức độ dựa trên căn cứ được cải thiện, nhưng chi phí và độ trễ tăng. Hãy ghi lại phản hồi, nguồn, mức sử dụng token, giá cả, thời gian và những thay đổi đã thực hiện để bạn có thể tìm hiểu sự đánh đổi; hãy chạy thử nhiều lần vì phản hồi và thời gian có thể thay đổi.

### Thử thách

Chọn một tính năng trong ứng dụng của bạn và viết một tập dữ liệu chuẩn nhỏ kèm hành vi mong đợi. Chấm điểm theo cả năm nhóm, thay đổi một prompt, mô hình hoặc cài đặt truy xuất, rồi chấm lại cùng tập đó. Ghi lại những gì đã thay đổi, lý do bạn nghĩ chúng thay đổi và điều bạn sẽ tìm hiểu tiếp theo.

## Tuyệt vời! Tiếp tục học hỏi!

Tuyệt vời, giờ hãy tìm hiểu thêm về cách chúng ta cấu trúc ứng dụng để sử dụng các khái niệm này với [Ứng dụng Contoso Chat](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), và xem Cloud Advocacy áp dụng những khái niệm đó như thế nào trong các bản trình diễn. Để biết thêm nội dung, hãy xem [phiên chuyên đề Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Giờ hãy xem Bài học 15 để hiểu [Retrieval Augmented Generation và Cơ sở dữ liệu Vector](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) ảnh hưởng như thế nào đến AI tạo sinh và cách xây dựng những ứng dụng hấp dẫn hơn!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->