# Function calling နှင့် ပေါင်းစည်းခြင်း

[![Function calling နှင့် ပေါင်းစည်းခြင်း](../../../translated_images/my/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

ယခင်သင်ခန်းစာများတွင် ယခုအချိန်အထိ အတော်များများကို သင်ယူခဲ့ပြီးဖြစ်သည်။ သို့သော် ထပ်မံတိုးတက်အောင် လုပ်ဆောင်နိုင်ပါသေးသည်။ နောက်ပိုင်းတွင် တုံ့ပြန်ချက်ကို ပိုမိုလွယ်ကူစွာ အသုံးပြုနိုင်စေရန် ပိုမိုတသမတ်တည်းရှိသော တုံ့ပြန်မှုပုံစံကို မည်သို့ရရှိနိုင်မည်နည်းဆိုသည့်အချက်ကို ဖြေရှင်းနိုင်သည်။ ထို့အပြင် ကျွန်ုပ်တို့၏အက်ပ်ကို ပိုမိုကြွယ်ဝစေရန် အခြားအရင်းအမြစ်များမှ ဒေတာများကိုလည်း ထည့်သွင်းလိုနိုင်သည်။

အထက်တွင် ဖော်ပြထားသော ပြဿနာများကို ဤအခန်းတွင် ဖြေရှင်းရန် ရည်ရွယ်ထားသည်။

## မိတ်ဆက်

ဤသင်ခန်းစာတွင် အောက်ပါတို့ကို လေ့လာပါမည်-

- Function calling ဆိုသည်မှာ အဘယ်နည်း၊ ၎င်းကို မည်သည့်နေရာများတွင် အသုံးပြုနိုင်သည်ကို ရှင်းပြခြင်း။
- Azure OpenAI ကို အသုံးပြု၍ function call တစ်ခု ဖန်တီးခြင်း။
- Function call တစ်ခုကို အက်ပ်တစ်ခုအတွင်း ပေါင်းစည်းနည်း။

## သင်ယူမှုရည်မှန်းချက်များ

ဤသင်ခန်းစာအဆုံးတွင် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်ဖြစ်သည်-

- Function calling ကို အသုံးပြုရသည့် ရည်ရွယ်ချက်ကို ရှင်းပြခြင်း။
- Azure OpenAI Service ကို အသုံးပြု၍ Function Call ကို စတင်သတ်မှတ်ခြင်း။
- သင့်အက်ပ်၏ အသုံးပြုမှုအခြေအနေနှင့် ကိုက်ညီသော ထိရောက်သည့် function call များကို ဒီဇိုင်းဆွဲခြင်း။

## အခြေအနေဥပမာ- chatbot ကို function များဖြင့် ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ခြင်း

ဤသင်ခန်းစာတွင် အသုံးပြုသူများအား နည်းပညာသင်တန်းများ ရှာဖွေရန် chatbot ကို အသုံးပြုခွင့်ပေးသည့် အင်္ဂါရပ်တစ်ခုကို ကျွန်ုပ်တို့၏ ပညာရေး startup အတွက် တည်ဆောက်လိုသည်။ အသုံးပြုသူ၏ ကျွမ်းကျင်မှုအဆင့်၊ လက်ရှိရာထူးနှင့် စိတ်ဝင်စားသည့် နည်းပညာတို့နှင့် ကိုက်ညီသော သင်တန်းများကို အကြံပြုပါမည်။

ဤအခြေအနေကို ပြီးမြောက်ရန် အောက်ပါတို့ကို ပေါင်းစပ်အသုံးပြုပါမည်-

- `Azure OpenAI` အသုံးပြုသူအတွက် chat အတွေ့အကြုံတစ်ခု ဖန်တီးရန်။
- `Microsoft Learn Catalog API` အသုံးပြုသူ၏ တောင်းဆိုချက်အပေါ် အခြေခံ၍ သင်တန်းများ ရှာဖွေရာတွင် အသုံးပြုသူများကို ကူညီရန်။
- `Function Calling` အသုံးပြုသူ၏ မေးမြန်းချက်ကို လက်ခံပြီး API တောင်းဆိုမှု ပြုလုပ်ရန် function တစ်ခုထံ ပေးပို့ရန်။

စတင်ရန်၊ ပထမဦးစွာ function calling ကို အဘယ်ကြောင့် အသုံးပြုလိုသနည်းဆိုသည်ကို ကြည့်ကြပါစို့-

## Function Calling ကို အဘယ်ကြောင့် အသုံးပြုသနည်း

Function calling မတိုင်မီ LLM မှ တုံ့ပြန်ချက်များသည် ဖွဲ့စည်းပုံမရှိဘဲ တသမတ်တည်းလည်း မရှိခဲ့ပါ။ တုံ့ပြန်ချက်ပုံစံ ကွဲပြားမှုတိုင်းကို ကိုင်တွယ်နိုင်စေရန် developer များသည် ရှုပ်ထွေးသော အတည်ပြုစစ်ဆေးမှုကုဒ်များ ရေးသားရသည်။ အသုံးပြုသူများသည် “စတော့ဟုမ်းမှာ လက်ရှိ ရာသီဥတု ဘယ်လိုရှိသလဲ” ကဲ့သို့သော အဖြေများကို မရနိုင်ခဲ့ပါ။ အကြောင်းမှာ မော်ဒယ်များသည် ၎င်းတို့ကို လေ့ကျင့်ပေးထားသည့် အချိန်အထိရှိသော ဒေတာများကိုသာ အသုံးပြုနိုင်သောကြောင့် ဖြစ်သည်။

Azure OpenAI Service ၏ Function Calling သည် အောက်ပါ ကန့်သတ်ချက်များကို ကျော်လွှားနိုင်သည့် အင်္ဂါရပ်တစ်ခုဖြစ်သည်-

- **တသမတ်တည်းရှိသော တုံ့ပြန်မှုပုံစံ**. တုံ့ပြန်မှုပုံစံကို ပိုမိုကောင်းမွန်စွာ ထိန်းချုပ်နိုင်လျှင် နောက်ပိုင်းတွင် တုံ့ပြန်ချက်ကို အခြားစနစ်များနှင့် ပေါင်းစည်းအသုံးပြုရန် ပိုမိုလွယ်ကူမည်ဖြစ်သည်။
- **ပြင်ပဒေတာ**. Chat အခြေအနေတွင် အက်ပ်၏ အခြားအရင်းအမြစ်များမှ ဒေတာများကို အသုံးပြုနိုင်ခြင်း။

## အခြေအနေဥပမာတစ်ခုဖြင့် ပြဿနာကို သရုပ်ပြခြင်း

> အသုံးပြုရန် အကြံပြုပါသည် [ပါဝင်သော notebook](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) အောက်ပါအခြေအနေကို ကိုယ်တိုင်လုပ်ဆောင်ကြည့်လိုပါက။ Function များက ပြဿနာကို မည်သို့ဖြေရှင်းပေးနိုင်သည်ကို သရုပ်ပြနေစဉ်တွင်လည်း ဆက်လက်ဖတ်ရှုရုံသာ ပြုလုပ်နိုင်သည်။

တုံ့ပြန်မှုပုံစံဆိုင်ရာ ပြဿနာကို ဖော်ပြသည့် ဥပမာကို ကြည့်ကြပါစို့-

ကျောင်းသားများအတွက် သင့်လျော်သော သင်တန်းများကို အကြံပြုနိုင်ရန် ကျောင်းသားဒေတာဘေ့စ်တစ်ခု ဖန်တီးလိုသည်ဟု ဆိုကြပါစို့။ အောက်တွင် ပါဝင်သည့် ဒေတာများ အလွန်ဆင်တူသော ကျောင်းသားဖော်ပြချက် နှစ်ခုရှိသည်။

1. ကျွန်ုပ်တို့၏ Azure OpenAI resource သို့ ချိတ်ဆက်မှုတစ်ခု ဖန်တီးပါ-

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

   အောက်တွင် Azure OpenAI သို့ ချိတ်ဆက်မှုကို ပြင်ဆင်သတ်မှတ်ရန် Python ကုဒ်အချို့ကို ဖော်ပြထားသည်။ v1 endpoint ကို အသုံးပြုသောကြောင့် သတ်မှတ်ရန် လိုအပ်သည်မှာ `api_key` နှင့် `base_url` (မ `api_version` လိုအပ်ပါသည်).

1. ကိန်းရှင်များကို အသုံးပြု၍ ကျောင်းသားဖော်ပြချက် နှစ်ခု ဖန်တီးခြင်း `student_1_description` နှင့် `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   အထက်ပါ ကျောင်းသားဖော်ပြချက်များကို LLM ထံ ပေးပို့ပြီး ဒေတာကို ခွဲခြမ်းစိတ်ဖြာစေလိုသည်။ ဤဒေတာကို နောက်ပိုင်းတွင် ကျွန်ုပ်တို့၏အက်ပ်တွင် အသုံးပြုနိုင်ပြီး API သို့ ပေးပို့ခြင်း သို့မဟုတ် ဒေတာဘေ့စ်တွင် သိမ်းဆည်းခြင်းတို့ ပြုလုပ်နိုင်သည်။

1. ကျွန်ုပ်တို့ စိတ်ဝင်စားသည့် အချက်အလက်များကို LLM ထံ ညွှန်ကြားထားသော တူညီသည့် prompt နှစ်ခုကို ဖန်တီးကြပါစို့-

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

   အထက်ပါ prompt များသည် အချက်အလက်များကို ထုတ်ယူပြီး တုံ့ပြန်ချက်ကို JSON ပုံစံဖြင့် ပြန်ပေးရန် LLM ကို ညွှန်ကြားသည်။

1. Prompt များနှင့် Azure OpenAI သို့ ချိတ်ဆက်မှုကို ပြင်ဆင်ပြီးနောက်၊ ယခုအခါ အသုံးပြု၍ prompt များကို LLM ထံ ပေးပို့ပါမည် `client.responses.create`။ Prompt ကို `input` ကိန်းရှင်တွင် သိမ်းဆည်းပြီး အခန်းကဏ္ဍကို သတ်မှတ်ပေးသည် `user`။ ဤသို့ပြုလုပ်ခြင်းသည် အသုံးပြုသူတစ်ဦးက chatbot ထံ စာတိုပေးပို့သည့်ပုံစံကို အတုယူခြင်းဖြစ်သည်။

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

ယခုအခါ တောင်းဆိုချက်နှစ်ခုလုံးကို LLM ထံ ပေးပို့ပြီး အောက်ပါအတိုင်း ရှာဖွေကာ ရရှိသည့် တုံ့ပြန်ချက်ကို စစ်ဆေးနိုင်သည် `openai_response1.output_text`.

1. နောက်ဆုံးအနေဖြင့် ခေါ်ယူခြင်းဖြင့် တုံ့ပြန်ချက်ကို JSON ပုံစံသို့ ပြောင်းလဲနိုင်သည် `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   တုံ့ပြန်ချက် ၁:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   တုံ့ပြန်ချက် ၂:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Prompt များသည် တူညီပြီး ဖော်ပြချက်များလည်း ဆင်တူသော်လည်း၊ `Grades` ဂုဏ်သတ္တိ၏ တန်ဖိုးများကို ပုံစံအမျိုးမျိုးဖြင့် ဖော်မတ်လုပ်ထားသည်ကို တွေ့ရသည်။ တစ်ခါတစ်ရံတွင် ဖော်မတ် `3.7` သို့မဟုတ် `3.7 GPA` ကို ရရှိနိုင်သည်။

   ဤရလဒ်မှာ LLM သည် ရေးသားထားသော prompt ပုံစံရှိ ဖွဲ့စည်းပုံမရှိသော ဒေတာကို လက်ခံပြီး ဖွဲ့စည်းပုံမရှိသော ဒေတာကိုပင် ပြန်ပေးသောကြောင့် ဖြစ်သည်။ ဤဒေတာကို သိမ်းဆည်းခြင်း သို့မဟုတ် အသုံးပြုခြင်းပြုလုပ်သည့်အခါ မည်သည့်အရာကို မျှော်လင့်ရမည်ကို သိနိုင်ရန် ဖွဲ့စည်းပုံတကျသော ပုံစံတစ်ခု လိုအပ်သည်

ဒါဆို ဖော်မတ်ဆိုင်ရာ ပြဿနာကို မည်သို့ဖြေရှင်းမည်နည်း။ Function calling ကို အသုံးပြုခြင်းဖြင့် ဖွဲ့စည်းပုံတကျသော ဒေတာကို ပြန်ရရှိကြောင်း သေချာစေနိုင်သည်။ Function calling ကို အသုံးပြုသည့်အခါ LLM သည် အမှန်တကယ် function များကို ခေါ်ယူခြင်း သို့မဟုတ် လုပ်ဆောင်ခြင်း မပြုပါ။ ၎င်းအစား LLM က တုံ့ပြန်ချက်များအတွက် လိုက်နာရမည့် ဖွဲ့စည်းပုံကို ကျွန်ုပ်တို့ ဖန်တီးပေးသည်။ ထို့နောက် ထိုဖွဲ့စည်းပုံတကျရှိသော တုံ့ပြန်ချက်များကို အသုံးပြု၍ ကျွန်ုပ်တို့၏အက်ပ်များတွင် မည်သည့် function ကို လုပ်ဆောင်ရမည်ကို သိရှိနိုင်သည်။

![function လုပ်ဆောင်မှုစီးဆင်းပုံ](../../../translated_images/my/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

ထို့နောက် function မှ ပြန်လာသည့်အရာကို ယူပြီး LLM ထံ ပြန်ပို့နိုင်သည်။ ထို့နောက် LLM သည် အသုံးပြုသူ၏ မေးမြန်းချက်ကို ဖြေဆိုရန် သဘာဝဘာသာစကားဖြင့် တုံ့ပြန်မည်ဖြစ်သည်။

## Function call များကို အသုံးပြုနိုင်သည့် အခြေအနေများ

Function call များဖြင့် သင့်အက်ပ်ကို ပိုမိုကောင်းမွန်စေနိုင်သည့် အသုံးပြုမှုအခြေအနေ အမျိုးမျိုးရှိသည်။ ဥပမာ-

- **ပြင်ပကိရိယာများကို ခေါ်ယူခြင်း**. Chatbot များသည် အသုံးပြုသူများ၏ မေးခွန်းများကို ဖြေဆိုရာတွင် အလွန်အသုံးဝင်သည်။ Function calling ကို အသုံးပြုခြင်းဖြင့် chatbot များသည် အသုံးပြုသူများထံမှ ရရှိသော စာတိုများကို အသုံးပြု၍ အချို့လုပ်ငန်းများကို ပြီးမြောက်စေနိုင်သည်။ ဥပမာ၊ ကျောင်းသားတစ်ဦးက chatbot ကို “ဒီဘာသာရပ်အတွက် အကူအညီ ပိုလိုအပ်ကြောင်း ကျွန်ုပ်၏ဆရာထံ အီးမေးလ်ပို့ပေးပါ” ဟု တောင်းဆိုနိုင်သည်။ ၎င်းက function call တစ်ခုကို ပြုလုပ်နိုင်သည် `send_email(to: string, body: string)`

- **API သို့မဟုတ် ဒေတာဘေ့စ် Query များ ဖန်တီးခြင်း**. အသုံးပြုသူများသည် သဘာဝဘာသာစကားဖြင့် အချက်အလက်ကို ရှာဖွေနိုင်ပြီး ၎င်းကို ဖော်မတ်တကျရှိသော query သို့မဟုတ် API တောင်းဆိုချက်အဖြစ် ပြောင်းလဲနိုင်သည်။ ဥပမာအားဖြင့် ဆရာတစ်ဦးက “နောက်ဆုံးတာဝန်ကို ပြီးမြောက်ခဲ့သော ကျောင်းသားများက ဘယ်သူတွေလဲ” ဟု တောင်းဆိုလျှင် အမည်ပေးထားသော function တစ်ခုကို ခေါ်ယူနိုင်သည် `get_completed(student_name: string, assignment: int, current_status: string)`

- **ဖွဲ့စည်းပုံတကျသော ဒေတာ ဖန်တီးခြင်း**. အသုံးပြုသူများသည် စာသားအပိုင်းတစ်ခု သို့မဟုတ် CSV ကို ယူပြီး ၎င်းထဲမှ အရေးကြီးသော အချက်အလက်များကို ထုတ်ယူရန် LLM ကို အသုံးပြုနိုင်သည်။ ဥပမာ၊ ကျောင်းသားတစ်ဦးသည် ငြိမ်းချမ်းရေးသဘောတူညီချက်များအကြောင်း Wikipedia ဆောင်းပါးတစ်ပုဒ်မှ AI flashcard များကို ဖန်တီးနိုင်သည်။ ၎င်းကို အမည်ပေးထားသော function တစ်ခုဖြင့် ပြုလုပ်နိုင်သည် `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## သင်၏ ပထမဆုံး Function Call ကို ဖန်တီးခြင်း

Function call တစ်ခု ဖန်တီးရာတွင် အဓိကအဆင့် ၃ ဆင့် ပါဝင်သည်-

1. **ခေါ်ယူခြင်း** သင့် function များစာရင်းနှင့်အတူ Responses API ကို (tools) နှင့် အသုံးပြုသူစာတိုကို ပေးပို့ခြင်း။
2. **ဖတ်ရှုခြင်း** လုပ်ဆောင်ချက်တစ်ခု လုပ်ဆောင်ရန်၊ ဥပမာ function သို့မဟုတ် API Call ကို လုပ်ဆောင်ရန် မော်ဒယ်၏ တုံ့ပြန်ချက်ကို
3. **ပြုလုပ်ခြင်း** အသုံးပြုသူထံ တုံ့ပြန်ချက်ဖန်တီးရန် ထိုအချက်အလက်ကို အသုံးပြုနိုင်စေရန် function မှရသော တုံ့ပြန်ချက်နှင့်အတူ Responses API ကို နောက်တစ်ကြိမ် ခေါ်ယူခြင်း။

![LLM လုပ်ဆောင်မှုစီးဆင်းပုံ](../../../translated_images/my/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### အဆင့် ၁ - စာတိုများ ဖန်တီးခြင်း

ပထမအဆင့်မှာ အသုံးပြုသူစာတိုတစ်ခု ဖန်တီးရန်ဖြစ်သည်။ စာသားထည့်သွင်းသည့်နေရာမှ တန်ဖိုးကို ရယူပြီး ၎င်းကို အလိုအလျောက် သတ်မှတ်နိုင်သကဲ့သို့ ဤနေရာတွင် တန်ဖိုးတစ်ခု သတ်မှတ်နိုင်သည်။ Responses API ကို ပထမဆုံးအသုံးပြုခြင်းဖြစ်ပါက၊ အောက်ပါတို့ကို သတ်မှတ်ရန် လိုအပ်သည် `role` နှင့် `content` စာတို၏

ကို `role` သည် `system` (စည်းမျဉ်းများ ဖန်တီးနေသော), `assistant` (မော်ဒယ်) သို့မဟုတ် `user` (နောက်ဆုံးအသုံးပြုသူ)ဖြစ်နိုင်သည်။ Function calling အတွက် ၎င်းကို `user` နှင့် ဥပမာမေးခွန်းတစ်ခုအဖြစ် သတ်မှတ်ပါမည်။

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

မတူညီသော အခန်းကဏ္ဍများ သတ်မှတ်ပေးခြင်းဖြင့် LLM အတွက် စနစ်က ပြောနေသည်လား၊ အသုံးပြုသူက ပြောနေသည်လားဆိုသည်ကို ရှင်းလင်းစေပြီး LLM က ဆက်လက်အခြေခံတည်ဆောက်နိုင်မည့် စကားပြောမှတ်တမ်းကို ဖန်တီးရာတွင် အထောက်အကူပြုသည်။

### အဆင့် ၂ - function များ ဖန်တီးခြင်း

ထို့နောက် function တစ်ခုနှင့် ထို function ၏ ပါရာမီတာများကို သတ်မှတ်ပါမည်။ ဤနေရာတွင် အမည်ပေးထားသော function တစ်ခုတည်းကိုသာ အသုံးပြုပါမည် `search_courses` သို့သော် function အများအပြားကို ဖန်တီးနိုင်သည်။

> **အရေးကြီးသည်** : Function များကို LLM ထံပေးပို့သော system message တွင် ထည့်သွင်းထားပြီး သင်ရရှိနိုင်သည့် token အရေအတွက်ထဲတွင် ပါဝင်မည်ဖြစ်သည်။

အောက်တွင် function များကို item များပါဝင်သည့် array တစ်ခုအဖြစ် ဖန်တီးထားသည်။ Item တစ်ခုစီသည် flat Responses API ပုံစံရှိ tool တစ်ခုဖြစ်ပြီး၊ ၎င်းတွင် ဂုဏ်သတ္တိများဖြစ်သော `type`, `name`, `description` နှင့် `parameters`:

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

အောက်တွင် function instance တစ်ခုစီကို အသေးစိတ် ဖော်ပြကြပါစို့-

- `name` - ခေါ်ယူစေလိုသော function ၏ အမည်။
- `description` - ဤသည်မှာ function မည်သို့အလုပ်လုပ်သည်ကို ဖော်ပြချက်ဖြစ်သည်။ ဤနေရာတွင် တိကျရှင်းလင်းရန် အရေးကြီးသည်။
- `parameters` - မော်ဒယ်က ၎င်း၏တုံ့ပြန်ချက်တွင် ထုတ်ပေးစေလိုသော တန်ဖိုးများနှင့် ဖော်မတ်များစာရင်း။ Parameters array တွင် item များပါဝင်ပြီး item တစ်ခုစီ၌ အောက်ပါဂုဏ်သတ္တိများ ရှိသည်-
  1.  `type` - ဂုဏ်သတ္တိများကို သိမ်းဆည်းမည့် ဒေတာအမျိုးအစား။
  1.  `properties` - မော်ဒယ်က ၎င်း၏တုံ့ပြန်ချက်အတွက် အသုံးပြုမည့် သီးခြားတန်ဖိုးများစာရင်း
      1. `name` - Key သည် မော်ဒယ်က ၎င်း၏ဖော်မတ်တကျ တုံ့ပြန်ချက်တွင် အသုံးပြုမည့် ဂုဏ်သတ္တိ၏ အမည်ဖြစ်သည်။ ဥပမာ `product`.
      1. `type` - ဤဂုဏ်သတ္တိ၏ ဒေတာအမျိုးအစား၊ ဥပမာ `string`.
      1. `description` - သီးခြားဂုဏ်သတ္တိ၏ ဖော်ပြချက်။

ထို့အပြင် စိတ်ကြိုက်သတ်မှတ်နိုင်သော ဂုဏ်သတ္တိတစ်ခုလည်း ရှိသည် `required` - function call ပြီးမြောက်ရန် လိုအပ်သော ဂုဏ်သတ္တိ။

### အဆင့် ၃ - Function call ပြုလုပ်ခြင်း

Function တစ်ခုကို သတ်မှတ်ပြီးနောက် ၎င်းကို Responses API သို့ ပေးပို့သည့် ခေါ်ဆိုမှုထဲတွင် ထည့်သွင်းရန် လိုအပ်သည်။ ၎င်းကို ထည့်ပေါင်းခြင်းဖြင့် လုပ်ဆောင်သည် `tools` ကို တောင်းဆိုချက်ထဲသို့ ထည့်ပါ။ ဤကိစ္စတွင် `tools=functions`.

သတ်မှတ်ရန် ရွေးချယ်စရာလည်း ရှိသည် `tool_choice` အဖြစ် `auto`. ဆိုလိုသည်မှာ မိမိဘာသာ သတ်မှတ်ပေးမည့်အစား အသုံးပြုသူ၏ စာတိုအပေါ် မူတည်၍ မည်သည့် function ကို ခေါ်ယူရမည်ကို LLM က ဆုံးဖြတ်ခွင့်ပေးမည်ဖြစ်သည်။

အောက်တွင် ခေါ်ယူထားသည့် ကုဒ်ကို ကြည့်ပါ `client.responses.create`, မည်သို့သတ်မှတ်ထားသည်ကို သတိပြုပါ `tools=functions` နှင့် `tool_choice="auto"` ထို့ကြောင့် LLM သည် ကျွန်ုပ်တို့ ပေးထားသော function များကို မည်သည့်အချိန်တွင် ခေါ်ယူမည်ကို ရွေးချယ်နိုင်သည်-

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

ယခု ပြန်လာသော တုံ့ပြန်ချက်တွင် `function_call` item တစ်ခု ပါဝင်သည် `response.output` ဖြစ်ပြီး အောက်ပါပုံစံအတိုင်း ရှိသည်-

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

ဤနေရာတွင် function ကို မည်သို့ `search_courses` ခေါ်ယူခဲ့ပြီး မည်သည့် argument များဖြင့် ခေါ်ယူခဲ့သည်ကို `arguments` JSON တုံ့ပြန်ချက်ရှိ ဂုဏ်သတ္တိတွင် ဖော်ပြထားသည့်အတိုင်း တွေ့နိုင်သည်။

LLM သည် `input` Responses API ခေါ်ဆိုမှုရှိ ပါရာမီတာသို့ ပေးထားသော တန်ဖိုးမှ အချက်အလက်ကို ထုတ်ယူစဉ် function ၏ argument များနှင့် ကိုက်ညီသည့် ဒေတာကို ရှာဖွေတွေ့ရှိနိုင်ခဲ့သည်။ အောက်တွင် `messages` တန်ဖိုးကို ပြန်လည်ဖော်ပြထားသည်-

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

မြင်ရသည့်အတိုင်း၊ `student`, `Azure` နှင့် `beginner` ကို `messages` မှ ထုတ်ယူပြီး function ထဲသို့ ထည့်သွင်းချက်အဖြစ် သတ်မှတ်ထားသည်။ ဤနည်းဖြင့် function များကို အသုံးပြုခြင်းသည် prompt တစ်ခုမှ အချက်အလက်များကို ထုတ်ယူရုံသာမက LLM အတွက် ဖွဲ့စည်းပုံတကျ ဖြစ်စေရန်နှင့် ပြန်လည်အသုံးပြုနိုင်သည့် လုပ်ဆောင်နိုင်စွမ်းများ ရရှိရန်လည်း အလွန်ကောင်းမွန်သော နည်းလမ်းဖြစ်သည်။

ထို့နောက် ၎င်းကို ကျွန်ုပ်တို့၏အက်ပ်တွင် မည်သို့အသုံးပြုနိုင်သည်ကို ကြည့်ရန် လိုအပ်သည်။

## Function Call များကို အက်ပ်တစ်ခုအတွင်း ပေါင်းစည်းခြင်း

LLM မှ ဖော်မတ်တကျ တုံ့ပြန်ချက်ကို စမ်းသပ်ပြီးနောက် ယခုအခါ ၎င်းကို အက်ပ်တစ်ခုအတွင်း ပေါင်းစည်းနိုင်သည်။

### လုပ်ဆောင်မှုစီးဆင်းပုံကို စီမံခန့်ခွဲခြင်း

၎င်းကို ကျွန်ုပ်တို့၏အက်ပ်အတွင်း ပေါင်းစည်းရန် အောက်ပါအဆင့်များအတိုင်း လုပ်ဆောင်ကြပါစို့-

1. ပထမဦးစွာ OpenAI ဝန်ဆောင်မှုများထံ ခေါ်ဆိုမှုပြုလုပ်ပြီး တုံ့ပြန်ချက်မှ function call item များကို ထုတ်ယူကြပါစို့ `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. ယခု Microsoft Learn API ကို ခေါ်ယူပြီး သင်တန်းစာရင်းတစ်ခု ရယူမည့် function ကို သတ်မှတ်ပါမည်-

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

   ယခု ကျွန်ုပ်တို့သည် `functions` ကိန်းရှင်တွင် မိတ်ဆက်ထားသော function အမည်များနှင့် ကိုက်ညီသည့် Python function အမှန်ကို ဖန်တီးထားသည်ကို သတိပြုပါ။ လိုအပ်သည့်ဒေတာကို ရယူရန် ပြင်ပ API များကိုလည်း အမှန်တကယ် ခေါ်ဆိုနေသည်။ ဤကိစ္စတွင် သင်တန်းမော်ဂျူးများကို ရှာဖွေရန် Microsoft Learn API ကို အသုံးပြုထားသည်။

ကောင်းပြီ၊ ကျွန်ုပ်တို့သည် `functions` ကိန်းရှင်များနှင့် ကိုက်ညီသော Python function တစ်ခုကို ဖန်တီးပြီးပြီ။ ကျွန်ုပ်တို့၏ Python function ကို ခေါ်ယူစေရန် ဤနှစ်ခုကို ချိတ်ဆက်ပေးရမည်ဟု LLM ကို မည်သို့ပြောပြမည်နည်း။

1. Python function တစ်ခုကို ခေါ်ယူရန် လိုအပ်မလို သိရန် LLM တုံ့ပြန်ချက်ကို စစ်ဆေးပြီး ၎င်းတွင် `function_call` item ပါဝင်မပါဝင်ကို ကြည့်ကာ ညွှန်ပြထားသော function ကို ခေါ်ယူရမည်။ အောက်တွင် ဖော်ပြထားသည့် စစ်ဆေးမှုကို ဤသို့ ပြုလုပ်နိုင်သည်-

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

   ဤကုဒ်လိုင်းသုံးကြောင်းသည် function အမည်နှင့် argument များကို ထုတ်ယူပြီး ခေါ်ဆိုမှုကို ပြုလုပ်ပေးသည်-

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   အောက်တွင် ကျွန်ုပ်တို့၏ကုဒ်ကို လုပ်ဆောင်သည့်အခါ ရရှိသော ရလဒ်ကို ဖော်ပြထားသည်-

   **ရလဒ်**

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

1. ယခုအခါ ပြင်ဆင်ပြီးသော စာတိုကို `messages` LLM ထံ ပေးပို့ပါမည်။ ထိုသို့ဖြင့် API မှ JSON ဖော်မတ်တုံ့ပြန်ချက်အစား သဘာဝဘာသာစကားဖြင့် တုံ့ပြန်ချက်ကို ရရှိနိုင်မည်ဖြစ်သည်။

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

   **ရလဒ်**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## လုပ်ငန်းတာဝန်

Azure OpenAI Function Calling အကြောင်း ဆက်လက်လေ့လာရန် အောက်ပါတို့ကို တည်ဆောက်နိုင်သည်-

- လေ့လာသူများအနေဖြင့် သင်တန်းများကို ပိုမိုလွယ်ကူစွာ ရှာဖွေနိုင်ရန် အထောက်အကူဖြစ်စေမည့် function ၏ နောက်ထပ် parameter များ။
- လေ့လာသူ၏ မိခင်ဘာသာစကားကဲ့သို့သော အချက်အလက်များကို ပိုမိုရယူသည့် အခြား function call တစ်ခုကို ဖန်တီးပါ
- function call နှင့်/သို့မဟုတ် API call က သင့်လျော်သော သင်တန်းများကို မပြန်ပေးသည့်အခါ အမှားကိုင်တွယ်မှုကို ဖန်တီးပါ

အကြံပြုချက်- [Learn API ရည်ညွှန်းစာရွက်စာတမ်း](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) စာမျက်နှာကို လိုက်နာ၍ ဤဒေတာကို မည်သို့၊ မည်သည့်နေရာတွင် ရရှိနိုင်သည်ကို ကြည့်ပါ။

## အလွန်ကောင်းပါတယ်! ခရီးစဉ်ကို ဆက်လက်လျှောက်လှမ်းပါ

ဤသင်ခန်းစာကို ပြီးဆုံးပြီးနောက်၊ ကျွန်ုပ်တို့၏ [Generative AI သင်ယူမှုစုစည်းမှု](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) သို့ သွားရောက်လေ့လာပြီး Generative AI ဆိုင်ရာ အသိပညာကို ဆက်လက်မြှင့်တင်ပါ!

Lesson 12 သို့ သွားရောက်ပါ။ ထိုနေရာတွင် ကျွန်ုပ်တို့သည် [AI အက်ပလီကေးရှင်းများအတွက် UX ကို ဒီဇိုင်းဆွဲပုံ](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->