# Dɛn Image Generation App

[![Dɛn Image Generation App](../../../translated_images/pcm/09-lesson-banner.906e408c741f4411.webp?WT.mc_id=academic-105485-koreyst)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM no no be only for text generation. You fit still generate images from text descriptions. Images as one modality dey useful for MedTech, architecture, tourism, game development, marketing, and plenty more. For dis lesson, we go look the **GPT Image** models wey dey available today, and build app wey dey generate images.

## Introduction

Image generation dey let you turn prompt wey you write for natural language to picture. For dis lesson, we go use the **`gpt-image`** family of models from OpenAI — the latest generation of image models wey dey available for **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** and the OpenAI platform. Dis models don replace the old DALL·E models (DALL·E 2/3 na old models).

For dis lesson, we go use one imaginary startup wey dem call **Edu4All**, wey dey build learning tools. The team wan generate illustrations for assignments and study materials.

## Wetin you go learn

By the time you finish dis lesson, you go fit:

- Explain wetin image generation be and where e dey useful.
- Understand the `gpt-image` model family and how e different from the old DALL·E models.
- Build app wey dey generate images with Python (and TypeScript / .NET).
- Edit images and use metaprompts set safety guardrails.

## Wetin be image generation?

Image generation models dey create images from text prompt. Modern models like `gpt-image` dem dey use transformer + diffusion techniques: during training, the model dey learn how text and images dey relate to each other. Then, when e get prompt, e dey gradually "denoise" random noise make am turn to image wey match the description.

Two popular families of image models na:

- **`gpt-image` (OpenAI)** — the latest generation, wey we dey use for dis lesson. E fit generate image from text and edit images (inpainting with mask).
- **Midjourney** — one popular model from another provider, with its own service and Discord-based workflow.

> The old OpenAI image models — **DALL·E 2** and **DALL·E 3** — na old models. DALL·E 3 no dey available again for new deployments, and features like `create_variation` na only DALL·E 2 get am. Use the `gpt-image` models for new applications.

### Which `gpt-image` model make I use?

**Lifecycle review, 11 December 2026:** The Python and TypeScript samples don dey use **`gpt-image-2.5-flare`**, with the generation and editing request formats we describe below. Flare na the fast, everyday image option; we dey use medium quality instead of the more expensive maximum setting. Dis migration remove the direct OpenAI `gpt-image-2` shutdown, but e no **guarantee say dem no go deprecate am before 11 June 2027**. Azure and direct OpenAI get different schedules.

| Model | Notes |
| --- | --- |
| **`gpt-image-2.5-flare`** | New sample choice. Azure general schedule list version `2026-09-09`, GA, retirement na 9 September 2027; the Images API reference list snapshot `2026-09-08`. Check the exact deployment version and SKU; no assume say the dates mean the same thing. Direct OpenAI dey use snapshot `gpt-image-2.5-flare-2026-09-08`, and the schedule we check no announce shutdown; but dat one no be six-month guarantee. |
| `gpt-image-2` | The previous sample choice. Azure version `2026-04-21` go retire on 21 October 2027. Direct OpenAI don deprecate am and go shut am down on 10 February 2027. |
| `gpt-image-2.5-sunburst` | Another Azure GA option for the schedule. You no need am for dis exercise; check the cost and quality before you switch. |
| `gpt-image-1.5` | Azure retirement on 16 June 2027 na only five days after the cutoff, so e no guarantee say dem no go deprecate am. Direct OpenAI shut am down on 1 December 2026. |
| `gpt-image-1-mini` | Azure go retire am on 7 April 2027; direct OpenAI shut am down on 1 December 2026. E no be replacement for dis time window. |
| `gpt-image-1` | Azure preview offer retire on 28 October 2026. No deploy am. |

Azure documentation show say Flare dey use the v1 [generation endpoint](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) and [editing endpoint](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). The two endpoints accept `1024x1024`, `quality="medium"` and `output_format="png"` return image data as base64. No send the old `response_format` parameter. The [OpenAI model card](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) confirm say the direct OpenAI snapshot fit generate images, edit images and do inpainting.

Before you provision am, complete the [provider lifecycle review](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), including dates wey new customers go face deprecation, regional availability and cost. We check the API formats against documentation and offline tests, no be live image deployment.

**The live lab still dey blocked for dis review window.** The regional catalog we check no return Flare entry for the test resource, and we no
deploy any image model. Direct OpenAI image policy provide minimum retirement
notice of three months, no be six months. The instructions below preserve the image generation and
editing exercise for deployment wey get separate approval; mock PNG bytes
and Foundry Local text generation no dey verify dis image lab.
Important

> **Important:** `gpt-image` models dey return the generated image as **base64** (`b64_json`), no be URL. Your code dey decode the base64 string to bytes and save am — no image URL dey for you to download.

## Setup

You fit run the samples with **Azure OpenAI for Microsoft Foundry** (the `aoai-*` samples) or the **OpenAI platform** (the `oai-*` samples).

### 1. Create and deploy model

For Azure, choose `gpt-image-2.5-flare` deployment after you don check the exact version, region and lifecycle wey we talk about above. Use the [create a resource guide](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) if you never get compatible resource. For direct OpenAI, confirm say you fit access `gpt-image-2.5-flare-2026-09-08`. Image requests dey cost money; the direct OpenAI script dey make one generation request and one editing request.

### 2. Configure your `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Find these values for the **Deployments** page of your resource for the [Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Keep the image deployment separate from `AZURE_OPENAI_DEPLOYMENT`, wey other lessons dey use for text. The standalone Azure scripts and TypeScript app still dey accept the old variable as fallback for existing image-only setups.

For direct OpenAI, set `OPENAI_API_KEY`. The script dey use the Flare snapshot wey get date by default; set `OPENAI_IMAGE_MODEL` only if you intentionally choose another compatible image model wey don pass lifecycle review.

### 3. Install the libraries

Create one `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Then create and activate virtual environment, and install:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Build the app

Create `app.py` with the code below. E dey generate image and save am as PNG.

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

Run am with `python app.py`. You go get PNG wey dem save inside `images/`.

> Each time you call `images.generate` e dey produce different image for the same prompt — image models no get `temperature` parameter (wey control text generation). To get variety, just call the API again; to reduce variety, make your prompt more specific.

## Editing images

`gpt-image` models fit **edit** image wey don already exist: provide the image, optional **mask** (wey mark the area to change), and prompt wey describe the change. Like generation, edits dey come back as base64. Mask must be PNG wey smaller than 4 MB, get the same dimensions as the input image, and use transparent pixels for the area wey you wan change.

Run dis example from the lesson directory to use the lounge image and matching mask wey dey inside `images/`. E dey use the same client and deployment as the image generation example. Use `images.edit`, no be the DALL-E `images.create_variation` operation wey don retire.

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
  <img src="../../../translated_images/pcm/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/pcm/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/pcm/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Set boundaries with metaprompts

Once you fit generate images, you need guardrails so your app no go produce unsafe content or content wey no match your brand. A **metaprompt** na text wey you add before the user's prompt to limit the model output.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# pass `prompt` to client.images.generate(...)
```

Now every image dey generated inside the boundaries wey the metaprompt set. Join am with the content filters wey Microsoft Foundry get built-in for deeper protection.

## Assignment — make we enable students

Edu4All students need images for their assessments. Build app wey dey generate images of **monuments** (na you go choose the monuments) wey dey different creative settings — for example, famous landmark for sunset as one child dey look am.

Try am by yourself, then compare your work with the reference solutions:

- **Python (Azure) solution:** Compare your work with [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) app:** See the full generation example inside [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) app:** See the direct OpenAI example inside [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) app:** Explore [the image-generation project](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) notebook:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) still dey use the old SDK path. The Flare request contract and runtime still need validation; use the Python or TypeScript v1 example for dis migration.

For guided practice, work through the notebooks inside [the Python folder](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` for Azure or `oai-assignment.ipynb` for OpenAI.

## Good work! Continue your learning

After you finish dis lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to keep improving your Generative AI knowledge!

Go to lesson 10 to continue learning.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->