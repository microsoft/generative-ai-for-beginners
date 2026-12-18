# Mistral ಮಾದರಿಗಳೊಂದಿಗೆ ನಿರ್ಮಾಣ 

## ಪರಿಚಯ 

ಈ ಪಾಠದಲ್ಲಿ ಒಳಗೊಂಡಿರುವ ವಿಷಯಗಳು: 
- ವಿಭಿನ್ನ Mistral ಮಾದರಿಗಳನ್ನು ಅನ್ವೇಷಿಸುವುದು 
- ಪ್ರತಿಯೊಂದು ಮಾದರಿಯ ಬಳಕೆಯ ಸಂದರ್ಭಗಳು ಮತ್ತು ಸನ್ನಿವೇಶಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು 
- ಪ್ರತಿಯೊಂದು ಮಾದರಿಯ ವಿಶಿಷ್ಟ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ತೋರಿಸುವ ಕೋಡ್ ಉದಾಹರಣೆಗಳನ್ನು ಅನ್ವೇಷಿಸುವುದು. 

## Mistral ಮಾದರಿಗಳು 

ಈ ಪಾಠದಲ್ಲಿ, ನಾವು 3 ವಿಭಿನ್ನ Mistral ಮಾದರಿಗಳನ್ನು ಅನ್ವೇಷಿಸುತ್ತೇವೆ: 
**Mistral Large**, **Mistral Small** ಮತ್ತು **Mistral Nemo**. 

ಕೆಳಗಿನ ಹೋಸ್ಟ್ ಮಾಡಿದ Mistral ಅಭ್ಯಾಸಗಳನ್ನು ಆರು ತಿಂಗಳ ಪರಿಶೀಲನಾ ಅವಧಿಯೆಲ್ಲ ಬಳಸುವ ಮೊದಲು ಅವುಗಳ ಜೀವನಚಕ್ರವನ್ನು ನವೀಕರಿಸಬೇಕು. ಪರಿಶೀಲಿಸಿದಂತೆ, **11 ಡಿಸೆಂಬರ್ 2026ರಂದು**, `Mistral-Large-3` ಮುನ್ನೋಟ ಹಂತದಲ್ಲಿದೆ, ಆದರೆ ಪ್ರಕಟಿತ ನಿವೃತ್ತಿ ದಿನಾಂಕವಿಲ್ಲ; ಮತ್ತು `mistral-small-2503` ಈಗಾಗಲೇ ಅಸಮ್ಮತಿಸಲಾಗಿದೆ ಮತ್ತು ನಿವೃತ್ತಿಯಾಗುವುದು **15 ಫೆಬ್ರವರಿ 2027ರಂದು**. ನಿಯೋಜಿಸುವ ಮೊದಲು [ಒದಗಿಸುವವರ ಜೀವನಚಕ್ರ ಪರಿಶೀಲನೆ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) ನೋಡಿ.

ಹೊಂದಾಣಿಕೆಯ Mistral ಪರ್ಯಾಯವನ್ನು ಪರಿಶೀಲಿಸುವವರೆಗೆ ಪಠ್ಯ ರಚನೆಯ ಮಾದರಿ ಆಯ್ಕೆಗಳು ಬದಲಾಗುವುದಿಲ್ಲ. ಸೂಚಿಸಲಾದ Small ಪರ್ಯಾಯವಾದ `mistralai-mistral-small-4-119b-2603`, ನಿರ್ವಹಿತ ಗಣನೆಯನ್ನು ಬಳಸುತ್ತದೆ. ಈ [ನಿರ್ವಹಿತ ಗಣನೆಯ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) ಅದೇ `/openai/v1/` ವಿನಂತಿಯ ಸ್ವರೂಪವನ್ನು ದಾಖಲಿಸುತ್ತದೆ, ಆದರೆ ವಿನಂತಿಗಳು ಇದನ್ನು ಬಳಸಬೇಕು: **ನಿಯೋಜನೆಯ ಹೆಸರು**, ಕ್ಯಾಟಲಾಗ್ ಮಾದರಿ ID ಅಲ್ಲ. ಈ ಸಾಮಾನ್ಯ API ಸ್ವರೂಪವು ಈ ನಿರ್ದಿಷ್ಟ ಮಾದರಿಯ ಸ್ಯಾಂಪ್ಲಿಂಗ್ ವರ್ತನೆ ಅಥವಾ ಬೆಂಬಲವು **11 ಜೂನ್ 2027ರವರೆಗೆ**.

