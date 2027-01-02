# Integrating with function calling

[![Integrating with function calling](../../../translated_images/en/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

You've learned quite a bit in the previous lessons. However, we can improve further. For example, we can make the response format more consistent so it's easier to work with downstream. We might also want to add data from other sources to further enrich our application.

This chapter addresses the problems mentioned above.

## Introduction

This lesson will cover:

- Explaining what function calling is and its use cases.
- Creating a function call using Azure OpenAI.
- Integrating a function call into an application.

## Learning Goals

By the end of this lesson, you will be able to:

- Explain the purpose of function calling.
- Set up a function call using the Azure OpenAI Service.
- Design effective function calls for your application's use case.

## Scenario: Improving our chatbot with functions

In this lesson, we want to build a feature for our education startup that lets users use a chatbot to find technical courses. We'll recommend courses that match their skill level, current role, and technology interests.

To complete this scenario, we'll use a combination of:

- `Azure OpenAI` to create a chat experience for the user.
- `Microsoft Learn Catalog API` to help users find courses based on their requests.
- `Function Calling` to take the user's query and send it to a function to make the API request.

To get started, let's first look at why we might want to use function calling:

## Why Function Calling

Before function calling, responses from an LLM were unstructured and inconsistent. Developers had to write complex validation code to make sure they could handle every variation in a response. Users couldn't get answers to questions like "What is the current weather in Stockholm?" because models were limited to the data available when they were trained.

Function calling is a feature of the Azure OpenAI Service that addresses the following limitations:

- **Consistent response format**. If we can better control the response format, we can more easily integrate the response downstream with other systems.
- **External data**. The ability to use data from other sources in an application within a chat context.

## Illustrating the problem through a scenario

> We recommend that you use the [included notebook](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) if you want to run the scenario below. You can also just read along as we illustrate a problem that functions can help solve.

Let's look at an example that illustrates the response format problem:

Let's say we want to create a database of student data so we can recommend the right course to each student. Below are two student descriptions that contain very similar data.

1. Create a connection to our Azure OpenAI resource:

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

   Below is some Python code for configuring our connection to Azure OpenAI. Because we use the v1 endpoint, we only need to set the `api_key` and `base_url` (no `api_version` is required).

1. Create two student descriptions using variables `student_1_description` and `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   We want to send the student descriptions above to an LLM to parse the data. This data can later be used in our application and sent to an API or stored in a database.

1. Let's create two identical prompts that instruct the LLM about the information we're interested in:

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

   The prompts above instruct the LLM to extract information and return the response in JSON format.

1. After setting up the prompts and the connection to Azure OpenAI, we'll now send the prompts to the LLM using `client.responses.create`. We store the prompt in the `input` variable and assign the role to `user`. This mimics a user writing a message to a chatbot.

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

Now we can send both requests to the LLM and examine the responses we receive by retrieving them like this `openai_response1.output_text`.

1. Lastly, we can convert the response to JSON format by calling `json.loads`:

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

   Even though the prompts are the same and the descriptions are similar, we see that the values of the `Grades` property are formatted differently, as we can sometimes get the format `3.7` or `3.7 GPA` for example.

   This happens because the LLM takes unstructured data in the form of the written prompt and also returns unstructured data. We need a structured format so we know what to expect when storing or using this data.

So how do we solve the formatting problem? By using function calling, we can make sure we receive structured data. When using function calling, the LLM doesn't actually call or run any functions. Instead, we create a structure for the LLM to follow when generating its responses. We then use those structured responses to determine which function to run in our applications.

![function flow](../../../translated_images/en/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

We can then take the result returned by the function and send it back to the LLM. The LLM will then respond in natural language to answer the user's query.

## Use Cases for Function Calling

There are many different use cases where function calls can improve your app, such as:

- **Calling External Tools**. Chatbots are great at answering users' questions. With function calling, chatbots can use users' messages to complete certain tasks. For example, a student can ask the chatbot, "Send an email to my instructor saying I need more assistance with this subject." This can make a function call to `send_email(to: string, body: string)`

- **Creating API or Database Queries**. Users can find information using natural language, which can be converted into a formatted query or API request. For example, a teacher might ask, "Who are the students that completed the last assignment?" This could call a function named `get_completed(student_name: string, assignment: int, current_status: string)`

- **Creating Structured Data**. Users can provide a block of text or a CSV and use the LLM to extract important information from it. For example, a student can use a Wikipedia article about peace agreements to create AI flashcards. This can be done by using a function called `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Creating Your First Function Call

The process of creating a function call includes three main steps:

1. **Calling** the Responses API with a list of your functions (tools) and a user message.
2. **Reading** the model's response to perform an action, such as executing a function or API call.
3. **Making** another call to the Responses API with the response from your function, so that information can be used to create a response to the user.

![LLM Flow](../../../translated_images/en/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Step 1 - creating messages

The first step is to create a user message. You can assign this dynamically by taking the value of a text input, or you can assign a value here. If this is your first time working with the Responses API, we need to define the `role` and the `content` of the message.

The `role` can be either `system` (creating rules), `assistant` (the model) or `user` (the end user). For function calling, we'll assign this as `user` and provide an example question.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Assigning different roles makes it clear to the LLM whether something is being said by the system or the user. This helps build a conversation history that the LLM can build on.

### Step 2 - creating functions

Next, we'll define a function and its parameters. Here, we'll use just one function called `search_courses` but you can create multiple functions.

> **Important** : Functions are included in the system message to the LLM and count toward the number of tokens available to you.

Below, we create the functions as an array of items. Each item is a tool in the flat Responses API format, with properties `type`, `name`, `description` and `parameters`:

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

Let's describe each function instance in more detail below:

- `name` - The name of the function that we want to be called.
- `description` - A description of how the function works. Here, it's important to be specific and clear.
- `parameters` - A list of values and formats that you want the model to produce in its response. The parameters array consists of items with the following properties:
  1.  `type` - The data type in which the properties will be stored.
  1.  `properties` - A list of the specific values that the model will use in its response
      1. `name` - The key is the name of the property that the model will use in its formatted response, for example, `product`.
      1. `type` - The data type of this property, for example, `string`.
      1. `description` - A description of the specific property.

There's also an optional property `required` - a required property for the function call to be completed.

### Step 3 - making the function call

After defining a function, we need to include it in the call to the Responses API. We do this by adding `tools` to the request. In this case `tools=functions`.

There's also an option to set `tool_choice` to `auto`. This means we'll let the LLM decide which function to call based on the user message, rather than assigning one ourselves.

Here's some code below where we call `client.responses.create`. Note how we set `tools=functions` and `tool_choice="auto"` thereby giving the LLM the choice of when to call the functions we provide:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

The response now includes a `function_call` item in `response.output` that looks like this:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Here we can see which function `search_courses` was called and with what arguments, as listed in the `arguments` property in the JSON response.

The LLM was able to find the data that fit the function's arguments by extracting it from the value provided to the `input` parameter in the Responses API call. Here's a reminder of the `messages` value:

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

As you can see, `student`, `Azure` and `beginner` were extracted from `messages` and set as input to the function. Using functions this way is a great way to extract information from a prompt, provide structure to the LLM, and create reusable functionality.

Next, we need to see how we can use this in our app.

## Integrating Function Calls into an Application

After testing the formatted response from the LLM, we can now integrate it into an application.

### Managing the flow

To integrate this into our application, let's take the following steps:

1. First, let's call the OpenAI services and extract the function call items from the response `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Now we'll define the function that calls the Microsoft Learn API to get a list of courses:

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

   Note how we now create an actual Python function that maps to the function names introduced in the `functions` variable. We're also making real external API calls to fetch the data we need. In this case, we call the Microsoft Learn API to search for training modules.

Okay, so we've created `functions` variables and a corresponding Python function. How do we tell the LLM how to map the two so that our Python function gets called?

1. To determine whether we need to call a Python function, we need to look at the LLM response and see whether it contains a `function_call` item, then call the indicated function. Here's how to perform that check:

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

   These three lines ensure that we extract the function name and arguments, then make the call:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Below is the output from running our code:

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

1. Now we'll send the updated message, `messages` to the LLM so we can receive a natural-language response instead of an API JSON-formatted response.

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

To continue your learning of Azure OpenAI Function Calling, you can build:

- More parameters for the function that might help learners find more courses.
- Create another function call that takes more information from the learner, like their native language
- Create error handling when the function call and/or API call do not return any suitable courses

Hint: Follow the [Learn API reference documentation](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) page to see how and where this data is available.

## Great Work! Continue the Journey

After completing this lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue leveling up your Generative AI knowledge!

Head over to Lesson 12, where we will look at how to [design UX for AI applications](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->