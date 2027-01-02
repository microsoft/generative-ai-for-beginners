# การพัฒนาด้วยโมเดลตระกูล Meta 

## บทนำ 

บทเรียนนี้จะครอบคลุมเรื่องต่อไปนี้: 

- สำรวจโมเดลหลักสองรุ่นของตระกูล Meta ได้แก่ Llama 3.1 และ Llama 3.2 รวมถึงทางเลือกที่มีให้ใช้งานในปัจจุบันซึ่งใช้ในตัวอย่างโค้ด (Llama 3.3 และ Llama 4) 
- ทำความเข้าใจกรณีการใช้งานและสถานการณ์ที่เหมาะกับโมเดลแต่ละรุ่น 
- ตัวอย่างโค้ดที่แสดงคุณสมบัติเฉพาะของโมเดลแต่ละรุ่น 


## โมเดลตระกูล Meta 

ในบทเรียนนี้ เราจะสำรวจโมเดล 2 รุ่นจากตระกูล Meta หรือ “ฝูง Llama” ได้แก่ Llama 3.1 และ Llama 3.2 ตัวอย่างโค้ดเดิมใช้บริการ Llama 3.3 และ Llama 4 ที่โฮสต์ไว้ แต่ยังคงถูกระงับไว้ตลอดช่วงการเรียนรู้หกเดือนที่อธิบายไว้ด้านล่าง

