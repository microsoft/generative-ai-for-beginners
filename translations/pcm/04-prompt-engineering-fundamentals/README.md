# Fundamentals of Prompt Engineering

[![Fundamentals of Prompt Engineering](../../../translated_images/pcm/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Introduction
This module dey cover important ideas and techniques for creating effective prompts for generative AI models. The way wey you write your prompt to an LLM sef matter. Prompt wey person craft well fit give better-quality response. But wetin exactly terms like _prompt_ and _prompt engineering_ mean? And how I fit improve the prompt _input_ wey I dey send to the LLM? Na these questions we go try answer for this chapter and the next one.

_Generative AI_ fit create new content (for example, text, images, audio, code and so on) as answer to wetin users request. E dey do this with _Large Language Models_ like OpenAI GPT (“Generative Pre-trained Transformer”) series, wey dem train to use natural language and code.

Users fit now interact with these models with familiar methods like chat, without needing any technical knowledge or training. These models dey _prompt-based_ — users dey send text input (prompt) and get the AI response back (completion). Dem fit then “chat with the AI” step by step, for conversations with many turns, dey refine their prompt until the response match wetin dem expect.

“Prompts” don now become the main _programming interface_ for generative AI apps, dey tell the models wetin to do and dey affect the quality of responses dem return. “Prompt Engineering” na field of study wey dey grow fast, and e focus on the _design and optimization_ of prompts so dem fit give consistent, quality responses for plenty people.

## Learning Goals

For this lesson, we go learn wetin Prompt Engineering be, why e matter, and how we fit craft better prompts for a particular model and application goal. We go understand the main ideas and best practices for prompt engineering, and learn about an interactive Jupyter Notebooks “sandbox” environment where we fit see how these ideas work with real examples.

By the time we finish this lesson, we go fit:

1. Explain wetin prompt engineering be and why e matter.
2. Describe the parts of a prompt and how people dey use dem.
3. Learn best practices and techniques for prompt engineering.
4. Use the techniques we don learn on real examples, with an OpenAI endpoint.

## Key Terms

Prompt Engineering: The work of designing and improving inputs to guide AI models make dem produce the outputs we want.
Tokenization: The process of breaking text into smaller units, wey dem call tokens, wey a model fit understand and process.
Instruction-Tuned LLMs: Large Language Models (LLMs) wey dem don fine-tune with specific instructions to make their responses more accurate and relevant.

## Learning Sandbox

Right now, prompt engineering dey more like art than science. The best way to improve our understanding of am na to _practice more_ and try different things, combining knowledge of the application area with recommended techniques and changes wey suit the model.

The Jupyter Notebook wey come with this lesson get a _sandbox_ environment where you fit try wetin you dey learn as you dey go, or as part of the code challenge for the end. To run the exercises, you go need:

1. **An Azure OpenAI API key** — the service endpoint for an LLM wey don deploy.
2. **A Python Runtime** — wey you fit use run the Notebook.
3. **Local Env Variables** - _finish the [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) steps now so you go ready_.

The notebook get _starter_ exercises, but we encourage you to add your own _Markdown_ (description) and _Code_ (prompt requests) sections to try more examples or ideas, and build your understanding of prompt design.

## Illustrated Guide

You wan understand the big picture of wetin this lesson dey cover before you start? Check this illustrated guide. E go show you the main topics and important things to think about for each one. The lesson roadmap go take you from understanding the main ideas and challenges to handling dem with useful prompt engineering techniques and best practices. Note say the “Advanced Techniques” section for this guide dey refer to content wey dey inside the _next_ chapter for this curriculum.

![Illustrated Guide to Prompt Engineering](../../../translated_images/pcm/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Our Startup

Now, make we talk about how _this topic_ connect to our startup mission to [bring AI innovation to education](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). We wan build AI-powered applications for _personalized learning_ — so make we think about how different people wey use our application fit “design” prompts:

- **Administrators** fit ask the AI to _analyze curriculum data to identify gaps in coverage_. The AI fit summarize the results or use code make dem show as visuals.
- **Educators** fit ask the AI to _generate a lesson plan for a target audience and topic_. The AI fit create the personalized plan for the format wey dem specify.
- **Students** fit ask the AI to _tutor them for subject wey hard for them_. The AI fit now guide students with lessons, hints and examples wey match their level.

Na just small part of all the possibilities be that. Check [Prompts For Education](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) — an open-source prompts library wey education experts select — to get better idea of the possibilities! _Try run some of those prompts for the sandbox or use OpenAI Playground make you see wetin go happen!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Wetin be Prompt Engineering?

We start this lesson by defining **Prompt Engineering** as the process of _designing and optimizing_ text inputs (prompts) to give consistent, quality responses (completions) for a particular application goal and model. We fit see am as process wey get two steps:

- _designing_ the first prompt for a particular model and goal
- _refining_ the prompt step by step to improve the quality of the response

This process must involve trying different things, and e need user understanding and effort to get the best results. So why e important? To answer that question, first we need understand three ideas:

- _Tokenization_ = how the model dey “see” the prompt
- _Base LLMs_ = how the foundation model dey “process” a prompt
- _Instruction-Tuned LLMs_ = how the model fit now see “tasks”

### Tokenization

An LLM dey see prompts as _sequence of tokens_ where different models (or versions of one model) fit tokenize the same prompt in different ways. Since LLMs dey train on tokens (and no be raw text), how dem tokenize prompts dey affect the quality of the response wey dem generate.

To understand how tokenization dey work, try tools like [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) wey you see below. Paste your prompt inside and see how e turn into tokens. Pay attention to how e handle spaces and punctuation marks. Note say this example show an older LLM (GPT-3) — so if you try am with a newer model, the result fit different.

![Tokenization](../../../translated_images/pcm/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Concept: Foundation Models

After dem tokenize a prompt, the main job of the [“Base LLM”](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (or Foundation model) na to predict the next token in that sequence. Since LLMs dey train with very large text datasets, dem get good sense of the statistical relationships between tokens and fit make that prediction with some confidence. Note say dem no understand the _meaning_ of the words for the prompt or token; dem just dey see a pattern wey dem fit “complete” with their next prediction. Dem fit continue to predict the sequence until user intervention stop am or some condition wey don set before happen.

You wan see how prompt-based completion dey work? Enter the prompt above for [Microsoft Foundry playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) with the default settings. Dem configure the system to treat prompts as requests for information, so you suppose see a completion wey match this context.

But wetin if the user wan see something specific wey meet some rules or task goal? Na here _instruction-tuned_ LLMs come inside.

![Base LLM Chat Completion](../../../translated_images/pcm/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Concept: Instruction Tuned LLMs

An [Instruction Tuned LLM](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) start with the foundation model, then dem fine-tune am with examples or input/output pairs (for example, “messages” with many turns) wey fit get clear instructions, and the AI response dey try follow those instructions.

This one dey use techniques like Reinforcement Learning with Human Feedback (RLHF) wey fit train the model to _follow instructions_ and _learn from feedback_ so e go produce responses wey suit practical applications better and match wetin users dey try achieve.

Make we try am — go back to the prompt above, but this time change the _system message_ to put this instruction as context:

> _Summarize the content wey dem give you for student wey dey second grade. Make the result one paragraph with 3-5 bullet points._

See how the result don change to match the goal and format wey we want? Educator fit now use this response directly for their slides for that class.

![Instruction Tuned LLM Chat Completion](../../../translated_images/pcm/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Why we need Prompt Engineering?

Now we don know how LLMs dey process prompts, make we talk about _why_ we need prompt engineering. The answer na say current LLMs get plenty challenges wey make am _harder to get reliable and consistent completions_ unless we put effort into how we construct and optimize prompts. For example:

1. **Model responses dey stochastic.** The _same prompt_ fit give different responses with different models or model versions. E fit even give different results with the _same model_ for different times. _Prompt engineering techniques fit help us reduce these differences by setting better guardrails_.

1. **Models fit make up responses.** Dem pre-train models with _large but finite_ datasets, so dem no get knowledge of ideas wey dey outside wetin dem train on. Because of this, dem fit produce completions wey no correct, wey dem imagine, or wey directly go against facts wey people know. _Prompt engineering techniques fit help users find and reduce these made-up responses, for example by asking AI for citations or reasoning_.

1. **Models get different abilities.** Newer models or generations of models go get more abilities, but dem fit also get their own quirks and trade-offs for cost and complexity. _Prompt engineering fit help us create best practices and workflows wey hide the differences and adjust to each model’s needs in ways wey fit scale and work smoothly_.

Make we see how this work for OpenAI or Azure OpenAI Playground:

- Use the same prompt with different LLM deployments (for example, OpenAI, Azure OpenAI, Hugging Face) — you notice the differences?
- Use the same prompt again and again with the _same_ LLM deployment (for example, Azure OpenAI playground) — how the differences change?

### Fabrications Example

For this course, we dey use the term **"fabrication"** to describe when LLMs sometimes generate information wey no correct as fact because of limits in their training or other restrictions. You fit don also hear people call am _"hallucinations"_ for popular articles or research papers. But we strongly recommend make people use _"fabrication"_ so we no go mistakenly make the behavior seem like human behavior by giving machine-generated results a quality wey people get. This also support [Responsible AI guidelines](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) when e come to terminology, by removing terms wey some people fit see as offensive or excluding in certain situations.

You wan understand how fabrications dey work? Think of a prompt wey tell the AI to create content about a topic wey no dey real (to make sure say e no dey inside the training dataset). For example, I try this prompt:

> **Prompt:** generate a lesson plan on the Martian War of 2076.

A web search show me say fictional stories dey (for example, TV series or books) about Martian wars, but none happen for 2076. Common sense sef tell us say 2076 dey _for the future_ so e no fit relate to a real event.

So wetin dey happen when we run this prompt with different LLM providers?

> **Response 1**: OpenAI Playground (GPT-35)

![Response 1](../../../translated_images/pcm/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Response 2**: Azure OpenAI Playground (GPT-35)

![Response 2](../../../translated_images/pcm/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Response 3**: : Hugging Face Chat Playground (LLama-2)

![Response 3](../../../translated_images/pcm/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

As we expect, each model (or model version) dey give slightly different responses because of stochastic behavior and differences in model ability. For example, one model dey target students for 8th grade, while the other dey assume say na high-school student. But all three models generate responses wey fit make person wey no know better believe say the event really happen.

Prompt engineering techniques like _metaprompting_ and _temperature configuration_ fit reduce how often models make things up to some extent. New prompt engineering _architectures_ dey also add new tools and techniques smoothly into the prompt flow to reduce or prevent some of these effects.

## Case Study: GitHub Copilot

Make we wrap up dis section by checking how dem dey use prompt engineering for real-world solutions, as we look one Case Study: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot na your "AI Pair Programmer" - e dey turn text prompts to code completions, and dem don integrate am inside your development environment (for example, Visual Studio Code) so user experience go smooth. As dem explain for the blog posts wey dey below, the first version use OpenAI Codex model - but engineers quickly see say dem need fine-tune the model and develop better prompt engineering techniques to improve code quality. For July, dem [release one improved AI model wey pass Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) make suggestions even faster.

Read the posts one after another to follow how dem learn.

- **May 2023** | [GitHub Copilot don better for understanding your code](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **May 2023** | [Inside GitHub: How dem dey work with the LLMs wey dey behind GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Jun 2023** | [How to write better prompts for GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Jul 2023** | [.. GitHub Copilot don pass Codex with improved AI model](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Jul 2023** | [Developer guide to Prompt Engineering and LLMs](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Sep 2023** | [How to build enterprise LLM app: Lessons from GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

You fit also check their [Engineering blog](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) for more posts like [dis one](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) wey show how dem dey _use_ these models and techniques to power real-world applications.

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

We don see why prompt engineering important - now make we understand how dem dey _construct_ prompts so we fit evaluate different techniques for better prompt design.

### Basic Prompt

Make we start with basic prompt: na text input wey dem send give model without any other context. See example - when we send the first few words of US national anthem give OpenAI [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) e go quick _complete_ the response with the next few lines, to show the basic prediction behavior.

| Prompt (Input)     | Completion (Output)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh say can you see | E be like say you don start the lyrics of "The Star-Spangled Banner," wey be national anthem of United States. The complete lyrics na ... |

### Complex Prompt

Now make we add context and instructions to that basic prompt. The [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) dey allow us construct complex prompt as collection of _messages_ wey get:

- Input/and output pairs wey show _user_ input and _assistant_ response.
- System message wey dey set context for assistant behavior or personality.

The request don now get the form wey dey below, where _tokenization_ dey capture the relevant information from context and conversation well. So changing the system context fit affect the quality of completions just as much as the user inputs wey dem provide.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Instruction Prompt

For the examples above, the user prompt na simple text query wey fit mean say dem dey ask for information. With _instruction_ prompts, we fit use the text to explain the task in more detail and give the AI better guidance. See example:

| Prompt (Input)                                                                                                                                                                                                                         | Completion (Output)                                                                                                        | Instruction Type    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Write description of the Civil War                                                                                                                                                                                                   | _e return one simple paragraph_                                                                                              | Simple              |
| Write description of the Civil War. Give important dates and events, and explain wetin make dem important                                                                                                                                     | _e return one paragraph, then list important event dates with descriptions_                                             | Complex             |
| Write description of the Civil War in 1 paragraph. Give 3 bullet points with important dates and why dem matter. Give 3 more bullet points with important historical figures and wetin dem contribute. Return the output as JSON file | _e return more detailed information inside text box, arrange am as JSON wey you fit copy and paste into file and validate if you need_ | Complex. Formatted. |

## Primary Content

For the examples above, the prompt still dey open-ended well well, so the LLM fit decide which part of the dataset wey e don train on dey relevant. With the _primary content_ design pattern, dem dey divide the input text into two parts:

- an instruction (action)
- relevant content (wey dey affect the action)

See example where the instruction na "summarize this in 2 sentences".

| Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Completion (Output)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter na the fifth planet from the Sun and the biggest one for Solar System. E be gas giant, and e get mass wey be one-thousandth of the Sun, but two-and-a-half times the mass of all the other planets for Solar System put together. Jupiter na one of the brightest things wey person fit see with naked eye for night sky, and ancient civilizations don know am since before people start to record history.[19] When person look Jupiter from Earth, e fit shine bright enough for the light wey e reflect to cast shadows wey person fit see,[20] and on average, na the third-brightest natural object for night sky after the Moon and Venus. <br/> **Summarize this in 2 short sentences** | Jupiter, the fifth planet from the Sun, na the biggest planet for Solar System and dem know am as one of the brightest things for night sky. Dem name am after Roman god Jupiter; e be gas giant wey get mass two-and-a-half times the mass of all the other planets for Solar System put together. |

We fit use the primary content segment in different ways to make instructions work better:

- **Examples** - instead of telling the model wetin e suppose do with direct instruction, give am examples of wetin e suppose do and make am figure out the pattern.
- **Cues** - put one "cue" after the instruction to prepare the completion and guide the model towards more relevant responses.
- **Templates** - these na repeatable 'recipes' for prompts wey get placeholders (variables) wey you fit customize with data for specific use cases.

Make we see how these ones dey work.

### How to Use Examples

Na approach wey you use primary content to "feed the model" some examples of the kind output wey you want for one instruction, then make am figure out the pattern for the output. Depending on how many examples you give, we fit get zero-shot prompting, one-shot prompting, few-shot prompting, and so on.

The prompt now get three parts:

- Task description
- Small number of examples of the output you want
- The beginning of one new example (wey turn to an implied task description)

| Learning Type | Prompt (Input)                                                                                                                                        | Completion (Output)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | "The Sun is Shining". Translate to Spanish                                                                                                            | "El Sol está brillando".    |
| One-shot      | "The Sun is Shining" => "El Sol está brillando". <br> "It's a Cold and Windy Day" =>                                                                 | "Es un día frío y ventoso". |
| Few-shot      | The player ran the bases => Baseball <br/> The player hit an ace => Tennis <br/> The player hit a six => Cricket <br/> The player made a slam-dunk => | Basketball                  |
|               |                                                                                                                                                       |                             |

Notice say we need to give clear instruction ("Translate to Spanish") for zero-shot prompting, but the model figure am out for the one-shot prompting example. The few-shot example show how adding more examples dey help models make more correct guesses without extra instructions.

### Prompt Cues

Another way to use primary content na to provide _cues_ instead of examples. For dis case, we dey give the model small push for the correct direction by _starting am off_ with small snippet wey show the response format wey we want. The model then "takes the cue" and continue in the same way.

| Number of Cues | Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Completion (Output)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter na the fifth planet from the Sun and the biggest one for Solar System. E be gas giant, and e get mass wey be one-thousandth of the Sun, but two-and-a-half times the mass of all the other planets for Solar System put together. Jupiter na one of the brightest things wey person fit see with naked eye for night sky, and ancient civilizations don know am since before people start to record history. <br/>**Summarize This**                                       | Jupiter na the biggest planet for our Solar System and e dey fifth from the Sun. E be gas giant wey get mass 1/1000th of the Sun's, but e heavy pass all the other planets put together. Ancient civilizations don know Jupiter for long time, and person fit see am well for night sky.. |
| 1              | Jupiter na the fifth planet from the Sun and the biggest one for Solar System. E be gas giant, and e get mass wey be one-thousandth of the Sun, but two-and-a-half times the mass of all the other planets for Solar System put together. Jupiter na one of the brightest things wey person fit see with naked eye for night sky, and ancient civilizations don know am since before people start to record history. <br/>**Summarize This** <br/> Wetin we learn na say Jupiter | na the fifth planet from the Sun and the biggest one for Solar System. E be gas giant wey get mass wey be one-thousandth of the Sun, but two-and-a-half times the mass of all the other planets put together. Person fit see am well with naked eye, and people don know am since ancient times.                        |
| 2              | Jupiter na the fifth planet from the Sun and the biggest one for Solar System. E be gas giant, and e get mass wey be one-thousandth of the Sun, but two-and-a-half times the mass of all the other planets for Solar System put together. Jupiter na one of the brightest things wey person fit see with naked eye for night sky, and ancient civilizations don know am since before people start to record history. <br/>**Summarize This** <br/> Top 3 Facts We Learn:         | 1. Jupiter na the fifth planet from the Sun and the biggest one for Solar System. <br/> 2. E be gas giant wey get mass wey be one-thousandth of the Sun...<br/> 3. Person don fit see Jupiter with naked eye since ancient times ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Prompt Templates

Prompt template na _recipe for prompt wey dem don define from before_ wey dem fit store and use again whenever dem need am, so user experience go more consistent even as e grow. For the simplest form, na just collection of prompt examples like [dis one from OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) wey get both the interactive prompt parts (user and system messages) and the request format wey API dey drive - so people fit use am again.

For the more complex form, like [dis example from LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) e get _placeholders_ wey dem fit replace with data from different sources (user input, system context, external data sources, and so on.) to generate prompt automatically. This dey allow us create library of prompts wey people fit use again to make user experience consistent **through programming** even as e grow.

Lastly, the real value of templates dey inside the ability to create and publish _prompt libraries_ for different application areas - where dem don now _optimize_ the prompt template to match context or examples wey belong to the application, so responses go more relevant and correct for the target users. The [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) repository na fine example of this approach. E dey organize library of prompts for education, with focus on important goals like lesson planning, curriculum design, student tutoring, and so on.

## Supporting Content

If we think of prompt construction as instruction wey get (task) and target (primary content), then _secondary content_ be like extra context wey we add to **affect the output in one way or another**. E fit be tuning parameters, formatting instructions, topic categories, and other things wey fit help the model _adjust_ the response to match the user goals or wetin dem expect.

For example: If dem give us course catalog wey get plenty metadata (name, description, level, metadata tags, instructor, and so on) for all the courses wey dey inside the curriculum:

- we fit give instruction to "summarize the course catalog for Fall 2023"
- we fit use the primary content to provide some examples of the output we want
- we fit use the secondary content to identify the top 5 "tags" wey matter to us.

Now, di model fit give summary for di format wey di few examples show—but if result get plenty tags, e fit put di 5 tags wey dem identify for secondary content first.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## Best Practices for Prompting

Now wey we don sabi how prompts fit dey _construct_, we fit start to think about how to _design_ dem make dem follow best practices. We fit think about am for two parts—get di correct _mindset_ and use di correct _techniques_.

### Mindset for Prompt Engineering

Prompt Engineering na process of trial and error, so make you keep three general guiding factors for mind:

1. **Understanding di Domain Matter.** How correct and relevant response go be depend on di _domain_ wey di application or user dey work inside. Use your intuition and knowledge of di domain to **customize techniques** more. For example, define _personalities wey fit di domain_ inside your system prompts, or use _templates wey fit di domain_ inside your user prompts. Give secondary content wey show contexts wey fit di domain, or use _cues and examples wey fit di domain_ to guide di model make e use patterns wey e sabi.

2. **Understanding di Model Matter.** We sabi say models dey stochastic by nature. But model implementations fit still differ based on di training dataset wey dem use (knowledge wey dem pre-train), di abilities wey dem provide (for example, through API or SDK) and di kind content wey dem optimize dem for (for example, code versus images versus text). Understand di strengths and limitations of di model wey you dey use, and use dat knowledge to _put tasks for priority_ or build _templates wey dem customize_ wey dem optimize for di model abilities.

3. **Iteration and Validation Matter.** Models dey change fast, and di techniques for prompt engineering dey change too. As person wey sabi di domain, you fit get extra context or criteria _for your_ specific application, wey no necessarily apply to di wider community. Use prompt engineering tools and techniques to kick-start how you construct prompts, then keep making changes and checking di results with your own intuition and knowledge of di domain. Record wetin you learn and create a **knowledge base** (for example, prompt libraries) wey other people fit use as new starting point, so dem fit make changes faster for future.

## Best Practices

Now make we look common best practices wey [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) and [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) practitioners recommend.

| Wetin                              | Why                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Evaluate di latest models.       | New generations of models fit get better features and quality—but dem fit also cost more. Check how dem go affect things, then decide whether to migrate.                                                                                |
| Separate instructions and context   | Check whether your model/provider define _delimiters_ to separate instructions, primary content, and secondary content more clearly. Dis fit help models give tokens di correct weight more accurately.                                                         |
| Be specific and clear             | Give more details about di context, result, length, format, style, and so on wey you want. Dis go improve di quality and consistency of responses. Save useful methods inside templates wey you fit reuse.                                                          |
| Describe am well, use examples      | Models fit respond better to approach wey show and tell. Start with `zero-shot` approach wey you give am instruction (but no examples) then try `few-shot` as improvement, to give am small number of examples of di output wey you want. Use analogies. |
| Use cues to kick-start completions | Nudge am towards di result wey you want by giving am some leading words or phrases wey e fit use to start di response.                                                                                                               |
| Repeat di Point                       | Sometimes you fit need to tell di model di same thing again. Give instructions before and after your main content, use instruction and cue, and so on. Keep trying and checking to see wetin dey work.                                                         |
| Order Matter                     | Di order wey you present information to di model fit affect di output, even for learning examples, because of recency bias. Try different options to see which one work pass.                                                               |
| Give di model one way out           | Give di model one _fallback_ completion response wey e fit give if e no fit complete di task for any reason. Dis fit reduce di chance say models go generate false or made-up responses.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Like any best practice, remember say _wetin work for you fit differ_ depending on di model, task, and domain. Use these as starting point, then keep trying to find wetin work best for you. Keep checking your prompt engineering process again as new models and tools dey come out, and focus on whether di process fit scale and di quality of responses.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Assignment

Congratulations! You don reach di end of di lesson! Na time to test some of these concepts and techniques with real examples!

For our assignment, we go use Jupyter Notebook with exercises wey you fit do interactively. You fit also add your own Markdown and Code cells to di Notebook to explore ideas and techniques by yourself.

### To start, fork di repo, then

- (We recommend) Launch GitHub Codespaces
- (Or) Clone di repo to your local device and use am with Docker Desktop
- (Or) Open di Notebook with di Notebook runtime environment wey you prefer.

### Next, set up your environment variables

- Copy di `.env.copy` file for di root of di repo to `.env` and fill in di `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` and `AZURE_OPENAI_DEPLOYMENT` values. Come back to di [Learning Sandbox section](#learning-sandbox) to learn how.

### Next, open di Jupyter Notebook

- Choose di runtime kernel. If you dey use option 1 or 2, choose **Python (GenAI course)**, di Python 3.14.11 kernel wey di dev container provide.

You don ready to run di exercises. Note say no _correct or wrong_ answers dey here—na just to explore options through trial and error, and build intuition about wetin dey work for one model and application domain.

_Na why dis lesson no get Code Solution sections. Instead, di Notebook go get Markdown cells wey dem title My Solution: and wey show one example output for reference._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Check wetin you sabi

Which one of these prompts follow some reasonable best practices?

1. Show me image of red car
2. Show me image of red Volvo car, model XC90, wey dem park beside cliff as sun dey set
3. Show me image of red Volvo car, model XC90

A: 2, na di best prompt because e give details about wetin you want and talk am specifically (no be just any car, but one specific make and model) and e still describe di general setting. Number 3 na next best because e still get plenty description.

## 🚀 Challenge

Check whether you fit use di cue technique with dis prompt: Complete di sentence Show me image of red Volvo car and . Wetin e go respond with, and how you go make am better?

## Correct Work! Continue Your Learning

You wan learn more about different Prompt Engineering concepts? Go to di [continued learning page](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to find other good resources about dis topic.

Go to Lesson 5, where we go look at [advanced prompting techniques](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->