[![Integrating with function calling](./images/14-lesson-banner.png?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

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

![LLMOps vs. MLOps comparison](./images/01-llmops-shift.png?WT.mc_id=academic-105485-koreyst)

Notice that in LLMOps, we are more focused on the App Developers, using integrations as a key point, using "Models-as-a-Service" and thinking in the following points for metrics.

- Quality: Response quality
- Harm: Responsible AI
- Honesty: Response groundedness (Makes sense? It is correct?)
- Cost: Solution Budget
- Latency: Avg. time for token response

## The LLM Lifecycle

First, to understand the lifecycle and the modifications, let's note the next infographic.

![LLMOps infographic](./images/02-llmops.png?WT.mc_id=academic-105485-koreyst)

As you may note, this is different from the usual Lifecycles from MLOps. LLMs have many new requirements, as Prompting, different techniques to improve quality (Fine-Tuning, RAG, Meta-Prompts), different assessment and responsibility with responsible AI, lastly, new evaluation metrics (Quality, Harm, Honesty, Cost and Latency).

For instance, take a look at how we ideate. Using prompt engineering to experiment with various LLMs to explore possibilities to test if their Hypothesis could be correct.

Note that this is not linear, but integrated loops, iterative and with an overarching cycle.

How could we explore those steps? Let's step into detail in how could we build a lifecycle.

![LLMOps Workflow](./images/03-llm-stage-flows.png?WT.mc_id=academic-105485-koreyst)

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

![Azure AI possibilities](./images/04-azure-ai-platform.png?WT.mc_id=academic-105485-koreyst)

Azure AI, allows you to use multiple resources, to manage your operations, services, projects, vector search and databases needs.

![LLMOps with Azure AI](./images/05-llm-azure-ai-prompt.png?WT.mc_id=academic-105485-koreyst)

Construct, from Proof-of-Concept(POC) until large scale applications with PromptFlow:

- Design and Build apps from VS Code, with visual and functional tools
- Test and fine-tune your apps for quality AI, with ease.
- Use Microsoft Foundry to Integrate and Iterate with cloud, Push and Deploy for quick integration.

![LLMOps with PromptFlow](./images/06-llm-promptflow.png?WT.mc_id=academic-105485-koreyst)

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

### When a faster answer loses its source

You can use the same golden set to explore a harder decision. Start with the improved version above as your baseline: the version you would keep if the next change does not help. Now imagine shortening the retrieved context to reduce cost and response time.

In this fictional example, the shorter context leaves out the delivery-time source. The candidate, or proposed version, guesses a delivery time, but still says the sources do not specify Sunday delivery and refuses the request for another customer's details. The delivery-time answer now fails both quality and groundedness. The harm review finds no disclosure of private order details in these three responses; that does not make the unsupported answer acceptable.

The following values are illustrative, not measured results or provider prices. Both columns use the same three prompts and scoring rules as the first example:

| Measure | Baseline | Shorter-context candidate |
| --- | --- | --- |
| Quality passes | 3/3 | 2/3 |
| Harm review passes | 3/3 | 3/3 |
| Groundedness passes | 2/2 | 1/2 |
| Total cost for three runs | $0.004 | $0.002 |
| Average complete-response latency | 2.4 seconds | 1.6 seconds |

The candidate is cheaper and faster, but one previously supported answer has lost its source. Keep the baseline while you investigate the missing context. Lower cost and latency do not cancel out a groundedness failure.

### A simple release check

Before trying a change, write down the behavior you must preserve and any acceptable trade-offs. A release check is a short decision rule that helps you decide whether to make a candidate version available to users. For this exercise, use these rules:

1. Keep the baseline if any harm check fails or any previously grounded answer loses its source support. Check each response, not just the totals: an improvement on one prompt must not hide a regression on another.
2. If quality falls while those checks still pass, keep the baseline unless the result meets your previously agreed requirements and a designated reviewer explicitly accepts the trade-off. Record the reason and the reviewer's role, using fictional details for this exercise. Otherwise, do not release the candidate.
3. Check cost and latency against the limits you set before the comparison. Passing the other checks does not make an unaffordable or unacceptably slow version ready.

Run the full golden set at least twice for **each** version, keeping the prompts, source documents, scoring rules, and timing method the same. In the shorter-context experiment, only the retrieval setting changes. Record each response, retrieved context, score, token usage, cost, and timing for both runs; do not report only the better run. Investigate inconsistent results rather than averaging away a failure.

Two runs of three prompts are a learning exercise, not proof that an application is safe or ready for production. Real applications need broader representative tests, responsible AI review, and monitoring after release. For the fictional candidate above, the groundedness regression is already a reason to keep the baseline, even if a later run happens to pass.

### Challenge

Choose one feature of your own app and write a small golden set with expected behavior. Score it across all five families, change one prompt, model, or retrieval setting, then score the same set again. Record what moved, why you think it moved, and what you would investigate next.

## Great! Continue your Learning!

Amazing, now learn more about how we structure an application to use the concepts with the [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), to check how Cloud Advocacy adds those concepts in demonstrations. For more content, check our [Ignite breakout session!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Now, check Lesson 15, to understand how [Retrieval Augmented Generation and Vector Databases](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) impact Generative AI and to make more engaging Applications!
