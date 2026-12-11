# เตรียมข้อมูลการถอดเสียง

สคริปต์เตรียมข้อมูลการถอดเสียงจะดาวน์โหลดบทถอดเสียงวิดีโอจาก YouTube และเตรียมข้อมูลเหล่านั้นเพื่อนำไปใช้กับตัวอย่างการค้นหาเชิงความหมายด้วย OpenAI Embeddings และ Functions

สคริปต์เตรียมข้อมูลการถอดเสียงผ่านการทดสอบกับระบบปฏิบัติการรุ่นล่าสุด ได้แก่ Windows 11, macOS Ventura และ Ubuntu 22.04 (ขึ้นไป).

## สร้างทรัพยากร Azure OpenAI Service ที่จำเป็น

> [!IMPORTANT]
> เราแนะนำให้อัปเดต Azure CLI เป็นเวอร์ชันล่าสุดเพื่อให้แน่ใจว่าเข้ากันได้กับ OpenAI
> ดู [เอกสารประกอบ](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. สร้างกลุ่มทรัพยากร

> [!NOTE]
> ในคำแนะนำนี้ เราใช้กลุ่มทรัพยากรชื่อ "semantic-video-search" ใน East US
> คุณเปลี่ยนชื่อกลุ่มทรัพยากรได้ แต่หากเปลี่ยนตำแหน่งที่ตั้งของทรัพยากร 
> โปรดตรวจสอบ [ตารางความพร้อมใช้งานของโมเดล](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. สร้างทรัพยากร Azure OpenAI Service

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. รับ endpoint และคีย์เพื่อนำไปใช้ในแอปพลิเคชันนี้

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. ปรับใช้โมเดลต่อไปนี้:
   - `text-embedding-3-small` เวอร์ชัน `1`ชื่อ `text-embedding-3-small`
   - `gpt-5-mini` ชื่อ `gpt-5-mini`

```console
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --scale-settings-scale-type "Standard"
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name gpt-5-mini \
    --model-name gpt-5-mini \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "Standard"
```

## ซอฟต์แวร์ที่จำเป็น

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) หรือใหม่กว่า

## ตัวแปรสภาพแวดล้อม

ต้องกำหนดตัวแปรสภาพแวดล้อมต่อไปนี้เพื่อเรียกใช้สคริปต์เตรียมข้อมูลการถอดเสียงจาก YouTube

### บน Windows

แนะนำให้เพิ่มตัวแปรลงใน `user` ตัวแปรสภาพแวดล้อม
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` สำหรับ [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-5-mini>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### บน Linux และ macOS

แนะนำให้เพิ่มคำสั่ง export ต่อไปนี้ลงใน `~/.bashrc` หรือ `~/.zshrc` ไฟล์

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## ติดตั้งไลบรารี Python ที่จำเป็น

สคริปต์เตรียมข้อมูลรวมอยู่ใน repository นี้แล้ว คุณจึงไม่จำเป็นต้อง clone repository ตัวอย่างแยกต่างหาก จากรูทของ repository ให้เข้าไปยังโฟลเดอร์ scripts แล้วสร้าง virtual environment

บน Windows:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

บน macOS และ Linux:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## เรียกใช้สคริปต์เตรียมข้อมูลการถอดเสียงจาก YouTube

เรียกใช้คำสั่งสำหรับระบบปฏิบัติการของคุณจากโฟลเดอร์ `08-building-search-applications/scripts` สคริปต์จะเรียกใช้ YouTube Data API และ Azure OpenAI ซึ่งอาจมีค่าใช้จ่าย

### บน Windows

```powershell
.\prepare_transcripts_ai_show.ps1
```

### บน macOS และ Linux

```bash
./prepare_transcripts_ai_show.sh
```

ดัชนีการค้นหาสามนาทีจะถูกเขียนไปยัง `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->