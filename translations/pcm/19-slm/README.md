# Introduction to Small Language Models for Generative AI for Beginners
Generative AI na field of artificial intelligence wey dey fascinating, wey focus na to create systems wey fit generate new content. This content fit range from text and images reach music and even complete virtual environments. One of the most exciting ways to use generative AI na for language models.

## Wetin Be Small Language Models?

Small Language Model (SLM) na smaller version of large language model (LLM), wey dey use many of the architecture principles and techniques of LLMs, but e need far less computing resources. 

SLMs na one group of language models wey dem design to generate text wey resemble human writing. Unlike their bigger counterparts, like GPT-4, SLMs dey smaller and more efficient, so dem suit applications wey get limited computing resources. Even though dem small, dem still fit do different tasks. Most times, dem dey build SLMs by compressing or distilling LLMs, with the aim to keep plenty of the original model functionality and language ability. This reduction for model size dey reduce the overall complexity, so SLMs dey more efficient for memory use and computing requirements. Even with these optimizations, SLMs still fit do plenty natural language processing (NLP) tasks:

- Text Generation: To create sentences or paragraphs wey make sense and fit the context.
- Text Completion: To predict and complete sentences based on prompt wey person give.
- Translation: To change text from one language to another.
- Summarization: To make long text shorter and easier to understand.

Though dem fit get some trade-offs for performance or how deep dem understand, compared with their bigger counterparts. 

## How Small Language Models Dey Work?
Dem dey train SLMs with plenty text data. As dem dey train am, dem dey learn the patterns and structure of language, wey enable dem to generate text wey correct for grammar and fit the context. The training process include:

- Data Collection: To gather large text datasets from different sources.
- Preprocessing: To clean and arrange the data so e go ready for training.
- Training: To use machine learning algorithms teach the model how to understand and generate text.
- Fine-Tuning: To adjust the model so e fit perform better for specific tasks.

The way dem dey develop SLMs match the growing need for models wey fit run for places wey get limited resources, like mobile devices or edge computing platforms, where full-scale LLMs fit no practical because dem need plenty resources. By focusing on efficiency, SLMs dey balance performance with easy access, so people fit use dem more widely across different fields.

