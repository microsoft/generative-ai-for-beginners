# Mistral ਮਾਡਲਾਂ ਨਾਲ ਨਿਰਮਾਣ 

## ਜਾਣ-ਪਛਾਣ 

ਇਸ ਪਾਠ ਵਿੱਚ ਇਹ ਸ਼ਾਮਲ ਹੋਵੇਗਾ: 
- ਵੱਖ-ਵੱਖ Mistral ਮਾਡਲਾਂ ਦੀ ਪੜਚੋਲ 
- ਹਰੇਕ ਮਾਡਲ ਦੇ ਵਰਤੋਂ-ਮਾਮਲਿਆਂ ਅਤੇ ਸਥਿਤੀਆਂ ਨੂੰ ਸਮਝਣਾ 
- ਹਰੇਕ ਮਾਡਲ ਦੀਆਂ ਵਿਲੱਖਣ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦਿਖਾਉਣ ਵਾਲੇ ਕੋਡ ਨਮੂਨਿਆਂ ਦੀ ਪੜਚੋਲ ਕਰਨਾ। 

## Mistral ਮਾਡਲ 

ਇਸ ਪਾਠ ਵਿੱਚ, ਅਸੀਂ 3 ਵੱਖ-ਵੱਖ Mistral ਮਾਡਲਾਂ ਦੀ ਪੜਚੋਲ ਕਰਾਂਗੇ: 
**Mistral Large**, **Mistral Small** ਅਤੇ **Mistral Nemo**. 

ਹੋਸਟ ਕੀਤੀਆਂ Mistral ਕਸਰਤਾਂ ਨੂੰ ਛੇ ਮਹੀਨਿਆਂ ਦੀ ਸਮੀਖਿਆ ਮਿਆਦ ਦੌਰਾਨ ਵਰਤਣ ਤੋਂ ਪਹਿਲਾਂ ਉਨ੍ਹਾਂ ਦੇ ਲਾਈਫਸਾਈਕਲ ਨੂੰ ਅੱਪਡੇਟ ਕਰਨ ਦੀ ਲੋੜ ਹੈ। ਜਾਂਚ ਮੁਤਾਬਕ, **11 ਦਸੰਬਰ 2026 ਨੂੰ**, `Mistral-Large-3` ਪ੍ਰੀਵਿਊ ਵਿੱਚ ਹੈ ਅਤੇ ਇਸ ਦੀ ਰਿਟਾਇਰਮੈਂਟ ਦੀ ਕੋਈ ਪ੍ਰਕਾਸ਼ਿਤ ਮਿਤੀ ਨਹੀਂ ਹੈ, ਜਦਕਿ `mistral-small-2503` ਪਹਿਲਾਂ ਹੀ ਬੰਦ ਕੀਤਾ ਜਾ ਚੁੱਕਾ ਹੈ ਅਤੇ ਰਿਟਾਇਰ ਹੋਵੇਗਾ **15 ਫ਼ਰਵਰੀ 2027 ਨੂੰ**. ਤੈਨਾਤ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ [ਪ੍ਰਦਾਤਾ ਦੇ ਲਾਈਫਸਾਈਕਲ ਦੀ ਸਮੀਖਿਆ](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) ਵੇਖੋ।

