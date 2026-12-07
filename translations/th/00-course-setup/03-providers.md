# การเลือกและการกำหนดค่าโปรไวเดอร์ LLM 🔑

แบบฝึกหัด **อาจจะ** ถูกตั้งค่าให้ทำงานกับการปรับใช้ Large Language Model (LLM) หนึ่งตัวขึ้นไปผ่านโปรไวเดอร์บริการที่รองรับเช่น OpenAI, Azure หรือ Hugging Face ซึ่งโปรไวเดอร์เหล่านี้จัดเตรียม _endpoint โฮสต์_ (API) ที่เราสามารถเข้าถึงได้โดยโปรแกรมด้วยข้อมูลรับรองที่ถูกต้อง (API key หรือ token) ในคอร์สนี้ เราจะพูดถึงโปรไวเดอร์เหล่านี้:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) พร้อมโมเดลที่หลากหลาย รวมถึงซีรีส์ GPT รุ่นหลัก
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) สำหรับโมเดล OpenAI โดยเน้นความพร้อมใช้งานระดับองค์กร
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) สำหรับโมเดลจาก OpenAI, Meta, Mistral, Cohere, Microsoft และอื่นๆ โดยรองรับการยืนยันตัวตนด้วย Microsoft Entra ID หรือคีย์ API ของทรัพยากรตามที่ปลายทางรองรับ
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) สำหรับโมเดลโอเพนซอร์สและเซิร์ฟเวอร์การอนุมาน
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) หรือ [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) หากคุณต้องการเรียกใช้โมเดลแบบออฟไลน์ทั้งหมดบนอุปกรณ์ของคุณเอง โดยไม่จำเป็นต้องสมัครใช้บริการคลาวด์

**คุณจะต้องใช้บัญชีของคุณเองสำหรับแบบฝึกหัดเหล่านี้** แบบฝึกหัดเป็นทางเลือก ดังนั้นคุณสามารถเลือกตั้งค่าโปรไวเดอร์หนึ่งตัว ทั้งหมด หรือไม่มีเลย ตามความสนใจของคุณ แนะแนวสำหรับการสมัครใช้งาน:

