# Building Image Generation Applications

[![Building Image Generation Applications](../../../translated_images/en/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

There's more to LLMs than text generation. You can also generate images from text descriptions. Images as a modality are useful across MedTech, architecture, tourism, game development, marketing, and more. In this lesson we look at today's **GPT Image** models and build an image generation app.

## Introduction

Image generation lets you turn a natural-language prompt into a picture. In this lesson we work with the **`gpt-image`** family of models from OpenAI - the current generation of image models available on **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** and the OpenAI platform. These models replace the older DALL·E models (DALL·E 2/3 are legacy).

Throughout the lesson we use a fictitious startup, **Edu4All**, that builds learning tools. The team wants to generate illustrations for assignments and study materials.

## Learning goals

By the end of this lesson you'll be able to:

- Explain what image generation is and where it's useful.
- Understand the `gpt-image` model family and how it differs from the legacy DALL·E models.
- Build an image generation app in Python (and TypeScript / .NET).
- Edit images and apply safety guardrails with metaprompts.

## What is image generation?

Image generation models create images from a text prompt. Modern models such as `gpt-image` are built on transformer + diffusion techniques: the model learns the relationship between text and images during training, then, given a prompt, iteratively "denoises" random noise into an image that matches the description.

Two well-known families of image models are:

- **`gpt-image` (OpenAI)** - the current generation, used in this lesson. It supports text-to-image generation and image editing (inpainting with a mask).
- **Midjourney** - a popular third-party model with its own service and Discord-based workflow.

> Older OpenAI image models - **DALL·E 2** and **DALL·E 3** - are legacy. DALL·E 3 is no longer available for new deployments, and features like `create_variation` only existed in DALL·E 2. Use the `gpt-image` models for new applications.

### Which `gpt-image` model should I use?

**Lifecycle review, 11 December 2026:** The Python and TypeScript samples now use **`gpt-image-2.5-flare`**, with the generation and editing request formats described below. Flare is the fast, everyday image option; we use medium quality rather than the more expensive maximum setting. This migration removes the direct OpenAI `gpt-image-2` shutdown, but it does **not guarantee no deprecation through 11 June 2027**. Azure and direct OpenAI have different schedules.

| Model | Notes |
| --- | --- |
| **`gpt-image-2.5-flare`** | New sample choice. Azure's general schedule lists version `2026-09-09`, GA, retirement 9 September 2027; its Images API reference lists snapshot `2026-09-08`. Check the exact deployment version and SKU rather than treating those dates as interchangeable. Direct OpenAI uses snapshot `gpt-image-2.5-flare-2026-09-08`, with no announced shutdown in the checked schedule; that is not a six-month guarantee. |
| `gpt-image-2` | Previous sample choice. Azure version `2026-04-21` retires 21 October 2027. Direct OpenAI has deprecated it and shuts it down 10 February 2027. |
| `gpt-image-2.5-sunburst` | Another Azure GA option in the schedule. Not needed for this exercise; assess its cost and quality before switching. |
| `gpt-image-1.5` | Azure retirement 16 June 2027 gives only five days beyond the cutoff, not a non-deprecation guarantee. Direct OpenAI shut it down 1 December 2026. |
| `gpt-image-1-mini` | Azure retires 7 April 2027; direct OpenAI shut it down 1 December 2026. Not a replacement for this window. |
| `gpt-image-1` | Azure preview offer retired 28 October 2026. Do not deploy it. |

Azure documents Flare on the v1 [generation endpoint](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) and [editing endpoint](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). Both accept `1024x1024`, `quality="medium"` and `output_format="png"` and return base64 image data. Do not send the legacy `response_format` parameter. The [OpenAI model card](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) confirms generation, editing and inpainting for the direct OpenAI snapshot.

Before provisioning, complete the [provider lifecycle review](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), including new-customer deprecation dates, regional availability and cost. The API formats were checked against documentation and offline tests, not a live image deployment.

**The live lab remains blocked for this review window.** No Flare entry was
returned in the checked test resource's regional catalog, and no image model was
deployed. Direct OpenAI's image policy provides a three-month minimum retirement
notice, not six months. The instructions below preserve the generation and
editing exercise for a separately approved deployment; neither mock PNG bytes
nor Foundry Local text generation verifies this image lab.

> **Important:** `gpt-image` models return the generated image as **base64** (`b64_json`), not as a URL. Your code decodes the base64 string to bytes and saves it - there's no image URL to download.

## Setup

You can run the samples against **Azure OpenAI in Microsoft Foundry** (the `aoai-*` samples) or the **OpenAI platform** (the `oai-*` samples).

### 1. Create and deploy a model

For Azure, select a `gpt-image-2.5-flare` deployment after checking the exact version, region and lifecycle above. Use the [create a resource guide](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) if you do not already have a compatible resource. For direct OpenAI, confirm access to `gpt-image-2.5-flare-2026-09-08`. Image requests incur charges; the direct OpenAI script makes one generation request and one editing request.

### 2. Configure your `.env`

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

Find these values on the **Deployments** page of your resource in the [Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Keep the image deployment separate from `AZURE_OPENAI_DEPLOYMENT`, which other lessons use for text. The standalone Azure scripts and TypeScript app still accept the old variable as a fallback for existing image-only setups.

For direct OpenAI, set `OPENAI_API_KEY`. The script defaults to the dated Flare snapshot; set `OPENAI_IMAGE_MODEL` only when intentionally choosing another compatible, lifecycle-reviewed image model.

### 3. Install the libraries

Create a `requirements.txt`:

```text
python-dotenv
openai
pillow
```

Then create and activate a virtual environment and install:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Build the app

Create `app.py` with the following code. It generates an image and saves it as a PNG.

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

Run it with `python app.py`. You'll get a PNG saved under `images/`.

> Each call to `images.generate` produces a different image for the same prompt - image models don't take a `temperature` parameter (that's a text-generation control). To get variety, simply call the API again; to reduce variety, make your prompt more specific.

## Editing images

`gpt-image` models can **edit** an existing image: provide the image, an optional **mask** (which marks the area to change), and a prompt describing the change. Like generation, edits are returned as base64. A mask must be a PNG smaller than 4 MB, have the same dimensions as the input image, and use transparent pixels for the area to change.

Run this example from the lesson directory to use the lounge image and matching mask in `images/`. It uses the same client and deployment as the generation example. Use `images.edit`, not the retired DALL-E `images.create_variation` operation.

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
  <img src="../../../translated_images/en/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/en/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/en/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## Setting boundaries with metaprompts

Once you can generate images, you need guardrails so your app doesn't produce unsafe or off-brand content. A **metaprompt** is text you prepend to the user's prompt to constrain the model's output.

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

Every image is now generated within the boundaries set by the metaprompt. Combine this with the content filters built into Microsoft Foundry for defense in depth.

## Assignment - let's enable students

Edu4All students need images for their assessments. Build an app that generates images of **monuments** (which monuments is up to you) placed in different, creative contexts - for example, a famous landmark at sunset with a child looking on.

Try it yourself, then compare with the reference solutions:

- **Python (Azure) solution:** Compare your work with [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) app:** Explore the full generation example in [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) app:** See the direct OpenAI example in [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) app:** Explore [the image-generation project](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) notebook:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) retains its older SDK path. Its Flare request contract and runtime still need validation; use the Python or TypeScript v1 example for this migration.

For guided practice, work through the notebooks in [the Python folder](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` for Azure or `oai-assignment.ipynb` for OpenAI.

## Great work! Continue your learning

After completing this lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to keep leveling up your Generative AI knowledge!

Head to lesson 10 to keep learning.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->