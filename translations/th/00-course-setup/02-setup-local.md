# การตั้งค่าในเครื่อง 🖥️

**ใช้คู่มือนี้หากคุณต้องการเรียกใช้ทุกอย่างบนแล็ปท็อปของคุณเอง.**   
คุณมีสองทางเลือก: **(A) Python แบบเนทีฟ + virtual-env** หรือ **(B) VS Code Dev Container ที่ใช้ Docker**.  
เลือกแบบที่สะดวกกว่าได้เลย—ทั้งสองแบบนำไปสู่บทเรียนเดียวกัน

**โค้ดในเครื่องและการอนุมานในเครื่องเป็นคนละเรื่องกัน.** ตัวเลือกด้านล่างจะติดตั้งเครื่องมือของหลักสูตร
ลงในเครื่องของคุณ ส่วนตัวอย่างที่ใช้คลาวด์ยังคงต้องใช้บริการจากผู้ให้บริการนั้น สำหรับการอนุมานบนอุปกรณ์
ให้ใช้สภาพแวดล้อมแบบเนทีฟและ [การวินิจฉัย Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces ไม่สามารถเข้าถึงที่อยู่ loopback ของแล็ปท็อปคุณได้ และ
`localhost` หมายถึงคอนเทนเนอร์นั้น ไม่ใช่เครื่องโฮสต์

## 1. ข้อกำหนดเบื้องต้น

| เครื่องมือ               | เวอร์ชัน / หมายเหตุ                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) แนะนำ; ขั้นต่ำคือ Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) สำหรับตัวอย่าง TypeScript ในบทเรียนที่ 6–9 และ 11 |
| **Git**            | เวอร์ชันล่าสุด (มาพร้อมกับ Xcode / Git for Windows / ตัวจัดการแพ็กเกจของ Linux)                   |
| **VS Code**        | ไม่บังคับ แต่แนะนำ <https://code.visualstudio.com>                             |
| **Docker Desktop** | *เฉพาะ* สำหรับตัวเลือก B ติดตั้งฟรีที่: <https://docs.docker.com/desktop/>                |

> 💡 **เคล็ดลับ** – ตรวจสอบเครื่องมือในเทอร์มินัล:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

สำหรับตัวอย่าง TypeScript ให้ตรวจสอบ `node --version` ก่อนติดตั้งไลบรารีที่ต้องใช้ ในไดเรกทอรีของตัวอย่างแต่ละรายการ ให้เรียกใช้ `npm ci`, `npm run build`, และ `npm start`. ใช้คอมไพเลอร์ TypeScript 5 ที่มีให้: ตัวอย่างใช้ `ts-node`, ซึ่งต้องอาศัย Compiler API ที่ TypeScript 7 ไม่มีให้

