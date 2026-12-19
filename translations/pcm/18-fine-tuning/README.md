[![Open Source Models](../../../translated_images/pcm/18-lesson-banner.f30176815b1a5074.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/6UAwhL9Q-TQ?si=5jJd8yeQsCfJ97em)

# How to Fine-Tune Your LLM

To use large language models build generative AI apps dey come with new challenges. One important issue na to make sure say response quality (accuracy and relevance) for wetin model generate for one user request. For lessons before, we don discuss methods like prompt engineering and retrieval-augmented generation wey dey try solve the problem by _changing the prompt input_ wey go enter the model wey dey already.

For today lesson, we go discuss third method, **fine-tuning**, wey dey try solve the challenge by _training the model again by itself_ with extra data. Make we enter the details.

## Wetin You Go Learn

This lesson go introduce the idea of fine-tuning language models wey dem don train before, explore the benefits and challenges of this method, and show when and how to use fine-tuning to improve how your generative AI models perform.

By the time you finish this lesson, you suppose fit answer these questions:

- Wetin be fine-tuning for language models?
- When and why fine-tuning dey useful?
- How I fit fine-tune model wey dem don train before?
- Wetin be the limits of fine-tuning?

You ready? Make we start.

## Illustrated Guide

You wan see the big picture of wetin we go cover before we start? Check this illustrated guide wey describe the learning journey for this lesson - from learning the main ideas and reason for fine-tuning, to understanding the process and best practices for doing the fine-tuning work. This topic dey interesting to explore, so no forget to check the [Resources](./RESOURCES.md?WT.mc_id=academic-105485-koreyst) page for extra links wey go support your self-guided learning journey!

![Illustrated Guide to Fine Tuning Language Models](../../../translated_images/pcm/18-fine-tuning-sketchnote.11b21f9ec8a70346.webp?WT.mc_id=academic-105485-koreyst)

## Wetin be fine-tuning for language models?

As the definition talk, large language models na _pre-trained_ with plenty text wey dem gather from different sources, including the internet. As we don learn for lessons before, we need methods like _prompt engineering_ and _retrieval-augmented generation_ to improve the quality of the model responses to user questions (wey dem call "prompts").

One popular prompt-engineering method na to guide the model more on wetin you expect for the response, either by giving am _instructions_ (clear guidance) or _giving am small number of examples_ (guidance through examples). Dem dey call this _few-shot learning_ but e get two limits:

- Model token limits fit restrict how many examples you fit give, and reduce how well e go work.
- Model token costs fit make am expensive to add examples to every prompt, and reduce flexibility.

Fine-tuning na common practice for machine learning systems. We take model wey dem don train before and train am again with new data to improve how e perform for one specific task. For language models, we fit fine-tune the model wey dem don train before _with selected examples for one particular task or application area_ to create **custom model** wey fit get better accuracy and relevance for that specific task or area. One extra benefit of fine-tuning na say e fit reduce the number of examples wey you need for few-shot learning - so e go reduce token use and the costs wey follow am.

## When and why we suppose fine-tune models?

For _this_ context, when we talk about fine-tuning, we mean **supervised** fine-tuning, wey dem dey train the model again by **adding new data** wey no dey inside the original training dataset. This one different from unsupervised fine-tuning, wey dem train the model again with the original data, but with different hyperparameters.

The main thing to remember na say fine-tuning na advanced method wey need some level of expertise to get the results wey you want. If you no do am well, e fit no give the improvements wey you expect, and e fit even make the model perform worse for the area wey you target.

So, before you learn "how" to fine-tune language models, you need know "why" you suppose choose this method, and "when" to start fine-tuning. Start by asking yourself these questions:

- **Use Case**: Wetin be your _use case_ for fine-tuning? Which part of the current pre-trained model you wan improve?
- **Other Options**: You don try _other techniques_ to get the results wey you want? Use dem create baseline wey you fit compare with.
  - Prompt engineering: Try methods like few-shot prompting with examples of relevant prompt responses. Check the quality of the responses.
  - Retrieval Augmented Generation: Try adding results wey you find by searching your data to prompts. Check the quality of the responses.
- **Costs**: You don identify the costs for fine-tuning?
  - Tunability - the pre-trained model dey available for fine-tuning?
  - Effort - to prepare training data, evaluate and improve the model.
  - Compute - to run fine-tuning jobs and deploy the fine-tuned model
  - Data - access to enough good-quality examples to make fine-tuning effective
- **Benefits**: You don confirm the benefits of fine-tuning?
  - Quality - the fine-tuned model perform pass the baseline?
  - Cost - e dey reduce token use by making prompts simpler?
  - Extensibility - you fit use the base model again for new areas?

When you answer these questions, you suppose fit decide whether fine-tuning na the right method for your use case. Ideally, the method make sense only if the benefits pass the costs. Once you decide to continue, na time to think about _how_ you fit fine-tune the pre-trained model.

You wan understand the decision-making process better? Watch [To fine-tune or not to fine-tune](https://www.youtube.com/watch?v=0Jo-z-MFxJs)

## How we fit fine-tune model wey dem don train before?

To fine-tune model wey dem don train before, you need:

- model wey dem don train before, to fine-tune
- dataset to use for fine-tuning
- training environment to run the fine-tuning job
- hosting environment to deploy the fine-tuned model

## Fine-Tuning for Microsoft Foundry

[Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) na the place wey you fit fine-tune, deploy, and manage custom models for Azure today (e bring together wetin be Azure OpenAI Studio and Azure AI Studio before). Before you start job, e go help to understand the options wey Foundry give you - and the best practices wey the platform recommend. Under the hood, Foundry dey use **LoRA (low-rank adaptation)** to fine-tune models well, so training dey faster and cheaper pass training every weight again.

### Step 1: Choose training technique

Foundry dey support three fine-tuning techniques. **Start with SFT** - e cover the widest range of situations.

| Technique | Wetin e dey do | When to use am |
| --- | --- | --- |
| **Supervised Fine-Tuning (SFT)** | E dey train with input/and output example pairs so the model go learn to produce the responses wey you want. | The usual choice for most tasks: specialization for one area, task performance, style and tone, following instructions, and adapting to language. |
| **Direct Preference Optimization (DPO)** | E dey learn from _responses wey people prefer and no prefer_ pairs, to make outputs match wetin people prefer. | To improve response quality, safety, and alignment when you get comparative feedback. |
| **Reinforcement Fine-Tuning (RFT)** | E dey use reward signals from _graders_ to improve complex behaviours with reinforcement learning. | Areas wey get clear objectives and need plenty reasoning (math, chemistry, physics) wey get clear correct/and wrong answers. E need more ML expertise. |

### Step 2: Choose training tier

Foundry let you choose how and where training go happen:

- **Standard** - e dey train for your resource region and guarantee say your data go remain there. Use am when data must stay for one particular region.
- **Global** - cheaper and faster to queue because e dey use capacity outside your region (dem dey copy data and weights go the training region). E good as the default when data residency no be requirement.
- **Developer** - the cheapest option, wey dey use spare capacity with no latency/SLA guarantees (jobs fit pause and continue again). E ideal for experiments.

### Step 3: Choose base model

> **Lifecycle blocker (checked 11 December 2026):** The `gpt-4.1-mini` SFT exercise no get certification beyond **11 June 2027**. Azure dey separate training retirement (no earlier than **14 April 2027** for current customers) from fine-tuned deployment retirement (**14 October 2027**). Direct OpenAI self-serve fine-tuning go shut down **15 December 2026**. Keep the SFT learning objective: model wey support inference or reinforcement fine-tuning no automatically mean say e fit replace SFT. Check the [provider lifecycle review](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) before you start job.

The [current training support table](https://learn.microsoft.com/azure/foundry/fine-tuning/overview?WT.mc_id=academic-105485-koreyst#supported-models) show which models support SFT, DPO, and RFT. Training support different from support for serving the result: the retirement date for inference model no be guarantee for training.

OpenAI's `gpt-oss-20b` na one possible SFT migration path, no be confirmed replacement. Foundry document Managed Training with Data zone or Global training and **Global Standard serverless deployment only**; you no need arrange training GPUs. But the retirement schedule we check no confirm how long this model training and fine-tuned serving go continue, up to **11 June 2027**. The `gpt-oss-120b` date for the inference offer no apply to `gpt-oss-20b`.

Before dem move the notebook, one maintainer need confirm the lifecycle period, training resource and region wey qualify, access to the model wey dem choose, and budget for training and serving. The [SFT Python guide](https://learn.microsoft.com/azure/foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) explain Azure v1 upload and job API. Migration also need clear deployment step before inference; direct OpenAI fine-tuned model ID no be Azure deployment name. Leave the current exercise marked blocked until dem complete these checks, instead of quietly changing SFT to RFT.

> Foundry get two modalities: **serverless** (pay-as-you-use pricing, no GPU quota to manage, OpenAI and selected models) and **managed compute** (bring-your-own VMs through Azure Machine Learning, for the widest range of models). Most people suppose start with serverless.

### Foundry best practices

- **Start with baseline.** Measure the base model with prompt engineering and RAG _before_ you fine-tune, so you fit prove the improvement.
- **Start small, then increase.** Start with 50-100 high-quality examples to confirm the method, then grow am to 500+ for production. Quality pass quantity - remove low-quality examples.
- **Format data well.** Training and validation files must be JSONL, UTF-8 **with BOM**, and below 512 MB, using chat-completions message format. Always include validation file so you fit watch out for overfitting.
- **Keep the training system prompt for inference.** Use the same system message wey you use during training when you call the model.
- **Evaluate checkpoints - no deploy the last one without checking.** Foundry dey keep the last three epochs as checkpoints wey you fit deploy; choose the one wey work best for different data by checking `train_loss` / `valid_loss` and token accuracy.
- **Measure token cost together with quality** when you dey compare the fine-tuned model with the baseline.
- **Improve am with continuous fine-tuning.** You fit fine-tune model wey dem don fine-tune before with new data (supported for OpenAI models).
- **Remember hosting costs.** Dem dey charge hourly for deployed custom model, and dem go remove deployment wey no dey active after 15 days - remove wetin you no need.

Follow the full walkthrough from start to finish for [Customize a model with fine-tuning](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst), and check the guides for [DPO](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-direct-preference-optimization?WT.mc_id=academic-105485-koreyst) and [RFT](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/reinforcement-fine-tuning?WT.mc_id=academic-105485-koreyst) when you ready to try the other techniques.

## Fine-Tuning in Action

These resources show how fine-tuning workflow dey work with selected datasets. Before you start paid job, check the model and hosting service for each tutorial against the lifecycle review above. You need account with the particular provider, plus access to the model and datasets wey matter.

| Provider     | Tutorial                                                                                                                                                                       | Description                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| OpenAI       | [How to fine-tune chat models](https://github.com/openai/openai-cookbook/blob/main/examples/How_to_finetune_chat_models.ipynb?WT.mc_id=academic-105485-koreyst)                | Learn how to fine-tune recent OpenAI chat model for one specific area ("recipe assistant") by preparing training data, running the fine-tuning job, and using the fine-tuned model for inference.                                                                                                                                                                                                                                              |
| Microsoft Foundry | [Customize a model with fine-tuning](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | Learn how to fine-tune model wey dem dey support now, like `gpt-4.1-mini` **for Azure** with Microsoft Foundry: prepare and upload training and validation data, run the fine-tuning job, then deploy and use the new model.                                                                                                                                                                                                                                                                 |
| Hugging Face | [Fine-tune LLMs with Hugging Face](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst)                                               | Dis blog post go guide you as you dey fine-tune one _open LLM_ (for example: `CodeLlama 7B`) wey dey use di [transformers](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) library & [Transformer Reinforcement Learning (TRL)](https://huggingface.co/docs/trl/index?WT.mc_id=academic-105485-koreyst) wey get open [datasets](https://huggingface.co/docs/datasets/index?WT.mc_id=academic-105485-koreyst) for Hugging Face. |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🤗 AutoTrain | [Fine-tune LLMs with AutoTrain](https://github.com/huggingface/autotrain-advanced/?WT.mc_id=academic-105485-koreyst)                                                         | AutoTrain (or AutoTrain Advanced) na Python library wey Hugging Face develop, wey dey allow you fine-tune for plenty different tasks, including LLM fine-tuning. AutoTrain na solution wey no need coding, and you fit fine-tune for your own cloud, for Hugging Face Spaces or locally. E dey support web-based GUI, CLI, and training through yaml config files.                                                                               |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🦥 Unsloth | [Fine-tune LLMs with Unsloth](https://github.com/unslothai/unsloth?WT.mc_id=academic-105485-koreyst)                                                         | Unsloth na open-source framework wey dey support LLM fine-tuning and reinforcement learning (RL). Unsloth dey make local training, evaluation, and deployment easy with [notebooks](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). E still dey support text-to-speech (TTS), BERT and multimodal models. To start, read their guide wey explain am step by step: [Fine-tuning LLMs Guide](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide).                                                                          |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
## Wetin You Go Do

Choose one of di tutorials wey dey above and follow am. _We fit make one version of dese tutorials inside Jupyter Notebooks for dis repo, just for reference. Abeg use di original sources direct to get di latest versions_.

## You Don Do Well! Continue Your Learning.

After you finish dis lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) make you continue to improve wetin you sabi about Generative AI!

Congratulations!! You don finish di final lesson for di v2 series of dis course! No stop to dey learn and build. \*\*Check out di [WETIN GO HELP YOU](RESOURCES.md?WT.mc_id=academic-105485-koreyst) page to see more suggestions for dis topic.

We don also update our v1 series of lessons with more assignments and concepts. So take small time to refresh wetin you sabi—and abeg [share your questions and feedback](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst) make you help us improve dese lessons for di community.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->