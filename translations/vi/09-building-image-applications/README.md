# Xây dựng ứng dụng tạo hình ảnh

[![Xây dựng ứng dụng tạo hình ảnh](../../../translated_images/vi/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM không chỉ dùng để tạo văn bản. Bạn cũng có thể tạo hình ảnh từ mô tả bằng văn bản. Hình ảnh là một phương thức hữu ích trong lĩnh vực công nghệ y tế, kiến trúc, du lịch, phát triển trò chơi, tiếp thị và nhiều lĩnh vực khác. Trong bài học này, chúng ta sẽ tìm hiểu các mô hình **GPT Image** hiện nay và xây dựng ứng dụng tạo hình ảnh.

## Giới thiệu

Tạo hình ảnh cho phép bạn biến lời nhắc bằng ngôn ngữ tự nhiên thành hình ảnh. Trong bài học này, chúng ta sẽ làm việc với họ mô hình **`gpt-image`** của OpenAI — thế hệ mô hình hình ảnh hiện tại có trên **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** và nền tảng OpenAI. Các mô hình này thay thế các mô hình DALL·E cũ hơn (DALL·E 2/và 3 đã lỗi thời).

Trong suốt bài học, chúng ta sẽ sử dụng một công ty khởi nghiệp hư cấu có tên **Edu4All**, chuyên xây dựng các công cụ học tập. Nhóm muốn tạo hình minh họa cho bài tập và tài liệu học tập.

## Mục tiêu học tập

Đến cuối bài học này, bạn sẽ có thể:

- Giải thích tạo hình ảnh là gì và hữu ích trong những trường hợp nào.
- Hiểu về `gpt-image` họ mô hình và điểm khác biệt so với các mô hình DALL·E đã lỗi thời.
- Xây dựng ứng dụng tạo hình ảnh bằng Python (và TypeScript / .NET).
- Chỉnh sửa hình ảnh và áp dụng các rào chắn an toàn bằng siêu lời nhắc.

## Tạo hình ảnh là gì?

Các mô hình tạo hình ảnh tạo ra hình ảnh từ lời nhắc dạng văn bản. Những mô hình hiện đại như `gpt-image` được xây dựng dựa trên các kỹ thuật transformer kết hợp khuếch tán: mô hình học mối liên hệ giữa văn bản và hình ảnh trong quá trình huấn luyện, sau đó, khi nhận được lời nhắc, lặp đi lặp lại quá trình “khử nhiễu” nhiễu ngẫu nhiên để tạo thành hình ảnh khớp với mô tả.

Hai họ mô hình hình ảnh nổi tiếng là:

- **`gpt-image` (OpenAI)** — thế hệ hiện tại, được sử dụng trong bài học này. Mô hình hỗ trợ tạo hình ảnh từ văn bản và chỉnh sửa hình ảnh (bằng cách tô vùng có mặt nạ).
- **Midjourney** — mô hình bên thứ ba phổ biến, có dịch vụ riêng và quy trình làm việc dựa trên Discord.

> Các mô hình hình ảnh OpenAI cũ hơn — **DALL·E 2** và **DALL·E 3** — đã lỗi thời. DALL·E 3 không còn khả dụng cho các triển khai mới, còn các tính năng như `create_variation` chỉ có trong DALL·E 2. Hãy dùng các mô hình `gpt-image` cho ứng dụng mới.

### Nên dùng mô hình `gpt-image` nào?

**Đánh giá vòng đời, ngày 11 tháng 12 năm 2026:** Các ví dụ Python và TypeScript hiện dùng **`gpt-image-2.5-flare`**, với định dạng yêu cầu tạo và chỉnh sửa được mô tả bên dưới. Flare là lựa chọn hình ảnh nhanh, dùng hằng ngày; chúng ta dùng chất lượng trung bình thay vì mức tối đa đắt hơn. Việc chuyển đổi này loại bỏ tình trạng OpenAI trực tiếp `gpt-image-2` ngừng cung cấp, nhưng không **đảm bảo mô hình sẽ không bị ngừng cung cấp trước ngày 11 tháng 6 năm 2027**. Azure và OpenAI trực tiếp có lịch trình khác nhau.

| Mô hình | Ghi chú |
| --- | --- |
| **`gpt-image-2.5-flare`** | Lựa chọn mới cho ví dụ. Lịch trình chung của Azure liệt kê phiên bản `2026-09-09`, khả dụng rộng rãi, ngừng hoạt động ngày 9 tháng 9 năm 2027; tài liệu tham khảo Images API liệt kê ảnh chụp phiên bản `2026-09-08`. Hãy kiểm tra chính xác phiên bản triển khai và SKU, đừng xem các ngày đó là tương đương. OpenAI trực tiếp dùng ảnh chụp phiên bản `gpt-image-2.5-flare-2026-09-08`, chưa có thông báo ngừng hoạt động trong lịch trình đã kiểm tra; đây không phải cam kết bảo đảm sáu tháng. |
| `gpt-image-2` | Lựa chọn trước đây cho ví dụ. Phiên bản Azure `2026-04-21` sẽ ngừng hoạt động ngày 21 tháng 10 năm 2027. OpenAI trực tiếp đã ngừng hỗ trợ và sẽ tắt mô hình này vào ngày 10 tháng 2 năm 2027. |
| `gpt-image-2.5-sunburst` | Một lựa chọn Azure khác đã khả dụng rộng rãi trong lịch trình. Không cần dùng cho bài tập này; hãy đánh giá chi phí và chất lượng trước khi chuyển đổi. |
| `gpt-image-1.5` | Ngày Azure ngừng hoạt động 16 tháng 6 năm 2027 chỉ muộn hơn mốc giới hạn năm ngày, không đảm bảo mô hình sẽ không bị ngừng cung cấp. OpenAI trực tiếp đã tắt mô hình này ngày 1 tháng 12 năm 2026. |
| `gpt-image-1-mini` | Azure sẽ ngừng hoạt động ngày 7 tháng 4 năm 2027; OpenAI trực tiếp đã tắt mô hình này ngày 1 tháng 12 năm 2026. Không phải lựa chọn thay thế cho giai đoạn này. |
| `gpt-image-1` | Ưu đãi xem trước của Azure đã ngừng hoạt động ngày 28 tháng 10 năm 2026. Đừng triển khai mô hình này. |

Azure ghi lại Flare trên điểm cuối tạo hình ảnh [v1](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) và [điểm cuối chỉnh sửa](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Cả hai đều chấp nhận `1024x1024`, `quality="medium"` và `output_format="png"` trả về dữ liệu hình ảnh dạng base64. Đừng gửi tham số `response_format` cũ. Thẻ mô hình [OpenAI](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) xác nhận khả năng tạo, chỉnh sửa và tô vùng có mặt nạ đối với ảnh chụp phiên bản OpenAI trực tiếp.

Trước khi cấp phát tài nguyên, hãy hoàn tất [đánh giá vòng đời của nhà cung cấp](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), bao gồm ngày ngừng cung cấp cho khách hàng mới, khả năng cung cấp theo khu vực và chi phí. Các định dạng API đã được đối chiếu với tài liệu và kiểm thử ngoại tuyến, chứ chưa kiểm tra trên một triển khai hình ảnh trực tiếp.

**Phòng thực hành trực tiếp vẫn chưa được xác nhận trong giai đoạn đánh giá này.** Không tìm thấy Flare
trong danh mục khu vực của tài nguyên thử nghiệm đã kiểm tra và cũng chưa có mô hình hình ảnh nào được
triển khai. Chính sách hình ảnh của OpenAI trực tiếp quy định thông báo ngừng hoạt động tối thiểu ba tháng,
không phải sáu tháng. Hướng dẫn bên dưới vẫn giữ lại bài tập tạo và
chỉnh sửa cho một triển khai được phê duyệt riêng; dữ liệu PNG mô phỏng
cũng như khả năng tạo văn bản của Foundry Local đều không xác minh được phòng thực hành hình ảnh này.

> **Quan trọng:** `gpt-image` các mô hình trả về hình ảnh đã tạo dưới dạng **base64** (`b64_json`), chứ không phải URL. Mã của bạn giải mã chuỗi base64 thành byte rồi lưu lại — không có URL hình ảnh để tải xuống.

## Thiết lập

Bạn có thể chạy các ví dụ với **Azure OpenAI trong Microsoft Foundry** (các ví dụ `aoai-*` hoặc) nền tảng OpenAI **với** (các ví dụ `oai-*` .).

### 1. Tạo và triển khai mô hình

Đối với Azure, hãy chọn một triển khai `gpt-image-2.5-flare` sau khi kiểm tra chính xác phiên bản, khu vực và vòng đời ở trên. Dùng [hướng dẫn tạo tài nguyên](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) nếu bạn chưa có tài nguyên tương thích. Với OpenAI trực tiếp, hãy xác nhận bạn có quyền truy cập `gpt-image-2.5-flare-2026-09-08`. Các yêu cầu hình ảnh sẽ phát sinh chi phí; tập lệnh OpenAI trực tiếp gửi một yêu cầu tạo hình ảnh và một yêu cầu chỉnh sửa.

### 2. Cấu hình `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Tìm các giá trị này trên trang **Triển khai** của tài nguyên trong [cổng thông tin Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Hãy để riêng phần triển khai hình ảnh với `AZURE_OPENAI_DEPLOYMENT`, được các bài học khác dùng cho văn bản. Các tập lệnh Azure độc lập và ứng dụng TypeScript vẫn chấp nhận biến cũ làm giá trị dự phòng cho các thiết lập hiện có chỉ dùng hình ảnh.

Với OpenAI trực tiếp, hãy đặt `OPENAI_API_KEY`. Theo mặc định, tập lệnh dùng ảnh chụp Flare có ngày cụ thể; chỉ đặt `OPENAI_IMAGE_MODEL` khi bạn chủ ý chọn một mô hình hình ảnh tương thích khác đã được đánh giá vòng đời.

### 3. Cài đặt thư viện

Tạo một `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Sau đó tạo và kích hoạt môi trường ảo rồi cài đặt:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Xây dựng ứng dụng

Tạo `app.py` bằng đoạn mã sau. Đoạn mã tạo hình ảnh và lưu dưới dạng PNG.

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

Chạy bằng `python app.py`. Bạn sẽ nhận được tệp PNG được lưu trong `images/`.

> Mỗi lần gọi `images.generate` sẽ tạo ra một hình ảnh khác nhau cho cùng lời nhắc — các mô hình hình ảnh không nhận tham số `temperature` đó (là tham số điều khiển hoạt động tạo văn bản). Để tạo sự đa dạng, chỉ cần gọi API lần nữa; để giảm sự đa dạng, hãy viết lời nhắc cụ thể hơn.

## Chỉnh sửa hình ảnh

`gpt-image` các mô hình có thể **chỉnh sửa** hình ảnh hiện có: cung cấp hình ảnh, một **mặt nạ** (tùy chọn để đánh dấu khu vực cần thay đổi), và lời nhắc mô tả thay đổi. Tương tự như khi tạo hình ảnh, kết quả chỉnh sửa được trả về dưới dạng base64. Mặt nạ phải là tệp PNG nhỏ hơn 4 MB, có cùng kích thước với hình ảnh đầu vào và dùng các điểm ảnh trong suốt cho khu vực cần thay đổi.

Chạy ví dụ này từ thư mục bài học để dùng hình ảnh phòng chờ và mặt nạ tương ứng trong `images/`. Ví dụ sử dụng cùng ứng dụng khách và phần triển khai như ví dụ tạo hình ảnh. Dùng `images.edit`, không dùng thao tác DALL-E `images.create_variation` đã ngừng hoạt động.

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/vi/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/vi/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/vi/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Thiết lập ranh giới bằng siêu lời nhắc

Khi đã có thể tạo hình ảnh, bạn cần có các rào chắn để ứng dụng không tạo ra nội dung không an toàn hoặc không phù hợp với thương hiệu. Một **siêu lời nhắc** là văn bản được thêm vào trước lời nhắc của người dùng để giới hạn đầu ra của mô hình.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# pass `prompt` to client.images.generate(...)
```

Mọi hình ảnh giờ đây đều được tạo trong phạm vi mà siêu lời nhắc đặt ra. Hãy kết hợp cách này với bộ lọc nội dung tích hợp trong Microsoft Foundry để tăng cường phòng thủ.

## Bài tập — hãy tạo động lực cho học sinh

Học sinh Edu4All cần hình ảnh cho bài đánh giá. Hãy xây dựng ứng dụng tạo hình ảnh về các **tượng đài** (bạn có thể tự chọn tượng đài) được đặt trong những bối cảnh sáng tạo khác nhau — ví dụ: một địa danh nổi tiếng vào lúc hoàng hôn, với một đứa trẻ đang ngắm nhìn.

Hãy tự thử, sau đó so sánh với các lời giải tham khảo:

- **Python (Azure) lời giải:** So sánh bài làm của bạn với [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Ứng dụng (Azure) Python:** Khám phá ví dụ tạo hình ảnh đầy đủ trong [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Ứng dụng (OpenAI) Python:** Xem ví dụ OpenAI trực tiếp trong [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **Ứng dụng (Azure) TypeScript:** Khám phá [dự án tạo hình ảnh](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) sổ tay:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) vẫn giữ lại lộ trình SDK cũ. Hợp đồng yêu cầu Flare và môi trường chạy của nó vẫn cần được xác thực; hãy dùng ví dụ v1 bằng Python hoặc TypeScript cho lần chuyển đổi này.

Để thực hành có hướng dẫn, hãy làm các bài trong sổ tay thuộc [thư mục Python](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` dành cho Azure hoặc `oai-assignment.ipynb` dành cho OpenAI.

## Làm tốt lắm! Tiếp tục học tập

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập Học tập về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh!

Chuyển đến bài học 10 để tiếp tục học.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->