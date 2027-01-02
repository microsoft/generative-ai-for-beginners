# Wetin dey happen as we explore and compare different LLMs

[![Wetin dey happen as we explore and compare different LLMs](../../../translated_images/pcm/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Click the image wey dey up to watch video of this lesson_

For the lesson wey come before this one, we don see how Generative AI dey change the technology landscape, how Large Language Models (LLMs) dey work and how business—like our startup—fit use dem for their own cases and grow! For this chapter, we wan compare different kinds of large language models (LLMs) make we sabi their good sides and bad sides.

The next step for our startup journey na to explore the LLMs wey dey available now and understand which ones fit our use case.

## Introduction

This lesson go cover:

- Different kinds of LLMs wey dey available now.
- How to test, make changes, and compare different models for your use case for Azure.
- How to deploy LLM.

## Learning Goals

After you don finish this lesson, you go fit:

- Choose the correct model for your use case.
- Understand how to test, make changes, and improve how your model dey perform.
- Know how businesses dey deploy models.

## Understand different kinds of LLMs

LLMs fit get different categories based on their architecture, training data, and use case. If you understand these differences, e go help our startup choose the right model for the situation, and understand how to test, make changes, and improve performance.

Different kinds of LLM models dey, and the model wey you choose depend on wetin you wan use am do, your data, how much you ready to pay, and other things.

Depending on whether you wan use the models for text, audio, video, image generation, and so on, you fit choose different kinds of models.

- **Audio and speech recognition**. Whisper-style models still dey useful as general-purpose speech recognition models, but choices for production now include newer speech-to-text models like `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, and different diarization versions. Check language coverage, diarization, real-time support, latency, and cost for your situation. Learn more for [OpenAI speech-to-text documentation](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Image generation**. DALL-E and Midjourney na well-known options for image generation, but OpenAI image APIs wey dey now mainly use GPT Image models like `gpt-image-2`, while Stable Diffusion, Imagen, Flux, and other model families na common choices too. Compare how well dem follow prompts, editing support, style control, safety needs, and licensing. Learn more for [OpenAI image generation guide](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) and Chapter 9 of this curriculum.

- **Text generation**. Text models now include frontier models, reasoning models, smaller models wey get low latency, and open-weight models. Examples wey dey now include OpenAI GPT-5.x models, Anthropic Claude 4.x models, Google Gemini 3.x models, Meta Llama 4 models, and Mistral models. No choose based only on release date or price; compare task quality, latency, context window, tool use, safety behavior, regional availability, and total cost. The [Microsoft Foundry model catalog](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) na good place to compare models wey dey available for Azure.

- **Multi-modality**. Many models wey dey now fit handle more than text. Some fit take image, audio, or video as input; some fit call tools; and special models fit generate images, audio, or video. For example, current OpenAI models support text and image input, Gemini models fit support text, code, image, audio, and video input depending on the version, and Llama 4 Scout and Maverick na open-weight models wey get multimodal ability from the start. Always check each model card to see the input and output types wey e support before you build workflow around am.

When you choose model, e come with some basic abilities, but dem fit no reach wetin you need. Many times, your company get its own data wey you need to somehow give the LLM. You get different ways to handle this, and we go talk more about am for the sections wey dey come.

### Foundation Models versus LLMs

Stanford researchers na the first to use the term Foundation Model [wey Stanford researchers coin am](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) and dem define am as AI model wey meet some requirements, such as:

- **Dem train am with unsupervised learning or self-supervised learning**, meaning say dem train am with unlabeled multi-modal data, and dem no need people to annotate or label the data for the training process.
- **Dem na very large models**, wey dey based on very deep neural networks trained with billions of parameters.
- **Dem usually dey meant to act as a ‘foundation’ for other models**, meaning say dem fit serve as starting point to build other models on top, and fine-tuning fit do this.

![Foundation Models versus LLMs](../../../translated_images/pcm/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Image source: [Essential Guide to Foundation Models and Large Language Models | by Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

To make this difference clearer, make we use ChatGPT as historical example. Early versions of ChatGPT use GPT-3.5 as foundation model. OpenAI then use data for chat and alignment techniques to create tuned version wey perform better for conversation situations, like chatbots. Modern AI services often switch between different model versions, so the service name and the model name wey dey under am no always mean the same thing.

![Foundation Model](../../../translated_images/pcm/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Image source: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Open-Weight/Open-Source versus Proprietary Models

Another way to put LLMs into categories na to check whether dem dey open-weight, open-source, or proprietary.

Open-source and open-weight models make model files available for people to inspect, download, or customize, but their licenses no be the same. Some ones na fully open source, while others na open-weight models wey get restrictions on how to use dem. Dem fit help when business need more control over deployment, where data dey, cost, or customization. But teams still need to check license terms, serving costs, maintenance, security updates, and evaluation quality before dem use dem for production. Examples include [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), some [Mistral models](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst), and many models wey dey hosted on [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Proprietary models belong to provider and na the provider dey host dem. These models often dey optimized for managed production use and fit offer strong support, safety systems, tool integration, and scale. But customers usually no fit inspect or change the model weights, and dem need check provider terms for privacy, how long data dey kept, compliance, and acceptable use. Examples include [OpenAI models](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst), and [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Embedding versus Image generation versus Text and Code generation

We fit also group LLMs based on the kind of output wey dem generate.

Embeddings na a group of models wey fit change text into number format, wey dem call embedding, and wey represent the input text as numbers. Embeddings make am easier for machines to understand how words or sentences relate to each other, and other models fit use dem as input, like classification models or clustering models wey perform better with number data. People often use embedding models for transfer learning, where dem build model for another task wey get plenty data, then use the model weights (embeddings) again for other tasks wey come after. One example for this category na [OpenAI embeddings](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Embedding](../../../translated_images/pcm/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Image generation models na models wey dey generate images. People often use these models for image editing, image synthesis, and image translation. Dem often train image generation models with large image datasets, like [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), and people fit use dem to generate new images or edit images wey already dey, with inpainting, super-resolution, and colorization techniques. Examples include [GPT Image models](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [Stable Diffusion models](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst), and Imagen models.

![Image generation](../../../translated_images/pcm/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Text and code generation models na models wey dey generate text or code. People often use dem for text summarization, translation, and question answering. Dem often train text generation models with large text datasets, like [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), and people fit use dem to generate new text or answer questions. People often train code generation models, like [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), with large code datasets, like GitHub, and people fit use dem to generate new code or fix bugs for code wey already dey.

![Text and code generation](../../../translated_images/pcm/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Encoder-Decoder versus Decoder-only

To talk about different kinds of LLM architecture, make we use one example.

Imagine say your manager give you task to write quiz for students. You get two colleagues; one dey in charge of creating the content and the other dey in charge of reviewing am.

The person wey dey create content resemble decoder-only model: dem fit look the topic, see wetin you don already write, then continue to generate content based on that context. Dem dey very good at writing interesting and useful content, but dem no always be the best choice when the task na only to classify, retrieve, or encode information. Examples of decoder-only model families include GPT and Llama models.

The reviewer resemble Encoder-only model: dem dey look the course wey you write and the answers, notice how dem relate, and understand the context, but dem no too good at generating content. BERT na one example of Encoder-only model.

Imagine say we fit get person wey fit create and review the quiz too; na Encoder-Decoder model be that. BART and T5 na some examples.

### Service versus Model

Now, make we talk about the difference between service and model. Service na product wey Cloud Service Provider dey offer, and e often combine models, data, and other parts. Model na the main part of service, and e often be foundation model, like LLM.

Services often dey optimized for production use and dem often dey easier to use than models because of graphical user interface. But services no always free, and dem fit need subscription or payment to use am. In return, you dey use the service owner’s equipment and resources, manage expenses better, and scale easily. One example of service na [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), wey get pay-as-you-go price plan, meaning say users pay based on how much dem use the service. Azure OpenAI Service also get enterprise-grade security and responsible AI framework on top of the models' abilities.

Models na neural network files: parameters, weights, architecture, tokenizer, and supporting configuration. To run model locally or for private environment, you need suitable hardware, serving infrastructure, monitoring, and either compatible open-source/open-weight license or commercial license. You fit host open-weight models like Llama 4 or Mistral models yourself, but dem still need computing power and operational knowledge.

## How to test and make changes with different models to understand how dem perform on Azure

After our team don explore the LLMs wey dey available now and find some good options for their situations, the next step na to test dem with their data and workload. Na process wey you dey repeat, using experiments and measurements.
Most of the models wey we mention for the paragraphs before this one (OpenAI models, open-weight models like Llama 4 and Mistral, and Hugging Face models) dey available for [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), wey dem dey call Azure AI Studio before/Azure AI Foundry na one Azure platform for building AI apps and agents. E help developers manage the whole process, from trying things out and evaluation to deployment, monitoring, and governance. The model catalog for Microsoft Foundry allow user to:

- Find the foundation model wey dem want for the catalog, including models wey Azure dey sell and models from partners and community providers. Users fit filter by task, provider, license, deployment option, or name.

![Model catalog](../../../translated_images/pcm/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Check the model card, including detailed information about wetin dem intend to use am for and the training data, code examples, and evaluation results for the internal evaluations library.

![Model card](../../../translated_images/pcm/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Compare benchmarks for different models and datasets wey dey available for the industry, to check which one fit the business situation, using the [Model Benchmarks](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) pane.

![Model benchmarks](../../../translated_images/pcm/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Fine-tune models wey dem support with your own training data to improve how the model perform for specific workload, using the experimentation and tracking abilities of Microsoft Foundry.

![Model fine-tuning](../../../translated_images/pcm/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Deploy the original pre-trained model or the fine-tuned version to remote real-time inference endpoint, using managed compute or serverless deployment options, so apps fit use am.

![Model deployment](../../../translated_images/pcm/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> No be all models for catalog dey available now for fine-tuning and/or deployment wey you dey pay as you use am. Check the model card to see details about wetin the model fit do and the things wey e no fit do.

## How to make LLM results better

We don explore different kinds of LLMs with our startup team, using one cloud platform (Microsoft Foundry) wey dey allow us compare different models, test dem with test data, improve how dem perform, and deploy dem on inference endpoints.

But when person suppose fine-tune model instead of using one wey don already train? Any other ways to improve how model perform for specific work?

Business fit use different approaches to get the results wey dem need from LLM. When you dey deploy LLM for production, you fit choose different model types wey don get different levels of training, complexity, cost, and quality. Here be some different approaches:

- **Prompt engineering with context**. The idea na to give enough context for your prompt so you go get the answers wey you need.

- **Retrieval Augmented Generation, RAG**. Your data fit dey for database or web endpoint, for example. To make sure say this data, or part of am, dey included when you dey prompt, you fit fetch the relevant data and put am inside the user prompt.

- **Fine-tuned model**. For this one, you don train the model more with your own data, wey make am more accurate and responsive to wetin you need, but e fit cost plenty.

![How dem dey deploy LLMs](../../../translated_images/pcm/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Image source: [Four ways wey businesses dey deploy LLMs | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Prompt Engineering with Context

Pre-trained LLMs dey do general natural language tasks well well, even if you call dem with short prompt, like one sentence to complete or one question — the learning wey dem call “zero-shot”.

But the more the user fit explain wetin e want, with detailed request and examples — the Context — the more accurate the answer go be and the more e go match wetin the user expect. For this case, we dey talk about “one-shot” learning if the prompt get only one example, and “few-shot learning” if e get many examples.
Prompt engineering with context na the cheapest way to start.

### Retrieval Augmented Generation (RAG)

LLMs get one limitation: dem fit use only the data wey dem use train dem to generate answer. This mean say dem no know anything about things wey happen after dem finish training, and dem no fit access information wey no dey public (like company data).
You fit solve this with RAG, one technique wey dey add external data to the prompt as document chunks, while e dey consider the prompt length limit. Vector database tools dey support this (like [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) wey dey find useful chunks from different data sources wey don already set, then add dem to the prompt Context.

This technique dey very useful when business no get enough data, time, or resources to fine-tune LLM, but still want make e perform better for one specific kind of work and reduce the risk of answers wey model make up, wey don old, or wey no get support.

### Fine-tuned model

Fine-tuning na process wey dey use transfer learning to ‘adapt’ model for one downstream task or solve one specific problem. Unlike few-shot learning and RAG, e dey create one new model with updated weights and biases. E need training examples wey each get one input (the prompt) and the output wey go with am (the completion).
This na the better approach if:

- **Using smaller models for specific tasks**. Business want fine-tune smaller model for one narrow task instead of prompting bigger frontier model again and again, so the solution go cost less and work faster.

- **Thinking about latency**. Latency dey important for one specific use case, so person no fit use very long prompts, or the number of examples wey model need learn from no fit inside the prompt length limit.

- **Adapting behavior wey no dey change**. Business get plenty high-quality examples and want the model to follow one task pattern, output format, tone, or style for one domain every time. If the main problem na new facts or private knowledge wey dey change often, use RAG instead of depending on fine-tuning alone.

### Trained model

To train LLM from scratch na surely the hardest and most complex approach to use. E need huge amount of data, skilled people, and enough computing power. Person suppose consider this option only when business get one use case for specific domain and plenty data wey relate to that domain.

## Test wetin you don learn

Which approach fit help improve LLM completion results?

1. Prompt engineering with context
1. RAG
1. Fine-tuned model

A: All three fit help. Start with prompt engineering and context for quick improvements, then use RAG when the model need current facts or private business data. Choose fine-tuning when you get enough high-quality examples and need the model to follow one task, format, tone, or domain pattern every time.

## 🚀 Challenge

Read more about how you fit [use RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) for your business.

## Good Work, Continue Your Learning

After you finish this lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue improving wetin you know about Generative AI!

Go to Lesson 3, where we go look at how to [build with Generative AI in a responsible way](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->