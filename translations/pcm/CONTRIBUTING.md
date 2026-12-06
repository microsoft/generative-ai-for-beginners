# Contributing

Dis project dey welcome contributions and suggestions. Most contributions go need make you
agree to Contributor License Agreement (CLA) wey talk say you get di right to,
and really do, give us di rights to use your contribution. For details, visit
<https://cla.microsoft.com>.

> Important: wen you dey translate text for dis repo, abeg make sure say you no use machine translation. We go check di translations with di community, so abeg only volunteer for translations for languages wey you sabi well.

Wen you submit pull request, CLA-bot go automatically find out if you need
provide CLA and go arrange di PR well (like label, comment). Just follow
di instructions wey di bot give. You go only need do dis one time for all di repositories wey use our CLA.

## Code of Conduct

Dis project don adopt the [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
For more info read the [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) or contact [opencode@microsoft.com](mailto:opencode@microsoft.com) if you get more questions or comments.

## Question or Problem?

Abeg no open GitHub issues for general support questions because di GitHub list dey for feature requests and bug reports. This way we fit dey track actual issues or bugs for di code sharp sharp and keep general talk separate from di actual code talk.

## Typos, Issues, Bugs and contributions

Anytime wey you go submit any changes to di Generative AI for Beginners repository, abeg follow dis recommendations.

* Always fork di repository to your own account first before you make your changes
* No combine plenty changes for one pull request. For example, submit any bug fix and documentation updates with separate PRs
* If your pull request show merge conflicts, make sure say you update your local main to match wetin dey inside main repository before you do your modifications
* If you dey submit translation, abeg create one PR for all di translated files because we no dey accept partial translations for di content
* If you dey submit typo or documentation fix, you fit combine modifications for one PR if e make sense

## Editorial scope and third-party products

Dis curriculum focus for Microsoft technologies and vendor-neutral open standards. Contributions suppose get clear educational purpose and dem no suppose mean to mainly bring or promote third-party commercial product, hosted service, model router, SDK, MCP server, or other vendor-specific thing.

Open-source software and third-party dependencies fit dey mentioned if e necessary to explain open standard or interoperability scenario, e go dey presented neutrally, and e no go focus on vendor product or hosted endpoint. If your proposed contribution get vendor-specific product or service, open issue first and get maintainer approval before you submit pull request.

Contributors suppose show any relevant employment, ownership, sponsorship, or other connection with product or service wey dem talk about for their contribution. No put unsupported pricing, performance, security, privacy, or comparative claims. Runnable examples no suppose carry learner data or perform public actions through external third-party service by default.

## General Guidance for writing

- Make sure say all your URLs dey wrapped inside square brackets followed by parenthesis without extra spaces inside or around dem `[]()`.
- Make sure say any relative link (i.e. links to other files and folders for the repository) start with `./` wey talk about file or folder inside current working directory or `../` wey refer to file or folder inside parent working directory.
- Make sure say any relative link (i.e. links to other files and folders for the repository) get tracking ID (like `?` or `&` then `wt.mc_id=` or `WT.mc_id=`) at the end.
- Make sure say any URL from domains like _github.com, microsoft.com, visualstudio.com, aka.ms, and azure.com_ get tracking ID (like `?` or `&` then `wt.mc_id=` or `WT.mc_id=`) at end.
- Make sure say your links no get country specific locale inside (like `/en-us/` or `/en/`).
- Make sure say all images dey stored inside `./images` folder.
- Make sure say di images get descriptive names wit English characters, numbers, and dashes for your image name.

## GitHub Workflows

For setup to export PDF and keep TypeScript dependency, see
[Repository tooling](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Wen you submit pull request, four different workflows go start check if you follow di rules wey I talk.
Just follow di instructions wey dey here to pass di workflow checks.

- [Check Broken Relative Paths](#check-broken-relative-paths)
- [Check Paths Have Tracking](#check-paths-have-tracking)
- [Check URLs Have Tracking](#check-urls-have-tracking)
- [Check URLs Don't Have Locale](#check-urls-dont-have-locale)

### Check Broken Relative Paths

Dis workflow dey make sure say any relative path inside your files dey work well.
Dis repository dey deployed to GitHub pages so you gats dey very careful wen you dey type links wey connect everything so you no go direct anybody go wrong place.

To make sure say your links dey work proper, just use VS code to check am.

For example, wen you hover over any link for your files, you go see prompt to follow the link if you press **ctrl + click**

![VS code follow links screenshot](../../translated_images/pcm/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

If you click link and e no dey work for your machine, then e sure say e go trigger workflow and e no go work for GitHub.

To fix dis wahala, try type the link with help from VS code.

Wen you type `./` or `../`, VS code go prompt you to choose from wetin dey available according to wetin you type.

![VS code select relative path screenshot](../../translated_images/pcm/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Follow di path by clicking di file or folder wey you want and you go sure say your path no dey broken.

Once you add di correct relative path, save am, and push your changes, the workflow go run again to check your changes.
If you pass di check, then you good to go.

### Check Paths Have Tracking

Dis workflow dey make sure say any relative path get tracking inside am.
Dis repository dey deployed to GitHub pages so we need track how people move between different files and folders.

To make sure your relative paths get tracking, just check for this text `?wt.mc_id=` at the end of di path.
If e dey your relative paths, you go pass dis check.

If not, you fit get dis error.

![GitHub check paths missing tracking comment screenshot](../../translated_images/pcm/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

To fix am, try open di file path wey workflow highlight and add tracking ID for end of your relative paths.

Once you add tracking ID, save am and push your changes, workflow go run again to verify.
If you pass di check, you good to go.

### Check URLs Have Tracking

Dis workflow dey make sure say any web URL get tracking inside am.
Dis repository dey open for everybody so you need make sure say you dey track access to know where traffic dey come from.

To make sure your URLs get tracking, just check for this text `?wt.mc_id=` at di end of URL.
If e dey your URLs, you go pass dis check.

If no, you fit get dis kind error.

![GitHub check urls missing tracking comment screenshot](../../translated_images/pcm/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

To fix am, open di file path wey workflow highlight and add tracking ID at end of URLs.

When you add tracking ID, save am and push changes, workflow go run again to verify.
If you pass di check, you good to go.

### Check URLs Don't Have Locale

Dis workflow dey make sure say any web URL no get country specific locale inside am.
Dis repository dey open to everybody worldwide so no put your country locale for URLs.

To make sure your URLs no get country locale, check if dem get dis text `/en-us/` or `/en/` or any language locale anywhere for di URL.
If dem no get am for your URLs, you go pass dis check.

If dem get am, you fit see dis kind error.

![GitHub check country locale comment screenshot](../../translated_images/pcm/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

To fix dis, open di file path wey workflow highlight and commot country locale from URLs.

After you commot country locale, save am and push your changes, workflow go run again to verify.
If you pass di check, you good to go.

Congratulations! We go quick reach you back with feedback about your contribution.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->