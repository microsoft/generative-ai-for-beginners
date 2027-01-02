# AGENTS.md

## ภาพรวมโปรเจกต์

คลังเก็บนี้ประกอบด้วยหลักสูตรที่ครอบคลุม 21 บทเรียน ซึ่งสอนพื้นฐาน Generative AI และการพัฒนาแอปพลิเคชัน หลักสูตรนี้ออกแบบมาสำหรับผู้เริ่มต้นและครอบคลุมตั้งแต่แนวคิดพื้นฐานไปจนถึงการสร้างแอปพลิเคชันที่พร้อมใช้งานจริง

**เทคโนโลยีหลัก:**
- Python 3.12 ขึ้นไป (แนะนำ Python 3.14.11) พร้อมไลบรารี: `openai`, `python-dotenv`, `tiktoken`, `pandas`, `numpy`, `matplotlib`
- TypeScript/JavaScript พร้อม Node.js และไลบรารี: `openai` (Azure OpenAI และ Microsoft Foundry Models ซึ่งทั้งสองใช้งานผ่าน `/openai/v1/` endpoint)
- เบต้า `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ถูกยุติการใช้งานเมื่อ 2026-08-26; ห้ามใช้ ให้ใช้ `openai` SDK กับ Foundry `/openai/v1/` แทน
- Azure OpenAI Service, OpenAI API และ Microsoft Foundry Models (GitHub Models ถูกยุติการใช้งานเมื่อสิ้นเดือนกรกฎาคม 2026)
- Jupyter Notebooks สำหรับการเรียนรู้แบบโต้ตอบ
- Dev Containers เพื่อให้สภาพแวดล้อมการพัฒนาสอดคล้องกัน

**โครงสร้างคลังเก็บ:**
- ไดเรกทอรีบทเรียนที่มีหมายเลข 21 รายการ (00-21) ซึ่งประกอบด้วย README ตัวอย่างโค้ด และงานที่มอบหมาย
- มีการติดตั้งใช้งานหลายรูปแบบ: ตัวอย่าง Python, TypeScript และบางครั้งก็มี .NET
- ไดเรกทอรีคำแปลที่มีภาษาต่าง ๆ มากกว่า 40 ภาษา
- การกำหนดค่ารวมศูนย์ผ่านไฟล์ `.env` ไฟล์ (ใช้ `.env.copy` เป็นแม่แบบ)

## คำสั่งตั้งค่า

### การตั้งค่าคลังเก็บเบื้องต้น

```bash
# Clone the repository
git clone https://github.com/microsoft/generative-ai-for-beginners.git
cd generative-ai-for-beginners

# Copy environment template
cp .env.copy .env
# Edit .env with your API keys and endpoints
```

### การตั้งค่าสภาพแวดล้อม Python

ใช้ Python 3.14.11 สำหรับสภาพแวดล้อมใหม่ Python 3.12 เป็นเวอร์ชันขั้นต่ำที่รองรับ
สร้างสภาพแวดล้อมแยกสำหรับบทเรียนที่มีไฟล์ requirements ของตนเอง

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Node.js/การตั้งค่า TypeScript

```bash
# Install root-level dependencies (for documentation tooling)
npm install

