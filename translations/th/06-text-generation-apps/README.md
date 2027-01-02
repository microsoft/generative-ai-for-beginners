# การสร้างแอปสร้างข้อความ

[![การสร้างแอปสร้างข้อความ](../../../translated_images/th/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(คลิกภาพด้านบนเพื่อดูวิดีโอของบทเรียนนี้)_

จากเนื้อหาที่เรียนมาจนถึงตอนนี้ คุณได้เห็นแนวคิดหลักต่าง ๆ เช่น พรอมต์ และศาสตร์ที่เรียกว่า "วิศวกรรมพรอมต์" เครื่องมือหลายอย่างที่คุณใช้งานได้ เช่น ChatGPT, Office 365, Microsoft Power Platform และอื่น ๆ รองรับการใช้พรอมต์เพื่อช่วยให้คุณทำสิ่งต่าง ๆ ได้สำเร็จ

หากต้องการเพิ่มประสบการณ์ดังกล่าวลงในแอป คุณต้องเข้าใจแนวคิดต่าง ๆ เช่น พรอมต์ การสร้างข้อความตอบกลับ และเลือกไลบรารีที่จะใช้ทำงานด้วย ซึ่งเป็นสิ่งที่คุณจะได้เรียนรู้ในบทนี้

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

โดยปกติ เมื่อคุณสร้างแอป แอปจะมีอินเทอร์เฟซบางประเภท เช่น ต่อไปนี้:

- ทำงานตามคำสั่ง แอปคอนโซลเป็นแอปทั่วไปที่ให้คุณพิมพ์คำสั่ง แล้วแอปจะทำงานตามคำสั่งนั้น ตัวอย่างเช่น `git` เป็นแอปที่ทำงานตามคำสั่ง
- ส่วนติดต่อผู้ใช้ (UI)แอปบางตัวมีส่วนติดต่อผู้ใช้แบบกราฟิก (GUI) ซึ่งคุณสามารถคลิกปุ่ม ป้อนข้อความ เลือกตัวเลือก และอื่น ๆ ได้

### แอปคอนโซลและแอปที่มีส่วนติดต่อผู้ใช้มีข้อจำกัด

ลองเปรียบเทียบกับแอปที่ทำงานตามคำสั่ง ซึ่งคุณต้องพิมพ์คำสั่ง:

- **มีข้อจำกัด**. คุณไม่สามารถพิมพ์คำสั่งใด ๆ ก็ได้ แต่พิมพ์ได้เฉพาะคำสั่งที่แอปรองรับเท่านั้น
- **จำกัดเฉพาะภาษา**. แอปบางตัวรองรับหลายภาษา แต่โดยค่าเริ่มต้นแล้วแอปจะสร้างขึ้นสำหรับภาษาใดภาษาหนึ่งโดยเฉพาะ แม้ว่าคุณจะเพิ่มการรองรับภาษาอื่นได้ก็ตาม

### ประโยชน์ของแอปสร้างข้อความ

แล้วแอปสร้างข้อความแตกต่างอย่างไร

ในแอปสร้างข้อความ คุณมีความยืดหยุ่นมากขึ้น โดยไม่จำกัดอยู่กับชุดคำสั่งหรือภาษาป้อนข้อมูลเฉพาะ แต่คุณสามารถใช้ภาษาธรรมชาติเพื่อโต้ตอบกับแอปได้ อีกประโยชน์หนึ่งคือ คุณกำลังโต้ตอบกับแหล่งข้อมูลที่ได้รับการฝึกด้วยคลังข้อมูลขนาดใหญ่ ขณะที่แอปแบบดั้งเดิมอาจมีข้อจำกัดจากข้อมูลในฐานข้อมูล

### ฉันสร้างอะไรได้บ้างด้วยแอปสร้างข้อความ

คุณสามารถสร้างสิ่งต่าง ๆ ได้มากมาย ตัวอย่างเช่น:

- **แชตบอต**. แชตบอตที่ตอบคำถามเกี่ยวกับหัวข้อต่าง ๆ เช่น บริษัทและผลิตภัณฑ์ของคุณ อาจเหมาะกับการใช้งานนี้
- **ผู้ช่วย**. LLM เก่งในงานต่าง ๆ เช่น การสรุปข้อความ การดึงข้อมูลเชิงลึกจากข้อความ การสร้างข้อความอย่างประวัติย่อ และอื่น ๆ
- **ผู้ช่วยเขียนโค้ด**. คุณสามารถสร้างผู้ช่วยเขียนโค้ดที่ช่วยคุณเขียนโค้ดได้ ทั้งนี้ขึ้นอยู่กับโมเดลภาษาที่คุณใช้ ตัวอย่างเช่น คุณสามารถใช้ผลิตภัณฑ์อย่าง GitHub Copilot รวมถึง ChatGPT เพื่อช่วยเขียนโค้ดได้

## ฉันจะเริ่มต้นได้อย่างไร

คุณต้องหาวิธีเชื่อมต่อกับ LLM ซึ่งโดยทั่วไปทำได้สองแนวทางดังนี้:

- ใช้ API โดยสร้างคำขอเว็บที่มีพรอมต์ของคุณ แล้วรับข้อความที่สร้างขึ้นกลับมา
- ใช้ไลบรารี ไลบรารีช่วยห่อหุ้มการเรียก API และทำให้ใช้งานได้ง่ายขึ้น

สำหรับ Microsoft Foundry ให้ทำตามขั้นตอน [การตั้งค่าผู้ให้บริการและวงจรการใช้งาน](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
ก่อนปรับใช้ ส่วน [ตัวอย่างสูตรอาหารแบบ Python แบบสแตนด์อโลน](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
รองรับการใช้คีย์ทรัพยากรที่ได้รับอนุญาต หรือ [การรับรองความถูกต้องแบบไม่ใช้คีย์ด้วย Microsoft Entra ID](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
การสลับวิธีการรับรองความถูกต้องนี้มีผลกับสคริปต์นี้เท่านั้น ส่วนโน้ตบุ๊กและตัวอย่าง
TypeScript ยังคงใช้การตั้งค่าแบบใช้คีย์ตามที่ระบุไว้ในเอกสาร

## ไลบรารี/SDK

มีไลบรารียอดนิยมอยู่หลายตัวสำหรับทำงานกับ LLM เช่น:

- **openai**, ไลบรารีนี้ช่วยให้เชื่อมต่อกับโมเดลและส่งพรอมต์ได้ง่าย

นอกจากนี้ยังมีไลบรารีที่ทำงานในระดับสูงกว่า เช่น:

- **Langchain**. Langchain เป็นที่รู้จักอย่างแพร่หลายและรองรับ Python
- **Semantic Kernel**. Semantic Kernel เป็นไลบรารีจาก Microsoft ที่รองรับภาษา C#, Python และ Java

## สร้างแอปแรกโดยใช้ openai

มาดูกันว่าเราจะสร้างแอปแรกได้อย่างไร ต้องใช้ไลบรารีอะไร และต้องเตรียมอะไรบ้าง

### ติดตั้ง openai

มีไลบรารีมากมายสำหรับโต้ตอบกับ OpenAI หรือ Azure OpenAI นอกจากนี้ยังสามารถใช้ภาษาการเขียนโปรแกรมได้หลายภาษา เช่น C#, Python, JavaScript, Java และอื่น ๆ เราเลือกใช้ `openai` ไลบรารี Python ดังนั้นเราจะใช้ `pip` เพื่อติดตั้งไลบรารี

```bash
pip install openai
```

### สร้างทรัพยากร

คุณต้องทำตามขั้นตอนต่อไปนี้:

- สร้างบัญชี Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- ขอสิทธิ์เข้าถึง Azure OpenAI ไปที่ [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) แล้วส่งคำขอเข้าถึง

  > [!NOTE]
  > ณ เวลาที่เขียน คุณต้องยื่นคำขอเพื่อเข้าถึง Azure OpenAI

- ติดตั้ง Python <https://www.python.org/>
- สร้างทรัพยากร Azure OpenAI Service แล้ว ดูคำแนะนำนี้เพื่อเรียนรู้วิธี [สร้างทรัพยากร](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### ค้นหาคีย์ API และตำแหน่งข้อมูล

ในขั้นตอนนี้ คุณต้องแจ้งให้ไลบรารี `openai` ทราบว่าจะใช้คีย์ API ใด หากต้องการค้นหาคีย์ API ให้ไปที่ส่วน "Keys and Endpoint" ของทรัพยากร Azure OpenAI แล้วคัดลอกค่า "Key 1"

![บานหน้าต่างทรัพยากร Keys and Endpoint ใน Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

เมื่อคัดลอกข้อมูลนี้แล้ว เรามากำหนดค่าให้ไลบรารีใช้งานข้อมูลดังกล่าวกัน

> [!NOTE]
> ควรแยกคีย์ API ออกจากโค้ด คุณทำได้โดยใช้ตัวแปรสภาพแวดล้อม
>
> - กำหนดตัวแปรสภาพแวดล้อม `OPENAI_API_KEY` ให้มีค่าเป็นคีย์ API ของคุณ
>   `export OPENAI_API_KEY='sk-...'`

### ตั้งค่าการกำหนดค่า Azure

หากคุณใช้ Azure OpenAI (ซึ่งปัจจุบันเป็นส่วนหนึ่งของ Microsoft Foundry)ต่อไปนี้คือวิธีตั้งค่าการกำหนดค่า เราใช้ `OpenAI` ไคลเอนต์มาตรฐานที่ชี้ไปยัง `/openai/v1/` ตำแหน่งข้อมูล Azure OpenAI ซึ่งทำงานร่วมกับ Responses API ได้และไม่ต้องใช้ `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

โค้ดด้านบนกำหนดค่าสิ่งต่อไปนี้:

- `api_key`, นี่คือคีย์ API ของคุณ ซึ่งหาได้จาก Azure Portal หรือพอร์ทัล Microsoft Foundry
- `base_url`, นี่คือตำแหน่งข้อมูลทรัพยากร Foundry ของคุณ โดยเพิ่ม `/openai/v1/` ต่อท้าย ตำแหน่งข้อมูล v1 แบบเสถียรนี้ใช้ได้ทั้งกับ OpenAI และ Azure OpenAI โดยไม่ต้องมีการจัดการ `api_version` .

> [!NOTE] > `os.environ` อ่านตัวแปรสภาพแวดล้อม คุณสามารถใช้เพื่ออ่านตัวแปรสภาพแวดล้อม เช่น `AZURE_OPENAI_API_KEY` และ `AZURE_OPENAI_ENDPOINT`กำหนดตัวแปรสภาพแวดล้อมเหล่านี้ในเทอร์มินัล หรือใช้ไลบรารีอย่าง `dotenv`.

## สร้างข้อความ

วิธีสร้างข้อความคือใช้ Responses API ผ่านเมธอด `responses.create` ต่อไปนี้เป็นตัวอย่าง:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

ในโค้ดด้านบน เราสร้างการตอบกลับและส่งโมเดลที่ต้องการใช้พร้อมกับพรอมต์ จากนั้นพิมพ์ข้อความที่สร้างขึ้นผ่าน `response.output_text`.

### การสนทนาหลายรอบ

Responses API เหมาะสำหรับทั้งการสร้างข้อความแบบรอบเดียวและแชตบอตแบบหลายรอบ โดยคุณส่งรายการข้อความใน `input` เพื่อสร้างบทสนทนาต่อเนื่อง:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

เราจะกล่าวถึงฟังก์ชันการทำงานนี้เพิ่มเติมในบทถัดไป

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
   > ค้นหาคีย์ Azure OpenAI โดยไปที่ [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) แล้วค้นหา `Open AI` จากนั้นเลือก `Open AI resource` แล้วเลือก `Keys and Endpoint` และคัดลอกค่า `Key 1` ดังกล่าว

1. สร้างไฟล์ _app.py_ แล้วใส่โค้ดต่อไปนี้ลงในไฟล์:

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
   > หากคุณใช้ OpenAI แบบปกติ (ไม่ใช่ Azure)ให้ใช้ `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (โดยไม่ต้องใช้ `base_url`) และส่งชื่อโมเดล เช่น `gpt-6-luna` แทนชื่อการปรับใช้ ตรวจสอบ [การตรวจสอบวงจรการใช้งานเฉพาะผู้ให้บริการ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)เนื่องจาก Azure และ OpenAI โดยตรงมีกำหนดการแตกต่างกัน

   คุณควรเห็นผลลัพธ์ลักษณะต่อไปนี้:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## พรอมต์ประเภทต่าง ๆ สำหรับงานที่แตกต่างกัน

ตอนนี้คุณได้เห็นวิธีสร้างข้อความโดยใช้พรอมต์แล้ว และยังมีโปรแกรมที่ทำงานได้ ซึ่งคุณสามารถแก้ไขเพื่อสร้างข้อความประเภทต่าง ๆ ได้

พรอมต์ใช้ทำงานได้หลากหลายประเภท ตัวอย่างเช่น:

- **สร้างข้อความประเภทต่าง ๆ**. ตัวอย่างเช่น คุณสามารถสร้างบทกวี คำถามสำหรับแบบทดสอบ และอื่น ๆ
- **ค้นหาข้อมูล**. คุณสามารถใช้พรอมต์เพื่อค้นหาข้อมูลได้ เช่น ตัวอย่างต่อไปนี้ 'CORS ในการพัฒนาเว็บหมายถึงอะไร'
- **สร้างโค้ด**. คุณสามารถใช้พรอมต์เพื่อสร้างโค้ดได้ เช่น สร้างนิพจน์ทั่วไปสำหรับตรวจสอบความถูกต้องของอีเมล หรือจะให้สร้างโปรแกรมทั้งโปรแกรม เช่น เว็บแอป ก็ได้

## กรณีใช้งานที่นำไปใช้ได้จริงมากขึ้น: เครื่องมือสร้างสูตรอาหาร

ลองนึกภาพว่าคุณมีวัตถุดิบอยู่ที่บ้านและต้องการทำอาหารสักอย่าง คุณจึงต้องมีสูตรอาหาร วิธีหนึ่งในการค้นหาสูตรอาหารคือใช้เครื่องมือค้นหา หรือจะใช้ LLM ก็ได้

คุณอาจเขียนพรอมต์ได้ดังนี้:

> "ขอสูตรอาหาร 5 สูตรสำหรับเมนูที่ใช้วัตถุดิบต่อไปนี้: ไก่ มันฝรั่ง และแครอต สำหรับแต่ละสูตร โปรดระบุวัตถุดิบทั้งหมดที่ใช้"

จากพรอมต์ข้างต้น คุณอาจได้รับคำตอบคล้ายกับตัวอย่างต่อไปนี้:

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

ผลลัพธ์นี้ยอดเยี่ยม ฉันรู้แล้วว่าจะทำอะไรกิน ต่อไปนี้คือสิ่งที่อาจปรับปรุงให้ดีขึ้นได้:

- กรองวัตถุดิบที่ฉันไม่ชอบหรือแพ้ออก
- สร้างรายการซื้อของ เผื่อฉันมีวัตถุดิบที่บ้านไม่ครบ

สำหรับกรณีข้างต้น เรามาเพิ่มพรอมต์อีกหนึ่งรายการ:

> "โปรดนำสูตรอาหารที่มีกระเทียมออก เพราะฉันแพ้กระเทียม และแทนที่ด้วยอย่างอื่น นอกจากนี้ โปรดจัดทำรายการซื้อของสำหรับสูตรอาหาร โดยคำนึงว่าฉันมีไก่ มันฝรั่ง และแครอตอยู่ที่บ้านแล้ว"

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

นี่คือสูตรอาหารทั้งห้าสูตรของคุณ โดยไม่มีการกล่าวถึงกระเทียม และยังมีรายการซื้อของที่คำนึงถึงวัตถุดิบที่คุณมีอยู่แล้วที่บ้านด้วย

## แบบฝึกหัด - สร้างเครื่องมือสร้างสูตรอาหาร

เมื่อได้ลองจำลองสถานการณ์แล้ว เรามาเขียนโค้ดให้ทำงานตามสถานการณ์ที่สาธิตกัน ทำตามขั้นตอนต่อไปนี้:

1. ใช้ไฟล์ _app.py_ ที่มีอยู่เป็นจุดเริ่มต้น
1. ค้นหาตัวแปร `prompt` แล้วเปลี่ยนโค้ดเป็นดังนี้:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   หากเรียกใช้โค้ดตอนนี้ คุณควรเห็นผลลัพธ์คล้ายกับตัวอย่างต่อไปนี้:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > หมายเหตุ: LLM ของคุณไม่ได้ให้ผลลัพธ์แบบกำหนดแน่นอน คุณจึงอาจได้ผลลัพธ์แตกต่างกันทุกครั้งที่เรียกใช้โปรแกรม

   เยี่ยมเลย มาดูกันว่าจะปรับปรุงสิ่งต่าง ๆ ได้อย่างไร เราต้องการให้โค้ดยืดหยุ่น เพื่อให้ปรับเปลี่ยนวัตถุดิบและจำนวนสูตรอาหารได้

1. มาเปลี่ยนโค้ดดังนี้:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   เมื่อนำโค้ดไปทดลองเรียกใช้ อาจได้ผลลัพธ์ดังนี้:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### ปรับปรุงด้วยการเพิ่มตัวกรองและรายการซื้อของ

ตอนนี้เรามีแอปที่ใช้งานได้ ซึ่งสร้างสูตรอาหารได้และยืดหยุ่น เพราะรับข้อมูลจากผู้ใช้ ทั้งจำนวนสูตรอาหารและวัตถุดิบที่ใช้

หากต้องการปรับปรุงเพิ่มเติม เราต้องการเพิ่มสิ่งต่อไปนี้:

- **กรองวัตถุดิบ**. เราต้องการกรองวัตถุดิบที่เราไม่ชอบหรือแพ้ออก หากต้องการเปลี่ยนแปลงเช่นนี้ เราสามารถแก้ไขพรอมต์เดิมและเพิ่มเงื่อนไขการกรองต่อท้ายได้ดังนี้:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  ด้านบน เราเพิ่ม `{filter}` ต่อท้ายพรอมต์ และรับค่าตัวกรองจากผู้ใช้ด้วย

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

  อย่างที่เห็น สูตรอาหารที่มีนมถูกกรองออกแล้ว แต่หากคุณแพ้แลคโตส คุณอาจต้องกรองสูตรอาหารที่มีชีสออกด้วย ดังนั้นจึงจำเป็นต้องระบุให้ชัดเจน

- **สร้างรายการซื้อของ**. เราต้องการสร้างรายการซื้อของโดยคำนึงถึงสิ่งที่เรามีอยู่ที่บ้านแล้ว

  สำหรับฟังก์ชันนี้ เราอาจลองแก้ทุกอย่างด้วยพรอมต์เดียว หรือแบ่งออกเป็นสองพรอมต์ ลองใช้วิธีหลัง โดยเพิ่มพรอมต์อีกหนึ่งรายการ แต่เพื่อให้วิธีนี้ทำงานได้ เราต้องเพิ่มผลลัพธ์จากพรอมต์แรกเป็นบริบทให้พรอมต์ถัดไป

  ค้นหาส่วนของโค้ดที่พิมพ์ผลลัพธ์จากพรอมต์แรก แล้วเพิ่มโค้ดต่อไปนี้ไว้ด้านล่าง:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  โปรดทราบสิ่งต่อไปนี้:

  1. เรากำลังสร้างพรอมต์ใหม่โดยเพิ่มผลลัพธ์จากพรอมต์แรกเข้าไปในพรอมต์ใหม่:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. เราส่งคำขอใหม่ โดยคำนึงถึงจำนวนโทเค็นที่ขอไว้ในพรอมต์แรกด้วย ดังนั้นครั้งนี้เราจึงระบุว่า `max_output_tokens` มีค่าเท่ากับ 1200

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     เมื่อลองใช้โค้ดนี้ ตอนนี้เราจะได้ผลลัพธ์ดังต่อไปนี้:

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

จนถึงตอนนี้ เรามีโค้ดที่ใช้งานได้แล้ว แต่ยังมีบางอย่างที่ควรปรับเพื่อให้ดียิ่งขึ้น สิ่งที่ควรทำมีดังนี้:

- **แยกข้อมูลลับออกจากโค้ด**, เช่น คีย์ API ข้อมูลลับไม่ควรอยู่ในโค้ด แต่ควรจัดเก็บไว้ในตำแหน่งที่ปลอดภัย หากต้องการแยกข้อมูลลับออกจากโค้ด เราสามารถใช้ตัวแปรสภาพแวดล้อมและไลบรารีอย่าง `python-dotenv` เพื่อโหลดข้อมูลเหล่านั้นจากไฟล์ ตัวอย่างโค้ดจะมีลักษณะดังนี้:

  1. สร้างไฟล์ `.env` โดยมีเนื้อหาดังต่อไปนี้:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > โปรดทราบว่า สำหรับ Azure OpenAI ใน Microsoft Foundry คุณต้องตั้งค่าตัวแปรสภาพแวดล้อมต่อไปนี้แทน:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     ในโค้ด คุณสามารถโหลดตัวแปรสภาพแวดล้อมได้ดังนี้:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **ข้อควรรู้เกี่ยวกับความยาวของโทเค็น**. เราควรพิจารณาว่าต้องใช้โทเค็นกี่โทเค็นเพื่อสร้างข้อความที่ต้องการ โทเค็นมีค่าใช้จ่าย ดังนั้นหากเป็นไปได้ เราควรพยายามใช้โทเค็นอย่างประหยัด ตัวอย่างเช่น เราสามารถเขียนพรอมต์ให้ใช้โทเค็นน้อยลงได้หรือไม่

  หากต้องการเปลี่ยนจำนวนโทเค็นที่ใช้ คุณสามารถใช้ `max_output_tokens` พารามิเตอร์ ตัวอย่างเช่น หากต้องการใช้ 100 โทเค็น ให้เขียนดังนี้:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **ทดลองปรับอุณหภูมิ**. เราไม่ได้กล่าวถึงอุณหภูมิมาก่อน แต่เป็นบริบทสำคัญที่ส่งผลต่อการทำงานของโปรแกรม ยิ่งค่าอุณหภูมิสูง ผลลัพธ์ก็จะยิ่งสุ่มมากขึ้น ในทางกลับกัน ยิ่งค่าอุณหภูมิต่ำ ผลลัพธ์ก็จะยิ่งคาดเดาได้มากขึ้น ลองพิจารณาว่าคุณต้องการให้ผลลัพธ์มีความหลากหลายหรือไม่

  หากต้องการปรับอุณหภูมิ คุณสามารถใช้ `temperature` พารามิเตอร์ ตัวอย่างเช่น หากต้องการตั้งอุณหภูมิเป็น 0.5 ให้เขียนดังนี้:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > โปรดทราบว่า ยิ่งค่าใกล้ 1.0 มากเท่าใด ผลลัพธ์ก็ยิ่งหลากหลายมากขึ้นเท่านั้น

- **การสุ่มตัวอย่างขึ้นอยู่กับโมเดลและการตั้งค่าการให้เหตุผล**. ตัวอย่างเหล่านี้ใช้ `gpt-6-luna` โดยปิดการให้เหตุผลไว้ โน้ตบุ๊ก `githubmodels-*` temperature และตัวอย่าง JavaScript ใช้ Chat Completions จึงตั้งค่า `reasoning_effort="none"` และ `max_completion_tokens` แทน ตัวอย่าง `gpt-5-mini` รุ่นเก่าไม่รองรับการควบคุมการสุ่มตัวอย่างเหล่านี้ และตัวเลือก Llama แบบโฮสต์ที่เคยใช้จะเลิกให้บริการก่อนวันตัดรอบการตรวจสอบของเรา สำหรับโมเดลที่เปิดใช้การให้เหตุผล ให้ใช้:
  - **การออกแบบพรอมต์** - คำสั่งที่ชัดเจน ตัวอย่าง และรูปแบบผลลัพธ์ที่มีโครงสร้าง (ดูบทเรียน [04 - การออกแบบพรอมต์](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) ทำหน้าที่แทนการปรับพารามิเตอร์การสุ่มตัวอย่าง
  - **การควบคุมการให้เหตุผล** - พารามิเตอร์ต่าง ๆ เช่น ระดับความพยายามในการให้เหตุผล/และระดับรายละเอียดจะสร้างสมดุลระหว่างความลึกของการให้เหตุผลกับเวลาแฝงและค่าใช้จ่าย

  โปรดดู [แนวทางเกี่ยวกับพารามิเตอร์ของ GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) และ [การรองรับการให้เหตุผลของ Azure](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) ก่อนเปลี่ยนโมเดล โมเดลที่รองรับการให้เหตุผลไม่ได้หมายความว่าจะยอมรับการควบคุมการสุ่มตัวอย่างโดยอัตโนมัติ ขีดจำกัดโทเค็นที่ต่ำยังรวมโทเค็นสำหรับการให้เหตุผลด้วย ดังนั้นแบบฝึกหัดสั้น ๆ เหล่านี้จึงปิดการให้เหตุผลไว้ เพื่อให้มีพื้นที่สำหรับผลลัพธ์ที่มองเห็นได้

## งานที่มอบหมาย

สำหรับงานนี้ คุณเลือกได้ว่าจะสร้างอะไร

ต่อไปนี้คือข้อเสนอแนะบางส่วน:

- ปรับแต่งแอปสร้างสูตรอาหารเพื่อพัฒนาให้ดียิ่งขึ้น ลองเล่นกับค่าอุณหภูมิและพรอมต์ เพื่อดูว่าคุณจะสร้างอะไรได้บ้าง
- สร้าง “เพื่อนช่วยเรียน” แอปนี้ควรตอบคำถามเกี่ยวกับหัวข้อต่าง ๆ ได้ เช่น Python คุณอาจใช้พรอมต์อย่าง “หัวข้อหนึ่งใน Python คืออะไร” หรือใช้พรอมต์ที่ขอให้แสดงโค้ดสำหรับหัวข้อใดหัวข้อหนึ่ง เป็นต้น
- บอตประวัติศาสตร์ ทำให้ประวัติศาสตร์มีชีวิตขึ้นมา โดยสั่งให้บอตสวมบทบาทเป็นบุคคลในประวัติศาสตร์ แล้วถามเกี่ยวกับชีวิตและยุคสมัยของบุคคลนั้น

## เฉลย

### เพื่อนช่วยเรียน

ด้านล่างคือตัวอย่างพรอมต์เริ่มต้น ลองนำไปใช้และปรับแต่งตามที่คุณต้องการ

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### บอตประวัติศาสตร์

ต่อไปนี้คือตัวอย่างพรอมต์ที่คุณนำไปใช้ได้:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## ทดสอบความรู้

แนวคิดเรื่องอุณหภูมิมีหน้าที่อะไร

1. ควบคุมระดับความสุ่มของผลลัพธ์
1. ควบคุมขนาดของคำตอบ
1. ควบคุมจำนวนโทเค็นที่ใช้

## 🚀 ความท้าทาย

ขณะทำงานที่ได้รับมอบหมาย ลองปรับค่าอุณหภูมิเป็น 0, 0.5 และ 1 โปรดจำไว้ว่า 0 ทำให้ผลลัพธ์มีความหลากหลายน้อยที่สุด ส่วน 1 ทำให้หลากหลายที่สุด ค่าใดเหมาะกับแอปของคุณมากที่สุด

## ทำได้ดีมาก! เรียนรู้ต่อไป

หลังจากเรียนบทเรียนนี้จบแล้ว ลองดู [ชุดการเรียนรู้ Generative AI ของเรา](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) เพื่อเพิ่มพูนความรู้ด้าน Generative AI ของคุณต่อไป!

ไปที่บทเรียนที่ 7 ซึ่งเราจะมาดูวิธี [สร้างแอปแชต](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->