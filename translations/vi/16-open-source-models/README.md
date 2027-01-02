[![Mô hình nguồn mở](../../../translated_images/vi/16-lesson-banner.6b56555e8404fda1.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/CuICgfuHFSg?si=x8SpFRUsIxM9dohN)

## Giới thiệu

Thế giới các LLM nguồn mở rất thú vị và không ngừng phát triển. Bài học này nhằm cung cấp cái nhìn chuyên sâu về các mô hình nguồn mở. Nếu bạn đang tìm thông tin về cách các mô hình độc quyền so sánh với mô hình nguồn mở, hãy xem bài học [“Khám phá và so sánh các LLM khác nhau”](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst). Bài học này cũng đề cập đến chủ đề tinh chỉnh, nhưng bạn có thể tìm thấy phần giải thích chi tiết hơn trong bài học [“Tinh chỉnh LLM”](../18-fine-tuning/README.md?WT.mc_id=academic-105485-koreyst).

## Mục tiêu học tập

- Hiểu về các mô hình nguồn mở
- Hiểu những lợi ích của việc sử dụng các mô hình nguồn mở
- Khám phá các mô hình mở có trên Hugging Face và danh mục mô hình Microsoft Foundry

## Mô hình nguồn mở là gì?

Phần mềm nguồn mở đóng vai trò quan trọng trong sự phát triển của công nghệ ở nhiều lĩnh vực. Open Source Initiative (OSI) đã đưa ra [10 tiêu chí để phần mềm](https://web.archive.org/web/20241126001143/https://opensource.org/osd?WT.mc_id=academic-105485-koreyst) được phân loại là nguồn mở. Mã nguồn phải được chia sẻ công khai theo giấy phép được OSI phê duyệt.

Mặc dù quá trình phát triển LLM có một số điểm tương đồng với phát triển phần mềm, nhưng hai quy trình này không hoàn toàn giống nhau. Điều này đã làm dấy lên nhiều cuộc thảo luận trong cộng đồng về định nghĩa nguồn mở trong bối cảnh LLM. Để một mô hình phù hợp với định nghĩa nguồn mở truyền thống, các thông tin sau cần được công khai:

- Các tập dữ liệu dùng để huấn luyện mô hình.
- Toàn bộ trọng số mô hình trong quá trình huấn luyện.
- Mã đánh giá.
- Mã tinh chỉnh.
- Toàn bộ trọng số mô hình và số liệu huấn luyện.

Hiện chỉ có một vài mô hình đáp ứng các tiêu chí này. Mô hình [OLMo do Allen Institute for Artificial Intelligence tạo ra (AllenAI)](https://huggingface.co/allenai/OLMo-7B?WT.mc_id=academic-105485-koreyst) là một mô hình thuộc nhóm này.

Trong bài học này, từ đây trở đi chúng tôi sẽ gọi các mô hình là “mô hình mở”, vì tại thời điểm viết bài, chúng có thể chưa đáp ứng các tiêu chí nêu trên.

## Lợi ích của mô hình mở

**Khả năng tùy chỉnh cao** - Vì mô hình mở được phát hành kèm thông tin huấn luyện chi tiết, các nhà nghiên cứu và nhà phát triển có thể sửa đổi cấu trúc bên trong của mô hình. Nhờ đó, họ có thể tạo ra các mô hình chuyên biệt cao, được tinh chỉnh cho một nhiệm vụ hoặc lĩnh vực nghiên cứu cụ thể. Một số ví dụ gồm tạo mã, các phép toán và sinh học.

**Chi phí** - Chi phí trên mỗi token khi sử dụng và triển khai các mô hình này thấp hơn so với mô hình độc quyền. Khi xây dựng ứng dụng AI tạo sinh, bạn nên cân nhắc hiệu năng so với giá cả khi sử dụng các mô hình này cho trường hợp sử dụng của mình.

![Chi phí mô hình](../../../translated_images/vi/model-price.3f5a3e4d32ae00b4.webp?WT.mc_id=academic-105485-koreyst)
Nguồn: Artificial Analysis

**Tính linh hoạt** - Làm việc với mô hình mở giúp bạn linh hoạt trong việc sử dụng các mô hình khác nhau hoặc kết hợp chúng. Một ví dụ là [HuggingChat Assistants ](https://huggingface.co/chat?WT.mc_id=academic-105485-koreyst) cho phép người dùng chọn trực tiếp mô hình được sử dụng trong giao diện người dùng:

![Chọn mô hình](../../../translated_images/vi/choose-model.f095d15bbac92214.webp?WT.mc_id=academic-105485-koreyst)

## Khám phá các mô hình mở khác nhau

### Llama 2

[LLama2](https://huggingface.co/meta-llama?WT.mc_id=academic-105485-koreyst), do Meta phát triển, là một mô hình mở được tối ưu hóa cho các ứng dụng trò chuyện. Điều này nhờ phương pháp tinh chỉnh có sử dụng lượng lớn dữ liệu hội thoại và phản hồi của con người. Với phương pháp này, mô hình tạo ra nhiều kết quả phù hợp hơn với kỳ vọng của con người, qua đó mang lại trải nghiệm người dùng tốt hơn.

Một số phiên bản Llama đã được tinh chỉnh gồm [Japanese Llama](https://huggingface.co/elyza/ELYZA-japanese-Llama-2-7b?WT.mc_id=academic-105485-koreyst), chuyên về tiếng Nhật, và [Llama Pro](https://huggingface.co/TencentARC/LLaMA-Pro-8B?WT.mc_id=academic-105485-koreyst), một phiên bản nâng cấp của mô hình nền tảng.

### Mistral

[Mistral](https://huggingface.co/mistralai?WT.mc_id=academic-105485-koreyst) là một mô hình mở chú trọng mạnh mẽ vào hiệu năng cao và tính hiệu quả. Mô hình sử dụng phương pháp Mixture-of-Experts, kết hợp một nhóm mô hình chuyên gia chuyên biệt thành một hệ thống; tùy theo đầu vào, một số mô hình nhất định sẽ được chọn để sử dụng. Cách này giúp tính toán hiệu quả hơn vì mỗi mô hình chỉ xử lý những đầu vào thuộc chuyên môn của nó.

Một số phiên bản Mistral đã được tinh chỉnh gồm [BioMistral](https://huggingface.co/BioMistral/BioMistral-7B?text=Mon+nom+est+Thomas+et+mon+principal?WT.mc_id=academic-105485-koreyst), tập trung vào lĩnh vực y tế, và [OpenMath Mistral](https://huggingface.co/nvidia/OpenMath-Mistral-7B-v0.1-hf?WT.mc_id=academic-105485-koreyst), thực hiện các phép tính toán học.

### Falcon

[Falcon](https://huggingface.co/tiiuae?WT.mc_id=academic-105485-koreyst) là một LLM do Technology Innovation Institute tạo ra (**TII**). Falcon-40B được huấn luyện với 40 tỷ tham số và đã cho thấy hiệu năng tốt hơn GPT-3 với ngân sách tính toán thấp hơn. Điều này là nhờ sử dụng thuật toán FlashAttention và attention đa truy vấn, giúp giảm yêu cầu bộ nhớ trong quá trình suy luận. Với thời gian suy luận được rút ngắn, Falcon-40B phù hợp cho các ứng dụng trò chuyện.

Một số phiên bản Falcon đã được tinh chỉnh gồm [OpenAssistant](https://huggingface.co/OpenAssistant/falcon-40b-sft-top1-560?WT.mc_id=academic-105485-koreyst), một trợ lý được xây dựng dựa trên các mô hình mở, và [GPT4ALL](https://huggingface.co/nomic-ai/gpt4all-falcon?WT.mc_id=academic-105485-koreyst), mang lại hiệu năng cao hơn mô hình nền tảng.

## Cách lựa chọn

Không có câu trả lời duy nhất cho việc lựa chọn mô hình mở. Một điểm khởi đầu tốt là sử dụng tính năng lọc theo tác vụ trong danh mục mô hình Microsoft Foundry. Tính năng này giúp bạn hiểu mô hình đã được huấn luyện cho những loại tác vụ nào. Hugging Face cũng duy trì Bảng xếp hạng LLM, cho biết những mô hình có hiệu năng tốt nhất dựa trên một số chỉ số nhất định.

Khi muốn so sánh các LLM thuộc những loại khác nhau, [Artificial Analysis](https://artificialanalysis.ai/?WT.mc_id=academic-105485-koreyst) cũng là một nguồn tham khảo tuyệt vời:

![Chất lượng mô hình](../../../translated_images/vi/model-quality.aaae1c22e00f7ee1.webp?WT.mc_id=academic-105485-koreyst)
Nguồn: Artificial Analysis

Nếu đang làm việc với một trường hợp sử dụng cụ thể, việc tìm kiếm các phiên bản đã tinh chỉnh tập trung vào cùng lĩnh vực có thể mang lại hiệu quả. Thử nghiệm nhiều mô hình mở để xem chúng hoạt động như thế nào theo kỳ vọng của bạn và người dùng cũng là một cách làm tốt

## Các bước tiếp theo

Điều tuyệt vời nhất ở mô hình mở là bạn có thể bắt đầu sử dụng chúng khá nhanh. Hãy xem [danh mục mô hình Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst), nơi có một bộ sưu tập Hugging Face dành riêng cho các mô hình chúng ta đã thảo luận ở đây.

## Việc học không dừng lại ở đây, hãy tiếp tục hành trình

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập học tập về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh của bạn!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->