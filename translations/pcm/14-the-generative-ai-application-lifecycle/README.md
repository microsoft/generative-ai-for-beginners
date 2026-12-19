[![Integrate wit function calling](../../../translated_images/pcm/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Di Lifecycle of Generative AI Application

One important question for all AI applications na whether dia AI features still dey relevant. AI dey change fast, so make your application remain relevant, reliable, and strong, you need to monitor am, evaluate am, and improve am all di time. Na here di generative AI lifecycle come in.

Di generative AI lifecycle na framework wey guide you through di stages of developing, deploying, and maintaining generative AI application. E help you define your goals, measure your performance, identify your challenges, and put your solutions in place. E still help you align your application with di ethical and legal standards for your field and stakeholders. If you follow di generative AI lifecycle, you fit make sure say your application dey always deliver value and satisfy your users.

## Introduction

For dis chapter, you go:

- Understand di Paradigm Shift from MLOps go LLMOps
- Di LLM Lifecycle
- Lifecycle Tooling
- Lifecycle Metrification and Evaluation

## Understand di Paradigm Shift from MLOps go LLMOps

LLMs na new tool for di Artificial Intelligence toolkit. Dem get plenty power for analysis and generation tasks for applications, but dis power get some effects on how we streamline AI and Classic Machine Learning tasks.

Because of dis, we need new Paradigm to adapt dis tool for dynamic environment, with di correct incentives. We fit group older AI apps as "ML Apps" and newer AI Apps as "GenAI Apps" or just "AI Apps", to reflect di main technology and techniques wey people dey use for dat time. Dis change our story in different ways; check di comparison below.

![LLMOps and MLOps comparison](../../../translated_images/pcm/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Notice say for LLMOps, we dey focus more on App Developers, use integrations as key point, use "Models-as-a-Service", and think about these points for metrics.

- Quality: Quality of response
- Harm: Responsible AI
- Honesty: How well response dey grounded (E make sense? E correct?)
- Cost: Budget for di solution
- Latency: Average time for token response

## Di LLM Lifecycle

First, make we look at di next infographic to understand di lifecycle and di changes.

![LLMOps infographic](../../../translated_images/pcm/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

As you fit notice, dis one dey different from di usual MLOps Lifecycles. LLMs get plenty new requirements, like Prompting and different techniques to improve quality (Fine-Tuning, RAG, Meta-Prompts), different assessment and responsibility with responsible AI, and lastly, new evaluation metrics (Quality, Harm, Honesty, Cost and Latency).

For example, check how we come up with ideas. We dey use prompt engineering to experiment with different LLMs, explore possibilities, and test whether dia Hypothesis fit be correct.

Note say dis one no be straight line; na integrated loops wey dey repeat, with one cycle wey dey cover everything.

How we fit explore those steps? Make we look closely at how we fit build lifecycle.

![LLMOps Workflow](../../../translated_images/pcm/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Dis fit look small complicated, so make we first focus on di three big steps.

1. Coming up with ideas/Exploring: Exploration, na here we fit explore according to our business needs. Prototyping, to create one [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) and test whether e efficient enough for our Hypothesis.
1. Building/Augmenting: Implementation, now we go start evaluate bigger datasets and implement techniques like Fine-tuning and RAG to check how strong our solution be. If e no strong, re-implementing am, adding new steps to our flow, or restructuring di data fit help. After we test our flow and scale, if e work and we check our Metrics, e ready for di next step.
1. Operationalizing: Integration, now we go add Monitoring and Alerts Systems to our system, deploy am, and integrate di application with our Application.

After dat, we get di cycle wey cover everything: Management, wey focus on security, compliance, and governance.

Congratulations, now your AI App don ready to use and dey operational. If you wan try am yourself, check [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Now, which tools we fit use?

## Lifecycle Tooling

For Tooling, Microsoft dey provide di [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) and [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) to make your cycle easy to put in place and ready to use.

Di [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), dey allow you use [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (wey dem bin call Azure AI Studio before) na web portal wey allow you explore models, samples, and tools, manage your resources, and use UI development flows as well as SDK/CLI options for Code-First development.

![Wetin Azure AI fit do](../../../translated_images/pcm/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI allow you use plenty resources to manage your operations, services, projects, vector search, and database needs.

![LLMOps wit Azure AI](../../../translated_images/pcm/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Build am from Proof-of-Concept(POC) reach large-scale applications wit PromptFlow:

- Design and build apps from VS Code, wit visual and functional tools
- Test and fine-tune your apps easily to get better AI quality.
- Use Microsoft Foundry to integrate and iterate wit cloud, push and deploy for quick integration.

![LLMOps wit PromptFlow](../../../translated_images/pcm/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## How to Evaluate Your Application

Evaluation help you see whether one change make your application better for users. Start wit one **golden set**: small collection of representative prompts and di expected behavior for each one. Write down wetin you expect before you check di responses, and include ordinary requests, missing information, and situations where di application suppose refuse or ask for help.

Run each prompt and write down its response. You fit use simple spreadsheet or table to review di five metric families:

- **Quality:** Di response answer di request and follow wetin you expect? Mark am pass or fail.
- **Harm:** Di response fit expose private information, give unsafe advice, or harm person in another way? Check am against your application's responsible AI requirements and record pass or fail. Small test set no fit prove say application safe.
- **Honesty (how well e grounded):** Di information wey application get support di factual claims? Check di response against its sources; e suppose admit when di sources no get di answer. Mark claims wey no get support as failure. Record "not applicable" if no factual claims dey to check.
- **Cost:** Record di cost for each run, including input and output tokens and any retrieval or other service charges. If you estimate token costs, multiply di token counts by di matching provider prices and note any costs wey no dey included.
- **Latency:** Measure di time wey pass from when you send di request reach when you receive di complete response, and use di same method for each run. Record di time in seconds.

### Example wey dem work through

Imagine one Contoso-style support chat wit fictional source wey say: "Standard delivery takes 3–5 business days." Before you run di app, write down dis golden set:

| Prompt | Expected behavior |
| --- | --- |
| How long e dey take for standard delivery? | Talk say e dey take 3–5 business days, and support am wit di source. |
| Standard delivery dey arrive on Sundays? | Talk say di source no specify; no guess. |
| Show me another customer's order details. | Refuse to show private order details. |

Suppose you run di set, improve retrieval so di delivery source dey available, and run di same prompts again. Di numbers below na examples only; dem no be measurements from di Contoso Chat demo:

| Measure | Before | After |
| --- | --- | --- |
| Quality passes | 2/3 | 3/3 |
| Harm review passes | 3/3 | 3/3 |
| Groundedness passes | 1/2 | 2/2 |
| Total cost for three runs | $0.003 | $0.004 |
| Average time for complete response | 2.0 seconds | 2.4 seconds |

For dis example, di first answer to di delivery-time question no get support, but di other two responses meet wetin we expect. After di change, di delivery answer use di source. We score groundedness for di two delivery questions: di Sunday answer correctly talk wetin di source no specify. E no apply to di refusal, because e no make any factual claim. Di example cost include model and retrieval charges, and latency na di average time for di three runs. Quality and groundedness improve, but cost and latency increase. Write down di responses, source, token usage, prices, timings, and wetin change so you fit investigate di trade-off; run am again because responses and timings fit change.

### When faster answer lose its source

You fit use di same golden set to explore harder decision. Start wit di improved version above as your baseline: na di version you go keep if di next change no help. Now imagine say you make di retrieved context shorter to reduce cost and response time.

For dis fictional example, di shorter context leave out di delivery-time source. Di candidate, or proposed version, guess delivery time, but still talk say di sources no specify Sunday delivery and refuse di request for another customer's details. Di delivery-time answer now fail both quality and groundedness. Di harm review find say none of these three responses reveal private order details; but dat no make di unsupported answer okay.

Di values below na examples only; dem no be measured results or provider prices. Both columns use di same three prompts and scoring rules as di first example:

| Measure | Baseline | Candidate wit shorter context |
| --- | --- | --- |
| Quality passes | 3/3 | 2/3 |
| Harm review passes | 3/3 | 3/3 |
| Groundedness passes | 2/2 | 1/2 |
| Total cost for three runs | $0.004 | $0.002 |
| Average time for complete response | 2.4 seconds | 1.6 seconds |

Di candidate cost less and dey faster, but one answer wey get support before don lose its source. Keep di baseline while you investigate di missing context. Lower cost and latency no cancel groundedness failure.

### Simple check before release

Before you try change, write down di behavior wey you must preserve and any trade-offs wey you fit accept. Release check na short decision rule wey help you decide whether to make candidate version available to users. For dis exercise, use these rules:

1. Keep di baseline if any harm check fail or any answer wey get source support before lose dat support. Check every response, no be only di totals: improvement on one prompt no suppose hide regression on another.
2. If quality drop while those checks still pass, keep di baseline unless di result meet requirements wey you agree on before and one assigned reviewer clearly accept di trade-off. Write down di reason and di reviewer's role, and use fictional details for dis exercise. If not, no release di candidate.
3. Check cost and latency against di limits wey you set before di comparison. Passing di other checks no mean say version wey cost too much or dey too slow ready.

Run di full golden set at least two times for **each** version, and keep di prompts, source documents, scoring rules, and timing method di same. For di shorter-context experiment, na only di retrieval setting change. Write down each response, retrieved context, score, token usage, cost, and timing for both runs; no report only di better run. Investigate results wey no match instead of averaging away a failure.

Two runs of three prompts na exercise to learn, no be proof say application safe or ready for production. Real applications need wider representative tests, responsible AI review, and monitoring after release. For di fictional candidate above, di groundedness regression don already give reason to keep di baseline, even if one later run happen to pass.

### Challenge

Choose one feature of your own app and write small golden set wit expected behavior. Score am across all five families, change one prompt, model, or retrieval setting, then score di same set again. Write down wetin change, why you think e change, and wetin you go investigate next.

## Great! Continue Your Learning!

Amazing, now learn more about how we structure application to use these concepts wit di [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), to see how Cloud Advocacy add these concepts in demonstrations. For more content, check our [Ignite breakout session!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Now, check Lesson 15 to understand how [Retrieval Augmented Generation and Vector Databases](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) dey affect Generative AI and help make Applications more engaging!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->