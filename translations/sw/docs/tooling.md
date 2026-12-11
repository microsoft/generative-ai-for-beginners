# Zana za hazina

## Hamisha mtaala hadi PDF

Tumia Node.js 22 au toleo jipya zaidi. Ukiwa kwenye mzizi wa hazina, endesha:

```shell
npm ci
npm run pdf:install
npm run convert
```

Kwenye Linux, Playwright inaweza pia kuhitaji vitegemezi vya mfumo vya kivinjari. Visakinishe
kwa `npx playwright install --with-deps chromium`.

Kigeuzi husoma viungo vya sura za Markdown ndani ya `docs/_sidebar.md`, kwa mpangilio,
na kuandika `pdf/readme.pdf`. Hariri `docsifytopdf.js` ili kubadilisha faili za maudhui,
njia ya matokeo, pambizo za uchapishaji au hali ya midia. Picha za sura zinazotumia njia zinazohusiana hutatuliwa kutoka
kwenye saraka zake za awali. HTML ya muda huondolewa kila wakati, hata hitilafu inapotokea.

Uhamishaji huu hutumia Markdown-it na Chromium ya Playwright badala ya mnyororo wa zana wa docsify-to-pdf ambao umeachwa kutumika. JavaScript katika hati iliyowasilishwa imezimwa.
JavaScript katika hati iliyowasilishwa imezimwa.

## Vitegemezi vya masomo ya TypeScript

Programu za masomo ya TypeScript zinahitaji Node.js 20 au 22 na matoleo mapya zaidi. Kwa muda,
hubatilisha tu kitegemezi cha minimatch cha nodemon na kuweka toleo la 11, kwa sababu nodemon 3.1.14
bado huomba toleo la 10. Hakikisha kila nakala ya minimatch iliyofungwa kwenye matoleo inatumia toleo la 11.0.10 au
toleo jipya zaidi, ikijumuisha kitegemezi cha glob kinachotegemea vingine, ambacho ubatilishaji wa nodemon haukijumuishi.
Matoleo ya 11.0.6 hadi 11.0.9 yameathiriwa na
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Ondoa ubatilishaji huo nodemon itakapoauni toleo la minimatch lililorekebishwa katika mradi wake wa chanzo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->