# การสร้างด้วยโมเดล Mistral 

## บทนำ 

บทเรียนนี้จะครอบคลุม: 
- การสำรวจโมเดล Mistral ต่าง ๆ 
- ความเข้าใจเกี่ยวกับกรณีการใช้งานและสถานการณ์สำหรับแต่ละโมเดล 
- การสำรวจตัวอย่างโค้ดที่แสดงฟีเจอร์เฉพาะของแต่ละโมเดล 

## โมเดล Mistral 

ในบทเรียนนี้ เราจะสำรวจโมเดล Mistral 3 รุ่นที่แตกต่างกัน: 
**Mistral Large**, **Mistral Small** และ **Mistral Nemo** 

Mistral Large และ Mistral Small พร้อมใช้งานบน [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) และคิดค่าบริการตามการใช้งานจากการสมัครใช้งาน Azure ของคุณ ส่วน Mistral NeMo ไม่มีให้บริการบน Foundry อีกต่อไป ดังนั้นบทเรียนนี้จึงใช้เฉพาะตัวแยกหน่วยคำ ซึ่งทำงานในเครื่องโดยไม่ต้องเรียก API

> **หมายเหตุ:** GitHub Models ยุติการให้บริการเมื่อสิ้นเดือนกรกฎาคม 2026 ดังนั้นบทเรียนนี้จึงใช้ Microsoft Foundry Models ดูรายละเอียดเพิ่มเติมเกี่ยวกับการใช้ [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) เพื่อสร้างต้นแบบด้วยโมเดล AI 


## Mistral Large 3
Mistral Large 3 เป็นโมเดลเรือธงรุ่นปัจจุบันจาก Mistral และออกแบบมาสำหรับการใช้งานในองค์กร บน Microsoft Foundry โมเดลนี้พร้อมใช้งานด้วย ID โมเดล `Mistral-Large-3`.

> **หมายเหตุ:** บทเรียนเวอร์ชันก่อนหน้าใช้ Mistral Large 2 (`Mistral-large-2407`) โมเดลดังกล่าวและรุ่นต่อจากมัน `Mistral-large-2411` ถูกยุติการให้บริการบน Microsoft Foundry แล้ว ดังนั้นตัวอย่างจึงใช้ Mistral Large 3 ในขณะนี้

เมื่อเทียบกับ Mistral Large เวอร์ชันก่อนหน้า โมเดลนี้นำเสนอ
-  หน้าต่างบริบทขนาดใหญ่ขึ้น - สูงสุด 256k tokens
-  น้ำหนักเปิดภายใต้สัญญาอนุญาต Apache 2.0 โดยใช้สถาปัตยกรรม Sparse Mixture-of-Experts (MoE)
-  ประสิทธิภาพด้านความสามารถหลายภาษาที่แข็งแกร่ง - ภาษาที่รองรับ ได้แก่: อังกฤษ ฝรั่งเศส เยอรมัน สเปน อิตาลี โปรตุเกส ดัตช์ รัสเซีย จีน ญี่ปุ่น เกาหลี อาหรับ และฮินดี

ด้วยฟีเจอร์เหล่านี้ Mistral Large โดดเด่นในด้าน 
- *Retrieval Augmented Generation (RAG)* - เนื่องจากหน้าต่างบริบทที่ใหญ่ขึ้น
- *Function Calling* - โมเดลนี้มีฟีเจอร์เรียกใช้งานฟังก์ชันแบบเนทีฟ ซึ่งช่วยให้รวมกับเครื่องมือและ API ภายนอกได้ สามารถเรียกได้ทั้งแบบขนานหรือทีละตัวเรียงลำดับ
- *Code Generation* - โมเดลนี้โดดเด่นในการเขียนโปรแกรม Python, Java, TypeScript และ C++ 

### ตัวอย่าง RAG โดยใช้ Mistral Large 3 

ในตัวอย่างนี้ เราใช้ Mistral Large 3 เพื่อเรียกใช้รูปแบบ RAG กับเอกสารข้อความ คำถามเขียนเป็นภาษาเกาหลีและถามเกี่ยวกับกิจกรรมของผู้เขียนก่อนเข้ามหาวิทยาลัย 

ใช้โมเดล Cohere Embed v4 (`embed-v-4-0`) เพื่อสร้างเวกเตอร์ฝังตัวของเอกสารข้อความและคำถามด้วย สำหรับตัวอย่างนี้ ใช้แพ็กเกจ Python faiss เป็นที่จัดเก็บเวกเตอร์ 

ตัวอย่างเรียกใช้ Microsoft Foundry Models ด้วย `openai` แพ็กเกจ Python (`pip install openai`) ผ่านทรัพยากร Foundry ที่รองรับ OpenAI `/openai/v1/` ปลายทาง 

