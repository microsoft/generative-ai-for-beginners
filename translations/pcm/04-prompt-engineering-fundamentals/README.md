# Fundamentals of Prompt Engineering

[![Fundamentals of Prompt Engineering](../../../translated_images/pcm/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Introduction
This module go cover important concepts and techniques for creating effective prompts for generative AI models. The way we write our prompt to an LLM sef matter. Prompt wey person craft well fit get better-quality response. But wetin terms like _prompt_ and _prompt engineering_ mean? And how I fit improve the prompt _input_ wey I send give the LLM? Na these questions we go try answer for this chapter and the next one.

_Generative AI_ fit create new content (for example, text, images, audio, code, and so on) to respond to wetin users request. E dey do this with _Large Language Models_ like OpenAI GPT (wey mean “Generative Pre-trained Transformer”) series wey dem train to use natural language and code.

Users fit now interact with these models with familiar methods like chat, without needing any technical knowledge or training. The models dey use _prompt-based_ method — users send text input (prompt) and get AI response back (completion). Dem fit then “chat with the AI” bit by bit in conversations with plenty turns, improving their prompt until the response match wetin dem expect.

“Prompts” don become the main _programming interface_ for generative AI apps; dem dey tell the models wetin to do and affect the quality of responses wey dem return. “Prompt Engineering” na fast-growing area of study wey focus on the _design and optimization_ of prompts so dem fit give consistent, quality responses for plenty users.

## Learning Goals

For this lesson, we go learn wetin Prompt Engineering mean, why e matter, and how we fit create better prompts for one model and application objective. We go understand the main concepts and best practices for prompt engineering — and learn about one interactive Jupyter Notebooks “sandbox” environment where we fit see how dem apply these concepts to real examples.

By the time we finish this lesson, we go fit:

1. Explain wetin prompt engineering mean and why e matter.
2. Describe the parts of one prompt and how people dey use dem.
3. Learn best practices and techniques for prompt engineering.
4. Use the techniques wey we don learn for real examples, with one OpenAI endpoint.

## Important Terms

Prompt Engineering: The work of designing and improving inputs to guide AI models make dem produce the outputs we want.
Tokenization: The process of dividing text into smaller units, wey dem call tokens, wey model fit understand and process.
Instruction-Tuned LLMs: Large Language Models (LLMs) wey dem don fine-tune with specific instructions to make their responses more accurate and relevant.

## Learning Sandbox

For now, prompt engineering be more like art than science. The best way to improve our sense of am na to _practice more_ and use trial and error, joining knowledge of the application area with recommended techniques and optimizations for specific models.

The Jupyter Notebook wey come with this lesson get one _sandbox_ environment where you fit try wetin you dey learn as you go, or as part of the coding challenge for the end. To run the exercises, you go need:

1. **One Azure OpenAI API key** — the service endpoint for one deployed LLM.
2. **One Python Runtime** — wey you fit use run the Notebook.
3. **Local Env Variables** - _finish the [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) steps now so you go ready_.

The notebook get _starter_ exercises — but we encourage you to add your own _Markdown_ (description) and _Code_ (prompt request) sections to try more examples or ideas and build your sense of prompt design.

## Illustrated Guide

You wan understand the big picture of wetin this lesson cover before you start? Check this illustrated guide. E go show you the main topics and important things to think about for each one. The lesson roadmap go take you from understanding the main concepts and challenges to solving dem with relevant prompt engineering techniques and best practices. Note say the “Advanced Techniques” section for this guide dey refer to content wey the _next_ chapter of this curriculum go cover.

![Illustrated Guide to Prompt Engineering](../../../translated_images/pcm/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Our Startup

Now, make we talk about how _this topic_ connect with our startup mission to [bring AI innovation to education](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). We wan build applications wey use AI for _personalized learning_ — so make we think about how different users of our application fit “design” prompts:

- **Administrators** fit ask the AI to _analyze curriculum data to find gaps for wetin dem don cover_. The AI fit summarize the results or use code to show dem visually.
- **Educators** fit ask the AI to _create lesson plan for one target audience and topic_. The AI fit create the personalized plan for one format wey dem specify.
- **Students** fit ask the AI to _teach dem one subject wey hard for dem_. The AI fit now guide students with lessons, hints and examples wey match their level.

Na only small part of all the possibilities be this. Check [Prompts For Education](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) — one open-source prompts library wey education experts don put together — to get better idea of wetin people fit do! _Try run some of those prompts for the sandbox or use OpenAI Playground to see wetin go happen!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Wetin be Prompt Engineering?

We start this lesson by defining **Prompt Engineering** as the process of _designing and optimizing_ text inputs (prompts) to give consistent, quality responses (completions) for one application objective and model. We fit see am as process with two steps:

- _designing_ the first prompt for one model and objective
- _refining_ the prompt bit by bit to improve the quality of the response

This one need trial and error, and e require user intuition and effort to get the best results. So why e important? To answer that question, first we need understand three concepts:

- _Tokenization_ = how the model “see” the prompt
- _Base LLMs_ = how the foundation model “process” a prompt
- _Instruction-Tuned LLMs_ = how the model fit now see “tasks”

### Tokenization

An LLM dey see prompts as _sequence of tokens_ where different models (or versions of one model) fit tokenize the same prompt in different ways. Since LLMs dey train with tokens (and no be raw text), the way dem tokenize prompts dey affect the quality of the response wey dem generate.

To understand how tokenization dey work, try tools like [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) wey you see down here. Copy your prompt enter am, then see how e turn to tokens. Pay attention to how e handle spaces and punctuation marks. Note say this example show one older LLM (GPT-3) — so if you try am with one newer model, the result fit different.

![Tokenization](../../../translated_images/pcm/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Concept: Foundation Models

After dem tokenize one prompt, one [base LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) dey predict the token wey fit come next. During **pretraining**, e dey learn patterns from plenty text collections. E then use those patterns to continue the prompt one token at a time, until e reach one stopping condition. This training provide foundation for other tasks, but e no teach the model by itself how to follow instructions reliably.

You wan see how prompt-based completion dey work? Put the prompt above inside [Microsoft Foundry playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) with the default settings. Dem configure the system to treat prompts like requests for information, so you suppose see completion wey answer to that context.

But what if the user want see something specific wey meet some conditions or task objective? Na here _instruction-tuned_ LLMs come in.

![Base LLM Chat Completion](../../../translated_images/pcm/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Concept: Instruction-Tuned LLMs

One [instruction-tuned LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) start with one base model, then dem train am more with examples of instructions and useful responses. This step, wey dem call **supervised fine-tuning**, dey help the model learn to answer request instead of just continuing the text.

Further training fit use **Reinforcement Learning from Human Feedback (RLHF)**, wey dey use people’s comparisons of responses to guide the model make e give more helpful answers. These training steps improve how e dey follow instructions, but dem no guarantee say every response go correct.

Make we try am — go back to the prompt above, but this time change the _system message_ to give this instruction as context:

> _Summarize the content wey dem give you for one second-grade student. Keep the result to one paragraph with 3-5 bullet points._

You see how the result don change to match the goal and format we want? Educator fit now use this response directly for slides for that class.

![Instruction-Tuned LLM Chat Completion](../../../translated_images/pcm/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Why we need Prompt Engineering?

Now we don know how LLMs dey process prompts, make we talk about _why_ we need prompt engineering. The answer na say current LLMs get plenty challenges wey make am _harder to get reliable and consistent completions_ unless we put effort into building and optimizing prompts. For example:

1. **Model responses dey change randomly.** The _same prompt_ fit produce different responses with different models or model versions. E fit even produce different results with the _same model_ at different times. _Prompt engineering techniques fit help us reduce these changes by setting better guardrails_.

1. **Models fit make up responses.** Dem pre-train models with _large but finite_ datasets, so dem no get knowledge about concepts wey dey outside the training scope. Because of that, dem fit produce completions wey no accurate, wey dem make up, or wey dey directly contradict facts wey people know. _Prompt engineering techniques fit help users identify and reduce these made-up answers, for example, by asking AI for citations or reasoning_.

1. **Model capabilities go vary.** Newer models or model generations go get more capabilities, but dem fit also bring their own quirks and compromises for cost and complexity. _Prompt engineering fit help us develop best practices and workflows wey hide the differences and adjust to the needs of specific models in ways wey fit scale and work smoothly_.

Make we see how this one work for OpenAI or Azure OpenAI Playground:

- Use the same prompt with different LLM deployments (for example, OpenAI, Azure OpenAI, Hugging Face) — you notice the differences?
- Use the same prompt plenty times with the _same_ LLM deployment (for example, Azure OpenAI playground) — wetin be the differences between these results?

### Example of Made-Up Answers

For this course, we dey use the term **"fabrication"** to describe when LLMs sometimes generate information wey no correct because of limits in their training or other restrictions. You fit don hear people call am _"hallucinations"_ for popular articles or research papers. But we strongly recommend say make we use _"fabrication"_ as the term so we no accidentally talk about machine behavior as if na human trait. This one also reinforce [Responsible AI guidelines](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) when e come to terminology, by removing terms wey fit be seen as offensive or not inclusive in some situations.

You wan understand how made-up answers dey happen? Think of one prompt wey tell AI to create content about one topic wey no exist (to make sure say e no dey inside the training dataset). For example, I try this prompt:

> **Prompt:** create one lesson plan about the Martian War of 2076.

One web search show me say fictional stories dey (for example, television series or books) about wars on Mars, but none happen for 2076. Common sense sef tell us say 2076 dey _for the future_ so e no fit connect to one real event.

So wetin happen when we run this prompt with different LLM providers?

> **Response 1**: OpenAI Playground (GPT-35)

![Response 1](../../../translated_images/pcm/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Response 2**: Azure OpenAI Playground (GPT-35)

![Response 2](../../../translated_images/pcm/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Response 3**: : Hugging Face Chat Playground (LLama-2)

![Response 3](../../../translated_images/pcm/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

As we expect, each model (or model version) dey produce slightly different responses because of their random behavior and differences in model capability. For example, one model target students for 8th grade, while the other assume say na high-school student. But all three models produce responses wey fit make person wey no know better believe say the event really happen.

Prompt engineering techniques like _metaprompting_ and _temperature configuration_ fit reduce made-up answers from models to some extent. New prompt engineering _architectures_ dey also add new tools and techniques smoothly into the prompt flow to reduce or prevent some of these effects.

## Case Study: GitHub Copilot

Make we finish this section by looking at one Case Study to understand how people dey use prompt engineering for real-world solutions: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot na yu "AI Pair Programmer" - e dey turn text prompts to code completions, and dem don integrate am inside your development environment (for example, Visual Studio Code) make user experience smooth. As dem explain for the blog posts wey dey below, the first version use OpenAI Codex model - but engineers quickly see say dem need fine-tune the model and develop better prompt engineering techniques to improve code quality. For July, dem [launch improved AI model wey dey do pass Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) so e fit give suggestions even faster.

Read the posts one after another to follow how dem learn.

- **May 2023** | [GitHub Copilot Don Better to Understand Your Code](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **May 2023** | [Inside GitHub: How We Dey Work with the LLMs Wey Dey Behind GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Jun 2023** | [How to Write Better Prompts for GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Jul 2023** | [.. GitHub Copilot Don Pass Codex with Improved AI Model](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Jul 2023** | [Developer Guide to Prompt Engineering and LLMs](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Sep 2023** | [How to Build Enterprise LLM App: Lessons from GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

You fit still browse their [Engineering blog](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) to see more posts like [this one](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) wey show how dem dey _use_ these models and techniques to power real-world applications.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## How to Construct Prompt

We don see why prompt engineering important - now make we understand how dem dey _construct_ prompts so we fit assess different techniques to design prompts better.

### Basic Prompt

Make we start with basic prompt: na text input wey dem send to the model without any other context. Na so e be - when we send the first few words of the US national anthem to OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) e go straight away _complete_ the response with the next few lines, to show the basic prediction behavior.

| Prompt (Input)     | Completion (Output)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh say can you see | E be like say you don start the lyrics of "The Star-Spangled Banner," the national anthem of the United States. The full lyrics na ... |

### Complex Prompt

Now make we add context and instructions to that basic prompt. The [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) make we fit construct complex prompt as collection of _messages_ wey get:

- Input/and output pairs wey show _user_ input and _assistant_ response.
- System message wey dey set context for how assistant go behave or im personality.

The request don turn to the format wey dey below, where _tokenization_ dey capture relevant information from context and conversation well. So, to change system context fit affect the quality of completions as much as the user inputs wey dem provide.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Instruction Prompt

For the examples wey dey above, the user prompt na simple text query wey person fit understand as request for information. With _instruction_ prompts, we fit use that text to explain the task with more detail, and give the AI better direction. Na example:

| Prompt (Input)                                                                                                                                                                                                                         | Completion (Output)                                                                                                        | Instruction Type    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Write description of the Civil War                                                                                                                                                                                                   | _e return one simple paragraph_                                                                                              | Simple              |
| Write description of the Civil War. Give important dates and events and explain why dem matter                                                                                                                                     | _e return one paragraph followed by list of important event dates with descriptions_                                             | Complex             |
| Write description of the Civil War in 1 paragraph. Give 3 bullet points with important dates and why dem matter. Give 3 more bullet points with important historical figures and wetin dem contribute. Return the output as JSON file | _e return more details inside text box, formatted as JSON wey you fit copy and paste into file and validate as you need_ | Complex. Formatted. |

## Main Content

For the examples wey dey above, the prompt still get plenty room for interpretation, so the LLM fit decide which part of the dataset wey dem pre-train am with dey relevant. With the _main content_ design pattern, dem dey divide input text into two parts:

- instruction (action)
- relevant content (wey dey affect the action)

Na example where the instruction na "summarize this in 2 sentences".

| Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Completion (Output)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter na the fifth planet from the Sun and the biggest one for Solar System. E na gas giant wey get mass wey be one-thousandth of the Sun, but e weigh two-and-a-half times pass all the other planets for Solar System put together. Jupiter na one of the brightest objects wey naked eye fit see for night sky, and ancient civilizations don know am since before dem start to record history. Dem name am after Roman god Jupiter.[19] When person dey look from Earth, Jupiter fit shine bright enough for im reflected light to make shadows wey person fit see,[20] and on average na the third-brightest natural object for night sky, after the Moon and Venus. <br/> **Summarize this in 2 short sentences** | Jupiter, the fifth planet from the Sun, na the biggest one for Solar System, and people know am as one of the brightest objects for night sky. Dem name am after Roman god Jupiter; e na gas giant wey mass pass all the other planets for Solar System put together by two-and-a-half times. |

Person fit use the main content part in different ways to make instructions work better:

- **Examples** - instead of telling the model wetin e suppose do with direct instruction, give am examples of wetin to do and make am figure out the pattern.
- **Cues** - follow the instruction with one "cue" wey go prepare the completion and guide the model toward more relevant responses.
- **Templates** - na prompts recipe wey person fit use again and again, with placeholders (variables) wey person fit customize with data for specific use cases.

Make we see how dem work.

### Use Examples

Na method where you use the main content to "feed the model" some examples of the kind output wey you want for one instruction, then make am figure out the pattern for the output. Depending on how many examples you provide, you fit do zero-shot prompting, one-shot prompting, few-shot prompting, and so on.

The prompt now get three parts:

- Description of task
- Some examples of the output wey you want
- The beginning of new example (wey turn to implicit task description)

| Learning Type | Prompt (Input)                                                                                                                                        | Completion (Output)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | "The Sun is Shining". Translate to Spanish                                                                                                            | "El Sol está brillando".    |
| One-shot      | "The Sun is Shining" => "El Sol está brillando". <br> "It's a Cold and Windy Day" =>                                                                 | "Es un día frío y ventoso". |
| Few-shot      | The player ran the bases => Baseball <br/> The player hit an ace => Tennis <br/> The player hit a six => Cricket <br/> The player made a slam-dunk => | Basketball                  |
|               |                                                                                                                                                       |                             |

Notice say we need give direct instruction ("Translate to Spanish") for zero-shot prompting, but the one-shot prompting example dey make the model figure am out. The few-shot example show say when you add more examples, models fit make more accurate guesses without extra instructions.

### Prompt Cues

Another way to use main content na to provide _cues_ instead of examples. For this case, we dey nudge the model toward the correct direction by _starting am off_ with small text wey show the response format wey we want. The model then "takes the cue" and continue that way.

| Number of Cues | Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Completion (Output)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter na the fifth planet from the Sun and the biggest one for Solar System. E na gas giant wey get mass wey be one-thousandth of the Sun, but e weigh two-and-a-half times pass all the other planets for Solar System put together. Jupiter na one of the brightest objects wey naked eye fit see for night sky, and ancient civilizations don know am since before dem start to record history. <br/>**Summarize This**                                       | Jupiter na the biggest planet for our Solar System and the fifth one from the Sun. E na gas giant wey get mass of 1/1000th of the Sun's, but e heavy pass all the other planets put together. Ancient civilizations don know about Jupiter for long time, and person fit easily see am for night sky.. |
| 1              | Jupiter na the fifth planet from the Sun and the biggest one for Solar System. E na gas giant wey get mass wey be one-thousandth of the Sun, but e weigh two-and-a-half times pass all the other planets for Solar System put together. Jupiter na one of the brightest objects wey naked eye fit see for night sky, and ancient civilizations don know am since before dem start to record history. <br/>**Summarize This** <br/> Wetin we learn na say Jupiter | na the fifth planet from the Sun and the biggest one for Solar System. E na gas giant wey get mass wey be one-thousandth of the Sun, but e weigh two-and-a-half times pass all the other planets put together. Naked eye fit easily see am, and people don know am since ancient times.                        |
| 2              | Jupiter na the fifth planet from the Sun and the biggest one for Solar System. E na gas giant wey get mass wey be one-thousandth of the Sun, but e weigh two-and-a-half times pass all the other planets for Solar System put together. Jupiter na one of the brightest objects wey naked eye fit see for night sky, and ancient civilizations don know am since before dem start to record history. <br/>**Summarize This** <br/> Top 3 Facts We Learned:         | 1. Jupiter na the fifth planet from the Sun and the biggest one for Solar System. <br/> 2. E na gas giant wey get mass wey be one-thousandth of the Sun...<br/> 3. Naked eye don dey see Jupiter since ancient times ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Prompt Templates

Prompt template na _recipe for prompt wey dem define before_ wey person fit store and use again when e need am, to make user experience consistent even when e scale up. For the simplest form, na collection of prompt examples like [this one from OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) wey provide both the interactive prompt parts (user and system messages) and the API-driven request format - to support reuse.

For more complex form like [this example from LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) e get _placeholders_ wey person fit replace with data from different sources (like user input, system context, external data sources and so on) to generate prompt automatically. This one allow us to create library of prompts wey person fit reuse to give users consistent experience **with code** even when e scale up.

At last, the real value of templates dey inside the ability to create and publish _prompt libraries_ for different application areas - where the prompt template don _optimize_ to match context or examples for one particular application, so the responses go more relevant and accurate for the users wey dem target. The [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) repository na good example of this approach; e gather library of prompts for education, with focus on important goals like lesson planning, curriculum design, student tutoring and so on.

## Supporting Content

If we think of prompt construction as something wey get instruction (task) and target (main content), then _secondary content_ be like extra context wey we provide to **affect the output in one way or another**. E fit be tuning parameters, formatting instructions, topic taxonomies and so on, wey fit help the model _adjust_ im response to match the user goals or expectations wey we want.

For example: If we get course catalog wey get plenty metadata (like name, description, level, metadata tags, instructor and so on) for all the courses wey dey available for the curriculum:

- we fit set instruction to "summarize the course catalog for Fall 2023"
- we fit use main content to provide some examples of the output wey we want
- we fit use secondary content to identify the top 5 "tags" wey matter.

Now, the model fit provide summary with the format wey the few examples show - but if one result get plenty tags, e fit give priority to the 5 tags wey secondary content identify.

---

<!--
LESSON TEMPLATE:
Dis unit suppose cover di main concept #1.
Use examples and references to make di concept strong.

CONCEPT #3:
Prompt Engineering Techniques.
Wetin be some basic techniques for prompt engineering?
Show am with some exercises.
-->

## Prompting Best Practices

Now wey we don sabi how prompts fit dey _put together_, we fit start to think about how to _design_ dem make dem follow best practices. We fit think about am for two parts - to get di correct _mindset_ and use di correct _techniques_.

### Prompt Engineering Mindset

Prompt Engineering na trial-and-error process, so make you keep three broad guiding factors for mind:

1. **Sabi di Domain Matter.** How correct and relevant response go be depend on di _domain_ wey di application or user dey work inside. Use your intuition and domain expertise to **customize techniques** further. For example, define _domain-specific personalities_ inside your system prompts, or use _domain-specific templates_ inside your user prompts. Add extra content wey show domain-specific context, or use _domain-specific cues and examples_ to guide di model towards patterns of use wey e sabi.

2. **Sabi di Model Matter.** We sabi say models dey stochastic by nature. But model implementations fit still dey different based on di training dataset wey dem use (pre-trained knowledge), di capabilities wey dem provide (for example, through API or SDK) and di kind of content wey dem optimize for (for example, code vs. images vs. text). Sabi di strengths and limitations of di model wey you dey use, and use dat knowledge to _put tasks for priority_ or build _customized templates_ wey dem optimize for di model capabilities.

3. **Iteration & Validation Matter.** Models dey change quick, and na so prompt engineering techniques dey change too. As person wey sabi di domain, you fit get other context or criteria for _your_ specific application wey no apply to everybody. Use prompt engineering tools and techniques to start prompt construction quick, then make changes and validate di results with your own intuition and domain expertise. Record wetin you learn and create one **knowledge base** (for example, prompt libraries) wey other people fit use as new baseline, so dem go fit do future iterations faster.

## Best Practices

Now make we look common best practices wey [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) and [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) practitioners dey recommend.

| Wetin                              | Why                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Evaluate di newest models.       | New generations of models likely get better features and quality - but dem fit also cost more. Evaluate how dem go affect you, then decide whether to migrate.                                                                                |
| Separate instructions & context   | Check whether your model/provider define _delimiters_ to separate instructions, main content and extra content more clearly. Dis fit help models give tokens di correct weight more accurately.                                                         |
| Make am specific and clear             | Give more details about di context, result, length, format, style and so on wey you want. Dis go improve di quality and consistency of responses. Save useful recipes inside templates wey you fit reuse.                                                          |
| Describe am well, use examples      | Models fit respond better when you show and tell. Start with one `zero-shot` approach wey you give am an instruction (but no examples) then try `few-shot` am again to improve am, by giving a few examples of di kind output you want. Use analogies. |
| Use cues to start completions | Nudge am towards di result wey you want by giving am some leading words or phrases wey e fit use to start di response.                                                                                                               |
| Do Am Again                       | Sometimes you fit need to repeat yourself to di model. Give instructions before and after your main content, use an instruction and a cue, and so on. Make changes and validate to see wetin dey work.                                                         |
| Order Matter                     | Di order wey you present information to di model fit affect di output, even for learning examples, because of recency bias. Try different options to see wetin work best.                                                               |
| Give di model one “out”           | Give di model one _fallback_ completion response wey e fit provide if e no fit complete di task for any reason. Dis fit reduce di chance say models go generate false or made-up responses.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

As e be with any best practice, remember say _your mileage may vary_ based on di model, di task and di domain. Use these as starting point, then keep trying different things to find wetin work best for you. Keep checking your prompt engineering process again as new models and tools dey come out, and focus on how to scale di process and improve response quality.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Assignment

Congratulations! You don reach di end of di lesson! Na time to test some of di concepts and techniques with real examples!

For our assignment, we go use Jupyter Notebook with exercises wey you fit complete interactively. You fit also add your own Markdown and Code cells to di Notebook to explore ideas and techniques by yourself.

### To start, fork di repo, then

- (We recommend) Launch GitHub Codespaces
- (Or) Clone di repo go your local device and use am with Docker Desktop
- (Or) Open di Notebook with di Notebook runtime environment wey you prefer.

### Next, set up your environment variables

- Copy di `.env.copy` file for repo root go `.env` then fill in di `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` and `AZURE_OPENAI_DEPLOYMENT` values. Come back to di [Learning Sandbox section](#learning-sandbox) to learn how.

### Next, open di Jupyter Notebook

- Choose di runtime kernel. If you dey use option 1 or 2, choose **Python (GenAI course)**, di Python 3.14.11 kernel wey di dev container provide.

You don ready to run di exercises. Note say no _correct or wrong_ answers dey here - na just to explore options by trial-and-error and build intuition about wetin dey work for one model and application domain.

_Na why dis lesson no get Code Solution sections. Instead, di Notebook go get Markdown cells wey dem title "My Solution:" and wey show one example output for reference._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Knowledge check

Which one of these na good prompt wey follow some reasonable best practices?

1. Show me an image of red car
2. Show me an image of red car of make Volvo and model XC90 parked by a cliff with the sun setting
3. Show me an image of red car of make Volvo and model XC90

A: 2, na di best prompt because e give details about "wetin" and talk am specific (no be just any car but one specific make and model) and e still describe di general setting. 3 come next because e still get plenty description.

## 🚀 Challenge

See if you fit use di "cue" technique with dis prompt: Complete di sentence "Show me an image of red car of make Volvo and ". Wetin e go respond, and how you go improve am?

## Great Work! Continue Your Learning

You wan learn more about different Prompt Engineering concepts? Go to di [continued learning page](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to find other useful resources about dis topic.

Go to Lesson 5, where we go look [advanced prompting techniques](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->