# 檢索增強生成 (RAG) 與向量資料庫

[![檢索增強生成 (RAG) 與向量資料庫](../../../translated_images/zh-TW/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

在搜尋應用程式課程中，我們簡單介紹了如何將自己的資料整合至大型語言模型 (LLM)應用程式。本課程將深入探討如何在 LLM 應用程式中以資料為基礎、這個流程的運作方式，以及資料的儲存方法，包括嵌入向量和文字。

> <strong>影片即將推出</strong>

## 簡介

本課程將涵蓋以下內容：

- RAG 簡介：RAG 是什麼，以及它在人工智慧中的用途 (人工智慧).

- 了解什麼是向量資料庫，並為我們的應用程式建立一個向量資料庫。

- 如何將 RAG 整合至應用程式的實作範例。

## 學習目標

完成本課程後，您將能夠：

- 說明 RAG 在資料擷取與處理中的重要性。

- 設定 RAG 應用程式，並以您的資料為 LLM 奠定基礎

- 在 LLM 應用程式中有效整合 RAG 和向量資料庫。

## 我們的情境：以自有資料強化 LLM

在本課程中，我們想將自己的筆記加入教育新創公司的應用程式，讓聊天機器人能取得各個科目的更多資訊。學習者可以利用這些筆記，更有效地學習並了解不同主題，讓考前複習更加容易。為了建構此情境，我們將使用：

- `Azure OpenAI:` 用來建立聊天機器人的 LLM

- `AI for beginners' lesson on Neural Networks`：這將是我們用來為 LLM 奠定基礎的資料

- `Azure AI Search` 以及 `Azure Cosmos DB:` 用來儲存資料並建立搜尋索引的向量資料庫

使用者可以根據筆記建立練習測驗和複習抽認卡，並將筆記摘要為精簡的概述。首先，讓我們了解 RAG 是什麼，以及它如何運作：

## 檢索增強生成 (RAG)

由 LLM 驅動的聊天機器人會處理使用者提示並產生回應。它的設計旨在與使用者互動，並能討論各式各樣的主題。然而，它的回應受限於提供的上下文和基礎訓練資料。例如，GPT-4 的知識截止日期是 2021 年 9 月，因此它不了解此日期之後發生的事件。此外，用來訓練 LLM 的資料不包含個人筆記或公司產品手冊等機密資訊。

### RAG 的 (檢索增強生成) 運作方式

![展示 RAG 運作方式的示意圖](../../../translated_images/zh-TW/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

假設您想部署一個能根據筆記建立測驗的聊天機器人，就需要連接知識庫。這時 RAG 就能派上用場。RAG 的運作方式如下：

- **知識庫:** 在擷取之前，必須先匯入並預先處理這些文件，通常會將大型文件拆分成較小的區塊、將其轉換為文字嵌入向量，並儲存在資料庫中。

- **使用者查詢:** 使用者提出問題

- **擷取:** 使用者提出問題時，嵌入模型會從我們的知識庫中擷取相關資訊，提供更多上下文並納入提示中。

- **增強生成:** LLM 會根據擷取的資料強化回應。如此一來，產生的回應不只根據預先訓練的資料，也會納入新增上下文中的相關資訊。擷取到的資料會用來增強 LLM 的回應。接著，LLM 會回答使用者的問題。

![展示 RAG 架構的示意圖](../../../translated_images/zh-TW/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG 結合了檢索器和生成器：查詢會轉換為向量，並與文件索引進行比對，以找出相關文字區塊；這些區塊會作為上下文提供給 LLM，由 LLM 產生回應。檢索器和生成器可以使用不同的模型；RAG 不要求使用編碼器－解碼器 Transformer。

根據提出此方法的論文，實作 RAG 有兩種方式： [用於知識密集型 NLP 的檢索增強生成 (自然語言處理軟體) 任務](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) 分別是：

- **_RAG-Sequence_** 使用擷取的文件，為使用者查詢預測最佳答案

- **RAG-Token** 使用文件產生下一個詞元，接著再擷取文件來回答使用者的查詢

### 為什麼要使用 RAG？ 

- **資訊豐富度:** 確保文字回應是最新的。因此，透過存取內部知識庫，提升在特定領域任務上的表現。

- 透過使用知識庫中的 <strong>可驗證資料</strong> 為使用者查詢提供上下文，減少捏造資訊的情況。

- 它也 <strong>符合成本效益</strong> 因為相較於微調 LLM，這種方式更經濟實惠

## 建立知識庫

我們的應用程式以個人資料為基礎，也就是 AI for Beginners 課程中的神經網路課程。

### 向量資料庫

不同於傳統資料庫，向量資料庫是一種專門用來儲存、管理及搜尋嵌入向量的資料庫。它會儲存文件的數值表示。將資料轉換為數值嵌入向量，能讓 AI 系統更容易理解和處理資料。

由於 LLM 能處理的輸入詞元數量有限，因此我們會在嵌入文件之前，先將文件拆分成區塊。使用者提出問題時，與查詢最相似的嵌入向量會找出相關文字區塊，並連同提示一起傳回。分塊也能減少傳給 LLM 的詞元數量，因此可能降低成本。

常見的向量資料庫包括 Azure Cosmos DB、Clarifyai、Pinecone、Chromadb、ScaNN、Qdrant 和 DeepLake。您可以使用以下命令透過 Azure CLI 建立 Azure Cosmos DB 模型：

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### 從文字到嵌入向量

儲存資料之前，我們需要先將資料轉換成向量嵌入，再存入資料庫。如果您處理的是大型文件或長篇文字，可以根據預期的查詢將其分塊。分塊可以依句子或段落進行。由於分塊會根據周圍的文字推導意義，因此可以在區塊中加入其他上下文，例如加上文件標題，或納入區塊前後的文字。您可以依照以下方式將資料分塊：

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

完成分塊後，我們可以使用不同的嵌入模型來嵌入文字。可用的模型包括 word2vec、OpenAI 的 ada-002、Azure Computer Vision 等。選擇模型時，須考量您使用的語言、編碼內容的類型 (文字/圖片/音訊)、模型可編碼的輸入大小，以及嵌入輸出的長度。

使用 OpenAI 的模型進行文字嵌入的範例 `text-embedding-ada-002` 如下：
![「cat」這個字的嵌入向量](../../../translated_images/zh-TW/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## 擷取與向量搜尋

使用者提出問題時，檢索器會使用查詢編碼器將問題轉換成向量，接著在文件搜尋索引中搜尋與輸入相關的文件向量。完成後，它會將輸入向量和文件向量轉換成文字，並傳送給 LLM。

### 擷取

擷取是指系統嘗試從索引中快速找出符合搜尋條件的文件。檢索器的目標是取得可用來提供上下文，並以您的資料為 LLM 奠定基礎的文件。

在資料庫中執行搜尋有幾種方式，例如：

- <strong>關鍵字搜尋</strong> －用於文字搜尋

- <strong>向量搜尋</strong> －使用嵌入模型將文件從文字轉換為向量表示，藉此進行 <strong>語意搜尋</strong> ，也就是依據詞語的意思搜尋。擷取時會查詢向量表示與使用者問題最接近的文件。

- <strong>混合式搜尋</strong> －結合關鍵字搜尋與向量搜尋。

如果資料庫中沒有與查詢相似的回應，擷取就會面臨挑戰；系統只能傳回所能找到的最佳資訊。不過，您可以採取一些策略，例如設定相關性的最大距離，或使用結合關鍵字與向量搜尋的混合式搜尋。本課程將使用混合式搜尋，也就是結合向量搜尋與關鍵字搜尋。我們會將資料存入資料框，其中的欄位包含分塊內容和嵌入向量。

### 向量相似度

檢索器會在知識資料庫中搜尋彼此接近的嵌入向量，也就是最近鄰，因為它們代表相似的文字。在此情境中，使用者送出查詢時，系統會先將查詢轉換為嵌入向量，再與相似的嵌入向量比對。比較向量相似度最常用的指標是餘弦相似度，其計算依據是兩個向量之間的夾角。

其他可用來衡量相似度的指標包括歐幾里得距離，也就是向量端點之間的直線距離；以及內積，用來衡量兩個向量中對應元素乘積的總和。

### 搜尋索引

進行擷取時，我們需要先為知識庫建立搜尋索引。索引會儲存嵌入向量，即使資料庫很大，也能快速擷取最相似的區塊。我們可以使用以下方式在本機建立索引：

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### 重新排序

查詢資料庫後，您可能需要依相關性排序結果。重新排序 LLM 會運用機器學習，將搜尋結果依相關性排序，以提升結果的相關性。使用 Azure AI Search 時，系統會透過語意重新排序器自動為您重新排序。以下是使用最近鄰進行重新排序的範例：

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### 選用練習：拒絕沒有佐證段落的問題

上述索引使用預設的歐幾里得距離： <strong>距離越小越好</strong>. `kneighbors` 即使沒有任何段落能回答問題，系統仍會傳回最近的段落。請嘗試先設定最大距離，再使用這些段落：

1. 建立一組已標註的校準資料，其中包含幾個可由課程資料回答的問題，例如「感知器執行哪一種分類？」和「課程中介紹了哪些神經網路架構？」；也包含幾個刻意設計為無法回答的問題，例如「日本的首都是哪裡？」和「如何烤酸種麵包？」請檢查來源段落，確認標註是否正確。
2. 使用 `create_embeddings`嵌入每個問題，並進行查詢 `nbrs.kneighbors([query_vector])`，記錄最近距離 (`distances[0][0]`) 及其標籤。比較這些距離，並根據已標註的範例選擇最大值；兩者可能有所重疊，因此請同時考量被拒絕的可回答問題，以及被接受的不可回答問題。
3. 使用未參與校準的其他可回答及不可回答問題，測試選定的最大值。檢查擷取的段落，並將判定結果與標籤進行比較。如果結果不佳，請重新檢視校準資料集，並使用新的保留問題再次評估。
4. 您可以擴充下方的聊天機器人，將每個傳回的距離與其索引配對，並只納入距離 <strong>小於或等於</strong> 您設定的最大值的區塊。如果沒有符合條件的區塊，請在呼叫模型之前傳回類似「提供的文件中沒有足夠的證據可以回答此問題。」的訊息。否則，請只使用符合條件的區塊作為上下文。

距離只是啟發式指標，無法證明某個段落能回答問題。如果語料庫或嵌入向量有所變更，請重新校準最大值；不要沿用不同距離或相似度指標的閾值。

## 整合所有內容

最後一步是加入 LLM，讓它能根據我們的資料產生回應。我們可以按照以下方式實作：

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

- 提供的回應品質：確認回應聽起來自然、流暢且像真人撰寫

- 資料根據性：評估回應是否以所提供的文件為依據

- 相關性：評估回應是否符合並切合所提問題

- 流暢度：回應在文法上是否通順

## RAG 的使用案例 (檢索增強生成) 與向量資料庫

RAG 能改善應用程式的使用案例有很多，例如：

- 問答：以公司資料為基礎建立聊天功能，讓員工可以提問。

- 推薦系統：建立一個能比對最相似項目的系統，例如電影、餐廳等。

- 聊天機器人服務：儲存聊天記錄，並根據使用者資料提供個人化對話。

- 以向量嵌入進行影像搜尋，適用於影像辨識和異常偵測。

## 摘要

本課程介紹了 RAG 的基礎知識，從將資料加入應用程式，到處理查詢並產生回應。Semantic Kernel 和 LangChain 等架構有助於整理檢索管線。如果您的應用程式需要代理程式自行決定何時擷取資訊或呼叫其他工具，請接著學習 [第 17 課：建置 AI 代理程式](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)，課程將使用 Microsoft Agent Framework 和 Microsoft Foundry。

## 作業

若要繼續學習檢索增強生成 (RAG) ，您可以：

- 使用您選擇的架構，為應用程式建置前端

- 使用 LangChain 或 Semantic Kernel 等架構，重新建立您的應用程式。

恭喜您完成本課程 👏。

## 學習之旅尚未結束，請繼續探索

完成本課程後，請參閱我們的 [生成式 AI 學習系列](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ，繼續提升您的生成式 AI 知識！!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->