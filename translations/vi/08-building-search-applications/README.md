# Xây dựng ứng dụng tìm kiếm

[![Giới thiệu về AI tạo sinh và các mô hình ngôn ngữ lớn](../../../translated_images/vi/08-lesson-banner.8fff48c566dad08a.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/W0-nzXjOjr0?si=GcsqiTTvd7RKbo7V)

> > _Nhấp vào hình ảnh phía trên để xem video của bài học này_

LLM không chỉ dùng để tạo chatbot và văn bản. Bạn cũng có thể xây dựng các ứng dụng tìm kiếm bằng cách sử dụng Embedding. Embedding là các biểu diễn dữ liệu dạng số, còn được gọi là vector, và có thể được dùng để tìm kiếm ngữ nghĩa dữ liệu.

Trong bài học này, bạn sẽ xây dựng một ứng dụng tìm kiếm cho công ty khởi nghiệp giáo dục của chúng ta. Công ty khởi nghiệp của chúng ta là một tổ chức phi lợi nhuận cung cấp giáo dục miễn phí cho học sinh ở các quốc gia đang phát triển. Công ty có nhiều video YouTube mà học sinh có thể sử dụng để tìm hiểu về AI. Công ty muốn xây dựng một ứng dụng tìm kiếm cho phép học sinh tìm video YouTube bằng cách nhập câu hỏi.

Ví dụ: học sinh có thể nhập 'Jupyter Notebook là gì?' hoặc 'Azure ML là gì?' và ứng dụng tìm kiếm sẽ trả về danh sách các video YouTube liên quan đến câu hỏi. Tốt hơn nữa, ứng dụng sẽ trả về liên kết đến vị trí trong video có câu trả lời cho câu hỏi.

## Giới thiệu

Trong bài học này, chúng ta sẽ tìm hiểu:

- Tìm kiếm ngữ nghĩa và tìm kiếm từ khóa.
- Embedding văn bản là gì.
- Tạo chỉ mục Embedding văn bản.
- Tìm kiếm trong chỉ mục Embedding văn bản.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Phân biệt tìm kiếm ngữ nghĩa với tìm kiếm từ khóa.
- Giải thích Embedding văn bản là gì.
- Tạo ứng dụng sử dụng Embedding để tìm kiếm dữ liệu.

## Tại sao nên xây dựng ứng dụng tìm kiếm?

Việc tạo ứng dụng tìm kiếm sẽ giúp bạn hiểu cách sử dụng Embedding để tìm kiếm dữ liệu. Bạn cũng sẽ học cách xây dựng ứng dụng tìm kiếm để học sinh có thể sử dụng nhằm nhanh chóng tìm thông tin.

Bài học có một chỉ mục Embedding của bản chép lời các video YouTube trên kênh YouTube [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) của Microsoft. AI Show là một kênh YouTube hướng dẫn bạn về AI và máy học. Chỉ mục Embedding chứa Embedding cho từng bản chép lời video YouTube tính đến tháng 10 năm 2023. Bạn sẽ sử dụng chỉ mục Embedding để xây dựng ứng dụng tìm kiếm cho công ty khởi nghiệp của chúng ta. Ứng dụng tìm kiếm trả về liên kết đến vị trí trong video có câu trả lời cho câu hỏi. Đây là một cách tuyệt vời để học sinh nhanh chóng tìm được thông tin mình cần.

Sau đây là ví dụ về truy vấn ngữ nghĩa cho câu hỏi 'có thể dùng rstudio với azure ml không?'. Hãy xem URL YouTube, bạn sẽ thấy URL có chứa dấu thời gian đưa bạn đến vị trí trong video có câu trả lời cho câu hỏi.

![Truy vấn ngữ nghĩa cho câu hỏi "có thể dùng rstudio với Azure ML không"](../../../translated_images/vi/query-results.bb0480ebf025fac6.webp?WT.mc_id=academic-105485-koreyst)

## Tìm kiếm ngữ nghĩa là gì?

Có thể bạn đang thắc mắc tìm kiếm ngữ nghĩa là gì. Tìm kiếm ngữ nghĩa là kỹ thuật tìm kiếm sử dụng ngữ nghĩa, hay ý nghĩa, của các từ trong truy vấn để trả về kết quả phù hợp.

Sau đây là ví dụ về tìm kiếm ngữ nghĩa. Giả sử bạn muốn mua một chiếc xe hơi, bạn có thể tìm kiếm 'chiếc xe trong mơ của tôi'; tìm kiếm ngữ nghĩa hiểu rằng bạn không `dreaming` về một chiếc xe hơi, mà đang muốn mua chiếc xe `ideal` của mình. Tìm kiếm ngữ nghĩa hiểu được ý định của bạn và trả về kết quả phù hợp. Cách thay thế là `keyword search`, phương pháp này sẽ tìm đúng nghĩa các giấc mơ về xe hơi và thường trả về những kết quả không liên quan.

## Embedding văn bản là gì?

[Embedding văn bản](https://en.wikipedia.org/wiki/Word_embedding?WT.mc_id=academic-105485-koreyst) là kỹ thuật biểu diễn văn bản được sử dụng trong [xử lý ngôn ngữ tự nhiên](https://en.wikipedia.org/wiki/Natural_language_processing?WT.mc_id=academic-105485-koreyst). Embedding văn bản là biểu diễn ngữ nghĩa dạng số của văn bản. Embedding được dùng để biểu diễn dữ liệu theo cách máy tính dễ hiểu. Có nhiều mô hình để tạo Embedding văn bản; trong bài học này, chúng ta sẽ tập trung vào việc tạo Embedding bằng mô hình Embedding của OpenAI.

Đây là một ví dụ: hãy tưởng tượng đoạn văn bản sau nằm trong bản chép lời của một tập trong kênh YouTube AI Show:

```text
Today we are going to learn about Azure Machine Learning.
```

Chúng ta sẽ gửi văn bản đến API Embedding của OpenAI và API sẽ trả về embedding sau, gồm 1536 số, hay còn gọi là một vector. Mỗi số trong vector biểu thị một khía cạnh khác nhau của văn bản. Để ngắn gọn, sau đây là 10 số đầu tiên trong vector.

```python
[-0.006655829958617687, 0.0026128944009542465, 0.008792596869170666, -0.02446001023054123, -0.008540431968867779, 0.022071078419685364, -0.010703742504119873, 0.003311325330287218, -0.011632772162556648, -0.02187200076878071, ...]
```

## Chỉ mục Embedding được tạo như thế nào?

Chỉ mục Embedding cho bài học này được tạo bằng một loạt tập lệnh Python. Bạn sẽ tìm thấy các tập lệnh cùng hướng dẫn trong [README](./scripts/README.md?WT.mc_id=academic-105485-koreyst) ở thư mục 'scripts` của bài học này. Bạn không cần chạy các tập lệnh này để hoàn thành bài học vì chỉ mục Embedding đã được cung cấp cho bạn.

Các tập lệnh thực hiện những thao tác sau:

1. Bản chép lời của từng video YouTube trong danh sách phát [AI Show](https://www.youtube.com/playlist?list=PLlrxD0HtieHi0mwteKBOfEeOYf0LJU4O1) được tải xuống.
2. Bằng cách sử dụng [OpenAI Functions](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/function-calling?WT.mc_id=academic-105485-koreyst), hệ thống cố gắng trích xuất tên người nói từ 3 phút đầu tiên của bản chép lời YouTube. Tên người nói của mỗi video được lưu trong chỉ mục Embedding có tên `embedding_index_3m.json`.
3. Sau đó, văn bản bản chép lời được chia thành **các đoạn văn bản dài 3 phút**. Mỗi đoạn bao gồm khoảng 20 từ trùng lặp với đoạn tiếp theo để đảm bảo Embedding của đoạn không bị cắt cụt và cung cấp ngữ cảnh tìm kiếm tốt hơn.
4. Sau đó, mỗi đoạn văn bản được gửi đến OpenAI Chat API để tóm tắt thành 60 từ. Bản tóm tắt cũng được lưu trong chỉ mục Embedding `embedding_index_3m.json`.
5. Cuối cùng, văn bản của đoạn được gửi đến OpenAI Embedding API. Embedding API trả về một vector gồm 1536 số, biểu thị ý nghĩa ngữ nghĩa của đoạn. Đoạn văn bản cùng với vector Embedding của OpenAI được lưu trong chỉ mục Embedding `embedding_index_3m.json`.

### Cơ sở dữ liệu vector

Để bài học đơn giản hơn, chỉ mục Embedding được lưu trong một tệp JSON có tên `embedding_index_3m.json` và được tải vào Pandas DataFrame. Tuy nhiên, trong môi trường sản xuất, chỉ mục Embedding sẽ được lưu trong cơ sở dữ liệu vector như [Azure Cognitive Search](https://learn.microsoft.com/training/modules/improve-search-results-vector-search?WT.mc_id=academic-105485-koreyst), [Redis](https://cookbook.openai.com/examples/vector_databases/redis/readme?WT.mc_id=academic-105485-koreyst), [Pinecone](https://cookbook.openai.com/examples/vector_databases/pinecone/readme?WT.mc_id=academic-105485-koreyst), [Weaviate](https://cookbook.openai.com/examples/vector_databases/weaviate/readme?WT.mc_id=academic-105485-koreyst), cùng một số nền tảng khác.

## Tìm hiểu độ tương đồng cosine

Chúng ta đã tìm hiểu về embedding văn bản; bước tiếp theo là học cách sử dụng embedding văn bản để tìm kiếm dữ liệu, cụ thể là tìm các embedding giống nhất với một truy vấn nhất định bằng độ tương đồng cosine.

### Độ tương đồng cosine là gì?

Độ tương đồng cosine là thước đo mức độ tương đồng giữa hai vector; bạn cũng sẽ nghe khái niệm này được gọi là `nearest neighbor search`. Để thực hiện tìm kiếm độ tương đồng cosine, bạn cần _vector hóa_ văn bản _truy vấn_ bằng OpenAI Embedding API. Sau đó, tính _độ tương đồng cosine_ giữa vector truy vấn và từng vector trong chỉ mục Embedding. Hãy nhớ rằng chỉ mục Embedding có một vector cho mỗi đoạn văn bản trong bản chép lời YouTube. Cuối cùng, sắp xếp kết quả theo độ tương đồng cosine; các đoạn văn bản có độ tương đồng cosine cao nhất là những đoạn giống truy vấn nhất.

Xét về mặt toán học, độ tương đồng cosine đo cosine của góc giữa hai vector được chiếu trong không gian đa chiều. Phép đo này hữu ích vì nếu hai tài liệu cách xa nhau theo khoảng cách Euclid do kích thước, chúng vẫn có thể tạo thành một góc nhỏ hơn và do đó có độ tương đồng cosine cao hơn. Để biết thêm thông tin về các phương trình độ tương đồng cosine, hãy xem [Độ tương đồng cosine](https://en.wikipedia.org/wiki/Cosine_similarity?WT.mc_id=academic-105485-koreyst).

## Xây dựng ứng dụng tìm kiếm đầu tiên

Tiếp theo, chúng ta sẽ tìm hiểu cách xây dựng ứng dụng tìm kiếm bằng Embedding. Ứng dụng tìm kiếm sẽ cho phép học sinh tìm video bằng cách nhập câu hỏi. Ứng dụng sẽ trả về danh sách các video liên quan đến câu hỏi. Ứng dụng cũng sẽ trả về liên kết đến vị trí trong video có câu trả lời cho câu hỏi.

Giải pháp này được xây dựng và thử nghiệm trên Windows 11, macOS và Ubuntu 22.04 bằng Python 3.10 trở lên. Bạn có thể tải Python từ [python.org](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst).

## Bài tập - xây dựng ứng dụng tìm kiếm để hỗ trợ học sinh

Chúng ta đã giới thiệu công ty khởi nghiệp ở phần đầu bài học này. Giờ là lúc giúp học sinh xây dựng ứng dụng tìm kiếm cho các bài đánh giá của mình.

Trong bài tập này, bạn sẽ tạo các Azure OpenAI Services được dùng để xây dựng ứng dụng tìm kiếm. Bạn sẽ tạo các Azure OpenAI Services sau đây. Bạn cần có đăng ký Azure để hoàn thành bài tập này.

### Khởi động Azure Cloud Shell

1. Đăng nhập vào [cổng Azure](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst).
2. Chọn biểu tượng Cloud Shell ở góc trên bên phải của cổng Azure.
3. Chọn **Bash** làm loại môi trường.

#### Tạo nhóm tài nguyên

> Trong hướng dẫn này, chúng ta sử dụng nhóm tài nguyên có tên "semantic-video-search" ở East US.
> Bạn có thể đổi tên nhóm tài nguyên, nhưng khi thay đổi vị trí của các tài nguyên,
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

#### Lấy endpoint và khóa để sử dụng trong ứng dụng này

Trong Azure Cloud Shell, chạy các lệnh sau để lấy endpoint và khóa cho tài nguyên Azure OpenAI Service.

```shell
az cognitiveservices account show --name semantic-video-openai \
   --resource-group  semantic-video-search | jq -r .properties.endpoint
az cognitiveservices account keys list --name semantic-video-openai \
   --resource-group semantic-video-search | jq -r .key1
```

#### Triển khai mô hình Embedding của OpenAI

Trong Azure Cloud Shell, chạy lệnh sau để triển khai mô hình Embedding của OpenAI.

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

Mở [notebook giải pháp](./python/aoai-solution.ipynb?WT.mc_id=academic-105485-koreyst) trong GitHub Codespaces và làm theo hướng dẫn trong Jupyter Notebook.

Khi chạy notebook, bạn sẽ được nhắc nhập truy vấn. Hộp nhập liệu sẽ trông như sau:

![Hộp nhập liệu để người dùng nhập truy vấn](../../../translated_images/vi/notebook-search.1e320b9c7fcbb0bc.webp?WT.mc_id=academic-105485-koreyst)

## Làm tốt lắm! Tiếp tục học tập

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập học tập về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh!

Hãy chuyển đến Bài học 9, nơi chúng ta sẽ tìm hiểu cách [xây dựng ứng dụng tạo ảnh](../09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->