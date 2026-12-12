# Bắt đầu khóa học này

Chúng tôi rất vui khi bạn bắt đầu khóa học này và mong chờ xem bạn sẽ được truyền cảm hứng tạo ra những gì với AI tạo sinh!

Để giúp bạn học tập thành công, trang này trình bày các bước thiết lập, yêu cầu kỹ thuật và nơi bạn có thể nhận trợ giúp nếu cần.

## Các bước thiết lập

Để bắt đầu khóa học này, bạn cần hoàn thành các bước sau.

### 1. Fork kho lưu trữ này

[Fork toàn bộ kho lưu trữ này](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) vào tài khoản GitHub của bạn để có thể thay đổi mã và hoàn thành các thử thách. Bạn cũng có thể [đánh dấu sao (🌟) kho lưu trữ này](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) để dễ tìm kho lưu trữ này và các kho liên quan hơn.

### 2. Tạo codespace

Để tránh mọi vấn đề về phụ thuộc khi chạy mã, chúng tôi khuyên bạn nên học khóa này trong [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

Trong bản fork của bạn: **Code -> Codespaces -> New on main**

![Hộp thoại hiển thị các nút để tạo codespace](../../../translated_images/vi/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Thêm secret cho các ví dụ OpenAI

1. ⚙️ Biểu tượng bánh răng -> Command Pallete-> Codespaces : Manage user secret -> Thêm secret mới.
2. Tên OPENAI_API_KEY, dán khóa của bạn rồi nhấn Save.

Đối với [Bài học 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), hãy bỏ qua bước khóa API này. Các mẫu Python và .NET của bài sử dụng đăng nhập Microsoft Entra ID với một dự án Foundry. Hãy làm theo hướng dẫn thiết lập môi trường và phụ thuộc riêng của bài học, bao gồm Python 3.12 trở lên (khuyến nghị dùng 3.14.11) hoặc .NET 8 SDK trở lên.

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
| VS Code hiển thị “Dev container mounting…”   | Làm mới tab trình duyệt—đôi khi Codespaces bị mất kết nối   |
| Thiếu kernel notebook                   | Menu Notebook ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Hệ thống dựa trên Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Chỉnh sửa `.env` tệp**: Mở `.env` tệp trong trình soạn thảo văn bản (ví dụ: VS Code, Notepad++ hoặc bất kỳ trình soạn thảo nào khác). Thêm các dòng sau vào tệp, thay các phần giữ chỗ bằng endpoint và khóa Microsoft Foundry Models thực tế của bạn (xem [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) để biết cách lấy các thông tin này):

   > **Lưu ý:** Sử dụng [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) cho các mô hình được lưu trữ. [Bài học 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) sử dụng Microsoft Entra ID thay vì khóa API mô hình; hãy làm theo hướng dẫn thiết lập riêng của bài học.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Lưu tệp**: Lưu các thay đổi và đóng trình soạn thảo văn bản.

5. **Cài đặt `python-dotenv`**: Nếu bạn chưa cài đặt, hãy cài đặt `python-dotenv` gói để tải các biến môi trường từ tệp `.env` vào ứng dụng Python. Bạn có thể cài đặt bằng cách sử dụng `pip`:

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

Để chạy các ví dụ Python cục bộ, [hãy cài đặt Python 3.14.11](https://www.python.org/downloads/release/python-31411/) và làm theo [hướng dẫn thiết lập cục bộ](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). Python 3.12 là phiên bản tối thiểu được yêu cầu cho khóa học. Bài học 17 có các phần phụ thuộc riêng; lựa chọn .NET của bài yêu cầu .NET 8 SDK trở lên.

Tiếp theo, để sử dụng kho lưu trữ, bạn cần sao chép nó về máy:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Sau khi đã tải đầy đủ các tệp về máy, bạn có thể bắt đầu!

## Các bước tùy chọn

### Cài đặt Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) là trình cài đặt gọn nhẹ để cài đặt [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python và một số gói khác.
Bản thân Conda là trình quản lý gói, giúp bạn dễ dàng thiết lập và chuyển đổi giữa các [**môi trường ảo**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python và các gói khác. Công cụ này cũng hữu ích khi cài đặt các gói không có sẵn thông qua `pip`.

Bạn có thể làm theo [hướng dẫn cài đặt MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) để thiết lập.

Sau khi cài đặt Miniconda, bạn cần sao chép [kho lưu trữ](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (nếu bạn chưa thực hiện)

Hãy dùng tệp `.devcontainer/environment.yml` được cung cấp. Tệp này chọn phiên bản Python mới nhất
3.14 có bản vá được cung cấp trong kênh `defaults` :

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

Các bản phát hành Conda có thể chậm hơn Python.org. Để sử dụng chính xác bản Python 3.14.11,
hãy làm theo tùy chọn Python gốc trong [hướng dẫn thiết lập cục bộ](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Với bài học có tệp yêu cầu riêng, hãy tạo một môi trường riêng và
cài đặt các yêu cầu đó thay vì trộn lẫn các bộ SDK.

Sau khi hoàn tất, bạn có thể tạo môi trường Conda bằng cách chạy các lệnh bên dưới trong/terminal

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Tham khảo [hướng dẫn về môi trường Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) nếu gặp vấn đề.

### Sử dụng Visual Studio Code với tiện ích hỗ trợ Python

Chúng tôi khuyên bạn nên sử dụng trình soạn thảo [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) cùng với [tiện ích hỗ trợ Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) đã cài đặt cho khóa học này. Tuy nhiên, đây chỉ là đề xuất chứ không phải yêu cầu bắt buộc

> **Lưu ý**: Khi mở kho lưu trữ khóa học trong VS Code, bạn có thể thiết lập dự án bên trong một container. Điều này là nhờ có thư mục [đặc biệt `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) trong kho lưu trữ khóa học. Chúng tôi sẽ nói thêm về việc này sau.

> **Lưu ý**: Sau khi sao chép kho lưu trữ và mở thư mục trong VS Code, ứng dụng sẽ tự động đề xuất bạn cài đặt tiện ích hỗ trợ Python.

> **Lưu ý**: Nếu VS Code đề xuất mở lại kho lưu trữ trong container, hãy từ chối để sử dụng phiên bản Python đã cài đặt cục bộ.

### Sử dụng Jupyter trong trình duyệt

Bạn cũng có thể làm việc với dự án bằng cách sử dụng [môi trường Jupyter](https://jupyter.org?WT.mc_id=academic-105485-koreyst) ngay trong trình duyệt. Cả Jupyter cổ điển và [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) đều cung cấp môi trường phát triển khá thuận tiện với các tính năng như tự động hoàn thành, tô sáng mã, v.v.

Để khởi chạy Jupyter cục bộ, hãy mở terminal/dòng lệnh, chuyển đến thư mục khóa học và chạy:

```bash
jupyter notebook
```

hoặc

```bash
jupyterhub
```

Thao tác này sẽ khởi chạy một phiên bản Jupyter và hiển thị URL để truy cập trong cửa sổ dòng lệnh.

Sau khi truy cập URL, bạn sẽ thấy đề cương khóa học và có thể điều hướng đến bất kỳ `*.ipynb` tệp nào. Ví dụ: `08-building-search-applications/python/oai-solution.ipynb`.

### Chạy trong container

Một lựa chọn thay thế cho việc thiết lập mọi thứ trên máy tính hoặc Codespace là sử dụng [container](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). Thư mục `.devcontainer` đặc biệt trong kho lưu trữ khóa học cho phép VS Code thiết lập dự án bên trong container. Nếu không dùng Codespaces, bạn sẽ cần cài đặt Docker; nói thật thì việc này cũng khá mất công, nên chúng tôi chỉ khuyên dùng cách này cho những người đã có kinh nghiệm làm việc với container.

Một trong những cách tốt nhất để bảo vệ khóa API khi sử dụng GitHub Codespaces là dùng Codespace Secrets. Vui lòng xem hướng dẫn [quản lý secrets trong Codespaces](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) để tìm hiểu thêm.


## Bài học và yêu cầu kỹ thuật

Khóa học có các bài học “Tìm hiểu” giải thích các khái niệm về AI tạo sinh và các bài học “Thực hành” với ví dụ mã thực tế bằng cả **Python** và **TypeScript** nếu có thể.

Trong các bài học lập trình, chúng tôi sử dụng Azure OpenAI trong Microsoft Foundry. Bạn sẽ cần đăng ký Azure và khóa API. Quyền truy cập được mở — không cần đăng ký yêu cầu — vì vậy bạn có thể [tạo tài nguyên Microsoft Foundry và triển khai một mô hình](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) để lấy endpoint và khóa của mình.

Mỗi bài học lập trình cũng bao gồm một tệp `README.md` để bạn có thể xem mã và kết quả mà không cần chạy bất cứ thứ gì.

## Sử dụng Azure OpenAI Service lần đầu tiên

Nếu đây là lần đầu tiên bạn làm việc với Azure OpenAI service, vui lòng làm theo hướng dẫn này để biết cách [tạo và triển khai tài nguyên Azure OpenAI Service.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Sử dụng OpenAI API lần đầu tiên

Nếu đây là lần đầu tiên bạn sử dụng OpenAI API, vui lòng làm theo hướng dẫn về cách [tạo và sử dụng Giao diện.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Gặp gỡ những người học khác

Chúng tôi đã tạo các kênh trong [máy chủ Discord AI Community chính thức](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) để mọi người gặp gỡ những người học khác. Đây là cách tuyệt vời để kết nối với những doanh nhân, nhà phát triển, sinh viên có cùng chí hướng và bất kỳ ai muốn nâng cao kỹ năng về AI tạo sinh.

[![Tham gia kênh Discord](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

Nhóm dự án cũng sẽ có mặt trên máy chủ Discord này để hỗ trợ người học.

## Đóng góp

Khóa học này là một sáng kiến mã nguồn mở. Nếu bạn thấy điểm nào cần cải thiện hoặc gặp sự cố, vui lòng tạo [Pull Request](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) hoặc gửi [vấn đề trên GitHub](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

Nhóm dự án sẽ theo dõi mọi đóng góp. Đóng góp cho mã nguồn mở là cách tuyệt vời để phát triển sự nghiệp trong lĩnh vực AI tạo sinh.

Hầu hết các đóng góp đều yêu cầu bạn đồng ý với Thỏa thuận cấp phép dành cho người đóng góp (CLA) xác nhận rằng bạn có quyền và thực sự cấp cho chúng tôi quyền sử dụng đóng góp của mình. Để biết chi tiết, hãy truy cập [trang web CLA, Thỏa thuận cấp phép dành cho người đóng góp](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Quan trọng: khi dịch văn bản trong kho lưu trữ này, vui lòng không sử dụng dịch máy. Chúng tôi sẽ xác minh bản dịch thông qua cộng đồng, vì vậy vui lòng chỉ tình nguyện dịch sang những ngôn ngữ mà bạn thông thạo.

Khi bạn gửi pull request, CLA-bot sẽ tự động xác định xem bạn có cần cung cấp CLA hay không và gắn thông tin phù hợp vào PR (ví dụ: nhãn, bình luận). Chỉ cần làm theo hướng dẫn do bot cung cấp. Bạn chỉ cần thực hiện việc này một lần cho tất cả kho lưu trữ sử dụng CLA của chúng tôi.

Dự án này đã áp dụng [Quy tắc ứng xử mã nguồn mở của Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). Để biết thêm thông tin, hãy đọc Câu hỏi thường gặp về Quy tắc ứng xử hoặc liên hệ [Email opencode](mailto:opencode@microsoft.com) nếu có thêm câu hỏi hoặc ý kiến.

## Bắt đầu thôi

Giờ đây, bạn đã hoàn thành các bước cần thiết cho khóa học này, hãy bắt đầu bằng cách tìm hiểu [giới thiệu về AI tạo sinh và LLM](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->