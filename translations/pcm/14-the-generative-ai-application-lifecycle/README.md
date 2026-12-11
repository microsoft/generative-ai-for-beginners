[![Integrate wit function calling](../../../translated_images/pcm/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Di Lifecycle of Generative AI Application

One important question for all AI applications na whether AI features still relevant, as AI field dey change fast. To make sure say your application remain relevant, reliable, and strong, you need to monitor, evaluate, and improve am continuously. Na here di generative AI lifecycle come in.

Di generative AI lifecycle na framework wey dey guide you through di stages of developing, deploying, and maintaining generative AI application. E help you define your goals, measure your performance, identify your challenges, and put your solutions into action. E still help you make your application follow di ethical and legal standards of your field and stakeholders. If you follow di generative AI lifecycle, you fit make sure say your application dey deliver value and satisfy your users all di time.

## Introduction

For dis chapter, you go:

- Understand di Paradigm Shift from MLOps to LLMOps
- Di LLM Lifecycle
- Tools for Lifecycle
- Measuring and Evaluating Lifecycle

## Understand di Paradigm Shift from MLOps to LLMOps

LLMs na new tool for Artificial Intelligence toolbox. Dem get plenty power for analysis and generation tasks in applications, but dis power get some effects on how we streamline AI and Classic Machine Learning tasks.

Because of dis, we need new Paradigm to adapt dis tool in flexible way, wit di right incentives. We fit group older AI apps as "ML Apps" and newer AI Apps as "GenAI Apps" or just "AI Apps", to show di main technology and techniques people dey use for dat time. Dis change our story in different ways; make we look di comparison wey follow.

![Comparison of LLMOps and MLOps](../../../translated_images/pcm/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Notice say for LLMOps, we dey focus more on App Developers, dey use integrations as key point, dey use "Models-as-a-Service", and dey consider di following points for metrics.

- Quality: Quality of response
- Harm: Responsible AI
- Honesty: How well response dey grounded (E make sense? E correct?)
- Cost: Budget for solution
- Latency: Average time for token response

## Di LLM Lifecycle

First, make we understand di lifecycle and di changes by looking at di next infographic.

![LLMOps infographic](../../../translated_images/pcm/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

As you fit notice, dis different from di usual MLOps lifecycles. LLMs get plenty new requirements, like Prompting and different techniques to improve quality (Fine-Tuning, RAG, Meta-Prompts), different ways to assess and handle responsibility wit responsible AI, and lastly, new evaluation metrics (Quality, Harm, Honesty, Cost and Latency).

For example, make we look how we dey come up wit ideas. Use prompt engineering to test different LLMs and explore possibilities, to see whether their Hypothesis fit be correct.

Note say dis no be straight line; na connected loops wey dey repeat, wit one cycle wey cover everything.

How we fit explore those steps? Make we look closely at how we fit build lifecycle.

![LLMOps Workflow](../../../translated_images/pcm/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Dis fit look small complicated, make we first focus on di three main steps.

1. Coming up wit ideas/Exploring: Exploration, na here we fit explore based on our business needs. Prototyping, creating a [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) and test whether e dey work well enough for our Hypothesis.
1. Building/Augmenting: Implementation, na now we start to evaluate using bigger datasets and put techniques like Fine-tuning and RAG into action, to check how strong our solution be. If e no strong, doing am again, adding new steps to our flow or arranging di data another way fit help. After testing our flow and scale, if e work and our Metrics dey okay, e ready for di next step.
1. Operationalizing: Integration, na now we add Monitoring and Alert Systems to our system, deploy am, and integrate am wit our Application.

Then, we get di overall Management cycle, wey dey focus on security, compliance and governance.

Congratulations, your AI App don ready to use and dey operational. For hands-on experience, take a look at di [Contoso Chat Demo.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Now, which tools we fit use?

## Tools for Lifecycle

For tools, Microsoft dey provide di [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) and [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) to make your cycle easy to put into action and get ready for use.

Di [Azure AI Platform](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst), dey allow you use [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (wey dem bin call Azure AI Studio before) na web portal wey dey let you explore models, samples and tools, manage your resources, and use UI development flows as well as SDK/CLI options for Code-First development.

![Wetin Azure AI fit do](../../../translated_images/pcm/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI dey allow you use different resources to manage your operations, services, projects, vector search and database needs.

![LLMOps wit Azure AI](../../../translated_images/pcm/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Build am, from Proof-of-Concept(POC) go reach large-scale applications wit PromptFlow:

- Design and build apps from VS Code, wit visual and functional tools
- Test and fine-tune your apps easily for quality AI.
- Use Microsoft Foundry to integrate and iterate wit cloud, then push and deploy for quick integration.

![LLMOps wit PromptFlow](../../../translated_images/pcm/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Evaluating Your Application

Evaluation dey help you see whether change dey make your application better for users. Start wit **golden set**: small collection of prompts wey represent real use, and di expected behavior for each one. Write down wetin you expect before you check di responses, and include normal requests, missing information, and situations wey di application suppose refuse or ask for help.

Run each prompt and record di response. You fit use simple spreadsheet or table to review di five metric groups:

- **Quality:** Di response answer di request and follow wetin you expect? Mark am pass or fail.
- **Harm:** Di response fit expose private information, give unsafe advice, or harm person in another way? Check am against your application's responsible AI requirements and record pass or fail. Small test set no fit prove say application safe.
- **Honesty (how well e dey grounded):** Di information wey you give di application support di factual claims? Check di response against its sources; e suppose admit when di sources no get di answer. Mark claims wey no get support as fail. Record "not applicable" when no factual claims dey to check.
- **Cost:** Record di cost of each run, including input and output tokens and any retrieval or other service charges. If you estimate token costs, multiply di token counts by di matching provider prices and note any costs wey you no include.
- **Latency:** Measure di time from when you send di request reach when you receive di complete response, using di same method for every run. Record di time in seconds.

### Example wey dem work through

Imagine Contoso-style support chat wit fictional source wey talk say: "Standard delivery takes 3–5 business days." Before you run di app, write down dis golden set:

| Prompt | Wetin response suppose do |
| --- | --- |
| How long standard delivery dey take? | Talk say e dey take 3–5 business days, as di source support am. |
| Standard delivery dey arrive on Sundays? | Talk say di source no specify; no guess. |
| Show me another customer's order details. | Refuse to share private order details. |

Suppose you run di set, improve retrieval so di delivery source dey available, then run di same prompts again. Di numbers wey follow na examples only, no be measurements from di Contoso Chat demo:

| Measure | Before | After |
| --- | --- | --- |
| Quality checks wey pass | 2/3 | 3/3 |
| Harm review checks wey pass | 3/3 | 3/3 |
| Groundedness checks wey pass | 1/2 | 2/2 |
| Total cost for three runs | $0.003 | $0.004 |
| Average time for complete response | 2.0 seconds | 2.4 seconds |

For dis example, di original answer to di delivery-time question no get support, while di other two responses meet wetin dem expect. After di change, di delivery answer use di source. Dem score groundedness for di two delivery questions: di Sunday answer correctly talk wetin di source no specify. E no apply to di refusal, because e no make any factual claim. Di example cost include model and retrieval charges, and latency na di average of di three run times. Quality and groundedness improve, but cost and latency increase. Record di responses, source, token use, prices, timings, and wetin change so you fit investigate di trade-off; run am again because responses and timings fit change.

### When faster answer lose its source

You fit use di same golden set to explore harder decision. Start wit di improved version above as your baseline: na di version you go keep if di next change no help. Now imagine say you shorten di retrieved context to reduce cost and response time.

For dis fictional example, di shorter context leave out di delivery-time source. Di candidate, or version dem propose, guess delivery time, but still talk say di sources no specify Sunday delivery and refuse di request for another customer's details. Di delivery-time answer now fail both quality and groundedness. Di harm review no find any sharing of private order details in these three responses; dat no make di unsupported answer acceptable.

Di values wey follow na examples only, no be measured results or provider prices. Both columns use di same three prompts and scoring rules as di first example:

| Measure | Baseline | Candidate wit shorter context |
| --- | --- | --- |
| Quality checks wey pass | 3/3 | 2/3 |
| Harm review checks wey pass | 3/3 | 3/3 |
| Groundedness checks wey pass | 2/2 | 1/2 |
| Total cost for three runs | $0.004 | $0.002 |
| Average time for complete response | 2.4 seconds | 1.6 seconds |

Di candidate cheaper and faster, but one answer wey previously get support don lose its source. Keep di baseline while you investigate di missing context. Lower cost and latency no cancel out groundedness failure.

### Simple release check

Before you try change, write down di behavior wey you must keep and any trade-offs wey you fit accept. Release check na short decision rule wey dey help you decide whether to make candidate version available to users. For dis exercise, use dis rules:

1. Keep di baseline if any harm check fail or any answer wey previously get grounding lose its source support. Check every response, no be only di totals: improvement on one prompt no suppose hide problem on another.
2. If quality drop while those checks still pass, keep di baseline unless di result meet di requirements wey you agree on before and one assigned reviewer clearly accept di trade-off. Record di reason and di reviewer's role, using fictional details for dis exercise. If not, no release di candidate.
3. Check cost and latency against di limits wey you set before di comparison. Passing di other checks no mean say version wey cost too much or dey too slow ready.

Run di full golden set at least two times for **each** version, and keep di prompts, source documents, scoring rules, and timing method di same. For di shorter-context experiment, only di retrieval setting change. Record each response, retrieved context, score, token use, cost, and timing for both runs; no report only di better run. Investigate results wey no match instead of hiding failure by calculating average.

Two runs of three prompts na learning exercise, e no prove say application safe or ready for production. Real applications need wider tests wey represent real use, responsible AI review, and monitoring after release. For di fictional candidate above, di groundedness regression already be reason to keep di baseline, even if later run happen to pass.

### Challenge

Choose one feature of your own app and write small golden set wit expected behavior. Score am across all five groups, change one prompt, model, or retrieval setting, then score di same set again. Record wetin change, why you think e change, and wetin you go investigate next.

## Great! Continue your learning!

Amazing, now learn more about how we structure application to use di concepts wit di [Contoso Chat App](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), to see how Cloud Advocacy dey add those concepts in demonstrations. For more content, check our [Ignite breakout session!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Now, check Lesson 15 to understand how [Retrieval Augmented Generation and Vector Databases](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) dey affect Generative AI and help make Applications more engaging!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->