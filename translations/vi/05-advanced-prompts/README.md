# Tạo lời nhắc nâng cao

[![Tạo lời nhắc nâng cao](../../../translated_images/vi/05-lesson-banner.522610fd4a2cd82d.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/BAjzkaCdRok?si=NmUIyRf7-cDgbjtt)

Hãy cùng ôn lại một số kiến thức từ chương trước:

> Kỹ thuật _thiết kế lời nhắc_ là quá trình chúng ta **định hướng mô hình đưa ra những phản hồi phù hợp hơn** bằng cách cung cấp hướng dẫn hoặc ngữ cảnh hữu ích hơn.

Ngoài ra, có hai bước để viết lời nhắc: xây dựng lời nhắc bằng cách cung cấp ngữ cảnh phù hợp, và _tối ưu hóa_, để cải thiện lời nhắc dần dần.

Đến đây, chúng ta đã hiểu một số điều cơ bản về cách viết lời nhắc, nhưng cần tìm hiểu sâu hơn. Trong chương này, bạn sẽ chuyển từ việc thử nhiều lời nhắc khác nhau sang hiểu lý do lời nhắc này tốt hơn lời nhắc kia. Bạn sẽ học cách xây dựng lời nhắc theo một số kỹ thuật cơ bản có thể áp dụng cho mọi LLM.

## Giới thiệu

Trong chương này, chúng ta sẽ đề cập đến các chủ đề sau:

- Mở rộng kiến thức về kỹ thuật thiết kế lời nhắc bằng cách áp dụng các kỹ thuật khác nhau cho lời nhắc của bạn.
- Cấu hình lời nhắc để thay đổi đầu ra.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Áp dụng các kỹ thuật thiết kế lời nhắc giúp cải thiện kết quả từ lời nhắc của bạn.
- Thực hiện cách đặt lời nhắc tạo ra kết quả đa dạng hoặc có tính xác định.

## Kỹ thuật thiết kế lời nhắc

Kỹ thuật thiết kế lời nhắc là quá trình tạo ra lời nhắc cho kết quả mong muốn. Kỹ thuật thiết kế lời nhắc không chỉ đơn thuần là viết một lời nhắc dạng văn bản. Đây không phải là một lĩnh vực kỹ thuật, mà đúng hơn là một tập hợp các kỹ thuật bạn có thể áp dụng để đạt được kết quả mong muốn.

### Ví dụ về một lời nhắc

Hãy xem một lời nhắc cơ bản như sau:

> Tạo 10 câu hỏi về địa lý.

Trong lời nhắc này, thực ra bạn đang áp dụng nhiều kỹ thuật đặt lời nhắc khác nhau.

Hãy cùng phân tích nhé.

- **Ngữ cảnh**, bạn chỉ rõ chủ đề là “địa lý”.
- **Giới hạn đầu ra**, bạn muốn có tối đa 10 câu hỏi.

### Hạn chế của cách đặt lời nhắc đơn giản

Bạn có thể nhận được hoặc không nhận được kết quả mong muốn. Bạn sẽ nhận được các câu hỏi, nhưng địa lý là một chủ đề rộng và có thể kết quả không như ý vì những lý do sau:

- **Chủ đề rộng**, bạn không biết các câu hỏi sẽ xoay quanh quốc gia, thủ đô, sông ngòi, v.v.
- **Định dạng**, nếu bạn muốn các câu hỏi được định dạng theo một cách nhất định thì sao?

Như bạn thấy, có rất nhiều điều cần cân nhắc khi tạo lời nhắc.

Đến nay, chúng ta đã xem một ví dụ về lời nhắc đơn giản, nhưng AI tạo sinh có thể làm được nhiều hơn thế để hỗ trợ mọi người trong nhiều vai trò và ngành nghề. Tiếp theo, hãy cùng khám phá một số kỹ thuật cơ bản.

### Các kỹ thuật đặt lời nhắc

Trước tiên, chúng ta cần hiểu rằng việc đặt lời nhắc là một _đặc tính mới nổi_ của LLM, nghĩa là đây không phải là tính năng được tích hợp sẵn trong mô hình mà là điều chúng ta khám phá ra khi sử dụng mô hình.

Có một số kỹ thuật cơ bản mà chúng ta có thể dùng để đặt lời nhắc cho LLM. Hãy cùng tìm hiểu.

- **Đặt lời nhắc zero-shot**, đây là hình thức đặt lời nhắc cơ bản nhất. Đó là một lời nhắc duy nhất yêu cầu LLM phản hồi chỉ dựa trên dữ liệu huấn luyện của nó.
- **Đặt lời nhắc few-shot**, kiểu đặt lời nhắc này hướng dẫn LLM bằng cách cung cấp một hoặc nhiều ví dụ để mô hình dựa vào đó tạo phản hồi.
- **Chuỗi suy nghĩ**, kiểu đặt lời nhắc này chỉ cho LLM cách chia một vấn đề thành nhiều bước.
- **Tri thức được tạo**, để cải thiện phản hồi từ lời nhắc, bạn có thể bổ sung các dữ kiện hoặc tri thức được tạo vào lời nhắc.
- **Từ ít đến nhiều**, giống như chuỗi suy nghĩ, kỹ thuật này chia một vấn đề thành một chuỗi các bước, rồi yêu cầu thực hiện các bước đó theo thứ tự.
- **Tự tinh chỉnh**, kỹ thuật này yêu cầu phê bình đầu ra của LLM rồi yêu cầu mô hình cải thiện đầu ra.
- **Đặt lời nhắc maieutic**. Ở đây, mục tiêu là đảm bảo câu trả lời của LLM chính xác bằng cách yêu cầu mô hình giải thích nhiều phần khác nhau trong câu trả lời. Đây là một hình thức tự tinh chỉnh.

### Đặt lời nhắc zero-shot

Kiểu đặt lời nhắc này rất đơn giản, chỉ gồm một lời nhắc. Có lẽ đây là kỹ thuật bạn đang dùng khi bắt đầu tìm hiểu về LLM. Sau đây là một ví dụ:

- Lời nhắc: “Đại số là gì?”
- Câu trả lời: “Đại số là một nhánh toán học nghiên cứu các ký hiệu toán học và quy tắc thao tác với những ký hiệu này.”

### Đặt lời nhắc few-shot

Kiểu đặt lời nhắc này hỗ trợ mô hình bằng cách cung cấp một vài ví dụ cùng với yêu cầu. Nó gồm một lời nhắc duy nhất và dữ liệu bổ sung dành riêng cho tác vụ. Sau đây là một ví dụ:

- Lời nhắc: “Hãy viết một bài thơ theo phong cách Shakespeare. Sau đây là một vài ví dụ về thơ sonnet của Shakespeare:
  Sonnet 18: ‘Ta có thể ví em với một ngày hè chăng? Em đáng yêu hơn và dịu dàng hơn…’
  Sonnet 116: ‘Đừng để những tâm hồn chân thành kết duyên bị ngăn trở. Tình yêu chẳng phải tình yêu nếu đổi thay khi thấy đổi thay…’
  Sonnet 132: ‘Ta yêu đôi mắt em, và chúng, như thể thương xót ta, hiểu rằng trái tim em làm ta đau khổ bằng sự hờ hững…’
  Giờ hãy viết một bài sonnet về vẻ đẹp của mặt trăng.”
- Câu trả lời: “Trên cao, ánh trăng dịu dàng tỏa sáng, Ánh bạc nhẹ nhàng phủ xuống muôn nơi…”

Các ví dụ cung cấp cho LLM ngữ cảnh, định dạng hoặc phong cách của đầu ra mong muốn. Chúng giúp mô hình hiểu tác vụ cụ thể và tạo ra phản hồi chính xác, phù hợp hơn.

### Chuỗi suy nghĩ

Chuỗi suy nghĩ là một kỹ thuật rất thú vị vì nó dẫn dắt LLM qua một chuỗi các bước. Ý tưởng là hướng dẫn LLM theo cách giúp nó hiểu cách thực hiện một việc nào đó. Hãy xem ví dụ sau, có và không có chuỗi suy nghĩ:

    - Prompt: "Alice has 5 apples, throws 3 apples, gives 2 to Bob and Bob gives one back, how many apples does Alice have?"
    - Answer: 5

LLM trả lời là 5, nhưng kết quả này không chính xác. Theo phép tính, đáp án đúng là 1 quả táo (5 -3 -2 + 1 = 1).

Vậy làm thế nào để dạy LLM thực hiện việc này chính xác?

Hãy thử dùng chuỗi suy nghĩ. Áp dụng chuỗi suy nghĩ nghĩa là:

1. Đưa cho LLM một ví dụ tương tự.
1. Trình bày phép tính và cách tính cho chính xác.
1. Cung cấp lời nhắc ban đầu.

Cách thực hiện như sau:

- Lời nhắc: “Lisa có 7 quả táo, vứt đi 1 quả, cho Bart 4 quả và Bart trả lại một quả:
  7 -1 = 6
  6 -4 = 2
  2 +1 = 3  
  Alice có 5 quả táo, vứt đi 3 quả, cho Bob 2 quả và Bob trả lại một quả. Alice còn bao nhiêu quả táo?”
  Câu trả lời: 1

Hãy lưu ý rằng lời nhắc của chúng ta dài hơn đáng kể vì có thêm một ví dụ, một phép tính, rồi đến lời nhắc ban đầu; nhờ vậy, chúng ta có được đáp án chính xác là 1.

Như bạn thấy, chuỗi suy nghĩ là một kỹ thuật rất mạnh mẽ.

### Tri thức được tạo

Nhiều khi, khi muốn xây dựng lời nhắc, bạn sẽ muốn sử dụng dữ liệu của chính công ty mình. Bạn muốn một phần của lời nhắc lấy từ công ty, còn phần kia là lời nhắc thực tế mà bạn quan tâm.

Ví dụ, nếu hoạt động trong lĩnh vực bảo hiểm, lời nhắc của bạn có thể trông như sau:

```text
{{company}}: {{company_name}}
{{products}}:
{{products_list}}
Please suggest an insurance given the following budget and requirements:
Budget: {{budget}}
Requirements: {{requirements}}
```

Ở trên, bạn thấy lời nhắc được xây dựng bằng cách sử dụng một mẫu. Trong mẫu có một số biến, được ký hiệu bằng `{{variable}}`, sẽ được thay thế bằng các giá trị thực tế lấy từ API của công ty.

Sau đây là ví dụ về lời nhắc sau khi các biến được thay bằng nội dung từ công ty bạn:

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

Chạy lời nhắc này qua LLM sẽ tạo ra phản hồi như sau:

```output
Given the budget and requirements, we suggest the following insurance package from ACME Insurance:
- Car, cheap, 500 USD
- Home, cheap, 600 USD
- Life, cheap, 100 USD
Total cost: $1,200 USD
```

Như bạn thấy, kết quả cũng đề xuất bảo hiểm nhân thọ, dù không nên như vậy. Kết quả này cho thấy chúng ta cần tối ưu hóa lời nhắc bằng cách diễn đạt rõ hơn những gì được phép. Sau một vài lần _thử và sai_, chúng ta có được lời nhắc sau:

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

Hãy lưu ý rằng việc thêm _loại_ và _chi phí_ cũng như sử dụng từ khóa _hạn chế_ giúp LLM hiểu điều chúng ta muốn.

Giờ đây, chúng ta nhận được phản hồi sau:

```output
Given the budget and requirements, we suggest the Car, Cheap insurance product which costs 500 USD per month.
```

Mục đích của ví dụ này là cho thấy rằng dù đang sử dụng một kỹ thuật cơ bản như _tri thức được tạo_, thì trong hầu hết trường hợp, chúng ta vẫn cần tối ưu hóa lời nhắc để đạt được kết quả mong muốn.

### Từ ít đến nhiều

Ý tưởng của cách đặt lời nhắc từ ít đến nhiều là chia một vấn đề lớn thành các vấn đề nhỏ hơn. Nhờ vậy, bạn giúp hướng dẫn LLM cách “chinh phục” vấn đề lớn. Một ví dụ phù hợp có thể là khoa học dữ liệu, trong đó bạn yêu cầu LLM chia một vấn đề thành các phần như sau:

> Lời nhắc: Làm thế nào để thực hiện khoa học dữ liệu trong 5 bước?

Trợ lý AI của bạn sẽ trả lời:

1. Thu thập dữ liệu
1. Làm sạch dữ liệu
1. Phân tích dữ liệu
1. Vẽ biểu đồ dữ liệu
1. Trình bày dữ liệu

### Tự tinh chỉnh, phê bình kết quả

Với AI tạo sinh và LLM, bạn không thể tin tưởng đầu ra một cách tuyệt đối. Bạn cần kiểm chứng nó. Xét cho cùng, LLM chỉ đưa ra điều có khả năng là câu tiếp theo nhất, chứ không phải điều chính xác. Vì vậy, bạn nên yêu cầu LLM tự phê bình; từ đó dẫn đến kỹ thuật tự tinh chỉnh.

Cách thực hiện là làm theo các bước sau:

1. Đưa ra lời nhắc ban đầu yêu cầu LLM giải quyết vấn đề
1. LLM trả lời
1. Bạn phê bình câu trả lời và yêu cầu AI cải thiện
1. LLM trả lời lần nữa, lần này cân nhắc phần phê bình và đề xuất các giải pháp mà nó đưa ra

Bạn có thể lặp lại quy trình này bao nhiêu lần tùy ý.

Sau đây là ví dụ sử dụng kỹ thuật này:

> Lời nhắc: “Tạo một Web API bằng Python với các tuyến products và customers”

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

> Lời nhắc: đề xuất 3 cải tiến cho đoạn mã ở trên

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

Như bạn thấy, phản hồi AI ở trên đã cải thiện đoạn mã được đề xuất ban đầu nhờ việc phê bình câu trả lời thứ nhất.

### Đặt lời nhắc maieutic

Đặt lời nhắc maieutic là kỹ thuật tương tự như tự tinh chỉnh, nhưng tập trung nhiều hơn vào việc yêu cầu LLM tự giải thích. Mục tiêu là giảm sự thiếu nhất quán trong đầu ra của LLM để đảm bảo mô hình đưa ra đáp án chính xác. Quy trình cần thực hiện là:

1. Yêu cầu LLM trả lời một câu hỏi
1. Với mỗi phần trong câu trả lời, yêu cầu LLM giải thích sâu hơn.
1. Nếu có điểm không nhất quán, hãy loại bỏ những phần đó.

Lặp lại bước 2 và 3 cho đến khi xem xét hết các phần và bạn hài lòng với câu trả lời.

Sau đây là một lời nhắc ví dụ:

> lời nhắc: Làm thế nào để tạo kế hoạch ứng phó khủng hoảng nhằm giảm thiểu đại dịch trong 5 bước?
> câu trả lời của LLM:

```text
1. Identify the risks
1. Identify the stakeholders
1. Identify the resources
1. Identify the actions
1. Identify the communication channels
```

LLM đã xác định 5 bước, nhưng liệu chúng ta có thể xác định xem điều này có chính xác không? Hãy yêu cầu LLM giải thích từng bước:

> lời nhắc: Hãy giải thích chi tiết hơn bước đầu tiên; những rủi ro cụ thể của đại dịch là gì?

```text
The risks are the following:

- Loss of life
- Loss of business
- Loss of reputation
- Loss of customers
- Loss of employees
```

Lúc này, chúng ta cần đảm bảo LLM chính xác, nên yêu cầu mô hình giải thích chi tiết hơn về rủi ro đầu tiên và hy vọng phần này nhất quán với câu trả lời ở trên:

> lời nhắc: Trong một đại dịch, rủi ro lớn nhất là gì và tại sao?

```text
The biggest risk is loss of life because it's the most important thing to protect.
```

> Hai rủi ro lớn nhất trong một đại dịch là gì?

```text
The two biggest risks are loss of life and loss of business.
```

Lúc này, LLM trả lời nhất quán và nêu “sinh mạng” và “kinh doanh” là hai rủi ro hàng đầu. Giờ đây, chúng ta có thể tiếp tục bước tiếp theo với mức độ tin tưởng khá cao. Tuy nhiên, không nên mù quáng tin vào LLM; chúng ta luôn cần kiểm chứng đầu ra.

## Thay đổi đầu ra

LLM vốn không mang tính xác định, nghĩa là mỗi lần chạy cùng một lời nhắc, bạn sẽ nhận được kết quả khác nhau. Ví dụ, hãy thử lời nhắc sau:

> “Tạo mã cho một Web API bằng Python”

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

Chạy lại cùng lời nhắc sẽ tạo ra một phản hồi hơi khác:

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

> Vậy đầu ra thay đổi có phải là vấn đề không?

Điều đó tùy thuộc vào việc bạn muốn làm. Nếu muốn một phản hồi cụ thể thì đây là vấn đề. Nếu bạn chấp nhận đầu ra đa dạng, chẳng hạn như “Tạo bất kỳ 3 câu hỏi nào về địa lý”, thì đây không phải là vấn đề.

### Dùng temperature để thay đổi đầu ra

Được rồi, chúng ta đã quyết định muốn giới hạn đầu ra để kết quả dễ dự đoán hơn, tức là có tính xác định hơn. Làm thế nào để thực hiện?

Temperature là một giá trị từ 0 đến 1, trong đó 0 có tính xác định cao nhất còn 1 tạo ra kết quả đa dạng nhất. Giá trị mặc định là 0.7. Hãy xem điều gì xảy ra khi chạy cùng một lời nhắc hai lần với temperature được đặt thành 0.1:

> “Tạo mã cho một Web API bằng Python”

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

Chạy lại lời nhắc sẽ cho chúng ta kết quả này:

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

Hai đầu ra này chỉ khác nhau một chút. Lần này, hãy làm ngược lại và đặt temperature thành 0.9:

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

Như bạn thấy, kết quả khác nhau rất nhiều.

> Lưu ý rằng còn có những tham số khác bạn có thể thay đổi để tạo ra đầu ra đa dạng, chẳng hạn như top-k, top-p, repetition penalty, length penalty và diversity penalty, nhưng những tham số này nằm ngoài phạm vi của chương trình học này.

## Các phương pháp hay nhất

Có nhiều cách bạn có thể áp dụng để thử đạt được điều mình muốn. Khi ngày càng quen với việc viết prompt, bạn sẽ tìm ra phong cách riêng của mình.

Ngoài những kỹ thuật chúng ta đã tìm hiểu, còn có một số cách làm tốt cần lưu ý khi viết prompt cho LLM.

Dưới đây là một số cách làm tốt cần lưu ý:

- **Nêu rõ bối cảnh**. Bối cảnh rất quan trọng. Bạn càng nêu rõ các thông tin như lĩnh vực, chủ đề, v.v. thì càng tốt.
- Giới hạn đầu ra. Nếu bạn muốn có một số lượng mục hoặc độ dài cụ thể, hãy nêu rõ điều đó.
- **Nêu rõ cả nội dung lẫn cách thức**. Hãy nhớ đề cập cả điều bạn muốn và cách bạn muốn thực hiện. Ví dụ: "Tạo một Python Web API với các route products và customers, chia thành 3 tệp".
- **Sử dụng mẫu**. Thông thường, bạn sẽ muốn bổ sung dữ liệu từ công ty vào prompt. Hãy sử dụng mẫu để làm việc này. Mẫu có thể chứa các biến mà bạn thay thế bằng dữ liệu thực tế.
- **Viết đúng chính tả**. LLM có thể đưa ra câu trả lời chính xác, nhưng nếu bạn viết đúng chính tả, câu trả lời sẽ tốt hơn.

## Bài tập

Từ thư mục gốc của kho lưu trữ, hãy cài đặt các phần phụ thuộc cho bài tập Flask và lời giải tham khảo.

```bash
python -m pip install -r 05-advanced-prompts/python/requirements.txt
```

Chạy ứng dụng khởi đầu từ thư mục gốc của kho lưu trữ.

```bash
python 05-advanced-prompts/python/aoai-assignment.py
```

Dưới đây là đoạn mã Python minh họa cách tạo một API đơn giản bằng Flask:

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

Sử dụng một trợ lý AI như GitHub Copilot hoặc ChatGPT và áp dụng kỹ thuật "tự tinh chỉnh" để cải thiện mã.

## Lời giải

Hãy thử giải bài tập bằng cách thêm các prompt phù hợp vào mã.

> [!TIP]
> Hãy viết prompt yêu cầu cải thiện mã; bạn nên giới hạn số lượng cải tiến. Bạn cũng có thể yêu cầu cải thiện theo một khía cạnh cụ thể, chẳng hạn như kiến trúc, hiệu năng, bảo mật, v.v.

[Lời giải](../../../05-advanced-prompts/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst)

Sau khi dừng máy chủ ứng dụng khởi đầu, hãy chạy lời giải bằng cùng môi trường Python.

```bash
python 05-advanced-prompts/python/aoai-solution.py
```

## Kiểm tra kiến thức

Tại sao tôi nên sử dụng prompting theo chuỗi suy luận? Hãy đưa ra 1 câu trả lời đúng và 2 câu trả lời sai.

1. Để hướng dẫn LLM cách giải quyết một vấn đề.
1. B, Để hướng dẫn LLM tìm lỗi trong mã.
1. C, Để yêu cầu LLM đưa ra các giải pháp khác nhau.

A: 1, vì chuỗi suy luận là cách cho LLM thấy cách giải quyết một vấn đề bằng cách cung cấp một loạt bước, cùng những vấn đề tương tự và cách giải quyết chúng.

## 🚀 Thử thách

Bạn vừa sử dụng kỹ thuật tự tinh chỉnh trong bài tập. Hãy chọn bất kỳ chương trình nào bạn đã xây dựng và cân nhắc những cải tiến bạn muốn áp dụng. Sau đó, sử dụng kỹ thuật tự tinh chỉnh để thực hiện các thay đổi đã đề xuất. Bạn thấy kết quả tốt hơn hay tệ hơn?

## Làm tốt lắm! Tiếp tục học tập

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập học tập về Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về Generative AI của bạn!

Hãy chuyển đến Bài học 6, nơi chúng ta sẽ áp dụng kiến thức về Kỹ thuật viết prompt bằng cách [xây dựng các ứng dụng tạo văn bản](../06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->