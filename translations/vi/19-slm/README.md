# Giới thiệu về Mô hình Ngôn ngữ Nhỏ trong AI Tạo sinh dành cho Người mới bắt đầu
AI tạo sinh là một lĩnh vực trí tuệ nhân tạo hấp dẫn, tập trung vào việc tạo ra các hệ thống có khả năng tạo nội dung mới. Nội dung này có thể đa dạng từ văn bản, hình ảnh đến âm nhạc và thậm chí là toàn bộ môi trường ảo. Một trong những ứng dụng thú vị nhất của AI tạo sinh nằm trong lĩnh vực mô hình ngôn ngữ.

## Mô hình ngôn ngữ nhỏ là gì?

Mô hình ngôn ngữ nhỏ (SLM) là một biến thể thu gọn của mô hình ngôn ngữ lớn (LLM), tận dụng nhiều nguyên tắc và kỹ thuật kiến trúc của LLM, đồng thời có mức tiêu thụ tài nguyên tính toán thấp hơn đáng kể. 

SLM là một nhóm con của mô hình ngôn ngữ, được thiết kế để tạo văn bản giống như con người. Không giống như các mô hình lớn hơn, chẳng hạn như GPT-4, SLM nhỏ gọn và hiệu quả hơn, nên phù hợp với những ứng dụng có tài nguyên tính toán hạn chế. Dù có kích thước nhỏ hơn, chúng vẫn có thể thực hiện nhiều tác vụ khác nhau. Thông thường, SLM được tạo ra bằng cách nén hoặc chưng cất LLM, với mục tiêu giữ lại phần lớn chức năng và năng lực ngôn ngữ của mô hình gốc. Việc giảm kích thước mô hình làm giảm độ phức tạp tổng thể, giúp SLM sử dụng bộ nhớ và tài nguyên tính toán hiệu quả hơn. Dù đã được tối ưu hóa như vậy, SLM vẫn có thể thực hiện nhiều tác vụ xử lý ngôn ngữ tự nhiên (NLP):

- Tạo văn bản: Tạo các câu hoặc đoạn văn mạch lạc và phù hợp với ngữ cảnh.
- Hoàn thành văn bản: Dự đoán và hoàn thành câu dựa trên lời nhắc được cung cấp.
- Dịch thuật: Chuyển văn bản từ ngôn ngữ này sang ngôn ngữ khác.
- Tóm tắt: Cô đọng những đoạn văn bản dài thành các bản tóm tắt ngắn hơn, dễ tiếp thu hơn.

Dù vậy, hiệu suất hoặc độ sâu trong khả năng hiểu có thể bị đánh đổi phần nào so với các mô hình lớn hơn. 

## Mô hình ngôn ngữ nhỏ hoạt động như thế nào?
SLM được huấn luyện bằng lượng lớn dữ liệu văn bản. Trong quá trình huấn luyện, chúng học các quy luật và cấu trúc của ngôn ngữ, nhờ đó có thể tạo ra văn bản đúng ngữ pháp và phù hợp với ngữ cảnh. Quá trình huấn luyện bao gồm:

- Thu thập dữ liệu: Thu thập các tập dữ liệu văn bản lớn từ nhiều nguồn khác nhau.
- Tiền xử lý: Làm sạch và sắp xếp dữ liệu để phù hợp cho việc huấn luyện.
- Huấn luyện: Sử dụng các thuật toán học máy để dạy mô hình cách hiểu và tạo văn bản.
- Tinh chỉnh: Điều chỉnh mô hình để cải thiện hiệu suất trên các tác vụ cụ thể.

Việc phát triển SLM phù hợp với nhu cầu ngày càng tăng về các mô hình có thể triển khai trong môi trường bị giới hạn tài nguyên, chẳng hạn như thiết bị di động hoặc nền tảng điện toán biên, nơi LLM quy mô đầy đủ có thể không thực tế do đòi hỏi nhiều tài nguyên. Bằng cách tập trung vào hiệu quả, SLM cân bằng hiệu suất với khả năng tiếp cận, cho phép ứng dụng rộng rãi hơn trong nhiều lĩnh vực.

