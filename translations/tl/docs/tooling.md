# Mga kagamitan para sa repositoryo

## I-export ang kurikulum bilang PDF

Gumamit ng Node.js 22 o mas bago. Mula sa root ng repositoryo, patakbuhin ang:

```shell
npm ci
npm run pdf:install
npm run convert
```

Sa Linux, maaaring kailanganin din ng Playwright ang mga dependency ng browser sa system. I-install ang mga ito
gamit ang `npx playwright install --with-deps chromium`.

Binabasa ng converter ang mga link ng kabanata sa Markdown sa `docs/_sidebar.md`, nang sunod-sunod,
at isinusulat ang `pdf/readme.pdf`. I-edit ang `docsifytopdf.js` para baguhin ang mga content file,
output path, mga margin sa pag-print, o media mode. Nire-resolve ang mga kaugnay na larawan ng kabanata mula sa
orihinal nilang mga direktoryo. Palaging inaalis ang pansamantalang HTML, kahit mabigo ang proseso.

Gumagamit ang pag-export ng Markdown-it at Chromium ng Playwright sa halip na ng hindi na ginagamit na
toolchain ng docsify-to-pdf. Naka-disable ang JavaScript sa na-render na dokumento.

## Mga dependency ng mga aralin sa TypeScript

Nangangailangan ng Node.js 20 o 22 at mas bago ang mga app ng aralin sa TypeScript. Pansamantala lamang nilang
ino-override ang dependency na minimatch ng nodemon upang maging bersyon 11 dahil hinihiling pa rin ng nodemon 3.1.14 ang bersyon 10. Panatilihing bersyon 11.0.10 o mas bago ang bawat naka-lock na kopya ng minimatch,
kabilang ang transitive dependency ng glob, na hindi sinasaklaw ng override ng nodemon. Apektado ang mga bersyong 11.0.6 hanggang 11.0.9 ng
hindi sinasaklaw. Apektado ng
ang mga bersyong 11.0.6 hanggang 11.0.9
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Alisin ang override kapag sinusuportahan na ng nodemon ang isang na-patch na bersyon ng minimatch sa upstream.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->