# Tạo sinh tăng cường truy xuất (RAG) và cơ sở dữ liệu vector

[![Tạo sinh tăng cường truy xuất (RAG) và cơ sở dữ liệu vector](../../../translated_images/vi/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Trong bài học về ứng dụng tìm kiếm, chúng ta đã tìm hiểu sơ lược cách tích hợp dữ liệu của riêng bạn vào các Mô hình Ngôn ngữ Lớn (LLM). Trong bài học này, chúng ta sẽ tìm hiểu sâu hơn về các khái niệm nền tảng hóa dữ liệu trong ứng dụng LLM, cơ chế của quy trình này và các phương pháp lưu trữ dữ liệu, bao gồm cả embedding và văn bản.

> **Video Sắp Ra Mắt**

## Giới thiệu

Trong bài học này, chúng ta sẽ tìm hiểu:

- Giới thiệu về RAG, RAG là gì và tại sao nó được sử dụng trong AI (trí tuệ nhân tạo).

- Tìm hiểu cơ sở dữ liệu vector là gì và tạo một cơ sở dữ liệu cho ứng dụng của chúng ta.

- Ví dụ thực tế về cách tích hợp RAG vào ứng dụng.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Giải thích tầm quan trọng của RAG trong việc truy xuất và xử lý dữ liệu.

- Thiết lập ứng dụng RAG và nền tảng hóa một LLM bằng dữ liệu của bạn

- Tích hợp hiệu quả RAG và cơ sở dữ liệu vector trong các ứng dụng LLM.

## Tình huống của chúng ta: nâng cao các LLM bằng dữ liệu của riêng mình

Trong bài học này, chúng ta muốn bổ sung ghi chú của riêng mình vào ứng dụng khởi nghiệp giáo dục, để chatbot có thể cung cấp thêm thông tin về các môn học khác nhau. Với những ghi chú hiện có, người học sẽ có thể học tốt hơn và hiểu các chủ đề khác nhau, giúp việc ôn tập cho kỳ thi dễ dàng hơn. Để xây dựng tình huống này, chúng ta sẽ sử dụng:

- `Azure OpenAI:` LLM chúng ta sẽ dùng để tạo chatbot

- `AI for beginners' lesson on Neural Networks`: đây sẽ là dữ liệu làm nền tảng cho LLM

- cơ sở dữ liệu vector `Azure AI Search` và `Azure Cosmos DB:` để lưu trữ dữ liệu và tạo chỉ mục tìm kiếm

Người dùng sẽ có thể tạo các bài kiểm tra luyện tập và thẻ ghi nhớ ôn tập từ ghi chú của mình, đồng thời tóm tắt những ghi chú đó thành các bản tổng quan súc tích. Để bắt đầu, hãy cùng tìm hiểu RAG là gì và cách thức hoạt động:

## Tạo sinh tăng cường truy xuất (RAG)

Một chatbot vận hành bằng LLM xử lý lời nhắc của người dùng để tạo câu trả lời. Chatbot được thiết kế để có tính tương tác và trao đổi với người dùng về nhiều chủ đề. Tuy nhiên, câu trả lời của chatbot bị giới hạn bởi ngữ cảnh được cung cấp và dữ liệu huấn luyện nền tảng. Ví dụ, GPT-4 có mốc giới hạn kiến thức là tháng 9 năm 2021, nghĩa là mô hình không biết về các sự kiện xảy ra sau thời điểm này. Ngoài ra, dữ liệu dùng để huấn luyện LLM không bao gồm thông tin mật như ghi chú cá nhân hoặc sổ tay hướng dẫn sản phẩm của công ty.

### Cách thức hoạt động của RAG (Tạo sinh tăng cường truy xuất)

![hình vẽ minh họa cách RAG hoạt động](../../../translated_images/vi/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Giả sử bạn muốn triển khai một chatbot tạo câu đố từ ghi chú của mình, bạn sẽ cần kết nối với cơ sở tri thức. Đây là lúc RAG phát huy tác dụng. RAG hoạt động như sau:

- **Cơ sở tri thức:** Trước khi truy xuất, các tài liệu này cần được tiếp nhận và xử lý trước, thường bằng cách chia tài liệu lớn thành các đoạn nhỏ hơn, chuyển chúng thành embedding văn bản và lưu trữ trong cơ sở dữ liệu.

- **Truy vấn của người dùng:** người dùng đặt câu hỏi

- **Truy xuất:** Khi người dùng đặt câu hỏi, mô hình embedding truy xuất thông tin liên quan từ cơ sở tri thức để cung cấp thêm ngữ cảnh, sau đó ngữ cảnh này sẽ được đưa vào lời nhắc.

- **Tạo sinh tăng cường:** LLM cải thiện câu trả lời dựa trên dữ liệu được truy xuất. Nhờ đó, câu trả lời được tạo ra không chỉ dựa trên dữ liệu đã tiền huấn luyện mà còn dựa trên thông tin liên quan từ ngữ cảnh bổ sung. Dữ liệu truy xuất được dùng để tăng cường câu trả lời của LLM. Sau đó, LLM trả lời câu hỏi của người dùng.

![Sơ đồ minh họa kiến trúc RAG](../../../translated_images/vi/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG kết hợp một bộ truy xuất với một bộ tạo sinh: truy vấn được chuyển thành vector, đối chiếu với chỉ mục tài liệu để tìm các đoạn văn bản liên quan, rồi các đoạn đó được cung cấp làm ngữ cảnh cho LLM để tạo câu trả lời. Bộ truy xuất và bộ tạo sinh có thể sử dụng các mô hình khác nhau; RAG không yêu cầu transformer mã hóa-giải mã.

Theo bài báo được đề xuất: [Tạo sinh tăng cường truy xuất cho các tác vụ NLP (xử lý ngôn ngữ tự nhiên) đòi hỏi nhiều tri thức](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst), có hai cách tiếp cận khi triển khai RAG:

- **_RAG-Sequence_** sử dụng các tài liệu được truy xuất để dự đoán câu trả lời tốt nhất có thể cho truy vấn của người dùng

- **RAG-Token** sử dụng các tài liệu để tạo token tiếp theo, sau đó truy xuất chúng để trả lời truy vấn của người dùng

### Vì sao nên sử dụng RAG?

- **Thông tin phong phú:** đảm bảo câu trả lời bằng văn bản được cập nhật và mới nhất. Do đó, phương pháp này nâng cao hiệu suất trên các tác vụ chuyên biệt theo lĩnh vực bằng cách truy cập cơ sở tri thức nội bộ.

- Giảm thiểu việc bịa đặt bằng cách sử dụng **dữ liệu có thể xác minh** trong cơ sở tri thức để cung cấp ngữ cảnh cho các truy vấn của người dùng.

- **Tiết kiệm chi phí** vì phương pháp này kinh tế hơn so với tinh chỉnh LLM

## Tạo cơ sở tri thức

Ứng dụng của chúng ta dựa trên dữ liệu cá nhân, tức là bài học Mạng nơ-ron trong chương trình giảng dạy AI for Beginners.

### Cơ sở dữ liệu vector

Khác với cơ sở dữ liệu truyền thống, cơ sở dữ liệu vector là một loại cơ sở dữ liệu chuyên dụng được thiết kế để lưu trữ, quản lý và tìm kiếm các vector embedding. Cơ sở dữ liệu này lưu trữ các biểu diễn dạng số của tài liệu. Việc chuyển dữ liệu thành embedding dạng số giúp hệ thống AI hiểu và xử lý dữ liệu dễ dàng hơn.

Vì LLM bị giới hạn về số lượng token đầu vào, chúng ta chia tài liệu thành các đoạn trước khi tạo embedding. Nếu làm việc với tài liệu lớn hoặc văn bản dài, bạn có thể chia chúng thành các đoạn dựa trên những truy vấn mà bạn dự kiến. Có thể chia theo cấp độ câu hoặc đoạn văn. Vì ý nghĩa của một đoạn phụ thuộc vào các từ xung quanh, bạn có thể bổ sung thêm ngữ cảnh cho đoạn đó, chẳng hạn như thêm tiêu đề tài liệu hoặc đưa vào một phần văn bản trước hay sau đoạn. Bạn có thể chia dữ liệu như sau:

Một số cơ sở dữ liệu vector phổ biến gồm Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant và DeepLake. Bạn có thể tạo mô hình Azure Cosmos DB bằng Azure CLI với lệnh sau:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Từ văn bản đến embedding

Trước khi lưu trữ dữ liệu, chúng ta cần chuyển dữ liệu thành embedding vector. Nếu làm việc với tài liệu lớn hoặc văn bản dài, bạn có thể chia chúng thành các đoạn dựa trên truy vấn dự kiến. Có thể chia theo cấp độ câu hoặc đoạn văn. Vì việc chia đoạn dựa vào ý nghĩa của các từ xung quanh, bạn có thể bổ sung thêm ngữ cảnh cho một đoạn, chẳng hạn như thêm tiêu đề tài liệu hoặc đưa vào một phần văn bản trước hay sau đoạn đó. Bạn có thể chia dữ liệu như sau:

```python
def split_text(text, max_length, min_length):
    words = text.split()
    chunks = []
    current_chunk = []

    for word in words:
        current_chunk.append(word)
        if len(' '.join(current_chunk)) < max_length and len(' '.join(current_chunk)) > min_length:
            chunks.append(' '.join(current_chunk))
            current_chunk = []

    # If the last chunk didn't reach the minimum length, add it anyway
    if current_chunk:
        chunks.append(' '.join(current_chunk))

    return chunks
```

Sau khi chia đoạn, chúng ta có thể tạo embedding cho văn bản bằng các mô hình embedding khác nhau. Một số mô hình bạn có thể sử dụng gồm: word2vec, ada-002 của OpenAI, Azure Computer Vision và nhiều mô hình khác. Việc chọn mô hình phụ thuộc vào ngôn ngữ bạn sử dụng, loại nội dung được mã hóa (văn bản/hình ảnh/âm thanh), kích thước đầu vào mà mô hình có thể mã hóa và độ dài đầu ra embedding.

Ví dụ về văn bản được embedding bằng mô hình `text-embedding-ada-002` của OpenAI:
![embedding của từ mèo](../../../translated_images/vi/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Truy xuất và tìm kiếm vector

Khi người dùng đặt câu hỏi, bộ truy xuất chuyển câu hỏi thành vector bằng bộ mã hóa truy vấn, sau đó tìm kiếm trong chỉ mục tìm kiếm tài liệu để tìm các vector liên quan trong tài liệu có liên quan đến đầu vào. Sau khi hoàn tất, bộ truy xuất chuyển cả vector đầu vào lẫn vector tài liệu thành văn bản rồi đưa chúng qua LLM.

### Truy xuất

Truy xuất diễn ra khi hệ thống cố gắng nhanh chóng tìm các tài liệu trong chỉ mục đáp ứng tiêu chí tìm kiếm. Mục tiêu của bộ truy xuất là lấy các tài liệu sẽ được dùng để cung cấp ngữ cảnh và làm nền tảng cho LLM bằng dữ liệu của bạn.

Có một số cách để thực hiện tìm kiếm trong cơ sở dữ liệu, chẳng hạn như:

- **Tìm kiếm từ khóa** - dùng để tìm kiếm văn bản

- **Tìm kiếm vector** - chuyển tài liệu từ văn bản thành các biểu diễn vector bằng mô hình embedding, cho phép thực hiện **tìm kiếm ngữ nghĩa** dựa trên ý nghĩa của từ. Việc truy xuất được thực hiện bằng cách truy vấn các tài liệu có biểu diễn vector gần với câu hỏi của người dùng nhất.

- **Kết hợp** - kết hợp cả tìm kiếm từ khóa và tìm kiếm vector.

Thách thức trong quá trình truy xuất xuất hiện khi cơ sở dữ liệu không có câu trả lời tương tự với truy vấn; khi đó, hệ thống sẽ trả về thông tin tốt nhất có thể tìm được. Tuy nhiên, bạn có thể áp dụng các chiến thuật như thiết lập khoảng cách tối đa để xác định mức độ liên quan hoặc sử dụng tìm kiếm kết hợp giữa từ khóa và vector. Trong bài học này, chúng ta sẽ sử dụng tìm kiếm kết hợp, kết hợp cả tìm kiếm vector và từ khóa. Chúng ta sẽ lưu dữ liệu vào một dataframe với các cột chứa những đoạn văn bản và embedding.

### Độ tương đồng vector

Bộ truy xuất sẽ tìm kiếm trong cơ sở tri thức các embedding gần nhau—những láng giềng gần nhất—vì chúng biểu thị các văn bản tương tự nhau. Trong tình huống này, khi người dùng gửi truy vấn, truy vấn trước tiên được chuyển thành embedding rồi đối chiếu với các embedding tương tự. Phép đo phổ biến nhất để so sánh độ tương đồng vector là độ tương đồng cosine, được tính dựa trên góc giữa hai vector.

Các chỉ số khác có thể dùng để đo độ tương đồng gồm khoảng cách Euclid, là đường thẳng giữa hai đầu mút vector, và tích vô hướng, đo tổng tích của các phần tử tương ứng trong hai vector.

### Chỉ mục tìm kiếm

Khi thực hiện truy xuất, chúng ta cần xây dựng chỉ mục tìm kiếm cho cơ sở tri thức trước khi tiến hành tìm kiếm. Chỉ mục lưu trữ các embedding và có thể nhanh chóng truy xuất các đoạn tương tự nhất ngay cả trong một cơ sở dữ liệu lớn. Chúng ta có thể tạo chỉ mục cục bộ bằng cách sử dụng:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Xếp hạng lại

Sau khi truy vấn cơ sở dữ liệu, bạn có thể cần sắp xếp kết quả theo mức độ liên quan. Một LLM xếp hạng lại sử dụng Học máy để cải thiện mức độ liên quan của kết quả tìm kiếm bằng cách sắp xếp chúng từ phù hợp nhất trở xuống. Với Azure AI Search, việc xếp hạng lại được thực hiện tự động bằng bộ xếp hạng ngữ nghĩa. Ví dụ về cách thức hoạt động của việc xếp hạng lại bằng các láng giềng gần nhất:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

## Kết hợp tất cả lại

Bước cuối cùng là đưa LLM vào quy trình để có thể nhận được các câu trả lời dựa trên dữ liệu của chúng ta. Chúng ta có thể triển khai như sau:

```python
user_input = "what is a perceptron?"

def chatbot(user_input):
    # Convert the question to a query vector
    query_vector = create_embeddings(user_input)

    # Find the most similar documents
    distances, indices = nbrs.kneighbors([query_vector])

    # add documents to query  to provide context
    history = []
    for index in indices[0]:
        history.append(flattened_df['chunks'].iloc[index])

    # combine the history and the user input
    history.append(user_input)

    # create a message object
    messages=[
        {"role": "system", "content": "You are an AI assistant that helps with AI questions."},
        {"role": "user", "content": "\n\n".join(history) }
    ]

    # use the Responses API to generate a response
    response = client.responses.create(
        model="gpt-5-mini",
        max_output_tokens=800,
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Đánh giá ứng dụng

### Các chỉ số đánh giá

- Chất lượng câu trả lời được cung cấp, đảm bảo câu trả lời nghe tự nhiên, trôi chảy và giống con người

- Mức độ bám sát dữ liệu: đánh giá xem câu trả lời có xuất phát từ các tài liệu được cung cấp hay không

- Mức độ liên quan: đánh giá xem câu trả lời có khớp và liên quan đến câu hỏi được đặt ra hay không

- Độ trôi chảy - câu trả lời có hợp lý về mặt ngữ pháp hay không

## Các trường hợp sử dụng RAG (Tạo sinh tăng cường truy xuất) và cơ sở dữ liệu vector

Có nhiều trường hợp sử dụng khác nhau mà RAG có thể cải thiện ứng dụng của bạn, chẳng hạn như:

- Hỏi đáp: nền tảng hóa cuộc trò chuyện bằng dữ liệu công ty để nhân viên có thể dùng đặt câu hỏi.

- Hệ thống đề xuất: tạo một hệ thống đối chiếu các giá trị tương tự nhất, ví dụ như phim, nhà hàng và nhiều nội dung khác.

- Dịch vụ chatbot: lưu trữ lịch sử trò chuyện và cá nhân hóa cuộc hội thoại dựa trên dữ liệu người dùng.

- Tìm kiếm hình ảnh dựa trên embedding vector, hữu ích khi nhận dạng hình ảnh và phát hiện bất thường.

## Tóm tắt

Bài học này đã trình bày những kiến thức nền tảng về RAG, từ việc bổ sung dữ liệu vào ứng dụng đến xử lý truy vấn và tạo câu trả lời. Các framework như Semantic Kernel và LangChain có thể giúp tổ chức các quy trình truy xuất. Nếu ứng dụng của bạn cần một tác tử để quyết định thời điểm truy xuất thông tin hoặc gọi các công cụ khác, hãy tiếp tục với [Bài học 17: Xây dựng tác tử AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), bài học sử dụng Microsoft Agent Framework và Microsoft Foundry.

## Bài tập

Để tiếp tục tìm hiểu về Tạo sinh tăng cường truy xuất (RAG), bạn có thể xây dựng:

- Xây dựng giao diện người dùng cho ứng dụng bằng framework bạn chọn

- Sử dụng một framework, LangChain hoặc Semantic Kernel, và tạo lại ứng dụng của bạn.

Chúc mừng bạn đã hoàn thành bài học 👏.

## Việc học không dừng lại ở đây, hãy tiếp tục hành trình

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập Học tập về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->