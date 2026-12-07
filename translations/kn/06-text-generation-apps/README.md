# ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು

[![ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು](../../../translated_images/kn/06-lesson-banner.a5c629f990a636c8.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/0Y5Luf5sRQA?si=t_xVg0clnAI4oUFZ)

> _(ಈ ಪಾಠದ ವೀಡಿಯೊವನ್ನು ವೀಕ್ಷಿಸಲು ಮೇಲಿನ ಚಿತ್ರವನ್ನು ಕ್ಲಿಕ್ ಮಾಡಿ)_

ಈ ಪಠ್ಯಕ್ರಮದ ಮೂಲಕ ನೀವು ಇಲ್ಲಿಯವರೆಗೆ ಪ್ರಾಂಪ್ಟ್‌ಗಳಂತಹ ಮೂಲ ಪರಿಕಲ್ಪನೆಗಳಿವೆ ಮತ್ತು "ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್" ಎಂಬ ಸಂಪೂರ್ಣ ಕ್ಷೇತ್ರವೂ ಇದೆ ಎಂಬುದನ್ನು ನೋಡಿದ್ದೀರಿ. ChatGPT, Office 365, Microsoft Power Platform ಮುಂತಾದ ನೀವು ಸಂವಹನ ನಡೆಸಬಹುದಾದ ಅನೇಕ ಪರಿಕರಗಳು, ಯಾವುದನ್ನಾದರೂ ಸಾಧಿಸಲು ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಬಳಸುವ ಬೆಂಬಲವನ್ನು ಒದಗಿಸುತ್ತವೆ.

ಇಂತಹ ಅನುಭವವನ್ನು ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸೇರಿಸಲು, ನೀವು ಪ್ರಾಂಪ್ಟ್‌ಗಳು, ಪೂರ್ಣಗೊಳಿಸುವಿಕೆಗಳಂತಹ ಪರಿಕಲ್ಪನೆಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಬೇಕು ಮತ್ತು ಕೆಲಸ ಮಾಡಲು ಒಂದು ಲೈಬ್ರರಿಯನ್ನು ಆಯ್ಕೆ ಮಾಡಬೇಕು. ಈ ಅಧ್ಯಾಯದಲ್ಲಿ ನೀವು ಕಲಿಯುವುದು ಅದನ್ನೇ.

## ಪರಿಚಯ

ಈ ಅಧ್ಯಾಯದಲ್ಲಿ, ನೀವು:

- openai ಲೈಬ್ರರಿ ಮತ್ತು ಅದರ ಮೂಲ ಪರಿಕಲ್ಪನೆಗಳ ಬಗ್ಗೆ ಕಲಿಯುವಿರಿ.
- openai ಬಳಸಿ ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ನಿರ್ಮಿಸುವಿರಿ.
- ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸಲು ಪ್ರಾಂಪ್ಟ್, ತಾಪಮಾನ ಮತ್ತು ಟೋಕನ್‌ಗಳಂತಹ ಪರಿಕಲ್ಪನೆಗಳನ್ನು ಹೇಗೆ ಬಳಸಬೇಕೆಂದು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವಿರಿ.

## ಕಲಿಕೆಯ ಗುರಿಗಳು

ಈ ಪಾಠದ ಕೊನೆಯಲ್ಲಿ, ನೀವು:

- ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್ ಎಂದರೇನು ಎಂಬುದನ್ನು ವಿವರಿಸಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ.
- openai ಬಳಸಿ ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ನಿರ್ಮಿಸಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ.
- ವಿಭಿನ್ನ ಔಟ್‌ಪುಟ್‌ಗಾಗಿ, ಹೆಚ್ಚು ಅಥವಾ ಕಡಿಮೆ ಟೋಕನ್‌ಗಳನ್ನು ಬಳಸುವಂತೆ ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಲು ಮತ್ತು ತಾಪಮಾನವನ್ನು ಬದಲಾಯಿಸಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ.

## ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್ ಎಂದರೇನು?

ಸಾಮಾನ್ಯವಾಗಿ ನೀವು ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸುವಾಗ, ಅದು ಈ ಕೆಳಗಿನವುಗಳಂತಹ ಕೆಲವು ರೀತಿಯ ಇಂಟರ್ಫೇಸ್ ಹೊಂದಿರುತ್ತದೆ:

- ಆಜ್ಞೆ-ಆಧಾರಿತ. ಕನ್ಸೋಲ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು ವಿಶಿಷ್ಟವಾದ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಾಗಿದ್ದು, ಅಲ್ಲಿ ನೀವು ಆಜ್ಞೆಯನ್ನು ಟೈಪ್ ಮಾಡಿದಾಗ ಅದು ಕಾರ್ಯವನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ. ಉದಾಹರಣೆಗೆ, `git` ಒಂದು ಆಜ್ಞೆ-ಆಧಾರಿತ ಅಪ್ಲಿಕೇಶನ್ ಆಗಿದೆ.
- ಬಳಕೆದಾರ ಇಂಟರ್ಫೇಸ್ (UI). ಕೆಲವು ಅಪ್ಲಿಕೇಶನ್‌ಗಳಲ್ಲಿ ಚಿತ್ರಾತ್ಮಕ ಬಳಕೆದಾರ ಇಂಟರ್ಫೇಸ್‌ಗಳು (GUIs) ಇರುತ್ತವೆ; ಅಲ್ಲಿ ನೀವು ಬಟನ್‌ಗಳನ್ನು ಕ್ಲಿಕ್ ಮಾಡಬಹುದು, ಪಠ್ಯವನ್ನು ನಮೂದಿಸಬಹುದು, ಆಯ್ಕೆಗಳನ್ನು ಆರಿಸಬಹುದು ಮತ್ತು ಇನ್ನಷ್ಟು ಮಾಡಬಹುದು.

### ಕನ್ಸೋಲ್ ಮತ್ತು UI ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗೆ ಮಿತಿಗಳಿವೆ

ನೀವು ಆಜ್ಞೆಯನ್ನು ಟೈಪ್ ಮಾಡುವ ಆಜ್ಞೆ-ಆಧಾರಿತ ಅಪ್ಲಿಕೇಶನ್‌ನೊಂದಿಗೆ ಇದನ್ನು ಹೋಲಿಸಿ:

- **ಇದು ಸೀಮಿತವಾಗಿದೆ**. ನೀವು ಯಾವುದೇ ಆಜ್ಞೆಯನ್ನು ಟೈಪ್ ಮಾಡಲು ಸಾಧ್ಯವಿಲ್ಲ; ಅಪ್ಲಿಕೇಶನ್ ಬೆಂಬಲಿಸುವ ಆಜ್ಞೆಗಳನ್ನು ಮಾತ್ರ ಟೈಪ್ ಮಾಡಬಹುದು.
- **ನಿರ್ದಿಷ್ಟ ಭಾಷೆಗೆ ಸೀಮಿತವಾಗಿದೆ**. ಕೆಲವು ಅಪ್ಲಿಕೇಶನ್‌ಗಳು ಹಲವು ಭಾಷೆಗಳನ್ನು ಬೆಂಬಲಿಸುತ್ತವೆ, ಆದರೆ ಹೆಚ್ಚುವರಿ ಭಾಷಾ ಬೆಂಬಲವನ್ನು ಸೇರಿಸಲು ಸಾಧ್ಯವಿದ್ದರೂ, ಪೂರ್ವನಿಯೋಜಿತವಾಗಿ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ನಿರ್ದಿಷ್ಟ ಭಾಷೆಗಾಗಿ ನಿರ್ಮಿಸಲಾಗಿರುತ್ತದೆ.

### ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್‌ಗಳ ಪ್ರಯೋಜನಗಳು

ಹಾಗಾದರೆ ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್ ಹೇಗೆ ಭಿನ್ನವಾಗಿದೆ?

ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ನಿಮಗೆ ಹೆಚ್ಚು ನಮ್ಯತೆ ಇರುತ್ತದೆ; ನೀವು ಆಜ್ಞೆಗಳ ಗುಂಪಿಗೆ ಅಥವಾ ನಿರ್ದಿಷ್ಟ ಇನ್‌ಪುಟ್ ಭಾಷೆಗೆ ಸೀಮಿತರಾಗಿರುವುದಿಲ್ಲ. ಬದಲಾಗಿ, ಅಪ್ಲಿಕೇಶನ್‌ನೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸಲು ನೀವು ಸಹಜ ಭಾಷೆಯನ್ನು ಬಳಸಬಹುದು. ಮತ್ತೊಂದು ಪ್ರಯೋಜನವೆಂದರೆ, ಅಪಾರ ಪ್ರಮಾಣದ ಮಾಹಿತಿಯ ಸಂಗ್ರಹದ ಮೇಲೆ ತರಬೇತಿ ಪಡೆದ ಡೇಟಾ ಮೂಲದೊಂದಿಗೆ ನೀವು ಈಗಾಗಲೇ ಸಂವಹನ ನಡೆಸುತ್ತಿದ್ದೀರಿ; ಆದರೆ ಸಾಂಪ್ರದಾಯಿಕ ಅಪ್ಲಿಕೇಶನ್ ಡೇಟಾಬೇಸ್‌ನಲ್ಲಿರುವ ಮಾಹಿತಿಗೆ ಮಾತ್ರ ಸೀಮಿತವಾಗಿರಬಹುದು.

### ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್‌ನಿಂದ ನಾನು ಏನನ್ನು ನಿರ್ಮಿಸಬಹುದು?

ನೀವು ನಿರ್ಮಿಸಬಹುದಾದ ಹಲವು ವಿಷಯಗಳಿವೆ. ಉದಾಹರಣೆಗೆ:

- **ಚಾಟ್‌ಬಾಟ್**. ನಿಮ್ಮ ಕಂಪನಿ ಮತ್ತು ಅದರ ಉತ್ಪನ್ನಗಳಂತಹ ವಿಷಯಗಳ ಬಗ್ಗೆ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸುವ ಚಾಟ್‌ಬಾಟ್ ಉತ್ತಮ ಆಯ್ಕೆಯಾಗಬಹುದು.
- **ಸಹಾಯಕ**. ಪಠ್ಯವನ್ನು ಸಂಕ್ಷಿಪ್ತಗೊಳಿಸುವುದು, ಅದರಿಂದ ಒಳನೋಟಗಳನ್ನು ಪಡೆಯುವುದು, ರೆಸ್ಯೂಮ್‌ಗಳಂತಹ ಪಠ್ಯವನ್ನು ರಚಿಸುವುದು ಮತ್ತು ಇತರ ಕಾರ್ಯಗಳಲ್ಲಿ LLMಗಳು ಅತ್ಯುತ್ತಮವಾಗಿವೆ.
- **ಕೋಡ್ ಸಹಾಯಕ**. ನೀವು ಬಳಸುವ ಭಾಷಾ ಮಾದರಿಯನ್ನು ಅವಲಂಬಿಸಿ, ಕೋಡ್ ಬರೆಯಲು ಸಹಾಯ ಮಾಡುವ ಕೋಡ್ ಸಹಾಯಕವನ್ನು ನಿರ್ಮಿಸಬಹುದು. ಉದಾಹರಣೆಗೆ, ಕೋಡ್ ಬರೆಯಲು ಸಹಾಯ ಪಡೆಯಲು GitHub Copilotನಂತಹ ಉತ್ಪನ್ನದ ಜೊತೆಗೆ ChatGPTಯನ್ನೂ ಬಳಸಬಹುದು.

## ನಾನು ಹೇಗೆ ಪ್ರಾರಂಭಿಸಬಹುದು?

ಸರಿ, ನೀವು LLMನೊಂದಿಗೆ ಸಂಯೋಜಿಸುವ ಮಾರ್ಗವನ್ನು ಕಂಡುಕೊಳ್ಳಬೇಕು; ಇದಕ್ಕೆ ಸಾಮಾನ್ಯವಾಗಿ ಕೆಳಗಿನ ಎರಡು ವಿಧಾನಗಳಲ್ಲಿ ಒಂದನ್ನು ಬಳಸಬೇಕಾಗುತ್ತದೆ:

- API ಬಳಸಿ. ಇಲ್ಲಿ ನೀವು ನಿಮ್ಮ ಪ್ರಾಂಪ್ಟ್‌ನೊಂದಿಗೆ ವೆಬ್ ವಿನಂತಿಗಳನ್ನು ರಚಿಸಿ, ರಚಿಸಲಾದ ಪಠ್ಯವನ್ನು ಮರಳಿ ಪಡೆಯುತ್ತೀರಿ.
- ಲೈಬ್ರರಿ ಬಳಸಿ. ಲೈಬ್ರರಿಗಳು API ಕರೆಗಳನ್ನು ಒಳಗೊಂಡು, ಅವುಗಳನ್ನು ಬಳಸಲು ಸುಲಭವಾಗಿಸುತ್ತವೆ.

## ಲೈಬ್ರರಿಗಳು/SDKಗಳು

LLMಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡಲು ಕೆಲವು ಪ್ರಸಿದ್ಧ ಲೈಬ್ರರಿಗಳಿವೆ, ಅವುಗಳೆಂದರೆ:

- **openai**, ಈ ಲೈಬ್ರರಿಯು ನಿಮ್ಮ ಮಾದರಿಗೆ ಸಂಪರ್ಕ ಸಾಧಿಸಲು ಮತ್ತು ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಕಳುಹಿಸಲು ಸುಲಭವಾಗಿಸುತ್ತದೆ.

ನಂತರ ಉನ್ನತ ಮಟ್ಟದಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಲೈಬ್ರರಿಗಳೂ ಇವೆ, ಉದಾಹರಣೆಗೆ:

- **Langchain**. Langchain ಪ್ರಸಿದ್ಧವಾಗಿದ್ದು Python ಅನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ.
- **Semantic Kernel**. Semantic Kernel ಎಂಬುದು C#, Python ಮತ್ತು Java ಭಾಷೆಗಳನ್ನು ಬೆಂಬಲಿಸುವ Microsoftನ ಲೈಬ್ರರಿಯಾಗಿದೆ.

## openai ಬಳಸಿ ಮೊದಲ ಅಪ್ಲಿಕೇಶನ್

ನಮ್ಮ ಮೊದಲ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಹೇಗೆ ನಿರ್ಮಿಸಬಹುದು, ನಮಗೆ ಯಾವ ಲೈಬ್ರರಿಗಳು ಬೇಕು, ಎಷ್ಟು ಅಗತ್ಯವಿದೆ ಮತ್ತು ಇತರ ವಿಷಯಗಳನ್ನು ನೋಡೋಣ.

### openai ಅನ್ನು ಸ್ಥಾಪಿಸಿ

OpenAI ಅಥವಾ Azure OpenAI ಜೊತೆ ಸಂವಹನ ನಡೆಸಲು ಹಲವು ಲೈಬ್ರರಿಗಳು ಲಭ್ಯವಿವೆ. C#, Python, JavaScript, Java ಮತ್ತು ಇನ್ನಷ್ಟು ಪ್ರೋಗ್ರಾಮಿಂಗ್ ಭಾಷೆಗಳನ್ನೂ ಬಳಸಬಹುದು. ನಾವು `openai` Python ಲೈಬ್ರರಿಯನ್ನು ಬಳಸಲು ಆಯ್ಕೆ ಮಾಡಿಕೊಂಡಿದ್ದೇವೆ, ಆದ್ದರಿಂದ ಅದನ್ನು ಸ್ಥಾಪಿಸಲು `pip` ಅನ್ನು ಬಳಸುತ್ತೇವೆ.

```bash
pip install openai
```

### ಸಂಪನ್ಮೂಲವನ್ನು ರಚಿಸಿ

ನೀವು ಈ ಕೆಳಗಿನ ಹಂತಗಳನ್ನು ಅನುಸರಿಸಬೇಕು:

- Azure ನಲ್ಲಿ ಖಾತೆಯನ್ನು ರಚಿಸಿ [https://azure.microsoft.com/free/](https://azure.microsoft.com/free/?WT.mc_id=academic-105485-koreyst).
- Azure OpenAI ಗೆ ಪ್ರವೇಶ ಪಡೆಯಿರಿ. ಇಲ್ಲಿಗೆ ಹೋಗಿ [https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai](https://learn.microsoft.com/azure/ai-foundry/openai/overview#how-do-i-get-access-to-azure-openai?WT.mc_id=academic-105485-koreyst) ಮತ್ತು ಪ್ರವೇಶಕ್ಕಾಗಿ ವಿನಂತಿಸಿ.

  > [!NOTE]
  > ಇದನ್ನು ಬರೆಯುವ ಸಮಯದಲ್ಲಿ, Azure OpenAI ಗೆ ಪ್ರವೇಶ ಪಡೆಯಲು ನೀವು ಅರ್ಜಿ ಸಲ್ಲಿಸಬೇಕು.

- Python ಅನ್ನು ಸ್ಥಾಪಿಸಿ <https://www.python.org/>
- Azure OpenAI Service ಸಂಪನ್ಮೂಲವನ್ನು ರಚಿಸಿರಬೇಕು. ಸಂಪನ್ಮೂಲವನ್ನು ಹೇಗೆ ರಚಿಸುವುದು ಎಂದು ತಿಳಿಯಲು ಈ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ನೋಡಿ [ಸಂಪನ್ಮೂಲವನ್ನು ರಚಿಸಿ](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal?WT.mc_id=academic-105485-koreyst).

### API ಕೀ ಮತ್ತು ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಹುಡುಕಿ

ಈ ಹಂತದಲ್ಲಿ, ಯಾವ API ಕೀಯನ್ನು ಬಳಸಬೇಕು ಎಂದು ನಿಮ್ಮ `openai` ಲೈಬ್ರರಿಗೆ ತಿಳಿಸಬೇಕು. ನಿಮ್ಮ API ಕೀಯನ್ನು ಹುಡುಕಲು, ನಿಮ್ಮ Azure OpenAI ಸಂಪನ್ಮೂಲದ “Keys and Endpoint” ವಿಭಾಗಕ್ಕೆ ಹೋಗಿ “Key 1” ಮೌಲ್ಯವನ್ನು ನಕಲಿಸಿ.

![Azure Portal ನಲ್ಲಿರುವ Keys and Endpoint ಸಂಪನ್ಮೂಲದ ಪುಟ](https://learn.microsoft.com/azure/ai-foundry/openai/media/quickstarts/endpoint.png?WT.mc_id=academic-105485-koreyst)

ಈಗ ಈ ಮಾಹಿತಿಯನ್ನು ನಕಲಿಸಿರುವುದರಿಂದ, ಅದನ್ನು ಬಳಸುವಂತೆ ಲೈಬ್ರರಿಗಳಿಗೆ ಸೂಚಿಸೋಣ.

> [!NOTE]
> ನಿಮ್ಮ API ಕೀಯನ್ನು ಕೋಡ್‌ನಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿಡುವುದು ಒಳ್ಳೆಯದು. ಪರಿಸರ ಚರಗಳನ್ನು ಬಳಸುವ ಮೂಲಕ ಹೀಗೆ ಮಾಡಬಹುದು.
>
> - ಪರಿಸರ ಚರವನ್ನು ಹೊಂದಿಸಿ `OPENAI_API_KEY` ನಿಮ್ಮ API ಕೀಗೆ.
>   `export OPENAI_API_KEY='sk-...'`

### Azure ಕಾನ್ಫಿಗರೇಶನ್ ಅನ್ನು ಹೊಂದಿಸಿ

ನೀವು Azure OpenAI ಅನ್ನು ಬಳಸುತ್ತಿದ್ದರೆ (ಈಗ Microsoft Foundry ಯ ಭಾಗವಾಗಿದೆ), ಕಾನ್ಫಿಗರೇಶನ್ ಅನ್ನು ಹೇಗೆ ಹೊಂದಿಸುವುದು ಎಂಬುದು ಇಲ್ಲಿದೆ. ನಾವು ಪ್ರಮಾಣಿತ `OpenAI` Azure OpenAI `/openai/v1/` ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಸೂಚಿಸುವ ಕ್ಲೈಂಟ್ ಅನ್ನು ಬಳಸುತ್ತೇವೆ. ಇದು Responses API ಯೊಂದಿಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಮತ್ತು ಇದಕ್ಕೆ `api_version`:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)
```

ಮೇಲಿನ ಉದಾಹರಣೆಯಲ್ಲಿ ನಾವು ಈ ಕೆಳಗಿನವುಗಳನ್ನು ಹೊಂದಿಸುತ್ತಿದ್ದೇವೆ:

- `api_key`, ಇದು Azure Portal ಅಥವಾ Microsoft Foundry portal ನಲ್ಲಿ ಕಾಣುವ ನಿಮ್ಮ API ಕೀ.
- `base_url`, ಇದು ನಿಮ್ಮ Foundry ಸಂಪನ್ಮೂಲದ ಎಂಡ್‌ಪಾಯಿಂಟ್; ಇದಕ್ಕೆ `/openai/v1/` ಅನ್ನು ಸೇರಿಸಲಾಗಿದೆ. ಸ್ಥಿರವಾದ v1 ಎಂಡ್‌ಪಾಯಿಂಟ್ ಯಾವುದೇ `api_version` ನಿರ್ವಹಣೆಯಿಲ್ಲದೆ OpenAI ಮತ್ತು Azure OpenAI ಎರಡರಲ್ಲೂ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ.

> [!NOTE] > `os.environ` ಪರಿಸರ ಚರಗಳನ್ನು ಓದುತ್ತದೆ. ಇದನ್ನು ಬಳಸಿ ಈ ರೀತಿಯ ಪರಿಸರ ಚರಗಳನ್ನು ಓದಬಹುದು: `AZURE_OPENAI_API_KEY` ಮತ್ತು `AZURE_OPENAI_ENDPOINT`. ಈ ಪರಿಸರ ಚರಗಳನ್ನು ನಿಮ್ಮ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಅಥವಾ `dotenv`.

## ಪಠ್ಯವನ್ನು ರಚಿಸಿ

ಪಠ್ಯವನ್ನು ರಚಿಸಲು, `responses.create` ವಿಧಾನದ ಮೂಲಕ Responses API ಅನ್ನು ಬಳಸಬೇಕು. ಇಲ್ಲಿದೆ ಒಂದು ಉದಾಹರಣೆ:

```python
prompt = "Complete the following: Once upon a time there was a"

response = client.responses.create(
    model="gpt-5-mini",  # this is your model deployment name
    input=prompt,
    store=False,
)
print(response.output_text)
```

ಮೇಲಿನ ಕೋಡ್‌ನಲ್ಲಿ, ನಾವು ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ರಚಿಸಿ, ಬಳಸಲು ಬಯಸುವ ಮಾದರಿ ಮತ್ತು ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಅದಕ್ಕೆ ನೀಡುತ್ತೇವೆ. ನಂತರ `response.output_text`.

### ಬಹು-ತಿರುವಿನ ಸಂಭಾಷಣೆಗಳು

Responses API ಒಂದೇ ತಿರುವಿನ ಪಠ್ಯ ರಚನೆಗೂ ಬಹು-ತಿರುವಿನ ಚಾಟ್‌ಬಾಟ್‌ಗಳಿಗೂ ಸೂಕ್ತವಾಗಿದೆ — ಸಂಭಾಷಣೆಯನ್ನು ರೂಪಿಸಲು ನೀವು `input` ನಲ್ಲಿ ಸಂದೇಶಗಳ ಪಟ್ಟಿಯನ್ನು ಒದಗಿಸುತ್ತೀರಿ:

```python
from openai import OpenAI

client = OpenAI(api_key="sk-...")

response = client.responses.create(model="gpt-5-mini", input="Hello world", store=False)
print(response.output_text)
```

ಈ ಕಾರ್ಯವಿಧಾನದ ಕುರಿತು ಇನ್ನಷ್ಟು ಮುಂದಿನ ಅಧ್ಯಾಯದಲ್ಲಿ.

## ಅಭ್ಯಾಸ — ನಿಮ್ಮ ಮೊದಲ ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್

openai ಅನ್ನು ಹೇಗೆ ಹೊಂದಿಸಿ ಕಾನ್ಫಿಗರ್ ಮಾಡುವುದು ಎಂದು ಈಗ ಕಲಿತಿದ್ದೇವೆ. ನಿಮ್ಮ ಮೊದಲ ಪಠ್ಯ ರಚನೆ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ನಿರ್ಮಿಸುವ ಸಮಯ ಬಂದಿದೆ. ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಮಿಸಲು, ಈ ಹಂತಗಳನ್ನು ಅನುಸರಿಸಿ:

1. ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ರಚಿಸಿ ಮತ್ತು openai ಅನ್ನು ಸ್ಥಾಪಿಸಿ:

   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install openai
   ```

   > [!NOTE]
   > ನೀವು Windows ಬಳಸುತ್ತಿದ್ದರೆ, ಇದನ್ನು ನಮೂದಿಸಿ `venv\Scripts\activate` ಇದರ ಬದಲಿಗೆ `source venv/bin/activate`.

   > [!NOTE]
   > ಇಲ್ಲಿಗೆ ಹೋಗಿ ನಿಮ್ಮ Azure OpenAI ಕೀಯನ್ನು ಹುಡುಕಿ [https://portal.azure.com/](https://portal.azure.com/?WT.mc_id=academic-105485-koreyst) ಮತ್ತು ಇದನ್ನು ಹುಡುಕಿ `Open AI` ಮತ್ತು ಇದನ್ನು ಆಯ್ಕೆಮಾಡಿ `Open AI resource` ನಂತರ ಇದನ್ನು ಆಯ್ಕೆಮಾಡಿ `Keys and Endpoint` ಮತ್ತು ಇದನ್ನು ನಕಲಿಸಿ `Key 1` ಮೌಲ್ಯ.

1. ಒಂದು _app.py_ ಫೈಲ್ ರಚಿಸಿ ಮತ್ತು ಅದರಲ್ಲಿ ಈ ಕೆಳಗಿನ ಕೋಡ್ ಹಾಕಿ:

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
   > ನೀವು Azure ಅಲ್ಲದ ಸಾಮಾನ್ಯ OpenAI ಅನ್ನು ಬಳಸುತ್ತಿದ್ದರೆ (Azure ಅಲ್ಲ), ಬಳಸಿ `client = OpenAI(api_key="<replace this value with your OpenAI key>")` (ಇಲ್ಲ `base_url`) ಮತ್ತು ಈ ರೀತಿಯ ಮಾದರಿಯ ಹೆಸರನ್ನು ನೀಡಿ `gpt-5-mini` ಡೆಪ್ಲಾಯ್‌ಮೆಂಟ್ ಹೆಸರಿನ ಬದಲಿಗೆ.

   ನೀವು ಈ ಕೆಳಗಿನಂತಿರುವ ಔಟ್‌ಪುಟ್ ಅನ್ನು ನೋಡಬೇಕು:

   ```output
    very unhappy _____.

   Once upon a time there was a very unhappy mermaid.
   ```

## ವಿಭಿನ್ನ ಉದ್ದೇಶಗಳಿಗಾಗಿ ವಿಭಿನ್ನ ಪ್ರಾಂಪ್ಟ್‌ಗಳ ವಿಧಗಳು

ಪ್ರಾಂಪ್ಟ್ ಬಳಸಿ ಪಠ್ಯವನ್ನು ಹೇಗೆ ರಚಿಸುವುದು ಎಂಬುದನ್ನು ಈಗ ನೀವು ನೋಡಿದ್ದೀರಿ. ವಿವಿಧ ರೀತಿಯ ಪಠ್ಯವನ್ನು ರಚಿಸಲು ಮಾರ್ಪಡಿಸಿ ಬದಲಾಯಿಸಬಹುದಾದ ಪ್ರೋಗ್ರಾಂ ಅನ್ನು ಸಹ ನೀವು ಚಾಲನೆಯಲ್ಲಿಟ್ಟಿದ್ದೀರಿ.

ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಹಲವು ಬಗೆಯ ಕಾರ್ಯಗಳಿಗೆ ಬಳಸಬಹುದು. ಉದಾಹರಣೆಗೆ:

- **ಒಂದು ರೀತಿಯ ಪಠ್ಯವನ್ನು ರಚಿಸಿ**. ಉದಾಹರಣೆಗೆ, ನೀವು ಒಂದು ಕವಿತೆ, ರಸಪ್ರಶ್ನೆಗೆ ಪ್ರಶ್ನೆಗಳು ಇತ್ಯಾದಿಗಳನ್ನು ರಚಿಸಬಹುದು.
- **ಮಾಹಿತಿಯನ್ನು ಹುಡುಕಿ**. 'ವೆಬ್ ಅಭಿವೃದ್ಧಿಯಲ್ಲಿ CORS ಎಂದರೆ ಏನು?' ಎಂಬ ಕೆಳಗಿನ ಉದಾಹರಣೆಯಂತಹ ಮಾಹಿತಿಯನ್ನು ಹುಡುಕಲು ನೀವು ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಬಳಸಬಹುದು.
- **ಕೋಡ್ ರಚಿಸಿ**. ಇಮೇಲ್‌ಗಳನ್ನು ಮಾನ್ಯಗೊಳಿಸಲು ಬಳಸುವ ನಿಯಮಿತ ಅಭಿವ್ಯಕ್ತಿಯನ್ನು ಅಭಿವೃದ್ಧಿಪಡಿಸುವಂತಹ ಕೋಡ್ ರಚಿಸಲು ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಬಳಸಬಹುದು; ಅಥವಾ ವೆಬ್ ಆ್ಯಪ್‌ನಂತಹ ಸಂಪೂರ್ಣ ಪ್ರೋಗ್ರಾಂ ಅನ್ನೇ ಏಕೆ ರಚಿಸಬಾರದು?

## ಹೆಚ್ಚು ಪ್ರಾಯೋಗಿಕ ಬಳಕೆಯ ಸಂದರ್ಭ: ರೆಸಿಪಿ ರಚಕ

ನಿಮ್ಮ ಮನೆಯಲ್ಲಿ ಪದಾರ್ಥಗಳಿವೆ ಮತ್ತು ಏನನ್ನಾದರೂ ಅಡುಗೆ ಮಾಡಲು ಬಯಸುತ್ತೀರಿ ಎಂದು ಕಲ್ಪಿಸಿಕೊಳ್ಳಿ. ಅದಕ್ಕಾಗಿ, ನಿಮಗೆ ಒಂದು ರೆಸಿಪಿ ಬೇಕು. ರೆಸಿಪಿಗಳನ್ನು ಹುಡುಕಲು ಸರ್ಚ್ ಎಂಜಿನ್ ಬಳಸಬಹುದು ಅಥವಾ ಅದಕ್ಕಾಗಿ LLM ಅನ್ನು ಬಳಸಬಹುದು.

ನೀವು ಹೀಗೆ ಒಂದು ಪ್ರಾಂಪ್ಟ್ ಬರೆಯಬಹುದು:

> "ಕೆಳಗಿನ ಪದಾರ್ಥಗಳನ್ನು ಬಳಸಿ ಮಾಡುವ ಖಾದ್ಯಕ್ಕೆ 5 ರೆಸಿಪಿಗಳನ್ನು ತೋರಿಸಿ: ಕೋಳಿ ಮಾಂಸ, ಆಲೂಗಡ್ಡೆ ಮತ್ತು ಕ್ಯಾರೆಟ್. ಪ್ರತಿ ರೆಸಿಪಿಗೆ, ಬಳಸಿದ ಎಲ್ಲಾ ಪದಾರ್ಥಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿ"

ಮೇಲಿನ ಪ್ರಾಂಪ್ಟ್ ನೀಡಿದರೆ, ನಿಮಗೆ ಈ ರೀತಿಯ ಪ್ರತಿಕ್ರಿಯೆ ಸಿಗಬಹುದು:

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

ಈ ಫಲಿತಾಂಶ ಚೆನ್ನಾಗಿದೆ, ಏನು ಅಡುಗೆ ಮಾಡಬೇಕೆಂದು ಈಗ ನನಗೆ ತಿಳಿದಿದೆ. ಈ ಹಂತದಲ್ಲಿ, ಉಪಯುಕ್ತವಾಗಬಹುದಾದ ಸುಧಾರಣೆಗಳು ಇವು:

- ನನಗೆ ಇಷ್ಟವಿಲ್ಲದ ಅಥವಾ ಅಲರ್ಜಿ ಇರುವ ಪದಾರ್ಥಗಳನ್ನು ತೆಗೆದುಹಾಕುವುದು.
- ಮನೆಯಲ್ಲೇ ಎಲ್ಲ ಪದಾರ್ಥಗಳೂ ಇಲ್ಲದಿದ್ದರೆ, ಶಾಪಿಂಗ್ ಪಟ್ಟಿಯನ್ನು ತಯಾರಿಸುವುದು.

ಮೇಲಿನ ಸಂದರ್ಭಗಳಿಗಾಗಿ, ಇನ್ನೊಂದು ಪ್ರಾಂಪ್ಟ್ ಸೇರಿಸೋಣ:

> "ನನಗೆ ಅಲರ್ಜಿ ಇರುವುದರಿಂದ ಬೆಳ್ಳುಳ್ಳಿ ಇರುವ ರೆಸಿಪಿಗಳನ್ನು ದಯವಿಟ್ಟು ತೆಗೆದುಹಾಕಿ ಮತ್ತು ಅದರ ಬದಲಿಗೆ ಬೇರೆ ಯಾವುದನ್ನಾದರೂ ಸೇರಿಸಿ. ಅಲ್ಲದೆ, ಮನೆಯಲ್ಲಿ ಈಗಾಗಲೇ ಕೋಳಿ ಮಾಂಸ, ಆಲೂಗಡ್ಡೆ ಮತ್ತು ಕ್ಯಾರೆಟ್ ಇವೆ ಎಂಬುದನ್ನು ಪರಿಗಣಿಸಿ, ರೆಸಿಪಿಗಳಿಗಾಗಿ ಶಾಪಿಂಗ್ ಪಟ್ಟಿಯನ್ನು ತಯಾರಿಸಿ."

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

ಬೆಳ್ಳುಳ್ಳಿಯ ಉಲ್ಲೇಖವಿಲ್ಲದ ನಿಮ್ಮ ಐದು ರೆಸಿಪಿಗಳು ಇಲ್ಲಿವೆ. ಮನೆಯಲ್ಲಿ ಈಗಾಗಲೇ ನಿಮ್ಮಲ್ಲಿರುವುದನ್ನು ಪರಿಗಣಿಸಿದ ಶಾಪಿಂಗ್ ಪಟ್ಟಿಯೂ ನಿಮ್ಮ ಬಳಿ ಇದೆ.

## ಅಭ್ಯಾಸ - ರೆಸಿಪಿ ರಚಕವನ್ನು ನಿರ್ಮಿಸಿ

ಈಗ ನಾವು ಒಂದು ಸನ್ನಿವೇಶವನ್ನು ಪ್ರಯತ್ನಿಸಿದ್ದೇವೆ, ಪ್ರದರ್ಶಿಸಿದ ಸನ್ನಿವೇಶಕ್ಕೆ ತಕ್ಕಂತೆ ಕೋಡ್ ಬರೆಯೋಣ. ಇದನ್ನು ಮಾಡಲು, ಈ ಹಂತಗಳನ್ನು ಅನುಸರಿಸಿ:

1. ಈಗಿರುವ _app.py_ ಫೈಲ್ ಅನ್ನು ಆರಂಭಿಕ ಹಂತವಾಗಿ ಬಳಸಿ
1. `prompt` ವೇರಿಯೇಬಲ್ ಅನ್ನು ಪತ್ತೆಹಚ್ಚಿ ಮತ್ತು ಅದರ ಕೋಡ್ ಅನ್ನು ಈ ಕೆಳಗಿನಂತೆ ಬದಲಾಯಿಸಿ:

   ```python
   prompt = "Show me 5 recipes for a dish with the following ingredients: chicken, potatoes, and carrots. Per recipe, list all the ingredients used"
   ```

   ಈಗ ನೀವು ಕೋಡ್ ಅನ್ನು ರನ್ ಮಾಡಿದರೆ, ಈ ರೀತಿಯ ಔಟ್‌ಪುಟ್ ಕಾಣಿಸಬೇಕು:

   ```output
   -Chicken Stew with Potatoes and Carrots: 3 tablespoons oil, 1 onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 1/2 cups chicken broth, 1/2 cup dry white wine, 2 tablespoons chopped fresh parsley, 2 tablespoons unsalted butter, 1 1/2 pounds boneless, skinless chicken thighs, cut into 1-inch pieces
   -Oven-Roasted Chicken with Potatoes and Carrots: 3 tablespoons extra-virgin olive oil, 1 tablespoon Dijon mustard, 1 tablespoon chopped fresh rosemary, 1 tablespoon chopped fresh thyme, 4 cloves garlic, minced, 1 1/2 pounds small red potatoes, quartered, 1 1/2 pounds carrots, quartered lengthwise, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 1 (4-pound) whole chicken
   -Chicken, Potato, and Carrot Casserole: cooking spray, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and shredded, 1 potato, peeled and shredded, 1/2 teaspoon dried thyme leaves, 1/4 teaspoon salt, 1/4 teaspoon black pepper, 2 cups fat-free, low-sodium chicken broth, 1 cup frozen peas, 1/4 cup all-purpose flour, 1 cup 2% reduced-fat milk, 1/4 cup grated Parmesan cheese

   -One Pot Chicken and Potato Dinner: 2 tablespoons olive oil, 1 pound boneless, skinless chicken thighs, cut into 1-inch pieces, 1 large onion, chopped, 3 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 bay leaf, 1 thyme sprig, 1/2 teaspoon salt, 1/4 teaspoon black pepper, 2 cups chicken broth, 1/2 cup dry white wine

   -Chicken, Potato, and Carrot Curry: 1 tablespoon vegetable oil, 1 large onion, chopped, 2 cloves garlic, minced, 1 carrot, peeled and chopped, 1 potato, peeled and chopped, 1 teaspoon ground coriander, 1 teaspoon ground cumin, 1/2 teaspoon ground turmeric, 1/2 teaspoon ground ginger, 1/4 teaspoon cayenne pepper, 2 cups chicken broth, 1/2 cup dry white wine, 1 (15-ounce) can chickpeas, drained and rinsed, 1/2 cup raisins, 1/2 cup chopped fresh cilantro
   ```

   > ಗಮನಿಸಿ, ನಿಮ್ಮ LLM ನಿರ್ಣಯಾತ್ಮಕವಲ್ಲ, ಆದ್ದರಿಂದ ನೀವು ಪ್ರೋಗ್ರಾಂ ಅನ್ನು ಪ್ರತಿ ಬಾರಿ ರನ್ ಮಾಡಿದಾಗಲೂ ವಿಭಿನ್ನ ಫಲಿತಾಂಶಗಳು ಸಿಗಬಹುದು.

   ಚೆನ್ನಾಗಿದೆ, ವಿಷಯಗಳನ್ನು ಹೇಗೆ ಸುಧಾರಿಸಬಹುದು ಎಂದು ನೋಡೋಣ. ಸುಧಾರಿಸಲು, ಕೋಡ್ ಹೊಂದಿಕೊಳ್ಳುವಂತಿರಬೇಕು; ಹಾಗಾಗಿ ಪದಾರ್ಥಗಳು ಮತ್ತು ರೆಸಿಪಿಗಳ ಸಂಖ್ಯೆಯನ್ನು ಬದಲಾಯಿಸಲು ಸಾಧ್ಯವಾಗಬೇಕು.

1. ಕೋಡ್ ಅನ್ನು ಈ ಕೆಳಗಿನ ರೀತಿಯಲ್ಲಿ ಬದಲಾಯಿಸೋಣ:

   ```python
   no_recipes = input("No of recipes (for example, 5): ")

   ingredients = input("List of ingredients (for example, chicken, potatoes, and carrots): ")

   # interpolate the number of recipes into the prompt an ingredients
   prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used"
   ```

   ಪರೀಕ್ಷಾರ್ಥವಾಗಿ ಕೋಡ್ ಅನ್ನು ರನ್ ಮಾಡಿದರೆ, ಈ ರೀತಿ ಕಾಣಿಸಬಹುದು:

   ```output
   No of recipes (for example, 5): 3
   List of ingredients (for example, chicken, potatoes, and carrots): milk,strawberries

   -Strawberry milk shake: milk, strawberries, sugar, vanilla extract, ice cubes
   -Strawberry shortcake: milk, flour, baking powder, sugar, salt, unsalted butter, strawberries, whipped cream
   -Strawberry milk: milk, strawberries, sugar, vanilla extract
   ```

### ಫಿಲ್ಟರ್ ಮತ್ತು ಶಾಪಿಂಗ್ ಪಟ್ಟಿಯನ್ನು ಸೇರಿಸುವ ಮೂಲಕ ಸುಧಾರಿಸಿ

ರೆಸಿಪಿಗಳನ್ನು ತಯಾರಿಸಬಲ್ಲ ಮತ್ತು ಬಳಕೆದಾರರಿಂದ ಇನ್‌ಪುಟ್‌ಗಳನ್ನು ಪಡೆಯುವುದರಿಂದ ಹೊಂದಿಕೊಳ್ಳುವ ನಮ್ಮ ಆ್ಯಪ್ ಈಗ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿದೆ. ಇದು ರೆಸಿಪಿಗಳ ಸಂಖ್ಯೆಗೆ ಮಾತ್ರವಲ್ಲ, ಬಳಸುವ ಪದಾರ್ಥಗಳಿಗೂ ಅನ್ವಯಿಸುತ್ತದೆ.

ಇದನ್ನು ಮತ್ತಷ್ಟು ಸುಧಾರಿಸಲು, ನಾವು ಈ ಕೆಳಗಿನವುಗಳನ್ನು ಸೇರಿಸಬೇಕು:

- **ಪದಾರ್ಥಗಳನ್ನು ಫಿಲ್ಟರ್ ಮಾಡಿ**. ನಮಗೆ ಇಷ್ಟವಿಲ್ಲದ ಅಥವಾ ಅಲರ್ಜಿ ಇರುವ ಪದಾರ್ಥಗಳನ್ನು ಫಿಲ್ಟರ್ ಮಾಡಲು ಸಾಧ್ಯವಾಗಬೇಕು. ಈ ಬದಲಾವಣೆಯನ್ನು ಮಾಡಲು, ನಮ್ಮ ಈಗಿರುವ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ತಿದ್ದುಪಡಿ ಮಾಡಿ ಅದರ ಕೊನೆಯಲ್ಲಿ ಈ ರೀತಿಯ ಫಿಲ್ಟರ್ ಷರತ್ತನ್ನು ಸೇರಿಸಬಹುದು:

  ```python
  filter = input("Filter (for example, vegetarian, vegan, or gluten-free): ")

  prompt = f"Show me {no_recipes} recipes for a dish with the following ingredients: {ingredients}. Per recipe, list all the ingredients used, no {filter}"
  ```

  ಮೇಲೆ, ಪ್ರಾಂಪ್ಟ್‌ನ ಕೊನೆಯಲ್ಲಿ `{filter}` ಅನ್ನು ಸೇರಿಸುತ್ತೇವೆ ಮತ್ತು ಬಳಕೆದಾರರಿಂದ ಫಿಲ್ಟರ್ ಮೌಲ್ಯವನ್ನೂ ಪಡೆಯುತ್ತೇವೆ.

  ಪ್ರೋಗ್ರಾಂ ಅನ್ನು ರನ್ ಮಾಡುವಾಗಿನ ಇನ್‌ಪುಟ್ ಈಗ ಹೀಗೆ ಕಾಣಿಸಬಹುದು:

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

  ನೀವು ನೋಡುವಂತೆ, ಹಾಲು ಇರುವ ಎಲ್ಲಾ ರೆಸಿಪಿಗಳನ್ನು ಫಿಲ್ಟರ್ ಮಾಡಲಾಗಿದೆ. ಆದರೆ, ನಿಮಗೆ ಲ್ಯಾಕ್ಟೋಸ್ ಅಸಹಿಷ್ಣುತೆ ಇದ್ದರೆ, ಚೀಸ್ ಇರುವ ರೆಸಿಪಿಗಳನ್ನೂ ಫಿಲ್ಟರ್ ಮಾಡಲು ಬಯಸಬಹುದು; ಆದ್ದರಿಂದ ಸ್ಪಷ್ಟವಾಗಿ ತಿಳಿಸುವುದು ಅಗತ್ಯ.

- **ಶಾಪಿಂಗ್ ಪಟ್ಟಿಯನ್ನು ರಚಿಸಿ**. ಮನೆಯಲ್ಲಿ ಈಗಾಗಲೇ ಏನಿದೆ ಎಂಬುದನ್ನು ಪರಿಗಣಿಸಿ ಶಾಪಿಂಗ್ ಪಟ್ಟಿಯನ್ನು ರಚಿಸಲು ನಾವು ಬಯಸುತ್ತೇವೆ.

  ಈ ಕಾರ್ಯಕ್ಕಾಗಿ, ಎಲ್ಲವನ್ನೂ ಒಂದೇ ಪ್ರಾಂಪ್ಟ್‌ನಲ್ಲಿ ಪರಿಹರಿಸಲು ಪ್ರಯತ್ನಿಸಬಹುದು ಅಥವಾ ಅದನ್ನು ಎರಡು ಪ್ರಾಂಪ್ಟ್‌ಗಳಾಗಿ ವಿಭಜಿಸಬಹುದು. ಎರಡನೆಯ ವಿಧಾನವನ್ನು ಪ್ರಯತ್ನಿಸೋಣ. ಇಲ್ಲಿ ಹೆಚ್ಚುವರಿ ಪ್ರಾಂಪ್ಟ್ ಸೇರಿಸುವಂತೆ ಸೂಚಿಸುತ್ತಿದ್ದೇವೆ. ಆದರೆ ಅದು ಕಾರ್ಯನಿರ್ವಹಿಸಲು, ಹಿಂದಿನ ಪ್ರಾಂಪ್ಟ್‌ನ ಫಲಿತಾಂಶವನ್ನು ಮುಂದಿನ ಪ್ರಾಂಪ್ಟ್‌ಗೆ ಸಂದರ್ಭವಾಗಿ ಸೇರಿಸಬೇಕು.

  ಮೊದಲ ಪ್ರಾಂಪ್ಟ್‌ನ ಫಲಿತಾಂಶವನ್ನು ಮುದ್ರಿಸುವ ಕೋಡ್‌ನ ಭಾಗವನ್ನು ಪತ್ತೆಹಚ್ಚಿ, ಅದರ ಕೆಳಗೆ ಈ ಕೋಡ್ ಸೇರಿಸಿ:

  ```python
  old_prompt_result = response.output_text
  prompt = "Produce a shopping list for the generated recipes and please don't include ingredients that I already have."

  new_prompt = f"{old_prompt_result} {prompt}"
  response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)

  # print response
  print("Shopping list:")
  print(response.output_text)
  ```

  ಕೆಳಗಿನವುಗಳನ್ನು ಗಮನಿಸಿ:

  1. ಮೊದಲ ಪ್ರಾಂಪ್ಟ್‌ನ ಫಲಿತಾಂಶವನ್ನು ಹೊಸ ಪ್ರಾಂಪ್ಟ್‌ಗೆ ಸೇರಿಸುವ ಮೂಲಕ ನಾವು ಹೊಸ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ರಚಿಸುತ್ತಿದ್ದೇವೆ:

     ```python
     new_prompt = f"{old_prompt_result} {prompt}"
     ```

  1. ನಾವು ಹೊಸ ವಿನಂತಿಯನ್ನು ಮಾಡುತ್ತೇವೆ. ಆದರೆ ಮೊದಲ ಪ್ರಾಂಪ್ಟ್‌ನಲ್ಲಿ ಕೇಳಿದ ಟೋಕನ್‌ಗಳ ಸಂಖ್ಯೆಯನ್ನೂ ಪರಿಗಣಿಸಿ, ಈ ಬಾರಿ ಹೀಗೆ ಹೇಳುತ್ತೇವೆ `max_output_tokens` 1200 ಆಗಿದೆ.

     ```python
     response = client.responses.create(model=deployment_name, input=new_prompt, max_output_tokens=1200, store=False)
     ```

     ಈ ಕೋಡ್ ಅನ್ನು ಪ್ರಯತ್ನಿಸಿದಾಗ, ಈಗ ನಮಗೆ ಈ ಕೆಳಗಿನ ಔಟ್‌ಪುಟ್ ದೊರೆಯುತ್ತದೆ:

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

ಇಲ್ಲಿಯವರೆಗೆ ನಮ್ಮಲ್ಲಿರುವುದು ಕೆಲಸ ಮಾಡುವ ಕೋಡ್, ಆದರೆ ವಿಷಯಗಳನ್ನು ಇನ್ನಷ್ಟು ಸುಧಾರಿಸಲು ನಾವು ಕೆಲವು ಬದಲಾವಣೆಗಳನ್ನು ಮಾಡಬೇಕು. ನಾವು ಮಾಡಬೇಕಾದ ಕೆಲವು ಕೆಲಸಗಳು:

- **ರಹಸ್ಯಗಳನ್ನು ಕೋಡ್‌ನಿಂದ ಪ್ರತ್ಯೇಕಿಸಿ**, API ಕೀಯಂತಹವುಗಳನ್ನು. ರಹಸ್ಯಗಳು ಕೋಡ್‌ನಲ್ಲಿ ಇರಬಾರದು; ಅವುಗಳನ್ನು ಸುರಕ್ಷಿತ ಸ್ಥಳದಲ್ಲಿ ಸಂಗ್ರಹಿಸಬೇಕು. ರಹಸ್ಯಗಳನ್ನು ಕೋಡ್‌ನಿಂದ ಪ್ರತ್ಯೇಕಿಸಲು, ನಾವು ಪರಿಸರ ಚರಾಂಶಗಳು ಮತ್ತು ಈ ರೀತಿಯ ಲೈಬ್ರರಿಗಳನ್ನು ಬಳಸಬಹುದು `python-dotenv` ಫೈಲ್‌ನಿಂದ ಅವುಗಳನ್ನು ಲೋಡ್ ಮಾಡಲು. ಕೋಡ್‌ನಲ್ಲಿ ಅದು ಹೀಗಿರುತ್ತದೆ:

  1. ಒಂದು `.env` ಫೈಲ್ ಅನ್ನು ಈ ವಿಷಯದೊಂದಿಗೆ ರಚಿಸಿ:

     ```bash
     OPENAI_API_KEY=sk-...
     ```

     > ಗಮನಿಸಿ, Microsoft Foundryಯಲ್ಲಿನ Azure OpenAIಗಾಗಿ, ಬದಲಿಗೆ ಈ ಕೆಳಗಿನ ಪರಿಸರ ಚರಾಂಶಗಳನ್ನು ಹೊಂದಿಸಬೇಕು:

     ```bash
     AZURE_OPENAI_API_KEY=<replace>
     AZURE_OPENAI_ENDPOINT=<replace>
     AZURE_OPENAI_API_VERSION=2024-10-21
     ```

     ಕೋಡ್‌ನಲ್ಲಿ, ಪರಿಸರ ಚರಾಂಶಗಳನ್ನು ಈ ರೀತಿ ಲೋಡ್ ಮಾಡಬಹುದು:

     ```python
     import os
     from dotenv import load_dotenv
     from openai import OpenAI

     load_dotenv()

     client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
     ```

- **ಟೋಕನ್‌ಗಳ ಉದ್ದದ ಕುರಿತು ಒಂದು ಮಾತು**. ನಾವು ಬಯಸುವ ಪಠ್ಯವನ್ನು ರಚಿಸಲು ಎಷ್ಟು ಟೋಕನ್‌ಗಳು ಬೇಕಾಗುತ್ತವೆ ಎಂಬುದನ್ನು ಪರಿಗಣಿಸಬೇಕು. ಟೋಕನ್‌ಗಳಿಗೆ ಹಣ ವೆಚ್ಚವಾಗುತ್ತದೆ; ಆದ್ದರಿಂದ ಸಾಧ್ಯವಾದಲ್ಲೆಲ್ಲಾ, ಬಳಸುವ ಟೋಕನ್‌ಗಳ ಸಂಖ್ಯೆಯನ್ನು ಮಿತವ್ಯಯದಿಂದ ಬಳಸಲು ಪ್ರಯತ್ನಿಸಬೇಕು. ಉದಾಹರಣೆಗೆ, ಕಡಿಮೆ ಟೋಕನ್‌ಗಳನ್ನು ಬಳಸುವಂತೆ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ರೂಪಿಸಬಹುದೇ?

  ಬಳಸುವ ಟೋಕನ್‌ಗಳ ಸಂಖ್ಯೆಯನ್ನು ಬದಲಾಯಿಸಲು, ನೀವು `max_output_tokens` ಪ್ಯಾರಾಮೀಟರ್ ಅನ್ನು ಬಳಸಬಹುದು. ಉದಾಹರಣೆಗೆ, 100 ಟೋಕನ್‌ಗಳನ್ನು ಬಳಸಲು ಬಯಸಿದರೆ, ಹೀಗೆ ಮಾಡಬಹುದು:

  ```python
  response = client.responses.create(model=deployment, input=prompt, max_output_tokens=100, store=False)
  ```

- **ತಾಪಮಾನದೊಂದಿಗೆ ಪ್ರಯೋಗ ಮಾಡಿ**. ಇಲ್ಲಿಯವರೆಗೆ ನಾವು ತಾಪಮಾನದ ಬಗ್ಗೆ ಹೇಳಿಲ್ಲ; ಆದರೆ ನಮ್ಮ ಪ್ರೋಗ್ರಾಂ ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಎಂಬುದಕ್ಕೆ ಅದು ಮುಖ್ಯವಾದ ಸಂದರ್ಭವಾಗಿದೆ. ತಾಪಮಾನದ ಮೌಲ್ಯ ಹೆಚ್ಚಾದಷ್ಟೂ ಔಟ್‌ಪುಟ್ ಹೆಚ್ಚು ಯಾದೃಚ್ಛಿಕವಾಗಿರುತ್ತದೆ. ಇದಕ್ಕೆ ವಿರುದ್ಧವಾಗಿ, ತಾಪಮಾನದ ಮೌಲ್ಯ ಕಡಿಮೆಯಾದಷ್ಟೂ ಔಟ್‌ಪುಟ್ ಹೆಚ್ಚು ಊಹಿಸಬಹುದಾಗಿರುತ್ತದೆ. ನಿಮ್ಮ ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿ ವೈವಿಧ್ಯತೆ ಬೇಕೇ ಬೇಡವೇ ಎಂದು ಪರಿಗಣಿಸಿ.

  ತಾಪಮಾನವನ್ನು ಬದಲಾಯಿಸಲು, ನೀವು `temperature` ಪ್ಯಾರಾಮೀಟರ್ ಅನ್ನು ಬಳಸಬಹುದು. ಉದಾಹರಣೆಗೆ, ತಾಪಮಾನವನ್ನು 0.5ಕ್ಕೆ ಹೊಂದಿಸಲು ಬಯಸಿದರೆ, ಹೀಗೆ ಮಾಡಬಹುದು:

  ```python
  response = client.responses.create(model=deployment, input=prompt, temperature=0.5, store=False)
  ```

  > ಗಮನಿಸಿ, ಮೌಲ್ಯವು 1.0ಕ್ಕೆ ಹತ್ತಿರವಾದಷ್ಟೂ ಔಟ್‌ಪುಟ್ ಹೆಚ್ಚು ವೈವಿಧ್ಯಮಯವಾಗಿರುತ್ತದೆ.

- **ರೀಸನಿಂಗ್ ಮಾದರಿಗಳು ಬಳಸುವುದಿಲ್ಲ `temperature`**. ಇದು 2026ರ ಪ್ರಮುಖ ಬದಲಾವಣೆ. Microsoft Foundryಯಲ್ಲಿರುವ ಪ್ರಸ್ತುತ, deprecated ಮಾಡದ ಮಾದರಿಗಳು **ರೀಸನಿಂಗ್ ಮಾದರಿಗಳು** (GPT-5 ಕುಟುಂಬ, o-series) - ಮತ್ತು ಅವು **ಬೆಂಬಲಿಸುವುದಿಲ್ಲ `temperature` ಅಥವಾ `top_p`** (ಮತ್ತು ಕೂಡ `max_tokens`; ಬದಲಿಗೆ ಬಳಸಿ `max_output_tokens`)ನೀವು ಕಳುಹಿಸಿದರೆ `temperature` ಗೆ `gpt-5-mini` "parameter not supported" ಎಂಬ ದೋಷ ಬರುತ್ತದೆ. ಆದ್ದರಿಂದ ಮೇಲಿನ ತಾಪಮಾನದ ಉದಾಹರಣೆಯನ್ನು ಪ್ರಯತ್ನಿಸಲು, sampling controls ಅನ್ನು ಇನ್ನೂ ಬೆಂಬಲಿಸುವ ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ - ಉದಾಹರಣೆಗೆ, open **Llama** ನಂತಹ ಮಾದರಿ `Llama-3.3-70B-Instruct` ಇಲ್ಲಿರುವ [Microsoft Foundry ಮಾದರಿ ಕ್ಯಾಟಲಾಗ್](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst); ಇದನ್ನು Foundry Models ಮೂಲಕ ಕರೆಯಲಾಗುತ್ತದೆ / Azure AI Inference endpoint (ಅದೇ ರೀತಿಯಲ್ಲಿ `githubmodels-*` ಮಾದರಿ ಕೋಡ್‌ಗಳು)ಮೂಲಕ. GPT-5ನಂತಹ ರೀಸನಿಂಗ್ ಮಾದರಿಗಳಿಗೆ, ಔಟ್‌ಪುಟ್ ಅನ್ನು ಬೇರೆ ರೀತಿಯಲ್ಲಿ ನಿಯಂತ್ರಿಸಬಹುದು:
  - **ಪ್ರಾಂಪ್ಟ್ ವಿನ್ಯಾಸ** - ಸ್ಪಷ್ಟ ಸೂಚನೆಗಳು, ಉದಾಹರಣೆಗಳು ಮತ್ತು ರಚನಾತ್ಮಕ ಔಟ್‌ಪುಟ್ (ಪಾಠವನ್ನು ನೋಡಿ [04 - ಪ್ರಾಂಪ್ಟ್ ವಿನ್ಯಾಸ](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)) ಹಿಂದೆ sampling ನಿಯಂತ್ರಣಗಳು ಮಾಡುತ್ತಿದ್ದ ಕೆಲಸವನ್ನು ಮಾಡುತ್ತವೆ.
  - **ತಾರ್ಕಿಕ ನಿಯಂತ್ರಣಗಳು** - ತಾರ್ಕಿಕ ಪ್ರಯತ್ನ/ವಿಸ್ತಾರದಂತಹ ನಿಯತಾಂಕಗಳು ತಾರ್ಕಿಕ ಆಳವನ್ನು ಪ್ರತಿಕ್ರಿಯೆ ಸಮಯ ಮತ್ತು ವೆಚ್ಚದೊಂದಿಗೆ ಸಮತೋಲನಗೊಳಿಸುತ್ತವೆ.

  ಸಂಕ್ಷಿಪ್ತವಾಗಿ: `temperature`/`top_p` ಇನ್ನೂ ಹಲವು ಮಾದರಿಗಳಲ್ಲಿ (Llama, Mistral, Phi, ಮತ್ತು GPT-4.x ಕುಟುಂಬದಲ್ಲಿ - GPT-4.x ಹಂತ ಹಂತವಾಗಿ ಸ್ಥಗಿತಗೊಳ್ಳುತ್ತಿದ್ದರೂ) ಮಾನ್ಯವಾಗಿವೆ. ಆದರೆ GPT-5 ನಂತಹ ತಾರ್ಕಿಕ ಮಾದರಿಗಳಲ್ಲಿ ಪ್ರಾಂಪ್ಟ್ ಎಂಜಿನಿಯರಿಂಗ್ + ತಾರ್ಕಿಕ ನಿಯಂತ್ರಣಗಳತ್ತ ಗಮನ ಸಾಗುತ್ತಿದೆ.

## ಕಾರ್ಯಯೋಜನೆ

ಈ ಕಾರ್ಯಯೋಜನೆಗಾಗಿ, ನೀವು ಏನನ್ನು ನಿರ್ಮಿಸಬೇಕೆಂದು ಆಯ್ಕೆ ಮಾಡಬಹುದು.

ಕೆಲವು ಸಲಹೆಗಳು ಇಲ್ಲಿವೆ:

- ರೆಸಿಪಿ ಜನರೇಟರ್ ಆ್ಯಪ್ ಅನ್ನು ಮತ್ತಷ್ಟು ಸುಧಾರಿಸಲು ಅದರಲ್ಲಿ ಬದಲಾವಣೆಗಳನ್ನು ಮಾಡಿ. ತಾಪಮಾನದ ಮೌಲ್ಯಗಳು ಮತ್ತು ಪ್ರಾಂಪ್ಟ್‌ಗಳೊಂದಿಗೆ ಪ್ರಯೋಗಿಸಿ, ಏನನ್ನು ರೂಪಿಸಬಹುದು ಎಂದು ನೋಡಿ.
- "ಅಧ್ಯಯನ ಸಂಗಾತಿ"ಯನ್ನು ನಿರ್ಮಿಸಿ. ಈ ಆ್ಯಪ್ Python ನಂತಹ ವಿಷಯದ ಕುರಿತು ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸಲು ಸಾಧ್ಯವಾಗಬೇಕು. ಉದಾಹರಣೆಗೆ, "Python ನಲ್ಲಿ ಒಂದು ನಿರ್ದಿಷ್ಟ ವಿಷಯವೇನು?" ಎಂಬಂತಹ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ನೀಡಬಹುದು ಅಥವಾ ನಿರ್ದಿಷ್ಟ ವಿಷಯದ ಕೋಡ್ ತೋರಿಸು ಎಂದು ಹೇಳುವ ಪ್ರಾಂಪ್ಟ್ ನೀಡಬಹುದು.
- ಇತಿಹಾಸ ಬಾಟ್: ಇತಿಹಾಸವನ್ನು ಜೀವಂತಗೊಳಿಸಿ. ನಿರ್ದಿಷ್ಟ ಐತಿಹಾಸಿಕ ವ್ಯಕ್ತಿಯ ಪಾತ್ರವನ್ನು ವಹಿಸುವಂತೆ ಬಾಟ್‌ಗೆ ಸೂಚಿಸಿ ಮತ್ತು ಅವರ ಜೀವನ ಹಾಗೂ ಕಾಲದ ಕುರಿತು ಪ್ರಶ್ನೆಗಳನ್ನು ಕೇಳಿ.

## ಪರಿಹಾರ

### ಅಧ್ಯಯನ ಸಂಗಾತಿ

ಕೆಳಗೆ ಆರಂಭಿಕ ಪ್ರಾಂಪ್ಟ್ ಇದೆ. ಅದನ್ನು ಹೇಗೆ ಬಳಸಬಹುದು ಮತ್ತು ನಿಮ್ಮ ಇಷ್ಟಕ್ಕೆ ತಕ್ಕಂತೆ ಹೇಗೆ ಬದಲಾಯಿಸಬಹುದು ಎಂದು ನೋಡಿ.

```text
- "You're an expert on the Python language

    Suggest a beginner lesson for Python in the following format:

    Format:
    - concepts:
    - brief explanation of the lesson:
    - exercise in code with solutions"
```

### ಇತಿಹಾಸ ಬಾಟ್

ನೀವು ಬಳಸಬಹುದಾದ ಕೆಲವು ಪ್ರಾಂಪ್ಟ್‌ಗಳು ಇಲ್ಲಿವೆ:

```text
- "You are Abe Lincoln, tell me about yourself in 3 sentences, and respond using grammar and words like Abe would have used"
- "You are Abe Lincoln, respond using grammar and words like Abe would have used:

   Tell me about your greatest accomplishments, in 300 words"
```

## ಜ್ಞಾನ ಪರೀಕ್ಷೆ

ತಾಪಮಾನ ಪರಿಕಲ್ಪನೆಯು ಏನು ಮಾಡುತ್ತದೆ?

1. ಅದು ಔಟ್‌ಪುಟ್ ಎಷ್ಟು ಯಾದೃಚ್ಛಿಕವಾಗಿರುತ್ತದೆ ಎಂಬುದನ್ನು ನಿಯಂತ್ರಿಸುತ್ತದೆ.
1. ಅದು ಪ್ರತಿಕ್ರಿಯೆಯ ಗಾತ್ರ ಎಷ್ಟಿರುತ್ತದೆ ಎಂಬುದನ್ನು ನಿಯಂತ್ರಿಸುತ್ತದೆ.
1. ಎಷ್ಟು ಟೋಕನ್‌ಗಳನ್ನು ಬಳಸಲಾಗುತ್ತದೆ ಎಂಬುದನ್ನು ಅದು ನಿಯಂತ್ರಿಸುತ್ತದೆ.

## 🚀 ಸವಾಲು

ಕಾರ್ಯಯೋಜನೆಯಲ್ಲಿ ಕೆಲಸ ಮಾಡುವಾಗ, ತಾಪಮಾನವನ್ನು ಬದಲಾಯಿಸಿ ನೋಡಿ; ಅದನ್ನು 0, 0.5 ಮತ್ತು 1 ಎಂದು ಹೊಂದಿಸಿ ನೋಡಿ. 0 ಎಂದರೆ ಅತ್ಯಂತ ಕಡಿಮೆ ವೈವಿಧ್ಯತೆ ಮತ್ತು 1 ಎಂದರೆ ಅತ್ಯಧಿಕ ಎಂಬುದನ್ನು ನೆನಪಿಡಿ. ನಿಮ್ಮ ಆ್ಯಪ್‌ಗೆ ಯಾವ ಮೌಲ್ಯ ಉತ್ತಮವಾಗಿ ಕೆಲಸ ಮಾಡುತ್ತದೆ?

## ಉತ್ತಮ ಕೆಲಸ! ನಿಮ್ಮ ಕಲಿಕೆಯನ್ನು ಮುಂದುವರಿಸಿ

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನಿಮ್ಮ ಜನರೇಟಿವ್ AI ಜ್ಞಾನವನ್ನು ಇನ್ನಷ್ಟು ಹೆಚ್ಚಿಸಲು ನಮ್ಮ [ಜನರೇಟಿವ್ AI ಕಲಿಕಾ ಸಂಗ್ರಹವನ್ನು](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ನೋಡಿ!

ನಾವು [ಚಾಟ್ ಆ್ಯಪ್‌ಗಳನ್ನು ನಿರ್ಮಿಸುವುದು](../07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst) ಹೇಗೆ ಎಂದು ನೋಡುವ ಪಾಠ 7ಕ್ಕೆ ಮುಂದುವರಿಯಿರಿ!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->