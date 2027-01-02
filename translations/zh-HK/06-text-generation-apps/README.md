# 建構文字生成應用程式

[![建構文字生成應用程式](../../../translated_images/zh-HK/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(按一下上方圖片以觀看本課影片)_

到目前為止，透過本課程，你已了解提示詞等核心概念，甚至認識了一門稱為「提示工程」的完整學科。許多你可以使用的工具，例如 ChatGPT、Office 365、Microsoft Power Platform 等，都支援你透過提示詞完成各種工作。

若要在應用程式中加入這類體驗，你需要了解提示詞、完成內容等概念，並選擇一個程式庫來使用。這正是你將在本章學到的內容。

## 簡介

在本章中，你將：

- 了解 openai 程式庫及其核心概念。
- 使用 openai 建構文字生成應用程式。
- 了解如何運用提示詞、temperature 和 tokens 等概念來建構文字生成應用程式。

## 學習目標

完成本課後，你將能夠：

- 解釋甚麼是文字生成應用程式。
- 使用 openai 建構文字生成應用程式。
- 設定應用程式使用較多或較少的 tokens，並調整 temperature，以產生不同的輸出。

## 甚麼是文字生成應用程式？

一般而言，當你建構應用程式時，它會有某種介面，例如以下所示：

- 命令式。主控台應用程式是典型的應用程式，你輸入命令後，它便會執行工作。例如， `git` 就是一個命令式應用程式。
- 使用者介面 (UI)。部分應用程式具有圖形使用者介面 (GUI) ，你可以在其中按一下按鈕、輸入文字、選取選項等。

### 主控台和 UI 應用程式的限制

將它與你輸入命令的命令式應用程式比較：

- <strong>功能有限</strong>. 你不能隨意輸入任何命令，只能輸入應用程式支援的命令。
- <strong>特定語言</strong>. 部分應用程式支援多種語言，但預設情況下，應用程式是以特定語言建構，即使你可以加入更多語言支援。

### 文字生成應用程式的優點

那麼文字生成應用程式有甚麼不同？

文字生成應用程式的彈性更大，不會受限於一組命令或特定的輸入語言。你可以改用自然語言與應用程式互動。另一個優點是，你已經可以與一個以大量資訊訓練而成的資料來源互動；傳統應用程式則可能只限於資料庫中的內容。

### 我可以用文字生成應用程式建構甚麼？

你可以建構很多不同的應用程式，例如：

- <strong>聊天機械人</strong>. 聊天機械人可以回答有關特定主題的問題，例如你的公司及其產品，這可能很適合這類用途。
- <strong>輔助工具</strong>. 大型語言模型擅長執行各種工作，例如摘要文字、從文字中取得見解、撰寫履歷等。
- <strong>程式碼助理</strong>. 視乎你使用的語言模型而定，你可以建構協助你編寫程式碼的程式碼助理。例如，你可以使用 GitHub Copilot 等產品，以及 ChatGPT 來協助編寫程式碼。

## 如何開始？

你需要找到與大型語言模型整合的方法，通常有以下兩種方式：

- 使用 API。在這種方式中，你會將提示詞放入網絡請求，並取得生成的文字。
- 使用程式庫。程式庫有助封裝 API 呼叫，讓使用方式更簡單。

如要使用 Microsoft Foundry，請先按照 [提供者和生命週期設定](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
再部署。 [獨立的 Python 配方範例](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
支援使用獲准的資源金鑰，或 [無金鑰 Microsoft Entra ID 驗證](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
此驗證切換只適用於此指令碼；筆記本和
TypeScript 範例仍採用其文件所述的金鑰驗證設定。

## 程式庫/SDK

有幾個知名程式庫可用於處理大型語言模型，例如：

- **openai**, 此程式庫讓你輕鬆連接模型並傳送提示詞。

此外，還有一些更高階的程式庫，例如：

- **Langchain**. Langchain 相當知名，並支援 Python。
- **Semantic Kernel**. Semantic Kernel 是 Microsoft 的程式庫，支援 C#、Python 和 Java。

## 使用 openai 建構第一個應用程式

讓我們看看如何建構第一個應用程式、需要哪些程式庫、需要多少資源等。

### 安裝 openai

市面上有很多可用於與 OpenAI 或 Azure OpenAI 互動的程式庫。也可以使用多種程式語言，例如 C#、Python、JavaScript、Java 等。我們選擇使用 `openai` Python 程式庫，因此會使用 `pip` 來安裝它。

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
- 建立 Azure OpenAI Service 資源。請參閱本指南，了解如何 [建立資源](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### 尋找 API 金鑰和端點

此時，你需要告訴 `openai` 程式庫要使用哪個 API 金鑰。如要尋找 API 金鑰，請前往 Azure OpenAI 資源的「Keys and Endpoint」部分，並複製「Key 1」的值。

![Azure 入口網站中的 Keys and Endpoint 資源頁面](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

複製好這些資料後，接下來我們會指示程式庫使用這些資料。

> [!NOTE]
> 建議將 API 金鑰與程式碼分開。你可以使用環境變數來做到這點。
>
> - 將環境變數 `OPENAI_API_KEY` 設定為你的 API 金鑰。
>   `export OPENAI_API_KEY='sk-...'`

### 設定 Azure 設定

如果你使用 Azure OpenAI (現已納入 Microsoft Foundry)，以下說明如何設定。我們會使用標準的 `OpenAI` 用戶端，並將其指向 Azure OpenAI `/openai/v1/` 端點；它適用於 Responses API，且不需要 `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

以上設定了以下項目：

- `api_key`，這是你在 Azure 入口網站或 Microsoft Foundry 入口網站中找到的 API 金鑰。
- `base_url`，這是你的 Foundry 資源端點，並已附加 `/openai/v1/` 。穩定版 v1 端點適用於 OpenAI 和 Azure OpenAI，且不需要 `api_version` 管理。

> [!NOTE] > `os.environ` 讀取環境變數。你可以用它讀取環境變數，例如 `AZURE_OPENAI_API_KEY` 和 `AZURE_OPENAI_ENDPOINT`。請在終端機設定這些環境變數，或使用例如 `dotenv`.

## 產生文字

產生文字的方法是透過 Responses API 的 `responses.create` 方法。以下是一個例子：

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

在上述程式碼中，我們建立一個回應，並傳入想使用的模型和提示。然後透過 `response.output_text`.

### 多輪對話

Responses API 適用於單輪文字生成和多輪聊天機械人；你可以在 `input` 中提供一系列訊息，逐步建立對話：

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

我們會在即將推出的章節進一步介紹這項功能。

## 練習：你的第一個文字生成應用程式

現在我們已學會如何設定和配置 openai，是時候建立你的第一個文字生成應用程式了。請按照以下步驟建立應用程式：

1. 建立虛擬環境並安裝 openai：

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > 如果你使用 Windows，請輸入 `venv\Scripts\activate` 而不是 `source venv/bin/activate`.

   > [!NOTE]
   > 前往以下位置尋找你的 Azure OpenAI 金鑰： [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) 並搜尋 `Open AI` 然後選取 `Open AI resource` 接着選取 `Keys and Endpoint` 並複製 `Key 1` 值。

1. 建立一個 _app.py_ 檔案，並加入以下程式碼：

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
   > 如果你使用的是一般 OpenAI， (而不是 Azure，)請使用 `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (no `base_url`) ，並傳入類似以下的模型名稱： `gpt-6-luna` 請查看 [供應商專屬的生命週期檢視](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)；Azure 和直接使用 OpenAI 的時間表各有不同。

   你應該會看到類似以下的輸出：

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## 針對不同用途使用不同類型的提示

現在你已看過如何使用提示生成文字。你甚至已經有一個正在運行的程式，可以修改和調整它來生成不同類型的文字。

提示可用於各種任務。例如：

- <strong>生成某種類型的文字</strong>. 例如，你可以生成一首詩、測驗題目等。
- <strong>查找資訊</strong>. 你可以使用提示查找資訊，例如以下例子：「在網頁開發中，CORS 是甚麼意思？」
- <strong>生成程式碼</strong>. 你可以使用提示生成程式碼，例如編寫用來驗證電郵地址的正規表示式；又或者生成整個程式，例如網頁應用程式。

## 更實用的用途：食譜生成器

假設你家中有一些食材，並想煮點東西。這時你需要一份食譜。你可以使用搜尋引擎尋找食譜，也可以使用 LLM。

你可以這樣寫提示：

> 「請提供 5 款使用以下食材的菜式食譜：雞肉、薯仔和紅蘿蔔。請列出每款食譜所用的所有食材。」

根據上述提示，你可能會得到類似以下的回應：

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

這個結果很不錯，我知道要煮甚麼了。此時可以考慮作出以下改進：

- 篩走我不喜歡或對我造成過敏的食材。
- 製作購物清單，以便確認家中是否已備齊所有食材。

針對上述情況，我們加入另一個提示：

> 「請刪除含有蒜頭的食譜，因為我對蒜頭過敏，並以其他食材代替。另外，請為這些食譜製作購物清單，並考慮到我家中已有雞肉、薯仔和紅蘿蔔。」

現在你會得到一個新結果：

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

這就是你的五款食譜，沒有提及蒜頭；你還會得到一份已考慮家中現有食材的購物清單。

## 練習：建立食譜生成器

現在我們已演練過一個情境，接着來編寫程式，實現示範中的情境。請按照以下步驟操作：

1. 使用現有的 _app.py_ 檔案作為起點
1. 找出 `prompt` 變數，並將其程式碼改為以下內容：

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   如果現在執行程式碼，你應該會看到類似以下的輸出：

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > 注意：你的 LLM 具有非確定性，因此每次執行程式時，結果可能都不一樣。

   很好，接着看看如何改進。我們要令程式碼更靈活，讓食材和食譜數量都可以調整和更改。

1. 請按以下方式修改程式碼：

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   執行程式碼測試時，可能會是這樣：

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### 加入篩選條件和購物清單以作改進

現在我們有一個可正常運作的應用程式，能夠生成食譜；而且它會根據使用者輸入的食譜數量和所用食材運作，因此相當靈活。

要進一步改進，我們想加入以下功能：

- <strong>篩走食材</strong>. 我們希望能夠篩走不喜歡或會引致過敏的食材。要作出這項改動，可以修改現有提示，並在結尾加入篩選條件，例如：

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  在上面，我們加入 `{filter}` 到提示的結尾，並從使用者取得篩選值。

  現在執行程式時，輸入內容可以是這樣：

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

  如你所見，含有牛奶的食譜都已被篩走。不過，如果你有乳糖不耐症，可能還想篩走含有芝士的食譜，因此需要清楚說明。

- <strong>製作購物清單</strong>. 我們希望製作購物清單，並考慮家中已有的食材。

  對於這項功能，我們可以嘗試用一個提示解決所有事情，也可以拆分成兩個提示。試試後者吧。這裏建議加入另一個提示，但要讓這個做法奏效，我們需要將前一個提示的結果加入後一個提示作為背景資料。

  找出程式碼中輸出第一個提示結果的部分，並在下面加入以下程式碼：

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

  1. 我們會將第一個提示詞的結果加入新提示詞，藉此建構新的提示詞：

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. 我們會提出新要求，同時亦會考慮第一個提示詞中要求的 token 數量，所以這次我們會說 `max_output_tokens` 為 1200。

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     試執行這段程式碼後，我們現在會得到以下輸出：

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

目前我們有可運作的程式碼，但還可以作出一些調整，進一步改善效果。以下是一些可以採取的做法：

- <strong>將機密資料與程式碼分開</strong>, 例如 API 金鑰。機密資料不應放在程式碼中，而應儲存在安全的位置。要將機密資料與程式碼分開，我們可以使用環境變數，以及 dotenv 等程式庫 `python-dotenv` 從檔案載入這些資料。程式碼如下：

  1. 建立一個 `.env` 檔案，內容如下：

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > 注意，若要在 Microsoft Foundry 中使用 Azure OpenAI，則需要改為設定以下環境變數：

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     在程式碼中，你可以這樣載入環境變數：

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **談談 token 長度**. 我們應考慮需要多少 token 才能生成想要的文字。Token 需要付費，因此在可行情況下，我們應盡量節省使用的 token 數量。例如，我們能否調整提示詞的措辭，從而減少所需的 token？

  要更改使用的 token 數量，你可以使用 `max_output_tokens` 參數。例如，如要使用 100 個 token，可以這樣做：

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- <strong>試驗溫度</strong>. 我們之前未有提及溫度，但它是影響程式表現的重要設定。溫度值越高，輸出就越隨機；相反，溫度值越低，輸出就越可預測。想想你是否希望輸出有所變化。

  要調整溫度，你可以使用 `temperature` 參數。例如，如要使用 0.5 的溫度，可以這樣做：

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > 注意，越接近 1.0，輸出變化越大。

- <strong>抽樣設定取決於模型及推理設定</strong>. 這些範例使用 `gpt-6-luna` 並停用推理功能。溫度 `githubmodels-*` 筆記本和 JavaScript 範例使用 Chat Completions，因此會設定 `reasoning_effort="none"` 和 `max_completion_tokens` 。比較溫度時請保持此設定。較舊的 `gpt-5-mini` 範例不支援這些抽樣控制，而先前提供的 Llama 選項會在我們的審查截止日期前退役。對於啟用推理功能的模型，請使用：
  - <strong>提示工程</strong> - 清晰的指示、範例和結構化輸出 (參閱課程 [04 - 提示工程](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) 來完成抽樣控制參數的工作。
  - <strong>推理控制</strong> - 例如推理力度等參數/詳盡程度則會在推理深度、延遲和成本之間取捨。

  請參閱 [GPT-6 參數指南](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) 及 [Azure 推理支援](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) 然後再切換模型。支援推理的模型不一定會接受抽樣控制。較小的 token 上限亦包括推理 token，因此這些短練習會停用推理，以便為可見輸出預留空間。

## 作業

這項作業可以由你選擇要建構甚麼。

以下是一些建議：

- 調整食譜產生器應用程式，進一步改善它。試試不同的溫度值和提示詞，看看可以做出甚麼。
- 建立一個「學習拍檔」。這個應用程式應能回答有關某個主題的問題，例如 Python。你可以使用「Python 中某個主題是甚麼？」之類的提示詞，或要求它顯示某個主題的程式碼等。
- 歷史人物聊天機械人，讓歷史活現眼前；指示聊天機械人扮演某位歷史人物，並向它詢問其生平和所處的時代。

## 解答

### 學習拍檔

以下是一個起始提示詞，看看你可以如何使用並按自己喜好調整。

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### 歷史聊天機械人

以下是一些你可以使用的提示詞：

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## 知識檢查

溫度這個概念有甚麼作用？

1. 它控制輸出的隨機程度。
1. 它控制回應的長度。
1. 它控制使用多少 token。

## 🚀 挑戰

做作業時，試試改變溫度，分別設為 0、0.5 和 1。請記住，0 的變化最少，而 1 的變化最多。哪個值最適合你的應用程式？

## 做得好! 繼續學習

完成本課後，請瀏覽我們的 [生成式 AI 學習合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 繼續提升你的生成式 AI 知識!

前往第 7 課，我們會了解如何 [建立聊天應用程式](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->