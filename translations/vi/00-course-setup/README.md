# Bắt đầu với khóa học này

Chúng tôi rất vui mừng khi bạn bắt đầu khóa học này và khám phá những gì bạn có cảm hứng tạo ra bằng AI tạo sinh!

Để đảm bảo bạn thành công, trang này trình bày các bước thiết lập, yêu cầu kỹ thuật và nơi bạn có thể nhận trợ giúp nếu cần.

## Các bước thiết lập

Để bắt đầu khóa học này, bạn cần hoàn thành các bước sau.

### 1. Tạo fork của repo này

[Tạo fork cho toàn bộ repo này](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) vào tài khoản GitHub của bạn để có thể thay đổi bất kỳ mã nào và hoàn thành các thử thách. Bạn cũng có thể [đánh dấu sao (🌟) cho repo này](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) để dễ tìm thấy repo này và các repo liên quan hơn.

### 2. Tạo codespace

Để tránh mọi vấn đề về phần phụ thuộc khi chạy mã, chúng tôi khuyên bạn nên thực hiện khóa học này trong [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Trong fork của bạn: **Code -> Codespaces -> New on main**

![Hộp thoại hiển thị các nút để tạo codespace](../../../translated_images/vi/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Thêm secret cho các ví dụ OpenAI

1. ⚙️ Biểu tượng bánh răng -> Bảng lệnh-> Codespaces : Quản lý secret người dùng -> Thêm secret mới.
2. Đặt tên OPENAI_API_KEY, dán khóa của bạn, rồi nhấn Save.

Với [Bài học 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), hãy bỏ qua bước khóa API này. Các ví dụ Python và .NET của bài học sử dụng tính năng đăng nhập Microsoft Entra ID với một dự án Foundry. Hãy làm theo hướng dẫn riêng của bài học về phần phụ thuộc và thiết lập môi trường, bao gồm Python 3.11+ hoặc .NET 8 SDK trở lên.

### 3.  Tiếp theo là gì?

| Tôi muốn…          | Đi đến…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Bắt đầu Bài học 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Làm việc ngoại tuyến        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| Thiết lập nhà cung cấp LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Gặp gỡ những người học khác | [Tham gia Discord của chúng tôi](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Khắc phục sự cố


| Triệu chứng                                   | Cách khắc phục                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| Quá trình tạo container bị kẹt > 10 phút            | **Codespaces ➜ “Rebuild Container”**                            |
| `python: command not found`               | Terminal chưa kết nối; nhấp vào **+** ➜ *bash*                    |
| `401 Unauthorized` từ OpenAI            | `OPENAI_API_KEY` không đúng / đã hết hạn                                |
| VS Code hiển thị “Dev container mounting…”   | Làm mới thẻ trình duyệt—Codespaces đôi khi mất kết nối   |
| Thiếu kernel của notebook                   | Menu Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Hệ thống dựa trên Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Chỉnh sửa tệp `.env`**: Mở tệp `.env` bằng trình soạn thảo văn bản (ví dụ: VS Code, Notepad++ hoặc bất kỳ trình soạn thảo nào khác). Thêm các dòng sau vào tệp, thay thế phần giữ chỗ bằng endpoint và khóa Microsoft Foundry Models thực tế của bạn (xem [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) để biết cách lấy các thông tin này):

   > **Lưu ý:** Sử dụng [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) cho các mô hình được lưu trữ. [Bài học 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) sử dụng Microsoft Entra ID thay vì khóa API mô hình; hãy làm theo hướng dẫn thiết lập riêng của bài học.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Lưu tệp**: Lưu các thay đổi rồi đóng trình soạn thảo văn bản.

5. **Cài đặt `python-dotenv`**: Nếu chưa cài đặt, bạn cần cài gói `python-dotenv` để tải các biến môi trường từ tệp `.env` vào ứng dụng Python. Bạn có thể cài đặt gói này bằng `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Tải biến môi trường trong tập lệnh Python**: Trong tập lệnh Python, hãy dùng gói `python-dotenv` để tải các biến môi trường từ tệp `.env`:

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

Vậy là xong! Bạn đã tạo thành công tệp `.env`, thêm thông tin xác thực Microsoft Foundry Models và tải chúng vào ứng dụng Python của mình.

## Cách chạy trên máy tính của bạn

Để chạy các ví dụ Python trên máy cục bộ, hãy [cài đặt Python](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) và kiểm tra các yêu cầu của bài học. Bài học 17 yêu cầu Python 3.11+ và các phần phụ thuộc riêng; lựa chọn thay thế .NET của bài học yêu cầu .NET 8 SDK trở lên.

Để sử dụng repo, bạn cần sao chép repo về máy:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Sau khi đã có đầy đủ mọi thứ, bạn có thể bắt đầu!

## Các bước tùy chọn

### Cài đặt Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) là một trình cài đặt gọn nhẹ để cài đặt [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python cũng như một số gói.
Bản thân Conda là một trình quản lý gói, giúp bạn dễ dàng thiết lập và chuyển đổi giữa các [**môi trường ảo**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python và các gói khác nhau. Công cụ này cũng hữu ích khi cài đặt các gói không có trên `pip`.

Bạn có thể làm theo [hướng dẫn cài đặt MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) để thiết lập.

Sau khi cài đặt Miniconda, bạn cần sao chép [repo](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) về máy (nếu bạn chưa thực hiện)

Tiếp theo, bạn cần tạo một môi trường ảo. Để thực hiện việc này bằng Conda, hãy tạo một tệp môi trường mới (_environment.yml_). Nếu bạn đang làm theo hướng dẫn bằng Codespaces, hãy tạo tệp này trong thư mục `.devcontainer`, tức là `.devcontainer/environment.yml`.

Hãy điền đoạn mã bên dưới vào tệp môi trường:

```yml
name: <environment-name>
channels:
  - defaults
  - microsoft
dependencies:
  - python=<python-version>
  - openai
  - python-dotenv
  - pip
  - pip:
      - azure-ai-ml
```

Nếu bạn gặp lỗi khi dùng conda, bạn có thể cài đặt thủ công các thư viện Microsoft AI bằng lệnh sau trong terminal.

```
conda install -c microsoft azure-ai-ml
```

Tệp môi trường chỉ định các phần phụ thuộc cần thiết. `<environment-name>` là tên bạn muốn đặt cho môi trường Conda, còn `<python-version>` là phiên bản Python bạn muốn sử dụng. Với Bài học 17, hãy chọn `3.11` trở lên và cài đặt các yêu cầu riêng của bài học thay vì chỉ dựa vào môi trường chung này.

Sau khi hoàn tất, bạn có thể tạo môi trường Conda bằng cách chạy các lệnh bên dưới trong dòng lệnh/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Tham khảo [hướng dẫn về môi trường Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) nếu bạn gặp bất kỳ vấn đề nào.

### Sử dụng Visual Studio Code cùng tiện ích hỗ trợ Python

Chúng tôi khuyên bạn nên sử dụng trình soạn thảo [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) có cài đặt [tiện ích hỗ trợ Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) cho khóa học này. Tuy nhiên, đây chỉ là đề xuất chứ không phải yêu cầu bắt buộc

> **Lưu ý**: Khi mở repo khóa học trong VS Code, bạn có tùy chọn thiết lập dự án bên trong container. Điều này là nhờ thư mục [`.devcontainer` đặc biệt](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) có trong repo khóa học. Sẽ nói thêm về việc này sau.

> **Lưu ý**: Sau khi sao chép repo về máy và mở thư mục trong VS Code, ứng dụng sẽ tự động đề xuất bạn cài đặt tiện ích hỗ trợ Python.

> **Lưu ý**: Nếu VS Code đề xuất mở lại repo trong container, hãy từ chối yêu cầu này để sử dụng phiên bản Python đã cài đặt trên máy cục bộ.

### Sử dụng Jupyter trong trình duyệt

Bạn cũng có thể làm việc với dự án bằng [môi trường Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ngay trong trình duyệt. Cả Jupyter cổ điển và [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) đều cung cấp môi trường phát triển khá dễ chịu với các tính năng như tự động hoàn thành, tô sáng mã, v.v.

Để khởi động Jupyter trên máy cục bộ, hãy mở terminal/dòng lệnh, chuyển đến thư mục khóa học rồi thực thi:

```bash
jupyter notebook
```

hoặc

```bash
jupyterhub
```

Thao tác này sẽ khởi động một phiên bản Jupyter và URL để truy cập phiên bản đó sẽ hiển thị trong cửa sổ dòng lệnh.

Sau khi truy cập URL, bạn sẽ thấy đề cương khóa học và có thể đi đến bất kỳ tệp `*.ipynb` nào. Ví dụ: `08-building-search-applications/python/oai-solution.ipynb`.

### Chạy trong container

Một lựa chọn thay thế cho việc thiết lập mọi thứ trên máy tính hoặc Codespace của bạn là sử dụng [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Thư mục `.devcontainer` đặc biệt trong repo khóa học cho phép VS Code thiết lập dự án bên trong container. Nếu không dùng Codespaces, bạn cần cài đặt Docker; thực tế thì việc này đòi hỏi một chút công sức, nên chúng tôi chỉ khuyên dùng cho những ai có kinh nghiệm làm việc với container.

Một trong những cách tốt nhất để bảo mật khóa API khi sử dụng GitHub Codespaces là dùng Codespace Secrets. Hãy làm theo hướng dẫn [quản lý secret trong Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) để tìm hiểu thêm.


## Bài học và yêu cầu kỹ thuật

Khóa học có các bài học "Tìm hiểu" giải thích các khái niệm về AI tạo sinh và các bài học "Thực hành" với ví dụ mã thực tế bằng cả **Python** và **TypeScript** khi có thể.

Trong các bài học lập trình, chúng tôi sử dụng Azure OpenAI trong Microsoft Foundry. Bạn sẽ cần đăng ký Azure và có khóa API. Mọi người đều có thể truy cập mà không cần đăng ký trước, vì vậy bạn có thể [tạo tài nguyên Microsoft Foundry và triển khai một mô hình](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) để lấy endpoint và khóa.

Mỗi bài học lập trình cũng có tệp `README.md` để bạn xem mã và kết quả mà không cần chạy bất kỳ thứ gì.

## Sử dụng Azure OpenAI Service lần đầu tiên

Nếu đây là lần đầu tiên bạn làm việc với Azure OpenAI Service, hãy làm theo hướng dẫn này để [tạo và triển khai tài nguyên Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Sử dụng OpenAI API lần đầu tiên

Nếu đây là lần đầu tiên bạn làm việc với OpenAI API, hãy làm theo hướng dẫn để [tạo và sử dụng Giao diện.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Gặp gỡ những người học khác

Chúng tôi đã tạo các kênh trong máy chủ [AI Community Discord chính thức](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) để mọi người gặp gỡ những người học khác. Đây là cách tuyệt vời để kết nối với những doanh nhân, nhà phát triển, sinh viên có cùng chí hướng và bất kỳ ai muốn nâng cao kỹ năng về AI tạo sinh.

[![Tham gia kênh Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Nhóm dự án cũng sẽ có mặt trên máy chủ Discord này để hỗ trợ người học.

## Đóng góp

Khóa học này là một sáng kiến mã nguồn mở. Nếu bạn nhận thấy điểm cần cải thiện hoặc vấn đề, vui lòng tạo [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) hoặc gửi [vấn đề trên GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Nhóm dự án sẽ theo dõi tất cả các đóng góp. Đóng góp cho mã nguồn mở là một cách tuyệt vời để phát triển sự nghiệp của bạn trong lĩnh vực AI tạo sinh.

Hầu hết các đóng góp đều yêu cầu bạn đồng ý với Thỏa thuận cấp phép cho người đóng góp (CLA), xác nhận rằng bạn có quyền và thực sự cấp cho chúng tôi quyền sử dụng đóng góp của bạn. Để biết chi tiết, hãy truy cập [trang web CLA, Thỏa thuận cấp phép cho người đóng góp](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Quan trọng: khi dịch văn bản trong repo này, vui lòng đảm bảo không sử dụng công cụ dịch máy. Chúng tôi sẽ xác minh bản dịch thông qua cộng đồng, vì vậy vui lòng chỉ tình nguyện dịch sang những ngôn ngữ mà bạn thành thạo.

Khi bạn gửi pull request, CLA-bot sẽ tự động xác định xem bạn có cần cung cấp CLA hay không và thêm thông tin thích hợp vào PR (ví dụ: nhãn, bình luận). Chỉ cần làm theo hướng dẫn do bot cung cấp. Bạn chỉ cần thực hiện việc này một lần cho tất cả repo sử dụng CLA của chúng tôi.

Dự án này đã áp dụng [Quy tắc ứng xử mã nguồn mở của Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Để biết thêm thông tin, hãy đọc Câu hỏi thường gặp về Quy tắc ứng xử hoặc liên hệ [Email opencode](mailto:opencode@microsoft.com) nếu bạn có thêm câu hỏi hoặc ý kiến.

## Bắt đầu thôi

Giờ đây, khi đã hoàn thành các bước cần thiết cho khóa học này, hãy bắt đầu bằng cách tìm hiểu [giới thiệu về AI tạo sinh và LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->