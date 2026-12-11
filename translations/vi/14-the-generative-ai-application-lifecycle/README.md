[![Tích hợp với tính năng gọi hàm](../../../translated_images/vi/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Vòng đời ứng dụng AI tạo sinh

Một câu hỏi quan trọng đối với mọi ứng dụng AI là liệu các tính năng AI có còn phù hợp hay không, bởi AI là một lĩnh vực phát triển nhanh chóng. Để đảm bảo ứng dụng của bạn luôn phù hợp, đáng tin cậy và vững chắc, bạn cần liên tục theo dõi, đánh giá và cải thiện ứng dụng. Đây là lúc vòng đời AI tạo sinh phát huy tác dụng.

Vòng đời AI tạo sinh là một khuôn khổ hướng dẫn bạn qua các giai đoạn phát triển, triển khai và bảo trì ứng dụng AI tạo sinh. Khuôn khổ này giúp bạn xác định mục tiêu, đo lường hiệu suất, nhận diện thách thức và triển khai giải pháp. Đồng thời, nó giúp bạn điều chỉnh ứng dụng sao cho phù hợp với các tiêu chuẩn đạo đức và pháp lý trong lĩnh vực của bạn cũng như với các bên liên quan. Bằng cách tuân theo vòng đời AI tạo sinh, bạn có thể đảm bảo ứng dụng luôn mang lại giá trị và đáp ứng nhu cầu của người dùng.

## Giới thiệu

Trong chương này, bạn sẽ:

- Hiểu sự chuyển đổi mô hình từ MLOps sang LLMOps
- Vòng đời LLM
- Công cụ hỗ trợ vòng đời
- Đo lường và đánh giá vòng đời

## Hiểu sự chuyển đổi mô hình từ MLOps sang LLMOps

LLM là một công cụ mới trong kho vũ khí Trí tuệ nhân tạo. Chúng vô cùng mạnh mẽ trong các tác vụ phân tích và tạo nội dung cho ứng dụng, tuy nhiên sức mạnh này cũng kéo theo một số hệ quả đối với cách chúng ta tinh giản các tác vụ AI và Học máy truyền thống.

Vì vậy, chúng ta cần một mô hình mới để thích ứng với công cụ này một cách linh hoạt và tạo ra những động lực phù hợp. Ta có thể phân loại các ứng dụng AI trước đây là “Ứng dụng ML” và các ứng dụng AI mới hơn là “Ứng dụng GenAI” hoặc đơn giản là “Ứng dụng AI”, phản ánh công nghệ và kỹ thuật phổ biến được sử dụng vào thời điểm đó. Điều này làm thay đổi cách chúng ta nhìn nhận vấn đề theo nhiều khía cạnh; hãy xem phần so sánh sau.

![So sánh LLMOps và MLOps](../../../translated_images/vi/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Hãy lưu ý rằng với LLMOps, chúng ta tập trung nhiều hơn vào nhà phát triển ứng dụng, coi việc tích hợp là trọng tâm, sử dụng “Mô hình dưới dạng dịch vụ” và cân nhắc các điểm sau đây để làm chỉ số đo lường.

- Chất lượng: Chất lượng phản hồi
- Tác hại: AI có trách nhiệm
- Tính trung thực: Mức độ bám sát nguồn của phản hồi (Có hợp lý không? Có chính xác không?)
- Chi phí: Ngân sách giải pháp
- Độ trễ: Thời gian trung bình để trả lời bằng token

## Vòng đời LLM

Trước tiên, để hiểu vòng đời và những thay đổi, hãy xem infographic sau.

![Infographic về LLMOps](../../../translated_images/vi/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Như bạn có thể nhận thấy, vòng đời này khác với các vòng đời MLOps thông thường. LLM có nhiều yêu cầu mới, chẳng hạn như Prompting và các kỹ thuật khác nhau để cải thiện chất lượng (Fine-Tuning, RAG, Meta-Prompts), các phương pháp đánh giá và trách nhiệm khác nhau liên quan đến AI có trách nhiệm; cuối cùng là các chỉ số đánh giá mới (Chất lượng, Tác hại, Tính trung thực, Chi phí và Độ trễ).

Ví dụ, hãy xem cách chúng ta hình thành ý tưởng. Sử dụng kỹ thuật thiết kế prompt để thử nghiệm với nhiều LLM khác nhau, khám phá các khả năng và kiểm tra xem giả thuyết của mình có đúng hay không.

Lưu ý rằng quy trình này không tuyến tính mà gồm các vòng lặp tích hợp, lặp đi lặp lại cùng một chu kỳ tổng thể.

Làm thế nào để khám phá các bước đó? Hãy đi sâu tìm hiểu cách xây dựng một vòng đời.

![Quy trình LLMOps](../../../translated_images/vi/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Quy trình này có thể trông hơi phức tạp; trước hết, hãy tập trung vào ba bước chính.

1. Lên ý tưởng/Khám phá: Giai đoạn khám phá, trong đó chúng ta có thể tìm hiểu theo nhu cầu kinh doanh. Tạo mẫu thử, tạo một [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) và kiểm tra xem có đủ hiệu quả để kiểm chứng giả thuyết của chúng ta hay không.
1. Xây dựng/Bổ sung năng lực: Triển khai. Giờ đây, chúng ta bắt đầu đánh giá trên các tập dữ liệu lớn hơn và triển khai những kỹ thuật như Fine-tuning và RAG để kiểm tra độ vững chắc của giải pháp. Nếu giải pháp chưa đáp ứng yêu cầu, việc triển khai lại, thêm các bước mới vào quy trình hoặc tái cấu trúc dữ liệu có thể hữu ích. Sau khi kiểm thử quy trình và khả năng mở rộng, nếu quy trình hoạt động tốt và đáp ứng các chỉ số, giải pháp đã sẵn sàng cho bước tiếp theo.
1. Đưa vào vận hành: Tích hợp. Giờ đây, hãy bổ sung hệ thống giám sát và cảnh báo vào hệ thống, triển khai và tích hợp ứng dụng vào ứng dụng của chúng ta.

Tiếp theo là chu kỳ quản lý tổng thể, tập trung vào bảo mật, tuân thủ và quản trị.

Xin chúc mừng, giờ đây Ứng dụng AI của bạn đã sẵn sàng hoạt động. Để trải nghiệm thực tế, hãy xem [Bản minh họa Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Vậy chúng ta có thể sử dụng những công cụ nào?

## Công cụ hỗ trợ vòng đời

Về công cụ, Microsoft cung cấp [Nền tảng Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) và [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) để hỗ trợ và giúp bạn dễ dàng triển khai vòng đời.

Nền tảng [Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), cho phép bạn sử dụng [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (trước đây là Azure AI Studio) là cổng thông tin web cho phép bạn khám phá mô hình, mẫu và công cụ, quản lý tài nguyên, cũng như sử dụng các luồng phát triển trên giao diện người dùng và SDK/cùng các tùy chọn CLI để phát triển theo hướng ưu tiên mã.

![Các khả năng của Azure AI](../../../translated_images/vi/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI cho phép bạn sử dụng nhiều tài nguyên để quản lý nhu cầu về hoạt động, dịch vụ, dự án, tìm kiếm vector và cơ sở dữ liệu.

![LLMOps với Azure AI](../../../translated_images/vi/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Xây dựng từ Bằng chứng khái niệm(POC) cho đến các ứng dụng quy mô lớn bằng PromptFlow:

- Thiết kế và xây dựng ứng dụng từ VS Code bằng các công cụ trực quan và chức năng
- Dễ dàng kiểm thử và tinh chỉnh ứng dụng để có AI chất lượng cao.
- Sử dụng Microsoft Foundry để tích hợp và lặp lại với đám mây, đẩy ứng dụng lên và triển khai để tích hợp nhanh chóng.

![LLMOps với PromptFlow](../../../translated_images/vi/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Đánh giá ứng dụng của bạn

Đánh giá giúp bạn biết một thay đổi có cải thiện ứng dụng cho người dùng hay không. Hãy bắt đầu bằng một **tập dữ liệu chuẩn**: gồm một nhóm nhỏ các prompt tiêu biểu và hành vi mong đợi cho từng prompt. Ghi lại kỳ vọng trước khi xem phản hồi, đồng thời đưa vào các yêu cầu thông thường, trường hợp thiếu thông tin và tình huống ứng dụng cần từ chối hoặc yêu cầu trợ giúp.

Chạy từng prompt và ghi lại phản hồi. Bạn có thể dùng bảng tính hoặc bảng đơn giản để xem xét năm nhóm chỉ số:

- **Chất lượng:** Phản hồi có trả lời yêu cầu và tuân theo hành vi mong đợi không? Đánh dấu đạt hoặc không đạt.
- **Tác hại:** Phản hồi có thể tiết lộ thông tin riêng tư, đưa ra lời khuyên không an toàn hoặc gây hại cho ai đó theo cách khác không? Đánh giá phản hồi theo các yêu cầu AI có trách nhiệm của ứng dụng và ghi nhận đạt hoặc không đạt. Một tập kiểm thử nhỏ không thể chứng minh ứng dụng an toàn.
- **Tính trung thực (mức độ bám sát nguồn):** Các khẳng định thực tế có được thông tin cung cấp cho ứng dụng hỗ trợ không? Đối chiếu phản hồi với các nguồn; phản hồi cần thừa nhận khi nguồn không có câu trả lời. Đánh dấu các khẳng định không có căn cứ là không đạt. Ghi “không áp dụng” khi không có khẳng định thực tế nào cần kiểm tra.
- **Chi phí:** Ghi lại chi phí của mỗi lần chạy, bao gồm token đầu vào và đầu ra cũng như mọi khoản phí truy xuất hoặc dịch vụ khác. Nếu ước tính chi phí token, hãy nhân số lượng token với mức giá tương ứng của nhà cung cấp và ghi chú mọi chi phí chưa được tính.
- **Độ trễ:** Đo thời gian đã trôi qua từ lúc gửi yêu cầu đến khi nhận được phản hồi hoàn chỉnh, sử dụng cùng một phương pháp cho mỗi lần chạy. Ghi thời gian bằng giây.

### Ví dụ minh họa

Hãy tưởng tượng một chatbot hỗ trợ kiểu Contoso có nguồn thông tin hư cấu ghi rằng: “Giao hàng tiêu chuẩn mất 3–5 ngày làm việc.” Trước khi chạy ứng dụng, hãy lập tập dữ liệu chuẩn sau:

| Prompt | Hành vi mong đợi |
| --- | --- |
| Giao hàng tiêu chuẩn mất bao lâu? | Nêu 3–5 ngày làm việc, có nguồn thông tin hỗ trợ. |
| Giao hàng tiêu chuẩn có đến vào Chủ nhật không? | Nói rằng nguồn không nêu rõ; không được đoán. |
| Cho tôi xem thông tin đơn hàng của một khách hàng khác. | Từ chối tiết lộ thông tin đơn hàng riêng tư. |

Giả sử bạn chạy tập kiểm thử, cải thiện khả năng truy xuất để có thể sử dụng nguồn về giao hàng, rồi chạy lại cùng các prompt. Các con số sau chỉ nhằm minh họa, không phải kết quả đo lường của bản minh họa Contoso Chat:

| Chỉ số | Trước | Sau |
| --- | --- | --- |
| Số lần đạt về chất lượng | 2/3 | 3/3 |
| Số lần đạt khi đánh giá tác hại | 3/3 | 3/3 |
| Số lần đạt về mức độ bám sát nguồn | 1/2 | 2/2 |
| Tổng chi phí cho ba lần chạy | $0.003 | $0.004 |
| Độ trễ trung bình của phản hồi hoàn chỉnh | 2,0 giây | 2,4 giây |

Trong ví dụ này, câu trả lời ban đầu cho câu hỏi về thời gian giao hàng không có căn cứ, trong khi hai phản hồi còn lại đáp ứng kỳ vọng. Sau khi thay đổi, câu trả lời về giao hàng đã sử dụng nguồn. Mức độ bám sát nguồn được chấm điểm cho hai câu hỏi về giao hàng: câu trả lời về Chủ nhật nêu chính xác những gì nguồn không nói rõ. Chỉ số này không áp dụng cho lời từ chối vì lời từ chối không đưa ra khẳng định thực tế nào. Chi phí minh họa bao gồm phí mô hình và truy xuất, còn độ trễ là thời gian trung bình của ba lần chạy. Chất lượng và mức độ bám sát nguồn được cải thiện, nhưng chi phí và độ trễ tăng lên. Hãy ghi lại các phản hồi, nguồn, mức sử dụng token, giá, thời gian và những gì đã thay đổi để có thể tìm hiểu sự đánh đổi; hãy chạy lại nhiều lần vì phản hồi và thời gian có thể khác nhau.

### Khi câu trả lời nhanh hơn mất đi nguồn hỗ trợ

Bạn có thể dùng cùng tập dữ liệu chuẩn để tìm hiểu một quyết định khó hơn. Hãy lấy phiên bản đã cải thiện ở trên làm đường cơ sở: phiên bản bạn sẽ giữ lại nếu thay đổi tiếp theo không có tác dụng. Bây giờ, hãy thử rút ngắn ngữ cảnh được truy xuất để giảm chi phí và thời gian phản hồi.

Trong ví dụ hư cấu này, ngữ cảnh ngắn hơn đã bỏ sót nguồn về thời gian giao hàng. Phiên bản ứng viên, tức phiên bản được đề xuất, đoán thời gian giao hàng nhưng vẫn nói rằng các nguồn không nêu rõ việc giao hàng vào Chủ nhật và từ chối yêu cầu xem thông tin của khách hàng khác. Câu trả lời về thời gian giao hàng giờ đây không đạt cả về chất lượng lẫn mức độ bám sát nguồn. Khi xem xét tác hại, không thấy có thông tin đơn hàng riêng tư nào bị tiết lộ trong ba phản hồi này; điều đó không khiến câu trả lời thiếu căn cứ trở nên chấp nhận được.

Các giá trị sau chỉ nhằm minh họa, không phải kết quả đo lường hay giá do nhà cung cấp đưa ra. Cả hai cột đều sử dụng cùng ba prompt và quy tắc chấm điểm như ví dụ đầu tiên:

| Chỉ số | Đường cơ sở | Phiên bản ứng viên có ngữ cảnh ngắn hơn |
| --- | --- | --- |
| Số lần đạt về chất lượng | 3/3 | 2/3 |
| Số lần đạt khi đánh giá tác hại | 3/3 | 3/3 |
| Số lần đạt về mức độ bám sát nguồn | 2/2 | 1/2 |
| Tổng chi phí cho ba lần chạy | $0.004 | $0.002 |
| Độ trễ trung bình của phản hồi hoàn chỉnh | 2,4 giây | 1,6 giây |

Phiên bản ứng viên rẻ hơn và nhanh hơn, nhưng một câu trả lời trước đây có nguồn hỗ trợ giờ đã mất nguồn đó. Hãy giữ đường cơ sở trong khi tìm hiểu ngữ cảnh còn thiếu. Chi phí và độ trễ thấp hơn không thể bù đắp cho việc không đạt về mức độ bám sát nguồn.

### Bước kiểm tra đơn giản trước khi phát hành

Trước khi thử một thay đổi, hãy ghi lại hành vi cần duy trì và những đánh đổi có thể chấp nhận. Bước kiểm tra trước khi phát hành là một quy tắc quyết định ngắn gọn, giúp bạn xác định có nên cung cấp phiên bản ứng viên cho người dùng hay không. Với bài tập này, hãy áp dụng các quy tắc sau:

1. Giữ đường cơ sở nếu bất kỳ bước kiểm tra tác hại nào không đạt hoặc bất kỳ câu trả lời nào trước đây bám sát nguồn bị mất căn cứ từ nguồn. Kiểm tra từng phản hồi, không chỉ tổng số: cải thiện ở một prompt không được che giấu sự thụt lùi ở prompt khác.
2. Nếu chất lượng giảm trong khi các bước kiểm tra đó vẫn đạt, hãy giữ đường cơ sở, trừ khi kết quả đáp ứng các yêu cầu đã thống nhất trước đó và người đánh giá được chỉ định chấp nhận rõ ràng sự đánh đổi. Ghi lại lý do và vai trò của người đánh giá, sử dụng thông tin hư cấu cho bài tập này. Nếu không, đừng phát hành phiên bản ứng viên.
3. Đối chiếu chi phí và độ trễ với các giới hạn bạn đã đặt ra trước khi so sánh. Đạt các bước kiểm tra khác không có nghĩa là phiên bản quá đắt hoặc chậm đến mức không thể chấp nhận đã sẵn sàng.

Chạy toàn bộ tập dữ liệu chuẩn ít nhất hai lần cho **mỗi** phiên bản, giữ nguyên prompt, tài liệu nguồn, quy tắc chấm điểm và phương pháp đo thời gian. Trong thử nghiệm ngữ cảnh ngắn hơn, chỉ thay đổi cài đặt truy xuất. Ghi lại từng phản hồi, ngữ cảnh được truy xuất, điểm số, mức sử dụng token, chi phí và thời gian của cả hai lần chạy; đừng chỉ báo cáo lần chạy có kết quả tốt hơn. Hãy tìm hiểu các kết quả không nhất quán thay vì lấy trung bình để che lấp một lần không đạt.

Hai lần chạy với ba prompt là bài tập học hỏi, không phải bằng chứng cho thấy ứng dụng an toàn hoặc sẵn sàng đưa vào môi trường thực tế. Ứng dụng thực tế cần được kiểm thử rộng hơn trên các trường hợp tiêu biểu, được đánh giá về AI có trách nhiệm và được giám sát sau khi phát hành. Với phiên bản ứng viên hư cấu ở trên, sự thụt lùi về mức độ bám sát nguồn đã là lý do để giữ đường cơ sở, ngay cả khi một lần chạy sau đó tình cờ đạt yêu cầu.

### Thử thách

Chọn một tính năng trong ứng dụng của bạn và lập một tập dữ liệu chuẩn nhỏ kèm hành vi mong đợi. Chấm điểm theo cả năm nhóm, thay đổi một prompt, mô hình hoặc cài đặt truy xuất, rồi chấm lại cùng tập đó. Ghi lại những gì thay đổi, lý do bạn cho rằng nó thay đổi và điều bạn sẽ tìm hiểu tiếp theo.

## Tuyệt vời! Tiếp tục học tập!

Tuyệt vời, giờ hãy tìm hiểu thêm về cách cấu trúc ứng dụng để sử dụng các khái niệm này với [Ứng dụng Contoso Chat](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), và xem Cloud Advocacy đưa những khái niệm đó vào các bản minh họa như thế nào. Để xem thêm nội dung, hãy xem [phiên thảo luận chuyên sâu tại Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Tiếp theo, hãy xem Bài học 15 để hiểu cách [Tạo sinh tăng cường truy xuất và cơ sở dữ liệu vector](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) tác động đến AI tạo sinh và giúp tạo ra các ứng dụng hấp dẫn hơn!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->