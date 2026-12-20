# ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು

[![ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು](../../../translated_images/kn/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(ಈ ಪಾಠದ ವೀಡಿಯೊವನ್ನು ವೀಕ್ಷಿಸಲು ಮೇಲಿನ ಚಿತ್ರವನ್ನು ಕ್ಲಿಕ್ ಮಾಡಿ)_

ಈ ಪಠ್ಯಕ್ರಮದಲ್ಲಿ ಇದುವರೆಗೆ ಪ್ರಾಂಪ್ಟ್‌ಗಳಂತಹ ಮೂಲಭೂತ ಪರಿಕಲ್ಪನೆಗಳು ಮತ್ತು “ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್” ಎಂಬ ಸಂಪೂರ್ಣ ಕ್ಷೇತ್ರದ ಕುರಿತು ನೀವು ತಿಳಿದುಕೊಂಡಿದ್ದೀರಿ. ChatGPT, Office 365, Microsoft Power Platform ಮುಂತಾದ ಹಲವು ಪರಿಕರಗಳು ಯಾವುದನ್ನಾದರೂ ಸಾಧಿಸಲು ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಬಳಸಲು ನಿಮಗೆ ಸಹಾಯ ಮಾಡುತ್ತವೆ.

ಇಂತಹ ಅನುಭವವನ್ನು ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸೇರಿಸಲು, ಪ್ರಾಂಪ್ಟ್‌ಗಳು ಮತ್ತು ಪೂರ್ಣಗೊಳಿಕೆಗಳಂತಹ ಪರಿಕಲ್ಪನೆಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಬೇಕು ಹಾಗೂ ಕೆಲಸ ಮಾಡಲು ಒಂದು ಲೈಬ್ರರಿಯನ್ನು ಆಯ್ಕೆ ಮಾಡಬೇಕು. ಈ ಅಧ್ಯಾಯದಲ್ಲಿ ನೀವು ನಿಖರವಾಗಿ ಅದನ್ನೇ ಕಲಿಯುವಿರಿ.

## ಪರಿಚಯ

ಈ ಅಧ್ಯಾಯದಲ್ಲಿ ನೀವು:

- openai ಲೈಬ್ರರಿ ಮತ್ತು ಅದರ ಮೂಲಭೂತ ಪರಿಕಲ್ಪನೆಗಳ ಕುರಿತು ಕಲಿಯುವಿರಿ.
- openai ಬಳಸಿ ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸುವಿರಿ.
- ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸಲು prompt, temperature ಮತ್ತು tokens ನಂತಹ ಪರಿಕಲ್ಪನೆಗಳನ್ನು ಹೇಗೆ ಬಳಸಬೇಕೆಂದು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವಿರಿ.

## ಕಲಿಕೆಯ ಗುರಿಗಳು

ಈ ಪಾಠದ ಕೊನೆಯಲ್ಲಿ, ನಿಮಗೆ ಸಾಧ್ಯವಾಗುವುದು:

- ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್ ಎಂದರೇನು ಎಂಬುದನ್ನು ವಿವರಿಸುವುದು.
- openai ಬಳಸಿ ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸುವುದು.
- ಹೆಚ್ಚು ಅಥವಾ ಕಡಿಮೆ tokens ಬಳಸುವಂತೆ ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡುವುದು ಮತ್ತು ವೈವಿಧ್ಯಮಯ ಫಲಿತಾಂಶಕ್ಕಾಗಿ temperature ಅನ್ನು ಬದಲಾಯಿಸುವುದು.

## ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್ ಎಂದರೇನು?

ಸಾಮಾನ್ಯವಾಗಿ ನೀವು ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸುವಾಗ, ಅದರಲ್ಲಿ ಈ ಕೆಳಗಿನಂತಿರುವ ಯಾವುದಾದರೂ ಒಂದು ರೀತಿಯ ಇಂಟರ್ಫೇಸ್ ಇರುತ್ತದೆ:

- ಆಜ್ಞೆ-ಆಧಾರಿತ. ಕನ್ಸೋಲ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು ಸಾಮಾನ್ಯವಾಗಿ ನೀವು ಆಜ್ಞೆಯನ್ನು ಟೈಪ್ ಮಾಡಿದಾಗ ಕಾರ್ಯವನ್ನು ನಿರ್ವಹಿಸುವ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಾಗಿವೆ. ಉದಾಹರಣೆಗೆ, `git` ಆಜ್ಞೆ-ಆಧಾರಿತ ಅಪ್ಲಿಕೇಶನ್ ಆಗಿದೆ.
- ಬಳಕೆದಾರ ಇಂಟರ್ಫೇಸ್ (UI). ಕೆಲವು ಅಪ್ಲಿಕೇಶನ್‌ಗಳಲ್ಲಿ ಚಿತ್ರಾತ್ಮಕ ಬಳಕೆದಾರ ಇಂಟರ್ಫೇಸ್‌ಗಳಿರುತ್ತವೆ (GUIs) ಅಲ್ಲಿ ನೀವು ಬಟನ್‌ಗಳನ್ನು ಕ್ಲಿಕ್ ಮಾಡಬಹುದು, ಪಠ್ಯ ನಮೂದಿಸಬಹುದು, ಆಯ್ಕೆಗಳನ್ನು ಆರಿಸಬಹುದು ಮತ್ತು ಇನ್ನಷ್ಟು ಮಾಡಬಹುದು.

### ಕನ್ಸೋಲ್ ಮತ್ತು UI ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗೆ ಮಿತಿಗಳಿವೆ

ನೀವು ಆಜ್ಞೆಯನ್ನು ಟೈಪ್ ಮಾಡುವ ಆಜ್ಞೆ-ಆಧಾರಿತ ಅಪ್ಲಿಕೇಶನ್‌ನೊಂದಿಗೆ ಇದನ್ನು ಹೋಲಿಸಿ:

- **ಇದು ಸೀಮಿತವಾಗಿದೆ**. ನೀವು ಯಾವುದೇ ಆಜ್ಞೆಯನ್ನು ಟೈಪ್ ಮಾಡಲು ಸಾಧ್ಯವಿಲ್ಲ; ಅಪ್ಲಿಕೇಶನ್ ಬೆಂಬಲಿಸುವ ಆಜ್ಞೆಗಳನ್ನು ಮಾತ್ರ ಟೈಪ್ ಮಾಡಬಹುದು.
- **ಭಾಷೆಗೆ ಸೀಮಿತ**. ಕೆಲವು ಅಪ್ಲಿಕೇಶನ್‌ಗಳು ಹಲವು ಭಾಷೆಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತವೆ, ಆದರೆ ಹೆಚ್ಚಿನ ಭಾಷೆಗಳ ಬೆಂಬಲವನ್ನು ಸೇರಿಸಬಹುದಾದರೂ, ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ನಿರ್ದಿಷ್ಟ ಭಾಷೆಗಾಗಿ ನಿರ್ಮಿಸಲಾಗಿರುತ್ತದೆ.

### ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್‌ಗಳ ಪ್ರಯೋಜನಗಳು

ಹಾಗಾದರೆ ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್ ಹೇಗೆ ಭಿನ್ನವಾಗಿದೆ?

ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ನಿಮಗೆ ಹೆಚ್ಚಿನ ನಮ್ಯತೆ ಇರುತ್ತದೆ; ಆಜ್ಞೆಗಳ ನಿರ್ದಿಷ್ಟ ಸೆಟ್‌ಗೆ ಅಥವಾ ನಿರ್ದಿಷ್ಟ ಇನ್‌ಪುಟ್ ಭಾಷೆಗೆ ನೀವು ಸೀಮಿತರಾಗಿರುವುದಿಲ್ಲ. ಬದಲಿಗೆ, ಅಪ್ಲಿಕೇಶನ್‌ನೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸಲು ನೈಸರ್ಗಿಕ ಭಾಷೆಯನ್ನು ಬಳಸಬಹುದು. ಮತ್ತೊಂದು ಪ್ರಯೋಜನವೆಂದರೆ, ಅಪಾರ ಪ್ರಮಾಣದ ಮಾಹಿತಿಯ ಸಂಗ್ರಹದ ಮೇಲೆ ತರಬೇತಿ ಪಡೆದ ಡೇಟಾ ಮೂಲದೊಂದಿಗೆ ನೀವು ಈಗಾಗಲೇ ಸಂವಹನ ನಡೆಸುತ್ತಿದ್ದೀರಿ; ಆದರೆ ಸಾಂಪ್ರದಾಯಿಕ ಅಪ್ಲಿಕೇಶನ್ ಡೇಟಾಬೇಸ್‌ನಲ್ಲಿರುವ ಮಾಹಿತಿಗೆ ಮಾತ್ರ ಸೀಮಿತವಾಗಿರಬಹುದು.

### ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್‌ನಿಂದ ನಾನು ಏನನ್ನು ನಿರ್ಮಿಸಬಹುದು?

ನೀವು ನಿರ್ಮಿಸಬಹುದಾದ ಹಲವು ವಿಷಯಗಳಿವೆ. ಉದಾಹರಣೆಗೆ:

- **ಚಾಟ್‌ಬಾಟ್**. ನಿಮ್ಮ ಕಂಪನಿ ಮತ್ತು ಅದರ ಉತ್ಪನ್ನಗಳಂತಹ ವಿಷಯಗಳ ಕುರಿತು ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸುವ ಚಾಟ್‌ಬಾಟ್ ಸೂಕ್ತವಾಗಿರಬಹುದು.
- **ಸಹಾಯಕ**. ಪಠ್ಯವನ್ನು ಸಂಕ್ಷಿಪ್ತಗೊಳಿಸುವುದು, ಅದರಿಂದ ಒಳನೋಟಗಳನ್ನು ಪಡೆಯುವುದು, ರೆಸ್ಯೂಮ್‌ಗಳಂತಹ ಪಠ್ಯವನ್ನು ರಚಿಸುವುದು ಮತ್ತು ಇನ್ನಿತರ ಕೆಲಸಗಳಲ್ಲಿ LLMಗಳು ಅತ್ಯುತ್ತಮವಾಗಿವೆ.
- **ಕೋಡ್ ಸಹಾಯಕ**. ನೀವು ಬಳಸುವ ಭಾಷಾ ಮಾದರಿಯನ್ನು ಅವಲಂಬಿಸಿ, ಕೋಡ್ ಬರೆಯಲು ಸಹಾಯ ಮಾಡುವ ಕೋಡ್ ಸಹಾಯಕವನ್ನು ನಿರ್ಮಿಸಬಹುದು. ಉದಾಹರಣೆಗೆ, ಕೋಡ್ ಬರೆಯಲು ಸಹಾಯ ಪಡೆಯಲು GitHub Copilot ನಂತಹ ಉತ್ಪನ್ನವನ್ನೂ ChatGPTಯನ್ನೂ ಬಳಸಬಹುದು.

## ನಾನು ಹೇಗೆ ಪ್ರಾರಂಭಿಸಬಹುದು?

ಸರಿ, ನೀವು LLMನೊಂದಿಗೆ ಸಂಯೋಜಿಸುವ ಮಾರ್ಗವನ್ನು ಕಂಡುಕೊಳ್ಳಬೇಕು. ಸಾಮಾನ್ಯವಾಗಿ ಇದಕ್ಕೆ ಈ ಕೆಳಗಿನ ಎರಡು ವಿಧಾನಗಳಿವೆ:

- API ಬಳಸಿ. ಇಲ್ಲಿ ನೀವು ನಿಮ್ಮ ಪ್ರಾಂಪ್ಟ್‌ನೊಂದಿಗೆ ವೆಬ್ ವಿನಂತಿಗಳನ್ನು ರಚಿಸಿ, ರಚಿಸಲಾದ ಪಠ್ಯವನ್ನು ಮರಳಿ ಪಡೆಯುತ್ತೀರಿ.
- ಲೈಬ್ರರಿ ಬಳಸಿ. ಲೈಬ್ರರಿಗಳು API ಕರೆಗಳನ್ನು ಒಳಗೊಂಡು, ಅವುಗಳನ್ನು ಬಳಸುವುದನ್ನು ಸುಲಭಗೊಳಿಸುತ್ತವೆ.

Microsoft Foundry ಗಾಗಿ, ನಿಯೋಜಿಸುವ ಮೊದಲು [ಪೂರೈಕೆದಾರ ಮತ್ತು ಜೀವನಚಕ್ರದ ಸೆಟಪ್](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst)
ಅನುಸರಿಸಿ. ಸ್ವತಂತ್ರ [Python ಪಾಕವಿಧಾನದ ಮಾದರಿ](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
ಅನುಮತಿಸಲಾದ ಸಂಪನ್ಮೂಲ ಕೀ ಅಥವಾ [ಕೀ ಇಲ್ಲದ Microsoft Entra ID ದೃಢೀಕರಣ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation).
ಈ ದೃಢೀಕರಣ ಆಯ್ಕೆಯು ಈ ಸ್ಕ್ರಿಪ್ಟ್‌ಗೆ ಮಾತ್ರ ಅನ್ವಯಿಸುತ್ತದೆ; ನೋಟ್‌ಬುಕ್‌ಗಳು ಮತ್ತು
TypeScript ಉದಾಹರಣೆಗಳು ತಮ್ಮ ದಾಖಲಿತ ಕೀ-ಆಧಾರಿತ ಸೆಟಪ್ ಅನ್ನು ಹಾಗೆಯೇ ಬಳಸುತ್ತವೆ.

## ಲೈಬ್ರರಿಗಳು/SDKಗಳು

LLMಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡಲು ಕೆಲವು ಪ್ರಸಿದ್ಧ ಲೈಬ್ರರಿಗಳಿವೆ. ಉದಾಹರಣೆಗೆ:

- **openai**, ಈ ಲೈಬ್ರರಿಯು ನಿಮ್ಮ ಮಾದರಿಯೊಂದಿಗೆ ಸಂಪರ್ಕ ಸಾಧಿಸಿ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಕಳುಹಿಸುವುದನ್ನು ಸುಲಭಗೊಳಿಸುತ್ತದೆ.

ಇನ್ನೂ ಹೆಚ್ಚಿನ ಮಟ್ಟದಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಲೈಬ್ರರಿಗಳೂ ಇವೆ. ಉದಾಹರಣೆಗೆ:

- **Langchain**. Langchain ಪ್ರಸಿದ್ಧವಾಗಿದ್ದು Python ಅನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ.
- **Semantic Kernel**. Semantic Kernel ಎನ್ನುವುದು Microsoftನ ಲೈಬ್ರರಿಯಾಗಿದ್ದು, C#, Python ಮತ್ತು Java ಭಾಷೆಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ.

## openai ಬಳಸಿ ಮೊದಲ ಅಪ್ಲಿಕೇಶನ್

ನಮ್ಮ ಮೊದಲ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಹೇಗೆ ನಿರ್ಮಿಸಬಹುದು, ಯಾವ ಲೈಬ್ರರಿಗಳು ಬೇಕು, ಎಷ್ಟು ಅಗತ್ಯವಿದೆ ಇತ್ಯಾದಿಗಳನ್ನು ನೋಡೋಣ.

### openai ಅನ್ನು ಸ್ಥಾಪಿಸಿ

OpenAI ಅಥವಾ Azure OpenAI ಜೊತೆ ಸಂವಹನ ನಡೆಸಲು ಹಲವು ಲೈಬ್ರರಿಗಳಿವೆ. C#, Python, JavaScript, Java ಮತ್ತು ಇತರ ಹಲವು ಪ್ರೋಗ್ರಾಮಿಂಗ್ ಭಾಷೆಗಳನ್ನು ಬಳಸುವುದೂ ಸಾಧ್ಯ. ನಾವು `openai` Python ಲೈಬ್ರರಿಯನ್ನು ಆಯ್ಕೆ ಮಾಡಿಕೊಂಡಿದ್ದೇವೆ, ಆದ್ದರಿಂದ ಅದನ್ನು ಸ್ಥಾಪಿಸಲು `pip` ಬಳಸುತ್ತೇವೆ.

```bash
pip install openai
```

### ಸಂಪನ್ಮೂಲವನ್ನು ರಚಿಸಿ

ನೀವು ಈ ಕೆಳಗಿನ ಹಂತಗಳನ್ನು ಕೈಗೊಳ್ಳಬೇಕು:

- Azure ನಲ್ಲಿ ಖಾತೆಯನ್ನು ರಚಿಸಿ [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI ಗೆ ಪ್ರವೇಶ ಪಡೆಯಿರಿ. ಇಲ್ಲಿಗೆ ಹೋಗಿ [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) ಮತ್ತು ಪ್ರವೇಶಕ್ಕಾಗಿ ವಿನಂತಿಸಿ.

  > [!NOTE]
  > ಈ ಪಾಠವನ್ನು ಬರೆಯುವ ಸಮಯದಲ್ಲಿ, Azure OpenAI ಗೆ ಪ್ರವೇಶಕ್ಕಾಗಿ ನೀವು ಅರ್ಜಿ ಸಲ್ಲಿಸಬೇಕಾಗುತ್ತದೆ.

- Python ಅನ್ನು ಸ್ಥಾಪಿಸಿ <https://www.python.org/>
- Azure OpenAI Service ಸಂಪನ್ಮೂಲವನ್ನು ರಚಿಸಿರಬೇಕು. ಸಂಪನ್ಮೂಲವನ್ನು ಹೇಗೆ [ರಚಿಸಬೇಕು](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API ಕೀ ಮತ್ತು ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಪತ್ತೆಹಚ್ಚಿ

ಈ ಹಂತದಲ್ಲಿ, ಯಾವ API ಕೀಯನ್ನು ಬಳಸಬೇಕೆಂದು ನಿಮ್ಮ `openai` ಲೈಬ್ರರಿಗೆ ತಿಳಿಸಬೇಕು. ನಿಮ್ಮ API ಕೀಯನ್ನು ಹುಡುಕಲು, Azure OpenAI ಸಂಪನ್ಮೂಲದ “Keys and Endpoint” ವಿಭಾಗಕ್ಕೆ ಹೋಗಿ “Key 1” ಮೌಲ್ಯವನ್ನು ನಕಲಿಸಿ.

![Azure Portalನಲ್ಲಿರುವ Keys and Endpoint ಸಂಪನ್ಮೂಲ ಫಲಕ](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

ಈ ಮಾಹಿತಿಯನ್ನು ನಕಲಿಸಿದ ನಂತರ, ಅದನ್ನು ಬಳಸುವಂತೆ ಲೈಬ್ರರಿಗಳಿಗೆ ಸೂಚಿಸೋಣ.

> [!NOTE]
> ನಿಮ್ಮ API ಕೀಯನ್ನು ಕೋಡ್‌ನಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿಡುವುದು ಉತ್ತಮ. ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಬಳಸುವ ಮೂಲಕ ಇದನ್ನು ಮಾಡಬಹುದು.
>
> - ಪರಿಸರ ವೇರಿಯೇಬಲ್ ಅನ್ನು ಹೊಂದಿಸಿ `OPENAI_API_KEY` ನಿಮ್ಮ API ಕೀಗೆ.
>   `export OPENAI_API_KEY='sk-...'`

### Azure ಕಾನ್ಫಿಗರೇಶನ್ ಅನ್ನು ಹೊಂದಿಸಿ

ನೀವು Azure OpenAI ಅನ್ನು ಬಳಸುತ್ತಿದ್ದರೆ (ಈಗ Microsoft Foundryಯ ಭಾಗವಾಗಿರುವ), ಕಾನ್ಫಿಗರೇಶನ್ ಅನ್ನು ಹೇಗೆ ಹೊಂದಿಸಬೇಕೆಂಬುದು ಇಲ್ಲಿದೆ. ನಾವು ಪ್ರಮಾಣಿತ `OpenAI` ಕ್ಲೈಂಟ್ ಅನ್ನು Azure OpenAI `/openai/v1/` ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಹೊಂದಿಸುತ್ತೇವೆ. ಇದು Responses APIಯೊಂದಿಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಮತ್ತು ಯಾವುದೇ `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

ಮೇಲಿನ ಉದಾಹರಣೆಯಲ್ಲಿ ನಾವು ಈ ಕೆಳಗಿನವುಗಳನ್ನು ಹೊಂದಿಸುತ್ತಿದ್ದೇವೆ:

- `api_key`, ಇದು Azure Portal ಅಥವಾ Microsoft Foundry ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ಕಂಡುಬರುವ ನಿಮ್ಮ API ಕೀ.
- `base_url`, ಇದು ನಿಮ್ಮ Foundry ಸಂಪನ್ಮೂಲದ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಆಗಿದ್ದು, ಇದಕ್ಕೆ `/openai/v1/` ಅನ್ನು ಸೇರಿಸಲಾಗಿದೆ. ಸ್ಥಿರ v1 ಎಂಡ್‌ಪಾಯಿಂಟ್ OpenAI ಮತ್ತು Azure OpenAI ಎರಡರಲ್ಲೂ ಯಾವುದೇ `api_version` ನಿರ್ವಹಣೆಯಿಲ್ಲದೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ.

> [!NOTE] > `os.environ` ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಓದುತ್ತದೆ. ಅಂತಹ ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಓದಲು ನೀವು ಇದನ್ನು ಬಳಸಬಹುದು: `AZURE_OPENAI_API_KEY` ಮತ್ತು `AZURE_OPENAI_ENDPOINT`. ಈ ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ನಿಮ್ಮ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಅಥವಾ `dotenv`.

## ಪಠ್ಯವನ್ನು ರಚಿಸಿ

ಪಠ್ಯವನ್ನು ರಚಿಸಲು, `responses.create` ವಿಧಾನದ ಮೂಲಕ Responses API ಅನ್ನು ಬಳಸಬೇಕು. ಉದಾಹರಣೆ ಇಲ್ಲಿದೆ:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-6-luna",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

ಮೇಲಿನ ಕೋಡ್‌ನಲ್ಲಿ, ನಾವು ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ರಚಿಸಿ, ಬಳಸಲು ಬಯಸುವ ಮಾದರಿ ಮತ್ತು ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ನೀಡುತ್ತೇವೆ. ನಂತರ ರಚಿಸಲಾದ ಪಠ್ಯವನ್ನು ಇದರ ಮೂಲಕ ಮುದ್ರಿಸುತ್ತೇವೆ: `response.output_text`.

### ಬಹು-ಸುತ್ತಿನ ಸಂಭಾಷಣೆಗಳು

ಒಂದು-ಸುತ್ತಿನ ಪಠ್ಯ ರಚನೆ ಮತ್ತು ಬಹು-ಸುತ್ತಿನ ಚಾಟ್‌ಬಾಟ್‌ಗಳೆರಡಕ್ಕೂ Responses API ಸೂಕ್ತವಾಗಿದೆ — ಸಂಭಾಷಣೆಯನ್ನು ರೂಪಿಸಲು ನೀವು ಸಂದೇಶಗಳ ಪಟ್ಟಿಯನ್ನು `input` ನಲ್ಲಿ ಒದಗಿಸುತ್ತೀರಿ:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-6-luna", input="Hello world", store=False)
print(response.output_text)
```

ಈ ಕಾರ್ಯವೈಖರಿಯ ಕುರಿತು ಮುಂದಿನ ಅಧ್ಯಾಯದಲ್ಲಿ ಇನ್ನಷ್ಟು ತಿಳಿಯಿರಿ.

## ಅಭ್ಯಾಸ - ನಿಮ್ಮ ಮೊದಲ ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್

openai ಅನ್ನು ಹೇಗೆ ಸೆಟಪ್ ಮಾಡಿ ಕಾನ್ಫಿಗರ್ ಮಾಡಬೇಕೆಂದು ಈಗ ಕಲಿತಿರುವುದರಿಂದ, ನಿಮ್ಮ ಮೊದಲ ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸುವ ಸಮಯ ಬಂದಿದೆ. ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸಲು ಈ ಹಂತಗಳನ್ನು ಅನುಸರಿಸಿ:

1. ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ರಚಿಸಿ ಮತ್ತು openai ಅನ್ನು ಸ್ಥಾಪಿಸಿ:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > ನೀವು Windows ಬಳಸುತ್ತಿದ್ದರೆ, `venv\Scripts\activate` ಬದಲಿಗೆ ಟೈಪ್ ಮಾಡಿ `source venv/bin/activate`.

   > [!NOTE]
   > ಇಲ್ಲಿಗೆ ಹೋಗಿ ನಿಮ್ಮ Azure OpenAI ಕೀಯನ್ನು ಪತ್ತೆಹಚ್ಚಿ [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) ಮತ್ತು ಹುಡುಕಿ `Open AI` ಮತ್ತು ಅದನ್ನು ಆಯ್ಕೆಮಾಡಿ `Open AI resource` ನಂತರ ಆಯ್ಕೆಮಾಡಿ `Keys and Endpoint` ಮತ್ತು ನಕಲಿಸಿ `Key 1` ಮೌಲ್ಯವನ್ನು.

1. ಒಂದು _app.py_ ಫೈಲ್ ರಚಿಸಿ ಮತ್ತು ಅದಕ್ಕೆ ಈ ಕೆಳಗಿನ ಕೋಡ್ ನೀಡಿ:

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
   > ನೀವು ಸರಳ OpenAI ಅನ್ನು ಬಳಸುತ್ತಿದ್ದರೆ (Azure ಅಲ್ಲ), ಬಳಸಿ `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ಇಲ್ಲ `base_url`) ಮತ್ತು ನಿಯೋಜನೆಯ ಹೆಸರಿನ ಬದಲು `gpt-6-luna` ನಂತಹ ಮಾದರಿಯ ಹೆಸರನ್ನು ನೀಡಿ. ಪರಿಶೀಲಿಸಿ [ಪೂರೈಕೆದಾರ-ನಿರ್ದಿಷ್ಟ ಜೀವನಚಕ್ರ ಪರಿಶೀಲನೆ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review); Azure ಮತ್ತು ನೇರ OpenAIಗೆ ವಿಭಿನ್ನ ವೇಳಾಪಟ್ಟಿಗಳಿವೆ.

   ಕೆಳಗಿನಂತಿರುವ ಫಲಿತಾಂಶವನ್ನು ನೀವು ನೋಡಬೇಕು:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## ವಿಭಿನ್ನ ಉದ್ದೇಶಗಳಿಗಾಗಿ ವಿಭಿನ್ನ ರೀತಿಯ ಪ್ರಾಂಪ್ಟ್‌ಗಳು

ಪ್ರಾಂಪ್ಟ್ ಬಳಸಿ ಪಠ್ಯವನ್ನು ಹೇಗೆ ರಚಿಸುವುದು ಎಂಬುದನ್ನು ಈಗ ನೀವು ನೋಡಿದ್ದೀರಿ. ವಿಭಿನ್ನ ರೀತಿಯ ಪಠ್ಯವನ್ನು ರಚಿಸಲು ಮಾರ್ಪಡಿಸಿ ಬದಲಾಯಿಸಬಹುದಾದ ಪ್ರೋಗ್ರಾಂ ಕೂಡ ನಿಮ್ಮ ಬಳಿ ಇದೆ.

ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ನಾನಾ ರೀತಿಯ ಕಾರ್ಯಗಳಿಗೆ ಬಳಸಬಹುದು. ಉದಾಹರಣೆಗೆ:

- **ಒಂದು ಬಗೆಯ ಪಠ್ಯವನ್ನು ರಚಿಸಿ**. ಉದಾಹರಣೆಗೆ, ನೀವು ಕವಿತೆ, ರಸಪ್ರಶ್ನೆಗಾಗಿ ಪ್ರಶ್ನೆಗಳು ಇತ್ಯಾದಿಗಳನ್ನು ರಚಿಸಬಹುದು.
- **ಮಾಹಿತಿಯನ್ನು ಹುಡುಕಿ**. ಕೆಳಗಿನ ಉದಾಹರಣೆಯಾದ ‘ವೆಬ್ ಅಭಿವೃದ್ಧಿಯಲ್ಲಿ CORS ಎಂದರೆ ಏನು?’ ಎಂಬಂತಹ ಮಾಹಿತಿಯನ್ನು ಹುಡುಕಲು ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಬಳಸಬಹುದು.
- **ಕೋಡ್ ರಚಿಸಿ**. ಕೋಡ್ ರಚಿಸಲು ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಬಳಸಬಹುದು. ಉದಾಹರಣೆಗೆ, ಇಮೇಲ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಲು ಬಳಸುವ ನಿಯಮಿತ ಅಭಿವ್ಯಕ್ತಿಯನ್ನು ಅಭಿವೃದ್ಧಿಪಡಿಸಬಹುದು ಅಥವಾ ವೆಬ್ ಅಪ್ಲಿಕೇಶನ್‌ನಂತಹ ಸಂಪೂರ್ಣ ಪ್ರೋಗ್ರಾಂ ಅನ್ನು ರಚಿಸಬಹುದು.

## ಹೆಚ್ಚು ಪ್ರಾಯೋಗಿಕ ಬಳಕೆಯ ಉದಾಹರಣೆ: ಪಾಕವಿಧಾನ ರಚಕ

ನಿಮ್ಮ ಮನೆಯಲ್ಲಿ ಪದಾರ್ಥಗಳಿವೆ ಮತ್ತು ಏನನ್ನಾದರೂ ಅಡುಗೆ ಮಾಡಲು ಬಯಸುತ್ತೀರಿ ಎಂದು ಊಹಿಸಿ. ಅದಕ್ಕಾಗಿ ನಿಮಗೆ ಒಂದು ಪಾಕವಿಧಾನ ಬೇಕು. ಪಾಕವಿಧಾನಗಳನ್ನು ಹುಡುಕಲು ಸರ್ಚ್ ಎಂಜಿನ್ ಬಳಸಬಹುದು ಅಥವಾ LLM ಅನ್ನು ಬಳಸಬಹುದು.

ನೀವು ಈ ರೀತಿಯ ಪ್ರಾಂಪ್ಟ್ ಬರೆಯಬಹುದು:

> “ಕೆಳಗಿನ ಪದಾರ್ಥಗಳನ್ನು ಬಳಸಿ ತಯಾರಿಸಬಹುದಾದ ಖಾದ್ಯಕ್ಕೆ 5 ಪಾಕವಿಧಾನಗಳನ್ನು ತೋರಿಸಿ: ಕೋಳಿ ಮಾಂಸ, ಆಲೂಗಡ್ಡೆ ಮತ್ತು ಕ್ಯಾರೆಟ್. ಪ್ರತಿ ಪಾಕವಿಧಾನದಲ್ಲಿ ಬಳಸಿದ ಎಲ್ಲಾ ಪದಾರ್ಥಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿ”

ಮೇಲಿನ ಪ್ರಾಂಪ್ಟ್‌ಗೆ ನೀವು ಈ ರೀತಿಯ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಪಡೆಯಬಹುದು:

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

ಈ ಫಲಿತಾಂಶ ಚೆನ್ನಾಗಿದೆ; ಏನು ಅಡುಗೆ ಮಾಡಬೇಕೆಂದು ನನಗೆ ತಿಳಿಯಿತು. ಈ ಹಂತದಲ್ಲಿ, ಈ ಕೆಳಗಿನ ಸುಧಾರಣೆಗಳು ಉಪಯುಕ್ತವಾಗಬಹುದು:

- ನನಗೆ ಇಷ್ಟವಿಲ್ಲದ ಅಥವಾ ಅಲರ್ಜಿ ಇರುವ ಪದಾರ್ಥಗಳನ್ನು ತೆಗೆದುಹಾಕುವುದು.
- ಮನೆಯಲ್ಲಿ ಎಲ್ಲ ಪದಾರ್ಥಗಳೂ ಇಲ್ಲದಿದ್ದರೆ, ಖರೀದಿ ಪಟ್ಟಿ ತಯಾರಿಸುವುದು.

ಮೇಲಿನ ಸಂದರ್ಭಗಳಿಗಾಗಿ, ಮತ್ತೊಂದು ಪ್ರಾಂಪ್ಟ್ ಸೇರಿಸೋಣ:

> “ನನಗೆ ಬೆಳ್ಳುಳ್ಳಿಯಿಂದ ಅಲರ್ಜಿ ಇರುವುದರಿಂದ ಬೆಳ್ಳುಳ್ಳಿ ಇರುವ ಪಾಕವಿಧಾನಗಳನ್ನು ತೆಗೆದುಹಾಕಿ ಮತ್ತು ಅದರ ಬದಲಿಗೆ ಬೇರೆ ಯಾವುದನ್ನಾದರೂ ಸೇರಿಸಿ. ಅಲ್ಲದೆ, ಮನೆಯಲ್ಲಿ ಈಗಾಗಲೇ ಕೋಳಿ ಮಾಂಸ, ಆಲೂಗಡ್ಡೆ ಮತ್ತು ಕ್ಯಾರೆಟ್ ಇರುವುದನ್ನು ಪರಿಗಣಿಸಿ, ಪಾಕವಿಧಾನಗಳಿಗಾಗಿ ಖರೀದಿ ಪಟ್ಟಿಯನ್ನು ತಯಾರಿಸಿ.”

ಈಗ ನಿಮಗೆ ಹೊಸ ಫಲಿತಾಂಶ ಸಿಗುತ್ತದೆ, ಅಂದರೆ:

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

ಇವು ನಿಮ್ಮ ಐದು ಪಾಕವಿಧಾನಗಳು; ಅವುಗಳಲ್ಲಿ ಬೆಳ್ಳುಳ್ಳಿಯ ಉಲ್ಲೇಖವಿಲ್ಲ. ಅಲ್ಲದೆ, ಮನೆಯಲ್ಲಿ ಈಗಾಗಲೇ ಇರುವ ಪದಾರ್ಥಗಳನ್ನು ಪರಿಗಣಿಸಿದ ಖರೀದಿ ಪಟ್ಟಿಯೂ ಇದೆ.

## ಅಭ್ಯಾಸ - ಪಾಕವಿಧಾನ ರಚಕವನ್ನು ನಿರ್ಮಿಸಿ

ನಾವು ಒಂದು ಸನ್ನಿವೇಶವನ್ನು ಈಗಾಗಲೇ ಪ್ರಯೋಗಿಸಿದ್ದೇವೆ; ಈಗ ತೋರಿಸಿದ ಸನ್ನಿವೇಶಕ್ಕೆ ತಕ್ಕ ಕೋಡ್ ಬರೆಯೋಣ. ಇದಕ್ಕಾಗಿ ಈ ಹಂತಗಳನ್ನು ಅನುಸರಿಸಿ:

1. ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ _app.py_ ಫೈಲ್ ಅನ್ನು ಆರಂಭದ ಹಂತವಾಗಿ ಬಳಸಿ
1. ಪತ್ತೆಹಚ್ಚಿ `prompt` ವೇರಿಯೇಬಲ್ ಅನ್ನು ಮತ್ತು ಅದರ ಕೋಡ್ ಅನ್ನು ಈ ಕೆಳಗಿನಂತೆ ಬದಲಾಯಿಸಿ:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   ಈಗ ಕೋಡ್ ಅನ್ನು ರನ್ ಮಾಡಿದರೆ, ಈ ರೀತಿಯ ಫಲಿತಾಂಶವನ್ನು ನೋಡಬೇಕು:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ಗಮನಿಸಿ, ನಿಮ್ಮ LLM ನಿರ್ದಿಷ್ಟ ಫಲಿತಾಂಶ ನೀಡುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ ಪ್ರೋಗ್ರಾಂ ಅನ್ನು ಪ್ರತಿ ಬಾರಿ ರನ್ ಮಾಡಿದಾಗ ವಿಭಿನ್ನ ಫಲಿತಾಂಶಗಳು ಬರಬಹುದು.

   ಚೆನ್ನಾಗಿದೆ, ಈಗ ವಿಷಯಗಳನ್ನು ಹೇಗೆ ಸುಧಾರಿಸಬಹುದು ಎಂದು ನೋಡೋಣ. ಕೋಡ್ ನಮ್ಯತೆಯಿಂದ ಕೂಡಿರಬೇಕು; ಆದ್ದರಿಂದ ಪದಾರ್ಥಗಳು ಮತ್ತು ಪಾಕವಿಧಾನಗಳ ಸಂಖ್ಯೆಯನ್ನು ಸುಲಭವಾಗಿ ಬದಲಾಯಿಸುವಂತಿರಬೇಕು.

1. ಕೋಡ್ ಅನ್ನು ಈ ರೀತಿಯಲ್ಲಿ ಬದಲಾಯಿಸೋಣ:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   ಕೋಡ್ ಅನ್ನು ಪರೀಕ್ಷಾರ್ಥವಾಗಿ ರನ್ ಮಾಡಿದಾಗ, ಇದು ಹೀಗಿರಬಹುದು:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### ಫಿಲ್ಟರ್ ಮತ್ತು ಖರೀದಿ ಪಟ್ಟಿಯನ್ನು ಸೇರಿಸುವ ಮೂಲಕ ಸುಧಾರಿಸಿ

ಪಾಕವಿಧಾನಗಳನ್ನು ತಯಾರಿಸಬಲ್ಲ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಅಪ್ಲಿಕೇಶನ್ ಈಗ ನಮ್ಮಲ್ಲಿದೆ. ಇದು ಬಳಕೆದಾರರ ಇನ್‌ಪುಟ್‌ಗಳನ್ನು ಅವಲಂಬಿಸಿರುವುದರಿಂದ, ಪಾಕವಿಧಾನಗಳ ಸಂಖ್ಯೆ ಮತ್ತು ಬಳಸಿದ ಪದಾರ್ಥಗಳೆರಡನ್ನೂ ಬದಲಾಯಿಸಬಹುದು.

ಇದನ್ನು ಇನ್ನಷ್ಟು ಸುಧಾರಿಸಲು, ಈ ಕೆಳಗಿನವುಗಳನ್ನು ಸೇರಿಸಬೇಕು:

- **ಪದಾರ್ಥಗಳನ್ನು ಫಿಲ್ಟರ್ ಮಾಡಿ**. ನಮಗೆ ಇಷ್ಟವಿಲ್ಲದ ಅಥವಾ ಅಲರ್ಜಿ ಇರುವ ಪದಾರ್ಥಗಳನ್ನು ತೆಗೆದುಹಾಕಲು ಸಾಧ್ಯವಾಗಬೇಕು. ಈ ಬದಲಾವಣೆಯನ್ನು ಮಾಡಲು, ನಮ್ಮ ಈಗಿನ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ತಿದ್ದುಪಡಿ ಮಾಡಿ ಅದರ ಕೊನೆಯಲ್ಲಿ ಈ ರೀತಿಯ ಫಿಲ್ಟರ್ ಷರತ್ತನ್ನು ಸೇರಿಸಬಹುದು:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  ಮೇಲೆ, ನಾವು ಸೇರಿಸುತ್ತೇವೆ `{filter}` ಅನ್ನು ಪ್ರಾಂಪ್ಟ್‌ನ ಕೊನೆಯಲ್ಲಿ ಸೇರಿಸುತ್ತೇವೆ ಮತ್ತು ಬಳಕೆದಾರರಿಂದ ಫಿಲ್ಟರ್ ಮೌಲ್ಯವನ್ನೂ ಪಡೆಯುತ್ತೇವೆ.

  ಈಗ ಪ್ರೋಗ್ರಾಂ ಅನ್ನು ರನ್ ಮಾಡಿದಾಗ, ಇನ್‌ಪುಟ್ ಉದಾಹರಣೆ ಹೀಗಿರಬಹುದು:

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

  ನೀವು ನೋಡುವಂತೆ, ಹಾಲು ಇರುವ ಪಾಕವಿಧಾನಗಳನ್ನು ತೆಗೆದುಹಾಕಲಾಗಿದೆ. ಆದರೆ ನಿಮಗೆ ಲ್ಯಾಕ್ಟೋಸ್ ಅಸಹಿಷ್ಣುತೆ ಇದ್ದರೆ, ಚೀಸ್ ಇರುವ ಪಾಕವಿಧಾನಗಳನ್ನೂ ತೆಗೆದುಹಾಕಲು ಬಯಸಬಹುದು; ಆದ್ದರಿಂದ ಸ್ಪಷ್ಟವಾಗಿ ಸೂಚಿಸುವ ಅಗತ್ಯವಿದೆ.

- **ಖರೀದಿ ಪಟ್ಟಿಯನ್ನು ತಯಾರಿಸಿ**. ಮನೆಯಲ್ಲಿ ಈಗಾಗಲೇ ಇರುವ ಪದಾರ್ಥಗಳನ್ನು ಪರಿಗಣಿಸಿ, ಖರೀದಿ ಪಟ್ಟಿಯನ್ನು ತಯಾರಿಸಬೇಕು.

  ಈ ಕಾರ್ಯಕ್ಕಾಗಿ, ಎಲ್ಲವನ್ನೂ ಒಂದೇ ಪ್ರಾಂಪ್ಟ್‌ನಲ್ಲಿ ಪರಿಹರಿಸಲು ಪ್ರಯತ್ನಿಸಬಹುದು ಅಥವಾ ಎರಡು ಪ್ರಾಂಪ್ಟ್‌ಗಳಾಗಿ ವಿಭಜಿಸಬಹುದು. ಎರಡನೆಯ ವಿಧಾನವನ್ನು ಪ್ರಯತ್ನಿಸೋಣ. ಇಲ್ಲಿ ಹೆಚ್ಚುವರಿ ಪ್ರಾಂಪ್ಟ್ ಸೇರಿಸಲು ಸೂಚಿಸುತ್ತಿದ್ದೇವೆ; ಆದರೆ ಅದು ಕೆಲಸ ಮಾಡಲು, ಮೊದಲ ಪ್ರಾಂಪ್ಟ್‌ನ ಫಲಿತಾಂಶವನ್ನು ಎರಡನೆಯ ಪ್ರಾಂಪ್ಟ್‌ಗೆ ಸಂದರ್ಭವಾಗಿ ಸೇರಿಸಬೇಕು.

  ಮೊದಲ ಪ್ರಾಂಪ್ಟ್‌ನ ಫಲಿತಾಂಶವನ್ನು ಮುದ್ರಿಸುವ ಕೋಡ್‌ನ ಭಾಗವನ್ನು ಪತ್ತೆಹಚ್ಚಿ ಮತ್ತು ಅದರ ಕೆಳಗೆ ಈ ಕೆಳಗಿನ ಕೋಡ್ ಸೇರಿಸಿ:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  ಈ ಕೆಳಗಿನವುಗಳನ್ನು ಗಮನಿಸಿ:

  1. ಮೊದಲ ಪ್ರಾಂಪ್ಟ್‌ನ ಫಲಿತಾಂಶವನ್ನು ಹೊಸ ಪ್ರಾಂಪ್ಟ್‌ಗೆ ಸೇರಿಸುವ ಮೂಲಕ ನಾವು ಹೊಸ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ರಚಿಸುತ್ತಿದ್ದೇವೆ:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. ನಾವು ಹೊಸ ವಿನಂತಿಯನ್ನು ಮಾಡುತ್ತೇವೆ; ಆದರೆ ಮೊದಲ ಪ್ರಾಂಪ್ಟ್‌ನಲ್ಲಿ ನಾವು ಕೇಳಿದ ಟೋಕನ್‌ಗಳ ಸಂಖ್ಯೆಯನ್ನೂ ಪರಿಗಣಿಸಿ, ಈ ಬಾರಿ ಹೀಗೆ ಹೇಳುತ್ತೇವೆ `max_output_tokens` 1200 ಆಗಿದೆ.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, reasoning={"effort": "none"}, store=False)
     ```

     ಈ ಕೋಡ್ ಅನ್ನು ಪ್ರಯೋಗಿಸಿದಾಗ, ಈಗ ನಮಗೆ ಈ ಕೆಳಗಿನ ಔಟ್‌ಪುಟ್ ದೊರೆಯುತ್ತದೆ:

     ```output
     No of recipes (for example, 5): 2
     List of ingredients (for example, chicken, potatoes, and carrots): apple,flour
     Filter (for example, vegetarian, vegan, or gluten-free): sugar


     -Apple and flour pancakes: 1 cup flour, 1/2 tsp baking powder, 1/2 tsp baking soda, 1/4 tsp salt, 1 tbsp sugar, 1 egg, 1 cup buttermilk or sour milk, 1/4 cup melted butter, 1 Granny Smith apple, peeled and grated
     -Apple fritters: 1-1/2 cups flour, 1 tsp baking powder, 1/4 tsp salt, 1/4 tsp baking soda, 1/4 tsp nutmeg, 1/4 tsp cinnamon, 1/4 tsp allspice, 1/4 cup sugar, 1/4 cup vegetable shortening, 1/4 cup milk, 1 egg, 2 cups shredded, peeled apples
     Shopping list:
     -Flour, baking powder, baking soda, salt, sugar, egg, buttermilk, butter, apple, nutmeg, cinnamon, allspice
     ```

## ನಿಮ್ಮ ಸೆಟಪ್ ಅನ್ನು ಸುಧಾರಿಸಿ

ಇಲ್ಲಿಯವರೆಗೆ ನಮ್ಮಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಕೋಡ್ ಇದೆ, ಆದರೆ ವಿಷಯಗಳನ್ನು ಇನ್ನಷ್ಟು ಸುಧಾರಿಸಲು ನಾವು ಮಾಡಬೇಕಾದ ಕೆಲವು ಬದಲಾವಣೆಗಳಿವೆ. ನಾವು ಮಾಡಬೇಕಾದ ಕೆಲವು ಸಂಗತಿಗಳು:

- **ರಹಸ್ಯಗಳನ್ನು ಕೋಡ್‌ನಿಂದ ಪ್ರತ್ಯೇಕಿಸಿ**, API ಕೀಯಂತಹವುಗಳನ್ನು. ರಹಸ್ಯಗಳು ಕೋಡ್‌ನಲ್ಲಿ ಇರಬಾರದು; ಅವುಗಳನ್ನು ಸುರಕ್ಷಿತ ಸ್ಥಳದಲ್ಲಿ ಸಂಗ್ರಹಿಸಬೇಕು. ರಹಸ್ಯಗಳನ್ನು ಕೋಡ್‌ನಿಂದ ಪ್ರತ್ಯೇಕಿಸಲು, ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಮತ್ತು ಅವುಗಳನ್ನು ಫೈಲ್‌ನಿಂದ ಲೋಡ್ ಮಾಡಲು `python-dotenv` ನಂತಹ ಲೈಬ್ರರಿಗಳನ್ನು ಬಳಸಬಹುದು. ಕೋಡ್‌ನಲ್ಲಿ ಅದು ಹೀಗೆ ಕಾಣುತ್ತದೆ:

  1. ಕೆಳಗಿನ ವಿಷಯವಿರುವ `.env` ಫೈಲ್ ಅನ್ನು ರಚಿಸಿ:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > ಗಮನಿಸಿ, Microsoft Foundryಯಲ್ಲಿ Azure OpenAI ಬಳಸುವಾಗ, ಬದಲಿಗೆ ಈ ಕೆಳಗಿನ ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಹೊಂದಿಸಬೇಕು:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     ಕೋಡ್‌ನಲ್ಲಿ, ಪರಿಸರ ವೇರಿಯೇಬಲ್‌ಗಳನ್ನು ಹೀಗೆ ಲೋಡ್ ಮಾಡಬಹುದು:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **ಟೋಕನ್ ಉದ್ದದ ಬಗ್ಗೆ ಒಂದು ಮಾತು**. ನಮಗೆ ಬೇಕಾದ ಪಠ್ಯವನ್ನು ರಚಿಸಲು ಎಷ್ಟು ಟೋಕನ್‌ಗಳು ಬೇಕೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಟೋಕನ್‌ಗಳಿಗೆ ಹಣ ವೆಚ್ಚವಾಗುತ್ತದೆ; ಆದ್ದರಿಂದ ಸಾಧ್ಯವಾದಾಗಲೆಲ್ಲಾ, ಬಳಸುವ ಟೋಕನ್‌ಗಳ ಸಂಖ್ಯೆಯನ್ನು ಮಿತವ್ಯಯದಿಂದ ಬಳಸಲು ಪ್ರಯತ್ನಿಸಬೇಕು. ಉದಾಹರಣೆಗೆ, ಕಡಿಮೆ ಟೋಕನ್‌ಗಳನ್ನು ಬಳಸುವಂತೆ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ರೂಪಿಸಬಹುದೇ?

  ಬಳಸುವ ಟೋಕನ್‌ಗಳ ಸಂಖ್ಯೆಯನ್ನು ಬದಲಾಯಿಸಲು, ನೀವು `max_output_tokens` ಪ್ಯಾರಾಮೀಟರ್ ಅನ್ನು ಬಳಸಬಹುದು. ಉದಾಹರಣೆಗೆ, ನೀವು 100 ಟೋಕನ್‌ಗಳನ್ನು ಬಳಸಲು ಬಯಸಿದರೆ, ಹೀಗೆ ಮಾಡಬಹುದು:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, reasoning={"effort": "none"}, store=False)
  ```

- **ತಾಪಮಾನದೊಂದಿಗೆ ಪ್ರಯೋಗ ಮಾಡುವುದು**. ತಾಪಮಾನದ ಬಗ್ಗೆ ನಾವು ಇಲ್ಲಿಯವರೆಗೆ ಪ್ರಸ್ತಾಪಿಸಿಲ್ಲ, ಆದರೆ ನಮ್ಮ ಪ್ರೋಗ್ರಾಂ ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಎಂಬುದಕ್ಕೆ ಅದು ಒಂದು ಪ್ರಮುಖ ಸಂದರ್ಭವಾಗಿದೆ. ತಾಪಮಾನದ ಮೌಲ್ಯ ಹೆಚ್ಚಾದಂತೆ, ಔಟ್‌ಪುಟ್ ಹೆಚ್ಚು ಯಾದೃಚ್ಛಿಕವಾಗುತ್ತದೆ. ಇದಕ್ಕೆ ವಿರುದ್ಧವಾಗಿ, ತಾಪಮಾನದ ಮೌಲ್ಯ ಕಡಿಮೆಯಾದಂತೆ, ಔಟ್‌ಪುಟ್ ಹೆಚ್ಚು ಊಹಿಸಬಹುದಾಗುತ್ತದೆ. ನಿಮ್ಮ ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿ ವೈವಿಧ್ಯತೆ ಬೇಕೇ ಬೇಡವೇ ಎಂಬುದನ್ನು ಪರಿಗಣಿಸಿ.

  ತಾಪಮಾನವನ್ನು ಬದಲಾಯಿಸಲು, ನೀವು `temperature` ಪ್ಯಾರಾಮೀಟರ್ ಅನ್ನು ಬಳಸಬಹುದು. ಉದಾಹರಣೆಗೆ, 0.5 ತಾಪಮಾನವನ್ನು ಬಳಸಲು ಬಯಸಿದರೆ, ಹೀಗೆ ಮಾಡಬಹುದು:

  ```python
  response = client.responses.create(model=deployment, input=prompt, reasoning={"effort": "none"}, temperature=0.5, store=False)
  ```

  > ಗಮನಿಸಿ, 1.0ಕ್ಕೆ ಹತ್ತಿರವಾದಂತೆ ಔಟ್‌ಪುಟ್ ಹೆಚ್ಚು ವೈವಿಧ್ಯಮಯವಾಗುತ್ತದೆ.

- **ಸ್ಯಾಂಪ್ಲಿಂಗ್ ಮಾದರಿ ಮತ್ತು ರೀಸನಿಂಗ್ ಸೆಟ್ಟಿಂಗ್ ಅನ್ನು ಅವಲಂಬಿಸಿರುತ್ತದೆ**. ಈ ಉದಾಹರಣೆಗಳಲ್ಲಿ ರೀಸನಿಂಗ್ ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಿರುವ `gpt-6-luna` ಅನ್ನು ಬಳಸಲಾಗಿದೆ. ತಾಪಮಾನ ನೋಟ್‌ಬುಕ್‌ಗಳು ಮತ್ತು JavaScript ಮಾದರಿಯು Chat Completions ಅನ್ನು ಬಳಸುವುದರಿಂದ, ಅವುಗಳು `githubmodels-*` ಮತ್ತು `reasoning_effort="none"` ಅನ್ನು ಬದಲಿಗೆ ಹೊಂದಿಸುತ್ತವೆ. ತಾಪಮಾನಗಳನ್ನು ಹೋಲಿಸುವಾಗ ಆ ಸೆಟ್ಟಿಂಗ್ ಅನ್ನು ಹಾಗೆಯೇ ಇರಿಸಿ. ಹಳೆಯ `max_completion_tokens` ಮಾದರಿಗಳು ಈ ಸ್ಯಾಂಪ್ಲಿಂಗ್ ನಿಯಂತ್ರಣಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತಿರಲಿಲ್ಲ; ಹಿಂದಿನ ಹೋಸ್ಟ್ ಮಾಡಲಾದ Llama ಆಯ್ಕೆಯು ನಮ್ಮ ಪರಿಶೀಲನೆಯ ಅಂತಿಮ ದಿನಾಂಕಕ್ಕಿಂತ ಮೊದಲು ನಿವೃತ್ತಿಯಾಗುತ್ತದೆ. ರೀಸನಿಂಗ್ ಸಕ್ರಿಯವಾಗಿರುವ ಮಾದರಿಗಾಗಿ, ಇದನ್ನು ಬಳಸಿ: `gpt-5-mini` ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್
  - **ಸ್ಪಷ್ಟ ಸೂಚನೆಗಳು, ಉದಾಹರಣೆಗಳು ಮತ್ತು ರಚನಾತ್ಮಕ ಔಟ್‌ಪುಟ್** ಸ್ಯಾಂಪ್ಲಿಂಗ್ ನಿಯಂತ್ರಣಗಳು ಮಾಡುತ್ತಿದ್ದ ಕೆಲಸವನ್ನು ಮಾಡುತ್ತವೆ. (ಪಾಠವನ್ನು ನೋಡಿ [04 - ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) ರೀಸನಿಂಗ್ ನಿಯಂತ್ರಣಗಳು
  - **ರೀಸನಿಂಗ್ ಪ್ರಯತ್ನದಂತಹ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳು** ರೀಸನಿಂಗ್‌ನ ಆಳವನ್ನು ಲೇಟೆನ್ಸಿ ಮತ್ತು ವೆಚ್ಚದೊಂದಿಗೆ ಸಮತೋಲನಗೊಳಿಸುತ್ತವೆ./ಮಾದರಿಗಳನ್ನು ಬದಲಾಯಿಸುವ ಮೊದಲು

  GPT-6 ಪ್ಯಾರಾಮೀಟರ್ ಮಾರ್ಗದರ್ಶನ [ಮತ್ತು](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra) Azure ರೀಸನಿಂಗ್ ಬೆಂಬಲ [ವನ್ನು ಪರಿಶೀಲಿಸಿ. ರೀಸನಿಂಗ್ ಸಾಮರ್ಥ್ಯವಿರುವ ಮಾದರಿಯು ಸ್ಯಾಂಪ್ಲಿಂಗ್ ನಿಯಂತ್ರಣಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಸ್ವೀಕರಿಸುತ್ತದೆ ಎಂದರ್ಥವಲ್ಲ. ಕಡಿಮೆ ಟೋಕನ್ ಮಿತಿಯಲ್ಲಿ ರೀಸನಿಂಗ್ ಟೋಕನ್‌ಗಳೂ ಸೇರಿರುತ್ತವೆ; ಆದ್ದರಿಂದ ದೃಶ್ಯ ಔಟ್‌ಪುಟ್‌ಗೆ ಅವಕಾಶ ಕಲ್ಪಿಸಲು ಈ ಚಿಕ್ಕ ಅಭ್ಯಾಸಗಳಲ್ಲಿ ರೀಸನಿಂಗ್ ಅನ್ನು ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಲಾಗಿದೆ.](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst) ಕಾರ್ಯ

## ಈ ಕಾರ್ಯಕ್ಕಾಗಿ, ನೀವು ಏನನ್ನು ನಿರ್ಮಿಸಬೇಕೆಂದು ಆಯ್ಕೆ ಮಾಡಬಹುದು.

ಕೆಲವು ಸಲಹೆಗಳು ಇಲ್ಲಿವೆ:

ರೆಸಿಪಿ ಜನರೇಟರ್ ಆ್ಯಪ್ ಅನ್ನು ಇನ್ನಷ್ಟು ಸುಧಾರಿಸಲು ಬದಲಾವಣೆ ಮಾಡಿ. ತಾಪಮಾನದ ಮೌಲ್ಯಗಳು ಮತ್ತು ಪ್ರಾಂಪ್ಟ್‌ಗಳೊಂದಿಗೆ ಪ್ರಯೋಗ ಮಾಡಿ, ಏನನ್ನು ರೂಪಿಸಬಹುದು ಎಂದು ನೋಡಿ.

- "ಸ್ಟಡಿ ಬಡ್ಡಿ" ನಿರ್ಮಿಸಿ. ಈ ಆ್ಯಪ್ ಒಂದು ವಿಷಯದ ಕುರಿತು ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸುವಂತಿರಬೇಕು; ಉದಾಹರಣೆಗೆ, Python ಬಗ್ಗೆ. "Python‌ನಲ್ಲಿ ಒಂದು ನಿರ್ದಿಷ್ಟ ವಿಷಯ ಯಾವುದು?" ಎಂಬಂತಹ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಬಳಸಬಹುದು ಅಥವಾ ನಿರ್ದಿಷ್ಟ ವಿಷಯದ ಕೋಡ್ ತೋರಿಸುವಂತೆ ಕೇಳುವ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಬಳಸಬಹುದು.
- ಇತಿಹಾಸ ಬಾಟ್: ಇತಿಹಾಸವನ್ನು ಜೀವಂತಗೊಳಿಸಿ. ಬಾಟ್‌ಗೆ ನಿರ್ದಿಷ್ಟ ಐತಿಹಾಸಿಕ ವ್ಯಕ್ತಿಯ ಪಾತ್ರವನ್ನು ವಹಿಸುವಂತೆ ಸೂಚಿಸಿ, ಅವರ ಜೀವನ ಮತ್ತು ಕಾಲಘಟ್ಟದ ಬಗ್ಗೆ ಪ್ರಶ್ನೆಗಳನ್ನು ಕೇಳಿ.
- ಪರಿಹಾರ

## ಸ್ಟಡಿ ಬಡ್ಡಿ

### ಕೆಳಗೆ ಆರಂಭಿಕ ಪ್ರಾಂಪ್ಟ್ ನೀಡಲಾಗಿದೆ; ಅದನ್ನು ಹೇಗೆ ಬಳಸಬಹುದು ಮತ್ತು ನಿಮ್ಮ ಇಷ್ಟಕ್ಕೆ ತಕ್ಕಂತೆ ಬದಲಾಯಿಸಬಹುದು ಎಂದು ನೋಡಿ.

ಇತಿಹಾಸ ಬಾಟ್

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### ನೀವು ಬಳಸಬಹುದಾದ ಕೆಲವು ಪ್ರಾಂಪ್ಟ್‌ಗಳು ಇಲ್ಲಿವೆ:

ಜ್ಞಾನ ಪರೀಕ್ಷೆ

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## ತಾಪಮಾನದ ಪರಿಕಲ್ಪನೆ ಏನು ಮಾಡುತ್ತದೆ?

ಇದು ಔಟ್‌ಪುಟ್ ಎಷ್ಟು ಯಾದೃಚ್ಛಿಕವಾಗಿರುತ್ತದೆ ಎಂಬುದನ್ನು ನಿಯಂತ್ರಿಸುತ್ತದೆ.

1. ಇದು ಪ್ರತಿಕ್ರಿಯೆಯ ಉದ್ದವನ್ನು ನಿಯಂತ್ರಿಸುತ್ತದೆ.
1. ಇದು ಬಳಸುವ ಟೋಕನ್‌ಗಳ ಸಂಖ್ಯೆಯನ್ನು ನಿಯಂತ್ರಿಸುತ್ತದೆ.
1. 🚀 ಸವಾಲು

## ಕಾರ್ಯದಲ್ಲಿ ಕೆಲಸ ಮಾಡುವಾಗ, ತಾಪಮಾನವನ್ನು ಬದಲಾಯಿಸಿ ಪ್ರಯತ್ನಿಸಿ; ಅದನ್ನು 0, 0.5 ಮತ್ತು 1ಕ್ಕೆ ಹೊಂದಿಸಿ ನೋಡಿ. 0 ಎಂದರೆ ಅತ್ಯಂತ ಕಡಿಮೆ ವೈವಿಧ್ಯತೆ ಮತ್ತು 1 ಎಂದರೆ ಅತ್ಯಂತ ಹೆಚ್ಚು ವೈವಿಧ್ಯತೆ ಎಂಬುದನ್ನು ನೆನಪಿಡಿ. ನಿಮ್ಮ ಆ್ಯಪ್‌ಗೆ ಯಾವ ಮೌಲ್ಯ ಉತ್ತಮವಾಗಿ ಕೆಲಸ ಮಾಡುತ್ತದೆ?

ಅದ್ಭುತ ಕೆಲಸ

## ನಿಮ್ಮ ಕಲಿಕೆಯನ್ನು ಮುಂದುವರಿಸಿ! ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನಿಮ್ಮ

ಜನರೇಟಿವ್ AI ಕಲಿಕಾ ಸಂಗ್ರಹವನ್ನು [ಪರಿಶೀಲಿಸಿ, ನಿಮ್ಮ ಜನರೇಟಿವ್ AI ಜ್ಞಾನವನ್ನು ಇನ್ನಷ್ಟು ಹೆಚ್ಚಿಸಿಕೊಳ್ಳಿ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ನಾವು ಹೇಗೆ!

ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು [ಎಂಬುದನ್ನು ತಿಳಿಯಲು ಪಾಠ 7ಕ್ಕೆ ತೆರಳಿ!](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->