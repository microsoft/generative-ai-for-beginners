# Xây dựng với các mô hình Mistral 

## Giới thiệu 

Bài học này sẽ đề cập đến: 
- Khám phá các mô hình Mistral khác nhau 
- Tìm hiểu các trường hợp sử dụng và tình huống cho từng mô hình 
- Khám phá các mẫu mã minh họa những tính năng riêng của từng mô hình. 

## Các mô hình Mistral 

Trong bài học này, chúng ta sẽ khám phá 3 mô hình Mistral khác nhau: 
**Mistral Large**, **Mistral Small** và **Mistral Nemo**. 

Các bài tập Mistral được lưu trữ bên dưới cần được cập nhật vòng đời trước khi có thể sử dụng trong suốt thời hạn đánh giá sáu tháng. Theo kiểm tra vào ngày **11 tháng 12 năm 2026**, `Mistral-Large-3` đang ở trạng thái xem trước và chưa có ngày ngừng cung cấp được công bố, còn `mistral-small-2503` đã bị ngừng hỗ trợ và sẽ ngừng cung cấp vào ngày **15 tháng 2 năm 2027**. Xem [đánh giá vòng đời của nhà cung cấp](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) trước khi triển khai.

Các lựa chọn mô hình tạo sinh vẫn không thay đổi cho đến khi xác minh được một mô hình Mistral thay thế tương thích. Giải pháp thay thế Small được đề xuất, `mistralai-mistral-small-4-119b-2603`, sử dụng dịch vụ điện toán được quản lý. Tài liệu [hướng dẫn về dịch vụ điện toán được quản lý](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) mô tả cùng một `/openai/v1/` cấu trúc yêu cầu, nhưng các yêu cầu phải sử dụng **tên triển khai**, chứ không phải ID mô hình trong danh mục. Cấu trúc API dùng chung đó không xác nhận hành vi lấy mẫu hoặc khả năng hỗ trợ của riêng mô hình này đến ngày **11 tháng 6 năm 2027**.

Để tiếp tục bài tập sử dụng dịch vụ lưu trữ, người bảo trì cần có một mô hình Mistral được phê duyệt/phiên bản và mẫu thời gian chạy, hạn mức bộ tăng tốc cho dịch vụ điện toán được quản lý, ngân sách suy luận và bằng chứng về vòng đời cho phương thức lưu trữ đó. Dịch vụ điện toán được quản lý tính phí theo bộ tăng tốc được phân bổ và có trách nhiệm lọc nội dung khác với dịch vụ lưu trữ hiện tại; đừng cấp phát tài nguyên chỉ để tên mô hình cũ hoạt động. `mistral-large-4-latest` cũng đang ở trạng thái xem trước theo lịch trình đã kiểm tra, vì vậy đây không phải là phương án thay thế sáu tháng được ghi nhận. Các bài tập tokenizer NeMo cục bộ/với Large là nội dung riêng: việc ngừng cung cấp một dịch vụ lưu trữ không đồng nghĩa với việc ngừng cung cấp các tệp tokenizer đã tải xuống.

