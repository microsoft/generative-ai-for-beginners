# Giới thiệu về các mô hình ngôn ngữ nhỏ dành cho người mới bắt đầu với AI tạo sinh
AI tạo sinh là một lĩnh vực trí tuệ nhân tạo hấp dẫn, tập trung vào việc tạo ra các hệ thống có khả năng tạo nội dung mới. Nội dung này có thể bao gồm văn bản, hình ảnh, âm nhạc và thậm chí cả môi trường ảo hoàn chỉnh. Một trong những ứng dụng thú vị nhất của AI tạo sinh là các mô hình ngôn ngữ.

## Mô hình ngôn ngữ nhỏ là gì?

Mô hình ngôn ngữ nhỏ (SLM) là một biến thể thu nhỏ của mô hình ngôn ngữ lớn (LLM), tận dụng nhiều nguyên tắc và kỹ thuật kiến trúc của LLM, đồng thời có mức tiêu thụ tài nguyên tính toán thấp hơn đáng kể. 

SLM là một tập hợp con của các mô hình ngôn ngữ được thiết kế để tạo văn bản giống như con người. Khác với các mô hình lớn hơn, chẳng hạn như GPT-4, SLM nhỏ gọn và hiệu quả hơn, nhờ đó phù hợp với các ứng dụng có tài nguyên tính toán hạn chế. Dù có kích thước nhỏ hơn, chúng vẫn có thể thực hiện nhiều tác vụ. Thông thường, SLM được tạo ra bằng cách nén hoặc chưng cất LLM, nhằm giữ lại phần lớn chức năng và năng lực ngôn ngữ của mô hình gốc. Việc giảm kích thước mô hình làm giảm độ phức tạp tổng thể, giúp SLM sử dụng bộ nhớ và tài nguyên tính toán hiệu quả hơn. Dù được tối ưu hóa như vậy, SLM vẫn có thể thực hiện nhiều tác vụ xử lý ngôn ngữ tự nhiên (NLP) bao gồm:

- Tạo văn bản: Tạo các câu hoặc đoạn văn mạch lạc và phù hợp với ngữ cảnh.
- Hoàn thành văn bản: Dự đoán và hoàn thành câu dựa trên lời nhắc đã cho.
- Dịch thuật: Chuyển văn bản từ ngôn ngữ này sang ngôn ngữ khác.
- Tóm tắt: Cô đọng các văn bản dài thành bản tóm tắt ngắn hơn, dễ tiếp nhận hơn.

Dù vậy, so với các mô hình lớn hơn, vẫn có một số đánh đổi về hiệu suất hoặc độ sâu của khả năng hiểu. 

## Mô hình ngôn ngữ nhỏ hoạt động như thế nào?
SLM được huấn luyện trên lượng lớn dữ liệu văn bản. Trong quá trình huấn luyện, chúng học các mẫu và cấu trúc của ngôn ngữ, nhờ đó có thể tạo ra văn bản đúng ngữ pháp và phù hợp với ngữ cảnh. Quá trình huấn luyện bao gồm:

- Thu thập dữ liệu: Tập hợp các tập dữ liệu văn bản lớn từ nhiều nguồn khác nhau.
- Tiền xử lý: Làm sạch và sắp xếp dữ liệu để phù hợp cho việc huấn luyện.
- Huấn luyện: Sử dụng các thuật toán học máy để dạy mô hình cách hiểu và tạo văn bản.
- Tinh chỉnh: Điều chỉnh mô hình để cải thiện hiệu suất trên các tác vụ cụ thể.

Sự phát triển của SLM phù hợp với nhu cầu ngày càng tăng về các mô hình có thể triển khai trong môi trường hạn chế tài nguyên, chẳng hạn như thiết bị di động hoặc nền tảng điện toán biên, nơi LLM toàn quy mô có thể không khả thi do đòi hỏi nhiều tài nguyên. Bằng cách tập trung vào hiệu quả, SLM cân bằng giữa hiệu suất và khả năng tiếp cận, cho phép ứng dụng rộng rãi hơn trong nhiều lĩnh vực.

