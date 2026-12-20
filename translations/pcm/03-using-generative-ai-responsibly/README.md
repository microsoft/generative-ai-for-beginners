# How to Use Generative AI Responsibly

[![How to Use Generative AI Responsibly](../../../translated_images/pcm/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Click di image wey dey up to watch video of dis lesson_

E easy to dey fascinated by AI, especially Generative AI, but you need to think about how you go use am responsibly. You need to think about things like how to make sure say di output fair, no dey cause harm, and more. Dis chapter go give you di context wey we mention, wetin you need to consider, and how you fit take active steps to improve how you dey use AI.

## Introduction

Dis lesson go cover:

- Why you suppose make Responsible AI your priority when you dey build Generative AI applications.
- Di main principles of Responsible AI and how dem relate to Generative AI.
- How to put dese Responsible AI principles into practice through strategy and tools.

## Learning Goals

After you don finish dis lesson, you go sabi:

- Why Responsible AI important when you dey build Generative AI applications.
- When to think about and apply di main principles of Responsible AI when you dey build Generative AI applications.
- Di tools and strategies wey dey available to you to put di idea of Responsible AI into practice.

## Responsible AI Principles

Excitement about Generative AI don never reach dis level before. Dis excitement don bring plenty new developers, attention, and funding enter dis area. Even though dis na very good thing for anybody wey wan build products and companies with Generative AI, e still important make we move forward responsibly.

Throughout dis course, we dey focus on building our startup and our AI education product. We go use di principles of Responsible AI: Fairness, Inclusiveness, Reliability/Safety, Security & Privacy, Transparency and Accountability. With dese principles, we go explore how dem relate to how we dey use Generative AI for our products.

## Why You Suppose Make Responsible AI Your Priority

When you dey build product, to put people first and keep wetin dey best for your users for mind go lead to di best results.

Wetin make Generative AI special na di power wey e get to create useful answers, information, guidance, and content for users. E fit do dis without plenty manual steps, and dis fit lead to very impressive results. But if you no plan well or get good strategies, e fit unfortunately lead to some harmful results for your users, your product, and society as a whole.

Make we look at some (but no be all) of dese results wey fit cause harm:

### Hallucinations

Hallucination na term wey people dey use to describe when LLM produce content wey either no make sense at all or we sabi say e no correct based on facts from other sources of information.

Make we use example say we build feature for our startup wey allow students ask model questions about history. One student ask di question `Who was the sole survivor of Titanic?`

Di model give answer like di one wey dey below:

![Prompt wey ask "Who be di only person wey survive di Titanic"](../../../translated_images/pcm/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Source: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Dis answer sound very sure and detailed. Unfortunately, e no correct. Even if person do small research, dem go discover say more than one person survive di Titanic disaster. For student wey just dey start to research dis topic, dis answer fit sound convincing enough make dem no question am and take am as fact. Dis fit make people no trust di AI system and damage our startup reputation.

As dem dey improve each version of any LLM, we don see better performance for reducing hallucinations. Even with dis improvement, we as application builders and users still need to remember dese limitations.

### Harmful Content

For di section before dis one, we talk about when LLM produce wrong answers or answers wey no make sense. Another risk we need to know about na when model answer with harmful content.

We fit define harmful content as:

- To give instructions or encourage person to harm demself or harm certain groups.
- Content wey dey hateful or dey put people down.
- To guide person plan any kind attack or violent act.
- To give instructions on how to find illegal content or do illegal things.
- To show sexual content wey too explicit.

For our startup, we wan make sure say we get di correct tools and strategies to prevent students from seeing dis kind content.

### Lack of Fairness

Fairness mean “to make sure say AI system no get bias or discriminate, and say e treat everybody fairly and equally.” For Generative AI, we wan make sure say di model output no dey reinforce worldviews wey exclude marginalized groups.

Dis kind output no just spoil di positive product experience wey we dey build for our users; e also cause more harm to society. As application builders, we suppose always keep plenty different kinds of users for mind when we dey build solutions with Generative AI.

## How to Use Generative AI Responsibly

Now wey we don identify why Responsible Generative AI matter, make we look at 4 steps we fit take to build our AI solutions responsibly:

![Mitigation Cycle](../../../translated_images/pcm/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Measure Possible Harm

For software testing, we dey test di actions we expect users to take for an application. In di same way, to test different prompts wey users most likely go use na good way to measure possible harm.

Since our startup dey build education product, e go good to prepare list of prompts wey relate to education. Dis fit cover one subject, historical facts, and prompts about student life.

### Reduce Possible Harm

Now na time to find ways wey we fit prevent or reduce di possible harm wey di model and its answers fit cause. We fit look at dis through 4 different layers:

![Layers for Reducing Harm](../../../translated_images/pcm/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Model**. Choose di correct model for di correct use case. Bigger and more complex models like GPT-4 fit bring more risk of harmful content when people use dem for smaller and more specific use cases. To fine-tune di model with your training data fit also reduce di risk of harmful content.

- **Safety System**. Safety system na set of tools and configurations for di platform wey dey run di model, wey help reduce harm. One example na di content filtering system for Azure OpenAI service. Systems suppose also detect jailbreak attacks and unwanted activity, like requests from bots.

- **Metaprompt**. Metaprompts and grounding na ways wey we fit use to direct or limit di model based on certain behaviour and information. One way na to use system inputs to set certain limits for di model. Another way na to provide outputs wey relate more to di system scope or domain.

E fit also mean say we use techniques like Retrieval Augmented Generation (RAG) so di model go only get information from selected trusted sources. Later for dis course, one lesson go teach you about [how to build search applications](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **User Experience**. For di final layer, user dey interact directly with di model through our application interface in one way or another. Dis mean say we fit design di UI/UX to limit di kind inputs wey user fit send to di model, and di text or images wey dey show to user. When we launch di AI application, we must also talk clearly about wetin our Generative AI application fit and no fit do.

We get one whole lesson wey focus on [How to Design UX for AI Applications](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Evaluate model**. To work with LLMs fit hard because we no always get control over di data wey people use train di model. Even so, we suppose always evaluate how di model dey perform and di outputs wey e dey produce. E still important to measure di model accuracy, similarity, groundedness, and how relevant di output be. Dis one help give stakeholders and users transparency and trust.

### Run Responsible Generative AI solution

Di final stage na to build operational practice around your AI applications. Dis include partnering with other parts of our startup, like Legal and Security, to make sure say we dey follow all regulatory policies. Before launch, we also wan make plans for delivery, how to handle incidents, and how to roll back changes so harm to our users no go increase.

## Tools

Even though e fit look like plenty work to develop Responsible AI solutions, di effort worth am. As Generative AI dey grow, more tools wey go help developers add responsibility to their workflows efficiently go mature. For example, di [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) fit help detect harmful content and images through API request.

## Test wetin you don learn

Wetin be some things wey you need to care about to make sure say you dey use AI responsibly?

1. Say di answer correct.
1. Harmful use, and make sure say nobody use AI for criminal purposes.
1. Make sure say AI no get bias and no discriminate.

A: 2 and 3 correct. Responsible AI help you think about how to reduce harmful effects and bias, and more.

## 🚀 Challenge

Read about [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) and check wetin you fit use for your own work.

## Good Work, Continue to Learn

After you don finish dis lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue improving wetin you sabi about Generative AI!

Go to Lesson 4, where we go look at [Prompt Engineering Fundamentals](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->