โมเดลเหล่านี้มีหลายรูปแบบและพร้อมใช้งานใน [แค็ตตาล็อกโมเดล Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **หมายเหตุ:** GitHub Models ยุติการให้บริการเมื่อสิ้นเดือนกรกฎาคม 2026 ดูรายละเอียดเพิ่มเติมเกี่ยวกับการใช้ [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) เพื่อสร้างต้นแบบด้วยโมเดล AI

> **ข้อจำกัดด้านวงจรชีวิต (ตรวจสอบเมื่อวันที่ 11 ธันวาคม 2026):** บริการที่โฮสต์ `Llama-3.3-70B-Instruct` และ `Llama-4-Scout-17B-16E-Instruct` ที่ใช้ด้านล่างจะยุติการให้บริการในวันที่ **3 กุมภาพันธ์ 2027**, ซึ่งเป็นเวลา **ก่อนกำหนดวันที่ 11 มิถุนายน 2027** ตัวเลือกการสร้างยังคงเดิม เนื่องจากยังไม่มีการยืนยันว่ามีโมเดลทดแทนจาก Meta ที่เข้ากันได้และมีระยะเวลารองรับตามที่กำหนด ดู [การทบทวนวงจรชีวิตของผู้ให้บริการ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)ประเด็นนี้ไม่ได้หมายความว่าน้ำหนัก Llama ที่ดาวน์โหลดได้จะยุติการใช้งาน หรือว่าผู้เผยแพร่รายอื่นจะเป็นตัวเลือกทดแทนที่เทียบเท่าสำหรับบทเรียน Meta นี้

หากต้องการปลดล็อกห้องปฏิบัติการที่โฮสต์ไว้ ผู้ดูแลต้องเลือกช่องทางโฮสต์จากผู้เผยแพร่รายเดิมที่มีการระบุวงจรชีวิตไว้อย่างชัดเจน ได้แก่ การติดตั้งใช้งานบนการประมวลผลที่มีการจัดการซึ่งได้รับอนุมัติ หรือรันไทม์ภายในเครื่องที่มีการรองรับแยกต่างหาก ก่อนแก้ไขโค้ด ให้ตรวจสอบสิทธิ์การใช้งาน Llama ความต้องการด้านตัวเร่งประมวลผลหรือฮาร์ดแวร์ภายในเครื่อง ค่าใช้จ่าย ตลอดจนพฤติกรรมการเรียกใช้เครื่องมือและการรับภาพที่ใช้ด้านล่าง ยังไม่มีการระบุตัวเลือกทดแทนสำหรับบริการที่โฮสต์เหล่านี้ในกำหนดการที่ตรวจสอบแล้ว อย่าสลับไปใช้ผู้เผยแพร่รายอื่นหรือสันนิษฐานว่าการดาวน์โหลดน้ำหนักโมเดลเป็นหลักฐานว่าห้องปฏิบัติการที่โฮสต์ไว้ยังใช้งานได้

ไม่พบรายการ/Llama ของ Meta ในแค็ตตาล็อก Foundry Local ที่ตรวจสอบสำหรับการทบทวนนี้ ไม่มีตัวเลือกทดแทนบน Foundry Local หรือห้องปฏิบัติการเครื่องมือและภาพที่ทำงานได้ในเครื่อง
ทบทวนแล้ว ทั้งนี้ไม่ได้อ้างว่ามี/ห้องปฏิบัติการด้านเครื่องมือและภาพที่ใช้งานได้ในเครื่อง
ดู [ตารางความเข้ากันได้ในเครื่อง](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

รูปแบบของโมเดล (ตามที่กล่าวถึงไว้เดิมในบทเรียนนี้): 
- Llama 3.1 - 70B Instruct (ยุติการให้บริการแล้ว) 
- Llama 3.1 - 405B Instruct (ยุติการให้บริการแล้ว) 
- Llama 3.2 - 11B Vision Instruct (ยุติการให้บริการแล้ว) 
- Llama 3.2 - 90B Vision Instruct (ยุติการให้บริการแล้ว) 

ทางเลือกที่มีให้ใช้งานในปัจจุบันซึ่งใช้ในตัวอย่างโค้ด: 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*หมายเหตุ: รูปแบบ Llama 3 ที่กล่าวถึงข้างต้นยังคงแสดงไว้เพื่อให้เห็นบริบททางประวัติศาสตร์ และไม่มีให้ใช้งานใน Microsoft Foundry Models อีกต่อไป.*

## Llama 3.1 

ด้วยพารามิเตอร์ 405 พันล้านตัว Llama 3.1 จัดอยู่ในกลุ่ม LLM แบบโอเพนซอร์ส 

โมเดลนี้เป็นการยกระดับจาก Llama 3 รุ่นก่อนหน้า โดยมีคุณสมบัติดังนี้: 

- หน้าต่างบริบทขนาดใหญ่ขึ้น - 128k โทเค็น เทียบกับ 8k โทเค็น 
- จำนวนโทเค็นเอาต์พุตสูงสุดมากขึ้น - 4096 เทียบกับ 2048 
- รองรับหลายภาษาได้ดียิ่งขึ้น เนื่องจากเพิ่มจำนวนโทเค็นที่ใช้ในการฝึก 

คุณสมบัติเหล่านี้ช่วยให้ Llama 3.1 รองรับกรณีการใช้งานที่ซับซ้อนยิ่งขึ้นในการสร้างแอปพลิเคชัน GenAI ซึ่งรวมถึง: 
- การเรียกใช้ฟังก์ชันในตัว - ความสามารถในการเรียกใช้เครื่องมือและฟังก์ชันภายนอกเวิร์กโฟลว์ของ LLM
- ประสิทธิภาพ RAG ที่ดียิ่งขึ้น - ด้วยหน้าต่างบริบทที่ใหญ่ขึ้น 
- การสร้างข้อมูลสังเคราะห์ - ความสามารถในการสร้างข้อมูลที่มีประสิทธิภาพสำหรับงานต่าง ๆ เช่น การปรับแต่งอย่างละเอียด 

### การเรียกใช้ฟังก์ชันในตัว 

Llama 3.1 ได้รับการปรับแต่งเพิ่มเติมให้เรียกใช้ฟังก์ชันหรือเครื่องมือได้อย่างมีประสิทธิภาพยิ่งขึ้น นอกจากนี้ยังมีเครื่องมือในตัวสองรายการ ซึ่งโมเดลสามารถพิจารณาจากพรอมป์ต์ของผู้ใช้ได้ว่าจำเป็นต้องใช้เครื่องมือใด เครื่องมือเหล่านี้ได้แก่: 

- **Brave Search** - ใช้ค้นหาข้อมูลล่าสุด เช่น สภาพอากาศ ผ่านการค้นหาบนเว็บได้ 
- **Wolfram Alpha** - ใช้คำนวณโจทย์คณิตศาสตร์ที่ซับซ้อนยิ่งขึ้นได้ จึงไม่จำเป็นต้องเขียนฟังก์ชันขึ้นเอง 

คุณยังสร้างเครื่องมือแบบกำหนดเองที่ LLM เรียกใช้ได้อีกด้วย 

ในตัวอย่างโค้ดด้านล่าง: 

- เรากำหนดเครื่องมือที่พร้อมใช้งาน (brave_search, wolfram_alpha) ไว้ใน system prompt 
- ส่งพรอมป์ต์จากผู้ใช้ที่ถามเกี่ยวกับสภาพอากาศในเมืองหนึ่ง 
- LLM จะตอบกลับด้วยการเรียกใช้เครื่องมือ Brave Search ซึ่งจะมีลักษณะดังนี้ `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*หมายเหตุ: ตัวอย่างนี้เรียกใช้เครื่องมือเท่านั้น หากต้องการรับผลลัพธ์ คุณต้องสร้างบัญชีฟรีในหน้า Brave API และกำหนดฟังก์ชันนั้นเอง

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

แม้จะเป็น LLM แต่ข้อจำกัดอย่างหนึ่งของ Llama 3.1 คือการขาดความสามารถแบบหลายรูปแบบ กล่าวคือ ไม่สามารถใช้ข้อมูลป้อนเข้าประเภทต่าง ๆ เช่น รูปภาพเป็นพรอมป์ต์ แล้วสร้างคำตอบได้ ความสามารถนี้เป็นคุณสมบัติหลักอย่างหนึ่งของ Llama 3.2 นอกจากนี้ยังมีคุณสมบัติดังต่อไปนี้: 

- รองรับหลายรูปแบบ - สามารถประเมินพรอมป์ต์ทั้งที่เป็นข้อความและรูปภาพได้ 
- มีรุ่นตั้งแต่ขนาดเล็กถึงขนาดกลาง (11B และ 90B) - ทำให้มีตัวเลือกการติดตั้งใช้งานที่ยืดหยุ่น 
- รุ่นที่รองรับเฉพาะข้อความ (1B และ 3B) - ทำให้สามารถติดตั้งโมเดลบนอุปกรณ์ปลายทางได้ / รวมถึงอุปกรณ์เคลื่อนที่ และให้เวลาแฝงต่ำ 

การรองรับข้อมูลหลายรูปแบบถือเป็นก้าวสำคัญในวงการโมเดลโอเพนซอร์ส ตัวอย่างโค้ดด้านล่างรับทั้งรูปภาพและพรอมป์ต์ข้อความเพื่อวิเคราะห์รูปภาพ เนื่องจาก Llama 3.2 90B Vision Instruct ยุติการให้บริการแล้ว ตัวอย่างจึงใช้ `Llama-4-Scout-17B-16E-Instruct`ซึ่งเป็นทางเลือกที่รองรับข้อมูลหลายรูปแบบโดยกำเนิดและยังมีให้ใช้งานในปัจจุบัน 


### การรองรับข้อมูลหลายรูปแบบ (แนวคิดของ Llama 3.2; ตัวอย่างใช้ `Llama-4-Scout-17B-16E-Instruct`)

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

## การเรียนรู้ยังไม่สิ้นสุดเพียงเท่านี้ มาเรียนรู้ต่อกัน

หลังจากเรียนบทนี้จบแล้ว ลองดู [คลังบทเรียน Generative AI ของเรา](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) เพื่อพัฒนาความรู้ด้าน Generative AI ของคุณให้ก้าวหน้ายิ่งขึ้น!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->