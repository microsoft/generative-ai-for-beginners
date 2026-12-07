# การสร้างแอปพลิเคชันสร้างข้อความ

[![การสร้างแอปพลิเคชันสร้างข้อความ](../../../translated_images/th/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(คลิกภาพด้านบนเพื่อดูวิดีโอของบทเรียนนี้)_

จากหลักสูตรนี้ คุณได้เห็นแนวคิดสำคัญต่าง ๆ เช่น พรอมต์ และศาสตร์ทั้งแขนงที่เรียกว่า "วิศวกรรมพรอมต์" เครื่องมือหลายอย่างที่คุณใช้งานได้ เช่น ChatGPT, Office 365, Microsoft Power Platform และอื่น ๆ รองรับการใช้พรอมต์เพื่อช่วยให้คุณทำสิ่งต่าง ๆ ได้สำเร็จ

หากต้องการเพิ่มประสบการณ์เช่นนี้ลงในแอป คุณต้องเข้าใจแนวคิดต่าง ๆ เช่น พรอมต์ การสร้างข้อความตอบกลับ และการเลือกไลบรารีที่จะใช้งาน ซึ่งเป็นสิ่งที่คุณจะได้เรียนรู้ในบทนี้

## บทนำ

ในบทนี้ คุณจะได้:

- เรียนรู้เกี่ยวกับไลบรารี openai และแนวคิดหลักของไลบรารี
- สร้างแอปสร้างข้อความโดยใช้ openai
- ทำความเข้าใจวิธีใช้แนวคิดต่าง ๆ เช่น พรอมต์ อุณหภูมิ และโทเค็น เพื่อสร้างแอปสร้างข้อความ

## เป้าหมายการเรียนรู้

เมื่อจบบทเรียนนี้ คุณจะสามารถ:

- อธิบายได้ว่าแอปสร้างข้อความคืออะไร
- สร้างแอปสร้างข้อความโดยใช้ openai
- กำหนดค่าแอปให้ใช้โทเค็นมากขึ้นหรือน้อยลง และเปลี่ยนอุณหภูมิเพื่อให้ได้ผลลัพธ์ที่หลากหลาย

## แอปสร้างข้อความคืออะไร

โดยปกติแล้ว เมื่อคุณสร้างแอป แอปจะมีอินเทอร์เฟซบางอย่างดังตัวอย่างต่อไปนี้:

- ทำงานตามคำสั่ง แอปคอนโซลเป็นตัวอย่างทั่วไปของแอปที่ให้คุณพิมพ์คำสั่ง แล้วแอปจะดำเนินงานให้ ตัวอย่างเช่น `git` เป็นแอปที่ทำงานตามคำสั่ง
- ส่วนติดต่อผู้ใช้ (UI). แอปบางตัวมีส่วนติดต่อผู้ใช้แบบกราฟิก (GUIs) ซึ่งคุณสามารถคลิกปุ่ม ป้อนข้อความ เลือกตัวเลือก และอื่น ๆ ได้

### ข้อจำกัดของแอปคอนโซลและแอปที่มี UI

ลองเปรียบเทียบกับแอปที่ทำงานตามคำสั่ง ซึ่งคุณต้องพิมพ์คำสั่ง:

- **มีข้อจำกัด**. คุณไม่สามารถพิมพ์คำสั่งใดก็ได้ แต่พิมพ์ได้เฉพาะคำสั่งที่แอปรองรับเท่านั้น
- **จำกัดเฉพาะภาษา**. แอปบางตัวรองรับหลายภาษา แต่โดยค่าเริ่มต้นแล้วแอปจะสร้างขึ้นมาสำหรับภาษาใดภาษาหนึ่งโดยเฉพาะ แม้ว่าคุณจะเพิ่มการรองรับภาษาอื่นได้ก็ตาม

### ข้อดีของแอปสร้างข้อความ

แล้วแอปสร้างข้อความแตกต่างอย่างไร

ในแอปสร้างข้อความ คุณมีความยืดหยุ่นมากขึ้น โดยไม่ถูกจำกัดอยู่กับชุดคำสั่งหรือภาษาที่ใช้ป้อนข้อมูลแบบใดแบบหนึ่ง แต่คุณสามารถใช้ภาษาธรรมชาติเพื่อโต้ตอบกับแอปได้ ข้อดีอีกอย่างคือ คุณกำลังโต้ตอบกับแหล่งข้อมูลที่ผ่านการฝึกด้วยคลังข้อมูลขนาดใหญ่ ในขณะที่แอปแบบเดิมอาจถูกจำกัดด้วยข้อมูลที่อยู่ในฐานข้อมูล

### ฉันสร้างแอปสร้างข้อความอะไรได้บ้าง

คุณสร้างสิ่งต่าง ๆ ได้มากมาย ตัวอย่างเช่น:

- **แชตบอต**. แชตบอตที่ตอบคำถามเกี่ยวกับหัวข้อต่าง ๆ เช่น บริษัทและผลิตภัณฑ์ของคุณ อาจเป็นตัวเลือกที่เหมาะสม
- **ผู้ช่วย**. LLM ทำงานได้ดีในเรื่องต่าง ๆ เช่น การสรุปข้อความ การค้นหาข้อมูลเชิงลึกจากข้อความ การสร้างข้อความอย่างเรซูเม่ และอื่น ๆ
- **ผู้ช่วยเขียนโค้ด**. คุณสามารถสร้างผู้ช่วยเขียนโค้ดที่ช่วยคุณเขียนโค้ดได้ ทั้งนี้ขึ้นอยู่กับโมเดลภาษาที่ใช้ ตัวอย่างเช่น คุณสามารถใช้ผลิตภัณฑ์อย่าง GitHub Copilot รวมถึง ChatGPT เพื่อช่วยเขียนโค้ด

## จะเริ่มต้นได้อย่างไร

คุณต้องหาวิธีผสานการทำงานกับ LLM ซึ่งโดยทั่วไปทำได้สองวิธีดังนี้:

- ใช้ API วิธีนี้คือการสร้างคำขอเว็บพร้อมพรอมต์ แล้วรับข้อความที่สร้างขึ้นกลับมา
- ใช้ไลบรารี ไลบรารีช่วยจัดการการเรียก API และทำให้ใช้งานได้ง่ายขึ้น

## ไลบรารี/SDK

มีไลบรารียอดนิยมอยู่หลายตัวสำหรับทำงานกับ LLM เช่น:

- **openai**, ไลบรารีนี้ช่วยให้เชื่อมต่อกับโมเดลและส่งพรอมต์เข้าไปได้ง่าย

นอกจากนี้ยังมีไลบรารีที่ทำงานในระดับสูงกว่า เช่น:

- **Langchain**. Langchain เป็นที่รู้จักอย่างดีและรองรับ Python
- **Semantic Kernel**. Semantic Kernel เป็นไลบรารีจาก Microsoft ที่รองรับภาษา C#, Python และ Java

## สร้างแอปแรกโดยใช้ openai

มาดูกันว่าเราจะสร้างแอปแรกได้อย่างไร ต้องใช้ไลบรารีอะไรบ้าง และต้องทำอะไรบ้าง

### ติดตั้ง openai

มีไลบรารีมากมายสำหรับโต้ตอบกับ OpenAI หรือ Azure OpenAI และยังใช้ภาษาโปรแกรมได้หลากหลาย เช่น C#, Python, JavaScript, Java และภาษาอื่น ๆ เราเลือกใช้ `openai` ไลบรารี Python ดังนั้นเราจะใช้ `pip` เพื่อติดตั้งไลบรารีนี้

```bash
pip install openai
```

### สร้างทรัพยากร

คุณต้องทำตามขั้นตอนต่อไปนี้:

- สร้างบัญชีบน Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- ขอสิทธิ์เข้าถึง Azure OpenAI ไปที่ [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) และส่งคำขอเข้าถึง

  > [!NOTE]
  > ขณะที่เขียนเนื้อหานี้ คุณต้องยื่นคำขอเพื่อขอสิทธิ์เข้าถึง Azure OpenAI

- ติดตั้ง Python <https://www.python.org/>
- สร้างทรัพยากร Azure OpenAI Service แล้ว ดูวิธีการได้จากคู่มือนี้ [สร้างทรัพยากร](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### ค้นหาคีย์ API และปลายทาง

ในขั้นตอนนี้ คุณต้องแจ้งให้ `openai` ไลบรารีทราบว่าจะใช้คีย์ API ใด หากต้องการค้นหาคีย์ API ให้ไปที่ส่วน "Keys and Endpoint" ของทรัพยากร Azure OpenAI แล้วคัดลอกค่า "Key 1"

![บานหน้าต่างทรัพยากร Keys and Endpoint ใน Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

เมื่อคัดลอกข้อมูลนี้แล้ว มาตั้งค่าให้ไลบรารีนำไปใช้กัน

> [!NOTE]
> ควรแยกคีย์ API ออกจากโค้ด คุณทำได้โดยใช้ตัวแปรสภาพแวดล้อม
>
> - กำหนดตัวแปรสภาพแวดล้อม `OPENAI_API_KEY` ให้เป็นคีย์ API ของคุณ
>   `export OPENAI_API_KEY='sk-...'`

### ตั้งค่าการกำหนดค่า Azure

หากคุณใช้ Azure OpenAI (ซึ่งปัจจุบันเป็นส่วนหนึ่งของ Microsoft Foundry)ต่อไปนี้คือวิธีตั้งค่าการกำหนดค่า เราใช้ `OpenAI` ไคลเอ็นต์มาตรฐานที่ชี้ไปยัง Azure OpenAI `/openai/v1/` ปลายทาง ซึ่งทำงานร่วมกับ Responses API ได้โดยไม่ต้องใช้ `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

โค้ดด้านบนกำหนดค่าสิ่งต่อไปนี้:

- `api_key`คือคีย์ API ของคุณ ซึ่งค้นหาได้ใน Azure Portal หรือ Microsoft Foundry portal
- `base_url`คือปลายทางของทรัพยากร Foundry โดยมี `/openai/v1/` ต่อท้าย ปลายทาง v1 ที่เสถียรใช้งานได้กับ OpenAI และ Azure OpenAI โดยไม่ต้องมีการ `api_version` จัดการ

> [!NOTE] > `os.environ` อ่านค่าตัวแปรสภาพแวดล้อม คุณสามารถใช้เพื่ออ่านตัวแปรสภาพแวดล้อม เช่น `AZURE_OPENAI_API_KEY` และ `AZURE_OPENAI_ENDPOINT`. กำหนดตัวแปรสภาพแวดล้อมเหล่านี้ในเทอร์มินัล หรือใช้ไลบรารีอย่าง `dotenv`.

## สร้างข้อความ

วิธีสร้างข้อความคือใช้ Responses API ผ่าน `responses.create` เมธอด ตัวอย่างมีดังนี้:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

ในโค้ดด้านบน เราสร้างการตอบกลับและส่งโมเดลที่ต้องการใช้พร้อมพรอมต์เข้าไป จากนั้นพิมพ์ข้อความที่สร้างขึ้นผ่าน `response.output_text`.

### การสนทนาหลายรอบ

Responses API เหมาะทั้งกับการสร้างข้อความแบบรอบเดียวและแชตบอตที่สนทนาหลายรอบ โดยคุณระบุรายการข้อความใน `input` เพื่อสร้างบทสนทนา:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

เราจะกล่าวถึงความสามารถนี้เพิ่มเติมในบทถัดไป

## แบบฝึกหัด - แอปสร้างข้อความแอปแรกของคุณ

เมื่อเรียนรู้วิธีตั้งค่าและกำหนดค่า openai แล้ว ก็ถึงเวลาสร้างแอปสร้างข้อความแอปแรกของคุณ ทำตามขั้นตอนต่อไปนี้:

1. สร้างสภาพแวดล้อมเสมือนและติดตั้ง openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > หากใช้ Windows ให้พิมพ์ `venv\Scripts\activate` แทน `source venv/bin/activate`.

   > [!NOTE]
   > ค้นหาคีย์ Azure OpenAI โดยไปที่ [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) แล้วค้นหา `Open AI` และเลือก `Open AI resource` จากนั้นเลือก `Keys and Endpoint` แล้วคัดลอกค่า `Key 1` .

1. สร้างไฟล์ _app.py_ แล้วใส่โค้ดต่อไปนี้:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > หากคุณใช้ OpenAI ปกติ (ไม่ใช่ Azure)ให้ใช้ `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ไม่ต้องใช้ `base_url`) และส่งชื่อโมเดล เช่น `gpt-5-mini` แทนชื่อการนำไปใช้งาน

   คุณควรเห็นผลลัพธ์ดังตัวอย่างต่อไปนี้:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## พรอมต์ประเภทต่าง ๆ สำหรับงานที่ต่างกัน

ตอนนี้คุณได้เห็นวิธีสร้างข้อความโดยใช้พรอมต์แล้ว และยังมีโปรแกรมที่ทำงานได้จริง ซึ่งคุณสามารถปรับเปลี่ยนเพื่อสร้างข้อความประเภทต่าง ๆ ได้

พรอมต์ใช้กับงานได้หลากหลาย ตัวอย่างเช่น:

- **สร้างข้อความประเภทต่าง ๆ**. ตัวอย่างเช่น คุณสามารถสร้างบทกวี คำถามสำหรับแบบทดสอบ และอื่น ๆ
- **ค้นหาข้อมูล**. คุณสามารถใช้พรอมต์เพื่อค้นหาข้อมูลได้ เช่น ตัวอย่างต่อไปนี้: 'CORS หมายถึงอะไรในการพัฒนาเว็บ?'
- **สร้างโค้ด**. คุณสามารถใช้พรอมต์เพื่อสร้างโค้ดได้ เช่น สร้างนิพจน์ทั่วไปสำหรับตรวจสอบความถูกต้องของอีเมล หรือจะให้สร้างโปรแกรมทั้งโปรแกรมอย่างเว็บแอปก็ได้

## กรณีใช้งานจริงที่มีประโยชน์ยิ่งขึ้น: เครื่องมือสร้างสูตรอาหาร

ลองนึกภาพว่าคุณมีวัตถุดิบอยู่ที่บ้านและอยากทำอาหารสักอย่าง คุณจึงต้องมีสูตรอาหาร วิธีค้นหาสูตรอาหารวิธีหนึ่งคือใช้เครื่องมือค้นหา หรือคุณจะใช้ LLM ก็ได้

คุณอาจเขียนพรอมต์ได้ดังนี้:

> "แสดงสูตรอาหาร 5 สูตรสำหรับเมนูที่ใช้วัตถุดิบต่อไปนี้: ไก่ มันฝรั่ง และแครอต สำหรับแต่ละสูตร ให้ระบุวัตถุดิบทั้งหมดที่ใช้"

เมื่อใช้พรอมต์ข้างต้น คุณอาจได้รับคำตอบคล้ายกับตัวอย่างนี้:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

ผลลัพธ์นี้ดีมาก ฉันรู้แล้วว่าจะทำอะไร ต่อไปนี้คือสิ่งที่อาจปรับปรุงให้มีประโยชน์ยิ่งขึ้นได้:

- ตัดวัตถุดิบที่ฉันไม่ชอบหรือแพ้ออก
- สร้างรายการซื้อของ เผื่อฉันมีวัตถุดิบไม่ครบที่บ้าน

สำหรับกรณีข้างต้น มาลองเพิ่มพรอมต์อีกหนึ่งรายการ:

> "โปรดตัดสูตรที่มีกระเทียมออกเพราะฉันแพ้ แล้วใช้วัตถุดิบอย่างอื่นแทน นอกจากนี้ โปรดจัดทำรายการซื้อของสำหรับสูตรอาหาร โดยคำนึงว่าฉันมีไก่ มันฝรั่ง และแครอตอยู่ที่บ้านแล้ว"

ตอนนี้คุณจะได้ผลลัพธ์ใหม่ ดังนี้:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

นี่คือสูตรอาหารห้าสูตรของคุณ ซึ่งไม่มีการกล่าวถึงกระเทียม และยังมีรายการซื้อของที่คำนึงถึงสิ่งที่คุณมีอยู่ที่บ้านแล้วด้วย

## แบบฝึกหัด - สร้างเครื่องมือสร้างสูตรอาหาร

เมื่อเราได้ลองจำลองสถานการณ์แล้ว มาลองเขียนโค้ดให้ทำงานตามสถานการณ์ตัวอย่างกัน ทำตามขั้นตอนต่อไปนี้:

1. ใช้ไฟล์ _app.py_ ที่มีอยู่เป็นจุดเริ่มต้น
1. ค้นหาตัวแปร `prompt` แล้วเปลี่ยนโค้ดเป็นดังนี้:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   หากเรียกใช้โค้ดตอนนี้ คุณควรเห็นผลลัพธ์คล้ายกับตัวอย่างนี้:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > หมายเหตุ: LLM ของคุณให้ผลลัพธ์แบบไม่กำหนดแน่นอน ดังนั้นผลลัพธ์อาจแตกต่างกันในแต่ละครั้งที่เรียกใช้โปรแกรม

   เยี่ยมเลย มาดูกันว่าจะปรับปรุงให้ดีขึ้นได้อย่างไร เราต้องการให้โค้ดยืดหยุ่น เพื่อให้ปรับเปลี่ยนและแก้ไขวัตถุดิบกับจำนวนสูตรอาหารได้

1. มาปรับเปลี่ยนโค้ดดังนี้:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   เมื่อนำโค้ดไปทดสอบเรียกใช้ อาจได้ผลลัพธ์ดังนี้:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### ปรับปรุงด้วยการเพิ่มตัวกรองและรายการซื้อของ

ตอนนี้เรามีแอปที่ใช้งานได้ ซึ่งสามารถสร้างสูตรอาหารและปรับเปลี่ยนได้ตามข้อมูลที่ผู้ใช้ป้อน ทั้งจำนวนสูตรอาหารและวัตถุดิบที่ใช้

หากต้องการปรับปรุงให้ดียิ่งขึ้น เราต้องการเพิ่มสิ่งต่อไปนี้:

- **กรองวัตถุดิบออก**. เราต้องการกรองวัตถุดิบที่เราไม่ชอบหรือแพ้ออก เพื่อให้ทำได้ เราสามารถแก้ไขพรอมต์เดิมและเพิ่มเงื่อนไขการกรองต่อท้ายได้ดังนี้:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  ในตัวอย่างข้างต้น เราเพิ่ม `{filter}` ต่อท้ายพรอมต์ และรับค่าตัวกรองจากผู้ใช้ด้วย

  ตัวอย่างข้อมูลที่ป้อนเมื่อเรียกใช้โปรแกรมอาจเป็นดังนี้:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  อย่างที่เห็น สูตรอาหารที่มีนมถูกกรองออกแล้ว แต่หากคุณแพ้แลคโตส คุณอาจต้องการกรองสูตรอาหารที่มีชีสออกด้วย ดังนั้นจึงต้องระบุให้ชัดเจน

- **สร้างรายการซื้อของ**. เราต้องการสร้างรายการซื้อของโดยคำนึงถึงสิ่งที่เรามีอยู่ที่บ้านแล้ว

  สำหรับฟังก์ชันนี้ เราอาจลองจัดการทุกอย่างด้วยพรอมต์เดียว หรือแบ่งออกเป็นสองพรอมต์ก็ได้ มาลองวิธีหลังกัน ในที่นี้เราเสนอให้เพิ่มพรอมต์อีกหนึ่งรายการ แต่เพื่อให้วิธีนี้ใช้ได้ เราต้องเพิ่มผลลัพธ์จากพรอมต์แรกเป็นบริบทให้พรอมต์ที่สอง

  ค้นหาส่วนของโค้ดที่พิมพ์ผลลัพธ์จากพรอมต์แรก แล้วเพิ่มโค้ดต่อไปนี้ไว้ด้านล่าง:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  โปรดสังเกตสิ่งต่อไปนี้:

  1. เราสร้างพรอมต์ใหม่โดยเพิ่มผลลัพธ์จากพรอมต์แรกเข้าไปในพรอมต์ใหม่:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. เราส่งคำขอใหม่ และยังคำนึงถึงจำนวนโทเค็นที่ขอไว้ในพรอมต์แรกด้วย ดังนั้นครั้งนี้เราจึงระบุว่า `max_output_tokens` มีค่าเป็น 1200

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     เมื่อลองเรียกใช้โค้ดนี้ เราจะได้ผลลัพธ์ดังต่อไปนี้:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## ปรับปรุงการตั้งค่าของคุณ

สิ่งที่เรามีจนถึงตอนนี้คือโค้ดที่ใช้งานได้ แต่ยังมีบางอย่างที่ควรปรับปรุงเพื่อให้ดียิ่งขึ้น สิ่งที่เราควรทำมีดังนี้:

- **แยกข้อมูลลับออกจากโค้ด** เช่น API key ข้อมูลลับไม่ควรอยู่ในโค้ด และควรจัดเก็บไว้ในตำแหน่งที่ปลอดภัย เราสามารถแยกข้อมูลลับออกจากโค้ดได้โดยใช้ตัวแปรสภาพแวดล้อมและไลบรารีอย่าง `python-dotenv` เพื่อโหลดข้อมูลจากไฟล์ วิธีนี้จะมีลักษณะดังนี้ในโค้ด:

  1. สร้างไฟล์ `.env` ที่มีเนื้อหาดังต่อไปนี้:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > หมายเหตุ สำหรับ Azure OpenAI ใน Microsoft Foundry คุณต้องตั้งค่าตัวแปรสภาพแวดล้อมต่อไปนี้แทน:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     ในโค้ด คุณจะโหลดตัวแปรสภาพแวดล้อมได้ดังนี้:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **เรื่องความยาวของโทเค็น** เราควรพิจารณาว่าต้องใช้โทเค็นกี่ตัวเพื่อสร้างข้อความที่เราต้องการ โทเค็นมีค่าใช้จ่าย ดังนั้นเราควรพยายามใช้โทเค็นอย่างประหยัดเมื่อเป็นไปได้ ตัวอย่างเช่น เราสามารถปรับถ้อยคำในพรอมป์ต์ให้ใช้โทเค็นน้อยลงได้หรือไม่

  หากต้องการเปลี่ยนจำนวนโทเค็นที่ใช้ คุณสามารถใช้พารามิเตอร์ `max_output_tokens` ตัวอย่างเช่น หากต้องการใช้ 100 โทเค็น ให้ทำดังนี้:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **ทดลองกับค่า temperature** เรายังไม่ได้พูดถึง temperature แต่เป็นบริบทสำคัญที่ส่งผลต่อประสิทธิภาพของโปรแกรม ยิ่งค่า temperature สูง ผลลัพธ์ก็จะยิ่งสุ่มมากขึ้น ในทางกลับกัน ยิ่งค่า temperature ต่ำ ผลลัพธ์ก็จะยิ่งคาดเดาได้มากขึ้น ลองพิจารณาว่าคุณต้องการให้ผลลัพธ์มีความหลากหลายหรือไม่

  หากต้องการปรับค่า temperature คุณสามารถใช้พารามิเตอร์ `temperature` ตัวอย่างเช่น หากต้องการใช้ค่า temperature ที่ 0.5 ให้ทำดังนี้:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > หมายเหตุ ยิ่งค่าใกล้ 1.0 มากเท่าไร ผลลัพธ์ก็จะยิ่งหลากหลายมากขึ้นเท่านั้น

- **โมเดล reasoning ไม่ใช้ `temperature`** นี่คือการเปลี่ยนแปลงสำคัญในปี 2026 โมเดลปัจจุบันบน Microsoft Foundry ที่ไม่ได้เลิกใช้งานแล้วคือ **โมเดล reasoning** (ตระกูล GPT-5 และ o-series) ซึ่ง **ไม่รองรับ `temperature` หรือ `top_p`** (และไม่รองรับ `max_tokens` ด้วย ให้ใช้ `max_output_tokens` แทน) หากคุณส่ง `temperature` ไปยัง `gpt-5-mini` คุณจะได้รับข้อผิดพลาด "ไม่รองรับพารามิเตอร์" ดังนั้น หากต้องการลองตัวอย่าง temperature ด้านบน ให้ระบุโมเดลที่ยังรองรับการควบคุมการสุ่มตัวอย่าง เช่น โมเดล **Llama** แบบเปิดอย่าง `Llama-3.3-70B-Instruct` จาก [แค็ตตาล็อกโมเดล Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) โดยเรียกใช้ผ่านปลายทาง Foundry Models / Azure AI Inference (เช่นเดียวกับตัวอย่าง `githubmodels-*`) สำหรับโมเดล reasoning อย่าง GPT-5 คุณจะกำหนดแนวทางผลลัพธ์ด้วยวิธีอื่น:
  - **การปรับแต่งพรอมป์ต์** - คำสั่งที่ชัดเจน ตัวอย่าง และผลลัพธ์ที่มีโครงสร้าง (ดูบทเรียน [04 - การปรับแต่งพรอมป์ต์](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) จะทำหน้าที่แทนการปรับค่าควบคุมการสุ่มตัวอย่างที่เคยใช้
  - **การควบคุมการใช้เหตุผล** - พารามิเตอร์อย่างระดับความพยายาม/ความละเอียดในการให้เหตุผล ใช้แลกเปลี่ยนความลึกของการให้เหตุผลกับเวลาแฝงและค่าใช้จ่าย

สรุปคือ `temperature`/`top_p` ยังคงใช้ได้กับโมเดลหลายประเภท (Llama, Mistral, Phi และตระกูล GPT-4.x แม้ว่า GPT-4.x กำลังจะเลิกใช้งาน) แต่แนวทางที่กำลังมุ่งไปคือการปรับแต่งพรอมป์ต์และการควบคุมการใช้เหตุผลสำหรับโมเดล reasoning อย่าง GPT-5

## งานที่ได้รับมอบหมาย

สำหรับงานนี้ คุณสามารถเลือกได้ว่าจะสร้างอะไร

ต่อไปนี้คือข้อเสนอแนะบางส่วน:

- ปรับแต่งแอปสร้างสูตรอาหารเพื่อให้ดียิ่งขึ้น ลองใช้ค่า temperature และพรอมป์ต์ต่างๆ เพื่อดูว่าคุณจะสร้างอะไรได้บ้าง
- สร้าง "เพื่อนช่วยเรียน" แอปนี้ควรตอบคำถามเกี่ยวกับหัวข้อต่างๆ ได้ เช่น Python คุณอาจใช้พรอมป์ต์อย่าง "หัวข้อหนึ่งใน Python คืออะไร" หรืออาจใช้พรอมป์ต์ที่บอกว่า "แสดงโค้ดสำหรับหัวข้อหนึ่ง" เป็นต้น
- บอตประวัติศาสตร์ ทำให้ประวัติศาสตร์มีชีวิตขึ้นมา โดยสั่งให้บอตสวมบทบาทเป็นบุคคลในประวัติศาสตร์ที่เลือก แล้วถามคำถามเกี่ยวกับชีวิตและยุคสมัยของบุคคลนั้น

## เฉลย

### เพื่อนช่วยเรียน

ด้านล่างนี้คือพรอมป์ต์เริ่มต้น ลองดูว่าคุณจะนำไปใช้และปรับแต่งตามต้องการได้อย่างไร

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### บอตประวัติศาสตร์

ต่อไปนี้คือตัวอย่างพรอมป์ต์ที่คุณนำไปใช้ได้:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## ทดสอบความรู้

แนวคิดเรื่อง temperature ทำอะไรได้บ้าง

1. ควบคุมว่าผลลัพธ์จะสุ่มมากน้อยเพียงใด
1. ควบคุมว่าคำตอบจะยาวมากน้อยเพียงใด
1. ควบคุมว่าจะใช้โทเค็นกี่ตัว

## 🚀 ความท้าทาย

ขณะทำงานที่ได้รับมอบหมาย ให้ลองปรับค่า temperature โดยตั้งเป็น 0, 0.5 และ 1 โปรดจำไว้ว่า 0 มีความหลากหลายน้อยที่สุด และ 1 มีความหลากหลายมากที่สุด ค่าใดเหมาะกับแอปของคุณที่สุด

## ยอดเยี่ยม! เรียนรู้ต่อ

หลังจากเรียนบทเรียนนี้จบแล้ว ลองดู [ชุดการเรียนรู้ Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ของเรา เพื่อพัฒนาความรู้ด้าน Generative AI ของคุณต่อไป!

ไปที่บทเรียน 7 ซึ่งเราจะดูวิธี [สร้างแอปแชต](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->