ಹೋಸ್ಟ್ ಮಾಡಿದ ಅಭ್ಯಾಸವನ್ನು ಮತ್ತೆ ಕಾರ್ಯಗತಗೊಳಿಸಲು, ನಿರ್ವಾಹಕರು ಅನುಮೋದಿತ Mistral ಮಾದರಿ/ಆವೃತ್ತಿ ಮತ್ತು ರನ್‌ಟೈಮ್ ಟೆಂಪ್ಲೇಟ್, ನಿರ್ವಹಿತ-ಗಣನೆಯ ವೇಗವರ್ಧಕ ಕೋಟಾ, ಇನ್‌ಫರೆನ್ಸ್ ಬಜೆಟ್ ಮತ್ತು ಆ ಹೋಸ್ಟಿಂಗ್ ಮಾರ್ಗಕ್ಕೆ ಸಂಬಂಧಿಸಿದ ಜೀವನಚಕ್ರದ ಸಾಕ್ಷ್ಯವನ್ನು ಪಡೆಯಬೇಕು. ನಿರ್ವಹಿತ ಗಣನೆಯು ಹಂಚಿಕೆ ಮಾಡಿದ ವೇಗವರ್ಧಕಗಳಿಗೆ ಶುಲ್ಕ ವಿಧಿಸುತ್ತದೆ ಮತ್ತು ಪ್ರಸ್ತುತ ಹೋಸ್ಟ್ ಮಾಡಿದ ಆಯ್ಕೆಗಿಂತ ಭಿನ್ನವಾದ ವಿಷಯ-ಫಿಲ್ಟರಿಂಗ್ ಜವಾಬ್ದಾರಿಗಳನ್ನು ಹೊಂದಿದೆ; ಹಳೆಯ ಮಾದರಿ ಹೆಸರನ್ನು ಕೆಲಸ ಮಾಡಿಸಲು ಮಾತ್ರ ಅದನ್ನು ಒದಗಿಸಬೇಡಿ. `mistral-large-4-latest` ಪರಿಶೀಲಿಸಿದ ವೇಳಾಪಟ್ಟಿಯಲ್ಲಿಯೂ ಮುನ್ನೋಟ ಹಂತದಲ್ಲಿದೆ, ಆದ್ದರಿಂದ ದಾಖಲಿತ ಆರು ತಿಂಗಳ ಪರ್ಯಾಯವಲ್ಲ. ಸ್ಥಳೀಯ NeMo/Large ಟೋಕನೈಸರ್ ಅಭ್ಯಾಸಗಳು ಪ್ರತ್ಯೇಕವಾಗಿವೆ: ಹೋಸ್ಟ್ ಮಾಡಿದ ಆಯ್ಕೆಯ ನಿವೃತ್ತಿಯಿಂದ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿದ ಟೋಕನೈಸರ್ ಫೈಲ್‌ಗಳು ನಿವೃತ್ತಿಯಾಗುವುದಿಲ್ಲ.

