# Mga tool ng repositoryo

## I-export ang kurikulum bilang PDF

Gumamit ng Node.js 22 o mas bago. Mula sa ugat ng repository, patakbuhin:

```shell
npm ci
npm run pdf:install
npm run convert
```

Sa Linux, maaaring mangailangan din ang Playwright ng mga dependency ng browser sa system. I-install ang mga ito
gamit ang `npx playwright install --with-deps chromium`.

Binabasa ng converter ang mga link ng kabanata sa Markdown sa `docs/_sidebar.md`, ayon sa pagkakasunod-sunod,
at isinusulat ang `pdf/readme.pdf`. I-edit `docsifytopdf.js` upang baguhin ang mga file ng nilalaman,
landas ng output, mga margin sa pag-print, o mode ng media. Niresolba ang mga relatibong larawan ng kabanata mula sa
kanilang orihinal na direktoryo. Palaging inaalis ang pansamantalang HTML, kahit mabigo ang proseso.

Gumagamit ang pag-export ng Markdown-it at Chromium ng Playwright sa halip na retiradong
toolchain ng docsify-to-pdf. Naka-disable ang JavaScript sa ni-render na dokumento.

## Mga dependency ng aralin sa TypeScript

Nangangailangan ang mga app ng aralin sa TypeScript ng Node.js 20 o 22 at mas bago. Pansamantala nilang
ino-override ang dependency na minimatch lang ng nodemon sa bersyon 11 dahil bersyon 10 pa rin ang hinihingi ng nodemon 3.1.14.
Panatilihing nasa bersyon 11.0.10 o mas bago ang bawat naka-lock na kopya ng minimatch,
kasama ang transitive na dependency ng glob, na hindi saklaw ng override para sa nodemon
at apektado ng
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Alisin ang override kapag sinusuportahan na ng nodemon ang isang na-patch na bersyon ng minimatch sa upstream.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->