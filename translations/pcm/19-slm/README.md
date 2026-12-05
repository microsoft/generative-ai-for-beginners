# Introduction to Small Language Models for Generative AI for Beginners
Generative AI na one kain interesting part of artificial intelligence wey dey focused on how to create systems wey fit generate new content. This content fit range from text and pictures to music and even full virtual environments. One of the most exciting way wey generative AI take dey used na for language models.

## Wetin Be Small Language Models?

Small Language Model (SLM) na small version of big language model (LLM), wey still use plenty the architecture and methods wey LLMs get, but e get much smaller computing size.

SLMs na subset of language models wey dem design to generate human-like text. Unlike their bigger LLM bros, like GPT-4, SLMs smaller and more efficient, so dem good for places wey resource no too plenty. Even if SLMs small, dem fit do plenty tasks. Normally, SLMs na compressed or distilled LLMs, to keep most of the original model’s ability and language skills. Dis smaller size reduce complexity so SLMs dey more efficiency for memory and computing. Despite dis, SLMs fit do many natural language processing (NLP) jobs:

- Text Generation: To create coherent and context-sensitive sentences or paragraphs.
- Text Completion: To predict and finish sentences based on one given prompt.
- Translation: To change text from one language go another.
- Summarization: To condense long text into shorter, easy-to-understand summaries.

Even tho e get small small difference for how dem perform or understand level compared to their bigger bros.

## How Small Language Models Dey Work?
Dem train SLMs on huge text data set. During training, dem learn the patterns and structure of the language so dem fit generate text wey correct for grammar and context. Training process include:

- Data Collection: Gathering big text datasets from different sources.
- Preprocessing: Clean and organize data to make am ready for training.
- Training: Use machine learning algorithms to train the model how to understand and generate text.
- Fine-Tuning: Adjust the model to improve performance for specific tasks.

Development of SLMs dey match the growing need to get models wey fit work well for places wey resource tight, like mobile devices or edge computing. Big LLMs no too practical because dem need plenty resources. By focusing on efficiency, SLMs match good performance with accessibility, so e fit work for many different use cases.

