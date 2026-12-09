# အဆင့်မြင့် Prompt များ ဖန်တီးခြင်း

[![အဆင့်မြင့် Prompt များ ဖန်တီးခြင်း](../../../translated_images/my/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

ယခင်အခန်းမှ သင်ယူခဲ့သည့် အချက်အချို့ကို ပြန်လည်သုံးသပ်ကြည့်ရအောင်။

> Prompt _engineering_ ဆိုသည်မှာ ပိုမိုအသုံးဝင်သော ညွှန်ကြားချက်များ သို့မဟုတ် အကြောင်းအရာများကို ပံ့ပိုးပေးခြင်းဖြင့် **မော်ဒယ်ကို ပိုမိုသက်ဆိုင်သော တုံ့ပြန်မှုများ ပေးနိုင်ရန် လမ်းညွှန်ပေးသည့်** လုပ်ငန်းစဉ်ဖြစ်သည်။

Prompt များရေးသားရာတွင်လည်း အဆင့်နှစ်ဆင့်ရှိသည်။ သက်ဆိုင်ရာအကြောင်းအရာများကို ပံ့ပိုးပေးခြင်းဖြင့် prompt ကို တည်ဆောက်ခြင်းနှင့် prompt ကို တဖြည်းဖြည်း ပိုမိုကောင်းမွန်လာအောင် ပြုလုပ်ခြင်းဖြစ်သည့် _optimization_ တို့ဖြစ်သည်။

ယခုအချိန်တွင် prompt များကို မည်သို့ရေးသားရမည်ဆိုသည့် အခြေခံနားလည်မှုအချို့ ရရှိထားသော်လည်း ပိုမိုနက်ရှိုင်းစွာ လေ့လာရန် လိုအပ်သည်။ ဤအခန်းတွင် prompt အမျိုးမျိုးကို စမ်းသုံးကြည့်ရာမှ prompt တစ်ခုက အခြားတစ်ခုထက် ဘာကြောင့် ပိုကောင်းသည်ကို နားလည်ခြင်းအထိ ရောက်ရှိသွားမည်ဖြစ်သည်။ မည်သည့် LLM တွင်မဆို အသုံးချနိုင်သည့် အခြေခံနည်းစနစ်အချို့ကို လိုက်နာပြီး prompt များတည်ဆောက်နည်းကို သင်ယူရမည်ဖြစ်သည်။

## မိတ်ဆက်

ဤအခန်းတွင် အောက်ပါအကြောင်းအရာများကို လေ့လာသွားမည်ဖြစ်သည်။

- သင်၏ prompt များတွင် မတူညီသောနည်းစနစ်များကို အသုံးချခြင်းဖြင့် prompt engineering ဆိုင်ရာ အသိပညာကို တိုးချဲ့ပါ။
- ရလဒ်ကွဲပြားစေရန် သင်၏ prompt များကို ပြင်ဆင်သတ်မှတ်ပါ။

## သင်ယူမှုရည်မှန်းချက်များ

ဤသင်ခန်းစာပြီးဆုံးသည့်အခါ သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်ဖြစ်သည်။

- သင်၏ prompt များ၏ ရလဒ်ကို ပိုမိုကောင်းမွန်စေသည့် prompt engineering နည်းစနစ်များကို အသုံးချနိုင်မည်။
- ကွဲပြားသော သို့မဟုတ် အဆုံးအဖြတ်ရှိသော prompting ကို လုပ်ဆောင်နိုင်မည်။

## Prompt engineering

Prompt engineering ဆိုသည်မှာ လိုချင်သောရလဒ်ကို ထုတ်ပေးမည့် prompt များကို ဖန်တီးသည့် လုပ်ငန်းစဉ်ဖြစ်သည်။ Prompt engineering ဆိုသည်မှာ စာသား prompt တစ်ခုရေးသားခြင်းထက် ပိုမိုကျယ်ပြန့်သည်။ Prompt engineering သည် အင်ဂျင်နီယာပညာရပ်တစ်ခု မဟုတ်ဘဲ လိုချင်သောရလဒ်ကို ရရှိရန် အသုံးချနိုင်သည့် နည်းစနစ်အစုတစ်ခုနှင့် ပိုမိုတူညီသည်။

### Prompt ဥပမာတစ်ခု

ဤကဲ့သို့သော အခြေခံ prompt တစ်ခုကို ကြည့်ကြရအောင်။

> ပထဝီဝင်ဆိုင်ရာ မေးခွန်း ၁၀ ခု ဖန်တီးပါ။

ဤ prompt တွင် မတူညီသော prompt နည်းစနစ်အစုတစ်ခုကို အမှန်တကယ် အသုံးချထားသည်။

အချက်များကို ခွဲခြမ်းကြည့်ကြရအောင်။

- **အကြောင်းအရာ**, ၎င်းသည် "ပထဝီဝင်" အကြောင်းဖြစ်ရမည်ဟု သတ်မှတ်ထားသည်။
- **ရလဒ်ကို ကန့်သတ်ခြင်း**, မေးခွန်း ၁၀ ခုထက် မပိုစေလိုကြောင်း ဖော်ပြထားသည်။

### ရိုးရှင်းသော prompting ၏ ကန့်သတ်ချက်များ

လိုချင်သောရလဒ်ကို ရကောင်းရနိုင်သလို မရနိုင်လည်းဖြစ်သည်။ မေးခွန်းများကို ဖန်တီးပေးမည်ဖြစ်သော်လည်း ပထဝီဝင်သည် အလွန်ကျယ်ပြန့်သော အကြောင်းအရာဖြစ်သည့်အတွက် အောက်ပါအကြောင်းရင်းများကြောင့် လိုချင်သည့်အရာကို ရရှိမည်မဟုတ်ပါ။

- **ကျယ်ပြန့်သောအကြောင်းအရာ**, နိုင်ငံများ၊ မြို့တော်များ၊ မြစ်များ စသည်တို့အနက် မည်သည့်အကြောင်းကို မေးမည်ကို သင်မသိနိုင်ပါ။
- **ပုံစံ**, မေးခွန်းများကို သတ်မှတ်ထားသည့် ပုံစံတစ်ခုဖြင့် ရေးသားစေလိုပါက မည်သို့လုပ်မည်နည်း။

သင်မြင်သည့်အတိုင်း prompt များဖန်တီးရာတွင် ထည့်သွင်းစဉ်းစားရမည့်အချက်များစွာ ရှိသည်။

ယခုအထိ ရိုးရှင်းသော prompt ဥပမာတစ်ခုကို တွေ့ခဲ့ရသော်လည်း Generative AI သည် အခန်းကဏ္ဍနှင့် လုပ်ငန်းနယ်ပယ်အမျိုးမျိုးရှိ လူများကို ကူညီရန် များစွာလုပ်ဆောင်နိုင်သည်။ ယခု အခြေခံနည်းစနစ်အချို့ကို လေ့လာကြည့်ကြရအောင်။

### Prompting နည်းစနစ်များ

ပထမဦးစွာ prompting သည် LLM ၏ _ပေါ်ထွက်လာသော_ ဂုဏ်သတ္တိတစ်ခုဖြစ်ကြောင်း နားလည်ရန်လိုသည်။ ဆိုလိုသည်မှာ ဤအရာသည် မော်ဒယ်ထဲတွင် ထည့်သွင်းတည်ဆောက်ထားသော လုပ်ဆောင်ချက်တစ်ခုမဟုတ်ဘဲ မော်ဒယ်ကို အသုံးပြုရင်း ကျွန်ုပ်တို့ ရှာဖွေတွေ့ရှိသည့်အရာဖြစ်သည်။

LLM တစ်ခုကို prompting လုပ်ရန် အသုံးပြုနိုင်သည့် အခြေခံနည်းစနစ်အချို့ ရှိသည်။ ၎င်းတို့ကို လေ့လာကြည့်ကြရအောင်။

- **Zero-shot prompting**, ၎င်းသည် prompting ၏ အခြေခံအကျဆုံးပုံစံဖြစ်သည်။ ၎င်းတွင် LLM ၏ လေ့ကျင့်ရေးဒေတာကိုသာ အခြေခံပြီး တုံ့ပြန်မှုတစ်ခု တောင်းဆိုသည့် prompt တစ်ခုတည်း ပါဝင်သည်။
- **Few-shot prompting**, ဤ prompting အမျိုးအစားတွင် LLM က တုံ့ပြန်မှုဖန်တီးရာ၌ ကိုးကားအသုံးပြုနိုင်သည့် ဥပမာတစ်ခု သို့မဟုတ် တစ်ခုထက်ပိုသော ဥပမာများကို ပံ့ပိုးပေးခြင်းဖြင့် လမ်းညွှန်သည်။
- **Chain-of-thought**, ဤ prompting အမျိုးအစားသည် ပြဿနာတစ်ခုကို အဆင့်များအဖြစ် မည်သို့ခွဲခြမ်းရမည်ကို LLM အား ပြောပြသည်။
- **Generated knowledge**, prompt တစ်ခု၏ တုံ့ပြန်မှုကို ပိုမိုကောင်းမွန်စေရန် prompt အပြင် ထပ်မံဖန်တီးထားသော အချက်အလက်များ သို့မဟုတ် ဗဟုသုတများကို ပံ့ပိုးပေးနိုင်သည်။
- **Least to most**, chain-of-thought ကဲ့သို့ပင် ဤနည်းစနစ်သည် ပြဿနာတစ်ခုကို အဆင့်များစွာအဖြစ် ခွဲခြမ်းပြီး ထိုအဆင့်များကို အစဉ်လိုက် လုပ်ဆောင်စေခြင်းဖြစ်သည်။
- **Self-refine**, ဤနည်းစနစ်သည် LLM ၏ ရလဒ်ကို ဝေဖန်သုံးသပ်ပြီး ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ရန် ပြန်လည်တောင်းဆိုခြင်းဖြစ်သည်။
- **Maieutic prompting**။ ဤနည်းလမ်းတွင် LLM ၏အဖြေ မှန်ကန်ကြောင်း သေချာစေရန် အဖြေ၏ အပိုင်းအမျိုးမျိုးကို ရှင်းပြရန် တောင်းဆိုသည်။ ၎င်းသည် self-refine ပုံစံတစ်မျိုးဖြစ်သည်။

### Zero-shot prompting

ဤ prompting ပုံစံသည် အလွန်ရိုးရှင်းပြီး prompt တစ်ခုတည်းဖြင့် ဖွဲ့စည်းထားသည်။ သင် LLM များအကြောင်း စတင်လေ့လာသည့်အခါ အသုံးပြုသည့် နည်းစနစ်မှာ ဤနည်းစနစ်ဖြစ်နိုင်သည်။ ဥပမာတစ်ခုကို ကြည့်ပါ။

- Prompt: "အက္ခရာသင်္ချာဆိုတာ ဘာလဲ။"
- Answer: "အက္ခရာသင်္ချာသည် သင်္ချာသင်္ကေတများနှင့် ထိုသင်္ကေတများကို ကိုင်တွယ်အသုံးပြုသည့် စည်းမျဉ်းများကို လေ့လာသော သင်္ချာပညာရပ်ခွဲတစ်ခုဖြစ်သည်။"

### Few-shot prompting

ဤ prompting ပုံစံသည် တောင်းဆိုချက်နှင့်အတူ ဥပမာအနည်းငယ်ကို ပံ့ပိုးပေးခြင်းဖြင့် မော်ဒယ်ကို ကူညီပေးသည်။ ၎င်းတွင် လုပ်ငန်းတာဝန်အလိုက် အချက်အလက်များ ထပ်မံပါဝင်သည့် prompt တစ်ခုတည်း ပါဝင်သည်။ ဥပမာတစ်ခုကို ကြည့်ပါ။

- Prompt: "ရှိတ်စပီးယား၏ ဟန်ပန်ဖြင့် ကဗျာတစ်ပုဒ်ရေးပါ။ ဤတွင် ရှိတ်စပီးယား၏ sonnet ဥပမာအချို့ကို ဖော်ပြထားသည်။:
  Sonnet 18: 'မင်းကို နွေရာသီနေ့တစ်နေ့နှင့် နှိုင်းယှဉ်ရမလား။ မင်းဟာ ပိုမိုလှပပြီး ပိုမိုသာယာနူးညံ့တယ်...'
  Sonnet 116: 'စိတ်နှလုံးအမှန်တကယ် ဆုံစည်းသူတို့၏ ပေါင်းစည်းမှုကို အဟန့်အတား မဖြစ်စေပါနှင့်။ အချစ်ဆိုသည်မှာ အချစ်စစ်ဖြစ်ပါက အခြေအနေပြောင်းလဲသည့်အခါ ပြောင်းလဲသွားသောအရာ မဟုတ်...'
  Sonnet 132: 'မင်း၏မျက်လုံးများကို ငါချစ်သည်၊ ငါ့ကို သနားကြင်နာနေသကဲ့သို့၊ မင်း၏နှလုံးသားက ငါ့ကို မထီမဲ့မြင်ပြုခြင်းဖြင့် နှိပ်စက်နေသည်ကို သိလျက်နှင့်...'
  ယခု လ၏အလှအကြောင်း sonnet တစ်ပုဒ်ရေးပါ။"
- Answer: "ကောင်းကင်ပြင်ထက် လမင်းသည် နူးညံ့စွာ ထွန်းလင်းနေ၊ ငွေရောင်အလင်းဖြင့် နူးညံ့သိမ်မွေ့သော ကျက်သရေကို ဖြာကျစေ..."

ဥပမာများသည် လိုချင်သောရလဒ်၏ အကြောင်းအရာ၊ ပုံစံ သို့မဟုတ် ဟန်ပန်ကို LLM အား ပေးစွမ်းသည်။ ၎င်းတို့က မော်ဒယ်ကို သီးခြားလုပ်ငန်းတာဝန်ကို နားလည်စေပြီး ပိုမိုတိကျကာ သက်ဆိုင်သော တုံ့ပြန်မှုများကို ဖန်တီးနိုင်ရန် ကူညီပေးသည်။

### Chain-of-thought

Chain-of-thought သည် LLM ကို အဆင့်များစွာ ဖြတ်သန်းစေသည့် စိတ်ဝင်စားဖွယ်နည်းစနစ်တစ်ခုဖြစ်သည်။ တစ်စုံတစ်ခုကို မည်သို့လုပ်ရမည်ကို နားလည်စေရန် LLM ကို ညွှန်ကြားပေးခြင်းဖြစ်သည်။ Chain-of-thought ကို အသုံးပြု၍ဖြစ်စေ၊ မသုံးဘဲဖြစ်စေ အောက်ပါဥပမာကို စဉ်းစားကြည့်ပါ။

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM က ၅ ဟုဖြေဆိုသော်လည်း မှားယွင်းသည်။ မှန်ကန်သောအဖြေမှာ ပန်းသီး ၁ လုံးဖြစ်သည်။ တွက်ချက်မှုမှာ (၅ -3 -2 + 1 = 1) ဖြစ်သည်။

ထို့ကြောင့် LLM ကို မှန်ကန်စွာ လုပ်ဆောင်တတ်အောင် မည်သို့သင်ပေးနိုင်မည်နည်း။

Chain-of-thought ကို စမ်းကြည့်ကြရအောင်။ Chain-of-thought ကို အသုံးချရာတွင် အောက်ပါတို့ ပါဝင်သည်။

1. အလားတူ ဥပမာတစ်ခုကို LLM အား ပေးပါ။
1. တွက်ချက်ပုံနှင့် မှန်ကန်စွာ တွက်ချက်နည်းကို ပြပါ။
1. မူရင်း prompt ကို ပေးပါ။

ဤသို့လုပ်ဆောင်နိုင်သည်။

- Prompt: "Lisa တွင် ပန်းသီး ၇ လုံးရှိသည်။ ပန်းသီး ၁ လုံးကို ပစ်လိုက်ပြီး၊ ပန်းသီး ၄ လုံးကို Bart အား ပေးသည်။ Bart က တစ်လုံးပြန်ပေးသည်။
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice တွင် ပန်းသီး ၅ လုံးရှိသည်။ ပန်းသီး ၃ လုံးကို ပစ်လိုက်ပြီး၊ ၂ လုံးကို Bob အား ပေးသည်။ Bob က တစ်လုံးပြန်ပေးလျှင် Alice တွင် ပန်းသီးမည်မျှ ကျန်မည်နည်း။"
  Answer: 1

အခြားဥပမာတစ်ခု၊ တွက်ချက်မှုတစ်ခု၊ ထို့နောက် မူရင်း prompt တို့ဖြင့် ပိုမိုရှည်လျားသော prompt များကို ရေးသားခဲ့ပုံကို သတိပြုပါ။ ထိုသို့ဖြင့် အဖြေမှန်ဖြစ်သည့် ၁ ကို ရရှိခဲ့သည်။

သင်မြင်သည့်အတိုင်း chain-of-thought သည် အလွန်အစွမ်းထက်သော နည်းစနစ်တစ်ခုဖြစ်သည်။

### Generated knowledge

မကြာခဏဆိုသလို prompt တစ်ခုတည်ဆောက်ရာတွင် သင့်ကိုယ်ပိုင်ကုမ္ပဏီ၏ ဒေတာကို အသုံးပြုလိုနိုင်သည်။ Prompt ၏ အစိတ်အပိုင်းတစ်ခုကို ကုမ္ပဏီမှ အချက်အလက်များဖြင့် ဖွဲ့စည်းပြီး အခြားအစိတ်အပိုင်းကို သင်စိတ်ဝင်စားသည့် မူရင်း prompt ဖြင့် ဖွဲ့စည်းလိုသည်။

ဥပမာအားဖြင့်၊ အာမခံလုပ်ငန်းတွင် လုပ်ကိုင်နေပါက သင်၏ prompt သည် အောက်ပါအတိုင်း ဖြစ်နိုင်သည်။

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

အထက်တွင် template ကိုအသုံးပြုပြီး prompt ကို တည်ဆောက်ထားပုံကို တွေ့ရသည်။ Template တွင် `{{variable}}` ဖြင့် ဖော်ပြထားသော variable များစွာပါဝင်ပြီး ကုမ္ပဏီ API မှ ရရှိသော တကယ့်တန်ဖိုးများဖြင့် အစားထိုးမည်ဖြစ်သည်။

ကုမ္ပဏီမှ အကြောင်းအရာများဖြင့် variable များကို အစားထိုးပြီးနောက် prompt သည် မည်သို့ပုံစံရှိနိုင်သည်ကို ဥပမာတစ်ခုဖြင့် ကြည့်ပါ။

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- Car, cheap, 500 USD
- Car, expensive, 1100 USD
- Home, cheap, 600 USD
- Home, expensive, 1200 USD
- Life, cheap, 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000
Requirements: Car, Home, and Life insurance
```

ဤ prompt ကို LLM တစ်ခုတွင် အသုံးပြုပါက အောက်ပါကဲ့သို့ တုံ့ပြန်မှုတစ်ခုကို ထုတ်ပေးမည်ဖြစ်သည်။

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

သင်မြင်သည့်အတိုင်း မသင့်တော်သည့် အသက်အာမခံကိုလည်း အကြံပြုထားသည်။ ရလဒ်အရ LLM က ခွင့်ပြုနိုင်သည့်အရာကို ပိုမိုရှင်းလင်းစွာ နားလည်စေရန် prompt ကို ပြောင်းလဲပြီး ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ရန် လိုအပ်ကြောင်း သိနိုင်သည်။ အကြိမ်ကြိမ် _စမ်းသပ်ကြည့်ပြီးနောက်_ အောက်ပါ prompt ကို ရရှိခဲ့သည်။

```text
Insurance company: ACME Insurance
Insurance products (cost per month):
- type: Car, cheap, cost: 500 USD
- type: Car, expensive, cost: 1100 USD
- type: Home, cheap, cost: 600 USD
- type: Home, expensive, cost: 1200 USD
- type: Life, cheap, cost: 100 USD

Please suggest an insurance given the following budget and requirements:
Budget: $1000 restrict choice to types: Car, Home
```

_type_ နှင့် _cost_ တို့ကို ထည့်သွင်းခြင်းအပြင် _restrict_ ဟူသော သော့ချက်စာလုံးကို အသုံးပြုခြင်းကလည်း LLM ကို ကျွန်ုပ်တို့လိုချင်သည့်အရာအား နားလည်စေရန် ကူညီပေးပုံကို သတိပြုပါ။

ယခုအခါ အောက်ပါတုံ့ပြန်မှုကို ရရှိသည်။

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

ဤဥပမာ၏ ရည်ရွယ်ချက်မှာ _generated knowledge_ ကဲ့သို့သော အခြေခံနည်းစနစ်ကို အသုံးပြုနေသော်လည်း လိုချင်သောရလဒ်ကို ရရှိရန် ကိစ္စအများစုတွင် prompt ကို ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ရန် လိုအပ်ကြောင်း ပြသရန်ဖြစ်သည်။

### အနည်းဆုံးမှ အများဆုံးသို့

Least-to-most prompting ၏ အယူအဆမှာ ပိုမိုကြီးမားသော ပြဿနာတစ်ခုကို ပြဿနာခွဲများအဖြစ် ခွဲခြမ်းရန်ဖြစ်သည်။ ထိုသို့ဖြင့် ပိုမိုကြီးမားသော ပြဿနာကို "အနိုင်ယူ" နိုင်ရန် LLM ကို လမ်းညွှန်ပေးသည်။ ဥပမာအားဖြင့် ဒေတာသိပ္ပံတွင် ပြဿနာတစ်ခုကို အောက်ပါအတိုင်း အဆင့်များခွဲပေးရန် LLM ကို တောင်းဆိုနိုင်သည်။

> Prompt: ဒေတာသိပ္ပံကို အဆင့် ၅ ဆင့်ဖြင့် မည်သို့လုပ်ဆောင်ရမည်နည်း။

သင်၏ AI assistant က အောက်ပါအတိုင်း ဖြေဆိုသည်။

1. ဒေတာစုဆောင်းပါ
1. ဒေတာကို သန့်စင်ပါ
1. ဒေတာကို ခွဲခြမ်းစိတ်ဖြာပါ
1. ဒေတာကို ပုံဖော်ပါ
1. ဒေတာကို တင်ပြပါ

### Self-refine၊ ရလဒ်များကို ဝေဖန်သုံးသပ်ခြင်း

Generative AI များနှင့် LLM များ၏ ရလဒ်ကို ယုံကြည်၍မရပါ။ ၎င်းကို အတည်ပြုရန် လိုအပ်သည်။ အမှန်မှာ LLM သည် မှန်ကန်သည့်အရာကိုမဟုတ်ဘဲ နောက်ထပ်ပြောရန် ဖြစ်နိုင်ခြေအများဆုံးဖြစ်သောအရာကိုသာ တင်ပြနေခြင်းဖြစ်သည်။ ထို့ကြောင့် LLM ကိုယ်တိုင်အား ဝေဖန်သုံးသပ်ခိုင်းခြင်းသည် ကောင်းသောနည်းလမ်းဖြစ်ပြီး ၎င်းက self-refine နည်းစနစ်သို့ ဦးတည်စေသည်။

၎င်းကို လုပ်ဆောင်ပုံမှာ အောက်ပါအဆင့်များအတိုင်း လိုက်နာခြင်းဖြစ်သည်။

1. ပြဿနာတစ်ခုကို ဖြေရှင်းရန် LLM ကို တောင်းဆိုသည့် ကနဦး prompt
1. LLM က အဖြေပေးသည်
1. သင်က အဖြေကို ဝေဖန်သုံးသပ်ပြီး ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ရန် AI ကို တောင်းဆိုသည်
1. LLM က ဝေဖန်ချက်ကို ထည့်သွင်းစဉ်းစားပြီး စဉ်းစားရရှိလာသော ဖြေရှင်းနည်းများကို အကြံပြုကာ ထပ်မံဖြေဆိုသည်

ဤလုပ်ငန်းစဉ်ကို သင်လိုသလောက် အကြိမ်များစွာ ထပ်လုပ်နိုင်သည်။

ဤနည်းစနစ်ကို အသုံးပြုထားသည့် ဥပမာတစ်ခုကို ကြည့်ပါ။

> Prompt: "products နှင့် customers လမ်းကြောင်းများပါဝင်သည့် Python Web API တစ်ခု ဖန်တီးပါ"

AI အဖြေ:

```python
import flask
app = Flask(__name__)

@app.route('/products')
def products():
    return 'Products'

@app.route('/customers')
def customers():
    return 'Customers'
```

> Prompt: အထက်ပါကုဒ်အတွက် တိုးတက်အောင်ပြုလုပ်ရန် အချက် ၃ ချက် အကြံပြုပါ

AI အဖြေ:

```text
Sure, here are three suggestions to improve the code:

Import the correct module: The first line should import Flask instead of flask. The correct import statement should be from flask import Flask.

Add a main function: Add a if __name__ == '__main__': block to the end of the file to run the application when the file is executed.

Use f-strings: Use f-strings to format the return statements in the route functions. For example, return 'Products' can be changed to return f'This is the {request.path} page'.
```

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/products')
def products():
    return f'This is the {request.path} page'

@app.route('/customers')
def customers():
    return f'This is the {request.path} page'

if __name__ == '__main__':
    app.run()
```

သင်မြင်သည့်အတိုင်း ပထမအဖြေကို ဝေဖန်သုံးသပ်ခဲ့ခြင်းကြောင့် အထက်ပါ AI တုံ့ပြန်မှုသည် ပထမဆုံးအကြံပြုထားသော ကုဒ်ကို ပိုမိုကောင်းမွန်အောင် ပြုလုပ်ထားသည်။

### Maieutic prompting

Maieutic prompting သည် self-refine နှင့် ဆင်တူသော နည်းစနစ်ဖြစ်သော်လည်း LLM ကို ကိုယ်တိုင်ရှင်းပြခိုင်းခြင်းကို ပိုမိုအလေးထားသည်။ ရည်မှန်းချက်မှာ LLM ၏ ရလဒ်တွင် မညီညွတ်မှုများကို လျှော့ချပြီး မှန်ကန်သောအဖြေသို့ ရောက်ရှိကြောင်း သေချာစေရန်ဖြစ်သည်။ လိုက်နာရမည့် လုပ်ငန်းစဉ်မှာ-

1. မေးခွန်းတစ်ခုကို ဖြေဆိုရန် LLM ကို တောင်းဆိုပါ
1. အဖြေ၏ အပိုင်းတစ်ခုစီအတွက် ပိုမိုနက်နက်ရှိုင်းရှိုင်း ရှင်းပြရန် LLM ကို တောင်းဆိုပါ။
1. မညီညွတ်မှုများရှိပါက မညီညွတ်သော အပိုင်းများကို ပယ်ဖျက်ပါ။

အပိုင်းအားလုံးကို စိစစ်ပြီး အဖြေကို ကျေနပ်သည်အထိ အဆင့် ၂ နှင့် ၃ ကို ထပ်လုပ်ပါ။

ဤသည်မှာ prompt ဥပမာတစ်ခုဖြစ်သည်။

> prompt: ကပ်ရောဂါတစ်ခုကို လျှော့ချတားဆီးရန် အရေးပေါ်အစီအစဉ်တစ်ခုကို အဆင့် ၅ ဆင့်ဖြင့် မည်သို့ဖန်တီးနိုင်မည်နည်း။
> LLM အဖြေ:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

အဆင့် ၅ ဆင့်ကို ဖော်ထုတ်ထားသော်လည်း မှန်ကန်ကြောင်း ဆုံးဖြတ်နိုင်ပါသလား။ အဆင့်တစ်ခုစီကို ရှင်းပြရန် LLM ကို တောင်းဆိုကြည့်ကြရအောင်။

> prompt: ပထမအဆင့်ကို ပိုမိုအသေးစိတ်ရှင်းပြပါ။ ကပ်ရောဂါတစ်ခုနှင့်ပတ်သက်သော အန္တရာယ်များကို အသေးစိတ်ဖော်ပြပါ။

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

ဤအချိန်တွင် LLM ၏အဖြေ မှန်ကန်ကြောင်း သေချာစေရန် ပထမအန္တရာယ်ကို ပိုမိုအသေးစိတ်ရှင်းပြခိုင်းပြီး အထက်ပါအဖြေနှင့် ကိုက်ညီမည်ဟု မျှော်လင့်သည်။

> prompt: ကပ်ရောဂါတစ်ခုအတွင်း အကြီးမားဆုံးအန္တရာယ်မှာ ဘာဖြစ်ပြီး ဘာကြောင့်လဲ။

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> ကပ်ရောဂါတစ်ခုအတွင်း အကြီးမားဆုံးအန္တရာယ်နှစ်ခုက ဘာတွေလဲ။

```text
The two biggest risks are loss of life and loss of business.
```

ဤအချိန်တွင် LLM ၏အဖြေသည် အချင်းချင်း ကိုက်ညီနေပြီး "အသက်" နှင့် "စီးပွားရေးလုပ်ငန်း" ကို အန္တရာယ်အကြီးမားဆုံး နှစ်ခုအဖြစ် ဖော်ပြထားသည်။ ယခု နောက်တစ်ဆင့်သို့ ဆက်လက်သွားနိုင်ပြီး အတော်အတန် ယုံကြည်မှုရှိလာနိုင်သည်။ သို့သော် LLM ကို မစစ်ဆေးဘဲ မျက်စိမှိတ်ယုံကြည်သင့်ခြင်း မရှိဘဲ ရလဒ်ကို အမြဲအတည်ပြုသင့်သည်။

## ရလဒ်ကို ကွဲပြားအောင် ပြုလုပ်ခြင်း

LLM များသည် သဘာဝအားဖြင့် အဆုံးအဖြတ်မရှိသောစနစ်များဖြစ်သည်။ ဆိုလိုသည်မှာ prompt တစ်ခုတည်းကို လုပ်ဆောင်သည့်အခါတိုင်း မတူညီသောရလဒ်များကို ရရှိမည်ဖြစ်သည်။ ဥပမာအားဖြင့် အောက်ပါ prompt ကို စမ်းကြည့်ပါ။

> "Python Web API တစ်ခုအတွက် ကုဒ်ဖန်တီးပါ"

```python
# Import necessary modules
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result as JSON
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

တူညီသော prompt ကို ထပ်မံလုပ်ဆောင်ပါက အနည်းငယ်ကွဲပြားသော တုံ့ပြန်မှုတစ်ခုကို ဖန်တီးပေးသည်။

```python
#import necessary packages
import flask
from flask import request, jsonify

#create the Flask application
app = flask.Flask(__name__)
app.config["DEBUG"] = True

#create a list of books
books = [
    {'id': 0,
     'title': 'A Fire Upon the Deep',
     'author': 'Vernor Vinge',
     'first_sentence': 'The coldsleep itself was dreamless.',
     'year_published': '1992'},
    {'id': 1,
     'title': 'The Ones Who Walk Away From Omelas',
     'author': 'Ursula K. Le Guin',
     'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.',
     'published': '1973'},
    {'id': 2,
     'title': 'Dhalgren',
     'author': 'Samuel R. Delany',
     'first_sentence': 'to wound the autumnal city.',
     'published': '1975'}
]

#create an endpoint for the API
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Books API</h1>
<p>A prototype API for retrieving books.</p>'''

#create an endpoint to return all books
@app.route('/api/v1/resources/books/all', methods=['GET'])
def api_all():
    return jsonify(books)

#create an endpoint to return a single book
@app.route('/api/v1/resources/books', methods=['GET'])
def api_id():
    #check if an ID was provided as part of the URL
    #if ID is provided, assign it to a variable
    #if no ID is provided, display an error
    if 'id' in request.args:
        id = int(request.args['id'])
    else:
        return "Error: No id field provided. Please specify an id."

    #create an empty list for our results
    results = []

    #loop through the data and match results that fit the requested ID
    #IDs are unique, but other fields might return many results
    for book in books:
        if book['id'] == id:
            results.append(book)

    #use the jsonify function from Flask to convert our list of
    #Python dictionaries to the JSON format
    return jsonify(results)

app.run()
```

> ထို့ကြောင့် ကွဲပြားသောရလဒ်သည် ပြဿနာတစ်ခုလား။

သင်လုပ်ဆောင်လိုသည့်အရာပေါ် မူတည်သည်။ တိကျသောတုံ့ပြန်မှုတစ်ခု လိုချင်ပါက ပြဿနာဖြစ်သည်။ "ပထဝီဝင်နှင့်ပတ်သက်သော မေးခွန်း ၃ ခုကို မည်သည့်အကြောင်းအရာမဆို ဖန်တီးပါ" ကဲ့သို့ ကွဲပြားသောရလဒ်ကို လက်ခံနိုင်ပါက ပြဿနာမဟုတ်ပါ။

### ရလဒ်ကွဲပြားစေရန် temperature ကို အသုံးပြုခြင်း

ကောင်းပြီ၊ ရလဒ်ကို ပိုမိုခန့်မှန်းနိုင်စေရန်၊ တစ်နည်းအားဖြင့် ပိုမိုအဆုံးအဖြတ်ရှိစေရန် ကန့်သတ်လိုကြောင်း ဆုံးဖြတ်ခဲ့သည်။ ထိုသို့ မည်သို့လုပ်ဆောင်နိုင်မည်နည်း။

Temperature သည် ၀ မှ ၁ အတွင်းရှိ တန်ဖိုးဖြစ်ပြီး ၀ သည် အဆုံးအဖြတ်အရှိဆုံးဖြစ်ကာ ၁ သည် ကွဲပြားမှုအများဆုံးဖြစ်သည်။ မူလတန်ဖိုးမှာ ၀.၇ ဖြစ်သည်။ Temperature ကို ၀.၁ သတ်မှတ်ပြီး တူညီသော prompt ကို နှစ်ကြိမ်လုပ်ဆောင်ပါက ဘာဖြစ်မည်ကို ကြည့်ကြရအောင်။

> "Python Web API တစ်ခုအတွက် ကုဒ်ဖန်တီးပါ"

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create an instance of the Flask class
app = flask.Flask(__name__)

#create an endpoint for the API
@app.route('/api/v1/endpoint', methods=['GET'])
def api_endpoint():
    #get the request data
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#function to process the data
def process_data(data):
    #process the data
    result = {'result': 'success'}

    #return the result
    return result

#run the Flask app
if __name__ == '__main__':
    app.run()

```

Prompt ကို ထပ်မံလုပ်ဆောင်ပါက အောက်ပါရလဒ်ကို ရရှိသည်။

```python
#import necessary libraries
import flask
from flask import request, jsonify

#create a Flask app
app = flask.Flask(__name__)

#create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    #get the data from the request
    data = request.get_json()

    #process the data
    result = process_data(data)

    #return the result
    return jsonify(result)

#define the process_data function
def process_data(data):
    #do something with the data
    result = data + 1

    #return the result
    return result

#run the app
if __name__ == '__main__':
    app.run()

```

ဤရလဒ်နှစ်ခုကြားတွင် အလွန်သေးငယ်သော ကွာခြားချက်သာ ရှိသည်။ ယခု ဆန့်ကျင်ဘက်အနေဖြင့် temperature ကို ၀.၉ သတ်မှတ်ကြည့်ရအောင်။

```python
# Import necessary libraries
import flask
from flask import request, jsonify

# Create a Flask app
app = flask.Flask(__name__)

# Create a route for the API
@app.route('/api', methods=['GET'])
def api_call():
    # Get the data from the request
    data = request.args

    # Process the data
    result = process_data(data)

    # Return the result
    return jsonify(result)

# Function to process the data
def process_data(data):
    # Do something with the data
    result = data + 1

    # Return the result
    return result

# Run the app
if __name__ == '__main__':
    app.run()

```

ထို့နောက် temperature တန်ဖိုးကို ၀.၉ သတ်မှတ်ပြီး ဒုတိယအကြိမ် စမ်းသပ်ကြည့်ပါ။

```python
import flask
from flask import request, jsonify

# create the Flask app
app = flask.Flask(__name__)
app.config['DEBUG'] = True

# create some test data
books = [
    {'id': 0, 'title': 'A Fire Upon The Deep', 'author': 'Vernor Vinge', 'first_sentence': 'The coldsleep itself was dreamless.', 'year_published': '1992'},
    {'id': 1, 'title': 'The Ones Who Walk Away From Omelas', 'author': 'Ursula K. Le Guin', 'first_sentence': 'With a clamor of bells that set the swallows soaring, the Festival of Summer came to the city Omelas, bright-towered by the sea.', 'published': '1973'},
    {'id': 2, 'title': 'Dhalgren', 'author': 'Samuel R. Delany', 'first_sentence': 'to wound the autumnal city.', 'published': '1975'}
]

# create an endpoint
@app.route('/', methods=['GET'])
def home():
    return '''<h1>Welcome to our book API!</h1>'''

@app.route('/api/v1/resources/books

```

သင်မြင်သည့်အတိုင်း ရလဒ်များသည် အလွန်ကွဲပြားနေသည်။

> သတိပြုရန်၊ top-k၊ top-p၊ repetition penalty၊ length penalty နှင့် diversity penalty ကဲ့သို့ ရလဒ်ကို ကွဲပြားစေရန် ပြောင်းလဲနိုင်သည့် parameter များလည်း ရှိသေးသော်လည်း ၎င်းတို့သည် ဤသင်ရိုး၏ အကျုံးဝင်မှုအပြင်ဘက်တွင် ရှိသည်။

## ကောင်းမွန်သော လုပ်ထုံးလုပ်နည်းများ

သင်လိုချင်တာကို ရရှိဖို့ ကြိုးစားရာမှာ အသုံးချနိုင်တဲ့ နည်းလမ်းတွေ အများကြီးရှိပါတယ်။ Prompting ကို ပိုပိုပြီး အသုံးပြုလာတာနဲ့အမျှ ကိုယ်ပိုင်ဟန်ကို တွေ့ရှိလာပါလိမ့်မယ်။

ထို့အပြင်၊ ကျွန်ုပ်တို့ ဆွေးနွေးခဲ့တဲ့ နည်းလမ်းတွေအပြင် LLM ကို prompting လုပ်တဲ့အခါ ထည့်သွင်းစဉ်းစားသင့်တဲ့ ကောင်းမွန်တဲ့ လုပ်ထုံးလုပ်နည်းတချို့လည်း ရှိပါတယ်။

ထည့်သွင်းစဉ်းစားသင့်တဲ့ ကောင်းမွန်တဲ့ လုပ်ထုံးလုပ်နည်းတချို့ကတော့ -

- **အကြောင်းအရာကို သတ်မှတ်ပါ**။ အကြောင်းအရာက အရေးကြီးပါတယ်။ နယ်ပယ်၊ ခေါင်းစဉ် စတာတွေကို ပိုမိုတိကျစွာ သတ်မှတ်နိုင်လေ ပိုကောင်းလေပါပဲ။
- အထွက်ရလဒ်ကို ကန့်သတ်ပါ။ သတ်မှတ်ထားတဲ့ အရေအတွက် ဒါမှမဟုတ် အရှည်ကို လိုချင်ရင် အဲဒါကို သတ်မှတ်ပေးပါ။
- **ဘာကို လုပ်စေချင်သလဲ၊ ဘယ်လိုလုပ်စေချင်သလဲ နှစ်ခုစလုံးကို သတ်မှတ်ပါ**။ ဥပမာ "products နဲ့ customers routes တွေပါဝင်တဲ့ Python Web API တစ်ခုကို ဖန်တီးပြီး ဖိုင် ၃ ဖိုင်အဖြစ် ခွဲပါ" လို့ ပြောတဲ့အခါ လိုချင်တာနဲ့ လုပ်စေချင်တဲ့ပုံစံ နှစ်ခုစလုံးကို ဖော်ပြဖို့ မမေ့ပါနဲ့။
- **ပုံစံတူနမူနာများကို အသုံးပြုပါ**။ မကြာခဏဆိုသလို သင့်ကုမ္ပဏီရဲ့ ဒေတာတွေနဲ့ သင့် prompt တွေကို ပိုမိုပြည့်စုံစေချင်ပါလိမ့်မယ်။ ဒီလိုလုပ်ဖို့ ပုံစံတူနမူနာတွေကို အသုံးပြုပါ။ ပုံစံတူနမူနာတွေမှာ တကယ့်ဒေတာတွေနဲ့ အစားထိုးနိုင်တဲ့ variable တွေ ပါဝင်နိုင်ပါတယ်။
- **စာလုံးပေါင်းမှန်ကန်အောင် ရေးပါ**။ LLM တွေက မှန်ကန်တဲ့ တုံ့ပြန်ချက်ကို ပေးနိုင်ပေမဲ့ သင်က စာလုံးပေါင်းမှန်ကန်အောင် ရေးရင် ပိုကောင်းတဲ့ တုံ့ပြန်ချက်ကို ရရှိပါလိမ့်မယ်။

## လုပ်ငန်းတာဝန်

repository ရဲ့ root မှာ Flask လုပ်ငန်းတာဝန်နဲ့ ကိုးကားဖြေရှင်းချက်အတွက် လိုအပ်တဲ့ dependencies တွေကို install လုပ်ပါ။

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

repository ရဲ့ root ကနေ starter ကို run ပါ။

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Flask ကို အသုံးပြုပြီး ရိုးရှင်းတဲ့ API တစ်ခု တည်ဆောက်ပုံကို ပြသထားတဲ့ Python code ကတော့ -

```python
from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def hello():
    name = request.args.get('name', 'World')
    return f'Hello, {name}!'

if __name__ == '__main__':
    app.run()
```

GitHub Copilot ဒါမှမဟုတ် ChatGPT လို AI assistant တစ်ခုကို အသုံးပြုပြီး code ကို တိုးတက်ကောင်းမွန်စေဖို့ "self-refine" နည်းလမ်းကို အသုံးချပါ။

## ဖြေရှင်းချက်

သင့်တော်တဲ့ prompt တွေကို code ထဲထည့်ပြီး လုပ်ငန်းတာဝန်ကို ဖြေရှင်းကြည့်ပါ။

> [!TIP]
> တိုးတက်ကောင်းမွန်အောင် ပြုလုပ်ခိုင်းတဲ့ prompt တစ်ခုကို ရေးပါ။ တိုးတက်မှုအရေအတွက်ကို ကန့်သတ်ထားတာက ကောင်းပါတယ်။ ဗိသုကာပုံစံ၊ စွမ်းဆောင်ရည်၊ လုံခြုံရေး စတာတွေထဲက တစ်ခုခုကို ရည်ညွှန်းပြီး တိုးတက်ကောင်းမွန်အောင် ပြုလုပ်ခိုင်းနိုင်ပါတယ်။

[ဖြေရှင်းချက်](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

starter server ကို ရပ်ပြီးနောက် Python environment တစ်ခုတည်းကို အသုံးပြုပြီး ဖြေရှင်းချက်ကို run ပါ။

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## ဗဟုသုတ စစ်ဆေးခြင်း

chain-of-thought prompting ကို ဘာကြောင့် အသုံးပြုရမလဲ။ မှန်ကန်တဲ့ တုံ့ပြန်ချက် ၁ ခုနဲ့ မမှန်ကန်တဲ့ တုံ့ပြန်ချက် ၂ ခုကို ပြပါ။

1. ပြဿနာတစ်ခုကို ဘယ်လိုဖြေရှင်းရမယ်ဆိုတာ LLM ကို သင်ပေးရန်။
1. B၊ code ထဲမှာ အမှားတွေကို ရှာဖွေဖို့ LLM ကို သင်ပေးရန်။
1. C၊ မတူညီတဲ့ ဖြေရှင်းနည်းတွေကို စဉ်းစားထုတ်ပေးဖို့ LLM ကို ညွှန်ကြားရန်။

A: 1၊ အကြောင်းမှာ chain-of-thought ဆိုတာ LLM ကို အဆင့်ဆင့် လုပ်ဆောင်ချက်တွေ၊ အလားတူပြဿနာတွေနဲ့ အဲဒီပြဿနာတွေကို ဘယ်လိုဖြေရှင်းခဲ့တယ်ဆိုတာ ပေးခြင်းအားဖြင့် ပြဿနာတစ်ခုကို ဘယ်လိုဖြေရှင်းရမယ်ဆိုတာ ပြသပေးခြင်းဖြစ်လို့ပါ။

## 🚀 စိန်ခေါ်မှု

လုပ်ငန်းတာဝန်မှာ self-refine နည်းလမ်းကို သင်အသုံးပြုခဲ့ပါတယ်။ သင်တည်ဆောက်ခဲ့တဲ့ မည်သည့်ပရိုဂရမ်ကိုမဆို ရွေးပြီး အဲဒီပရိုဂရမ်မှာ ဘယ်လိုတိုးတက်မှုတွေ လုပ်ချင်သလဲ စဉ်းစားပါ။ ထို့နောက် အဆိုပြုထားတဲ့ ပြောင်းလဲမှုတွေကို အသုံးချဖို့ self-refine နည်းလမ်းကို အသုံးပြုပါ။ ရလဒ်က ပိုကောင်းတယ်လို့ ထင်ပါသလား၊ ဒါမှမဟုတ် ပိုဆိုးတယ်လို့ ထင်ပါသလား။

## ကောင်းမွန်စွာ လုပ်ဆောင်နိုင်ခဲ့ပါတယ်! ဆက်လက်လေ့လာပါ

ဒီသင်ခန်းစာကို ပြီးဆုံးပြီးနောက် Generative AI ဆိုင်ရာ အသိပညာကို ဆက်လက်မြှင့်တင်ဖို့ ကျွန်ုပ်တို့၏ [Generative AI Learning စုစည်းမှု](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ကို ကြည့်ရှုပါ။

Prompt Engineering ဆိုင်ရာ အသိပညာကို အသုံးချပြီး [စာသားထုတ်လုပ်သည့် အက်ပ်များ တည်ဆောက်ခြင်း](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst) ကို လုပ်ဆောင်မည့် Lesson 6 သို့ သွားပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->