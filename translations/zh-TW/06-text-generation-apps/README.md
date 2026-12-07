# 建置文字生成應用程式

[![建置文字生成應用程式](../../../translated_images/zh-TW/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(點擊上方圖片即可觀看本課程的影片)_

在本課程中，你已經看過提示詞等核心概念，甚至也認識了稱為「提示工程」的整個領域。你可以與許多工具互動，例如 ChatGPT、Office 365、Microsoft Power Platform 等，並透過提示詞完成各種任務。

若要在應用程式中加入這類體驗，你需要了解提示詞、完成內容等概念，並選擇要使用的程式庫。這正是你將在本章中學到的內容。

## 簡介

在本章中，你將：

- 認識 openai 程式庫及其核心概念。
- 使用 openai 建置文字生成應用程式。
- 了解如何運用提示詞、temperature 和 tokens 等概念來建置文字生成應用程式。

## 學習目標

完成本課程後，你將能夠：

- 說明什麼是文字生成應用程式。
- 使用 openai 建置文字生成應用程式。
- 設定應用程式使用較多或較少的 tokens，並調整 temperature，以產生多樣化的輸出。

## 什麼是文字生成應用程式？

一般來說，建置應用程式時，會有某種介面，例如：

- 命令式。主控台應用程式是典型的命令式應用程式，你輸入命令後，它就會執行任務。例如，`git` 是命令式應用程式。
- 使用者介面 (UI)。有些應用程式具有圖形化使用者介面 (GUI)，你可以點擊按鈕、輸入文字、選取選項等。

### 主控台和 UI 應用程式的限制

將它與輸入命令的命令式應用程式相比：

- <strong>受到限制</strong>。你無法輸入任意命令，只能輸入應用程式支援的命令。
- <strong>限於特定語言</strong>。有些應用程式支援多種語言，但應用程式預設是為特定語言建置的，即使你可以新增其他語言支援也是如此。

### 文字生成應用程式的優點

那麼，文字生成應用程式有什麼不同？

文字生成應用程式更具彈性，不會受限於一組命令或特定輸入語言。你可以使用自然語言與應用程式互動。另一項優點是，你已經能夠與使用大量資訊語料訓練過的資料來源互動，而傳統應用程式可能會受到資料庫內容的限制。

### 我可以用文字生成應用程式建置什麼？

你可以建置許多東西。例如：

- <strong>聊天機器人</strong>。能夠回答特定主題問題的聊天機器人，例如回答關於你公司及其產品的問題，可能就很適合。
- <strong>助理</strong>。LLM 很擅長摘要文字、從文字中取得深入見解、撰寫履歷等工作。
- <strong>程式碼助理</strong>。根據你使用的語言模型，你可以建置協助你撰寫程式碼的程式碼助理。例如，你可以使用 GitHub Copilot 等產品以及 ChatGPT 來協助你撰寫程式碼。

## 如何開始？

你需要找到整合 LLM 的方法，通常有以下兩種方式：

- 使用 API。在這裡，你會建構包含提示詞的網頁要求，並取得生成的文字。
- 使用程式庫。程式庫有助於封裝 API 呼叫，讓使用更容易。

## 程式庫/SDK

有幾個廣為人知、可用於 LLM 的程式庫，例如：

- **openai**，這個程式庫可讓你輕鬆連線至模型並傳送提示詞。

另外還有一些較高階的程式庫，例如：

- **Langchain**。Langchain 廣為人知，並支援 Python。
- **Semantic Kernel**。Semantic Kernel 是 Microsoft 的程式庫，支援 C#、Python 和 Java。

## 使用 openai 建置第一個應用程式

讓我們看看如何建置第一個應用程式、需要哪些程式庫、需要做多少準備等。

### 安裝 openai

有許多可用來與 OpenAI 或 Azure OpenAI 互動的程式庫。也可以使用多種程式語言，例如 C#、Python、JavaScript、Java 等。我們選擇使用 `openai` Python 程式庫，因此會使用 `pip` 來安裝。

```bash
pip install openai
```

### 建立資源

你需要執行以下步驟：

- 在 Azure 上建立帳戶 [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- 取得 Azure OpenAI 的存取權。前往 [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) 並申請存取權。

  > [!NOTE]
  > 撰寫本文時，你需要申請 Azure OpenAI 的存取權。

- 安裝 Python <https://www.python.org/>
- 建立 Azure OpenAI Service 資源。請參閱本指南，了解如何[建立資源](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst)。

### 找出 API 金鑰和端點

此時，你需要告訴 `openai` 程式庫要使用哪個 API 金鑰。若要找出 API 金鑰，請前往 Azure OpenAI 資源的「Keys and Endpoint」區段，並複製「Key 1」的值。

![Azure 入口網站中的 Keys and Endpoint 資源頁面](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

現在你已複製這些資訊，接著讓我們指示程式庫使用它。

> [!NOTE]
> 建議將 API 金鑰與程式碼分開。你可以使用環境變數來達成此目的。
>
> - 將環境變數 `OPENAI_API_KEY` 設定為你的 API 金鑰。
>   `export OPENAI_API_KEY='sk-...'`

### 設定 Azure 組態

如果你使用 Azure OpenAI（現已成為 Microsoft Foundry 的一部分），以下說明如何設定組態。我們使用標準的 `OpenAI` 用戶端，並將其指向 Azure OpenAI `/openai/v1/` 端點。這可與 Responses API 搭配使用，且不需要 `api_version`：

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

上述程式碼設定了以下項目：

- `api_key`，這是你在 Azure 入口網站或 Microsoft Foundry 入口網站中找到的 API 金鑰。
- `base_url`，這是你的 Foundry 資源端點，後面加上 `/openai/v1/`。穩定的 v1 端點可供 OpenAI 和 Azure OpenAI 使用，無需 `api_version` 管理。

> [!NOTE] > `os.environ` 會讀取環境變數。你可以使用它來讀取 `AZURE_OPENAI_API_KEY` 和 `AZURE_OPENAI_ENDPOINT` 等環境變數。請在終端機中設定這些環境變數，或使用 `dotenv` 等程式庫。

## 生成文字

若要生成文字，請透過 `responses.create` 方法使用 Responses API。以下為範例：

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

在上述程式碼中，我們建立回應，並傳入要使用的模型和提示詞。接著透過 `response.output_text` 印出生成的文字。

### 多輪對話

Responses API 適用於單輪文字生成和多輪聊天機器人——你可以在 `input` 中提供訊息清單，以建立對話：

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

後續章節會更深入介紹此功能。

## 練習 - 建置你的第一個文字生成應用程式

現在我們已經學會如何設定和設定 openai，接著就來建置你的第一個文字生成應用程式。請依照以下步驟建置應用程式：

1. 建立虛擬環境並安裝 openai：

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > 如果你使用 Windows，請輸入 `venv\Scripts\activate` 而非 `source venv/bin/activate`。

   > [!NOTE]
   > 前往 [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) 並搜尋 `Open AI`，選取 `Open AI resource`，然後選取 `Keys and Endpoint`，並複製 `Key 1` 的值，以找出 Azure OpenAI 金鑰。

1. 建立 _app.py_ 檔案，並加入以下程式碼：

   ```python
   import os
   from openai import OpenAI

   client = OpenAI(
       api_key="<replace this value with your Azure OpenAI key>",
       base_url="<endpoint found in Azure Portal>/openai/v1/",
   )
   deployment_name = "<deployment name>"

   # add your completion code
   prompt = "Complete the following: Once upon a time there was a"

   # make a request using the Responses API
   response = client.responses.create(model=deployment_name, input=prompt, store=False)

   # print response
   print(response.output_text)
   ```

   > [!NOTE]
   > 如果你使用一般的 OpenAI（不是 Azure），請使用 `client = OpenAI(api_key="<replace this value with your OpenAI key>")`（不含 `base_url`），並傳入 `gpt-5-mini` 這類模型名稱，而非部署名稱。

   你應該會看到類似以下的輸出：

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## 不同用途的不同提示詞類型

現在你已經了解如何使用提示詞生成文字。你甚至已經有一個正在執行的程式，可以修改和調整它來生成不同類型的文字。

提示詞可用於各種任務。例如：

- <strong>生成特定類型的文字</strong>。例如，你可以生成詩作、測驗題目等。
- <strong>查詢資訊</strong>。你可以使用提示詞查找資訊，例如以下問題：「在網頁開發中，CORS 是什麼意思？」
- <strong>生成程式碼</strong>。你可以使用提示詞生成程式碼，例如開發用來驗證電子郵件的正規表示式，或是直接生成整個程式，例如網頁應用程式。

## 更實用的案例：食譜產生器

想像一下，你家裡有一些食材，想用它們煮點東西。這時你需要一份食譜。你可以使用搜尋引擎尋找食譜，也可以使用 LLM。

你可以撰寫如下提示詞：

> 「請提供 5 道使用以下食材製作的料理食譜：雞肉、馬鈴薯和紅蘿蔔。請列出每道食譜使用的所有食材」

根據上述提示詞，你可能會收到類似以下的回應：

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 2 cloves garlic, minced
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 cloves garlic, minced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 2 cloves garlic, minced
- 1 teaspoon dried oregano
```

這個結果很棒，我知道要煮什麼了。此時，可以進一步改善的地方包括：

- 篩除我不喜歡或過敏的食材。
- 列出購物清單，以便我知道家裡缺少哪些食材。

對於上述情況，讓我們再加入一個提示詞：

> 「請移除含有大蒜的食譜，因為我對大蒜過敏，並用其他食材替代。另外，請根據我家裡已有雞肉、馬鈴薯和紅蘿蔔，列出這些食譜的購物清單。」

現在你會得到新的結果，也就是：

```output
1. Roasted Chicken and Vegetables:
Ingredients:
- 4 chicken thighs
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 2 tablespoons olive oil
- 1 teaspoon dried thyme
- 1 teaspoon dried oregano
- Salt and pepper, to taste

2. Chicken and Potato Stew:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

3. Chicken and Potato Bake:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 1 cup chicken broth
- Salt and pepper, to taste

4. Chicken and Potato Soup:
Ingredients:
- 2 tablespoons olive oil
- 1 onion, diced
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 teaspoon dried oregano
- 1 teaspoon dried thyme
- 4 cups chicken broth
- Salt and pepper, to taste

5. Chicken and Potato Hash:
Ingredients:
- 2 tablespoons olive oil
- 2 chicken breasts, cut into cubes
- 2 potatoes, cut into cubes
- 2 carrots, cut into cubes
- 1 onion, diced
- 1 teaspoon dried oregano

Shopping List:
- Olive oil
- Onion
- Thyme
- Oregano
- Salt
- Pepper
```

這就是你的五道食譜，沒有提到大蒜，而且也根據你家裡已有的食材列出了購物清單。

## 練習 - 建置食譜產生器

現在我們已經演練了這個情境，接著來撰寫程式碼，實現示範的情境。請依照以下步驟操作：

1. 使用現有的 _app.py_ 檔案作為起點
1. 找出 `prompt` 變數，並將其程式碼修改如下：

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   現在執行程式碼，你應該會看到類似以下的輸出：

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > 注意：你的 LLM 具有非決定性，因此每次執行程式時，結果可能都不相同。

   很好，接著看看如何改善。我們希望程式碼具有彈性，讓食材和食譜數量都能調整和變更。

1. 讓我們以下列方式修改程式碼：

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   執行這段程式碼進行測試，結果可能會像這樣：

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### 新增篩選條件和購物清單來改善

現在我們有一個可產生食譜的應用程式，而且很有彈性，因為它會使用使用者輸入的食譜數量和食材。

若要進一步改善，我們想加入以下功能：

- <strong>篩除食材</strong>。我們希望能篩除不喜歡或過敏的食材。若要進行這項變更，可以編輯現有的提示詞，並在結尾加入篩選條件，如下所示：

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  上述程式碼會在提示詞結尾加入 `{filter}`，並從使用者取得篩選值。

  現在執行程式時，輸入範例可能如下：

  ```output
  No of recipes (for example, 5): 3
  List of ingredients (for example, chicken, potatoes, and carrots): onion,milk
  Filter (for example, vegetarian, vegan, or gluten-free): no milk

  1. French Onion Soup

  Ingredients:

  -1 large onion, sliced
  -3 cups beef broth
  -1 cup milk
  -6 slices french bread
  -1/4 cup shredded Parmesan cheese
  -1 tablespoon butter
  -1 teaspoon dried thyme
  -1/4 teaspoon salt
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add beef broth, milk, thyme, salt, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Place french bread slices on soup bowls.
  5. Ladle soup over bread.
  6. Sprinkle with Parmesan cheese.

  2. Onion and Potato Soup

  Ingredients:

  -1 large onion, chopped
  -2 cups potatoes, diced
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add potatoes, vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. Serve hot.

  3. Creamy Onion Soup

  Ingredients:

  -1 large onion, chopped
  -3 cups vegetable broth
  -1 cup milk
  -1/4 teaspoon black pepper
  -1/4 cup all-purpose flour
  -1/2 cup shredded Parmesan cheese

  Instructions:

  1. In a large pot, sauté onions in butter until golden brown.
  2. Add vegetable broth, milk, and pepper. Bring to a boil.
  3. Reduce heat and simmer for 10 minutes.
  4. In a small bowl, whisk together flour and Parmesan cheese until smooth.
  5. Add to soup and simmer for an additional 5 minutes, or until soup has thickened.
  ```

  如你所見，含有牛奶的食譜都已經篩除。不過，如果你有乳糖不耐症，可能也會想篩除含有起司的食譜，因此需要明確說明。

- <strong>產生購物清單</strong>。我們希望根據家裡已有的食材產生購物清單。

  若要實作此功能，我們可以嘗試用一個提示詞解決所有問題，也可以拆分成兩個提示詞。讓我們試試後者。這裡建議加入另一個提示詞，但要讓它運作，我們需要將前一個提示詞的結果加到後一個提示詞的內容中。

  找出程式碼中列印第一個提示詞結果的部分，並在下方加入以下程式碼：

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  請注意以下事項：

  1. 我們將第一個提示詞的結果加入新的提示詞，以建構新的提示詞：

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. 我們會發出新的要求，同時考量第一個提示詞要求的 tokens 數量，因此這次將 `max_output_tokens` 設為 1200。

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     執行這段程式碼後，我們會得到以下輸出：

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## 改善你的設定

目前為止，我們的程式碼雖然能運作，但仍有一些調整可以進一步改善。以下是一些建議：

- <strong>將機密資訊與程式碼分開</strong>, 例如 API 金鑰。機密資訊不應放在程式碼中，應儲存在安全的位置。若要將機密資訊與程式碼分開，可以使用環境變數和 `python-dotenv` 等程式庫，從檔案載入這些資訊。程式碼範例如下：

  1. 建立一個 `.env` 檔案，內容如下：

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > 請注意，若在 Microsoft Foundry 中使用 Azure OpenAI，則需要改為設定下列環境變數：

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     在程式碼中，可以如下載入環境變數：

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **關於 token 長度**. 我們應該考量產生所需文字需要多少 token。Token 需要付費，因此應盡可能節省使用量。例如，我們能否調整提示的措辭，以減少使用的 token 數量？

  若要變更使用的 token 數量，可以使用 `max_output_tokens` 參數。例如，如果想使用 100 個 token，可以這樣做：

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **試驗 temperature**. Temperature 是目前尚未提及，但對程式表現有重要影響的設定。Temperature 值越高，輸出就越隨機；反之，值越低，輸出就越可預測。請考慮是否需要輸出有所變化。

  若要調整 temperature，可以使用 `temperature` 參數。例如，如果想將 temperature 設為 0.5，可以這樣做：

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > 請注意，數值越接近 1.0，輸出的變化越大。

- **推理模型不使用 `temperature`**. 這是 2026 年的一項重要變化。目前 Microsoft Foundry 上未遭淘汰的模型是 <strong>推理模型</strong> (GPT-5 系列、o 系列) ，而且它們 **不支援 `temperature` 或 `top_p`** (也不支援 `max_tokens`；請使用 `max_output_tokens`)。如果將 `temperature` 傳送給 `gpt-5-mini` ，就會收到「不支援的參數」錯誤。因此，若要試驗上面的 temperature 範例，請使用仍支援取樣控制的模型，例如 **Llama** 開放模型，如 `Llama-3.3-70B-Instruct` ，可從 [Microsoft Foundry 模型目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)取得，並透過 Foundry Models / Azure AI Inference 端點呼叫 (方式與 `githubmodels-*` 範例相同)。對於 GPT-5 等推理模型，則需要以不同方式引導輸出：
  - <strong>提示工程</strong> －清楚的指示、範例和結構化輸出 (請參閱課程 [04 - 提示工程](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) 可發揮過去取樣參數的作用。
  - <strong>推理控制</strong> －推理工作量/詳細程度等參數可用來在推理深度、延遲和成本之間取得平衡。

  簡言之： `temperature`/`top_p` 在許多模型上仍然有效 (Llama、Mistral、Phi 和 GPT-4.x 系列，但 GPT-4.x 正逐步淘汰)，不過未來的方向是在 GPT-5 等推理模型上使用提示工程與推理控制。

## 作業

這次作業可以自行選擇要建置的內容。

以下是一些建議：

- 調整食譜產生器應用程式，進一步改善它。試試不同的 temperature 值和提示，看看能產生什麼結果。
- 建置一個「學習夥伴」。這個應用程式應能回答特定主題的問題，例如 Python。你可以使用「Python 中的某個主題是什麼？」之類的提示，也可以要求它顯示某個主題的程式碼等。
- 歷史機器人：讓歷史活起來，指示機器人扮演某位歷史人物，並詢問它的生平和所處的時代。

## 解答

### 學習夥伴

以下是一個入門提示，試著使用它並依照自己的喜好調整。

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### 歷史機器人

以下是一些可以使用的提示：

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## 知識檢核

Temperature 的作用是什麼？

1. 控制輸出的隨機程度。
1. 控制回應的大小。
1. 控制使用的 token 數量。

## 🚀 挑戰

完成作業時，試著變更 temperature，分別設為 0、0.5 和 1。請記住，0 的變化最小，1 的變化最大。哪個值最適合你的應用程式？

## 做得好! 繼續學習

完成本課程後，請參閱我們的 [生成式 AI 學習資源集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ，繼續提升你的生成式 AI 知識!

前往第 7 課，了解如何 [建置聊天應用程式](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->