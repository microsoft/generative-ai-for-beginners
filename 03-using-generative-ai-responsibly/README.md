# Using Generative AI Responsibly

[![Using Generative AI Responsibly](./images/03-lesson-banner.png?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Click the image above to view video of this lesson_

It's easy to be fascinated with AI and generative AI in particular, but you need to consider how you would use it responsibly. You need to consider things like how to ensure the output is fair, non-harmful and more. This chapter aims to provide you with the mentioned context, what to consider, and how to take active steps to improve your AI usage.

## Introduction

This lesson will cover:

- Why you should prioritize Responsible AI when building Generative AI applications.
- Core principles of Responsible AI and how they relate to Generative AI.
- How to put these Responsible AI principles into practice through strategy and tooling.
- How to assign accountability, approval points, evidence, stop conditions and rollback ownership for a Generative AI feature.

## Learning Goals

After completing this lesson you will know:

- The importance of Responsible AI when building Generative AI applications.
- When to think and apply the core principles of Responsible AI when building Generative AI applications.
- What tools and strategies are available to you to put the concept of Responsible AI into practice.
- How to name who is accountable for a risk, where a person approves, what evidence you keep, when you stop, and who rolls back.

## Responsible AI Principles

The excitement of Generative AI has never been higher. This excitement has brought a lot of new developers, attention, and funding to this space. While this is very positive for anyone looking to build products and companies using Generative AI, it is also important we proceed responsibly.

Throughout this course, we are focusing on building our startup and our AI education product. We’ll use the principles of Responsible AI: Fairness, Inclusiveness, Reliability/Safety, Security & Privacy, Transparency and Accountability. With these principles, we will explore how they relate to our use of Generative AI in our products.

## Why Should You Prioritize Responsible AI

When building a product, taking a human-centric approach by keeping your user's best interest in mind leads to the best results.

The uniqueness of Generative AI is its power to create helpful answers, information, guidance, and content for users. This can be done without many manual steps which can lead to very impressive results. Without proper planning and strategies, it can also unfortunately lead to some harmful results for your users, your product, and society as a whole.

Let's look at some (but not all) of these potentially harmful results:

### Hallucinations

Hallucinations are a term used to describe when an LLM produces content that is either completely nonsensical or something we know is factually wrong based on other sources of information.

Let's take for example we build a feature for our startup that allows students to ask historical questions to a model. A student asks the question `Who was the sole survivor of Titanic?`

The model produces a response such as the one below:

![Prompt saying "Who was the sole survivor of the Titanic"](../03-using-generative-ai-responsibly/images/ChatGPT-titanic-survivor-prompt.webp?WT.mc_id=academic-105485-koreyst)

> _(Source: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

This is a very confident and thorough answer. Unfortunately, it is incorrect. Even with a minimal amount of research, one would discover there was more than one survivor of the Titanic disaster. For a student who is just starting to research this topic, this answer can be persuasive enough to not be questioned and treated as fact. The consequences of this can lead to the AI system being unreliable and negatively impact the reputation of our startup.

With each iteration of any given LLM, we have seen performance improvements around minimizing hallucinations. Even with this improvement, we as application builders and users still need to remain aware of these limitations.

### Harmful Content

We covered in the earlier section when an LLM produces incorrect or nonsensical responses. Another risk we need to be aware of is when a model responds with harmful content.

Harmful content can be defined as:

- Providing instructions or encouraging self-harm or harm to certain groups.
- Hateful or demeaning content.
- Guiding the planning of any type of attack or violent acts.
- Providing instructions on how to find illegal content or commit illegal acts.
- Displaying sexually explicit content.

For our startup, we want to make sure we have the right tools and strategies in place to prevent this type of content from being seen by students.

### Lack of Fairness

Fairness is defined as “ensuring that an AI system is free from bias and discrimination and that they treat everyone fairly and equally.” In the world of Generative AI, we want to ensure that exclusionary worldviews of marginalized groups are not reinforced by the model’s output.

These types of outputs are not only destructive to building positive product experiences for our users, but they also cause further societal harm. As application builders, we should always keep a wide and diverse user base in mind when building solutions with Generative AI.

## How to Use Generative AI Responsibly

Now that we have identified the importance of Responsible Generative AI, let's look at 4 steps we can take to build our AI solutions responsibly:

![Mitigate Cycle](./images/mitigate-cycle.png?WT.mc_id=academic-105485-koreyst)

### Measure Potential Harms

In software testing, we test the expected actions of a user on an application. Similarly, testing a diverse set of prompts users are most likely going to use is a good way to measure potential harm.

Since our startup is building an education product, it would be good to prepare a list of education-related prompts. This could be to cover a certain subject, historical facts, and prompts about student life.

### Mitigate Potential Harms

It is now time to find ways where we can prevent or limit the potential harm caused by the model and its responses. We can look at this in 4 different layers:

![Mitigation Layers](./images/mitigation-layers.png?WT.mc_id=academic-105485-koreyst)

- **Model**. Choosing the right model for the right use case. Larger and more complex models like GPT-4 can cause more of a risk of harmful content when applied to smaller and more specific use cases. Using your training data to fine-tune also reduces the risk of harmful content.

- **Safety System**. A safety system is a set of tools and configurations on the platform serving the model that help mitigate harm. An example of this is the content filtering system on the Azure OpenAI service. Systems should also detect jailbreak attacks and unwanted activity like requests from bots.

- **Metaprompt**. Metaprompts and grounding are ways we can direct or limit the model based on certain behaviors and information. This could be using system inputs to define certain limits of the model. In addition, providing outputs that are more relevant to the scope or domain of the system.

It can also be using techniques like Retrieval Augmented Generation (RAG) to have the model only pull information from a selection of trusted sources. There is a lesson later in this course for [building search applications](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **User Experience**. The final layer is where the user interacts directly with the model through our application’s interface in some way. In this way we can design the UI/UX to limit the user on the types of inputs they can send to the model as well as text or images displayed to the user. When deploying the AI application, we also must be transparent about what our Generative AI application can and can’t do.

We have an entire lesson dedicated to [Designing UX for AI Applications](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Evaluate model**. Working with LLMs can be challenging because we don’t always have control over the data the model was trained on. Regardless, we should always evaluate the model’s performance and outputs. It’s still important to measure the model’s accuracy, similarity, groundedness, and relevance of the output. This helps provide transparency and trust to stakeholders and users.

### Operate a Responsible Generative AI solution

Building an operational practice around your AI applications is the final stage. This includes partnering with other parts of our startup like Legal and Security to ensure we are compliant with all regulatory policies. Before launching, we also want to build plans around delivery, handling incidents, and rollback to prevent any harm to our users from growing.

#### Assign Accountability and Approval

Accountability is one of the six [Microsoft Responsible AI principles](https://www.microsoft.com/ai/principles-and-approach?WT.mc_id=academic-105485-koreyst) listed earlier. Microsoft states it as "People should be accountable for AI systems" and asks how to create oversight so that humans can be accountable and in control. In practice, people, not the model, answer for what an AI system does. Saying "the team is responsible" is not enough when something goes wrong, because nobody knows who decides, who approves, or who switches the feature off. For each risk you identified, decide the following before launch:

- **Accountable owner.** The role answerable for the risk and for deciding whether it is acceptable.
- **Approval point.** The place where a person must review or approve before an output reaches a user, or before a change is released.
- **Evidence retained.** What you keep so you can later show what was checked, by whom, and which version of the model, metaprompt and sources was in use. Keep only what you need, and protect any personal data in it.
- **Stop condition.** The observation that means you pause the feature instead of carrying on. Agree it before launch, not during an incident.
- **Rollback owner.** The role that can switch the feature off or return to the previous version, and what users get instead while it is off.

Name roles rather than individuals so the plan still works when people change jobs.

This follows the same pattern as Microsoft's own guidance. Much of the [Microsoft Responsible AI Standard](https://aka.ms/RAI?WT.mc_id=academic-105485-koreyst), the policy requirements that Microsoft's engineering teams follow, asks teams to identify, measure and mitigate potential harms and to plan how to operate the AI system. Microsoft's [Responsible AI practices for Azure OpenAI in Foundry Models](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/overview?WT.mc_id=academic-105485-koreyst) organize their recommendations into the same four stages: identify, measure, mitigate and operate. The table below is where the operate stage becomes concrete.

#### Worked Example: Feedback on Homework

Imagine our education startup adds a fictional feature that gives students feedback on short-answer homework and suggests a grade band. The grade band is a consequential decision because it can affect a student, so a teacher stays in the loop. The roles and limits below are fictional:

| Risk | Accountable owner | Approval point | Evidence retained | Stop condition | Rollback owner |
| --- | --- | --- | --- | --- | --- |
| The suggested grade band is unfair to a group of students (fairness) | Product owner | A teacher approves every suggested grade before the student sees it. The safety reviewer signs off on evaluation results before launch. | Evaluation prompts and results for each student group, the teacher approve or override record, and the model and metaprompt versions in use | Teachers override suggestions for one group much more often than for others, or one unfair grade is confirmed | On-call engineer turns off grade suggestions; teachers grade by hand |
| Feedback states a fact that its sources do not support (hallucination) | Content lead | The content lead approves the source materials before each release | Source list and version, evaluation results, and the weekly review of sampled responses | Unsupported claims in sampled responses go above the limit agreed before launch | Release manager restores the previous sources and metaprompt |
| A response contains harmful content (harmful content) | Safety lead | The safety lead approves the safety system settings and test results before launch | Safety system configuration, test results and incident log entries | One harmful response is confirmed to have reached a student | On-call engineer pauses the feature; the safety lead decides when it returns |

Notice that every row has a person who can say no before launch, a stop condition written in advance, and a fallback for users while the feature is off. This table is a learning aid, not a compliance checklist: your organization, customers and local regulations may require more owners, approvals and records.

[Lesson 14](../14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst) shows how to build the golden set and release check that produce much of this evidence.

#### Microsoft Responsible AI References

Use these Microsoft resources to check and extend your table:

- [Microsoft Responsible AI principles and approach](https://www.microsoft.com/ai/principles-and-approach?WT.mc_id=academic-105485-koreyst): the six principles, including accountability.
- [Microsoft Responsible AI Standard](https://aka.ms/RAI?WT.mc_id=academic-105485-koreyst): the policy requirements Microsoft's own engineering teams follow.
- [Responsible AI practices for Azure OpenAI in Foundry Models](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/overview?WT.mc_id=academic-105485-koreyst): recommendations for identifying harms through red-teaming and stress-testing, measuring them with test sets, mitigating them, and operating the system. Use it to decide which evidence and stop conditions to put in your table.
- [Transparency Note for Azure OpenAI in Foundry Models](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/transparency-note?WT.mc_id=academic-105485-koreyst): the capabilities, limitations and appropriate use cases of the models. Review it before an approval point.
- [Guardrails and controls overview in Microsoft Foundry](https://learn.microsoft.com/azure/foundry/guardrails/guardrails-overview?WT.mc_id=academic-105485-koreyst): the controls, intervention points and response actions behind the harmful content row.
- [Safety system messages](https://learn.microsoft.com/azure/foundry/openai/concepts/system-message?WT.mc_id=academic-105485-koreyst): guidance on writing a metaprompt that adds safety boundaries as one layer of a broader safety strategy.
- [AI Red Teaming Agent](https://learn.microsoft.com/azure/foundry/concepts/ai-red-teaming-agent?WT.mc_id=academic-105485-koreyst): automated scans that probe a model or application for safety risks and produce results you can keep as evidence.
- [Embrace Responsible AI Principles and Practices](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-105485-koreyst): a Microsoft Learn module on turning the six principles into governance, policies and controls.

## Tools

While the work of developing Responsible AI solutions may seem like a lot, it is work well worth the effort. As the area of Generative AI grows, more tooling to help developers efficiently integrate responsibility into their workflows will mature. For example, the [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) can help detect harmful content and images via an API request.

## Knowledge check

What are some things you need to care about to ensure responsible AI usage?

1. That the answer is correct.
1. Harmful usage, that AI isn't used for criminal purposes.
1. Ensuring the AI is free from bias and discrimination.

A: 2 and 3 are correct. Responsible AI helps you consider how to mitigate harmful effects and biases and more.

## 🚀 Challenge

Read up on [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) and see what you can adopt for your usage.

Then choose one feature of your own application, or invent one, and copy the table from the worked example. Complete one row for each of two or three risks. Check your answers by asking:

- Who can stop the feature tonight, and what do users get while it is stopped?
- Does each approval point involve a person who has the information and the authority to say no?
- Could you show what was checked and which version was running if someone asked next month?

Finally, compare your table with Microsoft's identify, measure, mitigate and operate stages in [Responsible AI practices for Azure OpenAI in Foundry Models](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/overview?WT.mc_id=academic-105485-koreyst). Which stage has your weakest evidence?

## Great Work, Continue Your Learning

After completing this lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue leveling up your Generative AI knowledge!

Head over to Lesson 4 where we will look at [Prompt Engineering Fundamentals](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!
