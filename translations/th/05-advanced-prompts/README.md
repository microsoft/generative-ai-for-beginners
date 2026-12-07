# การสร้างพรอมป์ต์ขั้นสูง

[![การสร้างพรอมป์ต์ขั้นสูง](../../../translated_images/th/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

มาทบทวนสิ่งที่ได้เรียนรู้จากบทก่อนหน้ากัน:

> _วิศวกรรม_พรอมป์ต์คือกระบวนการที่เรา **ชี้นำโมเดลไปสู่คำตอบที่ตรงประเด็นมากขึ้น** ด้วยการให้คำแนะนำหรือบริบทที่มีประโยชน์มากขึ้น

การเขียนพรอมป์ต์มีสองขั้นตอน ได้แก่ การสร้างพรอมป์ต์โดยให้บริบทที่เกี่ยวข้อง และการ_ปรับปรุงประสิทธิภาพ_ ซึ่งเป็นการค่อย ๆ พัฒนาพรอมป์ต์ให้ดีขึ้น

ณ จุดนี้ เรามีความเข้าใจพื้นฐานเกี่ยวกับวิธีเขียนพรอมป์ต์แล้ว แต่เราจำเป็นต้องลงลึกกว่านี้ ในบทนี้ คุณจะเปลี่ยนจากการลองใช้พรอมป์ต์ต่าง ๆ ไปสู่การทำความเข้าใจว่าเหตุใดพรอมป์ต์หนึ่งจึงดีกว่าอีกพรอมป์ต์หนึ่ง คุณจะได้เรียนรู้วิธีสร้างพรอมป์ต์โดยใช้เทคนิคพื้นฐานบางอย่างที่นำไปใช้กับ LLM ใดก็ได้

## บทนำ

ในบทนี้ เราจะครอบคลุมหัวข้อต่อไปนี้:

- เพิ่มพูนความรู้ด้านวิศวกรรมพรอมป์ต์ด้วยการนำเทคนิคต่าง ๆ ไปใช้กับพรอมป์ต์ของคุณ
- กำหนดค่าพรอมป์ต์เพื่อปรับความหลากหลายของผลลัพธ์

## เป้าหมายการเรียนรู้

หลังจากเรียนบทเรียนนี้จบ คุณจะสามารถ:

- ใช้เทคนิควิศวกรรมพรอมป์ต์ที่ช่วยปรับปรุงผลลัพธ์ของพรอมป์ต์
- สร้างพรอมป์ต์ที่ให้ผลลัพธ์หลากหลายหรือคาดเดาได้

## วิศวกรรมพรอมป์ต์

วิศวกรรมพรอมป์ต์คือกระบวนการสร้างพรอมป์ต์ที่จะให้ผลลัพธ์ตามที่ต้องการ การทำวิศวกรรมพรอมป์ต์มีอะไรมากกว่าแค่การเขียนพรอมป์ต์ข้อความ วิศวกรรมพรอมป์ต์ไม่ใช่สาขาวิชาทางวิศวกรรม แต่เป็นชุดเทคนิคที่คุณนำไปใช้เพื่อให้ได้ผลลัพธ์ตามต้องการ

### ตัวอย่างพรอมป์ต์

มาดูพรอมป์ต์พื้นฐานตัวอย่างนี้กัน:

> สร้างคำถามเกี่ยวกับภูมิศาสตร์ 10 ข้อ

ในพรอมป์ต์นี้ คุณกำลังใช้เทคนิคการสร้างพรอมป์ต์หลายอย่างร่วมกัน

มาดูรายละเอียดกัน

- **บริบท** คุณระบุว่าคำถามควรเกี่ยวกับ "ภูมิศาสตร์"
- **การจำกัดผลลัพธ์** คุณต้องการคำถามไม่เกิน 10 ข้อ

### ข้อจำกัดของการสร้างพรอมป์ต์แบบง่าย

คุณอาจได้หรือไม่ได้ผลลัพธ์ตามต้องการ คุณจะได้คำถามที่สร้างขึ้น แต่ภูมิศาสตร์เป็นหัวข้อใหญ่ และคุณอาจไม่ได้สิ่งที่ต้องการด้วยเหตุผลต่อไปนี้:

- **หัวข้อกว้าง** คุณไม่รู้ว่าคำถามจะเกี่ยวกับประเทศ เมืองหลวง แม่น้ำ และอื่น ๆ หรือไม่
- **รูปแบบ** ถ้าคุณต้องการให้จัดรูปแบบคำถามในลักษณะเฉพาะล่ะ?

อย่างที่เห็น มีหลายสิ่งที่ต้องพิจารณาเมื่อสร้างพรอมป์ต์

จนถึงตอนนี้ เราได้เห็นตัวอย่างพรอมป์ต์แบบง่าย แต่ AI เชิงสร้างสรรค์มีความสามารถมากกว่านั้น และช่วยผู้คนในบทบาทและอุตสาหกรรมที่หลากหลายได้ มาสำรวจเทคนิคพื้นฐานบางอย่างกันต่อ

### เทคนิคการสร้างพรอมป์ต์

ก่อนอื่น เราต้องเข้าใจว่าการสร้างพรอมป์ต์เป็นคุณสมบัติแบบ_อุบัติขึ้น_ของ LLM ซึ่งหมายความว่านี่ไม่ใช่ความสามารถที่สร้างไว้ในโมเดล แต่เป็นสิ่งที่เราค้นพบเมื่อใช้งานโมเดล

มีเทคนิคพื้นฐานบางอย่างที่เราใช้สร้างพรอมป์ต์สำหรับ LLM ได้ มาสำรวจเทคนิคเหล่านี้กัน

- **การสร้างพรอมป์ต์แบบ Zero-shot** นี่คือรูปแบบการสร้างพรอมป์ต์ที่พื้นฐานที่สุด เป็นพรอมป์ต์เดียวที่ขอให้ LLM ตอบโดยอาศัยข้อมูลจากการฝึกฝนเท่านั้น
- **การสร้างพรอมป์ต์แบบ Few-shot** การสร้างพรอมป์ต์ประเภทนี้ชี้นำ LLM ด้วยการให้ตัวอย่างอย่างน้อยหนึ่งตัวอย่างที่โมเดลสามารถนำไปใช้สร้างคำตอบได้
- **Chain-of-thought** การสร้างพรอมป์ต์ประเภทนี้บอก LLM ว่าจะแบ่งปัญหาออกเป็นขั้นตอนอย่างไร
- **ความรู้ที่สร้างขึ้น** เพื่อปรับปรุงคำตอบของพรอมป์ต์ คุณสามารถให้ข้อเท็จจริงหรือความรู้ที่สร้างขึ้นเพิ่มเติมจากพรอมป์ต์ได้
- **จากง่ายไปยาก** เช่นเดียวกับ chain-of-thought เทคนิคนี้คือการแบ่งปัญหาออกเป็นลำดับขั้นตอน แล้วขอให้ดำเนินการตามลำดับ
- **การปรับปรุงตนเอง** เทคนิคนี้คือการวิจารณ์ผลลัพธ์ของ LLM แล้วขอให้ปรับปรุง
- **การสร้างพรอมป์ต์แบบ Maieutic** เป้าหมายคือทำให้แน่ใจว่าคำตอบของ LLM ถูกต้อง โดยขอให้โมเดลอธิบายส่วนต่าง ๆ ของคำตอบ นี่เป็นรูปแบบหนึ่งของการปรับปรุงตนเอง

### การสร้างพรอมป์ต์แบบ Zero-shot

การสร้างพรอมป์ต์รูปแบบนี้เรียบง่ายมาก ประกอบด้วยพรอมป์ต์เดียว เทคนิคนี้น่าจะเป็นสิ่งที่คุณกำลังใช้อยู่เมื่อเริ่มเรียนรู้เกี่ยวกับ LLM ตัวอย่างเช่น:

- พรอมป์ต์: "พีชคณิตคืออะไร?"
- คำตอบ: "พีชคณิตเป็นสาขาหนึ่งของคณิตศาสตร์ที่ศึกษาสัญลักษณ์ทางคณิตศาสตร์และกฎสำหรับการดำเนินการกับสัญลักษณ์เหล่านี้"

### การสร้างพรอมป์ต์แบบ Few-shot

การสร้างพรอมป์ต์รูปแบบนี้ช่วยโมเดลด้วยการให้ตัวอย่างสองสามตัวอย่างประกอบคำขอ ประกอบด้วยพรอมป์ต์เดียวที่มีข้อมูลเพิ่มเติมเฉพาะสำหรับงาน ตัวอย่างเช่น:

- พรอมป์ต์: "เขียนบทกวีในสไตล์ของเชกสเปียร์ นี่คือตัวอย่างโคลงของเชกสเปียร์สองสามบท:
  โคลงบทที่ 18: 'จะเปรียบเจ้าเสมอวันฤดูร้อนได้หรือไม่? เจ้างามกว่าและอ่อนโยนกว่า...'
  โคลงบทที่ 116: 'อย่าให้ข้าขัดขวางการรวมใจของจิตวิญญาณแท้ ความรักไม่ใช่ความรัก หากเปลี่ยนแปลงเมื่อพบสิ่งเปลี่ยนแปลง...'
  โคลงบทที่ 132: 'ดวงตาเจ้าที่ข้ารัก และดวงตาคู่นั้นราวสงสารข้า รู้ว่าหัวใจเจ้าทรมานข้าด้วยความเหยียดหยาม...'
  ตอนนี้ จงเขียนโคลงเกี่ยวกับความงามของดวงจันทร์"
- คำตอบ: "บนฟากฟ้า จันทร์ส่องแสงนวลตา ด้วยแสงเงินที่แผ่ความงามอย่างอ่อนโยน..."

ตัวอย่างช่วยให้ LLM เข้าใจบริบท รูปแบบ หรือสไตล์ของผลลัพธ์ที่ต้องการ ตัวอย่างช่วยให้โมเดลเข้าใจงานเฉพาะเจาะจงและสร้างคำตอบที่แม่นยำและตรงประเด็นมากขึ้น

### Chain-of-thought

Chain-of-thought เป็นเทคนิคที่น่าสนใจมาก เพราะเป็นการพา LLM ผ่านลำดับขั้นตอน แนวคิดคือการสั่ง LLM ในลักษณะที่ช่วยให้โมเดลเข้าใจวิธีทำบางสิ่ง ลองพิจารณาตัวอย่างต่อไปนี้ ทั้งแบบที่มีและไม่มี chain-of-thought:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM ตอบว่า 5 ซึ่งไม่ถูกต้อง คำตอบที่ถูกต้องคือแอปเปิล 1 ผล จากการคำนวณ (5 -3 -2 + 1 = 1)

แล้วเราจะสอนให้ LLM ทำสิ่งนี้ได้อย่างถูกต้องได้อย่างไร?

มาลองใช้ chain-of-thought กัน การใช้ chain-of-thought หมายถึง:

1. ยกตัวอย่างที่คล้ายกันให้ LLM
1. แสดงการคำนวณและวิธีคำนวณให้ถูกต้อง
1. ให้พรอมป์ต์เดิม

วิธีทำมีดังนี้:

- พรอมป์ต์: "ลิซามีแอปเปิล 7 ผล โยนทิ้ง 1 ผล ให้บาร์ต 4 ผล แล้วบาร์ตคืนให้ 1 ผล:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  อลิซมีแอปเปิล 5 ผล โยนทิ้ง 3 ผล ให้บ็อบ 2 ผล แล้วบ็อบคืนให้ 1 ผล อลิซเหลือแอปเปิลกี่ผล?"
  คำตอบ: 1

สังเกตว่าเราเขียนพรอมป์ต์ที่ยาวขึ้นมาก โดยมีตัวอย่างอีกหนึ่งข้อ การคำนวณ แล้วจึงตามด้วยพรอมป์ต์เดิม และเราได้คำตอบที่ถูกต้องคือ 1

อย่างที่เห็น chain-of-thought เป็นเทคนิคที่ทรงพลังมาก

### ความรู้ที่สร้างขึ้น

หลายครั้งเมื่อคุณต้องการสร้างพรอมป์ต์ คุณอาจต้องการใช้ข้อมูลของบริษัทตัวเอง โดยต้องการให้ส่วนหนึ่งของพรอมป์ต์มาจากบริษัท และอีกส่วนเป็นพรอมป์ต์จริงที่คุณสนใจ

ตัวอย่างเช่น หากคุณทำธุรกิจประกันภัย พรอมป์ต์ของคุณอาจมีลักษณะดังนี้:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

ด้านบน คุณจะเห็นว่าพรอมป์ต์สร้างขึ้นโดยใช้เทมเพลต ในเทมเพลตมีตัวแปรจำนวนหนึ่ง ซึ่งระบุด้วย `{{variable}}` และจะถูกแทนที่ด้วยค่าจริงจาก API ของบริษัท

ตัวอย่างพรอมป์ต์ที่ได้เมื่อแทนที่ตัวแปรด้วยเนื้อหาจากบริษัทของคุณมีดังนี้:

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- Car, cheap, 500 USD
- Car, expensive, 1100 USD
- Home, cheap, 600 USD
- Home, expensive, 1200 USD
- Life, cheap, 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000
Requirements: Car, Home, and Life insurance
```

เมื่อส่งพรอมป์ต์นี้ให้ LLM ประมวลผล จะได้คำตอบประมาณนี้:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

อย่างที่เห็น โมเดลยังแนะนำประกันชีวิต ซึ่งไม่ควรทำ ผลลัพธ์นี้บ่งชี้ว่าเราจำเป็นต้องปรับปรุงพรอมป์ต์ โดยทำให้ชัดเจนขึ้นว่าโมเดลสามารถอนุญาตให้ทำอะไรได้บ้าง หลังจาก_ลองผิดลองถูก_อยู่พักหนึ่ง เราก็ได้พรอมป์ต์ต่อไปนี้:

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- type: Car, cheap, cost: 500 USD
- type: Car, expensive, cost: 1100 USD
- type: Home, cheap, cost: 600 USD
- type: Home, expensive, cost: 1200 USD
- type: Life, cheap, cost: 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000 restrict choice to types: Car, Home
```

สังเกตว่าการเพิ่มคำว่า _ประเภท_ และ _ค่าใช้จ่าย_ รวมถึงการใช้คำสำคัญ _จำกัด_ ช่วยให้ LLM เข้าใจสิ่งที่เราต้องการ

ตอนนี้เราได้คำตอบดังนี้:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

จุดประสงค์ของตัวอย่างนี้คือแสดงให้เห็นว่า แม้เราจะใช้เทคนิคพื้นฐานอย่าง_ความรู้ที่สร้างขึ้น_ แต่ในกรณีส่วนใหญ่เราก็ยังต้องปรับปรุงพรอมป์ต์เพื่อให้ได้ผลลัพธ์ตามต้องการ

### จากง่ายไปยาก

แนวคิดของการสร้างพรอมป์ต์แบบจากง่ายไปยากคือการแบ่งปัญหาใหญ่ให้เป็นปัญหาย่อย วิธีนี้ช่วยชี้นำ LLM ว่าจะ "พิชิต" ปัญหาใหญ่อย่างไร ตัวอย่างที่ดีอาจเป็นงานวิทยาศาสตร์ข้อมูล ซึ่งคุณขอให้ LLM แบ่งปัญหาได้ดังนี้:

> พรอมป์ต์: ทำวิทยาศาสตร์ข้อมูลให้สำเร็จใน 5 ขั้นตอนได้อย่างไร?

ผู้ช่วย AI ของคุณอาจตอบว่า:

1. รวบรวมข้อมูล
1. ทำความสะอาดข้อมูล
1. วิเคราะห์ข้อมูล
1. สร้างกราฟข้อมูล
1. นำเสนอข้อมูล

### การปรับปรุงตนเองและการวิจารณ์ผลลัพธ์

สำหรับ AI เชิงสร้างสรรค์และ LLM คุณไม่ควรเชื่อถือผลลัพธ์โดยไม่ตรวจสอบ คุณจำเป็นต้องตรวจสอบ เพราะสุดท้ายแล้ว LLM เพียงแค่นำเสนอสิ่งที่มีแนวโน้มมากที่สุดว่าจะพูดต่อไป ไม่ใช่สิ่งที่ถูกต้อง ดังนั้น แนวคิดที่ดีคือขอให้ LLM วิจารณ์ตัวเอง ซึ่งนำไปสู่เทคนิคการปรับปรุงตนเอง

วิธีทำคือทำตามขั้นตอนต่อไปนี้:

1. เริ่มด้วยพรอมป์ต์ที่ขอให้ LLM แก้ปัญหา
1. LLM ตอบ
1. คุณวิจารณ์คำตอบและขอให้ AI ปรับปรุง
1. LLM ตอบอีกครั้ง โดยพิจารณาคำวิจารณ์และเสนอวิธีแก้ปัญหาที่คิดขึ้น

คุณทำกระบวนการนี้ซ้ำได้บ่อยเท่าที่ต้องการ

ตัวอย่างการใช้เทคนิคนี้:

> พรอมป์ต์: "สร้าง Web API ด้วย Python ที่มีเส้นทางสำหรับ products และ customers"

คำตอบจาก AI:

```python
import flask
app = Flask(__name__)

@app.route('/products')
def products():
    return 'Products'

@app.route('/customers')
def customers():
    return 'Customers'
```

> พรอมป์ต์: เสนอการปรับปรุงโค้ดด้านบน 3 ข้อ

คำตอบจาก AI:

```text
Sure, here are three suggestions to improve the code:

Import the correct module: The first line should import Flask instead of flask. The correct import statement should be from flask import Flask.

Add a main function: Add a if __name__ == '__main__': block to the end of the file to run the application when the file is executed.

Use f-strings: Use f-strings to format the return statements in the route functions. For example, return 'Products' can be changed to return f'This is the {request.path} page'.
```

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/products')
def products():
    return f'This is the {request.path} page'

@app.route('/customers')
def customers():
    return f'This is the {request.path} page'

if __name__ == '__main__':
    app.run()
```

อย่างที่เห็น คำตอบจาก AI ด้านบนช่วยปรับปรุงโค้ดที่เสนอครั้งแรกให้ดีขึ้น ด้วยการวิจารณ์คำตอบแรก

### การสร้างพรอมป์ต์แบบ Maieutic

การสร้างพรอมป์ต์แบบ Maieutic เป็นเทคนิคที่คล้ายกับการปรับปรุงตนเอง แต่เน้นการขอให้ LLM อธิบายคำตอบของตัวเอง เป้าหมายคือการลดความไม่สอดคล้องกันในผลลัพธ์ของ LLM เพื่อให้แน่ใจว่าได้คำตอบที่ถูกต้อง ขั้นตอนที่ควรทำมีดังนี้:

1. ขอให้ LLM ตอบคำถาม
1. สำหรับแต่ละส่วนของคำตอบ ขอให้ LLM อธิบายให้ละเอียดขึ้น
1. หากมีส่วนที่ไม่สอดคล้องกัน ให้ตัดส่วนนั้นออก

ทำซ้ำขั้นตอนที่ 2 และ 3 จนกว่าจะตรวจสอบครบทุกส่วนและพอใจกับคำตอบ

ตัวอย่างพรอมป์ต์:

> พรอมป์ต์: ฉันจะสร้างแผนรับมือวิกฤตเพื่อลดผลกระทบจากโรคระบาดใหญ่ใน 5 ขั้นตอนได้อย่างไร?
> คำตอบจาก LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

โมเดลระบุขั้นตอนไว้ 5 ขั้น แต่เราจะตรวจสอบได้อย่างไรว่าถูกต้อง? มาขอให้ LLM อธิบายแต่ละขั้นตอนกัน:

> พรอมป์ต์: อธิบายขั้นตอนแรกให้ละเอียดขึ้น ความเสี่ยงจากโรคระบาดใหญ่มีอะไรบ้างโดยละเอียด?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

ณ จุดนี้ เราต้องการให้แน่ใจว่า LLM ตอบถูกต้อง จึงขอให้โมเดลอธิบายความเสี่ยงข้อแรกให้ละเอียดขึ้น และหวังว่าคำอธิบายนั้นจะสอดคล้องกับคำตอบด้านบน:

> พรอมป์ต์: ในช่วงการระบาดใหญ่ ความเสี่ยงที่ใหญ่ที่สุดคืออะไร และเพราะเหตุใด?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> ความเสี่ยงที่ใหญ่ที่สุดสองประการในช่วงการระบาดใหญ่คืออะไร?

```text
The two biggest risks are loss of life and loss of business.
```

ณ จุดนี้ LLM ตอบได้สอดคล้องกันและกล่าวถึง "ชีวิต" และ "ธุรกิจ" ว่าเป็นความเสี่ยงสองอันดับแรก ตอนนี้เราสามารถไปยังขั้นตอนถัดไปได้อย่างมั่นใจพอสมควร อย่างไรก็ตาม เราไม่ควรเชื่อถือ LLM โดยไม่ตรวจสอบ และควรตรวจสอบผลลัพธ์อยู่เสมอ

## ปรับความหลากหลายของผลลัพธ์

โดยธรรมชาติแล้ว LLM มีลักษณะไม่กำหนดแน่นอน หมายความว่าคุณจะได้ผลลัพธ์ต่างกันทุกครั้งที่ใช้พรอมป์ต์เดิม ลองใช้พรอมป์ต์ต่อไปนี้เป็นตัวอย่าง:

> "สร้างโค้ดสำหรับ Python Web API"

```python
# Import necessary modules
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result as JSON
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

เมื่อใช้พรอมป์ต์เดิมอีกครั้ง จะได้คำตอบที่แตกต่างออกไปเล็กน้อย:

```python
#import necessary packages
import flask
from flask import request, jsonify

#create the Flask application
app = flask.Flask(__name__)
app.config["DEBUG"] = True

#create a list of books
books = [
    {'id': 0,
     'title': 'A Fire Upon the Deep',
     'author': 'Vernor Vinge',
     'first_sentence': 'The coldsleep itself was dreamless.',
     'year_published': '1992'},
    {'id': 1,
     'title': 'The Ones Who Walk Away From Omelas',
     'author': 'Ursula K. Le Guin',
     'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.',
     'published': '1973'},
    {'id': 2,
     'title': 'Dhalgren',
     'author': 'Samuel R. Delany',
     'first_sentence': 'to wound the autumnal city.',
     'published': '1975'}
]

#create an endpoint for the API
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Books API</h1>
<p>A prototype API for retrieving books.</p>'''

#create an endpoint to return all books
@app.route('/api/v1/resources/books/all', methods=['GET'])
def api_all():
    return jsonify(books)

#create an endpoint to return a single book
@app.route('/api/v1/resources/books', methods=['GET'])
def api_id():
    #check if an ID was provided as part of the URL
    #if ID is provided, assign it to a variable
    #if no ID is provided, display an error
    if 'id' in request.args:
        id = int(request.args['id'])
    else:
        return "Error: No id field provided. Please specify an id."

    #create an empty list for our results
    results = []

    #loop through the data and match results that fit the requested ID
    #IDs are unique, but other fields might return many results
    for book in books:
        if book['id'] == id:
            results.append(book)

    #use the jsonify function from Flask to convert our list of
    #Python dictionaries to the JSON format
    return jsonify(results)

app.run()
```

> ถ้าอย่างนั้นผลลัพธ์ที่หลากหลายเป็นปัญหาหรือไม่?

ขึ้นอยู่กับว่าคุณกำลังทำอะไรอยู่ หากต้องการคำตอบเฉพาะเจาะจง นั่นก็เป็นปัญหา แต่ถ้าคุณยอมรับผลลัพธ์ที่หลากหลายได้ เช่น "สร้างคำถามเกี่ยวกับภูมิศาสตร์มา 3 ข้อ ข้อใดก็ได้" ก็ไม่ใช่ปัญหา

### ใช้ temperature เพื่อปรับความหลากหลายของผลลัพธ์

ตกลง เราตัดสินใจแล้วว่าต้องการจำกัดผลลัพธ์ให้คาดเดาได้มากขึ้น หรือกำหนดแน่นอนมากขึ้น แล้วเราจะทำอย่างไร?

Temperature คือค่าระหว่าง 0 ถึง 1 โดย 0 ให้ผลลัพธ์ที่กำหนดแน่นอนที่สุด และ 1 ให้ผลลัพธ์ที่หลากหลายที่สุด ค่าเริ่มต้นคือ 0.7 มาดูกันว่าจะเกิดอะไรขึ้นเมื่อใช้พรอมป์ต์เดิมสองครั้งโดยตั้งค่า temperature เป็น 0.1:

> "สร้างโค้ดสำหรับ Python Web API"

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create an instance of the Flask class
app = flask.Flask(__name__)

#create an endpoint for the API
@app.route('/api/v1/endpoint', methods=['GET'])
def api_endpoint():
    #get the request data
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#function to process the data
def process_data(data):
    #process the data
    result = {'result': 'success'}

    #return the result
    return result

#run the Flask app
if __name__ == '__main__':
    app.run()

```

เมื่อใช้พรอมป์ต์อีกครั้ง เราจะได้ผลลัพธ์ดังนี้:

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create a Flask app
app = flask.Flask(__name__)

#create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    #get the data from the request
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#define the process_data function
def process_data(data):
    #do something with the data
    result = data + 1

    #return the result
    return result

#run the app
if __name__ == '__main__':
    app.run()

```

ผลลัพธ์ทั้งสองมีความแตกต่างกันเพียงเล็กน้อย คราวนี้ลองทำตรงกันข้าม โดยตั้งค่า temperature เป็น 0.9:

```python
# Import necessary libraries
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

และลองอีกครั้งโดยตั้งค่า temperature เป็น 0.9:

```python
import flask
from flask import request, jsonify

# create the Flask app
app = flask.Flask(__name__)
app.config['DEBUG'] = True

# create some test data
books = [
    {'id': 0, 'title': 'A Fire Upon The Deep', 'author': 'Vernor Vinge', 'first_sentence': 'The coldsleep itself was dreamless.', 'year_published': '1992'},
    {'id': 1, 'title': 'The Ones Who Walk Away From Omelas', 'author': 'Ursula K. Le Guin', 'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.', 'published': '1973'},
    {'id': 2, 'title': 'Dhalgren', 'author': 'Samuel R. Delany', 'first_sentence': 'to wound the autumnal city.', 'published': '1975'}
]

# create an endpoint
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Welcome to our book API!</h1>'''

@app.route('/api/v1/resources/books

```

อย่างที่เห็น ผลลัพธ์มีความหลากหลายอย่างมาก

> หมายเหตุ: มีพารามิเตอร์อื่น ๆ ที่คุณปรับเพื่อเพิ่มความหลากหลายของผลลัพธ์ได้ เช่น top-k, top-p, repetition penalty, length penalty และ diversity penalty แต่หัวข้อเหล่านี้อยู่นอกขอบเขตของหลักสูตรนี้

## แนวปฏิบัติที่ดี

มีแนวทางมากมายที่คุณสามารถนำไปใช้เพื่อพยายามให้ได้สิ่งที่ต้องการ เมื่อคุณใช้การพรอมป์ต์มากขึ้นเรื่อย ๆ คุณจะค้นพบสไตล์ของตัวเอง

นอกจากเทคนิคที่เราได้กล่าวถึงแล้ว ยังมีแนวทางปฏิบัติที่ดีบางข้อที่ควรพิจารณาเมื่อพรอมป์ต์ LLM

แนวทางปฏิบัติที่ดีที่ควรพิจารณามีดังนี้:

- **ระบุบริบท**. บริบทมีความสำคัญ ยิ่งคุณระบุรายละเอียดได้มาก เช่น สาขา หัวข้อ ฯลฯ ก็ยิ่งดี
- จำกัดผลลัพธ์ หากต้องการจำนวนรายการหรือความยาวที่เจาะจง ให้ระบุไว้
- **ระบุทั้งสิ่งที่ต้องการและวิธีการ**. อย่าลืมระบุทั้งสิ่งที่คุณต้องการและวิธีที่คุณต้องการ เช่น "สร้าง Web API ด้วย Python ที่มีเส้นทาง products และ customers และแบ่งออกเป็น 3 ไฟล์"
- **ใช้เทมเพลต**. บ่อยครั้งคุณอาจต้องการเพิ่มข้อมูลจากบริษัทของคุณลงในพรอมป์ต์ ใช้เทมเพลตเพื่อทำเช่นนี้ เทมเพลตสามารถมีตัวแปรที่คุณแทนที่ด้วยข้อมูลจริงได้
- **สะกดให้ถูกต้อง**. LLM อาจให้คำตอบที่ถูกต้องแก่คุณ แต่หากคุณสะกดให้ถูกต้อง คุณก็จะได้รับคำตอบที่ดียิ่งขึ้น

## งานที่มอบหมาย

จากรูทของ repository ให้ติดตั้ง dependencies สำหรับงานที่มอบหมาย Flask และโซลูชันอ้างอิง

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

เรียกใช้ starter จากรูทของ repository

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

นี่คือตัวอย่างโค้ด Python ที่แสดงวิธีสร้าง API อย่างง่ายโดยใช้ Flask:

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def hello():
    name = request.args.get('name', 'World')
    return f'Hello, {name}!'

if __name__ == '__main__':
    app.run()
```

ใช้ผู้ช่วย AI เช่น GitHub Copilot หรือ ChatGPT แล้วใช้เทคนิค "ปรับปรุงซ้ำด้วยตนเอง" เพื่อปรับปรุงโค้ด

## โซลูชัน

โปรดลองทำงานที่มอบหมายให้เสร็จโดยเพิ่มพรอมป์ต์ที่เหมาะสมลงในโค้ด

> [!TIP]
> เขียนพรอมป์ต์เพื่อขอให้ปรับปรุง โดยควรจำกัดจำนวนสิ่งที่ให้ปรับปรุง คุณยังสามารถขอให้ปรับปรุงในด้านใดด้านหนึ่งได้ เช่น สถาปัตยกรรม ประสิทธิภาพ ความปลอดภัย ฯลฯ

[โซลูชัน](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

หลังจากหยุดเซิร์ฟเวอร์ starter แล้ว ให้เรียกใช้โซลูชันโดยใช้สภาพแวดล้อม Python เดียวกัน

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## ทดสอบความรู้

ทำไมฉันจึงควรใช้การพรอมป์ต์แบบ chain-of-thought จงแสดงคำตอบที่ถูกต้อง 1 ข้อ และคำตอบที่ไม่ถูกต้อง 2 ข้อ

1. เพื่อสอน LLM ให้แก้ปัญหา
1. B, เพื่อสอน LLM ให้ค้นหาข้อผิดพลาดในโค้ด
1. C, เพื่อสั่งให้ LLM คิดหาวิธีแก้ปัญหาที่แตกต่างกัน

A: 1 เพราะ chain-of-thought คือการแสดงให้ LLM เห็นวิธีแก้ปัญหาโดยให้ลำดับขั้นตอน รวมถึงปัญหาที่คล้ายกันและวิธีแก้ปัญหาเหล่านั้น

## 🚀 ความท้าทาย

คุณเพิ่งใช้เทคนิคปรับปรุงซ้ำด้วยตนเองในงานที่มอบหมาย ลองเลือกโปรแกรมใดก็ได้ที่คุณสร้างขึ้น แล้วพิจารณาว่าต้องการปรับปรุงอะไรบ้าง จากนั้นใช้เทคนิคปรับปรุงซ้ำด้วยตนเองเพื่อดำเนินการเปลี่ยนแปลงที่เสนอ คุณคิดว่าผลลัพธ์ดีขึ้นหรือแย่ลง

## ยอดเยี่ยมมาก! เรียนรู้ต่อไป

หลังจากเรียนบทเรียนนี้จบแล้ว ลองดู[ชุดการเรียนรู้ Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)ของเราเพื่อพัฒนาความรู้ด้าน Generative AI ของคุณต่อไป!

ไปที่บทเรียนที่ 6 ซึ่งเราจะนำความรู้ด้าน Prompt Engineering มาใช้โดย[สร้างแอปสร้างข้อความ](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->