# How to Contribute

Dis project dey welcome contributions and suggestions. Most contributions need you to
agree to a Contributor License Agreement (CLA) wey dey declare say you get right to
and you really dey give us the rights to use wetin you contribute. For more details, visit
<https://cla.microsoft.com>.

> Important: when you dey translate text for dis repo, abeg make sure say you no use machine translation. We go verify translations through the community, so abeg only volunteer to translate languages wey you sabi well.

When you submit pull request, CLA-bot go automatically check whether you need
to provide CLA and label the PR well (for example, label or comment). Just follow the
instructions wey the bot provide. Na only once you go need do dis across all repositories wey dey use our CLA.

## Code of Conduct

Dis project don adopt the [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
For more information, read the [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) or contact [opencode@microsoft.com](mailto:opencode@microsoft.com) if you get any other questions or comments.

## Question or Problem?

Abeg no open GitHub issues for general support questions, because make you use the GitHub list for feature requests and bug reports. Dis go make am easier for us to track real issues or bugs from the code and keep general discussion separate from the code itself.

## Typos, Issues, Bugs and Contributions

Anytime you dey submit changes to the Generative AI for Beginners repository, abeg follow these recommendations.

* Always fork the repository to your own account before you make any changes
* No combine plenty changes into one pull request. For example, submit any bug fix and documentation updates as separate PRs
* If your pull request get merge conflicts, make sure say you update your local main to mirror wetin dey in the main repository before you make any changes
* If you dey submit translation, abeg create one PR for all the translated files, because we no dey accept partial translations for the content
* If you dey submit typo fix or documentation fix, you fit combine the changes into one PR where e make sense

## Editorial scope and third-party products

Dis curriculum focus on Microsoft technologies and open standards wey no depend on any vendor. Contributions suppose get clear educational purpose and no suppose mainly aim to introduce or promote any third-party commercial product, hosted service, model router, SDK, MCP server, or other offering wey belong to one vendor.

Dem fit mention open-source software and third-party dependencies when dem dey necessary to explain open standard or interoperability scenario, dem present dem in neutral way, and dem no focus on any vendor product or hosted endpoint. If your proposed contribution include product or service wey belong to one vendor, open issue and get maintainer approval before you submit pull request.

Contributors must disclose any relevant employment, ownership, sponsorship, or other connection to any product or service wey dem mention for their contribution. No include pricing, performance, security, privacy, or comparison claims wey no get support. Runnable examples no suppose send learner data or carry out public actions through external third-party service by default.

## General Guidance for writing

- Make sure say you put all your URLs inside square brackets followed by parenthesis, with no extra spaces around or inside dem `[]()`.
- Make sure say any relative link (meaning links to other files and folders inside the repository) start with `./` wey dey point to file or folder wey dey inside the current working directory or `../` wey dey point to file or folder wey dey inside parent working directory.
- Make sure say any relative link (meaning links to other files and folders inside the repository) get tracking ID (meaning `?` or `&` then `wt.mc_id=` or `WT.mc_id=`) for the end. Links wey go inside the generated `translations/` directory no need tracking IDs, but dem still must point to files wey dey exist.
- Make sure say any URL from these domains _github.com, microsoft.com, visualstudio.com, aka.ms, and azure.com_ get tracking ID (meaning `?` or `&` then `wt.mc_id=` or `WT.mc_id=`) for the end.
- Make sure say your links no get locale for any specific country (meaning `/en-us/` or `/en/`).
- Make sure say you store all images inside the `./images` folder.
- Make sure say image names describe wetin dey inside dem, using English characters, numbers, and dashes.

## GitHub Workflows

For PDF export setup and TypeScript dependency maintenance, see
[Repository tooling](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

When you submit pull request, four different workflows go start to check say you follow the rules above.
Just follow the instructions wey dey here to pass the workflow checks.

- [Check Broken Relative Paths](#check-broken-relative-paths)
- [Check Paths Have Tracking](#check-paths-have-tracking)
- [Check URLs Have Tracking](#check-urls-have-tracking)
- [Check URLs Don't Have Locale](#check-urls-dont-have-locale)

### Check Broken Relative Paths

Dis workflow dey make sure say all relative paths in your files dey work.
Dem dey deploy dis repository to GitHub pages, so you need take care well when you dey type the links wey connect everything, so you no go direct anybody to wrong place.

To make sure say your links dey work well, just use VS code to check am.

For example, when you hover over any link for your files, e go prompt you to follow the link by pressing **ctrl + click**

![Screenshot of VS code prompt to follow link when you hover over am](../../translated_images/pcm/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

If you click link and e no work locally, e go surely trigger the workflow and e no go work for GitHub.

To fix dis issue, try type the link with help from VS code.

When you type `./` or `../` VS code go prompt you to choose from the available options based on wetin you type.

![Screenshot of VS code selecting relative path from pop-up list](../../translated_images/pcm/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Follow the path by clicking the file or folder wey you want, and you go know say your path no dey broken.

After you add the correct relative path, save and push your changes; the workflow go start again to check your changes.
If you pass the check, you don finish.

### Check Paths Have Tracking

Dis workflow dey make sure say relative paths get tracking IDs, except links wey go inside the generated `translations/` directory. The broken-path check still dey validate those translation targets.
Dem dey deploy dis repository to GitHub pages, so we need track movement between the different files and folders.

To make sure say your relative paths get tracking, just check for dis text `?wt.mc_id=` for the end of the path.
If e dey appended to your relative paths, you go pass dis check.

If no be so, you fit get dis error.

![Screenshot of GitHub check comment say paths no get tracking](../../translated_images/pcm/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

To fix dis issue, try open the file path wey the workflow highlight and add tracking ID for the end of the relative paths.

After you add the tracking ID, save and push your changes; the workflow go start again to check your changes.
If you pass the check, you don finish.

### Check URLs Have Tracking

Dis workflow dey make sure say every web URL get tracking.
Everybody fit access dis repository, so you need make sure say you track access to know where the traffic dey come from.

To make sure say your URLs get tracking, just check for dis text `?wt.mc_id=` for the end of the URL.
If e dey appended to your URLs, you go pass dis check.

If no be so, you fit get dis error.

![Screenshot of GitHub check comment say URLs no get tracking](../../translated_images/pcm/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

To fix dis issue, try open the file path wey the workflow highlight and add tracking ID for the end of the URLs.

After you add the tracking ID, save and push your changes; the workflow go start again to check your changes.
If you pass the check, you don finish.

### Check URLs Don't Have Locale

Dis workflow dey make sure say no web URL get locale for any specific country.
Everybody around the world fit access dis repository, so make sure say you no put your country locale inside URLs.

To make sure say your URLs no get country locale, just check for dis text `/en-us/` or `/en/` or any other language locale anywhere inside the URL.
If e no dey inside your URLs, you go pass dis check.

If no be so, you fit get dis error.

![Screenshot of GitHub check comment showing country locale](../../translated_images/pcm/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

To fix dis issue, try open the file path wey the workflow highlight and remove the country locale from the URLs.

After you remove the country locale, save and push your changes; the workflow go start again to check your changes.
If you pass the check, you don finish.

Congratulations! We go get back to you as soon as possible with feedback about your contribution.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->