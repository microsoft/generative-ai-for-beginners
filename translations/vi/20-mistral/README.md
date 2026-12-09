# Xây dựng với các mô hình Mistral 

## Giới thiệu 

Bài học này sẽ đề cập đến: 
- Khám phá các mô hình Mistral khác nhau 
- Tìm hiểu các trường hợp sử dụng và tình huống cho từng mô hình 
- Khám phá các mẫu mã cho thấy những tính năng độc đáo của từng mô hình. 

## Các mô hình Mistral 

Trong bài học này, chúng ta sẽ khám phá 3 mô hình Mistral khác nhau: 
**Mistral Large**, **Mistral Small** và **Mistral Nemo**. 

Mistral Large và Mistral Small có sẵn trên [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) và được tính phí theo mức sử dụng vào gói đăng ký Azure của bạn. Mistral NeMo không còn được cung cấp trên Foundry, vì vậy bài học này chỉ sử dụng trình mã hóa token của mô hình, chạy cục bộ mà không cần gọi API.

> **Lưu ý:** GitHub Models đã ngừng hoạt động vào cuối tháng 7 năm 2026, vì vậy bài học này sử dụng Microsoft Foundry Models. Xem thêm chi tiết về cách dùng [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) để tạo nguyên mẫu với các mô hình AI. 


## Mistral Large 3
Mistral Large 3 hiện là mô hình chủ lực của Mistral và được thiết kế để sử dụng trong doanh nghiệp. Trên Microsoft Foundry, mô hình này có ID mô hình `Mistral-Large-3`.

> **Lưu ý:** Các phiên bản trước của bài học này sử dụng Mistral Large 2 (`Mistral-large-2407`). Mô hình đó và phiên bản kế nhiệm `Mistral-large-2411` đã ngừng hoạt động trên Microsoft Foundry, vì vậy các mẫu hiện sử dụng Mistral Large 3.

So với các phiên bản Mistral Large trước đây, mô hình này có
-  Cửa sổ ngữ cảnh lớn hơn - lên đến 256k token
-  Trọng số mở theo Giấy phép Apache 2.0, sử dụng kiến trúc Hỗn hợp chuyên gia thưa (MoE)
-  Hiệu suất đa ngôn ngữ mạnh mẽ - các ngôn ngữ bao gồm: tiếng Anh, tiếng Pháp, tiếng Đức, tiếng Tây Ban Nha, tiếng Ý, tiếng Bồ Đào Nha, tiếng Hà Lan, tiếng Nga, tiếng Trung, tiếng Nhật, tiếng Hàn, tiếng Ả Rập và tiếng Hindi.

Với những tính năng này, Mistral Large phát huy hiệu quả trong 
- *Tạo sinh tăng cường truy xuất (RAG)* - nhờ cửa sổ ngữ cảnh lớn hơn
- *Gọi hàm* - mô hình này có khả năng gọi hàm tích hợp, cho phép tích hợp với các công cụ và API bên ngoài. Có thể thực hiện các lệnh gọi này song song hoặc lần lượt theo thứ tự tuần tự. 
- *Tạo mã* - mô hình này vượt trội trong việc tạo mã Python, Java, TypeScript và C++. 

### Ví dụ RAG sử dụng Mistral Large 3 

Trong ví dụ này, chúng ta sử dụng Mistral Large 3 để áp dụng mẫu RAG trên một tài liệu văn bản. Câu hỏi được viết bằng tiếng Hàn và hỏi về các hoạt động của tác giả trước khi vào đại học. 

Ví dụ sử dụng mô hình Cohere Embed v4 (`embed-v-4-0`) để tạo các vector nhúng của tài liệu văn bản cũng như câu hỏi. Trong mẫu này, gói Python faiss được dùng làm kho lưu trữ vector. 

Các mẫu gọi Microsoft Foundry Models bằng gói Python `openai` (`pip install openai`) thông qua điểm cuối `/openai/v1/` tương thích với OpenAI của tài nguyên Foundry. 

Lời nhắc gửi đến mô hình Mistral bao gồm cả câu hỏi và các đoạn được truy xuất có nội dung tương tự câu hỏi. Sau đó, mô hình đưa ra câu trả lời bằng ngôn ngữ tự nhiên. 

```python 
pip install faiss-cpu
```

