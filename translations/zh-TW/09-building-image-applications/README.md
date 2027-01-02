# 建立影像生成應用程式

[![建立影像生成應用程式](../../../translated_images/zh-TW/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM 不僅限於文字生成。你也可以從文字描述生成影像。影像作為一種模式，在醫療技術、建築、旅遊、遊戲開發、行銷等方面非常有用。在本課程中，我們將探討今日的 **GPT 影像** 模型並建立一個影像生成應用程式。

## 簡介

影像生成讓你能將自然語言提示轉換成圖片。在本課程中，我們使用 OpenAI 的 **`gpt-image`** 系列模型——這是目前在 **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** 與 OpenAI 平台上可用的最新影像模型。這些模型取代了較舊的 DALL·E 模型（DALL·E 2/3 為舊版）。

在整個課程中，我們使用一個虛構新創公司 **Edu4All**，該公司開發學習工具，團隊希望為作業和學習資料生成插畫。

## 學習目標

完成本課程後，你將能夠：

- 解釋什麼是影像生成以及它的應用領域。
- 理解 `gpt-image` 模型系列及其與舊版 DALL·E 模型的差異。
- 使用 Python（以及 TypeScript / .NET）建立影像生成應用程式。
- 編輯影像並使用元提示（metaprompts）套用安全防護。

## 什麼是影像生成？

影像生成模型可從文字提示創建圖片。現代模型如 `gpt-image` 採用 transformer + diffusion 技術：模型在訓練時學習文字與圖片的關聯，然後根據提示，逐步將隨機噪點“去噪”成符合描述的影像。

兩個知名的影像模型系列是：

- **`gpt-image` (OpenAI)** —— 本課程使用的現代模型。支援文字轉影像生成和影像編輯（帶遮罩的修補）。
- **Midjourney** —— 一個流行的第三方模型，有自己的服務及基於 Discord 的工作流程。

> 較舊的 OpenAI 影像模型——**DALL·E 2** 與 **DALL·E 3**——現已成為舊版。DALL·E 3 不再對新部署開放，而類似 `create_variation` 的功能僅存在於 DALL·E 2。新應用請使用 `gpt-image` 模型。

### 我應該使用哪個 `gpt-image` 模型？

**生命週期檢視，2026 年 12 月 11 日:** Python 和 TypeScript 範例現在使用 **`gpt-image-2.5-flare`**, 並採用下文所述的生成與編輯請求格式。Flare 是快速、適合日常使用的影像選項；我們使用中等品質，而非成本更高的最高設定。這次遷移移除了直接使用 OpenAI `gpt-image-2` 停用，但這並不 **保證截至 2027 年 6 月 11 日都不會遭到棄用**. Azure 和直接使用 OpenAI 的時程不同。

| 模型 | 備註 |
| --- | --- |
| **`gpt-image-2.5-flare`** | 新的範例選項。Azure 的一般時程表列出的版本 `2026-09-09`，正式上市，並將於 2027 年 9 月 9 日退役；其 Images API 參考資料列出的快照版本 `2026-09-08`。請確認確切的部署版本和 SKU，不要將這些日期視為可互換。Direct OpenAI 使用快照版本 `gpt-image-2.5-flare-2026-09-08`，在查閱的時程表中未公告停止服務日期；但這不代表有六個月的保證。 |
| `gpt-image-2` | 先前的範例選項。Azure 版本 `2026-04-21` 將於 2027 年 10 月 21 日退役。Direct OpenAI 已將其棄用，並將於 2027 年 2 月 10 日停止服務。 |
| `gpt-image-2.5-sunburst` | 時程表中的另一個 Azure 正式上市選項。本練習不需要使用；切換前請先評估其成本和品質。 |
| `gpt-image-1.5` | Azure 的退役日期為 2027 年 6 月 16 日，只比截止日期晚五天，並不代表不會被棄用。Direct OpenAI 已於 2026 年 12 月 1 日停止服務。 |
| `gpt-image-1-mini` | Azure 將於 2027 年 4 月 7 日退役；Direct OpenAI 已於 2026 年 12 月 1 日停止服務。這不是此時段的替代選項。 |
| `gpt-image-1` | Azure 預覽方案已於 2026 年 10 月 28 日退役。請勿部署。 |

Azure 文件記載 Flare 可透過 v1 的 [生成端點](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) 和 [編輯端點](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst)。兩者皆接受 `1024x1024`, `quality="medium"` 以及 `output_format="png"` 並傳回 base64 圖像資料。請勿傳送舊版 `response_format` 參數。該 [OpenAI 模型卡](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) 證實直接 OpenAI 快照支援生成、編輯和影像修補。

在佈建之前，請完成 [供應商生命週期審查](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)，包括新客戶的棄用日期、區域可用性與成本。API 格式是根據文件和離線測試進行檢查，而非透過即時映像部署。

**此審查期間的即時實驗室仍受阻.** 未找到 Flare 項目
在已檢查測試資源的區域目錄中，且未
部署任何影像模型。Direct OpenAI 的影像政策規定，最低退役
通知期為三個月，而非六個月。以下指示保留了生成與
編輯練習，供另行核准的部署使用；模擬 PNG 位元組
和 Foundry Local 文字生成都無法驗證此影像實驗室。

> **重要：** `gpt-image` 模型回傳的生成影像是 **base64** 格式（`b64_json`），而非 URL。你的程式碼需將 base64 字串解碼為位元組並儲存——沒有可下載的影像 URL。

## 設定

你可以使用 **Microsoft Foundry 的 Azure OpenAI**（`aoai-*` 範例）或 **OpenAI 平台**（`oai-*` 範例）來運行範例。

### 1. 建立並部署模型

針對 Azure，請選取一個 `gpt-image-2.5-flare` 部署，並先確認上述確切的版本、區域和生命週期。請參閱 [建立資源指南](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ，如果您尚未擁有相容的資源。若使用 OpenAI 直連，請確認您有權存取 `gpt-image-2.5-flare-2026-09-08`。圖片請求會產生費用；直接 OpenAI 指令碼會提出一次生成請求和一次編輯請求。

### 2. 配置你的 `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

請在 <strong>部署</strong> 頁面上找到這些值；該頁面位於您的資源所在的 [Foundry 入口網站](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)中。請將影像部署與 `AZURE_OPENAI_DEPLOYMENT`分開，其他課程會使用此項目處理文字。獨立的 Azure 指令碼和 TypeScript 應用程式仍會將舊變數作為現有純影像設定的備援。

若要直接使用 OpenAI，請設定 `OPENAI_API_KEY`。指令碼預設使用有日期標記的 Flare 快照；請設定 `OPENAI_IMAGE_MODEL` 僅在刻意選擇其他相容且經生命週期審查的影像模型時才設定。

### 3. 安裝函式庫

建立一個 `requirements.txt`：

```text
python-dotenv
openai
pillow
```

然後建立並啟動虛擬環境，並安裝：

```bash
python3 -m venv venv
source venv/bin/activate        # Windows：venv\Scripts\activate
pip install -r requirements.txt
```

## 建立應用程式

建立 `app.py`，內容如下。它將生成一張影像並儲存為 PNG。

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

以 `python app.py` 執行。結果會在 `images/` 下得到一個 PNG。

> 每次呼叫 `images.generate`，同一提示會產生不同影像——影像模型不接受 `temperature` 參數（那是文字生成的控制參數）。若要獲得多樣性，重複呼叫 API；若要減少多樣性，請使提示更具體。

## 編輯影像

`gpt-image` 模型可以 <strong>編輯</strong> 現有影像：提供影像，以及選擇性的 <strong>遮罩</strong> (用來標示要變更的區域)；並提供描述變更內容的提示。與生成相同，編輯結果會以 base64 格式傳回。遮罩必須是小於 4 MB 的 PNG，尺寸須與輸入影像相同，並使用透明像素標示要變更的區域。

請從課程目錄執行此範例，以使用休息室影像及相符的遮罩，並在 `images/`。它使用與生成範例相同的用戶端和部署。請使用 `images.edit`，而非已淘汰的 DALL-E `images.create_variation` 操作。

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
  <img src="../../../translated_images/zh-TW/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/zh-TW/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/zh-TW/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## 用元提示設定界限

生成影像後，你需要安全界限，避免應用生產出不安全或不符品牌形象的內容。<strong>元提示</strong> 是你加在使用者提示前的文字，用於限制模型輸出。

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

每張影像現在都在元提示設定的界限內生成。將此與 Microsoft Foundry 內建的內容過濾器結合，提供深度防護。

## 作業 - 讓學生們也能使用

Edu4All 的學生需要影像用於評量。建立一個應用程式，生成<strong>紀念碑</strong>（紀念碑由你決定）放在不同且有創意的情境中——例如，一個著名地標在夕陽下，一名孩童在旁觀賞。

自己嘗試，再比對參考解決方案：

- **Python (Azure) 解決方案:** 將您的成果與 [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) 應用程式:** 在 [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) 應用程式:** 請參閱 [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) 應用程式:** 探索 [影像生成專案](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) 筆記本:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) 仍沿用較舊的 SDK 路徑。其 Flare 請求契約與執行階段仍需要驗證；此遷移請使用 Python 或 TypeScript v1 範例。

若要進行引導式練習，請在筆記本所在的 [Python 資料夾](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` 適用於 Azure，或 `oai-assignment.ipynb` 適用於 OpenAI。

## 很棒！繼續學習

完成本課程後，請參考我們的 [生成式 AI 學習集合](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，持續提升你的生成式 AI 知識！

接著前往第 10 課繼續學習。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->