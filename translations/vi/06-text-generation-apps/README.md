# Xây dựng ứng dụng tạo văn bản

[![Xây dựng ứng dụng tạo văn bản](../../../translated_images/vi/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(Nhấp vào hình ảnh phía trên để xem video của bài học này)_

Qua chương trình học này, bạn đã thấy những khái niệm cốt lõi như lời nhắc và cả một lĩnh vực hoàn chỉnh có tên là "kỹ thuật viết lời nhắc". Nhiều công cụ mà bạn có thể tương tác như ChatGPT, Office 365, Microsoft Power Platform và nhiều công cụ khác hỗ trợ bạn sử dụng lời nhắc để hoàn thành một việc nào đó.

Để bổ sung trải nghiệm như vậy vào ứng dụng, bạn cần hiểu các khái niệm như lời nhắc, phần hoàn tất và chọn một thư viện để sử dụng. Đó chính là những gì bạn sẽ học trong chương này.

## Giới thiệu

Trong chương này, bạn sẽ:

- Tìm hiểu về thư viện openai và các khái niệm cốt lõi của thư viện.
- Xây dựng ứng dụng tạo văn bản bằng openai.
- Hiểu cách sử dụng các khái niệm như lời nhắc, temperature và token để xây dựng ứng dụng tạo văn bản.

## Mục tiêu học tập

Khi kết thúc bài học này, bạn sẽ có thể:

- Giải thích ứng dụng tạo văn bản là gì.
- Xây dựng ứng dụng tạo văn bản bằng openai.
- Cấu hình ứng dụng để sử dụng nhiều hoặc ít token hơn, đồng thời thay đổi temperature để tạo ra đầu ra đa dạng.

## Ứng dụng tạo văn bản là gì?

Thông thường, khi xây dựng một ứng dụng, ứng dụng sẽ có một dạng giao diện như sau:

- Dựa trên lệnh. Ứng dụng bảng điều khiển là những ứng dụng điển hình, trong đó bạn nhập một lệnh và ứng dụng thực hiện một tác vụ. Ví dụ, `git` là một ứng dụng dựa trên lệnh.
- Giao diện người dùng (UI). Một số ứng dụng có giao diện người dùng đồ họa (GUI) cho phép bạn nhấp vào nút, nhập văn bản, chọn tùy chọn và nhiều thao tác khác.

### Ứng dụng bảng điều khiển và ứng dụng UI có giới hạn

Hãy so sánh với một ứng dụng dựa trên lệnh, nơi bạn nhập lệnh:

- **Có giới hạn**. Bạn không thể nhập bất kỳ lệnh nào mình muốn, mà chỉ có thể nhập những lệnh được ứng dụng hỗ trợ.
- **Phụ thuộc vào ngôn ngữ**. Một số ứng dụng hỗ trợ nhiều ngôn ngữ, nhưng theo mặc định, ứng dụng được xây dựng cho một ngôn ngữ cụ thể, dù bạn có thể bổ sung hỗ trợ cho ngôn ngữ khác.

### Lợi ích của ứng dụng tạo văn bản

Vậy ứng dụng tạo văn bản khác biệt như thế nào?

Trong ứng dụng tạo văn bản, bạn linh hoạt hơn và không bị giới hạn bởi một tập hợp lệnh hay một ngôn ngữ đầu vào cụ thể. Thay vào đó, bạn có thể dùng ngôn ngữ tự nhiên để tương tác với ứng dụng. Một lợi ích khác là bạn đang tương tác với một nguồn dữ liệu đã được huấn luyện trên một kho thông tin khổng lồ, trong khi ứng dụng truyền thống có thể bị giới hạn bởi những gì có trong cơ sở dữ liệu.

### Tôi có thể xây dựng gì với ứng dụng tạo văn bản?

Có nhiều thứ bạn có thể xây dựng. Ví dụ:

- **Chatbot**. Một chatbot trả lời câu hỏi về các chủ đề như công ty và sản phẩm của bạn có thể là lựa chọn phù hợp.
- **Trợ lý**. LLM rất hữu ích cho những việc như tóm tắt văn bản, rút ra thông tin chuyên sâu từ văn bản, tạo văn bản như sơ yếu lý lịch và nhiều việc khác.
- **Trợ lý lập trình**. Tùy thuộc vào mô hình ngôn ngữ bạn sử dụng, bạn có thể xây dựng một trợ lý lập trình giúp viết mã. Ví dụ: bạn có thể dùng sản phẩm như GitHub Copilot cũng như ChatGPT để hỗ trợ viết mã.

## Bắt đầu như thế nào?

Trước hết, bạn cần tìm cách tích hợp với LLM, thường bằng một trong hai phương pháp sau:

- Sử dụng API. Ở đây, bạn tạo các yêu cầu web kèm lời nhắc và nhận lại văn bản được tạo.
- Sử dụng thư viện. Thư viện đóng gói các lệnh gọi API và giúp sử dụng chúng dễ dàng hơn.

Đối với Microsoft Foundry, hãy làm theo hướng dẫn [thiết lập nhà cung cấp và vòng đời](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
trước khi triển khai. Mẫu [công thức Python độc lập](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
hỗ trợ sử dụng khóa tài nguyên được phép hoặc [xác thực Microsoft Entra ID không cần khóa](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
Việc chuyển đổi phương thức xác thực đó chỉ áp dụng cho tập lệnh này; các sổ tay và ví dụ
TypeScript vẫn sử dụng thiết lập dựa trên khóa như tài liệu đã ghi.

## Thư viện/SDK

Có một số thư viện nổi tiếng để làm việc với LLM, chẳng hạn như:

- **openai**, thư viện này giúp bạn dễ dàng kết nối với mô hình và gửi lời nhắc.

Ngoài ra còn có các thư viện hoạt động ở cấp độ cao hơn, chẳng hạn như:

- **Langchain**. Langchain nổi tiếng và hỗ trợ Python.
- **Semantic Kernel**. Semantic Kernel là thư viện của Microsoft hỗ trợ các ngôn ngữ C#, Python và Java.

## Ứng dụng đầu tiên sử dụng openai

Hãy xem cách xây dựng ứng dụng đầu tiên, cần những thư viện nào, cần bao nhiêu và những việc tương tự.

### Cài đặt openai

Có nhiều thư viện để tương tác với OpenAI hoặc Azure OpenAI. Bạn cũng có thể sử dụng nhiều ngôn ngữ lập trình như C#, Python, JavaScript, Java và nhiều ngôn ngữ khác. Chúng ta chọn sử dụng thư viện `openai` Python, vì vậy chúng ta sẽ dùng `pip` để cài đặt thư viện.

```bash
pip install openai
```

### Tạo tài nguyên

Bạn cần thực hiện các bước sau:

- Tạo tài khoản trên Azure [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Đăng ký quyền truy cập Azure OpenAI. Truy cập [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) và yêu cầu quyền truy cập.

  > [!NOTE]
  > Tại thời điểm viết nội dung này, bạn cần đăng ký quyền truy cập Azure OpenAI.

- Cài đặt Python <https://www.python.org/>
- Tạo một tài nguyên Azure OpenAI Service. Xem hướng dẫn này để biết cách [tạo tài nguyên](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### Tìm khóa API và điểm cuối

Ở bước này, bạn cần cho thư viện `openai` biết cần sử dụng khóa API nào. Để tìm khóa API, hãy đi đến mục "Keys and Endpoint" trong tài nguyên Azure OpenAI rồi sao chép giá trị "Key 1".

![Ngăn tài nguyên Keys and Endpoint trong Azure Portal](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

Sau khi sao chép thông tin này, hãy cấu hình để các thư viện sử dụng thông tin đó.

> [!NOTE]
> Bạn nên tách khóa API khỏi mã nguồn. Bạn có thể làm việc này bằng cách sử dụng các biến môi trường.
>
> - Đặt biến môi trường `OPENAI_API_KEY` thành khóa API của bạn.
>   `export OPENAI_API_KEY='sk-...'`

### Thiết lập cấu hình Azure

Nếu bạn đang sử dụng Azure OpenAI (hiện thuộc Microsoft Foundry), dưới đây là cách thiết lập cấu hình. Chúng ta sử dụng `OpenAI` client tiêu chuẩn trỏ đến điểm cuối Azure OpenAI `/openai/v1/` , hoạt động với Responses API và không cần `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

Ở trên, chúng ta thiết lập những mục sau:

- `api_key`, đây là khóa API bạn tìm thấy trong Azure Portal hoặc cổng Microsoft Foundry.
- `base_url`, đây là điểm cuối tài nguyên Foundry của bạn, có thêm `/openai/v1/` ở cuối. Điểm cuối v1 ổn định hoạt động trên cả OpenAI và Azure OpenAI mà không cần `api_version` quản lý.

> [!NOTE] > `os.environ` đọc các biến môi trường. Bạn có thể dùng nó để đọc những biến môi trường như `AZURE_OPENAI_API_KEY` và `AZURE_OPENAI_ENDPOINT`. Đặt các biến môi trường này trong thiết bị đầu cuối hoặc sử dụng thư viện như `dotenv`.

## Tạo văn bản

Để tạo văn bản, hãy sử dụng Responses API thông qua phương thức `responses.create` . Đây là một ví dụ:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

Trong đoạn mã trên, chúng ta tạo một phản hồi và truyền vào mô hình muốn sử dụng cùng lời nhắc. Sau đó, chúng ta in văn bản được tạo bằng `response.output_text`.

### Hội thoại nhiều lượt

Responses API phù hợp cho cả việc tạo văn bản một lượt lẫn chatbot nhiều lượt — bạn cung cấp danh sách thông điệp trong `input` để xây dựng cuộc hội thoại:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

Chúng ta sẽ tìm hiểu thêm về chức năng này trong chương sắp tới.

## Bài tập - ứng dụng tạo văn bản đầu tiên của bạn

Giờ đây, khi đã biết cách thiết lập và cấu hình openai, đã đến lúc xây dựng ứng dụng tạo văn bản đầu tiên. Hãy làm theo các bước sau:

1. Tạo môi trường ảo và cài đặt openai:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > Nếu bạn dùng Windows, hãy nhập `venv\Scripts\activate` thay cho `source venv/bin/activate`.

   > [!NOTE]
   > Tìm khóa Azure OpenAI bằng cách truy cập [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) và tìm `Open AI` rồi chọn `Open AI resource` sau đó chọn `Keys and Endpoint` và sao chép giá trị `Key 1` .

1. Tạo tệp _app.py_ và thêm đoạn mã sau vào tệp:

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > Nếu bạn sử dụng OpenAI thông thường (không phải Azure), hãy dùng `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (không dùng `base_url`) và truyền vào tên mô hình như `gpt-6-luna` thay vì tên triển khai. Hãy xem lại [hướng dẫn đánh giá vòng đời dành riêng cho nhà cung cấp](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure và OpenAI trực tiếp có lịch trình khác nhau.

   Bạn sẽ thấy đầu ra tương tự như sau:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## Các loại lời nhắc khác nhau cho những mục đích khác nhau

Giờ đây, bạn đã biết cách tạo văn bản bằng lời nhắc. Bạn thậm chí đã có một chương trình đang chạy mà mình có thể sửa đổi để tạo ra nhiều loại văn bản khác nhau.

Lời nhắc có thể được sử dụng cho đủ loại tác vụ. Ví dụ:

- **Tạo một loại văn bản**. Ví dụ: bạn có thể tạo một bài thơ, câu hỏi cho bài kiểm tra, v.v.
- **Tra cứu thông tin**. Bạn có thể dùng lời nhắc để tìm kiếm thông tin, chẳng hạn như trong ví dụ sau: 'CORS có nghĩa là gì trong phát triển web?'.
- **Tạo mã**. Bạn có thể dùng lời nhắc để tạo mã, chẳng hạn như viết biểu thức chính quy dùng để xác thực email, hoặc tạo hẳn một chương trình như ứng dụng web.

## Trường hợp sử dụng thực tế hơn: trình tạo công thức nấu ăn

Hãy tưởng tượng bạn có nguyên liệu ở nhà và muốn nấu món gì đó. Để làm vậy, bạn cần một công thức. Bạn có thể tìm công thức bằng công cụ tìm kiếm hoặc dùng LLM.

Bạn có thể viết lời nhắc như sau:

> "Hãy cho tôi 5 công thức cho món ăn có các nguyên liệu sau: thịt gà, khoai tây và cà rốt. Với mỗi công thức, hãy liệt kê tất cả nguyên liệu được sử dụng"

Với lời nhắc trên, bạn có thể nhận được phản hồi tương tự như sau:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

Kết quả này rất hữu ích, giờ tôi biết nên nấu món gì. Ở bước này, những cải tiến hữu ích có thể là:

- Loại bỏ những nguyên liệu tôi không thích hoặc bị dị ứng.
- Tạo danh sách mua sắm phòng trường hợp tôi không có đủ nguyên liệu ở nhà.

Với những trường hợp trên, hãy thêm một lời nhắc nữa:

> "Vui lòng loại bỏ các công thức có tỏi vì tôi bị dị ứng và thay bằng nguyên liệu khác. Ngoài ra, hãy tạo danh sách mua sắm cho các công thức, учиты rằng ở nhà tôi đã có thịt gà, khoai tây và cà rốt."

Giờ đây, bạn có kết quả mới, cụ thể là:

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

Đó là năm công thức của bạn, không có tỏi và kèm theo danh sách mua sắm có tính đến những nguyên liệu bạn đã có ở nhà.

## Bài tập - xây dựng trình tạo công thức nấu ăn

Giờ đây, sau khi đã thử qua một tình huống, hãy viết mã để thực hiện tình huống đó. Hãy làm theo các bước sau:

1. Sử dụng tệp _app.py_ hiện có làm điểm khởi đầu
1. Tìm biến `prompt` và thay đổi mã của biến đó như sau:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   Nếu chạy mã lúc này, bạn sẽ thấy đầu ra tương tự như sau:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > LƯU Ý: LLM của bạn không mang tính xác định, vì vậy mỗi lần chạy chương trình, bạn có thể nhận được kết quả khác nhau.

   Tuyệt, hãy xem cách cải thiện thêm. Để cải thiện, chúng ta muốn đảm bảo mã linh hoạt, nhờ đó có thể điều chỉnh và thay đổi nguyên liệu cũng như số lượng công thức.

1. Hãy thay đổi mã như sau:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   Khi chạy thử đoạn mã, bạn có thể thấy kết quả như sau:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### Cải thiện bằng cách thêm bộ lọc và danh sách mua sắm

Giờ đây, chúng ta có một ứng dụng hoạt động tốt, có thể tạo công thức và linh hoạt vì ứng dụng sử dụng dữ liệu đầu vào từ người dùng, cả về số lượng công thức lẫn nguyên liệu được dùng.

Để cải thiện thêm, chúng ta muốn bổ sung những mục sau:

- **Lọc bỏ nguyên liệu**. Chúng ta muốn có thể lọc bỏ những nguyên liệu mình không thích hoặc bị dị ứng. Để thực hiện thay đổi này, ta có thể chỉnh sửa lời nhắc hiện có và thêm điều kiện lọc vào cuối như sau:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  Ở trên, chúng ta thêm `{filter}` vào cuối lời nhắc và cũng lấy giá trị bộ lọc từ người dùng.

  Ví dụ về dữ liệu đầu vào khi chạy chương trình có thể như sau:

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  Như bạn thấy, mọi công thức có sữa đều đã bị lọc bỏ. Tuy nhiên, nếu bạn không dung nạp lactose, có thể bạn cũng muốn lọc bỏ các công thức có phô mai, vì vậy cần nêu rõ điều đó.

- **Tạo danh sách mua sắm**. Chúng ta muốn tạo danh sách mua sắm có tính đến những thứ đã có ở nhà.

  Để thực hiện chức năng này, chúng ta có thể cố gắng giải quyết mọi thứ bằng một lời nhắc hoặc chia thành hai lời nhắc. Hãy thử cách thứ hai. Ở đây, chúng ta đề xuất thêm một lời nhắc nữa, nhưng để cách này hoạt động, cần thêm kết quả của lời nhắc trước làm ngữ cảnh cho lời nhắc sau.

  Tìm phần mã in kết quả từ lời nhắc đầu tiên và thêm đoạn mã sau bên dưới:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  Lưu ý:

  1. Chúng ta đang tạo một prompt mới bằng cách thêm kết quả từ prompt đầu tiên vào prompt mới:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. Chúng ta tạo một yêu cầu mới, đồng thời cân nhắc số lượng token đã yêu cầu trong prompt đầu tiên, vì vậy lần này chúng ta ghi `max_output_tokens` là 1200.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     Chạy thử đoạn mã này, giờ đây chúng ta nhận được đầu ra sau:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## Cải thiện thiết lập của bạn

Cho đến nay, chúng ta đã có đoạn mã hoạt động, nhưng có một số điều chỉnh nên thực hiện để cải thiện hơn nữa. Một số việc cần làm là:

- **Tách riêng thông tin bí mật khỏi mã**, chẳng hạn như khóa API. Thông tin bí mật không nên nằm trong mã mà cần được lưu trữ ở nơi an toàn. Để tách thông tin bí mật khỏi mã, chúng ta có thể dùng biến môi trường và các thư viện như `python-dotenv` để tải chúng từ một tệp. Đoạn mã sẽ trông như sau:

  1. Tạo tệp `.env` với nội dung sau:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > Lưu ý, với Azure OpenAI trong Microsoft Foundry, bạn cần thiết lập các biến môi trường sau:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     Trong mã, bạn sẽ tải các biến môi trường như sau:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **Đôi lời về độ dài token**. Chúng ta nên cân nhắc cần tạo bao nhiêu token để sinh ra văn bản mong muốn. Token tốn tiền, vì vậy nếu có thể, chúng ta nên cố gắng sử dụng tiết kiệm số lượng token. Ví dụ, liệu chúng ta có thể diễn đạt prompt sao cho dùng ít token hơn không?

  Để thay đổi số lượng token được sử dụng, bạn có thể dùng `max_output_tokens` tham số này. Ví dụ, nếu muốn dùng 100 token, bạn sẽ viết:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **Thử nghiệm với temperature**. Chúng ta chưa đề cập đến temperature, nhưng đây là một yếu tố quan trọng ảnh hưởng đến cách chương trình hoạt động. Giá trị temperature càng cao thì đầu ra càng ngẫu nhiên. Ngược lại, giá trị temperature càng thấp thì đầu ra càng dễ dự đoán. Hãy cân nhắc xem bạn có muốn đầu ra của mình đa dạng hay không.

  Để thay đổi temperature, bạn có thể dùng `temperature` tham số này. Ví dụ, nếu muốn đặt temperature là 0.5, bạn sẽ viết:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > Lưu ý, giá trị càng gần 1.0 thì đầu ra càng đa dạng.

- **Cách lấy mẫu phụ thuộc vào mô hình và thiết lập suy luận**. Các ví dụ này sử dụng `gpt-6-luna` với tính năng suy luận bị tắt. Các sổ tay về `githubmodels-*` temperature và ví dụ JavaScript sử dụng Chat Completions, vì vậy chúng đặt `reasoning_effort="none"` và `max_completion_tokens` thay thế. Hãy giữ nguyên thiết lập đó khi so sánh temperature. Các ví dụ `gpt-5-mini` cũ hơn không hỗ trợ những tùy chọn điều khiển lấy mẫu này, và lựa chọn Llama được lưu trữ trước đây sẽ ngừng hoạt động trước thời điểm chúng tôi chốt nội dung đánh giá. Với mô hình chạy khi bật suy luận, hãy dùng:
  - **Kỹ thuật thiết kế prompt** - hướng dẫn rõ ràng, ví dụ và đầu ra có cấu trúc (xem bài học [04 - Kỹ thuật thiết kế prompt](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) đảm nhiệm công việc mà trước đây các tùy chọn điều chỉnh lấy mẫu thực hiện.
  - **Các tùy chọn điều khiển suy luận** - các tham số như mức độ suy luận/và độ chi tiết sẽ cân bằng độ sâu suy luận với độ trễ và chi phí.

  Xem hướng dẫn về tham số [GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) và [hỗ trợ suy luận của Azure](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) trước khi chuyển đổi mô hình. Mô hình có khả năng suy luận không tự động hỗ trợ các tùy chọn điều khiển lấy mẫu. Giới hạn token thấp cũng bao gồm token suy luận, vì vậy các bài tập ngắn này tắt tính năng suy luận để dành chỗ cho đầu ra hiển thị.

## Bài tập

Với bài tập này, bạn có thể chọn nội dung muốn xây dựng.

Sau đây là một vài gợi ý:

- Điều chỉnh ứng dụng tạo công thức để cải thiện hơn nữa. Thử nghiệm các giá trị temperature và prompt để xem bạn có thể tạo ra những gì.
- Xây dựng một “người bạn học tập”. Ứng dụng này cần có khả năng trả lời câu hỏi về một chủ đề, chẳng hạn như Python. Bạn có thể tạo prompt kiểu “Một chủ đề nào đó trong Python là gì?” hoặc prompt yêu cầu hiển thị mã cho một chủ đề nào đó, v.v.
- Bot lịch sử: làm cho lịch sử trở nên sống động bằng cách hướng dẫn bot nhập vai một nhân vật lịch sử cụ thể, rồi hỏi về cuộc đời và thời đại của nhân vật đó.

## Lời giải

### Người bạn học tập

Dưới đây là một prompt khởi đầu; hãy thử sử dụng và điều chỉnh theo ý thích của bạn.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### Bot lịch sử

Sau đây là một số prompt bạn có thể sử dụng:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## Kiểm tra kiến thức

Khái niệm temperature có tác dụng gì?

1. Nó kiểm soát mức độ ngẫu nhiên của đầu ra.
1. Nó kiểm soát độ dài của câu trả lời.
1. Nó kiểm soát số lượng token được sử dụng.

## 🚀 Thử thách

Khi thực hiện bài tập, hãy thử thay đổi temperature, đặt giá trị lần lượt là 0, 0.5 và 1. Hãy nhớ rằng 0 là mức ít đa dạng nhất, còn 1 là mức đa dạng nhất. Giá trị nào phù hợp nhất với ứng dụng của bạn?

## Làm tốt lắm! Tiếp tục học tập

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập Học tập về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh!

Hãy chuyển đến Bài học 7, nơi chúng ta sẽ tìm hiểu cách [xây dựng ứng dụng trò chuyện](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->