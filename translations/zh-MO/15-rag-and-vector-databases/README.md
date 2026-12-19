# 檢索增強生成 (RAG) 及向量資料庫

[![檢索增強生成 (RAG) 及向量資料庫](../../../translated_images/zh-MO/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

在搜尋應用程式一課中，我們簡略學習了如何將自己的資料整合至大型語言模型 (LLM)應用程式。本課將深入探討如何在 LLM 應用程式中以資料作為依據、相關流程的運作原理，以及儲存資料的方法，包括嵌入向量和文字。

> <strong>影片即將推出</strong>

## 簡介

本課將涵蓋以下內容：

- RAG 簡介：它是甚麼，以及為何用於人工智能 (人工智能).

- 了解甚麼是向量資料庫，並為我們的應用程式建立一個向量資料庫。

- 以實例示範如何在應用程式中整合 RAG。

## 學習目標

完成本課後，你將能夠：

- 解釋 RAG 在資料檢索和處理方面的重要性。

- 設定 RAG 應用程式，並以你的資料作為 LLM 的依據

- 在 LLM 應用程式中有效整合 RAG 和向量資料庫。

## 我們的情境：以自有資料增強 LLM

本課中，我們希望將自己的筆記加入教育初創公司的應用程式，讓聊天機械人能獲取更多不同科目的資訊。運用這些筆記，學習者便能更有效地學習和理解不同課題，更輕鬆地備考。為了構建這個情境，我們會使用：

- `Azure OpenAI:` 用來建立聊天機械人的 LLM

- `AI for beginners' lesson on Neural Networks`：這些資料將作為 LLM 的依據

- `Azure AI Search` 以及 `Azure Cosmos DB:` 用來儲存資料並建立搜尋索引的向量資料庫

使用者將能根據筆記建立練習測驗和溫習抽認卡，並將筆記摘要成精簡的概覽。首先，讓我們看看甚麼是 RAG，以及它如何運作：

## 檢索增強生成 (RAG)

由 LLM 驅動的聊天機械人會處理使用者提示並產生回應。它旨在提供互動體驗，並能與使用者討論各種各樣的主題。然而，其回應受限於所提供的上下文和基礎訓練資料。例如，GPT-4 的知識截止日期為 2021 年 9 月，因此它不知道此後發生的事件。此外，用來訓練 LLM 的資料不包括個人筆記或公司產品手冊等機密資訊。

### RAG 如何 (檢索增強生成) 運作

![展示 RAG 運作方式的示意圖](../../../translated_images/zh-MO/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

假設你想部署一個能根據筆記建立測驗的聊天機械人，就需要連接至知識庫。這正是 RAG 發揮作用的地方。RAG 的運作方式如下：

- **知識庫:** 在檢索之前，必須先匯入並預處理這些文件，通常會將大型文件拆分成較小的區塊、轉換成文字嵌入向量，並儲存至資料庫。

- **使用者查詢:** 使用者提出問題

- **檢索:** 使用者提出問題時，嵌入模型會從知識庫檢索相關資訊，提供更多上下文，並將其納入提示中。

- **增強生成:** LLM 會根據檢索到的資料改善回應。這讓生成的回應不但以預訓練資料為依據，也能採用所新增上下文中的相關資訊。檢索到的資料會用來增強 LLM 的回應，接著 LLM 會回答使用者的問題。

![展示 RAG 架構的示意圖](../../../translated_images/zh-MO/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG 結合了檢索器和生成器：查詢會轉換成向量，並與文件索引比對，以找出相關文字區塊；這些區塊會作為上下文提供給 LLM，由 LLM 生成回應。檢索器和生成器可以使用不同模型；RAG 並不要求使用編碼器－解碼器 Transformer。

根據所提論文，實作 RAG 有兩種方法： [用於知識密集型 NLP 的檢索增強生成 (自然語言處理軟件) 任務](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) 包括：

- **_RAG-Sequence_** 使用檢索到的文件，預測對使用者查詢最合適的答案

- **RAG-Token** 使用文件生成下一個 token，然後檢索文件以回答使用者查詢

### 為甚麼要使用 RAG？ 

- **資訊豐富度:** 確保文字回應是最新的。因此，透過存取內部知識庫，提升在特定領域任務上的表現。

- 透過使用知識庫中的 <strong>可驗證資料</strong> 作為使用者查詢的上下文，減少虛構內容。

- 它 <strong>符合成本效益</strong> 因為相比微調 LLM，這種做法更經濟

## 建立知識庫

我們的應用程式以個人資料為基礎，即 AI for Beginners 課程中的神經網絡一課。

### 向量資料庫

向量資料庫有別於傳統資料庫，是一種專門用來儲存、管理和搜尋嵌入向量的資料庫。它會儲存文件的數值表示。將資料轉換成數值嵌入向量，能讓 AI 系統更容易理解和處理資料。

由於 LLM 對輸入 token 數量有限制，我們會先將文件拆分成區塊，再進行嵌入。使用者提出問題時，與查詢最相似的嵌入向量會找出相關文字區塊，並連同提示一併傳回。分塊也能減少傳入 LLM 的 token 數量，從而降低成本。

一些常用的向量資料庫包括 Azure Cosmos DB、Clarifyai、Pinecone、Chromadb、ScaNN、Qdrant 和 DeepLake。你可以使用以下命令透過 Azure CLI 建立 Azure Cosmos DB 模型：

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### 從文字到嵌入向量

儲存資料之前，我們需要先將資料轉換成向量嵌入，然後再存入資料庫。如果你正在處理大型文件或長篇文字，可以根據預期的查詢將其分塊。分塊可以按句子或段落進行。由於分塊會從周邊詞語推導意思，你可以為區塊加入一些其他上下文，例如加入文件標題，或加入區塊前後的文字。你可以按以下方式分塊資料：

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

分塊後，我們便可以使用不同的嵌入模型來嵌入文字。可用的模型包括：word2vec、OpenAI 的 ada-002、Azure Computer Vision 等。選擇模型時，取決於你所使用的語言、編碼內容的類型 (文字/圖像/音訊)、模型可編碼的輸入大小，以及嵌入輸出的長度。

使用 OpenAI 的模型嵌入文字的例子 `text-embedding-ada-002` 如下：
![「cat」一詞的嵌入向量](../../../translated_images/zh-MO/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## 檢索與向量搜尋

使用者提出問題時，檢索器會使用查詢編碼器將問題轉換成向量，然後搜尋文件搜尋索引，找出與輸入相關的文件向量。完成後，它會將輸入向量和文件向量轉換成文字，再傳送給 LLM。

### 檢索

檢索是指系統嘗試快速從索引中找出符合搜尋條件的文件。檢索器的目標是取得可用作上下文、以你的資料作為 LLM 依據的文件。

我們可以透過多種方式在資料庫中進行搜尋，例如：

- <strong>關鍵字搜尋</strong> －用於文字搜尋

- <strong>向量搜尋</strong> －使用嵌入模型將文件從文字轉換成向量表示，從而進行 <strong>語義搜尋</strong> ，根據詞語的含義進行搜尋。檢索時會查詢向量表示最接近使用者問題的文件。

- <strong>混合搜尋</strong> －結合關鍵字搜尋和向量搜尋。

當資料庫中沒有與查詢相似的回應時，檢索便會遇到挑戰；系統會傳回能找到的最佳資訊。不過，你可以採用一些策略，例如設定相關性的最大距離，或使用結合關鍵字和向量搜尋的混合搜尋。本課會使用混合搜尋，即結合向量搜尋和關鍵字搜尋。我們會將資料儲存在資料框中，其中的欄位包含各個區塊及其嵌入向量。

### 向量相似度

檢索器會在知識資料庫中搜尋彼此接近的嵌入向量，也就是最近鄰，因為它們代表相似的文字。在這個情境中，使用者提交查詢時，系統會先將查詢轉換成嵌入向量，再與相似的嵌入向量比對。比較向量相似度最常用的度量方式是餘弦相似度，它根據兩個向量之間的角度計算。

其他可用來度量相似度的方法包括歐幾里得距離，即向量端點之間的直線距離；以及點積，即計算兩個向量中對應元素乘積的總和。

### 搜尋索引

進行檢索之前，我們需要先為知識庫建立搜尋索引。索引會儲存嵌入向量，即使資料庫很大，也能快速檢索出最相似的區塊。我們可以在本機使用以下方法建立索引：

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### 重新排序

查詢資料庫後，你可能需要按相關程度由高至低排列結果。重新排序 LLM 會運用機器學習，按相關程度排序搜尋結果，以提升其相關性。使用 Azure AI Search 時，系統會透過語義重新排序器自動為你重新排序。以下是使用最近鄰進行重新排序的例子：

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

上述索引使用預設的歐幾里得距離： <strong>距離越小越好</strong>. `kneighbors` 即使沒有任何段落能回答問題，系統仍會傳回最近的段落。試試在使用這些段落前設定最大距離：

1. 建立一組已標註的校準資料，其中包含幾個能由課程資料回答的問題，例如「感知器會執行哪種分類？」和「課程討論了哪些神經網絡框架？」，以及幾個刻意選取、課程資料無法支持的問題，例如「日本的首都是哪裏？」和「如何烘焙酸種麵包？」請檢查來源段落，確認標註正確。
2. 使用 `create_embeddings`、query `nbrs.kneighbors([query_vector])`嵌入每個問題，並記錄最近距離 (`distances[0][0]`) 及其標籤。比較各個距離，並根據這些已標註例子選擇最大值；兩類距離可能會重疊，因此也要考慮有支持的問題遭拒，以及沒有支持的問題獲接受的情況。
3. 使用未用於校準的其他有支持及無支持問題，測試所選的最大值。檢查檢索到的段落，並將判斷結果與標籤比較。如果結果不理想，請重新檢視校準資料集，並使用新的保留問題再次評估。
4. 作為下方聊天機械人的延伸功能，將每個傳回的距離與其索引配對，並只納入距離 <strong>小於或等於</strong> 你所設定最大值的區塊。如果沒有區塊符合條件，請在呼叫模型之前傳回類似「所提供的文件沒有足夠證據回答此問題」的訊息。否則，只將符合條件的區塊用作上下文。

距離只是啟發式指標，並不能證明某段文字可以回答問題。如果語料庫或嵌入向量有所變更，請重新校準最大值；不同的距離或相似度度量方式不可共用同一閾值。

## 整合所有部分

最後一步是加入 LLM，讓它能提供以我們資料為依據的回應。我們可以按以下方式實作：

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

- 所提供回應的質素：確保回應自然、流暢，並且像人類撰寫

- 資料依據性：評估回應是否來自所提供的文件

- 相關性：評估回應是否符合並切合所提出的問題

- 流暢度：評估回應在文法上是否通順

## RAG 的應用情境 (檢索增強生成) 及向量資料庫

RAG 可以改善應用程式的情境有很多，例如：

- 問答：將公司資料作為聊天內容的依據，讓員工可以透過聊天提出問題。

- 推薦系統：建立一個配對最相似項目的系統，例如電影、餐廳等。

- 聊天機械人服務：儲存聊天記錄，並根據使用者資料個人化對話。

- 根據向量嵌入進行圖像搜尋，適用於圖像識別和異常偵測。

## 總結

本課涵蓋了 RAG 的基礎知識，從將資料加入應用程式，到處理查詢並生成回應。Semantic Kernel 和 LangChain 等框架有助整理檢索流程。如果你的應用程式需要代理程式自行決定何時檢索資訊或呼叫其他工具，請繼續學習 [第 17 課：建構 AI 代理程式](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)，本課使用 Microsoft Agent Framework 和 Microsoft Foundry。

## 作業

要繼續學習檢索增強生成 (RAG) ，你可以：

- 使用你選擇的框架為應用程式建立前端

- 使用 LangChain 或 Semantic Kernel 等框架，重新建立你的應用程式。

恭喜你完成本課 👏。

## 學習之旅不止於此，繼續探索

完成本課後，請看看我們的 [生成式 AI 學習專題](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ，繼續提升你的生成式 AI 知識！!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->