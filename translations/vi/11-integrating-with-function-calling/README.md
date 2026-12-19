# Tích hợp với tính năng gọi hàm

[![Tích hợp với tính năng gọi hàm](../../../translated_images/vi/11-lesson-banner.d78860d3e1f041e2.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/DgUdCLX8qYQ?si=f1ouQU5HQx6F8Gl2)

Trong các bài học trước, bạn đã học được khá nhiều điều. Tuy nhiên, chúng ta vẫn có thể cải thiện thêm. Một số vấn đề có thể giải quyết là làm thế nào để có định dạng phản hồi nhất quán hơn, giúp dễ xử lý phản hồi ở các bước tiếp theo. Ngoài ra, chúng ta có thể muốn bổ sung dữ liệu từ các nguồn khác để làm phong phú hơn ứng dụng của mình.

Chương này sẽ giải quyết những vấn đề đã đề cập ở trên.

## Giới thiệu

Bài học này sẽ trình bày:

- Giải thích tính năng gọi hàm là gì và các trường hợp sử dụng.
- Tạo lệnh gọi hàm bằng Azure OpenAI.
- Cách tích hợp lệnh gọi hàm vào ứng dụng.

## Mục tiêu học tập

Đến cuối bài học này, bạn sẽ có thể:

- Giải thích mục đích của việc sử dụng tính năng gọi hàm.
- Thiết lập tính năng gọi hàm bằng Azure OpenAI Service.
- Thiết kế các lệnh gọi hàm hiệu quả cho trường hợp sử dụng của ứng dụng.

## Tình huống: Cải thiện chatbot bằng các hàm

Trong bài học này, chúng ta muốn xây dựng một tính năng cho công ty khởi nghiệp giáo dục, cho phép người dùng sử dụng chatbot để tìm các khóa học kỹ thuật. Chúng ta sẽ đề xuất những khóa học phù hợp với trình độ kỹ năng, vai trò hiện tại và công nghệ mà họ quan tâm.

Để hoàn thành tình huống này, chúng ta sẽ kết hợp:

- `Azure OpenAI` để tạo trải nghiệm trò chuyện cho người dùng.
- `Microsoft Learn Catalog API` để giúp người dùng tìm khóa học dựa trên yêu cầu của họ.
- `Function Calling` để lấy truy vấn của người dùng và gửi đến một hàm nhằm thực hiện yêu cầu API.

Để bắt đầu, hãy tìm hiểu lý do ngay từ đầu chúng ta muốn sử dụng tính năng gọi hàm:

## Tại sao nên dùng tính năng gọi hàm

Trước khi có tính năng gọi hàm, phản hồi từ LLM không có cấu trúc và thiếu nhất quán. Nhà phát triển phải viết mã xác thực phức tạp để đảm bảo có thể xử lý mọi biến thể của phản hồi. Người dùng không thể nhận được câu trả lời cho những câu hỏi như "Thời tiết hiện tại ở Stockholm thế nào?". Đó là vì các mô hình bị giới hạn trong phạm vi thời điểm dữ liệu được dùng để huấn luyện.

Function Calling là một tính năng của Azure OpenAI Service giúp khắc phục những hạn chế sau:

- **Định dạng phản hồi nhất quán**. Nếu kiểm soát định dạng phản hồi tốt hơn, chúng ta có thể tích hợp phản hồi vào các hệ thống khác ở bước tiếp theo dễ dàng hơn.
- **Dữ liệu bên ngoài**. Khả năng sử dụng dữ liệu từ các nguồn khác của ứng dụng trong ngữ cảnh trò chuyện.

## Minh họa vấn đề qua một tình huống

> Chúng tôi khuyên bạn nên sử dụng [sổ tay đi kèm](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) nếu muốn chạy tình huống dưới đây. Bạn cũng có thể chỉ đọc theo khi chúng tôi minh họa một vấn đề mà các hàm có thể giúp giải quyết.

Hãy xem ví dụ minh họa vấn đề về định dạng phản hồi:

Giả sử chúng ta muốn tạo cơ sở dữ liệu về sinh viên để có thể đề xuất khóa học phù hợp cho họ. Dưới đây là hai mô tả về sinh viên có dữ liệu rất giống nhau.

1. Tạo kết nối đến tài nguyên Azure OpenAI của chúng ta:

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

   Dưới đây là một đoạn mã Python để cấu hình kết nối với Azure OpenAI. Vì chúng ta sử dụng điểm cuối v1, nên chỉ cần thiết lập `api_key` và `base_url` (không `api_version` là bắt buộc).

1. Tạo hai mô tả sinh viên bằng các biến `student_1_description` và `student_2_description`.

   ```python
   student_1_description="Emily Johnson is a sophomore majoring in computer science at Duke University. She has a 3.7 GPA. Emily is an active member of the university's Chess Club and Debate Team. She hopes to pursue a career in software engineering after graduating."

   student_2_description = "Michael Lee is a sophomore majoring in computer science at Stanford University. He has a 3.8 GPA. Michael is known for his programming skills and is an active member of the university's Robotics Club. He hopes to pursue a career in artificial intelligence after finishing his studies."
   ```

   Chúng ta muốn gửi các mô tả sinh viên ở trên đến LLM để phân tích dữ liệu. Sau đó, dữ liệu này có thể được sử dụng trong ứng dụng và gửi đến API hoặc lưu trữ trong cơ sở dữ liệu.

1. Hãy tạo hai lời nhắc giống hệt nhau, trong đó hướng dẫn LLM về thông tin chúng ta quan tâm:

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

   Các lời nhắc trên hướng dẫn LLM trích xuất thông tin và trả về phản hồi ở định dạng JSON.

1. Sau khi thiết lập lời nhắc và kết nối với Azure OpenAI, giờ chúng ta sẽ gửi lời nhắc đến LLM bằng cách sử dụng `client.responses.create`. Chúng ta lưu lời nhắc vào biến `input` và gán vai trò cho `user`. Việc này mô phỏng một tin nhắn do người dùng gửi cho chatbot.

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

Giờ chúng ta có thể gửi cả hai yêu cầu đến LLM và xem xét phản hồi nhận được bằng cách tìm như sau `openai_response1.output_text`.

1. Cuối cùng, chúng ta có thể chuyển đổi phản hồi sang định dạng JSON bằng cách gọi `json.loads`:

   ```python
   # Loading the response as a JSON object
   json_response1 = json.loads(openai_response1.output_text)
   json_response1
   ```

   Phản hồi 1:

   ```json
   {
     "name": "Emily Johnson",
     "major": "computer science",
     "school": "Duke University",
     "grades": "3.7",
     "club": "Chess Club"
   }
   ```

   Phản hồi 2:

   ```json
   {
     "name": "Michael Lee",
     "major": "computer science",
     "school": "Stanford University",
     "grades": "3.8 GPA",
     "club": "Robotics Club"
   }
   ```

   Mặc dù các lời nhắc giống nhau và mô tả cũng tương tự, chúng ta thấy các giá trị của thuộc tính `Grades` được định dạng khác nhau, vì đôi khi chúng ta có thể nhận được định dạng `3.7` hoặc `3.7 GPA` chẳng hạn.

   Kết quả này là do LLM nhận dữ liệu phi cấu trúc dưới dạng lời nhắc bằng văn bản và cũng trả về dữ liệu phi cấu trúc. Chúng ta cần có định dạng có cấu trúc để biết điều gì sẽ nhận được khi lưu trữ hoặc sử dụng dữ liệu này

Vậy làm thế nào để giải quyết vấn đề định dạng? Bằng cách sử dụng tính năng gọi hàm, chúng ta có thể đảm bảo nhận lại dữ liệu có cấu trúc. Khi sử dụng tính năng gọi hàm, LLM không thực sự gọi hay chạy bất kỳ hàm nào. Thay vào đó, chúng ta tạo một cấu trúc để LLM tuân theo khi phản hồi. Sau đó, chúng ta sử dụng những phản hồi có cấu trúc đó để xác định hàm cần chạy trong ứng dụng.

![luồng hàm](../../../translated_images/vi/Function-Flow.083875364af4f4bb.webp?WT.mc_id=academic-105485-koreyst)

Sau đó, chúng ta có thể lấy nội dung hàm trả về và gửi lại cho LLM. Khi đó, LLM sẽ phản hồi bằng ngôn ngữ tự nhiên để trả lời truy vấn của người dùng.

## Các trường hợp sử dụng lệnh gọi hàm

Có nhiều trường hợp sử dụng khác nhau mà lệnh gọi hàm có thể cải thiện ứng dụng của bạn, chẳng hạn như:

- **Gọi công cụ bên ngoài**. Chatbot rất hữu ích trong việc trả lời câu hỏi của người dùng. Bằng cách sử dụng tính năng gọi hàm, chatbot có thể dùng tin nhắn của người dùng để thực hiện một số tác vụ nhất định. Ví dụ: sinh viên có thể yêu cầu chatbot: "Gửi email cho giảng viên của tôi để nói rằng tôi cần được hỗ trợ thêm về môn học này". Yêu cầu này có thể gọi một hàm để `send_email(to: string, body: string)`

- **Tạo truy vấn API hoặc cơ sở dữ liệu**. Người dùng có thể tìm thông tin bằng ngôn ngữ tự nhiên, rồi chuyển đổi thành truy vấn hoặc yêu cầu API có định dạng. Ví dụ, giáo viên có thể yêu cầu "Những học sinh nào đã hoàn thành bài tập gần nhất?", từ đó gọi một hàm có tên `get_completed(student_name: string, assignment: int, current_status: string)`

- **Tạo dữ liệu có cấu trúc**. Người dùng có thể đưa vào một đoạn văn bản hoặc tệp CSV và dùng LLM để trích xuất thông tin quan trọng. Ví dụ, sinh viên có thể chuyển một bài viết trên Wikipedia về các hiệp định hòa bình thành thẻ ghi nhớ AI. Việc này có thể được thực hiện bằng một hàm có tên `get_important_facts(agreement_name: string, date_signed: string, parties_involved: list)`

## Tạo lệnh gọi hàm đầu tiên

Quy trình tạo lệnh gọi hàm gồm 3 bước chính:

1. **Gọi** Responses API với danh sách các hàm của bạn (công cụ) và tin nhắn của người dùng.
2. **Đọc** phản hồi của mô hình để thực hiện một hành động, chẳng hạn như chạy một hàm hoặc gọi API.
3. **Thực hiện** một lệnh gọi khác đến Responses API với phản hồi từ hàm của bạn để sử dụng thông tin đó tạo phản hồi cho người dùng.

![Luồng LLM](../../../translated_images/vi/LLM-Flow.3285ed8caf4796d7.webp?WT.mc_id=academic-105485-koreyst)

### Bước 1 - tạo tin nhắn

Bước đầu tiên là tạo tin nhắn người dùng. Bạn có thể gán nội dung này một cách linh hoạt bằng cách lấy giá trị từ trường nhập văn bản, hoặc gán một giá trị ở đây. Nếu đây là lần đầu bạn làm việc với Responses API, chúng ta cần xác định `role` và `content` của tin nhắn.

Vai trò `role` có thể là `system` (đặt ra quy tắc cho), `assistant` (mô hình) hoặc `user` (người dùng cuối). Với tính năng gọi hàm, chúng ta sẽ gán giá trị này là `user` và một câu hỏi ví dụ.

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Việc gán các vai trò khác nhau giúp LLM phân biệt lời của hệ thống với lời của người dùng, từ đó xây dựng lịch sử hội thoại để LLM dựa vào.

### Bước 2 - tạo các hàm

Tiếp theo, chúng ta sẽ xác định một hàm và các tham số của hàm đó. Ở đây, chúng ta chỉ dùng một hàm có tên `search_courses` nhưng bạn có thể tạo nhiều hàm.

> **Quan trọng** : Các hàm được đưa vào thông điệp hệ thống gửi cho LLM và sẽ chiếm một phần số token khả dụng của bạn.

Dưới đây, chúng ta tạo các hàm dưới dạng một mảng các mục. Mỗi mục là một công cụ ở định dạng phẳng của Responses API, với các thuộc tính `type`, `name`, `description` và `parameters`:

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

Hãy mô tả chi tiết hơn từng thực thể hàm bên dưới:

- `name` - Tên của hàm mà chúng ta muốn được gọi.
- `description` - Mô tả cách hàm hoạt động. Ở đây, điều quan trọng là mô tả phải cụ thể và rõ ràng.
- `parameters` - Danh sách các giá trị và định dạng mà bạn muốn mô hình tạo ra trong phản hồi. Mảng tham số gồm các mục có những thuộc tính sau:
  1.  `type` - Kiểu dữ liệu dùng để lưu trữ các thuộc tính.
  1.  `properties` - Danh sách các giá trị cụ thể mà mô hình sẽ dùng cho phản hồi.
      1. `name` - Khóa là tên thuộc tính mà mô hình sẽ dùng trong phản hồi được định dạng, ví dụ: `product`.
      1. `type` - Kiểu dữ liệu của thuộc tính này, ví dụ: `string`.
      1. `description` - Mô tả về thuộc tính cụ thể.

Ngoài ra còn có một thuộc tính không bắt buộc `required` - thuộc tính bắt buộc để hoàn tất lệnh gọi hàm.

### Bước 3 - Thực hiện lệnh gọi hàm

Sau khi xác định một hàm, giờ chúng ta cần đưa hàm đó vào lệnh gọi Responses API. Chúng ta thực hiện việc này bằng cách thêm `tools` vào yêu cầu. Trong trường hợp này `tools=functions`.

Ngoài ra, bạn có thể đặt `tool_choice` thành `auto`. Điều này có nghĩa là chúng ta sẽ để LLM quyết định hàm nào cần được gọi dựa trên tin nhắn của người dùng, thay vì tự chỉ định hàm.

Dưới đây là một đoạn mã gọi `client.responses.create`, lưu ý cách chúng ta thiết lập `tools=functions` và `tool_choice="auto"` để LLM có thể lựa chọn thời điểm gọi các hàm mà chúng ta cung cấp:

```python
response = client.responses.create(model=deployment,
                                        input=messages,
                                        tools=functions,
                                        tool_choice="auto",
                                        store=False)

print(response.output)
```

Phản hồi trả về lúc này bao gồm một mục `function_call` trong `response.output` có dạng như sau:

```json
{
  "type": "function_call",
  "name": "search_courses",
  "call_id": "call_abc123",
  "arguments": "{\n  \"role\": \"student\",\n  \"product\": \"Azure\",\n  \"level\": \"beginner\"\n}"
}
```

Ở đây, chúng ta có thể thấy hàm `search_courses` đã được gọi cùng với các đối số nào, như được liệt kê trong thuộc tính `arguments` của phản hồi JSON.

LLM đã xác định được dữ liệu phù hợp với các đối số của hàm bằng cách trích xuất từ giá trị được cung cấp cho tham số `input` trong lệnh gọi Responses API. Dưới đây là phần nhắc lại giá trị `messages` :

```python
messages= [ {"role": "user", "content": "Find me a good course for a beginner student to learn Azure."} ]
```

Như bạn có thể thấy, `student`, `Azure` và `beginner` đã được trích xuất từ `messages` và đặt làm đầu vào cho hàm. Sử dụng hàm theo cách này là một phương pháp tuyệt vời để trích xuất thông tin từ lời nhắc, đồng thời cung cấp cấu trúc cho LLM và tạo khả năng tái sử dụng chức năng.

Tiếp theo, chúng ta cần xem cách sử dụng tính năng này trong ứng dụng.

## Tích hợp lệnh gọi hàm vào ứng dụng

Sau khi kiểm thử phản hồi có định dạng từ LLM, giờ chúng ta có thể tích hợp tính năng này vào một ứng dụng.

### Quản lý luồng

Để tích hợp tính năng này vào ứng dụng, hãy thực hiện các bước sau:

1. Trước tiên, hãy gọi các dịch vụ OpenAI và trích xuất các mục gọi hàm từ phản hồi `output`.

   ```python
   response_items = response.output
   tool_calls = [item for item in response_items if item.type == "function_call"]
   ```

1. Bây giờ, chúng ta sẽ định nghĩa hàm gọi Microsoft Learn API để lấy danh sách các khóa học:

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

   Lưu ý rằng giờ đây chúng ta tạo một hàm Python thực sự tương ứng với các tên hàm được giới thiệu trong biến `functions` . Chúng ta cũng thực hiện các lệnh gọi API bên ngoài thực tế để lấy dữ liệu cần thiết. Trong trường hợp này, chúng ta truy vấn Microsoft Learn API để tìm kiếm các mô-đun đào tạo.

Được rồi, chúng ta đã tạo các biến `functions` và một hàm Python tương ứng; làm thế nào để cho LLM biết cách ánh xạ hai thứ này với nhau để hàm Python được gọi?

1. Để xác định xem có cần gọi hàm Python hay không, chúng ta cần xem phản hồi của LLM và kiểm tra xem có mục `function_call` hay không, rồi gọi hàm được chỉ định. Dưới đây là cách thực hiện bước kiểm tra đó:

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

   Ba dòng này đảm bảo chúng ta trích xuất tên hàm, các đối số và thực hiện lệnh gọi:

   ```python
   function_to_call = available_functions[function_name]

   function_args = json.loads(tool_call.arguments)
   function_response = function_to_call(**function_args)
   ```

   Dưới đây là kết quả khi chạy mã của chúng ta:

   **Kết quả**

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

1. Bây giờ, chúng ta sẽ gửi tin nhắn đã cập nhật, `messages` đến LLM để nhận phản hồi bằng ngôn ngữ tự nhiên thay vì phản hồi ở định dạng JSON của API.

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

   **Kết quả**

   ```text
   I found some good courses for beginner students to learn Azure:

   1. [Describe concepts of cryptography](https://learn.microsoft.com/training/modules/describe-concepts-of-cryptography/?WT.mc_id=api_CatalogApi)
   2. [Introduction to audio classification with TensorFlow](https://learn.microsoft.com/training/modules/intro-audio-classification-tensorflow/?WT.mc_id=api_CatalogApi)
   3. [Design a Performant Data Model in Azure SQL Database with Azure Data Studio](https://learn.microsoft.com/training/modules/design-a-data-model-with-ads/?WT.mc_id=api_CatalogApi)
   4. [Getting started with the Microsoft Cloud Adoption Framework for Azure](https://learn.microsoft.com/training/modules/cloud-adoption-framework-getting-started/?WT.mc_id=api_CatalogApi)
   5. [Set up the Rust development environment](https://learn.microsoft.com/training/modules/rust-set-up-environment/?WT.mc_id=api_CatalogApi)

   You can click on the links to access the courses.
   ```

## Bài tập

Để tiếp tục tìm hiểu về Azure OpenAI Function Calling, bạn có thể xây dựng:

- Thêm tham số cho hàm để giúp người học tìm được nhiều khóa học hơn.
- Tạo một lệnh gọi hàm khác để thu thập thêm thông tin từ người học, chẳng hạn như ngôn ngữ mẹ đẻ của họ
- Tạo cơ chế xử lý lỗi khi lệnh gọi hàm và/hoặc lệnh gọi API không trả về khóa học phù hợp nào

Gợi ý: Hãy xem [tài liệu tham khảo Learn API](https://learn.microsoft.com/training/support/catalog-api-developer-reference?WT.mc_id=academic-105485-koreyst) để biết dữ liệu này có ở đâu và cách truy cập.

## Làm tốt lắm! Tiếp tục hành trình

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập kiến thức về Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về Generative AI của bạn!

Hãy đến Bài học 12, nơi chúng ta sẽ tìm hiểu cách [thiết kế UX cho các ứng dụng AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->