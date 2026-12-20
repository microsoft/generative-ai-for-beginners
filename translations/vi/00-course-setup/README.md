# Bắt đầu với khóa học này

Chúng tôi rất hào hứng khi bạn bắt đầu khóa học này và mong được thấy những ý tưởng mà AI tạo sinh truyền cảm hứng để bạn xây dựng!

Để giúp bạn thành công, trang này trình bày các bước thiết lập, yêu cầu kỹ thuật và nơi nhận trợ giúp khi cần.

## Các bước thiết lập

Để bắt đầu khóa học này, bạn cần hoàn thành các bước sau.

Trước tiên, hãy chọn nơi **model** của bạn sẽ chạy. Chạy Python trên máy tính xách tay không
tự động khiến bài học chạy ngoại tuyến: các mẫu trên đám mây vẫn gửi yêu cầu đến
nhà cung cấp đã cấu hình. Hãy xem [hướng dẫn về nhà cung cấp và vòng đời](./03-providers.md?WT.mc_id=academic-105485-koreyst)
trước khi chọn model hoặc trả phí triển khai.

| Mục tiêu của bạn | Điểm bắt đầu |
| --- | --- |
| Sử dụng các model trên đám mây của Microsoft Foundry | Làm theo [hướng dẫn thiết lập nhà cung cấp đám mây](./03-providers.md?WT.mc_id=academic-105485-koreyst#configure-microsoft-foundry-models-from-portal). Mỗi model cần có một triển khai, phương thức xác thực được cho phép và bước kiểm tra vòng đời. |
| Sử dụng tài nguyên Foundry đã tắt khóa API | Sử dụng [mẫu Python không cần khóa của Bài học 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) hoặc làm theo hướng dẫn thiết lập riêng của Bài học 17. Các mẫu khác dùng khóa cần được điều chỉnh; chỉ đăng nhập CLI không làm thay đổi phương thức xác thực của chúng. |
| Kiểm tra model đã tải xuống trên thiết bị của bạn | Làm theo [bước chẩn đoán văn bản của Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic). Đây là bước kiểm tra bản xem trước không bắt buộc, không phải lựa chọn thay thế được phê duyệt trong sáu tháng cho các bài thực hành trên đám mây. Hãy chạy trực tiếp trên máy, bên ngoài Codespaces. |

### 1. Tạo fork cho kho lưu trữ này

[Tạo fork cho toàn bộ kho lưu trữ này](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) vào tài khoản GitHub của bạn để có thể chỉnh sửa bất kỳ mã nào và hoàn thành các thử thách. Bạn cũng có thể [đánh dấu sao (🌟) cho kho lưu trữ này](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) để dễ tìm thấy kho lưu trữ này và các kho liên quan hơn.

### 2. Tạo codespace

Để tránh mọi vấn đề về phần phụ thuộc khi chạy mã, chúng tôi khuyên bạn nên học khóa học này trong [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Trong fork của bạn: **Code -> Codespaces -> New on main**

![Hộp thoại hiển thị các nút để tạo codespace](../../../translated_images/vi/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Thêm bí mật cho các ví dụ OpenAI

1. ⚙️ Biểu tượng bánh răng -> Command Pallete-> Codespaces : Manage user secret -> Add a new secret.
2. Tên OPENAI_API_KEY, dán khóa của bạn rồi chọn Save.

Đối với [Bài học 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), hãy bỏ qua bước dùng khóa API này. Các mẫu Python và .NET của bài học sử dụng đăng nhập Microsoft Entra ID với một dự án Foundry. Làm theo hướng dẫn riêng của bài học về phần phụ thuộc và thiết lập môi trường, bao gồm Python 3.12+ (khuyến nghị dùng 3.14.11) hoặc .NET 8 SDK trở lên.

### 3. Tiếp theo là gì?

| Tôi muốn…          | Đi đến…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Bắt đầu Bài học 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Làm việc ngoại tuyến        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Thiết lập nhà cung cấp LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Gặp gỡ những người học khác | [Tham gia Discord của chúng tôi](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Khắc phục sự cố


| Triệu chứng                                   | Cách khắc phục                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Quá trình tạo container bị treo > 10 phút            | **Codespaces ➜ “Rebuild Container””**                            |
| `python: command not found`               | Terminal không kết nối; hãy nhấp vào **+** ➜ *bash*                    |
| `401 Unauthorized` từ OpenAI            | Sai / hết hạn `OPENAI_API_KEY`                                |
| VS Code hiển thị “Dev container mounting…”   | Làm mới thẻ trình duyệt—đôi khi Codespaces mất kết nối   |
| Thiếu kernel của notebook                   | Menu Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Các hệ thống dựa trên Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Chỉnh sửa `.env` tệp**: Mở `.env` tệp trong trình soạn thảo văn bản (ví dụ: VS Code, Notepad++ hoặc bất kỳ trình soạn thảo nào khác). Thêm các dòng sau vào tệp, thay phần giữ chỗ bằng endpoint và khóa Microsoft Foundry Models thực tế của bạn (xem [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) để biết cách lấy các thông tin này):

   > **Lưu ý:** Sử dụng [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) cho các model được lưu trữ. [Bài học 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) sử dụng Microsoft Entra ID thay vì khóa API của model; hãy làm theo hướng dẫn thiết lập riêng của bài học.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Lưu tệp**: Lưu các thay đổi và đóng trình soạn thảo văn bản.

5. **Cài đặt `python-dotenv`**: Nếu chưa cài đặt, bạn cần cài `python-dotenv` gói để tải các biến môi trường từ tệp `.env` vào ứng dụng Python. Bạn có thể cài đặt gói này bằng `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Tải biến môi trường trong tập lệnh Python**: Trong tập lệnh Python, hãy sử dụng `python-dotenv` gói để tải các biến môi trường từ tệp `.env` :

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

Vậy là xong! Bạn đã tạo thành công tệp `.env` , thêm thông tin xác thực Microsoft Foundry Models và tải chúng vào ứng dụng Python của mình.

## Cách chạy cục bộ trên máy tính

Để chạy các ví dụ Python cục bộ, [cài đặt Python 3.14.11](https://www.python.org/downloads/release/python-31411/) và làm theo [hướng dẫn thiết lập cục bộ](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 là phiên bản tối thiểu của khóa học. Bài học 17 có các phần phụ thuộc riêng; lựa chọn .NET thay thế yêu cầu .NET 8 SDK trở lên.

Sau đó, để sử dụng kho lưu trữ này, bạn cần sao chép nó về máy:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Sau khi đã tải toàn bộ nội dung về máy, bạn có thể bắt đầu!

## Các bước tùy chọn

### Cài đặt Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) là một trình cài đặt gọn nhẹ để cài đặt [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python cũng như một số gói.
Bản thân Conda là một trình quản lý gói, giúp dễ dàng thiết lập và chuyển đổi giữa các môi trường Python [**ảo**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) và các gói. Công cụ này cũng rất hữu ích để cài đặt các gói không có sẵn thông qua `pip`.

Bạn có thể làm theo [hướng dẫn cài đặt MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) để thiết lập.

Sau khi cài đặt Miniconda, bạn cần sao chép kho lưu trữ [về máy](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (nếu chưa thực hiện)

Hãy sử dụng tệp `.devcontainer/environment.yml` được cung cấp. Tệp này chọn phiên bản Python mới nhất
bản vá 3.14 có trong kênh `defaults` của Conda:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Các bản phát hành Conda có thể chậm hơn Python.org. Để sử dụng chính xác bản phát hành Python 3.14.11,
hãy làm theo tùy chọn cài đặt Python gốc trong [hướng dẫn thiết lập cục bộ](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Với bài học có tệp yêu cầu riêng, hãy tạo một môi trường riêng và
cài đặt các yêu cầu đó thay vì trộn lẫn các bộ SDK.

Sau khi hoàn tất, bạn có thể tạo môi trường Conda bằng cách chạy các lệnh bên dưới trong dòng lệnh/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Tham khảo [hướng dẫn về môi trường Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) nếu bạn gặp bất kỳ vấn đề nào.

### Sử dụng Visual Studio Code với phần mở rộng hỗ trợ Python

Chúng tôi khuyên bạn nên sử dụng trình soạn thảo [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) cùng với phần mở rộng hỗ trợ [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) đã cài đặt cho khóa học này. Tuy nhiên, đây chỉ là khuyến nghị chứ không phải yêu cầu bắt buộc

> **Lưu ý**: Khi mở kho lưu trữ khóa học trong VS Code, bạn có thể thiết lập dự án bên trong một container. Điều này là nhờ có thư mục [đặc biệt `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) trong kho lưu trữ khóa học. Chúng tôi sẽ nói thêm về điều này sau.

> **Lưu ý**: Sau khi sao chép và mở thư mục trong VS Code, ứng dụng sẽ tự động đề xuất bạn cài đặt phần mở rộng hỗ trợ Python.

> **Lưu ý**: Nếu VS Code đề xuất mở lại kho lưu trữ trong container, hãy từ chối yêu cầu này để sử dụng phiên bản Python đã cài đặt cục bộ.

### Sử dụng Jupyter trên trình duyệt

Bạn cũng có thể làm việc với dự án bằng [môi trường Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ngay trong trình duyệt. Cả Jupyter cổ điển và [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) đều cung cấp môi trường phát triển khá thuận tiện với các tính năng như tự động hoàn thành, tô sáng mã, v.v.

Để khởi động Jupyter cục bộ, hãy mở terminal/dòng lệnh, chuyển đến thư mục khóa học và thực hiện lệnh:

```bash
jupyter notebook
```

hoặc

```bash
jupyterhub
```

Thao tác này sẽ khởi động một phiên bản Jupyter và URL để truy cập sẽ được hiển thị trong cửa sổ dòng lệnh.

Sau khi truy cập URL, bạn sẽ thấy đề cương khóa học và có thể điều hướng đến bất kỳ `*.ipynb` tệp nào. Ví dụ: `08-building-search-applications/python/oai-solution.ipynb`.

### Chạy trong container

Một lựa chọn thay thế cho việc thiết lập mọi thứ trên máy tính hoặc Codespace là sử dụng [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Thư mục `.devcontainer` đặc biệt trong kho lưu trữ khóa học cho phép VS Code thiết lập dự án bên trong container. Khi không dùng Codespaces, bạn cần cài đặt Docker. Thành thật mà nói, quá trình này cũng khá mất công, vì vậy chúng tôi chỉ khuyến nghị cách này cho những người có kinh nghiệm làm việc với container.

Một trong những cách tốt nhất để bảo mật khóa API khi sử dụng GitHub Codespaces là dùng Codespace Secrets. Hãy làm theo [hướng dẫn quản lý secrets trong Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) để tìm hiểu thêm.


## Bài học và yêu cầu kỹ thuật

Khóa học có các bài học “Tìm hiểu” giải thích các khái niệm về AI tạo sinh và các bài học “Thực hành” với ví dụ mã thực tế bằng cả **Python** và **TypeScript** khi có thể.

Nhiều bài học lập trình sử dụng Azure OpenAI trong Microsoft Foundry. Bạn cần một
đăng ký Azure, một model đủ điều kiện để triển khai và phương thức xác thực được mẫu đó hỗ trợ. Quyền truy cập model, khu vực, hạn mức và vòng đời sẽ khác nhau. Hãy làm theo hướng dẫn
của
[nhà cung cấp](./03-providers.md?WT.mc_id=academic-105485-koreyst) thay vì
giả định rằng mọi tài nguyên đều cho phép dùng khóa API hoặc mọi model trong danh mục đều có thể triển khai.

Mỗi bài học lập trình cũng có một tệp `README.md` để bạn xem mã và kết quả đầu ra mà không cần chạy bất cứ thứ gì.

## Lần đầu sử dụng Azure OpenAI Service

Nếu đây là lần đầu tiên bạn làm việc với Azure OpenAI Service, hãy làm theo hướng dẫn này để [tạo và triển khai tài nguyên Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Lần đầu sử dụng OpenAI API

Nếu đây là lần đầu tiên bạn làm việc với OpenAI API, hãy làm theo hướng dẫn để [tạo và sử dụng giao diện này.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Gặp gỡ những người học khác

Chúng tôi đã tạo các kênh trong máy chủ [Discord Cộng đồng AI](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) chính thức để mọi người gặp gỡ những người học khác. Đây là cách tuyệt vời để kết nối với các doanh nhân, nhà phát triển, sinh viên có cùng chí hướng và bất kỳ ai muốn nâng cao năng lực về AI tạo sinh.

[![Tham gia kênh Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Đội ngũ dự án cũng sẽ có mặt trên máy chủ Discord này để hỗ trợ người học.

## Đóng góp

Khóa học này là một sáng kiến mã nguồn mở. Nếu bạn nhận thấy điểm cần cải thiện hoặc vấn đề, vui lòng tạo [Yêu cầu kéo](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) hoặc gửi [vấn đề trên GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Đội ngũ dự án sẽ theo dõi tất cả đóng góp. Đóng góp cho mã nguồn mở là một cách tuyệt vời để phát triển sự nghiệp trong lĩnh vực AI tạo sinh.

Hầu hết các đóng góp yêu cầu bạn đồng ý với Thỏa thuận cấp phép đóng góp (CLA) tuyên bố rằng bạn có quyền và thực sự cấp cho chúng tôi các quyền sử dụng đóng góp của bạn. Để biết chi tiết, hãy truy cập [trang web CLA, Thỏa thuận cấp phép đóng góp](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Quan trọng: khi dịch văn bản trong kho lưu trữ này, vui lòng không sử dụng dịch máy. Chúng tôi sẽ xác minh bản dịch thông qua cộng đồng, vì vậy chỉ tình nguyện dịch sang những ngôn ngữ mà bạn thành thạo.

Khi bạn gửi yêu cầu kéo, bot CLA sẽ tự động xác định xem bạn có cần cung cấp CLA hay không và thêm thông tin thích hợp vào PR (ví dụ: nhãn, bình luận). Chỉ cần làm theo hướng dẫn do bot cung cấp. Bạn chỉ cần thực hiện việc này một lần cho tất cả kho lưu trữ sử dụng CLA của chúng tôi.

Dự án này đã thông qua [Quy tắc ứng xử mã nguồn mở của Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Để biết thêm thông tin, hãy đọc Câu hỏi thường gặp về Quy tắc ứng xử hoặc liên hệ [Email opencode](mailto:opencode@microsoft.com) nếu bạn có thêm câu hỏi hoặc ý kiến.

## Bắt đầu nào

Bây giờ bạn đã hoàn thành các bước cần thiết để hoàn tất khóa học này, hãy bắt đầu bằng cách tìm hiểu phần [giới thiệu về AI tạo sinh và LLMs](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->