# For individual lesson TypeScript examples, navigate to the specific lesson:
cd 06-text-generation-apps/typescript/recipe-app
npm install
```

### การตั้งค่า Dev Container (แนะนำ)

คลังเก็บนี้มีการกำหนดค่า `.devcontainer` สำหรับ GitHub Codespaces หรือ VS Code Dev Containers:

1. เปิดคลังเก็บใน GitHub Codespaces หรือ VS Code ที่ติดตั้งส่วนขยาย Dev Containers
2. Dev Container จะดำเนินการต่อไปนี้โดยอัตโนมัติ:
   - ติดตั้งการพึ่งพาของ Python จาก `requirements.txt`
   - เรียกใช้สคริปต์หลังสร้าง (`.devcontainer/post-create.sh`)
   - ตั้งค่าเคอร์เนล Jupyter

## เวิร์กโฟลว์การพัฒนา

### ตัวแปรสภาพแวดล้อม

บทเรียนทั้งหมดที่ต้องใช้ API จะใช้ตัวแปรสภาพแวดล้อมที่กำหนดไว้ใน `.env`:

- `OPENAI_API_KEY` - สำหรับ OpenAI API
- `OPENAI_IMAGE_MODEL` - การกำหนดภาพ snapshot ของ OpenAI โดยตรง (ไม่บังคับ) (ค่าเริ่มต้น: `gpt-image-2.5-flare-2026-09-08`; เกณฑ์การใช้งานยังคงเปิดอยู่)
- `AZURE_OPENAI_API_KEY` - สำหรับ Azure OpenAI ใน Microsoft Foundry (Azure OpenAI Service เป็นส่วนหนึ่งของ Microsoft Foundry แล้ว: https://ai.azure.com)
- `AZURE_OPENAI_ENDPOINT` - URL endpoint ของ Azure OpenAI (endpoint ของทรัพยากร Foundry)
- `AZURE_OPENAI_DEPLOYMENT` - ชื่อ deployment ของโมเดลข้อความ (ตัวเลือกสำหรับหลักสูตร: `gpt-6-luna`, เวอร์ชัน Azure `2026-09-22`)
- `AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT` - ชื่อ deployment ของโมเดล embeddings (ค่าเริ่มต้นของหลักสูตร: `text-embedding-3-small`)
- `AZURE_OPENAI_IMAGE_DEPLOYMENT` - แยก deployment สำหรับภาพของบทเรียน 09; ห้ามใช้ deployment สำหรับข้อความ
- `AZURE_OPENAI_API_VERSION` - เวอร์ชัน API (ค่าเริ่มต้น: `2024-10-21`)
- `HUGGING_FACE_API_KEY` - สำหรับโมเดล Hugging Face
- `AZURE_INFERENCE_ENDPOINT` - URL ฐานของทรัพยากร Microsoft Foundry (เช่น `https://<resource-name>.services.ai.azure.com`, ไม่มี `/models` ส่วนต่อท้าย) สำหรับแค็ตตาล็อกโมเดลหลายผู้ให้บริการ; ตัวอย่างจะต่อท้ายด้วย `/openai/v1/` และใช้ `openai` SDK
- `AZURE_INFERENCE_CREDENTIAL` - คีย์ API ของ Microsoft Foundry Models (ใช้แทน `GITHUB_TOKEN`)
- `AZURE_INFERENCE_AUTH` - เฉพาะตัวอย่างสูตร Python แบบ standalone ของบทเรียน 06: `key` (ค่าเริ่มต้น) หรือ `entra` โดยใช้ข้อมูลรับรอง Azure CLI ตัวอย่างอื่นที่ใช้คีย์จะไม่อ่านตัวเลือกนี้
- `AZURE_INFERENCE_CHAT_MODEL` - `gpt-6-luna` deployment ที่ใช้โดยสูตร standalone ของบทเรียน 06 และ `temperature` ตัวอย่างที่ปิดการให้เหตุผล
- `AZURE_INFERENCE_EMBEDDINGS_MODEL` - `text-embedding-3-small` deployment ที่ใช้กับทั้ง embeddings ของเอกสารและคำค้นในบทเรียน 20

### หลักเกณฑ์เกี่ยวกับโมเดล (สำคัญ)

