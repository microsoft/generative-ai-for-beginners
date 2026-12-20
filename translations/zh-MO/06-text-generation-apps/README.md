# 建立文字生成應用程式

[![建立文字生成應用程式](../../../translated_images/zh-MO/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(按一下上方圖片以觀看本課程的影片)_

在本課程中，你已了解提示詞等核心概念，甚至認識了稱為「提示詞工程」的整個領域。許多可供你互動的工具，例如 ChatGPT、Office 365、Microsoft Power Platform 等，都支援使用提示詞來完成各種工作。

若要在應用程式中加入這類體驗，你需要了解提示詞、完成內容等概念，並選擇要使用的程式庫。這正是本章將會教你的內容。

## 簡介

在本章中，你將會：

- 了解 openai 程式庫及其核心概念。
- 使用 openai 建立文字生成應用程式。
- 了解如何運用提示詞、temperature 和 tokens 等概念來建立文字生成應用程式。

## 學習目標

完成本課程後，你將能夠：

- 解釋甚麼是文字生成應用程式。
- 使用 openai 建立文字生成應用程式。
- 設定應用程式使用較多或較少的 tokens，並調整 temperature，以產生不同的輸出。

## 甚麼是文字生成應用程式？

一般來說，建立應用程式時，它會有某種介面，例如：

- 命令式。主控台應用程式是典型的應用程式，你可以輸入命令來執行工作。例如， `git` 就是一個命令式應用程式。
- 使用者介面 (UI)。有些應用程式具有圖形使用者介面 (GUIs) ，你可以按一下按鈕、輸入文字、選取選項等。

### 主控台和 UI 應用程式的限制

拿命令式應用程式作比較，你需要輸入命令：

- <strong>有所限制</strong>. 你不能隨意輸入任何命令，只能輸入應用程式支援的命令。
- <strong>語言專用</strong>. 有些應用程式支援多種語言，但預設情況下，應用程式是為某種特定語言而建，即使你可以加入更多語言支援。

### 文字生成應用程式的優點

那麼文字生成應用程式有甚麼不同？

文字生成應用程式更靈活，不會受限於一組命令或特定的輸入語言。相反，你可以使用自然語言與應用程式互動。另一項優點是，你已經可以與一個以大量資訊訓練而成的資料來源互動；傳統應用程式則可能受限於資料庫中的內容。

### 我可以用文字生成應用程式建立甚麼？

你可以建立很多不同的內容。例如：

- <strong>聊天機械人</strong>. 聊天機械人可以回答有關特定主題的問題，例如你的公司及其產品，這可能會很適合。
- <strong>輔助工具</strong>. 大型語言模型（LLM）擅長摘要文字、從文字中取得見解、撰寫履歷等工作。
- <strong>程式碼助理</strong>. 視乎你使用的語言模型，你可以建立協助編寫程式碼的程式碼助理。例如，你可以使用 GitHub Copilot 等產品，以及 ChatGPT 來協助編寫程式碼。

## 如何開始？

你需要找出與 LLM 整合的方法，通常有以下兩種做法：

- 使用 API。你可以在此建構包含提示詞的網絡要求，並接收生成的文字。
- 使用程式庫。程式庫有助封裝 API 呼叫，令使用方式更簡單。

如要使用 Microsoft Foundry，請先按照 [供應商及生命週期設定](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
的指引，再進行部署。此 [獨立 Python 配方範例](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
支援使用獲准的資源金鑰，或 [無金鑰 Microsoft Entra ID 驗證](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
此驗證切換僅適用於此指令碼；筆記本及
TypeScript 範例仍會使用其文件所述的金鑰式設定。

## 程式庫/SDK

有一些知名程式庫可用於處理 LLM，例如：

- **openai**, 此程式庫可讓你輕鬆連接模型並傳送提示詞。

此外，還有一些更高階的程式庫，例如：

- **Langchain**. Langchain 廣為人知，並支援 Python。
- **Semantic Kernel**. Semantic Kernel 是 Microsoft 推出的程式庫，支援 C#、Python 及 Java。

## 使用 openai 建立第一個應用程式

接下來看看如何建立第一個應用程式、需要哪些程式庫、需要多少設定等。

### 安裝 openai

市面上有很多可用於與 OpenAI 或 Azure OpenAI 互動的程式庫。亦可使用多種程式語言，例如 C#、Python、JavaScript、Java 等。我們選用 `openai` Python 程式庫，因此會使用 `pip` 來安裝。

```bash
pip install openai
```

### 建立資源

你需要執行以下步驟：

- 在 Azure 建立帳戶 [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- 取得 Azure OpenAI 存取權。前往 [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) 並申請存取權。

  > [!NOTE]
  > 撰寫本文時，你需要申請 Azure OpenAI 存取權。

- 安裝 Python <https://www.python.org/>
- 建立 Azure OpenAI Service 資源。請參閱此指南，了解如何 [建立資源](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### 找出 API 金鑰及端點

此時，你需要告知 `openai` 程式庫要使用哪個 API 金鑰。如要找出 API 金鑰，請前往 Azure OpenAI 資源中的「Keys and Endpoint」區段，並複製「Key 1」的值。

![Azure 入口網站中的 Keys and Endpoint 資源頁面](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

複製這些資料後，接下來指示程式庫使用這些資料。

> [!NOTE]
> 建議將 API 金鑰與程式碼分開。你可以使用環境變數來做到這一點。
>
> - 將環境變數 `OPENAI_API_KEY` 設定為你的 API 金鑰。
>   `export OPENAI_API_KEY='sk-...'`

### 設定 Azure 組態

如果你使用的是 Azure OpenAI (現已納入 Microsoft Foundry)，以下說明如何設定組態。我們會使用標準的 `OpenAI` 用戶端，並將其指向 Azure OpenAI `/openai/v1/` 端點。此設定適用於 Responses API，且不需要 `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

以上設定了以下項目：

- `api_key`，這是你在 Azure 入口網站或 Microsoft Foundry 入口網站找到的 API 金鑰。
- `base_url`，這是你的 Foundry 資源端點，並附加了 `/openai/v1/` 。穩定版 v1 端點適用於 OpenAI 和 Azure OpenAI，且無需 `api_version` 管理。

> [!NOTE] > `os.environ` 會讀取環境變數。你可以使用它讀取環境變數，例如 `AZURE_OPENAI_API_KEY` 及 `AZURE_OPENAI_ENDPOINT`。請在終端機中設定這些環境變數，或使用程式庫，例如 `dotenv`.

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

在上述程式碼中，我們建立回應並傳入要使用的模型及提示詞。然後透過 `response.output_text`.

### 多輪對話

Responses API 非常適合單輪文字生成及多輪聊天機械人——你可以在 `input` 中提供訊息清單來建立對話：

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

此功能的更多內容將於後續章節介紹。

## 練習－你的第一個文字生成應用程式

現在我們已學會如何設定及配置 openai，是時候建立你的第一個文字生成應用程式了。請按照以下步驟建立應用程式：

1. 建立虛擬環境並安裝 openai：

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > 如果你使用 Windows，請輸入 `venv\Scripts\activate` 而不是 `source venv/bin/activate`.

   > [!NOTE]
   > 前往以下位置找出你的 Azure OpenAI 金鑰： [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) 並搜尋 `Open AI` 然後選取 `Open AI resource` 接著選取 `Keys and Endpoint` 並複製 `Key 1` 值。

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
   > 如果你使用的是一般 OpenAI (而不是 Azure)，請使用 `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (不使用 `base_url`) ，並傳入模型名稱，例如 `gpt-6-luna` 而不是部署名稱。請查看 [供應商專屬的生命週期檢視](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)；Azure 與 OpenAI 直連服務的時間表各有不同。

   你應該會看到類似以下的輸出：

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## 針對不同用途使用不同類型的提示詞

現在你已了解如何使用提示詞生成文字。你甚至已經有一個正在執行的程式，可以修改及調整它來生成不同類型的文字。

提示詞可以用於各種工作。例如：

- <strong>生成某種類型的文字</strong>. 例如，你可以生成詩歌、測驗題目等。
- <strong>查找資料</strong>. 你可以使用提示詞查找資料，例如：「網頁開發中的 CORS 是甚麼意思？」
- <strong>生成程式碼</strong>. 你可以使用提示詞生成程式碼，例如編寫用於驗證電郵地址的正規表示式；也可以生成整個程式，例如網絡應用程式。

## 更實用的應用案例：食譜生成器

想像一下，你家中有一些食材，並想煮點東西。為此，你需要一份食譜。你可以使用搜尋引擎尋找食譜，亦可以使用 LLM。

你可以這樣撰寫提示詞：

> 「請為以下食材列出 5 份菜式食譜：雞肉、薯仔及紅蘿蔔。每份食譜請列出所用的所有食材。」

根據以上提示詞，你可能會收到類似以下的回覆：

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

這個結果很不錯，我知道可以煮甚麼了。此時，可以考慮作出以下改進：

- 剔除我不喜歡或會引起過敏的食材。
- 如果家中沒有所有食材，便列出購物清單。

針對以上情況，讓我們加入另一個提示詞：

> 「請刪除含有蒜頭的食譜，因為我對蒜頭過敏，並以其他食材代替。另外，請根據我家中已有的雞肉、薯仔及紅蘿蔔，為這些食譜列出購物清單。」

現在你會得到新的結果，例如：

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

這就是你的五份食譜，沒有提及蒜頭，而且也附有根據家中現有食材整理的購物清單。

## 練習－建立食譜生成器

現在我們已演示一個情境，接下來編寫程式碼來實現它。請按照以下步驟操作：

1. 使用現有的 _app.py_ 檔案作為起點
1. 找出 `prompt` 變數，並將其程式碼改為以下內容：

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

   > 注意：你的 LLM 具有非確定性，因此每次執行程式時，結果可能都會不同。

   很好，接下來看看如何改進。為了改進程式碼，我們希望確保程式碼具備靈活性，讓食材及食譜數量都可以調整及更改。

1. 請按以下方式更改程式碼：

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   執行程式碼進行測試時，結果可能如下：

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### 加入篩選條件及購物清單以作改進

現在我們有一個可正常運作的應用程式，能夠生成食譜，而且由於它會使用者輸入的食譜數量及食材，因此具備靈活性。

如要進一步改進，我們希望加入以下功能：

- <strong>篩除食材</strong>. 我們希望可以篩除不喜歡或會引起過敏的食材。要作出這項更改，可以編輯現有提示詞，並在末尾加入篩選條件，例如：

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  以上程式碼中，我們加入了 `{filter}` 至提示詞末尾，並從使用者取得篩選值。

  現在執行程式時，輸入範例可以如下：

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

  如你所見，所有含有牛奶的食譜都已被篩除。不過，如果你有乳糖不耐症，也可能想篩除含有芝士的食譜，因此需要清楚說明。

- <strong>生成購物清單</strong>. 我們希望根據家中已有的食材來生成購物清單。

  對於這項功能，我們可以嘗試在一個提示詞中處理所有事情，也可以將其拆分成兩個提示詞。讓我們嘗試後者。在此建議加入另一個提示詞；要讓它正常運作，我們需要將前一個提示詞的結果加到後一個提示詞的上下文中。

  找出程式碼中輸出第一個提示詞結果的部分，並在其下方加入以下程式碼：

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

  1. 我們會將第一個提示的結果加到新提示中，藉此建立一個新的提示：

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. 我們會發出新的請求，同時考慮第一個提示中要求的 token 數量，所以這次我們會說 `max_output_tokens` 是 1200。

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     試着執行這段程式碼，現在我們會得到以下輸出：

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

到目前為止，我們已有可運作的程式碼，但還可以作出一些調整，進一步改善效果。我們可以做的事情包括：

- <strong>將機密資料與程式碼分開</strong>, 例如 API 金鑰。機密資料不應放在程式碼中，而應存放在安全的位置。要將機密資料與程式碼分開，我們可以使用環境變數，以及像 `python-dotenv` 這樣的程式庫，從檔案載入環境變數。以下是程式碼的寫法：

  1. 建立一個 `.env` 檔案，並加入以下內容：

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

- **關於 token 長度**. 我們應考慮需要生成多少 token，才能產生想要的文字。Token 需要付費，因此在可行情況下，我們應盡量節省使用的 token 數量。例如，我們能否調整提示的措辭，令所需的 token 更少？

  如要更改使用的 token 數量，可以使用 `max_output_tokens` 參數。例如，如果你想使用 100 個 token，可以這樣做：

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **試驗 temperature**. 到目前為止，我們還沒有提及 temperature，但它是影響程式運作方式的重要因素。Temperature 值越高，輸出就越隨機；反之，值越低，輸出就越可預測。請考慮你是否希望輸出有所變化。

  如要調整 temperature，可以使用 `temperature` 參數。例如，如果你想使用 0.5 的 temperature，可以這樣做：

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > 請注意，數值越接近 1.0，輸出就越多變。

- <strong>取樣設定取決於模型和推理設定</strong>. 以下範例使用 `gpt-6-luna` 並停用了推理功能。 `githubmodels-*` temperature 筆記本和 JavaScript 範例使用 Chat Completions，因此會設定 `reasoning_effort="none"` 和 `max_completion_tokens` 取代。比較 temperature 時，請維持此設定。較舊的 `gpt-5-mini` 範例不支援這些取樣控制項，而先前提供的託管版 Llama 選項會在本次檢視截止日期前退役。若使用啟用了推理功能的模型，請採用：
  - <strong>提示工程</strong> —清晰的指示、範例和結構化輸出 (請參閱課程 [04 - 提示工程](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) 來完成取樣控制項以往負責的工作。
  - <strong>推理控制項</strong> —例如推理力度等參數/詳盡程度則是在推理深度、延遲和成本之間作出取捨。

  請參閱 [GPT-6 參數指引](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) 和 [Azure 推理支援](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) 再切換模型。具備推理能力的模型不一定支援取樣控制項。Token 上限較低時，推理 token 也會計算在內，因此這些簡短練習會停用推理功能，為可見輸出預留空間。

## 作業

這項作業由你選擇要製作甚麼。

以下是一些建議：

- 調整食譜生成器應用程式，進一步改善它。試用不同的 temperature 值和提示，看看你能做出甚麼效果。
- 製作一個「學習夥伴」。這個應用程式應能回答有關某個主題的問題，例如 Python。你可以設定「Python 中的某個主題是甚麼？」之類的提示，也可以設定提示，要求它展示某個主題的程式碼等等。
- 歷史人物聊天機械人：讓歷史人物活現眼前，指示聊天機械人扮演某位歷史人物，並向它詢問其生平和所處時代。

## 解答

### 學習夥伴

以下是一個起始提示，看看你可以如何使用並按自己的喜好調整。

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### 歷史人物聊天機械人

以下是一些你可以使用的提示：

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## 知識測驗

Temperature 這個概念有甚麼作用？

1. 它會控制輸出的隨機程度。
1. 它會控制回應的長度。
1. 它會控制使用的 token 數量。

## 🚀 挑戰

完成作業時，試着調整 temperature，分別設為 0、0.5 和 1。請記住，0 的變化最少，1 的變化最多。哪個數值最適合你的應用程式？

## 做得好! 繼續學習

完成本課後，請瀏覽我們的 [生成式 AI 學習專區](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) 繼續提升你的生成式 AI 知識!

前往第 7 課，我們將會探討如何 [建立聊天應用程式](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->