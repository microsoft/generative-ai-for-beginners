# Xây dựng với các mô hình thuộc dòng Meta 

## Giới thiệu 

Bài học này sẽ đề cập đến: 

- Khám phá hai mô hình chính thuộc dòng Meta - Llama 3.1 và Llama 3.2, cùng các lựa chọn thay thế hiện có được sử dụng trong các mẫu mã (Llama 3.3 và Llama 4) 
- Tìm hiểu các trường hợp sử dụng và tình huống phù hợp với từng mô hình 
- Mẫu mã minh họa các tính năng riêng của từng mô hình 


## Dòng mô hình Meta 

Trong bài học này, chúng ta sẽ khám phá 2 mô hình thuộc dòng Meta hay "Llama Herd" - Llama 3.1 và Llama 3.2. Các ví dụ mã có thể chạy sử dụng Llama 3.3 và Llama 4, hiện là những lựa chọn thay thế có trong danh mục Microsoft Foundry Models.

Các mô hình này có nhiều biến thể và có trong [danh mục Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Lưu ý:** GitHub Models đã ngừng hoạt động vào cuối tháng 7 năm 2026. Tìm hiểu thêm về cách sử dụng [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) để tạo mẫu thử nghiệm với các mô hình AI.

> **Lưu ý:** Các phiên bản mô hình cụ thể mà bài học này ban đầu được viết dựa trên (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) kể từ đó đã bị loại bỏ khỏi danh mục Microsoft Foundry Models. Các ví dụ mã bên dưới sử dụng `Llama-3.3-70B-Instruct` và `Llama-4-Scout-17B-16E-Instruct` làm các lựa chọn thay thế hiện có trong danh mục Microsoft Foundry Models, nên hiện tại chúng vẫn chạy được.

Các biến thể mô hình (như được trình bày ban đầu trong bài học này): 
- Llama 3.1 - 70B Instruct (đã ngừng cung cấp) 
- Llama 3.1 - 405B Instruct (đã ngừng cung cấp) 
- Llama 3.2 - 11B Vision Instruct (đã ngừng cung cấp) 
- Llama 3.2 - 90B Vision Instruct (đã ngừng cung cấp) 

Các lựa chọn thay thế hiện có được sử dụng trong các ví dụ mã: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Lưu ý: Các biến thể Llama 3 được thảo luận ở trên được giữ lại để tham khảo lịch sử và hiện không còn có trong Microsoft Foundry Models.*

## Llama 3.1 

Với 405 tỷ tham số, Llama 3.1 thuộc nhóm LLM mã nguồn mở. 

Mô hình này là bản nâng cấp so với phiên bản Llama 3 trước đó, với các cải tiến sau: 

- Cửa sổ ngữ cảnh lớn hơn - 128k token so với 8k token 
- Số token đầu ra tối đa lớn hơn - 4096 so với 2048 
- Hỗ trợ đa ngôn ngữ tốt hơn - nhờ số lượng token huấn luyện tăng lên 

Những cải tiến này cho phép Llama 3.1 xử lý các trường hợp sử dụng phức tạp hơn khi xây dựng ứng dụng GenAI, bao gồm: 
- Gọi hàm gốc - khả năng gọi các công cụ và hàm bên ngoài quy trình làm việc của LLM
- Hiệu suất RAG tốt hơn - nhờ cửa sổ ngữ cảnh lớn hơn 
- Tạo dữ liệu tổng hợp - khả năng tạo dữ liệu hữu ích cho các tác vụ như tinh chỉnh 

### Gọi hàm gốc 

Llama 3.1 đã được tinh chỉnh để gọi hàm hoặc công cụ hiệu quả hơn. Mô hình này cũng có hai công cụ tích hợp mà nó có thể xác định là cần sử dụng dựa trên lời nhắc của người dùng. Các công cụ này là: 

- **Brave Search** - Có thể được dùng để lấy thông tin cập nhật như thời tiết bằng cách thực hiện tìm kiếm trên web 
- **Wolfram Alpha** - Có thể được dùng để thực hiện các phép tính toán học phức tạp hơn, nhờ đó không cần phải tự viết hàm. 

Bạn cũng có thể tạo các công cụ tùy chỉnh của riêng mình để LLM gọi. 

Trong ví dụ mã bên dưới: 

- Chúng ta định nghĩa các công cụ khả dụng (brave_search, wolfram_alpha) trong lời nhắc hệ thống. 
- Gửi lời nhắc của người dùng hỏi về thời tiết ở một thành phố cụ thể. 
- LLM sẽ phản hồi bằng một lệnh gọi công cụ tới công cụ Brave Search, có dạng như sau `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Lưu ý: Ví dụ này chỉ thực hiện lệnh gọi công cụ. Nếu muốn nhận kết quả, bạn cần tạo một tài khoản miễn phí trên trang API của Brave và tự định nghĩa hàm.

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2 

Mặc dù là một LLM, Llama 3.1 có một hạn chế là thiếu khả năng đa phương thức. Tức là, mô hình không thể sử dụng các loại đầu vào khác nhau, chẳng hạn như hình ảnh, làm lời nhắc và đưa ra phản hồi. Khả năng này là một trong những tính năng chính của Llama 3.2. Các tính năng này còn bao gồm: 

- Đa phương thức - có khả năng đánh giá cả lời nhắc dạng văn bản và hình ảnh 
- Các biến thể kích thước từ nhỏ đến trung bình (11B và 90B) - cung cấp các tùy chọn triển khai linh hoạt, 
- Các biến thể chỉ xử lý văn bản (1B và 3B) - cho phép triển khai mô hình trên các thiết bị biên / di động và giảm độ trễ 

Hỗ trợ đa phương thức là một bước tiến lớn trong thế giới các mô hình mã nguồn mở. Ví dụ mã bên dưới sử dụng cả lời nhắc hình ảnh và văn bản để phân tích hình ảnh. Vì Llama 3.2 90B Vision Instruct đã bị ngừng cung cấp, ví dụ này sử dụng `Llama-4-Scout-17B-16E-Instruct`, một lựa chọn thay thế đa phương thức gốc hiện có. 


### Hỗ trợ đa phương thức (khái niệm Llama 3.2; ví dụ sử dụng `Llama-4-Scout-17B-16E-Instruct`)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## Học hỏi không dừng lại ở đây, hãy tiếp tục hành trình

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập Học tập về Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức Generative AI của bạn!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->