# Zana za hazina

## Hamisha mtaala kwenda PDF

Tumia Node.js 22 au toleo la baadaye. Kutoka kwenye mzizi wa hazina, endesha:

```shell
npm ci
npm run pdf:install
npm run convert
```

Kwenye Linux, Playwright inaweza pia kuhitaji vitegemezi vya mfumo vya kivinjari. Visakinishe
kwa kutumia `npx playwright install --with-deps chromium`.

Kigeuzi husoma viungo vya sura vya Markdown katika `docs/_sidebar.md`, kwa mpangilio,
na kuandika `pdf/readme.pdf`. Hariri `docsifytopdf.js` ili kubadilisha faili za yaliyomo,
njia ya matokeo, pambizo za uchapishaji, au hali ya midia. Picha za sura zinazotumia njia linganishi hutatuliwa kutoka
kwenye saraka zao za awali. HTML ya muda huondolewa kila wakati, hata hitilafu inapotokea.

Uhamishaji huu hutumia Markdown-it na Chromium ya Playwright badala ya mnyororo wa zana wa
docsify-to-pdf ambao umestaafishwa. JavaScript kwenye hati inayowasilishwa huzimwa.

## Vitegemezi vya masomo ya TypeScript

Programu za masomo ya TypeScript zinahitaji Node.js 20 au 22 na matoleo ya baadaye. Kwa muda
hubatilisha tu utegemezi wa minimatch wa nodemon na kutumia toleo la 11.0.8 au la baadaye kwa sababu
nodemon 3.1.14 bado huomba toleo hatarishi la 10. Ondoa ubatilishaji huo wakati
nodemon itakaposaidia toleo lililofanyiwa marekebisho la minimatch kutoka kwa mradi wa chanzo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->