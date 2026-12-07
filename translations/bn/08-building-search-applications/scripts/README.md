# ট্রান্সক্রিপশন ডেটা প্রস্তুতি

ট্রান্সক্রিপশন ডেটা প্রস্তুতি স্ক্রিপ্টগুলি YouTube ভিডিও ট্রান্সক্রিপ্ট ডাউনলোড করে এবং সেগুলোকে Semantic Search with OpenAI Embeddings and Functions নমুনার সাথে ব্যবহারের জন্য প্রস্তুত করে।

ট্রান্সক্রিপশন ডেটা প্রস্তুতি স্ক্রিপ্টগুলি সর্বশেষ রিলিজ Windows 11, macOS Ventura এবং Ubuntu 22.04 (এবং তার উপরে) পরিক্ষিত হয়েছে।

## প্রয়োজনীয় Azure OpenAI সার্ভিস রিসোর্স তৈরি করুন

> [!IMPORTANT]
> OpenAI এর সাথে সামঞ্জস্যতা নিশ্চিত করার জন্য আমরা পরামর্শ দিই Azure CLI সর্বশেষ সংস্করণে আপডেট করুন
> দেখুন [Documentation](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. একটি রিসোর্স গ্রুপ তৈরি করুন

> [!NOTE]
> এই নির্দেশনাগুলির জন্য আমরা East US এ "semantic-video-search" নামে একটি রিসোর্স গ্রুপ ব্যবহার করছি।
> আপনি রিসোর্স গ্রুপের নাম পরিবর্তন করতে পারেন, কিন্তু রিসোর্সের অবস্থান পরিবর্তন করার সময়, 
> চেক করুন [মডেল উপলব্ধতা টেবিল](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst)।

```console
az group create --name semantic-video-search --location eastus
```

1. একটি Azure OpenAI পরিষেবা সম্পদ তৈরি করুন।

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. এই অ্যাপ্লিকেশনে ব্যবহারের জন্য এন্ডপয়েন্ট এবং কী পান

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. নিম্নলিখিত মডেলগুলি স্থাপন করুন:
   - `text-embedding-3-small` সংস্করণ `1`, যার নাম `text-embedding-3-small`
   - `gpt-5-mini` যার নাম `gpt-5-mini`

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

## প্রয়োজনীয় সফটওয়্যার

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) অথবা এর বেশি

## পরিবেশ ভেরিয়েবলগুলি

YouTube ট্রান্সক্রিপশন ডেটা প্রস্তুতি স্ক্রিপ্ট চালানোর জন্য নিম্নলিখিত পরিবেশ ভেরিয়েবলগুলি প্রয়োজন।

### উইন্ডোজ-এ

বিকল্প হিসেবে ভেরিয়েবলগুলি আপনার `user` পরিবেশ ভেরিয়েবলে যুক্ত করার পরামর্শ দেওয়া হয়।
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` জন্য [USER] > `New`।

```text
AZURE_OPENAI_API_KEY  \<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT \<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME \<your Azure OpenAI Service model deployment name>
GOOGLE_DEVELOPER_API_KEY = \<your Google developer API key>
```

<!-- আপনি আপনার PowerShell প্রোফাইলে পরিবেশের চলকগুলি যোগ করতে পারেন।

```powershell
$env:AZURE_OPENAI_API_KEY = "<your Azure OpenAI Service API key>"
$env:AZURE_OPENAI_ENDPOINT = "<your Azure OpenAI Service endpoint>"
$env:AZURE_OPENAI_MODEL_DEPLOYMENT_NAME = "<your Azure OpenAI Service model deployment name>"
$env:GOOGLE_DEVELOPER_API_KEY = "<your Google developer API key>"
``` -->

### লিনাক্স এবং ম্যাকওএস এ

আপনার `~/.bashrc` অথবা `~/.zshrc` ফাইলে নিম্নলিখিত এক্সপোর্টগুলি যোগ করার পরামর্শ দেওয়া হয়।

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## প্রয়োজনীয় পাইথন লাইব্রেরিগুলি ইনস্টল করুন

1. যদি ইতোমধ্যে ইনস্টল করা না থাকে তবে [git ক্লায়েন্ট](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst) ইনস্টল করুন।
1. একটি `Terminal` উইন্ডো থেকে, উদাহরণটি আপনার পছন্দসই রিপো ফোল্ডারে ক্লোন করুন।

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. `data_prep` ফোল্ডারে যান।

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. একটি পাইথন ভার্চুয়াল পরিবেশ তৈরি করুন।

    উইন্ডোজে:

    ```powershell
    python -m venv .venv
    ```

    ম্যাকওএস এবং লিনাক্সে:

    ```bash
    python3 -m venv .venv
    ```

1. পাইথন ভার্চুয়াল পরিবেশটি সক্রিয় করুন।

   উইন্ডোজে:

   ```powershell
   .venv\Scripts\activate
   ```

   ম্যাকওএস এবং লিনাক্সে:

   ```bash
   source .venv/bin/activate
   ```

1. প্রয়োজনীয় লাইব্রেরিগুলি ইনস্টল করুন।

   উইন্ডোজে:

   ```powershell
   pip install -r requirements.txt
   ```

   ম্যাকওএস এবং লিনাক্সে:

   ```bash
   pip3 install -r requirements.txt
   ```

## ইউটিউব ট্রান্সক্রিপশন ডেটা প্রিপ স্ক্রিপ্ট চালান

### উইন্ডোজে

```powershell
.\transcripts_prepare.ps1
```

### ম্যাকওএস এবং লিনাক্সে

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->