# Giới thiệu về mạng nơ-ron: Perceptron

Một trong những nỗ lực đầu tiên nhằm triển khai thứ gì đó tương tự mạng nơ-ron hiện đại được Frank Rosenblatt thực hiện tại Phòng thí nghiệm Hàng không Cornell vào năm 1957. Đây là một triển khai phần cứng có tên "Mark-1", được thiết kế để nhận dạng các hình dạng hình học cơ bản như tam giác, hình vuông và hình tròn.

|      |      |
|--------------|-----------|
|<img src='../../../../translated_images/vi/Rosenblatt-wikipedia.1d205667acda28c0.webp' alt='Frank Rosenblatt'/> | <img src='../../../../translated_images/vi/Mark_I_perceptron_wikipedia.434e46ca39e2be80.webp' alt='The Mark 1 Perceptron' />|

> Hình ảnh từ Wikipedia

Một ảnh đầu vào được biểu diễn bằng mảng tế bào quang điện 20x20, vì vậy mạng nơ-ron có 400 đầu vào và một đầu ra nhị phân. Một mạng đơn giản gồm một nơ-ron, còn được gọi là một **đơn vị logic ngưỡng**. Các trọng số của mạng nơ-ron hoạt động như những chiết áp cần được điều chỉnh thủ công trong giai đoạn huấn luyện.

> ✅ Chiết áp là thiết bị cho phép người dùng điều chỉnh điện trở của mạch điện.

> Thời đó, tờ The New York Times viết về perceptron: *phôi thai của một máy tính điện tử mà [the Navy] người ta kỳ vọng sẽ có thể đi, nói, nhìn, viết, tự sinh sản và nhận thức được sự tồn tại của chính nó.*

## Mô hình Perceptron

Giả sử mô hình của chúng ta có N đặc trưng, khi đó vectơ đầu vào sẽ có kích thước N. Perceptron là một mô hình **phân loại nhị phân** tức là có thể phân biệt hai lớp dữ liệu đầu vào. Ta giả định rằng với mỗi vectơ đầu vào x, đầu ra của perceptron sẽ là +1 hoặc -1, tùy thuộc vào lớp. Đầu ra được tính theo công thức:

y(x) = f(w<sup>T</sup>x)

trong đó f là hàm kích hoạt dạng bước

## Huấn luyện Perceptron

Để huấn luyện perceptron, ta cần tìm một vectơ trọng số w phân loại chính xác phần lớn các giá trị, tức là cho ra **sai số**. nhỏ nhất. Sai số này được xác định theo **tiêu chí perceptron** như sau:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

trong đó:

* tổng được tính trên những điểm dữ liệu huấn luyện i bị phân loại sai
* x<sub>i</sub> là dữ liệu đầu vào, còn t<sub>i</sub> lần lượt là -1 hoặc +1 đối với các ví dụ âm và dương.

Tiêu chí này được xem là một hàm của trọng số w, và ta cần tối thiểu hóa nó. Thông thường, phương pháp có tên **hạ gradient** được sử dụng; ta bắt đầu với một bộ trọng số ban đầu w<sup>(0)</sup>, rồi cập nhật trọng số ở mỗi bước theo công thức:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Ở đây &eta; là cái gọi là **tốc độ học**, và &nabla;E(w) biểu thị **gradient** của E. Sau khi tính gradient, ta thu được

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Thuật toán trong Python như sau:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## Kết luận

Trong bài học này, bạn đã tìm hiểu về perceptron, một mô hình phân loại nhị phân, và cách huấn luyện mô hình bằng vectơ trọng số.

## 🚀 Thử thách

Nếu muốn thử tự xây dựng perceptron, hãy thử bài thực hành này trên Microsoft Learn, sử dụng trình thiết kế Azure ML


## Ôn tập & Tự học

Để tìm hiểu cách dùng perceptron giải quyết một bài toán đơn giản cũng như các vấn đề thực tế, và tiếp tục học hỏi, hãy xem Perceptron notebook.

Đây cũng là một bài viết thú vị về perceptron.

## Bài tập

Trong bài học này, chúng ta đã triển khai perceptron cho tác vụ phân loại nhị phân và dùng nó để phân loại hai chữ số viết tay. Trong bài thực hành này, bạn được yêu cầu giải quyết trọn vẹn bài toán phân loại chữ số, tức là xác định chữ số nào có khả năng tương ứng cao nhất với một ảnh cho trước.

* Hướng dẫn
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->