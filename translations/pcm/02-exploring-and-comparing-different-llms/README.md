# Explorim an compare different LLM dem

[![Explorim an compare different LLM dem](../../../translated_images/pcm/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Click di pikin wey dey up make you fit see video for dis lesson_

Wit di lesson wey we do before, we don see how Generative AI dey change di technology area, how dem Large Language Models (LLMs) dey work and how business like our startup fit use am for their own mata dem make dem grow! For dis chapter, we go try make we compare an see wetin different kind big language models (LLMs) fit do, we go try sabi their good an bad side dem.

Di next step for our startup journey na to find out di koko for di LLM dem wey dey now an see which one go match well wit our own kind use.

## Introduction

Dis lesson go talk bout:

- Different kind LLM dem wey dey for di present market.
- How you go fit test, change small-small, and compare different models for your own use case for Azure.
- How you go fit deploy one LLM.

## Wetin you go learn

After you finish dis lesson, you go fit:

- Choose di correct model wey go work for your use case.
- Understand how to test, change, and make your model better.
- Know how business dem dey deploy models.

## Understand different kind LLM dem

LLM dem fit get plenti ways to categorize am based on how dem built am, di data dem use to train am, and how you wan use am. To sabi these kind difference go help our startup choose correct model for di work and sabi how to test, change, and make am better.

Plenty different kind LLM models dey, di model wey you go pick depend on wetin you want use am for, your data, how much money you fit spend, an more.

If you wan use di model for text, audio, video, picture generation, and so on, you fit select different kind model.

- **Audio an speech recognition**. Whisper-style models still dey useful for general speech recognition but now for production you fit also choose newer speech-to-text models like `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, and diarization variants dem. Check language coverage, diarization, real-time support, latency, plus cost for your own situation. Learn more for di [OpenAI speech-to-text documentation](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Image generation**. DALL-E an Midjourney na well-known image generation options but di current OpenAI image APIs center on GPT Image models like `gpt-image-2`, while Stable Diffusion, Imagen, Flux, an other model family dem dey common too. Compare prompt follow-up, editing support, style control, safety need, an licensing. Learn more for di [OpenAI image generation guide](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) an Chapter 9 for dis curriculum.

- **Text generation**. Text model dem get frontier models, reasoning models, smaller low-latency models, an open-weight models. Current examples na OpenAI GPT-5.x models, Anthropic Claude 4.x models, Google Gemini 3.x models, Meta Llama 4 models, and Mistral models. No come pick based on release date or price only; compare task quality, latency, context window, tool use, safety behavior, regional availability, plus total cost. Di [Microsoft Foundry model catalog](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) na good place to compare models wey dey for Azure.

- **Multi-modality**. Plenty current models fit do pass text. Some fit accept image, audio, or video inputs; some fit call tools; and specialized models fit generate images, audio, or video. For example, current OpenAI models fit support text and image input, Gemini models fit support text, code, image, audio, and video inputs based on di version, and Llama 4 Scout an Maverick na open-weight natively multimodal models. Always check model card for wetin e fit handle for input and output before you build your workflow.

To pick model mean say you get some basic power, but dat one no too strong sometimes. Mostly, you get your company own data wey you need to tell LLM about. You get some ways to do am and we go talk more about am later for next sections.

### Foundation Models versus LLMs

Di word Foundation Model na [Stanford researchers](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) coin am and dem define am as AI model wey get some criteria like:

- **Dem train am with unsupervised learning or self-supervised learning**, mean say dem train am on unlabeled multi-modal data and no need human dem for annotate or label di data to train am.
- **Dem big model well well**, based on deep neural networks wey dem train on billions of parameters.
- **Dem suppose be ‘foundation’ for other models**, mean say you fit use am as starting point to build other models on top, by fine-tuning.

![Foundation Models versus LLMs](../../../translated_images/pcm/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Image source: [Essential Guide to Foundation Models and Large Language Models | by Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

To make dis clearer, make we take ChatGPT as example from history. Early version of ChatGPT use GPT-3.5 as foundation model. OpenAI then use chat-specific data an alignment techniques to make tuned version wey dey better for conversational mata like chatbots. Modern AI services dey often waka between different model versions, so di service name and di base model name no always one sama tin.

![Foundation Model](../../../translated_images/pcm/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Image source: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Open-Weight/Open-Source versus Proprietary Models

Another way to waka through LLMs na if dem be open-weight, open-source, or proprietary.

Open-source an open-weight models dem make di model artifact open for inspection, download, or customization, but their license different. Some pure open source, others na open-weight wey get some usage restrictions. Dem fit help if business need more control for deployment, data location, cost or customization. But team still need check license terms, serving costs, maintenance, security updates, and evaluation quality before dem use for production. Examples na [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), some [Mistral models](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst), and plenty models wey dey for [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Proprietary models na those wey provider get an dem dey host am. These models dey usually optimized for managed production use and fit offer strong support, safety systems, tool integration, and scale. But customers no too fit inspect or change di model weights, and dem must check provider terms about privacy, retention, compliance, and acceptable use. Examples na [OpenAI models](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst), an [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Embedding versus Image generation versus Text and Code generation

LLMs fit categorize based on wetin dem generate as output.

Embeddings na set of models wey fit turn text into numbers, wey dem dey call embedding, and dat one na numerical way to represent the input text. Embeddings make am easier for machine to sabi relationship between words or sentences and other models fit use am as input like classification models or clustering models wey better for numerical data. Embedding models dey often used for transfer learning, wey mean say dem build one model for one kind task wey get plenty data, then dem reuse di model weights (embeddings) for other tasks wey come after. Example na [OpenAI embeddings](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Embedding](../../../translated_images/pcm/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Image generation models na those models wey dey generate pictures. Dem dey often use am for image editing, image synthesis, and image translation. These models dey train on big datasets like [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), and fit generate new pictures or edit old pictures wit inpainting, super-resolution, and colorization techniques. Examples na [GPT Image models](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [Stable Diffusion models](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst), an Imagen models.

![Image generation](../../../translated_images/pcm/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Text an code generation models na models wey dey produce text or code. Dem dey use am for text summarization, translation, an question answering. Text generation models dey train on big datasets like [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), and fit generate new text or answer question. Code generation models like [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst) dey train on code datasets like GitHub, and fit generate new code or fix bugs for code wey dey.

![Text and code generation](../../../translated_images/pcm/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Encoder-Decoder versus Decoder-only

To talk about how LLM architectures different, make we use analogy.

Imagine say your manager give you work to write quiz for students. You get two colleagues; one dey create content, the other dey check am.

Di content creator like decoder-only model: dem fit look di topic, see wetin you don write and then continue to write more based on dat. Dem sabi write good, interesting and informative content, but no always best if di work na just to classify, retrieve or encode info. Examples of decoder-only models na GPT an Llama.

Di person wey dey check content na like Encoder-only model; dem dey look course plus answers, dey see relationship and understand context but dem no too sabi generate content. Example of encoder-only model na BERT.

Imagine say we fit get person wey fit create and check quiz too, dis one na Encoder-Decoder model. Examples na BART and T5.

### Service versus Model

Now, make we talk about difference between service and model. Service na wetin Cloud Service Provider offer you, e fit be mix of models, data, an other tins. Model na core part of service and e fit be foundation model like LLM.

Services dey usually optimized for production use and dey easier to use pass models, dem get graphic user interface. But services no dey always free, e fit need subscription or payment so dem fit use di service owner equipment an resources, optimize expenses an make scaling easy. Example na [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst) wey get pay-as-you-go plan wey mean say user go pay based on how much dem use di service. Azure OpenAI Service get enterprise-grade security plus responsible AI framework on top of di model power.

Models na neural network tins: parameters, weights, architecture, tokenizer and configuration. To run model locally or private, you go need correct hardware, serving infrastructure, monitoring, plus license wey fit be open-source/open-weight or commercial license. Open-weight models like Llama 4 or Mistral fit self-host, but still dem need computational power and people wey sabi run am.

## How to test an make changes with different models to sabi performance for Azure

When our team don explore current LLMs market and find better candidates for their own case, di next step na to test dem on their data and workload. Dis na small-small process wey dem dey do by experiments and measurement.
Most models wey we mention for before paragraphs (OpenAI models, open-weight like Llama 4 and Mistral, and Hugging Face models) dey available for [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), wey before na Azure AI Studio/Azure AI Foundry, na one platform on Azure wey help build AI apps and agents. E dey help developers manage everything from experimentation, evaluation, deploy, monitoring, and governance. Model catalog for Microsoft Foundry dey let user:

- Find foundation model wey dem like for catalog, including models wey Azure sell and from partners plus community providers. Users fit filter by task, provider, license, deployment option, or name.

![Model catalog](../../../translated_images/pcm/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Look model card, with full description of intended use, training data, code samples and results from internal evaluation.

![Model card](../../../translated_images/pcm/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Compare benchmarks from many models an datasets wey dey industry to know which one fit business case well, for [Model Benchmarks](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) panel.

![Model benchmarks](../../../translated_images/pcm/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Fine-tune supported models with your own training data to make model better for your specific work, using the experimentation and tracking inside Microsoft Foundry.

![Model fine-tuning](../../../translated_images/pcm/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Deploy original pre-trained model or fine-tuned version to remote real-time inference endpoint, use managed compute or serverless deployment options, to let apps use am.

![Model deployment](../../../translated_images/pcm/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Not all models in the catalog dey available now for fine-tuning and/or pay-as-you-go deployment. Check the model card to sabi the model capabilities and wetin e no fit do.

## How to Make LLM Results Beta Pass

Our startup team don try different kain LLMs plus one cloud platform (Microsoft Foundry) weh dey help us compare different models, test dem on test data, make dem beta, and put dem for inference endpoints.

But when dem go fit think say make dem fine-tune model instead make dem use pre-trained one? E get other way to make model beta on special work?

E get different way wey business fit use take get the kind results dem want from LLM. You fit choose different kain models wey dem train reach different level when you dey deploy LLM for production, with different level of wahala, cost, and quality. Here na some kain way:

- **Prompt engineering with context**. Di idea na to give enough context when you dey ask so say you go get the correct answers.

- **Retrieval Augmented Generation, RAG**. Your data fit dey inside database or web endpoint, for example, so to make sure say the data or part of am dey for the time you dey ask, you fit bring the data join for the prompt wey the user go ask.

- **Fine-tuned model**. For here, you go train the model more with your data, make e dey more accurate and fit your need well but e fit cost you.

![LLMs deployment](../../../translated_images/pcm/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Img source: [Four Ways that Enterprises Deploy LLMs | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Prompt Engineering with Context

Pre-trained LLMs dey very good for general natural language tasks, even if you just call dem with short prompt, like one sentence to complete or question – na so dem dey do “zero-shot” learning.

But di more you fit frame your question well, with detailed request and examples – the Context – di answer go dey correct and closer to wetin you want. For this case, we dey talk “one-shot” learning if prompt get one example and “few shot learning” if e get many examples.
Prompt engineering with context na the cheapest way to start with.

### Retrieval Augmented Generation (RAG)

LLMs get limit say dem fit only use data wey dem use train dem to generate answer. This mean say dem no sabi anything about wetin happen after dem finish training, and dem no fit see private info (like company data).
This one fit solve with RAG, one technique wey dey add external data as chunks of documents join prompt, based on prompt length limit. This one dey supported by Vector database tools (like [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) wey fit find the correct chunks from different data source dem and add am to prompt Context.

This kind technique beta well well when business no get enough data, no get enough time, or no get resource to fine-tune LLM, but still want make e beta for special task and reduce the chance say model go lie, give old info, or talk wrong.

### Fine-tuned model

Fine-tuning na process wey use transfer learning to ‘adapt’ model to one kain specific work or solve one kind problem. E different from few-shot learning and RAG, e produce new model with updated weights and biases. E need training examples wey get one input (the prompt) and the output (the completion).
This one na better way if:

- **Using smaller task-specific models**. Business fit want fine-tune smaller model for one narrow task instead of dey ask bigest model plenty times, so e go cheaper and faster.

- **Considering latency**. Latency important for one kain use-case, so you no fit use long prompts or many examples wey the model suppose learn no fit enter prompt length limit.

- **Adapting stable behavior**. Business get many good examples and want model always follow one pattern, output format, tone, or domain style. If di main palava na fresh facts or private info wey dey change often, better use RAG than fine-tune only.

### Trained model

Training LLM from start na the hardest and most complex way, e need plenty data, skillful people, plus power for computer. This one you go try only if business get special domain use case and plenty domain-focused data.

## Knowledge check

Wetin fit be correct way to make LLM completion results beta?

1. Prompt engineering with context
1. RAG
1. Fine-tuned model

A: All three fit help. Start with prompt engineering and context for quick beta, and use RAG when model need current facts or private business data. Choose fine-tune if you get enough good examples and want model to always follow task, format, tone or domain pattern.

## 🚀 Challenge

Read more on how you fit [use RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) for your business.

## Great Work, Continue Your Learning

After you finish this lesson, check our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue to sabi more about Generative AI!

Go Lesson 3 where we go see how to [build with Generative AI Responsibly](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->