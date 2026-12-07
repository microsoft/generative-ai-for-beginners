# บันทึกการเปลี่ยนแปลง

ไฟล์นี้บันทึกการเปลี่ยนแปลงสำคัญทั้งหมดของหลักสูตร Generative AI for Beginners

รูปแบบอ้างอิงจาก [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). เนื่องจากหลักสูตรนี้เป็น
หลักสูตรการเรียนรู้ ไม่ใช่แพ็กเกจซอฟต์แวร์ที่มีการกำหนดเวอร์ชัน รายการจึงจัดกลุ่มตามวันที่

## [2026-12-04] — ปรับปรุงการพัฒนาเอเจนต์ในบทเรียน 17

### เปลี่ยนแปลง

- กำหนดให้ Microsoft Agent Framework เป็นเฟรมเวิร์กหลักของบทเรียน 17 โดยแทนที่
  บทสอน executor และโครงการวิจัยแบบเดิมด้วย Foundry Models และการจัดการ
  วงจรชีวิตของเอเจนต์ สิทธิ์ของเครื่องมือ ความสามารถในการสังเกตการณ์ และเวิร์กโฟลว์สำหรับสตาร์ทอัพด้านการศึกษา
- เพิ่มตัวอย่าง Python 3.11+ ที่ตรึงเวอร์ชันไว้ และตัวอย่าง .NET ที่เทียบเท่ากัน โดยใช้ Entra ID เครื่องมือที่ระบุชนิด
  และเซสชันที่บันทึกไว้ พร้อมปรับปรุงคำแนะนำการตั้งค่าร่วมและข้อความ alt ของรูปภาพ
- ระบุคำแปลที่สร้างขึ้นและข้อมูลเมตาของรูปภาพเพื่อให้เวิร์กโฟลว์สร้างใหม่
  ไฟล์คำแปลยังคงไม่เปลี่ยนแปลง

## [2026-11-03] — ย้ายออกจาก Azure AI Inference SDK ที่เลิกใช้งานแล้ว

### เปลี่ยนแปลง

- SDK รุ่นเบตา `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) ได้
  [เลิกใช้งานเมื่อ 2026-08-26](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  ตัวอย่าง Microsoft Foundry Models ในบทเรียน 04, 06, 07, 08, 11 และ 21 (`githubmodels-*` และ
  `js-githubmodels`) ขณะนี้ใช้ SDK `openai` รุ่นเสถียรกับ `/openai/v1/` endpoint ของ Foundry:
  `client.responses.create()` สำหรับ `gpt-5-mini`, และ `client.chat.completions.create()` สำหรับ
  ตัวอย่าง Llama `temperature` และโมเดล Llama ในบทเรียน 21 ส่วนตัวอย่างการเรียกใช้เครื่องมือด้วย JS ในบทเรียน 11 ขณะนี้ใช้
  รายการของ Responses API `function_call` / `function_call_output` แล้ว
- `AZURE_INFERENCE_ENDPOINT` ขณะนี้เป็น URL ฐานของทรัพยากร Foundry
  (`https://<resource-name>.services.ai.azure.com`, ไม่มีส่วนต่อท้าย `/models` ต่อท้าย); ตัวอย่างจะเติม `/openai/v1/`.
- นำ `azure-ai-inference` ออกจาก `requirements.txt`, `pyproject.toml`, และสภาพแวดล้อมของ dev container
  และนำ `@azure-rest/ai-inference` / `@azure/core-auth` ออกจากไฟล์ที่รากของโปรเจกต์และ
  `js-githubmodels` `package.json` ปรับเวอร์ชันขั้นต่ำของ Python `openai` เป็น `>=1.66.0` (Responses API).

## [2026-07-16] — ตรวจสอบความถูกต้องของเนื้อหาและไฟล์รูปภาพบทเรียน 09

### เปลี่ยนแปลง

- **บทเรียน 10 (แอป AI แบบ low-code):** อัปเดตลิงก์ Dataverse ที่เลิกใช้แล้วสองลิงก์ `docs.microsoft.com/powerapps/...` เป็นลิงก์
  ปัจจุบัน `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (ตรวจสอบแล้วว่าใช้งานได้).
- **บทเรียน 17 (เอเจนต์ AI):** ปรับปรุงตัวอย่างโมเดลที่ล้าสมัย (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) และชื่อ deployment ตัวอย่างในตัวอย่าง Agent Framework ให้ทันสมัย
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **ไฟล์ที่รากของโปรเจกต์ `README.md`:** เพิ่ม ID ติดตามที่ขาดหายไป `?WT.mc_id=academic-105485-koreyst` ในลิงก์
  *Microsoft for Startups* แล้ว
- **ไฟล์รูปภาพบทเรียน 09** สร้างใหม่ด้วยโมเดล `gpt-image` ได้แก่ `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, และ
  `images/startup.png` (ภาพก่อน/หลังของตัวอย่างการแก้ไขสร้างขึ้นผ่านการเรียก
  `client.images.edit` จริงด้วยมาสก์ที่สร้างขึ้น).