ਜਦੋਂ ਤੱਕ ਕਿਸੇ ਅਨੁਕੂਲ Mistral ਬਦਲ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਹੋ ਜਾਂਦੀ, ਜਨਰੇਸ਼ਨ ਮਾਡਲ ਦੇ ਵਿਕਲਪ ਨਹੀਂ ਬਦਲਣਗੇ। ਸੁਝਾਇਆ ਗਿਆ Small ਬਦਲ, `mistralai-mistral-small-4-119b-2603`, ਪ੍ਰਬੰਧਿਤ ਕੰਪਿਊਟ ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ। [ਪ੍ਰਬੰਧਿਤ ਕੰਪਿਊਟ ਗਾਈਡ](https://learn.microsoft.com/azure/foundry/how-to/deploy-models-managed?WT.mc_id=academic-105485-koreyst) ਉਸੇ `/openai/v1/` ਬੇਨਤੀ ਦੇ ਢਾਂਚੇ ਦਾ ਵਰਣਨ ਕਰਦੀ ਹੈ, ਪਰ ਬੇਨਤੀਆਂ ਵਿੱਚ **ਤੈਨਾਤੀ ਦਾ ਨਾਮ**, ਦੀ ਵਰਤੋਂ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ, ਕੈਟਾਲੌਗ ਮਾਡਲ ID ਦੀ ਨਹੀਂ। API ਦਾ ਇਹ ਸਾਂਝਾ ਢਾਂਚਾ ਇਸ ਖ਼ਾਸ ਮਾਡਲ ਦੇ ਸੈਂਪਲਿੰਗ ਵਿਹਾਰ ਜਾਂ ਇਸ ਲਈ ਸਹਾਇਤਾ ਦੀ ਮਿਆਦ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰਦਾ, ਜੋ **11 ਜੂਨ 2027 ਤੱਕ ਹੈ।**.

ਹੋਸਟ ਕੀਤੀ ਕਸਰਤ ਨੂੰ ਮੁੜ ਚਾਲੂ ਕਰਨ ਲਈ, ਇੱਕ ਰੱਖ-ਰਖਾਅਕਰਤਾ ਨੂੰ ਮਨਜ਼ੂਰਸ਼ੁਦਾ Mistral ਮਾਡਲ/ਵਰਜਨ ਅਤੇ ਰਨਟਾਈਮ ਟੈਂਪਲੇਟ, ਪ੍ਰਬੰਧਿਤ-ਕੰਪਿਊਟ ਐਕਸਲਰੇਟਰ ਕੋਟਾ, ਇਨਫਰੈਂਸ ਬਜਟ ਅਤੇ ਉਸ ਹੋਸਟਿੰਗ ਮਾਰਗ ਲਈ ਲਾਈਫਸਾਈਕਲ ਸਬੂਤ ਦੀ ਲੋੜ ਹੈ। ਪ੍ਰਬੰਧਿਤ ਕੰਪਿਊਟ ਲਈ ਅਲਾਟ ਕੀਤੇ ਐਕਸਲਰੇਟਰਾਂ ਦੇ ਹਿਸਾਬ ਨਾਲ ਬਿਲ ਲੱਗਦਾ ਹੈ ਅਤੇ ਮੌਜੂਦਾ ਹੋਸਟ ਕੀਤੀ ਪੇਸ਼ਕਸ਼ ਨਾਲੋਂ ਸਮੱਗਰੀ ਫਿਲਟਰ ਕਰਨ ਦੀਆਂ ਜ਼ਿੰਮੇਵਾਰੀਆਂ ਵੱਖਰੀਆਂ ਹਨ; ਸਿਰਫ਼ ਪੁਰਾਣੇ ਮਾਡਲ ਨਾਮ ਨੂੰ ਚਲਾਉਣ ਲਈ ਇਸ ਦੀ ਵਿਵਸਥਾ ਨਾ ਕਰੋ। `mistral-large-4-latest` ਜਾਂਚੇ ਗਏ ਸ਼ਡਿਊਲ ਵਿੱਚ ਇਹ ਵੀ ਪ੍ਰੀਵਿਊ ਵਿੱਚ ਹੈ, ਇਸ ਲਈ ਇਹ ਦਸਤਾਵੇਜ਼ੀ ਛੇ-ਮਹੀਨਿਆਂ ਵਾਲਾ ਬਦਲ ਨਹੀਂ ਹੈ। ਸਥਾਨਕ NeMo/Large ਟੋਕਨਾਈਜ਼ਰ ਦੀਆਂ ਕਸਰਤਾਂ ਵੱਖਰੀਆਂ ਹਨ: ਹੋਸਟ ਕੀਤੀ ਪੇਸ਼ਕਸ਼ ਦਾ ਰਿਟਾਇਰ ਹੋਣਾ ਡਾਊਨਲੋਡ ਕੀਤੀਆਂ ਟੋਕਨਾਈਜ਼ਰ ਫ਼ਾਈਲਾਂ ਨੂੰ ਰਿਟਾਇਰ ਨਹੀਂ ਕਰਦਾ।

Foundry Local ਦੇ ਕੈਟਾਲੌਗ ਵਿੱਚ `mistral-nemo-12b-instruct`ਸ਼ਾਮਲ ਹੈ। 11 ਦਸੰਬਰ 2026 ਨੂੰ,
ਅਸੀਂ ਇਸਦਾ CPU ਰੂਪ ਡਾਊਨਲੋਡ ਕੀਤਾ, ਜੋ `mistral-nemo-12b-instruct-generic-cpu:1` (ਲਗਭਗ
7 GB)ਦਾ ਸੀ, ਅਤੇ ਇਸਦੀ ਜਾਂਚ Foundry Local CLI 0.14.0 ਅਤੇ ਰਨਟਾਈਮ ਪੈਕੇਜ 2.4.1 ਨਾਲ ਕੀਤੀ। ਇਸ ਨੇ
ਇੱਕ ਛੋਟੇ ਪ੍ਰੌਮਪਟ ਦਾ ਜਵਾਬ ਦਿੱਤਾ ਅਤੇ ਇੱਕ ਵਾਕੰਸ਼ ਦਾ ਸਪੈਨਿਸ਼ ਵਿੱਚ ਅਨੁਵਾਦ ਕੀਤਾ। ਪਰ ਇੱਕ ਬੇਨਤੀ ਜਿਸ ਵਿੱਚ
ਮਾਡਲ ਨੂੰ ਇੱਕ ਫੰਕਸ਼ਨ ਟੂਲ ਦਿੱਤਾ ਗਿਆ ਸੀ, ਸਰਵਰ ਗੜਬੜ ਨਾਲ ਅਸਫਲ ਹੋ ਗਈ; ਇਸ ਲਈ ਇਸ ਰਿਲੀਜ਼ ਵਿੱਚ ਇਸ ਰੂਪ ਨਾਲ ਸਥਾਨਕ ਟੂਲ ਕਾਲਿੰਗ 'ਤੇ ਭਰੋਸਾ ਨਾ ਕਰੋ। ਇਹ ਛੋਟੀਆਂ ਜਾਂਚਾਂ
Large ਅਤੇ
Small ਵਿਚਕਾਰ ਤੁਲਨਾ ਜਾਂ ਪੂਰੀ ਰੀਟਰੀਵਲ ਕਸਰਤ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰਦੀਆਂ।/ਸਥਾਨਕ ਅਨੁਕੂਲਤਾ ਮੈਟ੍ਰਿਕਸ
[ਇਹਨਾਂ ਸਮਰੱਥਾਵਾਂ ਅਤੇ ਲਾਈਫਸਾਈਕਲ ਦੀਆਂ ਹੱਦਾਂ ਨੂੰ ਵੱਖਰਾ ਰੱਖਦਾ ਹੈ।](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers)
ਇਹ ਸਮਰੱਥਾ ਅਤੇ ਲਾਈਫਸਾਈਕਲ ਦੀਆਂ ਹੱਦਾਂ ਨੂੰ ਵੱਖਰਾ ਰੱਖਦਾ ਹੈ।

> **ਨੋਟ:** GitHub Models ਨੂੰ ਜੁਲਾਈ 2026 ਦੇ ਅੰਤ ਵਿੱਚ ਰਿਟਾਇਰ ਕਰ ਦਿੱਤਾ ਗਿਆ ਸੀ, ਇਸ ਲਈ ਇਸ ਪਾਠ ਵਿੱਚ Microsoft Foundry Models ਦੀ ਵਰਤੋਂ ਕੀਤੀ ਗਈ ਹੈ। ਇੱਥੇ ਵਰਤੋਂ ਬਾਰੇ ਹੋਰ ਜਾਣਕਾਰੀ ਹੈ: [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) ਨਾਲ AI ਮਾਡਲਾਂ ਦਾ ਪ੍ਰੋਟੋਟਾਈਪ ਬਣਾਉਣ ਲਈ। 


## Mistral Large 3
Mistral Large 3 ਇਸ ਵੇਲੇ Mistral ਦਾ ਪ੍ਰਮੁੱਖ ਮਾਡਲ ਹੈ ਅਤੇ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਵਰਤੋਂ ਲਈ ਬਣਾਇਆ ਗਿਆ ਹੈ। Microsoft Foundry ਉੱਤੇ ਇਹ ਇਸ ਮਾਡਲ ID ਨਾਲ ਉਪਲਬਧ ਹੈ `Mistral-Large-3`.

> **ਨੋਟ:** ਇਸ ਪਾਠ ਦੇ ਪੁਰਾਣੇ ਸੰਸਕਰਣਾਂ ਵਿੱਚ Mistral Large 2 ਦੀ ਵਰਤੋਂ ਕੀਤੀ ਜਾਂਦੀ ਸੀ (`Mistral-large-2407`). ਉਹ ਮਾਡਲ ਅਤੇ ਉਸਦਾ ਉੱਤਰਾਧਿਕਾਰੀ `Mistral-large-2411` Microsoft Foundry ਤੋਂ ਰਿਟਾਇਰ ਹੋ ਚੁੱਕੇ ਹਨ, ਇਸ ਲਈ ਹੁਣ ਨਮੂਨਿਆਂ ਵਿੱਚ Mistral Large 3 ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।

ਪਹਿਲਾਂ ਦੇ Mistral Large ਸੰਸਕਰਣਾਂ ਦੇ ਮੁਕਾਬਲੇ, ਇਹ ਮਾਡਲ ਦਿੰਦਾ ਹੈ
-  ਵੱਡੀ ਸੰਦਰਭ ਵਿੰਡੋ — 256k ਟੋਕਨਾਂ ਤੱਕ
-  Apache 2.0 License ਅਧੀਨ ਖੁੱਲ੍ਹੇ ਵਜ਼ਨ, Sparse Mixture-of-Experts ਦੀ ਵਰਤੋਂ ਨਾਲ (MoE) ਆਰਕੀਟੈਕਚਰ
-  ਬਹੁਭਾਸ਼ੀ ਕੰਮ ਵਿੱਚ ਸ਼ਾਨਦਾਰ ਪ੍ਰਦਰਸ਼ਨ — ਇਸ ਵਿੱਚ ਅੰਗਰੇਜ਼ੀ, ਫ਼ਰਾਂਸੀਸੀ, ਜਰਮਨ, ਸਪੈਨਿਸ਼, ਇਤਾਲਵੀ, ਪੁਰਤਗਾਲੀ, ਡੱਚ, ਰੂਸੀ, ਚੀਨੀ, ਜਪਾਨੀ, ਕੋਰੀਆਈ, ਅਰਬੀ ਅਤੇ ਹਿੰਦੀ ਸ਼ਾਮਲ ਹਨ।

ਇਨ੍ਹਾਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਨਾਲ, Mistral Large ਇਹਨਾਂ ਕੰਮਾਂ ਵਿੱਚ ਸ਼ਾਨਦਾਰ ਹੈ 
- *ਰੀਟਰੀਵਲ ਔਗਮੈਂਟਡ ਜਨਰੇਸ਼ਨ (RAG)* — ਵੱਡੀ ਸੰਦਰਭ ਵਿੰਡੋ ਦੇ ਕਾਰਨ
- *ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ* — ਇਸ ਮਾਡਲ ਵਿੱਚ ਮੂਲ ਰੂਪ ਵਿੱਚ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਹੈ, ਜਿਸ ਨਾਲ ਬਾਹਰੀ ਟੂਲਾਂ ਅਤੇ APIs ਨਾਲ ਏਕੀਕਰਨ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ। ਇਹ ਕਾਲਾਂ ਸਮਾਂਤਰ ਜਾਂ ਇੱਕ ਤੋਂ ਬਾਅਦ ਇੱਕ ਲੜੀਵਾਰ ਕ੍ਰਮ ਵਿੱਚ ਕੀਤੀਆਂ ਜਾ ਸਕਦੀਆਂ ਹਨ। 
- *ਕੋਡ ਜਨਰੇਸ਼ਨ* — ਇਹ ਮਾਡਲ Python, Java, TypeScript ਅਤੇ C++ ਕੋਡ ਬਣਾਉਣ ਵਿੱਚ ਸ਼ਾਨਦਾਰ ਹੈ। 

### Mistral Large 3 ਦੀ ਵਰਤੋਂ ਨਾਲ RAG ਦੀ ਉਦਾਹਰਨ 

ਇਸ ਉਦਾਹਰਨ ਵਿੱਚ, ਅਸੀਂ ਇੱਕ ਟੈਕਸਟ ਦਸਤਾਵੇਜ਼ ਉੱਤੇ RAG ਪੈਟਰਨ ਚਲਾਉਣ ਲਈ Mistral Large 3 ਦੀ ਵਰਤੋਂ ਕਰ ਰਹੇ ਹਾਂ। ਸਵਾਲ ਕੋਰੀਆਈ ਵਿੱਚ ਲਿਖਿਆ ਗਿਆ ਹੈ ਅਤੇ ਲੇਖਕ ਦੀਆਂ ਕਾਲਜ ਤੋਂ ਪਹਿਲਾਂ ਦੀਆਂ ਸਰਗਰਮੀਆਂ ਬਾਰੇ ਪੁੱਛਦਾ ਹੈ। 

ਇਹ ਵਰਤਦਾ ਹੈ `text-embedding-3-small` (Azure ਸੰਸਕਰਣ `1`) ਦਸਤਾਵੇਜ਼ ਅਤੇ ਸਵਾਲ ਦੋਵਾਂ ਦੇ ਐਮਬੈਡਿੰਗ ਬਣਾਉਣ ਲਈ। ਇੱਕ **ਐਮਬੈਡਿੰਗ** ਟੈਕਸਟ ਦੇ ਅਰਥ ਨੂੰ ਦਰਸਾਉਣ ਵਾਲੇ ਅੰਕਾਂ ਦੀ ਸੂਚੀ ਹੁੰਦੀ ਹੈ; FAISS ਮਿਲਦੇ-ਜੁਲਦੇ ਹਵਾਲੇ ਲੱਭਣ ਲਈ ਇਨ੍ਹਾਂ ਸੂਚੀਆਂ ਦੀ ਖੋਜ ਕਰਦਾ ਹੈ। ਇਹ ਹੋਸਟ ਕੀਤੀ Cohere `embed-v-4-0` ਪੇਸ਼ਕਸ਼ ਦੀ ਥਾਂ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ, ਜੋ ਰਿਟਾਇਰ ਹੋਵੇਗੀ **1 ਜੂਨ 2027 ਨੂੰ**, ਅਤੇ ਇਸ ਨਾਲ Mistral ਜਨਰੇਸ਼ਨ ਦੀ ਕਸਰਤ ਨਹੀਂ ਬਦਲਦੀ।

ਐਮਬੈਡਿੰਗ ਮਾਡਲ ਨੂੰ ਉਸੇ Foundry ਸਰੋਤ ਵਿੱਚ ਤੈਨਾਤ ਕਰੋ ਅਤੇ `AZURE_INFERENCE_EMBEDDINGS_MODEL` ਨੂੰ ਇਸਦੇ ਤੈਨਾਤੀ ਨਾਮ ਉੱਤੇ ਸੈੱਟ ਕਰੋ। ਮੁੜ ਰੀਟਰੀਵਲ ਸੈੱਲ ਚਲਾ ਕੇ **ਸਾਰੇ** ਦਸਤਾਵੇਜ਼ ਅਤੇ ਸਵਾਲ ਵੈਕਟਰ ਮੁੜ ਬਣਾਓ ਅਤੇ ਇੰਡੈਕਸ ਦੁਬਾਰਾ ਤਿਆਰ ਕਰੋ। ਭਾਵੇਂ ਦੋ ਮਾਡਲ ਇੱਕੋ ਜਿੰਨੇ ਅੰਕ ਪੈਦਾ ਕਰਨ, ਉਨ੍ਹਾਂ ਦੇ ਵੈਕਟਰ ਇੱਕ-ਦੂਜੇ ਦੀ ਥਾਂ ਨਹੀਂ ਵਰਤੇ ਜਾ ਸਕਦੇ। ਐਮਬੈਡਿੰਗ ਵਿੱਚ ਇਹ ਤਬਦੀਲੀ Mistral ਜਨਰੇਸ਼ਨ ਦੇ ਲਾਈਫਸਾਈਕਲ ਅੜਿੱਕੇ ਨੂੰ ਹੱਲ ਨਹੀਂ ਕਰਦੀ।

ਨਮੂਨੇ Microsoft Foundry Models ਨੂੰ ਇਸ `openai` Python ਪੈਕੇਜ (`pip install openai`) ਰਾਹੀਂ Foundry ਸਰੋਤ ਦੇ OpenAI-ਅਨੁਕੂਲ `/openai/v1/` ਐਂਡਪੌਇੰਟ 

ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕਾਲ ਕਰਦੇ ਹਨ। Mistral ਮਾਡਲ ਨੂੰ ਭੇਜੇ ਗਏ ਪ੍ਰੌਮਪਟ ਵਿੱਚ ਸਵਾਲ ਅਤੇ ਸਵਾਲ ਨਾਲ ਮਿਲਦੇ-ਜੁਲਦੇ ਪ੍ਰਾਪਤ ਕੀਤੇ ਭਾਗ ਦੋਵੇਂ ਸ਼ਾਮਲ ਹੁੰਦੇ ਹਨ। ਫਿਰ ਮਾਡਲ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਵਿੱਚ ਜਵਾਬ ਦਿੰਦਾ ਹੈ। 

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
Mistral Small, Mistral ਮਾਡਲ ਪਰਿਵਾਰ ਦਾ ਇੱਕ ਹੋਰ ਮਾਡਲ ਹੈ, ਜੋ ਪ੍ਰੀਮੀਅਰ/ਐਂਟਰਪ੍ਰਾਈਜ਼ ਸ਼੍ਰੇਣੀ ਅਧੀਨ ਆਉਂਦਾ ਹੈ। ਨਾਮ ਤੋਂ ਸਪੱਸ਼ਟ ਹੈ ਕਿ ਇਹ ਇੱਕ ਛੋਟਾ ਭਾਸ਼ਾ ਮਾਡਲ ਹੈ (SLM)। Mistral Small ਵਰਤਣ ਦੇ ਫ਼ਾਇਦੇ ਇਹ ਹਨ: 
- Mistral Large ਅਤੇ NeMo ਵਰਗੇ Mistral LLMs ਦੇ ਮੁਕਾਬਲੇ ਘੱਟ ਖ਼ਰਚ — ਕੀਮਤ ਵਿੱਚ 80% ਕਮੀ
- ਘੱਟ ਲੇਟੈਂਸੀ — Mistral ਦੇ LLMs ਨਾਲੋਂ ਤੇਜ਼ ਜਵਾਬ
- ਲਚਕੀਲਾ — ਲੋੜੀਂਦੇ ਸਰੋਤਾਂ ਉੱਤੇ ਘੱਟ ਪਾਬੰਦੀਆਂ ਨਾਲ ਵੱਖ-ਵੱਖ ਵਾਤਾਵਰਣਾਂ ਵਿੱਚ ਤੈਨਾਤ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ। 


Mistral Small ਇਹਨਾਂ ਕੰਮਾਂ ਲਈ ਬਹੁਤ ਵਧੀਆ ਹੈ: 
- ਟੈਕਸਟ-ਆਧਾਰਿਤ ਕੰਮ, ਜਿਵੇਂ ਸਾਰ ਬਣਾਉਣਾ, ਭਾਵਨਾ ਵਿਸ਼ਲੇਸ਼ਣ ਅਤੇ ਅਨੁਵਾਦ। 
- ਲਾਗਤ-ਪ੍ਰਭਾਵਸ਼ੀਲਤਾ ਕਾਰਨ ਵਾਰ-ਵਾਰ ਬੇਨਤੀਆਂ ਵਾਲੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ 
- ਸਮੀਖਿਆ ਅਤੇ ਕੋਡ ਸੁਝਾਵਾਂ ਵਰਗੇ ਘੱਟ-ਲੇਟੈਂਸੀ ਕੋਡ ਕੰਮ 

> **ਲਾਈਫਸਾਈਕਲ ਅੜਿੱਕਾ:** `mistral-small-2503` ਨੂੰ ਇਸ ਮਿਤੀ ਨੂੰ ਬੰਦ ਕੀਤਾ ਗਿਆ ਸੀ **9 ਅਕਤੂਬਰ 2026 ਨੂੰ** ਅਤੇ ਇਹ ਰਿਟਾਇਰ ਹੋਵੇਗਾ **15 ਫ਼ਰਵਰੀ 2027 ਨੂੰ**. ਇਸ ਕਸਰਤ ਲਈ ਨਵੀਂ ਤੈਨਾਤੀ ਸ਼ੁਰੂ ਨਾ ਕਰੋ। [Foundry ਮਾਡਲ ਰਿਟਾਇਰਮੈਂਟ ਸ਼ਡਿਊਲ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst)ਵੇਖੋ; ਬਦਲ ਮਾਡਲ ਨੂੰ ਇਸ ਤੁਲਨਾ ਦਾ Mistral ਉਦੇਸ਼ ਬਰਕਰਾਰ ਰੱਖਣਾ ਅਤੇ ਪ੍ਰਮਾਣਿਤ API ਇਕਰਾਰਨਾਮਾ ਰੱਖਣਾ ਲਾਜ਼ਮੀ ਹੈ।

## Mistral Small ਅਤੇ Mistral Large ਦੀ ਤੁਲਨਾ 

Mistral Small ਅਤੇ Large ਵਿਚਕਾਰ ਲੇਟੈਂਸੀ ਦੇ ਫ਼ਰਕ ਦਿਖਾਉਣ ਲਈ, ਹੇਠਲੇ ਸੈੱਲ ਚਲਾਓ। 

ਤੁਹਾਨੂੰ ਜਵਾਬ ਦੇ ਸਮੇਂ ਵਿੱਚ 3-5 ਸਕਿੰਟ ਦਾ ਫ਼ਰਕ ਦਿਸਣਾ ਚਾਹੀਦਾ ਹੈ। ਇੱਕੋ ਪ੍ਰੌਮਪਟ ਉੱਤੇ ਜਵਾਬਾਂ ਦੀ ਲੰਬਾਈ ਅਤੇ ਸ਼ੈਲੀ ਵੀ ਵੇਖੋ।  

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

Mistral NeMo ਇੱਕ ਖੁੱਲ੍ਹਾ ਮਾਡਲ ਹੈ, ਜੋ Apache 2.0 License ਅਧੀਨ ਜਾਰੀ ਕੀਤਾ ਗਿਆ ਹੈ। 

ਇਸਨੂੰ Mistral ਦੇ ਪਹਿਲਾਂ ਦੇ ਓਪਨ-ਸੋਰਸ LLM, Mistral 7B, ਦਾ ਅੱਪਗ੍ਰੇਡ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ। 

NeMo ਮਾਡਲ ਦੀਆਂ ਕੁਝ ਹੋਰ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਹਨ: 

- *ਵਧੇਰੇ ਕੁਸ਼ਲ ਟੋਕਨਾਈਜ਼ੇਸ਼ਨ:* ਇਹ ਮਾਡਲ ਆਮ ਤੌਰ ਉੱਤੇ ਵਰਤੇ ਜਾਣ ਵਾਲੇ tiktoken ਦੀ ਥਾਂ Tekken ਟੋਕਨਾਈਜ਼ਰ ਵਰਤਦਾ ਹੈ। ਇਸ ਨਾਲ ਹੋਰ ਭਾਸ਼ਾਵਾਂ ਅਤੇ ਕੋਡ ਲਈ ਬਿਹਤਰ ਪ੍ਰਦਰਸ਼ਨ ਮਿਲਦਾ ਹੈ। 

- *ਫਾਈਨਟਿਊਨਿੰਗ:* ਬੇਸ ਮਾਡਲ ਫਾਈਨਟਿਊਨਿੰਗ ਲਈ ਉਪਲਬਧ ਹੈ। ਇਸ ਨਾਲ ਉਹਨਾਂ ਵਰਤੋਂ-ਮਾਮਲਿਆਂ ਲਈ ਵਧੇਰੇ ਲਚਕ ਮਿਲਦੀ ਹੈ ਜਿੱਥੇ ਫਾਈਨਟਿਊਨਿੰਗ ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ। 

- *ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ:* Mistral ਨੇ NeMo ਨੂੰ ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ ਲਈ ਸਿਖਲਾਈ ਦਿੱਤੀ ਹੈ, ਜਿਸਦਾ ਮਤਲਬ ਹੈ ਕਿ ਮਾਡਲ ਤੁਹਾਡੇ ਕੋਡ ਨੂੰ ਕੋਈ ਟੂਲ ਚਲਾਉਣ ਲਈ ਕਹਿ ਸਕਦਾ ਹੈ। ਤੁਹਾਡੇ ਰਨਟਾਈਮ ਨੂੰ ਵੀ ਟੂਲ ਕਾਲਾਂ ਦਾ ਸਮਰਥਨ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ। ਇਸ ਸਮੀਖਿਆ ਵਿੱਚ, Foundry Local ਨੇ NeMo ਦੇ CPU ਰੂਪ ਲਈ ਫੰਕਸ਼ਨ-ਟੂਲ ਬੇਨਤੀ ਰੱਦ ਕਰ ਦਿੱਤੀ ਸੀ, ਇਸ ਲਈ ਪਹਿਲਾਂ ਆਪਣੇ ਸੈੱਟਅੱਪ ਦੀ ਜਾਂਚ ਕਰੋ।


### ਟੋਕਨਾਈਜ਼ਰਾਂ ਦੀ ਤੁਲਨਾ 

ਇਸ ਨਮੂਨੇ ਵਿੱਚ, ਅਸੀਂ ਵੇਖਾਂਗੇ ਕਿ Mistral NeMo, Mistral Large ਦੇ ਮੁਕਾਬਲੇ ਟੋਕਨਾਈਜ਼ੇਸ਼ਨ ਕਿਵੇਂ ਕਰਦਾ ਹੈ। 

ਦੋਵੇਂ ਨਮੂਨੇ ਇੱਕੋ ਪ੍ਰੌਮਪਟ ਲੈਂਦੇ ਹਨ। Mistral NeMo ਵਿੱਚ Tekken ਟੋਕਨਾਈਜ਼ਰ ਲਿਆਂਦਾ ਗਿਆ, ਜਿਸਨੂੰ Mistral Large ਦੇ ਪੁਰਾਣੇ ਸੰਸਕਰਣਾਂ ਵਿੱਚ ਵਰਤੇ ਜਾਂਦੇ ਪੁਰਾਣੇ SentencePiece ਟੋਕਨਾਈਜ਼ਰ ਨਾਲੋਂ ਘੱਟ ਟੋਕਨਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ। Mistral Large 3 ਵੀ ਹੁਣ Tekken ਵਰਤਦਾ ਹੈ, ਇਸ ਲਈ ਦੋਵਾਂ ਨਮੂਨਿਆਂ ਵਿੱਚ ਟੋਕਨਾਂ ਦੀ ਗਿਣਤੀ ਇੱਕੋ ਜਿਹੀ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ। 

> **ਨੋਟ:** Microsoft Foundry ਦੇ ਮਾਡਲ ਕੈਟਾਲੌਗ ਵਿੱਚ ਹੁਣ Mistral NeMo ਦੀ ਪੇਸ਼ਕਸ਼ ਨਹੀਂ ਕੀਤੀ ਜਾਂਦੀ। ਹੇਠਲੇ ਟੋਕਨਾਈਜ਼ਰ ਨਮੂਨੇ ਸਥਾਨਕ ਤੌਰ ਉੱਤੇ ਇਸ `mistral-common` ਪੈਕੇਜ ਨਾਲ ਚੱਲਦੇ ਹਨ, ਜੋ Hugging Face ਤੋਂ ਹਰੇਕ ਮਾਡਲ ਦੀ ਟੋਕਨਾਈਜ਼ਰ ਫ਼ਾਈਲ ਡਾਊਨਲੋਡ ਕਰਦਾ ਹੈ; ਇਸ ਲਈ ਉਨ੍ਹਾਂ ਨੂੰ ਮਾਡਲ ਤੈਨਾਤੀ ਜਾਂ API ਕੁੰਜੀ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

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

## ਸਿੱਖਣਾ ਇੱਥੇ ਨਹੀਂ ਰੁਕਦਾ, ਆਪਣਾ ਸਫ਼ਰ ਜਾਰੀ ਰੱਖੋ

ਇਹ ਪਾਠ ਪੂਰਾ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਸਾਡਾ ਇਹ ਸੰਗ੍ਰਹਿ ਵੇਖੋ [ਜਨਰੇਟਿਵ AI ਸਿੱਖਣ ਦਾ ਸੰਗ੍ਰਹਿ](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ਤਾਂ ਜੋ ਜਨਰੇਟਿਵ AI ਬਾਰੇ ਆਪਣਾ ਗਿਆਨ ਹੋਰ ਵਧਾ ਸਕੋ!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->