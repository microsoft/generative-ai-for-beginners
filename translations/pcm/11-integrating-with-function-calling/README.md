# Integrating with function calling

[![Integrating with function calling](../../../translated_images/pcm/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

You don learn plenty things for the lessons wey don pass. But we fit still improve am. Some things we fit handle na how to get response format wey dey consistent, so e go easy to use the response later. We fit also want add data from other sources to make our application better.

Na these problems wey we mention above this chapter wan solve.

## Introduction

This lesson go cover:

- Explain wetin function calling be and wetin people dey use am do.
- How to create function call with Azure OpenAI.
- How to add function call inside application.

## Learning Goals

By the time you finish this lesson, you go fit:

- Explain why people dey use function calling.
- Set up Function Call with Azure OpenAI Service.
- Design effective function calls for the way your application go use am.

## Scenario: Make our chatbot better with functions

For this lesson, we wan build feature for our education startup wey go let users use chatbot find technical courses. We go recommend courses wey match their skill level, current role, and the technology wey dem dey interested in.

To complete this scenario, we go use these together:

- `Azure OpenAI` to create chat experience for the user.
- `Microsoft Learn Catalog API` to help users find courses based on wetin the user request.
- `Function Calling` to take the user's query and send am to function wey go make the API request.

To start, make we look why we go wan use function calling for the first place:

## Why We Dey Use Function Calling

Before function calling, responses from LLM no get structured format and dem no dey consistent. Developers need to write complex validation code to make sure say dem fit handle every different kind of response. Users no fit get answers like "Wetin be the current weather for Stockholm?" Na because models dey limited to the time wey dem train the data reach.

Function Calling na feature for Azure OpenAI Service wey dey solve these limitations:

- **Response format wey dey consistent**. If we fit control the response format better, we go fit integrate the response with other systems more easily later.
- **External data**. Ability to use data from other sources for application inside chat context.

## Show the problem with one scenario

> We recommend make you use the [notebook wey dey inside](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) if you wan run the scenario below. You fit also just follow along as we dey show one problem wey functions fit help solve.

Make we look the example wey dey show the problem with response format:

Make we say we wan create database of student data so we fit suggest the correct course for dem. Below, we get two descriptions of students wey almost get the same kind of data.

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

   Below na some Python code to set up our connection to Azure OpenAI. Because we dey use the v1 endpoint, na only to set the `api_key` and `base_url` (no `api_version` need).

1. Create two student descriptions with variables `student_1_description` and `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   We wan send the student descriptions above to LLM to parse the data. We fit use this data later inside our application, send am to API, or store am inside database.

1. Make we create two identical prompts wey tell the LLM wetin information we dey interested in:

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

   The prompts above tell the LLM to extract information and return the response for JSON format.

1. After we set up the prompts and connection to Azure OpenAI, we go now send the prompts to the LLM by using `client.responses.create`We store the prompt inside the `input` variable and assign the role to `user`This one dey act like message wey user write to chatbot.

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

Now we fit send both requests to the LLM and check the response we receive by finding am like this `openai_response1.output_text`.

1. Last, we fit convert the response to JSON format by calling `json.loads`:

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

   Even though the prompts dey the same and the descriptions dey similar, we see say values for the `Grades` property dey formatted differently, because sometimes we fit get the format `3.7` or `3.7 GPA` as example.

   This result happen because the LLM dey take unstructured data wey dey inside the written prompt and e dey return unstructured data too. We need structured format so we go know wetin to expect when we dey store or use this data

So how we go solve the formatting problem? If we use function calling, we fit make sure say the data we receive back get structure. When we dey use function calling, the LLM no really call or run any function. Instead, we create structure wey the LLM go follow for im responses. Then we use those structured responses to know the function wey we go run for our applications.

![function flow](../../../translated_images/pcm/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Then we fit take wetin the function return and send am back to the LLM. The LLM go then use natural language answer the user's query.

## Use Cases for Function Calls

Function calls fit improve your app for plenty different use cases, like:

- **Call External Tools**. Chatbots dey good at answering users' questions. When we use function calling, chatbots fit use messages from users to do certain tasks. For example, student fit ask chatbot, "Send email to my instructor say I need more help with this subject". This one fit make function call to `send_email(to: string, body: string)`

- **Create API or Database Queries**. Users fit find information with natural language, wey go turn into formatted query or API request. For example, teacher fit ask, "Who be the students wey complete the last assignment?" and e fit call function wey dem name `get_completed(student_name: string, assignment: int, current_status: string)`

- **Create Structured Data**. Users fit take block of text or CSV and use the LLM to extract important information from am. For example, student fit change Wikipedia article about peace agreements into AI flashcards. Dem fit do this by using function wey dem call `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Create Your First Function Call

To create function call, you go follow 3 main steps:

1. **Call** the Responses API with list of your functions (tools) and user message.
2. **Read** the model's response to do something, like run function or API Call.
3. **Make** another call to Responses API with the response from your function, so you fit use that information create response for the user.

![LLM Flow](../../../translated_images/pcm/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Step 1 - create messages

The first step na to create user message. You fit set am dynamically by taking the value from text input, or you fit put value here. If na your first time wey you dey work with Responses API, we need to define the `role` and the `content` of the message.

The `role` fit be either `system` (to create rules for), `assistant` (the model) or `user` (the end user). For function calling, we go set am as `user` and sample question.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

When you assign different roles, e make am clear to the LLM whether na the system dey talk or na the user. This one dey help build conversation history wey the LLM fit continue from.

### Step 2 - create functions

Next, we go define function and the parameters for that function. We go use just one function here wey dem call `search_courses` but you fit create plenty functions.

> **Important** : Functions dey inside the system message wey go to the LLM, and dem go count among the tokens wey you fit use.

Below, we create the functions as array of items. Each item na tool for the flat Responses API format, with properties `type`, `name`, `description` and `parameters`:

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

Make we explain each function instance with more detail below:

- `name` - The name of the function wey we wan make dem call.
- `description` - This one describe how the function dey work. E important to explain am clearly and specifically.
- `parameters` - List of values and format wey you want the model to produce for im response. The parameters array get items, and each item get these properties:
  1.  `type` - The data type wey the properties go store as.
  1.  `properties` - List of the specific values wey the model go use for im response
      1. `name` - The key na the name of the property wey the model go use for im formatted response, for example, `product`.
      1. `type` - The data type for this property, for example, `string`.
      1. `description` - Description of the specific property.

Another property wey optional na `required` - property wey dey required before the function call fit complete.

### Step 3 - Make the function call

After we define function, we need include am for the call to Responses API. We go do this by adding `tools` to the request. For this case `tools=functions`.

We fit also choose to set `tool_choice` to `auto`. This one mean say we go allow the LLM decide which function e suppose call based on the user message, instead of choosing am ourselves.

Here get some code below wey we use to call `client.responses.create`, notice how we set `tools=functions` and `tool_choice="auto"` so we give the LLM chance to choose when e go call the functions we provide:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

The response wey come back now get one `function_call` item inside `response.output` wey look like this:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Here we fit see how dem call the function `search_courses` and the arguments dem use, as e dey listed for the `arguments` property inside the JSON response.

The LLM manage to find the data wey match the function arguments by extracting am from the value wey dem provide to the `input` parameter for the Responses API call. Below na reminder of the `messages` value:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

As you fit see, `student`, `Azure` and `beginner` come from `messages` and dem set am as input for the function. To use functions this way na good method to extract information from prompt, give the LLM structure, and create functionality wey we fit reuse.

Next, we need see how we fit use this inside our app.

## Integrate Function Calls into Application

After we don test the formatted response from the LLM, we fit now integrate am inside application.

### Manage the flow

To integrate this inside our application, make we follow these steps:

1. First, make we call the OpenAI services and extract the function call items from the response `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Now we go define the function wey go call Microsoft Learn API to get list of courses:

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

   Notice say we don now create real Python function wey match the function names we introduce for the `functions` variable. We dey also make real external API calls to fetch the data we need. For this case, we dey use Microsoft Learn API to search for training modules.

Okay, so we don create `functions` variables and one matching Python function. How we go tell the LLM how to connect these two together, so e go call our Python function?

1. To check whether we need call Python function, we need look inside the LLM response and see whether e get `function_call` item, then call the function wey dem point to. Na so you fit do the check we mention below:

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

   These three lines make sure say we extract the function name and arguments, then make the call:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Below na the output from when we run our code:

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

1. Now we go send the updated message, `messages` to the LLM so we fit receive response for natural language instead of API JSON formatted response.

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

To continue to learn about Azure OpenAI Function Calling, you fit build:

- More parameters for the function wey fit help learners find more courses.
- Create another function call wey go ask the learner for more information, like their native language
- Set up error handling if the function call and/or API call no return any suitable courses

Hint: Follow the [Learn API reference documentation](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) page to see how and where this data dey available.

## Great work! Continue the journey

After you finish this lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue to improve your Generative AI knowledge!

Go to Lesson 12, where we go look at how to [design UX for AI applications](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->