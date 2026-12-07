# 檢索增強生成 (RAG) 與向量數據庫

[![檢索增強生成 (RAG) 與向量數據庫](../../../translated_images/zh-MO/15-lesson-banner.ac49e59506175d4f.webp)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

在搜尋應用課程中，我們簡要了解了如何將自己的數據整合到大型語言模型（LLMs）中。本課程中，我們將進一步探討在您的 LLM 應用中紮根您的數據的概念、流程機制以及數據存儲的方法，包括嵌入向量和文本。

> <strong>視頻即將推出</strong>

## 簡介

本課程將涵蓋以下內容：

- 介紹 RAG 是什麼以及為何在人工智能 (AI) 中使用它。

- 了解什麼是向量數據庫並為我們的應用創建一個。

- 示範如何實際將 RAG 集成到應用中。

## 學習目標

完成本課程後，您將能夠：

- 說明 RAG 在資料檢索及處理中的重要性。

- 設定 RAG 應用程式，並以你的資料為 LLM 提供依據

- 在 LLM 應用程式中有效整合 RAG 和向量資料庫。

## 我們的情景：用我們的數據增強 LLM

在本課程中，我們想將自己的筆記加入教育新創中，使聊天機器人能夠獲得更多關於不同科目的資訊。利用我們的筆記，學習者將能更好地學習和理解各種主題，令考試複習更輕鬆。為建立本情景，我們將使用：

- `Azure OpenAI:` 我們用來創建聊天機器人的 LLM

- `AI for beginners' lesson on Neural Networks`：將用作紮根我們 LLM 的數據

- `Azure AI Search` 和 `Azure Cosmos DB:` 向量數據庫用來存儲數據及創建搜尋索引

使用者將能夠根據筆記建立練習測驗和複習閃卡，並將筆記整理成精簡的概覽。要開始使用，讓我們先看看甚麼是 RAG，以及它如何運作：

## 檢索增強生成 (RAG)

由 LLM 驅動的聊天機器人處理用戶提示以生成回應。其設計為具有互動性，能夠與用戶就廣泛議題進行交流。然而，其回答限於提供的上下文和其基礎訓練數據。例如，GPT-4 的知識截止日期是 2021 年 9 月，也就是說，它不包含此後發生事件的知識。此外，用於訓練 LLM 的數據不包括保密信息如個人筆記或公司產品手冊。

### RAG（檢索增強生成）如何運作

![展示 RAG 如何運作的圖示](../../../translated_images/zh-MO/how-rag-works.f5d0ff63942bd3a6.webp)

假設您想部署一個能根據筆記創建測驗的聊天機器人，則需連接到知識庫。這就是 RAG 發揮作用的地方。RAG 運作流程如下：

- **知識庫：** 在檢索前，這些文檔需要被導入並預處理，通常是將大型文檔拆分為更小的塊，轉換為文本嵌入後存入數據庫。

- **用戶查詢：** 用戶提出問題。

- **檢索：** 當用戶提問時，嵌入模型從知識庫中檢索相關信息，以提供更多上下文，該上下文將被整合入提示中。

- **增強生成：** LLM 基於檢索到的數據增強回應，讓生成的回答不僅基於預訓練數據，還依據補充的上下文資料。檢索到的資料用於強化 LLM 回應，之後 LLM 回答用戶問題。

![顯示 RAG 架構的示意圖](../../../translated_images/zh-MO/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG 將檢索器與生成器結合：查詢會轉換成向量，並與文件索引進行比對，以找出相關文字區塊；這些區塊會作為上下文提供給 LLM，由 LLM 生成回應。檢索器和生成器可以使用不同的模型；RAG 不要求使用編碼器-解碼器 Transformer。

實施 RAG 有兩種方法，根據論文 [檢索增強生成用於知識密集型自然語言處理任務](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst)：

- **_RAG-Sequence_**：使用檢索到的文件預測用戶查詢的最佳答案。

- **RAG-Token**：使用文件生成下一個標記，然後再檢索回答用戶查詢。

### 為何使用 RAG？

- **資訊豐富度：** 確保文本回答最新且具時效，從而通過訪問內部知識庫提升特定領域任務的表現。

- 透過利用知識庫中的<strong>可驗證數據</strong>提供上下文，減少虛構內容。

- **成本效益：** 相較於微調 LLM，更經濟實惠。

## 創建知識庫

我們的應用程式建基於我們的個人資料，即《AI 初學者》課程中的神經網絡課程。

### 向量數據庫

向量數據庫不同於傳統數據庫，是專門設計用來存儲、管理和搜索嵌入向量的數據庫。它存儲文檔的數值表示。將數據拆分為數字嵌入，方便 AI 系統理解和處理資訊。

由於大型語言模型（LLMs）對輸入詞元數量有限制，因此我們會在嵌入文件前將其分割成多個區塊。當用戶提出問題時，與查詢最相似的嵌入向量會識別出相關文字區塊，並連同提示一併傳回。分塊亦會減少傳送至大型語言模型的詞元數量，從而降低成本。

一些流行的向量數據庫包括 Azure Cosmos DB、Clarifyai、Pinecone、Chromadb、ScaNN、Qdrant 和 DeepLake。您可以使用 Azure CLI 執行以下命令來建立 Azure Cosmos DB 模型：

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### 從文本到嵌入向量

在存儲數據前，我們需要將其轉換為向量嵌入。若處理大型文檔或長文本，您可以根據預期查詢進行分塊。分塊可在句子或段落層面進行。由於分塊基於周圍詞彙推導含義，您還可以給塊添加其他上下文，例如加入文檔標題或在塊前後添加一些文字。分塊方式如下：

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

    # 如果最後一個區塊未達到最小長度，仍然添加它
    if current_chunk:
        chunks.append(' '.join(current_chunk))

    return chunks
```

分塊後，我們可以使用不同的嵌入模型對文本進行嵌入。一些可用的模型包括 word2vec、OpenAI 的 ada-002、Azure Computer Vision 等。模型選擇取決於所用語言、編碼內容類型（文本/圖像/音頻）、可編碼的輸入大小及嵌入輸出的長度。

使用 OpenAI 的 `text-embedding-ada-002` 模型嵌入文本的示例：
![單詞 cat 的嵌入向量](../../../translated_images/zh-MO/cat.74cbd7946bc9ca38.webp)

## 檢索和向量搜索

當用戶提問時，檢索器使用查詢編碼器將問題轉成向量，然後在文檔搜尋索引中搜尋與輸入相關的向量。一旦找到，它會將輸入和文檔向量轉回文本，並傳入 LLM。

### 檢索

檢索過程指系統快速尋找符合搜尋條件的文檔。檢索器的目標是取得用來提供上下文，並將 LLM 紮根於您的數據的文檔。

在我們的數據庫中執行搜尋有多種方式，如：

- <strong>關鍵字搜尋</strong> - 用於文本搜尋

- <strong>向量搜尋</strong> - 將文檔從文本轉為向量表示，利用嵌入模型進行<strong>語意搜尋</strong>，基於詞義進行檢索。檢索會找出向量表示最接近用戶問題的文檔。

- <strong>混合搜尋</strong> - 結合關鍵字搜尋與向量搜尋。

如果數據庫中沒有與查詢相似的回答，系統會返回最相符的信息。您可使用設置最大相關距離或混合搜尋策略來改進結果。本課程將使用混合搜尋，將資料存入包含塊及其嵌入向量的資料框中。

### 向量相似度

檢索器會在知識資料庫中搜尋彼此接近的嵌入向量——最近鄰，因為它們代表相似的文本。在此情境中，當使用者提交查詢時，查詢會先轉換為嵌入向量，然後與相似的嵌入向量匹配。用於比較向量相似度的最常見度量是餘弦相似度，它基於兩個向量之間的夾角。

我們可用來衡量相似度的其他指標包括歐幾里得距離（即向量端點之間的直線距離），以及點積（用來衡量兩個向量中對應元素乘積的總和）。

### 搜索索引

執行檢索前，我們需為知識庫建立搜索索引。索引存儲嵌入向量，能快速檢索出最相似的塊，即使數據庫龐大。我們可以使用以下命令本地創建索引：

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# 建立搜尋索引
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# 如要查詢索引，可以使用 kneighbors 方法
distances, indices = nbrs.kneighbors(embeddings)
```

### 重新排序

查詢數據庫後，您可能需要將結果按相關性排序。重新排序的 LLM 利用機器學習提升搜尋結果相關性，將最相關的排在前面。使用 Azure AI Search，重新排序由語意重新排序器自動完成。以下為基於最近鄰的重新排序示例：

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### 選做練習：拒絕沒有支持段落的問題

上面的索引使用預設的歐幾里得距離：<strong>距離越小越好</strong>。`kneighbors` 即使沒有任何段落能回答問題，仍會傳回最近的段落。在使用這些段落之前，請嘗試設定最大距離：

1. 建立一組附有標籤的校準資料集，其中包含若干可由課程資料回答的問題，例如「感知器執行哪一種分類？」和「討論了哪些神經網絡框架？」，以及若干刻意設計為無法從資料中找到答案的問題，例如「日本的首都是哪裡？」和「如何烤酸種麵包？」。查看來源段落以確認標籤。
2. 使用 `create_embeddings` 將每個問題嵌入向量，查詢 `nbrs.kneighbors([query_vector])`，並記錄最近距離（`distances[0][0]`）及其標籤。比較各個距離，並從這些已標記的例子中選出一個最大值；兩者可能會重疊，因此請同時考慮被拒絕的有根據問題和被接受的無根據問題。
3. 使用未用於校準的其他有根據和無根據問題，測試所選的最大值。檢查檢索到的段落，並比較判斷結果與標籤。如果結果不理想，請重新檢視校準資料集，並使用新的保留問題再次評估。
4. 作為對下方聊天機器人的延伸，將每個傳回的距離與其索引配對，只納入距離<strong>小於或等於</strong>最大值的區塊。如果沒有區塊符合條件，請在呼叫模型前傳回類似「所提供的文件沒有足夠證據來回答這個問題。」的訊息。否則，只使用符合條件的區塊作為上下文。

距離是一種啟發式指標，並非段落能回答問題的證明。若語料庫或嵌入有所變更，請重新校準最大距離；不要重用不同距離或相似度度量的閾值。

## 綜合實踐

最後一步是結合 LLM，以便獲得紮根於我們數據的回應。實現方式如下：

```python
user_input = "what is a perceptron?"

def chatbot(user_input):
    # 將問題轉換為查詢向量
    query_vector = create_embeddings(user_input)

    # 找出最相似的文件
    distances, indices = nbrs.kneighbors([query_vector])

    # 將文件加入查詢以提供上下文
    history = []
    for index in indices[0]:
        history.append(flattened_df['chunks'].iloc[index])

    # 結合歷史記錄和用戶輸入
    history.append(user_input)

    # 建立訊息物件
    messages=[
        {"role": "system", "content": "You are an AI assistant that helps with AI questions."},
        {"role": "user", "content": "\n\n".join(history) }
    ]

    # 使用回應 API 產生回應
    response = client.responses.create(
        model="gpt-5-mini",
        max_output_tokens=800,
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## 評估我們的應用

### 評估指標

- 回應品質：確保聽起來自然、流暢且像人類。

- 紮根度：評估回答是否來自所提供的文檔。

- 相關性：評估回答是否符合並與問題相關。

- 流暢性：評估語法是否通順合理。

## 使用 RAG (檢索增強生成) 和向量數據庫的應用場景

RAG 可改善應用程式的許多不同使用場景，例如：

- 問題與回答：將公司數據紮根於聊天系統，供員工提問。

- 推薦系統：創建匹配最高相似度的系統，例如電影、餐廳等。

- 聊天機器人服務：存儲聊天記錄，基於用戶數據個性化對話。

- 基於向量嵌入的圖像搜尋，用於圖像識別和異常檢測。

## 總結

本課介紹了 RAG 的基礎知識，從將資料新增至應用程式，到處理查詢及產生回應。Semantic Kernel 和 LangChain 等框架可以協助整理檢索管線。如果您的應用程式需要代理程式選擇何時檢索資訊或呼叫其他工具，請繼續閱讀[第 17 課：建構 AI 代理程式](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)，本課會使用 Microsoft Agent Framework 和 Microsoft Foundry。

## 任務

繼續學習檢索增強生成 (RAG)，您可以：

- 使用您選擇的框架構建應用前端

- 利用 LangChain 或 Semantic Kernel 框架重新創建您的應用。

恭喜您完成本課程 👏。

## 學習不止於此，繼續前行

完成本課程後，請查看我們的 [生成式 AI 學習集錦](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，持續提升您的生成式 AI 知識！

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->