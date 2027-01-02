# บันทึกการเปลี่ยนแปลง

การเปลี่ยนแปลงสำคัญทั้งหมดของหลักสูตร Generative AI for Beginners มีบันทึกไว้ในไฟล์นี้

รูปแบบนี้อิงตาม [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)เนื่องจากนี่เป็น
หลักสูตรการเรียนรู้ ไม่ใช่แพ็กเกจซอฟต์แวร์ที่มีการกำหนดเวอร์ชัน รายการต่าง ๆ จึงจัดกลุ่มตามวันที่

## [2026-12-04] — ปรับปรุงบทเรียน 17 เรื่องการพัฒนาเอเจนต์

### เปลี่ยนแปลง

- กำหนดให้ Microsoft Agent Framework เป็นเฟรมเวิร์กหลักของบทเรียน 17 แทนที่บทเรียนเดิมเกี่ยวกับ
  executor และโปรเจกต์วิจัย ด้วย Foundry Models การจัดการวงจรชีวิตเอเจนต์
  สิทธิ์ของเครื่องมือ การตรวจสอบการทำงาน และเวิร์กโฟลว์สำหรับสตาร์ทอัพด้านการศึกษา
- เพิ่มตัวอย่างที่ตรึงเวอร์ชัน Python 3.11+ และตัวอย่าง .NET ที่เทียบเท่ากัน โดยใช้ Entra ID เครื่องมือแบบมีชนิด
  และเซสชันที่บันทึกสถานะไว้ พร้อมปรับปรุงคำแนะนำการตั้งค่าที่ใช้ร่วมกันและข้อความอธิบายภาพ
- ระบุการแปลที่สร้างขึ้นและข้อมูลเมตาของภาพไว้สำหรับสร้างใหม่ผ่านเวิร์กโฟลว์
  โดยคงไฟล์ที่แปลแล้วไว้ตามเดิม

## [2026-11-03] — ย้ายออกจาก Azure AI Inference SDK ที่เลิกใช้งานแล้ว

### เปลี่ยนแปลง

- รุ่นเบต้า `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK ถูก
  [เลิกใช้งานเมื่อ 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  ตัวอย่าง Microsoft Foundry Models ในบทเรียน 04, 06, 07, 08, 11 และ 21 (`githubmodels-*` และ
  `js-githubmodels`) ตอนนี้ใช้ SDK ที่เสถียร `openai` กับปลายทาง Foundry `/openai/v1/` สำหรับ
  `client.responses.create()` สำหรับ `gpt-5-mini`และ `client.chat.completions.create()` สำหรับ
  ตัวอย่าง Llama `temperature` และโมเดล Llama ในบทเรียน 21 ตัวอย่างการเรียกใช้เครื่องมือ JS ในบทเรียน 11 ใช้
  รายการ Responses API `function_call` / `function_call_output` แล้ว
- `AZURE_INFERENCE_ENDPOINT` ตอนนี้เป็น URL พื้นฐานของทรัพยากร Foundry
  (`https://<resource-name>.services.ai.azure.com`โดยไม่มี `/models` ส่วนต่อท้าย); ตัวอย่างจะเพิ่ม `/openai/v1/`.
- นำ `azure-ai-inference` ออกจาก `requirements.txt`, `pyproject.toml`และคอนเทนเนอร์สำหรับการพัฒนา
  สภาพแวดล้อม และ `@azure-rest/ai-inference` / `@azure/core-auth` ออกจาก
  `js-githubmodels` `package.json` ไฟล์ที่รากของโปรเจกต์ เพิ่ม `openai` ขั้นต่ำของ Python เป็น `>=1.66.0` (Responses API).

## [2026-07-16] — การตรวจสอบเนื้อหา + ไฟล์ภาพของบทเรียน 09

### เปลี่ยนแปลง

- **บทเรียน 10 (แอป AI แบบ low-code):** อัปเดตลิงก์ `docs.microsoft.com/powerapps/...` Dataverse
  ที่เลิกใช้งานแล้วสองลิงก์ให้ชี้ไปยัง `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (ซึ่งตรวจสอบแล้วว่าใช้งานได้).
- **บทเรียน 17 (เอเจนต์ AI):** ปรับปรุงตัวอย่างโมเดลที่ล้าสมัย (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) และชื่อการปรับใช้ตัวอย่างใน Agent Framework ที่เป็นเพียงข้อความแทน
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **ที่รากของโปรเจกต์ `README.md`:** เพิ่ม `?WT.mc_id=academic-105485-koreyst` รหัสติดตามที่ขาดหายไปในลิงก์
  *Microsoft for Startups* แล้ว
- **ไฟล์ภาพของบทเรียน 09** สร้างใหม่ด้วย `gpt-image` โมเดล: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`และ
  `images/startup.png` (ภาพก่อนแก้ไข/และหลังแก้ไขของตัวอย่างการปรับแต่ง สร้างขึ้นจากการเรียกใช้งานจริง
  `client.images.edit` พร้อมมาสก์ที่สร้างขึ้น).

