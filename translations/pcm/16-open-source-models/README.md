[![Open Source Model dem](../../../translated_images/pcm/16-lesson-banner.6b56555e8404fda1.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/CuICgfuHFSg?si=x8SpFRUsIxM9dohN)

## Introduction

Di world of open-source LLMs dey exciting and dey change all di time. Dis lesson go give you detailed look at open source models. If you dey find information about how proprietary models compare with open source models, go check di [“Exploring and Comparing Different LLMs” lesson](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst). Dis lesson go still talk about fine-tuning, but you fit find more detailed explanation for di [“Fine-Tuning LLMs” lesson](../18-fine-tuning/README.md?WT.mc_id=academic-105485-koreyst).

## Wetin you go learn

- Understand open source models
- Understand di benefits of working with open source models
- Explore di open models wey dey available for Hugging Face and Microsoft Foundry model catalog

## Wetin be Open Source Models?

Open source software don play important role for how technology grow across different fields. Di Open Source Initiative (OSI) don define [10 criteria for software](https://web.archive.org/web/20241126001143/https://opensource.org/osd?WT.mc_id=academic-105485-koreyst) to qualify as open source. Dem must share di source code openly under license wey OSI approve.

Even though developing LLMs get some things wey be like developing software, di process no exactly be di same. Dis don cause plenty discussion for di community about wetin open source mean for LLMs. Make model fit di traditional meaning of open source, dem suppose make dis information available to everybody:

- Di datasets dem use to train di model.
- All di model weights wey dem use for training.
- Di evaluation code.
- Di fine-tuning code.
- All di model weights and training metrics.

Na only small number of models meet dis criteria for now. Di [OLMo model wey Allen Institute for Artificial Intelligence create (AllenAI)](https://huggingface.co/allenai/OLMo-7B?WT.mc_id=academic-105485-koreyst) na one wey fit dis category.

For dis lesson, we go call dem “open models” from now on, because dem fit no meet di criteria wey we list above for di time wey dem write dis.

## Benefits of Open Models

**Dem Fit Customize Well** - Since dem release open models with detailed information about how dem train am, researchers and developers fit change di inside of di model. Dis make dem fit create models wey specialize well and dem fine-tune for particular task or area of study. Some examples na code generation, mathematical operations, and biology.

**Cost** - Di cost for each token wey you use and deploy with dese models lower pass di cost for proprietary models. When you dey build Generative AI applications, you suppose check how performance compare with price when you use dese models for your use case.

![Model Cost](../../../translated_images/pcm/model-price.3f5a3e4d32ae00b4.webp?WT.mc_id=academic-105485-koreyst)
Source: Artificial Analysis

**Flexibility** - Working with open models make you fit use different models or combine dem as you like. One example na [HuggingChat Assistants ](https://huggingface.co/chat?WT.mc_id=academic-105485-koreyst) where user fit choose di model wey dem dey use directly for di user interface:

![Choose Model](../../../translated_images/pcm/choose-model.f095d15bbac92214.webp?WT.mc_id=academic-105485-koreyst)

## Explore Different Open Models

### Llama 2

[LLama2](https://huggingface.co/meta-llama?WT.mc_id=academic-105485-koreyst), wey Meta develop, na open model wey dem optimize for chat-based applications. Na because of di way dem fine-tune am, wey include plenty dialogue and feedback from people. With dis method, di model dey produce more results wey match wetin people expect, and dis give users better experience.

Some examples of fine-tuned Llama versions na [Japanese Llama](https://huggingface.co/elyza/ELYZA-japanese-Llama-2-7b?WT.mc_id=academic-105485-koreyst), wey specialize for Japanese, and [Llama Pro](https://huggingface.co/TencentARC/LLaMA-Pro-8B?WT.mc_id=academic-105485-koreyst), wey be better version of di base model.

### Mistral

[Mistral](https://huggingface.co/mistralai?WT.mc_id=academic-105485-koreyst) na open model wey focus strongly on high performance and efficiency. E dey use Mixture-of-Experts method, wey combine group of specialized expert models into one system. Depending on di input, dem select certain models to use. Dis make computation more effective because each model dey handle only di inputs wey e specialize in.

Some examples of fine-tuned Mistral versions na [BioMistral](https://huggingface.co/BioMistral/BioMistral-7B?text=Mon+nom+est+Thomas+et+mon+principal?WT.mc_id=academic-105485-koreyst), wey focus on medical field, and [OpenMath Mistral](https://huggingface.co/nvidia/OpenMath-Mistral-7B-v0.1-hf?WT.mc_id=academic-105485-koreyst), wey dey do mathematical computation.

### Falcon

[Falcon](https://huggingface.co/tiiuae?WT.mc_id=academic-105485-koreyst) na LLM wey Technology Innovation Institute create (**TII**). Dem train Falcon-40B with 40 billion parameters, and e don show say e fit perform better pass GPT-3 with smaller computing budget. Na because e dey use FlashAttention algorithm and multiquery attention, wey help am reduce di memory wey e need during inference. Since inference time don reduce, Falcon-40B dey suitable for chat applications.

Some examples of fine-tuned Falcon versions na [OpenAssistant](https://huggingface.co/OpenAssistant/falcon-40b-sft-top1-560?WT.mc_id=academic-105485-koreyst), an assistant wey dem build on open models, and [GPT4ALL](https://huggingface.co/nomic-ai/gpt4all-falcon?WT.mc_id=academic-105485-koreyst), wey perform better pass di base model.

## How to Choose

No be one answer dey for how to choose open model. One good place to start na to use di task filter feature for Microsoft Foundry model catalog. Dis go help you understand di kinds of tasks wey dem train di model for. Hugging Face still dey maintain LLM Leaderboard wey show you di models wey perform best based on certain metrics.

If you wan compare LLMs across different types, [Artificial Analysis](https://artificialanalysis.ai/?WT.mc_id=academic-105485-koreyst) na another very good resource:

![Model Quality](../../../translated_images/pcm/model-quality.aaae1c22e00f7ee1.webp?WT.mc_id=academic-105485-koreyst)
Source: Artificial Analysis

If you dey work on particular use case, e fit help to search for fine-tuned versions wey focus on di same area. Another good practice na to try different open models and see how dem perform based on wetin you and your users expect

## Next Steps

Di best thing about open models na say you fit start working with dem very quickly. Check out di [Microsoft Foundry model catalog](https://ai.azure.com?WT.mc_id=academic-105485-koreyst), wey get one special Hugging Face collection with di models wey we discuss here.

## Learning no stop here, continue your Journey

After you finish dis lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue to improve your knowledge of Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->