Danh mục của Foundry Local có `mistral-nemo-12b-instruct`. Vào ngày 11 tháng 12 năm 2026,
chúng tôi đã tải xuống biến thể CPU của mô hình này, `mistral-nemo-12b-instruct-generic-cpu:1` (khoảng
7 GB), và thử nghiệm với Foundry Local CLI 0.14.0 cùng gói thời gian chạy 2.4.1. Mô hình
đã trả lời một lời nhắc ngắn và dịch một cụm từ sang tiếng Tây Ban Nha. Một yêu cầu
cung cấp cho mô hình một công cụ hàm đã thất bại với lỗi máy chủ, vì vậy đừng dựa vào khả năng gọi công cụ
cục bộ của biến thể này trong bản phát hành đó. Các kiểm tra ngắn này không
xác thực phép so sánh Large/với Small hoặc toàn bộ bài tập truy xuất. Bảng
[tương thích cục bộ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
phân biệt riêng các giới hạn về khả năng và vòng đời này.

> **Lưu ý:** GitHub Models đã ngừng hoạt động vào cuối tháng 7 năm 2026, vì vậy bài học này sử dụng Microsoft Foundry Models. Sau đây là thêm thông tin về cách sử dụng [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) để tạo nguyên mẫu với các mô hình AI. 


## Mistral Large 3
Mistral Large 3 hiện là mô hình chủ lực của Mistral và được thiết kế cho mục đích sử dụng trong doanh nghiệp. Trên Microsoft Foundry, mô hình này có sẵn với ID mô hình `Mistral-Large-3`.

> **Lưu ý:** Các phiên bản trước của bài học này sử dụng Mistral Large 2 (`Mistral-large-2407`). Mô hình đó và phiên bản kế nhiệm `Mistral-large-2411` đã ngừng được cung cấp trên Microsoft Foundry, vì vậy các ví dụ hiện sử dụng Mistral Large 3.

So với các phiên bản Mistral Large trước đây, mô hình này có
-  Cửa sổ ngữ cảnh lớn hơn - tối đa 256k token
-  Trọng số mở theo Giấy phép Apache 2.0, sử dụng Mixture-of-Experts thưa (MoE) làm kiến trúc
-  Hiệu suất đa ngôn ngữ mạnh mẽ - các ngôn ngữ bao gồm: tiếng Anh, tiếng Pháp, tiếng Đức, tiếng Tây Ban Nha, tiếng Ý, tiếng Bồ Đào Nha, tiếng Hà Lan, tiếng Nga, tiếng Trung, tiếng Nhật, tiếng Hàn, tiếng Ả Rập và tiếng Hindi.

Với những tính năng này, Mistral Large vượt trội trong các lĩnh vực sau 
- *Tạo sinh tăng cường truy xuất (RAG)* - nhờ cửa sổ ngữ cảnh lớn hơn
- *Gọi hàm* - mô hình này có khả năng gọi hàm tích hợp, cho phép tích hợp với các công cụ và API bên ngoài. Các lệnh gọi này có thể được thực hiện song song hoặc tuần tự. 
- *Tạo mã* - mô hình này vượt trội trong việc tạo mã Python, Java, TypeScript và C++. 

### Ví dụ RAG sử dụng Mistral Large 3 

Trong ví dụ này, chúng ta sử dụng Mistral Large 3 để triển khai mẫu RAG trên một tài liệu văn bản. Câu hỏi được viết bằng tiếng Hàn và hỏi về các hoạt động của tác giả trước khi vào đại học. 

Nó sử dụng `text-embedding-3-small` (phiên bản Azure `1`) để tạo vector nhúng cho cả tài liệu lẫn câu hỏi. Một **vector nhúng** là danh sách các số biểu thị ý nghĩa của văn bản; FAISS tìm kiếm các danh sách này để tìm những đoạn tương tự. Cách này thay thế dịch vụ Cohere `embed-v-4-0` này sẽ ngừng cung cấp vào **ngày 1 tháng 6 năm 2027**, mà không cần thay đổi bài thực hành tạo sinh Mistral.

Triển khai mô hình nhúng trong cùng tài nguyên Foundry và đặt `AZURE_INFERENCE_EMBEDDINGS_MODEL` thành tên triển khai của mô hình. Chạy lại toàn bộ ô truy xuất để tạo lại **toàn bộ** vector của tài liệu và câu hỏi rồi xây dựng lại chỉ mục. Ngay cả khi hai mô hình tạo ra cùng số lượng giá trị, các vector của chúng cũng không thể thay thế cho nhau. Việc thay đổi mô hình nhúng này không giải quyết được trở ngại về vòng đời của mô hình tạo sinh Mistral.

Các mẫu gọi Microsoft Foundry Models bằng `openai` gói Python (`pip install openai`) thông qua điểm cuối tương thích OpenAI của tài nguyên Foundry. `/openai/v1/` điểm cuối. 

Lời nhắc gửi đến mô hình Mistral bao gồm cả câu hỏi lẫn các đoạn được truy xuất có nội dung tương tự câu hỏi. Sau đó, mô hình đưa ra câu trả lời bằng ngôn ngữ tự nhiên. 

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

# Deploy text-embedding-3-small version 1; use it for both documents and queries.
embed_model_name = os.environ.get("AZURE_INFERENCE_EMBEDDINGS_MODEL", "text-embedding-3-small")

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings, dtype=np.float32)


