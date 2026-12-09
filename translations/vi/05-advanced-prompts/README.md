# Tạo các prompt nâng cao

[![Tạo các prompt nâng cao](../../../translated_images/vi/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Hãy cùng ôn lại một số điều đã học ở chương trước:

> _Kỹ thuật_ viết prompt là quá trình **định hướng mô hình đưa ra những phản hồi phù hợp hơn** bằng cách cung cấp các chỉ dẫn hoặc ngữ cảnh hữu ích hơn.

Ngoài ra, có hai bước để viết prompt: tạo prompt bằng cách cung cấp ngữ cảnh phù hợp, và _tối ưu hóa_ prompt để dần cải thiện nó.

Đến đây, chúng ta đã hiểu cơ bản cách viết prompt, nhưng cần tìm hiểu sâu hơn. Trong chương này, bạn sẽ chuyển từ việc thử nhiều prompt khác nhau sang tìm hiểu lý do prompt này tốt hơn prompt khác. Bạn sẽ học cách tạo prompt theo một số kỹ thuật cơ bản có thể áp dụng cho mọi LLM.

## Giới thiệu

Trong chương này, chúng ta sẽ đề cập đến các chủ đề sau:

- Mở rộng kiến thức về kỹ thuật viết prompt bằng cách áp dụng các kỹ thuật khác nhau vào prompt.
- Cấu hình prompt để thay đổi đầu ra.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Áp dụng các kỹ thuật viết prompt giúp cải thiện kết quả của prompt.
- Viết prompt tạo ra kết quả đa dạng hoặc có tính xác định.

## Kỹ thuật viết prompt

Kỹ thuật viết prompt là quá trình tạo ra các prompt có thể đem lại kết quả mong muốn. Kỹ thuật viết prompt không chỉ đơn thuần là viết một prompt dạng văn bản. Đây không phải là một ngành kỹ thuật, mà đúng hơn là một tập hợp các kỹ thuật bạn có thể áp dụng để đạt được kết quả mong muốn.

### Ví dụ về prompt

Hãy xem một prompt cơ bản như sau:

> Tạo 10 câu hỏi về địa lý.

Trong prompt này, bạn thực sự đang áp dụng một tập hợp các kỹ thuật viết prompt khác nhau.

Hãy cùng phân tích.

- **Ngữ cảnh**, bạn chỉ rõ nội dung cần nói về "địa lý".
- **Giới hạn đầu ra**, bạn muốn có không quá 10 câu hỏi.

### Hạn chế của prompt đơn giản

Bạn có thể đạt hoặc không đạt được kết quả mong muốn. Bạn sẽ nhận được các câu hỏi được tạo ra, nhưng địa lý là một chủ đề lớn và có thể bạn sẽ không nhận được điều mình muốn vì những lý do sau:

- **Chủ đề rộng**, bạn không biết câu hỏi sẽ xoay quanh các quốc gia, thủ đô, sông ngòi, v.v.
- **Định dạng**, nếu bạn muốn câu hỏi được trình bày theo một cách nhất định thì sao?

Như bạn thấy, có rất nhiều điều cần cân nhắc khi tạo prompt.

Cho đến nay, chúng ta đã xem một ví dụ prompt đơn giản, nhưng AI tạo sinh có thể làm được nhiều hơn thế để hỗ trợ mọi người trong nhiều vai trò và ngành nghề. Tiếp theo, hãy cùng tìm hiểu một số kỹ thuật cơ bản.

### Các kỹ thuật viết prompt

Trước tiên, chúng ta cần hiểu rằng việc viết prompt là một thuộc tính _phát sinh_ của LLM, nghĩa là đây không phải là tính năng được tích hợp sẵn trong mô hình, mà là điều chúng ta khám phá ra khi sử dụng mô hình.

Có một số kỹ thuật cơ bản mà chúng ta có thể dùng để viết prompt cho LLM. Hãy cùng tìm hiểu.

- **Prompt zero-shot**, đây là hình thức viết prompt cơ bản nhất. Đó là một prompt duy nhất yêu cầu LLM phản hồi chỉ dựa trên dữ liệu huấn luyện của nó.
- **Prompt few-shot**, kiểu viết prompt này định hướng LLM bằng cách cung cấp một hoặc nhiều ví dụ để mô hình dựa vào đó tạo phản hồi.
- **Chuỗi suy nghĩ**, kiểu viết prompt này hướng dẫn LLM cách chia một vấn đề thành các bước.
- **Kiến thức được tạo sinh**, để cải thiện phản hồi cho một prompt, bạn có thể bổ sung các sự kiện hoặc kiến thức được tạo sinh vào prompt.
- **Từ đơn giản đến phức tạp**, giống như chuỗi suy nghĩ, kỹ thuật này chia một vấn đề thành một loạt các bước rồi yêu cầu thực hiện các bước đó theo thứ tự.
- **Tự tinh chỉnh**, kỹ thuật này yêu cầu LLM phê bình đầu ra của chính nó, sau đó yêu cầu mô hình cải thiện đầu ra.
- **Prompt gợi mở**. Mục đích ở đây là đảm bảo câu trả lời của LLM chính xác, bằng cách yêu cầu mô hình giải thích các phần khác nhau trong câu trả lời. Đây là một hình thức tự tinh chỉnh.

### Prompt zero-shot

Kiểu viết prompt này rất đơn giản, chỉ gồm một prompt duy nhất. Đây có lẽ là kỹ thuật bạn đang dùng khi bắt đầu tìm hiểu về LLM. Sau đây là một ví dụ:

- Prompt: "Đại số là gì?"
- Câu trả lời: "Đại số là một nhánh của toán học nghiên cứu các ký hiệu toán học và các quy tắc thao tác với những ký hiệu này."

### Prompt few-shot

Kiểu viết prompt này hỗ trợ mô hình bằng cách cung cấp một vài ví dụ cùng với yêu cầu. Nó gồm một prompt duy nhất với dữ liệu bổ sung dành riêng cho tác vụ. Sau đây là một ví dụ:

- Prompt: "Hãy viết một bài thơ theo phong cách của Shakespeare. Sau đây là một vài ví dụ về sonnet của Shakespeare:
  Sonnet 18: 'Ta ví em với một ngày hè nhé? Em đáng yêu hơn, dịu dàng hơn nhiều...'
  Sonnet 116: 'Đừng ngăn trở cuộc hôn nhân của hai tâm hồn chân chính. Tình yêu chẳng phải tình yêu nếu đổi thay khi thấy sự đổi thay...'
  Sonnet 132: 'Đôi mắt em, ta yêu, và chúng như thương xót ta, khi biết trái tim em dày vò ta bằng sự khinh miệt,...'
  Giờ hãy viết một bài sonnet về vẻ đẹp của mặt trăng."
- Câu trả lời: "Trên nền trời, ánh trăng dịu dàng tỏa sáng, Trong sắc bạc, rải khắp nơi vẻ duyên dáng êm đềm,..."

Ví dụ cung cấp cho LLM ngữ cảnh, định dạng hoặc phong cách của đầu ra mong muốn. Chúng giúp mô hình hiểu tác vụ cụ thể và tạo ra các phản hồi chính xác, phù hợp hơn.

### Chuỗi suy nghĩ

Chuỗi suy nghĩ là một kỹ thuật rất thú vị vì nó dẫn dắt LLM qua một loạt các bước. Ý tưởng là hướng dẫn LLM theo cách giúp mô hình hiểu cách thực hiện một việc nào đó. Hãy xem ví dụ sau, có và không có chuỗi suy nghĩ:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM trả lời là 5, nhưng kết quả này không chính xác. Đáp án đúng là 1 quả táo, theo phép tính (5 -3 -2 + 1 = 1).

Vậy làm thế nào để dạy LLM thực hiện việc này chính xác?

Hãy thử dùng chuỗi suy nghĩ. Áp dụng chuỗi suy nghĩ nghĩa là:

1. Đưa cho LLM một ví dụ tương tự.
1. Trình bày phép tính và cách tính đúng.
1. Cung cấp prompt ban đầu.

Cách làm như sau:

- Prompt: "Lisa có 7 quả táo, vứt đi 1 quả, cho Bart 4 quả và Bart trả lại một quả:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice có 5 quả táo, vứt đi 3 quả, cho Bob 2 quả và Bob trả lại một quả, Alice còn bao nhiêu quả táo?"
  Đáp án: 1

Hãy lưu ý rằng prompt của chúng ta dài hơn đáng kể vì có thêm một ví dụ, một phép tính, rồi đến prompt ban đầu, và chúng ta đã tìm ra đáp án đúng là 1.

Như bạn thấy, chuỗi suy nghĩ là một kỹ thuật rất mạnh mẽ.

### Kiến thức được tạo sinh

Nhiều khi bạn muốn tạo prompt bằng dữ liệu của chính công ty mình. Bạn muốn một phần của prompt lấy từ công ty, còn phần kia là prompt thực tế mà bạn quan tâm.

Ví dụ, nếu bạn làm trong lĩnh vực bảo hiểm, prompt của bạn có thể trông như sau:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Ở trên, bạn có thể thấy prompt được tạo bằng một mẫu. Trong mẫu có một số biến, được biểu thị bằng `{{variable}}`, sẽ được thay thế bằng các giá trị thực tế lấy từ API của công ty.

Sau đây là ví dụ về prompt sau khi các biến được thay thế bằng nội dung từ công ty của bạn:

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

Chạy prompt này qua LLM sẽ tạo ra phản hồi như sau:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Như bạn thấy, phản hồi còn đề xuất cả bảo hiểm nhân thọ, điều không nên có. Kết quả này cho thấy chúng ta cần tối ưu hóa prompt bằng cách diễn đạt rõ hơn những gì được phép. Sau một vài lần _thử và sai_, chúng ta có được prompt sau:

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

Hãy lưu ý rằng việc thêm _loại_ và _chi phí_, đồng thời sử dụng từ khóa _giới hạn_, giúp LLM hiểu được điều chúng ta muốn.

Giờ đây, chúng ta nhận được phản hồi sau:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Mục đích của ví dụ này là cho thấy rằng dù chúng ta đang dùng một kỹ thuật cơ bản như _kiến thức được tạo sinh_, trong hầu hết trường hợp, chúng ta vẫn cần tối ưu hóa prompt để đạt được kết quả mong muốn.

### Từ đơn giản đến phức tạp

Ý tưởng của cách viết prompt từ đơn giản đến phức tạp là chia một vấn đề lớn thành các vấn đề nhỏ hơn. Nhờ đó, bạn giúp định hướng LLM cách "chinh phục" vấn đề lớn. Một ví dụ hay có thể là khoa học dữ liệu, nơi bạn có thể yêu cầu LLM chia vấn đề như sau:

> Prompt: Làm thế nào để thực hiện khoa học dữ liệu trong 5 bước?

Trợ lý AI của bạn sẽ trả lời:

1. Thu thập dữ liệu
1. Làm sạch dữ liệu
1. Phân tích dữ liệu
1. Vẽ biểu đồ dữ liệu
1. Trình bày dữ liệu

### Tự tinh chỉnh, phê bình kết quả

Với AI tạo sinh và LLM, bạn không thể tin tưởng đầu ra mà cần kiểm tra lại. Xét cho cùng, LLM chỉ trình bày điều có khả năng là nội dung tiếp theo, chứ không phải điều chính xác. Vì vậy, một ý tưởng hay là yêu cầu LLM tự phê bình, đưa chúng ta đến kỹ thuật tự tinh chỉnh.

Cách thức hoạt động là thực hiện các bước sau:

1. Prompt ban đầu yêu cầu LLM giải quyết một vấn đề
1. LLM trả lời
1. Bạn phê bình câu trả lời và yêu cầu AI cải thiện
1. LLM trả lời lần nữa, lần này cân nhắc ý kiến phê bình và đề xuất các giải pháp mà nó nghĩ ra

Bạn có thể lặp lại quá trình này bao nhiêu lần tùy thích.

Sau đây là ví dụ sử dụng kỹ thuật này:

> Prompt: "Tạo một Web API Python với các route products và customers"

Câu trả lời của AI:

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

> Prompt: đề xuất 3 cải tiến cho đoạn mã trên

Câu trả lời của AI:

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

Như bạn thấy, phản hồi AI ở trên đã cải thiện đoạn mã được đề xuất đầu tiên nhờ việc phê bình câu trả lời ban đầu.

### Prompt gợi mở

Prompt gợi mở là một kỹ thuật tương tự như tự tinh chỉnh, nhưng tập trung hơn vào việc yêu cầu LLM giải thích chính nó. Mục tiêu là giảm sự thiếu nhất quán trong đầu ra của LLM để đảm bảo mô hình đưa ra đáp án đúng. Quy trình thực hiện như sau:

1. Yêu cầu LLM trả lời một câu hỏi
1. Với mỗi phần trong câu trả lời, yêu cầu LLM giải thích sâu hơn.
1. Nếu có điểm không nhất quán, hãy loại bỏ những phần không nhất quán đó.

Lặp lại bước 2 và 3 cho đến khi bạn xem xét hết tất cả các phần và hài lòng với câu trả lời.

Sau đây là một prompt ví dụ:

> prompt: Làm thế nào để tạo kế hoạch ứng phó khủng hoảng nhằm giảm thiểu tác động của đại dịch trong 5 bước?
> Câu trả lời của LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

Mô hình đã xác định 5 bước, nhưng liệu chúng ta có thể biết điều này có chính xác không? Hãy yêu cầu LLM giải thích từng bước:

> prompt: Giải thích chi tiết hơn bước đầu tiên, những rủi ro cụ thể của một đại dịch là gì?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Đến đây, chúng ta muốn chắc chắn rằng LLM chính xác, vì vậy hãy yêu cầu mô hình giải thích chi tiết hơn rủi ro đầu tiên và hy vọng rằng nội dung nhất quán với câu trả lời ở trên:

> prompt: Trong một đại dịch, rủi ro lớn nhất là gì và tại sao?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Hai rủi ro lớn nhất trong một đại dịch là gì?

```text
The two biggest risks are loss of life and loss of business.
```

Đến đây, câu trả lời của LLM nhất quán và nêu "sinh mạng" và "kinh doanh" là hai rủi ro lớn nhất. Giờ chúng ta có thể tiếp tục bước tiếp theo với sự tự tin tương đối. Tuy nhiên, không nên mù quáng tin tưởng LLM; chúng ta luôn phải kiểm tra đầu ra.

## Thay đổi đầu ra

LLM vốn có tính không xác định, nghĩa là mỗi lần chạy cùng một prompt, bạn sẽ nhận được kết quả khác nhau. Chẳng hạn, hãy thử prompt sau:

> "Tạo mã cho một Web API Python"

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

Chạy lại cùng prompt sẽ tạo ra phản hồi hơi khác:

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

> Vậy đầu ra đa dạng có phải là vấn đề không?

Còn tùy vào việc bạn đang cố làm gì. Nếu muốn một phản hồi cụ thể thì đó là vấn đề. Nếu bạn chấp nhận đầu ra đa dạng như "Tạo bất kỳ 3 câu hỏi nào về địa lý", thì đó không phải vấn đề.

### Sử dụng temperature để thay đổi đầu ra

Được rồi, chúng ta đã quyết định muốn giới hạn đầu ra để kết quả dễ dự đoán hơn, tức là có tính xác định hơn. Vậy làm thế nào?

Temperature là một giá trị nằm trong khoảng từ 0 đến 1, trong đó 0 có tính xác định cao nhất và 1 cho kết quả đa dạng nhất. Giá trị mặc định là 0.7. Hãy xem điều gì xảy ra khi chạy hai lần cùng một prompt với temperature được đặt thành 0.1:

> "Tạo mã cho một Web API Python"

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

Chạy lại prompt sẽ cho chúng ta kết quả sau:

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

Hai đầu ra này chỉ khác nhau một chút. Lần này hãy làm ngược lại, đặt temperature thành 0.9:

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

và lần thử thứ hai với giá trị temperature là 0.9:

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

Như bạn thấy, các kết quả đa dạng hơn nhiều.

> Lưu ý, bạn có thể thay đổi thêm nhiều tham số để thay đổi đầu ra, chẳng hạn như top-k, top-p, repetition penalty, length penalty và diversity penalty, nhưng những tham số này nằm ngoài phạm vi của chương trình học này.

## Các phương pháp hay

Có nhiều phương pháp bạn có thể áp dụng để thử đạt được điều mình muốn. Bạn sẽ tìm ra phong cách riêng khi ngày càng sử dụng kỹ thuật prompting nhiều hơn.

Ngoài các kỹ thuật chúng ta đã tìm hiểu, có một số phương pháp hay cần cân nhắc khi prompting một LLM.

Sau đây là một số phương pháp hay cần cân nhắc:

- **Nêu rõ ngữ cảnh**. Ngữ cảnh rất quan trọng; bạn nêu cụ thể càng nhiều thông tin như lĩnh vực, chủ đề, v.v. thì kết quả càng tốt.
- Giới hạn đầu ra. Nếu muốn có số lượng mục hoặc độ dài cụ thể, hãy nêu rõ.
- **Nêu rõ cả điều bạn muốn và cách bạn muốn thực hiện**. Hãy nhớ đề cập cả điều bạn muốn lẫn cách bạn muốn thực hiện, ví dụ: "Tạo một Web API bằng Python với các route products và customers, chia thành 3 tệp".
- **Sử dụng mẫu**. Thông thường, bạn sẽ muốn bổ sung dữ liệu từ công ty vào prompt của mình. Hãy dùng mẫu để làm việc này. Mẫu có thể chứa các biến mà bạn thay thế bằng dữ liệu thực tế.
- **Viết đúng chính tả**. LLM có thể cung cấp cho bạn câu trả lời đúng, nhưng nếu bạn viết đúng chính tả, bạn sẽ nhận được câu trả lời tốt hơn.

## Bài tập

Từ thư mục gốc của kho lưu trữ, hãy cài đặt các phần phụ thuộc cho bài tập Flask và lời giải tham khảo.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Chạy chương trình khởi đầu từ thư mục gốc của kho lưu trữ.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Đây là đoạn mã Python minh họa cách xây dựng một API đơn giản bằng Flask:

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

Sử dụng một trợ lý AI như GitHub Copilot hoặc ChatGPT và áp dụng kỹ thuật "tự tinh chỉnh" (self-refine) để cải thiện mã.

## Lời giải

Hãy thử giải bài tập bằng cách thêm các prompt phù hợp vào mã.

> [!TIP]
> Hãy viết prompt yêu cầu cải thiện; nên giới hạn số lượng cải tiến. Bạn cũng có thể yêu cầu cải thiện theo một khía cạnh nhất định, chẳng hạn như kiến trúc, hiệu năng, bảo mật, v.v.

[Lời giải](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Sau khi dừng máy chủ khởi đầu, hãy chạy lời giải bằng cùng môi trường Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Kiểm tra kiến thức

Tại sao tôi nên sử dụng prompting theo chuỗi suy luận? Hãy đưa ra cho tôi 1 câu trả lời đúng và 2 câu trả lời sai.

1. Để dạy LLM cách giải quyết một vấn đề.
1. B, Để dạy LLM tìm lỗi trong mã.
1. C, Để hướng dẫn LLM đưa ra các giải pháp khác nhau.

A: 1, vì chuỗi suy luận là cách cho LLM thấy cách giải quyết một vấn đề bằng cách cung cấp cho nó một loạt các bước, cùng những vấn đề tương tự và cách giải quyết chúng.

## 🚀 Thử thách

Bạn vừa sử dụng kỹ thuật tự tinh chỉnh trong bài tập. Hãy chọn bất kỳ chương trình nào bạn đã xây dựng và cân nhắc những cải tiến bạn muốn áp dụng cho chương trình đó. Sau đó, hãy sử dụng kỹ thuật tự tinh chỉnh để áp dụng những thay đổi đã đề xuất. Bạn nghĩ kết quả tốt hơn hay tệ hơn?

## Làm tốt lắm! Tiếp tục học hỏi

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập học tập về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) của chúng tôi để tiếp tục nâng cao kiến thức về AI tạo sinh!

Hãy chuyển đến Bài học 6, nơi chúng ta sẽ áp dụng kiến thức về Kỹ thuật Prompt bằng cách [xây dựng các ứng dụng tạo văn bản](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->