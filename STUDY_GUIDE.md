# Study Guide: How to Use This Course

This guide helps you get the most from **Generative AI for Beginners**. It explains how the course is organized, where to start, a routine to follow for each lesson, how to keep responsible AI in view while you build, and what to do when you get stuck. It does not replace the lessons; each lesson's README is the source of truth for its topic.

## How the course is organized

- **Lesson 00** is [Course Setup](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst). It helps you prepare your development environment and choose a model provider.
- **Lessons 01-21** each cover one topic. Every lesson is labeled either **Learn** (it explains a concept) or **Build** (it explains a concept with code examples). Code examples are in Python and TypeScript where applicable, with .NET in some lessons.
- Each lesson includes a short video introduction where one is available, a written lesson in its README, code samples where applicable, and links to extra resources.
- Lessons are written to be completed on their own, so you can start wherever you like. The paths below are suggestions, not requirements.

See the lesson table in the [main README](./README.md?WT.mc_id=academic-105485-koreyst) for every lesson, its type and its video.

## Before you start

1. **Create or sign in to a GitHub account** and [fork the repository](https://aka.ms/genai-beginners/github?WT.mc_id=academic-105485-koreyst) so your notes and experiments stay in your own copy.
2. **Choose where to work.** The course recommends [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst) to avoid dependency problems. To work locally, follow the [local setup guide](./00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst). The course recommends Python 3.14.11, with Python 3.12 as the minimum.
3. **Decide which model provider to set up.** Lessons with code samples use a hosted or local model, and you can set up one provider, several, or none; assignments for a provider you skip will simply fail on missing credentials. [Choosing & Configuring an LLM Provider](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst) explains each option, and sample file names tell you which provider they need (`aoai` for Azure OpenAI, `oai` for OpenAI, `hf` for Hugging Face, and the legacy `githubmodels` prefix for Microsoft Foundry Models).
4. **Check model availability and cost.** Hosted providers can charge for usage, and models are retired over time. Read the [model lifecycle review](./00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) and your provider's pricing before you run samples repeatedly.
5. **Protect your credentials.** Copy `.env.copy` to `.env`, put your keys and endpoints only in `.env`, and never commit that file. Do not paste keys, tokens or full `.env` contents into issues, chats or screenshots.

## Choose a learning path

| Path | Best for | Lessons |
| --- | --- | --- |
| Foundations | Everyone starting out | [01](./01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst), [02](./02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst), [03](./03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst), [04](./04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst), [05](./05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst) |
| Build your first apps | Developers who want working code | [06](./06-text-generation-apps/README.md?WT.mc_id=academic-105485-koreyst), [07](./07-building-chat-applications/README.md?WT.mc_id=academic-105485-koreyst), [08](./08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst), [09](./09-building-image-applications/README.md?WT.mc_id=academic-105485-koreyst), [11](./11-integrating-with-function-calling/README.md?WT.mc_id=academic-105485-koreyst) |
| Low code and concepts only | Learners who prefer little or no code | [01](./01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst), [02](./02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst), [03](./03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst), [10](./10-building-low-code-ai-applications/README.md?WT.mc_id=academic-105485-koreyst), [12](./12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst), [13](./13-securing-ai-applications/README.md?WT.mc_id=academic-105485-koreyst), [14](./14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst) |
| Ship responsibly | Anyone preparing an app for real users | [03](./03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst), [12](./12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst), [13](./13-securing-ai-applications/README.md?WT.mc_id=academic-105485-koreyst), [14](./14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst) |
| Go further | Learners who have finished the foundations | [15](./15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst), [16](./16-open-source-models/README.md?WT.mc_id=academic-105485-koreyst), [17](./17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), [18](./18-fine-tuning/README.md?WT.mc_id=academic-105485-koreyst), [19](./19-slm/README.md?WT.mc_id=academic-105485-koreyst), [20](./20-mistral/README.md?WT.mc_id=academic-105485-koreyst), [21](./21-meta/README.md?WT.mc_id=academic-105485-koreyst) |

If you are new to generative AI, follow **Foundations** first, then choose the path that matches your goal.

## A study routine for each lesson

1. **Preview.** Read the introduction and learning goals so you know what the lesson is for.
2. **Watch.** Watch the lesson video if one is linked. Some lessons say "Video Coming Soon".
3. **Read.** Read the lesson README slowly and write down any term you cannot explain.
4. **Run.** In a Build lesson, run the sample code unchanged first. Then change one thing at a time, such as a prompt, a setting or an input, and record what changed.
5. **Practice.** Answer the knowledge check and try the challenge or assignment when the lesson has one. Not every lesson has both.
6. **Reflect.** Write a short note in your learning journal (see below).
7. **Continue.** Follow the "Keep Learning" or "Continue Your Learning" links when you want more depth, then move to the next lesson.

## Keep a learning journal

A short note after each lesson helps you remember and shows your progress. Copy this template into a file in your fork:

```markdown
## Lesson NN: Title

- What I learned:
- What I built or ran:
- What surprised me or went wrong:
- Questions I still have:
- Responsible AI check: who owns this, where does a person approve, what do I stop on?
```

## Keep responsible AI in view

Responsible AI is not a single lesson to finish and forget. Start with [Lesson 03](./03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst), then revisit it whenever you build something other people could use.

- **Complete the Lesson 03 table for your own app.** The [accountability and approval exercise](./03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst#assign-accountability-and-approval) asks you to name the accountable owner, approval point, evidence retained, stop condition and rollback owner for each risk. Update it as you add features in later lessons.
- **Pair it with the lessons that go deeper.** [Lesson 12](./12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst) covers user experience, [Lesson 13](./13-securing-ai-applications/README.md?WT.mc_id=academic-105485-koreyst) covers security, and [Lesson 14](./14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst) covers evaluation and release checks.
- **Test before you trust.** A small set of example prompts with expected behavior will not prove an application is safe, but it shows you whether a change made things better or worse.
- **Go to the source.** These Microsoft resources explain the principles and practices behind the lessons:
  - [Microsoft Responsible AI principles and approach](https://www.microsoft.com/ai/principles-and-approach?WT.mc_id=academic-105485-koreyst)
  - [Microsoft Responsible AI Standard](https://aka.ms/RAI?WT.mc_id=academic-105485-koreyst)
  - [Responsible AI practices for Azure OpenAI in Foundry Models](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/overview?WT.mc_id=academic-105485-koreyst)
  - [Transparency Note for Azure OpenAI in Foundry Models](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/transparency-note?WT.mc_id=academic-105485-koreyst)
  - [Embrace Responsible AI Principles and Practices](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-105485-koreyst), a Microsoft Learn module

The course examples are learning aids, not compliance advice. Your organization, customers and local regulations may require more.

## Tips for running the code

- Run commands from the lesson's own folder, for example `06-text-generation-apps/python`.
- **Python:** create and activate a virtual environment, then run `pip install -r requirements.txt`. If a lesson has its own requirements file, use a separate environment for it instead of mixing packages.
- **TypeScript:** run `npm install` in the specific app folder, then `npm run build` and `npm start`.
- **Notebooks:** open them in VS Code or Jupyter and select a Python kernel.
- **Lesson 17** has its own dependencies, a Microsoft Foundry project and Microsoft Entra ID sign-in, with a .NET 10 SDK alternative. Follow the lesson's instructions rather than the root setup alone.
- After you change `.env`, restart your application so it reads the new values.

## When you get stuck

1. Check the basics: your virtual environment is active, dependencies are installed, your Python version is 3.12 or later, `.env` exists and has the values the sample needs, and you ran `npm install` in the right folder.
2. Read the [troubleshooting section of Course Setup](./00-course-setup/README.md?WT.mc_id=academic-105485-koreyst#troubleshooting).
3. Ask other learners on the [Microsoft Foundry Discord server](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst), or post product feedback in the [Microsoft Foundry Developer Forum](https://aka.ms/azureaifoundry/forum?WT.mc_id=academic-105485-koreyst).
4. If you think you found a mistake in the course, [raise an issue](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

When you ask for help, include the lesson, the file you ran, the full error message and what you already tried. Remove any keys or tokens first.

## Check your progress

Use this list to see where you are. You do not need to tick every box to benefit from the course.

- [ ] I can explain what generative AI and large language models are, and how to compare models for a use case (Lessons 01-02).
- [ ] I can name the six Responsible AI principles and complete the accountability table for a feature (Lesson 03).
- [ ] I can write a prompt, improve it, and explain what changed (Lessons 04-05).
- [ ] I can run a text, chat, search or image sample with my chosen provider (Lessons 06-09).
- [ ] I can describe how function calling connects a model to other applications (Lesson 11).
- [ ] I can describe good UX, security and evaluation practices for an AI application (Lessons 12-14).
- [ ] I can describe retrieval augmented generation, open source models, agents, fine-tuning and small language models (Lessons 15-21).

## Keep learning

- Continue with the [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst).
- Explore more advanced examples in the [collection of Generative AI code samples](https://aka.ms/genai-beg-code?WT.mc_id=academic-105485-koreyst).
- Want to improve the course? Read the [contributing guidelines](./CONTRIBUTING.md?WT.mc_id=academic-105485-koreyst). Translations are generated automatically, so suggest changes to the English lessons.
