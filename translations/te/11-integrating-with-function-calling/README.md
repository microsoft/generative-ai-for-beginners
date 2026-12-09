# ఫంక్షన్ కాలింగ్‌తో అనుసంధానం

[![ఫంక్షన్ కాలింగ్‌తో అనుసంధానం](../../../translated_images/te/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

మునుపటి పాఠాల్లో మీరు ఇప్పటివరకు చాలా విషయాలు నేర్చుకున్నారు. అయినప్పటికీ, మనం ఇంకా మెరుగుపరచవచ్చు. ప్రతిస్పందనను తర్వాతి దశల్లో సులభంగా ఉపయోగించుకునేలా, మరింత స్థిరమైన ప్రతిస్పందన ఆకృతిని ఎలా పొందాలో వంటి అంశాలను మెరుగుపరచవచ్చు. అలాగే, మన అప్లికేషన్‌ను మరింత సమృద్ధి చేయడానికి ఇతర మూలాల నుంచి డేటాను జోడించాలనుకోవచ్చు.

పైన పేర్కొన్న సమస్యలనే ఈ అధ్యాయం పరిష్కరించడానికి ప్రయత్నిస్తుంది.

## పరిచయం

ఈ పాఠంలో ఇవి ఉంటాయి:

- ఫంక్షన్ కాలింగ్ అంటే ఏమిటో, దాని వినియోగ సందర్భాలేమిటో వివరించండి.
- Azure OpenAI ఉపయోగించి ఫంక్షన్ కాల్‌ను సృష్టించండి.
- ఫంక్షన్ కాల్‌ను అప్లికేషన్‌లో ఎలా అనుసంధానించాలో తెలుసుకోండి.

## నేర్చుకునే లక్ష్యాలు

ఈ పాఠం ముగిసేసరికి, మీరు చేయగలిగేవి:

- ఫంక్షన్ కాలింగ్‌ను ఉపయోగించడం వెనుక ఉద్దేశాన్ని వివరించండి.
- Azure OpenAI Service ఉపయోగించి ఫంక్షన్ కాల్‌ను సెటప్ చేయండి.
- మీ అప్లికేషన్ వినియోగ సందర్భానికి సమర్థవంతమైన ఫంక్షన్ కాల్‌లను రూపొందించండి.

## సందర్భం: ఫంక్షన్‌లతో మన చాట్‌బాట్‌ను మెరుగుపరచడం

ఈ పాఠం కోసం, వినియోగదారులు సాంకేతిక కోర్సులను కనుగొనడానికి చాట్‌బాట్‌ను ఉపయోగించుకునేలా మన విద్యా స్టార్టప్ కోసం ఒక ఫీచర్‌ను రూపొందించాలనుకుంటున్నాం. వారి నైపుణ్య స్థాయి, ప్రస్తుత పాత్ర, ఆసక్తి ఉన్న సాంకేతికతకు సరిపోయే కోర్సులను సిఫార్సు చేస్తాం.

ఈ సందర్భాన్ని పూర్తి చేయడానికి, మనం వీటి కలయికను ఉపయోగిస్తాం:

- `Azure OpenAI` వినియోగదారునికి చాట్ అనుభవాన్ని సృష్టించడానికి.
- `Microsoft Learn Catalog API` వినియోగదారు అభ్యర్థన ఆధారంగా కోర్సులను కనుగొనడంలో వినియోగదారులకు సహాయపడటానికి.
- `Function Calling` వినియోగదారు ప్రశ్నను తీసుకుని, API అభ్యర్థన చేయడానికి దాన్ని ఫంక్షన్‌కు పంపడానికి.

ప్రారంభించడానికి, అసలు ఫంక్షన్ కాలింగ్‌ను ఎందుకు ఉపయోగించాలనుకుంటామో చూద్దాం:

## ఫంక్షన్ కాలింగ్ ఎందుకు

ఫంక్షన్ కాలింగ్‌కు ముందు, LLM నుంచి వచ్చే ప్రతిస్పందనలు నిర్మాణరహితంగా, అస్థిరంగా ఉండేవి. ప్రతి రకమైన ప్రతిస్పందనను నిర్వహించగలమని నిర్ధారించుకోవడానికి డెవలపర్‌లు సంక్లిష్టమైన ధ్రువీకరణ కోడ్ రాయాల్సి వచ్చేది. “స్టాక్‌హోమ్‌లో ప్రస్తుత వాతావరణం ఎలా ఉంది?” వంటి ప్రశ్నలకు వినియోగదారులు సమాధానాలు పొందలేకపోయేవారు. ఎందుకంటే మోడల్‌లు వాటికి శిక్షణ ఇచ్చిన సమయం వరకే ఉన్న డేటాకు పరిమితమయ్యాయి.

కింది పరిమితులను అధిగమించడానికి Azure OpenAI Service‌లో ఫంక్షన్ కాలింగ్ అనే ఫీచర్ ఉంది:

- **స్థిరమైన ప్రతిస్పందన ఆకృతి**. ప్రతిస్పందన ఆకృతిని మెరుగ్గా నియంత్రించగలిగితే, ఆ ప్రతిస్పందనను తదుపరి దశల్లోని ఇతర సిస్టమ్‌లతో మరింత సులభంగా అనుసంధానించగలం.
- **బాహ్య డేటా**. చాట్ సందర్భంలో అప్లికేషన్‌కు చెందిన ఇతర డేటా మూలాలను ఉపయోగించగల సామర్థ్యం.

## ఒక సందర్భం ద్వారా సమస్యను వివరించడం

> మీరు ఉపయోగించాలని మేము సిఫార్సు చేస్తున్నాం [చేర్చిన నోట్‌బుక్](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) కింద ఇచ్చిన సందర్భాన్ని అమలు చేయాలనుకుంటే. ఫంక్షన్‌లు సమస్యను పరిష్కరించడంలో ఎలా సహాయపడతాయో చూపించే సమస్యను వివరించడానికి, మీరు చదువుతూ కూడా వెళ్లవచ్చు.

ప్రతిస్పందన ఆకృతికి సంబంధించిన సమస్యను వివరించే ఉదాహరణను చూద్దాం:

విద్యార్థులకు సరైన కోర్సును సూచించగలిగేలా, వారి డేటాతో ఒక డేటాబేస్‌ను సృష్టించాలనుకుంటున్నామని అనుకుందాం. కింద, డేటాలో చాలా సారూప్యమైన రెండు విద్యార్థుల వివరణలు ఉన్నాయి.

1. మన Azure OpenAI వనరుకు కనెక్షన్‌ను సృష్టించండి:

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

   Azure OpenAIకి మన కనెక్షన్‌ను కాన్ఫిగర్ చేయడానికి కింద కొంత Python కోడ్ ఉంది. మనం v1 endpoint‌ను ఉపయోగిస్తున్నందున, కేవలం `api_key` మరియు `base_url` (లేదు `api_version` అవసరం).

1. వేరియబుల్‌లను ఉపయోగించి రెండు విద్యార్థుల వివరణలను సృష్టించడం `student_1_description` మరియు `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   పై విద్యార్థుల వివరణలను డేటాను విశ్లేషించడానికి LLMకు పంపాలనుకుంటున్నాం. ఈ డేటాను తర్వాత మన అప్లికేషన్‌లో ఉపయోగించి, APIకి పంపవచ్చు లేదా డేటాబేస్‌లో నిల్వ చేయవచ్చు.

1. మనకు ఆసక్తి ఉన్న సమాచారాన్ని ఏది వెలికితీయాలో LLMకు సూచించే రెండు ఒకేలా ఉన్న ప్రాంప్ట్‌లను సృష్టిద్దాం:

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

   పై ప్రాంప్ట్‌లు సమాచారాన్ని వెలికితీసి, ప్రతిస్పందనను JSON ఆకృతిలో తిరిగి ఇవ్వమని LLMకు సూచిస్తాయి.

1. ప్రాంప్ట్‌లు, Azure OpenAIకి కనెక్షన్‌ను సెటప్ చేసిన తర్వాత, ఇప్పుడు వీటిని ఉపయోగించి LLMకు పంపుతాం `client.responses.create`. ప్రాంప్ట్‌ను ఇందులో నిల్వ చేస్తాం `input` వేరియబుల్‌కు పాత్రను కేటాయిస్తాం `user`. చాట్‌బాట్‌లో వినియోగదారు సందేశం రాసినట్లుగా అనుకరించడానికి ఇది ఉపయోగపడుతుంది.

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

ఇప్పుడు రెండు అభ్యర్థనలనూ LLMకు పంపి, ఈ విధంగా కనుగొని మనకు వచ్చిన ప్రతిస్పందనను పరిశీలించవచ్చు `openai_response1.output_text`.

1. చివరగా, కాల్ చేయడం ద్వారా ప్రతిస్పందనను JSON ఆకృతికి మార్చవచ్చు `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   ప్రతిస్పందన 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   ప్రతిస్పందన 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   ప్రాంప్ట్‌లు ఒకేలా ఉన్నప్పటికీ, వివరణలు సారూప్యంగా ఉన్నప్పటికీ, ఈ ప్రాపర్టీకి చెందిన విలువలు `Grades` వేర్వేరు ఆకృతుల్లో ఉన్నాయని గమనించవచ్చు. కొన్నిసార్లు మనకు ఈ ఆకృతి రావచ్చు `3.7` లేదా `3.7 GPA` ఉదాహరణకు.

   రచిత ప్రాంప్ట్ రూపంలోని నిర్మాణరహిత డేటాను LLM తీసుకుని, నిర్మాణరహిత డేటానే తిరిగి ఇవ్వడం వల్ల ఈ ఫలితం వచ్చింది. ఈ డేటాను నిల్వ చేసేటప్పుడు లేదా ఉపయోగించేటప్పుడు ఏమి ఆశించాలో మనకు తెలిసేలా, నిర్మాణబద్ధమైన ఆకృతి అవసరం.

అయితే ఆకృతి సమస్యను ఎలా పరిష్కరించాలి? ఫంక్షన్ కాలింగ్‌ను ఉపయోగించడం ద్వారా, మనకు నిర్మాణబద్ధమైన డేటా తిరిగి వస్తుందని నిర్ధారించుకోవచ్చు. ఫంక్షన్ కాలింగ్‌ను ఉపయోగించినప్పుడు, LLM నిజంగా ఏ ఫంక్షన్‌నూ కాల్ చేయదు లేదా అమలు చేయదు. దానికి బదులుగా, దాని ప్రతిస్పందనల కోసం LLM అనుసరించే నిర్మాణాన్ని మనం సృష్టిస్తాం. ఆ తర్వాత, మన అప్లికేషన్‌లలో ఏ ఫంక్షన్‌ను అమలు చేయాలో తెలుసుకోవడానికి ఆ నిర్మాణబద్ధమైన ప్రతిస్పందనలను ఉపయోగిస్తాం.

![ఫంక్షన్ ప్రవాహం](../../../translated_images/te/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

ఆ ఫంక్షన్ నుంచి తిరిగి వచ్చిన దాన్ని తీసుకుని, మళ్లీ LLMకు పంపవచ్చు. అప్పుడు వినియోగదారు ప్రశ్నకు సమాధానంగా LLM సహజ భాషలో ప్రతిస్పందిస్తుంది.

## ఫంక్షన్ కాల్‌ల వినియోగ సందర్భాలు

ఫంక్షన్ కాల్‌లు మీ యాప్‌ను మెరుగుపరచగల అనేక రకాల వినియోగ సందర్భాలు ఉన్నాయి:

- **బాహ్య సాధనాలను కాల్ చేయడం**. వినియోగదారుల ప్రశ్నలకు సమాధానాలు ఇవ్వడంలో చాట్‌బాట్‌లు చాలా ఉపయోగకరంగా ఉంటాయి. ఫంక్షన్ కాలింగ్‌ను ఉపయోగించడం ద్వారా, నిర్దిష్ట పనులు పూర్తి చేయడానికి చాట్‌బాట్‌లు వినియోగదారుల సందేశాలను ఉపయోగించగలవు. ఉదాహరణకు, “ఈ సబ్జెక్టులో నాకు మరింత సహాయం కావాలని నా బోధకుడికి ఇమెయిల్ పంపండి” అని విద్యార్థి చాట్‌బాట్‌ను అడగవచ్చు. దీని కోసం ఒక ఫంక్షన్ కాల్ చేయవచ్చు `send_email(to: string, body: string)`

- **API లేదా డేటాబేస్ ప్రశ్నలను సృష్టించడం**. సహజ భాషలోని సమాచారాన్ని ఫార్మాట్ చేసిన ప్రశ్నగా లేదా API అభ్యర్థనగా మార్చి, వినియోగదారులు సమాచారాన్ని కనుగొనవచ్చు. ఉదాహరణకు, “చివరి అసైన్‌మెంట్‌ను పూర్తి చేసిన విద్యార్థులు ఎవరు?” అని ఉపాధ్యాయుడు అడగవచ్చు; అప్పుడు అనే ఫంక్షన్‌ను కాల్ చేయవచ్చు `get_completed(student_name: string, assignment: int, current_status: string)`

- **నిర్మాణబద్ధమైన డేటాను సృష్టించడం**. వినియోగదారులు ఒక టెక్స్ట్ బ్లాక్ లేదా CSV నుంచి ముఖ్యమైన సమాచారాన్ని LLMతో వెలికితీయవచ్చు. ఉదాహరణకు, శాంతి ఒప్పందాల గురించి ఉన్న వికీపీడియా కథనాన్ని విద్యార్థి AI ఫ్లాష్‌కార్డ్‌లుగా మార్చుకోవచ్చు. అనే ఫంక్షన్‌ను ఉపయోగించి దీన్ని చేయవచ్చు `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## మీ మొదటి ఫంక్షన్ కాల్‌ను సృష్టించడం

ఫంక్షన్ కాల్‌ను సృష్టించే ప్రక్రియలో 3 ప్రధాన దశలు ఉంటాయి:

1. **కాల్ చేయడం** మీ ఫంక్షన్‌ల జాబితాతో Responses APIని (సాధనాలు) మరియు వినియోగదారు సందేశంతో.
2. **చదవడం** చర్యను అమలు చేయడానికి, అంటే ఫంక్షన్ లేదా API కాల్‌ను అమలు చేయడానికి, మోడల్ ప్రతిస్పందనను.
3. **చేయడం** ఆ సమాచారాన్ని ఉపయోగించి వినియోగదారుకు ప్రతిస్పందనను రూపొందించడానికి, మీ ఫంక్షన్ నుంచి వచ్చిన ప్రతిస్పందనతో Responses APIకి మరో కాల్.

![LLM ప్రవాహం](../../../translated_images/te/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### దశ 1 - సందేశాలను సృష్టించడం

మొదటి దశ వినియోగదారు సందేశాన్ని సృష్టించడం. టెక్స్ట్ ఇన్‌పుట్ విలువను తీసుకుని దీన్ని డైనమిక్‌గా కేటాయించవచ్చు లేదా ఇక్కడ ఒక విలువను కేటాయించవచ్చు. మీరు Responses APIతో మొదటిసారి పని చేస్తుంటే, మనం నిర్వచించాల్సినవి `role` మరియు సందేశంలోని `content` .

ఈ `role` ఇలా ఉండవచ్చు `system` (నియమాలను సృష్టించడం), `assistant` (మోడల్‌కి) లేదా `user` (తుది వినియోగదారుకి). ఫంక్షన్ కాలింగ్ కోసం, దీన్ని ఇలా కేటాయిస్తాం `user` మరియు ఒక ఉదాహరణ ప్రశ్నను.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

వేర్వేరు పాత్రలను కేటాయించడం వల్ల, సిస్టమ్ ఏదైనా చెబుతోందా లేక వినియోగదారో LLMకు స్పష్టమవుతుంది. దీని వల్ల LLM ఆధారంగా నిర్మించుకోగల సంభాషణ చరిత్రను రూపొందించవచ్చు.

### దశ 2 - ఫంక్షన్‌లను సృష్టించడం

తర్వాత, ఒక ఫంక్షన్‌ను, ఆ ఫంక్షన్ పారామీటర్‌లను నిర్వచిస్తాం. ఇక్కడ అనే ఒకే ఫంక్షన్‌ను ఉపయోగిస్తాం `search_courses` కానీ మీరు అనేక ఫంక్షన్‌లను సృష్టించవచ్చు.

> **ముఖ్యమైనది** : LLMకు పంపే సిస్టమ్ సందేశంలో ఫంక్షన్‌లు ఉంటాయి. మీకు అందుబాటులో ఉన్న టోకెన్‌లలో ఇవి కూడా లెక్కించబడతాయి.

కింద, ఫంక్షన్‌లను అంశాల శ్రేణిగా సృష్టిస్తాం. ప్రతి అంశం ఫ్లాట్ Responses API ఆకృతిలోని ఒక సాధనం; దాని ప్రాపర్టీలు `type`, `name`, `description` మరియు `parameters`:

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

ప్రతి ఫంక్షన్ ఇన్‌స్టెన్స్‌ను కింద మరింత వివరంగా చూద్దాం:

- `name` మనం కాల్ చేయాలనుకునే ఫంక్షన్ పేరు.
- `description` ఫంక్షన్ ఎలా పనిచేస్తుందో తెలిపే వివరణ ఇది. ఇక్కడ నిర్దిష్టంగా, స్పష్టంగా ఉండటం ముఖ్యం.
- `parameters` మోడల్ తన ప్రతిస్పందనలో రూపొందించాలని మీరు కోరుకునే విలువలు, ఆకృతుల జాబితా. పారామీటర్‌ల శ్రేణిలోని ప్రతి అంశానికి ఈ ప్రాపర్టీలు ఉంటాయి:
  1.  `type` ప్రాపర్టీల డేటా రకం ఇందులో నిల్వ చేయబడుతుంది.
  1.  `properties` మోడల్ తన ప్రతిస్పందన కోసం ఉపయోగించే నిర్దిష్ట విలువల జాబితా
      1. `name` కీ అనేది, ఫార్మాట్ చేసిన ప్రతిస్పందనలో మోడల్ ఉపయోగించే ప్రాపర్టీ పేరు. ఉదాహరణకు, `product`.
      1. `type` ఈ ప్రాపర్టీ డేటా రకం. ఉదాహరణకు, `string`.
      1. `description` నిర్దిష్ట ప్రాపర్టీకి సంబంధించిన వివరణ.

ఐచ్ఛిక ప్రాపర్టీ కూడా ఉంది `required` ఫంక్షన్ కాల్‌ను పూర్తి చేయడానికి అవసరమైన ప్రాపర్టీ.

### దశ 3 - ఫంక్షన్ కాల్ చేయడం

ఫంక్షన్‌ను నిర్వచించిన తర్వాత, దాన్ని Responses API కాల్‌లో చేర్చాలి. దీన్ని అభ్యర్థనకు జోడించడం ద్వారా చేస్తాం `tools` . ఈ సందర్భంలో `tools=functions`.

దీనికి సెట్ చేసే అవకాశం కూడా ఉంది `tool_choice` కు `auto`. అంటే, ఏ ఫంక్షన్‌ను కాల్ చేయాలో మనమే కేటాయించకుండా, వినియోగదారు సందేశాన్ని బట్టి LLMనే నిర్ణయించనిస్తాం.

కింద ఉన్న కోడ్‌లో మనం కాల్ చేసే విధానం ఉంది `client.responses.create`, మనం ఎలా సెట్ చేశామో గమనించండి `tools=functions` మరియు `tool_choice="auto"` అందువల్ల, మనం అందించే ఫంక్షన్‌లను ఎప్పుడు కాల్ చేయాలో ఎంచుకునే అవకాశాన్ని LLMకు ఇస్తున్నాం:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

ఇప్పుడు తిరిగి వచ్చే ప్రతిస్పందనలో ఒక `function_call` అంశం ఉంటుంది `response.output` అది ఇలా కనిపిస్తుంది:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

ఇక్కడ ఫంక్షన్ ఎలా ఉందో చూడవచ్చు `search_courses` కాల్ చేయబడింది; అలాగే ఏ ఆర్గ్యుమెంట్‌లతో పిలిచారో `arguments` JSON ప్రతిస్పందనలోని ప్రాపర్టీలో జాబితా చేసినట్లుగా చూడవచ్చు.

LLM, Responses API కాల్‌లోని `input` పారామీటర్‌కు అందించిన విలువ నుంచి సమాచారాన్ని వెలికితీసి, ఫంక్షన్ ఆర్గ్యుమెంట్‌లకు సరిపోయే డేటాను కనుగొనగలిగిందని దీని ద్వారా తెలుస్తుంది. ఈ విలువను `messages` గుర్తు చేసుకోవడానికి కింద చూడండి:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

మీరు చూడగలిగినట్లుగా, `student`, `Azure` మరియు `beginner` నుంచి వెలికితీసి `messages` ఫంక్షన్‌కు ఇన్‌పుట్‌గా సెట్ చేశారు. ప్రాంప్ట్ నుంచి సమాచారాన్ని వెలికితీయడానికి, అలాగే LLMకు నిర్మాణాన్ని అందించి, తిరిగి ఉపయోగించగల కార్యాచరణను కల్పించడానికి ఈ విధంగా ఫంక్షన్‌లను ఉపయోగించడం చాలా మంచి మార్గం.

తర్వాత, దీన్ని మన యాప్‌లో ఎలా ఉపయోగించవచ్చో చూడాలి.

## అప్లికేషన్‌లో ఫంక్షన్ కాల్‌లను అనుసంధానించడం

LLM నుంచి వచ్చే ఫార్మాట్ చేసిన ప్రతిస్పందనను పరీక్షించిన తర్వాత, ఇప్పుడు దాన్ని అప్లికేషన్‌లో అనుసంధానించవచ్చు.

### ప్రవాహాన్ని నిర్వహించడం

దీన్ని మన అప్లికేషన్‌లో అనుసంధానించడానికి, ఈ దశలను అనుసరిద్దాం:

1. మొదట, OpenAI సేవలకు కాల్ చేసి, ప్రతిస్పందన నుంచి ఫంక్షన్ కాల్ అంశాలను వెలికితీద్దాం `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. ఇప్పుడు, కోర్సుల జాబితాను పొందడానికి Microsoft Learn APIకి కాల్ చేసే ఫంక్షన్‌ను నిర్వచిద్దాం:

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

   ఇప్పుడు, పరిచయం చేసిన ఫంక్షన్ పేర్లకు సరిపోలే నిజమైన Python ఫంక్షన్‌ను ఎలా సృష్టించామో గమనించండి `functions` వేరియబుల్‌లో. అవసరమైన డేటాను పొందడానికి నిజమైన బాహ్య API కాల్‌లను కూడా చేస్తున్నాం. ఈ సందర్భంలో, శిక్షణ మాడ్యూల్‌ల కోసం శోధించడానికి Microsoft Learn APIని ఉపయోగిస్తున్నాం.

సరే, நாம் உருவாக்கியவை `functions` வேரியபிள்களும் அவற்றுக்கு இணையான Python செயல்பாடும். நமது Python செயல்பாடு அழைக்கப்படும்படி, இந்த இரண்டையும் எப்படி இணைக்க வேண்டும் என்று LLMக்கு எப்படிச் சொல்வது?

1. Python செயல்பாட்டை அழைக்க வேண்டுமா எனத் தெரிந்துகொள்ள, LLM பதிலைப் பார்த்து அதில் `function_call` உருப்படி உள்ளதா எனச் சரிபார்த்து, குறிப்பிடப்பட்ட செயல்பாட்டை அழைக்க வேண்டும். கீழே அந்தச் சரிபார்ப்பை எப்படிச் செய்வது என்று பார்க்கலாம்:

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

   இந்த மூன்று வரிகள் செயல்பாட்டின் பெயரையும் வாதங்களையும் எடுத்து, அழைப்பைச் செய்ய உதவுகின்றன:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   நமது குறியீட்டை இயக்கும்போது வரும் வெளியீடு கீழே உள்ளது:

   **வெளியீடு**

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

1. இப்போது புதுப்பிக்கப்பட்ட செய்தியை அனுப்புவோம், `messages` API JSON வடிவிலான பதிலுக்குப் பதிலாக, இயல்பான மொழியில் பதிலைப் பெறுவதற்காக LLMக்கு.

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

   **வெளியீடு**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## అసైన్‌మెంట్

Azure OpenAI ఫంక్షన్ కాలింగ్‌పై మీ అభ్యాసాన్ని కొనసాగించడానికి మీరు ఈ క్రింది వాటిని రూపొందించవచ్చు:

- అభ్యాసకులు మరిన్ని కోర్సులను కనుగొనడంలో సహాయపడే మరిన్ని ఫంక్షన్ పరామితులను జోడించండి.
- అభ్యాసకుల మాతృభాష వంటి మరింత సమాచారాన్ని తీసుకునే మరో ఫంక్షన్ కాల్‌ను సృష్టించండి
- ఫంక్షన్ కాల్ మరియు/లేదా API కాల్ తగిన కోర్సులను ఏవీ అందించనప్పుడు ఎర్రర్ హ్యాండ్లింగ్‌ను సృష్టించండి

సూచన: ఈ డేటా ఎక్కడ, ఎలా అందుబాటులో ఉందో తెలుసుకోవడానికి [Learn API రిఫరెన్స్ డాక్యుమెంటేషన్](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) పేజీని చూడండి.

## గొప్ప పని! మీ ప్రయాణాన్ని కొనసాగించండి

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, జనరేటివ్ AIపై మీ జ్ఞానాన్ని మరింత పెంచుకోవడానికి మా [జనరేటివ్ AI అభ్యాస సేకరణను](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) చూడండి!

12వ పాఠానికి వెళ్లండి; అక్కడ [AI అప్లికేషన్‌ల కోసం UXను ఎలా రూపొందించాలో](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst) పరిశీలిస్తాము!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->