# AGENTS.md

## ภาพรวมโครงการ

ที่เก็บนี้มีหลักสูตรครบ 21 บทเรียน ที่สอนพื้นฐาน Generative AI และการพัฒนาแอปพลิเคชัน หลักสูตรออกแบบสำหรับผู้เริ่มต้นและครอบคลุมทุกอย่างตั้งแต่แนวคิดพื้นฐานจนถึงการสร้างแอปที่พร้อมใช้งานจริง

**เทคโนโลยีสำคัญ:**
- Python 3.12+ (แนะนำให้ใช้ Python 3.14.11) พร้อมไลบรารี: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript พร้อม Node.js และไลบรารี: `openai` (Azure OpenAI และ Microsoft Foundry Models ซึ่งทั้งคู่ใช้ผ่าน `/openai/v1/` เอ็นด์พอยต์)
- รุ่นเบตา `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ถูกยกเลิกเมื่อ 2026-08-26; อย่าใช้ ให้ใช้ `openai` SDK กับ Foundry `/openai/v1/` แทน
- Azure OpenAI Service, OpenAI API และ Microsoft Foundry Models (GitHub Models ถูกยุติการให้บริการเมื่อสิ้นเดือนกรกฎาคม 2026)
- Jupyter Notebooks สำหรับการเรียนรู้แบบโต้ตอบ
- Dev Containers เพื่อให้สภาพแวดล้อมการพัฒนาสอดคล้องกัน

**โครงสร้างที่เก็บ:**
- โฟลเดอร์บทเรียนจำนวน 21 โฟลเดอร์ (00-21) มี README, ตัวอย่างโค้ด และงานที่ต้องทำ
- การนำไปใช้หลากหลาย: ตัวอย่าง Python, TypeScript และบางครั้ง .NET
- โฟลเดอร์แปลภาษาที่มีเวอร์ชันกว่า 40 ภาษา
- การตั้งค่ากลางผ่านไฟล์ `.env` (ใช้ `.env.copy` เป็นแม่แบบ)

## คำสั่งตั้งค่า

### การตั้งค่าเริ่มต้นที่เก็บ

```bash
# โคลนที่เก็บโค้ด
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# คัดลอกเทมเพลตสภาพแวดล้อม
cp .env.copy .env
# แก้ไขไฟล์ .env ด้วยคีย์ API และจุดสิ้นสุดของคุณ
```

### การตั้งค่าสภาพแวดล้อม Python

ใช้ Python 3.14.11 สำหรับสภาพแวดล้อมใหม่ โดยรองรับ Python 3.12 เป็นเวอร์ชันขั้นต่ำ
สร้างสภาพแวดล้อมแยกต่างหากสำหรับบทเรียน พร้อมไฟล์ requirements ของตนเอง

```bash
# สร้างสภาพแวดล้อมเสมือน
python3 -m venv venv

# เปิดใช้งานสภาพแวดล้อมเสมือน
# บน macOS/Linux:
source venv/bin/activate
# บน Windows:
venv\Scripts\activate

# ติดตั้ง dependencies
pip install -r requirements.txt
```

### การตั้งค่า Node.js/TypeScript

```bash
# ติดตั้งไลบรารีระดับราก (สำหรับเครื่องมือเอกสาร)
npm install

# สำหรับตัวอย่าง TypeScript ของแต่ละบทเรียน ให้ไปที่บทเรียนที่เจาะจง:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### การตั้งค่า Dev Container (แนะนำ)

ที่เก็บนี้รวมไฟล์กำหนดค่า `.devcontainer` สำหรับ GitHub Codespaces หรือ VS Code Dev Containers:

1. เปิดที่เก็บใน GitHub Codespaces หรือ VS Code ที่ติดตั้งส่วนขยาย Dev Containers
2. Dev Container จะทำงานอัตโนมัติ:
   - ติดตั้ง dependencies ของ Python จาก `requirements.txt`
   - รันสคริปต์ post-create (`.devcontainer/post-create.sh`)
   - ตั้งค่าเคอร์เนล Jupyter

## กระบวนการพัฒนา

### ตัวแปรสภาพแวดล้อม

บทเรียนทั้งหมดที่ต้องเข้าถึง API ใช้ตัวแปรสภาพแวดล้อมที่กำหนดใน `.env`:

