# Tạo sinh tăng cường truy xuất (RAG) và cơ sở dữ liệu vector

[![Tạo sinh tăng cường truy xuất (RAG) và cơ sở dữ liệu vector](../../../translated_images/vi/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Trong bài học về ứng dụng tìm kiếm, chúng ta đã tìm hiểu sơ lược cách tích hợp dữ liệu của riêng bạn vào các Mô hình Ngôn ngữ Lớn (LLM). Trong bài học này, chúng ta sẽ tìm hiểu sâu hơn về các khái niệm nền tảng hóa dữ liệu trong ứng dụng LLM, cơ chế của quy trình này và các phương pháp lưu trữ dữ liệu, bao gồm cả embedding và văn bản.

> **Video sẽ sớm có**

## Giới thiệu

Trong bài học này, chúng ta sẽ đề cập đến những nội dung sau:

- Giới thiệu về RAG, RAG là gì và vì sao được sử dụng trong AI (trí tuệ nhân tạo).

- Tìm hiểu cơ sở dữ liệu vector là gì và tạo một cơ sở dữ liệu cho ứng dụng của chúng ta.

- Ví dụ thực tế về cách tích hợp RAG vào ứng dụng.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Giải thích tầm quan trọng của RAG trong việc truy xuất và xử lý dữ liệu.

- Thiết lập ứng dụng RAG và nền tảng hóa LLM bằng dữ liệu của bạn

- Tích hợp hiệu quả RAG và cơ sở dữ liệu vector vào các ứng dụng LLM.

## Tình huống của chúng ta: tăng cường LLM bằng dữ liệu riêng

Trong bài học này, chúng ta muốn thêm ghi chú riêng vào công ty khởi nghiệp giáo dục, để chatbot có thể tiếp cận thêm thông tin về các môn học khác nhau. Với những ghi chú này, người học sẽ có thể học tốt hơn và hiểu các chủ đề khác nhau, nhờ đó ôn tập cho kỳ thi dễ dàng hơn. Để xây dựng tình huống này, chúng ta sẽ sử dụng:

- `Azure OpenAI:` LLM mà chúng ta sẽ dùng để tạo chatbot

- `AI for beginners' lesson on Neural Networks`: đây sẽ là dữ liệu dùng làm nền tảng cho LLM

- `Azure AI Search` và cơ sở dữ liệu vector `Azure Cosmos DB:` để lưu trữ dữ liệu và tạo chỉ mục tìm kiếm

Người dùng sẽ có thể tạo câu đố luyện tập và thẻ ghi nhớ ôn tập từ ghi chú của mình, đồng thời tóm tắt ghi chú thành những phần tổng quan súc tích. Để bắt đầu, hãy cùng tìm hiểu RAG là gì và cách thức hoạt động:

## Tạo sinh tăng cường truy xuất (RAG)

Chatbot được vận hành bởi LLM xử lý lời nhắc của người dùng để tạo câu trả lời. Chatbot được thiết kế để tương tác và trao đổi với người dùng về nhiều chủ đề. Tuy nhiên, câu trả lời bị giới hạn bởi ngữ cảnh được cung cấp và dữ liệu huấn luyện nền tảng. Ví dụ, GPT-4 có mốc giới hạn kiến thức là tháng 9 năm 2021, nghĩa là mô hình không biết về các sự kiện xảy ra sau thời điểm này. Ngoài ra, dữ liệu dùng để huấn luyện LLM không bao gồm thông tin bảo mật như ghi chú cá nhân hoặc sổ tay sản phẩm của công ty.

### Cách RAG (Tạo sinh tăng cường truy xuất) hoạt động

![hình minh họa cách RAG hoạt động](../../../translated_images/vi/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Giả sử bạn muốn triển khai một chatbot tạo câu đố từ ghi chú của mình, bạn sẽ cần kết nối với cơ sở tri thức. Đây là lúc RAG phát huy tác dụng. RAG hoạt động như sau:

- **Cơ sở tri thức:** Trước khi truy xuất, các tài liệu này cần được nạp và tiền xử lý, thường là chia các tài liệu lớn thành những đoạn nhỏ hơn, chuyển chúng thành embedding văn bản rồi lưu vào cơ sở dữ liệu.

- **Truy vấn của người dùng:** người dùng đặt câu hỏi

- **Truy xuất:** Khi người dùng đặt câu hỏi, mô hình embedding truy xuất thông tin liên quan từ cơ sở tri thức để cung cấp thêm ngữ cảnh, sau đó ngữ cảnh này sẽ được đưa vào lời nhắc.

- **Tạo sinh tăng cường:** LLM cải thiện câu trả lời dựa trên dữ liệu được truy xuất. Nhờ đó, câu trả lời được tạo ra không chỉ dựa trên dữ liệu đã tiền huấn luyện mà còn dựa trên thông tin liên quan từ ngữ cảnh được bổ sung. Dữ liệu truy xuất được dùng để tăng cường câu trả lời của LLM. Sau đó, LLM trả lời câu hỏi của người dùng.

![Sơ đồ thể hiện kiến trúc RAG](../../../translated_images/vi/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG kết hợp một bộ truy xuất với một bộ tạo sinh: truy vấn được chuyển thành vector, đối chiếu với chỉ mục tài liệu để tìm các đoạn văn bản liên quan, rồi những đoạn này được cung cấp làm ngữ cảnh cho LLM để tạo câu trả lời. Bộ truy xuất và bộ tạo sinh có thể sử dụng các mô hình khác nhau; RAG không yêu cầu một transformer encoder-decoder.

Theo bài báo đề xuất [Retrieval-Augmented Generation for Knowledge intensive NLP (natural language processing software) Tasks](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst), có hai cách tiếp cận khi triển khai RAG:

- **_RAG-Sequence_** sử dụng các tài liệu được truy xuất để dự đoán câu trả lời tốt nhất có thể cho truy vấn của người dùng

- **RAG-Token** sử dụng tài liệu để tạo token tiếp theo, rồi truy xuất chúng để trả lời truy vấn của người dùng

### Vì sao nên sử dụng RAG? 

- **Thông tin phong phú:** đảm bảo câu trả lời bằng văn bản luôn cập nhật và mới nhất. Do đó, phương pháp này cải thiện hiệu suất trong các tác vụ chuyên biệt theo lĩnh vực nhờ truy cập cơ sở tri thức nội bộ.

- Giảm bịa đặt bằng cách sử dụng **dữ liệu có thể kiểm chứng** trong cơ sở tri thức để cung cấp ngữ cảnh cho truy vấn của người dùng.

- **Tiết kiệm chi phí** hơn vì kinh tế hơn so với tinh chỉnh LLM

## Tạo cơ sở tri thức

Ứng dụng của chúng ta dựa trên dữ liệu cá nhân, cụ thể là bài học Mạng nơ-ron trong chương trình AI for Beginners.

### Cơ sở dữ liệu vector

Khác với cơ sở dữ liệu truyền thống, cơ sở dữ liệu vector là một loại cơ sở dữ liệu chuyên dụng được thiết kế để lưu trữ, quản lý và tìm kiếm các vector embedding. Cơ sở dữ liệu này lưu trữ các biểu diễn dạng số của tài liệu. Việc chuyển dữ liệu thành embedding dạng số giúp hệ thống AI dễ hiểu và xử lý dữ liệu hơn.

Vì LLM bị giới hạn về số lượng token đầu vào, chúng ta chia tài liệu thành các đoạn trước khi tạo embedding. Nếu làm việc với tài liệu lớn hoặc văn bản dài, bạn có thể chia chúng thành các đoạn dựa trên những truy vấn dự kiến. Có thể chia theo cấp độ câu hoặc đoạn văn. Vì việc chia đoạn dựa vào ý nghĩa của các từ xung quanh, bạn có thể bổ sung ngữ cảnh khác cho một đoạn, chẳng hạn như thêm tiêu đề tài liệu hoặc thêm một phần văn bản trước hoặc sau đoạn đó. Bạn có thể chia dữ liệu như sau:

Một số cơ sở dữ liệu vector phổ biến gồm Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant và DeepLake. Bạn có thể tạo một mô hình Azure Cosmos DB bằng Azure CLI với lệnh sau:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Chuyển văn bản thành embedding

Trước khi lưu trữ dữ liệu, chúng ta cần chuyển dữ liệu thành embedding vector. Nếu làm việc với tài liệu lớn hoặc văn bản dài, bạn có thể chia chúng thành các đoạn dựa trên truy vấn dự kiến. Có thể chia đoạn ở cấp câu hoặc cấp đoạn văn. Vì việc chia đoạn dựa vào ý nghĩa của các từ xung quanh, bạn có thể bổ sung ngữ cảnh khác cho một đoạn, chẳng hạn như thêm tiêu đề tài liệu hoặc thêm một phần văn bản trước hoặc sau đoạn đó. Bạn có thể chia dữ liệu như sau:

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

Sau khi chia đoạn, chúng ta có thể tạo embedding cho văn bản bằng nhiều mô hình embedding khác nhau. Một số mô hình bạn có thể sử dụng gồm: word2vec, ada-002 của OpenAI, Azure Computer Vision và nhiều mô hình khác. Việc chọn mô hình sử dụng phụ thuộc vào ngôn ngữ bạn dùng, loại nội dung được mã hóa (văn bản/hình ảnh/âm thanh), kích thước đầu vào mà mô hình có thể mã hóa và độ dài đầu ra embedding.

Ví dụ về văn bản được embedding bằng mô hình `text-embedding-ada-002` của OpenAI:
![embedding của từ cat](../../../translated_images/vi/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Truy xuất và tìm kiếm vector

Khi người dùng đặt câu hỏi, bộ truy xuất chuyển câu hỏi thành vector bằng bộ mã hóa truy vấn, sau đó tìm kiếm trong chỉ mục tìm kiếm tài liệu để tìm các vector liên quan trong tài liệu có liên quan đến đầu vào. Sau khi hoàn tất, bộ truy xuất chuyển cả vector đầu vào lẫn vector tài liệu thành văn bản rồi đưa qua LLM.

### Truy xuất

Quá trình truy xuất diễn ra khi hệ thống cố gắng nhanh chóng tìm các tài liệu trong chỉ mục đáp ứng tiêu chí tìm kiếm. Mục tiêu của bộ truy xuất là lấy được các tài liệu sẽ được dùng để cung cấp ngữ cảnh và nền tảng hóa LLM bằng dữ liệu của bạn.

Có một số cách thực hiện tìm kiếm trong cơ sở dữ liệu, chẳng hạn như:

- **Tìm kiếm từ khóa** - dùng để tìm kiếm văn bản

- **Tìm kiếm vector** - chuyển tài liệu từ văn bản thành các biểu diễn vector bằng mô hình embedding, cho phép **tìm kiếm ngữ nghĩa** dựa trên ý nghĩa của từ. Việc truy xuất được thực hiện bằng cách truy vấn các tài liệu có biểu diễn vector gần nhất với câu hỏi của người dùng.

- **Kết hợp** - kết hợp cả tìm kiếm từ khóa và tìm kiếm vector.

Một thách thức trong quá trình truy xuất là khi cơ sở dữ liệu không có câu trả lời nào tương tự với truy vấn, hệ thống sẽ trả về thông tin phù hợp nhất có thể tìm được. Tuy nhiên, bạn có thể sử dụng các phương pháp như thiết lập khoảng cách tối đa để xác định mức độ liên quan hoặc dùng tìm kiếm kết hợp cả từ khóa và vector. Trong bài học này, chúng ta sẽ sử dụng tìm kiếm kết hợp, tức là kết hợp tìm kiếm vector và tìm kiếm từ khóa. Chúng ta sẽ lưu dữ liệu vào một dataframe có các cột chứa những đoạn văn bản cùng embedding tương ứng.

### Độ tương đồng vector

Bộ truy xuất sẽ tìm trong cơ sở dữ liệu tri thức các embedding gần nhau—các láng giềng gần nhất—vì chúng đại diện cho những văn bản tương tự. Trong tình huống này, khi người dùng gửi truy vấn, truy vấn trước tiên được chuyển thành embedding rồi đối chiếu với các embedding tương tự. Phép đo phổ biến nhất để so sánh độ tương đồng vector là độ tương đồng cosine, dựa trên góc giữa hai vector.

Các chỉ số khác để đo độ tương đồng gồm khoảng cách Euclid, là đường thẳng giữa hai đầu mút vector, và tích vô hướng, đo tổng tích của các phần tử tương ứng trong hai vector.

### Chỉ mục tìm kiếm

Khi thực hiện truy xuất, chúng ta cần xây dựng chỉ mục tìm kiếm cho cơ sở tri thức trước khi tìm kiếm. Chỉ mục sẽ lưu trữ embedding và có thể nhanh chóng truy xuất những đoạn tương tự nhất, ngay cả trong cơ sở dữ liệu lớn. Chúng ta có thể tạo chỉ mục cục bộ bằng cách sử dụng:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Xếp hạng lại

Sau khi truy vấn cơ sở dữ liệu, bạn có thể cần sắp xếp kết quả theo mức độ liên quan. LLM xếp hạng lại sử dụng Học máy để cải thiện mức độ liên quan của kết quả tìm kiếm bằng cách sắp xếp chúng từ phù hợp nhất trở xuống. Khi sử dụng Azure AI Search, quá trình xếp hạng lại được tự động thực hiện bằng bộ xếp hạng ngữ nghĩa. Ví dụ về cách xếp hạng lại hoạt động bằng cách sử dụng các láng giềng gần nhất:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Bài tập tùy chọn: từ chối câu hỏi không có đoạn văn hỗ trợ

Chỉ mục trên sử dụng khoảng cách Euclid mặc định: **khoảng cách càng nhỏ càng tốt**. `kneighbors` vẫn trả về các đoạn gần nhất ngay cả khi không đoạn nào trả lời được câu hỏi. Hãy thử thiết lập khoảng cách tối đa trước khi sử dụng các đoạn đó:

1. Tạo một tập hiệu chuẩn có gắn nhãn gồm một số câu hỏi được dữ liệu bài học trả lời, chẳng hạn như "Perceptron thực hiện loại phân loại nào?" và "Những khung mạng nơ-ron nào được đề cập?", cùng một số câu hỏi cố ý không có câu trả lời trong dữ liệu, chẳng hạn như "Thủ đô của Nhật Bản là gì?" và "Làm thế nào để nướng bánh mì men tự nhiên?" Kiểm tra các đoạn nguồn để xác nhận nhãn.
2. Tạo embedding cho từng câu hỏi bằng `create_embeddings`, truy vấn `nbrs.kneighbors([query_vector])` và ghi lại khoảng cách gần nhất (`distances[0][0]`) cùng với nhãn tương ứng. So sánh các khoảng cách và chọn giá trị tối đa từ những ví dụ đã gắn nhãn này; các giá trị có thể chồng lấn, vì vậy hãy cân nhắc cả các câu hỏi có câu trả lời bị từ chối lẫn các câu hỏi không có câu trả lời được chấp nhận.
3. Kiểm tra giá trị tối đa đã chọn bằng các câu hỏi có và không có câu trả lời riêng, không dùng trong quá trình hiệu chuẩn. Xem xét các đoạn được truy xuất và so sánh quyết định với nhãn. Nếu kết quả chưa tốt, hãy xem lại tập hiệu chuẩn và đánh giá lại bằng những câu hỏi mới được giữ riêng.
4. Để mở rộng chatbot bên dưới, hãy ghép từng khoảng cách trả về với chỉ mục tương ứng và chỉ đưa vào các đoạn có khoảng cách **nhỏ hơn hoặc bằng** giá trị tối đa của bạn. Nếu không có đoạn nào đạt điều kiện, hãy trả về một thông báo chẳng hạn như "Không có đủ bằng chứng trong các tài liệu được cung cấp để trả lời câu hỏi này." trước khi gọi mô hình. Nếu có, chỉ dùng các đoạn đạt điều kiện làm ngữ cảnh.

Khoảng cách là một phương pháp ước lượng, không phải bằng chứng cho thấy một đoạn văn trả lời được câu hỏi. Hãy hiệu chuẩn lại giá trị tối đa nếu tập dữ liệu hoặc embedding thay đổi; không sử dụng lại ngưỡng từ một chỉ số khoảng cách hoặc độ tương đồng khác.

## Kết hợp mọi thứ

Bước cuối cùng là đưa LLM vào quy trình để nhận được câu trả lời dựa trên dữ liệu của chúng ta. Chúng ta có thể triển khai như sau:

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

### Chỉ số đánh giá

- Chất lượng câu trả lời, đảm bảo câu trả lời tự nhiên, trôi chảy và giống người viết

- Mức độ bám sát dữ liệu: đánh giá liệu câu trả lời có xuất phát từ các tài liệu được cung cấp hay không

- Mức độ liên quan: đánh giá xem câu trả lời có khớp và liên quan đến câu hỏi được đặt ra hay không

- Độ trôi chảy - câu trả lời có đúng ngữ pháp và hợp lý hay không

## Các trường hợp sử dụng RAG (Tạo sinh tăng cường truy xuất) và cơ sở dữ liệu vector

Có nhiều trường hợp sử dụng khác nhau mà RAG có thể cải thiện ứng dụng của bạn, chẳng hạn như:

- Hỏi và Đáp: nền tảng hóa câu trả lời bằng dữ liệu công ty trong một cuộc trò chuyện để nhân viên có thể đặt câu hỏi.

- Hệ thống đề xuất: tạo một hệ thống tìm các giá trị tương tự nhất, ví dụ như phim, nhà hàng và nhiều nội dung khác.

- Dịch vụ chatbot: lưu trữ lịch sử trò chuyện và cá nhân hóa cuộc trò chuyện dựa trên dữ liệu người dùng.

- Tìm kiếm hình ảnh dựa trên embedding vector, hữu ích trong nhận dạng hình ảnh và phát hiện bất thường.

## Tóm tắt

Bài học này đã trình bày các kiến thức cơ bản về RAG, từ việc thêm dữ liệu vào ứng dụng đến xử lý truy vấn và tạo câu trả lời. Các framework như Semantic Kernel và LangChain có thể giúp tổ chức quy trình truy xuất. Nếu ứng dụng của bạn cần một tác tử để lựa chọn thời điểm truy xuất thông tin hoặc gọi các công cụ khác, hãy tiếp tục với [Bài học 17: Xây dựng tác tử AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), bài học sử dụng Microsoft Agent Framework và Microsoft Foundry.

## Bài tập

Để tiếp tục tìm hiểu về Tạo sinh tăng cường truy xuất (RAG), bạn có thể xây dựng:

- Xây dựng giao diện người dùng cho ứng dụng bằng framework bạn chọn

- Sử dụng một framework, LangChain hoặc Semantic Kernel, và tái tạo ứng dụng của bạn.

Chúc mừng bạn đã hoàn thành bài học 👏.

## Việc học không dừng lại ở đây, hãy tiếp tục hành trình

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập học tập Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->