Foundry Local ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ `mistral-nemo-12b-instruct`ಸೇರಿದೆ. 11 ಡಿಸೆಂಬರ್ 2026ರಂದು,
ನಾವು ಅದರ CPU ರೂಪಾಂತರವನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿದೆವು, `mistral-nemo-12b-instruct-generic-cpu:1` (ಸುಮಾರು
7 GB)ಗಾತ್ರದದನ್ನು, Foundry Local CLI 0.14.0 ಮತ್ತು runtime package 2.4.1 ಬಳಸಿ ಪರೀಕ್ಷಿಸಿದೆವು. ಅದು
ಒಂದು ಚಿಕ್ಕ ಪ್ರಾಂಪ್ಟ್‌ಗೆ ಉತ್ತರಿಸಿತು ಮತ್ತು ಒಂದು ವಾಕ್ಯಭಾಗವನ್ನು ಸ್ಪ್ಯಾನಿಷ್‌ಗೆ ಅನುವಾದಿಸಿತು. ಮಾದರಿಗೆ ಫಂಕ್ಷನ್ ಟೂಲ್ ಒದಗಿಸಿದ ವಿನಂತಿಯು
ಸರ್ವರ್ ದೋಷದೊಂದಿಗೆ ವಿಫಲವಾಯಿತು; ಆದ್ದರಿಂದ ಈ ಬಿಡುಗಡೆಯಲ್ಲಿ ಈ ರೂಪಾಂತರದೊಂದಿಗೆ
ಸ್ಥಳೀಯ ಟೂಲ್ ಕರೆ ಮಾಡುವಿಕೆಯನ್ನು ಅವಲಂಬಿಸಬೇಡಿ. ಈ ಚಿಕ್ಕ ಪರೀಕ್ಷೆಗಳು
Large ಮತ್ತು/Small ನಡುವಿನ ಹೋಲಿಕೆಯನ್ನು ಅಥವಾ ಸಂಪೂರ್ಣ ರಿಟ್ರೀವಲ್ ಅಭ್ಯಾಸವನ್ನು ದೃಢೀಕರಿಸುವುದಿಲ್ಲ. ಈ
[ಸ್ಥಳೀಯ ಹೊಂದಾಣಿಕೆ ಮ್ಯಾಟ್ರಿಕ್ಸ್](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
ಈ ಸಾಮರ್ಥ್ಯ ಮತ್ತು ಜೀವನಚಕ್ರದ ಮಿತಿಗಳನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ದಾಖಲಿಸುತ್ತದೆ.

> **ಸೂಚನೆ:** GitHub Models ಅನ್ನು 2026ರ ಜುಲೈ ಅಂತ್ಯದಲ್ಲಿ ನಿವೃತ್ತಿಗೊಳಿಸಲಾಯಿತು, ಆದ್ದರಿಂದ ಈ ಪಾಠದಲ್ಲಿ Microsoft Foundry Models ಬಳಸಲಾಗಿದೆ. AI ಮಾದರಿಗಳೊಂದಿಗೆ ಪ್ರೋಟೋಟೈಪ್ ಮಾಡಲು [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ಬಳಸುವ ಕುರಿತು ಹೆಚ್ಚಿನ ವಿವರಗಳು ಇಲ್ಲಿವೆ. 


## Mistral Large 3
Mistral Large 3 ಪ್ರಸ್ತುತ Mistral‌ನ ಪ್ರಮುಖ ಮಾದರಿಯಾಗಿದ್ದು, ಉದ್ಯಮ ಬಳಕೆಗೆ ವಿನ್ಯಾಸಗೊಳಿಸಲಾಗಿದೆ. Microsoft Foundryಯಲ್ಲಿ ಇದು ಈ ಮಾದರಿ IDಯೊಂದಿಗೆ ಲಭ್ಯವಿದೆ `Mistral-Large-3`.

> **ಸೂಚನೆ:** ಈ ಪಾಠದ ಹಿಂದಿನ ಆವೃತ್ತಿಗಳಲ್ಲಿ Mistral Large 2 ಬಳಸಲಾಗುತ್ತಿತ್ತು (`Mistral-large-2407`). ಆ ಮಾದರಿ ಮತ್ತು ಅದರ ಉತ್ತರಾಧಿಕಾರಿ `Mistral-large-2411` Microsoft Foundryಯಿಂದ ನಿವೃತ್ತಿಗೊಳಿಸಲಾಗಿದೆ, ಆದ್ದರಿಂದ ಈಗ ಉದಾಹರಣೆಗಳಲ್ಲಿ Mistral Large 3 ಬಳಸಲಾಗುತ್ತದೆ.

ಹಿಂದಿನ Mistral Large ಆವೃತ್ತಿಗಳಿಗೆ ಹೋಲಿಸಿದರೆ, ಈ ಮಾದರಿಯ ವೈಶಿಷ್ಟ್ಯಗಳು:
-  ದೊಡ್ಡ ಸಂದರ್ಭ ವಿಂಡೋ - ಗರಿಷ್ಠ 256k ಟೋಕನ್‌ಗಳು
-  Sparse Mixture-of-Experts ಬಳಸಿ Apache 2.0 License ಅಡಿಯಲ್ಲಿ ಮುಕ್ತ ತೂಕಗಳು (MoE) ವಾಸ್ತುಶಿಲ್ಪ
-  ಬಲವಾದ ಬಹುಭಾಷಾ ಕಾರ್ಯಕ್ಷಮತೆ - ಒಳಗೊಂಡಿರುವ ಭಾಷೆಗಳು: ಇಂಗ್ಲಿಷ್, ಫ್ರೆಂಚ್, ಜರ್ಮನ್, ಸ್ಪ್ಯಾನಿಷ್, ಇಟಾಲಿಯನ್, ಪೋರ್ಚುಗೀಸ್, ಡಚ್, ರಷ್ಯನ್, ಚೈನೀಸ್, ಜಪಾನೀಸ್, ಕೊರಿಯನ್, ಅರೇಬಿಕ್ ಮತ್ತು ಹಿಂದಿ.

ಈ ವೈಶಿಷ್ಟ್ಯಗಳಿಂದಾಗಿ, Mistral Large ಈ ಕೆಳಗಿನ ಕಾರ್ಯಗಳಲ್ಲಿ ಅತ್ಯುತ್ತಮವಾಗಿದೆ: 
- *ರಿಟ್ರೀವಲ್ ಆಗ್ಮೆಂಟೆಡ್ ಜನರೇಶನ್ (RAG)* - ದೊಡ್ಡ ಸಂದರ್ಭ ವಿಂಡೋ ಕಾರಣದಿಂದ
- *ಫಂಕ್ಷನ್ ಕರೆ ಮಾಡುವಿಕೆ* - ಈ ಮಾದರಿಯಲ್ಲಿ ಅಂತರ್ನಿರ್ಮಿತ ಫಂಕ್ಷನ್ ಕರೆ ಮಾಡುವಿಕೆ ಇದೆ; ಇದು ಬಾಹ್ಯ ಟೂಲ್‌ಗಳು ಮತ್ತು APIಗಳೊಂದಿಗೆ ಏಕೀಕರಣಕ್ಕೆ ಅವಕಾಶ ನೀಡುತ್ತದೆ. ಈ ಕರೆಗಳನ್ನು ಸಮಾನಾಂತರವಾಗಿ ಅಥವಾ ಒಂದರ ನಂತರ ಒಂದರಂತೆ ಅನುಕ್ರಮವಾಗಿ ಮಾಡಬಹುದು. 
- *ಕೋಡ್ ರಚನೆ* - ಈ ಮಾದರಿಯು Python, Java, TypeScript ಮತ್ತು C++ ಕೋಡ್ ರಚನೆಯಲ್ಲಿ ಅತ್ಯುತ್ತಮವಾಗಿದೆ. 

### Mistral Large 3 ಬಳಸಿ RAG ಉದಾಹರಣೆ 

ಈ ಉದಾಹರಣೆಯಲ್ಲಿ, ಪಠ್ಯ ದಾಖಲೆಯ ಮೇಲೆ RAG ಮಾದರಿಯನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಲು ನಾವು Mistral Large 3 ಬಳಸುತ್ತಿದ್ದೇವೆ. ಪ್ರಶ್ನೆಯನ್ನು ಕೊರಿಯನ್ ಭಾಷೆಯಲ್ಲಿ ಬರೆಯಲಾಗಿದ್ದು, ಕಾಲೇಜಿಗೆ ಹೋಗುವ ಮೊದಲು ಲೇಖಕರು ಏನು ಮಾಡುತ್ತಿದ್ದರು ಎಂದು ಕೇಳುತ್ತದೆ. 

ಇದು `text-embedding-3-small` (Azure ಆವೃತ್ತಿಯನ್ನು `1`) ದಾಖಲೆ ಮತ್ತು ಪ್ರಶ್ನೆ ಎರಡಕ್ಕೂ ಎಂಬೆಡಿಂಗ್‌ಗಳನ್ನು ರಚಿಸಲು ಬಳಸುತ್ತದೆ. ಒಂದು **ಎಂಬೆಡಿಂಗ್** ಎಂಬುದು ಪಠ್ಯದ ಅರ್ಥವನ್ನು ಪ್ರತಿನಿಧಿಸುವ ಸಂಖ್ಯೆಗಳ ಪಟ್ಟಿಯಾಗಿದೆ; FAISS ಆ ಪಟ್ಟಿಗಳಲ್ಲಿ ಹೋಲುವ ಭಾಗಗಳನ್ನು ಹುಡುಕುತ್ತದೆ. ಇದು ಹೋಸ್ಟ್ ಮಾಡಿದ Cohere `embed-v-4-0` ಆಯ್ಕೆಯ ಬದಲಿಗೆ ಬರುತ್ತದೆ; ಅದು ನಿವೃತ್ತಿಯಾಗುವುದು **1 ಜೂನ್ 2027ರಂದು**, ಆದರೆ Mistral ಪಠ್ಯ ರಚನೆಯ ಅಭ್ಯಾಸದಲ್ಲಿ ಯಾವುದೇ ಬದಲಾವಣೆ ಇಲ್ಲ.

ಎಂಬೆಡಿಂಗ್ ಮಾದರಿಯನ್ನು ಅದೇ Foundry ಸಂಪನ್ಮೂಲದಲ್ಲಿ ನಿಯೋಜಿಸಿ, `AZURE_INFERENCE_EMBEDDINGS_MODEL` ಅದನ್ನು ಅದರ ನಿಯೋಜನೆಯ ಹೆಸರಿಗೆ ಹೊಂದಿಸಿ. ಮರುರಚಿಸಲು ಸಂಪೂರ್ಣ ರಿಟ್ರೀವಲ್ ಸೆಲ್ ಅನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ **ಎಲ್ಲಾ** ದಾಖಲೆ ಮತ್ತು ಪ್ರಶ್ನೆಯ ವೆಕ್ಟರ್‌ಗಳನ್ನು ಹಾಗೂ ಸೂಚಿಯನ್ನು ಮರುನಿರ್ಮಿಸಿ. ಎರಡು ಮಾದರಿಗಳು ಒಂದೇ ಸಂಖ್ಯೆಯ ಮೌಲ್ಯಗಳನ್ನು ಉತ್ಪಾದಿಸಿದರೂ, ಅವುಗಳ ವೆಕ್ಟರ್‌ಗಳು ಪರಸ್ಪರ ಬದಲಾಯಿಸಬಹುದಾದವುಗಳಲ್ಲ. ಈ ಎಂಬೆಡಿಂಗ್ ಬದಲಾವಣೆಯು Mistral ಪಠ್ಯ ರಚನೆಯ ಜೀವನಚಕ್ರದ ಅಡಚಣೆಯನ್ನು ಪರಿಹರಿಸುವುದಿಲ್ಲ.

ಉದಾಹರಣೆಗಳು Microsoft Foundry Models ಅನ್ನು `openai` Python ಪ್ಯಾಕೇಜ್ (`pip install openai`) ಬಳಸಿ Foundry ಸಂಪನ್ಮೂಲದ OpenAI-ಹೊಂದಾಣಿಕೆಯ `/openai/v1/` ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮೂಲಕ ಕರೆಯುತ್ತವೆ. 

Mistral ಮಾದರಿಗೆ ಕಳುಹಿಸುವ ಪ್ರಾಂಪ್ಟ್‌ನಲ್ಲಿ ಪ್ರಶ್ನೆಗಳ ಜೊತೆಗೆ ಅವುಗಳಿಗೆ ಹೋಲುವಂತೆ ರಿಟ್ರೀವ್ ಮಾಡಿದ ಭಾಗಗಳೂ ಸೇರಿವೆ. ನಂತರ ಮಾದರಿಯು ಸಹಜ ಭಾಷೆಯಲ್ಲಿ ಉತ್ತರ ನೀಡುತ್ತದೆ. 

```python 
pip install faiss-cpu
```

```python 
import requests
import numpy as np
import faiss
import os

from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# The openai SDK uses the Foundry resource's OpenAI-compatible /openai/v1/ route.
# This works whether your endpoint is the resource URL, ends in /models, or is a project endpoint.
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
from urllib.parse import urlsplit

parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = requests.get('https://raw.githubusercontent.com/run-llama/llama_index/main/docs/examples/data/paul_graham/paul_graham_essay.txt')
text = response.text

chunk_size = 2048
chunks = [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]
len(chunks)

# Deploy text-embedding-3-small version 1; use it for both documents and queries.
embed_model_name = os.environ.get("AZURE_INFERENCE_EMBEDDINGS_MODEL", "text-embedding-3-small")

# The same client is used to create embeddings
embed_response = client.embeddings.create(
    input=chunks,
    model=embed_model_name
)



text_embeddings = []
for item in embed_response.data:
    length = len(item.embedding)
    text_embeddings.append(item.embedding)
text_embeddings = np.array(text_embeddings, dtype=np.float32)


d = text_embeddings.shape[1]
# Rebuild from these new document vectors; do not reuse an index from another model.
index = faiss.IndexFlatL2(d)
index.add(text_embeddings)

question = "저자가 대학에 오기 전에 주로 했던 두 가지 일은 무엇이었나요?"

question_embedding = client.embeddings.create(
    input=[question],
    model=embed_model_name
)

question_embeddings = np.array(question_embedding.data[0].embedding, dtype=np.float32)


D, I = index.search(question_embeddings.reshape(1, -1), k=2) # distance, index
retrieved_chunks = [chunks[i] for i in I.tolist()[0]]

prompt = f"""
Context information is below.
---------------------
{retrieved_chunks}
---------------------
Given the context information and not prior knowledge, answer the query.
Query: {question}
Answer:
"""


chat_response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(chat_response.choices[0].message.content)
```

## Mistral Small 
Mistral Small, ಪ್ರೀಮಿಯರ್/ಉದ್ಯಮ ವಿಭಾಗದ Mistral ಮಾದರಿ ಕುಟುಂಬದ ಮತ್ತೊಂದು ಮಾದರಿಯಾಗಿದೆ. ಹೆಸರೇ ಸೂಚಿಸುವಂತೆ, ಇದು ಒಂದು Small Language Model (SLM)ಆಗಿದೆ. Mistral Small ಬಳಸುವ ಅನುಕೂಲಗಳು: 
- Mistral Large ಮತ್ತು NeMoಗಳಂತಹ Mistral LLMಗಳಿಗೆ ಹೋಲಿಸಿದರೆ ಕಡಿಮೆ ವೆಚ್ಚ - ಬೆಲೆಯಲ್ಲಿ 80% ಇಳಿಕೆ
- ಕಡಿಮೆ ಲೇಟೆನ್ಸಿ - Mistral‌ನ LLMಗಳಿಗೆ ಹೋಲಿಸಿದರೆ ವೇಗವಾದ ಪ್ರತಿಕ್ರಿಯೆ
- ಹೊಂದಿಕೊಳ್ಳುವಿಕೆ - ಅಗತ್ಯವಿರುವ ಸಂಪನ್ಮೂಲಗಳ ಮೇಲೆ ಕಡಿಮೆ ನಿರ್ಬಂಧಗಳೊಂದಿಗೆ ವಿಭಿನ್ನ ಪರಿಸರಗಳಲ್ಲಿ ನಿಯೋಜಿಸಬಹುದು. 


Mistral Small ಈ ಕಾರ್ಯಗಳಿಗೆ ಸೂಕ್ತವಾಗಿದೆ: 
- ಸಾರಾಂಶ, ಭಾವನೆ ವಿಶ್ಲೇಷಣೆ ಮತ್ತು ಅನುವಾದದಂತಹ ಪಠ್ಯಾಧಾರಿತ ಕಾರ್ಯಗಳು. 
- ವೆಚ್ಚದ ದಕ್ಷತೆಯಿಂದಾಗಿ ಆಗಾಗ್ಗೆ ವಿನಂತಿಗಳು ಬರುವ ಅಪ್ಲಿಕೇಶನ್‌ಗಳು 
- ಪರಿಶೀಲನೆ ಮತ್ತು ಕೋಡ್ ಸಲಹೆಗಳಂತಹ ಕಡಿಮೆ ಲೇಟೆನ್ಸಿಯ ಕೋಡ್ ಕಾರ್ಯಗಳು 

> **ಜೀವನಚಕ್ರದ ಅಡಚಣೆ:** `mistral-small-2503` ಅನ್ನು ಈ ದಿನಾಂಕದಂದು ಅಸಮ್ಮತಿಸಲಾಯಿತು **9 ಅಕ್ಟೋಬರ್ 2026ರಂದು** ಮತ್ತು ನಿವೃತ್ತಿಯಾಗುವುದು **15 ಫೆಬ್ರವರಿ 2027ರಂದು**. ಈ ಅಭ್ಯಾಸಕ್ಕಾಗಿ ಹೊಸ ನಿಯೋಜನೆಯನ್ನು ಪ್ರಾರಂಭಿಸಬೇಡಿ. ಇದನ್ನು ಪರಿಶೀಲಿಸಿ: [Foundry ಮಾದರಿ ನಿವೃತ್ತಿ ವೇಳಾಪಟ್ಟಿ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst); ಪರ್ಯಾಯವು ಈ ಹೋಲಿಕೆಯ Mistral ಉದ್ದೇಶವನ್ನು ಉಳಿಸಬೇಕು ಮತ್ತು ಪರಿಶೀಲಿತ API ಒಪ್ಪಂದವನ್ನು ಹೊಂದಿರಬೇಕು.

## Mistral Small ಮತ್ತು Mistral Large ಹೋಲಿಕೆ 

Mistral Small ಮತ್ತು Large ನಡುವಿನ ಲೇಟೆನ್ಸಿ ವ್ಯತ್ಯಾಸಗಳನ್ನು ತೋರಿಸಲು, ಕೆಳಗಿನ ಸೆಲ್‌ಗಳನ್ನು ಚಲಾಯಿಸಿ. 

ಪ್ರತಿಕ್ರಿಯೆ ಸಮಯದಲ್ಲಿ 3-5 ಸೆಕೆಂಡುಗಳ ವ್ಯತ್ಯಾಸ ಕಾಣಬೇಕು. ಅದೇ ಪ್ರಾಂಪ್ಟ್‌ನಲ್ಲಿ ಪ್ರತಿಕ್ರಿಯೆಗಳ ಉದ್ದ ಮತ್ತು ಶೈಲಿಯನ್ನೂ ಗಮನಿಸಿ.  

```python 

import os 
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "mistral-small-2503"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

```python 

import os
from urllib.parse import urlsplit
from openai import OpenAI

endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
model_name = "Mistral-Large-3"
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]

# Point the openai SDK at the Foundry resource's /openai/v1/ route
# e.g. https://<resource>.services.ai.azure.com/models -> https://<resource>.services.ai.azure.com/openai/v1/
parsed_endpoint = urlsplit(endpoint)
resource_url = f"{parsed_endpoint.scheme}://{parsed_endpoint.netloc}"
base_url = f"{resource_url}/openai/v1/"

client = OpenAI(
    base_url=base_url,
    api_key=token,
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful coding assistant."},
        {"role": "user", "content": "Can you write a Python function to the fizz buzz test?"},
    ],
    temperature=1.0,
    top_p=1.0,
    max_tokens=1000,
    model=model_name
)

