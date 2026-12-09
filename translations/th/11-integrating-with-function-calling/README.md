# การผสานรวมกับการเรียกใช้ฟังก์ชัน

[![การผสานรวมกับการเรียกใช้ฟังก์ชัน](../../../translated_images/th/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

ในบทเรียนก่อนหน้านี้ คุณได้เรียนรู้มาพอสมควรแล้ว แต่เรายังปรับปรุงให้ดีขึ้นได้อีก สิ่งที่เราสามารถแก้ไขได้ เช่น วิธีทำให้รูปแบบการตอบกลับสม่ำเสมอขึ้น เพื่อให้จัดการคำตอบที่ได้รับภายหลังได้ง่ายขึ้น นอกจากนี้ เรายังอาจต้องการเพิ่มข้อมูลจากแหล่งอื่นเพื่อทำให้แอปพลิเคชันของเรามีข้อมูลครบถ้วนยิ่งขึ้น

บทนี้จะกล่าวถึงปัญหาที่กล่าวมาข้างต้น

## บทนำ

บทเรียนนี้จะครอบคลุมเรื่องต่อไปนี้:

- อธิบายว่าการเรียกใช้ฟังก์ชันคืออะไรและใช้ในกรณีใดบ้าง
- สร้างการเรียกใช้ฟังก์ชันโดยใช้ Azure OpenAI
- วิธีผสานรวมการเรียกใช้ฟังก์ชันเข้ากับแอปพลิเคชัน

## เป้าหมายการเรียนรู้

เมื่อจบบทเรียนนี้ คุณจะสามารถ:

- อธิบายวัตถุประสงค์ของการใช้การเรียกใช้ฟังก์ชัน
- ตั้งค่าการเรียกใช้ฟังก์ชันโดยใช้ Azure OpenAI Service
- ออกแบบการเรียกใช้ฟังก์ชันที่มีประสิทธิภาพให้เหมาะกับกรณีใช้งานของแอปพลิเคชัน

## สถานการณ์: ปรับปรุงแชตบอตของเราด้วยฟังก์ชัน

ในบทเรียนนี้ เราต้องการสร้างฟีเจอร์สำหรับสตาร์ตอัปด้านการศึกษาของเรา ซึ่งให้ผู้ใช้ใช้แชตบอตเพื่อค้นหาหลักสูตรด้านเทคนิค เราจะแนะนำหลักสูตรที่เหมาะกับระดับทักษะ บทบาทงานปัจจุบัน และเทคโนโลยีที่สนใจของผู้ใช้

ในการทำสถานการณ์นี้ให้สำเร็จ เราจะใช้สิ่งต่อไปนี้ร่วมกัน:

- `Azure OpenAI` เพื่อสร้างประสบการณ์แชตให้ผู้ใช้
- `Microsoft Learn Catalog API` เพื่อช่วยผู้ใช้ค้นหาหลักสูตรตามคำขอของผู้ใช้
- `Function Calling` เพื่อนำคำถามของผู้ใช้ไปส่งให้ฟังก์ชันเพื่อเรียกใช้ API

เริ่มต้นด้วยการมาดูเหตุผลที่เราต้องการใช้การเรียกใช้ฟังก์ชันกันก่อน:

## เหตุผลที่ใช้การเรียกใช้ฟังก์ชัน

ก่อนมีการเรียกใช้ฟังก์ชัน คำตอบจาก LLM ไม่มีโครงสร้างและไม่สม่ำเสมอ นักพัฒนาจำเป็นต้องเขียนโค้ดตรวจสอบความถูกต้องที่ซับซ้อน เพื่อให้แน่ใจว่าสามารถจัดการคำตอบได้ทุกรูปแบบ ผู้ใช้ไม่สามารถถามคำถามอย่าง "ตอนนี้อากาศที่สตอกโฮล์มเป็นอย่างไร?" ได้ เนื่องจากโมเดลมีข้อมูลจำกัดอยู่เพียงช่วงเวลาที่ใช้ฝึกโมเดล

การเรียกใช้ฟังก์ชันเป็นฟีเจอร์ของ Azure OpenAI Service ที่ช่วยแก้ข้อจำกัดต่อไปนี้:

- **รูปแบบคำตอบที่สม่ำเสมอ**. หากเราควบคุมรูปแบบคำตอบได้ดีขึ้น ก็จะผสานรวมคำตอบเข้ากับระบบอื่นในขั้นตอนถัดไปได้ง่ายขึ้น
- **ข้อมูลภายนอก**. ความสามารถในการใช้ข้อมูลจากแหล่งอื่นของแอปพลิเคชันในบริบทการแชต

## อธิบายปัญหาผ่านสถานการณ์ตัวอย่าง

> เราแนะนำให้ใช้ [โน้ตบุ๊กที่แนบมา](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) หากต้องการเรียกใช้สถานการณ์ด้านล่าง คุณสามารถอ่านตามไปพร้อมกันได้เช่นกัน ขณะที่เราพยายามอธิบายปัญหาที่ฟังก์ชันสามารถช่วยแก้ไขได้

มาดูตัวอย่างที่แสดงปัญหาเรื่องรูปแบบคำตอบกัน:

สมมติว่าเราต้องการสร้างฐานข้อมูลนักเรียนเพื่อให้เราแนะนำหลักสูตรที่เหมาะสมแก่พวกเขา ด้านล่างนี้คือคำอธิบายของนักเรียนสองคนที่มีข้อมูลคล้ายกันมาก

1. สร้างการเชื่อมต่อกับทรัพยากร Azure OpenAI ของเรา:

   ```python
   import os
   import json
   from openai import OpenAI
   from dotenv import load_dotenv
   load_dotenv()

   # The Responses API is served from the Azure OpenAI (Microsoft Foundry) v1
   # endpoint, so we point the OpenAI client at <your-endpoint>/openai/v1/.
   endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
   client = OpenAI(
   api_key=os.environ['AZURE_OPENAI_API_KEY'],
   base_url=f"{endpoint.rstrip('/')}/openai/v1/",
   )

   deployment=os.environ['AZURE_OPENAI_DEPLOYMENT']
   ```

   ด้านล่างนี้เป็นโค้ด Python สำหรับกำหนดค่าการเชื่อมต่อกับ Azure OpenAI เนื่องจากเราใช้ v1 endpoint เราจึงต้องตั้งค่าเพียง `api_key` และ `base_url` (ไม่ `api_version` จำเป็น).

1. สร้างคำอธิบายนักเรียนสองรายการโดยใช้ตัวแปร `student_1_description` และ `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   เราต้องการส่งคำอธิบายนักเรียนข้างต้นไปให้ LLM แยกวิเคราะห์ข้อมูล ข้อมูลนี้สามารถนำไปใช้ในแอปพลิเคชันของเราในภายหลัง และส่งไปยัง API หรือจัดเก็บไว้ในฐานข้อมูลได้

1. มาสร้างพรอมป์ต์ที่เหมือนกันสองรายการ โดยระบุให้ LLM ทราบว่าเราสนใจข้อมูลใดบ้าง:

   ```python
   prompt1 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_1_description}
   '''

   prompt2 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_2_description}
   '''
   ```

   พรอมป์ต์ข้างต้นสั่งให้ LLM ดึงข้อมูลและส่งคำตอบกลับมาในรูปแบบ JSON

1. หลังจากตั้งค่าพรอมป์ต์และการเชื่อมต่อกับ Azure OpenAI แล้ว เราจะส่งพรอมป์ต์ไปยัง LLM โดยใช้ `client.responses.create`เราจัดเก็บพรอมป์ต์ไว้ในตัวแปร `input` และกำหนดบทบาทให้เป็น `user`วิธีนี้เป็นการจำลองข้อความจากผู้ใช้ที่ส่งถึงแชตบอต

   ```python
   # response from prompt one
   openai_response1 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt1}],
   store=False,
   )
   openai_response1.output_text

   # response from prompt two
   openai_response2 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt2}],
   store=False,
   )
   openai_response2.output_text
   ```

ตอนนี้เราสามารถส่งคำขอทั้งสองรายการไปยัง LLM และตรวจสอบคำตอบที่ได้รับ โดยค้นหาคำตอบได้ดังนี้ `openai_response1.output_text`.

1. สุดท้าย เราสามารถแปลงคำตอบเป็นรูปแบบ JSON ได้โดยเรียกใช้ `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   คำตอบ 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   คำตอบ 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   แม้ว่าพรอมป์ต์จะเหมือนกันและคำอธิบายจะคล้ายกัน เราจะเห็นว่าค่าของคุณสมบัติ `Grades` มีรูปแบบแตกต่างกัน เพราะบางครั้งเราอาจได้รูปแบบ `3.7` หรือ `3.7 GPA` ตัวอย่างเช่น

   ผลลัพธ์นี้เกิดขึ้นเพราะ LLM รับข้อมูลที่ไม่มีโครงสร้างในรูปแบบพรอมป์ต์ที่เขียนไว้ และส่งกลับมาเป็นข้อมูลที่ไม่มีโครงสร้างเช่นกัน เราจำเป็นต้องมีรูปแบบที่มีโครงสร้าง เพื่อให้รู้ว่าควรคาดหวังอะไรเมื่อจัดเก็บหรือใช้ข้อมูลนี้

