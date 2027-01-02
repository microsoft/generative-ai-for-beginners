# Xây dựng với các mô hình thuộc dòng Meta 

## Giới thiệu 

Bài học này sẽ trình bày: 

- Khám phá hai mô hình chính thuộc dòng Meta — Llama 3.1 và Llama 3.2 — cùng các lựa chọn thay thế hiện có được dùng trong các mẫu mã (Llama 3.3 và Llama 4) 
- Tìm hiểu các trường hợp sử dụng và tình huống phù hợp với từng mô hình 
- Mẫu mã minh họa các tính năng riêng biệt của từng mô hình 


## Dòng mô hình Meta 

Trong bài học này, chúng ta sẽ khám phá 2 mô hình thuộc dòng Meta, hay “Llama Herd” — Llama 3.1 và Llama 3.2. Các ví dụ mã hiện có sử dụng các dịch vụ Llama 3.3 và Llama 4 được lưu trữ, nhưng vẫn bị chặn trong khoảng thời gian học sáu tháng được mô tả bên dưới.

Các mô hình này có nhiều biến thể và hiện có trong [danh mục Mô hình Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Lưu ý:** GitHub Models đã ngừng hoạt động vào cuối tháng 7 năm 2026. Tìm hiểu thêm về cách sử dụng [Mô hình Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) để tạo nguyên mẫu với các mô hình AI.

> **Trở ngại về vòng đời (đã kiểm tra ngày 11 tháng 12 năm 2026):** Các dịch vụ được lưu trữ `Llama-3.3-70B-Instruct` và `Llama-4-Scout-17B-16E-Instruct` được sử dụng bên dưới sẽ ngừng hoạt động vào **ngày 3 tháng 2 năm 2027**, trước thời hạn **ngày 11 tháng 6 năm 2027** nêu trên. Các lựa chọn tạo nội dung của chúng vẫn không thay đổi vì chưa xác minh được sản phẩm thay thế tương thích của Meta có vòng đời đáp ứng yêu cầu. Xem [đánh giá vòng đời của nhà cung cấp](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Điều này không đồng nghĩa với việc các trọng số Llama có thể tải xuống bị ngừng cung cấp, cũng không có nghĩa là một nhà phát hành khác là sản phẩm thay thế tương đương cho bài học về Meta này.

Để mở khóa phòng thực hành dùng dịch vụ lưu trữ, người bảo trì cần chọn một phương án lưu trữ của cùng nhà phát hành có vòng đời được công bố: triển khai trên hạ tầng tính toán được quản lý đã phê duyệt hoặc môi trường chạy cục bộ được hỗ trợ riêng. Trước khi thay đổi mã, hãy xác nhận giấy phép Llama, yêu cầu về bộ tăng tốc hoặc phần cứng cục bộ, chi phí, cũng như các hành vi gọi công cụ và nhập hình ảnh được sử dụng bên dưới. Lịch trình đã kiểm tra không liệt kê sản phẩm thay thế nào cho các dịch vụ lưu trữ này; đừng chuyển sang nhà phát hành khác hoặc cho rằng tải xuống trọng số đồng nghĩa với việc phòng thực hành dùng dịch vụ lưu trữ vẫn hoạt động.

Không có mục Meta/Llama nào được trả về từ danh mục Foundry Local đã kiểm tra cho đợt
đánh giá. Không khẳng định có sản phẩm thay thế trên Foundry Local hay phòng thực hành công cụ/và hình ảnh cục bộ nào đang hoạt động.
Xem [bảng ma trận tương thích cục bộ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Các biến thể mô hình (như được đề cập ban đầu trong bài học này): 
- Llama 3.1 - 70B Instruct (đã ngừng hoạt động) 
- Llama 3.1 - 405B Instruct (đã ngừng hoạt động) 
- Llama 3.2 - 11B Vision Instruct (đã ngừng hoạt động) 
- Llama 3.2 - 90B Vision Instruct (đã ngừng hoạt động) 

Các lựa chọn thay thế hiện có được dùng trong các ví dụ mã: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Lưu ý: Các biến thể Llama 3 được đề cập ở trên được giữ lại để cung cấp bối cảnh lịch sử và hiện không còn có trong Mô hình Microsoft Foundry.*

## Llama 3.1 

Với 405 tỷ tham số, Llama 3.1 thuộc nhóm LLM mã nguồn mở. 

Mô hình này là phiên bản nâng cấp so với Llama 3 trước đó, với những cải tiến sau: 

- Cửa sổ ngữ cảnh lớn hơn — 128k token so với 8k token 
- Số token đầu ra tối đa cao hơn — 4096 so với 2048 
- Hỗ trợ đa ngôn ngữ tốt hơn nhờ tăng số token dùng trong quá trình huấn luyện 

Những cải tiến này giúp Llama 3.1 xử lý các trường hợp sử dụng phức tạp hơn khi xây dựng ứng dụng GenAI, bao gồm: 
- Gọi hàm nguyên bản — khả năng gọi các công cụ và hàm bên ngoài quy trình làm việc của LLM
- Hiệu suất RAG tốt hơn nhờ cửa sổ ngữ cảnh lớn hơn 
- Tạo dữ liệu tổng hợp — khả năng tạo dữ liệu hữu ích cho các tác vụ như tinh chỉnh 

### Gọi hàm nguyên bản 

Llama 3.1 đã được tinh chỉnh để gọi hàm hoặc công cụ hiệu quả hơn. Mô hình này cũng có hai công cụ tích hợp sẵn mà nó có thể xác định là cần sử dụng dựa trên lời nhắc của người dùng. Các công cụ đó là: 

- **Brave Search** - Có thể dùng để tìm thông tin cập nhật như thời tiết bằng cách tìm kiếm trên web 
- **Wolfram Alpha** - Có thể dùng để thực hiện các phép tính toán học phức tạp hơn, nhờ đó không cần tự viết hàm. 

Bạn cũng có thể tạo các công cụ tùy chỉnh của riêng mình để LLM gọi đến. 

Trong ví dụ mã bên dưới: 

- Chúng ta xác định các công cụ có sẵn (brave_search, wolfram_alpha) trong lời nhắc hệ thống. 
- Gửi lời nhắc của người dùng hỏi về thời tiết tại một thành phố cụ thể. 
- LLM sẽ phản hồi bằng một lệnh gọi công cụ tới công cụ Brave Search, có dạng như sau `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Lưu ý: Ví dụ này chỉ thực hiện lệnh gọi công cụ. Nếu muốn nhận kết quả, bạn cần tạo tài khoản miễn phí trên trang API Brave và tự định nghĩa hàm.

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

Dù là một LLM, Llama 3.1 có một hạn chế là không hỗ trợ đa phương thức. Nghĩa là mô hình không thể dùng các loại đầu vào khác nhau, chẳng hạn như hình ảnh làm lời nhắc, rồi tạo phản hồi. Khả năng này là một trong những tính năng chính của Llama 3.2. Các tính năng khác bao gồm: 

- Đa phương thức — có khả năng xử lý cả lời nhắc dạng văn bản lẫn hình ảnh 
- Các biến thể có kích thước từ nhỏ đến trung bình (11B và 90B) — mang đến các tùy chọn triển khai linh hoạt, 
- Các biến thể chỉ xử lý văn bản (1B và 3B) — cho phép triển khai mô hình trên các thiết bị biên / và thiết bị di động, đồng thời giảm độ trễ 

Khả năng hỗ trợ đa phương thức là một bước tiến lớn trong lĩnh vực mô hình mã nguồn mở. Ví dụ mã bên dưới sử dụng cả hình ảnh và lời nhắc văn bản để phân tích hình ảnh. Vì Llama 3.2 90B Vision Instruct đã ngừng hoạt động, ví dụ này sử dụng `Llama-4-Scout-17B-16E-Instruct`, một lựa chọn thay thế hiện có hỗ trợ đa phương thức nguyên bản. 


### Hỗ trợ đa phương thức (khái niệm của Llama 3.2; ví dụ sử dụng `Llama-4-Scout-17B-16E-Instruct`)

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

## Hành trình học tập vẫn tiếp tục, hãy tiếp tục khám phá

Sau khi hoàn thành bài học này, hãy xem [tuyển tập nội dung học tập về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh của bạn!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->