print(response.choices[0].message.content)

```

## Mistral NeMo

Mistral NeMo ಎಂಬುದು Apache 2.0 License ಅಡಿಯಲ್ಲಿ ಬಿಡುಗಡೆಯಾದ ಮುಕ್ತ ಮಾದರಿಯಾಗಿದೆ. 

ಇದನ್ನು Mistral‌ನ ಹಿಂದಿನ ಮುಕ್ತ-ಮೂಲ LLM ಆದ Mistral 7Bಗೆ ಅಪ್‌ಗ್ರೇಡ್ ಎಂದು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ. 

NeMo ಮಾದರಿಯ ಇತರ ಕೆಲವು ವೈಶಿಷ್ಟ್ಯಗಳು: 

- *ಹೆಚ್ಚು ಪರಿಣಾಮಕಾರಿ ಟೋಕನೈಸೇಶನ್:* ಸಾಮಾನ್ಯವಾಗಿ ಬಳಸುವ tiktoken ಬದಲಿಗೆ ಈ ಮಾದರಿಯು Tekken ಟೋಕನೈಸರ್ ಬಳಸುತ್ತದೆ. ಇದರಿಂದ ಹೆಚ್ಚಿನ ಭಾಷೆಗಳು ಮತ್ತು ಕೋಡ್‌ಗಳಲ್ಲಿ ಉತ್ತಮ ಕಾರ್ಯಕ್ಷಮತೆ ದೊರೆಯುತ್ತದೆ. 

- *ಫೈನ್-ಟ್ಯೂನಿಂಗ್:* ಮೂಲ ಮಾದರಿಯನ್ನು ಫೈನ್-ಟ್ಯೂನಿಂಗ್‌ಗೆ ಬಳಸಬಹುದು. ಫೈನ್-ಟ್ಯೂನಿಂಗ್ ಅಗತ್ಯವಿರುವ ಬಳಕೆಯ ಸಂದರ್ಭಗಳಲ್ಲಿ ಇದು ಹೆಚ್ಚಿನ ನಮ್ಯತೆಯನ್ನು ಒದಗಿಸುತ್ತದೆ. 

- *ಫಂಕ್ಷನ್ ಕರೆ ಮಾಡುವಿಕೆ:* Mistral, ಫಂಕ್ಷನ್ ಕರೆ ಮಾಡುವಿಕೆಗಾಗಿ NeMoಗೆ ತರಬೇತಿ ನೀಡಿದೆ; ಅಂದರೆ ಮಾದರಿಯು ಟೂಲ್ ಚಲಾಯಿಸಲು ನಿಮ್ಮ ಕೋಡ್‌ಗೆ ವಿನಂತಿಸಬಹುದು. ನಿಮ್ಮ ರನ್‌ಟೈಮ್ ಕೂಡ ಟೂಲ್ ಕರೆಗಳನ್ನು ಬೆಂಬಲಿಸಬೇಕು. ಈ ಪರಿಶೀಲನೆಯಲ್ಲಿ, Foundry Local NeMo CPU ರೂಪಾಂತರದ ಫಂಕ್ಷನ್-ಟೂಲ್ ವಿನಂತಿಯನ್ನು ತಿರಸ್ಕರಿಸಿತು; ಆದ್ದರಿಂದ ಮೊದಲು ನಿಮ್ಮ ಸ್ವಂತ ಸೆಟಪ್ ಅನ್ನು ಪರೀಕ್ಷಿಸಿ.


### ಟೋಕನೈಸರ್‌ಗಳ ಹೋಲಿಕೆ 

ಈ ಮಾದರಿಯಲ್ಲಿ, Mistral Largeಗೆ ಹೋಲಿಸಿದರೆ Mistral NeMo ಟೋಕನೈಸೇಶನ್ ಅನ್ನು ಹೇಗೆ ನಿರ್ವಹಿಸುತ್ತದೆ ಎಂದು ನೋಡುತ್ತೇವೆ. 

ಎರಡೂ ಉದಾಹರಣೆಗಳು ಒಂದೇ ಪ್ರಾಂಪ್ಟ್ ಬಳಸುತ್ತವೆ. Mistral NeMo, ಹಿಂದಿನ Mistral Large ಆವೃತ್ತಿಗಳಲ್ಲಿ ಬಳಸಿದ ಹಳೆಯ SentencePiece ಟೋಕನೈಸರ್‌ಗಿಂತ ಕಡಿಮೆ ಟೋಕನ್‌ಗಳ ಅಗತ್ಯವಿರುವ Tekken ಟೋಕನೈಸರ್ ಅನ್ನು ಪರಿಚಯಿಸಿತು. ಈಗ Mistral Large 3 ಕೂಡ Tekken ಬಳಸುವುದರಿಂದ, ಎರಡೂ ಉದಾಹರಣೆಗಳು ಒಂದೇ ಸಂಖ್ಯೆಯ ಟೋಕನ್‌ಗಳನ್ನು ನೀಡುವುದನ್ನು ನೀವು ಕಾಣಬೇಕು. 

> **ಸೂಚನೆ:** Microsoft Foundry ಮಾದರಿ ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ Mistral NeMo ಇನ್ನು ಲಭ್ಯವಿಲ್ಲ. ಕೆಳಗಿನ ಟೋಕನೈಸರ್ ಉದಾಹರಣೆಗಳು ಸ್ಥಳೀಯವಾಗಿ ಈ `mistral-common` ಪ್ಯಾಕೇಜ್ ಬಳಸಿ ಚಲಿಸುತ್ತವೆ. ಇದು Hugging Faceನಿಂದ ಪ್ರತಿ ಮಾದರಿಯ ಟೋಕನೈಸರ್ ಫೈಲ್ ಅನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡುತ್ತದೆ; ಆದ್ದರಿಂದ ಮಾದರಿ ನಿಯೋಜನೆ ಅಥವಾ API ಕೀ ಅಗತ್ಯವಿಲ್ಲ.

```bash
pip install "mistral-common[hf-hub]"
```

```python 
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Nemo-Instruct-2407"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

