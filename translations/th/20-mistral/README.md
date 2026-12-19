# การพัฒนาด้วยโมเดล Mistral 

## บทนำ 

บทเรียนนี้ครอบคลุมเรื่องต่อไปนี้: 
- สำรวจโมเดล Mistral แบบต่าง ๆ 
- ทำความเข้าใจกรณีการใช้งานและสถานการณ์ที่เหมาะกับแต่ละโมเดล 
- สำรวจตัวอย่างโค้ดที่แสดงคุณสมบัติเฉพาะของแต่ละโมเดล 

## โมเดล Mistral 

ในบทเรียนนี้ เราจะสำรวจโมเดล Mistral 3 แบบ ได้แก่: 
**Mistral Large**, **Mistral Small** และ **Mistral Nemo**. 

แบบฝึกหัด Mistral ที่โฮสต์ไว้ด้านล่างจำเป็นต้องได้รับการปรับปรุงวงจรชีวิตก่อนจึงจะใช้งานได้ตลอดช่วงเวลาทบทวนหกเดือน ตามที่ตรวจสอบเมื่อวันที่ **11 ธันวาคม 2026**, `Mistral-Large-3` ยังอยู่ในสถานะพรีวิวและยังไม่มีการประกาศวันเลิกให้บริการ ส่วน `mistral-small-2503` เลิกใช้งานแล้ว และจะยุติให้บริการในวันที่ **15 กุมภาพันธ์ 2027**. ดู [การทบทวนวงจรชีวิตของผู้ให้บริการ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) ก่อนนำไปใช้งาน

ตัวเลือกโมเดลสำหรับการสร้างข้อความยังคงเดิมจนกว่าจะตรวจสอบโมเดล Mistral ทดแทนที่เข้ากันได้แล้ว โมเดล Small ที่แนะนำให้ใช้แทน `mistralai-mistral-small-4-119b-2603`ใช้การประมวลผลที่มีการจัดการ ส่วน [คู่มือการประมวลผลที่มีการจัดการ](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) ระบุรูปแบบคำขอแบบเดียวกัน `/openai/v1/` แต่คำขอต้องใช้ **ชื่อการปรับใช้**, ไม่ใช่ ID ของโมเดลในแค็ตตาล็อก รูปแบบ API ที่เหมือนกันนี้ไม่ได้ยืนยันลักษณะการสุ่มตัวอย่างหรือการรองรับของโมเดลนี้โดยเฉพาะจนถึงวันที่ **11 มิถุนายน 2027**.

หากต้องการให้แบบฝึกหัดที่โฮสต์ไว้ใช้งานได้ ผู้ดูแลต้องมีโมเดล Mistral ที่ได้รับอนุมัติ/รุ่นและเทมเพลตรันไทม์ โควตาตัวเร่งความเร็วสำหรับการประมวลผลที่มีการจัดการ งบประมาณสำหรับการอนุมาน และหลักฐานวงจรชีวิตสำหรับเส้นทางการโฮสต์ดังกล่าว การประมวลผลที่มีการจัดการคิดค่าบริการตามตัวเร่งความเร็วที่จัดสรรไว้ และมีความรับผิดชอบด้านการกรองเนื้อหาที่แตกต่างจากบริการโฮสต์ปัจจุบัน อย่าจัดเตรียมทรัพยากรนี้เพียงเพื่อให้ชื่อโมเดลเก่าใช้งานได้ `mistral-large-4-latest` ก็ยังอยู่ในสถานะพรีวิวตามกำหนดการที่ตรวจสอบ จึงไม่ใช่ทางเลือกทดแทนที่มีเอกสารรองรับสำหรับหกเดือน ส่วนแบบฝึกหัดโทเคไนเซอร์ NeMo/Large ในเครื่องนั้นแยกต่างหาก การยุติบริการโฮสต์ไม่ได้ทำให้ไฟล์โทเคไนเซอร์ที่ดาวน์โหลดไว้ถูกยุติตามไปด้วย