### ตรวจสอบแล้ว

- ตรวจสอบ README ของบทเรียน 01, 03, 05, 12, 14 และ 16 แล้ว พบว่าเป็นข้อมูลปัจจุบันทั้งหมด (ใช้ชื่อและลิงก์ Microsoft Foundry
  ที่ถูกต้อง); ไม่จำเป็นต้องเปลี่ยนแปลง
- ตรวจสอบความถูกต้องของ markdown ทั้งหมด 41 ไฟล์ใน repo (ไม่รวมคำแปล) โดยตรวจหา
  พาธเอกสารที่เลิกใช้แล้ว `/en-us/` locale ของ Microsoft ชื่อผลิตภัณฑ์/ชื่อโมเดลที่ล้าสมัย ID
  ติดตามที่ขาดหายไป และลิงก์สัมพัทธ์/รูปภาพที่เสีย พบว่ามีเพียง ID ติดตามของ *Microsoft for Startups* ที่ขาดหายไปและ
  ต้องแก้ไข ส่วนรายการอื่นที่ถูกแจ้งเตือนยืนยันแล้วว่าเป็นผลบวกลวง (ลิงก์คำแปลที่สร้างอัตโนมัติ
  ข้อความตัวอย่างที่ใส่ไว้ในคอมเมนต์ และ URL `/en/` เชิงโครงสร้างของบุคคลที่สาม).

## [2026-07-15] — บทเรียน 09 (แอปพลิเคชันรูปภาพ) เขียนใหม่สำหรับโมเดล GPT Image

### เปลี่ยนแปลง