### ตรวจสอบแล้ว

- ตรวจสอบไฟล์ README ของบทเรียน 01, 03, 05, 12, 14 และ 16 แล้ว โดยทั้งหมดเป็นปัจจุบัน (ใช้ชื่อและลิงก์ Microsoft Foundry ที่ถูกต้อง
  แล้ว); ไม่จำเป็นต้องเปลี่ยนแปลง
- ตรวจสอบ Markdown ทั้ง 41 ไฟล์ในที่เก็บโค้ดทั้งหมด (โดยไม่รวมคำแปล) เพื่อค้นหา
  เส้นทางเอกสารที่เลิกใช้แล้ว `/en-us/` ภาษาของ Microsoft ชื่อผลิตภัณฑ์หรือ/โมเดลที่ล้าสมัย รหัสติดตามที่ขาดหายไป
  และลิงก์สัมพัทธ์ที่เสีย/รวมถึงภาพ มีเพียง *รหัสติดตามของ Microsoft for Startups* ที่ขาดหายไปซึ่ง
  ต้องดำเนินการ ส่วนรายการอื่นทั้งหมดเป็นผลบวกลวงที่ยืนยันแล้ว (ลิงก์คำแปลที่สร้างโดยอัตโนมัติ
  ข้อความแทนที่ถูกใส่หมายเหตุไว้ และ URL เชิงโครงสร้างของบุคคลที่สาม `/en/` ที่เป็นเพียงโครงสร้าง).

## [2026-07-15] — บทเรียน 09 (แอปพลิเคชันภาพ) ปรับเนื้อหาใหม่สำหรับ GPT Image Models

### เปลี่ยนแปลง

- **เขียนบทเรียน 09 “การสร้างแอปพลิเคชันสร้างภาพ” ใหม่"** โดยใช้ **`gpt-image`**
  ตระกูลโมเดลปัจจุบัน (เป็นค่าเริ่มต้น **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` ซึ่งเป็น GA แล้วด้วย)และแทนที่เนื้อหา
  เดิมเกี่ยวกับ DALL·E 2/และ 3 การแก้ไขสำคัญมีดังนี้:
  - `gpt-image` โมเดลส่งคืนภาพในรูปแบบ **base64 (`b64_json`)**, แทน URL อัปเดตตัวอย่างทั้งหมดให้ใช้
    `base64.b64decode(...)` แทนการดาวน์โหลด `url` โดยใช้ `requests`.
  - ปรับเวอร์ชัน API ของภาพเป็น `2025-04-01-preview`.
  - แทนที่หัวข้อ “temperature” ที่สร้างขึ้นมา (โมเดลภาพไม่ได้รับ `temperature`) และ
    เนื้อหาเรื่อง **การสร้างรูปแบบต่าง ๆ** ที่มีเฉพาะ DALL·E-2 ด้วยหัวข้อ **การแก้ไขภาพ** (และมาสก์/การเติมภาพ) แทน
  - อัปเดต `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`ทั้งสองรายการ
    โน้ตบุ๊กสำหรับงานที่ได้รับมอบหมาย (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)และโน้ตบุ๊ก .NET `.dib` แล้ว

### นำออก

- ลบ `python/aoai-app-variation.py` และ `python/oai-app-variation.py` ตัวอย่าง
  (`images.create_variation` เป็นแบบเฉพาะ DALL·E-2 และไม่รองรับโดย `gpt-image`).
- ลบไฟล์ภาพที่ไม่มีการใช้งาน 4 ไฟล์ซึ่งเกี่ยวข้องกับส่วนเปรียบเทียบ temperature ที่นำออก
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- นำ `requests` ที่ไม่จำเป็นออกจากตัวอย่าง Python และ requirements ของบทเรียน

### ตรวจสอบแล้ว

- ทดสอบ `aoai-app.py` ตั้งแต่ต้นจนจบกับโมเดลที่ปรับใช้แล้ว และยืนยันว่าเวิร์กโฟลว์ถอดรหัส base64 `gpt-image-1.5` และบันทึก
  สร้างไฟล์ PNG ได้ โน้ตบุ๊กได้รับการยืนยันว่าเป็น JSON ที่ถูกต้อง/เรียบร้อย

## [2026-07-14] — อัปเดตโมเดลเริ่มต้น + คำแนะนำเกี่ยวกับโมเดล reasoning

### เปลี่ยนแปลง

- **โมเดลแชตเริ่มต้น `gpt-4o-mini` → `gpt-5-mini`** ในตัวอย่างที่เรียกใช้งานได้ของหลักสูตร
  เอกสาร และการกำหนดค่า การเปลี่ยนแปลงนี้อิงตามสถานะวงจรชีวิตของโมเดล: บน Microsoft Foundry
  `gpt-4o-mini` (จะเลิกใช้งานในวันที่ 2026-10-01) และตระกูล `gpt-4.1` ทั้งหมด (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`จะเลิกใช้งานในวันที่ 2026-10-14) กำลังอยู่ในสถานะ **จะเลิกใช้งาน**, ขณะที่ตระกูล **GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) พร้อมใช้งานทั่วไปแล้ว** (จะเลิกใช้งานในวันที่ 2027-02-06)อัปเดตแล้ว:
  - `.env.copy`, `00-course-setup/03-providers.md` (การปรับใช้ที่แนะนำและคำสั่ง `az cognitiveservices`
    สำหรับการปรับใช้)รวมถึงไฟล์ README ของบทเรียน 04, 06, 07 และ 15
  - ตัวอย่าง Python ในบทเรียน 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) และสคริปต์ของบทเรียน 08
  - TypeScript / ตัวอย่าง JavaScript ในบทเรียน 06, 07 และ 11 รวมถึง `.dib` โน้ตบุ๊ก .NET สำหรับ
    บทเรียน 06 และ 07
  - โน้ตบุ๊กงานที่ได้รับมอบหมายในบทเรียน 04, 06, 07 และ 11 (เซลล์โค้ด)รวมถึง `shared/python/api_utils.py`
    ตัวอย่างใน docstring