| สมัครใช้งาน | ค่าใช้จ่าย | คีย์ API | สนามทดลอง | ความคิดเห็น |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [ราคา](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [คิดค่าบริการตามโปรเจกต์](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [ไม่ต้องเขียนโค้ด, เว็บ](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | มีหลายโมเดลให้เลือก |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [ราคา](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [เริ่มต้นใช้งาน SDK อย่างรวดเร็ว](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [เริ่มต้นใช้งาน Studio อย่างรวดเร็ว](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [ต้องยื่นขอสิทธิ์เข้าถึงล่วงหน้า](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [ราคา](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [ตั้งค่าโปรเจกต์](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [สนามทดลอง Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | ต้องมีการสมัครใช้งาน Azure; ตรวจสอบค่าใช้จ่ายของโมเดล/เครื่องมือ สิทธิ์ในการทดลองใช้ และโควตา |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [ราคา](https://huggingface.co/pricing) | [โทเค็นการเข้าถึง](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat มีโมเดลให้เลือกจำกัด](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | ฟรี (ทำงานบนอุปกรณ์ของคุณ) | ไม่จำเป็น | [CLI/SDK ในเครื่อง](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | ทำงานแบบออฟไลน์ได้เต็มรูปแบบ, ปลายทางที่เข้ากันได้กับ OpenAI |
| | | | | |

ทำตามคำแนะนำด้านล่างเพื่อ _กำหนดค่า_ ที่เก็บนี้สำหรับใช้งานกับโปรไวเดอร์ต่าง ๆ แบบฝึกหัดที่ต้องการโปรไวเดอร์เฉพาะจะมีหนึ่งในแท็กเหล่านี้ในชื่อไฟล์:

- `aoai` - ต้องใช้ endpoint และ key ของ Azure OpenAI
- `oai` - ต้องใช้ endpoint และ key ของ OpenAI
- `hf` - ต้องใช้โทเค็น Hugging Face
- `githubmodels` - คำนำหน้าชื่อไฟล์แบบเดิม; ตัวอย่างที่ย้ายข้อมูลเหล่านี้ต้องใช้ endpoint และ key ของ Microsoft Foundry Models

คุณสามารถกำหนดค่าโปรไวเดอร์หนึ่งตัว ไม่มีเลย หรือทั้งหมด แบบฝึกหัดที่เกี่ยวข้องจะแจ้งข้อผิดพลาดหากไม่มีข้อมูลรับรอง

## สร้างไฟล์ `.env`

เราสมมติว่าคุณได้อ่านคำแนะนำข้างต้นและสมัครใช้โปรไวเดอร์ที่เกี่ยวข้องแล้ว พร้อมได้รับข้อมูลรับรองการตรวจสอบสิทธิ์ที่จำเป็น (API_KEY หรือ token) ในกรณีของ Azure OpenAI เราสมมติว่าคุณมีการปรับใช้บริการ Azure OpenAI ที่ถูกต้อง (endpoint) พร้อมโมเดล GPT อย่างน้อยหนึ่งโมเดลสำหรับการสร้างการสนทนา

ขั้นตอนถัดไปคือการกำหนดค่า **ตัวแปรสภาพแวดล้อมท้องถิ่นของคุณ** ดังนี้:

1. ดูในโฟลเดอร์รากเพื่อหาไฟล์ `.env.copy` ซึ่งควรมีเนื้อหาดังนี้:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your chat completion model deployment name here, e.g. gpt-5-mini>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. คัดลอกไฟล์นั้นไปยัง `.env` โดยใช้คำสั่งด้านล่าง ไฟล์นี้ถูก _gitignore_ ไว้ เพื่อเก็บรักษาข้อมูลลับให้ปลอดภัย

   ```bash
   cp .env.copy .env
   ```

3. กรอกค่า (แทนที่ตัวแทนค่าทางด้านขวาของ `=`) ตามที่อธิบายไว้ในส่วนถัดไป

4. (ไม่บังคับ) หากคุณใช้ GitHub Codespaces คุณสามารถบันทึกตัวแปรสภาพแวดล้อมเป็น _Codespaces secrets_ ที่เชื่อมโยงกับ repository นี้ได้ ในกรณีนั้น คุณไม่จำเป็นต้องตั้งค่าไฟล์ .env ในเครื่อง **อย่างไรก็ตาม โปรดทราบว่าตัวเลือกนี้ใช้ได้เฉพาะเมื่อคุณใช้ GitHub Codespaces เท่านั้น** คุณยังคงต้องตั้งค่าไฟล์ .env หากใช้ Docker Desktop แทน

## เติมไฟล์ `.env`

มาดูตัวแปรต่าง ๆ เพื่อเข้าใจว่าแต่ละตัวแทนอะไร:

| ตัวแปร  | คำอธิบาย  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | นี่คือโทเค็นการเข้าถึงของผู้ใช้ที่คุณตั้งค่าไว้ในโปรไฟล์ |
| OPENAI_API_KEY | นี่คือคีย์การอนุญาตสำหรับใช้บริการกับปลายทาง OpenAI ที่ไม่ใช่ Azure |
| AZURE_OPENAI_API_KEY | นี่คือคีย์การอนุญาตสำหรับใช้บริการดังกล่าว |
| AZURE_OPENAI_ENDPOINT | นี่คือปลายทางที่ปรับใช้สำหรับทรัพยากร Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | นี่คือปลายทางการปรับใช้โมเดล _การสร้างข้อความ_ |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | นี่คือปลายทางการปรับใช้โมเดล _การฝังข้อความ_ |
| AZURE_INFERENCE_ENDPOINT | นี่คือปลายทางพื้นฐานของทรัพยากร Microsoft Foundry ของคุณ (เช่น `https://<resource-name>.services.ai.azure.com`) ซึ่งใช้สำหรับ Microsoft Foundry Models ตัวอย่างจะต่อท้าย `/openai/v1/` เข้ากับปลายทางนี้ |
| AZURE_INFERENCE_CREDENTIAL | นี่คือคีย์ API สำหรับโปรเจ็กต์ Microsoft Foundry ของคุณ |
| | |

หมายเหตุ: ตัวแปร Azure OpenAI สองตัวสุดท้ายเป็นตัวแทนโมเดลเริ่มต้นสำหรับการสร้างการสนทนา (text generation) และการค้นหาวกเตอร์ (embeddings) ตามลำดับ คำแนะนำในการตั้งค่าจะถูกกำหนดในแบบฝึกหัดที่เกี่ยวข้อง

## กำหนดค่า Azure OpenAI: จาก Portal

> **หมายเหตุ:** บริการ Azure OpenAI ตอนนี้เป็นส่วนหนึ่งของ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ทรัพยากรและการปรับใช้ยังปรากฏใน Azure Portal แต่การจัดการโมเดลในชีวิตประจำวัน (การปรับใช้, playground, การติดตาม) จะเกิดใน Foundry portal แทน "Azure OpenAI Studio" รุ่นเก่า

ค่าของ endpoint และคีย์ของ Azure OpenAI จะพบได้ใน [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) ดังนั้นเรามาเริ่มต้นที่นั่น

1. ไปที่ [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. คลิกตัวเลือก **Keys and Endpoint** ในแถบด้านข้าง (เมนูด้านซ้าย)
1. คลิก **Show Keys** - คุณจะเห็นดังนี้: KEY 1, KEY 2 และ Endpoint
1. ใช้ค่า KEY 1 สำหรับ AZURE_OPENAI_API_KEY
1. ใช้ค่า Endpoint สำหรับ AZURE_OPENAI_ENDPOINT

ต่อไป เราต้องการ endpoint ของโมเดลเฉพาะที่เราปรับใช้

1. คลิกตัวเลือก **Model deployments** ในแถบด้านข้าง (เมนูซ้าย) สำหรับทรัพยากร Azure OpenAI
1. ในหน้าปลายทาง คลิก **Go to Microsoft Foundry portal** (หรือ **Manage Deployments** ขึ้นกับประเภททรัพยากรของคุณ)

สิ่งนี้จะพาคุณไปยัง Microsoft Foundry portal ที่ซึ่งเราจะค้นหาค่าอื่น ๆ ตามที่อธิบายด้านล่าง

## กำหนดค่า Azure OpenAI: จาก Microsoft Foundry portal

1. ไปที่ [Microsoft Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **จากทรัพยากรของคุณ** ตามที่อธิบายข้างต้น
1. คลิกแท็บ **Deployments** (แถบด้านข้างซ้าย) เพื่อดูโมเดลที่ปรับใช้ในปัจจุบัน
1. หากโมเดลที่ต้องการยังไม่ถูกปรับใช้ ให้ใช้ **Deploy model** เพื่อปรับใช้จาก [model catalog](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)
1. คุณจะต้องใช้โมเดล _text-generation_ – เราแนะนำ: **gpt-5-mini**
1. คุณจะต้องใช้โมเดล _text-embedding_ – เราแนะนำ **text-embedding-3-small**

ตอนนี้อัปเดตตัวแปรสภาพแวดล้อมให้สะท้อนชื่อ _Deployment name_ ที่ใช้ ซึ่งโดยปกติจะเหมือนกับชื่อโมเดล เว้นแต่คุณจะเปลี่ยน explicitly ดังนั้นตัวอย่างเช่น คุณอาจมี:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**อย่าลืมบันทึกไฟล์ .env เมื่อเสร็จ** คุณสามารถปิดไฟล์และกลับไปอ่านคำแนะนำสำหรับการรันโน้ตบุ๊กได้

## กำหนดค่า OpenAI: จากโปรไฟล์

คุณสามารถหาคีย์ API ของ OpenAI ได้ใน [บัญชี OpenAI ของคุณ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) หากคุณยังไม่มี ให้สมัครบัญชีและสร้างคีย์ API เมื่อต้องการใช้คีย์นี้เพื่อเติมค่าในตัวแปร `OPENAI_API_KEY` ในไฟล์ `.env`

## กำหนดค่า Hugging Face: จากโปรไฟล์

คุณสามารถหาตัว token ของ Hugging Face ในโปรไฟล์ภายใต้ [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst) อย่าโพสต์หรือแชร์สาธารณะ ให้สร้าง token ใหม่สำหรับโปรเจกต์นี้และคัดลอกไปใส่ในไฟล์ `.env` ใต้ตัวแปร `HUGGING_FACE_API_KEY` _หมายเหตุ:_ เทคนิคนี่ไม่ใช่คีย์ API แต่ใช้สำหรับการตรวจสอบสิทธิ์ ดังนั้นเรายังคงใช้ชื่อแบบนี้เพื่อความสอดคล้อง

## กำหนดค่า Microsoft Foundry Models: จาก Portal

> **หมายเหตุ:** Microsoft Foundry Models มีแค็ตตาล็อกโมเดลจากผู้ให้บริการหลายราย การใช้งานอาจไม่ฟรีเสมอไป โปรดตรวจสอบการเรียกเก็บเงินของการสมัครใช้งาน ราคาโมเดล และโควตา ตัวอย่างหลักสูตรที่มีอยู่ใช้ OpenAI SDK มาตรฐานผ่าน endpoint `/openai/v1/` ของทรัพยากร

1. ไปที่ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) และสร้าง (หรือเปิด) โปรเจกต์ Foundry
1. เรียกดู [แค็ตตาล็อกโมเดล](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) และปรับใช้โมเดล เช่น `gpt-5-mini`.
1. ในหน้า **ภาพรวม** ของโปรเจกต์ ให้คัดลอก **endpoint** และ **คีย์ API**.
1. ใช้ค่าคีย์สำหรับ `AZURE_INFERENCE_CREDENTIAL` และ URL พื้นฐานของทรัพยากรสำหรับ `AZURE_INFERENCE_ENDPOINT` ในไฟล์ของคุณ `.env` — เพียง `https://<resource-name>.services.ai.azure.com`โดยไม่มี `/models` หรือ `/api/projects/...` ต่อท้าย ตัวอย่างจะเติม `/openai/v1/` ต่อท้าย URL นั้นและใช้ `openai` SDK ดังนั้น endpoint เดียวกันจึงใช้ได้กับโมเดล OpenAI (เช่น `gpt-5-mini`) และโมเดลอื่นๆ ในแค็ตตาล็อก (เช่น `Llama-3.3-70B-Instruct`).

### บทเรียนที่ 17: การตั้งค่าเอเจนต์แบบไม่ใช้คีย์

[บทเรียน 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ใช้ **project
endpoint** ไม่ใช่ URL ฐานของทรัพยากรด้านบน โดยต้องใช้ Python 3.11+ (หรือ .NET 8
SDK), การปรับใช้โมเดล และข้อมูลระบุตัวตน Entra ที่มีบทบาท **Foundry User**
(ก่อนหน้านี้คือ **Azure AI User**) ใน
ขอบเขตที่เหมาะสม การสร้างทรัพยากร/การปรับใช้ต้องใช้สิทธิ์เพิ่มเติม
ทำตาม [คู่มือเริ่มต้นใช้งานทรัพยากร Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst)

เรียกใช้ `az login` เลือกการสมัครใช้งานของคุณ จากนั้นคัดลอก
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ไปยัง `.env` ในไดเรกทอรีของบทเรียนนั้น:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

ติดตั้งข้อกำหนดเวอร์ชันที่กำหนดไว้ของบทเรียน แทนการเพิ่ม Agent Framework ลงใน
สภาพแวดล้อมที่ใช้ทั่วทั้งหลักสูตร ตัวอย่างใช้ `AzureCliCredential` ใน Python และ
`DefaultAzureCredential` ใน .NET สำหรับแอปพลิเคชันที่นำไปใช้งานจริง ให้กำหนดค่า
ข้อมูลประจำตัวที่มีการจัดการอย่างชัดเจน ไม่จำเป็นต้องใช้คีย์ API ของโมเดลหรือข้อมูลรับรอง GitHub

## โปรไวเดอร์ออฟไลน์ / ท้องถิ่น

หากคุณไม่ต้องการใช้การสมัครสมาชิกคลาวด์เลย คุณสามารถรันโมเดลเปิดที่เข้ากันได้โดยตรงบนอุปกรณ์ของคุณเอง:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** – runtime บนอุปกรณ์ของ Microsoft ที่เลือกโปรไวเดอร์ประมวลผลที่ดีที่สุดโดยอัตโนมัติ (NPU, GPU หรือ CPU) และสร้าง endpoint ที่เข้ากันได้กับ OpenAI ดังนั้นคุณจึงสามารถใช้ซ้ำโค้ดตัวอย่างในคอร์สนี้ได้แทบไม่ต้องปรับแก้ เริ่มต้นได้ที่ [เอกสาร Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) หรือติดตั้งด้วยคำสั่ง `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS)
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** – ทางเลือกยอดนิยมสำหรับรันโมเดลเปิดเช่น Llama, Phi, Mistral และ Gemma บนเครื่องท้องถิ่น


ดู [บทเรียนที่ 19: การสร้างด้วย SLMs](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) สำหรับตัวอย่างการใช้งานจริงที่ใช้ทั้งสองตัวเลือก

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->