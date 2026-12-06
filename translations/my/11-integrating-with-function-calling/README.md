# Function Calling နှင့် ပေါင်းစပ်ခြင်း  

[![Function Calling နှင့် ပေါင်းစပ်ခြင်း](../../../translated_images/my/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)  

သင်သည် မတိုင်မီသင်ခန်းစာများတွင် များစွာလေ့လာသင်ယူခဲ့ပါပြီ။ သို့သော် ထပ်မံ တိုးတက်ကောင်းမွန်စေရန် လိုအပ်သည်။ တချို့သော အခက်အခဲများကို ဖြေရှင်းရလိမ့်မည်မှာ တုံ့ပြန်ချက် ဖောแมတ်ကို ပိုမိုတည်ငြိမ်ပြီး အလွယ်တကူ အသုံးပြုနိုင်စေရန် ဖြစ်သည်။ ထို့အပြင် အခြားအရင်းအမြစ်များမှ ဒေတာများကို ထပ်ထည့်လိုလျှင်လည်း ဤအပိုင်းတွင် လုပ်ဆောင်မည်ဖြစ်သည်။  

အထက်ဖော်ပြပါ ပြဿနာများကို ဤအခန်းက လေ့လာမည်ဖြစ်သည်။  

## နိဒါန်း  

ဤသင်ခန်းစာတွင် လေ့လာသွားမည့်အချက်များမှာ-  

- Function calling ဆိုတာဘာလဲ၊ ၎င်း၏ အသုံးများကို ရှင်းပြမည်။  
- Azure OpenAI ကို အသုံးပြု၍ function call များ ဖန်တီးခြင်း။  
- Function call ကို application ထဲတွင် ပေါင်းစပ်ပုံ။  

## သင်ယူရမည့် ရည်မှန်းချက်များ  

ဤသင်ခန်းစာပြီးစီးသည်နှင့် အောက်ပါအရာများကို ပြုလုပ်နိုင်မည်ဖြစ်သည်-  

- Function calling အသုံးပြုရသည့် ရည်ရွယ်ချက်ကို ရှင်းပြနိုင်ခြင်း။  
- Azure OpenAI Service သုံးပြီး Function Call ကို စတင်တပ်ဆင်နိုင်ခြင်း။  
- မိမိ application ၏ အသုံးအတွက် အသုံးဝင်သော function call များ ဆွဲဆောင်နိုင်ခြင်း။  

## ပြသနာရပ်- Function များဖြင့် chatbot ကို တိုးတက်ကောင်းမွန်စေရန်  

ဤသင်ခန်းစာအတွက် ကျွန်ုပ်တို့၏ ကောင်ပျိုးရေးစတားတပ်အသင်းအတွက် အသုံးပြုသူများကို နည်းပညာ သင်တန်းများ ရှာဖွေသည့် chatbot ၏ အင်္ဂါရပ်တစ်ခု မိတ်ဆက်ပါမည်။ အသုံးပြုသူ၏ ကျွမ်းကျင်မှုအဆင့်၊ လက်ရှိတာဝန်နှင့် စိတ်ဝင်စားသောနည်းပညာကို ကိုက်ညီသည့် သင်တန်းများကို အကြံပြုမည်ဖြစ်သည်။  

ဤအခြေအနေကို ပြုလုပ်ရန် အောက်ပါ အရာများ ပေါင်းစပ်အသုံးပြုမည်-  

- `Azure OpenAI` ကို အသုံးပြု၍ အသုံးပြုသူအတွက် စကားပြောအတွေ့အကြုံဖန်တီးခြင်း။  
- `Microsoft Learn Catalog API` ကို အသုံးပြု၍ အသုံးပြုသူ၏ တောင်းဆိုချက်အပေါ်မှ သင်တန်းများ ရှာဖွေရာ၌ အကူဖြစ်စေခြင်း။  
- `Function Calling` ကို အသုံးပြု၍ အသုံးပြုသူ၏ မေးခွန်းကို function တစ်ခုဆီသို့ ပို့၍ API တောင်းဆိုချက် ပြုလုပ်ခြင်း။  

စတင်ရန်အတွက် function calling ကို ဘာကြောင့် အသုံးပြုကြမှလဲဆိုတာကို ကြည့်မယ်။  

## Function Calling အကြောင်း  

Function calling မတိုင်မီ LLM မှ တုံ့ပြန်ချက်များမှာ ဖောแมတ်မရှိပုံစံနှင့် မတက်ကြွသောဖြစ်ပေါ်ချက်များဖြစ်ပြီး developer များသည် တုံ့ပြန်မှု အမျိုးမျိုးကို ကိုင်တွယ်နိုင်ရန် ရိုက်နှိပ်ခက်ခဲသည့် စစ်ဆေးရေး ကုဒ်ကိရိယာများရေးရန် လိုအပ်နေခဲ့သည်။ အသုံးပြုသူများက "စတော့(စ်)ဟိုလ်(မ)မှာ လက်ရှိ မိုးလေဝသက ဘာလဲ?" ဆိုသော မေးခွန်းများကို ဖြေဆိုချက် မရနိုင်ခဲ့ကြောင်း ဖြစ်ပါသည်။ ၎င်းသည် မော်ဒယ်များသည် သင်ကြားခဲ့သည့် အချိန်မှ ကန့်သတ်ထားနေတာ ဖြစ်၏။  

Function Calling သည် Azure OpenAI Service ရဲ့ အင်္ဂါရပ်တစ်ခုဖြစ်ပြီး အောက်ပါ ကန့်သတ်ချက်များကို ဖြေရှင်းသည်-  

- **တုံ့ပြန်ချက် ဖောแมတ် တည်ငြိမ်ခြင်း** ။  တုံ့ပြန်မှု ဖောแมတ်ကို ပိုမို ထိန်းချုပ်နိုင်လျှင် အခြားစနစ်များနှင့် ပေါင်းစပ် အဆင်ပြေစွာ ဆက်သွယ်နိုင်သည်။  
- **ပြင်ပ ဒေတာအသုံးပြုနိုင်ခြင်း** ။ သတင်းအချက်အလက်များကို နေရာအမျိုးမျိုးမှ အသုံးပြုနိုင်ခြင်း။  

## ပြဿနာကို အခြေအနေတစ်ခုမှ တင်ပြခြင်း  

> အောက်ဖော်ပြပါ နမူနာအခြေအနေကို စမ်းသပ်လိုပါက [ပါဝင်သော notebook](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ကို အသုံးပြုရန် အကြံပြုပါသည်။ function များကပြဿနာကို ဘယ်လို ဖြေရှင်းမည်ကို ရှင်းလင်း ဖတ်ရှုနိုင်ဖို့ပင် တင်ပြသွားပါမည်။  

တုံ့ပြန်မှု ဖောแมတ် ပြဿနာကို မည်သို့ ဖြစ်ပေါ်သည်ကို နမူနာဖြင့် ကြည့်မယ်-  

ကျောင်းသားများအတွက် ဒေတာဘေ့စ်တစ်ခု ဖန်တီးကာ သင်တန်းတစ်ခုကို အကြံပြုမည်ဟု ယူဆပါစို့။ အောက်တွင် ကျောင်းသား ၂ ဦး၏ ဖော်ပြချက်များ တော်တော် ဆင်တူကြောင်း တွေ့ရပါသည်။  

၁။ Azure OpenAI resource နှင့် ချိတ်ဆက်မှုတစ်ခု ဖန်တီးပါ-  

   ```python
   import os
   import json
   from openai import OpenAI
   from dotenv import load_dotenv
   load_dotenv()

   # The Responses API is served from the Azure OpenAI (Microsoft Foundry) v1
   # endpoint, so we point the OpenAI client at <your-endpoint>/openai/v1/.
   endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
   client = OpenAI(
   api_key=os.environ['AZURE_OPENAI_API_KEY'],
   base_url=f"{endpoint.rstrip('/')}/openai/v1/",
   )

   deployment=os.environ['AZURE_OPENAI_DEPLOYMENT']
   ```
  
   အောက်တွင် Azure OpenAI ချိတ်ဆက်မှုကို Python ကုဒ်အနေနှင့် ဖော်ပြထားသည်။ v1 endpoint ကိုအသုံးပြုသဖြင့် `api_key` နှင့် `base_url` ကိုသာ သတ်မှတ်ရန် လိုအပ်သည် ( `api_version` မလိုအပ်ပါ)။  

၁။ ကျောင်းသား ဖော်ပြချက် ၂ ခုကို `student_1_description` နှင့် `student_2_description` ဆိုသော variable များ ဖြင့် ဖန်တီးခြင်း။  

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```
  
   ဖော်ပြချက်များကို LLM သို့ပို့၍ ဒေတာများကို ခွဲခြမ်းစိစစ်ရန် ချယ်ထားသည်။ ထို့နောက် ဤဒေတာကို application တွင်သုံး၍ API သို့ပို့ခြင်း သို့မဟုတ် database တွင်သိမ်းဆည်းနိုင်ပါသည်။  

၁။ LLM ကို မည်သည့်အချက်အလက် ရှာဖွေလိုသည်ကို ပြောပြနိုင်ရန် ပရောမ့်ပတ် ၂ ခုတည်းကဲ့သို့ ဖန်တီးပါ-  

   ```python
   prompt1 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_1_description}
   '''

   prompt2 = f'''
   Please extract the following information from the given text and return it as a JSON object:

   name
   major
   school
   grades
   club

   This is the body of text to extract the information from:
   {student_2_description}
   '''
   ```
  
   အထက်ပါ ပရောမ့်ပတ်များသည် အချက်အလက် ရှာဖွေ၍ JSON format ဖြင့် တုံ့ပြန်ရန် LLM ကို ညွှန်ပြသည်။  

၁။ ပရောမ့်ပတ်များနှင့် Azure OpenAI ချိတ်ဆက်မှုကို ပြင်ဆင်ပြီးနောက်, `client.responses.create` ကို အသုံးပြုပြီး LLM သို့ ပရောမ့်ပတ်များတင်ပို့မည်။ `input` variable တွင် ပရောမ့်ပတ်သိမ်းထားပြီး `user` ကို role အနေဖြင့် ပေးအပ်သည်။ ၎င်းသည် အသုံးပြုသူတစ်ဦးမှ chatbot ထံ စာသားရေးသားနေသည်ကို မျဉ်းဆွဲရန်ဖြစ်သည်။  

   ```python
   # response from prompt one
   openai_response1 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt1}],
   store=False,
   )
   openai_response1.output_text

   # response from prompt two
   openai_response2 = client.responses.create(
   model=deployment,
   input = [{'role': 'user', 'content': prompt2}],
   store=False,
   )
   openai_response2.output_text
   ```
  
ယခု, ပြန်လည်တုံ့ပြန်မှုကို `openai_response1.output_text` ကဲ့သို့ ရှာဖွေ၍ တောင်းဆိုချက်နှစ်ခုလုံးကို LLM သို့ ပို့နိုင်ပါပြီ။  

၁။ နောက်ဆုံးတွင် `json.loads` ကို ခေါ်၍ တုံ့ပြန်မှုကို JSON ဖော်မတ်သို့ ပြောင်းလဲနိုင်သည်-  

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```
  
   တုံ့ပြန်မှု ၁-  

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```
  
   တုံ့ပြန်မှု ၂-  

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```
  
   ပရောမ့်ပတ်နှင့် ဖော်ပြချက်များ တူညီသော်လည်း `Grades` အရာဝတ္ထု၏ တန်ဖိုးများသည် အမျိုးအစားကွဲပြားပြသသည်။ ဥပမာအားဖြင့် `3.7` သို့မဟုတ် `3.7 GPA` စသည်ဖြင့် ဖြစ်နိုင်သည်။  

   ၎င်းရလဒ်သည် LLM သည် စာသားပရောမ့်ပတ်၏ အမြည်းအတိုက်ဒေတာကို လက်ခံပြီး အနုတ်လက္ခဏာမျိုးမပါသော ဒေတာကို တုံ့ပြန်ပေးခြင်းကြောင့်ဖြစ်သည်။ ဒါကြောင့် ဒေတာသိမ်းဆည်းခြင်း သို့ သုံးစွဲမှုအတွက် တစ်သက်တမ်းတည်းဖော်မတ်ရှိရမည်။  

ထို့ကြောင့် ဖော်မတ်ပြဿနာကို မည်သို့ ဖြေရှင်းမည်နည်း? function calling သုံးခြင်းဖြင့် ပြဿနာဖြေရှင်းနိုင်သည်။ function calling အသုံးပြုသည့်အခါ LLM သည် တကယ် function မခေါ်လိုက်ပေ။ မဟုတ်ပါ။ ဘာကြောင့်ဆိုသော် LLM အတွက် တုံ့ပြန်ချက်ဖော်မတ်တစ်ခု ဖန်တီးပေးခြင်းဖြစ်သည်။ ထို့နောက် ၎င်းဖော်မတ်ထားသည့် function responseများကို အသုံးပြုပြီး လိုအပ်သည့် function ကို အက်ပလီကေးရှင်းတွေထဲတွင် ပြေးဆွဲနိုင်သည်။  

![function flow](../../../translated_images/my/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)  

ဤ function က ထုတ်ပြန်သော အရာကို ပြန်ယူပြီး LLM ထံ ပို့သည်။ ပြီးလျှင် LLM သည် သဘာဝဘာသာစကားအသုံးပြု၍ အသုံးပြုသူမေးခွန်းအတွက် ဖြေဆိုမည်ဖြစ်သည်။  

## function call များ သုံးနိုင်သည့် အခြေအနေများ  

function call များ တိုးတက်မှု ရရှိစေမည့် အမျိုးမျိုးသော အသုံးပြုမှုအခြေအနေများ ရှိသည်-  

- **ပြင်ပကိရိယာများကို ခေါ်ယူခြင်း** ။ Chatbot များသည် အသုံးပြုသူ၏မေးခွန်းများကို ဖြေရှင်းရန် အလွန်ကောင်းမွန်သည်။ function calling ကို သုံး၍ chatbot များသည် အသုံးပြုသူထံမှ စာသားမက်ဆေ့ခ်ျများကို အသုံးပြုကာ တာဝန်တစ်ချို့ ပြီးမြောက်စေသည်။ ဥပမာအားဖြင့် ကျောင်းသားတစ်ဦးက "ကျွန်ုပ်ရဲ့ အကူအညီ ပိုလိုအပ်နေသည်ဟု သင်တန်းရှင်ထံ အီးမေးလ်ပို့ပါ" ဟူ၍ မေးမြန်းသည်။ ထိုသို့တောင်းဆိုမှုကို `send_email(to: string, body: string)` function ကို ခေါ်စေပါသည်။  

- **API သို့မဟုတ် ဒေတာဘေ့စ် Query များ ဖန်တီးခြင်း** ။ အသုံးပြုသူများသည် သဘာဝဘာသာစကားဖြင့် အချက်အလက်ရှာနိုင်ပြီး ၎င်းသည် query သို့မဟုတ် API တောင်းဆိုမှုအဖြစ် ဖော်ပြပါသည်။ ဥပမာအားဖြင့် ပါမောက္ခတစ်ဦးသည် "နောက်ဆုံးအလုပ်အပ်စာပိုင်းကို ဆောင်ရွက်ပြီး ကျောင်းသားများ ဘယ်သူလဲ?" ဟု မေးမြန်းပြီး `get_completed(student_name: string, assignment: int, current_status: string)` function ကို ခေါ်နိုင်သည်။  

- **ဖော်မတ်ပြု ဒေတာအဆင့်မြှင့်ခြင်း** ။ အသုံးပြုသူများသည် စာသားတစ်ပိုင်း သို့မဟုတ် CSV ကို ယူပြီး LLM သုံး၍ အရေးကြီးသော အချက်အလက်များ ဆွဲထုတ်နိုင်သည်။ ဥပမာအားဖြင့် ကျောင်းသားတစ်ဦးသည် ငြိမ်းချမ်းရေး သဘောတူညီချက်များအပေါ် Wikipedia ဆောင်းပါးကို AI flashcard များ ဖန်တီးရာ၌ အသုံးပြုနိုင်သည်။ ၎င်းကို `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)` function သုံး၍ ပြုလုပ်နိုင်ပါသည်။  

## ပထမ function call ကို ဖန်တီးခြင်း  

Function call ဖန်တီးခြင်းလုပ်ငန်းစဉ်တွင် အဓိက လုပ်ငန်း ၃ ချက် ပါဝင်သည်-  

၁။ function များ (ကိရိယာများ) စာရင်းနှင့် အသုံးပြုသူ စာသားကို Responses API သို့ ခေါ်ယူခြင်း။  
၂။ မော်ဒယ်၏ တုံ့ပြန်မှုကို ဖတ်ရှု၍ လုပ်ဆောင်ရန် လုပ်ငန်းစဉ် တစ်ခု (function သို့ API call ကို အလုပ်လုပ်ခြင်း) ပြုလုပ်ခြင်း။  
၃။ function မှ တုံ့ပြန်မှုကို Responses API သို့ ပြန်လည် ခေါ်ယူ၍ အသုံးပြုသူ အတွက် ဖြေဆိုချက် ဖန်တီးရန် အချက်အလက်အသုံးပြုခြင်း။  

![LLM Flow](../../../translated_images/my/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)  

### အဆင့် ၁ - မက်ဆေ့ခ်ျများ ဖန်တီးခြင်း  

ပထမအဆင့်မှာ အသုံးပြုသူ စာသားတစ်ခု ဖန်တီးရန်ဖြစ်သည်။ ၎င်းကို စာသားထည့်သွင်းရန် input ၏ တန်ဖိုးမှ dynamic အဖြစ် သတ်မှတ်နိုင်သလို မိမိလည်း တန်ဖိုးပေးနိုင်သည်။ Responses API ဖြင့် ပထမဆုံးအကြိမ် လုပ်ဆောင်ပါက `role` နှင့် `content` ကို သတ်မှတ်ရမည်။  

`role` သည် `system` (rule ဖန်တီးခြင်း), `assistant` (မော်ဒယ်), သို့မဟုတ် `user` (အဆုံးသတ် အသုံးပြုသူ) ဖြစ်နိုင်သည်။ function calling အတွက် `user` အဖြစ် သတ်မှတ်ပြီး မေးခွန်း ဥပမာတစ်ခု ပေးသည်။  

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```
  
role များ သတ်မှတ်ခြင်းဖြင့် system က စကားပြောနေသည် စသည့် ခွဲခြားချက်များ ပြုလာပြီး LLM သည် စကားပြောသမိုင်းကို ဖန်တီးနိုင်သည်။  

### အဆင့် ၂ - function များ ဖန်တီးခြင်း  

နောက်တစ်ဆင့်မှာ function တစ်ခုနှင့် ၎င်း၏ parameter များကို သတ်မှတ်ပေးသည်။ ဒီမှာ `search_courses` function တစ်ခုသာ သုံးမည်ဖြစ်သော်လည်း၊ များစွာ ဖန်တီးနိုင်သည်။  

> **အရေးကြီး** : function များကို system message ထဲတွင် LLM အတွက် ထည့်သွင်းထားပြီး သင့် token အရေအတွက်ပမာဏတွင် ပါဝင်နေမည် ဖြစ်သည်။  

အောက်တွင် function များကို item စာရင်း အဖြစ် ဖန်တီးထားသည်။ item တစ်ခုစီသည် flat Responses API format သုံးကိရိယာ ဖြစ်ပြီး `type`, `name`, `description` နှင့် `parameters` property များ ပါဝင်သည်-  

```python
functions = [
   {
      "type":"function",
      "name":"search_courses",
      "description":"Retrieves courses from the search index based on the parameters provided",
      "parameters":{
         "type":"object",
         "properties":{
            "role":{
               "type":"string",
               "description":"The role of the learner (i.e. developer, data scientist, student, etc.)"
            },
            "product":{
               "type":"string",
               "description":"The product that the lesson is covering (i.e. Azure, Power BI, etc.)"
            },
            "level":{
               "type":"string",
               "description":"The level of experience the learner has prior to taking the course (i.e. beginner, intermediate, advanced)"
            }
         },
         "required":[
            "role"
         ]
      }
   }
]
```
  
နောက်ထပ် အသေးစိတ် ဖော်ပြချက်ဖြင့် function တစ်ခုစီကို ဖော်ပြပါ-  

- `name` - ခေါ်လိုသော function အမည်။  
- `description` - function ၏ လုပ်ဆောင်ပုံ ဖော်ပြချက်။ ပိုမို သေချာ ရှင်းပြရန် အရေးကြီးသည်။  
- `parameters` - မော်ဒယ်မှ တုံ့ပြန်ချက်အဖြစ် ထုတ်ပေးရန် တန်ဖိုးများနှင့် ဖော်မတ် များရှိသည့် ပရမီတာများ စာရင်း။ အဆိုပါ parameters array ၌ အောက်ဖော်ပြပါ property များပါဝင်ကြသည်-  
  ၁။  `type` - သိမ်းဆည်းမည့် ဒေတာ အမျိုးအစား။  
  ၁။  `properties` - မော်ဒယ် တုံ့ပြန်ရန် သတ်မှတ်ထားသော တန်ဖိုးများ စာရင်း။  
      1. `name` - key က မော်ဒယ်က သူ့ရဲ့ ဖော်မတ်လုပ်ထားတဲ့ ပြန်လည်တုံ့ပြန်မှုထဲမှာ အသုံးပြုမယ့် property ရဲ့ အမည်ဖြစ်ပြီး၊ ဥပမာအဖြစ် `product` ပါ။
      1. `type` - ဒီ property ရဲ့ ဒေတာအမျိုးအစားဖြစ်ပြီး၊ ဥပမာအဖြစ် `string` ပါ။
      1. `description` - သတ်မှတ်ထားတဲ့ property အကြောင်း ဖော်ပြချက်။

အသုံးပြုရန် စနစ်တစ်ခုရှိပြီး မဖြစ်မနေလိုအပ်တဲ့ property ဖြစ်သော `required` ပါရှိသည်။

### အဆင့် ၃ - function ခေါ်ဆိုခြင်း

function ကို သတ်မှတ်ပြီးနောက်၊ အခုတော့ Responses API ထဲမှာ ထည့်သွင်းဖို့ လိုအပ်ပါတယ်။ ဒီကို တောင်းဆိုမှုမှာ `tools` ထည့်ခြင်းဖြင့် ပြုလုပ်ပါတယ်။ ဒီအမှုတွင် `tools=functions` ပါ။

`tool_choice` ကို `auto` သတ်မှတ်နိုင်သော ရွေးချယ်စရာ ရှိသည်။ ၎င်းမှ ရရှိသည်မှာ ကျွန်တော်တို့အစား အသုံးပြုသူ စာတိုက်ပိုင်းအပေါ်မူတည်၍ LLM က ဘယ် function ကို ခေါ်သင့်သလဲ ဆုံးဖြတ်ပေးမယ် ဖြစ်သည်။

အောက်တွင် မူလနမူနာတို့အတိုင်း `client.responses.create` ကိုခေါ်ဆိုထားခြင်း၊ `tools=functions` နှင့် `tool_choice="auto"` ကိုဘယ်လို သတ်မှတ်ထားသည်ကို တွေ့နိုင်ပြီး LLM ကို function ကို ဘယ်အချိန်ခေါ်မလဲ ရွေးချယ်ခွင့်ပြုထားသည်:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

ပြန်လာသော တုံ့ပြန်ချက်တွင် သဘောတူညီချက် ရှိသော `function_call`‌ အရာဝတ္ထု တစ်ခုဟု `response.output` မှာ အောက်ပါပုံစံဖြင့် ပါဝင်သည်။

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

ဒီမှာ function `search_courses` ကို ဘယ်လိုခေါ်ခဲ့ပြီး ဘယ် argument တွေပါဝင်ခဲ့သည်ကို `arguments` property ထဲရှိ JSON ပြန်ကြားချက်အရ တွေ့နိုင်သည်။

ရလာသော အတည်ပြုချက်မှာ LLM သည် function ကိုပေးထားသော argument များနှင့် ကိုက်ညီသော data ကို Responses API call မှ `input` parameter ထဲက တန်ဖိုးဖြင့် ထုတ်ယူနိုင်ခဲ့သည်။ အောက်တွင် `messages` တန်ဖိုးကို သတိပေးလိုက်ပါသည်။

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

ကြည့်မယ်ဆို `student`၊ `Azure` နှင့် `beginner` ကို `messages` မှ ခွဲထုတ်ပြီး function အတွက် ဆက်သွယ်ရမည့် input အဖြစ် သတ်မှတ်ထားသည်။ function များ အသုံးပြုခြင်းသည် prompt မှ အချက်အလက် ရယူရန်နှင့် LLM ကို ဖွဲ့စည်းပုံ ပေးခြင်း၊ ထပ်မံအသုံးပြုနိုင်သော လုပ်ဆောင်ချက်များ ရရှိရန် အကောင်းဆုံးနည်းဖြစ်သည်။

နောက်တစ်ခုမှာ ဒါကို ကျွန်တော်တို့ app ထဲမှာ ဘယ်လို အသုံးပြုမလဲ ကြည့်ရအောင်။

## function ခေါ်ဆိုမှုများကို လျှောက်လွှာထဲ ညှိနှိုင်းခြင်း

LLM က ဖော်ပြထားသော response ကို စမ်းသပ်ပြီးနောက်၊ ယခုအခါ ဒါကို လျှောက်လွှာတစ်ခုထဲမှ ထည့်သွင်းနိုင်ပါပြီ။

### လမ်းကြောင်းစီမံခန့်ခွဲခြင်း

ဒီ function call ကို အက်ပ်မှာ ထည့်သွင်းဖို့ အောက်ပါ အဆင့်များကို ကျင့်သုံးကြရအောင်။

1. အရင်ဆုံး OpenAI ၀န်ဆောင်မှုများကို ခေါ်ဆိုမှုပြုလုပ်ပြီး response မှ function call အရာများကို `output` မှ ခွဲထုတ်ပါ။

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. ယခုမှာ Microsoft Learn API ကို ခေါ်ဆိုကာ သင်တန်းစာရင်းများ ရယူရန် function ကို ဖေါ်ပြပါမည်။

   ```python
   import requests

   def search_courses(role, product, level):
     url = "https://learn.microsoft.com/api/catalog/"
     params = {
        "role": role,
        "product": product,
        "level": level
     }
     response = requests.get(url, params=params)
     modules = response.json()["modules"]
     results = []
     for module in modules[:5]:
        title = module["title"]
        url = module["url"]
        results.append({"title": title, "url": url})
     return str(results)
   ```

   ယခုကဏ္ဍမှာ `functions` ဟူသော variable ထဲတွင် လက်ရှိသတ်မှတ်ထားသော function နာမည်များနှင့် ကိုက်ညီသော Python function တစ်ခုကို တည်ဆောက်ထားသည်။ တစ်ပြင်လုံး ကျွန်တော်တို့ လိုအပ်သော အချက်အလက်များရယူရန် တရားဝင် အပြင်အဆင် API ခေါ်ဆိုမှုများ ပြုလုပ်နေပါသည်။ ဤအမှုဖြစ်ရာ Microsoft Learn API နှင့် ဆန့်ကျင်ရေးအဖြစ် သင်ကြားမှု မော်ဂျူးများကို ရှာဖွေနေသည်။

ကောင်းပါပြီ၊ `functions` variables နှင့် လူနာပါတ်သက် function တစ်ခု ဖန်တီးပြီးနောက်မှာ LLM ကို ဒီနှစ်ခုကို ဘယ်လိုချိတ်ဆက်ရမလဲ၊ မိမိ Python function ကို ဘယ်လိုခေါ်ဆိုကြမလဲ ပြောပြပါ။

1. Python function ခေါ်ရန် လိုအပ်မလား စစ်ဆေးရန် ဆိုရင် LLM response ကိုကြည့်ပြီး `function_call` item ပါဝင်မလာရင် function ထားခဲ့တာကို ခေါ်ဆိုပါမယ်။ အောက်ပါနည်းလမ်းအတိုင်း စစ်ဆေးနိုင်သည်။

   ```python
   # Check if the model wants to call a function
   if tool_calls:
    for tool_call in tool_calls:
     print("Recommended Function call:")
     print(tool_call.name)
     print()

     # Call the function.
     function_name = tool_call.name

     available_functions = {
             "search_courses": search_courses,
     }
     function_to_call = available_functions[function_name]

     function_args = json.loads(tool_call.arguments)
     function_response = function_to_call(**function_args)

     print("Output of function call:")
     print(function_response)
     print(type(function_response))

     # Add the function call and its result back to the conversation.
     # The model's function_call item must be appended before its output.
     messages.append(tool_call)  # the assistant's function_call item
     messages.append( # the function result
         {
             "type": "function_call_output",
             "call_id": tool_call.call_id,
             "output": function_response,
         }
     )
   ```

   ဒီတန်းသုံးကြောင်းက function နာမည်၊ argument များကို ခွဲထုတ်ပြီး function call ပြုလုပ်သည်။

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   အောက်တွင် မိမိကုဒ်ကို အလုပ်အဖြစ် ထွက်ရှိသည်။

   **ထွက်ရှိချက်**

   ```Recommended Function call:
   {
     "name": "search_courses",
     "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
   }

   Output of function call:
   [{'title': 'Describe concepts of cryptography', 'url': 'https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Introduction to audio classification with TensorFlow', 'url': 'https://learn.microsoft.com/en-
   us/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi'}, {'title': 'Design a Performant Data Model in Azure SQL
   Database with Azure Data Studio', 'url': 'https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?
   WT.mc_id=api_CatalogApi'}, {'title': 'Getting started with the Microsoft Cloud Adoption Framework for Azure', 'url':
   'https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi'}, {'title': 'Set up the
   Rust development environment', 'url': 'https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi'}]
   <class 'str'>
   ```

1. ယခုလည်း သတင်းအချက်အလက်အသစ်အား `messages` ထားပြီး LLM ထံသို့ ပို့လိုက်ကာ API JSON formatted response မဟုတ်ဘဲ သဘာဝဘာသာဖြင့် ပြန်လည်တုံ့ပြန်ချက် ရရှိစေရန် ရည်ရွယ်သည်။

   ```python
   print("Messages in next request:")
   print(messages)
   print()

   second_response = client.responses.create(
      input=messages,
      model=deployment,
      tool_choice="auto",
      tools=functions,
      store=False,
         )  # get a new response from the model where it can see the function response


   print(second_response.output_text)
   ```

   **ထွက်ရှိချက်**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## အပ်ငွေ

Azure OpenAI Function Calling သင်ယူမှုကို ဆက်လက်တိုးတက်ရန်အတွက် သင်ရေးဆွဲနိုင်သည်။

- သင်ယူသူများအတွက် အတန်းများ ပိုမိုရှာဖွေဖို့ အပေါ်မှာ လုပ်ဆောင်ချက် parameters ပိုများစေခြင်း။
- သင်ယူသူ၏ မိမိဘာသာစကားကဲ့သို့ အချက်အလက်များ ပိုမိုယူရန် function call အသစ် တစ်ခု ဖန်တီးခြင်း။
- function call နှင့်/သို့မဟုတ် API call မှ သင့်လျော်သော အတန်းများ မရသောအခါ error handling ပြုလုပ်ခြင်း။

အညွှန်း- ဒီ data များဘယ်လို ဘယ်နေရာမှာ ရနိုင်သည်ဆိုတာ ကြည့်ရန်အတွက် [Learn API reference documentation](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) စာမျက်နှာကို လိုက်နာပါ။

## လုပ်ရတာကောင်းလို့! နောက်တစ်ဆင့်ဆက်လုပ်ပါ

ဒီသင်ခန်းစာပြီးစီးလျှင် ကျွန်ုပ်တို့ရဲ့ [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ကို ကြည့်ပြီး Generative AI နယ်ပယ်မှာ ပိုမိုတိုးတက်လာနိုင်ပါတယ်။

Lesson 12 သို့ သွားပါ၊ ဒီမှာတော့ [AI အပလီကေးရှင်းများအတွက် UX ဒီဇိုင်း နှင့်ပတ်သက်ပြီး](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst) ကြည့်ရှုသွားမည် ဖြစ်ပါသည်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->