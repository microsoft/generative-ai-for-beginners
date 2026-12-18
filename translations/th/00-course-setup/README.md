# เริ่มต้นใช้งานหลักสูตรนี้

เราตื่นเต้นมากที่คุณจะได้เริ่มหลักสูตรนี้ และได้เห็นสิ่งที่คุณจะได้รับแรงบันดาลใจให้สร้างด้วย Generative AI!

เพื่อให้คุณประสบความสำเร็จ หน้านี้จะแนะนำขั้นตอนการตั้งค่า ข้อกำหนดทางเทคนิค และช่องทางขอความช่วยเหลือเมื่อจำเป็น

## ขั้นตอนการตั้งค่า

หากต้องการเริ่มเรียนหลักสูตรนี้ คุณต้องทำตามขั้นตอนต่อไปนี้ให้เสร็จ

### 1. Fork รีโปนี้

[Fork รีโปนี้ทั้งหมด](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) ไปยังบัญชี GitHub ของคุณเอง เพื่อให้แก้ไขโค้ดและทำภารกิจให้เสร็จได้ นอกจากนี้คุณยังสามารถ [กดดาวให้ (🌟) รีโปนี้](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) เพื่อให้ค้นหารีโปนี้และรีโปที่เกี่ยวข้องได้ง่ายขึ้น

### 2. สร้าง codespace

