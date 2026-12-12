# การเลือกและกำหนดค่าผู้ให้บริการ LLM 🔑

งานที่มอบหมาย **อาจ** กำหนดค่าให้ทำงานกับโมเดลภาษาขนาดใหญ่ (LLM) ได้หนึ่งรายการหรือหลายรายการ (LLM) ผ่านผู้ให้บริการที่รองรับ เช่น OpenAI, Azure หรือ Hugging Face ซึ่งให้บริการ _ปลายทางที่โฮสต์ไว้_ (API) ที่เราเข้าถึงได้โดยใช้โปรแกรมเมื่อมีข้อมูลรับรองที่ถูกต้อง (คีย์ API หรือโทเค็น)ในหลักสูตรนี้ เราจะกล่าวถึงผู้ให้บริการเหล่านี้:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) มีโมเดลหลากหลาย รวมถึง GPT ซีรีส์หลัก
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) สำหรับโมเดล OpenAI ที่มุ่งเน้นความพร้อมใช้งานในองค์กร
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) สำหรับโมเดลจาก OpenAI, Meta, Mistral, Cohere, Microsoft และผู้ให้บริการอื่น ๆ โดยรองรับการตรวจสอบสิทธิ์ด้วย Microsoft Entra ID หรือคีย์ API ของทรัพยากรตามที่ปลายทางรองรับ
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) สำหรับโมเดลโอเพนซอร์สและเซิร์ฟเวอร์อนุมาน
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) หรือ [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) หากคุณต้องการเรียกใช้โมเดลแบบออฟไลน์ทั้งหมดบนอุปกรณ์ของตนเอง โดยไม่ต้องสมัครใช้บริการคลาวด์

**คุณจะต้องใช้บัญชีของตนเองสำหรับแบบฝึกหัดเหล่านี้**. งานที่มอบหมายเป็นทางเลือก คุณจึงเลือกตั้งค่าผู้ให้บริการบางราย ทุกราย หรือไม่ตั้งค่าเลยก็ได้ตามความสนใจ ต่อไปนี้เป็นคำแนะนำบางส่วนสำหรับการสมัคร:

