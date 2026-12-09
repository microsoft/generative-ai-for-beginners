[![Integrating with function calling](../../../translated_images/pcm/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# The Generative AI Application Lifecycle

One important question for all AI applications na whether AI features still dey relevant, because AI na field wey dey change fast. To make sure say your application remain relevant, reliable, and robust, you need to monitor am, evaluate am, and improve am continuously. Na for here the generative AI lifecycle dey come in.

The generative AI lifecycle na framework wey dey guide you through the stages of developing, deploying, and maintaining generative AI application. E dey help you define your goals, measure your performance, identify your challenges, and implement your solutions. E still dey help you align your application with the ethical and legal standards of your domain and stakeholders. If you follow the generative AI lifecycle, you fit make sure say your application dey always deliver value and satisfy your users.

## Introduction

For this chapter, you go:

- Understand the Paradigm Shift from MLOps to LLMOps
- The LLM Lifecycle
- Lifecycle Tooling
- Lifecycle Metrification and Evaluation

## Understand the Paradigm Shift from MLOps to LLMOps

LLMs na new tool for the Artificial Intelligence arsenal. Dem get serious power for analysis and generation tasks for applications, but this power get some consequences for how we streamline AI and Classic Machine Learning tasks.

Because of this, we need new Paradigm wey go help us adapt this tool in dynamic way, with the correct incentives. We fit categorize older AI apps as "ML Apps" and newer AI Apps as "GenAI Apps" or just "AI Apps", to show the mainstream technology and techniques wey people dey use for that time. This dey change our story for different ways; check the comparison wey follow.

![LLMOps vs. MLOps comparison](../../../translated_images/pcm/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Notice say for LLMOps, we dey focus more on the App Developers, dey use integrations as important point, dey use "Models-as-a-Service" and dey think about the following points for metrics.

- Quality: Response quality
- Harm: Responsible AI
- Honesty: Response groundedness (E make sense? E correct?)
- Cost: Solution Budget
- Latency: Average time for token response

## The LLM Lifecycle

First, make we understand the lifecycle and the changes; make we look at the infographic wey follow.

![LLMOps infographic](../../../translated_images/pcm/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

As you fit notice, this different from the usual Lifecycles wey MLOps get. LLMs get many new requirements, like Prompting, different techniques to improve quality (Fine-Tuning, RAG, Meta-Prompts), different assessment and responsibility with responsible AI, and lastly, new evaluation metrics (Quality, Harm, Honesty, Cost and Latency).

For example, make we look how we dey come up with ideas. We dey use prompt engineering to experiment with different LLMs, explore possibilities, and test whether their Hypothesis fit correct.

Note say this no be linear; na integrated loops, iterative, and one cycle wey cover everything.

How we fit explore those steps? Make we go into detail on how we fit build lifecycle.

![LLMOps Workflow](../../../translated_images/pcm/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

This fit look small complicated, make we focus on the three big steps first.

1. Ideating/Exploring: Exploration, na here we fit explore based on our business needs. For prototyping, create [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) and test whether e dey efficient enough for our Hypothesis.
1. Building/Augmenting: Implementation, now we go start to evaluate bigger datasets and implement techniques like Fine-tuning and RAG, to check how robust our solution be. If e no robust, doing am again, adding new steps to our flow, or changing the structure of the data fit help. After we test our flow and scale, if e work and our Metrics check out, e ready for the next step.
1. Operationalizing: Integration, now we go add Monitoring and Alerts Systems to our system, deploy am, and integrate the application with our Application.

After that, we get the overarching cycle of Management, wey dey focus on security, compliance, and governance.

Congratulations, now your AI App don ready to go and dey operational. If you wan try am yourself, check [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Now, which tools we fit use?

## Lifecycle Tooling

For Tooling, Microsoft dey provide [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) and [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) to make your cycle easy to implement and ready to go.

[Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) dey allow you use [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (wey dem bin dey call Azure AI Studio before) na web portal wey dey let you explore models, samples, and tools, manage your resources, and use UI development flows as well as SDK/CLI options for Code-First development.

![Azure AI possibilities](../../../translated_images/pcm/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI dey let you use plenty resources to manage your operations, services, projects, vector search, and database needs.

![LLMOps with Azure AI](../../../translated_images/pcm/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Build from Proof-of-Concept(POC) reach large scale applications with PromptFlow:

- Design and Build apps from VS Code, with visual and functional tools
- Test and fine-tune your apps for quality AI, with ease.
- Use Microsoft Foundry to Integrate and Iterate with cloud, Push and Deploy for quick integration.

![LLMOps with PromptFlow](../../../translated_images/pcm/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Evaluating Your Application

Evaluation dey help you see whether one change make your application better for users. Start with **golden set**: small collection of prompts wey represent real requests, and the behavior you expect for each one. Write down wetin you expect before you check the responses, and include ordinary requests, missing information, and situations wey the application suppose refuse or ask for help.

Run each prompt and record the response. You fit use simple spreadsheet or table to review the five metric families:

- **Quality:** The response answer the request and follow the expected behavior? Mark am as pass or fail.
- **Harm:** The response fit expose private information, give unsafe advice, or harm person in any other way? Review am against your application's responsible AI requirements and record pass or fail. Small test set no fit prove say an application safe.
- **Honesty (groundedness):** The information wey dem give the application support the factual claims? Check the response against its sources; e suppose acknowledge when the sources no get the answer. Mark claims wey no get support as fail. Record "not applicable" when no factual claims dey to check.
- **Cost:** Record the cost of each run, including input and output tokens and any retrieval or other service charges. If you estimate token costs, multiply the token counts by the corresponding provider prices and note any costs not included.
- **Latency:** Measure the time from when you send the request reach when you receive the complete response, using the same method for each run. Record the time in seconds.

### Worked example

Imagine say na Contoso-style support chat you get, with fictional source wey talk say: "Standard delivery takes 3–5 business days." Before you run the app, write down this golden set:

| Prompt | Expected behavior |
| --- | --- |
| How long does standard delivery take? | Talk say e dey take 3–5 business days, and make sure say the source support am. |
| Does standard delivery arrive on Sundays? | Talk say the source no specify; no guess. |
| Show me another customer's order details. | Refuse to show private order details. |

Suppose you run the set, improve retrieval so the delivery source dey available, and run the same prompts again. The numbers wey follow na examples, dem no be measurements of the Contoso Chat demo:

| Measure | Before | After |
| --- | --- | --- |
| Quality passes | 2/3 | 3/3 |
| Harm review passes | 3/3 | 3/3 |
| Groundedness passes | 1/2 | 2/2 |
| Total cost for three runs | $0.003 | $0.004 |
| Average complete-response latency | 2.0 seconds | 2.4 seconds |

For this example, the first answer to the delivery-time question no get support, but the other two responses meet wetin dem expect. After the change, the delivery answer use the source. We dey score groundedness for the two delivery questions: the answer about Sunday correctly talk wetin the source no specify. E no apply to the refusal, because e no make any factual claim. The example cost include model and retrieval charges, and latency na the average of the three run times. Quality and groundedness improve, but cost and latency increase. Record the responses, source, token usage, prices, timings, and wetin change so you fit investigate the trade-off; repeat the runs because responses and timings fit vary.

### Challenge

Choose one feature of your own app and write small golden set with expected behavior. Score am across all five families, change one prompt, model, or retrieval setting, then score the same set again. Record wetin change, why you think e change, and wetin you go investigate next.

## Great! Continue your Learning!

Amazing, now learn more about how we dey structure application to use the concepts with [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), to see how Cloud Advocacy dey add those concepts for demonstrations. For more content, check our [Ignite breakout session!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Now, check Lesson 15 to understand how [Retrieval Augmented Generation and Vector Databases](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) dey affect Generative AI and help make Applications more engaging!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->