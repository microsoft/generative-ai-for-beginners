# Thiết lập cục bộ 🖥️

**Hãy dùng hướng dẫn này nếu bạn muốn chạy mọi thứ trên máy tính xách tay của mình.**   
Bạn có hai lựa chọn: **(A) Python gốc + môi trường ảo** hoặc **(B) Dev Container của VS Code với Docker**.  
Hãy chọn cách nào bạn thấy dễ hơn—cả hai đều dẫn đến cùng một nội dung học.

**Mã chạy cục bộ và suy luận cục bộ là hai việc khác nhau.** Các tùy chọn bên dưới cài đặt
các công cụ của khóa học trên máy bạn; các ví dụ trên đám mây vẫn cần nhà cung cấp tương ứng. Để suy luận
trên thiết bị, hãy dùng môi trường gốc và [công cụ chẩn đoán Foundry Local](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
Codespaces không thể truy cập địa chỉ loopback của máy tính xách tay bạn, còn địa chỉ của một vùng chứa
`localhost` là địa chỉ của chính vùng chứa đó, không phải của máy chủ.

## 1. Điều kiện tiên quyết

| Công cụ               | Phiên bản / Ghi chú                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) được khuyến nghị; tối thiểu là Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) dành cho các ví dụ TypeScript trong bài 6–9 và 11 |
| **Git**            | Mới nhất (có sẵn trong Xcode / Git for Windows / trình quản lý gói Linux)                   |
| **VS Code**        | Không bắt buộc nhưng được khuyến nghị <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Chỉ* dành cho Tùy chọn B. Cài đặt miễn phí: <https://docs.docker.com/desktop/>                |

> 💡 **Mẹo** – Kiểm tra công cụ trong cửa sổ dòng lệnh:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Đối với các ví dụ TypeScript, hãy kiểm tra `node --version` trước khi cài đặt các phần phụ thuộc. Trong thư mục của từng ví dụ, hãy chạy `npm ci`, `npm run build`, rồi `npm start`. Hãy giữ lại trình biên dịch TypeScript 5 đi kèm: các ví dụ sử dụng `ts-node`, API trình biên dịch này không có trong TypeScript 7.

