# Repository tooling

## Export di curriculum go PDF

Use Node.js 22 or later. From di repository root, run:

```shell
npm ci
npm run pdf:install
npm run convert
```

For Linux, Playwright fit also need browser system dependencies. Install dem
with `npx playwright install --with-deps chromium`.

Di converter dey read di Markdown chapter links for `docs/_sidebar.md`, in order,
and e dey write `pdf/readme.pdf`. Edit `docsifytopdf.js` to change di contents files,
output path, print margins, or media mode. Relative chapter images go resolve from
their original directories. Temporary HTML dey always remove, even if e fail.

Di export use Markdown-it and Playwright's Chromium instead of di retired
docsify-to-pdf toolchain. JavaScript inside di rendered document no dey work.

## TypeScript lesson dependencies

Di TypeScript lesson apps go need Node.js 20 or 22 and later. Dem go temporarily
override only nodemon's minimatch dependency to version 11.0.8 or later because
nodemon 3.1.14 still dey request di vulnerable version 10. Remove di override once
nodemon support patched minimatch version upstream.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->