# การตั้งค่าในเครื่อง 🖥️

**ใช้คู่มือนี้หากคุณต้องการเรียกใช้ทุกอย่างบนแล็ปท็อปของคุณเอง.**   
คุณมีสองทางเลือก: **(A) Python แบบเนทีฟ + virtual-env** หรือ **(B) VS Code Dev Container พร้อม Docker**.  
เลือกวิธีที่คุณสะดวกกว่า ทั้งสองวิธีจะพาคุณไปเรียนบทเรียนชุดเดียวกัน

## 1. ข้อกำหนดเบื้องต้น

| เครื่องมือ               | เวอร์ชัน / หมายเหตุ                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) แนะนำ; ขั้นต่ำคือ Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) สำหรับตัวอย่าง TypeScript ในบทเรียนที่ 6–9 และ 11 |
| **Git**            | ล่าสุด (มาพร้อมกับ Xcode / Git for Windows / ตัวจัดการแพ็กเกจของ Linux)                   |
| **VS Code**        | ไม่บังคับ แต่แนะนำ <https://code.visualstudio.com>                             |
| **Docker Desktop** | *เฉพาะ* สำหรับตัวเลือก B ติดตั้งได้ฟรีที่: <https://docs.docker.com/desktop/>                |

> 💡 **เคล็ดลับ** – ตรวจสอบเครื่องมือในเทอร์มินัล:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

สำหรับตัวอย่าง TypeScript ให้ตรวจสอบ `node --version` ก่อนติดตั้ง dependencies ในไดเรกทอรีของแต่ละตัวอย่าง ให้เรียกใช้ `npm ci`, `npm run build`และ `npm start`เก็บคอมไพเลอร์ TypeScript 5 ที่ให้มาด้วย: ตัวอย่างใช้ `ts-node`ซึ่งต้องใช้ Compiler API ที่ TypeScript 7 ไม่มีให้

