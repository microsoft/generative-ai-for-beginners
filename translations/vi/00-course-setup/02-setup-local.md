# Cài đặt cục bộ 🖥️

**Hãy dùng hướng dẫn này nếu bạn muốn chạy mọi thứ trên laptop của mình.**   
Bạn có hai lựa chọn: **(A) Python nguyên bản + môi trường ảo** hoặc **(B) Dev Container của VS Code với Docker**.  
Chọn cách nào bạn thấy dễ hơn—cả hai đều dẫn đến cùng các bài học.

## 1. Điều kiện tiên quyết

| Công cụ               | Phiên bản / Ghi chú                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) khuyến nghị; tối thiểu Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) cho các ví dụ TypeScript trong bài 6-9 và 11 |
| **Git**            | Mới nhất (đi kèm với Xcode / Git cho Windows / trình quản lý gói Linux)                   |
| **VS Code**        | Không bắt buộc nhưng được khuyến nghị <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Chỉ* dành cho Lựa chọn B. Cài đặt miễn phí: <https://docs.docker.com/desktop/>                |

> 💡 **Mẹo** – Kiểm tra công cụ trong terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Đối với các ví dụ TypeScript, hãy kiểm tra `node --version` trước khi cài đặt các phần phụ thuộc. Trong thư mục của từng ví dụ, chạy `npm ci`, `npm run build`, và `npm start`. Giữ trình biên dịch TypeScript 5 đi kèm: các ví dụ sử dụng `ts-node`, vốn cần API trình biên dịch không có trong TypeScript 7.

