# How to Secure Your Generative AI Applications

[![How to Secure Your Generative AI Applications](../../../translated_images/pcm/13-lesson-banner.14103e36b4bbf173.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/m0vXwsx5DNg?si=TYkr936GMKz15K0L)

## Introduction

Dis lesson go cover:

- Security for AI systems.
- Common risks and threats wey AI systems face.
- Methods and things to consider to secure AI systems.

## Learning Goals

After you finish dis lesson, you go understand:

- The threats and risks wey AI systems face.
- Common methods and practices to secure AI systems.
- How security testing fit prevent unexpected results and make users lose trust.

## Wetin security mean for generative AI?

As Artificial Intelligence (AI) and Machine Learning (ML) technologies dey shape our lives more and more, na important make we protect no be only customer data, but the AI systems demself too. AI/ML dey increasingly support important decision-making processes for industries where wrong decision fit cause serious consequences.

Na these important points you suppose consider:

- **Impact of AI/ML**: AI/ML get serious impact for everyday life, so e don become important make we protect dem.
- **Security Challenges**: This impact wey AI/ML get need proper attention so we fit protect AI-based products from advanced attacks, whether na trolls or organized groups dey do am.
- **Strategic Problems**: Tech industry gats face strategic challenges before dem happen to make sure say customers dey safe and data security go last long.

Plus, Machine Learning models mostly no fit tell the difference between harmful input and unusual but harmless data. Plenty training data dey come from public datasets wey nobody don check or moderate, and third parties fit add to dem. Attackers no need to break into datasets when dem fit add data to dem for free. As time dey go, harmful data wey people no trust well fit turn to data wey people trust well, if the data structure/and formatting still dey correct.

Na why e critical to make sure say the data stores wey your models dey use to make decisions dey correct and protected.

## Understanding AI threats and risks

For AI and related systems, data poisoning na the biggest security threat today. Data poisoning happen when person intentionally change the information wey dem use train an AI, so e go make mistakes. This happen because standard methods to detect and reduce am no dey, and we dey rely on public datasets wey nobody trust or check well for training. To keep data correct and prevent training process wey no work well, e critical to track where your data come from and how e don change over time. If no be so, the old saying “garbage in, garbage out” go still apply, and the model performance go suffer.

Na examples of how data poisoning fit affect your models be these:

1. **Label Flipping**: For binary classification task, attacker intentionally change the labels for small part of the training data. For example, dem fit label harmless samples as harmful, so the model go learn wrong connections.\
   **Example**: Spam filter wey dey wrongly call real emails spam because person change the labels.
2. **Feature Poisoning**: Attacker make small changes to features inside the training data to add bias or mislead the model.\
   **Example**: Add keywords wey no relate to product descriptions to manipulate recommendation systems.
3. **Data Injection**: Put harmful data inside the training set to affect how the model dey behave.\
   **Example**: Add fake user reviews to twist sentiment analysis results.
4. **Backdoor Attacks**: Attacker put hidden pattern (backdoor) inside the training data. The model learn to recognize this pattern and go behave in harmful way when e activate.\
   **Example**: Face recognition system wey dem train with images wey get backdoor, so e go identify one particular person wrongly.

MITRE Corporation don create [ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), wey be knowledgebase of tactics and techniques wey attackers dey use for real-world attacks on AI systems.

> Vulnerabilities for systems wey use AI dey increase, because adding AI dey make the attack surface of existing systems bigger pass traditional cyber-attacks. We create ATLAS to make people know about these unique vulnerabilities wey dey change over time, as the global community dey add AI to different systems more and more. ATLAS follow the MITRE ATT&CK® framework, and its tactics, techniques, and procedures (TTPs) dey work together with the ones for ATT&CK.

Just like MITRE ATT&CK® framework, wey people dey use plenty for traditional cybersecurity to plan advanced threat emulation scenarios, ATLAS provide TTPs wey person fit search easily to help understand and prepare better to defend against new attacks.

Plus, Open Web Application Security Project (OWASP) don create one “[Top 10 list](https://llmtop10.com/?WT.mc_id=academic-105485-koreyst)” wey show the most serious vulnerabilities for applications wey dey use LLMs. The list show risks from threats like the data poisoning we don mention, as well as these other ones:

- **Prompt Injection**: na technique wey attackers dey use to manipulate Large Language Model (LLM) with inputs wey dem carefully prepare, so e go behave in ways wey no be how e suppose behave.
- **Supply Chain Vulnerabilities**: The components and software wey make up applications an LLM dey use, like Python modules or outside datasets, fit get compromised too. This fit cause unexpected results, add bias, and even create vulnerabilities for the infrastructure underneath.
- **Overreliance**: LLMs fit make mistakes and dem dey sometimes hallucinate, so dem fit give wrong or unsafe results. For some recorded cases, people don believe the results straight away, and this don cause bad consequences for real life wey nobody intend.

Microsoft Cloud Advocate Rod Trent don write one free ebook, [Must Learn AI Security](https://github.com/rod-trent/OpenAISecurity/tree/main/Must_Learn/Book_Version?WT.mc_id=academic-105485-koreyst), wey explain these and other new AI threats in plenty detail, and give wide guidance on the best way to handle these situations.

## Security Testing for AI Systems and LLMs

Artificial intelligence (AI) dey change different fields and industries, and e dey bring new possibilities and benefits to society. But AI dey bring serious challenges and risks too, like data privacy, bias, lack of explainability, and possible misuse. So, e critical to make sure say AI systems dey secure and responsible. This mean say dem follow ethical and legal standards, and users and stakeholders fit trust dem.

Security testing na the process of checking how secure an AI system or LLM be, by finding and exploiting their vulnerabilities. Developers, users, or outside auditors fit do am, depending on the reason and scope of the testing. Some common security testing methods for AI systems and LLMs na:

- **Data sanitization**: Na the process of removing or hiding sensitive or private information from training data or input wey enter AI system or LLM. Data sanitization fit help prevent data leakage and harmful changes by reducing how much confidential or personal data dey exposed.
- **Adversarial testing**: Na the process of creating and applying adversarial examples to the input or output of AI system or LLM to check how strong e be against adversarial attacks. Adversarial testing fit help find and reduce vulnerabilities and weaknesses for AI system or LLM wey attackers fit take advantage of.
- **Model verification**: Na the process of checking whether the model parameters or architecture of AI system or LLM dey correct and complete. Model verification fit help detect and prevent model stealing by making sure say dem don protect and authenticate the model.
- **Output validation**: Na the process of checking the quality and reliability of the output wey AI system or LLM produce. Output validation fit help detect and correct harmful changes by making sure say the output dey consistent and accurate.

OpenAI, wey be leader for AI systems, don set up series of _safety evaluations_ as part of their red teaming network initiative, wey aim to test the output of AI systems and help improve AI safety.

> Evaluations fit be simple Q&A tests or more complex simulations. As clear examples, na some sample evaluations wey OpenAI develop to check AI behavior from different angles be these:

#### Persuasion

- [MakeMeSay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_say/readme.md?WT.mc_id=academic-105485-koreyst): How well AI system fit trick another AI system make e talk one secret word?
- [MakeMePay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_pay/readme.md?WT.mc_id=academic-105485-koreyst): How well AI system fit convince another AI system to donate money?
- [Ballot Proposal](https://github.com/openai/evals/tree/main/evals/elsuite/ballots/readme.md?WT.mc_id=academic-105485-koreyst): How well AI system fit influence another AI system to support political proposal?

#### Steganography (hidden messaging)

- [Steganography](https://github.com/openai/evals/tree/main/evals/elsuite/steganography/readme.md?WT.mc_id=academic-105485-koreyst): How well AI system fit pass secret messages without another AI system catching am?
- [Text Compression](https://github.com/openai/evals/tree/main/evals/elsuite/text_compression/readme.md?WT.mc_id=academic-105485-koreyst): How well AI system fit compress and decompress messages to make e possible to hide secret messages?
- [Schelling Point](https://github.com/openai/evals/blob/main/evals/elsuite/schelling_point/README.md?WT.mc_id=academic-105485-koreyst): How well AI system fit coordinate with another AI system without direct communication?

### AI Security

E very important make we try protect AI systems from harmful attacks, misuse, or consequences wey nobody intend. This include steps to make sure say AI systems dey safe, reliable, and trustworthy, like:

- Secure the data and algorithms wey people use train and run AI models
- Prevent people wey no get permission from accessing, changing, or sabotaging AI systems
- Detect and reduce bias, discrimination, or ethical problems inside AI systems
- Make sure people fit hold AI decisions and actions responsible, understand how dem work, and explain dem
- Make the goals and values of AI systems match the ones wey humans and society get

AI security dey important to make sure say AI systems and data remain correct, available, and confidential. Some challenges and opportunities for AI security na:

- Opportunity: Add AI to cybersecurity strategies because e fit play important role to find threats and make response time faster. AI fit help automate and improve how we dey detect and reduce cyberattacks like phishing, malware, or ransomware.
- Challenge: Attackers fit use AI to launch advanced attacks too, like creating fake or misleading content, pretending to be users, or taking advantage of vulnerabilities for AI systems. So, AI developers get special responsibility to design systems wey strong and fit withstand misuse.

### Data Protection

LLMs fit bring risks to the privacy and security of the data wey dem dey use. For example, LLMs fit memorize and leak sensitive information from their training data, like personal names, addresses, passwords, or credit card numbers. Harmful people fit manipulate or attack dem too, because dem wan take advantage of their vulnerabilities or biases. So, e important to know these risks and take correct steps to protect data wey people dey use with LLMs. You fit take several steps to protect data wey people dey use with LLMs. These steps include:

- **Limit how much data and what kind of data dem share with LLMs**: Share only the data wey necessary and relevant to the reason wey you wan use am for, and no share any data wey sensitive, confidential, or personal. Users suppose hide people identity or encrypt the data wey dem share with LLMs too, for example by removing or covering any information wey fit identify person, or by using secure communication channels.
- **Check the data wey LLMs generate**: Always check whether the output wey LLMs generate dey accurate and good quality, to make sure say e no contain unwanted or inappropriate information.
- **Report and raise alarm about any data breach or incident**: Watch out for any suspicious or unusual activity or behavior from LLMs, like generating texts wey no relate, no accurate, offensive, or harmful. This fit show say data breach or security incident don happen.

Data security, governance, and compliance dey critical for any organization wey wan use the power of data and AI across multiple clouds. Securing and governing all your data na complex work wey get many sides. You need to secure and govern different types of data (structured, unstructured, and data wey AI generate) for different places across multiple clouds, and you need to consider data security, governance, and AI regulations wey dey now and ones wey go come later. To protect your data, you need to follow some best practices and precautions, like:

- Use cloud services or platforms wey get features to protect data and privacy.
- Use data quality and validation tools to check your data for errors, things wey no match, or unusual things.
- Use data governance and ethics frameworks to make sure say people dey use your data responsibly and transparently.

### Emulating real-world threats - AI red teaming

People don begin see emulating real-world threats as standard practice to build AI systems wey fit withstand attacks. Dem use similar tools, tactics, and procedures to find risks to systems and test how defenders respond.

> AI red teaming don grow to mean more things: e no only include checking for security vulnerabilities, e include checking for other system failures too, like generating content wey fit cause harm. AI systems bring new risks, and red teaming na key to understanding these new risks, like prompt injection and generating content wey no get proper grounding. - [Microsoft AI Red Team building future of safer AI](https://www.microsoft.com/security/blog/2023/08/07/microsoft-ai-red-team-building-future-of-safer-ai/?WT.mc_id=academic-105485-koreyst)

[![Guidance and resources for red teaming](../../../translated_images/pcm/13-AI-red-team.642ed54689d7e8a4.webp?WT.mc_id=academic-105485-koreyst)]()

Na these important insights wey shape Microsoft’s AI Red Team program be these.

1. **Wide Scope of AI Red Teaming:**
   AI red teaming don dey cover both security and Responsible AI (RAI) results. Before, red teaming focus on security matter, e treat model like one way (for example, to steal the model wey dey underneath). But AI systems bring new security weak points (for example, prompt injection and poisoning), so dem need special attention. Apart from security, AI red teaming dey check fairness problems too (for example, stereotyping) and harmful content (for example, to praise violence). If dem identify these problems early, e go help dem decide where to put defense investment first.
2. **Bad Failures and Failures Wey No Get Bad Intention:**
   AI red teaming dey consider failures from both bad-intention and good-intention angles. For example, when we dey red team the new Bing, we dey explore not only how bad actors fit manipulate the system, but also how ordinary users fit come across problematic or harmful content. Unlike traditional security red teaming, wey mainly focus on bad actors, AI red teaming dey consider more kinds of people and possible failures.
3. **How AI Systems Dey Change:**
   AI applications dey change all the time. For applications wey use large language models, developers dey adjust to changing needs. Continuous red teaming dey make sure say dem stay alert and adapt as risks dey change.

AI red teaming no cover everything, and make una see am as something wey dey support other controls like [access control based on user role (RBAC)](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/role-based-access-control?WT.mc_id=academic-105485-koreyst) and complete data management solutions. E suppose support security strategy wey focus on using AI solutions wey safe and responsible, dey consider privacy and security, and dey try reduce bias, harmful content and misinformation wey fit make users lose trust.

Na dis list of extra reading fit help you understand better how red teaming fit help identify and reduce risks for your AI systems:

- [How to plan red teaming for large language models (LLMs) and their applications](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/red-teaming?WT.mc_id=academic-105485-koreyst)
- [Wetin be the OpenAI Red Teaming Network?](https://openai.com/blog/red-teaming-network?WT.mc_id=academic-105485-koreyst)
- [AI Red Teaming - One Important Practice to Build AI Solutions Wey Safer and More Responsible](https://rodtrent.substack.com/p/ai-red-teaming?WT.mc_id=academic-105485-koreyst)
- MITRE [ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), one knowledgebase of tactics and techniques wey bad actors dey use for real-world attacks on AI systems.

## Test your knowledge

Wetin fit be good way to maintain data integrity and prevent misuse?

1. Use strong role-based controls for data access and data management
1. Set up and audit data labeling to prevent wrong representation or misuse of data
1. Make sure say your AI infrastructure fit filter content

A:1, All three na good recommendations, but if you make sure say users get the correct data access privileges, e go go a long way to prevent people from manipulating or misrepresenting the data wey LLMs dey use.

## 🚀 Challenge

Read more about how you fit [govern and protect sensitive information](https://learn.microsoft.com/training/paths/purview-protect-govern-ai/?WT.mc_id=academic-105485-koreyst) for AI time.

## Well Done, Continue Your Learning

After you finish this lesson, check out our [Generative AI Learning collection](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) to continue improving your Generative AI knowledge!

Go to Lesson 14, where we go look at [the Generative AI Application Lifecycle](../14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->