Python 3.14 nhận các bản sửa lỗi và bản vá bảo mật từ dự án Python. Python
3.12 và 3.13 vẫn được hỗ trợ các bản vá bảo mật, nhưng không phải là lựa chọn được khuyến nghị
để bắt đầu một môi trường mới. Hãy xem [trạng thái phiên bản Python](https://devguide.python.org/versions/)
khi chọn trình thông dịch.

Hãy bắt đầu với phiên bản được khuyến nghị thay vì cho rằng bản Python mới hơn
đã có gói cho mọi bài học. Cụ thể, thư viện FAISS được dùng trong Bài 20
cần có bản dựng tương thích với phiên bản Python và hệ điều hành của bạn.

## 2. Tùy chọn A – Python gốc (nhanh nhất)

### Bước 1: Sao chép kho lưu trữ này

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Bước 2: Tạo và kích hoạt môi trường ảo

Trước tiên, hãy chạy `python --version` để kiểm tra trình thông dịch mà cửa sổ dòng lệnh đang dùng.
Nếu bạn đang nâng cấp một môi trường hiện có, hãy tạo môi trường mới bằng bản cài đặt
Python mới thay vì sao chép môi trường cũ. Môi trường ảo
giữ các gói của khóa học này tách biệt với những dự án khác.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Dấu nhắc sẽ bắt đầu bằng (.venv)—điều đó có nghĩa là bạn đang ở trong môi trường ảo.

### Bước 3: Cài đặt các phần phụ thuộc

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Nếu một bài học có `requirements.txt`riêng, hãy tạo một môi trường ảo riêng
cho bài học đó và cài đặt tệp này thay thế. Như vậy, các phiên bản SDK của bài học được giữ cùng nhau;
ví dụ, Bài 17 sử dụng ngăn xếp Agent Framework được ghim phiên bản riêng.

Chuyển đến Mục 3 về [khóa API](#3-add-your-api-keys)

## 2. Tùy chọn B – Dev Container của VS Code (Docker)

Chúng tôi đã thiết lập kho lưu trữ và khóa học này bằng một [vùng chứa phát triển](https://containers.dev?WT.mc_id=academic-105485-koreyst) để giữ lại các công cụ .NET, Node.js và Java của ảnh Universal, đồng thời chọn Python 3.14.11. Cấu hình nằm trong `.devcontainer/devcontainer.json`. Khi mở sổ tay, hãy chọn nhân **Python (khóa học GenAI)** .

>**Tại sao nên chọn cách này?**
>Môi trường giống hệt Codespaces; không bị lệch phiên bản phần phụ thuộc.

### Bước 0: Cài đặt các thành phần bổ sung

Docker Desktop – xác nhận ```docker --version``` hoạt động.
Phần mở rộng Remote – Containers của VS Code (ID: ms-vscode-remote.remote-containers).

### Bước 1: Mở kho lưu trữ trong VS Code

Tệp ▸ Mở thư mục… → generative-ai-for-beginners

VS Code phát hiện .devcontainer/ và hiện lời nhắc.

### Bước 2: Mở lại trong vùng chứa

Nhấp vào “Mở lại trong vùng chứa”. Lần dựng đầu tiên có thể mất vài phút trong khi Python và các gói của khóa học được cài đặt.
Khi dấu nhắc trong cửa sổ dòng lệnh xuất hiện, bạn đang ở trong vùng chứa.

## 2. Tùy chọn C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) là trình cài đặt gọn nhẹ để cài [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python và một vài gói.
Bản thân Conda là trình quản lý gói, giúp bạn dễ dàng thiết lập và chuyển đổi giữa các [**môi trường ảo**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) Python và các gói. Công cụ này cũng hữu ích khi cài đặt các gói không có sẵn qua `pip`.

### Bước 0: Cài đặt Miniconda

Làm theo [hướng dẫn cài đặt MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) để thiết lập.

```bash
conda --version
```

### Bước 1: Tạo môi trường ảo

Sử dụng tệp `.devcontainer/environment.yml` được cung cấp ở thư mục gốc của kho lưu trữ.

### Bước 2: Điền thông tin vào tệp môi trường

Tệp này chọn bản vá Python 3.14 mới nhất hiện có trong kênh `defaults`
của Conda. Các gói Conda có thể được phát hành muộn hơn bản phát hành trên Python.org; hãy dùng Tùy chọn A
nếu bạn cần dùng ngay trình thông dịch Python 3.14.11 chính xác.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Bước 3: Tạo môi trường Conda

Chạy các lệnh bên dưới trong cửa sổ dòng lệnh/terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Tham khảo [hướng dẫn về môi trường Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) nếu bạn gặp vấn đề.

## 2. Tùy chọn D – Jupyter cổ điển / Jupyter Lab (trong trình duyệt)

> **Dành cho ai?**  
> Bất kỳ ai yêu thích giao diện Jupyter cổ điển hoặc muốn chạy sổ tay mà không cần VS Code.  

### Bước 1: Đảm bảo Jupyter đã được cài đặt

Để khởi động Jupyter cục bộ, hãy mở cửa sổ dòng lệnh/di chuyển đến thư mục khóa học, rồi chạy lệnh:

```bash
jupyter notebook
```

hoặc

```bash
jupyterhub
```

Thao tác này sẽ khởi động một phiên bản Jupyter và hiển thị URL để truy cập trong cửa sổ dòng lệnh.

Sau khi truy cập URL, bạn sẽ thấy đề cương khóa học và có thể điều hướng đến bất kỳ `*.ipynb` tệp nào. Ví dụ: `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Thêm khóa API

Việc giữ an toàn và bảo mật cho khóa API rất quan trọng khi xây dựng bất kỳ loại ứng dụng nào. Chúng tôi khuyến nghị không lưu trực tiếp khóa API trong mã. Đưa những thông tin đó lên kho lưu trữ công khai có thể gây ra vấn đề bảo mật và thậm chí phát sinh chi phí ngoài ý muốn nếu kẻ xấu sử dụng chúng.
Dưới đây là hướng dẫn từng bước để tạo tệp `.env` cho Python và thêm thông tin xác thực Microsoft Foundry Models của bạn:

> **Lưu ý:** Phần này cấu hình các ví dụ [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) dùng khóa API. Nếu tài nguyên của bạn đã tắt khóa API, đừng bật khóa chỉ để làm theo khóa học: hãy dùng thiết lập không cần khóa của [Bài 06](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) hoặc [Bài 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). Foundry Local không cần khóa đám mây, nhưng việc tải xuống mô hình/lúc đầu cần kết nối mạng và thời gian hỗ trợ bản xem trước vẫn chưa được xác minh.

1. **Điều hướng đến thư mục dự án**: Mở cửa sổ dòng lệnh hoặc dấu nhắc lệnh rồi chuyển đến thư mục gốc của dự án, nơi bạn muốn tạo `.env` tệp.

   ```bash
   cd path/to/your/project
   ```

2. **Tạo `.env` tệp**: Dùng trình soạn thảo văn bản bạn muốn để tạo một tệp mới có tên `.env`. Nếu dùng dòng lệnh, bạn có thể sử dụng `touch` (trên các hệ thống dựa trên Unix) hoặc `echo` (trên Windows):

   Hệ thống dựa trên Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Chỉnh sửa `.env` tệp**: Mở tệp `.env` bằng trình soạn thảo văn bản (ví dụ: VS Code, Notepad++ hoặc bất kỳ trình soạn thảo nào khác). Thêm các dòng sau vào tệp, thay phần giữ chỗ bằng điểm cuối dự án Microsoft Foundry và khóa API thực tế của bạn:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Lưu tệp**: Lưu thay đổi rồi đóng trình soạn thảo văn bản.

5. **Cài đặt `python-dotenv`**: Nếu chưa cài đặt, bạn cần cài `python-dotenv` gói để nạp các biến môi trường từ tệp `.env` vào ứng dụng Python của mình. Bạn có thể cài đặt gói này bằng lệnh `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Nạp biến môi trường trong tập lệnh Python**: Trong tập lệnh Python, hãy dùng gói `python-dotenv` để nạp các biến môi trường từ tệp `.env` :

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

Vậy là xong! Bạn đã tạo thành công tệp `.env` , thêm thông tin xác thực Microsoft Foundry Models và nạp chúng vào ứng dụng Python của mình.

🔐 Đừng bao giờ đưa .env vào kho lưu trữ—tệp này đã có trong .gitignore.
Hướng dẫn đầy đủ cho từng nhà cung cấp có tại [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Tiếp theo là gì?

| Tôi muốn…          | Đi đến…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Bắt đầu Bài 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Thiết lập nhà cung cấp LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Gặp gỡ những người học khác | [Tham gia Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Khắc phục sự cố

| Triệu chứng                                   | Cách khắc phục                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Thêm Python vào PATH hoặc mở lại cửa sổ dòng lệnh sau khi cài đặt            |
| `pip` không thể dựng wheel (Windows)       | `pip install --upgrade pip setuptools wheel` rồi thử lại.        |
| `ModuleNotFoundError: dotenv`             | Chạy `pip install -r requirements.txt` (chưa cài đặt env).   |
| Dựng Docker thất bại *Không còn dung lượng*        | Docker Desktop ▸ *Cài đặt* ▸ *Tài nguyên* → tăng dung lượng đĩa. |
| VS Code liên tục nhắc mở lại         | Có thể bạn đang bật cả hai Tùy chọn; hãy chọn một (venv **hoặc** vùng chứa)|
| Lỗi OpenAI 401 / lỗi 429                   | Kiểm tra `OPENAI_API_KEY` giá trị / giới hạn tốc độ yêu cầu.             |
| Conda không tìm thấy phiên bản Python được yêu cầu    | Kiểm tra các phiên bản hiện có trong kênh đã chọn hoặc dùng Tùy chọn A để cài bản phát hành từ Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->