```python 
import requests
import numpy as np
import faiss
import os

from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# The openai SDK uses the Foundry resource's OpenAI-compatible /openai/v1/ route.
# This works whether your endpoint is the resource URL, ends in /models, or is a project endpoint.
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
from urllib.parse import urlsplit

parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = requests.get('https://raw.githubusercontent.com/run-llama/llama_index/main/docs/examples/data/paul_graham/paul_graham_essay.txt')
text = response.text

chunk_size = 2048
chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
len(chunks)

embed_model_name = "embed-v-4-0" # Cohere Embed v4

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings)


d = text_embeddings.shape[1]
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding)


D, I = index.search(question_embeddings.reshape(1, -1), k=2) # distance, index
retrieved_chunks = [chunks[i] for i in I.tolist()[0]]

prompt = f"""
Context information is below.
---------------------
{retrieved_chunks}
---------------------
Given the context information and not prior knowledge, answer the query.
Query: {question}
Answer:
"""


chat_response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(chat_response.choices[0].message.content)
```

## Mistral Small 
Mistral Small là một mô hình khác trong dòng mô hình Mistral thuộc phân khúc cao cấp/doanh nghiệp. Đúng như tên gọi, đây là một mô hình ngôn ngữ nhỏ (SLM). Ưu điểm của việc sử dụng Mistral Small là: 
- Tiết kiệm chi phí so với các LLM Mistral như Mistral Large và NeMo - giá giảm 80%
- Độ trễ thấp - phản hồi nhanh hơn so với các LLM của Mistral
- Linh hoạt - có thể triển khai trên nhiều môi trường khác nhau với ít hạn chế hơn về tài nguyên cần thiết. 


Mistral Small rất phù hợp cho: 
- Các tác vụ dựa trên văn bản như tóm tắt, phân tích cảm xúc và dịch thuật. 
- Các ứng dụng có nhiều yêu cầu thường xuyên nhờ tính hiệu quả về chi phí 
- Các tác vụ mã có độ trễ thấp như đánh giá và đề xuất mã 

> **Lưu ý:** Mô hình `Mistral-small` ban đầu đã ngừng hoạt động trên Microsoft Foundry. Các mẫu sử dụng `mistral-small-2503` (Mistral Small 3.1). Các mô hình sẽ ngừng hoạt động theo thời gian, vì vậy hãy kiểm tra [lịch ngừng hoạt động của mô hình Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) và dùng phiên bản Mistral Small mới nhất có trong danh mục Foundry nếu mô hình này đã ngừng hoạt động.

## So sánh Mistral Small và Mistral Large 

Để xem sự khác biệt về độ trễ giữa Mistral Small và Large, hãy chạy các ô bên dưới. 

Bạn sẽ thấy thời gian phản hồi chênh lệch từ 3-5 giây. Đồng thời, hãy lưu ý độ dài và phong cách phản hồi với cùng một lời nhắc.  

```python 

import os 
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "mistral-small-2503"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

```python 

import os
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

## Mistral NeMo

Mistral NeMo là một mô hình mở được phát hành theo Giấy phép Apache 2.0. 

Mô hình này được xem là phiên bản nâng cấp của LLM mã nguồn mở trước đó của Mistral, Mistral 7B. 

Một số tính năng khác của mô hình NeMo là: 

- *Mã hóa token hiệu quả hơn:* Mô hình này sử dụng trình mã hóa token Tekken thay cho tiktoken được dùng phổ biến hơn. Điều này giúp cải thiện hiệu suất với nhiều ngôn ngữ và mã hơn. 

- *Tinh chỉnh:* Mô hình cơ sở có thể được tinh chỉnh. Điều này giúp linh hoạt hơn cho các trường hợp sử dụng cần tinh chỉnh. 

- *Gọi hàm tích hợp* - Giống như Mistral Large, mô hình này được huấn luyện để gọi hàm. Điều này khiến mô hình trở nên độc đáo vì là một trong những mô hình mã nguồn mở đầu tiên có khả năng đó. 


### So sánh trình mã hóa token 

Trong mẫu này, chúng ta sẽ xem cách Mistral NeMo xử lý việc mã hóa token so với Mistral Large. 

Cả hai mẫu đều sử dụng cùng một lời nhắc. Mistral NeMo giới thiệu trình mã hóa token Tekken, cần ít token hơn trình mã hóa token SentencePiece cũ được các phiên bản Mistral Large trước đây sử dụng. Mistral Large 3 hiện cũng sử dụng Tekken, vì vậy bạn sẽ thấy cả hai mẫu trả về cùng số lượng token. 

> **Lưu ý:** Mistral NeMo không còn được cung cấp trong danh mục mô hình Microsoft Foundry. Các mẫu trình mã hóa token bên dưới chạy cục bộ với gói `mistral-common`, gói này tải tệp trình mã hóa token của từng mô hình từ Hugging Face, vì vậy không cần triển khai mô hình hay khóa API.

```bash
pip install "mistral-common[hf-hub]"
```

```python 
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Nemo-Instruct-2407"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

```python
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Large-3-675B-Instruct-2512"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

## Việc học không dừng lại ở đây, hãy tiếp tục hành trình

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập Học tập về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->