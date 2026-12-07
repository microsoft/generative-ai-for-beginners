# Mga tool ng repositoryo

## I-export ang kurikulum bilang PDF

Gumamit ng Node.js 22 o mas bago. Mula sa root ng repositoryo, patakbuhin ang:

```shell
npm ci
npm run pdf:install
npm run convert
```

Sa Linux, maaaring mangailangan din ang Playwright ng mga system dependency ng browser. I-install ang mga ito
gamit ang `npx playwright install --with-deps chromium`.

Binabasa ng converter ang mga link ng kabanata sa Markdown sa `docs/_sidebar.md`, ayon sa pagkakasunod-sunod,
at isinusulat ang `pdf/readme.pdf`. I-edit ang `docsifytopdf.js` upang baguhin ang mga file ng nilalaman,
output path, mga margin sa pag-print, o media mode. Nire-resolve ang mga kaugnay na larawan ng kabanata mula sa
orihinal na mga direktoryo ng mga ito. Palaging inaalis ang pansamantalang HTML, kahit pumalya.

Gumagamit ang pag-export ng Markdown-it at Chromium ng Playwright sa halip na hindi na ginagamit na
toolchain na docsify-to-pdf. Naka-disable ang JavaScript sa nire-render na dokumento.

## Mga dependency ng aralin sa TypeScript

Nangangailangan ang mga app ng aralin sa TypeScript ng Node.js 20 o 22 at mas bago. Pansamantala nilang
ino-override ang dependency na minimatch lang ng nodemon, sa bersiyong 11.0.8 o mas bago, dahil
humihiling pa rin ang nodemon 3.1.14 ng bulnerableng bersiyong 10. Alisin ang override kapag
sinusuportahan na ng nodemon ang isang na-patch na bersiyon ng minimatch sa upstream.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->