แค็ตตาล็อกของ Foundry Local มี `mistral-nemo-12b-instruct`. เมื่อวันที่ 11 ธันวาคม 2026
เราได้ดาวน์โหลดเวอร์ชัน CPU ของโมเดล ซึ่งมีขนาด `mistral-nemo-12b-instruct-generic-cpu:1` (ประมาณ
7 GB)และทดสอบด้วย Foundry Local CLI 0.14.0 และแพ็กเกจรันไทม์ 2.4.1 โมเดลตอบคำถามสั้น ๆ และแปลวลีเป็นภาษาสเปนได้ คำขอที่
เสนอเครื่องมือฟังก์ชันให้โมเดล
ส่งผลให้เกิดข้อผิดพลาดจากเซิร์ฟเวอร์ ดังนั้นอย่าพึ่งพาการเรียกใช้เครื่องมือในเครื่องด้วยเวอร์ชันนี้ในรุ่นดังกล่าว การตรวจสอบสั้น ๆ เหล่านี้ไม่ได้
ยืนยันผลการเปรียบเทียบ Large กับ
Small/หรือการทำแบบฝึกหัดการดึงข้อมูลทั้งหมดให้เสร็จสมบูรณ์ ตาราง
[ความเข้ากันได้ในเครื่อง](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
แยกข้อจำกัดด้านความสามารถและวงจรชีวิตเหล่านี้ไว้อย่างชัดเจน

> **หมายเหตุ:** GitHub Models ยุติให้บริการเมื่อสิ้นเดือนกรกฎาคม 2026 ดังนั้นบทเรียนนี้จึงใช้ Microsoft Foundry Models ดูรายละเอียดเพิ่มเติมเกี่ยวกับการใช้ [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) เพื่อสร้างต้นแบบด้วยโมเดล AI ได้ที่นี่ 


## Mistral Large 3
ปัจจุบัน Mistral Large 3 เป็นโมเดลเรือธงของ Mistral และออกแบบมาสำหรับการใช้งานในองค์กร บน Microsoft Foundry มีให้บริการด้วย model ID `Mistral-Large-3`.

> **หมายเหตุ:** บทเรียนเวอร์ชันก่อนหน้านี้ใช้ Mistral Large 2 (`Mistral-large-2407`). โมเดลดังกล่าวและโมเดลรุ่นต่อจากนั้น `Mistral-large-2411` ถูกยุติให้บริการจาก Microsoft Foundry แล้ว ดังนั้นตัวอย่างจึงเปลี่ยนมาใช้ Mistral Large 3

เมื่อเทียบกับ Mistral Large รุ่นก่อน โมเดลนี้มีคุณสมบัติดังต่อไปนี้
-  หน้าต่างบริบทขนาดใหญ่ขึ้น รองรับได้สูงสุด 256k โทเค็น
-  เปิดเผยน้ำหนักโมเดลภายใต้สัญญาอนุญาต Apache 2.0 โดยใช้สถาปัตยกรรม Mixture-of-Experts แบบเบาบาง (MoE) สถาปัตยกรรม
-  ประสิทธิภาพด้านหลายภาษาสูง รองรับภาษาอังกฤษ ฝรั่งเศส เยอรมัน สเปน อิตาลี โปรตุเกส ดัตช์ รัสเซีย จีน ญี่ปุ่น เกาหลี อาหรับ และฮินดี

ด้วยคุณสมบัติเหล่านี้ Mistral Large จึงโดดเด่นในด้าน 
- *การสร้างแบบเสริมด้วยการดึงข้อมูล (RAG)* — ด้วยหน้าต่างบริบทที่ใหญ่ขึ้น
- *การเรียกใช้ฟังก์ชัน* — โมเดลนี้รองรับการเรียกใช้ฟังก์ชันในตัว ซึ่งช่วยให้ผสานการทำงานกับเครื่องมือและ API ภายนอกได้ โดยเรียกใช้พร้อมกันหรือเรียงลำดับทีละรายการก็ได้ 
- *การสร้างโค้ด* — โมเดลนี้โดดเด่นในการสร้างโค้ด Python, Java, TypeScript และ C++ 

### ตัวอย่าง RAG ที่ใช้ Mistral Large 3 

ในตัวอย่างนี้ เราใช้ Mistral Large 3 เพื่อทำรูปแบบ RAG กับเอกสารข้อความ คำถามเขียนเป็นภาษาเกาหลีและถามเกี่ยวกับกิจกรรมของผู้เขียนก่อนเข้าเรียนมหาวิทยาลัย 

โดยใช้ `text-embedding-3-small` (เวอร์ชัน Azure `1`) เพื่อสร้างเวกเตอร์ฝังตัวของทั้งเอกสารและคำถาม เวกเตอร์ **ฝังตัว** คือรายการตัวเลขที่แทนความหมายของข้อความ FAISS ใช้ค้นหารายการเหล่านี้เพื่อหาข้อความส่วนที่คล้ายกัน ซึ่งมาแทน `embed-v-4-0` บริการโฮสต์ของ Cohere ที่จะยุติให้บริการในวันที่ **1 มิถุนายน 2027**, โดยไม่เปลี่ยนแบบฝึกหัดการสร้างข้อความด้วย Mistral

ปรับใช้โมเดลเวกเตอร์ฝังตัวในทรัพยากร Foundry เดียวกัน แล้วกำหนด `AZURE_INFERENCE_EMBEDDINGS_MODEL` ให้เป็นชื่อการปรับใช้ของโมเดลนั้น เรียกใช้เซลล์การดึงข้อมูลทั้งหมดอีกครั้งเพื่อสร้าง **เวกเตอร์** ของเอกสารและคำค้นใหม่ รวมถึงสร้างดัชนีใหม่ แม้โมเดลสองตัวจะสร้างค่าจำนวนเท่ากัน แต่เวกเตอร์ของโมเดลทั้งสองก็ใช้แทนกันไม่ได้ การเปลี่ยนโมเดลเวกเตอร์ฝังตัวนี้ไม่ได้แก้ปัญหาข้อจำกัดด้านวงจรชีวิตของโมเดล Mistral สำหรับการสร้างข้อความ

ตัวอย่างเรียกใช้ Microsoft Foundry Models ด้วยแพ็กเกจ `openai` Python (`pip install openai`) ผ่านปลายทางที่เข้ากันได้กับ OpenAI ของทรัพยากร Foundry `/openai/v1/` ปลายทาง 

พรอมต์ที่ส่งให้โมเดล Mistral มีทั้งคำถามและส่วนข้อความที่ดึงมา ซึ่งคล้ายกับคำถาม จากนั้นโมเดลจะสร้างคำตอบเป็นภาษาธรรมชาติ 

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
Mistral Small เป็นอีกโมเดลหนึ่งในตระกูล Mistral ซึ่งอยู่ในหมวดหมู่ระดับ/องค์กรระดับพรีเมียม ตามชื่อที่บ่งบอก โมเดลนี้เป็นโมเดลภาษาขนาดเล็ก (SLM)ข้อดีของการใช้ Mistral Small ได้แก่: 
- ประหยัดค่าใช้จ่ายเมื่อเทียบกับ LLM ของ Mistral เช่น Mistral Large และ NeMo โดยมีราคาลดลง 80%
- เวลาแฝงต่ำ ตอบสนองได้เร็วกว่า LLM ของ Mistral
- ยืดหยุ่น สามารถนำไปใช้ในสภาพแวดล้อมต่าง ๆ ได้โดยมีข้อจำกัดด้านทรัพยากรที่ต้องใช้ลดลง 


Mistral Small เหมาะสำหรับ: 
- งานที่ใช้ข้อความ เช่น การสรุป การวิเคราะห์ความรู้สึก และการแปล 
- แอปพลิเคชันที่มีคำขอบ่อยครั้ง เนื่องจากมีประสิทธิภาพด้านต้นทุน 
- งานเขียนโค้ดที่ต้องการเวลาแฝงต่ำ เช่น การตรวจทานและการแนะนำโค้ด 

> **ข้อจำกัดด้านวงจรชีวิต:** `mistral-small-2503` เลิกใช้งานเมื่อวันที่ **9 ตุลาคม 2026** และจะยุติให้บริการในวันที่ **15 กุมภาพันธ์ 2027**. อย่าเริ่มการปรับใช้ใหม่สำหรับแบบฝึกหัดนี้ ตรวจสอบ [กำหนดการยุติให้บริการโมเดลของ Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)โมเดลทดแทนต้องยังคงตรงตามวัตถุประสงค์ด้าน Mistral ของการเปรียบเทียบนี้ และต้องมีสัญญา API ที่ผ่านการตรวจสอบแล้ว

## เปรียบเทียบ Mistral Small กับ Mistral Large 

หากต้องการดูความแตกต่างของเวลาแฝงระหว่าง Mistral Small กับ Large ให้เรียกใช้เซลล์ด้านล่าง 

คุณควรเห็นความแตกต่างของเวลาตอบสนองประมาณ 3–5 วินาที นอกจากนี้ ให้สังเกตความยาวและรูปแบบของคำตอบจากพรอมต์เดียวกันด้วย  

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

Mistral NeMo เป็นโมเดลเปิดที่เผยแพร่ภายใต้สัญญาอนุญาต Apache 2.0 

ถือเป็นการอัปเกรดจาก LLM แบบโอเพนซอร์สรุ่นก่อนของ Mistral อย่าง Mistral 7B 

คุณสมบัติอื่น ๆ ของโมเดล NeMo ได้แก่: 

- *การแบ่งโทเค็นที่มีประสิทธิภาพยิ่งขึ้น:* โมเดลนี้ใช้โทเคไนเซอร์ Tekken แทน tiktoken ที่นิยมใช้กันมากกว่า จึงให้ประสิทธิภาพที่ดีขึ้นกับภาษาและโค้ดที่หลากหลาย 

- *การปรับแต่งโมเดล:* มีโมเดลพื้นฐานให้ปรับแต่ง ซึ่งช่วยเพิ่มความยืดหยุ่นสำหรับกรณีการใช้งานที่อาจต้องปรับแต่งโมเดล 

- *การเรียกใช้ฟังก์ชัน:* Mistral ฝึก NeMo ให้เรียกใช้ฟังก์ชันได้ หมายความว่าโมเดลสามารถสั่งให้โค้ดของคุณเรียกใช้เครื่องมือได้ รันไทม์ของคุณก็ต้องรองรับการเรียกใช้เครื่องมือด้วย ในการทบทวนครั้งนี้ Foundry Local ปฏิเสธคำขอใช้เครื่องมือฟังก์ชันกับ NeMo เวอร์ชัน CPU ดังนั้นควรทดสอบการตั้งค่าของคุณเองก่อน


### เปรียบเทียบโทเคไนเซอร์ 

ในตัวอย่างนี้ เราจะดูว่า Mistral NeMo จัดการการแบ่งโทเค็นอย่างไรเมื่อเทียบกับ Mistral Large 

ตัวอย่างทั้งสองใช้พรอมต์เดียวกัน Mistral NeMo เปิดตัวโทเคไนเซอร์ Tekken ซึ่งใช้โทเค็นน้อยกว่าโทเคไนเซอร์ SentencePiece รุ่นเก่าที่ Mistral Large รุ่นก่อนหน้าใช้ ปัจจุบัน Mistral Large 3 ก็ใช้ Tekken เช่นกัน ดังนั้นตัวอย่างทั้งสองควรคืนจำนวนโทเค็นเท่ากัน 

> **หมายเหตุ:** ไม่มี Mistral NeMo ให้บริการในแค็ตตาล็อกโมเดลของ Microsoft Foundry อีกต่อไป ตัวอย่างโทเคไนเซอร์ด้านล่างทำงานในเครื่องด้วยแพ็กเกจ `mistral-common` ซึ่งดาวน์โหลดไฟล์โทเคไนเซอร์ของแต่ละโมเดลจาก Hugging Face จึงไม่จำเป็นต้องปรับใช้โมเดลหรือใช้คีย์ API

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

## การเรียนรู้ยังไม่สิ้นสุดเพียงเท่านี้ มาต่อเส้นทางการเรียนรู้กัน

หลังจากเรียนบทเรียนนี้จบแล้ว ลองดู [คอลเลกชันการเรียนรู้ Generative AI ของเรา](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) เพื่อพัฒนาความรู้ด้าน Generative AI ของคุณให้ก้าวหน้ายิ่งขึ้น!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->