ข้อความ prompt ที่ส่งไปยังโมเดล Mistral รวมทั้งคำถามและส่วนที่นำกลับมาซึ่งคล้ายกับคำถาม โมเดลจะให้คำตอบเป็นภาษาธรรมชาติ 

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
Mistral Small เป็นอีกโมเดลหนึ่งในตระกูล Mistral ภายใต้หมวด premier/enterprise ตามชื่อบ่งบอกว่าเป็น Small Language Model (SLM) ข้อดีของการใช้ Mistral Small คือ: 
- ประหยัดค่าใช้จ่ายเมื่อเทียบกับ LLM ของ Mistral เช่น Mistral Large และ NeMo - ลดราคาถึง 80%
- ความหน่วงต่ำ - ตอบสนองรวดเร็วกว่ารุ่น LLM ของ Mistral
- ยืดหยุ่น - สามารถปรับใช้ในหลายสภาพแวดล้อม โดยมีข้อจำกัดด้านทรัพยากรน้อยกว่า 


Mistral Small เหมาะสำหรับ: 
- งานที่ใช้ข้อความเป็นหลัก เช่น สรุปข้อความ วิเคราะห์อารมณ์ และแปลภาษา 
- แอปพลิเคชันที่มีการเรียกใช้งานบ่อยครั้ง เนื่องจากประหยัดค่าใช้จ่าย 
- งานเขียนโค้ดที่ต้องการความหน่วงต่ำ เช่น ตรวจสอบและแนะนำโค้ด 

> **หมายเหตุ:** โมเดล `Mistral-small` รุ่นดั้งเดิมเลิกให้บริการจาก Microsoft Foundry แล้ว ตัวอย่างนี้ใช้ `mistral-small-2503` (Mistral Small 3.1) โมเดลต่าง ๆ จะทยอยเลิกให้บริการเมื่อเวลาผ่านไป โปรดตรวจสอบ [กำหนดการเลิกให้บริการโมเดลของ Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst) และใช้ Mistral Small รุ่นใหม่ล่าสุดที่มีในแค็ตตาล็อก Foundry ของคุณ หากโมเดลนี้เลิกให้บริการแล้ว

## การเปรียบเทียบ Mistral Small และ Mistral Large 

เพื่อแสดงความแตกต่างในความหน่วงระหว่าง Mistral Small และ Large ให้รันโค้ดด้านล่างนี้ 

คุณจะเห็นความแตกต่างของเวลาตอบสนองประมาณ 3-5 วินาที นอกจากนี้ยังสังเกตความยาวและรูปแบบการตอบสนองของคำถามเดียวกันได้ด้วย  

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

Mistral NeMo เป็นโมเดลแบบเปิดที่เผยแพร่ภายใต้สัญญาอนุญาต Apache 2.0 

มันถูกมองว่าเป็นการอัปเกรดจาก LLM โอเพ่นซอร์สรุ่นก่อนของ Mistral คือ Mistral 7B 

ฟีเจอร์อื่น ๆ ของโมเดล NeMo ได้แก่: 

- *การแบ่งโทเคนที่มีประสิทธิภาพมากขึ้น:* โมเดลนี้ใช้ตัวแยกโทเคน Tekken แทน tiktoken ที่ใช้กันแพร่หลายกว่า ซึ่งช่วยเพิ่มประสิทธิภาพในหลายภาษาและโค้ด 

- *การปรับแต่ง (Finetuning):* โมเดลฐานเปิดให้ปรับแต่งได้ซึ่งช่วยให้อิสระในการใช้งานในกรณีที่ต้องการปรับแต่งเพิ่มเติม 

- *การเรียกใช้งานฟังก์ชันแบบเนทีฟ* - เช่นเดียวกับ Mistral Large โมเดลนี้ถูกฝึกอบรมให้รองรับการเรียกใช้งานฟังก์ชัน ซึ่งถือเป็นหนึ่งในโมเดลโอเพ่นซอร์สรุ่นแรกที่ทำได้


### การเปรียบเทียบ Tokenizers 

ในตัวอย่างนี้ เราจะดูว่า Mistral NeMo จัดการการแบ่งโทเคนอย่างไรเมื่อเทียบกับ Mistral Large 

ตัวอย่างทั้งสองใช้พรอมป์ตเดียวกัน Mistral NeMo เปิดตัวโทเคไนเซอร์ Tekken ซึ่งใช้โทเคนน้อยกว่าโทเคไนเซอร์ SentencePiece รุ่นเก่าที่ Mistral Large เวอร์ชันก่อนหน้าใช้ ตอนนี้ Mistral Large 3 ก็ใช้ Tekken เช่นกัน ดังนั้นคุณควรเห็นว่าตัวอย่างทั้งสองส่งคืนจำนวนโทเคนเท่ากัน 

> **หมายเหตุ:** Mistral NeMo ไม่มีให้บริการในแค็ตตาล็อกโมเดล Microsoft Foundry อีกต่อไป ตัวอย่าง tokenizer ด้านล่างทำงานในเครื่องด้วยแพ็กเกจ `mistral-common` ซึ่งดาวน์โหลดไฟล์ tokenizer ของแต่ละโมเดลจาก Hugging Face ดังนั้นจึงไม่จำเป็นต้องมีการปรับใช้โมเดลหรือคีย์ API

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

## การเรียนรู้ไม่ได้หยุดเพียงเท่านี้ เดินหน้าต่อไป

หลังจากจบบทเรียนนี้แล้ว ลองดูที่ [คอลเลกชันการเรียนรู้ Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) เพื่อเพิ่มพูนความรู้ Generative AI ของคุณ!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->