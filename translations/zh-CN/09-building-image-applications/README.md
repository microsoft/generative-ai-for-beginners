# 构建图像生成应用

[![构建图像生成应用](../../../translated_images/zh-CN/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

大型语言模型不仅仅用于文本生成。你还可以根据文本描述生成图像。图像作为一种模态，在医疗技术、建筑、旅游、游戏开发、营销等领域非常有用。本课我们将了解当今的<strong>GPT图像</strong>模型，并构建一个图像生成应用。

## 介绍

图像生成可以将自然语言提示转换为图片。本课使用OpenAI的**`gpt-image`**系列模型——这是现阶段在**[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)**和OpenAI平台上可用的最新一代图像模型。这些模型取代了旧的DALL·E模型（DALL·E 2/3属于遗留模型）。

在整个课程中，我们使用一个虚构的初创公司<strong>Edu4All</strong>，该公司开发学习工具。团队希望为作业和学习资料生成插图。

## 学习目标

本课结束时，你将能够：

- 解释什么是图像生成及其应用场景。
- 理解`gpt-image`模型系列及其与遗留DALL·E模型的区别。
- 使用Python（以及TypeScript / .NET）构建图像生成应用。
- 使用元提示编辑图像并应用安全防护措施。

## 什么是图像生成？

图像生成模型根据文本提示创建图像。现代模型如`gpt-image`基于Transformer+扩散技术：模型在训练中学习文本与图像的关系，然后根据提示，迭代地将随机噪声“去噪”成符合描述的图片。

两个知名的图像模型系列是：

- **`gpt-image`（OpenAI）** - 当前一代，用于本课。支持文本生成图像和图像编辑（带掩码的修补）。
- **Midjourney** - 一个流行的第三方模型，拥有自己的服务和基于Discord的工作流程。

> 旧的OpenAI图像模型——<strong>DALL·E 2</strong>和<strong>DALL·E 3</strong>——已是遗留模型。DALL·E 3不再对新部署开放，`create_variation`等功能仅存在于DALL·E 2。新应用请使用`gpt-image`模型。

### 我应该使用哪款`gpt-image`模型？

**生命周期审查，2026年12月11日:** Python 和 TypeScript 示例现在使用 **`gpt-image-2.5-flare`**, 以及下文所述的生成和编辑请求格式。Flare 是快速、日常使用的图像选项；我们采用中等质量，而非成本更高的最高设置。此次迁移取消了直接 OpenAI `gpt-image-2` 停用，但它确实 **不保证截至 2027 年 6 月 11 日不会弃用**. Azure 和直接 OpenAI 的时间安排不同。

| 模型 | 备注 |
| --- | --- |
| **`gpt-image-2.5-flare`** | 新示例选项。Azure 的常规时间表列出了版本 `2026-09-09`，该版本已正式发布，退役日期为 2027 年 9 月 9 日；其 Images API 参考文档列出的快照为 `2026-09-08`。请核实确切的部署版本和 SKU，不要将这些日期视为可以互换。直接使用 OpenAI 时采用快照 `gpt-image-2.5-flare-2026-09-08`，经核查的时间表中没有公布停用日期；这并不意味着有六个月的保证。 |
| `gpt-image-2` | 之前的示例选项。Azure 版本 `2026-04-21` 将于 2027 年 10 月 21 日退役。直接使用 OpenAI 时，该版本已弃用，并将于 2027 年 2 月 10 日停用。 |
| `gpt-image-2.5-sunburst` | 时间表中的另一个 Azure 正式发布选项。本练习不需要此选项；切换前请评估其成本和质量。 |
| `gpt-image-1.5` | Azure 将于 2027 年 6 月 16 日退役，仅比截止日期晚五天，并不保证不会弃用。直接使用 OpenAI 时，该版本已于 2026 年 12 月 1 日停用。 |
| `gpt-image-1-mini` | Azure 将于 2027 年 4 月 7 日退役；直接使用 OpenAI 时，该版本已于 2026 年 12 月 1 日停用。不能作为此时间窗口的替代方案。 |
| `gpt-image-1` | Azure 预览版产品已于 2026 年 10 月 28 日退役。请勿部署。 |

Azure 文档说明 Flare 在 v1 [生成端点](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) 和 [编辑端点](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst)。两者均接受 `1024x1024`, `quality="medium"` 和 `output_format="png"` 并返回 base64 图像数据。不要发送旧版 `response_format` 参数。该 [OpenAI 模型卡](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) 确认直接 OpenAI 快照支持生成、编辑和图像修复。

在进行配置之前，请完成 [提供商生命周期审查](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review)，包括新客户弃用日期、区域可用性和成本。API 格式已根据文档和离线测试进行核对，并未进行实时镜像部署。

**在本次评审窗口期间，实时实验仍受阻.** 未找到 Flare 条目
在已检查的测试资源的区域目录中，且未
部署任何图像模型。OpenAI 的图像政策规定，最低退役
通知期限为三个月，而非六个月。以下说明保留了生成和
编辑练习，供单独批准的部署使用；模拟 PNG 字节
和 Foundry Local 文本生成都无法验证此图像实验。

> **重要提示：** `gpt-image`模型以<strong>base64</strong>（`b64_json`）形式返回生成的图像，而不是URL。你的代码需要解码base64字符串成字节并保存——没有图像的下载链接。

## 设置

你可以使用<strong>Microsoft Foundry中的Azure OpenAI</strong>（`aoai-*`样例）或<strong>OpenAI平台</strong>（`oai-*`样例）运行示例。

### 1. 创建并部署模型

对于 Azure，请选择一个 `gpt-image-2.5-flare` 部署，并先确认上方列出的确切版本、区域和生命周期。请使用 [创建资源指南](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) （如果您尚无兼容资源）。对于 OpenAI 直连，请确认您有权访问 `gpt-image-2.5-flare-2026-09-08`。图像请求会产生费用；OpenAI 直连脚本会发出一次生成请求和一次编辑请求。

### 2. 配置你的`.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

在 <strong>部署</strong> 你的资源页面上（位于 [Foundry 门户](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)中）查找这些值。将图像部署与 `AZURE_OPENAI_DEPLOYMENT`，其他课程会将其用于文本。独立的 Azure 脚本和 TypeScript 应用仍会将旧变量用作现有纯图像配置的备用选项。

对于直接使用 OpenAI，请设置 `OPENAI_API_KEY`。 `OPENAI_IMAGE_MODEL` 仅在有意选择另一个兼容且经过生命周期审查的图像模型时才设置。

### 3. 安装库

创建`requirements.txt`：

```text
python-dotenv
openai
pillow
```

然后创建并激活虚拟环境，安装：

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 构建应用

创建`app.py`，代码如下。它生成图像并保存为PNG文件。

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

使用`python app.py`运行，你将在`images/`目录下得到PNG文件。

> 每次调用`images.generate`即使使用相同提示也会生成不同图像——图像模型没有文本生成的`temperature`参数。想要多样化只需再次调用API；想减少变异，请更加具体地描述提示。

## 编辑图像

`gpt-image` 模型可以 <strong>编辑</strong> 现有图像：提供图像，以及可选的 <strong>蒙版</strong> (用于标记要更改的区域)，以及描述所需更改的提示。与生成一样，编辑结果以 base64 格式返回。蒙版必须是小于 4 MB 的 PNG，尺寸与输入图像相同，并使用透明像素标记要更改的区域。

从课程目录运行此示例，以在 `images/`。它使用与生成示例相同的客户端和部署。使用 `images.edit`，而不是已弃用的 DALL-E `images.create_variation` 操作。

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
  <img src="../../../translated_images/zh-CN/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/zh-CN/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/zh-CN/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## 用元提示设定边界

一旦能生成图像，你需要设定防护措施，防止应用产生不安全或不符合品牌调性的内容。<strong>元提示</strong>是预先添加到用户提示前的文本，用以限制模型的输出。

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# 将 `prompt` 传递给 client.images.generate(...)
```

现在每张图像都在元提示设定的边界内生成。结合微软Foundry内置内容过滤，可实现多层防护。

## 练习 - 让学生参与进来

Edu4All的学生需要图像来配合评估。构建一个应用，生成<strong>纪念碑</strong>的图像（纪念碑由你选择），置于不同的、有创意的场景中——例如，一处著名地标在日落时分，有一名儿童在注视。

试试自己实现，然后比对参考方案：

- **Python (Azure) 解决方案:** 将你的成果与 [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) 应用:** 探索完整生成示例，参见 [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) 应用:** 查看直接使用 OpenAI 的示例，参见 [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) 应用:** 探索 [图像生成项目](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) 笔记本:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) 仍沿用旧版 SDK 路径。其 Flare 请求契约和运行时仍需验证；对于此次迁移，请使用 Python 或 TypeScript v1 示例。

如需进行引导式练习，请完成 [Python 文件夹](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` 适用于 Azure，或 `oai-assignment.ipynb` 适用于 OpenAI。

## 很棒！继续学习

完成本课后，浏览我们的[生成式AI学习合集](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst)，不断提升你的生成式AI技能！

赶快进入第10课继续学习吧。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->