- **ตรวจสอบการเลิกใช้งานและการยุติการใช้งานแยกจากกัน.** การตรวจสอบลงวันที่ **2026-12-11** กำหนดเป้าหมายเป็น **2027-06-11**. บันทึกผู้ให้บริการ เส้นทางการโฮสต์ เวอร์ชันที่แน่นอน ประเภท deployment ระยะวงจรชีวิต และวันที่ การระบุว่า GA หรือการไม่มีวันที่ไม่ได้รับประกันการรองรับ ดู [รายการตรวจสอบวงจรชีวิตของผู้ให้บริการ](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).
- **ตัวเลือกสำหรับการย้ายโมเดลข้อความคือ `gpt-6-luna`**, โดยใช้ Responses API วันที่เปิดตัว GA ของ Azure ที่ยืนยันแล้วคือ `2026-09-22` เมื่อบวกกับนโยบายปกติ 12 เดือน จะได้ขอบเขตการเลิกใช้งานที่คำนวณตามนโยบายเป็น `2027-09-22`; ส่วนวันที่ยุติการใช้งานตามกำหนดคือ `2028-03-11`. ข้อมูลนี้รองรับช่วงเวลาการตรวจสอบ แต่ไม่ได้ยืนยันว่าห้องทดลองแบบสดใช้งานได้ อย่าคาดเดาวันที่จากสตริงเวอร์ชันเพียงอย่างเดียว วันที่ยุติการใช้งานของ embedding เวอร์ชัน 1 ไม่ได้ยืนยันว่าจะเปิดให้สมัครใช้งานใหม่ตลอดช่วงเวลาดังกล่าว OpenAI โดยตรงมีวงจรชีวิตแยกต่างหาก
- **การรองรับการสุ่มตัวอย่างขึ้นอยู่กับโมเดลแต่ละรุ่น.** บทเรียน 04/แบบฝึกหัด 06 ใช้ `gpt-6-luna` ผ่าน Chat Completions กับ `reasoning_effort="none"`, `temperature`/`top_p` และ `max_completion_tokens`. ห้ามส่ง `max_tokens` หรือสมมติว่าโมเดลให้เหตุผลอื่น ๆ ยอมรับการตั้งค่าเหล่านี้
- **ทำให้การกำหนดงบประมาณเอาต์พุตขนาดเล็กยังใช้งานได้.** แบบฝึกหัดข้อความอย่างง่ายที่จำกัดจำนวนโทเค็นอย่างเข้มงวดจะปิดการให้เหตุผล (`reasoning={"effort": "none"}` สำหรับ Responses). สำหรับแบบฝึกหัดที่ต้องใช้การให้เหตุผล ให้เผื่องบประมาณสำหรับโทเค็นการให้เหตุผลรวมกับเอาต์พุตที่มองเห็นได้ เก็บรายการเอาต์พุตการตอบกลับทั้งหมดไว้เมื่อนำผลลัพธ์ของฟังก์ชันกลับมา
- **คงวัตถุประสงค์ที่ถูกบล็อกไว้.** แบบฝึกหัด SFT ในบทเรียน 18 และบทเรียน 20/21 สำหรับ Mistral/และการสร้างของ Meta ยังคงถูกบล็อกตลอดช่วงเวลาการตรวจสอบ การรองรับการอนุมานหรือ RFT ไม่ใช่สิ่งทดแทน SFT; ผู้เผยแพร่รายอื่นไม่ใช่สิ่งทดแทนห้องทดลอง Mistral/Meta ที่เทียบเท่ากัน บทเรียน 20 จะสร้างเวกเตอร์เอกสารทั้งหมด/และเวกเตอร์คำค้น รวมถึงดัชนี FAISS ใหม่ โดยใช้ deployment ของ embedding เดียวกัน
- **ภาพใช้ deployment และ API แยกต่างหาก.** ตัวเลือก Python ของบทเรียน 09/การย้าย TypeScript ใช้ `gpt-image-2.5-flare` กับ Images API v1 โดยตั้งคุณภาพเป็น medium และรับเอาต์พุต PNG/แบบ base64 โดยไม่มีเวอร์ชัน API ที่ลงวันที่หรือ `response_format`แบบเก่า วงจรชีวิตที่แน่นอนและการตรวจสอบภาพจริงยังถูกบล็อก; ยังไม่ได้ตรวจสอบเส้นทาง .NET
- **Foundry Local ไม่ใช่ endpoint บนคลาวด์ที่ใช้แทนกันได้โดยตรง.** การวินิจฉัยข้อความด้วย CLI 0.14.0 ที่ยืนยันแล้วใช้ `/v1/chat/completions`, ไม่ใช่ `/openai/v1/responses`บนคลาวด์ ระยะเวลาการรองรับเวอร์ชันพรีวิวของมันยังไม่ชัดเจน การตอบกลับข้อความ Phi ที่แคชไว้ไม่ได้ยืนยันการใช้งาน embeddings, ภาพ, hosted agents, SFT, Mistral หรือ Meta ห้ามนำวันที่ยุติการใช้งานที่โฮสต์บน Azure ไปใช้กับ weights ที่ดาวน์โหลดมา
- **จำกัดขอบเขตการวินิจฉัยในเครื่อง.** `19-slm/python/foundrylocal-chat.py` ค้นหา port แบบไดนามิกของเซิร์ฟเวอร์ที่มีอยู่และ ID ของโมเดลที่แคชไว้ โดยไม่เริ่มเซิร์ฟเวอร์หรือดาวน์โหลดโมเดล ใช้โฮสต์ดั้งเดิม ไม่ใช้ loopback interface ของ Codespace หรือคอนเทนเนอร์