![slm](../../../translated_images/pcm/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Learning Objectives

For this lesson, we go introduce SLM knowledge and combine am with Microsoft Phi-3 to study how e fit work for text content, vision, and MoE.

By the end of this lesson, you suppose fit answer dis questions:

- Wetin be SLM?
- Wetin be di difference between SLM and LLM?
- Wetin be Microsoft Phi-3/3.5 Family?
- How you go run inference with Microsoft Phi-3/3.5 Family?

Ready? Make we begin.

## The Difference Between Large Language Models (LLMs) and Small Language Models (SLMs)

Both LLMs and SLMs na based on probabilistic machine learning, dem dey follow similar design principles, training ways, data generation, and model evaluation. But some important factors make dem different.

## Applications of Small Language Models

SLMs get plenty applications, including:

- Chatbots: To give customer support and interact with users like normal conversation.
- Content Creation: To help writers generate ideas or draft article.
- Education: To assist students with writing assignments or learning new languages.
- Accessibility: Create tools for people with disabilities, like text-to-speech systems.

**Size**
  
One big difference between LLMs and SLMs na how big dem be. LLMs like ChatGPT (GPT-4) get about 1.76 trillion parameters, but open-source SLMs like Mistral 7B get plenty less parameters, about 7 billion. This difference come from architecture and training. For example, ChatGPT use self-attention mechanism for encoder-decoder design, but Mistral 7B use sliding window attention, wey make training more efficient for decoder-only model. Dis architectural difference affect complexity and performance.

**Comprehension**

SLMs dey usually optimized for specific domains, so dem highly specialized but fit be limited for wide context understanding for many different fields. LLMs dey try to simulate human-like intelligence on broad level. Dem train on big and diverse data sets to perform well for many domains, so dem get more versatility and adaptability. So, LLMs better for many downstream tasks like natural language processing and programming.

**Computing**

Training and running LLMs na heavy work wey need big computing power, like large GPU clusters. For example, training ChatGPT from scratch need thousands GPUs for long time. SLMs get smaller parameter count, so dem dey more accessible for computing. Models like Mistral 7B fit train and run on local machines with moderate GPU power, but training still need few hours and multiple GPUs.

**Bias**

Bias dey common problem for LLMs because of the kind data dem dey train on. Dem use raw data from internet, wey sometimes underrepresent or misrepresent some groups, or get wrong labels, or show linguistic biases based on dialect, location, and grammar. Also, complicated LLM architectures fit add more bias, wey fit no show unless fine-tune well. But SLMs, since dem train on more limited, domain-specific data, dem dey less prone to these biases, although dem still no 100% free from am.

**Inference**

Because SLMs smaller, dem get big advantage for inference speed, so dem fit generate output quickly on local devices without big parallel processing. LLMs because dem big and complex, need big parallel computing to get good inference speed. Plus, many users dey use LLM at the same time fit slow down response.

To summarize, both LLMs and SLMs dey based on machine learning, but dem differ well well for model size, resource needs, contextual understanding, bias tendency, and inference speed. Dis differences show why dem fit best for different uses, with LLMs more versatile but resource heavy, and SLMs more efficient for specific tasks with less computing demand.

***Note: For dis lesson, we go use Microsoft Phi-3/3.5 as example to introduce SLM.***

## Introduce Phi-3 / Phi-3.5 Family

Phi-3 / 3.5 Family na mainly for text, vision, and Agent (MoE) application scenarios:

### Phi-3 / 3.5 Instruct

Mainly for text generation, chat completion, and content information extraction, etc.

**Phi-3-mini**

The 3.8B language model dey available for Microsoft Foundry, Hugging Face, and Ollama. Phi-3 models dey perform way pass language models wey get same or bigger sizes for main benchmarks (check benchmark numbers below, higher number better). Phi-3-mini dey beat models wey get twice im size, while Phi-3-small and Phi-3-medium dey better pass bigger models, even GPT-3.5.

**Phi-3-small & medium**

With just 7B parameters, Phi-3-small dey beat GPT-3.5T for many language, reasoning, coding, and math tests.

Phi-3-medium with 14B parameters still maintain dis level and e better pass Gemini 1.0 Pro.

**Phi-3.5-mini**

You fit see am like upgrade of Phi-3-mini. Even though parameters no change, e improve ability to support many languages (support 20+ languages: Arabic, Chinese, Czech, Danish, Dutch, English, Finnish, French, German, Hebrew, Hungarian, Italian, Japanese, Korean, Norwegian, Polish, Portuguese, Russian, Spanish, Swedish, Thai, Turkish, Ukrainian) and e add better support for long context.

Phi-3.5-mini with 3.8B parameters dey beat language models of the same size and e dey on par with models wey get twice im size.

### Phi-3 / 3.5 Vision

You fit see the Instruct model of Phi-3/3.5 as Phi ability to understand, and Vision na wetin give Phi eyes to understand the world.


**Phi-3-Vision**

Phi-3-vision, with only 4.2B parameters, still dey perform better pass bigger models like Claude-3 Haiku and Gemini 1.0 Pro V for general visual reasoning tasks, OCR, and table and diagram understanding.


**Phi-3.5-Vision**

Phi-3.5-Vision na upgrade of Phi-3-Vision, e add support for many images. You fit think am as better vision, where e no only fit see pictures, but also videos.

Phi-3.5-vision dey surpass bigger models like Claude-3.5 Sonnet and Gemini 1.5 Flash for OCR, table and chart tasks and e dey equal for general visual knowledge reasoning tasks. E support multi-frame input, mean say e fit reason on many images at once.


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** dey make models train with less compute, so you fit scale up model or dataset size with the same compute budget as dense model. For pretraining, MoE model fit reach same quality as dense model much faster.

Phi-3.5-MoE get 16x3.8B expert modules. Phi-3.5-MoE with 6.6B active parameters fit do similar level reasoning, language understanding, and math like much bigger models.

You fit use Phi-3/3.5 Family model for different scenarios. Unlike LLM, Phi-3/3.5-mini or Phi-3/3.5-Vision fit deploy for edge devices.


## How To Use Phi-3/3.5 Family Models

We go try use Phi-3/3.5 for different scenarios. Next, we go use Phi-3/3.5 based on different types of situations.

![phi3](../../../translated_images/pcm/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inference via Cloud APIs

**Microsoft Foundry Models**

> **Note:** GitHub Models retire for end of July 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) na direct replacement.

> **Note:** All Phi-3/3.5 family (Instruct, Vision, and MoE variants) retire from Microsoft Foundry Models catalog on 2025-08-30. Use `Phi-4` (Instruct) or `Phi-4-mini-instruct` there instead — Phi-3/3.5 examples below still work via Hugging Face, Ollama, ONNX Runtime, and NVIDIA NIM.

Microsoft Foundry Models don bring Phi-4 successors. Use `Phi-4` or `Phi-4-mini-instruct` instead of retired Phi-3/3.5 models if you follow cloud API examples.

- Demo: Compare Phi-3-mini and Phi-3.5-mini performance for Chinese scenarios

![phi3](../../../translated_images/pcm/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/pcm/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

If you want to use vision (multimodal) models for cloud use `Phi-4-multimodal-instruct` from Microsoft Foundry instead of retired Phi-3/3.5 Vision models; for text tasks use `Phi-4` or `Phi-4-mini-instruct`. Phi-3.5 MoE model retire from Microsoft Foundry, so use other options from this lesson (like Hugging Face) if you want to try am. If you dey interested, you fit check Phi Cookbook to learn how to call Phi models through Microsoft Foundry [Click this link](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Besides cloud-based Microsoft Foundry Models catalog, you fit also use [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) for related calls. You fit visit NVIDIA NIM to handle API calls for Phi-3/3.5 Family. NVIDIA NIM (NVIDIA Inference Microservices) na set of fast inference microservices to help developers deploy AI models well for different environments, including cloud, data centers, and workstations.

Here na some important things about NVIDIA NIM:

- **Ease of Deployment:** NIM dey allow make you deploy AI models with one command, e make am easy to join am for existing workflows.
- **Optimized Performance:** E dey use NVIDIA pre-optimized inference engines dem, like TensorRT and TensorRT-LLM, to make sure say latency low and throughput high.
- **Scalability:** NIM dey support autoscaling for Kubernetes, e fit handle different workload well well.
- **Security and Control:** Organizations fit hold control of their data and applications by self-hosting NIM microservices for their own managed infrastructure.
- **Standard APIs:** NIM dey provide industry-standard APIs, e make e easy to build and join AI applications like chatbots, AI assistants, and more.

NIM be part of NVIDIA AI Enterprise, wey wan make deployment and operationalization of AI models easy, and make sure dem run well for NVIDIA GPUs.

- Demo: Using NVIDIA NIM to call Phi-3.5-Vision-API  [[Click this link](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Running Phi-3/3.5 Locally
Inference for Phi-3, or any language model like GPT-3, na the process of generating answers or predicts based on the input wey e receive. When you give Phi-3 prompt or question, e dey use the trained neural network to guess the most correct and relevant response by checking patterns and connections for the data wey e train on.

**Hugging Face Transformer**
Hugging Face Transformers na strong library wey dem design for natural language processing (NLP) and other machine learning work. Here be some important points about am:

1. **Pretrained Models**: E get thousands of pretrained models wey you fit use for different work like text classification, named entity recognition, question answering, summarization, translation, and text generation.

2. **Framework Interoperability**: The library fit work with many deep learning frameworks, including PyTorch, TensorFlow, and JAX. This one mean say you fit train am for one framework and use am for another.

3. **Multimodal Capabilities**: No be only NLP; Hugging Face Transformers dey support tasks for computer vision (e.g., image classification, object detection) and audio processing (e.g., speech recognition, audio classification).

4. **Ease of Use**: The library get APIs and tools wey make am easy to download and fine-tune models, e good for both beginners and experts.

5. **Community and Resources**: Hugging Face get big community and plenty documentation, tutorials, and guides to help users start and make better use of the library.
[official documentation](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) or their [GitHub repository](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

This one na the most common way, but e need GPU acceleration. Because things like Vision and MoE need plenty calculations, e go slow for CPU if dem no quantize am.


- Demo: Using Transformer to call Phi-3.5-Instruct [Click this link](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Using Transformer to call Phi-3.5-Vision [Click this link](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Using Transformer to call Phi-3.5-MoE [Click this link](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) na platform wey dey designed to make am easy to run big language models (LLMs) local for your machine. E support many models like Llama 3.1, Phi 3, Mistral, and Gemma 2, plus others. The platform dey simplify the process by putting model weights, configuration, and data inside one package, e make am easier for users to customize and create their own models. Ollama dey available for macOS, Linux, and Windows. Na beta tool if you want experiment with or deploy LLMs without depending on cloud services. Ollama na the most direct way, you just need to run this command.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) na Microsoft offline, on-device runtime wey dem take run models like Phi purely for your own hardware - no need Azure subscription, API key, or network connection. E go automatically choose the best execution provider (NPU, GPU, or CPU) and e get OpenAI-compatible endpoint, so existing `openai`/Azure AI Inference SDK code fit point am with small changes. Check the [Foundry Local documentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) to start.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Or use the SDK directly in Python:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) na cross-platform inference and training machine-learning accelerator. ONNX Runtime for Generative AI (GENAI) na strong tool wey help you run generative AI models well for different platforms.

## Wetin be ONNX Runtime?
ONNX Runtime na open-source project wey dey allow better, faster inference for machine learning models. E support models wey be for Open Neural Network Exchange (ONNX) format, wey be standard for machine learning models. ONNX Runtime inference fit give faster customer experience and reduce cost, e support models from deep learning frameworks like PyTorch and TensorFlow/Keras plus classical machine learning libraries like scikit-learn, LightGBM, XGBoost, etc. ONNX Runtime fit work with different hardware, drivers, and operating systems, and e dey give correct performance by using hardware accelerators and graph optimizations.

## Wetin be Generative AI?
Generative AI na AI systems wey fit create new content, like text, images, or music, based on the data wey dem train am on. Examples na language models like GPT-3 and image generation models like Stable Diffusion. ONNX Runtime for GenAI library dey provide generative AI loop for ONNX models, including inference with ONNX Runtime, logits processing, search and sampling, plus KV cache management.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI extend ONNX Runtime to support generative AI models. Here be some important features:

- **Broad Platform Support:** E fit work for plenty platforms, including Windows, Linux, macOS, Android, and iOS.
- **Model Support:** E support many popular generative AI models, like LLaMA, GPT-Neo, BLOOM, and others.
- **Performance Optimization:** E get optimizations for different hardware accelerators like NVIDIA GPUs, AMD GPUs, and others.
- **Ease of Use:** E provide APIs wey make e easy to join into applications, to generate text, images, and other content with little code.
- Users fit call one high level generate() method, or run each iteration of the model in a loop, to generate one token at a time, and if dem want fit change generation parameters inside the loop.
- ONNX runtime also support greedy/beam search and TopP, TopK sampling to generate token sequences plus built-in logits processing like repetition penalties. You fit also add custom scoring easy.

## How To Start
To start with ONNX Runtime for GENAI, follow these steps:

### Install ONNX Runtime:
```Python
pip install onnxruntime
```
### Install the Generative AI Extensions:
```Python
pip install onnxruntime-genai
```

### Run Model: Here na simple example for Python:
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
### Demo:Using ONNX Runtime GenAI to call Phi-3.5-Vision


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

Besides ONNX Runtime, Ollama, and Foundry Local reference ways, we fit still complete reference for quantitative models based on model reference methods wey different manufacturers provide. Like Apple MLX framework with Apple Metal, Qualcomm QNN with NPU, Intel OpenVINO with CPU/GPU, etc. You fit also find more content for [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## More

We don learn the basics of Phi-3/3.5 Family, but to sabi more about SLM we need more knowledge. You fit find answers for the Phi-3 Cookbook. If you want learn more, abeg visit the [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->