Python 3.14 จะได้รับการแก้ไขข้อบกพร่องและการอัปเดตความปลอดภัยจากโครงการ Python ส่วน Python
3.12 และ 3.13 ยังคงได้รับการอัปเดตความปลอดภัย แต่ไม่ใช่เวอร์ชันที่แนะนำ
สำหรับการเริ่มต้นสภาพแวดล้อมใหม่ โปรดตรวจสอบ [สถานะเวอร์ชัน Python](https://devguide.python.org/versions/)
เมื่อเลือกตัวแปลภาษา

เริ่มต้นด้วยเวอร์ชันที่แนะนำ แทนที่จะคิดว่า Python รุ่นใหม่กว่า
จะมีแพ็กเกจสำหรับทุกบทเรียน โดยเฉพาะไลบรารี FAISS ที่ใช้ในบทเรียนที่ 20
ต้องมีบิลด์ที่รองรับ Python เวอร์ชันและระบบปฏิบัติการของคุณ

## 2. ตัวเลือก A – Python แบบเนทีฟ (เร็วที่สุด)

### ขั้นตอนที่ 1 โคลน repo นี้

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### ขั้นตอนที่ 2 สร้างและเปิดใช้งาน virtual environment

ก่อนอื่น ให้เรียกใช้ `python --version` เพื่อตรวจสอบว่าเทอร์มินัลของคุณใช้ตัวแปลภาษาใด
หากกำลังอัปเกรดสภาพแวดล้อมเดิม ให้สร้างสภาพแวดล้อมใหม่ด้วยการติดตั้ง
Python เวอร์ชันใหม่ แทนการคัดลอกสภาพแวดล้อมเก่า virtual environment
ช่วยแยกแพ็กเกจของหลักสูตรนี้ออกจากโปรเจกต์อื่น

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ ขณะนี้พรอมต์ควรขึ้นต้นด้วย (.venv)—นั่นหมายความว่าคุณอยู่ใน env แล้ว

### ขั้นตอนที่ 3 ติดตั้ง dependencies

```bash
python -m pip install -r requirements.txt
python -m pip check
```

หากบทเรียนมี `requirements.txt`ของตัวเอง ให้สร้าง virtual environment แยกต่างหาก
สำหรับบทเรียนนั้น แล้วติดตั้งไฟล์ดังกล่าวแทน วิธีนี้จะช่วยให้เวอร์ชัน SDK อยู่ด้วยกัน
ตัวอย่างเช่น บทเรียนที่ 17 ใช้ Agent Framework stack ที่กำหนดเวอร์ชันแยกไว้

ข้ามไปยังส่วนที่ 3 เรื่อง [คีย์ API](#3-add-your-api-keys)

## 2. ตัวเลือก B – VS Code Dev Container (Docker)

เราเตรียม repo และหลักสูตรนี้ไว้ด้วย [development container](https://containers.dev?WT.mc_id=academic-105485-koreyst) ซึ่งมีเครื่องมือ .NET, Node.js และ Java ของอิมเมจ Universal พร้อมเลือกใช้ Python 3.14.11 การกำหนดค่าอยู่ใน `.devcontainer/devcontainer.json`เมื่อเปิด notebook ให้เลือกเคอร์เนล **Python (GenAI course)** kernel

>**ทำไมจึงควรเลือกวิธีนี้?**
>สภาพแวดล้อมเหมือนกับ Codespaces ทุกประการ ไม่มี dependency drift

### ขั้นตอนที่ 0 ติดตั้งส่วนเสริม

Docker Desktop – ยืนยันว่า ```docker --version``` ใช้งานได้
ส่วนขยาย VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### ขั้นตอนที่ 1 เปิด repo ใน VS Code

File ▸ Open Folder… → generative-ai-for-beginners

VS Code ตรวจพบ .devcontainer/ และแสดงข้อความแจ้งเตือน

### ขั้นตอนที่ 2 เปิดใหม่ใน container

คลิก “Reopen in Container” การสร้างครั้งแรกอาจใช้เวลาหลายนาที ระหว่างติดตั้ง Python และแพ็กเกจของหลักสูตร
เมื่อพรอมต์ของเทอร์มินัลปรากฏขึ้น แสดงว่าคุณอยู่ใน container แล้ว

## 2. ตัวเลือก C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) เป็นตัวติดตั้งขนาดเล็กสำหรับติดตั้ง [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)Python และแพ็กเกจบางรายการ
Conda เป็นตัวจัดการแพ็กเกจที่ช่วยให้ตั้งค่าและสลับระหว่าง Python หลาย [**virtual environment**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) และแพ็กเกจได้อย่างง่ายดาย อีกทั้งยังสะดวกสำหรับติดตั้งแพ็กเกจที่ไม่มีให้ผ่าน `pip`.

### ขั้นตอนที่ 0 ติดตั้ง Miniconda

ทำตาม [คู่มือการติดตั้ง MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) เพื่อตั้งค่า

```bash
conda --version
```

### ขั้นตอนที่ 1 สร้าง virtual environment

ใช้ไฟล์ `.devcontainer/environment.yml` ที่ให้มาในรูทของ repository

### ขั้นตอนที่ 2 เติมข้อมูลในไฟล์ environment

ไฟล์นี้เลือกแพตช์ Python 3.14 ล่าสุดที่มีใน `defaults`
channel แพ็กเกจ Conda อาจมาช้ากว่ารุ่นที่เผยแพร่บน Python.org; ใช้ตัวเลือก A
หากต้องการใช้ตัวแปลภาษา Python 3.14.11 ที่ตรงรุ่นทันที

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### ขั้นตอนที่ 3 สร้าง Conda environment

เรียกใช้คำสั่งด้านล่างใน/เทอร์มินัล

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

ดู [คู่มือ Conda environments](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) หากพบปัญหาใด ๆ

## 2. ตัวเลือก D – Jupyter แบบคลาสสิก / Jupyter Lab (ในเบราว์เซอร์ของคุณ)

> **เหมาะกับใคร?**  
> ผู้ที่ชื่นชอบอินเทอร์เฟซ Jupyter แบบคลาสสิก หรือต้องการเรียกใช้ notebook โดยไม่ใช้ VS Code  

### ขั้นตอนที่ 1 ตรวจสอบว่าติดตั้ง Jupyter แล้ว

หากต้องการเริ่ม Jupyter ในเครื่อง ให้เปิด/บรรทัดคำสั่ง ไปยังไดเรกทอรีของหลักสูตร แล้วเรียกใช้:

```bash
jupyter notebook
```

หรือ

```bash
jupyterhub
```

การดำเนินการนี้จะเริ่ม Jupyter instance และแสดง URL สำหรับเข้าถึงในหน้าต่างบรรทัดคำสั่ง

เมื่อเปิด URL แล้ว คุณจะเห็นโครงร่างหลักสูตรและไปยัง `*.ipynb` ไฟล์ใดก็ได้ ตัวอย่างเช่น `08-building-search-applications/python/oai-solution.ipynb`.

## 3. เพิ่มคีย์ API

การรักษาคีย์ API ให้ปลอดภัยเป็นเรื่องสำคัญเมื่อสร้างแอปพลิเคชันทุกประเภท เราแนะนำว่าอย่าเก็บคีย์ API ไว้ในโค้ดโดยตรง การส่งข้อมูลเหล่านี้ขึ้น repository สาธารณะอาจก่อให้เกิดปัญหาด้านความปลอดภัย และอาจมีค่าใช้จ่ายที่ไม่พึงประสงค์หากผู้ไม่หวังดีนำไปใช้
ต่อไปนี้คือคำแนะนำทีละขั้นตอนในการสร้างไฟล์ `.env` สำหรับ Python และเพิ่มข้อมูลรับรอง Microsoft Foundry Models ของคุณ:

> **หมายเหตุ:** คู่มือนี้ใช้ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [บทเรียนที่ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ใช้ Python ขั้นต่ำเวอร์ชันเดียวกันและการตรวจสอบสิทธิ์ Microsoft Entra ID แทนคีย์ API ของโมเดล โปรดทำตามการตั้งค่าเฉพาะในบทเรียนนั้น หากต้องการทำงานแบบออฟไลน์ทั้งหมด โปรดดู [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **ไปยังไดเรกทอรีโปรเจกต์ของคุณ**: เปิดเทอร์มินัลหรือพรอมต์คำสั่ง แล้วไปยังไดเรกทอรีรูทของโปรเจกต์ที่คุณต้องการสร้าง `.env` ไฟล์

   ```bash
   cd path/to/your/project
   ```

2. **สร้างไฟล์ `.env` ไฟล์**: ใช้โปรแกรมแก้ไขข้อความที่ต้องการสร้างไฟล์ใหม่ชื่อ `.env`หากใช้บรรทัดคำสั่ง คุณสามารถใช้ `touch` (บนระบบที่ใช้ Unix) หรือ `echo` (บน Windows):

   ระบบที่ใช้ Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **แก้ไขไฟล์ `.env` ไฟล์**: เปิดไฟล์ `.env` ในโปรแกรมแก้ไขข้อความ (เช่น VS Code, Notepad++ หรือโปรแกรมแก้ไขอื่น ๆ)เพิ่มบรรทัดต่อไปนี้ลงในไฟล์ แล้วแทนที่ข้อความตัวแทนด้วย endpoint และ API key ของโปรเจกต์ Microsoft Foundry ของคุณ:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **บันทึกไฟล์**: บันทึกการเปลี่ยนแปลงแล้วปิดโปรแกรมแก้ไขข้อความ

5. **ติดตั้ง `python-dotenv`**: หากยังไม่ได้ติดตั้ง คุณจะต้องติดตั้งแพ็กเกจ `python-dotenv` เพื่อโหลดตัวแปรสภาพแวดล้อมจากไฟล์ `.env` เข้าสู่แอปพลิเคชัน Python ของคุณ คุณติดตั้งได้โดยใช้ `pip`:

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

เพียงเท่านี้! คุณสร้างไฟล์ `.env` สำเร็จแล้ว เพิ่มข้อมูลรับรอง Microsoft Foundry Models และโหลดข้อมูลเหล่านั้นเข้าสู่แอปพลิเคชัน Python ของคุณ

🔐 อย่าส่ง .env ขึ้น repository เด็ดขาด เพราะมีอยู่ใน .gitignore แล้ว
คำแนะนำฉบับเต็มสำหรับผู้ให้บริการแต่ละรายอยู่ที่ [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. ต่อไปทำอะไรดี

| ฉันต้องการ…          | ไปที่…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| เริ่มบทเรียนที่ 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ตั้งค่าผู้ให้บริการ LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| พบปะผู้เรียนคนอื่น ๆ | [เข้าร่วม Discord ของเรา](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. การแก้ไขปัญหา

| อาการ                                   | วิธีแก้ไข                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | เพิ่ม Python ลงใน PATH หรือเปิดเทอร์มินัลใหม่หลังติดตั้ง            |
| `pip` สร้าง wheels ไม่ได้ (Windows)       | `pip install --upgrade pip setuptools wheel` จากนั้นลองอีกครั้ง        |
| `ModuleNotFoundError: dotenv`             | เรียกใช้ `pip install -r requirements.txt` (ไม่ได้ติดตั้ง env).   |
| การสร้าง Docker ล้มเหลว *พื้นที่ไม่เหลือ*        | Docker Desktop ▸ *Settings* ▸ *Resources* → เพิ่มขนาดดิสก์ |
| VS Code แจ้งให้เปิดใหม่ซ้ำ ๆ         | คุณอาจเปิดใช้ทั้งสองตัวเลือกอยู่ ให้เลือกอย่างใดอย่างหนึ่ง (venv **หรือ** container)|
| OpenAI 401 / ข้อผิดพลาด 429                   | ตรวจสอบ `OPENAI_API_KEY` ค่า / ขีดจำกัดอัตราการร้องขอ             |
| Conda ไม่พบ Python เวอร์ชันที่ร้องขอ    | ตรวจสอบเวอร์ชันที่มีใน channel ที่เลือก หรือใช้ตัวเลือก A เพื่อใช้รุ่นจาก Python.org |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->