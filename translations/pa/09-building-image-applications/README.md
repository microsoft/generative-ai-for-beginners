# ਇਮেজ ਬਣਾਉਣ ਵਾਲੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣਾ

[![ਇਮेज ਬਣਾਉਣ ਵਾਲੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ](../../../translated_images/pa/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLMs ਵਿੱਚ ਸਿਰਫ਼ ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਹੀ ਨਹੀਂ ਹੁੰਦਾ। ਤੁਸੀਂ ਟੈਕਸਟ ਵੇਰਵਿਆਂ ਤੋਂ ਤਸਵੀਰਾਂ ਵੀ ਤਿਆਰ ਕਰ ਸਕਦੇ ਹੋ। ਤਸਵੀਰਾਂ ਵੱਖ-ਵੱਖ ਮੋਡੈਲਿਟੀ ਵਜੋਂ MedTech, ਆਰਕੀਟੈਕਚਰ, ਟੂਰਿਜ਼ਮ, ਗੇਮ ਵਿਕਾਸ, ਮਾਰਕੀਟਿੰਗ ਅਤੇ ਹੋਰ ਖੇਤਰਾਂ ਵਿੱਚ ਲਾਭਦਾਇਕ ਹਨ। ਇਸ ਪਾਠ ਵਿੱਚ ਅਸੀਂ ਅੱਜ ਦੇ **GPT Image** ਮਾਡਲਾਂ ਨੂੰ ਦੇਖਦੇ ਹਾਂ ਅਤੇ ਇੱਕ ਤਸਵੀਰ ਬਣਾਉਣ ਵਾਲੀ ਐਪ ਬਣਾਉਂਦੇ ਹਾਂ।

## ਜਾਣ ਪਛਾਣ

ਤਸਵੀਰ ਬਣਾਉਣ ਨਾਲ ਤੁਸੀਂ ਕੁਦਰਤੀ-ਭਾਸ਼ਾ ਪ੍ਰੰਪਟ ਨੂੰ ਇੱਕ ਤਸਵੀਰ ਵਿੱਚ ਬਦਲ ਸਕਦੇ ਹੋ। ਇਸ ਪਾਠ ਵਿੱਚ ਅਸੀਂ OpenAI ਤੋਂ **`gpt-image`** ਮਾਡਲ ਪਰਿਵਾਰ ਨਾਲ ਕੰਮ ਕਰਦੇ ਹਾਂ - ਜੋ **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** ਅਤੇ OpenAI ਪਲੇਟਫਾਰਮ ਉੱਤੇ ਉਪਲਬਧ ਮੌਜੂਦਾ ਜਨਰੇਸ਼ਨ ਦੇ ਤਸਵੀਰ ਮਾਡਲ ਹਨ। ਇਹ ਮਾਡਲ ਪੁਰਾਣੇ DALL·E ਮਾਡਲਾਂ (DALL·E 2/3 ਲੈਗੇਸੀ ਹਨ) ਨੂੰ ਬਦਲਦੇ ਹਨ।

ਪੂਰੇ ਪਾਠ ਵੱਖਰੇ ਸਾਡਾ ਕਲਪਨਾਤਮਕ ਸਟਾਰਟਅਪ, **Edu4All**, ਵਰਤਦੇ ਹਾਂ ਜੋ ਸਿੱਖਣ ਦੇ ਸਾਧਨ ਬਣਾਉਂਦਾ ਹੈ। ਟੀਮ ਅਸਾਈਨਮੈਂਟਾਂ ਅਤੇ ਅਧਿਐਨ ਸਾਮਗਰੀ ਲਈ ਚਿੱਤਰ ਬਣਾਉਣਾ ਚਾਹੁੰਦੀ ਹੈ।

## ਸਿੱਖਣ ਦੇ ਲਕੜੀ

ਇਸ ਪਾਠ ਦੇ ਅੰਤ ਤੱਕ ਤੁਸੀਂ ਸਕੋਗੇ:

- ਸਮਝਾਓ ਕਿ ਤਸਵੀਰ ਬਣਾਉਣ ਕੀ ਹੈ ਅਤੇ ਇਹ ਕਿੱਥੇ ਲਾਭਦਾਇਕ ਹੈ।
- `gpt-image` ਮਾਡਲ ਪਰਿਵਾਰ ਬਾਰੇ ਸਮਝੋ ਅਤੇ ਇਹ ਲੈਗੇਸੀ DALL·E ਮਾਡਲਾਂ ਨਾਲ ਕਿਵੇਂ ਵੱਖਰਾ ਹੈ।
- Python (ਅਤੇ TypeScript / .NET) ਵਿੱਚ ਤਸਵੀਰ ਬਣਾਉਣ ਵਾਲੀ ਐਪ ਬਣਾਓ।
- ਤਸਵੀਰਾਂ ਨੂੰ ਸੰਪਾਦਿਤ ਕਰੋ ਅਤੇ ਮੈਟਾਪ੍ਰੰਪਟਸ ਨਾਲ ਸੁਰੱਖਿਆ ਦੀਆਂ ਰੇਖਾਵਾਂ ਲਗਾਓ।

## ਤਸਵੀਰ ਬਣਾਉਣ ਕੀ ਹੈ?

ਤਸਵੀਰ ਬਣਾਉਣ ਵਾਲੇ ਮਾਡਲ ਟੈਕਸਟ ਪ੍ਰੰਪਟ ਤੋਂ ਤਸਵੀਰ ਬਣਾਉਂਦੇ ਹਨ। ਆਧੁਨਿਕ ਮਾਡਲ ਜਿਵੇਂ ਕਿ `gpt-image` ਟ੍ਰਾਂਸਫਾਰਮਰ + ਡਿਫਿਊਜ਼ਨ ਤਕਨਾਲੋਜੀ ਉੱਤੇ ਆਧਾਰਿਤ ਹਨ: ਮਾਡਲ ਟੈਕਸਟ ਅਤੇ ਤਸਵੀਰਾਂ ਵਿਚਕਾਰ ਸਬੰਧ ਸਿੱਖਦਾ ਹੈ, ਫਿਰ ਪ੍ਰੰਪਟ ਦੇਣ ਤੇ ਕ੍ਰਮਵਾਰ "ਡਿਨੋਇਜ਼" ਕਰ ਕੇ ਰੈਂਡਮ ਸ਼ੋਰ ਨੂੰ ਤਸਵੀਰ ਵਿੱਚ ਬਦਲਦਾ ਹੈ ਜੋ ਵੇਰਵੇ ਨੂੰ ਮਿਲਦੀ ਹੈ।

ਦੋ ਪ੍ਰਸਿੱਧ ਤਸਵੀਰ ਮਾਡਲ ਪਰਿਵਾਰ ਹਨ:

- **`gpt-image` (OpenAI)** - ਮੌਜੂਦਾ ਜਨਰੇਸ਼ਨ, ਜਿਸ ਦਾ ਇਸ ਪਾਠ ਵਿੱਚ ਇਸਤੇਮਾਲ ਹੋਇਆ। ਇਹ ਟੈਕਸਟ-ਟੂ-ਇਮੀਜ ਜਨਰੇਸ਼ਨ ਅਤੇ ਤਸਵੀਰ ਸੰਪਾਦਨ (ਮਾਸਕ ਨਾਲ ਇੰਪੇਂਟਿੰਗ) ਨੂੰ ਸਹਾਇਤਾ ਦਿੰਦਾ ਹੈ।
- **Midjourney** - ਇੱਕ ਪ੍ਰਸਿੱਧ ਤੀਸਰੇ-ਪੱਖੀ ਮਾਡਲ ਜਿਸ ਦੀ ਆਪਣੀ ਸੇਵਾ ਅਤੇ Discord ਨਾਲ ਕੰਮ ਕਰਨ ਦਾ ਤਰੀਕਾ ਹੈ।

> ਪੁਰਾਣੇ OpenAI ਤਸਵੀਰ ਮਾਡਲ - **DALL·E 2** ਅਤੇ **DALL·E 3** - ਲੈਗੇਸੀ ਹਨ। DALL·E 3 ਹੁਣ ਨਵੀਆਂ ਡਿਪਲੋਇਮੈਂਟਸ ਲਈ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤੇ `create_variation` ਵਰਗੀਆਂ ਖੂਬੀਆਂ ਸਿਰਫ਼ DALL·E 2 ਵਿੱਚ ਸੀ। ਨਵੀਂਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ `gpt-image` ਮਾਡਲ ਵਰਤੋ।

### ਕਿਹੜਾ `gpt-image` ਮਾਡਲ ਮੈਂ ਵਰਤਾਂ?

**ਜੀਵਨ-ਚੱਕਰ ਸਮੀਖਿਆ, 11 ਦਸੰਬਰ 2026:** Python ਅਤੇ TypeScript ਦੇ ਨਮੂਨੇ ਹੁਣ ਵਰਤਦੇ ਹਨ **`gpt-image-2.5-flare`**, ਹੇਠਾਂ ਦੱਸੇ ਜਨਰੇਸ਼ਨ ਅਤੇ ਸੰਪਾਦਨ ਬੇਨਤੀ ਫਾਰਮੈਟਾਂ ਨਾਲ। Flare ਤੇਜ਼, ਰੋਜ਼ਾਨਾ ਵਰਤੋਂ ਲਈ ਚਿੱਤਰ ਵਿਕਲਪ ਹੈ; ਅਸੀਂ ਵਧੇਰੇ ਮਹਿੰਗੀ ਅਧਿਕਤਮ ਸੈਟਿੰਗ ਦੀ ਬਜਾਏ ਮੱਧਮ ਗੁਣਵੱਤਾ ਵਰਤਦੇ ਹਾਂ। ਇਹ ਮਾਈਗ੍ਰੇਸ਼ਨ ਸਿੱਧੇ OpenAI `gpt-image-2` ਨੂੰ ਬੰਦ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਹਟਾਉਂਦੀ ਹੈ, ਪਰ ਇਹ ਕਰਦੀ ਹੈ **11 ਜੂਨ 2027 ਤੱਕ ਅਪ੍ਰਚਲਿਤ ਨਾ ਹੋਣ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ ਦਿੰਦੀ**. Azure ਅਤੇ ਸਿੱਧੇ OpenAI ਦੇ ਕਾਰਜਕ੍ਰਮ ਵੱਖਰੇ ਹਨ।

| ਮਾਡਲ | ਨੋਟਸ |
| --- | --- |
| **`gpt-image-2.5-flare`** | ਨਵੀਂ ਨਮੂਨਾ ਚੋਣ। Azure ਦੇ ਆਮ ਸ਼ਡਿਊਲ ਵਿੱਚ ਵਰਜਨ `2026-09-09`, GA, ਦੀ ਸੇਵਾ-ਸਮਾਪਤੀ 9 ਸਤੰਬਰ 2027 ਨੂੰ; ਇਸਦੇ Images API ਹਵਾਲੇ ਵਿੱਚ ਸਨੈਪਸ਼ਾਟ `2026-09-08`. ਇਨ੍ਹਾਂ ਤਾਰੀਖਾਂ ਨੂੰ ਇੱਕੋ ਜਿਹਾ ਸਮਝਣ ਦੀ ਬਜਾਇ ਤੈਨਾਤੀ ਦਾ ਸਹੀ ਵਰਜਨ ਅਤੇ SKU ਜਾਂਚੋ। Direct OpenAI ਸਨੈਪਸ਼ਾਟ ਵਰਤਦਾ ਹੈ `gpt-image-2.5-flare-2026-09-08`, ਜਾਂਚੇ ਗਏ ਸ਼ਡਿਊਲ ਵਿੱਚ ਬੰਦ ਹੋਣ ਦੀ ਕੋਈ ਘੋਸ਼ਣਾ ਨਹੀਂ; ਇਹ ਛੇ ਮਹੀਨਿਆਂ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ ਹੈ। |
| `gpt-image-2` | ਪਿਛਲੀ ਨਮੂਨਾ ਚੋਣ। Azure ਵਰਜਨ `2026-04-21` 21 ਅਕਤੂਬਰ 2027 ਨੂੰ ਸੇਵਾ ਤੋਂ ਹਟਾਇਆ ਜਾਵੇਗਾ। Direct OpenAI ਨੇ ਇਸਨੂੰ ਬਰਤਰਫ਼ ਕਰ ਦਿੱਤਾ ਹੈ ਅਤੇ 10 ਫ਼ਰਵਰੀ 2027 ਨੂੰ ਬੰਦ ਕਰ ਦੇਵੇਗਾ। |
| `gpt-image-2.5-sunburst` | ਸ਼ਡਿਊਲ ਵਿੱਚ Azure ਦਾ ਇੱਕ ਹੋਰ GA ਵਿਕਲਪ। ਇਸ ਅਭਿਆਸ ਲਈ ਲੋੜੀਂਦਾ ਨਹੀਂ; ਬਦਲਣ ਤੋਂ ਪਹਿਲਾਂ ਇਸਦੀ ਲਾਗਤ ਅਤੇ ਗੁਣਵੱਤਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ। |
| `gpt-image-1.5` | Azure ਵਿੱਚ 16 ਜੂਨ 2027 ਦੀ ਸੇਵਾ-ਸਮਾਪਤੀ ਕਟਆਫ਼ ਤੋਂ ਸਿਰਫ਼ ਪੰਜ ਦਿਨ ਅੱਗੇ ਹੈ, ਬਰਤਰਫ਼ ਨਾ ਹੋਣ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ। Direct OpenAI ਨੇ ਇਸਨੂੰ 1 ਦਸੰਬਰ 2026 ਨੂੰ ਬੰਦ ਕਰ ਦਿੱਤਾ। |
| `gpt-image-1-mini` | Azure ਇਸਨੂੰ 7 ਅਪ੍ਰੈਲ 2027 ਨੂੰ ਸੇਵਾ ਤੋਂ ਹਟਾਏਗਾ; Direct OpenAI ਨੇ ਇਸਨੂੰ 1 ਦਸੰਬਰ 2026 ਨੂੰ ਬੰਦ ਕਰ ਦਿੱਤਾ। ਇਸ ਮਿਆਦ ਲਈ ਬਦਲ ਵਜੋਂ ਢੁੱਕਵਾਂ ਨਹੀਂ। |
| `gpt-image-1` | Azure ਦੀ ਪ੍ਰੀਵਿਊ ਪੇਸ਼ਕਸ਼ 28 ਅਕਤੂਬਰ 2026 ਨੂੰ ਸੇਵਾ ਤੋਂ ਹਟਾਈ ਗਈ। ਇਸਨੂੰ ਤੈਨਾਤ ਨਾ ਕਰੋ। |

Azure v1 ਉੱਤੇ Flare ਨੂੰ ਦਸਤਾਵੇਜ਼ਬੱਧ ਕਰਦਾ ਹੈ [ਜਨਰੇਸ਼ਨ ਐਂਡਪੌਇੰਟ](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) ਅਤੇ [ਸੰਪਾਦਨ ਐਂਡਪੌਇੰਟ](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst). ਦੋਵੇਂ ਸਵੀਕਾਰ ਕਰਦੇ ਹਨ `1024x1024`, `quality="medium"` ਅਤੇ `output_format="png"` ਅਤੇ base64 ਚਿੱਤਰ ਡਾਟਾ ਵਾਪਸ ਕਰਦੇ ਹਨ। ਪੁਰਾਣਾ ਨਾ ਭੇਜੋ `response_format` ਪੈਰਾਮੀਟਰ। ਇਹ [OpenAI ਮਾਡਲ ਕਾਰਡ](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) ਸਿੱਧੇ OpenAI ਸਨੈਪਸ਼ਾਟ ਲਈ ਜਨਰੇਸ਼ਨ, ਸੰਪਾਦਨ ਅਤੇ ਇਨਪੇਂਟਿੰਗ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ।

ਪ੍ਰੋਵਿਜ਼ਨਿੰਗ ਤੋਂ ਪਹਿਲਾਂ, ਇਹ ਪੂਰਾ ਕਰੋ [ਪ੍ਰਦਾਤਾ ਦੇ ਜੀਵਨ-ਚੱਕਰ ਦੀ ਸਮੀਖਿਆ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), ਜਿਸ ਵਿੱਚ ਨਵੇਂ ਗਾਹਕਾਂ ਲਈ ਬੰਦ ਕੀਤੇ ਜਾਣ ਦੀਆਂ ਤਾਰੀਖਾਂ, ਖੇਤਰੀ ਉਪਲਬਧਤਾ ਅਤੇ ਲਾਗਤ ਸ਼ਾਮਲ ਹਨ। API ਫਾਰਮੈਟਾਂ ਦੀ ਜਾਂਚ ਦਸਤਾਵੇਜ਼ਾਂ ਅਤੇ ਔਫਲਾਈਨ ਟੈਸਟਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਕੀਤੀ ਗਈ ਸੀ, ਨਾ ਕਿ ਲਾਈਵ ਇਮੇਜ ਡਿਪਲੌਇਮੈਂਟ ਵਿੱਚ।

**ਇਸ ਸਮੀਖਿਆ ਮਿਆਦ ਦੌਰਾਨ ਲਾਈਵ ਲੈਬ ਹਾਲੇ ਵੀ ਰੁਕੀ ਹੋਈ ਹੈ.** ਕੋਈ Flare ਐਂਟਰੀ
ਜਾਂਚੇ ਗਏ ਟੈਸਟ ਸਰੋਤ ਦੇ ਖੇਤਰੀ ਕੈਟਾਲੌਗ ਵਿੱਚ ਨਹੀਂ ਮਿਲੀ, ਅਤੇ ਕੋਈ ਇਮੇਜ ਮਾਡਲ
ਤੈਨਾਤ ਨਹੀਂ ਕੀਤਾ ਗਿਆ। Direct OpenAI ਦੀ ਇਮੇਜ ਨੀਤੀ ਵਿੱਚ ਰਿਟਾਇਰਮੈਂਟ ਲਈ ਘੱਟੋ-ਘੱਟ ਤਿੰਨ ਮਹੀਨਿਆਂ ਦਾ
ਨੋਟਿਸ ਦਿੱਤਾ ਗਿਆ ਹੈ, ਛੇ ਮਹੀਨਿਆਂ ਦਾ ਨਹੀਂ। ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਹਦਾਇਤਾਂ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਤੈਨਾਤੀ ਲਈ ਜਨਰੇਸ਼ਨ ਅਤੇ
ਸੰਪਾਦਨ ਅਭਿਆਸ ਨੂੰ ਕਾਇਮ ਰੱਖਦੀਆਂ ਹਨ; ਨਾ ਤਾਂ ਨਕਲੀ PNG ਬਾਈਟਾਂ
ਅਤੇ ਨਾ ਹੀ Foundry Local ਟੈਕਸਟ ਜਨਰੇਸ਼ਨ ਇਸ ਇਮੇਜ ਲੈਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦੇ ਹਨ।

> **ਮਹੱਤਵਪੂਰਣ:** `gpt-image` ਮਾਡਲ ਜਨਰੇਟ ਕੀਤੀ ਗਈ ਤਸਵੀਰ ਨੂੰ **base64** (`b64_json`) ਵੱਜੋਂ ਵਾਪਸ ਕਰਦੇ ਹਨ, URL ਵਜੋਂ ਨਹੀਂ। ਤੁਹਾਡਾ ਕੋਡ base64 ਸਤਰ ਨੂੰ ਬਾਈਟਸ ਵਿਚ ਡੀਕੋਡ ਕਰਕੇ ਸੇਵ ਕਰਦਾ ਹੈ - ਡਾਊਨਲੋਡ ਕਰਨ ਲਈ ਕੋਈ ਤਸਵੀਰ URL ਨਹੀਂ ਹੁੰਦਾ।

## ਸੈਟਅਪ

ਤੁਸੀਂ ਸੈਂਪਲਾਂ ਨੂੰ **Microsoft Foundry ਵਿੱਚ Azure OpenAI** (ਜਿਸ ਵਿੱਚ `aoai-*` ਸੈਂਪਲ ਹਨ) ਜਾਂ **OpenAI ਪਲੇਟਫਾਰਮ** (ਜਿਸ ਵਿੱਚ `oai-*` ਸੈਂਪਲ ਹਨ) ਉੱਤੇ ਚਲਾ ਸਕਦੇ ਹੋ।

### 1. ਇੱਕ ਮਾਡਲ ਬਣਾਓ ਅਤੇ ਡਿਪਲੋਇ ਕਰੋ

Azure ਲਈ, ਇੱਕ ਚੁਣੋ `gpt-image-2.5-flare` ਉੱਪਰ ਦਿੱਤੇ ਸਹੀ ਵਰਜਨ, ਖੇਤਰ ਅਤੇ ਜੀਵਨ-ਚੱਕਰ ਦੀ ਜਾਂਚ ਕਰਨ ਤੋਂ ਬਾਅਦ। ਵਰਤੋ [ਸਰੋਤ ਬਣਾਉਣ ਲਈ ਗਾਈਡ](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ਜੇ ਤੁਹਾਡੇ ਕੋਲ ਪਹਿਲਾਂ ਤੋਂ ਅਨੁਕੂਲ ਸਰੋਤ ਨਹੀਂ ਹੈ। ਸਿੱਧੇ OpenAI ਲਈ, ਪਹੁੰਚ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ `gpt-image-2.5-flare-2026-09-08`. ਚਿੱਤਰ ਸੰਬੰਧੀ ਬੇਨਤੀਆਂ ਲਈ ਖਰਚਾ ਲੱਗਦਾ ਹੈ; ਸਿੱਧੀ OpenAI ਸਕ੍ਰਿਪਟ ਇੱਕ ਜਨਰੇਸ਼ਨ ਬੇਨਤੀ ਅਤੇ ਇੱਕ ਸੰਪਾਦਨ ਬੇਨਤੀ ਕਰਦੀ ਹੈ।

### 2. ਆਪਣਾ `.env` ਕਾਂਫਿਗਰ ਕਰੋ

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

ਇਹ ਮੁੱਲ **ਡਿਪਲੌਇਮੈਂਟਸ** ਪੰਨੇ 'ਤੇ ਲੱਭੋ, ਆਪਣੇ ਸਰੋਤ ਦੇ [Foundry ਪੋਰਟਲ](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)ਵਿੱਚ। ਚਿੱਤਰ ਡਿਪਲੌਇਮੈਂਟ ਨੂੰ `AZURE_OPENAI_DEPLOYMENT`ਤੋਂ ਵੱਖ ਰੱਖੋ, ਜਿਸਨੂੰ ਹੋਰ ਪਾਠ ਟੈਕਸਟ ਲਈ ਵਰਤਦੇ ਹਨ। ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਚੱਲਣ ਵਾਲੀਆਂ Azure ਸਕ੍ਰਿਪਟਾਂ ਅਤੇ TypeScript ਐਪ ਮੌਜੂਦਾ ਸਿਰਫ਼-ਚਿੱਤਰ ਸੈੱਟਅੱਪਾਂ ਲਈ ਪੁਰਾਣੇ ਵੇਰੀਏਬਲ ਨੂੰ ਫਾਲਬੈਕ ਵਜੋਂ ਹਾਲੇ ਵੀ ਸਵੀਕਾਰ ਕਰਦੇ ਹਨ।

ਸਿੱਧੇ OpenAI ਲਈ, ਸੈੱਟ ਕਰੋ `OPENAI_API_KEY`. ਸਕ੍ਰਿਪਟ ਮੂਲ ਰੂਪ ਵਿੱਚ ਮਿਤੀ ਵਾਲੇ Flare ਸਨੈਪਸ਼ਾਟ ਨੂੰ ਵਰਤਦੀ ਹੈ; ਸੈੱਟ ਕਰੋ `OPENAI_IMAGE_MODEL` ਸਿਰਫ਼ ਉਦੋਂ ਜਦੋਂ ਜਾਣ-ਬੁੱਝ ਕੇ ਕੋਈ ਹੋਰ ਅਨੁਕੂਲ, ਜੀਵਨ-ਚੱਕਰ-ਸਮੀਖਿਆਸ਼ੁਦਾ ਇਮੇਜ ਮਾਡਲ ਚੁਣ ਰਹੇ ਹੋਵੋ।

### 3. ਲਾਇਬ੍ਰੇਰੀਆਂ ਇੰਸਟਾਲ ਕਰੋ

ਇੱਕ `requirements.txt` ਬਣਾਓ:

```text
python-dotenv
openai
pillow
```

ਫਿਰ ਇਕ ਵਰਚੁਅਲ ਇਨਵਾਇਰੰਮੈਂਟ ਬਣਾਓ ਅਤੇ ਸක්ਰਿਆ ਕਰੋ ਅਤੇ ਇੰਸਟਾਲ ਕਰੋ:

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## ਐਪ ਬਣਾਓ

`app.py` ਬਣਾ ਕੇ ਹੇਠਾਂ ਦਿੱਤਾ ਕੋਡ ਰੱਖੋ। ਇਹ ਇੱਕ ਤਸਵੀਰ ਬਣਾਉਂਦਾ ਹੈ ਅਤੇ PNG ਵਜੋਂ ਸੇਵ ਕਰਦਾ ਹੈ।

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

`python app.py` ਨਾਲ ਚਲਾਓ। ਤੁਹਾਨੂੰ `images/` ਹੇਠਾਂ PNG ਸੇਵ ਮਿਲੇਗੀ।

> ਹਰ ਕਾਲ `images.generate` ਲਈ ਇੱਕੋ ਪ੍ਰੰਪਟ ਨਾਲ ਵੱਖਰੀ ਤਸਵੀਰ ਤਿਆਰ ਹੁੰਦੀ ਹੈ - ਤਸਵੀਰ ਮਾਡਲ `temperature` ਪੈਰਾਮੀਟਰ ਨਹੀਂ ਲੈਂਦੇ (ਜੋ ਟੈਕਸਟ-ਜਨਰੇਸ਼ਨ ਦੀ ਸੰਭਾਲ ਹੈ)। ਵੱਖਰਾ ਨਤੀਜਾ ਲਈ ਫਿਰੋਂ API ਕਾਲ ਕਰੋ; ਘੱਟ ਜਿਆਦਾ ਨਤੀਜਾ ਲਈ ਆਪਣੇ ਪ੍ਰੰਪਟ ਨੂੰ ਜ਼ਿਆਦਾ ਵਿਸ਼ੇਸ਼ ਬਣਾਓ।

## ਤਸਵੀਰਾਂ ਸੰਪਾਦਿਤ ਕਰਨਾ

`gpt-image` ਮਾਡਲ ਕਰ ਸਕਦੇ ਹਨ **ਸੰਪਾਦਿਤ ਕਰਨਾ** ਇੱਕ ਮੌਜੂਦਾ ਚਿੱਤਰ: ਚਿੱਤਰ ਦਿਓ, ਇੱਕ ਵਿਕਲਪਿਕ **ਮਾਸਕ** (ਜੋ ਬਦਲਣ ਵਾਲੇ ਖੇਤਰ ਨੂੰ ਚਿੰਨ੍ਹਿਤ ਕਰਦਾ ਹੈ), ਅਤੇ ਬਦਲਾਅ ਦਾ ਵਰਣਨ ਕਰਨ ਵਾਲਾ ਇੱਕ ਪ੍ਰੌਂਪਟ। ਜਨਰੇਸ਼ਨ ਵਾਂਗ, ਸੰਪਾਦਨ base64 ਵਜੋਂ ਵਾਪਸ ਕੀਤੇ ਜਾਂਦੇ ਹਨ। ਮਾਸਕ ਇੱਕ PNG ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ ਜੋ 4 MB ਤੋਂ ਛੋਟਾ ਹੋਵੇ, ਇਨਪੁੱਟ ਚਿੱਤਰ ਦੇ ਬਰਾਬਰ ਮਾਪਾਂ ਵਾਲਾ ਹੋਵੇ, ਅਤੇ ਬਦਲਣ ਵਾਲੇ ਖੇਤਰ ਲਈ ਪਾਰਦਰਸ਼ੀ ਪਿਕਸਲ ਵਰਤੇ।

ਲਾਉਂਜ ਦੀ ਤਸਵੀਰ ਅਤੇ ਉਸ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਮਾਸਕ ਵਰਤਣ ਲਈ ਇਹ ਉਦਾਹਰਨ ਲੈਸਨ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚੋਂ ਚਲਾਓ `images/`। ਇਹ ਜਨਰੇਸ਼ਨ ਉਦਾਹਰਨ ਵਾਲਾ ਹੀ ਕਲਾਇੰਟ ਅਤੇ ਡਿਪਲੋਇਮੈਂਟ ਵਰਤਦੀ ਹੈ। ਵਰਤੋ `images.edit`ਦੀ ਬਜਾਏ, ਰਿਟਾਇਰ ਹੋ ਚੁੱਕੀ DALL-E `images.create_variation` ਓਪਰੇਸ਼ਨ।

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
  <img src="../../../translated_images/pa/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/pa/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/pa/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## ਮੈਟਾਪ੍ਰੰਪਟ ਨਾਲ ਸਰਹੱਦਾਂ ਸੈੱਟ ਕਰਨਾ

ਜਦੋਂ ਤੁਸੀਂ ਤਸਵੀਰਾਂ ਬਣਾਉਣ ਲੱਗ ਜਾਵੋਗੇ, ਤਾਂ ਤੁਹਾਨੂੰ ਸੁਰੱਖਿਅਤ ਜਾਂ ਬ੍ਰਾਂਡ ਦੇ ਖ਼ਿਲਾਫ ਸਮੱਗਰੀ ਨਿਕਲਣ ਤੋਂ ਬਚਾਉਣ ਲਈ ਗਾਰਡਰੇਲਜ਼ ਦੀ ਲੋੜ ਹੈ। ਇੱਕ **ਮੈਟਾਪ੍ਰੰਪਟ** ਉਹ ਟੈਕਸਟ ਹੁੰਦਾ ਹੈ ਜੋ ਤੁਸੀਂ ਯੂਜ਼ਰ ਦੇ ਪ੍ਰੰਪਟ ਤੋਂ ਪਹਿਲਾਂ ਰੱਖਦੇ ਹੋ ਤਾਂ ਜੋ ਮਾਡਲ ਦੇ ਨਤੀਜੇ ਨੂੰ ਸੀਮਿਤ ਕੀਤਾ ਜਾ ਸਕੇ।

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# `prompt` ਨੂੰ client.images.generate(...) ਨੂੰ ਭੇਜੋ
```

ਹਰ ਤਸਵੀਰ ਹੁਣ ਮੈਟਾਪ੍ਰੰਪਟ ਦੁਆਰਾ ਸੈੱਟ ਕੀਤੀਆਂ ਸਰਹੱਦਾਂ ਵਿੱਚ ਬਣਾ ਰਹੀ ਹੈ। ਇਸਨੂੰ Microsoft Foundry ਵਿੱਚ ਬਣੇ ਸਮੱਗਰੀ ਫਿਲਟਰਾਂ ਨਾਲ ਮਿਲਾਓ ਜਿਸ ਨਾਲ ਡਿਫੈਂਸ ਇਨ ਡੈਪਥ ਹੁੰਦੀ ਹੈ।

## ਅਸਾਈਨਮੈਂਟ - ਆਓ ਵਿਦਿਆਰਥੀਆਂ ਨੂੰ ਸਮਰੱਥ ਬਣਾਈਏ

Edu4All ਦੇ ਵਿਦਿਆਰਥੀਆਂ ਨੂੰ ਉਹਨਾਂ ਦੇ ਮੁਲਾਂਕਣਾਂ ਲਈ ਤਸਵੀਰਾਂ ਦੀ ਲੋੜ ਹੈ। ਇੱਕ ਐਪ ਬਣਾਓ ਜੋ **ਸਮਾਰਕਾਂ** (ਕਿਹੜੇ ਸਮਾਰਕ ਤੁਹਾਡੇ ਉੱਤੇ ਹੈ) ਦੀ ਤਸਵੀਰਾਂ ਵੱਖ-ਵੱਖ, ਰਚਨਾਤਮਕ ਸੰਦਰਭਾਂ ਵਿੱਚ ਤਿਆਰ ਕਰੇ - ਉਦਾਹਰਨ ਵੱਜੋਂ, ਦਿਲਕਸ਼ ਸੂਰਜ ਡੁੱਬਦੇ ਸਮੇਂ ਕੋਈ ਪ੍ਰਸਿੱਧ ਨਿਸ਼ਾਨ ਇੱਕ ਬੱਚੇ ਦੇ ਵੇਖਣ ਨਾਲ।

ਖੁਦ ਕੋਸ਼ਿਸ਼ ਕਰੋ, ਫਿਰ ਸੰਦਰਭ ਸਾਲੂਸ਼ਨਾਂ ਨਾਲ ਤੁਲਨਾ ਕਰੋ:

- **Python (Azure) ਹੱਲ:** ਆਪਣੇ ਕੰਮ ਦੀ ਤੁਲਨਾ ਕਰੋ [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) ਐਪ:** ਪੂਰੀ ਜਨਰੇਸ਼ਨ ਉਦਾਹਰਨ ਵੇਖੋ [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) ਐਪ:** ਸਿੱਧੀ OpenAI ਉਦਾਹਰਨ ਵੇਖੋ [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) ਐਪ:** ਵੇਖੋ [ਚਿੱਤਰ-ਜਨਰੇਸ਼ਨ ਪ੍ਰੋਜੈਕਟ](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) ਨੋਟਬੁੱਕ:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) ਪੁਰਾਣਾ SDK ਪਾਥ ਬਰਕਰਾਰ ਰੱਖਦਾ ਹੈ। ਇਸਦੇ Flare ਬੇਨਤੀ ਕੰਟਰੈਕਟ ਅਤੇ ਰਨਟਾਈਮ ਦੀ ਹਾਲੇ ਜਾਂਚ ਕਰਨ ਦੀ ਲੋੜ ਹੈ; ਇਸ ਮਾਈਗ੍ਰੇਸ਼ਨ ਲਈ Python ਜਾਂ TypeScript v1 ਉਦਾਹਰਨ ਵਰਤੋ।

ਮਾਰਗਦਰਸ਼ਿਤ ਅਭਿਆਸ ਲਈ, ਨੋਟਬੁੱਕਾਂ ਰਾਹੀਂ ਅਭਿਆਸ ਕਰੋ [Python ਫੋਲਡਰ](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` Azure ਲਈ ਜਾਂ `oai-assignment.ipynb` OpenAI ਲਈ।

## ਵਧੀਆ ਕੰਮ! ਆਪਣੀ ਸਿੱਖਿਆ ਜਾਰੀ ਰੱਖੋ

ਇਸ ਪਾਠ ਨੂੰ ਮੁਕੰਮਲ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਸਾਡਾ [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ਵੇਖੋ ਤਾਂ ਜੋ ਜਨਰੇਟਿਵ AI ਗਿਆਨ ਵਿੱਚ ਵਾਧਾ ਕਰ ਸਕੋ!

ਲੈਸਨ 10 ਵੱਲ ਜਾਓ ਅਤੇ ਸਿੱਖਣਾ ਜਾਰੀ ਰੱਖੋ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->