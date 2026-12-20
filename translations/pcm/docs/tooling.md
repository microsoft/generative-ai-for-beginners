# Tools for the repository

## Export the curriculum to PDF

Use Node.js 22 or newer. From the repository root, run:

```shell
npm ci
npm run pdf:install
npm run convert
```

For Linux, Playwright fit still need browser system dependencies. Install dem
using `npx playwright install --with-deps chromium`.

The converter dey read the Markdown chapter links wey dey inside `docs/_sidebar.md`, in order,
and e dey write `pdf/readme.pdf`. Edit `docsifytopdf.js` to change the contents files,
output path, print margins, or media mode. Images for chapters wey use relative paths dey resolve from
their original folders. E always dey remove temporary HTML, even if something fail.

The export dey use Markdown-it and Playwright's Chromium instead of the old
docsify-to-pdf toolchain. JavaScript no dey run for the rendered document.

## TypeScript lesson dependencies

The TypeScript lesson apps need Node.js 20 or 22 and newer. Dem temporarily
override only nodemon's minimatch dependency to version 11 because nodemon 3.1.14
still dey request version 10. Make sure every locked minimatch copy na version 11.0.10 or
newer, including glob's transitive dependency, wey the nodemon override no
cover. Versions 11.0.6 through 11.0.9 dey affected by
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Remove the override when nodemon supports a patched minimatch version upstream.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->