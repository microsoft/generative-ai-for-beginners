# การสร้างด้วยโมเดลตระกูล Meta 

## บทนำ 

บทเรียนนี้จะครอบคลุม: 

- สำรวจโมเดลหลักสองรุ่นในตระกูล Meta ได้แก่ Llama 3.1 และ Llama 3.2 รวมถึงทางเลือกที่มีให้ใช้งานในปัจจุบันในตัวอย่างโค้ด (Llama 3.3 และ Llama 4) 
- ทำความเข้าใจกรณีการใช้งานและสถานการณ์สำหรับแต่ละโมเดล 
- ตัวอย่างโค้ดเพื่อแสดงคุณสมบัติเฉพาะของแต่ละโมเดล 


## ตระกูลโมเดล Meta 

ในบทเรียนนี้ เราจะสำรวจโมเดล 2 รุ่นจากตระกูล Meta หรือ “ฝูง Llama” ได้แก่ Llama 3.1 และ Llama 3.2 ตัวอย่างโค้ดที่สามารถเรียกใช้ได้ใช้ Llama 3.3 และ Llama 4 ซึ่งเป็นตัวเลือกอื่นที่มีอยู่ในแค็ตตาล็อก Microsoft Foundry Models ในขณะนี้

โมเดลเหล่านี้มีหลายรุ่นและสามารถใช้งานได้ใน [Microsoft Foundry Models catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)

> **หมายเหตุ:** GitHub Models ยุติการให้บริการเมื่อสิ้นเดือนกรกฎาคม 2026 ดูรายละเอียดเพิ่มเติมเกี่ยวกับการใช้ [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) เพื่อทดลองสร้างต้นแบบด้วยโมเดล AI

> **หมายเหตุ:** เวอร์ชันโมเดลเฉพาะที่ใช้เขียนบทเรียนนี้ในตอนแรก (Llama 3.1 70B/405B Instruct, Llama 3.2 11B/90B Vision Instruct) ถูกถอดออกจากแค็ตตาล็อก Microsoft Foundry Models แล้ว ตัวอย่างโค้ดด้านล่างใช้ `Llama-3.3-70B-Instruct` และ `Llama-4-Scout-17B-16E-Instruct` ซึ่งเป็นทางเลือกที่มีให้ใช้งานในแค็ตตาล็อก Microsoft Foundry Models ในปัจจุบัน จึงยังคงรันได้ในตอนนี้

รูปแบบของโมเดล (ตามที่กล่าวถึงเดิมในบทเรียนนี้): 
- Llama 3.1 - 70B Instruct (เลิกใช้งานแล้ว) 
- Llama 3.1 - 405B Instruct (เลิกใช้งานแล้ว) 
- Llama 3.2 - 11B Vision Instruct (เลิกใช้งานแล้ว) 
- Llama 3.2 - 90B Vision Instruct (เลิกใช้งานแล้ว) 

ทางเลือกที่มีให้ใช้งานในขณะนี้ซึ่งใช้ในตัวอย่างโค้ด: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*หมายเหตุ: โมเดล Llama 3 รุ่นต่าง ๆ ที่กล่าวถึงข้างต้นเก็บไว้เพื่อเป็นข้อมูลทางประวัติศาสตร์ และไม่มีให้ใช้งานใน Microsoft Foundry Models อีกต่อไป*

## Llama 3.1 

ด้วยพารามิเตอร์ 405 พันล้าน Llama 3.1 จัดอยู่ในหมวดหมู่ LLM แบบโอเพ่นซอร์ส 

โมเดลนี้เป็นการอัปเกรดจาก Llama 3 รุ่นก่อนโดยมี: 

- หน้าต่างบริบทที่ใหญ่ขึ้น - 128k tokens เทียบกับ 8k tokens 
- Max Output Tokens ที่ใหญ่ขึ้น - 4096 เทียบกับ 2048 
- การรองรับหลายภาษาได้ดีขึ้น - เนื่องจากมี token การฝึกที่มากขึ้น 

