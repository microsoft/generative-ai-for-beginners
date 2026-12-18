# ఫంక్షన్ కాలింగ్‌తో అనుసంధానం

[![ఫంక్షన్ కాలింగ్‌తో అనుసంధానం](../../../translated_images/te/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

మునుపటి పాఠాల్లో మీరు ఇప్పటికే చాలా విషయాలు నేర్చుకున్నారు. అయితే, మనం ఇంకా మెరుగుపరచుకోవచ్చు. ప్రతిస్పందనను తర్వాతి దశల్లో సులభంగా ఉపయోగించేందుకు, దాని ఆకృతిని మరింత స్థిరంగా చేయడం వంటి అంశాలను పరిష్కరించవచ్చు. అలాగే, మన అప్లికేషన్‌ను మరింత సమృద్ధి చేయడానికి ఇతర వనరుల నుంచి డేటాను జోడించాలనుకోవచ్చు.

పైన పేర్కొన్న సమస్యలనే ఈ అధ్యాయం పరిష్కరించడానికి ప్రయత్నిస్తుంది.

## పరిచయం

ఈ పాఠంలో చర్చించేవి:

- ఫంక్షన్ కాలింగ్ అంటే ఏమిటో, దాని ఉపయోగ సందర్భాలేమిటో వివరించడం.
- Azure OpenAI ఉపయోగించి ఫంక్షన్ కాల్‌ను సృష్టించడం.
- అప్లికేషన్‌లో ఫంక్షన్ కాల్‌ను ఏకీకృతం చేయడం.

## అభ్యసన లక్ష్యాలు

ఈ పాఠం ముగిసే సమయానికి, మీరు వీటిని చేయగలరు:

- ఫంక్షన్ కాలింగ్‌ను ఉపయోగించడం యొక్క ఉద్దేశాన్ని వివరించడం.
- Azure OpenAI Service ఉపయోగించి ఫంక్షన్ కాల్‌ను సెటప్ చేయడం.
- మీ అప్లికేషన్ వినియోగ సందర్భానికి సమర్థవంతమైన ఫంక్షన్ కాల్‌లను రూపొందించడం.

## దృశ్యం: ఫంక్షన్‌లతో మన చాట్‌బాట్‌ను మెరుగుపరచడం

ఈ పాఠం కోసం, మా విద్యా స్టార్టప్‌లో వినియోగదారులు సాంకేతిక కోర్సులను కనుగొనడానికి చాట్‌బాట్‌ను ఉపయోగించుకునే ఒక ఫీచర్‌ను రూపొందించాలనుకుంటున్నాం. వారి నైపుణ్య స్థాయి, ప్రస్తుత పాత్ర, ఆసక్తి ఉన్న సాంకేతికతకు సరిపోయే కోర్సులను మేము సిఫార్సు చేస్తాం.

ఈ దృశ్యాన్ని పూర్తి చేయడానికి, వీటి కలయికను ఉపయోగిస్తాం:

- `Azure OpenAI` వినియోగదారుకు చాట్ అనుభవాన్ని సృష్టించడానికి.
- `Microsoft Learn Catalog API` వినియోగదారు అభ్యర్థన ఆధారంగా కోర్సులను కనుగొనడంలో సహాయపడటానికి.
- `Function Calling` వినియోగదారు ప్రశ్నను తీసుకుని API అభ్యర్థన చేయడానికి దాన్ని ఫంక్షన్‌కు పంపడానికి.

ప్రారంభించడానికి, అసలు ఫంక్షన్ కాలింగ్‌ను ఎందుకు ఉపయోగించాలనుకుంటామో చూద్దాం:

## ఫంక్షన్ కాలింగ్ ఎందుకు

ఫంక్షన్ కాలింగ్‌కు ముందు, LLM నుంచి వచ్చే ప్రతిస్పందనలు నిర్దిష్ట నిర్మాణం లేనివిగా, అస్థిరంగా ఉండేవి. ప్రతిస్పందనలోని ప్రతి వైవిధ్యాన్ని నిర్వహించగలమని నిర్ధారించడానికి డెవలపర్లు సంక్లిష్టమైన ధ్రువీకరణ కోడ్ రాయాల్సి వచ్చేది. స్టాక్‌హోమ్‌లో ప్రస్తుతం వాతావరణం ఎలా ఉంది? వంటి ప్రశ్నలకు వినియోగదారులు సమాధానాలు పొందలేకపోయేవారు. ఎందుకంటే, మోడల్‌లు శిక్షణ పొందిన డేటా కాలపరిమితికి మాత్రమే పరిమితమయ్యేవి.

కింది పరిమితులను అధిగమించేందుకు Azure OpenAI Service‌లో ఫంక్షన్ కాలింగ్ అనే ఫీచర్ ఉంది:

- **స్థిరమైన ప్రతిస్పందన ఆకృతి**. ప్రతిస్పందన ఆకృతిని మెరుగ్గా నియంత్రించగలిగితే, ఆ ప్రతిస్పందనను తర్వాతి దశల్లో ఇతర సిస్టమ్‌లతో మరింత సులభంగా అనుసంధానించవచ్చు.
- **బాహ్య డేటా**. చాట్ సందర్భంలో అప్లికేషన్‌కు చెందిన ఇతర వనరుల నుంచి డేటాను ఉపయోగించగల సామర్థ్యం.

## ఒక దృశ్యం ద్వారా సమస్యను వివరించడం

> మీరు ఉపయోగించాలని మేము సిఫార్సు చేస్తున్నాం [చేర్చిన నోట్‌బుక్‌ను](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) క్రింది దృశ్యాన్ని అమలు చేయాలనుకుంటే. ఫంక్షన్‌లు సమస్యను పరిష్కరించడంలో ఎలా సహాయపడతాయో చూపించే ఈ ఉదాహరణను మీరు చదువుతూ కూడా అనుసరించవచ్చు.

ప్రతిస్పందన ఆకృతికి సంబంధించిన సమస్యను చూపించే ఉదాహరణను చూద్దాం:

విద్యార్థులకు సరైన కోర్సును సూచించగలిగేలా, వారి డేటాబేస్‌ను సృష్టించాలనుకుంటున్నామని అనుకుందాం. కింద ఇచ్చిన విద్యార్థుల వివరణల్లోని డేటా చాలా సారూప్యంగా ఉంటుంది.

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

   Azure OpenAI‌కు మన కనెక్షన్‌ను కాన్ఫిగర్ చేయడానికి ఉపయోగించే కొంత Python కోడ్ కింద ఉంది. మనం v1 ఎండ్‌పాయింట్‌ను ఉపయోగిస్తున్నందున, మనం సెట్ చేయాల్సింది `api_key` మరియు `base_url` (ఏదీ `api_version` అవసరం లేదు).

1. వేరియబుల్‌లను ఉపయోగించి రెండు విద్యార్థుల వివరణలను సృష్టించడం `student_1_description` మరియు `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   డేటాను విశ్లేషించడానికి పై విద్యార్థుల వివరణలను LLM‌కు పంపాలనుకుంటున్నాం. ఈ డేటాను తర్వాత మన అప్లికేషన్‌లో ఉపయోగించవచ్చు, API‌కు పంపవచ్చు లేదా డేటాబేస్‌లో నిల్వ చేయవచ్చు.

1. మనకు ఆసక్తి ఉన్న సమాచారం ఏమిటో LLM‌కు సూచించేలా, ఒకేలా ఉండే రెండు ప్రాంప్ట్‌లను సృష్టిద్దాం:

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

   పై ప్రాంప్ట్‌లు సమాచారాన్ని సంగ్రహించి, ప్రతిస్పందనను JSON ఆకృతిలో ఇవ్వమని LLM‌కు సూచిస్తాయి.

1. ప్రాంప్ట్‌లు, Azure OpenAI‌కు కనెక్షన్‌ను సెటప్ చేసిన తర్వాత, ఇప్పుడు వీటిని ఉపయోగించి LLM‌కు ప్రాంప్ట్‌లను పంపుతాం `client.responses.create`తో. ప్రాంప్ట్‌ను ఇందులో నిల్వ చేస్తాం `input` వేరియబుల్‌లో, పాత్రను దీనికి కేటాయిస్తాం `user`కు. ఇది చాట్‌బాట్‌కు వినియోగదారు సందేశం రాసినట్లు అనుకరించడానికి.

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

ఇప్పుడు రెండు అభ్యర్థనలను LLM‌కు పంపి, ప్రతిస్పందనను ఈ విధంగా కనుగొని పరిశీలించవచ్చు `openai_response1.output_text`.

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

   ప్రాంప్ట్‌లు ఒకేలా ఉన్నప్పటికీ, వివరణలు సారూప్యంగా ఉన్నప్పటికీ, మనకు `Grades` ప్రాపర్టీ విలువలు వేర్వేరు ఆకృతుల్లో కనిపిస్తున్నాయి; కొన్నిసార్లు మనకు `3.7` లేదా `3.7 GPA` వంటి ఆకృతి రావచ్చు.

   LLM, రాసిన ప్రాంప్ట్ రూపంలో ఉన్న నిర్దిష్ట నిర్మాణం లేని డేటాను తీసుకుని, తిరిగి నిర్దిష్ట నిర్మాణం లేని డేటానే ఇస్తుంది కాబట్టి ఇలా జరుగుతుంది. ఈ డేటాను నిల్వ చేసేటప్పుడు లేదా ఉపయోగించేటప్పుడు ఏమి ఆశించాలో తెలుసుకునేందుకు మనకు నిర్మాణాత్మక ఆకృతి అవసరం

అయితే ఆకృతి సమస్యను ఎలా పరిష్కరించాలి? ఫంక్షన్ కాలింగ్‌ను ఉపయోగిస్తే, తిరిగి నిర్మాణాత్మక డేటాను పొందుతున్నామని నిర్ధారించుకోవచ్చు. ఫంక్షన్ కాలింగ్‌ను ఉపయోగించినప్పుడు, LLM నిజంగా ఏ ఫంక్షన్‌నూ పిలవదు లేదా అమలు చేయదు. బదులుగా, LLM తన ప్రతిస్పందనల కోసం అనుసరించాల్సిన నిర్మాణాన్ని మనం రూపొందిస్తాం. ఆ నిర్మాణాత్మక ప్రతిస్పందనల ఆధారంగా, మన అప్లికేషన్‌లలో ఏ ఫంక్షన్‌ను అమలు చేయాలో నిర్ణయిస్తాం.

![ఫంక్షన్ ప్రవాహం](../../../translated_images/te/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

ఫంక్షన్ నుంచి వచ్చిన ఫలితాన్ని తీసుకుని, తిరిగి LLM‌కు పంపవచ్చు. అప్పుడు వినియోగదారు ప్రశ్నకు సహజ భాషలో సమాధానం ఇవ్వడానికి LLM ఆ ఫలితాన్ని ఉపయోగిస్తుంది.

## ఫంక్షన్ కాలింగ్ వినియోగ సందర్భాలు

ఫంక్షన్ కాల్‌లు మీ యాప్‌ను మెరుగుపరచగల అనేక విభిన్న వినియోగ సందర్భాలు ఉన్నాయి. ఉదాహరణకు:

- **బాహ్య సాధనాలను పిలవడం**. వినియోగదారుల ప్రశ్నలకు సమాధానాలు ఇవ్వడంలో చాట్‌బాట్‌లు ఎంతో ఉపయోగకరంగా ఉంటాయి. ఫంక్షన్ కాలింగ్‌ను ఉపయోగిస్తే, వినియోగదారుల సందేశాల ఆధారంగా చాట్‌బాట్‌లు కొన్ని పనులను పూర్తి చేయగలవు. ఉదాహరణకు, ఒక విద్యార్థి చాట్‌బాట్‌ను “ఈ విషయంపై నాకు మరింత సహాయం కావాలని నా బోధకుడికి ఇమెయిల్ పంపు” అని అడగవచ్చు. దీనితో ఒక ఫంక్షన్ కాల్ చేయవచ్చు `send_email(to: string, body: string)`

- **API లేదా డేటాబేస్ ప్రశ్నలను సృష్టించడం**. సహజ భాషలోని అభ్యర్థనను ఫార్మాట్ చేసిన ప్రశ్నగా లేదా API అభ్యర్థనగా మార్చడం ద్వారా వినియోగదారులు సమాచారాన్ని కనుగొనగలరు. ఉదాహరణకు, “చివరి అసైన్‌మెంట్‌ను పూర్తి చేసిన విద్యార్థులు ఎవరు?” అని ఉపాధ్యాయుడు అడిగితే, దీనితో ఈ పేరుగల ఫంక్షన్‌ను పిలవవచ్చు `get_completed(student_name: string, assignment: int, current_status: string)`

- **నిర్మాణాత్మక డేటాను సృష్టించడం**. వినియోగదారులు ఒక పాఠ్య భాగాన్ని లేదా CSVని తీసుకుని, అందులోని ముఖ్యమైన సమాచారాన్ని LLM‌తో సంగ్రహించవచ్చు. ఉదాహరణకు, ఒక విద్యార్థి శాంతి ఒప్పందాలపై ఉన్న వికీపీడియా వ్యాసాన్ని AI ఫ్లాష్‌కార్డ్‌లుగా మార్చవచ్చు. దీనిని ఈ పేరుగల ఫంక్షన్‌ను ఉపయోగించి చేయవచ్చు `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## మీ మొదటి ఫంక్షన్ కాల్‌ను సృష్టించడం

ఫంక్షన్ కాల్‌ను సృష్టించే ప్రక్రియలో 3 ప్రధాన దశలు ఉంటాయి:

1. **పిలవడం** మీ ఫంక్షన్‌ల జాబితాతో Responses API‌ను (టూల్స్) మరియు వినియోగదారు సందేశంతో.
2. **చదవడం** చర్య చేయడానికి, అంటే ఫంక్షన్ లేదా API కాల్‌ను అమలు చేయడానికి, మోడల్ ప్రతిస్పందనను.
3. **చేయడం** మీ ఫంక్షన్ నుంచి వచ్చిన ప్రతిస్పందనతో Responses API‌కు మరో కాల్; ఆ సమాచారాన్ని ఉపయోగించి వినియోగదారుకు ప్రతిస్పందనను రూపొందించడానికి.

![LLM ప్రవాహం](../../../translated_images/te/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### దశ 1 - సందేశాలను సృష్టించడం

మొదటి దశ వినియోగదారు సందేశాన్ని సృష్టించడం. టెక్స్ట్ ఇన్‌పుట్ విలువను తీసుకుని దీనిని డైనమిక్‌గా కేటాయించవచ్చు లేదా ఇక్కడ ఒక విలువను కేటాయించవచ్చు. Responses API‌తో మీరు మొదటిసారి పని చేస్తున్నట్లయితే, మనం నిర్వచించాల్సింది `role` మరియు `content` సందేశంలోని.

ది `role` వీటిలో ఏదైనా కావచ్చు `system` (నియమాలను రూపొందించడం), `assistant` (మోడల్‌ను) లేదా `user` (తుది వినియోగదారును)అని. ఫంక్షన్ కాలింగ్ కోసం, దీన్ని ఇలా కేటాయిస్తాం `user` మరియు ఒక ఉదాహరణ ప్రశ్నను.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

వేర్వేరు పాత్రలను కేటాయించడం ద్వారా, ఏదైనా సిస్టమ్ చెబుతోందా లేదా వినియోగదారు చెబుతున్నారా అనేది LLM‌కు స్పష్టమవుతుంది. దీనివల్ల LLM ఆధారంగా కొనసాగించగల సంభాషణ చరిత్రను నిర్మించవచ్చు.

### దశ 2 - ఫంక్షన్‌లను సృష్టించడం

తర్వాత, ఒక ఫంక్షన్‌ను, దాని పారామీటర్‌లను నిర్వచిస్తాం. ఇక్కడ ఒకే ఫంక్షన్‌ను ఉపయోగిస్తాం; దాని పేరు `search_courses` అయితే మీరు అనేక ఫంక్షన్‌లను సృష్టించవచ్చు.

> **ముఖ్యమైనది** : ఫంక్షన్‌లు LLM‌కు పంపే సిస్టమ్ సందేశంలో చేర్చబడతాయి; అందుబాటులో ఉన్న టోకెన్‌ల పరిమితిలో ఇవి కూడా లెక్కించబడతాయి.

కింద, ఫంక్షన్‌లను అంశాల శ్రేణిగా సృష్టిస్తాం. ప్రతి అంశం ఫ్లాట్ Responses API ఆకృతిలోని ఒక టూల్; దానికి `type`, `name`, `description` మరియు `parameters`:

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

ప్రతి ఫంక్షన్ సందర్భాన్ని కింద మరింత వివరంగా చూద్దాం:

- `name` - మనం పిలవాలనుకునే ఫంక్షన్ పేరు.
- `description` - ఫంక్షన్ ఎలా పనిచేస్తుందో తెలిపే వివరణ ఇది. ఇక్కడ నిర్దిష్టంగా, స్పష్టంగా ఉండటం ముఖ్యం.
- `parameters` - మోడల్ తన ప్రతిస్పందనలో రూపొందించాలని మీరు కోరుకునే విలువలు, వాటి ఆకృతుల జాబితా. పారామీటర్‌ల శ్రేణిలోని అంశాలకు కింది ప్రాపర్టీలు ఉంటాయి:
  1.  `type` - ప్రాపర్టీల డేటా రకం ఇందులో నిల్వ చేయబడుతుంది.
  1.  `properties` - మోడల్ తన ప్రతిస్పందన కోసం ఉపయోగించే నిర్దిష్ట విలువల జాబితా
      1. `name` - కీ అనేది మోడల్ తన ఫార్మాట్ చేసిన ప్రతిస్పందనలో ఉపయోగించే ప్రాపర్టీ పేరు. ఉదాహరణకు, `product`.
      1. `type` - ఈ ప్రాపర్టీ యొక్క డేటా రకం. ఉదాహరణకు, `string`.
      1. `description` - నిర్దిష్ట ప్రాపర్టీ యొక్క వివరణ.

ఐచ్ఛిక ప్రాపర్టీ కూడా ఉంది `required` - ఫంక్షన్ కాల్‌ను పూర్తి చేయడానికి అవసరమైన ప్రాపర్టీ.

### దశ 3 - ఫంక్షన్ కాల్ చేయడం

ఫంక్షన్‌ను నిర్వచించిన తర్వాత, ఇప్పుడు దాన్ని Responses API‌కు చేసే కాల్‌లో చేర్చాలి. దీన్ని చేయడానికి, అభ్యర్థనకు జోడించేది `tools` ని. ఈ సందర్భంలో `tools=functions`.

ఇలా సెట్ చేసే ఎంపిక కూడా ఉంది `tool_choice` కు `auto`. అంటే, మనమే ఫంక్షన్‌ను కేటాయించకుండా, వినియోగదారు సందేశం ఆధారంగా ఏ ఫంక్షన్‌ను పిలవాలో LLM నిర్ణయించుకునేలా చేస్తాం.

కింద ఉన్న కోడ్‌లో మనం ఎలా పిలుస్తున్నామో చూడండి `client.responses.create`, మనం ఎలా సెట్ చేశామో గమనించండి `tools=functions` మరియు `tool_choice="auto"` దీంతో, మనం అందించే ఫంక్షన్‌లను ఎప్పుడు పిలవాలో LLM ఎంచుకోగలుగుతుంది:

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

ఇక్కడ మనం ఫంక్షన్ `search_courses` పిలవబడిందని, దానికి ఏ ఆర్గ్యుమెంట్‌లు ఇచ్చారో, JSON ప్రతిస్పందనలోని `arguments` ప్రాపర్టీలో చూపినట్లుగా చూడవచ్చు.

LLM, అందించిన విలువలోని డేటాను సంగ్రహిస్తూ, ఫంక్షన్ ఆర్గ్యుమెంట్‌లకు సరిపోయే డేటాను కనుగొనగలిగిందని ఈ ఫలితం చూపిస్తుంది `input` Responses API కాల్‌లోని పారామీటర్. కింద `messages` విలువను మరోసారి చూడండి:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

మీరు చూడగలిగినట్లుగా, `student`, `Azure` మరియు `beginner` నుంచి సంగ్రహించబడింది `messages` మరియు ఫంక్షన్‌కు ఇన్‌పుట్‌గా సెట్ చేయబడింది. ఈ విధంగా ఫంక్షన్‌లను ఉపయోగించడం ప్రాంప్ట్ నుంచి సమాచారాన్ని సంగ్రహించడానికి, LLM‌కు నిర్మాణాన్ని అందించడానికి, అలాగే మళ్లీ ఉపయోగించగల కార్యాచరణను రూపొందించడానికి ఒక గొప్ప మార్గం.

తర్వాత, దీన్ని మన యాప్‌లో ఎలా ఉపయోగించవచ్చో చూడాలి.

## అప్లికేషన్‌లో ఫంక్షన్ కాల్‌లను ఏకీకృతం చేయడం

LLM నుంచి ఫార్మాట్ చేసిన ప్రతిస్పందనను పరీక్షించిన తర్వాత, ఇప్పుడు దీన్ని అప్లికేషన్‌లో ఏకీకృతం చేయవచ్చు.

### ప్రవాహాన్ని నిర్వహించడం

దీన్ని మన అప్లికేషన్‌లో ఏకీకృతం చేయడానికి, ఈ దశలను అనుసరిద్దాం:

1. ముందుగా, OpenAI సేవలకు కాల్ చేసి, ప్రతిస్పందన నుంచి ఫంక్షన్ కాల్ అంశాలను సంగ్రహిద్దాం `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. ఇప్పుడు, కోర్సుల జాబితాను పొందడానికి Microsoft Learn API‌ను పిలిచే ఫంక్షన్‌ను నిర్వచిద్దాం:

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

   మనం ఇప్పుడు `functions` వేరియబుల్‌లో ప్రవేశపెట్టిన ఫంక్షన్ పేర్లకు సరిపోయే నిజమైన Python ఫంక్షన్‌ను సృష్టిస్తున్నామని గమనించండి. అవసరమైన డేటాను పొందడానికి నిజమైన బాహ్య API కాల్‌లను కూడా చేస్తున్నాం. ఈ సందర్భంలో, శిక్షణ మాడ్యూల్‌ల కోసం వెతకడానికి Microsoft Learn API‌ను ఉపయోగిస్తున్నాం.

సరే, మనం సృష్టించాం `functions` వేరియబుల్‌లను, వాటికి అనుగుణమైన Python ఫంక్షన్‌ను కూడా సృష్టించాం. ఈ రెండింటినీ ఎలా అనుసంధానించాలో LLM‌కు ఎలా చెబుతాం, తద్వారా మన Python ఫంక్షన్ పిలవబడుతుంది?

1. Python ఫంక్షన్‌ను పిలవాల్సిన అవసరం ఉందో లేదో తెలుసుకోవడానికి, LLM ప్రతిస్పందనలోకి వెళ్లి, అందులో ఒక `function_call` అంశం ఉందో లేదో చూసి, సూచించిన ఫంక్షన్‌ను పిలవాలి. కింద చూపిన తనిఖీని ఇలా చేయవచ్చు:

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

   ఈ మూడు పంక్తులు ఫంక్షన్ పేరు, ఆర్గ్యుమెంట్‌లను సంగ్రహించి, ఫంక్షన్ కాల్ చేయడానికి ఉపయోగపడతాయి:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   మన కోడ్‌ను అమలు చేసినప్పుడు వచ్చే అవుట్‌పుట్ కింద ఉంది:

   **అవుట్‌పుట్**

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

1. ఇప్పుడు నవీకరించిన సందేశాన్ని పంపుతాం, `messages` API నుంచి వచ్చిన JSON ఆకృతిలోని ప్రతిస్పందనకు బదులుగా సహజ భాషలో ప్రతిస్పందనను పొందడానికి LLM‌కు.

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

   **అవుట్‌పుట్**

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

Azure OpenAI Function Calling గురించి మీ అభ్యాసాన్ని కొనసాగించడానికి, మీరు వీటిని రూపొందించవచ్చు:

- అభ్యాసకులు మరిన్ని కోర్సులను కనుగొనడంలో సహాయపడే ఫంక్షన్‌కు మరిన్ని పారామీటర్లు.
- అభ్యాసకుల మాతృభాష వంటి మరింత సమాచారాన్ని తీసుకునే మరో ఫంక్షన్ కాల్‌ను సృష్టించండి
- ఫంక్షన్ కాల్ మరియు/లేదా API కాల్ తగిన కోర్సులను అందించనప్పుడు ఎర్రర్ హ్యాండ్లింగ్‌ను సృష్టించండి

సూచన: ఈ [Learn API రిఫరెన్స్ డాక్యుమెంటేషన్](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) పేజీని అనుసరించి, ఈ డేటా ఎక్కడ, ఎలా అందుబాటులో ఉందో చూడండి.

## అద్భుతమైన పని! మీ ప్రయాణాన్ని కొనసాగించండి

ఈ పాఠాన్ని పూర్తి చేసిన తర్వాత, మా [Generative AI అభ్యాస సేకరణను](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) సందర్శించి, Generative AI గురించి మీ జ్ఞానాన్ని మరింత పెంచుకోండి!

పాఠం 12కి వెళ్లండి. అక్కడ మనం ఎలా [AI అప్లికేషన్‌ల కోసం UX‌ను రూపొందించాలో](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->