![slm](../../../translated_images/pcm/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Learning Objectives

For this lesson, we wan introduce the knowledge of SLM and combine am with Microsoft Phi-3 to learn different scenarios for text content, vision and MoE.

By the time this lesson finish, you suppose fit answer these questions:

- Wetin be SLM?
- Wetin be the difference between SLM and LLM?
- Wetin be the Microsoft Phi-3/3.5 Family?
- How person fit run inference with the Microsoft Phi-3/3.5 Family?

You ready? Make we start. The Phi-3/3.5 comparisons wey dey below still be part of the lesson's
learning objectives. The [Foundry Local text diagnostic](#foundry-local-text-diagnostic)
dey check another cached Phi model; e no complete the vision or
mixture-of-experts exercises.

## The Differences Between Large Language Models (LLMs) and Small Language Models (SLMs)

Both LLMs and SLMs dey based on the basic principles of probabilistic machine learning, and dem dey use similar methods for their architecture design, training methods, data generation processes, and model evaluation techniques. But some important factors dey separate these two kinds of models.

## Ways to Use Small Language Models

People fit use SLMs for plenty things, including:

- Chatbots: To give customer support and chat with users.
- Content Creation: To help writers generate ideas or even draft complete articles.
- Education: To help students with writing assignments or learn new languages.
- Accessibility: To create tools for people with disabilities, like text-to-speech systems.

**Size**
  
One main difference between LLMs and SLMs na the size of the models. LLMs, like ChatGPT (GPT-4), fit get about 1.76 trillion parameters, but open-source SLMs like Mistral 7B get far fewer parameters—about 7 billion. This difference mostly come from how the models dey built and trained. For example, ChatGPT dey use self-attention mechanism inside an encoder-decoder framework, while Mistral 7B dey use sliding window attention, wey make training more efficient inside decoder-only model. This difference for architecture get big effect on the complexity and performance of these models.

**Understanding**

Dem usually optimize SLMs to perform well for specific fields, so dem fit specialize well but still get limited ability to understand broad context across many areas of knowledge. But LLMs dey aim to imitate human-like intelligence more widely. Dem train LLMs with plenty different data, and dem design dem to perform well across different fields, so dem get more flexibility and adaptability. Because of this, LLMs dey more suitable for wider range of later tasks, like natural language processing and programming.

**Computing**

To train and deploy LLMs need plenty resources, often including large GPU clusters. For example, to train model like ChatGPT from scratch fit need thousands of GPUs for long time. But SLMs get fewer parameters, so dem easier to use in terms of computing resources. Dem fit train and run models like Mistral 7B on local machines wey get moderate GPU power, though training still need several hours across multiple GPUs.

**Bias**

Bias na known problem for LLMs, mostly because of the kind of data dem dey use for training. These models often depend on raw data wey people fit access freely online, and the data fit leave out or misrepresent some groups, include wrong labels, or reflect language bias from dialect, geographic differences, and grammar rules. Also, the complex architecture of LLMs fit make bias worse without anybody intending am, and people fit no notice unless dem do careful fine-tuning. On the other hand, SLMs dey train with more limited datasets wey focus on specific fields, so dem naturally less likely to get these kinds of bias, even though dem no completely free from dem.

**Inference**

Because SLMs dey smaller, dem get big advantage for inference speed, and fit generate answers quickly on local hardware without needing plenty parallel processing. But LLMs dey large and complex, so dem often need plenty parallel computing resources to get acceptable inference times. When many users dey use dem at the same time, e dey make LLMs respond even more slowly, especially when dem dey used at large scale.

To summarize, both LLMs and SLMs dey share the same basic foundation for machine learning, but dem differ plenty for model size, resource needs, how dem understand context, how likely bias go affect dem, and inference speed. These differences show which use cases each one suit: LLMs fit do more things but need plenty resources, while SLMs dey more efficient for specific fields and need less computing power.

***Note: For this lesson, we go introduce SLM using Microsoft Phi-3 / 3.5 as example.***

## Introducing Phi-3 / Phi-3.5 Family

Phi-3 / 3.5 Family dey mainly focus on text, vision, and Agent (MoE) application scenarios:

### Phi-3 / 3.5 Instruct

E dey mainly for text generation, chat completion, and content information extraction, and other things.

**Phi-3-mini**

Dem offer the 3.8B language model on Microsoft Foundry and distribute am through Hugging Face and Ollama. Dem don retire the Microsoft-hosted offer; downloadable weights and local runtimes need separate checks. Phi-3 models dey perform much better than language models wey get the same or more parameters on important benchmarks (check the benchmark numbers below; higher numbers mean better results). Phi-3-mini dey perform better than models wey twice its size, while Phi-3-small and Phi-3-medium dey perform better than bigger models, including GPT-3.5.

**Phi-3-small & medium**

With only 7B parameters, Phi-3-small dey beat GPT-3.5T for different language, reasoning, coding, and math benchmarks.

Phi-3-medium wey get 14B parameters dey continue this pattern and perform better than Gemini 1.0 Pro.

**Phi-3.5-mini**

We fit think of am as upgrade of Phi-3-mini. The number of parameters still dey the same, but e get better ability to support many languages (e support more than 20 languages: Arabic, Chinese, Czech, Danish, Dutch, English, Finnish, French, German, Hebrew, Hungarian, Italian, Japanese, Korean, Norwegian, Polish, Portuguese, Russian, Spanish, Swedish, Thai, Turkish, Ukrainian) and e get stronger support for long context.

Phi-3.5-mini wey get 3.8B parameters dey perform better than language models of the same size and dey on par with models wey twice its size.

### Phi-3 / 3.5 Vision

We fit think of the Instruct model of Phi-3/3.5 as Phi ability to understand, while Vision na wetin give Phi eyes to understand the world.


**Phi-3-Vision**

Phi-3-vision, wey get only 4.2B parameters, dey continue this pattern and perform better than bigger models like Claude-3 Haiku and Gemini 1.0 Pro V for general visual reasoning tasks, OCR, and tasks wey involve understanding tables and diagrams.


**Phi-3.5-Vision**

Phi-3.5-Vision na upgrade of Phi-3-Vision too, and e add support for multiple images. You fit think of am as improvement for vision: e no only fit see pictures, e fit also see videos.

Phi-3.5-vision dey perform better than bigger models like Claude-3.5 Sonnet and Gemini 1.5 Flash for OCR, understanding tables and charts, and e dey on par for general visual knowledge reasoning tasks. E support multi-frame input, meaning e fit reason with multiple input images


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** dey make am possible to pretrain models with far less computing power, wey mean say you fit make the model or dataset much bigger with the same computing budget as dense model. Especially, MoE model suppose reach the same quality as its dense counterpart much faster during pretraining.

Phi-3.5-MoE get 16x3.8B expert modules. Even with only 6.6B active parameters, Phi-3.5-MoE fit reach similar level of reasoning, language understanding, and math as much bigger models

We fit use Phi-3/3.5 Family models for different scenarios. Unlike LLM, you fit deploy Phi-3/3.5-mini or Phi-3/3.5-Vision on edge devices.


## How to Use Phi-3/3.5 Family Models

We wan use Phi-3/3.5 for different scenarios. Next, we go use Phi-3/3.5 for different scenarios.

![phi3](../../../translated_images/pcm/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inference Through Cloud APIs

**Microsoft Foundry Models**

> **Note:** Dem retire GitHub Models for the end of July 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) na the direct replacement.

> **Lifecycle blocker (we check am on 11 December 2026):** The Phi-3/3.5 hosted offers don retire from Microsoft Foundry. Dem go retire the hosted Phi-4 successors on **17 January 2027**, so dem no meet the course **11 June 2027** review cutoff. No provision dem as six-month replacements. See the [provider lifecycle review](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

The comparisons below show the original teaching scenarios, no be current
deployment recommendation. Downloadable weights, local runtimes, and third-party
hosting get separate licences and support policies; nobody don certify dem based on the
retirement date of a Microsoft-hosted offer.

- Demo: Comparing the effects of Phi-3-mini and Phi-3.5-mini for Chinese scenarios

![phi3](../../../translated_images/pcm/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/pcm/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

The cloud text, vision and MoE exercises still dey blocked until dem verify supported Phi
hosting path for the learning period wey dem require. Text-only model
no fit replace vision model, and inference with dense model no show
MoE. The [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
get background on implementation, but dem still need to check the lifecycle
and capabilities wey we mention above.


**NVIDIA NIM**

Apart from the cloud-based Microsoft Foundry Models catalog, you fit also use [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) to do related calls. You fit visit NVIDIA NIM to make the Phi-3/3.5 Family API calls. NVIDIA NIM (NVIDIA Inference Microservices) na group of accelerated inference microservices wey dey help developers deploy AI models efficiently across different environments, including clouds, data centers, and workstations.

Na dis be some important features of NVIDIA NIM:

- **Easy to Deploy:** NIM fit deploy AI models wit one command, so e easy to add am inside workflows wey you dey use already.
- **Better Performance:** E dey use NVIDIA inference engines wey don optimize ahead of time, like TensorRT and TensorRT-LLM, to make response time short and handle plenty requests.
- **E Fit Grow:** NIM dey support autoscaling for Kubernetes, so e fit handle workloads wey dey change well.
- **Security and Control:** Organizations fit keep control of their data and apps by hosting NIM microservices for their own infrastructure wey dem manage.
- **Standard APIs:** NIM dey provide APIs wey follow industry standards, so e easy to build and connect AI apps like chatbots, AI assistants, and more.

NIM dey inside NVIDIA AI Enterprise, wey aim to make deployment and operation of AI models easier, and make sure say dem run well for NVIDIA GPUs.

- Demo: Use NVIDIA NIM to call Phi-3.5-Vision-API  [[Click dis link](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Run Phi-3/3.5 for your machine
Inference for Phi-3, or any language model like GPT-3, na di process wey e dey use to generate replies or predictions based on wetin e receive as input. Wen you give Phi-3 prompt or question, e dey use di neural network wey dem train am with to work out di reply wey most likely and relevant, by checking patterns and connections for di data wey dem train am with.

**Hugging Face Transformer**
Hugging Face Transformers na powerful library wey dem design for natural language processing (NLP) and other machine learning work. Na some important things about am be dis:

1. **Models Wey Dem Train Ahead**: E get thousands of models wey dem don train ahead, and you fit use dem for different work, like text classification, named entity recognition, question answering, summarization, translation, and text generation.

2. **E Dey Work with Different Frameworks**: Di library dey support plenty deep learning frameworks, including PyTorch, TensorFlow, and JAX. Dis one mean say you fit train model for one framework and use am for another one.

3. **E Fit Handle Different Kinds of Data**: Apart from NLP, Hugging Face Transformers still dey support computer vision work (for example, image classification and object detection) and audio processing (for example, speech recognition and audio classification).

4. **Easy to Use**: Di library get APIs and tools wey make am easy to download and fine-tune models, so beginners and experts fit use am.

5. **Community and Resources**: Hugging Face get active community and plenty documentation, tutorials, and guides to help users start and get di best from di library.
[official documentation](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) or their [GitHub repository](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Na dis method people dey use pass, but e still need GPU acceleration. After all, Vision and MoE work fit need plenty calculations, and dem go run very slow for CPU if dem no quantize am.


- Demo: Use Transformer to call Phi-3.5-Instruct [Click dis link](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Use Transformer to call Phi-3.5-Vision [Click dis link](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Use Transformer to call Phi-3.5-MoE [Click dis link](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) na platform wey dem design to make am easier to run large language models (LLMs) for your own machine. E dey support different models like Llama 3.1, Phi 3, Mistral, and Gemma 2, among others. Di platform dey make di process easier by packing model weights, configuration, and data together as one package, so users fit customize and create their own models more easily. Ollama dey available for macOS, Linux, and Windows. Na good tool if you wan experiment with or deploy LLMs without depending on cloud services. Ollama na di most direct way; na just to run dis command you need do.


```bash

ollama run phi3.5

```

### Foundry Local text diagnostic

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) dey run
inference for your own hardware without cloud subscription or model API key.
To install am for di first time, download models and download execution providers, you go
need internet connection and enough space for disk. One **execution provider** na di
runtime part wey dey run di model for CPU, GPU, or NPU.

Dem check dis optional diagnostic with CLI **0.14.0** and di CPU version wey don dey cached
version **`Phi-4-mini-instruct-generic-cpu:5`**. Both CLI and OpenAI SDK requests
bring back text. Di [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
and [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
na preview versions: their documentation talk say dem fit make changes wey go break things without notice.
**Dem never confirm say support go last six months.** Take dis as current text
diagnostic, no be say dis lesson don finish or say e replace cloud labs.

Install di runtime with di [Foundry Local setup guide](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Run dis for your own machine, no be inside Codespaces or dev
container. For CLI 0.14.0, check di server wey dey run already and di model wey dem select:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

If no server dey run, start am with `foundry server start`. If di selected
model never dey cached, first check di licence, download size, and hardware wey e support.
Downloading na separate action wey you gats choose to do:

```shell
foundry model download phi-4-mini
```

Wen di model don dey cached, try one short request. Dis one dey check generation, no be
how correct di model be or how long dem go support am:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Next, use di course Python environment with di `openai` package installed.
From di repository root, run di [Python diagnostic](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Di script dey read di server loopback address wey dey current and di real model ID
wey CLI select. E no dey download model, start server, or use cloud
credentials. Di port fit change each time you run am, so no copy old address.
If di selected model never dey cached or di server never ready, e go stop with
explanation.

Foundry Local dey use `/v1/chat/completions` dis one here, no be cloud
`/openai/v1/responses` route. Di placeholder key na only requirement for di OpenAI
client interface; e no be Azure secret. Just changing endpoint no fit run di course Responses history, embeddings, images, hosted agents, or
fine-tuning exercises. Dem no test any local vision, MoE, or tool-execution exercise
for dis diagnostic.
Dem no test any local vision, MoE, or tool-execution exercise for dis diagnostic.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) na cross-platform inference and training machine-learning accelerator. ONNX Runtime for Generative AI (GENAI) na powerful tool wey dey help you run generative AI models well across different platforms. 

## Wetin be ONNX Runtime?
ONNX Runtime na open-source project wey dey allow high-performance inference for machine learning models. E dey support models for Open Neural Network Exchange (ONNX) format, wey be standard way to represent machine learning models. ONNX Runtime inference fit make customer experience faster and cost lower. E dey support models from deep learning frameworks like PyTorch and TensorFlow/Keras, plus normal machine learning libraries like scikit-learn, LightGBM, XGBoost, etc. ONNX Runtime dey work with different hardware, drivers, and operating systems, and e dey provide best performance by using hardware accelerators where dem dey available, together with graph optimizations and transforms.

## Wetin be Generative AI?
Generative AI na AI systems wey fit create new content, like text, images, or music, based on di data wey dem train am with. Examples na language models like GPT-3 and image generation models like Stable Diffusion. ONNX Runtime for GenAI library dey provide di generative AI loop for ONNX models, including inference with ONNX Runtime, logits processing, search and sampling, and KV cache management.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI dey add more ability to ONNX Runtime so e fit support generative AI models. Na some important features be dis:

- **E Support Plenty Platforms:** E dey work for different platforms, including Windows, Linux, macOS, Android, and iOS.
- **Model Support:** E dey support plenty popular generative AI models, like LLaMA, GPT-Neo, BLOOM, and others.
- **Better Performance:** E get optimizations for different hardware accelerators like NVIDIA GPUs, AMD GPUs, and more2.
- **Easy to Use:** E provide APIs wey make am easy to add am inside apps, so you fit generate text, images, and other content with small amount of code
- Users fit call high-level generate() method, or run each round of di model inside loop, generate one token each time, and if dem want, change generation settings inside di loop.
- ONNX runtime still dey support greedy/beam search and TopP, TopK sampling to generate token sequences, plus built-in logits processing like repetition penalties. You fit still add custom scoring easily.

## How to Start
To start with ONNX Runtime for GENAI, you fit follow dis steps:

### Install ONNX Runtime:
```Python
pip install onnxruntime
```
### Install di Generative AI Extensions:
```Python
pip install onnxruntime-genai
```

### Run Model: Na simple example for Python be dis:
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### Demo: Use ONNX Runtime GenAI to call Phi-3.5-Vision


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


**Others**

Apart from reference methods for ONNX Runtime, Ollama, and Foundry Local, we fit still complete di reference for quantized models using reference methods wey different manufacturers provide. For example, Apple MLX framework with Apple Metal, Qualcomm QNN with NPU, Intel OpenVINO with CPU/GPU, etc. You fit get more information from [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## More

We don learn di basic things about Phi-3/3.5 Family, but to learn more about SLM we need more knowledge. You fit find di answers inside Phi-3 Cookbook. If you wan learn more, abeg visit di [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->