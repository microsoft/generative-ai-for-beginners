# Zana za hazina ya msimbo

## Hamisha mtaala hadi PDF

Tumia Node.js 22 au matoleo mapya zaidi. Kutoka kwenye mzizi wa hazina, endesha:

```shell
npm ci
npm run pdf:install
npm run convert
```

Kwenye Linux, Playwright inaweza pia kuhitaji vitegemezi vya mfumo vya kivinjari. Visakinishe
kwa kutumia `npx playwright install --with-deps chromium`.

Kigeuzi husoma viungo vya sura vya Markdown katika `docs/_sidebar.md`, kwa mpangilio,
kisha huandika `pdf/readme.pdf`. Hariri `docsifytopdf.js` ili kubadilisha faili za yaliyomo,
njia ya matokeo, pambizo za uchapishaji, au hali ya midia. Picha za sura zenye njia linganishi hutatuliwa kutoka
saraka zake za awali. HTML ya muda huondolewa kila wakati, hata hitilafu ikitokea.

Uhamishaji huu hutumia Markdown-it na Chromium ya Playwright badala ya mnyororo wa zana uliostaafishwa wa
docsify-to-pdf. JavaScript katika hati iliyowasilishwa imezimwa.

## Vitegemezi vya masomo ya TypeScript

Programu za masomo ya TypeScript zinahitaji Node.js 20 au 22 na matoleo mapya zaidi. Kwa muda, zin
abadilisha utegemezi wa minimatch wa nodemon pekee na kuuweka toleo la 11, kwa sababu nodemon 3.1.14
bado inaomba toleo la 10. Hakikisha kila nakala ya minimatch iliyofungwa ni toleo la 11.0.10 au
mapya zaidi, ikijumuisha kitegemezi cha mpito cha glob, ambacho ubatilishaji wa nodemon
haujumuishi. Matoleo ya 11.0.6 hadi 11.0.9 yanaathiriwa na
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Ondoa ubatilishaji huo pindi nodemon itakapounga mkono toleo la minimatch lenye marekebisho katika mradi wa upstream.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->