### การเรียกใช้ตัวอย่าง Python

```bash
# Navigate to lesson directory
cd 06-text-generation-apps/python

# Run a Python script
python aoai-app.py
```

### การเรียกใช้ตัวอย่าง TypeScript

```bash
# Navigate to TypeScript app directory
cd 06-text-generation-apps/typescript/recipe-app

# Build the TypeScript code
npm run build

# Run the application
npm start
```

### การเรียกใช้ Jupyter Notebooks

```bash
# Start Jupyter in the repository root
jupyter notebook

# Or use VS Code with Jupyter extension
```

### การทำงานกับบทเรียนประเภทต่าง ๆ

- **"บทเรียนแบบ Learn**: เน้นเอกสาร README.md และแนวคิด
- **"บทเรียนแบบ Build**: รวมตัวอย่างโค้ดที่ใช้งานได้ใน Python และ TypeScript
- แต่ละบทเรียนมี README.md ที่ประกอบด้วยทฤษฎี คำอธิบายโค้ด และลิงก์ไปยังเนื้อหาวิดีโอ

## แนวทางรูปแบบโค้ด

### Python

- ใช้ `python-dotenv` สำหรับจัดการตัวแปรสภาพแวดล้อม
- นำเข้า `openai` ไลบรารีสำหรับการโต้ตอบกับ API
- ใช้ `pylint` สำหรับ linting (ตัวอย่างบางส่วนมี `# pylint: disable=all` เพื่อความเรียบง่าย)
- ปฏิบัติตามหลักการตั้งชื่อของ PEP 8
- จัดเก็บข้อมูลรับรอง API ในไฟล์ `.env` ห้ามใส่ไว้ในโค้ด

### TypeScript

- ใช้ `dotenv` แพ็กเกจสำหรับตัวแปรสภาพแวดล้อม
- การกำหนดค่า TypeScript ใน `tsconfig.json` สำหรับแต่ละแอป
- ใช้แพ็กเกจ `openai` สำหรับ Azure OpenAI และ Microsoft Foundry Models (ชี้ client ไปที่ `/openai/v1/` endpoint). เรียกใช้ `client.responses.create` สำหรับตัวอย่างข้อความและการเรียกใช้ฟังก์ชันด้วย `gpt-6-luna`; ใช้ `client.chat.completions.create` สำหรับโมเดลเฉพาะผู้ให้บริการและตัวอย่างการสาธิต temperature ที่กำหนดค่าไว้อย่างชัดเจน
- ใช้ `nodemon` สำหรับการพัฒนาโดยโหลดซ้ำอัตโนมัติ
- Build ก่อนเรียกใช้: `npm run build` จากนั้น `npm start`

### หลักเกณฑ์ทั่วไป

- ทำตัวอย่างโค้ดให้เรียบง่ายและเหมาะแก่การเรียนรู้
- ใส่คำอธิบายแนวคิดสำคัญไว้ในคอมเมนต์
- โค้ดของแต่ละบทเรียนควรทำงานได้ด้วยตัวเอง
- ใช้รูปแบบการตั้งชื่อที่สอดคล้องกัน: `aoai-` คำนำหน้าสำหรับ Azure OpenAI, `oai-` สำหรับ OpenAI API, `githubmodels-` สำหรับ Microsoft Foundry Models (คำนำหน้าแบบเก่าที่ยังคงใช้จากยุค GitHub Models)