| การสมัคร | ค่าใช้จ่าย | คีย์ API | สนามทดลอง | ความคิดเห็น |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [ราคา](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [อิงตามโปรเจกต์](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [ไม่ต้องเขียนโค้ด ใช้งานผ่านเว็บ](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | มีหลายโมเดลให้เลือก |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [ราคา](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [เริ่มต้นใช้งาน SDK อย่างรวดเร็ว](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [เริ่มต้นใช้งาน Studio อย่างรวดเร็ว](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [ต้องยื่นคำขอเพื่อขอสิทธิ์เข้าถึงล่วงหน้า](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [ราคา](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [การตั้งค่าโปรเจกต์](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [สนามทดลอง Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | ต้องมีการสมัครใช้งาน Azure โปรดตรวจสอบค่าบริการของโมเดล/ค่าบริการเครื่องมือ สิทธิ์ทดลองใช้ และโควตา |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [ราคา](https://huggingface.co/pricing) | [โทเค็นการเข้าถึง](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat มีโมเดลให้เลือกจำกัด](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | ฟรี (ทำงานบนอุปกรณ์ของคุณ) | ไม่จำเป็น | [CLI ในเครื่อง/SDK](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) | ปลายทางที่ใช้งานร่วมกับ OpenAI ได้และทำงานแบบออฟไลน์ทั้งหมด |
| | | | | |

ทำตามคำแนะนำด้านล่างเพื่อ _กำหนดค่า_ ที่เก็บนี้ให้ใช้งานกับผู้ให้บริการต่าง ๆ งานที่มอบหมายซึ่งต้องใช้ผู้ให้บริการเฉพาะรายจะมีแท็กเหล่านี้ในชื่อไฟล์:

- `aoai` - ต้องใช้ปลายทางและคีย์ Azure OpenAI
- `oai` - ต้องใช้ปลายทางและคีย์ OpenAI
- `hf` - ต้องใช้โทเค็น Hugging Face
- `githubmodels` - คำนำหน้าชื่อไฟล์แบบเดิม ตัวอย่างที่ย้ายมาเหล่านี้ต้องใช้ปลายทางและคีย์ของ Microsoft Foundry Models

คุณสามารถกำหนดค่าผู้ให้บริการบางราย ทุกราย หรือไม่กำหนดค่าเลยก็ได้ งานที่มอบหมายที่เกี่ยวข้องจะแสดงข้อผิดพลาดเมื่อไม่มีข้อมูลรับรองที่จำเป็น

## สร้าง `.env` ไฟล์

เราสมมติว่าคุณได้อ่านคำแนะนำข้างต้นแล้ว สมัครใช้บริการกับผู้ให้บริการที่เกี่ยวข้อง และได้รับข้อมูลรับรองที่จำเป็นสำหรับการตรวจสอบสิทธิ์แล้ว (API_KEY หรือโทเค็น)สำหรับ Azure OpenAI เราสมมติว่าคุณมีการปรับใช้ Azure OpenAI Service ที่ใช้งานได้ด้วย (ปลายทาง) ซึ่งมีโมเดล GPT ที่ปรับใช้ไว้แล้วอย่างน้อยหนึ่งโมเดลสำหรับการสร้างคำตอบแชต

ขั้นตอนถัดไปคือการกำหนดค่า **ตัวแปรสภาพแวดล้อมในเครื่อง** ดังนี้:

1. ค้นหาไฟล์ในโฟลเดอร์ราก ซึ่งควรมีเนื้อหาประมาณนี้: `.env.copy` ไฟล์ที่มีเนื้อหาประมาณนี้:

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

2. คัดลอกไฟล์นั้นไปยัง `.env` โดยใช้คำสั่งด้านล่าง ไฟล์นี้ถูก _เพิ่มไว้ใน gitignore_, เพื่อเก็บข้อมูลลับให้ปลอดภัย

   ```bash
   cp .env.copy .env
   ```

3. กรอกค่าต่าง ๆ (แทนที่ตัวยึดตำแหน่งทางด้านขวาของ `=`) ตามที่อธิบายไว้ในหัวข้อถัดไป

4. (ตัวเลือก) หากคุณใช้ GitHub Codespaces คุณสามารถบันทึกตัวแปรสภาพแวดล้อมเป็น _ข้อมูลลับของ Codespaces_ ที่เชื่อมโยงกับที่เก็บนี้ได้ ในกรณีนั้น คุณไม่จำเป็นต้องตั้งค่าไฟล์ .env ในเครื่อง **อย่างไรก็ตาม โปรดทราบว่าตัวเลือกนี้ใช้ได้เฉพาะเมื่อคุณใช้ GitHub Codespaces.** หากใช้ Docker Desktop คุณยังคงต้องตั้งค่าไฟล์ .env

## กรอกค่าใน `.env` ไฟล์

มาดูชื่อตัวแปรอย่างรวดเร็วเพื่อทำความเข้าใจว่าแต่ละตัวใช้แทนอะไร:

| ตัวแปร  | คำอธิบาย  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | โทเค็นการเข้าถึงของผู้ใช้ที่คุณตั้งค่าไว้ในโปรไฟล์ |
| OPENAI_API_KEY | คีย์การตรวจสอบสิทธิ์สำหรับใช้บริการกับปลายทาง OpenAI ที่ไม่ใช่ Azure |
| AZURE_OPENAI_API_KEY | คีย์การตรวจสอบสิทธิ์สำหรับใช้บริการนั้น |
| AZURE_OPENAI_ENDPOINT | ปลายทางที่ปรับใช้ไว้สำหรับทรัพยากร Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | นี่คือ _การสร้างข้อความ_ ปลายทางการปรับใช้โมเดล |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | นี่คือ _เวกเตอร์ฝังตัวข้อความ_ ปลายทางการปรับใช้โมเดล |
| AZURE_INFERENCE_ENDPOINT | นี่คือปลายทางพื้นฐานของทรัพยากร Microsoft Foundry ของคุณ (เช่น `https://<resource-name>.services.ai.azure.com`)ซึ่งใช้สำหรับ Microsoft Foundry Models ตัวอย่างจะต่อท้าย `/openai/v1/` เข้ากับปลายทางนี้ |
| AZURE_INFERENCE_CREDENTIAL | นี่คือคีย์ API สำหรับโปรเจกต์ Microsoft Foundry ของคุณ |
| | |

หมายเหตุ: ตัวแปร Azure OpenAI สองรายการสุดท้ายใช้ระบุโมเดลเริ่มต้นสำหรับการสร้างคำตอบแชต (การสร้างข้อความ) และการค้นหาเวกเตอร์ (เวกเตอร์ฝังตัว) ตามลำดับ โดยคำแนะนำในการตั้งค่าจะระบุไว้ในงานที่มอบหมายที่เกี่ยวข้อง

## กำหนดค่า Azure OpenAI: จากพอร์ทัล

> **หมายเหตุ:** ขณะนี้ Azure OpenAI Service เป็นส่วนหนึ่งของ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)ทรัพยากรและการปรับใช้ยังคงปรากฏใน Azure Portal แต่การจัดการโมเดลในแต่ละวัน (การปรับใช้ สนามทดลอง และการตรวจสอบ) จะดำเนินการในพอร์ทัล Foundry แทน "Azure OpenAI Studio" แบบสแตนด์อโลนเดิม

ค่าปลายทางและคีย์ของ Azure OpenAI อยู่ใน [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) ดังนั้นมาเริ่มกันที่นั่น

1. ไปที่ [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. คลิกตัวเลือก **Keys and Endpoint** ในแถบด้านข้าง (เมนูทางซ้าย).
1. คลิก **Show Keys** คุณควรเห็นรายการต่อไปนี้: KEY 1, KEY 2 และ Endpoint
1. ใช้ค่า KEY 1 สำหรับ AZURE_OPENAI_API_KEY
1. ใช้ค่า Endpoint สำหรับ AZURE_OPENAI_ENDPOINT

ต่อไป เราต้องหาปลายทางสำหรับโมเดลเฉพาะที่เราได้ปรับใช้ไว้

1. คลิกตัวเลือก **Model deployments** ในแถบด้านข้าง (เมนูทางซ้าย) ของทรัพยากร Azure OpenAI
1. ในหน้าปลายทาง ให้คลิก **Go to Microsoft Foundry portal** (หรือ **Manage Deployments**, ขึ้นอยู่กับประเภททรัพยากรของคุณ)

การดำเนินการนี้จะนำคุณไปยังพอร์ทัล Microsoft Foundry ซึ่งเราจะค้นหาค่าอื่น ๆ ตามที่อธิบายด้านล่าง

## กำหนดค่า Azure OpenAI: จากพอร์ทัล Microsoft Foundry

1. ไปที่ [พอร์ทัล Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **จากทรัพยากรของคุณ** ตามที่อธิบายไว้ข้างต้น
1. คลิกแท็บ **Deployments** แท็บ (แถบด้านข้างทางซ้าย) เพื่อดูโมเดลที่ปรับใช้ไว้ในปัจจุบัน
1. หากยังไม่ได้ปรับใช้โมเดลที่ต้องการ ให้ใช้ **Deploy model** เพื่อปรับใช้โมเดลจาก [แค็ตตาล็อกโมเดล](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. คุณจะต้องมีโมเดล _สำหรับสร้างข้อความ_ เราขอแนะนำ: **gpt-5-mini**
1. คุณจะต้องมีโมเดล _สำหรับสร้างเวกเตอร์ฝังตัวข้อความ_ เราขอแนะนำ **text-embedding-3-small**

จากนั้นอัปเดตตัวแปรสภาพแวดล้อมให้ตรงกับ _ชื่อการปรับใช้_ ที่ใช้ โดยทั่วไปชื่อนี้จะเหมือนกับชื่อโมเดล เว้นแต่คุณจะเปลี่ยนชื่อเอง ตัวอย่างเช่น คุณอาจมีค่าเหล่านี้:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-5-mini'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**อย่าลืมบันทึกไฟล์ .env เมื่อเสร็จแล้ว**. จากนั้นออกจากไฟล์และกลับไปทำตามคำแนะนำสำหรับการเรียกใช้โน้ตบุ๊ก

## กำหนดค่า OpenAI: จากโปรไฟล์

คุณสามารถดูคีย์ API ของ OpenAI ได้ใน [บัญชี OpenAI ของคุณ](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)หากยังไม่มีบัญชี คุณสามารถสมัครและสร้างคีย์ API ได้ เมื่อมีคีย์แล้ว คุณสามารถใช้คีย์นั้นกรอกค่าในตัวแปร `OPENAI_API_KEY` ใน `.env` ไฟล์

## กำหนดค่า Hugging Face: จากโปรไฟล์

คุณสามารถดูโทเค็น Hugging Face ได้ในโปรไฟล์ของคุณใต้หัวข้อ [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)อย่าโพสต์หรือเปิดเผยโทเค็นเหล่านี้ต่อสาธารณะ ให้สร้างโทเค็นใหม่สำหรับโปรเจกต์นี้ แล้วคัดลอกไปใส่ใน `.env` ไฟล์ใต้ตัวแปร `HUGGING_FACE_API_KEY` ตัวแปร _หมายเหตุ:_ ในทางเทคนิคแล้ว นี่ไม่ใช่คีย์ API แต่ใช้สำหรับการตรวจสอบสิทธิ์ เราจึงคงรูปแบบการตั้งชื่อนี้ไว้เพื่อความสอดคล้อง

## กำหนดค่า Microsoft Foundry Models: จากพอร์ทัล

> **หมายเหตุ:** Microsoft Foundry Models มีแค็ตตาล็อกโมเดลจากผู้ให้บริการหลายราย การใช้งานอาจมีค่าใช้จ่าย โปรดตรวจสอบการเรียกเก็บเงินตามการสมัครใช้งาน ราคาโมเดล และโควตา ตัวอย่างที่มีอยู่ในหลักสูตรใช้ OpenAI SDK มาตรฐานผ่าน `/openai/v1/` ปลายทางของทรัพยากร

1. ไปที่ [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) แล้วสร้าง (หรือเปิด) โปรเจกต์ Foundry
1. เลือกดู [แค็ตตาล็อกโมเดล](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) แล้วปรับใช้โมเดล เช่น `gpt-5-mini`.
1. ในหน้า **Overview** ของโปรเจกต์ ให้คัดลอก **ปลายทาง** และ **คีย์ API**.
1. ใช้ค่าคีย์สำหรับ `AZURE_INFERENCE_CREDENTIAL` และ URL พื้นฐานของทรัพยากรสำหรับ `AZURE_INFERENCE_ENDPOINT` ใน `.env` ไฟล์ โดย `https://<resource-name>.services.ai.azure.com`ไม่ต้องมี `/models` หรือส่วนต่อท้าย `/api/projects/...` ตัวอย่างจะต่อท้าย `/openai/v1/` เข้ากับปลายทางนี้และใช้ `openai` SDK ดังนั้นปลายทางเดียวกันจึงใช้ได้กับโมเดล OpenAI (เช่น `gpt-5-mini`) และโมเดลอื่น ๆ ในแค็ตตาล็อก (เช่น `Llama-3.3-70B-Instruct`).

### บทเรียนที่ 17: การตั้งค่าเอเจนต์แบบไม่ใช้คีย์

[บทเรียนที่ 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ใช้ **ปลายทางของโปรเจกต์
แทน URL พื้นฐานของทรัพยากรข้างต้น โดยต้องใช้ Python 3.12+**, หรือ .NET 8 (SDK
ข้อมูลประจำตัว Entra)พร้อมการปรับใช้โมเดล และมี **บทบาท Foundry User** บทบาท
(ซึ่งก่อนหน้านี้เรียกว่า **Azure AI User**) ใน
ขอบเขตที่เหมาะสม การสร้างการปรับใช้ทรัพยากร/ต้องมีสิทธิ์เพิ่มเติม
ทำตาม [คู่มือเริ่มต้นใช้งานทรัพยากร Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

เรียกใช้ `az login`แล้วเลือกการสมัครใช้งานของคุณ จากนั้นคัดลอก
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ไปยัง `.env` ในไดเรกทอรีของบทเรียนนั้น:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-5-mini-deployment-name>
```

ติดตั้งข้อกำหนดเวอร์ชันที่กำหนดไว้ของบทเรียน แทนการเพิ่ม Agent Framework ลงใน
สภาพแวดล้อมของหลักสูตรทั้งหมด ตัวอย่างใช้ `AzureCliCredential` ใน Python และ
`DefaultAzureCredential` ใน .NET สำหรับแอปพลิเคชันที่ปรับใช้ ให้กำหนดค่า managed
identity อย่างชัดเจน ไม่จำเป็นต้องใช้คีย์ API ของโมเดลหรือข้อมูลรับรอง GitHub

## ออฟไลน์ / ผู้ให้บริการในเครื่อง

หากคุณไม่ต้องการใช้การสมัครใช้งานคลาวด์เลย คุณสามารถเรียกใช้โมเดลเปิดที่ใช้งานร่วมกันได้บนอุปกรณ์ของคุณโดยตรง:

- **[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst)** รันไทม์บนอุปกรณ์ของ Microsoft ซึ่งเลือกตัวประมวลผลการทำงานที่เหมาะสมที่สุดให้อัตโนมัติ (NPU, GPU หรือ CPU) และเปิดให้ใช้งานปลายทางที่เข้ากันได้กับ OpenAI คุณจึงนำโค้ดตัวอย่างส่วนใหญ่ในหลักสูตรนี้กลับมาใช้ได้โดยเปลี่ยนแปลงเพียงเล็กน้อย ดู [เอกสารประกอบ Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) เพื่อเริ่มต้นใช้งาน หรือติดตั้งด้วย `winget install Microsoft.FoundryLocal` (Windows) / `brew install microsoft/foundrylocal/foundrylocal` (macOS).
- **[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst)** เป็นอีกทางเลือกยอดนิยมสำหรับเรียกใช้โมเดลเปิด เช่น Llama, Phi, Mistral และ Gemma ในเครื่อง

ดู [บทเรียนที่ 19: การสร้างด้วย SLM](../19-slm/README.md?WT.mc_id=academic-105485-koreyst) เพื่อดูตัวอย่างลงมือทำโดยใช้ทั้งสองตัวเลือก

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->