แล้วเราจะแก้ปัญหาเรื่องรูปแบบได้อย่างไร? การใช้การเรียกใช้ฟังก์ชันช่วยให้มั่นใจได้ว่าเราจะได้รับข้อมูลที่มีโครงสร้างกลับมา เมื่อใช้การเรียกใช้ฟังก์ชัน LLM จะไม่ได้เรียกหรือเรียกใช้ฟังก์ชันใดจริง ๆ แต่เราจะสร้างโครงสร้างให้ LLM ใช้เป็นแนวทางในการตอบกลับ จากนั้นเราจะใช้คำตอบที่มีโครงสร้างเหล่านั้นเพื่อพิจารณาว่าควรเรียกใช้ฟังก์ชันใดในแอปพลิเคชันของเรา

![โฟลว์ของฟังก์ชัน](../../../translated_images/th/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

จากนั้นเราสามารถนำสิ่งที่ฟังก์ชันส่งกลับไปส่งให้ LLM ได้ แล้ว LLM จะตอบกลับด้วยภาษาธรรมชาติเพื่อตอบคำถามของผู้ใช้

## กรณีการใช้งานการเรียกใช้ฟังก์ชัน

มีกรณีการใช้งานหลากหลายที่การเรียกใช้ฟังก์ชันสามารถช่วยปรับปรุงแอปของคุณได้ เช่น:

- **เรียกใช้เครื่องมือภายนอก**. แชตบอตตอบคำถามของผู้ใช้ได้ดี การใช้การเรียกใช้ฟังก์ชันช่วยให้แชตบอตนำข้อความจากผู้ใช้ไปดำเนินงานบางอย่างได้ ตัวอย่างเช่น นักเรียนอาจขอให้แชตบอตว่า "ส่งอีเมลถึงผู้สอนของฉัน โดยบอกว่าฉันต้องการความช่วยเหลือเพิ่มเติมในวิชานี้" ซึ่งสามารถเรียกใช้ฟังก์ชันเพื่อ `send_email(to: string, body: string)`

- **สร้างคำขอ API หรือฐานข้อมูล**. ผู้ใช้สามารถค้นหาข้อมูลด้วยภาษาธรรมชาติ ซึ่งจะแปลงเป็นคำขอหรือคำสั่ง API ที่จัดรูปแบบแล้ว ตัวอย่างเช่น ครูอาจถามว่า "นักเรียนคนใดทำงานที่มอบหมายครั้งล่าสุดเสร็จแล้วบ้าง" ซึ่งอาจเรียกใช้ฟังก์ชันชื่อ `get_completed(student_name: string, assignment: int, current_status: string)`

- **สร้างข้อมูลที่มีโครงสร้าง**. ผู้ใช้สามารถนำข้อความหรือ CSV มาให้ LLM ดึงข้อมูลสำคัญออกมาได้ ตัวอย่างเช่น นักเรียนสามารถแปลงบทความ Wikipedia เกี่ยวกับข้อตกลงสันติภาพให้เป็นบัตรคำศัพท์ AI ได้ โดยใช้ฟังก์ชันชื่อ `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## สร้างการเรียกใช้ฟังก์ชันครั้งแรก

กระบวนการสร้างการเรียกใช้ฟังก์ชันประกอบด้วย 3 ขั้นตอนหลัก:

1. **เรียก** Responses API พร้อมรายการฟังก์ชันของคุณ (tools) และข้อความจากผู้ใช้
2. **อ่าน** คำตอบของโมเดลเพื่อดำเนินการ เช่น เรียกใช้ฟังก์ชันหรือเรียก API
3. **ส่ง** คำขออีกครั้งไปยัง Responses API พร้อมคำตอบจากฟังก์ชันของคุณ เพื่อนำข้อมูลนั้นมาใช้สร้างคำตอบให้ผู้ใช้

![โฟลว์ของ LLM](../../../translated_images/th/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### ขั้นตอนที่ 1 - สร้างข้อความ

ขั้นตอนแรกคือสร้างข้อความจากผู้ใช้ คุณสามารถกำหนดข้อความนี้แบบไดนามิกโดยนำค่าจากช่องป้อนข้อความมาใช้ หรือกำหนดค่าไว้ที่นี่ก็ได้ หากนี่เป็นครั้งแรกที่คุณใช้ Responses API เราต้องกำหนด `role` และ `content` ของข้อความ

ส่วน `role` สามารถเป็นได้ทั้ง `system` (การกำหนดกฎ), `assistant` (ให้โมเดล) หรือ `user` (ผู้ใช้ปลายทาง). สำหรับการเรียกใช้ฟังก์ชัน เราจะกำหนดเป็น `user` และตัวอย่างคำถาม

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

การกำหนดบทบาทที่แตกต่างกันช่วยให้ LLM เข้าใจได้ชัดเจนว่าข้อความนั้นมาจากระบบหรือผู้ใช้ ซึ่งช่วยสร้างประวัติการสนทนาที่ LLM สามารถใช้ต่อยอดได้

### ขั้นตอนที่ 2 - สร้างฟังก์ชัน

ต่อไป เราจะกำหนดฟังก์ชันและพารามิเตอร์ของฟังก์ชันนั้น ในที่นี้เราจะใช้ฟังก์ชันเดียวชื่อ `search_courses` แต่คุณสามารถสร้างฟังก์ชันได้หลายรายการ

> **สำคัญ** : ฟังก์ชันจะรวมอยู่ในข้อความระบบที่ส่งให้ LLM และจะนับรวมในจำนวนโทเค็นที่พร้อมใช้งาน

ด้านล่างนี้ เราสร้างฟังก์ชันเป็นอาร์เรย์ของรายการ แต่ละรายการคือเครื่องมือในรูปแบบ flat Responses API ซึ่งมีคุณสมบัติ `type`, `name`, `description` และ `parameters`:

```python
functions = [
   {
      "type":"function",
      "name":"search_courses",
      "description":"Retrieves courses from the search index based on the parameters provided",
      "parameters":{
         "type":"object",
         "properties":{
            "role":{
               "type":"string",
               "description":"The role of the learner (i.e. developer, data scientist, student, etc.)"
            },
            "product":{
               "type":"string",
               "description":"The product that the lesson is covering (i.e. Azure, Power BI, etc.)"
            },
            "level":{
               "type":"string",
               "description":"The level of experience the learner has prior to taking the course (i.e. beginner, intermediate, advanced)"
            }
         },
         "required":[
            "role"
         ]
      }
   }
]
```

มาดูรายละเอียดของแต่ละรายการฟังก์ชันกัน:

- `name` - ชื่อของฟังก์ชันที่เราต้องการให้เรียกใช้
- `description` - คำอธิบายวิธีทำงานของฟังก์ชัน ในที่นี้ควรระบุให้เฉพาะเจาะจงและชัดเจน
- `parameters` - รายการค่าและรูปแบบที่ต้องการให้โมเดลสร้างในคำตอบ อาร์เรย์ parameters ประกอบด้วยรายการที่มีคุณสมบัติดังต่อไปนี้:
  1.  `type` - ชนิดข้อมูลที่จะจัดเก็บในคุณสมบัติ
  1.  `properties` - รายการค่าเฉพาะที่โมเดลจะใช้ในคำตอบ
      1. `name` - คีย์คือชื่อคุณสมบัติที่โมเดลจะใช้ในคำตอบที่จัดรูปแบบแล้ว เช่น `product`.
      1. `type` - ชนิดข้อมูลของคุณสมบัตินี้ เช่น `string`.
      1. `description` - คำอธิบายของคุณสมบัติเฉพาะนี้

นอกจากนี้ยังมีคุณสมบัติเสริม `required` - คุณสมบัติ required สำหรับการเรียกใช้ฟังก์ชันให้เสร็จสมบูรณ์

### ขั้นตอนที่ 3 - เรียกใช้ฟังก์ชัน

หลังจากกำหนดฟังก์ชันแล้ว เราต้องรวมฟังก์ชันนั้นไว้ในการเรียกใช้ Responses API โดยเพิ่ม `tools` ลงในคำขอ ในกรณีนี้ `tools=functions`.

ยังมีตัวเลือกให้ตั้งค่า `tool_choice` เป็น `auto`. ซึ่งหมายความว่าเราจะให้ LLM ตัดสินใจว่าจะเรียกใช้ฟังก์ชันใดตามข้อความของผู้ใช้ แทนที่จะกำหนดเอง

ด้านล่างนี้คือตัวอย่างโค้ดที่เราเรียกใช้ `client.responses.create`โปรดสังเกตว่าเราตั้งค่า `tools=functions` และ `tool_choice="auto"` จึงให้ LLM เลือกได้ว่าจะเรียกใช้ฟังก์ชันที่เราจัดเตรียมไว้เมื่อใด:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

ตอนนี้คำตอบที่ส่งกลับมาจะมีรายการ `function_call` อยู่ใน `response.output` ดังตัวอย่างต่อไปนี้:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

ตรงนี้เราจะเห็นว่าฟังก์ชัน `search_courses` ถูกเรียกใช้พร้อมอาร์กิวเมนต์ใดบ้าง ซึ่งแสดงอยู่ในคุณสมบัติ `arguments` ของคำตอบ JSON

LLM สามารถหาข้อมูลที่ตรงกับอาร์กิวเมนต์ของฟังก์ชันได้ โดยดึงข้อมูลจากค่าที่ส่งให้พารามิเตอร์ `input` ในการเรียก Responses API ด้านล่างนี้เป็นการทบทวนค่า `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

ดังที่เห็น `student`, `Azure` และ `beginner` ถูกดึงมาจาก `messages` และตั้งเป็นอินพุตให้ฟังก์ชัน การใช้ฟังก์ชันในลักษณะนี้เป็นวิธีที่ดีในการดึงข้อมูลจากพรอมป์ต์ อีกทั้งยังช่วยจัดโครงสร้างให้ LLM และสร้างฟังก์ชันการทำงานที่นำกลับมาใช้ซ้ำได้

ต่อไป เราจะมาดูวิธีนำสิ่งนี้ไปใช้ในแอปของเรา

## ผสานรวมการเรียกใช้ฟังก์ชันเข้ากับแอปพลิเคชัน

หลังจากทดสอบคำตอบที่จัดรูปแบบจาก LLM แล้ว ตอนนี้เราสามารถผสานรวมสิ่งนี้เข้ากับแอปพลิเคชันได้

### จัดการโฟลว์

ในการผสานรวมสิ่งนี้เข้ากับแอปพลิเคชันของเรา ให้ทำตามขั้นตอนต่อไปนี้:

1. ขั้นแรก เรียกใช้บริการ OpenAI และดึงรายการเรียกใช้ฟังก์ชันจากคำตอบ `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. ต่อไป เราจะกำหนดฟังก์ชันที่จะเรียกใช้ Microsoft Learn API เพื่อรับรายการหลักสูตร:

   ```python
   import requests

   def search_courses(role, product, level):
     url = "https://learn.microsoft.com/api/catalog/"
     params = {
        "role": role,
        "product": product,
        "level": level
     }
     response = requests.get(url, params=params)
     modules = response.json()["modules"]
     results = []
     for module in modules[:5]:
        title = module["title"]
        url = module["url"]
        results.append({"title": title, "url": url})
     return str(results)
   ```

   สังเกตว่าตอนนี้เราสร้างฟังก์ชัน Python จริงที่จับคู่กับชื่อฟังก์ชันซึ่งระบุไว้ในตัวแปร `functions` นอกจากนี้ เรายังเรียกใช้ API ภายนอกจริงเพื่อดึงข้อมูลที่ต้องการ ในกรณีนี้ เราเรียกใช้ Microsoft Learn API เพื่อค้นหาโมดูลการฝึกอบรม

ตกลง เราสร้าง `functions` ตัวแปรและฟังก์ชัน Python ที่เกี่ยวข้องแล้ว แล้วเราจะบอก LLM ให้จับคู่ทั้งสองสิ่งนี้เข้าด้วยกันอย่างไร เพื่อให้เรียกใช้ฟังก์ชัน Python ของเราได้?

1. หากต้องการตรวจสอบว่าเราจำเป็นต้องเรียกใช้ฟังก์ชัน Python หรือไม่ เราต้องดูคำตอบจาก LLM ว่ามีรายการ `function_call` รวมอยู่ด้วยหรือไม่ แล้วเรียกใช้ฟังก์ชันที่ระบุไว้ ต่อไปนี้คือตัวอย่างวิธีตรวจสอบดังกล่าว:

   ```python
   # Check if the model wants to call a function
   if tool_calls:
    for tool_call in tool_calls:
     print("Recommended Function call:")
     print(tool_call.name)
     print()

     # Call the function.
     function_name = tool_call.name

     available_functions = {
             "search_courses": search_courses,
     }
     function_to_call = available_functions[function_name]

     function_args = json.loads(tool_call.arguments)
     function_response = function_to_call(**function_args)

     print("Output of function call:")
     print(function_response)
     print(type(function_response))

     # Add the function call and its result back to the conversation.
     # The model's function_call item must be appended before its output.
     messages.append(tool_call)  # the assistant's function_call item
     messages.append( # the function result
         {
             "type": "function_call_output",
             "call_id": tool_call.call_id,
             "output": function_response,
         }
     )
   ```

   โค้ดสามบรรทัดนี้ช่วยให้เราดึงชื่อฟังก์ชันและอาร์กิวเมนต์ แล้วเรียกใช้ฟังก์ชันได้:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   ด้านล่างนี้คือผลลัพธ์จากการเรียกใช้โค้ดของเรา:

   **ผลลัพธ์**

   ```Recommended Function call:
   {
     "name": "search_courses",
     "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
   }

   Output of function call:
   [{'title': 'Describe concepts of cryptography', 'url': 'https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Introduction to audio classification with TensorFlow', 'url': 'https://learn.microsoft.com/en-
   us/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi'}, {'title': 'Design a Performant Data Model in Azure SQL
   Database with Azure Data Studio', 'url': 'https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Getting started with the Microsoft Cloud Adoption Framework for Azure', 'url':
   'https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi'}, {'title': 'Set up the
   Rust development environment', 'url': 'https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi'}]
   <class 'str'>
   ```

1. ต่อไป เราจะส่งข้อความที่อัปเดตแล้ว `messages` ไปยัง LLM เพื่อรับคำตอบเป็นภาษาธรรมชาติ แทนคำตอบที่จัดรูปแบบเป็น JSON จาก API

   ```python
   print("Messages in next request:")
   print(messages)
   print()

   second_response = client.responses.create(
      input=messages,
      model=deployment,
      tool_choice="auto",
      tools=functions,
      store=False,
         )  # get a new response from the model where it can see the function response


   print(second_response.output_text)
   ```

   **ผลลัพธ์**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## งานที่มอบหมาย

หากต้องการเรียนรู้เรื่องการเรียกใช้ฟังก์ชันของ Azure OpenAI ต่อไป คุณสามารถสร้างสิ่งต่อไปนี้ได้:

- เพิ่มพารามิเตอร์ของฟังก์ชันเพื่อช่วยให้ผู้เรียนค้นหาหลักสูตรเพิ่มเติมได้
- สร้างการเรียกใช้ฟังก์ชันอีกหนึ่งรายการที่รับข้อมูลเพิ่มเติมจากผู้เรียน เช่น ภาษาหลักของผู้เรียน
- สร้างการจัดการข้อผิดพลาดเมื่อการเรียกใช้ฟังก์ชันและ/หรือการเรียกใช้ API ไม่ส่งคืนหลักสูตรที่เหมาะสม

คำใบ้: ดูหน้า[เอกสารอ้างอิง Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) เพื่อดูว่าข้อมูลนี้มีอยู่ที่ใดและใช้งานได้อย่างไร

## ยอดเยี่ยม! เดินทางต่อไป

หลังจากเรียนบทเรียนนี้จบแล้ว ลองดู[คอลเลกชันการเรียนรู้ Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ของเรา เพื่อเพิ่มพูนความรู้ด้าน Generative AI ของคุณต่อไป!

ไปที่บทเรียนที่ 12 ซึ่งเราจะมาดูวิธี[ออกแบบ UX สำหรับแอปพลิเคชัน AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->