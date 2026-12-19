# เริ่มต้นใช้งานหลักสูตรนี้

เราตื่นเต้นมากที่คุณจะได้เริ่มหลักสูตรนี้ และได้เห็นสิ่งที่คุณจะได้รับแรงบันดาลใจให้สร้างด้วย Generative AI!

เพื่อให้คุณประสบความสำเร็จ หน้านี้จะแนะนำขั้นตอนการตั้งค่า ข้อกำหนดทางเทคนิค และช่องทางขอความช่วยเหลือหากจำเป็น

## ขั้นตอนการตั้งค่า

หากต้องการเริ่มเรียนหลักสูตรนี้ คุณจะต้องทำตามขั้นตอนต่อไปนี้

ขั้นแรก ให้เลือกว่าจะให้ **โมเดล** ของคุณทำงานที่ใด การรัน Python บนแล็ปท็อปของคุณไม่ได้ทำให้บทเรียน
ทำงานแบบออฟไลน์โดยอัตโนมัติ ตัวอย่างบนคลาวด์ยังคงส่งคำขอไปยัง
ผู้ให้บริการที่กำหนดค่าไว้ โปรดอ่าน [คู่มือผู้ให้บริการและวงจรการใช้งาน](./03-providers.md?WT.mc_id=academic-105485-koreyst)
ก่อนเลือกโมเดลหรือชำระเงินสำหรับการติดตั้งใช้งาน

| เป้าหมายของคุณ | จุดเริ่มต้น |
| --- | --- |
| ใช้โมเดลคลาวด์ของ Microsoft Foundry | ทำตาม [ขั้นตอนการตั้งค่าผู้ให้บริการคลาวด์](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal)โมเดลแต่ละรายการต้องมีการติดตั้งใช้งาน วิธีการยืนยันตัวตนที่ได้รับอนุญาต และการตรวจสอบวงจรการใช้งาน |
| ใช้ทรัพยากร Foundry ที่ปิดใช้งาน API key | ใช้ตัวอย่าง Python แบบไม่ใช้คีย์ใน [บทเรียน 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) หรือการตั้งค่าเฉพาะของบทเรียน 17 ตัวอย่างอื่นที่ใช้คีย์จำเป็นต้องปรับแก้ การลงชื่อเข้าใช้ CLI เพียงอย่างเดียวไม่ได้เปลี่ยนวิธีการยืนยันตัวตน |
| ตรวจสอบโมเดลที่ดาวน์โหลดมาบนอุปกรณ์ของคุณเอง | ทำตาม [การวินิจฉัยข้อความของ Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)นี่เป็นการตรวจสอบตัวอย่างที่เลือกทำได้ ไม่ใช่สิ่งทดแทนที่ผ่านการอนุมัติสำหรับห้องปฏิบัติการบนคลาวด์ตลอดหกเดือน ให้เรียกใช้โดยตรง ไม่ใช่ภายใน Codespaces |

### 1. Fork Repo นี้

