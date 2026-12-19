# Các khung phần mềm mạng nơ-ron

Như chúng ta đã biết, để có thể huấn luyện mạng nơ-ron hiệu quả, chúng ta cần thực hiện hai việc:

* Thực hiện các phép toán trên tensor, ví dụ như nhân, cộng và tính một số hàm như sigmoid hoặc softmax
* Tính gradient của mọi biểu thức để thực hiện tối ưu hóa bằng phương pháp giảm gradient



Mặc dù `numpy` thư viện có thể xử lý phần đầu tiên, chúng ta cần một cơ chế để tính gradient. Trong khung phần mềm mà chúng ta đã phát triển ở phần trước, chúng ta phải lập trình thủ công tất cả các hàm đạo hàm bên trong phương thức `backward` để lan truyền ngược. Lý tưởng nhất là một khung phần mềm nên cho phép chúng ta tính gradient của *bất kỳ biểu thức nào* mà chúng ta có thể định nghĩa.

Một điều quan trọng khác là có thể thực hiện phép tính trên GPU hoặc bất kỳ bộ xử lý chuyên dụng nào khác, chẳng hạn như TPU. Việc huấn luyện mạng nơ-ron sâu đòi hỏi *rất nhiều* phép tính, và việc có thể song song hóa các phép tính đó trên GPU là vô cùng quan trọng.

> ✅ Thuật ngữ 'song song hóa' có nghĩa là phân phối các phép tính trên nhiều thiết bị.

Hiện nay, hai khung phần mềm mạng nơ-ron phổ biến nhất là TensorFlow và PyTorch. Cả hai đều cung cấp API cấp thấp để thao tác với tensor trên cả CPU và GPU. Ngoài API cấp thấp còn có các API cấp cao hơn, lần lượt có tên là Keras và PyTorch Lightning.

API cấp thấp | TensorFlow| PyTorch
--------------|-------------------------------------|--------------------------------
API cấp cao| Keras| Pytorch

**Các API cấp thấp** trong cả hai khung phần mềm cho phép bạn xây dựng cái gọi là **đồ thị tính toán**. Đồ thị này xác định cách tính đầu ra (thường là hàm mất mát) với các tham số đầu vào đã cho và có thể được chuyển đến GPU để tính toán nếu có sẵn. Có các hàm để lấy đạo hàm của đồ thị tính toán này và tính gradient, sau đó có thể dùng chúng để tối ưu hóa các tham số của mô hình.

**Các API cấp cao** về cơ bản xem mạng nơ-ron như một **chuỗi các lớp**, và giúp việc xây dựng hầu hết các mạng nơ-ron trở nên dễ dàng hơn nhiều. Việc huấn luyện mô hình thường yêu cầu chuẩn bị dữ liệu rồi gọi một `fit` hàm để thực hiện công việc.

API cấp cao cho phép bạn xây dựng các mạng nơ-ron điển hình rất nhanh mà không cần bận tâm đến nhiều chi tiết. Đồng thời, API cấp thấp cho phép kiểm soát quá trình huấn luyện nhiều hơn, vì vậy chúng được sử dụng rộng rãi trong nghiên cứu, khi bạn làm việc với các kiến trúc mạng nơ-ron mới.

Điều quan trọng cần hiểu là bạn có thể kết hợp cả hai API; ví dụ, bạn có thể phát triển kiến trúc lớp mạng riêng bằng API cấp thấp, rồi sử dụng nó bên trong mạng lớn hơn được xây dựng và huấn luyện bằng API cấp cao. Hoặc bạn có thể định nghĩa mạng bằng API cấp cao dưới dạng một chuỗi các lớp, rồi dùng vòng lặp huấn luyện cấp thấp của riêng mình để tối ưu hóa. Cả hai API đều sử dụng cùng những khái niệm cơ bản và được thiết kế để phối hợp tốt với nhau.

## Học tập

Trong khóa học này, phần lớn nội dung được cung cấp cho cả PyTorch và TensorFlow. Bạn có thể chọn khung phần mềm mình thích và chỉ học các sổ tay tương ứng. Nếu chưa biết nên chọn khung phần mềm nào, hãy đọc một số cuộc thảo luận trên internet về **PyTorch so với TensorFlow**. Bạn cũng có thể xem qua cả hai khung phần mềm để hiểu rõ hơn.

Khi có thể, chúng tôi sẽ sử dụng API cấp cao để đơn giản hóa. Tuy nhiên, chúng tôi tin rằng điều quan trọng là phải hiểu mạng nơ-ron hoạt động như thế nào từ nền tảng cơ bản, vì vậy ban đầu chúng ta sẽ làm việc với API cấp thấp và tensor. Tuy nhiên, nếu muốn bắt đầu nhanh và không muốn dành nhiều thời gian tìm hiểu những chi tiết này, bạn có thể bỏ qua chúng và chuyển thẳng đến các sổ tay về API cấp cao.

## ✍️ Bài tập: Các khung phần mềm

Tiếp tục học trong các sổ tay sau:

