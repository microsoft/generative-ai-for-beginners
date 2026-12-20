# 建置文字生成應用程式

[![建置文字生成應用程式](../../../translated_images/zh-TW/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(點擊上方圖片即可觀看本課程影片)_

到目前為止，透過本課程你已經看過提示等核心概念，甚至還有一門名為「提示工程」的完整學科。許多你可以互動的工具，例如 ChatGPT、Office 365、Microsoft Power Platform 等，都支援你使用提示來完成工作。

若要在應用程式中加入這類體驗，你需要了解提示、完成內容等概念，並選擇要使用的程式庫。這正是你將在本章學到的內容。

## 簡介

在本章中，你將會：

- 了解 openai 程式庫及其核心概念。
- 使用 openai 建置文字生成應用程式。
- 了解如何運用提示、溫度和 token 等概念來建置文字生成應用程式。

## 學習目標

完成本課程後，你將能夠：

- 說明什麼是文字生成應用程式。
- 使用 openai 建置文字生成應用程式。
- 設定應用程式使用較多或較少的 token，並變更溫度以產生多樣化的輸出。

## 什麼是文字生成應用程式？

通常，當你建置應用程式時，它會有某種介面，例如以下類型：

- 命令型。主控台應用程式是典型的命令型應用程式，你可以輸入命令，應用程式便會執行工作。例如， `git` 就是命令型應用程式。
- 使用者介面 (UI)。有些應用程式具有圖形化使用者介面 (GUI) ，你可以在其中按一下按鈕、輸入文字、選取選項等。

### 主控台和 UI 應用程式的限制

以命令型應用程式為例，你需要輸入命令：

- <strong>功能有限</strong>. 你不能輸入任意命令，只能輸入應用程式支援的命令。
- <strong>特定語言</strong>. 有些應用程式支援多種語言，但預設情況下，應用程式是以特定語言建置的，即使你可以新增其他語言支援也是如此。

### 文字生成應用程式的優點

那麼文字生成應用程式有什麼不同？

在文字生成應用程式中，你有更大的彈性，不會受限於一組命令或特定輸入語言。你可以改用自然語言與應用程式互動。另一個優點是，你可以直接與已使用大量資訊訓練的資料來源互動；相較之下，傳統應用程式可能會受限於資料庫中的內容。

### 我可以用文字生成應用程式建置什麼？

你可以建置許多不同的項目。例如：

- <strong>聊天機器人</strong>. 能夠回答公司及其產品等主題相關問題的聊天機器人，可能會很適合這類用途。
- <strong>輔助工具</strong>. 大型語言模型擅長摘要文字、從文字中取得深入解析、產生履歷等文字內容。
- <strong>程式碼助理</strong>. 視你使用的語言模型而定，你可以建置協助你撰寫程式碼的程式碼助理。例如，你可以使用 GitHub Copilot 等產品以及 ChatGPT 來協助撰寫程式碼。

## 如何開始？

首先，你需要找到與大型語言模型整合的方法，通常有以下兩種做法：

- 使用 API。在這裡，你會使用提示建構 Web 要求，並取得生成的文字。
- 使用程式庫。程式庫可封裝 API 呼叫，讓 API 更容易使用。

若要使用 Microsoft Foundry，請遵循 [提供者與生命週期設定](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
再進行部署。 [獨立 Python 配方範例](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
支援使用允許的資源金鑰或 [無金鑰的 Microsoft Entra ID 驗證](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
此驗證切換僅適用於這個指令碼；筆記本和
TypeScript 範例仍採用文件中所述的金鑰型設定。

## 程式庫/SDK

有一些常見的程式庫可用來處理大型語言模型，例如：

- **openai**, 這個程式庫可讓你輕鬆連線至模型並傳送提示。

此外還有一些更高階的程式庫，例如：

- **Langchain**. Langchain 相當知名，並支援 Python。
- **Semantic Kernel**. Semantic Kernel 是 Microsoft 提供的程式庫，支援 C#、Python 和 Java。

## 使用 openai 建置第一個應用程式

讓我們看看如何建置第一個應用程式、需要哪些程式庫、需要多少設定等。

### 安裝 openai

市面上有許多可與 OpenAI 或 Azure OpenAI 互動的程式庫。也可以使用多種程式語言，例如 C#、Python、JavaScript、Java 等。我們選擇使用 `openai` Python 程式庫，因此會使用 `pip` 進行安裝。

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
- 已建立 Azure OpenAI Service 資源。請參閱本指南，了解如何 [建立資源](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### 找到 API 金鑰和端點

此時，你需要告訴 `openai` 程式庫要使用哪個 API 金鑰。若要尋找 API 金鑰，請前往 Azure OpenAI 資源的「金鑰和端點」區段，並複製「金鑰 1」的值。

![Azure 入口網站中的金鑰和端點資源頁面](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

複製這項資訊後，接著讓我們指示程式庫使用它。

> [!NOTE]
> 建議將 API 金鑰與程式碼分開。你可以使用環境變數來做到這一點。
>
> - 將環境變數 `OPENAI_API_KEY` 設為你的 API 金鑰。
>   `export OPENAI_API_KEY='sk-...'`

### 設定 Azure 組態

如果你使用的是 Azure OpenAI (現在已納入 Microsoft Foundry)，以下說明如何設定組態。我們使用標準的 `OpenAI` 用戶端，並將其指向 Azure OpenAI `/openai/v1/` 端點。這適用於 Responses API，且不需要 `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

以上設定的內容如下：

- `api_key`，這是你在 Azure 入口網站或 Microsoft Foundry 入口網站中找到的 API 金鑰。
- `base_url`，這是你的 Foundry 資源端點，並在後方附加 `/openai/v1/` 。穩定版 v1 端點可在 OpenAI 和 Azure OpenAI 間通用，不需要 `api_version` 管理。

> [!NOTE] > `os.environ` 會讀取環境變數。你可以使用它來讀取環境變數，例如 `AZURE_OPENAI_API_KEY` 和 `AZURE_OPENAI_ENDPOINT`。請在終端機中設定這些環境變數，或使用類似 `dotenv`.

## 生成文字

生成文字的方法是透過 `responses.create` 方法使用 Responses API。以下是範例：

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

在上述程式碼中，我們建立回應並傳入想要使用的模型和提示。接著，我們透過 `response.output_text`.

### 多輪對話

Responses API 適用於單輪文字生成和多輪聊天機器人——你可以在 `input` 中提供訊息清單來建立對話：

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

我們會在後續章節進一步介紹這項功能。

## 練習 - 建置你的第一個文字生成應用程式

現在我們已了解如何設定及組態 openai，是時候建置你的第一個文字生成應用程式了。請依照以下步驟建置應用程式：

1. 建立虛擬環境並安裝 openai：

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > 如果你使用 Windows，請輸入 `venv\Scripts\activate` 而不是 `source venv/bin/activate`.

   > [!NOTE]
   > 前往以下位置尋找 Azure OpenAI 金鑰： [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) 並搜尋 `Open AI` 然後選取 `Open AI resource` 接著選取 `Keys and Endpoint` 並複製 `Key 1` 值。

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
   > 如果你使用的是一般 OpenAI (而非 Azure)，請使用 `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (不 `base_url`) 並傳入模型名稱，例如 `gpt-6-luna` 而不是部署名稱。請查看 [提供者專屬的生命週期檢查](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)；Azure 和直接使用 OpenAI 的排程不同。

   你應該會看到類似以下的輸出：

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## 不同用途的不同提示類型

現在你已經看過如何使用提示生成文字。你也已經有一個正在執行的程式，可以修改和調整它來生成不同類型的文字。

提示可用於各種任務。例如：

- <strong>生成特定類型的文字</strong>. 例如，你可以生成詩詞、測驗題目等。
- <strong>查詢資訊</strong>. 你可以使用提示查詢資訊，例如以下問題：「CORS 在 Web 開發中代表什麼？」
- <strong>生成程式碼</strong>. 你可以使用提示生成程式碼，例如開發用來驗證電子郵件的正規表示式，或是生成整個程式，例如 Web 應用程式。

## 更實用的案例：食譜產生器

想像一下，你家裡有一些食材，想要做點料理。你需要一份食譜。你可以使用搜尋引擎尋找食譜，也可以使用大型語言模型來完成。

你可以撰寫類似以下的提示：

> 「請提供 5 道使用以下食材的料理食譜：雞肉、馬鈴薯和紅蘿蔔。請列出每道食譜使用的所有食材。」

根據上述提示，你可能會收到類似以下的回覆：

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

這個結果很棒，我知道要煮什麼了。此時，可以進一步改進的地方包括：

- 排除我不喜歡或過敏的食材。
- 如果家裡沒有所有食材，則產生購物清單。

針對上述情況，讓我們再新增一個提示：

> 「請移除含有大蒜的食譜，因為我對大蒜過敏，並以其他食材取代。另外，請根據我家裡已有雞肉、馬鈴薯和紅蘿蔔的情況，為這些食譜產生購物清單。」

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

這就是你的五道食譜，沒有提到大蒜，而且還有根據你家中現有食材整理的購物清單。

## 練習 - 建置食譜產生器

現在我們已經模擬過一個情境，接著來撰寫程式碼，重現示範中的情境。請依照以下步驟進行：

1. 使用現有的 _app.py_ 檔案作為起點
1. 找到 `prompt` 變數，並將其程式碼變更如下：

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

   > 注意：大型語言模型具有非確定性，因此每次執行程式時，可能會得到不同的結果。

   很好，接著看看如何改進。為了改進程式，我們希望確保程式碼具備彈性，讓食材和食譜數量都能調整與變更。

1. 請按照以下方式變更程式碼：

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   執行程式碼進行測試時，可能會看到類似以下的結果：

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### 透過新增篩選條件和購物清單來改進

現在我們有一個可正常運作的應用程式，能夠產生食譜，而且具備彈性，因為它會依據使用者輸入，包括食譜數量和使用的食材。

若要進一步改進，我們希望新增以下功能：

- <strong>篩除食材</strong>. 我們希望能夠篩除不喜歡或會過敏的食材。若要進行這項變更，可以編輯現有提示，並在提示末尾新增篩選條件，如下所示：

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  在上方，我們新增了 `{filter}` 至提示的末尾，並擷取使用者輸入的篩選值。

  現在執行程式時，輸入範例如下：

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

  如你所見，含有牛奶的食譜都已篩除。不過，如果你有乳糖不耐症，可能也會想篩除含起司的食譜，因此需要明確說明。

- <strong>產生購物清單</strong>. 我們希望產生一份購物清單，並考量家中已有的食材。

  對於這項功能，我們可以嘗試在一個提示中解決所有問題，也可以將內容拆分成兩個提示。讓我們嘗試後者。在這裡，我們建議新增一個提示；但若要讓它正常運作，就需要將前一個提示的結果做為後一個提示的內容。

  找到程式碼中輸出第一個提示結果的部分，並在下方加入以下程式碼：

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  請注意以下事項：

  1. 我們會將第一個提示的結果加入新提示，以此建構新的提示：

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. 我們會提出新的要求，同時也會考量第一個提示中要求的 token 數量，因此這次我們會說 `max_output_tokens` 是 1200。

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     試著執行這段程式碼，現在我們會得到以下輸出：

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

目前我們有能正常運作的程式碼，但還有一些地方可以調整，讓效果更好。我們可以：

- <strong>將機密資訊與程式碼分開</strong>, 例如 API 金鑰。機密資訊不應該放在程式碼中，而應儲存在安全的位置。若要將機密資訊與程式碼分開，可以使用環境變數和像 `python-dotenv` 這樣的函式庫，從檔案載入環境變數。程式碼如下：

  1. 建立 `.env` 檔案，內容如下：

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > 請注意，若要在 Microsoft Foundry 中使用 Azure OpenAI，則需要改為設定以下環境變數：

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     在程式碼中，你可以像這樣載入環境變數：

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **關於 token 長度**. 我們應該考量需要產生多少 token，才能得到想要的文字。Token 會產生費用，因此在可行的情況下，應盡量節省使用的 token 數量。例如，我們能否調整提示的措辭，讓它使用較少的 token？

  若要變更使用的 token 數量，可以使用 `max_output_tokens` 參數。例如，若要使用 100 個 token，可以這樣做：

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **試驗 temperature**. 到目前為止，我們還沒提過 temperature，但它是影響程式執行結果的重要因素。temperature 值越高，輸出就越隨機；反之，值越低，輸出就越可預測。請考量你是否希望輸出有所變化。

  若要調整 temperature，可以使用 `temperature` 參數。例如，若要將 temperature 設為 0.5，可以這樣做：

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > 請注意，越接近 1.0，輸出變化越大。

- <strong>取樣設定取決於模型和推理設定</strong>. 這些範例使用 `gpt-6-luna` 並停用推理。temperature 筆記本和 JavaScript 範例使用 Chat Completions，因此它們會設定 `githubmodels-*` 和 `reasoning_effort="none"` 而非 `max_completion_tokens` 。比較 temperature 時，請維持這項設定。較舊的 `gpt-5-mini` 範例不支援這些取樣控制項，而且先前託管的 Llama 選項會在本次審查截止日期前停止服務。若使用啟用推理的模型，請使用：
  - <strong>提示工程</strong> －清楚的指示、範例和結構化輸出 (請參閱課程 [04－提示工程](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) 來完成取樣調節參數過去負責的工作。
  - <strong>推理控制項</strong> －例如推理強度等參數/以及詳細程度，會在推理深度、延遲和成本之間取得平衡。

  請參閱 [GPT-6 參數指南](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) 和 [Azure 推理支援說明](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) 再切換模型。具備推理能力的模型不一定會接受取樣控制項。較小的 token 上限也會包含推理 token，因此這些簡短練習會停用推理，為可見輸出保留空間。

## 作業

這項作業由你自行選擇要製作什麼。

以下是一些建議：

- 調整食譜產生器應用程式，進一步改善它。試試不同的 temperature 值和提示，看看能做出什麼成果。
- 製作一個「讀書夥伴」。這個應用程式應該能回答特定主題的問題，例如 Python。你可以設計「Python 中的某個主題是什麼？」這類提示，或是要求它展示某個主題的程式碼。
- 製作歷史機器人，讓歷史活起來：指示機器人扮演某位歷史人物，並詢問他的人生與所處時代。

## 解答

### 讀書夥伴

以下是一個起始提示，看看你可以如何使用並依照喜好調整。

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### 歷史機器人

以下是一些你可以使用的提示：

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## 知識檢核

temperature 這個概念有什麼作用？

1. 它會控制輸出的隨機程度。
1. 它會控制回應的長度。
1. 它會控制使用的 token 數量。

## 🚀 挑戰

進行作業時，試著改變 temperature，設定為 0、0.5 和 1。請記住，0 的變化最少，1 的變化最多。哪個值最適合你的應用程式？

## 做得好! 繼續學習

完成本課程後，請參閱我們的 [生成式 AI 學習資源集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 繼續提升你的生成式 AI 知識!

前往第 7 課，我們將探討如何 [建置聊天應用程式](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->