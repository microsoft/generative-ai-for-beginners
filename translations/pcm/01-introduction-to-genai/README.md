# Introduction to Generative AI and Large Language Models

[![Introduction to Generative AI and Large Language Models](../../../translated_images/pcm/01-lesson-banner.2424cfd092f43366.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/lFXQkBvEe0o?si=6ZBcQTwLJJDpnX0K)

_(Click di image wey dey up to watch video of dis lesson)_

Generative AI na artificial intelligence wey fit create text, images and other kinds of content. Wetin make am fantastic na say e make AI available to everybody; anybody fit use am with just small text prompt, wey be sentence wey dem write for natural language. You no need learn language like Java or SQL to do something wey get value. Na your own language you go use, talk wetin you want, and AI model go give you suggestion. Di applications and impact plenty: you fit write or understand reports, write applications and do plenty more, all within seconds.

For dis curriculum, we go explore how our startup dey use generative AI to open up new possibilities for education, and how we dey handle di challenges wey must come with di social effects of how people use am and di limitations of di technology.

## Introduction

Dis lesson go talk about:

- Introduction to di business scenario: our startup idea and mission.
- Generative AI and how we reach di technology landscape we get today.
- How large language model dey work inside.
- Main abilities and practical ways to use Large Language Models.

## Learning Goals

After you don finish dis lesson, you go understand:

- Wetin generative AI be and how Large Language Models dey work.
- How you fit use large language models for different purposes, especially for education.

## Scenario: our education startup

Generative Artificial Intelligence (AI) na di highest level of AI technology, wey dey push di limits of wetin people once think say no fit happen. Generative AI models get plenty abilities and uses, but for dis curriculum we go explore how e dey change education through one made-up startup. We go call dis startup _our startup_. Our startup dey work for education, and e get one big mission wey be to

> _make learning easier to access all over di world, make sure say everybody get fair access to education and give each learner learning experience wey match wetin dem need_.

Our startup team sabi say we no go fit achieve dis goal if we no use one of di strongest tools for modern times – Large Language Models (LLMs).

Dem expect say Generative AI go change how we dey learn and teach today. Students go get virtual teachers wey dey available 24 hours every day, wey fit provide plenty information and examples. Teachers go fit use new tools to assess their students and give feedback.

![Five young students dey look monitor - image by DALLE2](../../../translated_images/pcm/students-by-DALLE2.b70fddaced1042ee.webp?WT.mc_id=academic-105485-koreyst)

Make we start by defining some basic ideas and terms we go use throughout dis curriculum.

## How we take reach Generative AI?

Even with di extraordinary _hype_ wey di announcement of generative AI models create recently, dis technology don dey develop for decades, and di first research efforts go back to di 60s. Now AI don reach level wey e get human thinking abilities, like conversation, as we fit see for example with [OpenAI ChatGPT](https://openai.com/chatgpt) or [Microsoft Copilot](https://copilot.microsoft.com/?WT.mc_id=academic-105485-koreyst), wey still dey use GPT model for its conversational web search experience.

Make we go back small: di very first AI prototypes na chatbots wey people type to, and dem depend on knowledge base wey dem collect from group of experts and put inside computer. Keywords wey show for di input text dey trigger answers from di knowledge base.
But e soon clear say dis kind approach, wey use chatbots people type to, no fit grow well.

### One statistical way to do AI: Machine Learning

One big change happen for di 90s, when people start to use statistical methods to analyze text. Dis lead to new algorithms – wey people call machine learning – wey fit learn patterns from data without anybody programming dem directly. Dis method allow machines to imitate how humans understand language: dem train one statistical model with text-label pairs, so di model fit classify text wey e never see before and give am one label wey show di message intention.

### Neural networks and modern virtual assistants

For recent years, hardware don improve and e fit handle more data and more complex calculations. Dis encourage AI research and lead to advanced machine learning algorithms wey people call neural networks or deep learning algorithms.

Neural networks (and especially Recurrent Neural Networks – RNNs) make natural language processing much better, so machines fit represent di meaning of text in a more useful way and consider how one word dey relate to di sentence around am.

Na dis technology power virtual assistants wey appear for di first ten years of di new century. Dem sabi understand human language, identify wetin person need, and do something to meet am – like answer with one prepared script or use third-party service.

### Generative AI for today

Na so we take reach Generative AI today, wey we fit see as one part of deep learning.

![AI, ML, DL and Generative AI](../../../translated_images/pcm/AI-diagram.c391fa518451a40d.webp?WT.mc_id=academic-105485-koreyst)

After many years of research for AI, one new model design – wey people call _Transformer_ – pass di limits of RNNs, because e fit take much longer text as input. Transformers dey use attention mechanism, wey allow di model give different importance to di inputs wey e receive. E dey ‘pay more attention’ to where di most useful information dey, no matter where dem appear for di text.

Most recent generative AI models – wey people also call Large Language Models (LLMs), because dem dey work with text inputs and outputs – dey use dis design. Wetin interesting about dese models – wey dem train with plenty unlabeled data from different places like books, articles and websites – na say people fit adapt dem for many different tasks, and dem fit create text wey grammar correct and get small creativity. So dem no just make machines much better at ‘understanding’ input text; dem also make machines fit create original answers for human language.

## How large language models dey work?

For di next chapter, we go explore different kinds of Generative AI models. But for now, make we look how large language models dey work, especially OpenAI GPT (Generative Pre-trained Transformer) models.

- **Tokenizer: turn text to numbers**: Large Language Models dey receive text as input and create text as output. But because dem be statistical models, numbers dey work better for dem pass text. Na why tokenizer dey process every input to di model before di main model use am. Token na one chunk of text – e fit get different number of characters, so di tokenizer main work na to split di input into array of tokens. After dat, e match each token with token index, wey be di number wey represent di original text chunk.

![Example of tokenization](../../../translated_images/pcm/tokenizer-example.80a5c151ee7d1bd4.webp?WT.mc_id=academic-105485-koreyst)

- **How e dey predict output tokens**: If you give am n tokens as input (and di maximum n dey change from one model to another), di model fit predict one token as output. Dem go add dis token to di input for di next round, and di input window go dey expand. Dis help make user experience better, because e fit give you one (or more) sentence as answer. Na why, if you don ever use ChatGPT, you fit notice say sometimes e look like e stop for middle of sentence.

- **Selection process: probability distribution**: Di model dey choose output token according to di chance say e go come after di text wey dey there already. Na because di model dey predict how likely all possible ‘next tokens’ be, based on wetin e learn during training. But di token wey get di highest probability no be always di one wey dem choose. Dem add small randomness to di choice, so di model no dey give exactly di same output every time for di same input. Dem add dis randomness to imitate creative thinking, and you fit adjust am with one model setting wey dem call temperature.

## How our startup fit use Large Language Models?

Now we don understand better how large language model dey work inside, make we see some common tasks wey dem fit do well, and think about how dem fit help our business scenario.
We talk say di main ability of Large Language Model na to _create text from scratch, starting with text input wey person write for natural language_.

But wetin kind text input and output e fit use?
People dey call di input of large language model prompt, and dem dey call di output completion. Completion na di name for how di model dey create di next token to finish di input wey dey there. We go look well-well wetin prompt be and how to design am so we fit get di best from our model. But for now, make we just talk say prompt fit include:

- One **instruction** wey dey talk di kind output we expect from di model. Sometimes dis instruction fit include some examples or extra information.

  1. Summarize article, book, product reviews and more, and find useful information inside unstructured data.
    
    ![Example of summarization](../../../translated_images/pcm/summarization-example.7b7ff97147b3d790.webp?WT.mc_id=academic-105485-koreyst)
  
  2. Create ideas and design article, essay, assignment or other things.
      
     ![Example of creative writing](../../../translated_images/pcm/creative-writing-example.e24a685b5a543ad1.webp?WT.mc_id=academic-105485-koreyst)

- One **question**, wey person ask as conversation with an agent.
  
  ![Example of conversation](../../../translated_images/pcm/conversation-example.60c2afc0f595fa59.webp?WT.mc_id=academic-105485-koreyst)

- One chunk of **text to complete**, wey indirectly mean say person dey ask for help to write.
  
  ![Example of text completion](../../../translated_images/pcm/text-completion-example.cbb0f28403d42752.webp?WT.mc_id=academic-105485-koreyst)

- One chunk of **code** together with request to explain and document am, or comment wey ask am to create code for one particular task.
  
  ![Coding example](../../../translated_images/pcm/coding-example.50ebabe8a6afff20.webp?WT.mc_id=academic-105485-koreyst)

Di examples above dey simple, and dem no dey show all di things Large Language Models fit do. Dem dey show di possibilities of using generative AI, especially but no be only for education.

Also, generative AI model output no dey perfect, and sometimes di model creativity fit cause problem. E fit create mix of words wey human user go understand as something wey no represent reality, or e fit offend person. Generative AI no get intelligence – at least not intelligence for di wider sense, wey include critical and creative thinking or emotional intelligence. E no dey give predictable results, and you no fit always trust am, because e fit mix up wrong things, like incorrect references, content and statements, with correct information, then present everything in convincing and confident way. For di lessons wey dey come, we go talk about all dese limitations and see wetin we fit do to reduce dem.

## Assignment

Your assignment na to read more about [generative AI](https://en.wikipedia.org/wiki/Generative_artificial_intelligence?WT.mc_id=academic-105485-koreyst) and try find one area wey you go add generative AI today, where e never dey before. How di impact go different from doing am di “old way”? You fit do something wey you no fit do before, or you go do am faster? Write 300-word summary about how your dream AI startup go look, and add headings like “Problem”, “How I would use AI”, “Impact” and, if you like, business plan.

If you do dis task, you fit even ready to apply to Microsoft incubator, [Microsoft for Startups Founders Hub](https://www.microsoft.com/startups?WT.mc_id=academic-105485-koreyst) we dey offer credits for Azure, OpenAI, mentoring and plenty more, check am out!

## Test wetin you don learn

Wetin be true about large language models?

1. You go get exactly di same answer every time.
1. E dey do everything perfectly; e sabi add numbers and produce code wey dey work, and so on.
1. Di answer fit change even if you use di same prompt. E also dey good for giving you first draft of something, whether na text or code. But you go need improve di result.

A: 3. LLM no dey give predictable results, so di answer fit change. But you fit control how much e dey change with temperature setting. You no suppose expect am to do everything perfectly. E dey here to handle plenty of di hard work for you, and often e go give you good first attempt wey you go need to improve bit by bit.

## Well done! Continue di Journey

After you don finish dis lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue to improve your Generative AI knowledge!

Go to Lesson 2, where we go look how to [explore and compare different LLM types](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->