- **คำแนะนำเกี่ยวกับพารามิเตอร์ของโมเดล reasoning (ซึ่งเป็นโมเดล).** `gpt-5-mini` แบบ *reasoning* ไม่รองรับ **พารามิเตอร์**
  นี้ `temperature`/`top_p`และใช้ `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) แทน `max_tokens`ดังนั้น:
  - นำ `temperature`/`top_p`/`max_tokens` ออกจากตัวอย่างที่ตั้งค่าเริ่มต้นเป็น `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`และไฟล์ README สำหรับ RAG ในบทเรียน 15).
  - เพิ่ม **"โมเดล reasoning ไม่ใช้ `temperature`"** หมายเหตุในบทเรียน 06 เพื่ออธิบายว่า
    โมเดล reasoning ถูกกำกับด้วย **วิศวกรรมพรอมป์ต์ + ตัวควบคุม reasoning** แทนที่จะใช้
    พารามิเตอร์การสุ่ม ขณะที่ `temperature`/`top_p` ยังใช้ได้กับโมเดลที่ไม่ใช่ reasoning
    (GPT-4.x, Mistral, Llama, Phi และโมเดลเปิด).
- **`gpt-5-mini` ไม่ได้ใช้สำหรับบทเรียนสอนการ fine-tuning (บทเรียน 18).** GPT-5 รองรับเฉพาะ
  การ fine-tuning แบบเสริมกำลัง (RFT); บทสอน supervised fine-tuning ในบทเรียน 18 (SFT) ยังคงใช้
  `gpt-4.1-mini`ซึ่งรองรับ SFT/และ DPO
- **ตัวอย่างสาธิต Temperature ใช้โมเดล Llama.** เพื่อสอนเรื่อง `temperature` (ที่โมเดล reasoning
  ปฏิเสธ)จึงใช้โมเดล `Llama-3.3-70B-Instruct` ผ่านปลายทาง Foundry Models และเพิ่มตัวแปรใหม่
  `AZURE_INFERENCE_CHAT_MODEL` ให้กับ `.env.copy`โน้ตบุ๊กในบทเรียน 04/06 `githubmodels` และ
  ตัวอย่าง `06` `js-githubmodels` อ่านค่านั้น (โดยมีค่าเริ่มต้นสำรองเป็น `Llama-3.3-70B-Instruct`) และคง
  `temperature`/`top_p`/`max_tokens` ตัวอย่างสาธิตไว้
- **ตัวอย่าง JS / และ .NET ที่อัปเดตสำหรับ GPT-5.** นำ `temperature`/`top_p`/`max_tokens` ออกจากตัวอย่าง GPT-5
  ใน (`06` `recipe-app` TypeScript `06` `.dib` และ .NET ซึ่งยังเพิ่ม `MaxOutputTokenCount`
  เพื่อไม่ให้เอาต์พุต reasoning ถูกตัดทอน)ตัวอย่าง `06` `js-githubmodels` ใช้ Llama เพื่อคงตัวอย่างสาธิต
  temperature ไว้ ส่วน `.dib` ระบุว่า `Azure.AI.Inference` + โมเดล Llama เป็นวิธีการ
  สาธิต `Temperature` ใน .NET
- คง `gpt-4o-mini` / `gpt-5-mini` ไว้ในกรณีที่ยังถูกต้อง: `tiktoken` ข้อมูลอ้างอิงการเข้ารหัสโทเค็น
  รายการโมเดลที่มีในแค็ตตาล็อก และโมเดลเสียงพูดในบทเรียน 02 (`gpt-4o-transcribe`).
- ตัวอย่าง Mistral ในบทเรียน 20 (Mistral) และบทเรียน 21 (Meta) ยังคงใช้ `temperature`/`max_tokens` เนื่องจากมุ่งเป้าไปที่
  โมเดล Mistral/และ Llama ซึ่งรองรับพารามิเตอร์เหล่านั้น

## [2026-07-06] — ปรับปรุงเนื้อหาให้ทันสมัย

ปรับปรุงเนื้อหาในวงกว้างเพื่อให้หลักสูตรถูกต้องและทันสมัยสำหรับปี 2026 ทั้ง API สมัยใหม่ ชื่อผลิตภัณฑ์ปัจจุบัน และ
ชื่อโมเดล คำแนะนำเกี่ยวกับผู้ให้บริการที่อัปเดตแล้ว และเครื่องมือใหม่เพื่อประสบการณ์นักพัฒนา

### เพิ่ม

- **ส่วน Microsoft Agent Framework** ในบทเรียน `17-ai-agents` ครอบคลุมเอเจนต์แชตเดี่ยว
  เครื่องมือ/การเรียกใช้ฟังก์ชัน Azure OpenAI (และ Microsoft Foundry) การกำหนดค่า และการประสานเวิร์กโฟลว์
  แบบหลายเอเจนต์ (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** อธิบายว่าเป็นผู้ให้บริการแบบออฟไลน์ / บนอุปกรณ์ (ร่วมกับ Ollama) ใน
  `00-course-setup/03-providers.md` และบทเรียน `19-slm`.
- **เวิร์กโฟลว์การผสานรวมอย่างต่อเนื่อง**:
  - `.github/workflows/code-quality.yml` — บังคับใช้ Ruff + Black (กับโมดูลที่ดูแลรักษาอยู่ `shared/`
    และใช้เป็นคำแนะนำสำหรับส่วนอื่น ๆ ของหลักสูตร)รวมถึงการตรวจสอบ ESLint แบบให้คำแนะนำ และงาน pytest
  - `.github/workflows/security.yml` — การวิเคราะห์ CodeQL (สำหรับ Python + JavaScript/และ TypeScript) รวมถึง
    การตรวจสอบ dependency ใน pull request
- **ชุดทดสอบ** ภายใต้ `tests/` — การทดสอบ pytest 41 รายการที่ครอบคลุมโมดูลยูทิลิตีที่ใช้ร่วมกัน
- **ทักษะการย้าย Azure OpenAI → Responses API** ภายใต้
  `.github/skills/azure-openai-to-responses/` ใช้เพื่อเป็นแนวทางในการย้าย API

### เปลี่ยนแปลง

- **Chat Completions API → Responses API** ในตัวอย่างแชต Python และ TypeScript ทั้งหมด
  (`client.responses.create(...)` → `response.output_text`)รวมถึงบทเรียน 04, 06, 07, 11
  15 และ 18 พร้อมไฟล์ README ที่เกี่ยวข้อง
- **GitHub Models → Microsoft Foundry Models** ตลอดทั้งเนื้อหา ลิงก์ และตัวอย่าง GitHub Models
  จะยุติการให้บริการเมื่อสิ้นเดือนกรกฎาคม 2026; ขณะนี้ตัวอย่างชี้ไปยังแค็ตตาล็อกโมเดล Microsoft Foundry และใช้
  ตัวแปร `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` สภาพแวดล้อม
- **`.env.copy`, `AGENTS.md`และเอกสารผู้ให้บริการ** ได้รับการปรับปรุงให้สอดคล้องกับการที่ Azure OpenAI เป็นส่วนหนึ่งของ Microsoft Foundry แล้ว
  และมีการปรับเวอร์ชัน API เริ่มต้นเป็น `2024-10-21`.
- **ตัวอย่าง TypeScript** (บทเรียน 06, 07, 08, 11) ย้ายออกจาก `@azure/openai`
  SDK เบตาที่เลิกใช้แล้วไปยัง `openai` แพ็กเกจ (แอปแชตใช้ Responses API; แอปค้นหาใช้
  ไคลเอ็นต์ embeddings).
- **.NET notebooks** (`dotnet/*.dib`) ใช้มาตรฐานเดียวกันกับ `Azure.AI.OpenAI` **2.1.0**: บทเรียน 06 และ 07
  ใช้ `ChatClient` API ส่วนบทเรียน 08 ใช้ `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)และ
  บทเรียน 09 ใช้ `ImageClient` (`GenerateImage`) ร่วมกับ `gpt-image-1`โดยแทนที่
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` จาก `1.0.0-beta.9`.
- **การปรับชื่อผลิตภัณฑ์ให้ทันสมัย**: "Azure AI Studio” / “Azure AI Foundry” → **Microsoft Foundry**
  (บทเรียน 14, 16, 17) และ “Bing” → **Microsoft Copilot** (บทเรียน 12)ซึ่งชื่อเหล่านั้นอ้างถึง
  ผลิตภัณฑ์ปัจจุบัน
- **DevContainer** (`.devcontainer/`) ขณะนี้มาพร้อมกับส่วนขยาย Pylance, Black, Ruff, ESLint, Prettier และ Copilot
  เปิดใช้การจัดรูปแบบเมื่อบันทึก และติดตั้ง `ruff`, `black`, `mypy`และ `pytest` เพื่อให้การตรวจสอบ CI
  สามารถทำซ้ำได้ในเครื่อง
- **การสร้างภาพ** (บทเรียน 09) แนะนำให้ใช้ `gpt-image-1` สำหรับ Azure (แค็ตตาล็อก Azure ไม่มี
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** อัปเดตให้สะท้อนงานที่เสร็จสมบูรณ์แล้ว (การย้าย API, CI,
  DevContainer, การทดสอบ) และข้อมูลปัจจุบัน (การแปลจัดทำขึ้นโดยอัตโนมัติด้วย
  Azure Co-op Translator; Responses API มาแทนที่ Assistants API).

### แก้ไขแล้ว

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` ขณะนี้จะแสดงผลเป็น
  สตริงว่างเมื่ออินพุตมีเพียงช่องว่าง แทนที่จะแสดงข้อผิดพลาด “สั้นเกินไป” (สอดคล้องกับกรณี
  `None` ดังกล่าว). พบปัญหาและเพิ่มการทดสอบครอบคลุมไว้ในชุดทดสอบใหม่แล้ว
- **ตัวอย่างภาพในบทเรียน 09** — แก้ไขข้อบกพร่องจริง: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  และตัวแปรที่บดบัง `openai` โมดูล
- **โน้ตบุ๊ก RAG ในบทเรียน 15** — ซ่อมแซมการตั้งค่าไคลเอ็นต์ แทนที่ `DataFrame.append`
  ที่ถูกนำออกแล้วด้วย `pd.concat`และปรับการใช้งาน SDK รุ่นเก่าให้ทันสมัย
- เลิกใช้แล้ว / ชื่อโมเดลที่ยุติการให้บริการแล้ว (`gpt-3.5-turbo`, `gpt-35-turbo`) แทนที่ด้วย `gpt-4o-mini`
  ในตัวอย่างที่ใช้งานอยู่; คงผลลัพธ์การปรับแต่งแบบ fine-tuning ในอดีตของบทเรียน 18 ไว้พร้อมคำอธิบาย
  แทนที่จะเขียนใหม่

### เลิกใช้แล้ว / หมายเหตุ

- **ตัวอย่าง Microsoft Foundry Models** ที่ใช้ `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — ส่วน `githubmodels-*` และ `js-githubmodels` ตัวอย่างและบทเรียน 19, 20,
  และ 21 — ยังคงใช้ Model Inference API ซึ่งไม่ **รองรับ** Responses API โดยตั้งใจ
  ให้คงใช้ SDK ดังกล่าวต่อไป
- `AzureOpenAI()` ยังคงเก็บไว้ตามความเหมาะสม (สำหรับ embeddings และการสร้างภาพ),
  เนื่องจากเวิร์กโฟลว์เหล่านี้ไม่ได้เป็นส่วนหนึ่งของการย้ายไปใช้ Responses API
- `text-embedding-ada-002` ยังคงเก็บการอ้างอิงไว้เมื่อดัชนี embedding ที่คำนวณไว้ล่วงหน้าต้องพึ่งพาการอ้างอิงเหล่านั้น

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->