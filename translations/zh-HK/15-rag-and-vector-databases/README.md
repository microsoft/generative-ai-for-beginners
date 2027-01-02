# 檢索增強生成 (RAG) 與向量資料庫

[![檢索增強生成 (RAG) 與向量資料庫](../../../translated_images/zh-HK/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

在搜尋應用程式課堂中，我們簡單介紹了如何將自己的資料整合到大型語言模型 (LLM)之中。本課堂會深入探討如何在 LLM 應用程式中以資料作為依據、相關流程的運作方式，以及儲存資料的方法，包括嵌入向量和文字。

> <strong>影片即將推出</strong>

## 簡介

本課堂會涵蓋以下內容：

- 簡介 RAG、它的定義，以及它在人工智能中的用途 (人工智能).

- 了解甚麼是向量資料庫，並為我們的應用程式建立一個向量資料庫。

- 以實例示範如何將 RAG 整合到應用程式中。

## 學習目標

完成本課堂後，你將能夠：

- 解釋 RAG 在資料擷取和處理方面的重要性。

- 設定 RAG 應用程式，並以你的資料作為 LLM 的依據

- 在 LLM 應用程式中有效整合 RAG 和向量資料庫。

## 我們的情境：以自己的資料強化 LLM

在本課堂中，我們想將自己的筆記加入教育初創公司的應用程式，讓聊天機械人可以取得更多不同科目的資訊。學習者可以利用這些筆記更好地學習和理解不同課題，從而更輕鬆地備考。為了建立這個情境，我們會使用：

- `Azure OpenAI:` 用來建立聊天機械人的 LLM

- `AI for beginners' lesson on Neural Networks`：這些資料會用來為 LLM 提供依據

- `Azure AI Search` 以及 `Azure Cosmos DB:` 用來儲存資料並建立搜尋索引的向量資料庫

使用者可以根據筆記建立練習測驗和溫習閃卡，並將筆記摘要成精簡的概覽。開始之前，先看看甚麼是 RAG，以及它如何運作：

## 檢索增強生成 (RAG)

由 LLM 驅動的聊天機械人會處理使用者提示並生成回應。它的設計旨在提供互動體驗，與使用者討論各式各樣的主題。不過，它的回應只限於所提供的上下文和基礎訓練資料。例如，GPT-4 的知識截止日期是 2021 年 9 月，因此它不了解此日期之後發生的事件。此外，用來訓練 LLM 的資料不包括個人筆記或公司產品手冊等機密資訊。

### RAG 的 (檢索增強生成) 運作方式

![展示 RAG 運作方式的圖示](../../../translated_images/zh-HK/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

假設你想部署一個根據筆記建立測驗的聊天機械人，就需要連接知識庫。這正是 RAG 可以派上用場的地方。RAG 的運作方式如下：

- **知識庫:** 在擷取之前，必須先匯入並預先處理這些文件，通常會將大型文件拆分成較小的區塊、轉換成文字嵌入向量，然後儲存到資料庫。

- **使用者查詢:** 使用者提出問題

- **擷取:** 使用者提出問題時，嵌入模型會從知識庫中擷取相關資訊，提供更多上下文，並將其納入提示中。

- **增強生成:** LLM 會根據擷取的資料加強回應。這樣生成的回應不但會以預訓練資料為基礎，亦會納入新增上下文中的相關資訊。擷取的資料會用來增強 LLM 的回應，然後 LLM 會回答使用者的問題。

![展示 RAG 架構的圖示](../../../translated_images/zh-HK/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG 結合了擷取器和生成器：查詢會轉換成向量，再與文件索引比對以找出相關文字區塊，並將這些區塊作為上下文提供給 LLM，由 LLM 生成回應。擷取器和生成器可以使用不同模型；RAG 並不要求使用編碼器－解碼器 Transformer。

根據提出該論文的研究，實作 RAG 有兩種方式： [用於知識密集型 NLP 的檢索增強生成 (自然語言處理軟件) 任務](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) 包括：

- **_RAG-Sequence_** 使用擷取的文件，為使用者查詢預測最佳答案

- **RAG-Token** 使用文件生成下一個 token，然後再擷取文件以回答使用者查詢

### 為甚麼要使用 RAG？ 

- **資訊豐富度:** 確保文字回應反映最新資訊。因此，透過存取內部知識庫，提升在特定領域任務上的表現。

- 透過使用知識庫中的 <strong>可驗證資料</strong> 為使用者查詢提供上下文，減少捏造內容。

- 它亦 <strong>具成本效益</strong> 因為與微調 LLM 相比，成本較低

## 建立知識庫

我們的應用程式以個人資料為基礎，即 AI for Beginners 課程中的 Neural Network 課堂。

### 向量資料庫

有別於傳統資料庫，向量資料庫是一種專門用來儲存、管理和搜尋嵌入向量的資料庫。它會儲存文件的數值表示。將資料轉換成數值嵌入向量，能令 AI 系統更容易理解和處理資料。

由於 LLM 對輸入 token 數量設有限制，我們會先將文件拆分成區塊，再進行嵌入。使用者提出問題時，與查詢最相似的嵌入向量會找出相關文字區塊，並連同提示一併傳回。分塊亦會減少傳送給 LLM 的 token 數量，因而有助降低成本。

一些常見的向量資料庫包括 Azure Cosmos DB、Clarifyai、Pinecone、Chromadb、ScaNN、Qdrant 和 DeepLake。你可以使用以下命令透過 Azure CLI 建立 Azure Cosmos DB 模型：

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### 從文字轉換成嵌入向量

儲存資料之前，我們需要先將資料轉換成向量嵌入，再存入資料庫。如果你處理的是大型文件或長篇文字，可以根據預期的查詢將它們分塊。分塊可以按句子或段落進行。由於分塊會根據周邊文字推導含義，你可以為區塊加入其他上下文，例如加上文件標題，或加入區塊前後的文字。你可以按以下方式將資料分塊：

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

完成分塊後，我們便可以使用不同的嵌入模型為文字建立嵌入向量。可用的模型包括 word2vec、OpenAI 的 ada-002、Azure Computer Vision 等。選擇模型時，須考慮所使用的語言、編碼內容的類型 (文字/圖像/音訊)、可編碼的輸入大小，以及嵌入輸出的長度。

使用 OpenAI 的 `text-embedding-ada-002` 模型建立文字嵌入向量的例子：
![「cat」一詞的嵌入向量](../../../translated_images/zh-HK/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## 擷取和向量搜尋

使用者提出問題時，擷取器會使用查詢編碼器將問題轉換成向量，然後在文件搜尋索引中搜尋與輸入相關的文件向量。完成後，它會將輸入向量和文件向量轉換成文字，再傳送給 LLM。

### 擷取

當系統嘗試從索引中快速找出符合搜尋條件的文件時，就會進行擷取。擷取器的目標是找出可用來提供上下文，並以你的資料作為 LLM 依據的文件。

我們可以透過多種方式在資料庫中進行搜尋，例如：

- <strong>關鍵字搜尋</strong> －用於文字搜尋

- <strong>向量搜尋</strong> －使用嵌入模型將文件由文字轉換成向量表示，以便進行 <strong>語意搜尋</strong> 根據字詞的意思搜尋。擷取時會查詢向量表示最接近使用者問題的文件。

- <strong>混合搜尋</strong> －結合關鍵字搜尋和向量搜尋。

如果資料庫中沒有與查詢相似的回應，擷取就會遇到難題。系統會傳回可找到的最佳資訊，但你可以採取一些方法，例如設定相關性的最大距離，或使用結合關鍵字搜尋和向量搜尋的混合搜尋。本課堂會使用混合搜尋，也就是結合向量搜尋和關鍵字搜尋。我們會將資料儲存在一個包含文字區塊和嵌入向量欄位的 dataframe 中。

### 向量相似度

擷取器會在知識庫中搜尋彼此接近的嵌入向量，也就是最近鄰，因為它們代表相似的文字。在此情境中，使用者提交查詢時，系統會先將查詢轉換成嵌入向量，再與相似的嵌入向量比對。最常用來比較向量相似度的方法是餘弦相似度，它根據兩個向量之間的角度計算。

其他可用來量度相似度的方法包括歐幾里得距離，即向量端點之間的直線距離；以及點積，即計算兩個向量中對應元素乘積的總和。

### 搜尋索引

進行擷取之前，我們需要先為知識庫建立搜尋索引。索引會儲存嵌入向量，即使資料庫很大，也能快速擷取最相似的區塊。我們可以在本機使用以下方式建立索引：

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### 重新排序

查詢資料庫後，你可能需要按相關程度由高至低排列結果。重新排序 LLM 會運用機器學習，按相關程度排列搜尋結果，提升其相關性。使用 Azure AI Search 時，系統會自動使用語意重新排序器進行重新排序。以下是使用最近鄰進行重新排序的例子：

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### 選做練習：拒絕沒有相關段落支持的問題

上面的索引使用預設的歐幾里得距離： <strong>距離越小越好</strong>. `kneighbors` 即使沒有任何段落能回答問題，系統仍會傳回最近的段落。嘗試在使用這些段落之前設定最大距離：

1. 建立一組有標籤的校準資料，當中包括一些可由課堂資料回答的問題，例如「感知器會進行哪種分類？」和「課堂討論了哪些神經網絡框架？」，以及一些刻意設計成資料不支持的問題，例如「日本的首都是哪裏？」和「如何烤酸種麵包？」檢查來源段落，以確認標籤是否正確。
2. 使用 `create_embeddings`和 query `nbrs.kneighbors([query_vector])`為每個問題建立嵌入向量，並記錄最近距離 (`distances[0][0]`) 及其標籤。比較各距離，並根據這些已標籤例子選擇最大值；由於兩類例子可能有重疊，亦要考慮被拒絕的受支持問題，以及被接受的不受支持問題。
3. 使用未參與校準的其他受支持和不受支持問題，測試選定的最大值。檢查擷取的段落，並將判斷結果與標籤比較。如果結果不理想，請重新檢視校準資料集，並使用新的留出問題再次評估。
4. 作為下方聊天機械人的延伸功能，將每個傳回的距離與其索引配對，只納入距離 <strong>小於或等於</strong> 你所設定最大值的區塊。如果沒有區塊符合條件，請在呼叫模型之前傳回類似「提供的文件中沒有足夠證據回答此問題。」的訊息。否則，只使用符合條件的區塊作為上下文。

距離只是啟發式指標，不能證明某段文字能回答問題。如果語料庫或嵌入向量有所變更，請重新校準最大值；不要沿用其他距離或相似度指標的閾值。

## 整合所有部分

最後一步是加入 LLM，讓回應以我們的資料為依據。我們可以按以下方式實作：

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

## 評估我們的應用程式

### 評估指標

- 回應質素：確保回應自然、流暢，並且聽起來像真人所寫

- 資料依據：評估回應是否來自所提供的文件

- 相關性：評估回應是否符合並切合所提出的問題

- 流暢度：評估回應在語法上是否通順

## RAG 的應用案例 (檢索增強生成) 和向量資料庫的用途

RAG 有許多不同的應用場景，可以改善你的應用程式，例如：

- 問答：以公司資料作為聊天內容的依據，讓員工可以透過聊天提問。

- 推薦系統：建立系統，找出相似度最高的項目，例如電影、餐廳等。

- 聊天機械人服務：儲存聊天記錄，並根據使用者資料個人化對話。

- 根據向量嵌入搜尋圖像，適用於圖像識別和異常偵測。

## 總結

本課堂介紹了 RAG 的基本概念，涵蓋如何將資料加入應用程式、處理查詢，以及生成回應。Semantic Kernel 和 LangChain 等框架有助整理擷取流程。如果你的應用程式需要一個代理來決定何時擷取資訊或呼叫其他工具，請繼續學習 [第 17 課：建立 AI 代理](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)，課堂會使用 Microsoft Agent Framework 和 Microsoft Foundry。

## 作業

要繼續學習檢索增強生成 (RAG) ，你可以：

- 使用你選擇的框架為應用程式建立前端

- 使用 LangChain 或 Semantic Kernel 等框架，重新建立你的應用程式。

恭喜你完成本課堂 👏。

## 學習之旅尚未結束，繼續踏上旅程

完成本課堂後，請瀏覽我們的 [生成式 AI 學習專輯](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ，繼續提升你的生成式 AI 知識!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->