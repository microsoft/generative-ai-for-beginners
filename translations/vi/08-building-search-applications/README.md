# Xây dựng ứng dụng tìm kiếm

[![Giới thiệu về AI tạo sinh và Mô hình ngôn ngữ lớn](../../../translated_images/vi/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Nhấp vào hình ảnh phía trên để xem video của bài học này_

LLM không chỉ dùng để trò chuyện và tạo văn bản. Bạn cũng có thể xây dựng ứng dụng tìm kiếm bằng Embeddings. Embeddings là các biểu diễn dữ liệu bằng số, còn được gọi là vector, và có thể được dùng để tìm kiếm ngữ nghĩa trên dữ liệu.

Trong bài học này, bạn sẽ xây dựng một ứng dụng tìm kiếm cho tổ chức giáo dục khởi nghiệp của chúng ta. Đây là một tổ chức phi lợi nhuận cung cấp giáo dục miễn phí cho học sinh ở các quốc gia đang phát triển. Tổ chức có rất nhiều video YouTube mà học sinh có thể dùng để tìm hiểu về AI. Tổ chức muốn xây dựng một ứng dụng tìm kiếm cho phép học sinh tìm video YouTube bằng cách nhập câu hỏi.

Ví dụ, học sinh có thể nhập “Jupyter Notebook là gì?” hoặc “Azure ML là gì?”, rồi ứng dụng tìm kiếm sẽ trả về danh sách video YouTube liên quan đến câu hỏi. Hay hơn nữa, ứng dụng sẽ cung cấp liên kết đến vị trí trong video có câu trả lời.

## Giới thiệu

Trong bài học này, chúng ta sẽ tìm hiểu:

- Tìm kiếm ngữ nghĩa và tìm kiếm từ khóa.
- Text Embeddings là gì.
- Tạo chỉ mục Text Embeddings.
- Tìm kiếm trong chỉ mục Text Embeddings.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Phân biệt tìm kiếm ngữ nghĩa với tìm kiếm từ khóa.
- Giải thích Text Embeddings là gì.
- Tạo ứng dụng dùng Embeddings để tìm kiếm dữ liệu.

## Tại sao nên xây dựng ứng dụng tìm kiếm?

Xây dựng ứng dụng tìm kiếm sẽ giúp bạn hiểu cách dùng Embeddings để tìm kiếm dữ liệu. Bạn cũng sẽ học cách xây dựng ứng dụng tìm kiếm để học sinh có thể nhanh chóng tìm thông tin.

Bài học này bao gồm một Chỉ mục Embedding gồm bản chép lời từ kênh YouTube [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) của Microsoft. AI Show là một kênh YouTube giúp bạn tìm hiểu về AI và học máy. Chỉ mục Embedding chứa Embeddings cho từng bản chép lời YouTube tính đến tháng 10 năm 2023. Bạn sẽ dùng Chỉ mục Embedding để xây dựng ứng dụng tìm kiếm cho tổ chức của chúng ta. Ứng dụng tìm kiếm trả về liên kết đến vị trí trong video có câu trả lời. Đây là cách tuyệt vời để học sinh nhanh chóng tìm được thông tin mình cần.

Sau đây là ví dụ về truy vấn ngữ nghĩa cho câu hỏi “có thể dùng rstudio với azure ml không?”. Hãy xem URL YouTube, bạn sẽ thấy URL có chứa dấu thời gian đưa bạn đến vị trí trong video có câu trả lời.

![Truy vấn ngữ nghĩa cho câu hỏi “có thể dùng rstudio với Azure ML không”](../../../translated_images/vi/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Tìm kiếm ngữ nghĩa là gì?

Có thể bạn đang thắc mắc, tìm kiếm ngữ nghĩa là gì? Tìm kiếm ngữ nghĩa là kỹ thuật tìm kiếm sử dụng ngữ nghĩa, hay ý nghĩa, của các từ trong truy vấn để trả về kết quả phù hợp.

không chỉ đang nghĩ `dreaming` đến một chiếc xe, mà thực ra bạn đang muốn mua chiếc `ideal` xe mơ ước của mình. Tìm kiếm ngữ nghĩa hiểu được ý định của bạn và trả về kết quả phù hợp. Một phương án khác là tìm kiếm `keyword search` theo nghĩa đen những giấc mơ về xe hơi, thường trả về các kết quả không liên quan.

## Text Embeddings là gì?

[Text embeddings](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) là một kỹ thuật biểu diễn văn bản được dùng trong [xử lý ngôn ngữ tự nhiên](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Text embeddings là các biểu diễn ngữ nghĩa bằng số của văn bản. Embeddings được dùng để biểu diễn dữ liệu theo cách máy tính dễ hiểu. Có nhiều mô hình để tạo text embeddings; trong bài học này, chúng ta sẽ tập trung vào việc tạo embeddings bằng OpenAI Embedding Model.

Ví dụ, hãy tưởng tượng đoạn văn bản sau đây nằm trong bản chép lời của một tập trên kênh YouTube AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Chúng ta sẽ truyền văn bản đến OpenAI Embedding API, API này sẽ trả về embedding sau gồm 1536 con số, hay còn gọi là vector. Mỗi số trong vector biểu thị một khía cạnh khác nhau của văn bản. Để ngắn gọn, sau đây là 10 số đầu tiên trong vector.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Chỉ mục Embedding được tạo như thế nào?

Chỉ mục Embedding cho bài học này được tạo bằng một loạt tập lệnh Python. Bạn sẽ tìm thấy các tập lệnh cùng hướng dẫn trong [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) trong thư mục “scripts` của bài học này. Bạn không cần chạy các tập lệnh này để hoàn thành bài học vì Chỉ mục Embedding đã được cung cấp sẵn.

Các tập lệnh thực hiện những thao tác sau:

1. Bản chép lời của từng video YouTube trong danh sách phát [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) được tải xuống.
2. Dùng [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), hệ thống sẽ thử trích xuất tên diễn giả từ 3 phút đầu tiên của bản chép lời YouTube. Tên diễn giả của mỗi video được lưu trong Chỉ mục Embedding có tên `embedding_index_3m.json`.
3. Sau đó, văn bản bản chép lời được chia thành các đoạn **văn bản dài 3 phút**. Mỗi đoạn có khoảng 20 từ trùng lặp với đoạn tiếp theo để đảm bảo Embedding của đoạn không bị cắt cụt và cung cấp ngữ cảnh tìm kiếm tốt hơn.
4. Sau đó, mỗi đoạn văn bản được gửi đến OpenAI Chat API để tóm tắt thành 60 từ. Bản tóm tắt cũng được lưu trong Chỉ mục Embedding `embedding_index_3m.json`.
5. Cuối cùng, văn bản của đoạn được gửi đến OpenAI Embedding API. Embedding API trả về một vector gồm 1536 con số biểu thị ý nghĩa ngữ nghĩa của đoạn. Đoạn văn cùng vector OpenAI Embedding được lưu trong Chỉ mục Embedding `embedding_index_3m.json`.

### Cơ sở dữ liệu vector

Để bài học đơn giản hơn, Chỉ mục Embedding được lưu trong một tệp JSON có tên `embedding_index_3m.json` và được tải vào Pandas DataFrame. Tuy nhiên, trong môi trường sản xuất, Chỉ mục Embedding sẽ được lưu trong cơ sở dữ liệu vector như [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), chỉ kể tên một vài dịch vụ.

## Tìm hiểu về độ tương đồng cosine

Chúng ta đã tìm hiểu về text embeddings; bước tiếp theo là học cách dùng text embeddings để tìm kiếm dữ liệu, cụ thể là tìm các embedding tương đồng nhất với một truy vấn nhất định bằng độ tương đồng cosine.

### Độ tương đồng cosine là gì?

Độ tương đồng cosine là thước đo mức độ tương đồng giữa hai vector, còn được gọi là `nearest neighbor search`. Để thực hiện tìm kiếm bằng độ tương đồng cosine, bạn cần _vector hóa_ văn bản _truy vấn_ bằng OpenAI Embedding API. Sau đó, tính _độ tương đồng cosine_ giữa vector truy vấn và từng vector trong Chỉ mục Embedding. Hãy nhớ rằng Chỉ mục Embedding có một vector cho mỗi đoạn văn bản trong bản chép lời YouTube. Cuối cùng, sắp xếp kết quả theo độ tương đồng cosine; các đoạn văn bản có độ tương đồng cosine cao nhất sẽ giống với truy vấn nhất.

Xét theo góc độ toán học, độ tương đồng cosine đo cosine của góc giữa hai vector được chiếu trong không gian nhiều chiều. Phép đo này hữu ích vì nếu hai tài liệu cách xa nhau theo khoảng cách Euclid do kích thước, chúng vẫn có thể tạo thành góc nhỏ hơn và do đó có độ tương đồng cosine cao hơn. Để biết thêm thông tin về các phương trình tính độ tương đồng cosine, hãy xem [Độ tương đồng cosine](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Xây dựng ứng dụng tìm kiếm đầu tiên

Tiếp theo, chúng ta sẽ tìm hiểu cách xây dựng ứng dụng tìm kiếm bằng Embeddings. Ứng dụng sẽ cho phép học sinh tìm video bằng cách nhập câu hỏi. Ứng dụng sẽ trả về danh sách video liên quan đến câu hỏi, đồng thời cung cấp liên kết đến vị trí trong video có câu trả lời.

Hãy dùng Python 3.12 trở lên cho giải pháp này; Python 3.14.11 được khuyến nghị khi tạo môi trường mới. Làm theo [hướng dẫn thiết lập cục bộ](../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) trên Windows, macOS hoặc Linux, rồi cài đặt các thư viện cần thiết cho bài học này trong một môi trường riêng.

## Bài tập - xây dựng ứng dụng tìm kiếm để hỗ trợ học sinh

Ở đầu bài học này, chúng ta đã giới thiệu tổ chức khởi nghiệp của mình. Giờ là lúc giúp học sinh xây dựng ứng dụng tìm kiếm để phục vụ việc học tập và đánh giá.

Trong bài tập này, bạn sẽ tạo các Azure OpenAI Services được dùng để xây dựng ứng dụng tìm kiếm. Bạn sẽ tạo các Azure OpenAI Services sau đây. Bạn cần có gói đăng ký Azure để hoàn thành bài tập này.

### Khởi động Azure Cloud Shell

1. Đăng nhập vào [Azure portal](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Chọn biểu tượng Cloud Shell ở góc trên bên phải của Azure portal.
3. Chọn **Bash** làm loại môi trường.

#### Tạo nhóm tài nguyên

> Trong hướng dẫn này, chúng ta sử dụng nhóm tài nguyên có tên “semantic-video-search” ở East US.
> Bạn có thể thay đổi tên nhóm tài nguyên, nhưng khi thay đổi vị trí của các tài nguyên,
> hãy kiểm tra [bảng tính khả dụng của mô hình](https://aka.ms/oai/models?WT.mc_id=academic-105485-koreyst).

```shell
az group create --name semantic-video-search --location eastus
```

#### Tạo tài nguyên Azure OpenAI Service

Trong Azure Cloud Shell, chạy lệnh sau để tạo tài nguyên Azure OpenAI Service.

```shell
az cognitiveservices account create --name semantic-video-openai --resource-group semantic-video-search \
    --location eastus --kind OpenAI --sku s0
```

#### Lấy endpoint và khóa để dùng trong ứng dụng này

Trong Azure Cloud Shell, chạy các lệnh sau để lấy endpoint và khóa của tài nguyên Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Triển khai mô hình OpenAI Embedding

Trong Azure Cloud Shell, chạy lệnh sau để triển khai mô hình OpenAI Embedding.

```shell
az cognitiveservices account deployment create \
    --name semantic-video-openai \
    --resource-group  semantic-video-search \
    --deployment-name text-embedding-3-small \
    --model-name text-embedding-3-small \
    --model-version "1"  \
    --model-format OpenAI \
    --sku-capacity 100 --sku-name "Standard"
```

## Giải pháp

Mở [sổ ghi chép giải pháp](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) trong GitHub Codespaces và làm theo hướng dẫn trong Jupyter Notebook.

Khi chạy sổ ghi chép, bạn sẽ được nhắc nhập truy vấn. Hộp nhập liệu sẽ trông như sau:

![Hộp nhập liệu để người dùng nhập truy vấn](../../../translated_images/vi/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Làm tốt lắm! Tiếp tục học tập

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập bài học về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh!

Hãy chuyển sang Bài học 9, nơi chúng ta sẽ tìm hiểu cách [xây dựng ứng dụng tạo hình ảnh](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->