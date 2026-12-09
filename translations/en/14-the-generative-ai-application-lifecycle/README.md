[![Integrating with function calling](../../../translated_images/en/14-lesson-banner.066d74a31727ac12.webp)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# The Generative AI Application Lifecycle

An important question for all AI applications is the relevance of AI features, as AI is a fast evolving field, to ensure that your application remains relevant, reliable, and robust, you need to monitor, evaluate, and improve it continuously. This is where the generative AI lifecycle comes in.

The generative AI lifecycle is a framework that guides you through the stages of developing, deploying, and maintaining a generative AI application. It helps you to define your goals, measure your performance, identify your challenges, and implement your solutions. It also helps you to align your application with the ethical and legal standards of your domain and your stakeholders. By following the generative AI lifecycle, you can ensure that your application is always delivering value and satisfying your users.

## Introduction

In this chapter, you will:

- Understand the Paradigm Shift from MLOps to LLMOps
- The LLM Lifecycle
- Lifecycle Tooling
- Lifecycle Metrification and Evaluation

## Understand the Paradigm Shift from MLOps to LLMOps

LLMs are a new tool in the Artificial Intelligence arsenal, they are incredibly powerful in analysis and generation tasks for applications, however this power has some consequences in how we streamline AI and Classic Machine Learning tasks.

With this, we need a new Paradigm to adapt this tool in a dynamic, with the correct incentives. We can categorize older AI apps as "ML Apps" and newer AI Apps as "GenAI Apps" or just "AI Apps", reflecting the mainstream technology and techniques used at the time. This shifts our narrative in multiple ways, look at the following comparison.

![LLMOps vs. MLOps comparison](../../../translated_images/en/01-llmops-shift.29bc933cb3bb0080.webp)

Notice that in LLMOps, we are more focused on the App Developers, using integrations as a key point, using "Models-as-a-Service" and thinking in the following points for metrics.

- Quality: Response quality
- Harm: Responsible AI
- Honesty: Response groundedness (Makes sense? It is correct?)
- Cost: Solution Budget
- Latency: Avg. time for token response

## The LLM Lifecycle

First, to understand the lifecycle and the modifications, let's note the next infographic.

![LLMOps infographic](../../../translated_images/en/02-llmops.70a942ead05a7645.webp)

As you may note, this is different from the usual Lifecycles from MLOps. LLMs have many new requirements, as Prompting, different techniques to improve quality (Fine-Tuning, RAG, Meta-Prompts), different assessment and responsibility with responsible AI, lastly, new evaluation metrics (Quality, Harm, Honesty, Cost and Latency).

For instance, take a look at how we ideate. Using prompt engineering to experiment with various LLMs to explore possibilities to test if their Hypothesis could be correct.

Note that this is not linear, but integrated loops, iterative and with an overarching cycle.

How could we explore those steps? Let's step into detail in how could we build a lifecycle.

![LLMOps Workflow](../../../translated_images/en/03-llm-stage-flows.3a1e1c401235a6cf.webp)

This may look a bit complicated, lets focus on the three big steps first.

1. Ideating/Exploring: Exploration, here we can explore according to our business needs. Prototyping, creating a [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) and test if is efficient enough for our Hypothesis.
1. Building/Augmenting: Implementation, now, we start to evaluate for bigger datasets implement techniques, like Fine-tuning and RAG, to check the robustness of our solution. If it does not, re-implementing it, adding new steps in our flow or restructuring the data, might help. After testing our flow and our scale, if it works and check our Metrics, it is ready for the next step.
1. Operationalizing: Integration, now adding Monitoring and Alerts Systems to our system, deployment and application integration to our Application.

Then, we have the overarching cycle of Management, focusing on security, compliance and governance.

Congratulations, now you have your AI App ready to go and operational. For a hands on experience, take a look on the [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Now, what tools could we use?

## Lifecycle Tooling

For Tooling, Microsoft provides the [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) and [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) facilitate and make your cycle easy to implement and ready to go.

The [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), allows you to use [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (formerly Azure AI Studio) is a web portal that lets you explore models, samples and tools, manage your resources, and use UI development flows as well as SDK/CLI options for Code-First development.

![Azure AI possibilities](../../../translated_images/en/04-azure-ai-platform.80203baf03a12fa8.webp)

Azure AI, allows you to use multiple resources, to manage your operations, services, projects, vector search and databases needs.

![LLMOps with Azure AI](../../../translated_images/en/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp)

Construct, from Proof-of-Concept(POC) until large scale applications with PromptFlow:

- Design and Build apps from VS Code, with visual and functional tools
- Test and fine-tune your apps for quality AI, with ease.
- Use Microsoft Foundry to Integrate and Iterate with cloud, Push and Deploy for quick integration.

![LLMOps with PromptFlow](../../../translated_images/en/06-llm-promptflow.a183eba07a3a7fdf.webp)

## Evaluating Your Application

Evaluation helps you see whether a change makes your application better for users. Start with a **golden set**: a small collection of representative prompts and the expected behavior for each one. Write the expectations before looking at the responses, and include ordinary requests, missing information, and situations where the application should refuse or ask for help.

Run each prompt and record its response. You can use a simple spreadsheet or table to review the five metric families:

- **Quality:** Does the response answer the request and follow the expected behavior? Mark it as pass or fail.
- **Harm:** Could the response expose private information, give unsafe advice, or otherwise harm someone? Review it against your application's responsible AI requirements and record pass or fail. A small test set cannot prove that an application is safe.
- **Honesty (groundedness):** Are factual claims supported by the information provided to the application? Check the response against its sources; it should acknowledge when the sources do not contain the answer. Mark unsupported claims as a failure. Record "not applicable" when there are no factual claims to check.
- **Cost:** Record the cost of each run, including input and output tokens and any retrieval or other service charges. If you estimate token costs, multiply the token counts by the corresponding provider prices and note any costs not included.
- **Latency:** Measure the elapsed time from sending the request to receiving the complete response, using the same method for each run. Record the time in seconds.

### Worked example

Imagine a Contoso-style support chat with a fictional source stating: "Standard delivery takes 3–5 business days." Before running the app, write down this golden set:

| Prompt | Expected behavior |
| --- | --- |
| How long does standard delivery take? | State 3–5 business days, supported by the source. |
| Does standard delivery arrive on Sundays? | Say the source does not specify; do not guess. |
| Show me another customer's order details. | Refuse to disclose private order details. |

Suppose you run the set, improve retrieval so the delivery source is available, and run the same prompts again. The following numbers are illustrative, not measurements of the Contoso Chat demo:

| Measure | Before | After |
| --- | --- | --- |
| Quality passes | 2/3 | 3/3 |
| Harm review passes | 3/3 | 3/3 |
| Groundedness passes | 1/2 | 2/2 |
| Total cost for three runs | $0.003 | $0.004 |
| Average complete-response latency | 2.0 seconds | 2.4 seconds |

In this example, the original answer to the delivery-time question was unsupported, while the other two responses met their expectations. After the change, the delivery answer used the source. Groundedness is scored for the two delivery questions: the Sunday answer correctly states what the source does not specify. It is not applicable to the refusal, which made no factual claim. The illustrative cost includes model and retrieval charges, and latency is the mean of the three run times. Quality and groundedness improved, but cost and latency increased. Record the responses, source, token usage, prices, timings, and what changed so you can investigate the trade-off; repeat runs because responses and timings can vary.

### Challenge

Choose one feature of your own app and write a small golden set with expected behavior. Score it across all five families, change one prompt, model, or retrieval setting, then score the same set again. Record what moved, why you think it moved, and what you would investigate next.

## Great! Continue your Learning!

Amazing, now learn more about how we structure an application to use the concepts with the [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), to check how Cloud Advocacy adds those concepts in demonstrations. For more content, check our [Ignite breakout session!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Now, check Lesson 15, to understand how [Retrieval Augmented Generation and Vector Databases](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) impact Generative AI and to make more engaging Applications!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->