![slm](../../../translated_images/vi/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Mục tiêu học tập

Trong bài học này, chúng tôi mong muốn giới thiệu kiến thức về SLM và kết hợp với Microsoft Phi-3 để tìm hiểu các tình huống khác nhau trong nội dung văn bản, thị giác và MoE.

Khi kết thúc bài học này, bạn sẽ có thể trả lời các câu hỏi sau:

- SLM là gì?
- SLM khác LLM như thế nào?
- Họ Microsoft Phi-3/3.5 là gì?
- Làm thế nào để chạy suy luận với họ Microsoft Phi-3/3.5?

Sẵn sàng chưa? Hãy bắt đầu.

## Điểm khác biệt giữa Mô hình ngôn ngữ lớn (LLM) và Mô hình ngôn ngữ nhỏ (SLM)

Cả LLM và SLM đều được xây dựng dựa trên các nguyên tắc nền tảng của học máy xác suất, áp dụng những phương pháp tương tự trong thiết kế kiến trúc, phương pháp huấn luyện, quy trình tạo dữ liệu và kỹ thuật đánh giá mô hình. Tuy nhiên, có một số yếu tố then chốt phân biệt hai loại mô hình này.

## Ứng dụng của Mô hình ngôn ngữ nhỏ

SLM có nhiều ứng dụng, bao gồm:

- Chatbot: Cung cấp hỗ trợ khách hàng và tương tác với người dùng theo cách thức hội thoại.
- Sáng tạo nội dung: Hỗ trợ người viết bằng cách đưa ra ý tưởng hoặc thậm chí soạn thảo toàn bộ bài viết.
- Giáo dục: Giúp học sinh, sinh viên làm bài tập viết hoặc học ngôn ngữ mới.
- Khả năng tiếp cận: Tạo công cụ cho người khuyết tật, chẳng hạn như hệ thống chuyển văn bản thành giọng nói.

**Kích thước**
  
Một điểm khác biệt cơ bản giữa LLM và SLM nằm ở quy mô của mô hình. LLM, chẳng hạn như ChatGPT (GPT-4), có thể chứa ước tính 1.76 nghìn tỷ tham số, trong khi các SLM mã nguồn mở như Mistral 7B được thiết kế với số lượng tham số ít hơn đáng kể—khoảng 7 tỷ. Sự chênh lệch này chủ yếu bắt nguồn từ khác biệt về kiến trúc mô hình và quy trình huấn luyện. Ví dụ, ChatGPT sử dụng cơ chế tự chú ý trong khuôn khổ bộ mã hóa-bộ giải mã, trong khi Mistral 7B sử dụng cơ chế chú ý cửa sổ trượt, cho phép huấn luyện hiệu quả hơn trong mô hình chỉ có bộ giải mã. Sự khác biệt về kiến trúc này có ảnh hưởng sâu sắc đến độ phức tạp và hiệu suất của các mô hình.

**Khả năng hiểu**

SLM thường được tối ưu hóa để hoạt động hiệu quả trong các lĩnh vực cụ thể, nhờ đó có tính chuyên biệt cao nhưng khả năng hiểu ngữ cảnh rộng trên nhiều lĩnh vực kiến thức có thể bị hạn chế. Ngược lại, LLM hướng đến việc mô phỏng trí tuệ giống con người ở mức độ toàn diện hơn. Được huấn luyện trên các tập dữ liệu đa dạng và khổng lồ, LLM được thiết kế để hoạt động tốt trên nhiều lĩnh vực, mang đến tính linh hoạt và khả năng thích ứng cao hơn. Vì vậy, LLM phù hợp hơn với nhiều tác vụ tiếp theo, chẳng hạn như xử lý ngôn ngữ tự nhiên và lập trình.

**Điện toán**

Việc huấn luyện và triển khai LLM đòi hỏi nhiều tài nguyên, thường cần cơ sở hạ tầng tính toán đáng kể, bao gồm các cụm GPU quy mô lớn. Ví dụ, để huấn luyện một mô hình như ChatGPT từ đầu có thể cần đến hàng nghìn GPU trong thời gian dài. Ngược lại, nhờ có ít tham số hơn, SLM dễ tiếp cận hơn về mặt tài nguyên tính toán. Các mô hình như Mistral 7B có thể được huấn luyện và chạy trên máy cục bộ được trang bị GPU có năng lực vừa phải, dù việc huấn luyện vẫn cần vài giờ trên nhiều GPU.

**Thiên kiến**

Thiên kiến là một vấn đề đã biết ở LLM, chủ yếu do bản chất của dữ liệu huấn luyện. Các mô hình này thường dựa vào dữ liệu thô, có sẵn công khai trên internet; những dữ liệu đó có thể không đại diện đầy đủ hoặc thể hiện sai một số nhóm, đưa vào nhãn sai hoặc phản ánh thiên kiến ngôn ngữ chịu ảnh hưởng của phương ngữ, khác biệt địa lý và quy tắc ngữ pháp. Ngoài ra, độ phức tạp của kiến trúc LLM có thể vô tình làm trầm trọng thêm thiên kiến, vốn có thể không bị phát hiện nếu không được tinh chỉnh cẩn thận. Mặt khác, SLM được huấn luyện trên các tập dữ liệu hạn chế hơn, chuyên biệt theo lĩnh vực, nên vốn ít có khả năng chịu ảnh hưởng của những thiên kiến này hơn, dù không hoàn toàn miễn nhiễm.

**Suy luận**

Kích thước nhỏ hơn giúp SLM có lợi thế đáng kể về tốc độ suy luận, cho phép tạo đầu ra hiệu quả trên phần cứng cục bộ mà không cần xử lý song song trên quy mô lớn. Ngược lại, do kích thước và độ phức tạp, LLM thường cần nhiều tài nguyên tính toán song song để đạt được thời gian suy luận chấp nhận được. Khi có nhiều người dùng đồng thời, thời gian phản hồi của LLM càng chậm hơn, đặc biệt là khi triển khai ở quy mô lớn.

Tóm lại, dù LLM và SLM đều có nền tảng chung về học máy, chúng khác biệt đáng kể về kích thước mô hình, yêu cầu tài nguyên, khả năng hiểu ngữ cảnh, mức độ dễ bị ảnh hưởng bởi thiên kiến và tốc độ suy luận. Những khác biệt này phản ánh mức độ phù hợp của từng loại với các trường hợp sử dụng khác nhau: LLM linh hoạt hơn nhưng tốn nhiều tài nguyên, còn SLM có hiệu quả chuyên biệt theo lĩnh vực cao hơn và đòi hỏi ít tài nguyên tính toán hơn.

***Lưu ý: Trong bài học này, chúng tôi sẽ giới thiệu SLM bằng cách lấy Microsoft Phi-3 / 3.5 làm ví dụ.***

## Giới thiệu về họ Phi-3 / Phi-3.5

Họ Phi-3 / 3.5 chủ yếu hướng đến các tình huống ứng dụng văn bản, thị giác và tác tử (MoE):

### Phi-3 / 3.5 Instruct

Chủ yếu dùng để tạo văn bản, hoàn thành hội thoại và trích xuất thông tin từ nội dung, v.v.

**Phi-3-mini**

Mô hình ngôn ngữ 3.8B có trên Microsoft Foundry, Hugging Face và Ollama. Các mô hình Phi-3 vượt trội đáng kể so với các mô hình ngôn ngữ có kích thước tương đương và lớn hơn trong những bài đánh giá chuẩn quan trọng (xem các số liệu đánh giá chuẩn bên dưới, số càng cao càng tốt). Phi-3-mini vượt trội hơn các mô hình có kích thước gấp đôi, trong khi Phi-3-small và Phi-3-medium vượt trội hơn các mô hình lớn hơn, bao gồm cả GPT-3.5.

**Phi-3-small & medium**

Chỉ với 7B tham số, Phi-3-small vượt GPT-3.5T trong nhiều bài đánh giá chuẩn về ngôn ngữ, lập luận, lập trình và toán học.

Phi-3-medium với 14B tham số tiếp tục xu hướng này và vượt trội hơn Gemini 1.0 Pro.

**Phi-3.5-mini**

Có thể xem đây là phiên bản nâng cấp của Phi-3-mini. Dù số lượng tham số không đổi, mô hình cải thiện khả năng hỗ trợ nhiều ngôn ngữ (hỗ trợ hơn 20 ngôn ngữ: tiếng Ả Rập, tiếng Trung, tiếng Séc, tiếng Đan Mạch, tiếng Hà Lan, tiếng Anh, tiếng Phần Lan, tiếng Pháp, tiếng Đức, tiếng Hebrew, tiếng Hungary, tiếng Ý, tiếng Nhật, tiếng Hàn, tiếng Na Uy, tiếng Ba Lan, tiếng Bồ Đào Nha, tiếng Nga, tiếng Tây Ban Nha, tiếng Thụy Điển, tiếng Thái, tiếng Thổ Nhĩ Kỳ, tiếng Ukraina) ​​và bổ sung hỗ trợ mạnh mẽ hơn cho ngữ cảnh dài.

Phi-3.5-mini với 3.8B tham số vượt trội hơn các mô hình ngôn ngữ cùng kích thước và ngang tầm với các mô hình có kích thước gấp đôi.

### Phi-3 / 3.5 Vision

Có thể xem mô hình Instruct của Phi-3/3.5 là khả năng hiểu của Phi, còn Vision là thứ mang lại cho Phi đôi mắt để hiểu thế giới.


**Phi-3-Vision**

Phi-3-vision, chỉ với 4.2B tham số, tiếp tục xu hướng này và vượt trội hơn các mô hình lớn hơn như Claude-3 Haiku và Gemini 1.0 Pro V trong các tác vụ suy luận thị giác tổng quát, OCR, cũng như các tác vụ hiểu bảng và sơ đồ.


**Phi-3.5-Vision**

Phi-3.5-Vision cũng là phiên bản nâng cấp của Phi-3-Vision, bổ sung hỗ trợ nhiều hình ảnh. Có thể xem đây là cải tiến về thị giác: mô hình không chỉ xem được hình ảnh mà còn xem được video.

Phi-3.5-vision vượt trội hơn các mô hình lớn hơn như Claude-3.5 Sonnet và Gemini 1.5 Flash trong các tác vụ OCR, hiểu bảng và biểu đồ, đồng thời ngang tầm trong các tác vụ suy luận kiến thức thị giác tổng quát. Hỗ trợ đầu vào nhiều khung hình, tức là suy luận trên nhiều hình ảnh đầu vào


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** cho phép tiền huấn luyện mô hình với lượng tính toán ít hơn nhiều, nghĩa là bạn có thể tăng đáng kể quy mô mô hình hoặc tập dữ liệu với cùng ngân sách tính toán như mô hình dày đặc. Cụ thể, một mô hình MoE sẽ đạt được chất lượng tương đương mô hình dày đặc tương ứng nhanh hơn nhiều trong quá trình tiền huấn luyện.

Phi-3.5-MoE gồm 16 mô-đun chuyên gia 3.8B. Với chỉ 6.6B tham số đang hoạt động, Phi-3.5-MoE đạt được mức độ suy luận, hiểu ngôn ngữ và toán học tương tự như các mô hình lớn hơn nhiều

Chúng ta có thể sử dụng mô hình thuộc họ Phi-3/3.5 tùy theo các tình huống khác nhau. Không giống LLM, bạn có thể triển khai Phi-3/3.5-mini hoặc Phi-3/3.5-Vision trên các thiết bị biên.


## Cách sử dụng các mô hình thuộc họ Phi-3/3.5

Chúng tôi mong muốn sử dụng Phi-3/3.5 trong các tình huống khác nhau. Tiếp theo, chúng ta sẽ sử dụng Phi-3/3.5 tùy theo từng tình huống.

![phi3](../../../translated_images/vi/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Suy luận thông qua API đám mây

**Microsoft Foundry Models**

> **Lưu ý:** GitHub Models đã ngừng hoạt động vào cuối tháng 7 năm 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) là dịch vụ thay thế trực tiếp.

> **Lưu ý:** Toàn bộ họ Phi-3/3.5 (các biến thể Instruct, Vision và MoE) đã bị gỡ khỏi danh mục Microsoft Foundry Models vào ngày 2025-08-30. Thay vào đó, hãy dùng `Phi-4` (Instruct) hoặc `Phi-4-mini-instruct` tại đó — các ví dụ Phi-3/3.5 bên dưới vẫn hoạt động thông qua Hugging Face, Ollama, ONNX Runtime và NVIDIA NIM.

Microsoft Foundry Models hiện cung cấp các phiên bản kế nhiệm Phi-4. Khi làm theo các ví dụ API đám mây, hãy dùng `Phi-4` hoặc `Phi-4-mini-instruct` thay cho các mô hình Phi-3/3.5 đã ngừng hoạt động.

- Bản demo: So sánh hiệu quả của Phi-3-mini và Phi-3.5-mini trong các tình huống tiếng Trung

![phi3](../../../translated_images/vi/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/vi/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Nếu muốn sử dụng các mô hình thị giác (đa phương thức) trên đám mây, hãy dùng `Phi-4-multimodal-instruct` hiện có thông qua Microsoft Foundry thay vì các mô hình Phi-3/3.5 Vision đã ngừng hoạt động; đối với tác vụ văn bản, hãy dùng `Phi-4` hoặc `Phi-4-mini-instruct`. Mô hình Phi-3.5 MoE đã ngừng hoạt động trên Microsoft Foundry, vì vậy nếu muốn thử nghiệm mô hình này, hãy dùng các lựa chọn khác được mô tả trong bài học này (ví dụ: Hugging Face). Nếu quan tâm, bạn có thể đọc Phi Cookbook để tìm hiểu cách gọi các mô hình Phi thông qua Microsoft Foundry [Nhấp vào liên kết này](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Ngoài danh mục Microsoft Foundry Models dựa trên đám mây, bạn cũng có thể dùng [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) để thực hiện các lệnh gọi liên quan. Bạn có thể truy cập NVIDIA NIM để thực hiện các lệnh gọi API của họ Phi-3/3.5. NVIDIA NIM (NVIDIA Inference Microservices) là tập hợp các dịch vụ vi mô suy luận được tăng tốc, thiết kế để giúp nhà phát triển triển khai mô hình AI hiệu quả trên nhiều môi trường khác nhau, bao gồm đám mây, trung tâm dữ liệu và máy trạm.

Sau đây là một số tính năng chính của NVIDIA NIM:

- **Dễ triển khai:** NIM cho phép triển khai các mô hình AI chỉ bằng một lệnh, giúp dễ dàng tích hợp vào các quy trình làm việc hiện có.
- **Hiệu suất được tối ưu hóa:** NIM tận dụng các công cụ suy luận được NVIDIA tối ưu hóa trước, chẳng hạn như TensorRT và TensorRT-LLM, để đảm bảo độ trễ thấp và thông lượng cao.
- **Khả năng mở rộng:** NIM hỗ trợ tự động mở rộng quy mô trên Kubernetes, cho phép xử lý hiệu quả khối lượng công việc đa dạng.
- **Bảo mật và khả năng kiểm soát:** Các tổ chức có thể duy trì quyền kiểm soát dữ liệu và ứng dụng của mình bằng cách tự lưu trữ các vi dịch vụ NIM trên cơ sở hạ tầng do họ quản lý.
- **API tiêu chuẩn:** NIM cung cấp các API tiêu chuẩn của ngành, giúp dễ dàng xây dựng và tích hợp các ứng dụng AI như chatbot, trợ lý AI, v.v.

NIM là một phần của NVIDIA AI Enterprise, nhằm đơn giản hóa việc triển khai và đưa các mô hình AI vào vận hành, đồng thời đảm bảo chúng chạy hiệu quả trên GPU NVIDIA.

- Bản demo: Sử dụng NVIDIA NIM để gọi Phi-3.5-Vision-API  [[Nhấp vào liên kết này](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Chạy Phi-3/3.5 cục bộ
Suy luận liên quan đến Phi-3, hoặc bất kỳ mô hình ngôn ngữ nào như GPT-3, là quá trình tạo ra câu trả lời hoặc dự đoán dựa trên đầu vào mà mô hình nhận được. Khi bạn cung cấp lời nhắc hoặc câu hỏi cho Phi-3, mô hình sử dụng mạng nơ-ron đã được huấn luyện để suy ra câu trả lời có khả năng phù hợp nhất bằng cách phân tích các mẫu và mối quan hệ trong dữ liệu mà mô hình đã được huấn luyện.

**Hugging Face Transformer**
Hugging Face Transformers là một thư viện mạnh mẽ được thiết kế cho xử lý ngôn ngữ tự nhiên (NLP) và các tác vụ học máy khác. Sau đây là một số điểm chính về thư viện:

1. **Mô hình được huấn luyện trước**: Thư viện cung cấp hàng nghìn mô hình được huấn luyện trước có thể dùng cho nhiều tác vụ như phân loại văn bản, nhận dạng thực thể có tên, trả lời câu hỏi, tóm tắt, dịch thuật và tạo văn bản.

2. **Khả năng tương tác giữa các framework**: Thư viện hỗ trợ nhiều framework học sâu, bao gồm PyTorch, TensorFlow và JAX. Nhờ đó, bạn có thể huấn luyện một mô hình trong framework này và sử dụng mô hình trong framework khác.

3. **Khả năng đa phương thức**: Ngoài NLP, Hugging Face Transformers còn hỗ trợ các tác vụ về thị giác máy tính (ví dụ: phân loại hình ảnh, phát hiện đối tượng) và xử lý âm thanh (ví dụ: nhận dạng giọng nói, phân loại âm thanh).

4. **Dễ sử dụng**: Thư viện cung cấp các API và công cụ để dễ dàng tải xuống và tinh chỉnh mô hình, giúp cả người mới bắt đầu lẫn chuyên gia đều có thể sử dụng.

5. **Cộng đồng và tài nguyên**: Hugging Face có một cộng đồng sôi nổi cùng tài liệu, hướng dẫn và chỉ dẫn phong phú để giúp người dùng bắt đầu và khai thác tối đa thư viện.
[tài liệu chính thức](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) hoặc [kho GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst) của họ.

Đây là phương pháp được sử dụng phổ biến nhất, nhưng cũng đòi hỏi tăng tốc GPU. Xét cho cùng, các trường hợp sử dụng như Vision và MoE cần rất nhiều phép tính, vì vậy sẽ chạy rất chậm trên CPU nếu không được lượng tử hóa.


- Bản demo: Sử dụng Transformer để gọi Phi-3.5-Instruct [Nhấp vào liên kết này](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Bản demo: Sử dụng Transformer để gọi Phi-3.5-Vision [Nhấp vào liên kết này](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Bản demo: Sử dụng Transformer để gọi Phi-3.5-MoE [Nhấp vào liên kết này](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) là một nền tảng được thiết kế để giúp chạy các mô hình ngôn ngữ lớn (LLM) cục bộ trên máy của bạn dễ dàng hơn. Nền tảng hỗ trợ nhiều mô hình như Llama 3.1, Phi 3, Mistral và Gemma 2, cùng nhiều mô hình khác. Nền tảng này đơn giản hóa quy trình bằng cách đóng gói trọng số mô hình, cấu hình và dữ liệu thành một gói duy nhất, giúp người dùng dễ dàng tùy chỉnh và tạo mô hình của riêng mình hơn. Ollama có sẵn cho macOS, Linux và Windows. Đây là một công cụ tuyệt vời nếu bạn muốn thử nghiệm hoặc triển khai LLM mà không phụ thuộc vào dịch vụ đám mây. Ollama là cách trực tiếp nhất; bạn chỉ cần thực thi lệnh sau.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) là môi trường chạy ngoại tuyến, trên thiết bị của Microsoft để chạy các mô hình như Phi hoàn toàn trên phần cứng của riêng bạn - không cần đăng ký Azure, khóa API hay kết nối mạng. Công cụ tự động chọn nhà cung cấp thực thi tốt nhất hiện có (NPU, GPU hoặc CPU) và cung cấp một điểm cuối tương thích với OpenAI, vì vậy mã `openai`/Azure AI Inference SDK hiện có có thể kết nối với nó chỉ với một vài thay đổi. Xem [tài liệu Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) để bắt đầu.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Hoặc sử dụng SDK trực tiếp trong Python:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime cho GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) là một bộ tăng tốc học máy đa nền tảng dành cho suy luận và huấn luyện. ONNX Runtime for Generative AI (GENAI) là một công cụ mạnh mẽ giúp bạn chạy hiệu quả các mô hình AI tạo sinh trên nhiều nền tảng khác nhau. 

## ONNX Runtime là gì?
ONNX Runtime là một dự án mã nguồn mở cho phép suy luận hiệu suất cao đối với các mô hình học máy. Dự án hỗ trợ các mô hình ở định dạng Open Neural Network Exchange (ONNX), một tiêu chuẩn để biểu diễn các mô hình học máy. Suy luận ONNX Runtime có thể mang lại trải nghiệm khách hàng nhanh hơn và giảm chi phí, hỗ trợ các mô hình từ những framework học sâu như PyTorch và TensorFlow/Keras cũng như các thư viện học máy cổ điển như scikit-learn, LightGBM, XGBoost, v.v. ONNX Runtime tương thích với nhiều phần cứng, trình điều khiển và hệ điều hành khác nhau, đồng thời mang lại hiệu suất tối ưu bằng cách tận dụng các bộ tăng tốc phần cứng khi phù hợp, cùng với các phép tối ưu hóa và biến đổi đồ thị.

## AI tạo sinh là gì?
AI tạo sinh là các hệ thống AI có thể tạo nội dung mới như văn bản, hình ảnh hoặc âm nhạc dựa trên dữ liệu đã dùng để huấn luyện chúng. Ví dụ bao gồm các mô hình ngôn ngữ như GPT-3 và các mô hình tạo hình ảnh như Stable Diffusion. Thư viện ONNX Runtime for GenAI cung cấp vòng lặp AI tạo sinh cho các mô hình ONNX, bao gồm suy luận bằng ONNX Runtime, xử lý logits, tìm kiếm và lấy mẫu, cũng như quản lý bộ nhớ đệm KV.

## ONNX Runtime cho GENAI
ONNX Runtime cho GENAI mở rộng các khả năng của ONNX Runtime để hỗ trợ các mô hình AI tạo sinh. Sau đây là một số tính năng chính:

- **Hỗ trợ nhiều nền tảng:** Công cụ hoạt động trên nhiều nền tảng, bao gồm Windows, Linux, macOS, Android và iOS.
- **Hỗ trợ mô hình:** Công cụ hỗ trợ nhiều mô hình AI tạo sinh phổ biến, chẳng hạn như LLaMA, GPT-Neo, BLOOM, v.v.
- **Tối ưu hóa hiệu suất:** Công cụ bao gồm các tối ưu hóa cho nhiều bộ tăng tốc phần cứng như GPU NVIDIA, GPU AMD, và nhiều loại khác.
- **Dễ sử dụng:** Công cụ cung cấp các API để dễ dàng tích hợp vào ứng dụng, cho phép bạn tạo văn bản, hình ảnh và nội dung khác chỉ với một lượng mã tối thiểu
- Người dùng có thể gọi phương thức generate() cấp cao hoặc chạy từng vòng lặp của mô hình trong một vòng lặp, tạo lần lượt từng token và tùy chọn cập nhật các tham số tạo nội dung bên trong vòng lặp.
- ONNX Runtime cũng hỗ trợ tìm kiếm tham lam/beam và lấy mẫu TopP, TopK để tạo chuỗi token, cùng các chức năng xử lý logits tích hợp như phạt lặp lại. Bạn cũng có thể dễ dàng thêm tính điểm tùy chỉnh.

## Bắt đầu
Để bắt đầu với ONNX Runtime cho GENAI, bạn có thể làm theo các bước sau:

### Cài đặt ONNX Runtime:
```Python
pip install onnxruntime
```
### Cài đặt các tiện ích mở rộng Generative AI:
```Python
pip install onnxruntime-genai
```

### Chạy một mô hình: Đây là ví dụ đơn giản bằng Python:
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
### Bản demo:Sử dụng ONNX Runtime GenAI để gọi Phi-3.5-Vision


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


**Các phương pháp khác**

Ngoài các phương pháp tham khảo ONNX Runtime, Ollama và Foundry Local, chúng ta cũng có thể hoàn tất việc tham khảo các mô hình đã lượng tử hóa dựa trên những phương pháp tham khảo mô hình do các nhà sản xuất khác nhau cung cấp. Chẳng hạn như framework Apple MLX với Apple Metal, Qualcomm QNN với NPU, Intel OpenVINO với CPU/GPU, v.v. Bạn cũng có thể tìm hiểu thêm trong [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Tìm hiểu thêm

Chúng ta đã tìm hiểu những kiến thức cơ bản về Phi-3/3.5 Family, nhưng để tìm hiểu thêm về SLM, chúng ta cần có thêm kiến thức. Bạn có thể tìm thấy câu trả lời trong Phi-3 Cookbook. Nếu muốn tìm hiểu thêm, vui lòng truy cập [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->