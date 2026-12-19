# Building Chat Application wey Generative AI dey power

[![Building Chat Application wey Generative AI dey power](../../../translated_images/pcm/07-lesson-banner.a279b937f2843833.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/R9V0ZY1BEQo?si=IHuU-fS9YWT8s4sA)

> _(Click di image wey dey up to watch video of dis lesson)_

Now wey we don see how we fit build apps wey dey generate text, make we look chat applications.

Chat applications don become part of our everyday life, and dem dey do more than just help people gist. Dem dey play important role for customer service, technical support, and even advanced advisory systems. E likely say you don get help from chat application not too long ago. As we dey add more advanced technology like generative AI to these platforms, dem dey become more complex, and di challenges dey increase too.

Some questions we need answer na:

- **Building di app**. How we go fit build these AI-powered applications well and connect dem smoothly for specific uses?
- **Monitoring**. After deployment, how we go monitor dem and make sure say dem dey work with di highest quality, both for how dem dey function and how dem dey follow di [six principles of responsible AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst)?

As we dey move further enter time wey automation and smooth human-machine interaction dey define, e don become important to understand how generative AI dey change di range, depth, and adaptability of chat applications. Dis lesson go look into di architecture wey dey support these complex systems, explore di methods for fine-tuning dem for tasks wey concern specific fields, and assess di metrics and things wey matter to make sure say people dey deploy AI responsibly.

## Introduction

Dis lesson go cover:

- Techniques for building and connecting chat applications well.
- How to customize and fine-tune applications.
- Strategies and things to consider for monitoring chat applications well.

## Learning Goals

By di time you finish dis lesson, you go fit:

- Describe things to consider when building chat applications and connecting dem to systems wey already dey.
- Customize chat applications for specific uses.
- Identify important metrics and things to consider to monitor and maintain di quality of AI-powered chat applications well.
- Make sure say chat applications dey use AI responsibly.

## Connecting Generative AI to Chat Applications

Improving chat applications with generative AI no be only about making dem smarter; na also to optimize dem architecture, performance, and user interface so dem go give users quality experience. Dis one involve checking di architecture foundation, API integrations, and user interface considerations. Dis section dey aim to give you a complete guide to navigate these complex areas, whether you dey connect dem to systems wey already dey or build dem as stand-alone platforms.

By di time you finish dis section, you go get di expertise wey you need to build chat applications well and add dem to systems.

### Chatbot or Chat application?

Before we start building chat applications, make we compare 'chatbots' with 'AI-powered chat applications', because dem get different roles and functions. Di main purpose of chatbot na to automate specific conversation tasks, like answering frequently asked questions or tracking package. E dey usually follow rules or complex AI algorithms. But AI-powered chat application na much wider environment wey dem design to support different kinds of digital communication, like text, voice, and video chats between people. Wetin make am special na say e include generative AI model wey dey imitate detailed, human-like conversations, and generate replies based on many kinds of input and context clues. Chat application wey generative AI dey power fit discuss open topics, adjust to how conversation dey change, and even create creative or complex dialogue.

Di table wey dey below show di main differences and similarities to help us understand di different roles dem dey play for digital communication.

| Chatbot                               | Chat Application wey Generative AI dey power |
| ------------------------------------- | -------------------------------------- |
| E focus on tasks and dey follow rules           | E understand context                          |
| Dem dey often connect am to bigger systems  | E fit host one or more chatbots      |
| E dey limited to functions wey dem program am to do       | E dey use generative AI models      |
| Specialized and structured interactions | E fit discuss open topics     |

### Using functionalities wey dem don build already with SDKs and APIs

When you dey build chat application, one good first step na to check wetin don already dey available. Using SDKs and APIs to build chat applications na good strategy for plenty reasons. When you connect SDKs and APIs wey get clear documentation, you dey prepare your application for long-term success and handle concerns about scalability and maintenance.

- **E dey speed up development and reduce extra work**: If you rely on functionalities wey dem don build already instead of spending plenty money to build dem yourself, you fit focus on other parts of your application wey you fit consider more important, like business logic.
- **Better performance**: When you dey build functionality from scratch, one day you go ask yourself, "How e go scale? This application fit handle sudden plenty new users?" SDKs and APIs wey dem dey maintain well often get solutions wey dem don build inside for these concerns.
- **Easier to maintain**: Updates and improvements dey easier to manage because most APIs and SDKs only need you to update library when dem release newer version.
- **Access to latest technology**: When you use models wey dem don fine-tune and train with plenty data, your application go get natural language abilities.

To use functionality from SDK or API, you usually need permission to use di services wey dem provide. Dem often give this permission through special key or authentication token. We go use OpenAI Python Library to see how e dey work. You fit try am yourself too with di following [notebook for OpenAI](./python/oai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) or [notebook for Azure OpenAI Services](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreys) for dis lesson.

```python
import os
from openai import OpenAI

API_KEY = os.getenv("OPENAI_API_KEY","")

client = OpenAI(
    api_key=API_KEY
    )

response = client.responses.create(model="gpt-6-luna", input="Suggest two titles for an instructional lesson on chat applications for generative AI.", store=False)
print(response.output_text)
```

Di example wey dey above use GPT-5 mini model with Responses API to complete di prompt, but notice say dem set API key before dem do am. You go get error if you no set di key.

## User Experience (UX)

General UX principles dey apply to chat applications, but here be some extra things to consider wey become especially important because machine learning components dey involved.

- **Way to handle unclear things**: Sometimes generative AI models dey give answers wey no clear. Feature wey let users ask for clarification fit help if dem encounter this problem.
- **Keeping context**: Advanced generative AI models fit remember context inside conversation, and this fit be important for user experience. If users fit control and manage context, e go improve user experience, but e also bring risk say sensitive user information go remain stored. Things to consider include how long dem go store this information. For example, dem fit introduce retention policy to balance di need for context with privacy.
- **Personalization**: Because AI models fit learn and adapt, dem fit give each user experience wey suit am. If you tailor user experience with features like user profiles, e no only make user feel say dem understand am, e also help am find specific answers, so di interaction go dey quicker and more satisfying.

One example of personalization na di "Custom instructions" settings for OpenAI ChatGPT. E let you give information about yourself wey fit be important context for your prompts. Here be example of custom instruction.

![Custom Instructions Settings for ChatGPT](../../../translated_images/pcm/custom-instructions.b96f59aa69356fcf.webp?WT.mc_id=academic-105485-koreyst)

Dis "profile" dey prompt ChatGPT to create lesson plan about linked lists. Notice say ChatGPT dey consider say di user fit want lesson plan wey get more detail based on her experience.

![Prompt for ChatGPT to create lesson plan about linked lists](../../../translated_images/pcm/lesson-plan-prompt.cc47c488cf1343df.webp?WT.mc_id=academic-105485-koreyst)

### Microsoft System Message Framework for Large Language Models

[Microsoft don give guidance](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/system-message#define-the-models-output-format?WT.mc_id=academic-105485-koreyst) about how to write effective system messages when you dey generate replies from LLMs, and dem divide am into 4 areas:

1. Define who di model dey serve, plus wetin e fit do and wetin e no fit do.
2. Define di format wey di model output go follow.
3. Give specific examples wey show di kind behavior wey dem expect from di model.
4. Give extra guardrails for behavior.

### Accessibility

Whether user get problem with sight, hearing, movement, or thinking, everybody suppose fit use chat application wey dem design well. Di list wey follow explain specific features wey dey aim to improve accessibility for users with different impairments.

- **Features for people wey get sight impairment**: Themes with high contrast and text wey users fit resize, plus compatibility with screen readers.
- **Features for people wey get hearing impairment**: Text-to-speech and speech-to-text functions, plus visual signs for audio notifications.
- **Features for people wey get movement impairment**: Support for keyboard navigation and voice commands.
- **Features for people wey get thinking impairment**: Options to use simple language.

## Customization and Fine-tuning for Language Models wey dey focus on specific fields

Imagine chat application wey understand di special words wey your company dey use, and fit guess di kind questions wey people wey use am dey often ask. Two approaches wey worth mentioning dey:

- **Using DSL models**. DSL mean domain specific language. You fit use one model wey dem call DSL model, wey dem train for specific field, to understand di ideas and situations wey concern am.
- **Do fine-tuning**. Fine-tuning na di process of training your model further with specific data.

## Customization: Use DSL

Using domain-specific language models (DSL Models) fit improve how users dey engage with am by providing specialized interactions wey make sense for di context. Na model wey dem train or fine-tune to understand and generate text wey relate to specific field, industry, or subject. Choices for using DSL model fit range from training one from scratch to using models wey don already dey available through SDKs and APIs. Another option na fine-tuning, wey involve taking model wey dem don pre-train and adapting am for specific field.

## Customization: Do fine-tuning

People dey often consider fine-tuning when model wey dem don pre-train no perform well enough for specialized field or specific task.

For example, medical questions dey complex and need plenty context. When medical professional dey diagnose patient, e dey based on different things like lifestyle or conditions wey patient get already, and e fit even rely on recent medical journals to confirm di diagnosis. For these situations wey get plenty details, general-purpose AI chat application no fit be reliable source.

### Scenario: medical application

Think of chat application wey dem design to help medical practitioners by quickly showing treatment guidelines, drug interactions, or recent research findings.

General-purpose model fit handle basic medical questions or give general advice, but e fit struggle with these things:

- **Cases wey get plenty details or complex**. For example, neurologist fit ask di application, "Wetin be di best practices wey dey now for managing epilepsy wey drugs no dey control for children?"
- **E no get recent developments**. General-purpose model fit struggle to give current answer wey include di latest developments for neurology and pharmacology.

For situations like these, fine-tuning di model with specialized medical dataset fit make am much better at handling these complex medical questions with more accuracy and reliability. To do this, you need access to plenty relevant data wey represent di challenges and questions for di specific field wey need answers.

## Things to Consider for High-Quality AI-Driven Chat Experience

Dis section explain di criteria for chat applications wey get "high quality". Dem include collecting metrics wey fit lead to action and following framework wey dey use AI technology responsibly.

### Important Metrics

To maintain application performance at high quality, e important to track key metrics and things wey you need consider. These measurements no only make sure say application dey function; dem also assess di quality of AI model and user experience. Di list wey dey below cover basic, AI, and user experience metrics wey you fit consider.

| Metric                        | Definition                                                                                                             | Things Chat Developer Need Consider                                         |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Uptime**                    | E measure how long application dey work and users fit access am.                                              | How you go reduce downtime?                                           |
| **Response Time**             | Di time wey application take to reply to user question.                                                          | How you fit improve query processing to make response time faster?           |
| **Precision**                 | Di number of true positive predictions divided by di total number of positive predictions                                     | How you go confirm di precision of your model?                        |
| **Recall (Sensitivity)**      | Di number of true positive predictions divided by di actual number of positives                                               | How you go measure and improve recall?                                  |
| **F1 Score**                  | Di harmonic mean of precision and recall, wey dey balance di compromise between both.                                   | Wetin be your target F1 Score? How you go balance precision and recall?  |
| **Perplexity**                | E measure how well di probability distribution wey model predict match di real distribution of di data. | How you go reduce perplexity?                                         |
| **User Satisfaction Metrics** | E measure how user dey see di application. Dem dey often collect am through surveys.                                     | How often you go collect feedback from users? How you go make changes based on am? |
| **Error Rate**                | Di rate wey model dey make mistakes when e dey understand or produce output.                                                 | Wetin be di strategies wey you get to reduce error rates?               |
| **Retraining Cycles**         | How often dem dey update di model to include new data and insights.                                    | How often you go retrain di model? Wetin go make you start retraining cycle?   |
| **Anomaly Detection**         | Tools and techniques to identify unusual patterns wey no follow how things suppose behave.                        | How you go respond to anomalies?                                        |

### Putting Responsible AI Practices into Chat Applications

Microsoft way of handling Responsible AI don identify six principles wey suppose guide how people develop and use AI. Here be di principles, wetin dem mean, and things chat developers suppose consider and why e important to take dem seriously.

| Principles             | Wetin Microsoft Definition mean                                | Things Chat Developer Need Consider                                      | Why E Important                                                                     |
| ---------------------- | ----------------------------------------------------- | ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Fair treatment               | AI systems suppose treat everybody fairly.            | Make sure say the chat app no discriminate based on user data.  | To build trust and make users feel included; e dey prevent legal wahala.                |
| Reliability and Safety | AI systems suppose work well and safely.        | Do testing and put fail-safes in place to reduce errors and risks.         | E dey make users happy and prevent possible harm.                                 |
| Privacy and Security   | AI systems suppose dey secure and respect privacy.      | Use strong encryption and data protection methods.              | To protect sensitive user data and follow privacy laws.                         |
| Inclusiveness          | AI systems suppose empower everybody and involve people. | Design UI/UX wey different kinds of people fit access and use easily. | E dey make sure say more people fit use the app well.                   |
| Transparency           | AI systems suppose dey easy to understand.                  | Provide clear documentation and reasons for AI responses.            | Users go likely trust system more if dem fit understand how e dey make decisions. |
| Accountability         | People suppose take responsibility for AI systems.          | Set clear process to audit and improve AI decisions.     | E dey support steady improvement and corrective steps if mistake happen.               |

## Assignment

Check out [assignment](../../../07-building-chat-applications/python?WT.mc_id=academic-105485-koreyst). E go take you through different exercises, from running your first chat prompts to classifying and summarizing text, and more. Note say the assignments dey available in different programming languages!

## You Do Well! Continue the Journey

After you don finish this lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to keep improving your Generative AI knowledge!

Go to Lesson 8 to see how you fit start [to build search applications](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->