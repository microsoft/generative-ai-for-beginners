# How to Contribute

Dis project dey welcome contributions and suggestions. Most contributions need make you
agree to Contributor License Agreement (CLA) wey dey show say you get right to,
and you really dey give us di rights to use wetin you contribute. For details, visit
<https://cla.microsoft.com>.

> Important: when you dey translate text for dis repo, abeg make sure say you no use machine translation. We go verify translations through di community, so abeg volunteer only to translate languages wey you sabi well.

When you submit pull request, CLA-bot go automatically check whether you need
to provide CLA and mark di PR properly (for example, label, comment). Just follow di
instructions wey di bot provide. Na only once you go need do dis across all repositories wey dey use our CLA.

## Code of Conduct

Dis project don adopt di [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
For more information, read di [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) or contact [opencode@microsoft.com](mailto:opencode@microsoft.com) if you get any other questions or comments.

## Question or Problem?

Abeg no open GitHub issues for general support questions, because make GitHub list dey used for feature requests and bug reports. Dis one go make am easier for us to track real issues or bugs from di code and keep general discussion separate from di code itself.

## Typos, Issues, Bugs and Contributions

Anytime you dey submit any changes to di Generative AI for Beginners repository, abeg follow dese recommendations.

* Always fork di repository go your own account before you make your changes
* No join plenty changes inside one pull request. For example, submit any bug fix and documentation updates with separate PRs
* If your pull request show merge conflicts, make sure say you update your local main make e match wetin dey di main repository before you make your changes
* If you dey submit translation, abeg create one PR for all di translated files, because we no dey accept partial translations for di content
* If you dey submit typo or documentation fix, you fit join changes inside one PR when e make sense

## Editorial Scope and Third-party Products

Dis curriculum dey focus on Microsoft technologies and vendor-neutral open standards. Contributions suppose get clear educational purpose and no suppose mainly aim to introduce or promote third-party commercial product, hosted service, model router, SDK, MCP server, or any other vendor-specific offering.

Person fit mention open-source software and third-party dependencies when dem necessary to explain open standard or interoperability situation, dem dey present neutrally, and dem no dey focus on one vendor product or hosted endpoint. If your proposed contribution include vendor-specific product or service, open issue and get approval from maintainer before you submit pull request.

Contributors must disclose any relevant employment, ownership, sponsorship, or other connection dem get with any product or service wey dem mention for dia contribution. No include pricing, performance, security, privacy, or comparison claims wey no get support. Runnable examples no suppose send learner data or carry out public actions through external third-party service by default.

## General Guide for Writing

- Make sure say you put all your URLs inside square brackets followed by parenthesis, with no extra spaces around dem or inside dem `[]()`.
- Make sure say any relative link (meaning links to other files and folders for di repository) start with `./` wey dey point to file or folder wey dey inside di current working directory or `../` wey dey point to file or folder wey dey inside parent working directory.
- Make sure say any relative link (meaning links to other files and folders for di repository) get tracking ID (meaning `?` or `&` then `wt.mc_id=` or `WT.mc_id=`) for di end. Links wey go inside di generated `translations/` directory no need tracking IDs, but dem still must point to files wey dey exist.
- Make sure say any URL from dese domains _github.com, microsoft.com, visualstudio.com, aka.ms, and azure.com_ get tracking ID (meaning `?` or `&` then `wt.mc_id=` or `WT.mc_id=`) for di end.
- Make sure say your links no get country-specific locale inside dem (meaning `/en-us/` or `/en/`).
- Make sure say all images dey stored inside di `./images` folder.
- Make sure say di image names dey descriptive and use English characters, numbers, and dashes.

## GitHub Workflows

For PDF export setup and TypeScript dependency maintenance, see
[Repository tooling](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

When you submit pull request, four different workflows go start to check say you follow di rules above.
Just follow di instructions wey dey listed here to pass di workflow checks.

- [Check Broken Relative Paths](#check-broken-relative-paths)
- [Check Paths Have Tracking](#check-paths-have-tracking)
- [Check URLs Have Tracking](#check-urls-have-tracking)
- [Check URLs Don't Have Locale](#check-urls-dont-have-locale)

### Check Broken Relative Paths

Dis workflow dey make sure say any relative path for your files dey work.
Dis repository dey published on GitHub pages, so you need take extra care when you type links wey join everything together, make you no direct anybody go wrong place.

To make sure say your links dey work well, just use VS code to check dem.

For example, when you hover over any link for your files, you go get prompt to follow di link by pressing **ctrl + click**

![VS code screenshot wey show how to follow links](../../translated_images/pcm/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

If you click link and e no work locally, e go surely trigger di workflow and e no go work on GitHub.

To fix dis issue, try type di link with help from VS code.

As you dey type `./` or `../` VS code go prompt you make you choose from di available options based on wetin you don type.

![VS code screenshot wey show how to select relative path from list](../../translated_images/pcm/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Follow di path by clicking di file or folder wey you want, and you go know say your path no dey broken.

After you add di correct relative path, save and push your changes. Di workflow go start again to check your changes.
If you pass di check, you don ready to continue.

### Check Paths Have Tracking

Dis workflow dey make sure say relative paths get tracking IDs, except links wey go inside di generated `translations/` directory. Di broken-path check still dey verify dose translation targets.
Dis repository dey published on GitHub pages, so we need track movement between di different files and folders.

To make sure say your relative paths get tracking, just check for dis text `?wt.mc_id=` for di end of di path.
If e dey attached to your relative paths, you go pass dis check.

If e no dey there, you fit get dis error.

![GitHub screenshot of comment wey show paths no get tracking](../../translated_images/pcm/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

To fix dis issue, try open di file path wey di workflow highlight and add di tracking ID for di end of di relative paths.

After you add di tracking ID, save and push your changes. Di workflow go start again to check your changes.
If you pass di check, you don ready to continue.

### Check URLs Have Tracking

Dis workflow dey make sure say every web URL get tracking inside am.
Dis repository dey available to everybody, so you need make sure say you track access to know where di traffic dey come from.

To make sure say your URLs get tracking, just check for dis text `?wt.mc_id=` for di end of di URL.
If e dey attached to your URLs, you go pass dis check.

If e no dey there, you fit get dis error.

![GitHub screenshot of comment wey show URLs no get tracking](../../translated_images/pcm/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

To fix dis issue, try open di file path wey di workflow highlight and add di tracking ID for di end of di URLs.

After you add di tracking ID, save and push your changes. Di workflow go start again to check your changes.
If you pass di check, you don ready to continue.

### Check URLs Don't Have Locale

Dis workflow dey make sure say web URLs no get country-specific locale inside dem.
Dis repository dey available to everybody around di world, so make sure say you no put your country locale inside URLs.

To make sure say your URLs no get country locale inside dem, just check for dis text `/en-us/` or `/en/` or any other language locale anywhere inside di URL.
If e no dey inside your URLs, you go pass dis check.

If e dey there, you fit get dis error.

![GitHub screenshot of comment wey show country locale added to URL](../../translated_images/pcm/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

To fix dis issue, try open di file path wey di workflow highlight and remove di country locale from di URLs.

After you remove di country locale, save and push your changes. Di workflow go start again to check your changes.
If you pass di check, you don ready to continue.

Congratulations! We go get back to you as soon as we fit with feedback about wetin you contribute.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->