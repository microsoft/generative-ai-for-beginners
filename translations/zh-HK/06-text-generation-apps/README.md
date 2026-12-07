# 建立文字生成應用程式

[![建立文字生成應用程式](../../../translated_images/zh-HK/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(按一下上方圖片以觀看本課程的影片)_

在這個課程中，你已了解一些核心概念，例如提示詞，甚至是一門名為「提示工程」的完整學科。許多你可以互動的工具，例如 ChatGPT、Office 365、Microsoft Power Platform 等，都支援你使用提示詞來完成工作。

若要在應用程式中加入這類體驗，你需要了解提示詞、完成內容等概念，並選擇一個程式庫來使用。這正是你將在本章學到的內容。

## 簡介

在本章中，你將：

- 了解 openai 程式庫及其核心概念。
- 使用 openai 建立文字生成應用程式。
- 了解如何使用提示詞、溫度和 token 等概念來建立文字生成應用程式。

## 學習目標

完成本課後，你將能夠：

- 解釋甚麼是文字生成應用程式。
- 使用 openai 建立文字生成應用程式。
- 設定應用程式使用較多或較少的 token，並調整溫度，以產生不同的輸出。

## 甚麼是文字生成應用程式？

一般而言，當你建立應用程式時，它會有某種介面，例如以下幾種：

- 命令式。主控台應用程式是常見的應用程式類型，你可以輸入命令，讓它執行工作。例如，`git` 是命令式應用程式。
- 使用者介面 (UI)。某些應用程式有圖形使用者介面 (GUI)，你可以按一下按鈕、輸入文字、選取選項等。

### 主控台和 UI 應用程式的限制

試想一下命令式應用程式：你需要輸入命令：

- <strong>有其限制</strong>。你不能隨意輸入任何命令，只能輸入應用程式支援的命令。
- <strong>特定語言</strong>。某些應用程式支援多種語言，但預設情況下，應用程式是為特定語言而建，即使你可以加入更多語言支援。

### 文字生成應用程式的優點

那麼文字生成應用程式有甚麼不同？

文字生成應用程式更具彈性，不會受限於一組命令或特定輸入語言。相反，你可以使用自然語言與應用程式互動。另一個優點是，你互動的資料來源已經透過大量資訊進行訓練，而傳統應用程式的資料可能只限於資料庫中的內容。

### 我可以使用文字生成應用程式建立甚麼？

你可以建立很多東西。例如：

- <strong>聊天機械人</strong>。能夠回答有關某些主題的問題，例如你的公司及其產品，便是很好的應用方式。
- <strong>助手</strong>。大型語言模型很適合用來摘要文字、從文字中取得見解、撰寫履歷等。
- <strong>程式碼助手</strong>。視乎你使用的語言模型，你可以建立協助你編寫程式碼的程式碼助手。例如，你可以使用 GitHub Copilot 等產品以及 ChatGPT 來協助編寫程式碼。

## 如何開始？

你需要尋找與大型語言模型整合的方法，通常有以下兩種做法：

- 使用 API。你可以在這裏建構包含提示詞的網絡要求，並取得生成的文字。
- 使用程式庫。程式庫有助封裝 API 呼叫，讓它們更易使用。

## 程式庫/SDK

有一些知名程式庫可用於處理大型語言模型，例如：

- **openai**，這個程式庫讓你輕鬆連接模型並傳送提示詞。

此外，亦有較高階的程式庫，例如：

- **Langchain**。Langchain 廣為人知，並支援 Python。
- **Semantic Kernel**。Semantic Kernel 是 Microsoft 的程式庫，支援 C#、Python 和 Java。

## 使用 openai 建立第一個應用程式

讓我們看看如何建立第一個應用程式、需要哪些程式庫、需要多少設定等。

### 安裝 openai

有許多程式庫可用於與 OpenAI 或 Azure OpenAI 互動。你也可以使用多種程式語言，例如 C#、Python、JavaScript、Java 等。我們選擇使用 `openai` Python 程式庫，因此會使用 `pip` 來安裝。

```bash
pip install openai
```

### 建立資源

你需要完成以下步驟：

- 在 Azure 上建立帳戶 [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst)。
- 取得 Azure OpenAI 的存取權。前往 [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) 並申請存取權。

  > [!NOTE]
  > 撰寫本文時，你需要申請 Azure OpenAI 的存取權。

- 安裝 Python <https://www.python.org/>
- 建立 Azure OpenAI Service 資源。請參閱本指南，了解如何[建立資源](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst)。

### 找出 API 金鑰和端點

此時，你需要告訴 `openai` 程式庫要使用哪個 API 金鑰。若要找出 API 金鑰，請前往 Azure OpenAI 資源的「金鑰和端點」區段，並複製「金鑰 1」的值。

![Azure 入口網站中的金鑰和端點資源窗格](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

現在你已複製這些資訊，讓我們指示程式庫使用它。

> [!NOTE]
> 建議將 API 金鑰與程式碼分開。你可以使用環境變數來做到這一點。
>
> - 將環境變數 `OPENAI_API_KEY` 設定為你的 API 金鑰。
>   `export OPENAI_API_KEY='sk-...'`

### 設定 Azure 設定

如果你使用 Azure OpenAI（現為 Microsoft Foundry 的一部分），以下是設定方式。我們使用標準的 `OpenAI` 用戶端，並將其指向 Azure OpenAI `/openai/v1/` 端點。此設定適用於 Responses API，且不需要 `api_version`：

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
- `base_url`，這是你的 Foundry 資源端點，後面附加了 `/openai/v1/`。穩定的 v1 端點適用於 OpenAI 和 Azure OpenAI，無需管理 `api_version`。

> [!NOTE] > `os.environ` 會讀取環境變數。你可以使用它來讀取 `AZURE_OPENAI_API_KEY` 和 `AZURE_OPENAI_ENDPOINT` 等環境變數。請在終端機中設定這些環境變數，或使用 `dotenv` 等程式庫。

## 生成文字

你可以透過 `responses.create` 方法使用 Responses API 來生成文字。以下是範例：

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

在以上程式碼中，我們建立一個回應，並傳入想要使用的模型和提示詞。然後透過 `response.output_text` 列印生成的文字。

### 多輪對話

Responses API 適用於單輪文字生成和多輪聊天機械人——你可以在 `input` 中提供訊息清單來建立對話：

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

你將在之後的章節進一步了解這項功能。

## 練習 - 建立你的第一個文字生成應用程式

現在我們已了解如何設定和配置 openai，是時候建立你的第一個文字生成應用程式了。請按照以下步驟建立應用程式：

1. 建立虛擬環境並安裝 openai：

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > 如果你使用 Windows，請輸入 `venv\Scripts\activate`，而不是 `source venv/bin/activate`。

   > [!NOTE]
   > 前往 [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst)，搜尋 `Open AI`，選取 `Open AI resource`，然後選取 `Keys and Endpoint`，並複製 `Key 1` 的值，以找出 Azure OpenAI 金鑰。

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
   > 如果你使用一般 OpenAI（而非 Azure），請使用 `client = OpenAI(api_key="<replace this value with your OpenAI key>")`（不含 `base_url`），並傳入 `gpt-5-mini` 等模型名稱，而非部署名稱。

   你應該會看到類似以下的輸出：

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## 使用不同類型的提示詞完成不同工作

現在你已了解如何使用提示詞生成文字。你甚至已經有一個正在執行的程式，可以修改和調整它來生成不同類型的文字。

提示詞可用於各種工作。例如：

- <strong>生成某類文字</strong>。例如，你可以生成詩歌、問答遊戲的問題等。
- <strong>查找資訊</strong>。你可以使用提示詞查找資訊，例如以下問題：「在網頁開發中，CORS 是甚麼意思？」
- <strong>生成程式碼</strong>。你可以使用提示詞生成程式碼，例如編寫用來驗證電郵地址的正規表示式，甚至可以生成整個程式，例如網頁應用程式。

## 更實際的應用場景：食譜產生器

想像一下，你家中有一些食材，想煮點東西。你需要一份食譜。你可以使用搜尋引擎尋找食譜，也可以使用大型語言模型來幫忙。

你可以寫出以下提示詞：

> "請為我列出 5 款使用以下食材製作的菜式食譜：雞肉、薯仔和紅蘿蔔。請列出每款食譜使用的所有食材"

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

這個結果很棒，我知道要煮甚麼了。此時可以進一步改進的地方包括：

- 篩除我不喜歡或會引起過敏的食材。
- 列出購物清單，以便我知道家中缺少哪些食材。

對於以上情況，讓我們再加入一個提示詞：

> "請刪除含有蒜頭的食譜，因為我對蒜頭過敏，並以其他食材代替。另外，請根據我家中已有雞肉、薯仔和紅蘿蔔這一點，列出這些食譜的購物清單。"

現在你會得到新的結果，即：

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

這就是你的五款食譜，當中沒有提及蒜頭，還有根據你家中已有食材列出的購物清單。

## 練習 - 建立食譜產生器

現在我們已演示一個情境，讓我們編寫程式碼來實現它。請按照以下步驟操作：

1. 使用現有的 _app.py_ 檔案作為起點
1. 找出 `prompt` 變數，並將其程式碼改為以下內容：

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   現在如果你執行程式碼，應該會看到類似以下的輸出：

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > 注意，你的大型語言模型不是確定性的，因此每次執行程式時可能會得到不同結果。

   很好，讓我們看看如何改善。為了改善程式，我們希望程式碼具備彈性，讓食材和食譜數量都可以調整和更改。

1. 讓我們按以下方式修改程式碼：

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   試執行這段程式碼，結果可能如下：

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### 加入篩選條件和購物清單以作改進

現在我們已經有一個可運作的應用程式，能夠製作食譜，而且具有彈性，因為它會根據使用者輸入的食譜數量和食材來產生結果。

若要進一步改進，我們希望加入以下功能：

- <strong>篩除食材</strong>。我們希望能篩除不喜歡或會引起過敏的食材。要進行這項修改，我們可以編輯現有提示詞，並在結尾加入篩選條件，如下所示：

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  在以上程式碼中，我們在提示詞結尾加入 `{filter}`，並從使用者取得篩選條件。

  現在執行程式時，輸入範例可以如下所示：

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

  如你所見，所有含有牛奶的食譜都已被篩除。不過，如果你有乳糖不耐症，可能也想篩除含有芝士的食譜，因此必須清楚說明。

- <strong>列出購物清單</strong>。我們希望根據家中已有的食材列出購物清單。

  對於這項功能，我們可以嘗試用一個提示詞解決所有問題，也可以拆分為兩個提示詞。讓我們試試後者。在這裏，我們建議加入另一個提示詞，但要讓它運作，我們需要將前一個提示詞的結果作為內容，加入後一個提示詞。

  找出程式碼中列印第一個提示詞結果的部分，並在其下方加入以下程式碼：

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  請留意以下事項：

  1. 我們將第一個提示詞的結果加入新提示詞，從而建構新的提示詞：

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. 我們會發出新的要求，同時考慮第一個提示詞所要求的 token 數量，因此這次我們將 `max_output_tokens` 設為 1200。

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     執行這段程式碼後，我們現在會得到以下輸出：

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

目前為止，我們寫出了可正常運作的程式碼，但還有一些地方可以調整，令成效更好。我們應該做的事情包括：

- <strong>將機密資料與程式碼分開</strong>, 例如 API 金鑰。機密資料不應放在程式碼中，而應儲存在安全的位置。要將機密資料與程式碼分開，我們可以使用環境變數，以及像 `python-dotenv` 這類程式庫，從檔案載入環境變數。以下示範程式碼的寫法：

  1. 建立一個 `.env` 檔案，內容如下：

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

- **關於 Token 長度**. 我們應考慮需要多少個 Token 才能生成所需文字。Token 需要付費，因此在可行情況下，我們應盡量節省使用量。例如，我們能否調整提示詞的措辭，以減少使用 Token？

  若要更改使用的 Token 數量，可以使用 `max_output_tokens` 參數。例如，若要使用 100 個 Token，可以這樣設定：

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **試試調整 Temperature**. 我們之前未有提及 Temperature，但它是影響程式表現的重要因素。Temperature 值越高，輸出內容就越隨機；反之，Temperature 值越低，輸出內容就越可預測。請考慮你是否希望輸出內容有所變化。

  若要調整 Temperature，可以使用 `temperature` 參數。例如，若要將 Temperature 設為 0.5，可以這樣設定：

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > 請注意，數值越接近 1.0，輸出內容的變化就越大。

- **推理模型不使用 `temperature`**. 這是 2026 年一項重要的轉變。Microsoft Foundry 上目前仍受支援、未被棄用的模型包括 <strong>推理模型</strong> (GPT-5 系列、o 系列) ，而且它們 **不支援 `temperature` 或 `top_p`** (也不支援 `max_tokens`；請改用 `max_output_tokens`)。如果你將 `temperature` 傳送至 `gpt-5-mini` 就會收到「不支援此參數」的錯誤。因此，若要試用上面的 Temperature 範例，請改用仍支援抽樣控制的模型，例如開放式 **Llama** 模型，例如 `Llama-3.3-70B-Instruct` 來自 [Microsoft Foundry 模型目錄](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst)，並透過 Foundry Models / Azure AI Inference 端點 (以與 `githubmodels-*` 範例)相同的方式呼叫。至於 GPT-5 之類的推理模型，則要以不同方式控制輸出：
  - <strong>提示工程</strong> — 清晰的指示、範例和結構化輸出 (請參閱課程 [04 - 提示工程](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) 可取代過去透過抽樣設定參數達成的效果。
  - <strong>推理控制</strong> — 例如推理力度等參數/／詳盡程度，會在推理深度與延遲及成本之間作取捨。

  簡而言之： `temperature`/`top_p` 在許多模型上仍然適用 (Llama、Mistral、Phi 和 GPT-4.x 系列，不過 GPT-4.x 正逐步被棄用)；但未來的發展方向，是在 GPT-5 這類推理模型上結合提示工程與推理控制。

## 作業

這份作業由你選擇要製作甚麼。

以下是一些建議：

- 調整食譜生成器應用程式，進一步改善它。試試不同的 Temperature 值和提示詞，看看能做出甚麼效果。
- 製作一個「學習夥伴」。這個應用程式應能回答某個主題的問題，例如 Python。你可以使用「Python 中的某個主題是甚麼？」之類的提示詞，或者要求它展示某個主題的程式碼。
- 製作一個歷史聊天機械人，讓歷史人物活現眼前。指示聊天機械人扮演某位歷史人物，再問它有關其生平和所處時代的問題。

## 解答

### 學習夥伴

以下是一段起始提示詞，看看你可以如何使用並按自己的喜好調整。

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### 歷史聊天機械人

你可以使用以下提示詞：

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## 知識測驗

Temperature 這個概念有甚麼作用？

1. 它控制輸出的隨機程度。
1. 它控制回應的長度。
1. 它控制使用的 Token 數量。

## 🚀 挑戰

完成作業時，試試改變 Temperature，將它設為 0、0.5 和 1。請記住，0 的變化最少，而 1 的變化最多。哪個數值最適合你的應用程式？

## 做得好! 繼續學習

完成本課後，請瀏覽我們的 [生成式 AI 學習資源合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ，繼續提升你的生成式 AI 知識!

前往第 7 課，我們將探討如何 [製作聊天應用程式](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->