- `OPENAI_API_KEY` - สำหรับ OpenAI API
- `AZURE_OPENAI_API_KEY` - สำหรับ Azure OpenAI ใน Microsoft Foundry (Azure OpenAI Service เป็นส่วนหนึ่งของ Microsoft Foundry แล้ว: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL ปลายทางของ Azure OpenAI (ปลายทางของทรัพยากร Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - ชื่อการปรับใช้โมเดลสำหรับการทำแชตให้สมบูรณ์ (ค่าเริ่มต้นของหลักสูตร: `gpt-5-mini`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - ชื่อการปรับใช้โมเดล Embeddings (ค่าเริ่มต้นของหลักสูตร: `text-embedding-3-small`)
- `AZURE_OPENAI_API_VERSION` - เวอร์ชัน API (ค่าเริ่มต้น: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - สำหรับโมเดล Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL ฐานของทรัพยากร Microsoft Foundry (เช่น `https://<resource-name>.services.ai.azure.com`, โดยไม่มี `/models` ส่วนต่อท้าย) สำหรับแค็ตตาล็อกโมเดลแบบหลายผู้ให้บริการ; ตัวอย่างจะต่อท้าย `/openai/v1/` และใช้ `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - คีย์ API ของ Microsoft Foundry Models (ใช้แทนคีย์ที่เลิกใช้งานแล้ว `GITHUB_TOKEN`)
- `AZURE_INFERENCE_CHAT_MODEL` - โมเดลที่ไม่ใช้การให้เหตุผล (เช่น `Llama-3.3-70B-Instruct`) ที่ใช้ใน `temperature` ตัวอย่าง เนื่องจากโมเดลที่ใช้การให้เหตุผลไม่รองรับการควบคุมการสุ่มตัวอย่าง

### ข้อตกลงเกี่ยวกับโมเดล (สำคัญ)

- **โมเดล chat ดีฟอลต์คือ `gpt-5-mini`** - โมเดล **reasoning** ปัจจุบันที่ไม่เลิกใช้ ในปี 2026 โมเดล "mini" ที่ใช้ temperature ได้รุ่นเก่า (`gpt-4o-mini`, `gpt-4.1-mini`) จะ *เลิกใช้* ดังนั้นหลักสูตรจึงใช้ตระกูล GPT-5 เป็นมาตรฐาน
- **โมเดล reasoning ปฏิเสธ `temperature` และ `top_p`** และใช้ `max_output_tokens` (Responses API) / `max_completion_tokens` (chat completions) แทน `max_tokens` ห้ามเพิ่ม `temperature`/`top_p`/`max_tokens` ในตัวอย่างที่เรียก `gpt-5-mini`
- **เพื่อสาธิต `temperature`** ตัวอย่างใช้โมเดล **Llama** (`Llama-3.3-70B-Instruct`) ผ่าน Microsoft Foundry Models endpoint (`AZURE_INFERENCE_CHAT_MODEL`) ควบคุมโมเดล reasoning ด้วยวิศวกรรม prompt + การควบคุม reasoning แทนปุ่มการสุ่ม
- **Fine-tuning (บทเรียน 18)** ยังคงใช้ `gpt-4.1-mini`: GPT-5 รองรับแค่ reinforcement fine-tuning (RFT) ไม่รองรับ supervised fine-tuning (SFT) ที่แสดงในบทเรียนนั้น
- บทเรียน 20 (Mistral) และ 21 (Meta) ยังคงใช้ `temperature`/`max_tokens` เพราะเน้นโมเดล Mistral/Llama ที่รองรับคุณสมบัตินี้

### การรันตัวอย่าง Python

```bash
# ไปที่ไดเรกทอรีบทเรียน
cd 06-text-generation-apps/python

# รันสคริปต์ Python
python aoai-app.py
```

### การรันตัวอย่าง TypeScript

```bash
# ไปที่ไดเรกทอรีแอป TypeScript
cd 06-text-generation-apps/typescript/recipe-app

# สร้างโค้ด TypeScript
npm run build

# รันแอปพลิเคชัน
npm start
```

### การรัน Jupyter Notebooks

```bash
# เริ่ม Jupyter ที่โฟลเดอร์รากของที่เก็บข้อมูล
jupyter notebook

# หรือใช้ VS Code พร้อมส่วนขยาย Jupyter
```

### การทำงานกับประเภทบทเรียนต่างๆ

- **บทเรียน "Learn"**: เน้นเอกสาร README.md และแนวคิด
- **บทเรียน "Build"**: รวมตัวอย่างโค้ดที่ใช้งานได้ใน Python และ TypeScript
- บทเรียนแต่ละบทมี README.md ที่อธิบายทฤษฎี การสาธิตโค้ด และลิงก์ไปยังเนื้อหาวิดีโอ

## แนวทางการเขียนโค้ด

### Python

- ใช้ `python-dotenv` เพื่อจัดการตัวแปรสภาพแวดล้อม
- นำเข้าไลบรารี `openai` สำหรับโต้ตอบ API
- ใช้ `pylint` สำหรับตรวจสอบ (บางตัวอย่างมี `# pylint: disable=all` เพื่อความง่าย)
- ปฏิบัติตามมาตรฐานการตั้งชื่อ PEP 8
- เก็บข้อมูลล็อกอิน API ในไฟล์ `.env` ห้ามใส่ในโค้ด

### TypeScript

- ใช้ `dotenv` แพ็กเกจสำหรับตัวแปรสภาพแวดล้อม
- การกำหนดค่า TypeScript ใน `tsconfig.json` สำหรับแต่ละแอป
- ใช้ `openai` แพ็กเกจสำหรับทั้ง Azure OpenAI และ Microsoft Foundry Models (กำหนดให้ไคลเอ็นต์ชี้ไปที่ `/openai/v1/` ปลายทาง). เรียกใช้ `client.responses.create` สำหรับโมเดล OpenAI เช่น `gpt-5-mini`; ใช้ `client.chat.completions.create` สำหรับโมเดลที่ไม่ใช่ OpenAI (เช่น Llama, Mistral) และสำหรับ `temperature` ตัวอย่างสาธิต
- ใช้ `nodemon` สำหรับการพัฒนาพร้อมการโหลดซ้ำอัตโนมัติ
- สร้างบิลด์ก่อนเรียกใช้: `npm run build` จากนั้น `npm start`

### แนวทางปฏิบัติทั่วไป

- ทำตัวอย่างโค้ดให้เรียบง่ายและเพื่อการศึกษา
- ใส่คำอธิบายอธิบายแนวคิดหลัก
- โค้ดของแต่ละบทเรียนควรเป็นแบบแยกตัวและรันได้
- ใช้การตั้งชื่อที่สม่ำเสมอ: คำนำหน้า `aoai-` สำหรับ Azure OpenAI, `oai-` สำหรับ OpenAI API, `githubmodels-` สำหรับ Microsoft Foundry Models (คำนำหน้าเก่ายังคงใช้จากยุค GitHub Models)

## แนวทางการเขียนเอกสาร

### สไตล์ Markdown

- ใช้ลิงก์ Markdown ที่สื่อความหมาย โดยใส่ข้อความลิงก์ไว้ในวงเล็บเหลี่ยมและ URL ไว้ในวงเล็บ
- ลิงก์สัมพัทธ์ต้องขึ้นต้นด้วย `./` หรือ `../`
- ลิงก์ทั้งหมดไปยังโดเมน Microsoft ต้องมี tracking ID: `?WT.mc_id=academic-105485-koreyst`
- ลิงก์ไปยังไดเรกทอรีที่สร้างขึ้น `translations/` ไม่จำเป็นต้องมี tracking ID แต่ไฟล์เป้าหมายต้องมีอยู่
- อย่าใช้ locale ที่ระบุประเทศใน URL (หลีกเลี่ยง `/en-us/`)
- รูปภาพที่จัดเก็บไว้ใน `./images` โฟลเดอร์ที่มีชื่อสื่อความหมาย
- ใช้ตัวอักษรภาษาอังกฤษ ตัวเลข และเครื่องหมายขีดกลางในชื่อไฟล์

### การสนับสนุนการแปลภาษา

- ที่เก็บสนับสนุนกว่า 40 ภาษา ผ่าน GitHub Actions อัตโนมัติ
- การแปลเก็บในโฟลเดอร์ `translations/`
- ห้ามส่งแปลแบบบางส่วน
- ไม่รับแปลโดยเครื่อง
- ภาพที่แปลแล้วเก็บในโฟลเดอร์ `translated_images/`

## การทดสอบและการตรวจสอบ

### การตรวจสอบก่อนส่ง

ที่เก็บใช้ GitHub Actions สำหรับการตรวจสอบ ก่อนส่ง PR:

1. **ตรวจสอบลิงก์ Markdown**:
   ```bash
   # กระบวนการ validate-markdown.yml ตรวจสอบ:
   # - เส้นทางสัมพัทธ์ที่เสียหาย
   # - ขาด ID การติดตามบนเส้นทาง
   # - ขาด ID การติดตามบน URL
   # - URL ที่มีประเทศภาษาถิ่น
   # - URL ภายนอกที่เสียหาย
   ```

2. **ทดสอบด้วยตนเอง**:
   - ทดสอบตัวอย่าง Python: เปิด venv และรันสคริปต์
   - ทดสอบตัวอย่าง TypeScript: `npm install`, `npm run build`, `npm start`
   - ตรวจสอบตัวแปรสภาพแวดล้อมตั้งค่าสมบูรณ์
   - ตรวจสอบว่า API key ใช้งานได้กับตัวอย่างโค้ด

3. **ตัวอย่างโค้ด**:
   - ตรวจสอบว่าโค้ดทั้งหมดรันได้โดยไม่มีข้อผิดพลาด
   - ทดสอบกับทั้ง Azure OpenAI และ OpenAI API เมื่อใช้ได้
   - ตรวจสอบตัวอย่างที่ใช้ Microsoft Foundry Models ในกรณีที่รองรับ

### การทดสอบอัตโนมัติ

รันการทดสอบยูทิลิตีที่ใช้ร่วมกันและการตรวจสอบการถดถอยของตัวอย่างทางวิทยาศาสตร์จากรูทของ repository:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

การตรวจสอบทางวิทยาศาสตร์เรียกใช้โค้ดในโน้ตบุ๊กด้วยไลบรารีคำนวณเชิงตัวเลขจริงและข้อมูลสังเคราะห์
การตอบกลับจากผู้ให้บริการ โดยไม่ได้ตรวจสอบว่ามีโมเดลใช้งานจริงหรือไม่ ข้อมูลรับรอง หรือ
พฤติกรรมของบริการ ควรแยกการตรวจสอบผู้ให้บริการจริงออกต่างหาก และห้ามคอมมิตข้อมูลลับของการตรวจสอบเหล่านั้น

## แนวทางการส่ง Pull Request

### ก่อนส่ง

1. ทดสอบการเปลี่ยนแปลงโค้ดใน Python และ TypeScript เมื่อใช้ได้
2. รันการตรวจสอบ Markdown (จะทำโดยอัตโนมัติเมื่อส่ง PR)
3. ตรวจสอบว่าลิงก์ Microsoft ทุกอันมี tracking ID
4. ตรวจสอบว่าลิงก์สัมพันธ์ถูกต้อง
5. ตรวจสอบว่าภาพถูกอ้างอิงอย่างถูกต้อง

### รูปแบบหัวข้อ PR

- ใช้หัวข้อที่อธิบายชัดเจน: `[Lesson 06] แก้ไขตัวอย่าง Python ผิดพลาด` หรือ `อัปเดต README สำหรับบทเรียน 08`
- อ้างถึงหมายเลข issue เมื่อใช้ได้: `Fixes #123`

### คำอธิบาย PR

- อธิบายการเปลี่ยนแปลงและเหตุผล
- ลิงก์ไปยัง issue ที่เกี่ยวข้อง
- สำหรับการเปลี่ยนแปลงโค้ด ระบุว่าทดสอบตัวอย่างใดบ้าง
- สำหรับ PR แปลภาษา ระบุไฟล์ทั้งหมดสำหรับการแปลครบถ้วน

### ข้อกำหนดการร่วมมือ

- ลงนามใน Microsoft CLA (อัตโนมัติเมื่อส่ง PR ครั้งแรก)
- Fork ที่เก็บไปยังบัญชีของคุณก่อนทำการเปลี่ยนแปลง
- หนึ่ง PR ต่อการเปลี่ยนแปลงเชิงตรรกะ (อย่ารวมหลายแก้ไขไม่เกี่ยวข้องกัน)
- ทำ PR ให้เน้นและเล็กที่สุดเท่าที่จะทำได้

## กระบวนการทำงานทั่วไป

### การเพิ่มตัวอย่างโค้ดใหม่

1. ไปที่โฟลเดอร์บทเรียนที่เกี่ยวข้อง
2. สร้างตัวอย่างในโฟลเดอร์ย่อย `python/` หรือ `typescript/`
3. ปฏิบัติตามข้อตกลงการตั้งชื่อ: `{provider}-{example-name}.{py|ts|js}`
4. ทดสอบด้วย credential API จริง
5. บันทึกตัวแปรสภาพแวดล้อมใหม่ใน README ของบทเรียน

### การอัปเดตเอกสาร

1. แก้ไข README.md ในโฟลเดอร์บทเรียน
2. ปฏิบัติตามแนวทาง Markdown (tracking ID, ลิงก์สัมพันธ์)
3. การอัปเดตการแปลดูแลโดย GitHub Actions (ห้ามแก้ไขเอง)
4. ทดสอบว่าลิงก์ทั้งหมดถูกต้อง

### การทำงานกับ Dev Containers

1. Repository ประกอบด้วย `.devcontainer/devcontainer.json`
2. สคริปต์หลังสร้างจะติดตั้งการพึ่งพาของ Python โดยอัตโนมัติ
3. ส่วนขยายสำหรับ Python และ Jupyter ได้รับการกำหนดค่าไว้ล่วงหน้า
4. สภาพแวดล้อมอิงตาม `mcr.microsoft.com/devcontainers/universal:2.13`, โดยเลือก Python 3.14.11 ผ่านฟีเจอร์ Python

## การปรับใช้และเผยแพร่

นี่คือที่เก็บสำหรับการเรียนรู้ - ไม่มีขั้นตอนการปรับใช้ หลักสูตรถูกบริโภคโดย:

1. **ที่เก็บ GitHub**: เข้าถึงโค้ดและเอกสารโดยตรง
2. **GitHub Codespaces**: สภาพแวดล้อมพัฒนาแบบทันทีที่ตั้งค่าล่วงหน้าแล้ว
3. **Microsoft Learn**: เนื้อหาอาจถูกเผยแพร่ในแพลตฟอร์มการเรียนรู้ทางการ
4. **docsify**: เว็บไซต์เอกสารสร้างจาก Markdown (ดู `docsifytopdf.js` และ `package.json`)

### การสร้างเว็บไซต์เอกสาร

```bash
# สร้าง PDF จากเอกสารประกอบ (ถ้าจำเป็น)
npm run convert
```

## การแก้ไขปัญหา

### ปัญหาทั่วไป

**ข้อผิดพลาดการนำเข้า Python**:
- ตรวจสอบให้แน่ใจว่าได้เปิดใช้งาน virtual environment แล้ว
- เรียกใช้ `pip install -r requirements.txt`
- ตรวจสอบว่าเวอร์ชัน Python เป็น 3.12 หรือใหม่กว่า (แนะนำเวอร์ชัน 3.14.11)

**ข้อผิดพลาดการคอมไพล์ TypeScript**:
- รัน `npm install` ในโฟลเดอร์แอปนั้น ๆ
- ตรวจสอบว่าเวอร์ชัน Node.js รองรับ
- ลบโฟลเดอร์ `node_modules` และติดตั้งใหม่หากจำเป็น

**ข้อผิดพลาดการตรวจสอบสิทธิ์ API**:
- ตรวจสอบว่าไฟล์ `.env` มีอยู่และค่าถูกต้อง
- ตรวจสอบว่า API key ถูกต้องและไม่หมดอายุ
- ตรวจสอบ URL endpoint ให้ถูกต้องกับภูมิภาคของคุณ

**ตัวแปรสภาพแวดล้อมหายไป**:
- คัดลอก `.env.copy` ไป `.env`
- เติมค่าที่จำเป็นทั้งหมดสำหรับบทเรียนที่คุณกำลังทำงาน
- รีสตาร์ทแอปหลังอัปเดต `.env`

## แหล่งข้อมูลเพิ่มเติม

- [คู่มือการตั้งค่าหลักสูตร](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [แนวทางการมีส่วนร่วม](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [จรรยาบรรณ](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [นโยบายความปลอดภัย](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Discord ของ Azure AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [ชุดตัวอย่างโค้ดขั้นสูง](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## หมายเหตุเฉพาะโครงการ

- นี่คือ **ที่เก็บเพื่อการศึกษา** เน้นการเรียนรู้ ไม่ใช่โค้ดสำหรับผลิต
- ตัวอย่างจงใจทำให้เรียบง่ายและเน้นสอนแนวคิด
- คุณภาพโค้ดผสมผสานกับความชัดเจนเพื่อการศึกษา
- บทเรียนแต่ละบทเรียนเป็นอิสระและสามารถทำได้โดยแยกจากกัน
- ที่เก็บสนับสนุนผู้ให้บริการ API หลายเจ้า: Azure OpenAI, OpenAI, Microsoft Foundry Models และผู้ให้บริการออฟไลน์เช่น Foundry Local และ Ollama
- เนื้อหาเป็นหลายภาษา พร้อมเวิร์กโฟลว์แปลอัตโนมัติ
- มีชุมชนที่ใช้งานบน Discord สำหรับคำถามและการสนับสนุน

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->