สิ่งเหล่านี้ช่วยให้ Llama 3.1 สามารถจัดการกรณีการใช้งานที่ซับซ้อนมากขึ้นเมื่อสร้างแอปพลิเคชัน GenAI รวมถึง: 
- การเรียกฟังก์ชันในตัว - ความสามารถในการเรียกใช้เครื่องมือและฟังก์ชันภายนอกนอกเหนือจากเวิร์กโฟลว์ของ LLM
- ประสิทธิภาพ RAG ดีขึ้น - เนื่องจากหน้าต่างบริบทที่กว้างขึ้น 
- การสร้างข้อมูลสังเคราะห์ - ความสามารถในการสร้างข้อมูลที่มีประสิทธิภาพสำหรับงาน เช่น การปรับแต่งเพิ่มเติม 

### การเรียกฟังก์ชันในตัว 

Llama 3.1 ได้รับการปรับแต่งให้มีประสิทธิภาพมากขึ้นในการเรียกฟังก์ชันหรือเครื่องมือ นอกจากนี้ยังมีเครื่องมือในตัวสองอย่างที่โมเดลสามารถระบุได้ว่าสอดคล้องกับคำสั่งของผู้ใช้ เครื่องมือเหล่านี้คือ: 

- **Brave Search** - ใช้สำหรับการค้นหาข้อมูลปัจจุบันเช่นสภาพอากาศโดยการค้นหาเว็บ 
- **Wolfram Alpha** - ใช้สำหรับการคำนวณทางคณิตศาสตร์ที่ซับซ้อนมากขึ้น ดังนั้นไม่จำเป็นต้องเขียนฟังก์ชันเอง 

คุณยังสามารถสร้างเครื่องมือที่กำหนดเองที่ LLM สามารถเรียกใช้ได้ 

ในตัวอย่างโค้ดด้านล่าง: 

- เรากำหนดเครื่องมือที่ใช้ได้ (brave_search, wolfram_alpha) ในพรอมต์ระบบ 
- ส่งพรอมต์ผู้ใช้ที่ถามเกี่ยวกับสภาพอากาศในเมืองใดเมืองหนึ่ง 
- LLM จะตอบกลับด้วยการเรียกเครื่องมือไปยัง Brave Search ซึ่งจะมีลักษณะดังนี้ `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*หมายเหตุ: ตัวอย่างนี้ทำการเรียกเครื่องมือเท่านั้น หากต้องการผลลัพธ์ คุณต้องสร้างบัญชีฟรีบนหน้า Brave API และกำหนดฟังก์ชันเอง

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

แม้จะเป็น LLM แต่ข้อจำกัดหนึ่งของ Llama 3.1 คือขาดคุณสมบัติแบบมัลติโมดัล นั่นคือตัวไม่สามารถใช้ข้อมูลนำเข้าหลายประเภท เช่น ภาพเป็นพรอมต์และให้คำตอบได้ ความสามารถนี้เป็นหนึ่งในคุณสมบัติหลักของ Llama 3.2 คุณสมบัติเหล่านี้รวมถึง: 

- มัลติโมดัล - สามารถประเมินทั้งพรอมต์ข้อความและภาพ 
- ขนาดรุ่นเล็กถึงกลาง (11B และ 90B) - ให้ตัวเลือกการปรับใช้ที่ยืดหยุ่น, 
- รูปแบบข้อความเท่านั้น (1B และ 3B) - ช่วยให้โมเดลสามารถติดตั้งบนอุปกรณ์ขอบ / มือถือ และให้ความหน่วงต่ำ 

การรองรับหลายรูปแบบถือเป็นก้าวสำคัญในโลกของโมเดลโอเพนซอร์ส ตัวอย่างโค้ดด้านล่างใช้ทั้งรูปภาพและพรอมป์ต์ข้อความเพื่อวิเคราะห์รูปภาพ เนื่องจาก Llama 3.2 90B Vision Instruct ถูกยกเลิกใช้งานแล้ว ตัวอย่างนี้จึงใช้ `Llama-4-Scout-17B-16E-Instruct` ซึ่งเป็นทางเลือกที่รองรับหลายรูปแบบโดยกำเนิดและยังพร้อมใช้งานในปัจจุบัน 


### การรองรับหลายรูปแบบ (แนวคิด Llama 3.2; ตัวอย่างใช้ `Llama-4-Scout-17B-16E-Instruct`)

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

## การเรียนรู้ยังไม่จบที่นี่ ต่อเนื่องไปยังเส้นทางต่อไป

หลังจากจบบทเรียนนี้แล้ว ตรวจสอบ [ชุดเรียนรู้ Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ของเราเพื่อเพิ่มพูนความรู้ Generative AI ของคุณ!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->