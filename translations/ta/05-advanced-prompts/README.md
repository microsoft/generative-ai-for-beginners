# மேம்பட்ட கோரிக்கைகளை உருவாக்குதல்

[![Creating Advanced Prompts](../../../translated_images/ta/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

முன்பிருந்த அத்தியாயத்தில் கற்றுக்கொண்ட சில விஷயங்களை மீண்டும் பார்ப்போம்:

> கோரிக்கை _பொறியியல்_ என்பது **மாதிரியை தொடர்புடைய பதில்களை கொடுக்க வழிநடத்தும்** செயல்முறை ஆகும், பயனுள்ள போக்குகள் அல்லது சூழல் வழங்குவதன் மூலம்.

கோரிக்கைகளை எழுத இரண்டு படிகள் உள்ளன: பொருத்தமான சூழலை வழங்கி கோரிக்கையை உருவாக்குதல், மற்றும் _மேம்படுத்தல்_, கோரிக்கையை படிப்படியாகச் சிறப்பிப்பது.

இப்போது, நாம் கோரிக்கைகளை எப்படி எழுதுவது என்பதில் அடிப்படையிலான புரிதலை பெற்றுள்ளோம், ஆனால் இன்னும் ஆழமாகக் கற்றுக்கொள்ள வேண்டும். இந்த அத்தியாயத்தில், பல்வேறு கோரிக்கைகளை முயற்சி செய்வதிலிருந்து ஒன்றுக்குப் பிறகு இன்னொன்று ஏன் சிறந்தது என்று புரிந்து கொள்வீர்கள். அனைத்து LLM-களுக்கும் பயன்படுத்தக்கூடிய அடிப்படையான தொழில்நுட்பங்களைக் கொண்டு கோரிக்கைகளை எப்படி உருவாக்குவது என்பதை கற்றுக்கொள்வீர்கள்.

## அறிமுகம்

இந்த அத்தியாயத்தில், நாம் பின்வரும் தலைப்புகளை கையாளப்போகிறோம்:

- உங்கள் கோரிக்கை பொறியியல் அறிவை விரிவுபடுத்தி பல்வேறு தொழில்நுட்பங்களை உங்கள் கோரிக்கைகளுக்கு பயன்படுத்துங்கள்.
- உங்கள் கோரிக்கைகளை புறவெளியை மாறுபடுத்த கான்பிகர் செய்யுங்கள்.

## கற்றல் இலக்குகள்

இந்த பாடத்தை முடித்தபின், நீங்கள்:

- உங்கள் கோரிக்கைகளின் விளைவுகளை மேம்படுத்தும் கோரிக்கை பொறியியல் தொழில்நுட்பங்களை பயன்படுத்த முடியும்.
- மாறுபட்ட அல்லது தீர்மானமான கோரிக்கைகளை செய்ய முடியும்.

## கோரிக்கை பொறியியல்

கோரிக்கை பொறியியல் என்பது விரும்பிய விளைவுகளை உண்டாக்கும் கோரிக்கைகளை உருவாக்கும் செயல்முறை ஆகும். கோரிக்கை பொறியியல் என்பது ஒரு பொறியியல் துறை அல்ல, இது விரும்பிய விளைவுகளை பெற நீங்கள் பயன்படுத்தக்கூடிய சில தொழில்நுட்பங்களின் தொகுப்பு.

### கோரிக்கையின் ஒரு ఉదாரணம்

இத்தகைய ஒரு அடிப்படைக் கோரிக்கையை எடுத்துக்கொள்ளுங்கள்:

> புவியியல் குறித்த 10 கேள்விகளை உருவாக்கு.

இந்த கோரிக்கையில், நீங்கள் பல்வேறு கோரிக்கை தொழில்நுட்பங்களை பயன்படுத்தியுள்ளீர்கள்.

இதை நாங்கள் விளக்குகிறோம்.

- **சூழல்**: இது "புவியியல்" பற்றி இருக்க வேண்டும் என நீங்கள் குறிப்பிட்டுள்ளீர்கள்.
- **வெளியீட்டை வரையறுத்தல்**: நீங்கள் 10 கேள்விகளுக்கு மேல் வேண்டாம் என்று கூறியுள்ளீர்கள்.

### எளிய கோரிக்கைகளின் வரம்புகள்

நீங்கள் விரும்பிய விளைவுக்கு வர முடியாத நேரமும் இருக்கும். நீங்கள் கேள்விகள் உண்டு ஆக்கப்படுவீர்கள், ஆனால் புவியியல் ஒரு பெரிய தலைப்பாக இருக்கிறது, அந்த காரணங்கள் இதோ:

- **பெரிய தலைப்பு**: இது நாடுகள், தலைநகரங்கள், நதிகள் போன்றவற்றைப் பற்றியதா என்பது தெரியாது.
- **வடிவம்**: கேள்விகள் ஒரு குறிப்பிட்ட முறையில் வடிவமைக்கப்பட வேண்டும் என்றால் என்ன?

பார்க்கும்போது, கோரிக்கைகள் உருவாக்கும்போது பல விஷயங்களை கவனிக்க வேண்டியது உள்ளது.

இதுவரை எளிய கோரிக்கை உதாரணம் பார்த்தோம், ஆனால் உருவாக்கும் AI பல்கலைக்கழகங்கள் மற்றும் தொழில்நுட்பங்களில் உதவும் பல்வேறு தொழில்நுட்பங்களை கொண்டுள்ளது. அடுத்த சில அடிப்படை தொழில்நுட்பங்களை ஆராய்ந்துவோம்.

### கோரிக்கைக்கு தொழில்நுட்பங்கள்

முதலில், கோரிக்கை என்பது LLM-இன் ஒரு _தனிச்சிறப்பு_ ஆகும், மாதிரி அதை உள்ளடக்கிய இல்லை, ஆனால் நாம் பயன்படுத்தும் போது கண்டுபிடிப்பது.

நாம் LLM-ஐ கோரிக்கையிட பயன்படுத்தக் கூடிய சில அடிப்படை தொழில்நுட்பங்கள் உள்ளன. அவற்றை காண்போம்.

- **சுண்ணாம்பு கோரிக்கை (Zero-shot prompting)**: மிக அடிப்படை கோரிக்கை ஆகும். மாதிரியின் பயிற்சி தரவை ஒழுங்குபடுத்தி பதில் கேட்கும் ஒரே கோரிக்கை.
- **செய்யுள் கோரிக்கை (Few-shot prompting)**: மாதிரிக்கு 1 அல்லது அதற்கு மேற்பட்ட உதாரணங்களை கொடுத்து வழி நடத்தும் விதமாக கோரிக்கை.
- **சிந்தனை சங்கிலி கோரிக்கை (Chain-of-thought)**: ஒரு பிரச்சினையை படிகளாக பிரித்து மாதிரிக்கு அறிவுரைக்க கூடிய கோரிக்கை.
- **உருவாக்கிய அறிவு (Generated knowledge)**: கோரிக்கையின் பதிலை மேம்படுத்த, உருவாக்கப்பட்ட உண்மைத் தகவல்கள் அல்லது அறிவுகளை கூடுதல் வழங்கும் கோரிக்கை.
- **குறைந்தது முதல் அதிகம் வரை (Least to most)**: சிந்தனை சங்கிலி போல, பிரச்சினையை படிகளாக பிரித்து ஒவ்வொரு படிகளையும் படி படியாகச் செய்ய கேட்கும் தொழில்நுட்பம்.
- **சுய மேம்பாடு (Self-refine)**: இந்த முறையில், மாதிரியின் தயாரிப்பை விமர்சித்து அதனை மேம்படுத்த கேட்கின்றீர்கள்.
- **மயூட்டிக் கோரிக்கை (Maieutic prompting)**: இதனால் LLM பதிலின் சரியானதானதை உறுதி செய்ய கேள்விக்குப் பதில் விளக்கமளிக்கக் கேட்கிறது. இது சுய மேம்பாடு வகையாகும்.

### சுண்ணாம்பு கோரிக்கை

இந்த முறை மிகவும் எளிதானது, ஒரு ஒரே கோரிக்கையை கொண்டுள்ளது. LLM-களை கற்பது துவங்கியவர்களுக்குப் பயன்படுத்துவதற்குப் பெரிய உருவாக்கம். உதாரணம்:

- கோரிக்கை: "அல்ஜீப்ரா என்ன?"
- பதில்: "அல்ஜீப்ரா என்பது கணிதப் பிரிவு ஆகும், இதில் கணிதச் சின்னங்கள் மற்றும் அவற்றை எவ்வாறு கையாள்வது என விதிகளைக் கற்கிறது."

### செய்யுள் கோரிக்கை

இந்த முறை மாதிரிக்கு சில உதாரணங்களை கொடுத்து கோரிக்கை செய்கிறது. ஒரே கோரிக்கையில் கூடுதல் பணி-சீமையுடைய தரவுகளையும் வழங்குகிறது. உதாரணம்:

- கோரிக்கை: "ஷேக்ஸ் பியரின் பாணியில் கவிதையை எழுதுக. இங்கே சில ஷேக்ஸ்பியரியன் சோனெட்டுகளின் உதாரணங்கள்:
  சோனெட் 18: 'நான் ஒரு கோடை நாளுடன் உன்னை ஒப்பிடலாமா? நீ மிக அழகானதும் மற்றும் உஷ்ணமும்...'
  சோனெட் 116: 'உண்மையான மனங்களின் திருமணத்திற்கு நான் தடைகள் ஏற்படுத்த மாட்டேன். காதல் மாற்றங்களை அடையாது...'
  சோனெட் 132: 'உன் கண்களை நான் நேசிக்கிறேன், அவற்றோடு இரக்கமுள்ளேன், உன் இதயம் எனக்கு கொடுமை செய்கிறது,...'
  இப்போது, சந்திரனின் அழகைப் பற்றி ஒரு சோனெட் எழுதுக."
- பதில்: "வானில், சந்திரன் மென்மையான ஒளியுடன் பிரகாசிக்கிறது, வெள்ளிப்பரி ஒளியில் அவரது அன்பான சிருஷ்டியை பரப்புகிறது,..."

உதாரணங்கள் மாதிரிக்கு தேவையான பதிலின் சூழல், வடிவம் அல்லது பாணியை வழங்குகின்றன. இது மாதிரிக்கு உள்ள பணி புரிந்து, நியாயமாகவும் தொடர்புடைய பதில்களை உருவாக்க உதவும்.

### சிந்தனை சங்கிலி

சிந்தனை சங்கிலி ஒரு மிக சிக்கலான தொழில்நுட்பம், இது LLM-ஐ படிகளின் தொடர் வழியாக கொண்டு செல்கிறது. இரண்டு உதாரணங்கள்:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM 5 என்று பதிலளிக்கிறது, இது தவறு. சரியான பதில் 1 ஆப்பிள் (5 -3 -2 +1 =1).

LLM-ஐ எப்படி சரியாக்கலாம்?

சிந்தனை சங்கிலி முயற்சிக்கலாம். அது செய்யும் செயல்கள்:

1. மாதிரிக்கு அதே மாதிரியான ஒரு உதாரணம் கொடுங்கள்.
1. கணக்கை காண்பிக்கவும், அது எவ்வாறு சரியாக செய்யப்படுகிறது என்பதையும்.
1. அசல் கோரிக்கையை வழங்குங்கள்.

இதோ முறைகள்:

- கோரிக்கை: "லிசாருக்கு 7 ஆப்பிள்கள் உள்ளன, 1 ஆப்பிள் வீசுகிறது, 4 ஆப்பிள்கள் பார்டுக்கு கொடுக்கிறது, பார்ட் ஒன்று மீண்டும் அளிக்கிறார்:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  அலிஸ் 5 ஆப்பிள்களை வைத்திருக்கின்றார், 3 ஆப்பிள்கள் வீசுகிறார், 2 ஆப்பிள்கள் பாபுக்கு கொடுக்கிறார், பாப் ஒன்று மீண்டும் அளிக்கிறார், அலிஸுக்கு எத்தனை ஆப்பிள்கள் உள்ளன?"
  பதில்: 1

காண்க, நாங்கள் பல உதாரணம், ஒரு கணக்கு மற்றும் பின்னர் அசல் கோரிக்கையை பெரிதாக எழுதி சரியான பதிலான 1-ஐ வந்துசெய்கிறோம்.

சிந்தனை சங்கிலி மிகவும் சக்திவாய்ந்த தொழில்நுட்பம் என்பதைக் காணலாம்.

### உருவாக்கப்பட்ட அறிவு

கோரிக்கை உருவாக்கும்போது, உங்கள் நிறுவன தரவைப் பயன்படுத்த விரும்பலாம். கோரிக்கையின் ஒரு பகுதி நிறுவனம் சார்ந்ததாக இருக்க வேண்டும், மற்ற பகுதி நீங்கள் விரும்பும் கோரிக்கை.

உதாரணமாக, நீங்கள் காப்பீட்டு வணிகத்தில் இருந்தால் உங்கள் கோரிக்கை இதுபோல இருக்கலாம்:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

மேலே, கோரிக்கை ஒரு வார்ப்புருவைப் பயன்படுத்தி உருவாக்கப்படுவதை பார்க்கிறீர்கள். வார்ப்புருவில் `{{variable}}` போன்ற பல மாறிலிகள் உள்ளன, இவை நிறுவன API-இன் உண்மை மதிப்புகளால் மாற்றப்படுகின்றன.

மாறிலிகள் உங்கள் நிறுவனத்தின் உள்ளடக்கத்தால் மாற்றிய பிறகு கோரிக்கை எப்படி இருக்கும் என்பதற்கான உதாரணம்:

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

LLM-ஆல் இந்த கோரிக்கையைக் கொண்டு பதில் தரப்படும்:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

பாருங்கள், இது வாழ்க்கை காப்பீட்டை பரிந்துரைக்கிறது, செய்யக்கூடாதது. இது கோரிக்கையை வட்டமாக்க வேண்டியதைக் குறிக்கிறது, அதாவது என்ன அனுமதிக்கக்கூடும் என்பதை தெளிவாக குறிப்பிட வேண்டும். சில _முயற்சி மற்றும் பிழை_ முறைகளைத் தொடர்ந்து, புறப்பட்ட கோரிக்கை:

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

இங்கே _type_ மற்றும் _cost_ சேர்ப்பதும், _restrict_ என்ற முக்கிய வார்த்தையை பயன்படுத்துவதும் LLM-ஐ எங்களுடைய தேவை புரியச் செய்கிறது.

இப்போது இப்படி பதில் கிடைகிறது:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

இந்த உதாரணத்தின் நோக்கம், _உருவாக்கிய அறிவு_ போன்ற அடிப்படையான தொழில்நுட்பத்தைப் பயன்படுத்தினாலும், பெரும்பாலான நேரங்களில் தேவையான விளைவுகளை பெறக் கோரிக்கையை மேம்படுத்த வேண்டும் என்பதே.

### குறைந்தது முதல் அதிகம் (Least-to-most)

இந்த தொழில்நுட்பத்தின் கருத்து, பெரிய பிரச்சினையின் துணைப்பிரச்சினைகளாக பிரிப்பது. இதனால் LLM-ஐ பெரிய பிரச்சினையை எவ்வாறு கையாளவேண்டும் என்று வழிநாட்டு முடியும். தரவியல் துறைக்கான ஒரு நல்ல உதாரணம்:

> கோரிக்கை: தரவியல் துறையை 5 படிகளில் எப்படி செய்யலாம்?

உங்கள் AI உதவியாளர் பதில்:

1. தரவை சேகரி
1. தரவை சுத்தப்படுத்தி
1. தரவை பகுப்பாய்வு செய்
1. தரவை வரைபடம் செய்
1. தரவை மனமாற்றம் செய்

### சுய மேம்பாடு, முடிவுகளை விமர்சிக்க

உருவாக்கும் AI-களும் LLM-களும் உருவாக்கும் பதில்களை நம்ப முடியாது. நீங்கள் அதைப் பரிசோதிக்க வேண்டும். LLM அடுத்ததாகச் சொல்லக்கூடிய மிக சாத்தியமான விஷயத்தைக் கொண்டுவருகிறது, சரியானது அல்ல. எனவே LLM-ஐ சுய விமர்சனை செய்யச் சொல்லுவது நல்ல யோசனை.

இது பின்வரும் படிகளில் இயங்கும்:

1. முதற்கோரிக்கை - பிரச்சினையை தீர்க்க LLM-ஐ கேளுங்கள்
1. LLM பதில்
1. நீங்கள் பதிலை விமர்சிக்கவும் AI-வை மேம்படுத்தக் கேளுங்கள்
1. LLM மீண்டும் பதில் அளிக்கும், இந்த முறை விமர்சனத்தை கருத்தில் கொண்டு தீர்வுகளை முன்மொழியும்

இந்த செயல்முறையை நீங்கள் விரும்பிய முறையில் மீண்டும் செய்யக்கூடும்.

இதோ இதைப் பயன்படுத்தி ஒரு உதாரணம்:

> கோரிக்கை: "Python வலை API ஒன்றை products மற்றும் customers பாதைகளை கொண்டவாறு உருவாக்குக"

AI பதில்:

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

> கோரிக்கை: மேலே உள்ள குறியீட்டிற்கான 3 மேம்பாடுகளைக் கூறுக

AI பதில்:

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

மேலே உள்ள AI பதில் முதல் பதிலை விமர்சித்து மேம்படுத்துகிறது என்பதை நீங்கள் காண்கிறீர்கள்.

### மயூட்டிக் கோரிக்கை

மயூட்டிக் கோரிக்கை என்பது சுய மேம்பாட்டுக்கு ஒத்த நிலையில் உள்ளது, ஆனால் LLM-ஐ தெளிவாக விளக்கச் சொல்ல வேண்டும். இதன் நோக்கம் LLM பதிலில் உள்ள முரண்பாடுகளை குறைத்து சரியான பதிலை உறுதி செய்வது. இதில் செய்யும் படிகள்:

1. LLM-ஐ ஒரு கேள்விக்கு பதில் சொல்லச் சொல்
1. பதிலின் ஒவ்வொரு பகுதியையும் LLM-ஐ விரிவாக விளக்கச் சொல்லுங்கள்
1. முரண்பாடுகள் இருந்தால், முரண்பாடுகளான பாகங்களை தவிர்த்து விடுங்கள்

2 மற்றும் 3-ஐ பதிலுடன் முழுமையாக பூர்த்தி செய்து திருப்தி அடையும் வரை மீண்டும் செய்க.

இது ஒரு உதாரணக் கோரிக்கை:

> கோரிக்கை: ஒரு பெருந்தொற்று கால அவசர திட்டத்தை 5 படிகளில் உருவாக்குவது எப்படி?
> LLM-ஐ பதில்:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

5 படிகள் கண்டறியப்பட்டுள்ளன, ஆனால் இது சரியா என்பது நமக்கு உறுதி செய்ய வேண்டும். LLM-ஐ ஒவ்வொரு படியையும் விளக்கச் சொல்லுவோம்:

> கோரிக்கை: முதல் படியைப் பற்றி விரிவாக விளக்குக, பெருந்தொற்றுடன் என்ன அபாயங்கள் உள்ளன?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

இப்போது, LLM சரி என்று உறுதி செய்ய, முதலில் குறிப்பிட்ட அபாயத்தை விரிவாக விளக்கச் சொல்கின்றோம்:

> கோரிக்கை: பெருந்தொட்டில் மிகப்பெரிய அபாயம் எது மற்றும் ஏன்?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> பெருந்தொட்டில் இரு மிகப்பெரிய அபாயங்கள் எவை?

```text
The two biggest risks are loss of life and loss of business.
```

இந்த நிலையில், LLM தொடர்பு கூடியதாக உள்ளது மற்றும் "வாழ்க்கை" மற்றும் "வேலை" என்பவற்றை முக்கிய ரிஸ்க் என குறிப்பிடுகிறது. பின்வரும் படிக்கு சென்று நம்பிக்கை வாய்ந்திருக்கலாம். ஆனால் LLM-ஐ நம்புவதற்கு முன், பதிலை எப்போதும் சரிபார்க்க வேண்டும்.

## உங்கள் புறவெளியை மாறுபடுத்துங்கள்

LLM-கள் இயல்பாக தீர்மானிக்கப்படாதவையாகும், அதாவது ஒரே கோரிக்கை பல முறை இயக்கினால் வெவ்வேறு விளைவுகள் வரும். உருப்படியான கோரிக்கை முறையை முயற்சி செய்யுங்கள்:

> "Python வலை API க்கு கோட் எழுது"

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

அதே கோரிக்கையை மீண்டும் இயக்கினால் சிறிது வெவ்வேறு பதில் கிடைக்கும்:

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

> அப்படியானால் மாறுபட்ட வெளியீடு ஒரு சிக்கலா?

நீங்கள் என்ன செய்ய முயற்சிக்கிறீர்கள் என்பதில் சார்ந்தது. ஒரு குறிப்பிட்ட பதிலை வேண்டுமெனில் அது சிக்கலை. ஆனால் "புவியியலைப் பற்றிய любые 3 கேள்விகளை உருவாக்கு" போன்ற மாறுபட்ட பதில் வேண்டுமானால் சிக்கல் இல்லை.

### உங்கள் புறவெளியை மாறுபடுத்த டெம்பரேச்சரை பயன்படுத்தல்

சரி, நாம் வெளியீட்டை மிகச் சாத்தியமானதாக (தீர்மானமாக) வரம்புபடுத்த முடிவு செய்தோம். எப்படி செய்வது?

டெம்பரேச்சர் என்பது 0 முதல் 1 வரை மதிப்பாடாகும், 0 என்பது மிக தீர்மானமானது, 1 மிகவும் மாறுபட்டது. இயல்புநிலை மதிப்பு 0.7. இதோ 0.1 டெம்பரேச்சர் கொண்டு இரண்டு முறை ஓட்டுகையில் என்ன நடக்கும் என்று பார்ப்போம்:

> "Python வலை API க்கு கோட் எழுது"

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

மீண்டும் ஓட்டுகையில் இந்த விளைவுகளை தருகிறது:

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

இந்த இரு வெளியீடுகளின் இடையே மிக சிறிய வேறுபாடு உள்ளது. இப்போது எதிர்வினையாக 0.9 டெம்பரேச்சர் வைத்து முயற்சி செய்துவோம்:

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

0.9 டெம்பரேச்சர் மதிப்புடன் இரண்டாவது முயற்சி:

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

போலி, இந்த வரிசையில் விளைவுகள் மிக வேறுபட்டவை.

> கவனிக்கவும், மேல்நிலை, டாப்-கே, டாப்-பி, மீளும் தண்டனை, நீள தண்டனை மற்றும் வேறுபாடு தண்டனை போன்ற இன்னும் பல அளவுருக்கள் உள்ளன, அவை இந்த பாடத்திட்டத்தின் வெளிப்பட்ட பகுதியாகும்.

## சிறந்த நடைமுறைகள்

நீங்கள் விரும்பியதை பெற முயற்சிக்க பயன்படுத்தக்கூடிய பல நடைமுறைகள் உள்ளன. நீங்கள் அதிகமாக ப்ராம்ப்டிங் பயன்படுத்தும் போது உங்கள் சொந்த சுயமாக இருக்கும்.

நாம் வந்துள்ள தொழில்நுட்பங்களைத் தவிர, LLM-ஐ ப்ராம்ப்ட் செய்யும்போது பரிசீலிக்க சில சிறந்த நடைமுறைகள் உள்ளன.

இங்கே சில சிறந்த நடைமுறைகள் உள்ளன:

- **சந்திரிகையை குறிப்பிடவும்**. சந்திரிகை முக்கியம், நீங்கள் டொமைன், பொருள் போன்றவற்றைப் போன்றவற்றை எவ்வளவு குறிப்பிடலாம் என்றால் அது மேம்பட்டது.
- வெளியீட்டை கட்டுப்படுத்து. நீங்கள் குறிப்பிட்ட எண்ணிக்கையிலான இடடாகுகள் அல்லது குறிப்பிட்ட நீளம் வேண்டும் என்றால், அதை குறிப்பிடுங்கள்.
- **என்ன மற்றும் எப்படி இரண்டையும் குறிப்பிடுங்கள்**. நீங்கள் என்ன வேண்டுமென்று மற்றும் எப்படி வேண்டும் என இரண்டையும் குறிப்பிட நினைவில் வையுங்கள், உதாரணமாக "பாதைகள் products மற்றும் customers உடன் ஒரு Python வலை API உருவாக்கவும், அதை 3 கோப்புகளாக பிரிக்கவும்".
- **உட்போடுகள் பயன்படுத்தவும்**. அடிக்கடி, உங்கள் ப்ராம்ப்டுகளை உங்கள் நிறுவனத்தின் தரவுடன் வளப்படுத்த விரும்புவீர்கள். இதற்கு உட்போடுகளை பயன்படுத்தவும். உட்போடுகள் மாற்றிலானவற்றைக் கொண்டிருக்கலாம், அவற்றை உண்மையான தரவுடன் மாற்றலாம்.
- **தரமான எழுத்துப்பிழையில்லாமல் எழுதவும்**. LLM கள் உங்களுக்கு சரியான பதிலை வழங்கலாம், ஆனால் நீங்கள் சரியாக எழுதினால், நீங்கள் சிறந்த பதிலை பெறுவீர்கள்.

## பணியினை

ரெப்பொசிட்டரி ரூட் இலிருந்து, Flask பணிக்கான சார்புகள் மற்றும் குறியிடப்பட்ட தீர்வுகளைக் நிறுவவும்.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

ரெப்பொசிட்டரி ரூட் இலிருந்து ஸ்டார்டரை இயக்கவும்.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Flask பயன்படுத்தி எளிமையான API-வை எப்படி உருவாக்குவது என்பது பைத்தானில் கீழ்காணும் குறியீடு:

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

GitHub Copilot அல்லது ChatGPT போன்ற AI உதவியாளரை பயன்படுத்தி "தன்னைத்தானே மேம்படுத்தல்" தொழில்நுட்பத்தை குறியீட்டில் பயன்படுத்தவும்.

## தீர்வு

குறியீட்டிற்கு பொருத்தமான ப்ராம்ப்டுகளைச் சேர்த்து பணியை தீர்க்க முயற்சிக்கவும்.

> [!TIP]
> மேம்படுத்துமாறு கேட்க ஒரு ப்ராம்ப்டை உருவாக்குங்கள், எத்தனை மேம்பாடுகளாக எண்ணிக்கை வரையறு நல்லது. குறிப்பாக கட்டமைப்பு, செயல்திறன், பாதுகாப்பு போன்ற விவரங்களில் மேம்படுத்துமாறு கேட்கலாம்.

[தீர்வு](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

ஸ்டார்டர் சர்வரை நிறுத்திய பின், அதே Python சுற்றுச்சூழலில் தீர்வை இயக்கவும்.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## அறிவு சோதனை

நான் சிந்தனைத் தொடர் ப்ராம்ப்டிங் (chain-of-thought prompting) ஐ ஏன் பயன்படுத்த வேண்டும்? 1 சரியான பதிலும் 2 தவறான பதில்களையும் காட்டவும்.

1. LLM ஒரு பிரச்சினையை எப்படி தீர்க்க வேண்டும் என்பதை கற்பிக்க.
1. B, LLM-ஐ குறியீட்டில் பிழைகள் காண கற்றுக்க.
1. C, LLM-ஐ வேறு வேறு தீர்வுகளை உருவாக்க கற்றுக்க.

A: 1, ஏனெனில் சிந்தனைத் தொடர் என்பது LLM-ஐ பிரச்சினையை தீர்க்க ஒரு படிகளின் தொடரும், மற்றும் அதே போன்ற பிரச்சினைகள் எப்படி தீர்க்கப்பெற்றன என்பதையும் காட்டுவது.

## 🚀 சவால்

நீங்கள் பணியில் தன்னைத்தானே மேம்படுத்தல் தொழில்நுட்பத்தைப் பயன்படுத்தினீர்கள். நீங்கள் கட்டிய எந்த ஒரு திட்டத்தையும் எடுத்துக்கொண்டு, அதில் எந்த மேம்பாடுகளைச் செயல்படுத்த விரும்புவீர்களோ சிந்தியுங்கள். இப்போது தன்னைத்தானே மேம்படுத்தல் தொழில்நுட்பத்தைப் பயன்படுத்தி முன்மொழிந்த மாற்றங்களைச் செயல்படுத்துங்கள். முடிவை எப்படி நினைத்தீர்கள், மேம்பட்டது அல்லது மோசமானது?

## சிறந்த வேலை! உங்கள் கற்றலை தொடரவும்

இந்த பாடத்தை முடித்த பின்னர், எங்கள் [உருவாக்கும் AI கற்றல் தொகுப்பு](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ஐ பார்க்கவும் உங்கள் உருவாக்கும் AI அறிவை மேலும் உயர்த்துங்கள்!

பாடம் 6-இற்கு செல்லுங்கள், அங்கே நாங்கள் ப்ராம்ப்ட் இன்ஜினீயரிங் பற்றிய அறிவைப் பயன்படுத்தி [உரை உருவாக்கும் செயலிகள் கட்டுவோம்](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->