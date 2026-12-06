# How to combine wit function calling

[![How to combine wit function calling](../../../translated_images/pcm/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

You don learn some level for inside di previous lessons. But we fit still make am beta. Some tins wey we fit do na how to get response format wey go dey steady so e go easy to work with response later. Also, we fit wan add data from oda sources to make our application dey more correct.

Di problems we talk about for top na wetin dis chapter wan solve.

## Introduction

Dis lesson go cover:

- Explain wetin function calling be and how e fit take work.
- How to create function call wit Azure OpenAI.
- How to join function call inside application.

## Wetin you go learn

By di end of dis lesson, you go fit:

- Explain why e dey important to use function calling.
- Arrange Function Call wit Azure OpenAI Service.
- Design correct function calls for your application use case.

## Scenario: Make our chatbot beta wit functions

For dis lesson, we wan build beta feature for our education startup wey go allow users use chatbot find technical courses. We go recommend courses wey match their skill level, current role and technology dem like.

To complete dis scenario, we go use tori of:

- `Azure OpenAI` to build chat experience for user.
- `Microsoft Learn Catalog API` to help users locate courses based on wetin dem ask.
- `Function Calling` to carry user query and send am go function to make API request.

To start, mek we look why we go want use function calling for first:

## Why Function Calling

Before we get function calling, responses from LLM no be straight and e no dey constant. Developers gats write strong validation code to fit handle each kind response. Users no fit get answer like "Wetyn be current weather for Stockholm?". Na because models limited to time data dem train am.

Function Calling na feature for Azure OpenAI Service wey help solve dis kain wahala:

- **Consistent response format**. If we fit control response format well, e go easy to join response later to oda systems.
- **External data**. Fit use data from oda places for application inside chat context.

## Explain di wahala wit example

> We recommend make you use di [included notebook](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) if you wan run di scenario wey dey below. You fit just read too as we dey try show where functions fit help solve di wahala.

Mek we check example wey show di problem with response format:

Make we talk say we wan create database of student data so we fit show dem correct course. Below we get two descriptions of students wey almost dey same for di data dem carry.

1. Create connection to our Azure OpenAI resource:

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

   Below na some Python code wey configure our connection to Azure OpenAI. Because we use v1 endpoint, we just need to set di `api_key` and `base_url` (no need `api_version`).

1. Create two student descriptions using variables `student_1_description` and `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   We wan send di student descriptions go LLM to parse di data. Dis data fit later use for our app, dem fit send am API or store am inside database.

1. Make two identical prompts wey go tell LLM wetin info we want:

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

   Di prompts above dey tell LLM make e extract info and return response for JSON format.

1. After we don setup di prompts and connection to Azure OpenAI, we go send prompts go LLM with `client.responses.create`. We put prompt inside `input` variable and assign role to `user`. Dis one mean say na like message from user wey dey write for chatbot.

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

Now we fit send both requests go LLM and check how response be by finding am like dis `openai_response1.output_text`.

1. Last last, we fit turn response to JSON format by calling `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Response 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Response 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Even though di prompts na same and descriptions dey close, we dey see values of `Grades` property wey get different format, sometimes e fit be `3.7` or `3.7 GPA` for example.

   Di result na because LLM dey take unstructured data as wetin di prompt write and e also dey return unstructured data. We need make e get structured format so we go sabi wetin to expect when we go store or use di data.

So how we fit solve di formatting issue? With function calling, we fit make sure say we dey get structured data back. When you use function calling, LLM no really dey call or run any functions. Na we dey create structure wey LLM go follow for hin response. We go then use those structured responses to sabi which function to run inside our applications.

![function flow](../../../translated_images/pcm/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

We fit carry wetin function return come send am back to LLM. LLM go answer user query with natural language.

## Use Cases for funcion calls

Plenty use cases dey wey function calls fit help improve your app like:

- **Calling External Tools**. Chatbots dey sharp for answer user questions. With function calling, chatbots fit use user messages to run some tasks. For example, student fit ask chatbot "Send email to my instructor say I need more help with this subject". Dis one fit call function called `send_email(to: string, body: string)`

- **Create API or Database Queries**. Users fit find info using natural language wey fit turn to formatted query or API request. Example na teacher wey dey ask "Who be di students wey finish last assignment" wey fit call function `get_completed(student_name: string, assignment: int, current_status: string)`

- **Creating Structured Data**. Users fit carry text or CSV and use LLM to extract important info. For example, student fit convert Wikipedia article about peace agreements to create AI flashcards. Dis one fit do wit function `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## How to create your first function call

Di process of create function call get 3 main steps:

1. **Calling** Responses API wit list of your functions (tools) and user message.
2. **Read** di model response to run action e.g. execute function or API Call.
3. **Make** another call to Responses API with response from your function to use dat info create response for user.

![LLM Flow](../../../translated_images/pcm/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Step 1 - create messages

First step na to create user message. You fit assign am dynamically by use text input or assign value here. If na your first time you dey work wit Responses API, you gats define `role` and `content` for message.

`role` fit be either `system` (make rules), `assistant` (model) or `user` (end user). For function calling, we go put am as `user` with example question.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

By assign different roles, e go clear for LLM if na system dey talk or user, e dey help build conversation history wey LLM fit build on top.

### Step 2 - create functions

Next, make we define function and parameters. We go use single function wey dem call `search_courses` but you fit create many.

> **Important** : Functions go dey inside system message to LLM and dem go take part for tokens wey you get.

Below, we create functions as array of items. Each item na tool for flat Responses API format, with properties `type`, `name`, `description` and `parameters`:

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

Make we talk about each function more:

- `name` - Name of function we wan make call.
- `description` - Description of how function dey work. Make e clear and specific.
- `parameters` - List of values and formats wey you want model to use for response. Parameters array get these properties:
  1.  `type` - Data type properties go store.
  1.  `properties` - List of specific values model go use for response
      1 `name` - Key be name of property model go use for formatted response, e.g. `product`.
      1 `type` - Data type of property, e.g. `string`.
      1 `description` - Description of specific property.

Optional property dey: `required` - means property dey required for function call to complete.

### Step 3 - Make function call

After we define function, we gats add am for call to Responses API. We add `tools` to request. For dis case `tools=functions`.

You fit set `tool_choice` to `auto`. Dis one mean say LLM go decide which function to call based on user message instead of us do am.

Below na code wey call `client.responses.create`, note how we set `tools=functions` and `tool_choice="auto"` and give LLM chance to choose when to call functions:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Response wey dey now get `function_call` inside `response.output` wey look like dis:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

We fit see how function `search_courses` get called and with arguments as per `arguments` property inside JSON response.

Na so LLM take find data to fit function arguments as e dey extract from value wey dem give for `input` parameter inside Responses API call. Below be reminder of `messages` value:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

As you fit see, `student`, `Azure` and `beginner` extracted from `messages` and set as input to function. Use functions like dis na beta way to take extract info from prompt and also put structure to LLM for reuse.

Next, make we see how we go use dis one for our app.

## How to join Function Calls inside Application

After we don test di formatted response from LLM, we fit now join am inside application.

### How to manage di flow

To join am inside application, mek we do di following:

1. First, make call to OpenAI services and extract function call items from response `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Now we define function wey go call Microsoft Learn API to get list of courses:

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

   See how we create real Python function wey map to function names inside `functions` variable. We dey make real external API calls to fetch data. For this time, we dey call Microsoft Learn API to find training modules.

Ok, we don create `functions` variables and Python function, how we fit tell LLM how to join these two so Python function go run?

1. To check if we need call Python function, we go look inside LLM response to see if `function_call` item dey. Then we go call function wey dem talk about. See how you fit run dis check below:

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

   Dis line three make sure say we extract function name, arguments and make call:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Below na output from our code run:

   **Output**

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

1. Now we go send updated message, `messages` to LLM so we fit get natural language response instead of API JSON formatted response.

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

   **Output**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Assignment

To continue your learning of Azure OpenAI Function Calling you fit build:

- More parameters of the function we fit help learners find more courses.
- Create another function call we go take more info from the learner like their native language
- Create error handling wen the function call and/or API call no return any correct courses

Hint: Follow the [Learn API reference documentation](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) page to see how and where dis data dey available.

## Great Work! Continue the Journey

After you don finish dis lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue to improve your Generative AI knowledge!

Go Lesson 12, where we go check how to [design UX for AI applications](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->