## แนวทางการจัดทำเอกสาร

### รูปแบบ Markdown

- ใช้ลิงก์ Markdown ที่สื่อความหมาย โดยใส่ข้อความลิงก์ไว้ในวงเล็บเหลี่ยมและ URL ไว้ในวงเล็บ
- ลิงก์สัมพัทธ์ต้องขึ้นต้นด้วย `./` หรือ `../`
- ลิงก์ทั้งหมดไปยังโดเมน Microsoft ต้องมี tracking ID: `?WT.mc_id=academic-105485-koreyst`
- ลิงก์ไปยังไดเรกทอรี `translations/` ที่สร้างขึ้นไม่จำเป็นต้องมี tracking ID แต่ไฟล์เป้าหมายต้องมีอยู่จริง
- ห้ามใช้ locale เฉพาะประเทศใน URL (หลีกเลี่ยง `/en-us/`)
- ภาพจัดเก็บไว้ในโฟลเดอร์ `./images` โดยใช้ชื่อที่สื่อความหมาย
- ใช้ตัวอักษรภาษาอังกฤษ ตัวเลข และขีดกลางในชื่อไฟล์

### การรองรับคำแปล

- คลังเก็บรองรับมากกว่า 40 ภาษาผ่าน GitHub Actions แบบอัตโนมัติ
- คำแปลจัดเก็บไว้ในไดเรกทอรี `translations/` ไดเรกทอรี
- ห้ามส่งคำแปลที่ยังไม่สมบูรณ์
- ไม่รับคำแปลจากเครื่อง
- ภาพที่แปลแล้วจัดเก็บไว้ในไดเรกทอรี `translated_images/` ไดเรกทอรี

## การทดสอบและการตรวจสอบ

### รายการตรวจสอบก่อนส่ง

คลังเก็บนี้ใช้ GitHub Actions สำหรับการตรวจสอบ ก่อนส่ง PR:

1. **ตรวจสอบลิงก์ Markdown**:
   ```bash
   # The validate-markdown.yml workflow checks:
   # - Broken relative paths
   # - Missing tracking IDs on paths
   # - Missing tracking IDs on URLs
   # - URLs with country locale
   # - Broken external URLs
   ```

2. **การทดสอบด้วยตนเอง**:
   - ทดสอบตัวอย่าง Python: เปิดใช้งาน venv และเรียกใช้สคริปต์
   - ทดสอบตัวอย่าง TypeScript: `npm install`, `npm run build`, `npm start`
   - ตรวจสอบว่ากำหนดค่าตัวแปรสภาพแวดล้อมอย่างถูกต้อง
   - ตรวจสอบว่าคีย์ API ใช้ได้กับตัวอย่างโค้ด

3. **ตัวอย่างโค้ด**:
   - ตรวจสอบว่าโค้ดทั้งหมดทำงานโดยไม่มีข้อผิดพลาด
   - ทดสอบกับทั้ง Azure OpenAI และ OpenAI API เมื่อเกี่ยวข้อง
   - ตรวจสอบว่าตัวอย่างทำงานร่วมกับ Microsoft Foundry Models ได้ในกรณีที่รองรับ

### การทดสอบอัตโนมัติ

เรียกใช้การทดสอบยูทิลิตีที่ใช้ร่วมกันและการตรวจสอบการถดถอยของตัวอย่างทางวิทยาศาสตร์จากรูทของคลังเก็บ:

```bash
python -m pip install -r tests/requirements.txt
python -m pip check
python -m pytest tests/
```

การตรวจสอบทางวิทยาศาสตร์จะเรียกใช้โค้ดใน notebook โดยใช้ไลบรารีตัวเลขจริงและการตอบกลับจำลองจาก
ผู้ให้บริการ การตรวจสอบเหล่านี้ไม่ได้ยืนยันความพร้อมใช้งานของโมเดลจริง ข้อมูลรับรอง หรือ
พฤติกรรมของบริการ ให้แยกการตรวจสอบกับผู้ให้บริการจริงออกจากกัน และห้าม commit ข้อมูลลับ
การทดสอบคำขอโมเดลใช้ Python OpenAI SDK จริงร่วมกับ mock HTTP transport;
การทดสอบเหล่านี้ตรวจสอบการ serialize คำขอและการจัดการการตอบกลับ ไม่ใช่การอนุมานที่โฮสต์ไว้