```python
# Import needed packages:
from mistral_common.protocol.instruct.messages import (
    UserMessage,
)
from mistral_common.protocol.instruct.request import ChatCompletionRequest
from mistral_common.protocol.instruct.tool_calls import (
    Function,
    Tool,
)
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

# Load the Mistral tokenizer from Hugging Face

model_name = "mistralai/Mistral-Large-3-675B-Instruct-2512"

tokenizer = MistralTokenizer.from_hf_hub(model_name)

# Tokenize a list of messages
tokenized = tokenizer.encode_chat_completion(
    ChatCompletionRequest(
        tools=[
            Tool(
                function=Function(
                    name="get_current_weather",
                    description="Get the current weather",
                    parameters={
                        "type": "object",
                        "properties": {
                            "location": {
                                "type": "string",
                                "description": "The city and state, e.g. San Francisco, CA",
                            },
                            "format": {
                                "type": "string",
                                "enum": ["celsius", "fahrenheit"],
                                "description": "The temperature unit to use. Infer this from the user's location.",
                            },
                        },
                        "required": ["location", "format"],
                    },
                )
            )
        ],
        messages=[
            UserMessage(content="What's the weather like today in Paris"),
        ],
        model=model_name,
    )
)
tokens, text = tokenized.tokens, tokenized.text

# Count the number of tokens
print(len(tokens))
```

## ಕಲಿಕೆ ಇಲ್ಲಿಗೆ ನಿಲ್ಲುವುದಿಲ್ಲ; ನಿಮ್ಮ ಪ್ರಯಾಣವನ್ನು ಮುಂದುವರಿಸಿ

ಈ ಪಾಠವನ್ನು ಪೂರ್ಣಗೊಳಿಸಿದ ನಂತರ, ನಮ್ಮ [ಜನರೇಟಿವ್ AI ಕಲಿಕಾ ಸಂಗ್ರಹ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ವನ್ನು ನೋಡಿ ನಿಮ್ಮ ಜನರೇಟಿವ್ AI ಜ್ಞಾನವನ್ನು ಇನ್ನಷ್ಟು ವೃದ್ಧಿಸಿಕೊಳ್ಳಿ!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->