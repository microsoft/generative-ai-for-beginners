# Giới thiệu về mạng nơ-ron. Perceptron nhiều lớp

Ở phần trước, bạn đã tìm hiểu về mô hình mạng nơ-ron đơn giản nhất - perceptron một lớp, một mô hình phân loại tuyến tính hai lớp.

Trong phần này, chúng ta sẽ mở rộng mô hình này thành một khuôn khổ linh hoạt hơn, cho phép chúng ta:

* thực hiện **phân loại nhiều lớp** ngoài phân loại hai lớp
* giải quyết **các bài toán hồi quy** ngoài bài toán phân loại
* phân tách các lớp không thể phân tách tuyến tính

Chúng ta cũng sẽ xây dựng khuôn khổ mô-đun của riêng mình trong Python, cho phép tạo các kiến trúc mạng nơ-ron khác nhau.

## Hình thức hóa bài toán học máy

Hãy bắt đầu bằng cách hình thức hóa bài toán học máy. Giả sử chúng ta có tập dữ liệu huấn luyện **X** với các nhãn **Y**, và cần xây dựng một mô hình *f* có thể đưa ra các dự đoán chính xác nhất. Chất lượng dự đoán được đo bằng **hàm mất mát** &lagran;. Các hàm mất mát sau thường được sử dụng:

* Với bài toán hồi quy, khi cần dự đoán một số, chúng ta có thể dùng **sai số tuyệt đối** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, hoặc **sai số bình phương** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Với bài toán phân loại, chúng ta dùng **hàm mất mát 0-1** (về cơ bản tương đương với **độ chính xác** của mô hình), hoặc **hàm mất mát logistic**.

Với perceptron một lớp, hàm *f* được định nghĩa là một hàm tuyến tính *f(x)=wx+b* (trong đó *w* là ma trận trọng số, *x* là vectơ các đặc trưng đầu vào, và *b* là vectơ độ lệch). Với các kiến trúc mạng nơ-ron khác nhau, hàm này có thể có dạng phức tạp hơn.

> Trong bài toán phân loại, ta thường muốn đầu ra của mạng là xác suất tương ứng với các lớp. Để chuyển các số bất kỳ thành xác suất (ví dụ: để chuẩn hóa đầu ra), chúng ta thường dùng hàm **softmax** hàm &sigma;, và hàm *f* trở thành *f(x)=&sigma;(wx+b)*

Trong định nghĩa của *f* ở trên, *w* và *b* được gọi là **các tham số** &theta;=⟨*w,b*⟩. Với tập dữ liệu ⟨**X**,**Y**⟩, chúng ta có thể tính sai số tổng thể trên toàn bộ tập dữ liệu dưới dạng một hàm của các tham số &theta;.

> ✅ **Mục tiêu của việc huấn luyện mạng nơ-ron là giảm thiểu sai số bằng cách thay đổi các tham số &theta;**

## Tối ưu hóa bằng phương pháp hạ gradient

Có một phương pháp tối ưu hóa hàm nổi tiếng gọi là **hạ gradient**. Ý tưởng là chúng ta có thể tính đạo hàm (trong trường hợp nhiều chiều, gọi là **gradient**) của hàm mất mát theo các tham số, rồi thay đổi các tham số sao cho sai số giảm. Có thể hình thức hóa điều này như sau:

* Khởi tạo các tham số bằng một số giá trị ngẫu nhiên w<sup>(0)</sup>, b<sup>(0)</sup>
* Lặp lại nhiều lần bước sau:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Trong quá trình huấn luyện, các bước tối ưu hóa được cho là phải được tính toán dựa trên toàn bộ tập dữ liệu (hãy nhớ rằng hàm mất mát được tính bằng cách cộng trên tất cả các mẫu huấn luyện). Tuy nhiên, trong thực tế, chúng ta lấy các phần nhỏ của tập dữ liệu gọi là **các lô nhỏ**, và tính gradient dựa trên một tập con dữ liệu. Vì tập con được lấy ngẫu nhiên mỗi lần, phương pháp này được gọi là **hạ gradient ngẫu nhiên** (SGD).

## Perceptron nhiều lớp và lan truyền ngược

Như đã thấy ở trên, mạng một lớp có thể phân loại các lớp phân tách tuyến tính. Để xây dựng một mô hình phong phú hơn, chúng ta có thể kết hợp nhiều lớp mạng. Về mặt toán học, điều đó có nghĩa là hàm *f* sẽ có dạng phức tạp hơn và được tính qua nhiều bước:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Ở đây, &alpha; là một **hàm kích hoạt phi tuyến**, &sigma; là hàm softmax, còn các tham số &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Thuật toán hạ gradient vẫn giữ nguyên, nhưng việc tính gradient sẽ khó hơn. Dựa trên quy tắc đạo hàm hàm hợp, chúng ta có thể tính các đạo hàm như sau:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Quy tắc đạo hàm hàm hợp được dùng để tính đạo hàm của hàm mất mát theo các tham số.

Lưu ý rằng phần ngoài cùng bên trái của tất cả các biểu thức này đều giống nhau, vì vậy chúng ta có thể tính các đạo hàm một cách hiệu quả, bắt đầu từ hàm mất mát rồi đi "ngược" qua đồ thị tính toán. Do đó, phương pháp huấn luyện perceptron nhiều lớp được gọi là **lan truyền ngược**, hay 'backprop'.



> TODO: trích dẫn hình ảnh

> ✅ Chúng ta sẽ tìm hiểu kỹ hơn nhiều về backprop trong ví dụ notebook.  

## Kết luận

Trong bài học này, chúng ta đã xây dựng thư viện mạng nơ-ron của riêng mình và sử dụng nó cho một tác vụ phân loại đơn giản trong không gian hai chiều.

## 🚀 Thử thách

Trong notebook đi kèm, bạn sẽ tự triển khai một khuôn khổ để xây dựng và huấn luyện perceptron nhiều lớp. Bạn sẽ có thể thấy chi tiết cách các mạng nơ-ron hiện đại vận hành.

Mở notebook OwnFramework và thực hiện các bước trong đó.



## Ôn tập và tự học

Lan truyền ngược là một thuật toán phổ biến được sử dụng trong AI và ML, đáng để tìm hiểu kỹ hơn

## Bài tập

Trong bài thực hành này, bạn sẽ sử dụng khuôn khổ đã xây dựng trong bài học để giải bài toán phân loại chữ số viết tay MNIST.

* Hướng dẫn
* Notebook

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->