## แนวทางสำหรับ Pull Request

### ก่อนส่ง

1. ทดสอบการเปลี่ยนแปลงโค้ดทั้งใน Python และ TypeScript เมื่อเกี่ยวข้อง
2. เรียกใช้การตรวจสอบ Markdown (ซึ่งจะเริ่มทำงานโดยอัตโนมัติเมื่อมี PR)
3. ตรวจสอบว่า URL ของ Microsoft ทั้งหมดมี tracking ID
4. ตรวจสอบว่าลิงก์สัมพัทธ์ใช้งานได้
5. ตรวจสอบว่ามีการอ้างอิงภาพอย่างถูกต้อง

### รูปแบบชื่อ PR

- ใช้ชื่อที่สื่อความหมาย: `[Lesson 06] Fix Python example typo` หรือ `Update README for lesson 08`
- อ้างอิงหมายเลข issue เมื่อเกี่ยวข้อง: `Fixes #123`

### คำอธิบาย PR

- อธิบายสิ่งที่เปลี่ยนแปลงและเหตุผล
- ลิงก์ไปยัง issue ที่เกี่ยวข้อง
- สำหรับการเปลี่ยนแปลงโค้ด ให้ระบุตัวอย่างที่ทดสอบแล้ว
- สำหรับ PR ที่เกี่ยวกับคำแปล ให้รวมไฟล์ทั้งหมดเพื่อให้คำแปลสมบูรณ์

### ข้อกำหนดในการร่วมพัฒนา

- ลงนามใน Microsoft CLA (ดำเนินการโดยอัตโนมัติเมื่อส่ง PR ครั้งแรก)
- fork คลังเก็บไปยังบัญชีของคุณก่อนทำการเปลี่ยนแปลง
- หนึ่ง PR ต่อการเปลี่ยนแปลงเชิงตรรกะหนึ่งรายการ (อย่ารวมการแก้ไขที่ไม่เกี่ยวข้องกัน)
- พยายามให้ PR มีขอบเขตชัดเจนและมีขนาดเล็ก

## เวิร์กโฟลว์ที่ใช้บ่อย

### การเพิ่มตัวอย่างโค้ดใหม่

1. ไปยังไดเรกทอรีบทเรียนที่เหมาะสม
2. สร้างตัวอย่างใน `python/` หรือ `typescript/` ไดเรกทอรีย่อย
3. ปฏิบัติตามหลักเกณฑ์การตั้งชื่อ: `{provider}-{example-name}.{py|ts|js}`
4. ทดสอบด้วยข้อมูลรับรอง API จริง
5. บันทึกตัวแปรสภาพแวดล้อมใหม่ใน README ของบทเรียน

### การอัปเดตเอกสาร

1. แก้ไข README.md ในไดเรกทอรีของบทเรียน
2. ปฏิบัติตามแนวทาง Markdown (tracking ID และลิงก์สัมพัทธ์)
3. การอัปเดตคำแปลดำเนินการโดย GitHub Actions (ห้ามแก้ไขด้วยตนเอง)
4. ทดสอบว่าลิงก์ทั้งหมดใช้งานได้

### การทำงานกับ Dev Containers

1. คลังเก็บนี้มี `.devcontainer/devcontainer.json`
2. สคริปต์หลังสร้างจะติดตั้งการพึ่งพาของ Python โดยอัตโนมัติ
3. มีการกำหนดค่าส่วนขยายสำหรับ Python และ Jupyter ไว้ล่วงหน้า
4. สภาพแวดล้อมนี้ใช้ `mcr.microsoft.com/devcontainers/universal:2.13`โดยเลือก Python 3.14.11 ผ่านฟีเจอร์ Python

## การปรับใช้และการเผยแพร่