d = text_embeddings.shape[1]
# Rebuild from these new document vectors; do not reuse an index from another model.
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding, dtype=np.float32)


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
Mistral Small là một mô hình khác trong họ mô hình Mistral thuộc danh mục doanh nghiệp cao/cấp. Như tên gọi cho thấy, mô hình này là một Mô hình Ngôn ngữ Nhỏ (SLM). Ưu điểm của việc sử dụng Mistral Small là: 
- Tiết kiệm chi phí so với các LLM của Mistral như Mistral Large và NeMo — giá thấp hơn 80%
- Độ trễ thấp — phản hồi nhanh hơn so với các LLM của Mistral
- Linh hoạt - có thể triển khai trên nhiều môi trường khác nhau với ít hạn chế hơn về tài nguyên cần thiết. 


Mistral Small phù hợp cho: 
- Các tác vụ dựa trên văn bản như tóm tắt, phân tích cảm xúc và dịch thuật. 
- Các ứng dụng có nhiều yêu cầu thường xuyên nhờ tính hiệu quả về chi phí. 
- Các tác vụ về mã có độ trễ thấp như đánh giá và đề xuất mã. 

> **Trở ngại về vòng đời:** `mistral-small-2503` đã bị đánh dấu lỗi thời vào **ngày 9 tháng 10 năm 2026** và sẽ ngừng hoạt động vào **ngày 15 tháng 2 năm 2027**. Đừng bắt đầu triển khai mới cho bài thực hành này. Hãy kiểm tra [lịch trình ngừng cung cấp các mô hình Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); mô hình thay thế phải giữ nguyên mục tiêu so sánh Mistral này và có hợp đồng API đã được xác minh.

## So sánh Mistral Small và Mistral Large 

Để xem sự khác biệt về độ trễ giữa Mistral Small và Large, hãy chạy các ô bên dưới. 

Bạn sẽ thấy thời gian phản hồi chênh lệch khoảng 3–5 giây. Cũng hãy lưu ý độ dài và phong cách phản hồi với cùng một lời nhắc.  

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

Mô hình này được xem là bản nâng cấp cho LLM mã nguồn mở trước đó của Mistral, Mistral 7B. 

Một số tính năng khác của mô hình NeMo gồm: 

- *Token hóa hiệu quả hơn:* Mô hình này sử dụng bộ tách token Tekken thay cho tiktoken được dùng phổ biến hơn. Nhờ vậy, mô hình hoạt động tốt hơn với nhiều ngôn ngữ và mã nguồn. 

- *Tinh chỉnh:* Có thể tinh chỉnh mô hình cơ sở. Điều này mang lại sự linh hoạt hơn cho các trường hợp sử dụng cần tinh chỉnh. 

- *Gọi hàm:* Mistral đã huấn luyện NeMo để gọi hàm, nghĩa là mô hình có thể yêu cầu mã của bạn chạy một công cụ. Môi trường chạy của bạn cũng phải hỗ trợ gọi công cụ. Trong bài đánh giá này, Foundry Local đã từ chối yêu cầu gọi công cụ-hàm đối với biến thể NeMo chạy trên CPU, vì vậy hãy kiểm tra thiết lập của riêng bạn trước.


### So sánh bộ tách token 

Trong ví dụ này, chúng ta sẽ xem cách Mistral NeMo xử lý việc tách token so với Mistral Large. 

Cả hai ví dụ đều dùng cùng một lời nhắc. Mistral NeMo giới thiệu bộ tách token Tekken, cần ít token hơn bộ tách token SentencePiece cũ được dùng trong các phiên bản Mistral Large trước đây. Mistral Large 3 hiện cũng dùng Tekken, vì vậy cả hai ví dụ sẽ trả về cùng số lượng token. 

> **Lưu ý:** Mistral NeMo không còn được cung cấp trong danh mục mô hình Microsoft Foundry. Các ví dụ về bộ tách token bên dưới chạy cục bộ với `mistral-common` gói này, gói này tải xuống tệp bộ tách token của từng mô hình từ Hugging Face, vì vậy không cần triển khai mô hình hay khóa API.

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

## Hành trình học tập chưa dừng lại ở đây, hãy tiếp tục hành trình

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập Học tập về AI tạo sinh của chúng tôi](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->