API cấp thấp | Sổ tay TensorFlow+Keras | PyTorch
--------------|-------------------------------------|--------------------------------
API cấp cao| Keras | *PyTorch Lightning*

Sau khi nắm vững các khung phần mềm, hãy cùng ôn lại khái niệm quá khớp.

# Quá khớp

Quá khớp là một khái niệm cực kỳ quan trọng trong học máy, và việc hiểu đúng khái niệm này là vô cùng cần thiết!

Xét bài toán xấp xỉ 5 điểm sau đây (được biểu diễn bằng `x` trên các đồ thị bên dưới):

!tuyến tính | quá khớp
-------------------------|--------------------------
**Mô hình tuyến tính, 2 tham số** | **Mô hình phi tuyến, 7 tham số**
Sai số huấn luyện = 5.3 | Sai số huấn luyện = 0
Sai số xác thực = 5.1 | Sai số xác thực = 20

* Ở bên trái, ta thấy một đường thẳng xấp xỉ tốt. Vì số lượng tham số phù hợp, mô hình nắm bắt đúng quy luật phân bố của các điểm.
* Ở bên phải, mô hình quá mạnh. Vì chỉ có 5 điểm nhưng mô hình có 7 tham số, mô hình có thể điều chỉnh sao cho đi qua tất cả các điểm, khiến sai số huấn luyện bằng 0. Tuy nhiên, điều này khiến mô hình không nắm bắt được quy luật chính xác của dữ liệu, do đó sai số xác thực rất cao.

Điều rất quan trọng là phải tìm được sự cân bằng phù hợp giữa độ phức tạp của mô hình (số lượng tham số) và số lượng mẫu huấn luyện.

## Nguyên nhân gây quá khớp

  * Không đủ dữ liệu huấn luyện
  * Mô hình quá mạnh
  * Quá nhiều nhiễu trong dữ liệu đầu vào

## Cách phát hiện quá khớp

Như bạn có thể thấy từ đồ thị phía trên, có thể phát hiện quá khớp khi sai số huấn luyện rất thấp nhưng sai số xác thực cao. Thông thường, trong quá trình huấn luyện, ta sẽ thấy cả sai số huấn luyện và sai số xác thực bắt đầu giảm, rồi đến một thời điểm nào đó, sai số xác thực có thể ngừng giảm và bắt đầu tăng. Đây là dấu hiệu của hiện tượng quá khớp và cho biết có lẽ chúng ta nên dừng huấn luyện tại thời điểm này (hoặc ít nhất lưu lại một bản chụp của mô hình).

quá khớp

## Cách ngăn ngừa quá khớp

Nếu thấy hiện tượng quá khớp xảy ra, bạn có thể thực hiện một trong các cách sau:

 * Tăng lượng dữ liệu huấn luyện
 * Giảm độ phức tạp của mô hình
 * Sử dụng một kỹ thuật điều chuẩn, chẳng hạn như Dropout, mà chúng ta sẽ tìm hiểu sau.

## Quá khớp và sự đánh đổi giữa độ chệch và phương sai

Quá khớp thực chất là một trường hợp của vấn đề tổng quát hơn trong thống kê, được gọi là sự đánh đổi giữa độ chệch và phương sai. Nếu xét các nguồn sai số có thể có trong mô hình, ta thấy có hai loại sai số:

* **Sai số độ chệch** xảy ra khi thuật toán không thể nắm bắt chính xác mối quan hệ trong dữ liệu huấn luyện. Nguyên nhân có thể là do mô hình không đủ mạnh (**thiếu khớp**).
* **Sai số phương sai**, xảy ra khi mô hình xấp xỉ nhiễu trong dữ liệu đầu vào thay vì mối quan hệ có ý nghĩa (**quá khớp**).

Trong quá trình huấn luyện, sai số độ chệch giảm (khi mô hình học cách xấp xỉ dữ liệu), còn sai số phương sai tăng. Điều quan trọng là phải dừng huấn luyện — thủ công (khi phát hiện quá khớp) hoặc tự động (bằng cách áp dụng điều chuẩn) — để ngăn ngừa quá khớp.

## Kết luận

Trong bài học này, bạn đã tìm hiểu sự khác biệt giữa các API khác nhau của hai khung phần mềm AI phổ biến nhất là TensorFlow và PyTorch. Ngoài ra, bạn cũng đã tìm hiểu một chủ đề rất quan trọng: quá khớp.

## 🚀 Thử thách

Trong các sổ tay đi kèm, bạn sẽ thấy các 'bài tập' ở cuối; hãy thực hành theo các sổ tay và hoàn thành bài tập.

## Ôn tập và tự học

Hãy tìm hiểu về các chủ đề sau:

- TensorFlow
- PyTorch
- Quá khớp

Hãy tự hỏi những câu sau:

- TensorFlow và PyTorch khác nhau như thế nào?
- Quá khớp và thiếu khớp khác nhau như thế nào?

## Bài tập

Trong bài thực hành này, bạn cần giải hai bài toán phân loại bằng các mạng kết nối đầy đủ một lớp và nhiều lớp, sử dụng PyTorch hoặc TensorFlow.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->