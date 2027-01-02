# 建立影像生成應用程式

[![建立影像生成應用程式](../../../translated_images/zh-HK/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM 不僅僅是文本生成，您還可以根據文字描述生成影像。影像作為一種模態，在醫療科技、建築、旅遊、遊戲開發、市場營銷等多個領域都非常有用。在本課程中，我們會了解當今的 **GPT 影像** 模型並建立一個影像生成應用程式。

## 介紹

影像生成能讓您將自然語言提示轉換為圖片。在本課程中，我們將使用來自 OpenAI 的 **`gpt-image`** 系列模型——目前 Microsoft Foundry（**[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)**）和 OpenAI 平台上可用的最新一代影像模型。這些模型取代了較舊的 DALL·E 模型（DALL·E 2/3 已屬於舊版）。

在整個課程中，我們使用一個虛構的初創公司 **Edu4All**，該公司開發學習工具。團隊希望為作業及學習材料生成插圖。

## 學習目標

完成本課程後，您將能夠：

- 解釋什麼是影像生成及其應用場景。
- 理解 `gpt-image` 模型系列，以及它與舊版 DALL·E 模型的不同。
- 使用 Python（以及 TypeScript / .NET）建立影像生成應用程式。
- 編輯影像並使用元提示套用安全防護。

## 什麼是影像生成？

影像生成模型從文字提示創建影像。現代模型如 `gpt-image` 是基於 Transformer + 擴散技術：模型在訓練階段學習文字與影像的關聯，隨後根據提示，通過迭代“去噪”隨機噪聲，生成符合描述的圖像。

兩個知名的影像模型系列是：

- **`gpt-image` (OpenAI)** — 本課使用的最新一代，支持文本生成影像及影像編輯（使用遮罩進行塗抹）。
- **Midjourney** — 一個流行的第三方模型，具有自己的服務和基於 Discord 的工作流程。

> 舊版 OpenAI 影像模型 - **DALL·E 2** 和 **DALL·E 3** - 皆為舊有版本。DALL·E 3 不再提供新部署，而類似 `create_variation` 的功能僅存在於 DALL·E 2。新的應用請使用 `gpt-image` 模型。

### 我應該使用哪個 `gpt-image` 模型？

**生命週期檢視，2026 年 12 月 11 日:** Python 和 TypeScript 範例現時使用 **`gpt-image-2.5-flare`**, 以及下文所述的生成和編輯請求格式。Flare 是適合日常使用的快速圖片選項；我們採用中等品質，而非成本較高的最高設定。這項遷移會移除直接使用 OpenAI `gpt-image-2` 停用，但並不代表 **保證直至 2027 年 6 月 11 日都不會有棄用情況**. Azure 和直接使用 OpenAI 的時間表各有不同。

| 模型 | 備註 |
| --- | --- |
| **`gpt-image-2.5-flare`** | 新範例選項。Azure 的一般時間表列出的版本 `2026-09-09`，正式推出（GA），於 2027 年 9 月 9 日退役；其 Images API 參考資料列出的快照 `2026-09-08`。請核實確切的部署版本和 SKU，不要把這些日期視為可以互換。直接使用 OpenAI 時採用快照 `gpt-image-2.5-flare-2026-09-08`，在已查閱的時間表中沒有公布停用日期；這並不代表保證可使用六個月。 |
| `gpt-image-2` | 先前的範例選項。Azure 版本 `2026-04-21` 將於 2027 年 10 月 21 日退役。直接使用 OpenAI 時已將其棄用，並會於 2027 年 2 月 10 日停用。 |
| `gpt-image-2.5-sunburst` | 時間表中的另一個 Azure GA 選項。本練習不需要使用；切換前請先評估其成本和品質。 |
| `gpt-image-1.5` | Azure 的退役日期為 2027 年 6 月 16 日，比截止日期只多五天，並不保證不會被棄用。直接使用 OpenAI 時已於 2026 年 12 月 1 日停用。 |
| `gpt-image-1-mini` | Azure 將於 2027 年 4 月 7 日退役；直接使用 OpenAI 時已於 2026 年 12 月 1 日停用。不適合作為此時間範圍內的替代方案。 |
| `gpt-image-1` | Azure 預覽版方案已於 2026 年 10 月 28 日退役。請勿部署。 |

Azure 文件說明 Flare 在 v1 [生成端點](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) 及 [編輯端點](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst)。兩者均接受 `1024x1024`, `quality="medium"` 以及 `output_format="png"` 並會傳回 base64 圖像資料。請勿傳送舊版 `response_format` 參數。 [OpenAI 模型卡](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) 確認直接 OpenAI 快照支援生成、編輯及圖像內繪製。

在配置資源之前，請完成 [供應商生命週期檢視](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)，包括對新客戶的棄用日期、各地區的供應情況及成本。API 格式已根據文件及離線測試核對，並未透過即時映像部署驗證。

**在本次審查期間，實際操作實驗室仍未能開放.** 沒有找到 Flare 項目
在已檢查測試資源的區域目錄中，亦沒有部署任何圖像模型
部署。OpenAI 的圖像政策明確規定，最低退役通知期為三個月
而非六個月。以下指示保留了生成及
編輯練習，供另行批准的部署使用；模擬 PNG 位元組
和 Foundry Local 文字生成均不能證明此圖像實驗室有效。

> **重要提示：** `gpt-image` 模型以 **base64** 格式（`b64_json`）返回生成的影像，而非影像網址。您的程式需要將 base64 字串解碼為位元組並保存——沒有可下載的影像 URL。

## 設定

您可以針對 **Microsoft Foundry 中的 Azure OpenAI**（`aoai-*` 範例）或 **OpenAI 平台**（`oai-*` 範例）來執行範例程式碼。

### 1. 建立並部署模型

至於 Azure，請選取一個 `gpt-image-2.5-flare` 部署項目，並先確認上述的確切版本、區域和生命週期。使用 [建立資源指南](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) 如果你尚未有相容的資源。對於 OpenAI 直連，請確認你可存取 `gpt-image-2.5-flare-2026-09-08`。圖像請求會產生費用；OpenAI 直連指令碼會發出一次生成請求和一次編輯請求。

### 2. 配置 `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

在 <strong>部署</strong> 頁面上，你可以在你的資源所屬的 [Foundry 入口網站](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)中找到這些值。請將映像部署與 `AZURE_OPENAI_DEPLOYMENT`分開；其他課程會將它用於文字。獨立的 Azure 指令碼和 TypeScript 應用程式仍會接受舊變數作為後備選項，以支援現有的純映像設定。

如要直接使用 OpenAI，請設定 `OPENAI_API_KEY`。指令碼預設使用按日期標記的 Flare 快照；只有在有意選擇另一個相容且經過生命週期審核的圖像模型時，才設定 `OPENAI_IMAGE_MODEL` 才

### 3. 安裝函式庫

建立 `requirements.txt`：

```text
python-dotenv
openai
pillow
```

接著建立並啟動虛擬環境，然後安裝：

```bash
python3 -m venv venv
source venv/bin/activate        # Windows：venv\Scripts\activate
pip install -r requirements.txt
```

## 建立應用程式

建立 `app.py`，寫入以下程式碼。它會生成影像並保存為 PNG 格式。

```python
import os
import base64
from openai import OpenAI
from PIL import Image
import dotenv

dotenv.load_dotenv()

# Point the client at your Azure OpenAI (Microsoft Foundry) resource.
# The v1 Images API does not need a dated api-version parameter.
client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

deployment = os.environ["AZURE_OPENAI_IMAGE_DEPLOYMENT"]

result = client.images.generate(
    model=deployment,
    prompt='Bunny on a horse, holding a lollipop, on a foggy meadow where it grows daffodils',
    size="1024x1024",   # also 1536x1024 (landscape), 1024x1536 (portrait), or "auto"
    quality="medium",
    output_format="png",
    n=1,
)

# gpt-image models return base64 (b64_json), not a URL - decode it to bytes.
image_bytes = base64.b64decode(result.data[0].b64_json)

os.makedirs("images", exist_ok=True)
image_path = os.path.join("images", "generated-image.png")
with open(image_path, "wb") as f:
    f.write(image_bytes)

Image.open(image_path).show()
```

使用 `python app.py` 執行。影像將儲存在 `images/` 目錄下。

> 每次呼叫 `images.generate`，即使是相同提示也會生成不同的影像 - 影像模型沒有 `temperature` 參數（這是文本生成用的控制參數）。若想取得多樣變化，只需再次呼叫 API；若想減少變化，請使提示更具體。

## 編輯影像

`gpt-image` 模型可以 <strong>編輯</strong> 現有圖像：提供該圖像，以及可選的 <strong>遮罩</strong> (用來標示要更改的區域)，以及描述要作出哪些更改的提示。與生成一樣，編輯結果會以 base64 格式傳回。遮罩必須是小於 4 MB 的 PNG，尺寸與輸入圖像相同，並使用透明像素表示要更改的區域。

請從課程目錄執行此範例，以使用休息室圖像及相符遮罩於 `images/`。它使用與生成範例相同的用戶端和部署。請使用 `images.edit`，而非已淘汰的 DALL-E `images.create_variation` 操作。

```python
with open("images/sunlit_lounge.png", "rb") as source, open("images/mask.png", "rb") as mask:
    result = client.images.edit(
        model=deployment,
        image=source,
        mask=mask,
        prompt="A sunlit indoor lounge area with a pool containing a flamingo",
        size="1024x1024",
        quality="medium",
        output_format="png",
        n=1,
    )
image_bytes = base64.b64decode(result.data[0].b64_json)
with open("images/edited-image.png", "wb") as f:
    f.write(image_bytes)
```

<div style="display: flex; justify-content: space-between; align-items: center; margin: 20px 0;">
  <img src="../../../translated_images/zh-HK/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/zh-HK/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/zh-HK/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## 以元提示設定界限

一旦可以生成影像，您需要設置防護措施，防止應用程式產生不安全或不符品牌形象的內容。<strong>元提示</strong>是在用戶提示前置加上的文字，用以限制模型的輸出。

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# 將 `prompt` 傳遞給 client.images.generate(...)
```

現在每張影像都會在元提示所設定的界限下生成。結合 Microsoft Foundry 內建的內容過濾器，能實現深度防禦。

## 作業 - 讓學生能使用影像生成

Edu4All 的學生需要影像來做評量。建立一個應用程式，生成<strong>紀念碑</strong>的影像（紀念碑種類由你決定），並將它們放置於不同且有創意的場景中——例如夕陽下的著名地標旁有一個孩童觀望。

請自行嘗試，然後參考以下範例解決方案：

- **Python (Azure) 解決方案:** 將你的成果與 [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) 應用程式:** 探索完整的生成範例： [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) 應用程式:** 請參閱 OpenAI 直接呼叫範例： [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) 應用程式:** 探索 [圖像生成專案](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) 筆記本:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) 仍沿用舊版 SDK 路徑。其 Flare 請求合約和執行階段仍需驗證；此遷移請使用 Python 或 TypeScript v1 範例。

如要進行引導式練習，請逐步完成 [Python 資料夾中的筆記本](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` （適用於 Azure），或 `oai-assignment.ipynb` （適用於 OpenAI）。

## 做得好！繼續學習

完成本課後，請查看我們的 [生成式 AI 學習系列](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，持續提升您的生成式 AI 知識！

前往第 10 課繼續學習。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->