Python 3.14 nhận các bản sửa lỗi và cập nhật bảo mật từ dự án Python. Python
3.12 và 3.13 vẫn được hỗ trợ cập nhật bảo mật, nhưng không phải là lựa chọn
khởi đầu được khuyến nghị cho môi trường mới. Hãy xem [Tình trạng phiên bản Python](https://devguide.python.org/versions/)
khi chọn trình thông dịch.

Hãy bắt đầu bằng phiên bản được khuyến nghị thay vì cho rằng bản Python mới hơn
có sẵn gói cho mọi bài học. Cụ thể, thư viện FAISS dùng trong Bài 20
cần có bản dựng dành cho phiên bản Python và hệ điều hành của bạn.

## 2. Lựa chọn A – Python nguyên bản (nhanh nhất)

### Bước 1 Sao chép repo này

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Bước 2 Tạo và kích hoạt môi trường ảo

Trước tiên, chạy `python --version` để kiểm tra trình thông dịch mà terminal của bạn đang dùng.
Nếu bạn đang nâng cấp môi trường hiện có, hãy tạo môi trường mới bằng bản cài đặt
Python mới thay vì sao chép môi trường cũ. Môi trường ảo
giữ riêng các gói của khóa học này với các dự án khác.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Dấu nhắc hiện sẽ bắt đầu bằng (.venv)—điều đó có nghĩa là bạn đang ở trong môi trường.

### Bước 3 Cài đặt các phần phụ thuộc

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Nếu một bài học có tệp `requirements.txt`riêng, hãy tạo môi trường ảo riêng
cho bài học đó và cài đặt tệp đó. Như vậy các phiên bản SDK của bài học được giữ đồng bộ;
ví dụ, Bài 17 sử dụng bộ Agent Framework được ghim phiên bản riêng.

Chuyển đến Mục 3 về [khóa API](#3-add-your-api-keys)

## 2. Lựa chọn B – VS Code Dev Container (Docker)

Chúng tôi đã thiết lập kho lưu trữ và khóa học này với một [vùng chứa phát triển](https://containers.dev?WT.mc_id=academic-105485-koreyst) giúp giữ lại các công cụ .NET, Node.js và Java của ảnh Universal, đồng thời chọn Python 3.14.11. Cấu hình nằm trong `.devcontainer/devcontainer.json`. Khi mở sổ tay, hãy chọn nhân **Python (GenAI course)** .

>**Vì sao nên chọn cách này?**
>Môi trường giống hệt Codespaces; không bị lệch phụ thuộc.

### Bước 0 Cài đặt các tiện ích bổ sung

Docker Desktop – xác nhận ```docker --version``` hoạt động.
Phần mở rộng VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Bước 1 Mở repo trong VS Code

Tệp ▸ Mở thư mục… → generative-ai-for-beginners

VS Code phát hiện .devcontainer/ và hiện lời nhắc.

### Bước 2 Mở lại trong container

Nhấp “Mở lại trong Container”. Lần dựng đầu tiên có thể mất vài phút trong khi Python và các gói của khóa học được cài đặt.
Khi dấu nhắc terminal xuất hiện, bạn đang ở trong container.

## 2. Lựa chọn C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) là trình cài đặt gọn nhẹ để cài đặt [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python cũng như một vài gói.
Bản thân Conda là trình quản lý gói, giúp dễ dàng thiết lập và chuyển đổi giữa các môi trường Python [**ảo**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) và các gói. Nó cũng hữu ích khi cài đặt các gói không có sẵn qua `pip`.

### Bước 0 Cài đặt Miniconda

Làm theo [hướng dẫn cài đặt MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) để thiết lập.

```bash
conda --version
```

### Bước 1 Tạo môi trường ảo

Dùng tệp `.devcontainer/environment.yml` được cung cấp từ thư mục gốc của repo.

### Bước 2 Điền thông tin vào tệp môi trường

Tệp này chọn bản vá Python 3.14 mới nhất có trong `defaults`
kênh. Các gói Conda có thể phát hành muộn hơn bản phát hành Python.org; hãy dùng Lựa chọn A
nếu bạn cần ngay trình thông dịch Python 3.14.11 chính xác.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### Bước 3 Tạo môi trường Conda

Chạy các lệnh bên dưới trong/terminal dòng lệnh

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Tham khảo [hướng dẫn môi trường Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) nếu bạn gặp vấn đề.

## 2. Lựa chọn D – Jupyter cổ điển / Jupyter Lab (trong trình duyệt)

> **Dành cho ai?**  
> Bất kỳ ai yêu thích giao diện Jupyter cổ điển hoặc muốn chạy sổ tay mà không cần VS Code.  

### Bước 1 Đảm bảo đã cài Jupyter

Để khởi động Jupyter cục bộ, hãy mở terminal/dòng lệnh, chuyển đến thư mục khóa học và chạy:

```bash
jupyter notebook
```

hoặc

```bash
jupyterhub
```

Thao tác này sẽ khởi động một phiên Jupyter và URL để truy cập sẽ hiển thị trong cửa sổ dòng lệnh.

Sau khi truy cập URL, bạn sẽ thấy đề cương khóa học và có thể điều hướng đến bất kỳ `*.ipynb` tệp nào. Ví dụ, `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Thêm khóa API

Giữ an toàn và bảo mật cho khóa API là điều quan trọng khi xây dựng bất kỳ loại ứng dụng nào. Chúng tôi khuyến nghị không lưu trực tiếp khóa API trong mã. Việc commit các thông tin đó vào kho lưu trữ công khai có thể gây ra vấn đề bảo mật và thậm chí phát sinh chi phí ngoài ý muốn nếu kẻ xấu sử dụng.
Dưới đây là hướng dẫn từng bước về cách tạo tệp `.env` cho Python và thêm thông tin xác thực Microsoft Foundry Models của bạn:

> **Lưu ý:** Hướng dẫn này sử dụng [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Bài 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) sử dụng cùng yêu cầu phiên bản Python tối thiểu và xác thực Microsoft Entra ID thay vì khóa API mô hình; hãy làm theo hướng dẫn thiết lập riêng của bài đó. Bạn muốn làm việc hoàn toàn ngoại tuyến? Xem [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Điều hướng đến thư mục dự án**: Mở terminal hoặc dấu nhắc lệnh và điều hướng đến thư mục gốc của dự án, nơi bạn muốn tạo tệp `.env` .

   ```bash
   cd path/to/your/project
   ```

2. **Tạo `.env` tệp**: Dùng trình soạn thảo văn bản bạn muốn để tạo tệp mới có tên `.env`. Nếu dùng dòng lệnh, bạn có thể dùng `touch` (trên hệ thống Unix) hoặc `echo` (trên Windows):

   Hệ thống Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Chỉnh sửa `.env` tệp**: Mở tệp `.env` trong trình soạn thảo văn bản (ví dụ VS Code, Notepad++ hoặc bất kỳ trình soạn thảo nào khác). Thêm các dòng sau vào tệp, thay chỗ giữ chỗ bằng endpoint dự án Microsoft Foundry và khóa API thực tế của bạn:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Lưu tệp**: Lưu các thay đổi rồi đóng trình soạn thảo văn bản.

5. **Cài đặt `python-dotenv`**: Nếu bạn chưa cài, bạn cần cài gói `python-dotenv` để tải biến môi trường từ tệp `.env` vào ứng dụng Python. Bạn có thể cài đặt bằng `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Tải biến môi trường trong tập lệnh Python**: Trong tập lệnh Python, hãy dùng gói `python-dotenv` để tải các biến môi trường từ tệp `.env` :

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

Vậy là xong! Bạn đã tạo thành công tệp `.env` , thêm thông tin xác thực Microsoft Foundry Models và tải chúng vào ứng dụng Python.

🔐 Đừng bao giờ commit .env—tệp này đã có trong .gitignore.
Hướng dẫn đầy đủ của nhà cung cấp có tại [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Tiếp theo là gì?

| Tôi muốn…          | Đi tới…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Bắt đầu Bài 1      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Thiết lập nhà cung cấp LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Gặp gỡ những người học khác | [Tham gia Discord](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Khắc phục sự cố

| Triệu chứng                                   | Cách khắc phục                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Thêm Python vào PATH hoặc mở lại terminal sau khi cài đặt            |
| `pip` không thể dựng wheels (Windows)       | `pip install --upgrade pip setuptools wheel` rồi thử lại.        |
| `ModuleNotFoundError: dotenv`             | Chạy `pip install -r requirements.txt` (env chưa được cài đặt).   |
| Dựng Docker thất bại *Không còn dung lượng*        | Docker Desktop ▸ *Cài đặt* ▸ *Tài nguyên* → tăng dung lượng đĩa. |
| VS Code liên tục nhắc mở lại         | Có thể bạn đang bật cả hai Lựa chọn; hãy chọn một (venv **hoặc** container)|
| Lỗi OpenAI 401 / lỗi 429                   | Kiểm tra `OPENAI_API_KEY` giá trị / giới hạn tốc độ yêu cầu.             |
| Conda không tìm thấy phiên bản Python được yêu cầu    | Kiểm tra các phiên bản có sẵn trong kênh đã chọn hoặc dùng Lựa chọn A để cài bản phát hành Python.org. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->