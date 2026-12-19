# Resources for Learning Wey You Guide Yourself

Dem build this lesson using important resources from OpenAI and Microsoft Foundry as references for terminology and tutorials. Na here be list wey no cover everything, for your own learning journeys wey you go guide yourself. Every link below dey point to current material wey dem still dey support.

## 1. Main Resources

| Title/Link | Description |
| :--- | :--- |
| [Fine-tuning with OpenAI Models](https://platform.openai.com/docs/guides/fine-tuning?WT.mc_id=academic-105485-koreyst) | Fine-tuning dey improve on few-shot learning because e dey train with plenty more examples pass wetin fit enter the prompt - e dey save cost, improve response quality, and make requests respond with less delay. **See general overview of fine-tuning from OpenAI.** |
| [When to use Microsoft Foundry fine-tuning](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/fine-tuning-considerations?WT.mc_id=academic-105485-koreyst) | Understand **wetin fine-tuning be (concept)**, why you fit consider am, which data to use, and how to measure quality - plus when SFT, DPO, or RFT go fit best. |
| [Customize a model with fine-tuning](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) | The full **how-to (process)** for fine-tuning inside Microsoft Foundry using the portal, OpenAI / Foundry Python SDK, or REST API - e cover data prep, training, checkpoints, and deployment. |
| [Continuous fine-tuning](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst#perform-continuous-fine-tuning) | The process wey dey repeat of choosing one model wey dem don fine-tune before as the base model and **fine-tune am more** with new sets of training examples. |
| [Fine-tuning with tool (function) calling](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-functions?WT.mc_id=academic-105485-koreyst) | Fine-tune your model **with tool-calling examples** dey improve output - responses go more accurate, consistent, and formatted in the same way, while e use fewer prompt tokens. |
| [Fine-tuning models: Microsoft Foundry guidance](https://learn.microsoft.com/azure/ai-foundry/foundry-models/concepts/models-sold-directly-by-azure?WT.mc_id=academic-105485-koreyst#fine-tuning-models) | Check **which models you fit fine-tune**, the methods wey dem support (SFT / DPO / RFT), and the regions wey dem dey available. |
| [Fine-tuning overview: techniques and modalities](https://learn.microsoft.com/azure/ai-foundry/concepts/fine-tuning-overview?WT.mc_id=academic-105485-koreyst) | Compare the three training techniques (SFT, DPO, RFT) and the two modalities (serverless vs. managed compute), with guidance on how to choose base model and get started. |
| **Tutorial**: [Fine-tune a model in Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | Create sample dataset, prepare for fine-tuning, run fine-tuning job on model wey dem dey support now, like `gpt-4.1-mini`, then deploy the model wey you don fine-tune on Azure. |
| **Tutorial**: [Fine-tune models with serverless API deployments](https://learn.microsoft.com/azure/ai-foundry/how-to/fine-tune-serverless?WT.mc_id=academic-105485-koreyst) | Adjust open and partner models (Phi, Llama, Mistral, and plenty more) to match your datasets _using workflow wey no need plenty code and dey use UI_ inside Microsoft Foundry. |
| **Tutorial**: [Fine-tune Hugging Face models on Azure Databricks](https://learn.microsoft.com/azure/databricks/machine-learning/train-model/huggingface/fine-tune-model?WT.mc_id=academic-105485-koreyst) | Fine-tune Hugging Face model with the `transformers` library on one GPU using Azure Databricks and Hugging Face Trainer. |
| **Training**: [Fine-tune a foundation model with Azure Machine Learning](https://learn.microsoft.com/training/modules/finetune-foundation-model-with-azure-machine-learning/?WT.mc_id=academic-105485-koreyst) | Azure Machine Learning model catalog get plenty open-source models wey you fit fine-tune. E dey part of the [Azure ML Generative AI Learning Path](https://learn.microsoft.com/training/paths/work-with-generative-models-azure-machine-learning/?WT.mc_id=academic-105485-koreyst). |
| **Tutorial**: [Azure OpenAI fine-tuning with Weights & Biases](https://docs.wandb.ai/guides/integrations/azure-openai-fine-tuning?WT.mc_id=academic-105485-koreyst) | Track and analyze fine-tuning runs for Azure with W&B. E add steps wey na for Azure specifically and experiment tracking to the OpenAI fine-tuning guide. |

## 2. Other Resources

This section gather extra resources wey worth checking out, but we no get time to cover for the lesson. Use dem build your own expertise about this topic.

| Title/Link | Description |
| :--- | :--- |
| **OpenAI Cookbook**: [Prepare and analyze data for chat model fine-tuning](https://cookbook.openai.com/examples/chat_finetuning_data_prep?WT.mc_id=academic-105485-koreyst) | Preprocess and analyze chat dataset before fine-tuning: check for format errors, get basic statistics, and estimate token counts (and cost). E go well with the [OpenAI fine-tuning guide](https://platform.openai.com/docs/guides/fine-tuning?WT.mc_id=academic-105485-koreyst). |
| **OpenAI Cookbook**: [Fine-tuning for Retrieval Augmented Generation (RAG) with Qdrant](https://cookbook.openai.com/examples/fine-tuned_qa/ft_retrieval_augmented_generation_qdrant?WT.mc_id=academic-105485-koreyst) | One detailed example of fine-tuning OpenAI models for RAG, joining Qdrant and few-shot learning to improve performance and reduce made-up information. |
| **OpenAI Cookbook**: [Fine-tune GPT with Weights & Biases](https://cookbook.openai.com/examples/third_party/gpt_finetuning_with_wandb?WT.mc_id=academic-105485-koreyst) | Use W&B to track model training and fine-tuning. First read their [OpenAI Fine-Tuning](https://docs.wandb.ai/guides/integrations/openai-fine-tuning/?WT.mc_id=academic-105485-koreyst) guide, then try the Cookbook exercise. |
| **Hugging Face Tutorial**: [How to Fine-Tune LLMs with Hugging Face TRL](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst) | Fine-tune open LLMs using Hugging Face TRL, Transformers, and datasets: define use case, set up dev environment, prepare dataset, fine-tune, evaluate, and deploy. |
| **Hugging Face**: [AutoTrain Advanced](https://github.com/huggingface/autotrain-advanced?WT.mc_id=academic-105485-koreyst) | One library wey no need code, or small code / from Hugging Face for fine-tuning plenty types of models. Run am for your own cloud, on Hugging Face Spaces, or locally through GUI, CLI, or YAML config. |
| **Unsloth**: [Fine-tuning LLMs Guide](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide) | One open-source framework wey dey make local LLM fine-tuning and reinforcement learning easier, with ready-to-use [notebooks](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->