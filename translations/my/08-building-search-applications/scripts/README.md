# စာသားမှတ်တမ်းဒေတာ ပြင်ဆင်ခြင်း

စာသားမှတ်တမ်းဒေတာ ပြင်ဆင်ရန် စခရစ်များသည် YouTube ဗီဒီယိုများ၏ စာသားမှတ်တမ်းများကို ဒေါင်းလုဒ်လုပ်ပြီး၊ Semantic Search with OpenAI Embeddings and Functions နမူနာတွင် အသုံးပြုနိုင်ရန် ပြင်ဆင်ပေးသည်။

စာသားမှတ်တမ်းဒေတာ ပြင်ဆင်ရန် စခရစ်များကို နောက်ဆုံးထွက် Windows 11၊ macOS Ventura နှင့် Ubuntu 22.04 (နှင့်အထက်ဗားရှင်းများတွင် စမ်းသပ်ထားသည်).

## လိုအပ်သော Azure OpenAI Service ရင်းမြစ်များ ဖန်တီးခြင်း

> [!IMPORTANT]
> OpenAI နှင့် ကိုက်ညီမှုရှိစေရန် Azure CLI ကို နောက်ဆုံးဗားရှင်းသို့ အပ်ဒိတ်လုပ်ရန် အကြံပြုပါသည်
> ကြည့်ရှုရန် [မှတ်တမ်းအချက်အလက်](https://learn.microsoft.com/cli/azure/update-azure-cli?WT.mc_id=academic-105485-koreyst)

1. ရင်းမြစ်အုပ်စုတစ်ခု ဖန်တီးပါ

> [!NOTE]
> ဤညွှန်ကြားချက်များတွင် East US ရှိ "semantic-video-search" အမည်ရှိ ရင်းမြစ်အုပ်စုကို အသုံးပြုထားပါသည်။
> ရင်းမြစ်အုပ်စု၏ အမည်ကို ပြောင်းလဲနိုင်သော်လည်း ရင်းမြစ်များအတွက် တည်နေရာကို ပြောင်းလဲသည့်အခါ 
> ကို စစ်ဆေးပါ [မော်ဒယ်ရရှိနိုင်မှုဇယား](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```console
az group create --name semantic-video-search --location eastus
```

1. Azure OpenAI Service ရင်းမြစ်တစ်ခု ဖန်တီးပါ။

```console
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

1. ဤအက်ပ်တွင် အသုံးပြုရန် endpoint နှင့် keys များကို ရယူပါ

```console
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

1. အောက်ပါမော်ဒယ်များကို အသုံးပြုချထားပါ-
   - `text-embedding-3-small` ဗားရှင်း `1`အမည်မှာ `text-embedding-3-small`
   - `gpt-6-luna` ဗားရှင်း `2026-09-22`အမည်မှာ `gpt-6-luna`; ဦးစွာ စစ်ဆေးပါ [ဝန်ဆောင်မှုပေးသူ၏ သက်တမ်းစက်ဝန်းဆိုင်ရာ သုံးသပ်ချက်](../../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) နှင့် ဒေသအလိုက် ရရှိနိုင်မှုကို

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

## လိုအပ်သော ဆော့ဖ်ဝဲ

- [Python 3.12 သို့မဟုတ် နောက်ပိုင်းဗားရှင်း](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst); ပတ်ဝန်းကျင်အသစ်တစ်ခုအတွက် Python 3.14.11 ကို အကြံပြုပါသည်။

## ပတ်ဝန်းကျင် ကိန်းရှင်များ

YouTube စာသားမှတ်တမ်းဒေတာ ပြင်ဆင်ရန် စခရစ်များကို လုပ်ဆောင်ရန် အောက်ပါ ပတ်ဝန်းကျင်ကိန်းရှင်များ လိုအပ်ပါသည်။

### Windows တွင်

ကိန်းရှင်များကို သင်၏ `user` ပတ်ဝန်းကျင်ကိန်းရှင်များထဲသို့ ထည့်ရန် အကြံပြုပါသည်။
`Windows Start` > `Edit the system environment variables` > `Environment Variables` > `User variables` အတွက် [USER] > `New`.

```text
AZURE_OPENAI_API_KEY=<your Azure OpenAI Service API key>
AZURE_OPENAI_ENDPOINT=<your Azure OpenAI Service endpoint>
AZURE_OPENAI_MODEL_DEPLOYMENT_NAME=<your model deployment name; defaults to gpt-6-luna>
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT=<your embeddings deployment name; defaults to text-embedding-3-small>
GOOGLE_DEVELOPER_API_KEY=<your Google developer API key>
```

### Linux နှင့် macOS တွင်

အောက်ပါ export များကို သင်၏ `~/.bashrc` သို့မဟုတ် `~/.zshrc` ဖိုင်ထဲသို့ ထည့်ရန် အကြံပြုပါသည်။

```bash
export AZURE_OPENAI_API_KEY="<your Azure OpenAI Service API key>"
export AZURE_OPENAI_ENDPOINT="<your Azure OpenAI Service endpoint>"
export AZURE_OPENAI_MODEL_DEPLOYMENT_NAME="<your model deployment name>"
export AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT="<your embeddings deployment name>"
export GOOGLE_DEVELOPER_API_KEY="<your Google developer API key>"
```

## လိုအပ်သော Python စာကြည့်တိုက်များကို ထည့်သွင်းပါ

ဒေတာပြင်ဆင်ရေး စခရစ်များကို ဤ repository တွင် ထည့်သွင်းထားပြီးဖြစ်သောကြောင့် သီးခြားနမူနာ repository တစ်ခုကို clone လုပ်ရန် မလိုအပ်ပါ။ repository ၏ ပင်မဖိုဒါမှ scripts ဖိုဒါသို့ ဝင်ပြီး virtual environment တစ်ခု ဖန်တီးပါ။

Windows တွင်:

```powershell
cd .\08-building-search-applications\scripts
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS နှင့် Linux တွင်:

```bash
cd 08-building-search-applications/scripts
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## YouTube စာသားမှတ်တမ်းဒေတာ ပြင်ဆင်ရန် စခရစ်များကို လုပ်ဆောင်ပါ

သင့်လည်ပတ်မှုစနစ်အတွက် သက်ဆိုင်ရာ command ကို `08-building-search-applications/scripts` ဖိုဒါမှ လုပ်ဆောင်ပါ။ စခရစ်များသည် YouTube Data API နှင့် Azure OpenAI ကို ခေါ်သုံးမည်ဖြစ်ပြီး အခကြေးငွေ ကုန်ကျနိုင်ပါသည်။

### Windows တွင်

```powershell
.\prepare_transcripts_ai_show.ps1
```

### macOS နှင့် Linux တွင်

```bash
./prepare_transcripts_ai_show.sh
```

သုံးမိနစ်စာ ရှာဖွေရေးအညွှန်းကို အောက်ပါနေရာတွင် ရေးသားသိမ်းဆည်းထားသည် `transcripts_the_ai_show/output/embedding_index_3m.json`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->