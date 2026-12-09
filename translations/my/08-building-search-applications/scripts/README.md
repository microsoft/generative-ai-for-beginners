# စာသားမှတ်တမ်းဒေတာ ပြင်ဆင်ခြင်း

စာသားမှတ်တမ်းဒေတာ ပြင်ဆင်သည့် စခရစ်များသည် YouTube ဗီဒီယို စာသားမှတ်တမ်းများကို ဒေါင်းလုဒ်လုပ်ပြီး Semantic Search with OpenAI Embeddings and Functions နမူနာတွင် အသုံးပြုရန် ပြင်ဆင်ပေးသည်။

စာသားမှတ်တမ်းဒေတာ ပြင်ဆင်သည့် စခရစ်များကို နောက်ဆုံးထွက် Windows 11၊ macOS Ventura နှင့် Ubuntu 22.04 တို့တွင် စမ်းသပ်ထားသည် (နှင့် အထက်).

## လိုအပ်သော Azure OpenAI Service ရင်းမြစ်များကို ဖန်တီးခြင်း

> [!IMPORTANT]
> OpenAI နှင့် လိုက်ဖက်မှုရှိစေရန် Azure CLI ကို နောက်ဆုံးဗားရှင်းသို့ အပ်ဒိတ်လုပ်ရန် အကြံပြုပါသည်။
> အောက်ပါတို့ကို ကြည့်ပါ [လမ်းညွှန်စာတမ်း](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. ရင်းမြစ်အုပ်စုတစ်ခု ဖန်တီးပါ

> [!NOTE]
> ဤညွှန်ကြားချက်များအတွက် East US ရှိ "semantic-video-search" အမည်ရှိ ရင်းမြစ်အုပ်စုကို အသုံးပြုထားသည်။
> ရင်းမြစ်အုပ်စု၏ အမည်ကို ပြောင်းနိုင်သော်လည်း ရင်းမြစ်များ၏ တည်နေရာကို ပြောင်းလဲသည့်အခါ 
> အောက်ပါတို့ကို စစ်ဆေးပါ [မော်ဒယ်ရရှိနိုင်မှု ဇယား](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Azure OpenAI Service ရင်းမြစ်တစ်ခု ဖန်တီးပါ။

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. ဤအပလီကေးရှင်းတွင် အသုံးပြုရန် endpoint နှင့် key များကို ရယူပါ

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. အောက်ပါမော်ဒယ်များကို ဖြန့်ချိပါ -
   - `text-embedding-3-small` ဗားရှင်း `1`၊ အမည်မှာ `text-embedding-3-small`
   - `gpt-5-mini` အမည်မှာ `gpt-5-mini`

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

## လိုအပ်သော ဆော့ဖ်ဝဲ

- [Python 3.9](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) သို့မဟုတ် ၎င်းထက်မြင့်သော ဗားရှင်း

## ပတ်ဝန်းကျင်ကိန်းရှင်များ

YouTube စာသားမှတ်တမ်းဒေတာ ပြင်ဆင်သည့် စခရစ်များကို လုပ်ဆောင်ရန် အောက်ပါ ပတ်ဝန်းကျင်ကိန်းရှင်များ လိုအပ်သည်။

### Windows တွင်

ကိန်းရှင်များကို သင့် `user` ပတ်ဝန်းကျင်ကိန်းရှင်များတွင် ထည့်ရန် အကြံပြုပါသည်။
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` အတွက် [USER] > `New`.

```text
AZURE_OPENAI_API_KEY  \<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT \<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME \<your Azure OpenAI Service model deployment name>
GOOGLE_DEVELOPER_API_KEY = \<your Google developer API key>
```

<!-- You can add the environment variables to your PowerShell profile.

```powershell
$env:AZURE_OPENAI_API_KEY = "<your Azure OpenAI Service API key>"
$env:AZURE_OPENAI_ENDPOINT = "<your Azure OpenAI Service endpoint>"
$env:AZURE_OPENAI_MODEL_DEPLOYMENT_NAME = "<your Azure OpenAI Service model deployment name>"
$env:GOOGLE_DEVELOPER_API_KEY = "<your Google developer API key>"
``` -->

### Linux နှင့် macOS တွင်

အောက်ပါ export များကို သင့် `~/.bashrc` သို့မဟုတ် `~/.zshrc` ဖိုင်တွင် ထည့်ရန် အကြံပြုပါသည်။

```bash
export AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
export AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your Azure OpenAI Service model deployment name>
export GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

## လိုအပ်သော Python 라이ဘ্রရီများကို ထည့်သွင်းခြင်း

1. အောက်ပါ [git client](https://git-scm.com/downloads?WT.mc_id=academic-105485-koreyst) ကို မထည့်သွင်းရသေးပါက ထည့်သွင်းပါ။
1. အောက်ပါ `Terminal` ဝင်းဒိုးမှ နမူနာကို သင်နှစ်သက်ရာ repo ဖိုင်တွဲသို့ clone လုပ်ပါ။

    ```bash
    git clone https://github.com/gloveboxes/semanic-search-openai-embeddings-functions.git
    ```

1. အောက်ပါ `data_prep` ဖိုင်တွဲသို့ သွားပါ။

   ```bash
   cd semanic-search-openai-embeddings-functions/src/data_prep
   ```

1. Python virtual environment တစ်ခု ဖန်တီးပါ။

    Windows တွင် -

    ```powershell
    python -m venv .venv
    ```

    macOS နှင့် Linux တွင် -

    ```bash
    python3 -m venv .venv
    ```

1. Python virtual environment ကို အသက်သွင်းပါ။

   Windows တွင် -

   ```powershell
   .venv\Scripts\activate
   ```

   macOS နှင့် Linux တွင် -

   ```bash
   source .venv/bin/activate
   ```

1. လိုအပ်သော လိုင်ဘրရီများကို ထည့်သွင်းပါ။

   Windows တွင် -

   ```powershell
   pip install -r requirements.txt
   ```

   macOS နှင့် Linux တွင် -

   ```bash
   pip3 install -r requirements.txt
   ```

## YouTube စာသားမှတ်တမ်းဒေတာ ပြင်ဆင်သည့် စခရစ်များကို လုပ်ဆောင်ခြင်း

### Windows တွင်

```powershell
.\transcripts_prepare.ps1
```

### macOS နှင့် Linux တွင်

```bash
./transcripts_prepare.sh
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->