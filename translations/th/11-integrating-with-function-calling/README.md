# การผสานการเรียกใช้ฟังก์ชัน

[![การผสานการเรียกใช้ฟังก์ชัน](../../../translated_images/th/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

ในบทเรียนก่อนหน้านี้ คุณได้เรียนรู้มาพอสมควรแล้ว อย่างไรก็ตาม เรายังปรับปรุงเพิ่มเติมได้ สิ่งที่เราสามารถแก้ไขได้ ได้แก่ การทำให้รูปแบบคำตอบมีความสม่ำเสมอมากขึ้น เพื่อให้ทำงานกับคำตอบในขั้นตอนต่อไปได้ง่ายขึ้น นอกจากนี้ เรายังอาจต้องการเพิ่มข้อมูลจากแหล่งอื่นเพื่อเพิ่มประสิทธิภาพให้กับแอปพลิเคชันของเรา

บทนี้จะกล่าวถึงปัญหาที่กล่าวมาข้างต้น

## บทนำ

บทเรียนนี้จะครอบคลุมเรื่องต่อไปนี้:

- อธิบายว่าการเรียกใช้ฟังก์ชันคืออะไร และใช้ในกรณีใดได้บ้าง
- สร้างการเรียกใช้ฟังก์ชันโดยใช้ Azure OpenAI
- ผสานการเรียกใช้ฟังก์ชันเข้ากับแอปพลิเคชัน

## เป้าหมายการเรียนรู้

เมื่อจบบทเรียนนี้ คุณจะสามารถ:

- อธิบายวัตถุประสงค์ของการใช้การเรียกใช้ฟังก์ชัน
- ตั้งค่าการเรียกใช้ฟังก์ชันโดยใช้ Azure OpenAI Service
- ออกแบบการเรียกใช้ฟังก์ชันให้เหมาะกับกรณีการใช้งานของแอปพลิเคชัน

## สถานการณ์: ปรับปรุงแชตบอตของเราด้วยฟังก์ชัน

ในบทเรียนนี้ เราต้องการสร้างฟีเจอร์สำหรับสตาร์ตอัปด้านการศึกษาของเรา ที่ช่วยให้ผู้ใช้ใช้แชตบอตเพื่อค้นหาหลักสูตรด้านเทคนิคได้ เราจะแนะนำหลักสูตรที่เหมาะกับระดับทักษะ บทบาทปัจจุบัน และเทคโนโลยีที่ผู้ใช้สนใจ

เพื่อทำสถานการณ์นี้ให้สำเร็จ เราจะใช้สิ่งต่อไปนี้ร่วมกัน:

- `Azure OpenAI` เพื่อสร้างประสบการณ์การแชตให้ผู้ใช้
- `Microsoft Learn Catalog API` เพื่อช่วยให้ผู้ใช้ค้นหาหลักสูตรตามคำขอของผู้ใช้
- `Function Calling` เพื่อนำคำถามของผู้ใช้ไปส่งให้ฟังก์ชันทำคำขอ API

ก่อนอื่น มาดูกันว่าทำไมเราจึงต้องการใช้การเรียกใช้ฟังก์ชัน:

## เหตุผลที่ใช้การเรียกใช้ฟังก์ชัน

ก่อนที่จะมีการเรียกใช้ฟังก์ชัน คำตอบจาก LLM ไม่มีโครงสร้างและไม่สม่ำเสมอ นักพัฒนาต้องเขียนโค้ดตรวจสอบความถูกต้องที่ซับซ้อน เพื่อให้แน่ใจว่าสามารถรองรับคำตอบแต่ละรูปแบบได้ ผู้ใช้ไม่สามารถถามคำถามอย่างเช่น "สภาพอากาศปัจจุบันในสตอกโฮล์มเป็นอย่างไร" แล้วได้รับคำตอบได้ เนื่องจากโมเดลมีข้อมูลจำกัดอยู่เพียงช่วงเวลาที่ใช้ฝึกโมเดล

Function Calling เป็นฟีเจอร์ของ Azure OpenAI Service ที่ช่วยแก้ข้อจำกัดต่อไปนี้:

- **รูปแบบคำตอบที่สม่ำเสมอ**. หากเราควบคุมรูปแบบคำตอบได้ดีขึ้น ก็จะผสานคำตอบเข้ากับระบบอื่นในขั้นตอนต่อไปได้ง่ายขึ้น
- **ข้อมูลจากภายนอก**. ความสามารถในการใช้ข้อมูลจากแหล่งอื่นของแอปพลิเคชันภายในบริบทการแชต

## อธิบายปัญหาผ่านสถานการณ์ตัวอย่าง

> เราขอแนะนำให้คุณใช้ [สมุดบันทึกที่ให้มา](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) หากต้องการทดลองทำตามสถานการณ์ด้านล่าง คุณจะอ่านต่อไปพร้อมกันก็ได้ เพราะเรากำลังพยายามยกตัวอย่างปัญหาที่ฟังก์ชันสามารถช่วยแก้ไขได้

มาดูตัวอย่างที่แสดงปัญหาเกี่ยวกับรูปแบบคำตอบกัน:

สมมติว่าเราต้องการสร้างฐานข้อมูลข้อมูลนักเรียน เพื่อให้สามารถแนะนำหลักสูตรที่เหมาะสมให้พวกเขาได้ ด้านล่างนี้คือคำอธิบายของนักเรียนสองคนที่มีข้อมูลคล้ายกันมาก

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

   ด้านล่างนี้คือโค้ด Python สำหรับกำหนดค่าการเชื่อมต่อกับ Azure OpenAI เนื่องจากเราใช้ปลายทาง v1 เราจึงต้องกำหนดค่าเพียง `api_key` และ `base_url` (ไม่ `api_version` จำเป็น).

1. สร้างคำอธิบายของนักเรียนสองคนโดยใช้ตัวแปร `student_1_description` และ `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   เราต้องการส่งคำอธิบายของนักเรียนข้างต้นไปให้ LLM แยกวิเคราะห์ข้อมูล ข้อมูลนี้สามารถนำไปใช้ในแอปพลิเคชันของเราในภายหลัง และส่งไปยัง API หรือจัดเก็บไว้ในฐานข้อมูลได้

1. มาสร้างพรอมต์ที่เหมือนกันสองชุด โดยระบุให้ LLM ทราบว่าเราสนใจข้อมูลใดบ้าง:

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

   พรอมต์ข้างต้นสั่งให้ LLM ดึงข้อมูลและส่งคำตอบกลับมาในรูปแบบ JSON

1. หลังจากตั้งค่าพรอมต์และการเชื่อมต่อกับ Azure OpenAI แล้ว เราจะส่งพรอมต์ไปยัง LLM โดยใช้ `client.responses.create`เราเก็บพรอมต์ไว้ในตัวแปร `input` และกำหนดบทบาทให้กับ `user`เพื่อจำลองข้อความที่ผู้ใช้ส่งถึงแชตบอต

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

ตอนนี้เราสามารถส่งคำขอทั้งสองรายการไปยัง LLM และตรวจสอบคำตอบที่ได้รับได้โดยค้นหาดังนี้ `openai_response1.output_text`.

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

   แม้พรอมต์จะเหมือนกันและคำอธิบายจะคล้ายกัน แต่เราพบว่าค่าของพร็อพเพอร์ตี `Grades` มีรูปแบบแตกต่างกัน เพราะบางครั้งเราอาจได้รับรูปแบบ `3.7` หรือ `3.7 GPA` เป็นต้น

   ผลลัพธ์นี้เกิดจาก LLM รับข้อมูลที่ไม่มีโครงสร้างในรูปแบบพรอมต์ที่เขียนขึ้น และส่งข้อมูลที่ไม่มีโครงสร้างกลับมาเช่นกัน เราจำเป็นต้องมีรูปแบบที่มีโครงสร้าง เพื่อให้ทราบว่าควรคาดหวังอะไรเมื่อต้องจัดเก็บหรือใช้งานข้อมูลนี้

แล้วเราจะแก้ปัญหาเรื่องรูปแบบได้อย่างไร? การใช้การเรียกใช้ฟังก์ชันช่วยให้มั่นใจได้ว่าเราจะได้รับข้อมูลที่มีโครงสร้างกลับมา เมื่อใช้การเรียกใช้ฟังก์ชัน LLM ไม่ได้เรียกใช้หรือรันฟังก์ชันใดจริง ๆ แต่เราสร้างโครงสร้างให้ LLM ใช้เป็นแนวทางในการตอบ จากนั้นจึงใช้คำตอบที่มีโครงสร้างเหล่านั้นเพื่อระบุว่าจะเรียกใช้ฟังก์ชันใดในแอปพลิเคชันของเรา

![โฟลว์ของฟังก์ชัน](../../../translated_images/th/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

จากนั้นเราสามารถนำสิ่งที่ฟังก์ชันส่งกลับมาไปส่งให้ LLM ได้ แล้ว LLM จะตอบด้วยภาษาธรรมชาติเพื่อตอบคำถามของผู้ใช้

## กรณีการใช้งานการเรียกใช้ฟังก์ชัน

การเรียกใช้ฟังก์ชันช่วยปรับปรุงแอปของคุณได้ในหลายกรณี เช่น:

- **เรียกใช้เครื่องมือภายนอก**. แชตบอตตอบคำถามของผู้ใช้ได้ดี การใช้การเรียกใช้ฟังก์ชันช่วยให้แชตบอตนำข้อความจากผู้ใช้ไปทำงานบางอย่างได้ ตัวอย่างเช่น นักเรียนอาจขอให้แชตบอตว่า "ส่งอีเมลถึงผู้สอนของฉัน โดยบอกว่าฉันต้องการความช่วยเหลือเพิ่มเติมเกี่ยวกับวิชานี้" ซึ่งสามารถเรียกใช้ฟังก์ชันเพื่อ `send_email(to: string, body: string)`

- **สร้างคำค้นหา API หรือฐานข้อมูล**. ผู้ใช้สามารถค้นหาข้อมูลด้วยภาษาธรรมชาติ ซึ่งจะถูกแปลงเป็นคำค้นหาหรือคำขอ API ในรูปแบบที่กำหนด ตัวอย่างเช่น ครูอาจถามว่า "มีนักเรียนคนใดบ้างที่ทำงานที่มอบหมายล่าสุดเสร็จแล้ว" ซึ่งสามารถเรียกใช้ฟังก์ชันชื่อ `get_completed(student_name: string, assignment: int, current_status: string)`

- **สร้างข้อมูลที่มีโครงสร้าง**. ผู้ใช้สามารถป้อนข้อความหรือ CSV แล้วใช้ LLM เพื่อดึงข้อมูลสำคัญจากข้อมูลนั้นได้ ตัวอย่างเช่น นักเรียนสามารถแปลงบทความ Wikipedia เกี่ยวกับข้อตกลงสันติภาพให้เป็นบัตรคำศัพท์ AI ได้ โดยใช้ฟังก์ชันชื่อ `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## สร้างการเรียกใช้ฟังก์ชันครั้งแรก

กระบวนการสร้างการเรียกใช้ฟังก์ชันมี 3 ขั้นตอนหลัก:

1. **เรียกใช้** Responses API พร้อมรายการฟังก์ชันของคุณ (tools) และข้อความจากผู้ใช้
2. **อ่าน** คำตอบของโมเดลเพื่อดำเนินการ เช่น เรียกใช้ฟังก์ชันหรือ API
3. **เรียก** Responses API อีกครั้งพร้อมคำตอบจากฟังก์ชันของคุณ เพื่อนำข้อมูลนั้นมาใช้สร้างคำตอบให้ผู้ใช้

![โฟลว์ของ LLM](../../../translated_images/th/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### ขั้นตอนที่ 1 - สร้างข้อความ

ขั้นตอนแรกคือสร้างข้อความจากผู้ใช้ โดยกำหนดแบบไดนามิกจากค่าที่ป้อนในช่องข้อความ หรือจะกำหนดค่าไว้ที่นี่ก็ได้ หากนี่เป็นครั้งแรกที่คุณใช้งาน Responses API เราจำเป็นต้องกำหนด `role` และ `content` ของข้อความ

ค่า `role` อาจเป็น `system` (กำหนดกฎ), `assistant` (ให้โมเดล) หรือ `user` (ผู้ใช้ปลายทาง)สำหรับการเรียกใช้ฟังก์ชัน เราจะกำหนดค่านี้เป็น `user` และคำถามตัวอย่าง

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

การกำหนดบทบาทที่แตกต่างกันช่วยให้ LLM เข้าใจได้ชัดเจนว่าใครเป็นผู้พูด ไม่ว่าจะเป็นระบบหรือผู้ใช้ ซึ่งช่วยสร้างประวัติการสนทนาที่ LLM สามารถใช้ต่อยอดได้

### ขั้นตอนที่ 2 - สร้างฟังก์ชัน

ต่อไป เราจะกำหนดฟังก์ชันและพารามิเตอร์ของฟังก์ชันนั้น ในที่นี้เราจะใช้ฟังก์ชันเดียวชื่อ `search_courses` แต่คุณสามารถสร้างฟังก์ชันได้หลายรายการ

> **สำคัญ** : ฟังก์ชันจะรวมอยู่ในข้อความระบบที่ส่งให้ LLM และจะใช้โทเค็นจากจำนวนโทเค็นที่มีให้ใช้งาน

ด้านล่างนี้ เราสร้างฟังก์ชันเป็นอาร์เรย์ของรายการ แต่ละรายการคือเครื่องมือในรูปแบบ flat Responses API ซึ่งมีพร็อพเพอร์ตี `type`, `name`, `description` และ `parameters`:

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

มาดูรายละเอียดของแต่ละอินสแตนซ์ของฟังก์ชันกัน:

- `name` - ชื่อของฟังก์ชันที่เราต้องการเรียกใช้
- `description` - คำอธิบายการทำงานของฟังก์ชัน ในส่วนนี้ควรระบุรายละเอียดให้ชัดเจนและเจาะจง
- `parameters` - รายการค่าและรูปแบบที่ต้องการให้โมเดลสร้างในคำตอบ อาร์เรย์พารามิเตอร์ประกอบด้วยรายการที่มีพร็อพเพอร์ตีต่อไปนี้:
  1.  `type` - ชนิดข้อมูลของพร็อพเพอร์ตีที่จะจัดเก็บใน
  1.  `properties` - รายการค่าเฉพาะที่โมเดลจะใช้ในคำตอบ
      1. `name` - คีย์คือชื่อพร็อพเพอร์ตีที่โมเดลจะใช้ในคำตอบที่จัดรูปแบบแล้ว เช่น `product`.
      1. `type` - ชนิดข้อมูลของพร็อพเพอร์ตีนี้ เช่น `string`.
      1. `description` - คำอธิบายของพร็อพเพอร์ตีเฉพาะนี้

นอกจากนี้ยังมีพร็อพเพอร์ตีที่ไม่บังคับ `required` - พร็อพเพอร์ตี required สำหรับให้การเรียกใช้ฟังก์ชันเสร็จสมบูรณ์

### ขั้นตอนที่ 3 - เรียกใช้ฟังก์ชัน

หลังจากกำหนดฟังก์ชันแล้ว เราต้องเพิ่มฟังก์ชันนั้นในการเรียกใช้ Responses API โดยเพิ่ม `tools` ลงในคำขอ ในกรณีนี้ `tools=functions`.

นอกจากนี้ยังสามารถกำหนด `tool_choice` เป็น `auto`ได้ ซึ่งหมายความว่าเราจะให้ LLM ตัดสินใจว่าจะเรียกใช้ฟังก์ชันใดตามข้อความของผู้ใช้ แทนที่จะเป็นผู้กำหนดเอง

ด้านล่างนี้คือตัวอย่างโค้ดที่เราเรียกใช้ `client.responses.create`โปรดสังเกตว่าเรากำหนด `tools=functions` และ `tool_choice="auto"` ซึ่งเป็นการให้ LLM เลือกได้ว่าจะเรียกใช้ฟังก์ชันที่เราระบุไว้เมื่อใด:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

ตอนนี้คำตอบที่ส่งกลับมามีรายการ `function_call` อยู่ใน `response.output` ซึ่งมีลักษณะดังนี้:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

ที่นี่เราจะเห็นได้ว่ามีการเรียกใช้ฟังก์ชัน `search_courses` และเรียกใช้ด้วยอาร์กิวเมนต์ใด ตามที่ระบุไว้ในพร็อพเพอร์ตี `arguments` ในคำตอบ JSON

สรุปคือ LLM สามารถค้นหาข้อมูลให้ตรงกับอาร์กิวเมนต์ของฟังก์ชันได้ โดยดึงข้อมูลจากค่าที่ส่งให้พารามิเตอร์ `input` ในการเรียก Responses API ด้านล่างนี้เป็นการทบทวนค่า `messages` อีกครั้ง:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

ดังที่เห็น `student`, `Azure` และ `beginner` ถูกดึงมาจาก `messages` และกำหนดเป็นอินพุตของฟังก์ชัน การใช้ฟังก์ชันในลักษณะนี้เป็นวิธีที่ดีในการดึงข้อมูลจากพรอมต์ อีกทั้งยังช่วยจัดโครงสร้างให้ LLM และทำให้สามารถนำฟังก์ชันกลับมาใช้ซ้ำได้

ต่อไป เราต้องดูว่าจะนำสิ่งนี้ไปใช้ในแอปของเราได้อย่างไร

## ผสานการเรียกใช้ฟังก์ชันเข้ากับแอปพลิเคชัน

หลังจากทดสอบคำตอบที่จัดรูปแบบจาก LLM แล้ว ตอนนี้เราสามารถผสานคำตอบนี้เข้ากับแอปพลิเคชันได้

### จัดการโฟลว์

หากต้องการผสานสิ่งนี้เข้ากับแอปพลิเคชันของเรา ให้ทำตามขั้นตอนต่อไปนี้:

1. ขั้นแรก เรียกใช้บริการ OpenAI และดึงรายการการเรียกใช้ฟังก์ชันจากคำตอบ `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. ตอนนี้เราจะกำหนดฟังก์ชันที่จะเรียก Microsoft Learn API เพื่อรับรายการหลักสูตร:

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

   โปรดสังเกตว่าตอนนี้เราสร้างฟังก์ชัน Python จริงที่จับคู่กับชื่อฟังก์ชันที่แนะนำไว้ในตัวแปร `functions` นอกจากนี้ เรายังเรียกใช้ API ภายนอกจริงเพื่อดึงข้อมูลที่ต้องการ ในกรณีนี้ เราเรียก Microsoft Learn API เพื่อค้นหาโมดูลการฝึกอบรม

ตกลง ตอนนี้เราได้สร้างตัวแปร `functions` และฟังก์ชัน Python ที่สอดคล้องกันแล้ว เราจะบอก LLM ให้จับคู่สองสิ่งนี้เข้าด้วยกันอย่างไร เพื่อให้มีการเรียกใช้ฟังก์ชัน Python ของเรา?

1. หากต้องการตรวจสอบว่าจำเป็นต้องเรียกใช้ฟังก์ชัน Python หรือไม่ เราต้องดูคำตอบจาก LLM ว่ามีรายการ `function_call` อยู่หรือไม่ และเรียกใช้ฟังก์ชันที่ระบุไว้ วิธีตรวจสอบดังกล่าวมีดังนี้:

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

   โค้ดสามบรรทัดนี้จะดึงชื่อฟังก์ชันและอาร์กิวเมนต์ แล้วเรียกใช้ฟังก์ชัน:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   ด้านล่างนี้คือผลลัพธ์จากการรันโค้ด:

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

1. ตอนนี้เราจะส่งข้อความที่อัปเดตแล้ว `messages` ไปยัง LLM เพื่อรับคำตอบเป็นภาษาธรรมชาติ แทนคำตอบในรูปแบบ JSON ของ API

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

เพื่อเรียนรู้ Azure OpenAI Function Calling ต่อไป คุณสามารถสร้างสิ่งต่อไปนี้ได้:

- เพิ่มพารามิเตอร์ของฟังก์ชันที่อาจช่วยให้ผู้เรียนค้นหาหลักสูตรเพิ่มเติมได้
- สร้างการเรียกใช้ฟังก์ชันอีกครั้ง โดยให้รับข้อมูลเพิ่มเติมจากผู้เรียน เช่น ภาษาแม่ของพวกเขา
- สร้างการจัดการข้อผิดพลาดเมื่อการเรียกใช้ฟังก์ชันและ/หรือการเรียก API ไม่ส่งคืนหลักสูตรที่เหมาะสม

คำแนะนำ: ดู [เอกสารอ้างอิง Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) เพื่อดูว่ามีข้อมูลนี้ให้ใช้งานที่ใดและอย่างไร

## ทำได้ยอดเยี่ยม! เดินหน้าต่อไป

หลังจากเรียนบทเรียนนี้จบแล้ว ลองดู [ชุดการเรียนรู้ Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) เพื่อพัฒนาความรู้เกี่ยวกับ Generative AI ของคุณต่อไป!

ไปที่บทเรียนที่ 12 ซึ่งเราจะมาดูวิธี [ออกแบบ UX สำหรับแอปพลิเคชัน AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->