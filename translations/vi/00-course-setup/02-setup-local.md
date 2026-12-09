# Cài đặt cục bộ 🖥️

**Hãy dùng hướng dẫn này nếu bạn muốn chạy mọi thứ trên máy tính xách tay của mình.**   
Bạn có hai lựa chọn: **(A) Python gốc + môi trường ảo** hoặc **(B) Dev Container trong VS Code với Docker**.  
Hãy chọn cách nào bạn thấy dễ hơn—cả hai đều dẫn đến cùng những bài học.

## 1.  Điều kiện tiên quyết

| Công cụ            | Phiên bản / Ghi chú                                                                  |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | 3.10 + (tải từ <https://python.org>)                                            |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) cho các mẫu TypeScript trong bài học 6-9 và 11 |
| **Git**            | Mới nhất (đi kèm Xcode / Git for Windows / trình quản lý gói Linux)                   |
| **VS Code**        | Không bắt buộc nhưng được khuyến nghị <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Chỉ* dành cho Lựa chọn B. Cài đặt miễn phí: <https://docs.docker.com/desktop/>                |

> 💡 **Mẹo** – Kiểm tra công cụ trong terminal:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

Đối với các mẫu TypeScript, hãy kiểm tra `node --version` trước khi cài đặt các phần phụ thuộc. Trong từng thư mục mẫu, hãy chạy `npm ci`, `npm run build` và `npm start`. Giữ lại trình biên dịch TypeScript 5 đi kèm: các mẫu sử dụng `ts-node`, cần một API trình biên dịch mà TypeScript 7 không cung cấp.

## 2.  Lựa chọn A – Python gốc (nhanh nhất)

### Bước 1  Sao chép repo này

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### Bước 2 Tạo và kích hoạt môi trường ảo

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ Dấu nhắc giờ sẽ bắt đầu bằng (.venv)—điều đó có nghĩa là bạn đang ở trong môi trường.

### Bước 3 Cài đặt các phần phụ thuộc

```bash
pip install -r requirements.txt
```

Chuyển đến Mục 3 về [khóa API](#3-add-your-api-keys)

## 2. Lựa chọn B – Dev Container trong VS Code (Docker)

Chúng tôi thiết lập kho lưu trữ này và khóa học bằng một [development container](https://containers.dev?WT.mc_id=academic-105485-koreyst) có môi trường chạy phổ quát hỗ trợ phát triển bằng Python3, .NET, Node.js và Java. Cấu hình liên quan được định nghĩa trong tệp `devcontainer.json` nằm trong thư mục `.devcontainer/` ở thư mục gốc của kho lưu trữ này.

>**Vì sao nên chọn cách này?**
>Môi trường giống hệt Codespaces; không bị sai lệch phần phụ thuộc.

### Bước 0 Cài đặt các thành phần bổ sung

Docker Desktop – xác nhận ```docker --version``` hoạt động.
Phần mở rộng VS Code Remote – Containers (ID: ms-vscode-remote.remote-containers).

### Bước 1 Mở repo trong VS Code

File ▸ Open Folder…  → generative-ai-for-beginners

VS Code phát hiện .devcontainer/ và hiển thị lời nhắc.

### Bước 2 Mở lại trong container

Nhấp vào “Reopen in Container”. Docker sẽ dựng image (≈ 3 phút trong lần đầu).
Khi dấu nhắc terminal xuất hiện, bạn đang ở trong container.

## 2.  Lựa chọn C – Miniconda

[Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) là trình cài đặt gọn nhẹ để cài đặt [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), Python và một số gói.
Bản thân Conda là một trình quản lý gói, giúp bạn dễ dàng thiết lập và chuyển đổi giữa các [**môi trường ảo**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) và gói Python khác nhau. Công cụ này cũng hữu ích khi cài đặt các gói không có sẵn thông qua `pip`.

### Bước 0  Cài đặt Miniconda

Làm theo [hướng dẫn cài đặt MiniConda](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) để thiết lập.

```bash
conda --version
```

### Bước 1 Tạo môi trường ảo

Tạo tệp môi trường mới (*environment.yml*). Nếu bạn làm theo hướng dẫn bằng Codespaces, hãy tạo tệp này trong thư mục `.devcontainer`, tức là `.devcontainer/environment.yml`.

### Bước 2  Điền thông tin vào tệp môi trường

Thêm đoạn mã sau vào `environment.yml`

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

### Bước 3 Tạo môi trường Conda

Chạy các lệnh bên dưới trong dòng lệnh/terminal

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Tham khảo [hướng dẫn về môi trường Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) nếu bạn gặp sự cố.

## 2  Lựa chọn D – Jupyter / Jupyter Lab cổ điển (trong trình duyệt)

> **Dành cho ai?**  
> Bất kỳ ai yêu thích giao diện Jupyter cổ điển hoặc muốn chạy notebook mà không cần VS Code.  

### Bước 1  Đảm bảo Jupyter đã được cài đặt

Để khởi động Jupyter cục bộ, hãy mở terminal/dòng lệnh, chuyển đến thư mục khóa học và thực thi:

```bash
jupyter notebook
```

hoặc

```bash
jupyterhub
```

Thao tác này sẽ khởi chạy một phiên bản Jupyter và URL để truy cập sẽ hiển thị trong cửa sổ dòng lệnh.

Sau khi truy cập URL, bạn sẽ thấy đề cương khóa học và có thể điều hướng đến bất kỳ tệp `*.ipynb` nào. Ví dụ: `08-building-search-applications/python/oai-solution.ipynb`.

## 3. Thêm khóa API

Việc giữ an toàn cho các khóa API rất quan trọng khi xây dựng bất kỳ loại ứng dụng nào. Chúng tôi khuyên bạn không nên lưu trữ trực tiếp khóa API trong mã nguồn. Đưa những thông tin này vào kho lưu trữ công khai có thể gây ra vấn đề bảo mật và thậm chí phát sinh chi phí ngoài ý muốn nếu bị kẻ xấu sử dụng.
Dưới đây là hướng dẫn từng bước cách tạo tệp `.env` cho Python và thêm thông tin xác thực Microsoft Foundry Models:

> **Lưu ý:** Hướng dẫn này sử dụng [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst). [Bài học 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) yêu cầu Python 3.11+ và sử dụng xác thực Microsoft Entra ID thay cho khóa API mô hình; hãy làm theo hướng dẫn thiết lập riêng của bài học đó. Bạn muốn làm việc hoàn toàn ngoại tuyến? Xem [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst).

1. **Điều hướng đến thư mục dự án của bạn**: Mở terminal hoặc dấu nhắc lệnh và điều hướng đến thư mục gốc của dự án, nơi bạn muốn tạo tệp `.env`.

   ```bash
   cd path/to/your/project
   ```

2. **Tạo tệp `.env`**: Dùng trình soạn thảo văn bản bạn muốn để tạo một tệp mới có tên `.env`. Nếu bạn đang dùng dòng lệnh, hãy dùng `touch` (trên các hệ thống dựa trên Unix) hoặc `echo` (trên Windows):

   Hệ thống dựa trên Unix:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Chỉnh sửa tệp `.env`**: Mở tệp `.env` bằng trình soạn thảo văn bản (ví dụ: VS Code, Notepad++ hoặc bất kỳ trình soạn thảo nào khác). Thêm các dòng sau vào tệp, thay thế phần giữ chỗ bằng endpoint dự án Microsoft Foundry và khóa API thực tế của bạn:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Lưu tệp**: Lưu các thay đổi và đóng trình soạn thảo văn bản.

5. **Cài đặt `python-dotenv`**: Nếu chưa cài đặt, bạn cần cài gói `python-dotenv` để tải các biến môi trường từ tệp `.env` vào ứng dụng Python. Bạn có thể cài đặt bằng `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Tải các biến môi trường trong tập lệnh Python**: Trong tập lệnh Python, dùng gói `python-dotenv` để tải các biến môi trường từ tệp `.env`:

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

Vậy là xong! Bạn đã tạo thành công tệp `.env`, thêm thông tin xác thực Microsoft Foundry Models và tải chúng vào ứng dụng Python.

🔐 Không bao giờ commit .env—tệp này đã có trong .gitignore.
Hướng dẫn đầy đủ dành cho nhà cung cấp nằm trong [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Tiếp theo là gì?

| Tôi muốn…          | Đi đến…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Bắt đầu Bài học 1   | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Thiết lập nhà cung cấp LLM | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Gặp gỡ những người học khác | [Tham gia Discord của chúng tôi](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Khắc phục sự cố

| Triệu chứng                                | Cách khắc phục                                                    |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Thêm Python vào PATH hoặc mở lại terminal sau khi cài đặt       |
| `pip` không thể dựng wheels (Windows)       | `pip install --upgrade pip setuptools wheel` rồi thử lại.        |
| `ModuleNotFoundError: dotenv`             | Chạy `pip install -r requirements.txt` (môi trường chưa được cài đặt).   |
| Docker không dựng được *Không còn dung lượng*        | Docker Desktop ▸ *Settings* ▸ *Resources* → tăng dung lượng đĩa. |
| VS Code liên tục nhắc mở lại         | Có thể bạn đang bật cả hai Lựa chọn; hãy chọn một (venv **hoặc** container)|
| Lỗi OpenAI 401 / 429                   | Kiểm tra giá trị `OPENAI_API_KEY` / giới hạn tốc độ yêu cầu.             |
| Lỗi khi dùng Conda                        | Cài đặt thư viện Microsoft AI bằng `conda install -c microsoft azure-ai-ml`|

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->