# การสร้างแอปพลิเคชันสร้างภาพ

[![การสร้างแอปพลิเคชันสร้างภาพ](../../../translated_images/th/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLMs มีความสามารถมากกว่าการสร้างข้อความ คุณยังสามารถสร้างภาพจากคำอธิบายข้อความได้ ภาพในรูปแบบนี้มีประโยชน์ในหลากหลายสาขา เช่น MedTech สถาปัตยกรรม การท่องเที่ยว การพัฒนาเกม การตลาด และอื่น ๆ ในบทเรียนนี้เราจะมาดูโมเดล **GPT Image** ในปัจจุบันและสร้างแอปพลิเคชันสร้างภาพ

## บทนำ

การสร้างภาพจะช่วยให้คุณเปลี่ยนคำสั่งภาษาธรรมชาติเป็นภาพได้ ในบทเรียนนี้เราจะใช้โมเดลตระกูล **`gpt-image`** จาก OpenAI - เจเนอเรชันปัจจุบันของโมเดลภาพที่มีอยู่ใน **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** และแพลตฟอร์ม OpenAI โมเดลเหล่านี้มาแทนที่โมเดล DALL·E รุ่นเก่า (DALL·E 2/3 เป็นของเก่า)

ตลอดบทเรียน เราจะใช้บริษัทสมมติชื่อ **Edu4All** ที่สร้างเครื่องมือการเรียนรู้ ทีมงานต้องการสร้างภาพประกอบสำหรับงานมอบหมายและเอกสารการศึกษา

## เป้าหมายการเรียนรู้

เมื่อจบบทเรียนนี้ คุณจะสามารถ:

- อธิบายว่าการสร้างภาพคืออะไรและมีประโยชน์ในด้านใดบ้าง
- เข้าใจตระกูลโมเดล `gpt-image` และความแตกต่างจากโมเดล DALL·E เก่า
- สร้างแอปพลิเคชันสร้างภาพใน Python (และ TypeScript / .NET)
- แก้ไขภาพและใช้มาตรการรักษาความปลอดภัยด้วย metaprompts

## การสร้างภาพคืออะไร?

โมเดลการสร้างภาพสร้างภาพจากคำสั่งข้อความ โมเดลสมัยใหม่เช่น `gpt-image` ใช้เทคนิค transformer + diffusion: โมเดลจะเรียนรู้ความสัมพันธ์ระหว่างข้อความกับภาพในระหว่างการฝึก จากนั้นเมื่อได้รับคำสั่ง จะทำการ "ลดเสียงรบกวน" จากสัญญาณสุ่มทีละน้อยจนออกมาเป็นภาพตรงตามคำอธิบาย

โมเดลภาพสองตระกูลที่รู้จักกันดีได้แก่:

- **`gpt-image` (OpenAI)** - เจเนอเรชันปัจจุบัน ใช้ในบทเรียนนี้ รองรับการสร้างภาพจากข้อความและแก้ไขภาพ (วาดเติมส่วนที่มีมาสก์)
- **Midjourney** - โมเดลของบุคคลที่สามยอดนิยม พร้อมบริการและเวิร์กโฟลว์บน Discord

> โมเดลภาพ OpenAI รุ่นเก่า - **DALL·E 2** และ **DALL·E 3** - เป็นรุ่นเก่า DALL·E 3 ไม่สามารถใช้งานใหม่ได้อีกต่อไป และฟีเจอร์เช่น `create_variation` มีใน DALL·E 2 เท่านั้น ให้ใช้โมเดล `gpt-image` สำหรับแอปใหม่

### ควรใช้โมเดล `gpt-image` รุ่นใด?

**ทบทวนวงจรการใช้งาน, 11 ธันวาคม 2026:** ตอนนี้ตัวอย่าง Python และ TypeScript ใช้ **`gpt-image-2.5-flare`**, โดยใช้รูปแบบคำขอสำหรับการสร้างและแก้ไขที่อธิบายไว้ด้านล่าง Flare เป็นตัวเลือกสร้างภาพที่รวดเร็วสำหรับการใช้งานทั่วไป เราใช้คุณภาพระดับปานกลางแทนการตั้งค่าระดับสูงสุดที่มีค่าใช้จ่ายมากกว่า การย้ายระบบนี้ช่วยขจัดการปิดให้บริการของ OpenAI โดยตรง `gpt-image-2` แต่ก็ไม่ได้ **รับประกันว่าจะไม่มีการเลิกใช้งานจนถึงวันที่ 11 มิถุนายน 2027**. Azure และ OpenAI โดยตรงมีกำหนดการที่แตกต่างกัน

| โมเดล | หมายเหตุ |
| --- | --- |
| **`gpt-image-2.5-flare`** | ตัวเลือกตัวอย่างใหม่ กำหนดการทั่วไปของ Azure ระบุเวอร์ชัน `2026-09-09`, GA และวันยุติการให้บริการคือ 9 กันยายน 2027; เอกสารอ้างอิง Images API ระบุสแนปชอต `2026-09-08`. ตรวจสอบเวอร์ชันและ SKU ที่จะนำไปใช้งานจริง แทนที่จะถือว่าวันที่เหล่านั้นใช้แทนกันได้ Direct OpenAI ใช้สแนปชอต `gpt-image-2.5-flare-2026-09-08`โดยกำหนดการที่ตรวจสอบยังไม่มีประกาศปิดให้บริการ ทั้งนี้ไม่ได้เป็นการรับประกันว่าจะให้บริการต่อไปอย่างน้อยหกเดือน |
| `gpt-image-2` | ตัวเลือกตัวอย่างก่อนหน้า เวอร์ชัน Azure `2026-04-21` จะยุติการให้บริการในวันที่ 21 ตุลาคม 2027 ส่วน Direct OpenAI เลิกใช้งานแล้ว และจะปิดให้บริการในวันที่ 10 กุมภาพันธ์ 2027 |
| `gpt-image-2.5-sunburst` | อีกหนึ่งตัวเลือก Azure ที่ GA ตามกำหนดการ ไม่จำเป็นสำหรับแบบฝึกหัดนี้ โปรดประเมินค่าใช้จ่ายและคุณภาพก่อนเปลี่ยนไปใช้ |
| `gpt-image-1.5` | Azure จะยุติการให้บริการในวันที่ 16 มิถุนายน 2027 ซึ่งเลยวันตัดยอดเพียงห้าวัน ไม่ใช่การรับประกันว่าจะไม่เลิกใช้งาน ส่วน Direct OpenAI ปิดให้บริการไปแล้วเมื่อวันที่ 1 ธันวาคม 2026 |
| `gpt-image-1-mini` | Azure จะยุติการให้บริการในวันที่ 7 เมษายน 2027 ส่วน Direct OpenAI ปิดให้บริการไปแล้วเมื่อวันที่ 1 ธันวาคม 2026 ไม่ใช่ตัวเลือกทดแทนสำหรับช่วงเวลานี้ |
| `gpt-image-1` | ข้อเสนอ Azure รุ่นพรีวิวสิ้นสุดการให้บริการเมื่อวันที่ 28 ตุลาคม 2026 ห้ามนำไปใช้งาน |

Azure จัดทำเอกสารเกี่ยวกับ Flare บน v1 [เอ็นด์พอยต์ generation](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) และ [เอ็นด์พอยต์ editing](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). ทั้งสองรองรับ `1024x1024`, `quality="medium"` และ `output_format="png"` และส่งคืนข้อมูลภาพแบบ base64 อย่าส่ง `response_format` พารามิเตอร์ [การ์ดโมเดล OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) ยืนยันว่ารองรับการสร้าง การแก้ไข และ inpainting สำหรับสแนปช็อต OpenAI โดยตรง

ก่อนจัดเตรียมระบบ ให้ทำ [การทบทวนวงจรชีวิตของผู้ให้บริการ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), ซึ่งรวมถึงวันที่เลิกใช้สำหรับลูกค้าใหม่ ความพร้อมให้บริการในแต่ละภูมิภาค และค่าใช้จ่าย รูปแบบ API ได้รับการตรวจสอบกับเอกสารและการทดสอบแบบออฟไลน์ ไม่ใช่การติดตั้งอิมเมจจริง

**ห้องปฏิบัติการสดยังคงถูกระงับในช่วงเวลาตรวจสอบนี้.** ไม่พบรายการ Flare
ในแค็ตตาล็อกระดับภูมิภาคของทรัพยากรทดสอบที่ตรวจสอบ และไม่มีโมเดลสร้างภาพใด
ถูกนำไปใช้งาน นโยบายด้านภาพของ OpenAI โดยตรงกำหนดระยะเวลาแจ้งล่วงหน้าขั้นต่ำสามเดือนสำหรับการเลิกใช้งาน
ไม่ใช่หกเดือน คำแนะนำด้านล่างนี้ยังคงแบบฝึกหัดการสร้างและ
แก้ไขภาพไว้สำหรับการนำไปใช้งานที่ได้รับอนุมัติแยกต่างหาก ทั้งไบต์ PNG จำลอง
และการสร้างข้อความด้วย Foundry Local ไม่ได้ยืนยันห้องปฏิบัติการด้านภาพนี้

> **สำคัญ:** โมเดล `gpt-image` จะส่งคืนภาพที่สร้างเป็น **base64** (`b64_json`) ไม่ใช่ URL โค้ดของคุณต้องถอดรหัสสตริง base64 เป็นไบต์และบันทึกไว้ - ไม่มี URL ภาพให้ดาวน์โหลด

## การตั้งค่า

คุณสามารถรันตัวอย่างกับ **Azure OpenAI บน Microsoft Foundry** (ตัวอย่าง `aoai-*`) หรือ **แพลตฟอร์ม OpenAI** (ตัวอย่าง `oai-*`)

### 1. สร้างและปรับใช้โมเดล

สำหรับ Azure ให้เลือก `gpt-image-2.5-flare` deployment หลังจากตรวจสอบเวอร์ชันที่แน่นอน ภูมิภาค และวงจรการใช้งานด้านบนแล้ว ใช้ [คู่มือการสร้างทรัพยากร](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) หากคุณยังไม่มีทรัพยากรที่เข้ากันได้ สำหรับ OpenAI โดยตรง ให้ยืนยันว่าคุณมีสิทธิ์เข้าถึง `gpt-image-2.5-flare-2026-09-08`. คำขอสร้างภาพมีค่าใช้จ่าย โดยสคริปต์ OpenAI โดยตรงจะส่งคำขอสร้างภาพหนึ่งครั้งและคำขอแก้ไขภาพหนึ่งครั้ง

### 2. กำหนดค่า `.env` ของคุณ

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

ค้นหาค่าเหล่านี้ได้ที่ **การปรับใช้** หน้าของทรัพยากรของคุณใน [พอร์ทัล Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). แยกการปรับใช้รูปภาพออกจาก `AZURE_OPENAI_DEPLOYMENT`, ซึ่งบทเรียนอื่นใช้สำหรับข้อความ สคริปต์ Azure แบบสแตนด์อโลนและแอป TypeScript ยังคงยอมรับตัวแปรเดิมเป็นทางเลือกสำรองสำหรับการตั้งค่าที่ใช้เฉพาะรูปภาพอยู่แล้ว

สำหรับการใช้งาน OpenAI โดยตรง ให้ตั้งค่า `OPENAI_API_KEY`. สคริปต์ใช้ Flare snapshot ที่ระบุวันที่เป็นค่าเริ่มต้น ให้ตั้งค่า `OPENAI_IMAGE_MODEL` เฉพาะเมื่อต้องการเลือกโมเดลภาพอื่นที่เข้ากันได้และผ่านการตรวจสอบวงจรชีวิตโดยเจตนาเท่านั้น

### 3. ติดตั้งไลบรารี

สร้างไฟล์ `requirements.txt`:

```text
python-dotenv
openai
pillow
```

จากนั้นสร้างและเปิดใช้งานสภาพแวดล้อมเสมือนและติดตั้ง:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## สร้างแอป

สร้างไฟล์ `app.py` ด้วยโค้ดต่อไปนี้ มันจะสร้างภาพและบันทึกเป็นไฟล์ PNG

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

รันด้วยคำสั่ง `python app.py` คุณจะได้ไฟล์ PNG บันทึกอยู่ในโฟลเดอร์ `images/`

> ทุกครั้งที่เรียก `images.generate` จะได้ภาพที่แตกต่างกันสำหรับคำสั่งเดียวกัน - โมเดลภาพไม่มีพารามิเตอร์ `temperature` (เป็นการควบคุมสำหรับการสร้างข้อความ) หากต้องการภาพหลากหลายให้เรียก API ซ้ำ ๆ หากต้องการลดความหลากหลาย ให้กำหนดคำสั่งให้เจาะจงมากขึ้น

## การแก้ไขภาพ

`gpt-image` โมเดลสามารถ **แก้ไข** รูปภาพที่มีอยู่: ระบุรูปภาพและเลือกใช้ **มาสก์** (ซึ่งระบุพื้นที่ที่ต้องการเปลี่ยน), และพรอมป์ต์ที่อธิบายการเปลี่ยนแปลง เช่นเดียวกับการสร้างรูปภาพ ผลลัพธ์จากการแก้ไขจะส่งคืนเป็นข้อมูล base64 มาสก์ต้องเป็นไฟล์ PNG ที่มีขนาดเล็กกว่า 4 MB มีขนาดเท่ากับรูปภาพอินพุต และใช้พิกเซลโปร่งใสในพื้นที่ที่ต้องการเปลี่ยน

เรียกใช้ตัวอย่างนี้จากไดเรกทอรีบทเรียนเพื่อใช้รูปภาพเลานจ์และมาสก์ที่ตรงกันใน `images/`. ตัวอย่างนี้ใช้ไคลเอ็นต์และการปรับใช้แบบเดียวกับตัวอย่างการสร้าง ใช้ `images.edit`, ไม่ใช่ DALL-E ที่เลิกใช้แล้ว `images.create_variation` โอเปอเรชัน.

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/th/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/th/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/th/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## การตั้งขอบเขตด้วย metaprompts

เมื่อคุณสามารถสร้างภาพได้แล้ว คุณต้องมีแนวทางป้องกันเพื่อไม่ให้แอปของคุณสร้างเนื้อหาที่ไม่ปลอดภัยหรือไม่เหมาะสม **metaprompt** คือข้อความที่คุณเพิ่มไปข้างหน้าคำสั่งของผู้ใช้เพื่อจำกัดผลลัพธ์ของโมเดล

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# ส่ง `prompt` ไปยัง client.images.generate(...)
```

ภาพทุกภาพจะถูกสร้างภายในขอบเขตที่ metaprompt กำหนด รวมกับตัวกรองเนื้อหาที่ฝังอยู่ใน Microsoft Foundry เพื่อป้องกันในหลายชั้น

## งานมอบหมาย - ให้โอกาสนักเรียน

นักเรียน Edu4All ต้องการภาพสำหรับการประเมิน สร้างแอปที่สร้างภาพของ **อนุสาวรีย์** (เลือกอนุสาวรีย์ได้ตามสะดวก) ในบริบทที่สร้างสรรค์ต่าง ๆ - เช่นแลนด์มาร์คชื่อดังตอนพระอาทิตย์ตกพร้อมเด็กคนหนึ่งชมวิว

ลองทำเอง จากนั้นเปรียบเทียบกับโซลูชันตัวอย่าง:

- **Python (Azure) โซลูชัน:** เปรียบเทียบผลงานของคุณกับ [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) แอป:** ดูตัวอย่างการสร้างฉบับเต็มได้ใน [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) แอป:** ดูตัวอย่าง OpenAI โดยตรงได้ใน [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) แอป:** สำรวจ [โปรเจกต์สร้างภาพ](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) โน้ตบุ๊ก:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) ยังคงใช้เส้นทาง SDK แบบเดิม สัญญาคำขอ Flare และรันไทม์ยังต้องได้รับการตรวจสอบ สำหรับการย้ายระบบนี้ ให้ใช้ตัวอย่าง v1 ใน Python หรือ TypeScript

สำหรับการฝึกปฏิบัติตามคำแนะนำ ให้ทำตามโน้ตบุ๊กใน [โฟลเดอร์ Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` สำหรับ Azure หรือ `oai-assignment.ipynb` สำหรับ OpenAI

## ทำได้ดีมาก! เรียนรู้ต่อไป

หลังจากจบบทเรียนนี้แล้ว อย่าลืมดูที่ [คอลเลกชันการเรียนรู้ Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) เพื่อพัฒนาความรู้ด้าน Generative AI ของคุณต่อไป!

ไปที่บทเรียน 10 เพื่อเรียนรู้ต่อได้เลย

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->