เพื่อหลีกเลี่ยงปัญหาเกี่ยวกับ dependency เมื่อเรียกใช้โค้ด เราขอแนะนำให้เรียนหลักสูตรนี้ใน [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

ใน fork ของคุณ: **Code -> Codespaces -> New on main**

![กล่องโต้ตอบที่แสดงปุ่มสำหรับสร้าง codespace](../../../translated_images/th/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 เพิ่ม secret สำหรับตัวอย่าง OpenAI

1. ไอคอนรูปเฟือง ⚙️ -> Command Pallete-> Codespaces : Manage user secret -> เพิ่ม secret ใหม่
2. ชื่อ OPENAI_API_KEY, วางคีย์ของคุณ แล้วกด Save

สำหรับ [บทเรียนที่ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)ให้ข้ามขั้นตอนใช้ API key นี้ ตัวอย่าง Python และ .NET ใช้การลงชื่อเข้าใช้ด้วย Microsoft Entra ID กับโปรเจ็กต์ Foundry ให้ทำตามขั้นตอนการตั้งค่า dependency และสภาพแวดล้อมของบทเรียนนั้น รวมถึง Python 3.12 ขึ้นไป (แนะนำ 3.14.11) หรือ .NET 8 SDK ขึ้นไป

### 3. แล้วจะทำอะไรต่อ

| ฉันต้องการ…          | ไปที่…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| เริ่มบทเรียนที่ 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ทำงานแบบออฟไลน์        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| ตั้งค่าผู้ให้บริการ LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| พบปะผู้เรียนคนอื่น ๆ | [เข้าร่วม Discord ของเรา](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## การแก้ไขปัญหา


| อาการ                                   | วิธีแก้ไข                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| การสร้างคอนเทนเนอร์ค้าง > 10 นาที            | **Codespaces ➜ “สร้างคอนเทนเนอร์ใหม่”**                            |
| `python: command not found`               | Terminal ไม่ได้เชื่อมต่อ ให้คลิก **+** ➜ *bash*                    |
| `401 Unauthorized` จาก OpenAI            | ไม่ถูกต้อง / หมดอายุ `OPENAI_API_KEY`                                |
| VS Code แสดงข้อความ “กำลังเมานต์ Dev container…”   | รีเฟรชแท็บเบราว์เซอร์—บางครั้ง Codespaces อาจขาดการเชื่อมต่อ   |
| ไม่มีเคอร์เนลของ Notebook                   | เมนู Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   ระบบที่ใช้ Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **แก้ไข `.env` ไฟล์**: เปิด `.env` ไฟล์ในโปรแกรมแก้ไขข้อความ (เช่น VS Code, Notepad++ หรือโปรแกรมแก้ไขอื่น ๆ). เพิ่มบรรทัดต่อไปนี้ลงในไฟล์ โดยแทนที่ข้อความตัวอย่างด้วย endpoint และคีย์ Microsoft Foundry Models ของคุณ (ดู [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) วิธีรับข้อมูลเหล่านี้ได้ที่นี่):

   > **หมายเหตุ:** ใช้ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) สำหรับโมเดลที่โฮสต์ [บทเรียนที่ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ใช้ Microsoft Entra ID แทนคีย์ API ของโมเดล โปรดทำตามขั้นตอนการตั้งค่าที่ระบุไว้ในบทเรียนนั้น

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **บันทึกไฟล์**: บันทึกการเปลี่ยนแปลงแล้วปิดโปรแกรมแก้ไขข้อความ

5. **ติดตั้ง `python-dotenv`**: หากยังไม่ได้ติดตั้ง คุณจะต้องติดตั้ง `python-dotenv` แพ็กเกจเพื่อโหลดตัวแปรสภาพแวดล้อมจากไฟล์ `.env` ลงในแอปพลิเคชัน Python ของคุณ คุณติดตั้งได้โดยใช้ `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **โหลดตัวแปรสภาพแวดล้อมในสคริปต์ Python**: ในสคริปต์ Python ให้ใช้ `python-dotenv` แพ็กเกจเพื่อโหลดตัวแปรสภาพแวดล้อมจากไฟล์ `.env` :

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

เท่านี้ก็เรียบร้อย! คุณสร้างไฟล์ `.env` สำเร็จแล้ว เพิ่มข้อมูลรับรอง Microsoft Foundry Models และโหลดข้อมูลเหล่านั้นลงในแอปพลิเคชัน Python ของคุณ

## วิธีเรียกใช้ในเครื่องคอมพิวเตอร์ของคุณ

หากต้องการเรียกใช้ตัวอย่าง Python ในเครื่อง [ติดตั้ง Python 3.14.11](https://www.python.org/downloads/release/python-31411/) และทำตาม [คู่มือการตั้งค่าในเครื่อง](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 คือเวอร์ชันขั้นต่ำที่หลักสูตรกำหนด บทเรียนที่ 17 มี dependency ของตนเอง ส่วนตัวเลือก .NET ต้องใช้ .NET 8 SDK ขึ้นไป

จากนั้น หากต้องการใช้รีโปนี้ คุณต้องโคลนรีโปก่อน:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

เมื่อดาวน์โหลดไฟล์ทั้งหมดเรียบร้อยแล้ว ก็เริ่มต้นได้เลย!

## ขั้นตอนเพิ่มเติม

### การติดตั้ง Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) เป็นโปรแกรมติดตั้งขนาดเล็กสำหรับติดตั้ง [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python และแพ็กเกจบางส่วน
Conda เป็นตัวจัดการแพ็กเกจที่ช่วยให้ตั้งค่าและสลับระหว่างสภาพแวดล้อม Python ต่าง ๆ ได้ง่าย [**สภาพแวดล้อมเสมือน**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) และแพ็กเกจ นอกจากนี้ยังสะดวกสำหรับติดตั้งแพ็กเกจที่ไม่มีให้ใช้ผ่าน `pip`.

คุณทำตาม [คู่มือการติดตั้ง MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) เพื่อตั้งค่าได้

เมื่อติดตั้ง Miniconda แล้ว คุณต้องโคลนรีโป [นี้](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (หากยังไม่ได้โคลน)

ใช้ไฟล์ `.devcontainer/environment.yml` ที่ให้มา ซึ่งจะเลือก Python เวอร์ชันล่าสุด
ในรุ่น 3.14 ที่มีใน `defaults` แชนเนล:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

รุ่นของ Conda อาจออกช้ากว่า Python.org หากต้องการใช้ Python 3.14.11 รุ่นที่ตรงตามเวอร์ชัน
ให้ทำตามตัวเลือก Python แบบติดตั้งโดยตรงใน [คู่มือการตั้งค่าในเครื่อง](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
สำหรับบทเรียนที่มีไฟล์ข้อกำหนดของตนเอง ให้สร้างสภาพแวดล้อมแยกต่างหากและ
ติดตั้งข้อกำหนดเหล่านั้นแทนการรวมชุด SDK เข้าด้วยกัน

เมื่อทำเสร็จแล้ว คุณสามารถสร้างสภาพแวดล้อม Conda ได้โดยเรียกใช้คำสั่งด้านล่างใน/เทอร์มินัล

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

ดู [คู่มือสภาพแวดล้อม Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) หากพบปัญหา

### การใช้ Visual Studio Code พร้อมส่วนขยาย Python

เราขอแนะนำให้ใช้ [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) เป็นโปรแกรมแก้ไข [ส่วนขยาย Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) ที่ติดตั้งไว้สำหรับหลักสูตรนี้ อย่างไรก็ตาม นี่เป็นเพียงคำแนะนำ ไม่ใช่ข้อกำหนดที่จำเป็น

> **หมายเหตุ**: เมื่อเปิดรีโปของหลักสูตรใน VS Code คุณสามารถตั้งค่าโปรเจ็กต์ภายในคอนเทนเนอร์ได้ เนื่องจากมี [ไดเรกทอรีพิเศษ `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) อยู่ในรีโปของหลักสูตร เราจะอธิบายเพิ่มเติมในภายหลัง

> **หมายเหตุ**: เมื่อคุณโคลนและเปิดไดเรกทอรีใน VS Code โปรแกรมจะแนะนำให้ติดตั้งส่วนขยาย Python โดยอัตโนมัติ

> **หมายเหตุ**: หาก VS Code แนะนำให้เปิดรีโปอีกครั้งในคอนเทนเนอร์ ให้ปฏิเสธคำขอนี้เพื่อใช้ Python เวอร์ชันที่ติดตั้งไว้ในเครื่อง

### ใช้ Jupyter ในเบราว์เซอร์

คุณยังสามารถทำงานกับโปรเจ็กต์นี้ได้โดยใช้ [สภาพแวดล้อม Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ในเบราว์เซอร์ของคุณ ทั้ง Jupyter แบบคลาสสิกและ [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) มีสภาพแวดล้อมการพัฒนาที่ใช้งานสะดวก พร้อมฟีเจอร์ต่าง ๆ เช่น การเติมข้อความอัตโนมัติ การไฮไลต์โค้ด และอื่น ๆ

หากต้องการเริ่ม Jupyter ในเครื่อง ให้ไปที่เทอร์มินัล/หรือบรรทัดคำสั่ง แล้วไปยังไดเรกทอรีของหลักสูตรและเรียกใช้:

```bash
jupyter notebook
```

หรือ

```bash
jupyterhub
```

การดำเนินการนี้จะเริ่มอินสแตนซ์ Jupyter และแสดง URL สำหรับเข้าใช้งานในหน้าต่างบรรทัดคำสั่ง

เมื่อเข้า URL แล้ว คุณจะเห็นโครงร่างหลักสูตรและไปยังไฟล์ใดก็ได้ `*.ipynb` ตัวอย่างเช่น `08-building-search-applications/python/oai-solution.ipynb`.

### เรียกใช้ในคอนเทนเนอร์

อีกทางเลือกหนึ่งนอกเหนือจากการตั้งค่าทุกอย่างบนคอมพิวเตอร์หรือ Codespace คือใช้ [คอนเทนเนอร์](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). โฟลเดอร์พิเศษ `.devcontainer` ภายในรีโปของหลักสูตรช่วยให้ VS Code ตั้งค่าโปรเจ็กต์ในคอนเทนเนอร์ได้ หากไม่ได้ใช้ Codespaces คุณจะต้องติดตั้ง Docker และพูดตามตรงว่าต้องทำหลายขั้นตอน เราจึงแนะนำวิธีนี้เฉพาะผู้ที่มีประสบการณ์ทำงานกับคอนเทนเนอร์

วิธีที่ดีที่สุดวิธีหนึ่งในการรักษาความปลอดภัยให้ API key เมื่อใช้ GitHub Codespaces คือใช้ Codespace Secrets โปรดดู [คู่มือการจัดการ Codespaces secrets](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) เพื่อเรียนรู้เพิ่มเติม


## บทเรียนและข้อกำหนดทางเทคนิค

หลักสูตรนี้มีบทเรียน “เรียนรู้” ที่อธิบายแนวคิด Generative AI และบทเรียน “ลงมือสร้าง” ที่มีตัวอย่างโค้ดให้ทดลองใช้ทั้งใน **Python** และ **TypeScript** เมื่อทำได้

สำหรับบทเรียนเขียนโค้ด เราใช้ Azure OpenAI ใน Microsoft Foundry คุณจะต้องมีการสมัครใช้งาน Azure และ API key เปิดให้ใช้งานได้โดยไม่ต้องยื่นคำขอ คุณจึงสามารถ [สร้างทรัพยากร Microsoft Foundry และปรับใช้โมเดล](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) เพื่อรับ endpoint และคีย์ของคุณ

ในบทเรียนเขียนโค้ดแต่ละบทจะมีไฟล์ `README.md` ให้ดูโค้ดและผลลัพธ์ได้โดยไม่ต้องเรียกใช้สิ่งใด

## การใช้ Azure OpenAI Service ครั้งแรก

หากนี่เป็นครั้งแรกที่คุณใช้งาน Azure OpenAI service โปรดทำตามคู่มือนี้เพื่อ [สร้างและปรับใช้ทรัพยากร Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## การใช้ OpenAI API ครั้งแรก

หากนี่เป็นครั้งแรกที่คุณใช้งาน OpenAI API โปรดทำตามคู่มือนี้เพื่อ [สร้างและใช้อินเทอร์เฟซ](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## พบปะผู้เรียนคนอื่น ๆ

เราได้สร้างช่องทางต่าง ๆ ไว้ใน [เซิร์ฟเวอร์ Discord ของชุมชน AI อย่างเป็นทางการ](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) เพื่อให้ผู้เรียนได้พบปะกัน นี่เป็นวิธีที่ดีในการสร้างเครือข่ายกับผู้ประกอบการ นักสร้างสรรค์ นักศึกษา และผู้ที่ต้องการพัฒนาทักษะด้าน Generative AI เช่นเดียวกับคุณ

[![เข้าร่วมช่อง Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

ทีมโครงการจะอยู่ในเซิร์ฟเวอร์ Discord นี้เพื่อช่วยเหลือผู้เรียนด้วย

## ร่วมให้ความช่วยเหลือ

หลักสูตรนี้เป็นโครงการโอเพนซอร์ส หากพบจุดที่ควรปรับปรุงหรือปัญหา โปรดสร้าง [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) หรือแจ้ง [ปัญหาใน GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

ทีมโครงการจะติดตามการมีส่วนร่วมทั้งหมด การร่วมพัฒนาโอเพนซอร์สเป็นวิธีที่ยอดเยี่ยมในการสร้างเส้นทางอาชีพด้าน Generative AI

การมีส่วนร่วมส่วนใหญ่กำหนดให้คุณต้องยอมรับข้อตกลงการอนุญาตให้ใช้สิทธิ์สำหรับผู้มีส่วนร่วม (CLA) โดยยืนยันว่าคุณมีสิทธิ์และยินยอมมอบสิทธิ์ในการใช้ผลงานที่คุณส่งให้เรา สำหรับรายละเอียด โปรดไปที่ [เว็บไซต์ CLA หรือข้อตกลงการอนุญาตให้ใช้สิทธิ์สำหรับผู้มีส่วนร่วม](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

สำคัญ: เมื่อแปลข้อความในรีโปนี้ โปรดอย่าใช้การแปลด้วยเครื่อง เราจะตรวจสอบคำแปลผ่านชุมชน ดังนั้นโปรดอาสาแปลเฉพาะภาษาที่คุณเชี่ยวชาญเท่านั้น

เมื่อคุณส่ง pull request บอต CLA จะตรวจสอบโดยอัตโนมัติว่าคุณต้องส่ง CLA หรือไม่ และจะกำกับ PR ให้เหมาะสม (เช่น ป้ายกำกับ ความคิดเห็น). ทำตามคำแนะนำที่บอตให้ไว้ คุณต้องทำขั้นตอนนี้เพียงครั้งเดียวสำหรับรีโปทั้งหมดที่ใช้ CLA ของเรา

โครงการนี้ได้นำ [หลักปฏิบัติสำหรับโครงการโอเพนซอร์สของ Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst)มาใช้ หากต้องการข้อมูลเพิ่มเติม โปรดอ่านคำถามที่พบบ่อยเกี่ยวกับหลักปฏิบัติ หรือส่งอีเมลถึง [อีเมล opencode](mailto:opencode@microsoft.com) หากมีคำถามหรือความคิดเห็นเพิ่มเติม

## มาเริ่มกันเลย

เมื่อคุณทำตามขั้นตอนที่จำเป็นสำหรับหลักสูตรนี้เสร็จแล้ว มาเริ่มต้นด้วยการทำความรู้จักกับ [Generative AI และ LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->