![slm](../../../translated_images/vi/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Mục tiêu học tập

Trong bài học này, chúng tôi mong muốn giới thiệu kiến thức về SLM và kết hợp với Microsoft Phi-3 để tìm hiểu các tình huống khác nhau trong nội dung văn bản, thị giác và MoE.

Sau khi hoàn thành bài học này, bạn sẽ có thể trả lời các câu hỏi sau:

- SLM là gì?
- SLM khác LLM như thế nào?
- Microsoft Phi-3/3.5 Family là gì?
- Làm thế nào để chạy suy luận với Microsoft Phi-3/3.5 Family?

Sẵn sàng chưa? Bắt đầu thôi. Các phần so sánh Phi-3/3.5 dưới đây vẫn là mục tiêu học tập của bài học
. Phép [chẩn đoán văn bản Foundry Local](#foundry-local-text-diagnostic)
kiểm tra một mô hình Phi được lưu trong bộ nhớ đệm riêng; phép kiểm tra này không hoàn thành các bài tập về thị giác hoặc
mixture-of-experts.

## Sự khác biệt giữa mô hình ngôn ngữ lớn (LLM) và mô hình ngôn ngữ nhỏ (SLM)

Cả LLM lẫn SLM đều dựa trên các nguyên lý nền tảng của học máy xác suất, với những cách tiếp cận tương tự trong thiết kế kiến trúc, phương pháp huấn luyện, quy trình tạo dữ liệu và kỹ thuật đánh giá mô hình. Tuy nhiên, có một số yếu tố then chốt tạo nên sự khác biệt giữa hai loại mô hình này.

## Ứng dụng của mô hình ngôn ngữ nhỏ

SLM có nhiều ứng dụng, bao gồm:

- Chatbot: Cung cấp hỗ trợ khách hàng và trò chuyện với người dùng.
- Sáng tạo nội dung: Hỗ trợ người viết bằng cách đưa ra ý tưởng hoặc thậm chí soạn thảo toàn bộ bài viết.
- Giáo dục: Giúp học sinh làm bài tập viết hoặc học ngôn ngữ mới.
- Khả năng tiếp cận: Tạo công cụ cho người khuyết tật, chẳng hạn như hệ thống chuyển văn bản thành giọng nói.

**Kích thước**
  
Một điểm khác biệt chính giữa LLM và SLM là quy mô của mô hình. LLM, chẳng hạn như ChatGPT (GPT-4), có thể chứa ước tính 1,76 nghìn tỷ tham số, trong khi các SLM mã nguồn mở như Mistral 7B được thiết kế với số tham số ít hơn đáng kể — khoảng 7 tỷ. Sự chênh lệch này chủ yếu xuất phát từ khác biệt về kiến trúc mô hình và quy trình huấn luyện. Chẳng hạn, ChatGPT sử dụng cơ chế tự chú ý trong khuôn khổ bộ mã hóa-bộ giải mã, còn Mistral 7B sử dụng cơ chế chú ý cửa sổ trượt, cho phép huấn luyện hiệu quả hơn trong mô hình chỉ có bộ giải mã. Sự khác biệt về kiến trúc này ảnh hưởng sâu sắc đến độ phức tạp và hiệu suất của các mô hình.

**Khả năng hiểu**

SLM thường được tối ưu hóa để hoạt động trong các lĩnh vực cụ thể, nhờ đó có tính chuyên biệt cao nhưng khả năng hiểu ngữ cảnh rộng trên nhiều lĩnh vực kiến thức có thể bị hạn chế. Ngược lại, LLM hướng đến việc mô phỏng trí thông minh giống con người ở cấp độ toàn diện hơn. Được huấn luyện trên các tập dữ liệu lớn và đa dạng, LLM được thiết kế để hoạt động tốt trên nhiều lĩnh vực, mang lại tính linh hoạt và khả năng thích ứng cao hơn. Vì vậy, LLM phù hợp hơn với phạm vi tác vụ hạ nguồn rộng hơn, chẳng hạn như xử lý ngôn ngữ tự nhiên và lập trình.

**Tính toán**

Việc huấn luyện và triển khai LLM tiêu tốn nhiều tài nguyên, thường đòi hỏi cơ sở hạ tầng tính toán đáng kể, bao gồm các cụm GPU quy mô lớn. Ví dụ, để huấn luyện một mô hình như ChatGPT từ đầu có thể cần hàng nghìn GPU trong thời gian dài. Ngược lại, SLM có số lượng tham số ít hơn nên dễ tiếp cận hơn về mặt tài nguyên tính toán. Các mô hình như Mistral 7B có thể được huấn luyện và chạy trên máy cục bộ được trang bị GPU ở mức vừa phải, dù quá trình huấn luyện vẫn cần nhiều GPU hoạt động trong vài giờ.

**Thiên kiến**

Thiên kiến là một vấn đề đã được ghi nhận ở LLM, chủ yếu do đặc điểm của dữ liệu huấn luyện. Các mô hình này thường dựa vào dữ liệu thô, công khai trên internet; dữ liệu có thể thể hiện không đầy đủ hoặc sai lệch về một số nhóm, đưa vào các nhãn không chính xác, hoặc phản ánh thiên kiến ngôn ngữ chịu ảnh hưởng của phương ngữ, khác biệt địa lý và quy tắc ngữ pháp. Ngoài ra, độ phức tạp của kiến trúc LLM có thể vô tình làm trầm trọng thêm thiên kiến, vốn có thể không được phát hiện nếu không tinh chỉnh cẩn thận. Mặt khác, SLM được huấn luyện trên các tập dữ liệu giới hạn hơn và theo từng lĩnh vực cụ thể nên vốn ít bị ảnh hưởng bởi những thiên kiến như vậy hơn, dù không hoàn toàn miễn nhiễm.

**Suy luận**

Kích thước nhỏ hơn mang lại cho SLM lợi thế đáng kể về tốc độ suy luận, cho phép chúng tạo đầu ra hiệu quả trên phần cứng cục bộ mà không cần xử lý song song quy mô lớn. Ngược lại, LLM thường cần nhiều tài nguyên tính toán song song để đạt thời gian suy luận chấp nhận được do kích thước và độ phức tạp của chúng. Khi có nhiều người dùng đồng thời, thời gian phản hồi của LLM còn chậm hơn, đặc biệt khi triển khai ở quy mô lớn.

Tóm lại, dù LLM và SLM đều có nền tảng chung là học máy, chúng khác nhau đáng kể về kích thước mô hình, yêu cầu tài nguyên, khả năng hiểu ngữ cảnh, mức độ dễ bị ảnh hưởng bởi thiên kiến và tốc độ suy luận. Những khác biệt này phản ánh mức độ phù hợp của từng loại với các trường hợp sử dụng khác nhau: LLM linh hoạt hơn nhưng tiêu tốn nhiều tài nguyên, còn SLM hiệu quả hơn trong các lĩnh vực chuyên biệt và cần ít tài nguyên tính toán hơn.

***Lưu ý: Trong bài học này, chúng ta sẽ giới thiệu SLM thông qua Microsoft Phi-3 / 3.5 làm ví dụ.***

## Giới thiệu Phi-3 / Family Phi-3.5

Phi-3 / 3.5 Family chủ yếu hướng đến các trường hợp sử dụng văn bản, thị giác và Agent (MoE) :

### Phi-3 / 3.5 Instruct

Chủ yếu dùng để tạo văn bản, hoàn thành hội thoại và trích xuất thông tin nội dung, v.v.

**Phi-3-mini**

Mô hình ngôn ngữ 3.8B được cung cấp trên Microsoft Foundry và phân phối qua Hugging Face và Ollama. Hiện ưu đãi do Microsoft lưu trữ đã ngừng; cần kiểm tra riêng các trọng số có thể tải xuống và môi trường chạy cục bộ. Các mô hình Phi-3 có kết quả vượt trội đáng kể so với những mô hình ngôn ngữ có kích thước tương đương hoặc lớn hơn trên các phép đo chuẩn chính (xem các số liệu đo chuẩn bên dưới; số càng cao càng tốt). Phi-3-mini vượt trội hơn các mô hình có kích thước gấp đôi, trong khi Phi-3-small và Phi-3-medium vượt trội hơn các mô hình lớn hơn, bao gồm GPT-3.5.

**Phi-3-small và medium**

Chỉ với 7B tham số, Phi-3-small vượt GPT-3.5T trên nhiều phép đo chuẩn về ngôn ngữ, suy luận, lập trình và toán học.

Phi-3-medium với 14B tham số tiếp tục xu hướng này và vượt trội hơn Gemini 1.0 Pro.

**Phi-3.5-mini**

Có thể xem đây là phiên bản nâng cấp của Phi-3-mini. Số lượng tham số không đổi, nhưng khả năng hỗ trợ nhiều ngôn ngữ được cải thiện (hỗ trợ hơn 20 ngôn ngữ: tiếng Ả Rập, tiếng Trung, tiếng Séc, tiếng Đan Mạch, tiếng Hà Lan, tiếng Anh, tiếng Phần Lan, tiếng Pháp, tiếng Đức, tiếng Hebrew, tiếng Hungary, tiếng Ý, tiếng Nhật, tiếng Hàn, tiếng Na Uy, tiếng Ba Lan, tiếng Bồ Đào Nha, tiếng Nga, tiếng Tây Ban Nha, tiếng Thụy Điển, tiếng Thái, tiếng Thổ Nhĩ Kỳ, tiếng Ukraina) ​​và tăng cường khả năng xử lý ngữ cảnh dài.

Phi-3.5-mini với 3.8B tham số vượt trội hơn các mô hình ngôn ngữ cùng kích thước và ngang bằng với các mô hình có kích thước gấp đôi.

### Phi-3 / 3.5 Vision

Có thể xem mô hình Instruct của Phi-3/3.5 là khả năng hiểu của Phi, còn Vision là thứ giúp Phi có đôi mắt để hiểu thế giới.


**Phi-3-Vision**

Chỉ với 4.2B tham số, Phi-3-vision tiếp tục xu hướng này và vượt trội hơn các mô hình lớn hơn như Claude-3 Haiku và Gemini 1.0 Pro V trong các tác vụ suy luận thị giác tổng quát, OCR, hiểu bảng và sơ đồ.


**Phi-3.5-Vision**

Phi-3.5-Vision cũng là phiên bản nâng cấp của Phi-3-Vision, bổ sung hỗ trợ nhiều hình ảnh. Có thể xem đây là một cải tiến về thị giác: mô hình không chỉ nhìn thấy hình ảnh mà còn có thể xem video.

Phi-3.5-vision vượt trội hơn các mô hình lớn hơn như Claude-3.5 Sonnet và Gemini 1.5 Flash trong các tác vụ OCR, hiểu bảng và biểu đồ, đồng thời ngang bằng trong các tác vụ suy luận kiến thức thị giác tổng quát. Hỗ trợ đầu vào nhiều khung hình, tức là suy luận trên nhiều hình ảnh đầu vào


### Phi-3.5-MoE

***Hỗn hợp chuyên gia(MoE)*** cho phép tiền huấn luyện mô hình với lượng tính toán ít hơn nhiều; điều này nghĩa là bạn có thể tăng đáng kể quy mô mô hình hoặc tập dữ liệu với cùng ngân sách tính toán như mô hình dày đặc. Cụ thể, trong giai đoạn tiền huấn luyện, mô hình MoE có thể đạt chất lượng tương đương mô hình dày đặc nhanh hơn nhiều.

Phi-3.5-MoE gồm 16 mô-đun chuyên gia, mỗi mô-đun 3.8B. Với chỉ 6.6B tham số đang hoạt động, Phi-3.5-MoE đạt mức suy luận, hiểu ngôn ngữ và toán học tương đương với các mô hình lớn hơn nhiều

Chúng ta có thể sử dụng mô hình thuộc Phi-3/3.5 Family tùy theo từng trường hợp sử dụng. Không giống LLM, bạn có thể triển khai Phi-3/3.5-mini hoặc Phi-3/3.5-Vision trên các thiết bị biên.


## Cách sử dụng các mô hình thuộc/Phi-3.5 Family

Chúng tôi hy vọng sử dụng Phi-3/3.5 trong nhiều trường hợp khác nhau. Tiếp theo, chúng ta sẽ sử dụng Phi-3/3.5 theo từng trường hợp sử dụng.

![phi3](../../../translated_images/vi/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Suy luận qua API đám mây

**Các mô hình Microsoft Foundry**

> **Lưu ý:** GitHub Models đã ngừng hoạt động vào cuối tháng 7 năm 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) là dịch vụ thay thế trực tiếp.

> **Trở ngại về vòng đời (đã kiểm tra ngày 11 tháng 12 năm 2026):** Các ưu đãi lưu trữ Phi-3/3.5 đã bị ngừng cung cấp trên Microsoft Foundry. Các phiên bản kế nhiệm Phi-4 được lưu trữ sẽ ngừng hoạt động vào **ngày 17 tháng 1 năm 2027**, nên không đáp ứng mốc đánh giá của khóa học là **ngày 11 tháng 6 năm 2027** . Không triển khai chúng làm giải pháp thay thế trong sáu tháng. Xem [đánh giá vòng đời của nhà cung cấp](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Các phần so sánh dưới đây trình bày những tình huống giảng dạy ban đầu, không phải
khuyến nghị triển khai hiện tại. Trọng số có thể tải xuống, môi trường chạy cục bộ và dịch vụ lưu trữ của bên thứ ba có giấy phép và chính sách hỗ trợ riêng; không mục nào được chứng nhận theo
ngày ngừng cung cấp
của ưu đãi do Microsoft lưu trữ.

- Bản minh họa: So sánh hiệu quả của Phi-3-mini và Phi-3.5-mini trong các tình huống tiếng Trung

![phi3](../../../translated_images/vi/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/vi/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Các bài tập đám mây về văn bản, thị giác và MoE vẫn bị chặn cho đến khi xác minh được phương án lưu trữ Phi được hỗ trợ
trong khoảng thời gian học tập bắt buộc. Mô hình chỉ xử lý văn bản
không thể thay thế mô hình thị giác, và suy luận với mô hình dày đặc không minh họa được
MoE. Bộ [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
cung cấp thông tin nền về triển khai, nhưng các ví dụ trong đó cũng cần được kiểm tra về vòng đời
và khả năng như trên.


**NVIDIA NIM**

Ngoài danh mục Microsoft Foundry Models dựa trên đám mây, bạn cũng có thể sử dụng [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) để thực hiện các lệnh gọi liên quan. Bạn có thể truy cập NVIDIA NIM để thực hiện các lệnh gọi API của Phi-3/3.5 Family. NVIDIA NIM (NVIDIA Inference Microservices) là một bộ vi dịch vụ suy luận được tăng tốc, thiết kế để giúp nhà phát triển triển khai mô hình AI hiệu quả trong nhiều môi trường, bao gồm đám mây, trung tâm dữ liệu và máy trạm.

Dưới đây là một số tính năng chính của NVIDIA NIM:

- **Dễ triển khai:** NIM cho phép triển khai các mô hình AI chỉ bằng một lệnh, giúp dễ dàng tích hợp vào các quy trình làm việc hiện có.
- **Hiệu năng được tối ưu hóa:** NIM tận dụng các công cụ suy luận được NVIDIA tối ưu hóa trước, chẳng hạn như TensorRT và TensorRT-LLM, để đảm bảo độ trễ thấp và thông lượng cao.
- **Khả năng mở rộng:** NIM hỗ trợ tự động mở rộng quy mô trên Kubernetes, giúp xử lý hiệu quả khối lượng công việc biến động.
- **Bảo mật và quyền kiểm soát:** Các tổ chức có thể duy trì quyền kiểm soát dữ liệu và ứng dụng bằng cách tự lưu trữ các vi dịch vụ NIM trên cơ sở hạ tầng do mình quản lý.
- **API tiêu chuẩn:** NIM cung cấp các API tiêu chuẩn của ngành, giúp dễ dàng xây dựng và tích hợp các ứng dụng AI như chatbot, trợ lý AI, v.v.

NIM là một phần của NVIDIA AI Enterprise, với mục tiêu đơn giản hóa việc triển khai và đưa các mô hình AI vào vận hành, đồng thời đảm bảo chúng chạy hiệu quả trên GPU NVIDIA.

- Bản demo: Sử dụng NVIDIA NIM để gọi Phi-3.5-Vision-API  [[Nhấp vào liên kết này](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Chạy Phi-3/3.5 cục bộ
Suy luận đối với Phi-3 hoặc bất kỳ mô hình ngôn ngữ nào như GPT-3 là quá trình tạo câu trả lời hoặc dự đoán dựa trên thông tin đầu vào mà mô hình nhận được. Khi bạn cung cấp lời nhắc hoặc câu hỏi cho Phi-3, mô hình sử dụng mạng nơ-ron đã được huấn luyện để suy ra câu trả lời phù hợp và có khả năng nhất bằng cách phân tích các mẫu và mối quan hệ trong dữ liệu huấn luyện.

**Hugging Face Transformer**
Hugging Face Transformers là một thư viện mạnh mẽ được thiết kế cho xử lý ngôn ngữ tự nhiên (NLP) và các tác vụ học máy khác. Dưới đây là một số điểm chính về thư viện này:

1. **Mô hình được huấn luyện trước**: Thư viện cung cấp hàng nghìn mô hình được huấn luyện trước, có thể dùng cho nhiều tác vụ như phân loại văn bản, nhận dạng thực thể có tên, trả lời câu hỏi, tóm tắt, dịch thuật và tạo văn bản.

2. **Khả năng tương tác giữa các framework**: Thư viện hỗ trợ nhiều framework học sâu, bao gồm PyTorch, TensorFlow và JAX. Nhờ đó, bạn có thể huấn luyện mô hình trong một framework rồi sử dụng mô hình đó trong framework khác.

3. **Khả năng đa phương thức**: Ngoài NLP, Hugging Face Transformers còn hỗ trợ các tác vụ thị giác máy tính (ví dụ: phân loại hình ảnh, phát hiện đối tượng) và xử lý âm thanh (ví dụ: nhận dạng giọng nói, phân loại âm thanh).

4. **Dễ sử dụng**: Thư viện cung cấp API và công cụ giúp dễ dàng tải xuống và tinh chỉnh mô hình, phù hợp với cả người mới bắt đầu lẫn chuyên gia.

5. **Cộng đồng và tài nguyên**: Hugging Face có một cộng đồng sôi nổi cùng tài liệu, hướng dẫn và chỉ dẫn phong phú để giúp người dùng bắt đầu và khai thác tối đa thư viện.
[tài liệu chính thức](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) hoặc [kho GitHub của họ](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Đây là phương pháp được sử dụng phổ biến nhất, nhưng cũng yêu cầu tăng tốc GPU. Xét cho cùng, các tình huống như Vision và MoE cần rất nhiều phép tính, nên sẽ chạy rất chậm trên CPU nếu không được lượng tử hóa.


- Bản demo: Sử dụng Transformer để gọi Phi-3.5-Instruct [Nhấp vào liên kết này](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Bản demo: Sử dụng Transformer để gọi Phi-3.5-Vision [Nhấp vào liên kết này](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Bản demo: Sử dụng Transformer để gọi Phi-3.5-MoE [Nhấp vào liên kết này](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) là một nền tảng được thiết kế để giúp chạy các mô hình ngôn ngữ lớn dễ dàng hơn (LLM) cục bộ trên máy của bạn. Nền tảng này hỗ trợ nhiều mô hình như Llama 3.1, Phi 3, Mistral và Gemma 2. Nền tảng đơn giản hóa quy trình bằng cách đóng gói trọng số mô hình, cấu hình và dữ liệu thành một gói duy nhất, giúp người dùng dễ dàng tùy chỉnh và tạo mô hình của riêng mình hơn. Ollama có sẵn cho macOS, Linux và Windows. Đây là công cụ tuyệt vời nếu bạn muốn thử nghiệm hoặc triển khai LLM mà không phụ thuộc vào dịch vụ đám mây. Ollama là cách trực tiếp nhất; bạn chỉ cần chạy lệnh sau.


```bash

ollama run phi3.5

```

### Chẩn đoán văn bản Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) thực hiện
suy luận trên phần cứng của riêng bạn mà không cần đăng ký dịch vụ đám mây hoặc khóa API mô hình.
Quá trình cài đặt ban đầu, tải xuống mô hình và tải xuống nhà cung cấp thực thi cần có
kết nối mạng và đủ dung lượng đĩa. Một **nhà cung cấp thực thi** là
thành phần thời gian chạy thực thi mô hình trên CPU, GPU hoặc NPU.

Chẩn đoán tùy chọn này đã được kiểm tra bằng CLI **0.14.0** và biến thể CPU đã lưu trong bộ nhớ đệm
biến thể **`Phi-4-mini-instruct-generic-cpu:5`**. Cả yêu cầu từ CLI lẫn OpenAI SDK
đều trả về văn bản. Các thành phần [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
và [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
đang ở dạng xem trước: tài liệu của chúng cho phép thay đổi gây lỗi mà không cần thông báo.
**Chưa xác minh được thời hạn hỗ trợ sáu tháng.** Hãy xem đây là một chẩn đoán văn bản hiện tại
chứ không phải là phần hoàn thành bài học này hay nội dung thay thế cho các phòng thực hành trên đám mây.

Cài đặt môi trường thời gian chạy theo [hướng dẫn thiết lập Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Chạy lệnh sau trên máy gốc của bạn, không chạy bên trong Codespaces hay một
container phát triển. Trong CLI 0.14.0, hãy kiểm tra máy chủ hiện có và mô hình được chọn:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Nếu chưa có máy chủ nào đang chạy, hãy khởi động máy chủ bằng lệnh `foundry server start`. Nếu mô hình được chọn
chưa được lưu trong bộ nhớ đệm, trước tiên hãy xem xét giấy phép, kích thước tải xuống và phần cứng được hỗ trợ.
Việc tải xuống là một thao tác riêng biệt, cần được thực hiện rõ ràng:

```shell
foundry model download phi-4-mini
```

Khi mô hình đã được lưu trong bộ nhớ đệm, hãy thử một yêu cầu ngắn. Thao tác này kiểm tra khả năng tạo nội dung, chứ không kiểm tra
độ chính xác hoặc thời hạn hỗ trợ của mô hình:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Tiếp theo, hãy sử dụng môi trường Python của khóa học với `openai` gói đã được cài đặt.
Từ thư mục gốc của kho lưu trữ, hãy chạy [chẩn đoán Python](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Tập lệnh đọc địa chỉ loopback hiện tại của máy chủ và ID mô hình thực tế
được CLI chọn. Tập lệnh không tải xuống mô hình, khởi động máy chủ hoặc sử dụng thông tin xác thực đám mây.
Cổng có thể thay đổi giữa các lần chạy, vì vậy đừng sao chép địa chỉ cũ.
Nếu mô hình được chọn chưa được lưu trong bộ nhớ đệm hoặc máy chủ chưa sẵn sàng, tập lệnh sẽ dừng và đưa ra
giải thích.

Foundry Local sử dụng `/v1/chat/completions` tại đây, chứ không sử dụng tuyến đám mây
`/openai/v1/responses` Tuyển chọn. Khóa giữ chỗ chỉ cần thiết cho giao diện OpenAI
client; đây không phải là bí mật Azure. Chỉ thay thế endpoint thì không thể chuyển các bài tập của khóa học về lịch sử Responses, embedding, hình ảnh, agent được lưu trữ hoặc
tinh chỉnh. Không có bài tập thị giác, MoE hay thực thi công cụ cục bộ nào được
xác thực trong chẩn đoán này.
Trong chẩn đoán này.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) là một công cụ tăng tốc học máy đa nền tảng dành cho suy luận và huấn luyện. ONNX Runtime for Generative AI (GENAI) là công cụ mạnh mẽ giúp bạn chạy hiệu quả các mô hình AI tạo sinh trên nhiều nền tảng. 

## ONNX Runtime là gì?
ONNX Runtime là một dự án mã nguồn mở cho phép suy luận hiệu năng cao trên các mô hình học máy. Dự án hỗ trợ các mô hình ở định dạng Open Neural Network Exchange (ONNX) — một tiêu chuẩn để biểu diễn mô hình học máy. ONNX Runtime có thể tăng tốc trải nghiệm khách hàng và giảm chi phí, đồng thời hỗ trợ các mô hình từ những framework học sâu như PyTorch và TensorFlow/Keras cũng như các thư viện học máy cổ điển như scikit-learn, LightGBM, XGBoost, v.v. ONNX Runtime tương thích với nhiều loại phần cứng, trình điều khiển và hệ điều hành, đồng thời mang lại hiệu năng tối ưu bằng cách tận dụng bộ tăng tốc phần cứng khi phù hợp, kết hợp với các tối ưu hóa và phép biến đổi đồ thị.

## AI tạo sinh là gì?
AI tạo sinh là các hệ thống AI có thể tạo nội dung mới, chẳng hạn như văn bản, hình ảnh hoặc âm nhạc, dựa trên dữ liệu dùng để huấn luyện chúng. Ví dụ gồm các mô hình ngôn ngữ như GPT-3 và mô hình tạo hình ảnh như Stable Diffusion. Thư viện ONNX Runtime for GenAI cung cấp vòng lặp AI tạo sinh cho các mô hình ONNX, bao gồm suy luận bằng ONNX Runtime, xử lý logits, tìm kiếm và lấy mẫu, cũng như quản lý bộ nhớ đệm KV.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI mở rộng các khả năng của ONNX Runtime để hỗ trợ các mô hình AI tạo sinh. Dưới đây là một số tính năng chính:

- **Hỗ trợ nhiều nền tảng:** Thư viện hoạt động trên nhiều nền tảng, bao gồm Windows, Linux, macOS, Android và iOS.
- **Hỗ trợ mô hình:** Thư viện hỗ trợ nhiều mô hình AI tạo sinh phổ biến như LLaMA, GPT-Neo, BLOOM, v.v.
- **Tối ưu hóa hiệu năng:** Thư viện bao gồm các tối ưu hóa cho nhiều bộ tăng tốc phần cứng như GPU NVIDIA, GPU AMD và nhiều loại khác2.
- **Dễ sử dụng:** Thư viện cung cấp API để dễ dàng tích hợp vào ứng dụng, cho phép bạn tạo văn bản, hình ảnh và nội dung khác chỉ với một lượng mã tối thiểu
- Người dùng có thể gọi phương thức generate cấp cao() hoặc chạy từng vòng lặp của mô hình trong một vòng lặp, tạo từng token một và tùy chọn cập nhật các tham số tạo nội dung ngay trong vòng lặp.
- ONNX Runtime cũng hỗ trợ tìm kiếm tham lam/tìm kiếm beam và lấy mẫu TopP, TopK để tạo chuỗi token, cùng chức năng xử lý logits tích hợp như hình phạt lặp lại. Bạn cũng có thể dễ dàng thêm cách tính điểm tùy chỉnh.

## Bắt đầu
Để bắt đầu với ONNX Runtime for GENAI, bạn có thể làm theo các bước sau:

### Cài đặt ONNX Runtime:
```Python
pip install onnxruntime
```
### Cài đặt các tiện ích mở rộng Generative AI:
```Python
pip install onnxruntime-genai
```

### Chạy mô hình: Dưới đây là một ví dụ Python đơn giản:
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### Bản demo: Sử dụng ONNX Runtime GenAI để gọi Phi-3.5-Vision


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


**Khác**

Ngoài các phương pháp tham khảo ONNX Runtime, Ollama và Foundry Local, chúng ta cũng có thể tham khảo các mô hình định lượng dựa trên những phương pháp tham khảo mô hình do các nhà sản xuất khác nhau cung cấp. Ví dụ: framework Apple MLX với Apple Metal, Qualcomm QNN với NPU, Intel OpenVINO với CPU/GPU, v.v. Bạn cũng có thể tìm hiểu thêm nội dung trong [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Thêm

Chúng ta đã tìm hiểu những kiến thức cơ bản về Phi-3/3.5 Family, nhưng để tìm hiểu thêm về SLM, chúng ta cần thêm kiến thức. Bạn có thể tìm thấy câu trả lời trong Phi-3 Cookbook. Nếu muốn tìm hiểu thêm, vui lòng truy cập [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->