# ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਨਾਲ ਏਕੀਕਰਨ

[![ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਨਾਲ ਏਕੀਕਰਨ](../../../translated_images/pa/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

ਪਿਛਲੇ ਪਾਠਾਂ ਵਿੱਚ ਤੁਸੀਂ ਹੁਣ ਤੱਕ ਕਾਫ਼ੀ ਕੁਝ ਸਿੱਖ ਲਿਆ ਹੈ। ਹਾਲਾਂਕਿ, ਅਸੀਂ ਇਸਨੂੰ ਹੋਰ ਬਿਹਤਰ ਬਣਾ ਸਕਦੇ ਹਾਂ। ਕੁਝ ਗੱਲਾਂ ਜਿਨ੍ਹਾਂ ਉੱਤੇ ਅਸੀਂ ਕੰਮ ਕਰ ਸਕਦੇ ਹਾਂ, ਉਹ ਹਨ ਜਵਾਬ ਦਾ ਹੋਰ ਇਕਸਾਰ ਫਾਰਮੈਟ ਕਿਵੇਂ ਪ੍ਰਾਪਤ ਕਰੀਏ, ਤਾਂ ਜੋ ਬਾਅਦ ਵਿੱਚ ਜਵਾਬ ਨਾਲ ਕੰਮ ਕਰਨਾ ਆਸਾਨ ਹੋਵੇ। ਨਾਲ ਹੀ, ਅਸੀਂ ਆਪਣੀ ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਹੋਰ ਲਾਭਦਾਇਕ ਬਣਾਉਣ ਲਈ ਹੋਰ ਸਰੋਤਾਂ ਤੋਂ ਡਾਟਾ ਵੀ ਸ਼ਾਮਲ ਕਰਨਾ ਚਾਹ ਸਕਦੇ ਹਾਂ।

ਉੱਪਰ ਦੱਸੀਆਂ ਸਮੱਸਿਆਵਾਂ ਦਾ ਹੱਲ ਇਸ ਅਧਿਆਇ ਵਿੱਚ ਲੱਭਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਜਾਵੇਗੀ।

## ਜਾਣ-ਪਛਾਣ

ਇਸ ਪਾਠ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹੋਵੇਗਾ:

- ਸਮਝਾਉਣਾ ਕਿ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਕੀ ਹੈ ਅਤੇ ਇਸਦੇ ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ ਕੀ ਹਨ।
- Azure OpenAI ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਫੰਕਸ਼ਨ ਕਾਲ ਬਣਾਉਣਾ।
- ਕਿਸੇ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਫੰਕਸ਼ਨ ਕਾਲ ਨੂੰ ਏਕੀਕ੍ਰਿਤ ਕਰਨਾ।

## ਸਿੱਖਣ ਦੇ ਟੀਚੇ

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਦੀ ਵਰਤੋਂ ਕਰਨ ਦਾ ਉਦੇਸ਼ ਸਮਝਾਉਣਾ।
- Azure OpenAI Service ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਫੰਕਸ਼ਨ ਕਾਲ ਸੈੱਟ ਅੱਪ ਕਰਨਾ।
- ਆਪਣੀ ਐਪਲੀਕੇਸ਼ਨ ਦੇ ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ ਲਈ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਫੰਕਸ਼ਨ ਕਾਲਾਂ ਡਿਜ਼ਾਈਨ ਕਰਨਾ।

## ਦ੍ਰਿਸ਼: ਫੰਕਸ਼ਨਾਂ ਨਾਲ ਆਪਣੇ ਚੈਟਬੋਟ ਨੂੰ ਬਿਹਤਰ ਬਣਾਉਣਾ

ਇਸ ਪਾਠ ਲਈ, ਅਸੀਂ ਆਪਣੇ ਸਿੱਖਿਆ ਸਟਾਰਟਅੱਪ ਲਈ ਇੱਕ ਵਿਸ਼ੇਸ਼ਤਾ ਬਣਾਉਣਾ ਚਾਹੁੰਦੇ ਹਾਂ, ਜਿਸ ਨਾਲ ਵਰਤੋਂਕਾਰ ਤਕਨੀਕੀ ਕੋਰਸ ਲੱਭਣ ਲਈ ਚੈਟਬੋਟ ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਣ। ਅਸੀਂ ਉਨ੍ਹਾਂ ਦੇ ਹੁਨਰ ਪੱਧਰ, ਮੌਜੂਦਾ ਭੂਮਿਕਾ ਅਤੇ ਦਿਲਚਸਪੀ ਵਾਲੀ ਤਕਨਾਲੋਜੀ ਮੁਤਾਬਕ ਕੋਰਸ ਸੁਝਾਵਾਂਗੇ।

ਇਸ ਦ੍ਰਿਸ਼ ਨੂੰ ਪੂਰਾ ਕਰਨ ਲਈ, ਅਸੀਂ ਇਹਨਾਂ ਦਾ ਸੁਮੇਲ ਵਰਤਾਂਗੇ:

- `Azure OpenAI` ਵਰਤੋਂਕਾਰ ਲਈ ਚੈਟ ਦਾ ਅਨੁਭਵ ਬਣਾਉਣ ਲਈ।
- `Microsoft Learn Catalog API` ਵਰਤੋਂਕਾਰ ਦੀ ਬੇਨਤੀ ਦੇ ਆਧਾਰ 'ਤੇ ਕੋਰਸ ਲੱਭਣ ਵਿੱਚ ਵਰਤੋਂਕਾਰਾਂ ਦੀ ਮਦਦ ਕਰਨ ਲਈ।
- `Function Calling` ਵਰਤੋਂਕਾਰ ਦੀ ਪੁੱਛਗਿੱਛ ਲੈ ਕੇ API ਬੇਨਤੀ ਕਰਨ ਲਈ ਇਸਨੂੰ ਕਿਸੇ ਫੰਕਸ਼ਨ ਨੂੰ ਭੇਜਣ ਲਈ।

ਸ਼ੁਰੂਆਤ ਕਰਨ ਲਈ, ਆਓ ਵੇਖੀਏ ਕਿ ਅਸੀਂ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਦੀ ਵਰਤੋਂ ਕਰਨਾ ਕਿਉਂ ਚਾਹਾਂਗੇ:

## ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਕਿਉਂ

ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਤੋਂ ਪਹਿਲਾਂ, LLM ਦੇ ਜਵਾਬ ਬੇਤਰਤੀਬ ਅਤੇ ਅਸੰਗਤ ਹੁੰਦੇ ਸਨ। ਡਿਵੈਲਪਰਾਂ ਨੂੰ ਇਹ ਯਕੀਨੀ ਬਣਾਉਣ ਲਈ ਗੁੰਝਲਦਾਰ ਵੈਲੀਡੇਸ਼ਨ ਕੋਡ ਲਿਖਣਾ ਪੈਂਦਾ ਸੀ ਕਿ ਉਹ ਜਵਾਬ ਦੇ ਹਰ ਰੂਪ ਨਾਲ ਨਜਿੱਠ ਸਕਣ। ਵਰਤੋਂਕਾਰ ਇਹੋ ਜਿਹੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਨਹੀਂ ਲੈ ਸਕਦੇ ਸਨ, ਜਿਵੇਂ ਕਿ "ਸਟਾਕਹੋਮ ਵਿੱਚ ਇਸ ਵੇਲੇ ਮੌਸਮ ਕਿਹੋ ਜਿਹਾ ਹੈ?"। ਇਸਦਾ ਕਾਰਨ ਇਹ ਸੀ ਕਿ ਮਾਡਲ ਸਿਰਫ਼ ਉਸ ਸਮੇਂ ਤੱਕ ਦੇ ਡਾਟਾ ਤੱਕ ਸੀਮਿਤ ਸਨ ਜਿਸ ਉੱਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਸਿਖਲਾਈ ਦਿੱਤੀ ਗਈ ਸੀ।

Azure OpenAI Service ਵਿੱਚ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਇੱਕ ਵਿਸ਼ੇਸ਼ਤਾ ਹੈ, ਜੋ ਹੇਠ ਲਿਖੀਆਂ ਸੀਮਾਵਾਂ ਨੂੰ ਦੂਰ ਕਰਦੀ ਹੈ:

- **ਇਕਸਾਰ ਜਵਾਬੀ ਫਾਰਮੈਟ**. ਜੇ ਅਸੀਂ ਜਵਾਬ ਦੇ ਫਾਰਮੈਟ ਨੂੰ ਬਿਹਤਰ ਢੰਗ ਨਾਲ ਕੰਟਰੋਲ ਕਰ ਸਕੀਏ, ਤਾਂ ਬਾਅਦ ਵਿੱਚ ਜਵਾਬ ਨੂੰ ਹੋਰ ਸਿਸਟਮਾਂ ਨਾਲ ਏਕੀਕ੍ਰਿਤ ਕਰਨਾ ਆਸਾਨ ਹੋਵੇਗਾ।
- **ਬਾਹਰੀ ਡਾਟਾ**. ਚੈਟ ਦੇ ਸੰਦਰਭ ਵਿੱਚ ਐਪਲੀਕੇਸ਼ਨ ਦੇ ਹੋਰ ਸਰੋਤਾਂ ਤੋਂ ਡਾਟਾ ਵਰਤਣ ਦੀ ਸਮਰੱਥਾ।

## ਇੱਕ ਦ੍ਰਿਸ਼ ਰਾਹੀਂ ਸਮੱਸਿਆ ਨੂੰ ਸਮਝਣਾ

> ਅਸੀਂ ਤੁਹਾਨੂੰ ਸੁਝਾਅ ਦਿੰਦੇ ਹਾਂ ਕਿ [ਸ਼ਾਮਲ ਨੋਟਬੁੱਕ](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ਦੀ ਵਰਤੋਂ ਕਰੋ, ਜੇ ਤੁਸੀਂ ਹੇਠਾਂ ਦਿੱਤਾ ਦ੍ਰਿਸ਼ ਚਲਾਉਣਾ ਚਾਹੁੰਦੇ ਹੋ। ਤੁਸੀਂ ਸਾਡੇ ਨਾਲ ਪੜ੍ਹਦੇ ਵੀ ਜਾ ਸਕਦੇ ਹੋ, ਕਿਉਂਕਿ ਅਸੀਂ ਇਹ ਦਿਖਾਉਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰ ਰਹੇ ਹਾਂ ਕਿ ਫੰਕਸ਼ਨ ਕਿਸ ਸਮੱਸਿਆ ਨੂੰ ਹੱਲ ਕਰਨ ਵਿੱਚ ਮਦਦ ਕਰ ਸਕਦੇ ਹਨ।

ਆਓ ਉਸ ਉਦਾਹਰਨ ਨੂੰ ਵੇਖੀਏ ਜੋ ਜਵਾਬ ਦੇ ਫਾਰਮੈਟ ਵਾਲੀ ਸਮੱਸਿਆ ਨੂੰ ਦਰਸਾਉਂਦੀ ਹੈ:

ਮੰਨ ਲਓ ਕਿ ਅਸੀਂ ਵਿਦਿਆਰਥੀਆਂ ਦੇ ਡਾਟੇ ਦਾ ਇੱਕ ਡਾਟਾਬੇਸ ਬਣਾਉਣਾ ਚਾਹੁੰਦੇ ਹਾਂ, ਤਾਂ ਜੋ ਅਸੀਂ ਉਨ੍ਹਾਂ ਲਈ ਢੁਕਵਾਂ ਕੋਰਸ ਸੁਝਾ ਸਕੀਏ। ਹੇਠਾਂ ਸਾਡੇ ਕੋਲ ਵਿਦਿਆਰਥੀਆਂ ਦੇ ਦੋ ਵੇਰਵੇ ਹਨ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਮੌਜੂਦ ਡਾਟਾ ਕਾਫ਼ੀ ਮਿਲਦਾ-ਜੁਲਦਾ ਹੈ।

1. ਸਾਡੇ Azure OpenAI ਸਰੋਤ ਨਾਲ ਕਨੈਕਸ਼ਨ ਬਣਾਓ:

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

   ਹੇਠਾਂ Azure OpenAI ਨਾਲ ਸਾਡਾ ਕਨੈਕਸ਼ਨ ਕੌਂਫਿਗਰ ਕਰਨ ਲਈ ਕੁਝ Python ਕੋਡ ਦਿੱਤਾ ਹੈ। ਕਿਉਂਕਿ ਅਸੀਂ v1 endpoint ਵਰਤਦੇ ਹਾਂ, ਸਾਨੂੰ ਸਿਰਫ਼ ਇਹ ਸੈੱਟ ਕਰਨ ਦੀ ਲੋੜ ਹੈ `api_key` ਅਤੇ `base_url` (ਨਹੀਂ `api_version` ਦੀ ਲੋੜ ਹੈ).

1. ਵੇਰੀਏਬਲਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਵਿਦਿਆਰਥੀਆਂ ਦੇ ਦੋ ਵੇਰਵੇ ਬਣਾਉਣਾ `student_1_description` ਅਤੇ `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   ਅਸੀਂ ਉੱਪਰ ਦਿੱਤੇ ਵਿਦਿਆਰਥੀਆਂ ਦੇ ਵੇਰਵੇ ਇੱਕ LLM ਨੂੰ ਭੇਜਣਾ ਚਾਹੁੰਦੇ ਹਾਂ, ਤਾਂ ਜੋ ਉਹ ਡਾਟੇ ਨੂੰ ਪਾਰਸ ਕਰ ਸਕੇ। ਬਾਅਦ ਵਿੱਚ ਇਸ ਡਾਟੇ ਨੂੰ ਸਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਵਰਤਿਆ ਜਾ ਸਕਦਾ ਹੈ ਅਤੇ API ਨੂੰ ਭੇਜਿਆ ਜਾਂ ਡਾਟਾਬੇਸ ਵਿੱਚ ਸਟੋਰ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ।

1. ਆਓ ਦੋ ਇਕੋ ਜਿਹੇ ਪ੍ਰੌਂਪਟ ਬਣਾਈਏ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਅਸੀਂ LLM ਨੂੰ ਦੱਸਦੇ ਹਾਂ ਕਿ ਸਾਨੂੰ ਕਿਹੜੀ ਜਾਣਕਾਰੀ ਚਾਹੀਦੀ ਹੈ:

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

   ਉੱਪਰ ਦਿੱਤੇ ਪ੍ਰੌਂਪਟ LLM ਨੂੰ ਜਾਣਕਾਰੀ ਕੱਢਣ ਅਤੇ ਜਵਾਬ JSON ਫਾਰਮੈਟ ਵਿੱਚ ਦੇਣ ਲਈ ਕਹਿੰਦੇ ਹਨ।

1. ਪ੍ਰੌਂਪਟ ਅਤੇ Azure OpenAI ਨਾਲ ਕਨੈਕਸ਼ਨ ਸੈੱਟ ਅੱਪ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਹੁਣ ਅਸੀਂ `client.responses.create`ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਪ੍ਰੌਂਪਟ LLM ਨੂੰ ਭੇਜਾਂਗੇ। ਅਸੀਂ ਪ੍ਰੌਂਪਟ ਨੂੰ `input` ਵੇਰੀਏਬਲ ਵਿੱਚ ਰੱਖਦੇ ਹਾਂ ਅਤੇ ਭੂਮਿਕਾ `user`ਨੂੰ ਦਿੰਦੇ ਹਾਂ। ਇਹ ਚੈਟਬੋਟ ਵਿੱਚ ਵਰਤੋਂਕਾਰ ਵੱਲੋਂ ਸੁਨੇਹਾ ਲਿਖੇ ਜਾਣ ਦੀ ਨਕਲ ਕਰਨ ਲਈ ਹੈ।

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

ਹੁਣ ਅਸੀਂ ਦੋਵੇਂ ਬੇਨਤੀਆਂ LLM ਨੂੰ ਭੇਜ ਸਕਦੇ ਹਾਂ ਅਤੇ ਹੇਠਾਂ ਦਿੱਤੇ ਤਰੀਕੇ ਨਾਲ ਜਵਾਬ ਲੱਭ ਕੇ ਪ੍ਰਾਪਤ ਜਵਾਬ ਦੀ ਜਾਂਚ ਕਰ ਸਕਦੇ ਹਾਂ `openai_response1.output_text`.

1. ਅੰਤ ਵਿੱਚ, ਅਸੀਂ `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   ਜਵਾਬ 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   ਜਵਾਬ 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   ਹਾਲਾਂਕਿ ਪ੍ਰੌਂਪਟ ਇੱਕੋ ਜਿਹੇ ਹਨ ਅਤੇ ਵੇਰਵੇ ਵੀ ਮਿਲਦੇ-ਜੁਲਦੇ ਹਨ, ਫਿਰ ਵੀ ਅਸੀਂ ਵੇਖਦੇ ਹਾਂ ਕਿ `Grades` ਪ੍ਰਾਪਰਟੀ ਦੇ ਮੁੱਲ ਵੱਖ-ਵੱਖ ਫਾਰਮੈਟਾਂ ਵਿੱਚ ਹਨ, ਕਿਉਂਕਿ ਕਈ ਵਾਰ ਸਾਨੂੰ ਫਾਰਮੈਟ `3.7` ਜਾਂ `3.7 GPA` ਮਿਸਾਲ ਵਜੋਂ ਮਿਲ ਸਕਦਾ ਹੈ।

   ਇਹ ਨਤੀਜਾ ਇਸ ਲਈ ਆਉਂਦਾ ਹੈ ਕਿਉਂਕਿ LLM ਲਿਖੇ ਹੋਏ ਪ੍ਰੌਂਪਟ ਦੇ ਰੂਪ ਵਿੱਚ ਬੇਤਰਤੀਬ ਡਾਟਾ ਲੈਂਦਾ ਹੈ ਅਤੇ ਬੇਤਰਤੀਬ ਡਾਟਾ ਹੀ ਵਾਪਸ ਕਰਦਾ ਹੈ। ਸਾਨੂੰ ਇੱਕ ਸੰਰਚਿਤ ਫਾਰਮੈਟ ਦੀ ਲੋੜ ਹੈ, ਤਾਂ ਜੋ ਪਤਾ ਹੋਵੇ ਕਿ ਇਸ ਡਾਟੇ ਨੂੰ ਸਟੋਰ ਕਰਦੇ ਜਾਂ ਵਰਤਦੇ ਸਮੇਂ ਕੀ ਉਮੀਦ ਕਰਨੀ ਹੈ

ਤਾਂ ਫਾਰਮੈਟਿੰਗ ਦੀ ਸਮੱਸਿਆ ਨੂੰ ਕਿਵੇਂ ਹੱਲ ਕਰੀਏ? ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਦੀ ਵਰਤੋਂ ਕਰਕੇ, ਅਸੀਂ ਯਕੀਨੀ ਬਣਾ ਸਕਦੇ ਹਾਂ ਕਿ ਸਾਨੂੰ ਸੰਰਚਿਤ ਡਾਟਾ ਵਾਪਸ ਮਿਲੇ। ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਵਰਤਣ ਵੇਲੇ, LLM ਅਸਲ ਵਿੱਚ ਕੋਈ ਫੰਕਸ਼ਨ ਕਾਲ ਜਾਂ ਚਲਾਉਂਦਾ ਨਹੀਂ ਹੈ। ਇਸ ਦੀ ਬਜਾਏ, ਅਸੀਂ LLM ਲਈ ਉਸਦੇ ਜਵਾਬਾਂ ਵਿੱਚ ਪਾਲਣ ਕਰਨ ਵਾਸਤੇ ਇੱਕ ਢਾਂਚਾ ਬਣਾਉਂਦੇ ਹਾਂ। ਫਿਰ ਅਸੀਂ ਉਹਨਾਂ ਸੰਰਚਿਤ ਜਵਾਬਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਤੈਅ ਕਰਦੇ ਹਾਂ ਕਿ ਆਪਣੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਵਿੱਚ ਕਿਹੜਾ ਫੰਕਸ਼ਨ ਚਲਾਉਣਾ ਹੈ।

![ਫੰਕਸ਼ਨ ਦਾ ਪ੍ਰਵਾਹ](../../../translated_images/pa/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

ਫਿਰ ਅਸੀਂ ਫੰਕਸ਼ਨ ਤੋਂ ਵਾਪਸ ਮਿਲੀ ਜਾਣਕਾਰੀ ਲੈ ਕੇ LLM ਨੂੰ ਭੇਜ ਸਕਦੇ ਹਾਂ। ਇਸ ਤੋਂ ਬਾਅਦ LLM ਵਰਤੋਂਕਾਰ ਦੀ ਪੁੱਛਗਿੱਛ ਦਾ ਜਵਾਬ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਵਿੱਚ ਦੇਵੇਗਾ।

## ਫੰਕਸ਼ਨ ਕਾਲਾਂ ਦੇ ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ

ਅਜਿਹੇ ਕਈ ਵੱਖ-ਵੱਖ ਵਰਤੋਂ ਦੇ ਮਾਮਲੇ ਹਨ ਜਿੱਥੇ ਫੰਕਸ਼ਨ ਕਾਲਾਂ ਤੁਹਾਡੀ ਐਪ ਨੂੰ ਬਿਹਤਰ ਬਣਾ ਸਕਦੀਆਂ ਹਨ, ਜਿਵੇਂ ਕਿ:

- **ਬਾਹਰੀ ਟੂਲ ਕਾਲ ਕਰਨਾ**. ਚੈਟਬੋਟ ਵਰਤੋਂਕਾਰਾਂ ਦੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਬਹੁਤ ਵਧੀਆ ਹੁੰਦੇ ਹਨ। ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਦੀ ਵਰਤੋਂ ਕਰਕੇ, ਚੈਟਬੋਟ ਵਰਤੋਂਕਾਰਾਂ ਦੇ ਸੁਨੇਹਿਆਂ ਦੀ ਮਦਦ ਨਾਲ ਕੁਝ ਖਾਸ ਕੰਮ ਪੂਰੇ ਕਰ ਸਕਦੇ ਹਨ। ਉਦਾਹਰਨ ਵਜੋਂ, ਕੋਈ ਵਿਦਿਆਰਥੀ ਚੈਟਬੋਟ ਨੂੰ ਕਹਿ ਸਕਦਾ ਹੈ, "ਮੇਰੇ ਅਧਿਆਪਕ ਨੂੰ ਈਮੇਲ ਭੇਜੋ ਅਤੇ ਦੱਸੋ ਕਿ ਮੈਨੂੰ ਇਸ ਵਿਸ਼ੇ ਵਿੱਚ ਹੋਰ ਮਦਦ ਚਾਹੀਦੀ ਹੈ"। ਇਸ ਨਾਲ ਇਹ ਫੰਕਸ਼ਨ ਕਾਲ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ `send_email(to: string, body: string)`

- **API ਜਾਂ ਡਾਟਾਬੇਸ ਪੁੱਛਗਿੱਛਾਂ ਬਣਾਉਣਾ**. ਵਰਤੋਂਕਾਰ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਜਾਣਕਾਰੀ ਲੱਭ ਸਕਦੇ ਹਨ, ਜਿਸਨੂੰ ਫਾਰਮੈਟ ਕੀਤੀ ਪੁੱਛਗਿੱਛ ਜਾਂ API ਬੇਨਤੀ ਵਿੱਚ ਬਦਲਿਆ ਜਾਂਦਾ ਹੈ। ਉਦਾਹਰਨ ਲਈ, ਕੋਈ ਅਧਿਆਪਕ ਪੁੱਛ ਸਕਦਾ ਹੈ, "ਕਿਹੜੇ ਵਿਦਿਆਰਥੀਆਂ ਨੇ ਪਿਛਲਾ ਅਸਾਈਨਮੈਂਟ ਪੂਰਾ ਕੀਤਾ ਹੈ?"। ਇਸ ਨਾਲ ਇਸ ਨਾਮ ਵਾਲਾ ਫੰਕਸ਼ਨ ਕਾਲ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ `get_completed(student_name: string, assignment: int, current_status: string)`

- **ਸੰਰਚਿਤ ਡਾਟਾ ਬਣਾਉਣਾ**. ਵਰਤੋਂਕਾਰ ਟੈਕਸਟ ਦੇ ਬਲਾਕ ਜਾਂ CSV ਨੂੰ ਲੈ ਕੇ ਉਸ ਵਿੱਚੋਂ ਮਹੱਤਵਪੂਰਨ ਜਾਣਕਾਰੀ ਕੱਢਣ ਲਈ LLM ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਦੇ ਹਨ। ਉਦਾਹਰਨ ਵਜੋਂ, ਕੋਈ ਵਿਦਿਆਰਥੀ ਸ਼ਾਂਤੀ ਸਮਝੌਤਿਆਂ ਬਾਰੇ ਵਿਕੀਪੀਡੀਆ ਲੇਖ ਨੂੰ AI ਫਲੈਸ਼ਕਾਰਡ ਬਣਾਉਣ ਲਈ ਬਦਲ ਸਕਦਾ ਹੈ। ਇਹ ਇਸ ਨਾਮ ਵਾਲਾ ਫੰਕਸ਼ਨ ਵਰਤ ਕੇ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## ਆਪਣੀ ਪਹਿਲੀ ਫੰਕਸ਼ਨ ਕਾਲ ਬਣਾਉਣਾ

ਫੰਕਸ਼ਨ ਕਾਲ ਬਣਾਉਣ ਦੀ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ 3 ਮੁੱਖ ਕਦਮ ਸ਼ਾਮਲ ਹਨ:

1. **ਕਾਲ ਕਰਨਾ** ਆਪਣੇ ਫੰਕਸ਼ਨਾਂ ਦੀ ਸੂਚੀ ਨਾਲ Responses API ਨੂੰ (ਟੂਲ) ਅਤੇ ਵਰਤੋਂਕਾਰ ਦਾ ਸੁਨੇਹਾ ਭੇਜਣਾ।
2. **ਪੜ੍ਹਨਾ** ਕੋਈ ਕਾਰਵਾਈ ਕਰਨ, ਜਿਵੇਂ ਕਿ ਫੰਕਸ਼ਨ ਜਾਂ API ਕਾਲ ਚਲਾਉਣ, ਲਈ ਮਾਡਲ ਦੇ ਜਵਾਬ ਨੂੰ
3. **ਕਰਨਾ** ਆਪਣੇ ਫੰਕਸ਼ਨ ਦੇ ਜਵਾਬ ਨਾਲ Responses API ਨੂੰ ਇੱਕ ਹੋਰ ਕਾਲ, ਤਾਂ ਜੋ ਉਸ ਜਾਣਕਾਰੀ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਵਰਤੋਂਕਾਰ ਲਈ ਜਵਾਬ ਬਣਾਇਆ ਜਾ ਸਕੇ।

![LLM ਦਾ ਪ੍ਰਵਾਹ](../../../translated_images/pa/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### ਕਦਮ 1 - ਸੁਨੇਹੇ ਬਣਾਉਣਾ

ਪਹਿਲਾ ਕਦਮ ਵਰਤੋਂਕਾਰ ਦਾ ਸੁਨੇਹਾ ਬਣਾਉਣਾ ਹੈ। ਇਸਨੂੰ ਟੈਕਸਟ ਇਨਪੁੱਟ ਦੇ ਮੁੱਲ ਤੋਂ ਗਤੀਸ਼ੀਲ ਤੌਰ 'ਤੇ ਲਿਆ ਜਾ ਸਕਦਾ ਹੈ ਜਾਂ ਤੁਸੀਂ ਇੱਥੇ ਕੋਈ ਮੁੱਲ ਦੇ ਸਕਦੇ ਹੋ। ਜੇ ਤੁਸੀਂ ਪਹਿਲੀ ਵਾਰ Responses API ਨਾਲ ਕੰਮ ਕਰ ਰਹੇ ਹੋ, ਤਾਂ ਸਾਨੂੰ ਇਹ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਦੀ ਲੋੜ ਹੈ `role` ਅਤੇ `content` ਸੁਨੇਹੇ ਦੀ।

ਇਹ `role` ਹੋ ਸਕਦਾ ਹੈ `system` (ਨਿਯਮ ਬਣਾਉਣਾ), `assistant` (ਮਾਡਲ ਲਈ) ਜਾਂ `user` (ਅੰਤਿਮ-ਵਰਤੋਂਕਾਰ ਲਈ)। ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਲਈ, ਅਸੀਂ ਇਸਨੂੰ `user` ਅਤੇ ਇੱਕ ਉਦਾਹਰਨ ਸਵਾਲ ਵਜੋਂ ਸੈੱਟ ਕਰਾਂਗੇ।

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

ਵੱਖ-ਵੱਖ ਭੂਮਿਕਾਵਾਂ ਦੇਣ ਨਾਲ LLM ਨੂੰ ਸਪਸ਼ਟ ਹੁੰਦਾ ਹੈ ਕਿ ਕੋਈ ਗੱਲ ਸਿਸਟਮ ਕਹਿ ਰਿਹਾ ਹੈ ਜਾਂ ਵਰਤੋਂਕਾਰ। ਇਸ ਨਾਲ ਗੱਲਬਾਤ ਦਾ ਇਤਿਹਾਸ ਬਣਾਉਣ ਵਿੱਚ ਮਦਦ ਮਿਲਦੀ ਹੈ, ਜਿਸਨੂੰ LLM ਅੱਗੇ ਵਧਾ ਸਕਦਾ ਹੈ।

### ਕਦਮ 2 - ਫੰਕਸ਼ਨ ਬਣਾਉਣਾ

ਅੱਗੇ, ਅਸੀਂ ਇੱਕ ਫੰਕਸ਼ਨ ਅਤੇ ਉਸਦੇ ਪੈਰਾਮੀਟਰ ਪਰਿਭਾਸ਼ਿਤ ਕਰਾਂਗੇ। ਇੱਥੇ ਅਸੀਂ ਸਿਰਫ਼ ਇੱਕ ਫੰਕਸ਼ਨ ਵਰਤਾਂਗੇ, ਜਿਸਦਾ ਨਾਮ ਹੈ `search_courses` ਪਰ ਤੁਸੀਂ ਕਈ ਫੰਕਸ਼ਨ ਬਣਾ ਸਕਦੇ ਹੋ।

> **ਮਹੱਤਵਪੂਰਨ** : ਫੰਕਸ਼ਨ LLM ਨੂੰ ਭੇਜੇ ਜਾਣ ਵਾਲੇ ਸਿਸਟਮ ਸੁਨੇਹੇ ਵਿੱਚ ਸ਼ਾਮਲ ਹੁੰਦੇ ਹਨ ਅਤੇ ਤੁਹਾਡੇ ਲਈ ਉਪਲਬਧ ਟੋਕਨਾਂ ਦੀ ਗਿਣਤੀ ਵਿੱਚੋਂ ਟੋਕਨ ਲੈਂਦੇ ਹਨ।

ਹੇਠਾਂ, ਅਸੀਂ ਫੰਕਸ਼ਨਾਂ ਨੂੰ ਆਈਟਮਾਂ ਦੀ ਇੱਕ ਐਰੇ ਵਜੋਂ ਬਣਾਉਂਦੇ ਹਾਂ। ਹਰ ਆਈਟਮ flat Responses API ਫਾਰਮੈਟ ਵਿੱਚ ਇੱਕ ਟੂਲ ਹੈ, ਜਿਸ ਦੀਆਂ ਪ੍ਰਾਪਰਟੀਆਂ ਹਨ `type`, `name`, `description` ਅਤੇ `parameters`:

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

ਆਓ ਹੇਠਾਂ ਹਰੇਕ ਫੰਕਸ਼ਨ ਇੰਸਟੈਂਸ ਦਾ ਹੋਰ ਵਿਸਥਾਰ ਨਾਲ ਵੇਰਵਾ ਕਰੀਏ:

- `name` - ਉਸ ਫੰਕਸ਼ਨ ਦਾ ਨਾਮ ਜਿਸਨੂੰ ਅਸੀਂ ਕਾਲ ਕਰਵਾਉਣਾ ਚਾਹੁੰਦੇ ਹਾਂ।
- `description` - ਇਹ ਇਸ ਗੱਲ ਦਾ ਵੇਰਵਾ ਹੈ ਕਿ ਫੰਕਸ਼ਨ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ। ਇੱਥੇ ਖਾਸ ਅਤੇ ਸਪਸ਼ਟ ਹੋਣਾ ਮਹੱਤਵਪੂਰਨ ਹੈ।
- `parameters` - ਉਹਨਾਂ ਮੁੱਲਾਂ ਅਤੇ ਫਾਰਮੈਟਾਂ ਦੀ ਸੂਚੀ ਜੋ ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ ਕਿ ਮਾਡਲ ਆਪਣੇ ਜਵਾਬ ਵਿੱਚ ਤਿਆਰ ਕਰੇ। ਪੈਰਾਮੀਟਰ ਐਰੇ ਵਿੱਚ ਆਈਟਮਾਂ ਹੁੰਦੀਆਂ ਹਨ ਅਤੇ ਉਹਨਾਂ ਆਈਟਮਾਂ ਦੀਆਂ ਹੇਠ ਲਿਖੀਆਂ ਪ੍ਰਾਪਰਟੀਆਂ ਹੁੰਦੀਆਂ ਹਨ:
  1.  `type` - ਪ੍ਰਾਪਰਟੀਆਂ ਦੇ ਡਾਟਾ ਦੀ ਕਿਸਮ ਜਿਸ ਵਿੱਚ ਉਹ ਸਟੋਰ ਕੀਤੇ ਜਾਣਗੇ।
  1.  `properties` - ਉਹਨਾਂ ਖਾਸ ਮੁੱਲਾਂ ਦੀ ਸੂਚੀ ਜੋ ਮਾਡਲ ਆਪਣੇ ਜਵਾਬ ਲਈ ਵਰਤੇਗਾ
      1. `name` - ਕੁੰਜੀ ਉਸ ਪ੍ਰਾਪਰਟੀ ਦਾ ਨਾਮ ਹੈ ਜਿਸਨੂੰ ਮਾਡਲ ਆਪਣੇ ਫਾਰਮੈਟ ਕੀਤੇ ਜਵਾਬ ਵਿੱਚ ਵਰਤੇਗਾ, ਉਦਾਹਰਨ ਲਈ, `product`.
      1. `type` - ਇਸ ਪ੍ਰਾਪਰਟੀ ਦੀ ਡਾਟਾ ਕਿਸਮ, ਉਦਾਹਰਨ ਲਈ, `string`.
      1. `description` - ਖਾਸ ਪ੍ਰਾਪਰਟੀ ਦਾ ਵੇਰਵਾ।

ਇੱਕ ਵਿਕਲਪਿਕ ਪ੍ਰਾਪਰਟੀ ਵੀ ਹੈ `required` - ਫੰਕਸ਼ਨ ਕਾਲ ਪੂਰੀ ਕਰਨ ਲਈ ਲੋੜੀਂਦੀ ਪ੍ਰਾਪਰਟੀ।

### ਕਦਮ 3 - ਫੰਕਸ਼ਨ ਕਾਲ ਕਰਨਾ

ਫੰਕਸ਼ਨ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਹੁਣ ਸਾਨੂੰ ਇਸਨੂੰ Responses API ਦੀ ਕਾਲ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰਨਾ ਪਵੇਗਾ। ਅਸੀਂ ਬੇਨਤੀ ਵਿੱਚ `tools` ਜੋੜ ਕੇ ਇਹ ਕਰਦੇ ਹਾਂ। ਇਸ ਮਾਮਲੇ ਵਿੱਚ `tools=functions`.

ਇਹ ਸੈੱਟ ਕਰਨ ਦਾ ਵਿਕਲਪ ਵੀ ਹੈ `tool_choice` ਨੂੰ `auto`। ਇਸਦਾ ਮਤਲਬ ਹੈ ਕਿ ਅਸੀਂ ਖੁਦ ਫੰਕਸ਼ਨ ਨਿਰਧਾਰਤ ਕਰਨ ਦੀ ਬਜਾਏ LLM ਨੂੰ ਵਰਤੋਂਕਾਰ ਦੇ ਸੁਨੇਹੇ ਦੇ ਆਧਾਰ 'ਤੇ ਇਹ ਫ਼ੈਸਲਾ ਕਰਨ ਦੇਵਾਂਗੇ ਕਿ ਕਿਹੜਾ ਫੰਕਸ਼ਨ ਕਾਲ ਕਰਨਾ ਹੈ।

ਹੇਠਾਂ ਦਿੱਤੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ `client.responses.create`ਨੂੰ ਕਾਲ ਕਰਦੇ ਹਾਂ। ਧਿਆਨ ਦਿਓ ਕਿ ਅਸੀਂ `tools=functions` ਅਤੇ `tool_choice="auto"` ਸੈੱਟ ਕਰਦੇ ਹਾਂ, ਜਿਸ ਨਾਲ LLM ਨੂੰ ਇਹ ਚੋਣ ਕਰਨ ਦਾ ਮੌਕਾ ਮਿਲਦਾ ਹੈ ਕਿ ਸਾਡੇ ਵੱਲੋਂ ਦਿੱਤੇ ਫੰਕਸ਼ਨਾਂ ਨੂੰ ਕਦੋਂ ਕਾਲ ਕਰਨਾ ਹੈ:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

ਹੁਣ ਵਾਪਸ ਆਉਣ ਵਾਲੇ ਜਵਾਬ ਵਿੱਚ ਇੱਕ `function_call` ਆਈਟਮ ਸ਼ਾਮਲ ਹੈ `response.output` ਜੋ ਕੁਝ ਇਸ ਤਰ੍ਹਾਂ ਦਿਸਦੀ ਹੈ:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

ਇੱਥੇ ਅਸੀਂ ਵੇਖ ਸਕਦੇ ਹਾਂ ਕਿ ਫੰਕਸ਼ਨ `search_courses` ਕਾਲ ਕੀਤਾ ਗਿਆ ਸੀ ਅਤੇ ਕਿਹੜੀਆਂ ਆਰਗੂਮੈਂਟਾਂ ਨਾਲ, ਜਿਵੇਂ ਕਿ JSON ਜਵਾਬ ਦੀ `arguments` ਪ੍ਰਾਪਰਟੀ ਵਿੱਚ ਦਿੱਤਾ ਗਿਆ ਹੈ।

LLM ਨੇ ਫੰਕਸ਼ਨ ਦੀਆਂ ਆਰਗੂਮੈਂਟਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਡਾਟਾ ਲੱਭਿਆ, ਜੋ ਇਸਨੇ Responses API ਕਾਲ ਵਿੱਚ ਦਿੱਤੇ ਗਏ ਮੁੱਲ ਦੇ `input` ਪੈਰਾਮੀਟਰ ਵਿੱਚੋਂ ਕੱਢਿਆ। ਹੇਠਾਂ `messages` ਮੁੱਲ ਮੁੜ ਦਿੱਤਾ ਗਿਆ ਹੈ:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

ਜਿਵੇਂ ਤੁਸੀਂ ਵੇਖ ਸਕਦੇ ਹੋ, `student`, `Azure` ਅਤੇ `beginner` ਨੂੰ `messages` ਵਿੱਚੋਂ ਕੱਢ ਕੇ ਫੰਕਸ਼ਨ ਦੇ ਇਨਪੁੱਟ ਵਜੋਂ ਸੈੱਟ ਕੀਤਾ ਗਿਆ ਸੀ। ਇਸ ਤਰ੍ਹਾਂ ਫੰਕਸ਼ਨਾਂ ਦੀ ਵਰਤੋਂ ਕਰਨਾ ਪ੍ਰੌਂਪਟ ਵਿੱਚੋਂ ਜਾਣਕਾਰੀ ਕੱਢਣ ਦਾ ਵਧੀਆ ਤਰੀਕਾ ਹੈ, ਨਾਲ ਹੀ ਇਹ LLM ਨੂੰ ਢਾਂਚਾ ਦਿੰਦਾ ਹੈ ਅਤੇ ਮੁੜ ਵਰਤੀ ਜਾ ਸਕਣ ਵਾਲੀ ਕਾਰਜਕੁਸ਼ਲਤਾ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ।

ਅੱਗੇ, ਸਾਨੂੰ ਵੇਖਣਾ ਹੈ ਕਿ ਅਸੀਂ ਇਸਨੂੰ ਆਪਣੀ ਐਪ ਵਿੱਚ ਕਿਵੇਂ ਵਰਤ ਸਕਦੇ ਹਾਂ।

## ਕਿਸੇ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਫੰਕਸ਼ਨ ਕਾਲਾਂ ਨੂੰ ਏਕੀਕ੍ਰਿਤ ਕਰਨਾ

LLM ਤੋਂ ਫਾਰਮੈਟ ਕੀਤੇ ਜਵਾਬ ਦੀ ਜਾਂਚ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਹੁਣ ਅਸੀਂ ਇਸਨੂੰ ਕਿਸੇ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਏਕੀਕ੍ਰਿਤ ਕਰ ਸਕਦੇ ਹਾਂ।

### ਪ੍ਰਵਾਹ ਦਾ ਪ੍ਰਬੰਧਨ

ਇਸਨੂੰ ਆਪਣੀ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਏਕੀਕ੍ਰਿਤ ਕਰਨ ਲਈ, ਆਓ ਇਹ ਕਦਮ ਚੁੱਕੀਏ:

1. ਪਹਿਲਾਂ, OpenAI ਸੇਵਾਵਾਂ ਨੂੰ ਕਾਲ ਕਰੀਏ ਅਤੇ ਜਵਾਬ ਵਿੱਚੋਂ ਫੰਕਸ਼ਨ ਕਾਲ ਆਈਟਮਾਂ ਕੱਢੀਏ `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. ਹੁਣ ਅਸੀਂ ਉਹ ਫੰਕਸ਼ਨ ਪਰਿਭਾਸ਼ਿਤ ਕਰਾਂਗੇ ਜੋ ਕੋਰਸਾਂ ਦੀ ਸੂਚੀ ਲੈਣ ਲਈ Microsoft Learn API ਨੂੰ ਕਾਲ ਕਰੇਗਾ:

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

   ਧਿਆਨ ਦਿਓ ਕਿ ਹੁਣ ਅਸੀਂ ਇੱਕ ਅਸਲ Python ਫੰਕਸ਼ਨ ਬਣਾਉਂਦੇ ਹਾਂ, ਜੋ `functions` ਵੇਰੀਏਬਲ ਵਿੱਚ ਦਿੱਤੇ ਫੰਕਸ਼ਨ ਨਾਵਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ। ਅਸੀਂ ਲੋੜੀਂਦਾ ਡਾਟਾ ਲੈਣ ਲਈ ਅਸਲ ਬਾਹਰੀ API ਕਾਲਾਂ ਵੀ ਕਰ ਰਹੇ ਹਾਂ। ਇਸ ਮਾਮਲੇ ਵਿੱਚ, ਅਸੀਂ ਸਿਖਲਾਈ ਮੋਡੀਊਲ ਲੱਭਣ ਲਈ Microsoft Learn API ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਾਂ।

ਠੀਕ ਹੈ, ਅਸੀਂ `functions` ਵੇਰੀਏਬਲ ਅਤੇ ਉਹਨਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦਾ Python ਫੰਕਸ਼ਨ ਬਣਾ ਲਿਆ। ਹੁਣ ਅਸੀਂ LLM ਨੂੰ ਕਿਵੇਂ ਦੱਸੀਏ ਕਿ ਇਹਨਾਂ ਦੋਵਾਂ ਨੂੰ ਆਪਸ ਵਿੱਚ ਕਿਵੇਂ ਜੋੜਨਾ ਹੈ, ਤਾਂ ਜੋ ਸਾਡਾ Python ਫੰਕਸ਼ਨ ਕਾਲ ਹੋਵੇ?

1. ਇਹ ਵੇਖਣ ਲਈ ਕਿ ਕੀ ਸਾਨੂੰ Python ਫੰਕਸ਼ਨ ਕਾਲ ਕਰਨ ਦੀ ਲੋੜ ਹੈ, ਸਾਨੂੰ LLM ਦੇ ਜਵਾਬ ਵਿੱਚ ਵੇਖਣਾ ਪਵੇਗਾ ਕਿ ਕੀ ਕੋਈ `function_call` ਆਈਟਮ ਇਸ ਵਿੱਚ ਸ਼ਾਮਲ ਹੈ ਅਤੇ ਦਰਸਾਏ ਗਏ ਫੰਕਸ਼ਨ ਨੂੰ ਕਾਲ ਕਰਨਾ ਹੈ। ਹੇਠਾਂ ਦੱਸਿਆ ਗਿਆ ਚੈਕ ਤੁਸੀਂ ਇਸ ਤਰ੍ਹਾਂ ਕਰ ਸਕਦੇ ਹੋ:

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

   ਇਹ ਤਿੰਨ ਲਾਈਨਾਂ ਫੰਕਸ਼ਨ ਦਾ ਨਾਮ ਅਤੇ ਆਰਗੂਮੈਂਟਾਂ ਕੱਢਦੀਆਂ ਹਨ ਅਤੇ ਕਾਲ ਕਰਦੀਆਂ ਹਨ:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   ਹੇਠਾਂ ਸਾਡਾ ਕੋਡ ਚਲਾਉਣ ਤੋਂ ਮਿਲਿਆ ਆਉਟਪੁੱਟ ਹੈ:

   **ਆਉਟਪੁੱਟ**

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

1. ਹੁਣ ਅਸੀਂ ਅੱਪਡੇਟ ਕੀਤਾ ਸੁਨੇਹਾ, `messages` LLM ਨੂੰ ਭੇਜਾਂਗੇ, ਤਾਂ ਜੋ API ਦੇ JSON ਫਾਰਮੈਟ ਵਾਲੇ ਜਵਾਬ ਦੀ ਬਜਾਏ ਸਾਨੂੰ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਵਿੱਚ ਜਵਾਬ ਮਿਲੇ।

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

   **ਆਉਟਪੁੱਟ**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## ਅਸਾਈਨਮੈਂਟ

Azure OpenAI Function Calling ਦੀ ਆਪਣੀ ਸਿੱਖਿਆ ਜਾਰੀ ਰੱਖਣ ਲਈ, ਤੁਸੀਂ ਇਹ ਬਣਾ ਸਕਦੇ ਹੋ:

- ਫੰਕਸ਼ਨ ਵਿੱਚ ਹੋਰ ਪੈਰਾਮੀਟਰ ਸ਼ਾਮਲ ਕਰੋ ਜੋ ਸਿਖਿਆਰਥੀਆਂ ਨੂੰ ਹੋਰ ਕੋਰਸ ਲੱਭਣ ਵਿੱਚ ਮਦਦ ਕਰ ਸਕਦੇ ਹਨ।
- ਇੱਕ ਹੋਰ ਫੰਕਸ਼ਨ ਕਾਲ ਬਣਾਓ ਜੋ ਸਿਖਿਆਰਥੀ ਤੋਂ ਹੋਰ ਜਾਣਕਾਰੀ ਲੈਂਦੀ ਹੋਵੇ, ਜਿਵੇਂ ਕਿ ਉਸਦੀ ਮਾਤ-ਭਾਸ਼ਾ
- ਜਦੋਂ ਫੰਕਸ਼ਨ ਕਾਲ ਅਤੇ/ਜਾਂ API ਕਾਲ ਕੋਈ ਢੁਕਵੇਂ ਕੋਰਸ ਵਾਪਸ ਨਾ ਕਰੇ, ਤਾਂ ਗਲਤੀ ਸੰਭਾਲਣ ਦੀ ਵਿਵਸਥਾ ਬਣਾਓ

ਸੰਕੇਤ: ਇਹ ਦੇਖਣ ਲਈ ਕਿ ਇਹ ਡਾਟਾ ਕਿੱਥੇ ਅਤੇ ਕਿਵੇਂ ਉਪਲਬਧ ਹੈ, [Learn API ਹਵਾਲਾ ਦਸਤਾਵੇਜ਼](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) ਪੰਨੇ ਦੀ ਪਾਲਣਾ ਕਰੋ।

## ਸ਼ਾਨਦਾਰ ਕੰਮ! ਆਪਣਾ ਸਫ਼ਰ ਜਾਰੀ ਰੱਖੋ

ਇਹ ਪਾਠ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਆਪਣੇ ਜਨਰੇਟਿਵ AI ਦੇ ਗਿਆਨ ਨੂੰ ਹੋਰ ਵਧਾਉਣ ਲਈ ਸਾਡਾ [ਜਨਰੇਟਿਵ AI ਸਿੱਖਣ ਸੰਗ੍ਰਹਿ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ਦੇਖੋ!

ਪਾਠ 12 'ਤੇ ਜਾਓ, ਜਿੱਥੇ ਅਸੀਂ [AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ UX ਡਿਜ਼ਾਈਨ ਕਰਨ](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst) ਬਾਰੇ ਦੇਖਾਂਗੇ!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->