Python 3.14 ได้รับการแก้ไขข้อบกพร่องและแก้ไขด้านความปลอดภัยจากโครงการ Python ส่วน Python
3.12 และ 3.13 ยังคงได้รับการแก้ไขด้านความปลอดภัย แต่ไม่ใช่เวอร์ชันที่แนะนำให้ใช้
เป็นจุดเริ่มต้นสำหรับสภาพแวดล้อมใหม่ ตรวจสอบ [สถานะเวอร์ชัน Python](https://devguide.python.org/versions/)
เมื่อเลือกตัวแปลภาษา

เริ่มด้วยเวอร์ชันที่แนะนำ แทนที่จะคิดว่า Python รุ่นใหม่กว่าจะมีแพ็กเกจ
สำหรับทุกบทเรียน โดยเฉพาะอย่างยิ่ง ไลบรารี FAISS ที่ใช้ในบทเรียนที่ 20
ต้องมีรุ่นที่สร้างมาสำหรับ Python เวอร์ชันและระบบปฏิบัติการของคุณ

## 2. ตัวเลือก A – Python แบบเนทีฟ (เร็วที่สุด)

### ขั้นตอนที่ 1 โคลน repo นี้

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### ขั้นตอนที่ 2 สร้างและเปิดใช้งาน virtual environment

ก่อนอื่น ให้เรียกใช้ `python --version` เพื่อตรวจสอบว่าเทอร์มินัลของคุณใช้ตัวแปลภาษาใด
หากคุณกำลังอัปเกรดสภาพแวดล้อมเดิม ให้สร้างสภาพแวดล้อมใหม่โดยใช้การติดตั้ง
Python เวอร์ชันใหม่ แทนการคัดลอกสภาพแวดล้อมเดิม virtual environment
ช่วยแยกแพ็กเกจของหลักสูตรนี้ออกจากโปรเจกต์อื่น

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ พรอมต์ควรเริ่มต้นด้วย (.venv)—นั่นหมายความว่าคุณอยู่ภายใน env แล้ว

### ขั้นตอนที่ 3 ติดตั้ง dependencies

```bash
python -m pip install -r requirements.txt
python -m pip check
```

หากบทเรียนมีไฟล์ `requirements.txt`ของตัวเอง ให้สร้าง virtual environment แยกต่างหาก
สำหรับบทเรียนนั้น แล้วติดตั้งไฟล์ดังกล่าวแทน วิธีนี้ช่วยให้เวอร์ชัน SDK ของบทเรียนนั้นอยู่ด้วยกัน
ตัวอย่างเช่น บทเรียนที่ 17 ใช้ Agent Framework stack ที่ตรึงเวอร์ชันแยกต่างหาก

ข้ามไปยังส่วนที่ 3 เรื่อง [คีย์ API](#3-add-your-api-keys)

## 2. ตัวเลือก B – VS Code Dev Container (Docker)

เราได้ตั้งค่า repository และหลักสูตรนี้ด้วย [development container](https://containers.dev?WT.mc_id=academic-105485-koreyst) ซึ่งมีเครื่องมือ .NET, Node.js และ Java ของ Universal image พร้อมเลือกใช้ Python 3.14.11 การกำหนดค่าอยู่ใน `.devcontainer/devcontainer.json`. เมื่อเปิดโน้ตบุ๊ก ให้เลือก **เคอร์เนล (หลักสูตร GenAI)** .

>**ทำไมจึงควรเลือกตัวเลือกนี้?**
>สภาพแวดล้อมเหมือนกับ Codespaces ทุกประการ; ไม่มีปัญหา dependency เปลี่ยนแปลง

### ขั้นตอนที่ 0 ติดตั้งส่วนเสริม

Docker Desktop – ตรวจสอบว่า ```docker --version``` ทำงานได้
ส่วนขยาย VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### ขั้นตอนที่ 1 เปิด repo ใน VS Code

File ▸ Open Folder… → generative-ai-for-beginners

VS Code ตรวจพบ .devcontainer/ และแสดงข้อความแจ้งเตือน

### ขั้นตอนที่ 2 เปิดใหม่ในคอนเทนเนอร์

คลิก “Reopen in Container” การสร้างครั้งแรกอาจใช้เวลาหลายนาที ระหว่างติดตั้ง Python และแพ็กเกจของหลักสูตร
เมื่อพรอมต์ของเทอร์มินัลปรากฏขึ้น แสดงว่าคุณอยู่ภายในคอนเทนเนอร์แล้ว

## 2. ตัวเลือก C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) เป็นตัวติดตั้งขนาดเล็กสำหรับติดตั้ง [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)Python รวมถึงแพ็กเกจบางส่วน
Conda เป็นตัวจัดการแพ็กเกจที่ช่วยให้ตั้งค่าและสลับระหว่างสภาพแวดล้อม Python ที่แตกต่างกันได้ง่าย [**virtual environment**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) และแพ็กเกจ นอกจากนี้ยังมีประโยชน์สำหรับติดตั้งแพ็กเกจที่ไม่มีให้ผ่าน `pip`.

### ขั้นตอนที่ 0 ติดตั้ง Miniconda

ทำตาม [คู่มือการติดตั้ง MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) เพื่อตั้งค่า

```bash
conda --version
```

### ขั้นตอนที่ 1 สร้าง virtual environment

ใช้ไฟล์ `.devcontainer/environment.yml` ที่เตรียมไว้จากรูทของ repository

### ขั้นตอนที่ 2 กำหนดค่าไฟล์ environment

ไฟล์นี้จะเลือกแพตช์ Python 3.14 รุ่นล่าสุดที่มีใน Conda `defaults`
channel แพ็กเกจ Conda อาจพร้อมใช้งานช้ากว่ารุ่นที่เผยแพร่บน Python.org; ใช้ตัวเลือก A
หากต้องการใช้ตัวแปลภาษา Python 3.14.11 รุ่นที่ตรงกันทันที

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

ดู [คู่มือ Conda environments](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) หากพบปัญหา

## 2. ตัวเลือก D – Jupyter แบบคลาสสิก / Jupyter Lab (ในเบราว์เซอร์ของคุณ)

> **เหมาะกับใคร?**  
> ผู้ที่ชื่นชอบอินเทอร์เฟซ Jupyter แบบคลาสสิก หรือต้องการเรียกใช้โน้ตบุ๊กโดยไม่ใช้ VS Code  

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

เมื่อเข้า URL แล้ว คุณจะเห็นโครงร่างหลักสูตรและสามารถไปยัง `*.ipynb` ไฟล์ใดก็ได้ ตัวอย่างเช่น `08-building-search-applications/python/oai-solution.ipynb`.

## 3. เพิ่มคีย์ API ของคุณ

การเก็บคีย์ API ให้ปลอดภัยเป็นสิ่งสำคัญเมื่อสร้างแอปพลิเคชันทุกประเภท เราแนะนำว่าอย่าเก็บคีย์ API ไว้ในโค้ดโดยตรง การคอมมิตข้อมูลเหล่านั้นไปยัง repository สาธารณะอาจทำให้เกิดปัญหาด้านความปลอดภัยและแม้กระทั่งค่าใช้จ่ายที่ไม่พึงประสงค์ หากผู้ไม่หวังดีนำไปใช้
ต่อไปนี้เป็นคำแนะนำทีละขั้นตอนเกี่ยวกับวิธีสร้างไฟล์ `.env` สำหรับ Python และเพิ่มข้อมูลประจำตัว Microsoft Foundry Models ของคุณ:

> **หมายเหตุ:** ส่วนนี้ตั้งค่าตัวอย่างที่ใช้ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) โดยใช้คีย์ หากทรัพยากรของคุณปิดใช้คีย์ API อย่าเปิดใช้คีย์เพียงเพื่อทำตามหลักสูตรนี้ ให้ใช้ [การตั้งค่าแบบไม่ใช้คีย์ในบทเรียนที่ 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) หรือ [บทเรียนที่ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Foundry Local ไม่ต้องใช้คีย์คลาวด์ แต่การดาวน์โหลดโมเดล/ในช่วงเริ่มต้นต้องเชื่อมต่อเครือข่าย และยังไม่มีการยืนยันระยะเวลาการรองรับรุ่นพรีวิว

1. **ไปยังไดเรกทอรีโปรเจกต์ของคุณ**: เปิดเทอร์มินัลหรือพรอมต์คำสั่ง แล้วไปยังไดเรกทอรีรูทของโปรเจกต์ที่คุณต้องการสร้างไฟล์ `.env` ไฟล์

   ```bash
   cd path/to/your/project
   ```

2. **สร้างไฟล์ `.env` ไฟล์**: ใช้โปรแกรมแก้ไขข้อความที่คุณต้องการสร้างไฟล์ใหม่ชื่อ `.env`. หากใช้บรรทัดคำสั่ง คุณสามารถใช้ `touch` (บนระบบที่ใช้ Unix) หรือ `echo` (บน Windows):

   ระบบที่ใช้ Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **แก้ไขไฟล์ `.env` ไฟล์**: เปิดไฟล์ `.env` ในโปรแกรมแก้ไขข้อความ (เช่น VS Code, Notepad++ หรือโปรแกรมแก้ไขอื่น ๆ). เพิ่มบรรทัดต่อไปนี้ลงในไฟล์ โดยแทนที่ข้อความตัวอย่างด้วย endpoint ของโปรเจกต์ Microsoft Foundry และคีย์ API จริงของคุณ:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **บันทึกไฟล์**: บันทึกการเปลี่ยนแปลงแล้วปิดโปรแกรมแก้ไขข้อความ

5. **ติดตั้ง `python-dotenv`**: หากยังไม่ได้ติดตั้ง คุณจะต้องติดตั้งแพ็กเกจ `python-dotenv` เพื่อโหลดตัวแปรสภาพแวดล้อมจากไฟล์ `.env` เข้าไปในแอปพลิเคชัน Python ของคุณ คุณสามารถติดตั้งได้โดยใช้ `pip`:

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

เท่านี้ก็เรียบร้อย! คุณสร้างไฟล์ `.env` สำเร็จแล้ว เพิ่มข้อมูลประจำตัว Microsoft Foundry Models และโหลดข้อมูลเหล่านั้นเข้าสู่แอปพลิเคชัน Python ของคุณ

🔐 อย่าคอมมิต .env เด็ดขาด—มีอยู่ใน .gitignore แล้ว
ดูคำแนะนำฉบับเต็มของผู้ให้บริการได้ที่ [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. ทำอะไรต่อดี

| ฉันต้องการ…          | ไปที่…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| เริ่มบทเรียนที่ 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| ตั้งค่าผู้ให้บริการ LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| พบปะผู้เรียนคนอื่น ๆ | [เข้าร่วม Discord ของเรา](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. การแก้ไขปัญหา

| อาการ                                   | วิธีแก้                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | เพิ่ม Python ลงใน PATH หรือเปิดเทอร์มินัลอีกครั้งหลังติดตั้ง            |
| `pip` สร้าง wheels ไม่ได้ (Windows)       | `pip install --upgrade pip setuptools wheel` จากนั้นลองอีกครั้ง        |
| `ModuleNotFoundError: dotenv`             | เรียกใช้ `pip install -r requirements.txt` (ไม่ได้ติดตั้ง env).   |
| การสร้าง Docker ล้มเหลว *พื้นที่ไม่เพียงพอ*        | Docker Desktop ▸ *การตั้งค่า* ▸ *ทรัพยากร* → เพิ่มขนาดดิสก์ |
| VS Code แจ้งให้เปิดใหม่ซ้ำ ๆ         | คุณอาจเปิดใช้งานทั้งสองตัวเลือกอยู่; ให้เลือกอย่างใดอย่างหนึ่ง (venv **หรือ** คอนเทนเนอร์)|
| ข้อผิดพลาด OpenAI 401 / ข้อผิดพลาด 429                   | ตรวจสอบ `OPENAI_API_KEY` ค่า / ขีดจำกัดอัตราคำขอ             |
| Conda ไม่พบ Python เวอร์ชันที่ร้องขอ    | ตรวจสอบเวอร์ชันที่มีใน channel ที่เลือก หรือใช้ตัวเลือก A เพื่อใช้รุ่นจาก Python.org |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->