[Fork repo ทั้งหมดนี้](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ไปยังบัญชี GitHub ของคุณเอง เพื่อให้สามารถเปลี่ยนโค้ดและทำชาเลนจ์ต่าง ๆ ได้ นอกจากนี้ คุณยังสามารถ [กดดาวให้ (🌟) repo นี้](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) เพื่อให้ค้นหา repo นี้และ repo ที่เกี่ยวข้องได้ง่ายขึ้น

### 2. สร้าง codespace

เพื่อหลีกเลี่ยงปัญหาการพึ่งพาเมื่อต้องเรียกใช้โค้ด เราขอแนะนำให้เรียกใช้หลักสูตรนี้ใน [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

ใน fork ของคุณ: **Code -> Codespaces -> New on main**

![หน้าต่างโต้ตอบที่แสดงปุ่มสำหรับสร้าง codespace](../../../translated_images/th/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 เพิ่ม secret สำหรับตัวอย่าง OpenAI

1. ไอคอนรูปเฟือง -> แถบคำสั่ง-> Codespaces : Manage user secret -> เพิ่ม secret ใหม่
2. ชื่อ OPENAI_API_KEY, วางคีย์ของคุณ แล้วคลิก Save

สำหรับ [บทเรียน 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)ให้ข้ามขั้นตอน API key นี้ ตัวอย่าง Python และ .NET ใช้การลงชื่อเข้าใช้ Microsoft Entra ID กับโปรเจกต์ Foundry ให้ทำตามการตั้งค่าการพึ่งพาและสภาพแวดล้อมเฉพาะของบทเรียน รวมถึง Python 3.12 ขึ้นไป (แนะนำ 3.14.11) หรือ .NET 8 SDK ขึ้นไป

### 3. ขั้นตอนต่อไปคืออะไร

| ฉันต้องการ…          | ไปที่…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| เริ่มบทเรียน 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ทำงานแบบออฟไลน์        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| ตั้งค่าผู้ให้บริการ LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| พบปะผู้เรียนคนอื่น ๆ | [เข้าร่วม Discord ของเรา](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## การแก้ไขปัญหา


| อาการ                                   | วิธีแก้                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| การสร้างคอนเทนเนอร์ค้าง > 10 นาที            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | เทอร์มินัลไม่เชื่อมต่อ ให้คลิก **+** ➜ *bash*                    |
| `401 Unauthorized` จาก OpenAI            | ไม่ถูกต้อง / หมดอายุแล้ว `OPENAI_API_KEY`                                |
| VS Code แสดง “Dev container mounting…”   | รีเฟรชแท็บเบราว์เซอร์—บางครั้ง Codespaces ขาดการเชื่อมต่อ   |
| ไม่มีเคอร์เนล Notebook                   | เมนู Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   ระบบที่ใช้ Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **แก้ไข `.env` ไฟล์**: เปิด `.env` ไฟล์ในโปรแกรมแก้ไขข้อความ (เช่น VS Code, Notepad++ หรือโปรแกรมแก้ไขอื่น ๆ). เพิ่มบรรทัดต่อไปนี้ลงในไฟล์ โดยแทนที่ข้อความตัวอย่างด้วยปลายทางและคีย์ Microsoft Foundry Models จริงของคุณ (ดู [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) วิธีรับข้อมูลเหล่านี้ได้ที่):

   > **หมายเหตุ:** ใช้ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) สำหรับโมเดลที่โฮสต์ไว้ [บทเรียน 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ใช้ Microsoft Entra ID แทน model API key ให้ทำตามขั้นตอนการตั้งค่าเฉพาะของบทเรียน

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **บันทึกไฟล์**: บันทึกการเปลี่ยนแปลงแล้วปิดโปรแกรมแก้ไขข้อความ

5. **ติดตั้ง `python-dotenv`**: หากยังไม่ได้ติดตั้ง คุณจะต้องติดตั้ง `python-dotenv` แพ็กเกจเพื่อโหลดตัวแปรสภาพแวดล้อมจากไฟล์ `.env` เข้าสู่แอปพลิเคชัน Python ของคุณ คุณสามารถติดตั้งได้โดยใช้ `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **โหลดตัวแปรสภาพแวดล้อมในสคริปต์ Python**: ในสคริปต์ Python ให้ใช้แพ็กเกจ `python-dotenv` เพื่อโหลดตัวแปรสภาพแวดล้อมจากไฟล์ `.env` :

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

เพียงเท่านี้! คุณสร้างไฟล์ `.env` เรียบร้อยแล้ว เพิ่มข้อมูลประจำตัว Microsoft Foundry Models และโหลดข้อมูลเหล่านั้นเข้าสู่แอปพลิเคชัน Python ของคุณ

## วิธีเรียกใช้ในเครื่องบนคอมพิวเตอร์ของคุณ

หากต้องการเรียกใช้ตัวอย่าง Python ในเครื่อง [ให้ติดตั้ง Python 3.14.11](https://www.python.org/downloads/release/python-31411/) และทำตาม [คู่มือการตั้งค่าในเครื่อง](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)Python 3.12 เป็นเวอร์ชันขั้นต่ำที่หลักสูตรกำหนด บทเรียน 17 มีการพึ่งพาของตนเอง ส่วนทางเลือก .NET ต้องใช้ .NET 8 SDK ขึ้นไป

จากนั้น หากต้องการใช้ repository คุณจะต้องโคลน repository ก่อน:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

เมื่อดาวน์โหลดไฟล์ทั้งหมดเรียบร้อยแล้ว คุณก็เริ่มต้นได้เลย!

## ขั้นตอนเพิ่มเติม (ไม่บังคับ)

### การติดตั้ง Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) เป็นตัวติดตั้งขนาดเล็กสำหรับติดตั้ง [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python และแพ็กเกจบางรายการ
Conda เป็นตัวจัดการแพ็กเกจที่ช่วยให้ตั้งค่าและสลับระหว่าง [**สภาพแวดล้อมเสมือน**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) และแพ็กเกจของ Python แต่ละชุดได้ง่าย นอกจากนี้ยังมีประโยชน์สำหรับติดตั้งแพ็กเกจที่ไม่มีใน `pip`.

คุณสามารถทำตาม [คู่มือการติดตั้ง MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) เพื่อตั้งค่าได้

เมื่อติดตั้ง Miniconda แล้ว คุณจะต้องโคลน [repository](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (หากยังไม่ได้ทำ)

ใช้ไฟล์ `.devcontainer/environment.yml` ที่ให้มา ซึ่งจะเลือกเวอร์ชัน Python ล่าสุด
3.14 ที่มีในช่องทาง `defaults` ของ Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

เวอร์ชัน Conda อาจออกตามหลัง Python.org หากต้องการใช้ Python 3.14.11 เวอร์ชันที่ตรงกันทุกประการ
ให้ทำตามตัวเลือก Python แบบติดตั้งโดยตรงใน [คู่มือการตั้งค่าในเครื่อง](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
สำหรับบทเรียนที่มีไฟล์ข้อกำหนดของตัวเอง ให้สร้างสภาพแวดล้อมแยกต่างหากและ
ติดตั้งข้อกำหนดเหล่านั้น แทนการนำชุด SDK มาปะปนกัน

เมื่อตั้งค่าเรียบร้อยแล้ว คุณสามารถสร้างสภาพแวดล้อม Conda ได้โดยเรียกใช้คำสั่งด้านล่างใน/เทอร์มินัล

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

ดู [คู่มือสภาพแวดล้อม Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) หากพบปัญหา

### การใช้ Visual Studio Code ร่วมกับส่วนขยาย Python

เราขอแนะนำให้ใช้ [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) ซึ่งเป็นโปรแกรมแก้ไขโค้ด พร้อมติดตั้ง [ส่วนขยาย Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) สำหรับหลักสูตรนี้ อย่างไรก็ตาม นี่เป็นเพียงคำแนะนำ ไม่ใช่ข้อกำหนดที่จำเป็น

> **หมายเหตุ**: เมื่อเปิด repository ของหลักสูตรใน VS Code คุณจะมีตัวเลือกในการตั้งค่าโปรเจกต์ภายในคอนเทนเนอร์ เนื่องจากมีไดเรกทอรี [พิเศษ `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) อยู่ภายใน repository ของหลักสูตร เราจะอธิบายเพิ่มเติมในภายหลัง

> **หมายเหตุ**: หลังจากโคลนและเปิดไดเรกทอรีใน VS Code แล้ว ระบบจะแนะนำให้คุณติดตั้งส่วนขยาย Python โดยอัตโนมัติ

> **หมายเหตุ**: หาก VS Code แนะนำให้คุณเปิด repository อีกครั้งในคอนเทนเนอร์ ให้ปฏิเสธคำขอนี้เพื่อใช้ Python เวอร์ชันที่ติดตั้งไว้ในเครื่อง

### ใช้ Jupyter ในเบราว์เซอร์

คุณยังสามารถทำงานในโปรเจกต์โดยใช้ [สภาพแวดล้อม Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ได้โดยตรงในเบราว์เซอร์ ทั้ง Jupyter แบบคลาสสิกและ [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) มีสภาพแวดล้อมสำหรับพัฒนาที่ใช้งานสะดวก พร้อมคุณสมบัติต่าง ๆ เช่น การเติมโค้ดอัตโนมัติ การไฮไลต์โค้ด และอื่น ๆ

หากต้องการเริ่ม Jupyter ในเครื่อง ให้ไปที่/บรรทัดคำสั่งในเทอร์มินัล ไปยังไดเรกทอรีหลักสูตร แล้วเรียกใช้:

```bash
jupyter notebook
```

หรือ

```bash
jupyterhub
```

การดำเนินการนี้จะเริ่มอินสแตนซ์ Jupyter และแสดง URL สำหรับเข้าถึงในหน้าต่างบรรทัดคำสั่ง

เมื่อเปิด URL แล้ว คุณจะเห็นโครงร่างหลักสูตรและสามารถไปยังไฟล์ `*.ipynb` ต่าง ๆ ได้ ตัวอย่างเช่น `08-building-search-applications/python/oai-solution.ipynb`.

### เรียกใช้ในคอนเทนเนอร์

อีกทางเลือกหนึ่งนอกเหนือจากการตั้งค่าทุกอย่างบนคอมพิวเตอร์หรือ Codespace คือใช้ [คอนเทนเนอร์](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). โฟลเดอร์พิเศษ `.devcontainer` ภายใน repository ของหลักสูตรช่วยให้ VS Code ตั้งค่าโปรเจกต์ภายในคอนเทนเนอร์ได้ การใช้งานนอก Codespaces จะต้องติดตั้ง Docker และพูดตามตรงว่าต้องลงแรงอยู่บ้าง ดังนั้นเราจึงแนะนำวิธีนี้เฉพาะผู้ที่มีประสบการณ์ทำงานกับคอนเทนเนอร์

วิธีที่ดีที่สุดวิธีหนึ่งในการรักษาความปลอดภัยให้ API key เมื่อใช้ GitHub Codespaces คือใช้ Codespace Secrets โปรดทำตาม [คู่มือการจัดการ secrets ของ Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) เพื่อเรียนรู้เพิ่มเติม


## บทเรียนและข้อกำหนดทางเทคนิค

หลักสูตรนี้มีบทเรียน “เรียนรู้” ซึ่งอธิบายแนวคิด Generative AI และบทเรียน “ลงมือสร้าง” ที่มีตัวอย่างโค้ดให้ทดลองใช้จริง ทั้งใน **Python** และ **TypeScript** หากรองรับ

บทเรียนเขียนโค้ดหลายบทใช้ Azure OpenAI ใน Microsoft Foundry คุณจำเป็นต้องมี
การสมัครใช้งาน Azure การติดตั้งใช้งานโมเดลที่เข้าเกณฑ์ และวิธีการยืนยันตัวตนที่ตัวอย่างนั้นรองรับ
การเข้าถึงโมเดล ภูมิภาค โควตา และวงจรการใช้งานอาจแตกต่างกัน โปรดทำตาม
[ขั้นตอนการตั้งค่าผู้ให้บริการ](./03-providers.md?WT.mc_id=academic-105485-koreyst) แทนที่จะ
คิดเอาเองว่าทรัพยากรทุกชนิดอนุญาตให้ใช้ API key หรือโมเดลทุกรายการในแค็ตตาล็อกสามารถติดตั้งใช้งานได้

บทเรียนเขียนโค้ดแต่ละบทยังมีไฟล์ `README.md` ให้ดูโค้ดและผลลัพธ์ได้โดยไม่ต้องเรียกใช้สิ่งใด

## เริ่มใช้ Azure OpenAI Service เป็นครั้งแรก

หากนี่เป็นครั้งแรกที่คุณใช้ Azure OpenAI service โปรดทำตามคู่มือนี้เพื่อ [สร้างและติดตั้งใช้งานทรัพยากร Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## เริ่มใช้ OpenAI API เป็นครั้งแรก

หากนี่เป็นครั้งแรกที่คุณใช้ OpenAI API โปรดทำตามคู่มือนี้เพื่อ [สร้างและใช้อินเทอร์เฟซ](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## พบปะผู้เรียนคนอื่น ๆ

เราได้สร้างช่องทางไว้ใน [เซิร์ฟเวอร์ Discord ของชุมชน AI อย่างเป็นทางการ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) เพื่อให้ผู้เรียนได้พบปะกัน นี่เป็นวิธีที่ดีในการสร้างเครือข่ายกับผู้ประกอบการ นักสร้างสรรค์ นักศึกษา และผู้ที่ต้องการพัฒนาทักษะ Generative AI เช่นเดียวกับคุณ

[![เข้าร่วมห้อง Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

ทีมโครงการจะอยู่ในเซิร์ฟเวอร์ Discord นี้เพื่อช่วยเหลือผู้เรียนด้วย

## มีส่วนร่วม

หลักสูตรนี้เป็นโครงการโอเพนซอร์ส หากพบจุดที่ควรปรับปรุงหรือปัญหา โปรดสร้าง [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) หรือแจ้ง [ปัญหาใน GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

ทีมโครงการจะติดตามการมีส่วนร่วมทั้งหมด การมีส่วนร่วมในโอเพนซอร์สเป็นวิธีที่ยอดเยี่ยมในการสร้างอาชีพด้าน Generative AI

การมีส่วนร่วมส่วนใหญ่กำหนดให้คุณต้องยอมรับข้อตกลงการอนุญาตให้ใช้สิทธิสำหรับผู้มีส่วนร่วม (CLA) ซึ่งระบุว่าคุณมีสิทธิ์และได้มอบสิทธิ์ให้เราใช้ผลงานที่คุณมีส่วนร่วมจริง สำหรับรายละเอียด โปรดไปที่ [เว็บไซต์ CLA (ข้อตกลงการอนุญาตให้ใช้สิทธิสำหรับผู้มีส่วนร่วม)](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

สำคัญ: เมื่อต้องแปลข้อความใน repo นี้ โปรดอย่าใช้การแปลด้วยเครื่อง เราจะตรวจสอบคำแปลผ่านชุมชน ดังนั้นโปรดอาสาแปลเฉพาะภาษาที่คุณมีความเชี่ยวชาญ

เมื่อคุณส่ง pull request บอต CLA จะตรวจสอบโดยอัตโนมัติว่าคุณจำเป็นต้องจัดทำ CLA หรือไม่ และจะเพิ่มรายละเอียดที่เหมาะสมให้กับ PR (เช่น ป้ายกำกับ ความคิดเห็น). เพียงทำตามคำแนะนำที่บอตแจ้ง คุณต้องทำขั้นตอนนี้เพียงครั้งเดียวสำหรับ repository ทั้งหมดที่ใช้ CLA ของเรา

โครงการนี้ได้นำ [หลักจรรยาบรรณโอเพนซอร์สของ Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)มาใช้ หากต้องการข้อมูลเพิ่มเติม โปรดอ่านคำถามที่พบบ่อยเกี่ยวกับหลักจรรยาบรรณ หรือติดต่อ [ส่งอีเมลถึง opencode](mailto:opencode@microsoft.com) หากมีคำถามหรือข้อคิดเห็นเพิ่มเติม

## มาเริ่มกันเลย

ตอนนี้เมื่อคุณทำขั้นตอนที่จำเป็นเพื่อเรียนหลักสูตรนี้ครบแล้ว มาเริ่มต้นด้วยการทำความรู้จักกับ [Generative AI และ LLMs](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->