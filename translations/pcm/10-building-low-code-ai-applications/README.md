# Building Low Code AI Applications

[![Building Low Code AI Applications](../../../translated_images/pcm/10-lesson-banner.a01ac8fe3fd86310.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/1vzq3Nd8GBA?si=h6LHWJXdmqf6mhDg)

> _(Click di image wey dey on top to watch video of dis lesson)_

## Introduction

Now we don learn how to build apps wey dey generate images, make we talk about low code. Generative AI fit work for different areas, including low code, but wetin be low code, and how we fit add AI join am?

Building apps and solutions don become easier for traditional developers and people wey no be developers, because dem dey use Low Code Development Platforms. Low Code Development Platforms help you build apps and solutions with small code or without code at all. Dem do dis by providing visual development environment wey let you drag and drop components to build apps and solutions. Dis one help you build apps and solutions faster and with fewer resources. For dis lesson, we go take deep look at how to use Low Code and how to improve low-code development with AI using Power Platform.

Power Platform give organizations chance to empower dia teams to build dia own solutions through environment wey easy to use and no-code or low-code. Dis environment help make building solutions easier. With Power Platform, you fit build solutions in days or weeks instead of months or years. Power Platform get five main products: Power Apps, Power Automate, Power BI, Power Pages and Copilot Studio.

Dis lesson go cover:

- Introduction to Generative AI for Power Platform
- Introduction to Copilot and how to use am
- How to use Generative AI to build apps and flows for Power Platform
- Understanding di AI Models for Power Platform with AI Builder
- Building intelligent agents with Microsoft Copilot Studio

## Learning Goals

By di end of dis lesson, you go fit:

- Understand how Copilot dey work for Power Platform.

- Build Student Assignment Tracker App for our education startup.

- Build Invoice Processing Flow wey dey use AI to extract information from invoices.

- Use best practices when you dey use Create Text with GPT AI Model.

- Understand wetin Microsoft Copilot Studio be and how to build intelligent agents with am.

Di tools and technologies wey you go use for dis lesson na:

- **Power Apps**, for di Student Assignment Tracker app, wey provide low-code development environment to build apps for tracking, managing and interacting with data.

- **Dataverse**, for keeping di data for di Student Assignment Tracker app. Dataverse go provide low-code data platform to store di app data.

- **Power Automate**, for di Invoice Processing flow, where you go get low-code development environment to build workflows wey go automate di Invoice Processing process.

- **AI Builder**, for di Invoice Processing AI Model, where you go use prebuilt AI Models to process invoices for our startup.

## Generative AI for Power Platform

Improving low-code development and apps with generative AI na important focus area for Power Platform. Di goal na to make everybody fit build apps, sites and dashboards wey AI dey power, and automate processes with AI, _without needing any data science expertise_. Dem dey achieve dis goal by putting generative AI inside di low-code development experience for Power Platform as Copilot and AI Builder.

### How dis one dey work?

Copilot na AI assistant wey help you build Power Platform solutions by describing wetin you need through series of conversational steps using everyday language. For example, you fit tell your AI assistant to say which fields your app go use, and e go create both di app and di data model wey dey underneath. Or you fit explain how to set up flow for Power Automate.

You fit use Copilot-driven features inside your app screens to help users discover insights through conversation.

AI Builder na low-code AI feature wey dey available for Power Platform. E let you use AI Models to help automate processes and predict wetin go happen. With AI Builder, you fit bring AI enter your apps and flows wey connect to your data for Dataverse or different cloud data sources, like SharePoint, OneDrive or Azure.

Copilot dey available for all Power Platform products: Power Apps, Power Automate, Power BI, Power Pages and Copilot Studio (wey dem bin dey call Power Virtual Agents before). AI Builder dey available for Power Apps and Power Automate. For dis lesson, we go focus on how to use Copilot and AI Builder for Power Apps and Power Automate to build solution for our education startup.

### Copilot for Power Apps

As part of Power Platform, Power Apps provide low-code development environment to build apps for tracking, managing and interacting with data. E na group of app development services with data platform wey fit grow as your needs grow, and ability to connect to cloud services and data wey dey on-premises. Power Apps let you build apps wey dey run for browsers, tablets and phones, and share dem with co-workers. Power Apps make app development easier for users with simple interface, so every business user or professional developer fit build custom apps. Generative AI through Copilot don also improve di app development experience.

Di Copilot AI assistant feature for Power Apps let you describe di kind app wey you need and wetin you want di app to track, collect or show. Copilot go then create responsive Canvas app based on your description. After dat, you fit customize di app to suit wetin you need. Di AI Copilot go also create and suggest Dataverse Table with di fields wey you need to store di data wey you want to track, plus some sample data. Later for dis lesson, we go look at wetin Dataverse be and how you fit use am for Power Apps. You fit then customize di table to suit your needs by using di AI Copilot assistant feature through conversation. You fit find dis feature directly for Power Apps home screen.

### Copilot for Power Automate

As part of Power Platform, Power Automate let users create automated workflows between apps and services. E help automate business processes wey dey happen again and again, like communication, data collection and approval of decisions. E get simple interface wey let users with any level of technical skill (from beginners reach experienced developers) automate work tasks. Generative AI through Copilot don also improve di workflow development experience.

Di Copilot AI assistant feature for Power Automate let you describe di kind flow wey you need and di actions wey you want am to do. Copilot go then create flow based on your description. After dat, you fit customize di flow to suit wetin you need. Di AI Copilot go also create and suggest di actions wey you need to do di task wey you want to automate. Later for dis lesson, we go look at wetin flows be and how you fit use dem for Power Automate. You fit then customize di actions to suit your needs by using di AI Copilot assistant feature through conversation. You fit find dis feature directly for Power Automate home screen.

## Building Intelligent Agents with Microsoft Copilot Studio

[Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio?WT.mc_id=academic-105485-koreyst) (wey dem bin dey call Power Virtual Agents before) na di low-code part of Power Platform wey people dey use build **AI agents** — conversational copilots wey fit answer questions, take action and automate tasks for your users. Just like di rest of Power Platform, you dey build these agents for visual experience wey start with natural language: you describe wetin you want di agent to do, and Copilot Studio help set up its instructions, knowledge and actions.

For our education startup, you fit build agent wey dey answer students' questions about courses, check assignment deadlines, and even email instructor — all without writing code.

Na some of di latest features wey make Copilot Studio powerful:

- **Generative answers from your knowledge**. Instead of writing every conversation yourself, you fit connect **knowledge sources** — public websites, SharePoint, OneDrive, Dataverse, files wey you upload, or company data through connectors — and di agent go generate answers wey dem base on those sources.

- **Generative orchestration**. Instead of depending on fixed trigger phrases, di agent dey use AI to understand request and decide as e dey go which knowledge, topics and actions to combine to handle am, including joining several steps together.

- **Actions and connectors**. Agents fit *do* things, no be only chat. You fit give agent actions wey Power Platform connectors (more than 1,500 prebuilt ones), Power Automate flows, custom REST APIs, prompts, or **Model Context Protocol (MCP)** servers dey power.

- **Autonomous agents**. Agents no dey limited to replying inside chat window. You fit build **autonomous agents** wey events dey trigger — like new email, new record for Dataverse, or file wey person upload — and dem go work for background to finish task.

- **Multi-agent orchestration**. Agents fit call other agents. Copilot Studio agent fit hand over work to, or get extended by, other agents, including agents wey dem publish to Microsoft 365 Copilot and agents wey dem build for Microsoft Foundry.

- **Model choice**. Apart from di built-in models, you fit bring models from Microsoft Foundry model catalog to shape how your agent dey reason and respond.

- **Publish anywhere**. After dem don build am, dem fit publish agent to different channels — Microsoft Teams, Microsoft 365 Copilot, website or custom app, and more — while dem manage security, authentication and analytics through Power Platform admin experience.

You fit start building your first agent for [copilotstudio.microsoft.com](https://copilotstudio.microsoft.com?WT.mc_id=academic-105485-koreyst) and learn more from di [Microsoft Copilot Studio documentation](https://learn.microsoft.com/microsoft-copilot-studio/?WT.mc_id=academic-105485-koreyst).

## Assignment: Use Copilot to manage student assignments and invoices for our startup

Our startup dey provide online courses to students. Di startup don grow quickly, and now e dey struggle to keep up with demand for its courses. Di startup don employ you as Power Platform developer to help dem build low-code solution to manage student assignments and invoices. Di solution suppose help dem track and manage student assignments through app, and automate invoice processing through workflow. Dem don ask you to use Generative AI to develop di solution.

When you dey start to use Copilot, you fit use di [Power Platform Copilot Prompt Library](https://github.com/pnp/powerplatform-prompts?WT.mc_id=academic-109639-somelezediko) to begin with di prompts. Dis library get list of prompts wey you fit use to build apps and flows with Copilot. You fit also use di prompts inside di library to get idea of how to describe wetin you need to Copilot.

### Build Student Assignment Tracker App for Our Startup

Di educators for our startup don dey struggle to track student assignments. Dem bin dey use spreadsheet to track di assignments, but as di number of students don increase, e don become hard to manage. Dem don ask you to build app wey go help dem track and manage student assignments. Di app suppose let dem add new assignments, see assignments, update assignments and delete assignments. Di app suppose also let educators and students see assignments wey dem don grade and those wey dem never grade.

You go build di app with Copilot for Power Apps by following di steps below:

1. Go to di [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) home screen.

1. Use di text area for home screen to describe di app wey you want to build. For example, **_I want to build app to track and manage student assignments_**. Click di **Send** button to send di prompt to AI Copilot.

![Describe di app wey you want to build](../../../translated_images/pcm/copilot-chat-prompt-powerapps.84250f341d060830.webp?WT.mc_id=academic-105485-koreyst)

1. Di AI Copilot go suggest Dataverse Table with di fields wey you need to store di data wey you want to track, plus some sample data. You fit then customize di table to suit your needs by using di AI Copilot assistant feature through conversation.

   > **Important**: Dataverse na di data platform wey dey underneath Power Platform. Na low-code data platform for storing app data. E na fully managed service wey dey securely store data for Microsoft Cloud and dem provision am inside your Power Platform environment. E get built-in data governance features, like data classification, data lineage, detailed access control, and more. You fit learn more about Dataverse [here](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

   ![Fields wey dem suggest for your new table](../../../translated_images/pcm/copilot-dataverse-table-powerapps.f4cc07b5d5f9327b.webp?WT.mc_id=academic-105485-koreyst)

1. Educators want to send emails to students wey don submit their assignments, to keep dem updated on how their assignments dey go. You fit use Copilot to add new field to di table to store student email. For example, you fit use dis prompt to add new field to di table: **_I want to add column to store student email_**. Click di **Send** button to send di prompt to AI Copilot.

![Adding new field](../../../translated_images/pcm/copilot-new-column.35e15ff21acaf274.webp?WT.mc_id=academic-105485-koreyst)

1. Di AI Copilot go create new field, and you fit then customize am to suit your needs.

1. When you don finish with di table, click di **Create app** button to create di app.

1. Di AI Copilot go create responsive Canvas app based on your description. You fit then customize di app to suit your needs.

1. For educators to send emails to students, you fit use Copilot to add new screen to di app. For example, you fit use dis prompt to add new screen to di app: **_I want to add screen to send emails to students_**. Click di **Send** button to send di prompt to AI Copilot.

![Adding new screen with prompt instruction](../../../translated_images/pcm/copilot-new-screen.2e0bef7132a17392.webp?WT.mc_id=academic-105485-koreyst)

1. Di AI Copilot go create new screen, and you fit then customize am to suit your needs.

1. Wen yu don finish wit di app, klik di **Save** button to save di app.

1. To share di app wit di educators, klik di **Share** button and den klik di **Share** button again. Yu fit share di app wit di educators by entering dia email addresses.

> **Your homework**: Di app wey yu just build na good start, but yu fit improve am. Wit di email feature, educators fit only send email to students manually by typing dia email addresses. Yu fit use Copilot build automation wey go make educators send email to students automatically wen dem submit dia assignments? Hint: wit di correct prompt, yu fit use Copilot for Power Automate build dis.

### Build Invoice Information Table for Our Startup

Di finance team of our startup dey struggle to keep track of invoices. Dem don dey use spreadsheet to track di invoices, but as di number of invoices don increase, e don hard to manage. Dem don ask yu build table wey go help dem store, track and manage information about di invoices wey dem receive. Dem go use di table build automation wey go extract all di invoice information and store am inside di table. Di table suppose also help di finance team see di invoices wey dem don pay for and di ones wey dem never pay for.

Power Platform get underlying data platform wey dem call Dataverse, and e dey let yu store data for your apps and solutions. Dataverse provide low-code data platform to store app data. Na fully managed service wey dey securely store data for Microsoft Cloud, and dem provision am inside your Power Platform environment. E get built-in data governance features, like data classification, data lineage, fine-grained access control, and more. Yu fit learn more [about Dataverse here](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

Why we suppose use Dataverse for our startup? Di standard and custom tables wey dey inside Dataverse provide secure, cloud-based storage option for your data. Tables dey let yu store different kinds of data, just like how yu fit use plenty worksheets inside one Excel workbook. Yu fit use tables store data wey concern your organization or business needs. Some benefits wey our startup go get from using Dataverse include, but no be only these ones:

- **Easy to manage**: Dem dey store both metadata and data for cloud, so yu no need worry about how dem dey store or manage am. Yu fit focus on building your apps and solutions.

- **Secure**: Dataverse provide secure, cloud-based storage option for your data. Yu fit control who fit access data for your tables and how dem fit access am, using role based security.

- **Rich metadata**: Dem dey use data types and relationships directly inside Power Apps

- **Logic and validation**: Yu fit use business rules, calculated fields, and validation rules to enforce business logic and make sure say data dey accurate.

Now wey yu don know wetin Dataverse be and why yu suppose use am, make we look how yu fit use Copilot create table for Dataverse wey go meet wetin our finance team need.

> **Note** : Yu go use dis table for di next section to build automation wey go extract all di invoice information and store am inside di table.

To create table for Dataverse with Copilot, follow di steps below:

1. Go to di [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) home screen.

2. For di left navigation bar, select **Tables** and den klik **Describe the new Table**.

![Select new table](../../../translated_images/pcm/describe-new-table.0792373eb757281e.webp?WT.mc_id=academic-105485-koreyst)

1. For di **Describe the new Table** screen, use di text area to describe di table wey yu wan create. For example, **_I wan create table to store invoice information_**. Klik di **Send** button to send di prompt to AI Copilot.

![Describe di table](../../../translated_images/pcm/copilot-chat-prompt-dataverse.feb2f81e5872b9d2.webp?WT.mc_id=academic-105485-koreyst)

1. AI Copilot go suggest Dataverse Table wit di fields wey yu need to store di data wey yu wan track, plus some sample data. Yu fit customize di table to meet wetin yu need, using AI Copilot assistant feature through conversation steps.

![Suggested Dataverse table](../../../translated_images/pcm/copilot-dataverse-table.b3bc936091324d9d.webp?WT.mc_id=academic-105485-koreyst)

1. Di finance team wan send email to di supplier to update dem about di current status of dia invoice. Yu fit use Copilot add new field to di table to store di supplier email. For example, yu fit use dis prompt to add new field to di table: **_I wan add column to store supplier email_**. Klik di **Send** button to send di prompt to AI Copilot.

1. AI Copilot go create new field, and yu fit customize di field to meet wetin yu need.

1. Wen yu don finish wit di table, klik di **Create** button to create di table.

## AI Models for Power Platform with AI Builder

AI Builder na low-code AI feature wey dey available for Power Platform. E dey let yu use AI Models to help automate processes and predict wetin go happen. With AI Builder, yu fit bring AI enter your apps and flows wey connect to your data for Dataverse or different cloud data sources, like SharePoint, OneDrive or Azure.

## Prebuilt AI Models vs Custom AI Models

AI Builder get two kinds of AI Models: Prebuilt AI Models and Custom AI Models. Prebuilt AI Models na ready-to-use AI Models wey Microsoft don train and make available for Power Platform. Dem dey help yu add intelligence to your apps and flows without needing to gather data, then build, train and publish your own models. Yu fit use these models to automate processes and predict wetin go happen.

Some Prebuilt AI Models wey dey available for Power Platform na:

- **Key Phrase Extraction**: Dis model dey extract key phrases from text.
- **Language Detection**: Dis model dey detect di language of text.
- **Sentiment Analysis**: Dis model dey detect positive, negative, neutral, or mixed sentiment for text.
- **Business Card Reader**: Dis model dey extract information from business cards.
- **Text Recognition**: Dis model dey extract text from images.
- **Object Detection**: Dis model dey detect and extract objects from images.
- **Document processing**: Dis model dey extract information from forms.
- **Invoice Processing**: Dis model dey extract information from invoices.

With Custom AI Models, yu fit bring your own model enter AI Builder so e go work like any AI Builder custom model, and yu fit train am with your own data. Yu fit use these models to automate processes and predict wetin go happen for both Power Apps and Power Automate. Some limitations dey apply wen yu use your own model. Read more about these [limitations](https://learn.microsoft.com/ai-builder/byo-model#limitations?WT.mc_id=academic-105485-koreyst).

![AI builder models](../../../translated_images/pcm/ai-builder-models.8069423b84cfc47f.webp?WT.mc_id=academic-105485-koreyst)

## Assignment #2 - Build Invoice Processing Flow for Our Startup

Di finance team don dey struggle to process invoices. Dem don dey use spreadsheet to track di invoices, but as di number of invoices don increase, e don hard to manage. Dem don ask yu build workflow wey go help dem process invoices with AI. Di workflow suppose help dem extract information from invoices and store am inside Dataverse table. Di workflow suppose also help dem send email to di finance team wit di extracted information.

Now wey yu don know wetin AI Builder be and why yu suppose use am, make we look how yu fit use Invoice Processing AI Model for AI Builder, wey we don talk about earlier, to build workflow wey go help di finance team process invoices.

To build workflow wey go help di finance team process invoices with Invoice Processing AI Model for AI Builder, follow di steps below:

1. Go to di [Power Automate](https://make.powerautomate.com?WT.mc_id=academic-105485-koreyst) home screen.

2. Use di text area for di home screen to describe di workflow wey yu wan build. For example, **_Process invoice wen e reach my mailbox_**. Klik di **Send** button to send di prompt to AI Copilot.

   ![Copilot power automate](../../../translated_images/pcm/copilot-chat-prompt-powerautomate.f377e478cc8412de.webp?WT.mc_id=academic-105485-koreyst)

3. AI Copilot go suggest di actions wey yu need to do di task wey yu wan automate. Yu fit klik di **Next** button to go through di next steps.

4. For di next step, Power Automate go ask yu set up di connections wey di flow need. Wen yu don finish, klik di **Create flow** button to create di flow.

5. AI Copilot go create flow, and yu fit customize am to meet wetin yu need.

6. Update di trigger for di flow and set di **Folder** to di folder wey dem go store di invoices. For example, yu fit set di folder to **Inbox**. Klik **Show advanced options** and set di **Only with Attachments** to **Yes**. Dis go make sure say di flow only run wen dem receive email wey get attachment for di folder.

7. Remove these actions from di flow: **HTML to text**, **Compose**, **Compose 2**, **Compose 3** and **Compose 4** because yu no go use dem.

8. Remove di **Condition** action from di flow because yu no go use am. E suppose look like di screenshot below:

   ![power automate, remove actions](../../../translated_images/pcm/powerautomate-remove-actions.7216392fe684ceba.webp?WT.mc_id=academic-105485-koreyst)

9. Klik di **Add an action** button and search for **Dataverse**. Select di **Add a new row** action.

10. For di **Extract Information from invoices** action, update di **Invoice File** to point to di **Attachment Content** from di email. Dis go make sure say di flow dey extract information from di invoice attachment.

11. Select di **Table** wey yu create earlier. For example, yu fit select di **Invoice Information** table. Choose dynamic content from di previous action to fill these fields:

    - ID
    - Amount
    - Date
    - Name
    - Status - Set di **Status** to **Pending**.
    - Supplier Email - Use di **From** dynamic content from di **When a new email arrives** trigger.

    ![power automate add row](../../../translated_images/pcm/powerautomate-add-row.5edce45e5dd3d51e.webp?WT.mc_id=academic-105485-koreyst)

12. Wen yu don finish wit di flow, klik di **Save** button to save di flow. Yu fit test di flow by sending email wey get invoice to di folder wey yu specify for di trigger.

> **Your homework**: Di flow wey yu just build na good start. Now yu need think how yu fit build automation wey go help our finance team send email to di supplier to update dem about di current status of dia invoice. Hint: di flow must run wen di invoice status change.

## Use Text Generation AI Model for Power Automate

Create Text with GPT AI Model for AI Builder dey let yu generate text from prompt, and Microsoft Azure OpenAI Service dey power am. With dis feature, yu fit add GPT (Generative Pre-Trained Transformer) technology to your apps and flows to build different kinds of automated flows and useful applications.

GPT models dey train plenty using very large amounts of data, so dem fit produce text wey resemble human language when dem get prompt. Wen yu connect dem to workflow automation, AI models like GPT fit help simplify and automate plenty different tasks.

For example, yu fit build flows wey go automatically generate text for different uses, like email drafts, product descriptions, and more. Yu fit also use di model generate text for different apps, like chatbots and customer service apps wey help customer service agents respond well and quickly to customer questions.

![create a prompt](../../../translated_images/pcm/create-prompt-gpt.69d429300c2e870a.webp?WT.mc_id=academic-105485-koreyst)

To learn how to use dis AI Model for Power Automate, go through di [Add intelligence with AI Builder and GPT](https://learn.microsoft.com/training/modules/ai-builder-text-generation/?WT.mc_id=academic-109639-somelezediko) module.

## Great Work! Continue Your Learning

After yu finish dis lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue improving your Generative AI knowledge!

Yu wan customize Copilot and get more from am? Explore [Awesome Copilot](https://github.com/github/awesome-copilot?WT.mc_id=academic-105485-koreyst) — community-contributed collection of instructions, agents, skills, and configurations wey go help yu make di most of GitHub Copilot.

Go to Lesson 11, where we go look how to [integrate Generative AI with Function Calling](../11-integrating-with-function-calling/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->