นี่คือคลังเก็บเพื่อการเรียนรู้ จึงไม่มีขั้นตอนการปรับใช้ ผู้เรียนเข้าถึงหลักสูตรได้ผ่าน:

1. **คลังเก็บ GitHub**: เข้าถึงโค้ดและเอกสารได้โดยตรง
2. **GitHub Codespaces**: สภาพแวดล้อมสำหรับพัฒนาที่พร้อมใช้งานทันที พร้อมการตั้งค่าที่กำหนดไว้ล่วงหน้า
3. **Microsoft Learn**: เนื้อหาอาจได้รับการเผยแพร่ซ้ำบนแพลตฟอร์มการเรียนรู้อย่างเป็นทางการ
4. **docsify**: เว็บไซต์เอกสารที่สร้างจาก Markdown (ดู `docsifytopdf.js` และ `package.json`)

### การสร้างเว็บไซต์เอกสาร

```bash
# Generate PDF from documentation (if needed)
npm run convert
```

## การแก้ไขปัญหา

### ปัญหาที่พบบ่อย

**ข้อผิดพลาดในการนำเข้า Python**:
- ตรวจสอบว่าได้เปิดใช้งานสภาพแวดล้อมเสมือนแล้ว
- เรียกใช้ `pip install -r requirements.txt`
- ตรวจสอบว่าเวอร์ชัน Python คือ 3.12 หรือใหม่กว่า (แนะนำเวอร์ชัน 3.14.11)

**ข้อผิดพลาดในการสร้าง TypeScript**:
- เรียกใช้ `npm install` ในไดเรกทอรีของแอปที่ระบุ
- ตรวจสอบว่าเวอร์ชัน Node.js เข้ากันได้
- ล้าง `node_modules` และติดตั้งใหม่หากจำเป็น

**ข้อผิดพลาดในการรับรองความถูกต้องของ API**:
- ตรวจสอบว่า `.env` ไฟล์มีอยู่และมีค่าที่ถูกต้อง
- ตรวจสอบว่า API keys ถูกต้องและยังไม่หมดอายุ
- ตรวจสอบว่า URL ของปลายทางถูกต้องสำหรับภูมิภาคของคุณ

**ตัวแปรสภาพแวดล้อมที่ขาดหายไป**:
- คัดลอก `.env.copy` ไปยัง `.env`
- กรอกค่าที่จำเป็นทั้งหมดสำหรับบทเรียนที่คุณกำลังทำ
- เริ่มแอปพลิเคชันของคุณใหม่หลังจากอัปเดต `.env`

## แหล่งข้อมูลเพิ่มเติม

- [คู่มือการตั้งค่าหลักสูตร](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst)
- [แนวทางการมีส่วนร่วม](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst)
- [หลักปฏิบัติ](./CODE_OF_CONDUCT.md?WT.mc_id=academic-105485-koreyst)
- [นโยบายความปลอดภัย](./SECURITY.md?WT.mc_id=academic-105485-koreyst)
- [Azure AI Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)
- [ชุดตัวอย่างโค้ดขั้นสูง](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst)

## หมายเหตุเฉพาะโครงการ

- นี่คือ **คลังโค้ดเพื่อการศึกษา** ที่มุ่งเน้นการเรียนรู้ ไม่ใช่โค้ดสำหรับใช้งานจริง
- ตัวอย่างต่าง ๆ ตั้งใจให้เรียบง่ายและมุ่งเน้นการสอนแนวคิด
- คำนึงถึงคุณภาพโค้ดควบคู่กับความชัดเจนในการเรียนรู้
- แต่ละบทเรียนมีเนื้อหาครบถ้วนในตัวเองและสามารถทำได้อย่างอิสระ
- คลังโค้ดนี้รองรับผู้ให้บริการ API หลายราย ได้แก่ Azure OpenAI, OpenAI, Microsoft Foundry Models และผู้ให้บริการแบบออฟไลน์ เช่น Foundry Local และ Ollama
- เนื้อหามีหลายภาษา พร้อมเวิร์กโฟลว์การแปลอัตโนมัติ
- ชุมชนที่มีความเคลื่อนไหวบน Discord สำหรับสอบถามและรับความช่วยเหลือ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->