- **เขียนบทเรียน 09 "การสร้างแอปพลิเคชันสร้างรูปภาพ"** ใหม่โดยใช้ตระกูลโมเดล **`gpt-image`**
  ปัจจุบันเป็นหลัก (ค่าเริ่มต้นคือ **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` เปิดให้ใช้งานทั่วไปแล้วเช่นกัน), แทนที่เนื้อหา
  DALL·E 2/3 แบบเดิม การแก้ไขสำคัญ:
  - `gpt-image` โมเดลส่งคืนรูปภาพเป็น **base64 (`b64_json`)**, ไม่ใช่ URL อัปเดตตัวอย่างทั้งหมดให้ใช้
    `base64.b64decode(...)` แทนการดาวน์โหลด `url` ด้วย `requests`.
  - ปรับเวอร์ชัน image API เป็น `2025-04-01-preview`.
  - แทนที่ส่วน "temperature" ที่แต่งขึ้น (โมเดลรูปภาพไม่รับ `temperature`) และ
    เนื้อหาเรื่อง **variations** ของรูปภาพที่ใช้ได้เฉพาะกับ DALL·E 2 ด้วยส่วน **การแก้ไขรูปภาพ** (มาสก์/inpainting) แทน
  - อัปเดต `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, โน้ตบุ๊ก
    แบบฝึกหัดทั้งสอง (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`), และโน้ตบุ๊ก .NET `.dib` แล้ว

### นำออก

- ลบตัวอย่าง `python/aoai-app-variation.py` และ `python/oai-app-variation.py` ที่ล้าสมัย
  (`images.create_variation` ใช้ได้เฉพาะกับ DALL·E 2 และไม่รองรับโดย `gpt-image`).
- ลบไฟล์รูปภาพที่ไม่มีการใช้งาน 4 ไฟล์ซึ่งเกี่ยวข้องกับส่วนเปรียบเทียบ temperature ที่นำออกไป
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- นำ dependency `requests` ที่ไม่จำเป็นออกจากตัวอย่าง Python และ requirements ของบทเรียน

### ตรวจสอบแล้ว

- เรียกใช้ `aoai-app.py` แบบครบวงจรกับโมเดล `gpt-image-1.5` ที่ deploy แล้ว และยืนยันว่าขั้นตอน
  ถอดรหัส/บันทึก base64 สร้างไฟล์ PNG ได้ พร้อมยืนยันว่าโน้ตบุ๊กเป็น JSON ที่ถูกต้อง

## [2026-07-14] — อัปเดตโมเดลเริ่มต้นและคำแนะนำสำหรับโมเดลใช้เหตุผล

### เปลี่ยนแปลง

- **โมเดลแชตเริ่มต้น `gpt-4o-mini` → `gpt-5-mini`** ในตัวอย่างที่รันได้ เอกสาร
  และการกำหนดค่าทั่วทั้งหลักสูตร การเปลี่ยนแปลงนี้เกิดจากสถานะวงจรชีวิตของโมเดล: บน Microsoft Foundry
  `gpt-4o-mini` (เลิกใช้งานวันที่ 2026-10-01) และ `gpt-4.1` ทั้งตระกูล (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, เลิกใช้งานวันที่ 2026-10-14) มีสถานะ **กำลังเลิกใช้งาน**, ในขณะที่ **ตระกูล GPT-5
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) เปิดให้ใช้งานทั่วไปแล้ว** (เลิกใช้งานวันที่ 2027-02-06). อัปเดตแล้ว:
  - `.env.copy`, `00-course-setup/03-providers.md` (deployment ที่แนะนำและคำสั่ง `az cognitiveservices`
    สำหรับ deploy), รวมถึง README ของบทเรียน 04, 06, 07 และ 15
  - ตัวอย่าง Python ในบทเรียน 06 (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) และสคริปต์บทเรียน 08
  - ตัวอย่าง TypeScript / JavaScript ในบทเรียน 06, 07 และ 11 รวมถึงโน้ตบุ๊ก .NET `.dib` สำหรับ
    บทเรียน 06 และ 07
  - โน้ตบุ๊กแบบฝึกหัดในบทเรียน 04, 06, 07 และ 11 (เซลล์โค้ด), รวมถึงตัวอย่างใน docstring `shared/python/api_utils.py`
    ด้วย
- **คำแนะนำเกี่ยวกับพารามิเตอร์ของโมเดลใช้เหตุผล (ใหม่).** `gpt-5-mini` เป็นโมเดล *ใช้เหตุผล* จึง **ไม่**
  รองรับ `temperature`/`top_p`, และใช้ `max_completion_tokens` (chat completions) /
  `max_output_tokens` (Responses API) แทน `max_tokens`. ดังนั้น:
  - นำ `temperature`/`top_p`/`max_tokens` ออกจากตัวอย่างที่ขณะนี้ใช้ `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`เป็นค่าเริ่มต้น รวมถึง README เรื่อง RAG ของบทเรียน 15).
  - เพิ่มหมายเหตุ **"โมเดลใช้เหตุผลไม่ใช้ `temperature`"** ในบทเรียน 06 โดยอธิบายว่า
    โมเดลใช้เหตุผลควบคุมได้ด้วย **วิศวกรรมพรอมป์และตัวควบคุมการใช้เหตุผล** แทน
    พารามิเตอร์การสุ่ม ขณะที่ `temperature`/`top_p` ยังใช้ได้กับโมเดลที่ไม่ใช่โมเดลใช้เหตุผล
    (GPT-4.x, Mistral, Llama, Phi และโมเดลแบบเปิด).
- **`gpt-5-mini` ไม่ใช้ในบทสอนการ fine-tune (บทเรียน 18).** GPT-5 รองรับเฉพาะ
  การ fine-tune แบบเสริมกำลัง (RFT); บทสอนการ fine-tune แบบมีผู้สอนในบทเรียน 18 (SFT) ยังคงใช้
  `gpt-4.1-mini`, ซึ่งรองรับ SFT/DPO
- **ตัวอย่าง temperature ใช้โมเดล Llama.** เพื่อให้ยังสอนเรื่อง `temperature` (ซึ่งโมเดลใช้เหตุผล
  ไม่ยอมรับ)ได้ จึงใช้โมเดล `Llama-3.3-70B-Instruct` ผ่าน endpoint ของ Foundry Models เพิ่มตัวแปร
  `AZURE_INFERENCE_CHAT_MODEL` ใหม่ใน `.env.copy`; โน้ตบุ๊กบทเรียน 04/06 `githubmodels` และ
  ตัวอย่าง `06` `js-githubmodels` อ่านค่าตัวแปรนี้ (หากไม่มีจะใช้ `Llama-3.3-70B-Instruct`) และยังคงตัวอย่าง
  `temperature`/`top_p`/`max_tokens` ไว้
- **JS / อัปเดตตัวอย่าง .NET สำหรับ GPT-5.** นำ `temperature`/`top_p`/`max_tokens` ออกจากตัวอย่าง GPT-5
  ได้แก่ (`06` `recipe-app` TypeScript, `06` `.dib` .NET - ซึ่งเพิ่ม `MaxOutputTokenCount`
  ด้วยเพื่อไม่ให้ผลลัพธ์การใช้เหตุผลถูกตัดทอน). ตัวอย่าง `06` `js-githubmodels` ขณะนี้ใช้ Llama เพื่อคงตัวอย่าง
  temperature ไว้ ส่วน `.dib` ระบุว่า `Azure.AI.Inference` ร่วมกับโมเดล Llama เป็นวิธี
  สาธิต `Temperature` ใน .NET
- คง `gpt-4o-mini` / `gpt-5-mini` ไว้ในจุดที่ยังถูกต้อง ได้แก่ `tiktoken` ข้อมูลอ้างอิงการเข้ารหัสโทเคน
  รายการความพร้อมใช้งานในแค็ตตาล็อกโมเดล และโมเดลเสียงในบทเรียน 02 (`gpt-4o-transcribe`).
- ตัวอย่างบทเรียน 20 (Mistral) และ 21 (Meta) ยังคงใช้ `temperature`/`max_tokens` เพราะมุ่งใช้กับโมเดล
  Mistral/Llama ซึ่งรองรับพารามิเตอร์เหล่านั้น

## [2026-07-06] — ปรับปรุงเนื้อหาให้ทันสมัย

ปรับปรุงเนื้อหาในวงกว้างเพื่อให้หลักสูตรถูกต้องสำหรับปี 2026: API ที่ทันสมัย ชื่อผลิตภัณฑ์และ
ชื่อโมเดลปัจจุบัน คำแนะนำผู้ให้บริการที่อัปเดต และเครื่องมือใหม่เพื่อประสบการณ์ของนักพัฒนา

### เพิ่ม

- **Microsoft Agent Framework** ส่วนในบทเรียน `17-ai-agents` ซึ่งครอบคลุมเอเจนต์แชตเดี่ยว
  เครื่องมือ/การเรียกใช้ฟังก์ชัน การกำหนดค่า Azure OpenAI (Microsoft Foundry) และการประสาน
  เวิร์กโฟลว์หลายเอเจนต์ (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** บันทึกเป็นผู้ให้บริการแบบออฟไลน์ / บนอุปกรณ์ (ควบคู่กับ Ollama) ใน
  `00-course-setup/03-providers.md` และบทเรียน `19-slm`.
- **เวิร์กโฟลว์การผสานรวมอย่างต่อเนื่อง**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (บังคับใช้กับโมดูล `shared/`
    ที่ดูแลอยู่ และแจ้งเตือนในส่วนอื่นของหลักสูตร), การตรวจสอบ ESLint แบบแจ้งเตือน และงาน pytest
  - `.github/workflows/security.yml` — การวิเคราะห์ CodeQL (Python + JavaScript/TypeScript) และ
    การตรวจสอบ dependency ใน pull request
- **ชุดทดสอบ** ใน `tests/` — การทดสอบ pytest 41 รายการที่ครอบคลุมโมดูลยูทิลิตีร่วม
- **ทักษะการย้ายจาก Azure OpenAI → Responses API** ใน
  `.github/skills/azure-openai-to-responses/` ใช้เป็นแนวทางในการย้าย API

### เปลี่ยนแปลง

- **Chat Completions API → Responses API** ในตัวอย่างแชต Python และ TypeScript ทั้งหมด
  (`client.responses.create(...)` → `response.output_text`), รวมถึงบทเรียน 04, 06, 07, 11,
  15 และ 18 พร้อม README ของบทเรียนเหล่านั้น
- **GitHub Models → Microsoft Foundry Models** ตลอดทั้งเนื้อหา ลิงก์ และตัวอย่าง GitHub Models
  จะยุติการให้บริการเมื่อสิ้นเดือนกรกฎาคม 2026; ตัวอย่างตอนนี้ชี้ไปยังแค็ตตาล็อกโมเดล Microsoft Foundry และใช้
  ตัวแปร `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` สภาพแวดล้อม
- **`.env.copy`, `AGENTS.md`, และเอกสารผู้ให้บริการ** ได้รับการปรับปรุงให้สอดคล้องกับการที่ Azure OpenAI เป็นส่วนหนึ่งของ
  Microsoft Foundry แล้ว และปรับเวอร์ชัน API เริ่มต้นเป็น `2024-10-21`.
- **ตัวอย่าง TypeScript** (บทเรียน 06, 07, 08, 11) ย้ายออกจาก `@azure/openai`
  SDK รุ่นเบตาที่เลิกใช้แล้วไปยัง `openai` แพ็กเกจ (แอปแชตใช้ Responses API; แอปค้นหาใช้
  ไคลเอ็นต์ embeddings).
- **.สมุดบันทึก .NET** (`dotnet/*.dib`) ใช้เป็นมาตรฐาน `Azure.AI.OpenAI` **2.1.0**: บทเรียน 06 และ 07
  ใช้ `ChatClient` API, บทเรียน 08 ใช้ `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), และ
  บทเรียน 09 ใช้ `ImageClient` (`GenerateImage`) ร่วมกับ `gpt-image-1`, แทนที่
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` รุ่นเดิมจาก `1.0.0-beta.9`.
- **การปรับชื่อผลิตภัณฑ์ให้ทันสมัย**: "Azure AI Studio" / "Azure AI Foundry" → **Microsoft Foundry**
  (บทเรียน 14, 16, 17) และ "Bing" → **Microsoft Copilot** (บทเรียน 12), ซึ่งคำเหล่านั้นหมายถึงผลิตภัณฑ์
  ที่ใช้อยู่ในปัจจุบัน
- **DevContainer** (`.devcontainer/`) ตอนนี้มาพร้อมกับ Pylance, Black, Ruff, ESLint, Prettier และส่วนขยาย Copilot
  เปิดใช้การจัดรูปแบบเมื่อบันทึก และติดตั้ง `ruff`, `black`, `mypy`, และ `pytest` เพื่อให้การตรวจสอบ CI
  สามารถทำซ้ำได้ในเครื่อง
- **การสร้างภาพ** (บทเรียน 09) แนะนำ `gpt-image-1` สำหรับ Azure (แค็ตตาล็อก Azure เลิกให้บริการ
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** อัปเดตให้สะท้อนงานที่เสร็จสมบูรณ์แล้ว (การย้าย API, CI,
  DevContainer, การทดสอบ) และข้อมูลปัจจุบัน (การแปลจัดทำขึ้นโดยอัตโนมัติด้วย
  Azure Co-op Translator; Responses API เข้ามาแทนที่ Assistants API).

### แก้ไขแล้ว

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` ตอนนี้ส่งคืน
  สตริงว่างสำหรับอินพุตที่มีแต่ช่องว่าง แทนที่จะแสดงข้อผิดพลาด "สั้นเกินไป" (สอดคล้องกับ
  `None` กรณีดังกล่าว). พบปัญหาและครอบคลุมในชุดทดสอบใหม่แล้ว
- **ตัวอย่างภาพในบทเรียน 09** — แก้ไขข้อบกพร่องจริง: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  และตัวแปรที่ใช้ชื่อซ้ำกับ `openai` โมดูล
- **สมุดบันทึก RAG ในบทเรียน 15** — ซ่อมแซมการตั้งค่าไคลเอ็นต์ แทนที่ `DataFrame.append`
  ที่ถูกนำออกแล้ว `pd.concat`, และปรับการใช้งาน SDK แบบเดิมให้ทันสมัย
- ที่เลิกใช้แล้ว / ชื่อโมเดลที่ยุติการให้บริการ (`gpt-3.5-turbo`, `gpt-35-turbo`) แทนที่ด้วย `gpt-4o-mini`
  ในตัวอย่างที่ยังใช้งานอยู่; ผลลัพธ์การปรับแต่งโมเดลในอดีตของบทเรียน 18 ยังคงไว้พร้อมคำอธิบายประกอบ
  แทนที่จะเขียนใหม่

### เลิกใช้แล้ว / หมายเหตุ

- **ตัวอย่าง Microsoft Foundry Models** ที่ใช้ `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK (`client.complete()`) — `githubmodels-*` และ `js-githubmodels` ตัวอย่างและบทเรียน 19, 20,
  และ 21 — ยังคงใช้ Model Inference API ซึ่งไม่ **รองรับ** Responses API ตัวอย่างเหล่านี้จึง
  ยังคงใช้ SDK นั้นไว้โดยตั้งใจ
- `AzureOpenAI()` ตั้งใจคงไว้ในกรณีที่ยังเหมาะสม (embeddings และการสร้างภาพ),
  เนื่องจากเวิร์กโฟลว์เหล่านี้ไม่ได้เป็นส่วนหนึ่งของการย้ายไปใช้ Responses API
- `text-embedding-ada-002` ยังคงมีการอ้างอิงไว้ในกรณีที่ดัชนี embeddings ที่คำนวณไว้ล่วงหน้าต้องอาศัยสิ่งเหล่านั้น

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->