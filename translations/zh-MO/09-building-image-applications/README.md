# 建立圖像生成應用程式

[![建立圖像生成應用程式](../../../translated_images/zh-MO/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

大型語言模型不僅限於文字生成，你還可以從文字描述生成圖像。作為一種模態，圖像在醫療科技、建築、旅遊、遊戲開發、行銷等領域都非常有用。在本課程中，我們將探索當今的<strong>GPT圖像</strong>模型並建立一個圖像生成應用程式。

## 介紹

圖像生成讓你能將自然語言提示轉化為圖片。在本課程中，我們使用OpenAI的**`gpt-image`**系列模型——目前在**[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)**和OpenAI平台上可用的最新一代圖像模型。這些模型取代了舊有的DALL·E模型（DALL·E 2/3為舊版）。

整課程中，我們使用一個虛構的初創公司<strong>Edu4All</strong>，該團隊開發學習工具，想用來為作業和學習材料生成插圖。

## 學習目標

本課程結束時，你將能夠：

- 解釋什麼是圖像生成及其應用場景。
- 理解`gpt-image`模型家族，以及它與舊版DALL·E模型的差異。
- 使用Python（及TypeScript / .NET）建立圖像生成應用程式。
- 編輯圖像並使用元提示設定安全防護。

## 什麼是圖像生成？

圖像生成模型能從文字提示創建圖像。現代模型如`gpt-image`基於transformer與擴散技術建構：模型在訓練時學習文字與圖像的關聯，之後收到提示，便透過逐步「去噪」隨機雜訊，形成符合描述的圖像。

兩大知名的圖像模型系列是：

- **`gpt-image` (OpenAI)** - 目前最新一代模型，本課程使用此模型，支持文字轉圖像生成及圖像編輯（包含用遮罩修補）。
- **Midjourney** - 一個受歡迎的第三方模型，提供獨立服務與基於Discord的流程。

> 早期OpenAI圖像模型 - <strong>DALL·E 2</strong>和<strong>DALL·E 3</strong> - 已經是舊版本。DALL·E 3已不再提供新部署，並且像`create_variation`功能僅存在於DALL·E 2。建議新應用使用`gpt-image`系列模型。

### 我應該使用哪款`gpt-image`模型？

**生命週期檢討，2026年12月11日:** Python 和 TypeScript 範例現已使用 **`gpt-image-2.5-flare`**, ，並採用下文所述的生成及編輯請求格式。Flare 是快速、適合日常使用的圖像選項；我們採用中等品質，而非成本較高的最高設定。此遷移移除了直接 OpenAI `gpt-image-2` 停用，但它並不 **保證截至2027年6月11日不會棄用**. Azure 與直接使用 OpenAI 的安排各有不同。

| 模型 | 備註 |
| --- | --- |
| **`gpt-image-2.5-flare`** | 新的樣本選擇。Azure 的一般時間表列出版本 `2026-09-09`，GA，退役日期為 2027 年 9 月 9 日；其 Images API 參考資料列出快照 `2026-09-08`。請核實確切的部署版本及 SKU，不要把這些日期視為可互換。Direct OpenAI 使用快照 `gpt-image-2.5-flare-2026-09-08`，已查閱的時間表未公布停用日期；這並不代表保證可使用六個月。 |
| `gpt-image-2` | 上一個樣本選擇。Azure 版本 `2026-04-21` 將於 2027 年 10 月 21 日退役。Direct OpenAI 已將其棄用，並將於 2027 年 2 月 10 日將其停用。 |
| `gpt-image-2.5-sunburst` | 時間表中的另一個 Azure GA 選項。本練習毋須使用；切換前請先評估其成本及質素。 |
| `gpt-image-1.5` | Azure 將於 2027 年 6 月 16 日退役，這只比截止日期晚五天，並不代表保證不會被棄用。Direct OpenAI 已於 2026 年 12 月 1 日將其停用。 |
| `gpt-image-1-mini` | Azure 將於 2027 年 4 月 7 日退役；Direct OpenAI 已於 2026 年 12 月 1 日將其停用。它並非此時間範圍內的替代選項。 |
| `gpt-image-1` | Azure 預覽版方案已於 2026 年 10 月 28 日退役。請勿部署。 |

Azure 的文件將 Flare 列於 v1 [生成端點](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) 及 [編輯端點](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst)。兩者均接受 `1024x1024`, `quality="medium"` 及 `output_format="png"` 並傳回 base64 圖像資料。請勿傳送舊版 `response_format` 參數。該 [OpenAI 模型卡](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) 確認直接 OpenAI 快照支援生成、編輯及修補。

在佈建前，請完成 [供應商生命週期審查](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)，包括新客戶的棄用日期、區域供應情況及成本。API 格式已根據文件及離線測試作核對，並非透過即時映像部署進行核對。

**正式環境實驗室在本次審查期間仍受阻.** 沒有回傳 Flare 項目
於已檢查的測試資源區域目錄中，而圖像模型亦未有
部署。直接採用 OpenAI 的圖像政策規定，最短退役通知期為三個月，
而非六個月。以下指示保留生成及
編輯練習，以供另行獲批的部署使用；無論是模擬的 PNG 位元組
還是 Foundry Local 文字生成，都不能驗證此圖像實驗。

> **重要提示:** `gpt-image`模型會將生成的圖像以<strong>base64</strong>格式（`b64_json`）返回，而非圖像URL。你的程式碼需解碼該base64字串為位元組並保存圖像，無法透過URL下載圖像。

## 設定環境

你可以在<strong>Microsoft Foundry的Azure OpenAI</strong>（`aoai-*`示例）或<strong>OpenAI平台</strong>（`oai-*`示例）執行範例。

### 1. 建立並部署模型

對於 Azure，請選擇一個 `gpt-image-2.5-flare` 部署，並先確認上述確切版本、區域及生命週期。請使用 [建立資源指南](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) 如果您尚未有相容的資源。對於直接使用 OpenAI，請確認您可存取 `gpt-image-2.5-flare-2026-09-08`。圖像請求會產生費用；直接 OpenAI 指令碼會提出一次生成請求及一次編輯請求。

### 2. 設定你的 `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

請在 <strong>部署</strong> 頁面中，找到您資源的這些值；該頁面位於 [Foundry 入口網站](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)。請將圖像部署與 `AZURE_OPENAI_DEPLOYMENT`，其他課程會使用該變數來處理文字。獨立的 Azure 指令碼和 TypeScript 應用程式仍會接受舊變數，作為現有純圖像設定的後備選項。

如要直接使用 OpenAI，請設定 `OPENAI_API_KEY`。指令碼預設使用帶日期的 Flare 快照；只有在有意選擇另一個相容且經過生命週期審查的影像模型時，才設定 `OPENAI_IMAGE_MODEL` 僅在有意選擇另一個相容且經過生命週期審查的影像模型時。

### 3. 安裝函式庫

建立 `requirements.txt`：

```text
python-dotenv
openai
pillow
```

接著建立並啟動虛擬環境，安裝函式庫：

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 建立應用程式

建立 `app.py`，寫入以下程式碼。會生成一張圖像並保存為PNG檔案。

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

執行 `python app.py`，生成的PNG會保存到 `images/` 資料夾下。

> 每次呼叫 `images.generate`，即使是相同提示也會生成不同圖像——圖像模型無溫度（temperature）參數（該控制僅適用於文字生成）。若想要多樣化輸出，只要再次呼叫API；想減少多樣性，請使提示更具體。

## 編輯圖像

`gpt-image` 模型可以 <strong>編輯</strong> 現有圖像：提供圖像、可選的 <strong>遮罩</strong> (用以標示要更改的區域)，並提供描述更改內容的提示。與生成一樣，編輯結果會以 base64 格式傳回。遮罩必須是小於 4 MB 的 PNG，尺寸須與輸入圖像相同，並使用透明像素表示要更改的區域。

從課程目錄執行此範例，以使用休息室圖片及相符遮罩，在 `images/`。它使用與生成範例相同的用戶端和部署。請使用 `images.edit`，而非已淘汰的 DALL-E `images.create_variation` 操作。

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
  <img src="../../../translated_images/zh-MO/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/zh-MO/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/zh-MO/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## 使用元提示設定邊界

一旦你能生成圖像，便需要設防護措施，避免應用產生不安全或不符品牌的內容。所謂的<strong>元提示</strong>是你加在使用者提示前的文字，用以約束模型的輸出。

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

每個圖像現在都在元提示設定的邊界內生成，並結合Microsoft Foundry內建的內容過濾器形成多層防護。

## 作業 - 幫助學生生成圖像

Edu4All的學生需要圖像來做評估。建立一個應用程式，生成描述<strong>紀念碑</strong>（你可自訂哪些紀念碑）並置於不同創意場景中的圖像——例如著名地標在日落時分，一個孩子在一旁觀望。

你可以先嘗試，再與參考解答比對：

- **Python (Azure) 解決方案:** 將你的成果與 [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) 應用程式:** 完整的生成範例請參閱 [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) 應用程式:** 直接的 OpenAI 範例請參閱 [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) 應用程式:** 探索 [影像生成專案](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) 筆記本:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) 仍沿用較舊的 SDK 路徑。其 Flare 請求契約和執行階段仍需驗證；進行此遷移時，請使用 Python 或 TypeScript v1 範例。

如要進行引導式練習，請完成 [Python 資料夾中的筆記本](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` 適用於 Azure 或 `oai-assignment.ipynb` 適用於 OpenAI。

## 做得好！繼續學習

完成本課程後，請瀏覽我們的[生成式AI學習合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，持續提升生成式AI的知識！

請前往第10課繼續學習。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->