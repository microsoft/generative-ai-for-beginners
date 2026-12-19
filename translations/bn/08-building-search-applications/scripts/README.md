# ট্রান্সক্রিপশন ডেটা প্রস্তুতি

ট্রান্সক্রিপশন ডেটা প্রস্তুতির স্ক্রিপ্টগুলো YouTube ভিডিওর ট্রান্সক্রিপ্ট ডাউনলোড করে এবং OpenAI এমবেডিং ও ফাংশনসহ সিম্যান্টিক সার্চ নমুনায় ব্যবহারের জন্য সেগুলো প্রস্তুত করে।

ট্রান্সক্রিপশন ডেটা প্রস্তুতির স্ক্রিপ্টগুলো Windows 11, macOS Ventura এবং Ubuntu 22.04-এর সর্বশেষ রিলিজে পরীক্ষা করা হয়েছে (এবং এর পরবর্তী সংস্করণে).

## প্রয়োজনীয় Azure OpenAI Service রিসোর্স তৈরি করুন

> [!IMPORTANT]
> OpenAI-এর সঙ্গে সামঞ্জস্য নিশ্চিত করতে Azure CLI-কে সর্বশেষ সংস্করণে আপডেট করার পরামর্শ দিচ্ছি
> দেখুন [ডকুমেন্টেশন](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. একটি রিসোর্স গ্রুপ তৈরি করুন

> [!NOTE]
> এই নির্দেশাবলির জন্য আমরা East US-এ "semantic-video-search" নামের রিসোর্স গ্রুপটি ব্যবহার করছি।
> আপনি রিসোর্স গ্রুপের নাম পরিবর্তন করতে পারেন, তবে রিসোর্সগুলোর অবস্থান পরিবর্তন করলে, 
> দেখে নিন [মডেলের প্রাপ্যতা সারণি](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. একটি Azure OpenAI Service রিসোর্স তৈরি করুন।

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. এই অ্যাপ্লিকেশনে ব্যবহারের জন্য এন্ডপয়েন্ট এবং কী সংগ্রহ করুন

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. নিম্নলিখিত মডেলগুলো ডিপ্লয় করুন:
   - `text-embedding-3-small` সংস্করণ `1`নামে `text-embedding-3-small`
   - `gpt-6-luna` সংস্করণ `2026-09-22`নামে `gpt-6-luna`; আগে দেখে নিন [প্রোভাইডারের জীবনচক্র পর্যালোচনা](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) এবং আঞ্চলিক প্রাপ্যতা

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
    --deployment-name gpt-6-luna \
    --model-name gpt-6-luna \
    --model-version "2026-09-22" \
    --model-format OpenAI \
    --sku-capacity 100 \
    --sku-name "GlobalStandard"
```

## প্রয়োজনীয় সফটওয়্যার

- [Python 3.12 বা তার পরবর্তী সংস্করণ](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); নতুন পরিবেশের জন্য Python 3.14.11 ব্যবহারের পরামর্শ দেওয়া হচ্ছে।

## এনভায়রনমেন্ট ভ্যারিয়েবল

YouTube ট্রান্সক্রিপশন ডেটা প্রস্তুতির স্ক্রিপ্টগুলো চালাতে নিম্নলিখিত এনভায়রনমেন্ট ভ্যারিয়েবলগুলো প্রয়োজন।

### Windows-এ

ভ্যারিয়েবলগুলো আপনার `user` এনভায়রনমেন্ট ভ্যারিয়েবলে যোগ করার পরামর্শ দেওয়া হচ্ছে।
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` এর জন্য [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linux এবং macOS-এ

নিম্নলিখিত export-গুলো আপনার `~/.bashrc` অথবা `~/.zshrc` ফাইলে যোগ করার পরামর্শ দেওয়া হচ্ছে।

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## প্রয়োজনীয় Python লাইব্রেরিগুলো ইনস্টল করুন

ডেটা প্রস্তুতির স্ক্রিপ্টগুলো এই রিপোজিটরিতে রয়েছে; আলাদা কোনো নমুনা রিপোজিটরি ক্লোন করার প্রয়োজন নেই। রিপোজিটরির মূল ডিরেক্টরি থেকে scripts ফোল্ডারে যান এবং একটি ভার্চুয়াল এনভায়রনমেন্ট তৈরি করুন।

Windows-এ:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS এবং Linux-এ:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## YouTube ট্রান্সক্রিপশন ডেটা প্রস্তুতির স্ক্রিপ্টগুলো চালান

আপনার অপারেটিং সিস্টেমের জন্য কমান্ডটি চালান `08-building-search-applications/scripts` ফোল্ডার থেকে। স্ক্রিপ্টগুলো YouTube Data API এবং Azure OpenAI-তে কল করে, যার জন্য চার্জ প্রযোজ্য হতে পারে।

### Windows-এ

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS এবং Linux-এ

```bash
./prepare_transcripts_ai_show.sh
```

তিন মিনিটের সার্চ ইনডেক্স লেখা হয় `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->