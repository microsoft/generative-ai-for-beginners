# Tạo sinh tăng cường truy xuất (RAG) và cơ sở dữ liệu vector

[![Tạo sinh tăng cường truy xuất (RAG) và cơ sở dữ liệu vector](../../../translated_images/vi/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

Trong bài học về ứng dụng tìm kiếm, chúng ta đã tìm hiểu sơ lược cách tích hợp dữ liệu của riêng bạn vào các mô hình ngôn ngữ lớn (LLM). Trong bài học này, chúng ta sẽ tìm hiểu sâu hơn về các khái niệm neo dữ liệu vào ứng dụng LLM, cơ chế của quy trình này và các phương pháp lưu trữ dữ liệu, bao gồm cả vector nhúng và văn bản.

> **Video sẽ sớm được đăng**

## Giới thiệu

Trong bài học này, chúng ta sẽ tìm hiểu những nội dung sau:

- Giới thiệu về RAG, khái niệm này là gì và tại sao được sử dụng trong AI (trí tuệ nhân tạo).

- Tìm hiểu cơ sở dữ liệu vector là gì và tạo một cơ sở dữ liệu cho ứng dụng của chúng ta.

- Ví dụ thực tế về cách tích hợp RAG vào một ứng dụng.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Giải thích tầm quan trọng của RAG trong việc truy xuất và xử lý dữ liệu.

- Thiết lập ứng dụng RAG và neo LLM bằng dữ liệu của bạn

- Tích hợp RAG và cơ sở dữ liệu vector hiệu quả vào các ứng dụng LLM.

## Tình huống của chúng ta: tăng cường LLM bằng dữ liệu của chính mình

Trong bài học này, chúng ta muốn bổ sung ghi chú của mình vào dự án khởi nghiệp giáo dục, để chatbot có thể cung cấp thêm thông tin về các môn học khác nhau. Với những ghi chú này, người học sẽ có thể học tốt hơn và hiểu các chủ đề khác nhau, nhờ đó việc ôn tập cho kỳ thi trở nên dễ dàng hơn. Để xây dựng tình huống này, chúng ta sẽ sử dụng:

- `Azure OpenAI:` LLM sẽ dùng để tạo chatbot

- `AI for beginners' lesson on Neural Networks`: đây sẽ là dữ liệu dùng để neo LLM của chúng ta

- `Azure AI Search` và `Azure Cosmos DB:` cơ sở dữ liệu vector để lưu trữ dữ liệu và tạo chỉ mục tìm kiếm

Người dùng sẽ có thể tạo các bài trắc nghiệm thực hành và thẻ ghi nhớ ôn tập từ ghi chú của mình, đồng thời tóm tắt ghi chú thành những bản tổng quan súc tích. Để bắt đầu, hãy cùng tìm hiểu RAG là gì và cách thức hoạt động của nó:

## Tạo sinh tăng cường truy xuất (RAG)

Chatbot được vận hành bằng LLM xử lý lời nhắc của người dùng để tạo phản hồi. Chatbot được thiết kế để tương tác và trao đổi với người dùng về nhiều chủ đề khác nhau. Tuy nhiên, phản hồi của nó bị giới hạn bởi ngữ cảnh được cung cấp và dữ liệu huấn luyện nền tảng. Ví dụ, giới hạn kiến thức của GPT-4 là tháng 9 năm 2021, nghĩa là mô hình không biết về các sự kiện xảy ra sau thời điểm đó. Ngoài ra, dữ liệu dùng để huấn luyện LLM không bao gồm thông tin mật như ghi chú cá nhân hoặc sổ tay sản phẩm của công ty.

### Cách RAG (Tạo sinh tăng cường truy xuất) hoạt động

![hình minh họa cách RAG hoạt động](../../../translated_images/vi/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Giả sử bạn muốn triển khai một chatbot tạo câu đố từ ghi chú của mình, bạn sẽ cần kết nối với cơ sở tri thức. Đây là lúc RAG phát huy tác dụng. RAG hoạt động như sau:

- **Cơ sở tri thức:** Trước khi truy xuất, các tài liệu này cần được nhập vào và tiền xử lý, thường là chia tài liệu lớn thành các đoạn nhỏ hơn, chuyển chúng thành vector nhúng văn bản và lưu trữ trong cơ sở dữ liệu.

- **Truy vấn của người dùng:** người dùng đặt câu hỏi

- **Truy xuất:** Khi người dùng đặt câu hỏi, mô hình nhúng truy xuất thông tin liên quan từ cơ sở tri thức để cung cấp thêm ngữ cảnh, sau đó ngữ cảnh này được đưa vào lời nhắc.

- **Tạo sinh tăng cường:** LLM cải thiện phản hồi dựa trên dữ liệu đã truy xuất. Nhờ đó, phản hồi được tạo ra không chỉ dựa trên dữ liệu tiền huấn luyện mà còn dựa trên thông tin liên quan từ ngữ cảnh bổ sung. Dữ liệu truy xuất được dùng để tăng cường phản hồi của LLM. Sau đó, LLM trả lời câu hỏi của người dùng.

![Sơ đồ minh họa kiến trúc RAG](../../../translated_images/vi/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG kết hợp bộ truy xuất với bộ tạo sinh: truy vấn được chuyển thành vector, đối chiếu với chỉ mục tài liệu để tìm các đoạn văn bản liên quan, rồi những đoạn này được cung cấp làm ngữ cảnh cho LLM để tạo phản hồi. Bộ truy xuất và bộ tạo sinh có thể sử dụng các mô hình khác nhau; RAG không yêu cầu transformer mã hóa-giải mã.

Hai phương pháp triển khai RAG theo bài báo được đề xuất: [Tạo sinh tăng cường truy xuất cho các tác vụ NLP đòi hỏi nhiều kiến thức (phần mềm xử lý ngôn ngữ tự nhiên) Tác vụ](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) bao gồm:

- **_RAG-Sequence_** sử dụng các tài liệu đã truy xuất để dự đoán câu trả lời tốt nhất có thể cho truy vấn của người dùng

- **RAG-Token** sử dụng tài liệu để tạo token tiếp theo, rồi truy xuất chúng để trả lời truy vấn của người dùng

### Tại sao nên sử dụng RAG? 

- **Thông tin phong phú:** đảm bảo phản hồi bằng văn bản luôn cập nhật. Do đó, phương pháp này cải thiện hiệu suất trên các tác vụ chuyên biệt theo lĩnh vực bằng cách truy cập cơ sở tri thức nội bộ.

- Giảm thông tin bịa đặt bằng cách sử dụng **dữ liệu có thể kiểm chứng** trong cơ sở tri thức để cung cấp ngữ cảnh cho truy vấn của người dùng.

- Phương pháp này **tiết kiệm chi phí** vì có chi phí thấp hơn so với tinh chỉnh LLM

## Tạo cơ sở tri thức

Ứng dụng của chúng ta dựa trên dữ liệu cá nhân, cụ thể là bài học Mạng nơ-ron trong chương trình AI for Beginners.

### Cơ sở dữ liệu vector

Khác với cơ sở dữ liệu truyền thống, cơ sở dữ liệu vector là một loại cơ sở dữ liệu chuyên dụng được thiết kế để lưu trữ, quản lý và tìm kiếm các vector nhúng. Cơ sở dữ liệu này lưu trữ biểu diễn dạng số của tài liệu. Chuyển dữ liệu thành vector nhúng dạng số giúp hệ thống AI hiểu và xử lý dữ liệu dễ dàng hơn.

Vì LLM bị giới hạn số lượng token đầu vào, chúng ta chia tài liệu thành các đoạn trước khi tạo vector nhúng. Khi người dùng đặt câu hỏi, các vector nhúng tương đồng nhất với truy vấn sẽ xác định những đoạn văn bản liên quan, rồi các đoạn này được trả về cùng với lời nhắc. Việc chia đoạn cũng giảm số token được gửi đến LLM, từ đó có thể giảm chi phí.

Một số cơ sở dữ liệu vector phổ biến gồm Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant và DeepLake. Bạn có thể tạo mô hình Azure Cosmos DB bằng Azure CLI với lệnh sau:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Từ văn bản đến vector nhúng

Trước khi lưu dữ liệu, chúng ta cần chuyển dữ liệu thành vector nhúng rồi mới lưu vào cơ sở dữ liệu. Nếu làm việc với tài liệu lớn hoặc văn bản dài, bạn có thể chia chúng thành các đoạn dựa trên những truy vấn dự kiến. Có thể chia đoạn theo câu hoặc theo đoạn văn. Vì việc chia đoạn dựa vào ý nghĩa của các từ xung quanh, bạn có thể thêm ngữ cảnh khác vào một đoạn, chẳng hạn như tiêu đề tài liệu hoặc một phần văn bản trước hay sau đoạn đó. Bạn có thể chia dữ liệu như sau:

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

Sau khi chia thành các đoạn, chúng ta có thể tạo vector nhúng cho văn bản bằng nhiều mô hình khác nhau. Một số mô hình có thể sử dụng gồm word2vec, ada-002 của OpenAI, Azure Computer Vision và nhiều mô hình khác. Việc chọn mô hình sẽ tùy thuộc vào ngôn ngữ bạn sử dụng, loại nội dung được mã hóa (văn bản/hình ảnh/âm thanh), kích thước đầu vào mà mô hình có thể mã hóa và độ dài đầu ra vector nhúng.

Ví dụ về văn bản được nhúng bằng mô hình `text-embedding-ada-002` của OpenAI là:
![vector nhúng của từ cat](../../../translated_images/vi/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Truy xuất và tìm kiếm vector

Khi người dùng đặt câu hỏi, bộ truy xuất chuyển câu hỏi thành vector bằng bộ mã hóa truy vấn, sau đó tìm kiếm các vector liên quan đến dữ liệu đầu vào trong chỉ mục tìm kiếm tài liệu. Sau khi hoàn tất, bộ truy xuất chuyển cả vector đầu vào lẫn vector tài liệu thành văn bản rồi đưa chúng qua LLM.

### Truy xuất

Truy xuất diễn ra khi hệ thống tìm cách nhanh chóng tìm các tài liệu trong chỉ mục đáp ứng tiêu chí tìm kiếm. Mục tiêu của bộ truy xuất là lấy được các tài liệu dùng để cung cấp ngữ cảnh và neo LLM bằng dữ liệu của bạn.

Có một số cách tìm kiếm trong cơ sở dữ liệu, chẳng hạn như:

- **Tìm kiếm từ khóa** - dùng để tìm kiếm văn bản

- **Tìm kiếm vector** - chuyển tài liệu từ văn bản thành biểu diễn vector bằng các mô hình nhúng, cho phép thực hiện **tìm kiếm ngữ nghĩa** dựa trên ý nghĩa của từ. Việc truy xuất được thực hiện bằng cách truy vấn các tài liệu có biểu diễn vector gần với câu hỏi của người dùng nhất.

- **Kết hợp** - kết hợp cả tìm kiếm từ khóa và tìm kiếm vector.

Một thách thức trong quá trình truy xuất là khi cơ sở dữ liệu không có phản hồi tương tự với truy vấn. Khi đó, hệ thống sẽ trả về thông tin tốt nhất có thể tìm được. Tuy nhiên, bạn có thể áp dụng các biện pháp như đặt khoảng cách tối đa để xác định mức độ liên quan hoặc sử dụng tìm kiếm kết hợp từ khóa và vector. Trong bài học này, chúng ta sẽ dùng tìm kiếm kết hợp, tức là kết hợp tìm kiếm vector và tìm kiếm từ khóa. Chúng ta sẽ lưu dữ liệu trong một dataframe có các cột chứa những đoạn văn bản và vector nhúng tương ứng.

### Độ tương đồng vector

Bộ truy xuất sẽ tìm trong cơ sở tri thức các vector nhúng gần nhau—các láng giềng gần nhất—vì chúng biểu thị những văn bản tương tự nhau. Trong tình huống này, khi người dùng gửi truy vấn, truy vấn trước tiên được chuyển thành vector nhúng rồi đối chiếu với các vector nhúng tương tự. Phép đo phổ biến nhất để so sánh độ tương đồng vector là độ tương đồng cosine, dựa trên góc giữa hai vector.

Các thước đo khác dùng để đánh giá độ tương đồng gồm khoảng cách Euclid, là đoạn thẳng nối hai đầu mút của vector, và tích vô hướng, đo tổng tích của các phần tử tương ứng trong hai vector.

### Chỉ mục tìm kiếm

Khi thực hiện truy xuất, chúng ta cần tạo chỉ mục tìm kiếm cho cơ sở tri thức trước khi tìm kiếm. Chỉ mục lưu trữ các vector nhúng và có thể nhanh chóng truy xuất những đoạn tương tự nhất ngay cả trong cơ sở dữ liệu lớn. Chúng ta có thể tạo chỉ mục cục bộ bằng cách sử dụng:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Xếp hạng lại

Sau khi truy vấn cơ sở dữ liệu, bạn có thể cần sắp xếp kết quả theo mức độ liên quan. LLM xếp hạng lại sử dụng học máy để cải thiện mức độ liên quan của kết quả tìm kiếm bằng cách sắp xếp chúng từ liên quan nhất trở xuống. Với Azure AI Search, việc xếp hạng lại được tự động thực hiện bằng bộ xếp hạng ngữ nghĩa. Ví dụ sau minh họa cách xếp hạng lại hoạt động bằng các láng giềng gần nhất:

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

Chỉ mục ở trên sử dụng khoảng cách Euclid mặc định: **khoảng cách càng nhỏ càng tốt**. `kneighbors` vẫn trả về các đoạn gần nhất ngay cả khi không đoạn nào trả lời được câu hỏi. Hãy thử đặt khoảng cách tối đa trước khi sử dụng các đoạn đó:

1. Tạo một tập hiệu chỉnh có gắn nhãn gồm một số câu hỏi được trả lời bằng dữ liệu bài học, chẳng hạn như “Perceptron thực hiện loại phân loại nào?” và “Những khung mạng nơ-ron nào được đề cập?”, cùng một số câu hỏi cố ý không có thông tin hỗ trợ, chẳng hạn như “Thủ đô của Nhật Bản là gì?” và “Làm thế nào để nướng bánh mì men chua?”. Kiểm tra các đoạn nguồn để xác nhận nhãn.
2. Nhúng từng câu hỏi bằng `create_embeddings`, truy vấn `nbrs.kneighbors([query_vector])`, rồi ghi lại khoảng cách gần nhất (`distances[0][0]`) cùng với nhãn tương ứng. So sánh các khoảng cách và chọn giá trị tối đa dựa trên những ví dụ đã gắn nhãn này; có thể có sự chồng lấn, vì vậy hãy cân nhắc cả câu hỏi có thông tin hỗ trợ nhưng bị từ chối lẫn câu hỏi không có thông tin hỗ trợ nhưng được chấp nhận.
3. Kiểm tra giá trị tối đa đã chọn bằng các câu hỏi có và không có thông tin hỗ trợ riêng biệt, chưa dùng trong quá trình hiệu chỉnh. Xem lại các đoạn được truy xuất và so sánh quyết định với nhãn. Nếu kết quả không tốt, hãy xem lại tập hiệu chỉnh và đánh giá lại bằng các câu hỏi mới chưa dùng để kiểm tra.
4. Để mở rộng chatbot bên dưới, hãy ghép mỗi khoảng cách trả về với chỉ mục tương ứng và chỉ đưa vào các đoạn có khoảng cách **nhỏ hơn hoặc bằng** giá trị tối đa của bạn. Nếu không có đoạn nào đạt điều kiện, hãy trả về thông báo như “Không có đủ bằng chứng trong các tài liệu được cung cấp để trả lời câu hỏi này.” trước khi gọi mô hình. Nếu có, chỉ sử dụng các đoạn đạt điều kiện làm ngữ cảnh.

Khoảng cách chỉ là một chỉ số gần đúng, không phải bằng chứng cho thấy một đoạn văn trả lời được câu hỏi. Hãy hiệu chỉnh lại giá trị tối đa nếu kho dữ liệu hoặc vector nhúng thay đổi; không dùng lại ngưỡng từ một thước đo khoảng cách hoặc độ tương đồng khác.

## Tổng hợp tất cả

Bước cuối cùng là kết hợp LLM vào quy trình để nhận được các phản hồi dựa trên dữ liệu của chúng ta. Có thể triển khai như sau:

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
        model="gpt-6-luna",
        max_output_tokens=800,
        reasoning={"effort": "none"},
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Đánh giá ứng dụng

### Chỉ số đánh giá

- Chất lượng phản hồi được cung cấp: đảm bảo phản hồi tự nhiên, trôi chảy và giống con người

- Mức độ bám sát dữ liệu: đánh giá xem phản hồi có dựa trên các tài liệu được cung cấp hay không

- Mức độ liên quan: đánh giá xem phản hồi có khớp và liên quan đến câu hỏi được đặt ra hay không

- Độ trôi chảy - phản hồi có hợp lý về mặt ngữ pháp hay không

## Các trường hợp sử dụng RAG (Tạo sinh tăng cường truy xuất) và cơ sở dữ liệu vector

Có nhiều trường hợp sử dụng khác nhau mà RAG có thể cải thiện ứng dụng của bạn, chẳng hạn như:

- Hỏi đáp: neo dữ liệu công ty vào một cuộc trò chuyện để nhân viên có thể đặt câu hỏi.

- Hệ thống đề xuất: tạo hệ thống ghép các mục có giá trị tương tự nhất, chẳng hạn như phim, nhà hàng và nhiều nội dung khác.

- Dịch vụ chatbot: lưu trữ lịch sử trò chuyện và cá nhân hóa cuộc trò chuyện dựa trên dữ liệu người dùng.

- Tìm kiếm hình ảnh dựa trên vector nhúng, hữu ích cho nhận dạng hình ảnh và phát hiện bất thường.

## Tóm tắt

Bài học này trình bày những kiến thức cơ bản về RAG, từ việc thêm dữ liệu vào ứng dụng đến xử lý truy vấn và tạo phản hồi. Các khung như Semantic Kernel và LangChain có thể giúp tổ chức quy trình truy xuất. Nếu ứng dụng của bạn cần một tác tử để quyết định khi nào truy xuất thông tin hoặc gọi các công cụ khác, hãy tiếp tục với [Bài học 17: Xây dựng tác tử AI](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), sử dụng Microsoft Agent Framework và Microsoft Foundry.

## Bài tập

Để tiếp tục tìm hiểu về Tạo sinh tăng cường truy xuất (RAG) bạn có thể xây dựng:

- Xây dựng giao diện người dùng cho ứng dụng bằng khung tùy chọn của bạn

- Sử dụng một khung, LangChain hoặc Semantic Kernel, rồi tạo lại ứng dụng của bạn.

Chúc mừng bạn đã hoàn thành bài học 👏.

## Việc học không dừng lại ở đây, hãy tiếp tục hành trình

Sau khi hoàn thành bài học này, hãy xem [bộ sưu tập bài học về AI tạo sinh](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) để tiếp tục nâng cao kiến thức về AI tạo sinh của bạn!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->