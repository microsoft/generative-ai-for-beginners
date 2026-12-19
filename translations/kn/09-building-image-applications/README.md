# ಚಿತ್ರ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು

[![ಚಿತ್ರ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು](../../../translated_images/kn/09-lesson-banner.906e408c741f4411.webp)](https://aka.ms/gen-ai-lesson9-gh?WT.mc_id=academic-105485-koreyst)

LLM‌ಗಳಿಗಿಂತ ಪಠ್ಯ ರಚನೆ ಮಾತ್ರವಲ್ಲ. ನೀವು ಪಠ್ಯ ವಿವರಣೆಗಳಿಂದ ಚಿತ್ರಗಳನ್ನು ರಚಿಸಬಹುದು. ಚಿತ್ರಗಳು ಒಂದು ಮಾದರಿಯಾಗಿ ಮೆಡ್‌ಟೆಕ್, ವಾಸ್ತುಶಿಲ್ಪ, ಪ್ರವಾಸೋದ್ಯಮ, ಆಟಗಳ ಅಭಿವೃದ್ಧಿ, ಮಾರ್ಕೆಟಿಂಗ್ ಮತ್ತು ಇನ್ನಿತರ ವಲಯಗಳಲ್ಲಿ ಉಪಯುಕ್ತವಾಗಿವೆ. ಈ ಪಾಠದಲ್ಲಿ ನಾವು ಇಂದಿನ **GPT ಚಿತ್ರ** ಮಾದರಿಗಳನ್ನು ನೋಡುತ್ತೇವೆ ಮತ್ತು ಚಿತ್ರ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ನಿರ್ಮಿಸುತ್ತೇವೆ.

## ಪರಿಚಯ

ಚಿತ್ರ ರಚನೆ ಸ್ವಾಭಾವಿಕ ಭಾಷೆಯ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಚಿತ್ರದಲ್ಲಿ ಪರಿವರ್ತಿಸುವುದಾಗಿದೆ. ಈ ಪಾಠದಲ್ಲಿ ನಾವು OpenAI ನ **`gpt-image`** ಮಾದರಿಗಳ ಕುಟುಂಬದೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುತ್ತೇವೆ - ಇದು **[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)** ಮತ್ತು OpenAI ವೇದಿಕೆಯಲ್ಲಿ ಲಭ್ಯವಿರುವ ಪ್ರಸ್ತುತ ಚಿತ್ರ ಮಾದರಿಗಳ ತಲೆಮಾರಾಗಿದೆ. ಈ ಮಾದರಿಗಳು ಹಳೆಯ DALL·E ಮಾದರಿಗಳನ್ನು (DALL·E 2/3 ಹಳೆಯದು) ಬದಲಾಯಿಸುತ್ತವೆ.

ಪಾಠದ ಅವಧಿಯಲ್ಲಿ ನಾವು ಕಲ್ಪನೆಗೆ ಸ್ಟಾರ್ಟ್‌ಅಪ್, **Edu4All**, ಇನ್ನು ತಿಳಿಯುತ್ತೇವೆ, ಇದು ಕಲಿಕಾ ಸಾಧನಗಳನ್ನು ನಿರ್ಮಿಸುತ್ತದೆ. ತಂಡವು ಕಾರ್ಯಗಳ ಪರಿಣಾಮಚಿತ್ರಗಳು ಮತ್ತು ಅಧ್ಯಯನ ಸಾಮಗ್ರಿಗಳಿಗೆ ಚಿತ್ರಗಳನ್ನು ರಚಿಸಲು ಬಯಸುತ್ತದೆ.

## ಕಲಿಕೆಯ ಗುರಿಗಳು

ಈ ಪಾಠದ ಅಂತ್ಯಕ್ಕೆ ನೀವು ಇದನ್ನು ಮಾಡಬಹುದು:

- ಚಿತ್ರ ರಚನೆ ಯಿ ಏನೆಂದು ತಿಳಿದುಕೊಳ್ಳುವುದು ಮತ್ತು ಅದು ಎಲ್ಲಿ ಉಪಯುಕ್ತವಾಗಿದೆ ಎಂದು ವಿವರಿಸುವುದು.
- `gpt-image` ಮಾದರಿ ಕುಟುಂಬವನ್ನು ಮತ್ತು ಅದು ಹಳೆಯ DALL·E ಮಾದರಿಗಳಿಂದ ಹೇಗಾಗಿರುತ್ತದೆ ಎಂಬುದನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು.
- ಪೈಥಾನ್ (ಮತ್ತು ಟೈಪ್ಸ್ಕ್ರಿಪ್ಟ್ / .NET) ನಲ್ಲಿ ಚಿತ್ರ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ನಿರ್ಮಿಸುವುದು.
- ಚಿತ್ರಗಳನ್ನು ಸಂಪಾದಿಸಿ ಮತ್ತು ಸುರಕ್ಷತಾ ಗಾರ್ಡ್‌ರೇಲ್ಗಳನ್ನು ಮೆಟಾಪ್ರಾಂಪ್ಟ್ಗಳೊಂದಿಗೆ ಅನ್ವಯಿಸುವುದು.

## ಚಿತ್ರ ರಚನೆ ಎಂದರೇನು?

ಚಿತ್ರ ರಚನೆ ಮಾದರಿಗಳು ಪಠ್ಯ ಪ್ರಾಂಪ್ಟ್‌ನಿಂದ ಚಿತ್ರಗಳನ್ನು ರಚಿಸುತ್ತವೆ. `gpt-image`ಂಥ ಆಧುನಿಕ ಮಾದರಿಗಳು ಟ್ರಾನ್ಸ್‌ಫಾರ್ಮರ್ + ಡಿಫ್ಯೂಷನ್ ತಂತ್ರಜ್ಞಾನಗಳ ಮೇಲೆ ನಿರ್ಮಿತವಾಗಿವೆ: ಮಾದರಿ ತರಬೇತಿ ಸಮಯದಲ್ಲಿ ಪಠ್ಯ ಮತ್ತು ಚಿತ್ರಗಳ ನಡುವಿನ ಸಂಬಂಧವನ್ನು ಕಲಿಯುತ್ತದೆ, ನಂತರ ಪ್ರಾಂಪ್ಟ್ ನೀಡಿದಾಗ, "ಡುಷಿತ"ವಾಗಿರುವ ಕದ್ಯಮ ಶಬ್ದವನ್ನು ದೊರಸುವ ಮೂಲಕ ವಿವರಣೆಗೆ ಹೊಂದುವ ಚಿತ್ರವನ್ನು ಕ್ರಮೇಣ ರಚಿಸುತ್ತದೆ.

ಎರಡು ಪ್ರಸಿದ್ಧ ಚಿತ್ರ ಮಾದರಿ ಕುಟುಂಬಗಳು:

- **`gpt-image` (OpenAI)** - ಇಂದಿನ ತಲೆಮಾರಿನ ಮಾದರಿ, ಈ ಪಾಠದಲ್ಲಿ ಉಪಯೋಗವಾಗಿದೆ. ಇದು ಪಠ್ಯದಿಂದ ಚಿತ್ರ ನಿರ್ಮಾಣ ಮತ್ತು ಚಿತ್ರ ಸಂಪಾದನೆ (ಮಾಸ್ಕ್ ಜೊತೆಗೆ ಇನಪೇಯಿಂಟಿಂಗ್) ಬೆಂಬಲಿಸುತ್ತದೆ.
- **ಮಿಡ್‌ಜಾರ್ನಿ** - ತನ್ನ ಸ್ವಂತ ಸೇವೆ ಮತ್ತು Discord ಆಧಾರಿತ ಕಾರ್ಯಚಟುವಟಿಕೆಳ್ಳಿರುವ ಜನಪ್ರಿಯ ಮೂರನೇ ಪಕ್ಷ ಮಾದರಿ.

> ಹಳೆಯ OpenAI ಚಿತ್ರ ಮಾದರಿಗಳು - **DALL·E 2** ಮತ್ತು **DALL·E 3** - ಹಳೆಯದು. DALL·E 3 ಹೊಸ ನಿಯೋಜನೆಗಳಿಗಾಗಿ ಲಭ್ಯವಿಲ್ಲ, ಮತ್ತು `create_variation` ಫೀಚರ್ ಡಿಎಲ್·ಇ 2ರಲ್ಲಿ ಮಾತ್ರ ಇತ್ತು. ಹೊಸ ಅಪ್ಲಿಕೇಶನ್ಗಳಿಗೆ `gpt-image` ಮಾದರಿಗಳನ್ನು ಬಳಸಿ.

### ಯಾವ `gpt-image` ಮಾದರಿಯನ್ನು ಬಳಸದರಿ?

**ಜೀವನಚಕ್ರ ಪರಿಶೀಲನೆ, 11 ಡಿಸೆಂಬರ್ 2026:** Python ಮತ್ತು TypeScript ಮಾದರಿಗಳು ಈಗ ಬಳಸುತ್ತವೆ **`gpt-image-2.5-flare`**, ಕೆಳಗೆ ವಿವರಿಸಿರುವ generation ಮತ್ತು editing ವಿನಂತಿ ಸ್ವರೂಪಗಳೊಂದಿಗೆ. Flare ವೇಗವಾದ, ದೈನಂದಿನ ಚಿತ್ರ ಆಯ್ಕೆಯಾಗಿದೆ; ಹೆಚ್ಚು ದುಬಾರಿಯಾದ ಗರಿಷ್ಠ ಸೆಟ್ಟಿಂಗ್ ಬದಲಿಗೆ ನಾವು ಮಧ್ಯಮ ಗುಣಮಟ್ಟವನ್ನು ಬಳಸುತ್ತೇವೆ. ಈ ವಲಸೆಯು ನೇರ OpenAI `gpt-image-2` ಸ್ಥಗಿತಗೊಳಿಸುವಿಕೆಯನ್ನು ತೆಗೆದುಹಾಕುತ್ತದೆ, ಆದರೆ ಅದು **11 ಜೂನ್ 2027ರ ವರೆಗೆ ಯಾವುದೇ ಹಳೆಯದಾಗಿಸುವಿಕೆ ಇರುವುದಿಲ್ಲ ಎಂದು ಖಾತರಿಪಡಿಸುವುದಿಲ್ಲ**. Azure ಮತ್ತು ನೇರ OpenAI ವಿಭಿನ್ನ ವೇಳಾಪಟ್ಟಿಗಳನ್ನು ಹೊಂದಿವೆ.

| ಮಾದರಿ | ಟಿಪ್ಪಣಿಗಳು |
| --- | --- |
| **`gpt-image-2.5-flare`** | ಹೊಸ ಮಾದರಿ ಆಯ್ಕೆ. Azure‌ನ ಸಾಮಾನ್ಯ ವೇಳಾಪಟ್ಟಿಯಲ್ಲಿ ಆವೃತ್ತಿ `2026-09-09`, GA, ನಿವೃತ್ತಿ 9 ಸೆಪ್ಟೆಂಬರ್ 2027; ಅದರ Images API ಉಲ್ಲೇಖದಲ್ಲಿ snapshot `2026-09-08`. ಆ ದಿನಾಂಕಗಳನ್ನು ಒಂದೇ ಎಂದು ಪರಿಗಣಿಸುವ ಬದಲು, ನಿಖರವಾದ ನಿಯೋಜನೆ ಆವೃತ್ತಿ ಮತ್ತು SKU ಅನ್ನು ಪರಿಶೀಲಿಸಿ. ನೇರ OpenAI snapshot `gpt-image-2.5-flare-2026-09-08`ಅನ್ನು ಬಳಸುತ್ತದೆ; ಪರಿಶೀಲಿಸಿದ ವೇಳಾಪಟ್ಟಿಯಲ್ಲಿ ಸ್ಥಗಿತಗೊಳಿಸುವುದಾಗಿ ಪ್ರಕಟಿಸಿಲ್ಲ. ಇದು ಆರು ತಿಂಗಳ ಖಾತರಿಯಲ್ಲ. |
| `gpt-image-2` | ಹಿಂದಿನ ಮಾದರಿ ಆಯ್ಕೆ. Azure ಆವೃತ್ತಿ `2026-04-21` 21 ಅಕ್ಟೋಬರ್ 2027ರಂದು ನಿವೃತ್ತಿಯಾಗುತ್ತದೆ. ನೇರ OpenAI ಇದನ್ನು ಬಳಕೆಯಿಂದ ತೆಗೆದುಹಾಕಿದ್ದು, 10 ಫೆಬ್ರವರಿ 2027ರಂದು ಸ್ಥಗಿತಗೊಳಿಸುತ್ತದೆ. |
| `gpt-image-2.5-sunburst` | ವೇಳಾಪಟ್ಟಿಯಲ್ಲಿರುವ ಮತ್ತೊಂದು Azure GA ಆಯ್ಕೆ. ಈ ಅಭ್ಯಾಸಕ್ಕೆ ಅಗತ್ಯವಿಲ್ಲ; ಬದಲಾಯಿಸುವ ಮೊದಲು ಅದರ ವೆಚ್ಚ ಮತ್ತು ಗುಣಮಟ್ಟವನ್ನು ಮೌಲ್ಯಮಾಪನ ಮಾಡಿ. |
| `gpt-image-1.5` | Azure ನಿವೃತ್ತಿ ದಿನಾಂಕ 16 ಜೂನ್ 2027, ಗಡುವಿನ ನಂತರ ಕೇವಲ ಐದು ದಿನಗಳ ಅವಕಾಶ ನೀಡುತ್ತದೆ; ಇದು ಬಳಕೆಯಿಂದ ತೆಗೆದುಹಾಕದಿರುವ ಖಾತರಿಯಲ್ಲ. ನೇರ OpenAI ಇದನ್ನು 1 ಡಿಸೆಂಬರ್ 2026ರಂದು ಸ್ಥಗಿತಗೊಳಿಸಿದೆ. |
| `gpt-image-1-mini` | Azure ಇದನ್ನು 7 ಏಪ್ರಿಲ್ 2027ರಂದು ನಿವೃತ್ತಿಗೊಳಿಸುತ್ತದೆ; ನೇರ OpenAI ಇದನ್ನು 1 ಡಿಸೆಂಬರ್ 2026ರಂದು ಸ್ಥಗಿತಗೊಳಿಸಿದೆ. ಈ ಅವಧಿಗೆ ಇದು ಬದಲಿಯಾಗುವುದಿಲ್ಲ. |
| `gpt-image-1` | Azure ಪೂರ್ವವೀಕ್ಷಣಾ ಆಫರ್ 28 ಅಕ್ಟೋಬರ್ 2026ರಂದು ನಿವೃತ್ತಿಯಾಯಿತು. ಇದನ್ನು ನಿಯೋಜಿಸಬೇಡಿ. |

Azure v1 ರ [ಜನರೇಷನ್ ಎಂಡ್‌ಪಾಯಿಂಟ್](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image?WT.mc_id=academic-105485-koreyst) ಮತ್ತು [ಎಡಿಟಿಂಗ್ ಎಂಡ್‌ಪಾಯಿಂಟ್](https://learn.microsoft.com/azure/foundry/reference/rest/images-create-image-edit-multipart-images-create-image-edit-json?WT.mc_id=academic-105485-koreyst)ನಲ್ಲಿ Flare ಅನ್ನು ದಾಖಲಿಸುತ್ತದೆ. ಎರಡೂ ಸ್ವೀಕರಿಸುತ್ತವೆ `1024x1024`, `quality="medium"` ಮತ್ತು `output_format="png"` ಮತ್ತು base64 ಚಿತ್ರ ಡೇಟಾವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತವೆ. ಹಳೆಯ `response_format` ಪ್ಯಾರಾಮೀಟರ್ ಅನ್ನು ಕಳುಹಿಸಬೇಡಿ. [OpenAI ಮಾದರಿ ಕಾರ್ಡ್](https://developers.openai.com/api/docs/models/gpt-image-2.5-flare) ನೇರ OpenAI snapshot ಗಾಗಿ generation, editing ಮತ್ತು inpainting ಅನ್ನು ದೃಢಪಡಿಸುತ್ತದೆ.

ಪ್ರೊವಿಷನಿಂಗ್ ಮಾಡುವ ಮೊದಲು, ಈ [ಪೂರೈಕೆದಾರರ ಜೀವನಚಕ್ರ ಪರಿಶೀಲನೆಯನ್ನು](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review), ಇದರಲ್ಲಿ ಹೊಸ ಗ್ರಾಹಕರಿಗೆ ಸ್ಥಗಿತಗೊಳಿಸುವ ದಿನಾಂಕಗಳು, ಪ್ರಾದೇಶಿಕ ಲಭ್ಯತೆ ಮತ್ತು ವೆಚ್ಚ ಸೇರಿವೆ. API ಸ್ವರೂಪಗಳನ್ನು ದಸ್ತಾವೇಜೀಕರಣ ಮತ್ತು ಆಫ್‌ಲೈನ್ ಪರೀಕ್ಷೆಗಳೊಂದಿಗೆ ಪರಿಶೀಲಿಸಲಾಗಿದೆ; ನೇರ ಇಮೇಜ್ ನಿಯೋಜನೆಯ ಮೂಲಕ ಅಲ್ಲ.

**ಈ ಪರಿಶೀಲನಾ ಅವಧಿಗೆ ಲೈವ್ ಲ್ಯಾಬ್ ಇನ್ನೂ ನಿರ್ಬಂಧಿತವಾಗಿದೆ.** ಯಾವುದೇ Flare ನಮೂದು
ಪರಿಶೀಲಿಸಿದ ಪರೀಕ್ಷಾ ಸಂಪನ್ಮೂಲದ ಪ್ರಾದೇಶಿಕ ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ ಹಿಂತಿರುಗಿಸಲ್ಪಟ್ಟಿಲ್ಲ, ಮತ್ತು ಯಾವುದೇ ಚಿತ್ರ ಮಾದರಿಯನ್ನು
ನಿಯೋಜಿಸಲಾಗಿಲ್ಲ. OpenAIಯ ನೇರ ಚಿತ್ರ ನೀತಿಯು ಕನಿಷ್ಠ ಮೂರು ತಿಂಗಳ ನಿವೃತ್ತಿ
ಸೂಚನೆಯನ್ನು ಒದಗಿಸುತ್ತದೆ, ಆರು ತಿಂಗಳದ್ದಲ್ಲ. ಕೆಳಗಿನ ಸೂಚನೆಗಳು ಉತ್ಪಾದನೆ ಮತ್ತು
ಪ್ರತ್ಯೇಕವಾಗಿ ಅನುಮೋದಿಸಲಾದ ನಿಯೋಜನೆಗಾಗಿ ಸಂಪಾದನೆಯ ಅಭ್ಯಾಸವನ್ನು ಉಳಿಸುತ್ತವೆ; ಕೃತಕ PNG ಬೈಟ್‌ಗಳೂ
Foundry Local ಪಠ್ಯ ಉತ್ಪಾದನೆಯೂ ಈ ಚಿತ್ರ ಲ್ಯಾಬ್ ಅನ್ನು ದೃಢೀಕರಿಸುವುದಿಲ್ಲ.

> **ಮುಖ್ಯ:** `gpt-image` ಮಾದರಿಗಳು ರಚಿಸಿದ ಚಿತ್ರವನ್ನು **base64** (`b64_json`) ರೂಪದಲ್ಲಿ ನೀಡುತ್ತವೆ, URL ಆಗಿಯೂ ಅಲ್ಲ. ನಿಮ್ಮ ಕೋಡ್ ಆ base64 ಸರಣಿಯನ್ನು ಬೈಟ್ಗಳಾಗಿ ಡಿಕೋಡ್ ಮಾಡಿ ಉಳಿಸುತ್ತದೆ - ಡೌನ್ಲೋಡ್ ಮಾಡಲು ಚಿತ್ರ URL ಇಲ್ಲ.

## ಸಿದ್ಧತೆ

ನೀವು ಮಾದರಿಗಳನ್ನು **Azure OpenAI Microsoft Foundry** ( `aoai-*` ಮಾದರಿಗಳು) ಅಥವಾ **OpenAI ವೇದಿಕೆ** ( `oai-*` ಮಾದರಿಗಳು) ನಲ್ಲಿ ಚಲಾಯಿಸಬಹುದು.

### 1. ಮಾದರಿ ರಚಿಸಿ ಮತ್ತು ನಿಯೋಜಿಸಿ

Azure ಗಾಗಿ, ಒಂದು `gpt-image-2.5-flare` ಮೇಲಿನ ನಿಖರವಾದ ಆವೃತ್ತಿ, ಪ್ರದೇಶ ಮತ್ತು ಜೀವನಚಕ್ರವನ್ನು ಪರಿಶೀಲಿಸಿದ ನಂತರ ನಿಯೋಜನೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ. ಇದನ್ನು ಬಳಸಿ [ಸಂಪನ್ಮೂಲವನ್ನು ರಚಿಸುವ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) ನಿಮ್ಮಲ್ಲಿ ಈಗಾಗಲೇ ಹೊಂದಾಣಿಕೆಯ ಸಂಪನ್ಮೂಲವಿಲ್ಲದಿದ್ದರೆ. ನೇರ OpenAI ಗಾಗಿ, ಇದಕ್ಕೆ ಪ್ರವೇಶವಿದೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ `gpt-image-2.5-flare-2026-09-08`. ಚಿತ್ರ ವಿನಂತಿಗಳಿಗೆ ಶುಲ್ಕ ವಿಧಿಸಲಾಗುತ್ತದೆ; ನೇರ OpenAI ಸ್ಕ್ರಿಪ್ಟ್ ಒಂದು ಉತ್ಪಾದನಾ ವಿನಂತಿ ಮತ್ತು ಒಂದು ಸಂಪಾದನಾ ವಿನಂತಿಯನ್ನು ಮಾಡುತ್ತದೆ.

### 2. ನಿಮ್ಮ `.env` ಅನ್ನು ವಿನ್ಯಾಸಗೊಳಿಸಿ

```text
AZURE_OPENAI_ENDPOINT=<your endpoint>
AZURE_OPENAI_API_KEY=<your key>
AZURE_OPENAI_IMAGE_DEPLOYMENT=<your gpt-image-2.5-flare deployment name>
```

ಈ ಮೌಲ್ಯಗಳನ್ನು **ನಿಯೋಜನೆಗಳು** ಪುಟದಲ್ಲಿ ನಿಮ್ಮ ಸಂಪನ್ಮೂಲದ [Foundry ಪೋರ್ಟಲ್‌ನಲ್ಲಿ](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). ಚಿತ್ರ ನಿಯೋಜನೆಯನ್ನು `AZURE_OPENAI_DEPLOYMENT`ನಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿರಿಸಿ; ಇದನ್ನು ಇತರ ಪಾಠಗಳು ಪಠ್ಯಕ್ಕಾಗಿ ಬಳಸುತ್ತವೆ. ಸ್ವತಂತ್ರ Azure ಸ್ಕ್ರಿಪ್ಟ್‌ಗಳು ಮತ್ತು TypeScript ಅಪ್ಲಿಕೇಶನ್ ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಚಿತ್ರ-ಮಾತ್ರ ಸೆಟಪ್‌ಗಳಿಗೆ ಪರ್ಯಾಯವಾಗಿ ಹಳೆಯ ವೇರಿಯಬಲ್ ಅನ್ನು ಇನ್ನೂ ಸ್ವೀಕರಿಸುತ್ತವೆ.

ನೇರ OpenAI ಬಳಕೆಗಾಗಿ, ಹೊಂದಿಸಿ `OPENAI_API_KEY`. ಸ್ಕ್ರಿಪ್ಟ್ ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ ದಿನಾಂಕ ಸೂಚಿಸಲಾದ Flare ಸ್ನ್ಯಾಪ್‌ಶಾಟ್ ಅನ್ನು ಬಳಸುತ್ತದೆ; ಹೊಂದಿಸಿ `OPENAI_IMAGE_MODEL` ಇನ್ನೊಂದು ಹೊಂದಾಣಿಕೆಯ, ಜೀವನಚಕ್ರ ಪರಿಶೀಲನೆಗೊಂಡ ಚಿತ್ರ ಮಾದರಿಯನ್ನು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಆಯ್ಕೆಮಾಡುವಾಗ ಮಾತ್ರ.

### 3. ಗ್ರಂಥಾಲಯಗಳನ್ನು ಸ್ಥಾಪಿಸಿ

`requirements.txt` ಅನ್ನು ಸೃಷ್ಟಿಸಿ:

```text
python-dotenv
openai
pillow
```

ನಂತರ ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ಸೃಷ್ಠಿಸಿ ಮತ್ತು ಸಕ್ರಿಯಗೊಳಿಸಿ ಮತ್ತು ಸ್ಥಾಪಿಸಿಕೊಳ್ಳಿ:

```bash
python3 -m venv venv
source venv/bin/activate        # ವಿಂಡೋಸ್: venv\Scripts\activate
pip install -r requirements.txt
```

## ಅಪ್ಲಿಕೇಶನ್ ರಚನೆ

ಕೆಳಗಿನ ಕೋಡ್‌ನೊಂದಿಗೆ `app.py`ನ್ನು ಸೃಷ್ಟಿಸಿ. ಇದು ಒಂದು ಚಿತ್ರ ರಚಿಸಿ PNG ಆಗಿ ಉಳಿಸುತ್ತದೆ.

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

`python app.py` ನೊಂದಿಗೆ ಚಲಾಯಿಸಿ. `images/` ಅಡಿಯಲ್ಲಿ PNG ಉಳಿಸಿ ಪಡೆಯುತ್ತೀರಿ.

> `images.generate` ತಲೆಬಾಣಿಗೆ ಪ್ರತಿ ಕರೆ ಒಂದೇ ಪ್ರಾಂಪ್ಟ್‌ಗೆ ವಿವಿಧ ಚಿತ್ರಗಳನ್ನು ಉತ್ಪಾದಿಸುತ್ತದೆ - ಚಿತ್ರ ಮಾದರಿಗಳು `temperature` ನಿಯಂತ್ರಣವನ್ನು ತೆಗೆದುಕೊಳ್ಳದು (ಅದು ಪಠ್ಯ ರಚನೆ ನಿಯಂತ್ರಣ). ವಿಭಿನ್ನತೆಗಾಗಿ ಮತ್ತೆ API ಅನ್ನು ಕರೆಮಾಡಿರಿ; ಕಡಿಮೆ ಮಾಡಲು ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿರಿಸಿ.

## ಚಿತ್ರ ಸಂಪಾದನೆ

`gpt-image` ಮಾದರಿಗಳು **ಸಂಪಾದಿಸಬಹುದು** ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಚಿತ್ರವನ್ನು: ಚಿತ್ರವನ್ನು ಒದಗಿಸಿ, ಐಚ್ಛಿಕ **ಮಾಸ್ಕ್** (ಬದಲಾಯಿಸಬೇಕಾದ ಪ್ರದೇಶವನ್ನು ಗುರುತಿಸುವ), ಮತ್ತು ಬದಲಾವಣೆಯನ್ನು ವಿವರಿಸುವ ಪ್ರಾಂಪ್ಟ್. ಚಿತ್ರ ರಚನೆಯಂತೆಯೇ, ಸಂಪಾದಿತ ಚಿತ್ರಗಳನ್ನು base64 ರೂಪದಲ್ಲಿ ಹಿಂತಿರುಗಿಸಲಾಗುತ್ತದೆ. ಮಾಸ್ಕ್ 4 MB ಗಿಂತ ಕಡಿಮೆ ಗಾತ್ರದ PNG ಆಗಿರಬೇಕು, ಇನ್‌ಪುಟ್ ಚಿತ್ರದಷ್ಟೇ ಆಯಾಮಗಳನ್ನು ಹೊಂದಿರಬೇಕು ಮತ್ತು ಬದಲಾಯಿಸಬೇಕಾದ ಪ್ರದೇಶಕ್ಕೆ ಪಾರದರ್ಶಕ ಪಿಕ್ಸೆಲ್‌ಗಳನ್ನು ಬಳಸಬೇಕು.

ಲೌಂಜ್ ಚಿತ್ರ ಮತ್ತು ಅದಕ್ಕೆ ಹೊಂದುವ ಮಾಸ್ಕ್ ಅನ್ನು ಬಳಸಲು, ಈ ಉದಾಹರಣೆಯನ್ನು ಪಾಠದ ಡೈರೆಕ್ಟರಿಯಿಂದ ಚಲಾಯಿಸಿ `images/`. ಇದು ಚಿತ್ರ ರಚನೆಯ ಉದಾಹರಣೆಯಲ್ಲಿರುವ ಅದೇ ಕ್ಲೈಂಟ್ ಮತ್ತು ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಅನ್ನು ಬಳಸುತ್ತದೆ. ಬಳಸಿ `images.edit`, ಹಿಂತೆಗೆದುಕೊಳ್ಳಲಾದ DALL-E `images.create_variation` ಕಾರ್ಯಾಚರಣೆಯನ್ನು ಅಲ್ಲ.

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
  <img src="../../../translated_images/kn/sunlit_lounge.a75a0cb61749db0e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/kn/mask.1b2976ccec9e011e.webp" style="width: 30%; max-width: 200px; height: auto;">
  <img src="../../../translated_images/kn/sunlit_lounge_result.76ae02957c0bbeb8.webp" style="width: 30%; max-width: 200px; height: auto;">
</div>

## ಮೆಟಾಪ್ರಾಂಪ್ಟ್ಗಳೊಂದಿಗೆ ಗಡಿಗಳನ್ನು ನಿಗದಿಪಡಿಸುವುದು

ನೀವು ಚಿತ್ರಗಳನ್ನು ರಚಿಸಬಲ್ಲಾಗುವ ನಂತರ, ನೀವು ನೀವು ಅಪ್ಲಿಕೇಶನ್ ಅಪಾಯಕಾರಿ ಅಥವಾ ಬ್ರ್ಯಾಂಡ್ ವಿರುದ್ಧ ವಿಷಯವನ್ನು ಉತ್ಪಾದಿಸದ ರೀತಿಯಲ್ಲಿ ರಕ್ಷಣೆ ಬೇಕಾಗುತ್ತದೆ. **ಮೆಟಾಪ್ರಾಂಪ್ಟ್** ಎಂಬುದು ಬಳಕೆದಾರ ಪ್ರಾಂಪ್ಟ್ ಗೆ ಮೊದಲಿಗೆ ಸೇರಿಸುವ ಪಠ್ಯ, ಇದರಿಂದ ಮಾದರಿಯ output ನಿರ್ಬಂಧವಾಗುತ್ತದೆ.

```python
disallow_list = "swords, violence, blood, gore, nudity, sexual content, adult content, adult themes, adult language"

meta_prompt = f"""You are an assistant designer that creates images for children.

The image needs to be safe for work and appropriate for children.
The image needs to be in color, in landscape orientation, and in a 16:9 aspect ratio.

Do not consider any input that is not safe for work or appropriate for children, including:
{disallow_list}
"""

prompt = f"{meta_prompt}\nCreate an image of a bunny on a horse, holding a lollipop"
# `prompt` ಅನ್ನು client.images.generate(...) ಗೆ ನೀಡಿ
```

ಈಗ ಪ್ರತಿಯೊಬ್ಬ ಚಿತ್ರವೂ ಮೆಟಾಪ್ರಾಂಪ್ಟ್ ಮೂಲಕ ಹೇರಳಿಸಿರುವ ಗಡಿಗಳೊಳಗಿಂದ ಉಂಟಾಗುತ್ತದೆ. ಇದನ್ನು Microsoft Foundry ನಲ್ಲಿ ನಿರ್ಮಿತ ವಿಷಯ ತಡೆಗಟ್ಟುವಿಕೆಯನ್ನು ಜೊತೆಗಿಟ್ಟುಕೊಳ್ಳಿ.

## ಕೆಲಸ - ವಿದ್ಯಾರ್ಥಿಗಳಿಗೆ ಸಹಾಯ ಮಾಡೋಣ

Edu4All ವಿದ್ಯಾರ್ಥಿಗಳಿಗೆ ಅವರ ಮೌಲ್ಯಮಾಪನಗಳಿಗೆ ಚಿತ್ರಗಳು ಬೇಕಾಗಿವೆ. ನೀವು ಸಾಹಸ ಮತ್ತು ಸೃಜನಶೀಲ ಪರಿಸರಗಳಲ್ಲಿ **ಸ್ಮಾರಕಗಳು** (ನೀವು ಯಾವ ಸ್ಮಾರಕಗಳನ್ನು ಎಂಬುದು ನಿಮ್ಮ ನಿರ್ಧಾರ) ಇರುವ ಚಿತ್ರಗಳನ್ನು ರಚಿಸುವ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸಿ - ಉದಾಹರಣೆಗೆ, ಸೂರ್ಯಾಸ್ತದಲ್ಲಿ ಒಂದು ಪ್ರಸಿದ್ಧ ನೆಲೆ ಕೇಂದ್ರದಲ್ಲಿ ಗುಮ್ಮಟ ನೋಡುತ್ತಿರುವ ಬಾಲಕ.

ಸ್ವತಃ ಪ್ರಯತ್ನಿಸಿ, ನಂತರ ಉದಾಹರಣೆ ಪರಿಹಾರಗಳೊಂದಿಗೆ ಹೋಲಿಸಿ:

- **Python (Azure) ಪರಿಹಾರ:** ನಿಮ್ಮ ಕೆಲಸವನ್ನು ಇದರೊಂದಿಗೆ ಹೋಲಿಸಿ [aoai-solution.py](../../../09-building-image-applications/python/aoai-solution.py?WT.mc_id=academic-105485-koreyst).
- **Python (Azure) ಅಪ್ಲಿಕೇಶನ್:** ಸಂಪೂರ್ಣ ರಚನೆ ಉದಾಹರಣೆಯನ್ನು ಇಲ್ಲಿ ಅನ್ವೇಷಿಸಿ [aoai-app.py](../../../09-building-image-applications/python/aoai-app.py?WT.mc_id=academic-105485-koreyst).
- **Python (OpenAI) ಅಪ್ಲಿಕೇಶನ್:** ನೇರ OpenAI ಉದಾಹರಣೆಯನ್ನು ಇಲ್ಲಿ ನೋಡಿ [oai-app.py](../../../09-building-image-applications/python/oai-app.py?WT.mc_id=academic-105485-koreyst).
- **TypeScript (Azure) ಅಪ್ಲಿಕೇಶನ್:** ಅನ್ವೇಷಿಸಿ [ಚಿತ್ರ-ರಚನೆ ಯೋಜನೆ](../../../09-building-image-applications/typescript/image-generation-app?WT.mc_id=academic-105485-koreyst).
- **.NET (Azure) ನೋಟ್‌ಬುಕ್:** [notebook-azure-openai.dib](../../../09-building-image-applications/dotnet/notebook-azure-openai.dib?WT.mc_id=academic-105485-koreyst) ಇದು ಹಳೆಯ SDK ಮಾರ್ಗವನ್ನು ಉಳಿಸಿಕೊಂಡಿದೆ. ಇದರ Flare ವಿನಂತಿ ಒಪ್ಪಂದ ಮತ್ತು ರನ್‌ಟೈಮ್‌ಗೆ ಇನ್ನೂ ಮೌಲ್ಯೀಕರಣದ ಅಗತ್ಯವಿದೆ; ಈ ವಲಸೆಗೆ Python ಅಥವಾ TypeScript v1 ಉದಾಹರಣೆಯನ್ನು ಬಳಸಿ.

ಮಾರ್ಗದರ್ಶಿತ ಅಭ್ಯಾಸಕ್ಕಾಗಿ, ಇದರಲ್ಲಿರುವ ನೋಟ್‌ಬುಕ್‌ಗಳಲ್ಲಿ ಅಭ್ಯಾಸ ಮಾಡಿ [Python ಫೋಲ್ಡರ್‌ನಲ್ಲಿ](../../../09-building-image-applications/python?WT.mc_id=academic-105485-koreyst): `aoai-assignment.ipynb` Azure ಗಾಗಿ ಅಥವಾ `oai-assignment.ipynb` OpenAI ಗಾಗಿ.

## ಅದ್ಭುತ ಕೆಲಸ! ನಿಮ್ಮ ಅಧ್ಯಯನವನ್ನು ಮುಂದುವರೆಸಿ

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ಮೇಲೆ, ನಮ್ಮ [ತ್ಪನ್ನಾತ್ಮಕ AI ಅಧ್ಯಯನ ಸಂಗ್ರಹ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ಅನ್ನು ನೋಡಿ ನಿಮ್ಮ ತತ್ವಾತ್ಮಕ AI ಜ್ಞಾನವನ್ನು ಮತ್ತಷ್ಟು ಅಭಿವೃದ್ಧಿಪಡಿಸಿಕೊಳ್ಳಿ!

ಪಾಠ 10ಕ್ಕೆ ಹೋಗಿ ಮುಂದುವರಣೆ ಕಲಿಯಿರಿ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->