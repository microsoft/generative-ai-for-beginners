# Repository tooling

## Export the curriculum to PDF

Use Node.js 22 or later. From the repository root, run:

```shell
npm ci
npm run pdf:install
npm run convert
```

On Linux, Playwright might also require browser system dependencies. Install them
with `npx playwright install --with-deps chromium`.

The converter reads the Markdown chapter links in `docs/_sidebar.md`, in order,
and writes `pdf/readme.pdf`. Edit `docsifytopdf.js` to change the contents files,
output path, print margins, or media mode. Relative chapter images resolve from
their original directories. Temporary HTML is always removed, including on failure.

The export uses Markdown-it and Playwright's Chromium instead of the retired
docsify-to-pdf toolchain. JavaScript in the rendered document is disabled.

## TypeScript lesson dependencies

The TypeScript lesson apps require Node.js 20 or 22 and later. They temporarily
override only nodemon's minimatch dependency to version 11 because nodemon 3.1.14
still requests version 10. Keep every locked minimatch copy at version 11.0.10 or
later, including glob's transitive dependency, which the nodemon override does not
cover. Versions 11.0.6 through 11.0.9 are affected by
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Remove the override when nodemon supports a patched minimatch version upstream.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->