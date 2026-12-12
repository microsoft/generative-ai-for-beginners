# Pag-aambag

Tinatanggap ng proyektong ito ang mga kontribusyon at mungkahi. Karamihan sa mga kontribusyon ay nangangailangan na
sumang-ayon ka sa isang Kasunduan sa Lisensya ng Contributor (CLA) na nagsasaad na may karapatan kang
at talagang ipinagkakaloob mo sa amin ang mga karapatang gamitin ang iyong kontribusyon. Para sa mga detalye, bisitahin ang
<https://cla.microsoft.com>.

> Mahalaga: kapag nagsasalin ng teksto sa repo na ito, tiyaking hindi ka gagamit ng machine translation. Beripikahin namin ang mga salin sa pamamagitan ng komunidad, kaya magboluntaryo lamang para sa mga wikang bihasa ka.

Kapag nagsumite ka ng pull request, awtomatikong tutukuyin ng CLA-bot kung kailangan mong
magbigay ng CLA at lalagyan nito ng angkop na label ang PR (hal., label, komento). Sundin lamang ang
mga tagubiling ibibigay ng bot. Isang beses mo lang itong kailangang gawin para sa lahat ng repositoryong gumagamit ng aming CLA.

## Kodigo ng Asal

Pinagtibay ng proyektong ito ang [Kodigo ng Asal ng Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Para sa karagdagang impormasyon, basahin ang [FAQ tungkol sa Kodigo ng Asal](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) o makipag-ugnayan sa [opencode@microsoft.com](mailto:opencode@microsoft.com) kung mayroon ka pang mga tanong o komento.

## Tanong o Problema?

Huwag magbukas ng mga isyu sa GitHub para sa mga pangkalahatang tanong tungkol sa suporta; gamitin ang listahan sa GitHub para sa mga kahilingan sa feature at ulat ng bug. Sa ganitong paraan, mas madali naming masusubaybayan ang mga aktuwal na isyu o bug sa code at mapapanatiling hiwalay ang pangkalahatang talakayan sa mismong code.

## Mga Typo, Isyu, Bug, at Kontribusyon

Sa tuwing magsusumite ka ng anumang pagbabago sa repositoryong Generative AI for Beginners, sundin ang mga rekomendasyong ito.

* Palaging i-fork ang repositoryo papunta sa sarili mong account bago gumawa ng mga pagbabago
* Huwag pagsamahin ang maraming pagbabago sa iisang pull request. Halimbawa, magsumite ng magkakahiwalay na PR para sa mga pag-aayos ng bug at mga update sa dokumentasyon
* Kung may mga conflict sa pagsasama ang pull request mo, tiyaking i-update ang lokal mong main upang maging kapareho ng nasa pangunahing repositoryo bago gawin ang mga pagbabago
* Kung magsusumite ka ng salin, gumawa ng iisang PR para sa lahat ng isinaling file dahil hindi kami tumatanggap ng mga bahagyang salin ng nilalaman
* Kung magsusumite ka ng pag-aayos ng typo o dokumentasyon, maaari mong pagsamahin ang mga pagbabago sa iisang PR kung angkop

## Saklaw ng editoryal at mga produkto ng third-party

Nakatuon ang kurikulum na ito sa mga teknolohiya ng Microsoft at mga bukas na pamantayang walang kinikilingan sa vendor. Dapat magsilbi sa malinaw na layuning pang-edukasyon ang mga kontribusyon at hindi pangunahing naglalayong magpakilala o mag-promote ng komersyal na produkto ng third-party, naka-host na serbisyo, model router, SDK, MCP server, o iba pang alok na partikular sa vendor.

Maaaring banggitin ang open-source na software at mga dependency ng third-party kung kailangan ang mga ito upang ipaliwanag ang isang bukas na pamantayan o sitwasyon ng interoperability, inilalahad nang walang kinikilingan, at hindi nakasentro sa produkto o naka-host na endpoint ng isang vendor. Kung may kasamang produktong o serbisyong partikular sa vendor ang iminumungkahi mong kontribusyon, magbukas ng isyu at kunin ang pag-apruba ng mga maintainer bago magsumite ng pull request.

Dapat ibunyag ng mga contributor ang anumang kaugnay na trabaho, pagmamay-ari, sponsorship, o iba pang ugnayan sa produktong o serbisyong binabanggit sa kanilang kontribusyon. Huwag magsama ng mga pahayag tungkol sa presyo, performance, seguridad, privacy, o paghahambing na walang sapat na batayan. Hindi dapat magpadala ng datos ng mag-aaral o magsagawa ng mga pampublikong pagkilos sa pamamagitan ng panlabas na serbisyo ng third-party bilang default ang mga halimbawang maaaring patakbuhin.

## Pangkalahatang Gabay sa Pagsulat

- Tiyaking nakapaloob sa mga square bracket na sinusundan ng panaklong ang lahat ng URL mo, nang walang dagdag na espasyo sa paligid o sa loob ng mga ito `[]()`.
- Tiyaking ang anumang relatibong link (ibig sabihin, mga link papunta sa iba pang file at folder sa repositoryo) ay nagsisimula sa isang `./` na tumutukoy sa file o folder na nasa kasalukuyang gumaganang direktoryo o isang `../` na tumutukoy sa file o folder na nasa magulang na gumaganang direktoryo.
- Tiyaking ang anumang relatibong link (ibig sabihin, mga link papunta sa iba pang file at folder sa repositoryo) ay may tracking ID (ibig sabihin, `?` o `&` pagkatapos ay `wt.mc_id=` o `WT.mc_id=`) sa hulihan nito. Hindi kailangang lagyan ng tracking ID ang mga link papunta sa nabuong `translations/` direktoryo, ngunit dapat pa ring tumukoy ang mga ito sa mga umiiral na file.
- Tiyaking ang anumang URL mula sa mga sumusunod na domain _github.com, microsoft.com, visualstudio.com, aka.ms, at azure.com_ ay may tracking ID (ibig sabihin, `?` o `&` pagkatapos ay `wt.mc_id=` o `WT.mc_id=`) sa hulihan nito.
- Tiyaking walang locale na partikular sa bansa ang mga link mo (ibig sabihin, `/en-us/` o `/en/`).
- Tiyaking nakaimbak ang lahat ng larawan sa folder na `./images` .
- Tiyaking naglalarawan ang mga pangalan ng larawan at gumagamit ang mga ito ng mga titik sa Ingles, numero, at gitling.

## Mga GitHub Workflow

Para sa pag-setup ng PDF export at pagpapanatili ng mga TypeScript dependency, tingnan ang
[Mga tool ng repositoryo](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Kapag nagsumite ka ng pull request, magti-trigger ang apat na magkakaibang workflow upang patunayan ang pagsunod sa mga tuntunin sa itaas.
Sundin lamang ang mga tagubiling nakalista rito upang makapasa sa mga pagsusuri ng workflow.

- [Suriin ang mga Sirang Relatibong Path](#check-broken-relative-paths)
- [Suriin kung may Tracking ang mga Path](#check-paths-have-tracking)
- [Suriin kung may Tracking ang mga URL](#check-urls-have-tracking)
- [Suriin kung Walang Locale ang mga URL](#check-urls-dont-have-locale)

### Suriin ang mga Sirang Relatibong Path

Tinitiyak ng workflow na ito na gumagana ang anumang relatibong path sa iyong mga file.
Naka-deploy sa GitHub Pages ang repositoryong ito, kaya mag-ingat nang husto sa pag-type ng mga link na nag-uugnay sa lahat upang hindi mapunta sa maling lugar ang sinuman.

Upang matiyak na gumagana nang maayos ang mga link mo, gamitin lamang ang VS Code para tingnan ang mga ito.

Halimbawa, kapag itinuro mo ang cursor sa anumang link sa mga file mo, may lalabas na prompt para sundan ang link sa pamamagitan ng pagpindot sa **ctrl + click**

![Screenshot ng pagsunod sa mga link sa VS Code](../../translated_images/tl/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Kung iki-click mo ang isang link at hindi ito gumagana nang lokal, tiyak na magti-trigger ang workflow at hindi rin ito gagana sa GitHub.

Upang ayusin ang isyung ito, subukang i-type ang link sa tulong ng VS Code.

Kapag nag-type ka ng `./` o `../` ipo-prompt ka ng VS Code na pumili mula sa mga available na opsyon batay sa iyong na-type.

![Screenshot ng pagpili ng relatibong path sa VS Code](../../translated_images/tl/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Sundan ang path sa pamamagitan ng pag-click sa gustong file o folder upang matiyak na hindi sira ang path mo.

Kapag naidagdag mo na ang tamang relatibong path, i-save at i-push ang mga pagbabago mo upang mag-trigger muli ang workflow at beripikahin ang mga ito.
Kung pumasa ka sa pagsusuri, handa ka nang magpatuloy.

### Suriin kung may Tracking ang mga Path

Tinitiyak ng workflow na ito na may tracking ID ang mga relatibong path, maliban sa mga link papunta sa nabuong `translations/` direktoryo. Beripikahin pa rin ng pagsusuri sa mga sirang path ang mga target ng pagsasaling iyon.
Naka-deploy sa GitHub Pages ang repositoryong ito, kaya kailangan naming subaybayan ang paglipat sa pagitan ng iba't ibang file at folder.

Upang matiyak na may tracking ang mga relatibong path mo, tingnan lamang kung naroon ang sumusunod na teksto `?wt.mc_id=` sa hulihan ng path.
Kung nakadugtong ito sa mga relatibong path mo, papasa ka sa pagsusuring ito.

Kung hindi, maaaring lumitaw ang sumusunod na error.

![Screenshot ng komento sa GitHub check tungkol sa nawawalang tracking sa mga path](../../translated_images/tl/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Upang ayusin ang isyung ito, subukang buksan ang path ng file na itinampok ng workflow at idagdag ang tracking ID sa hulihan ng mga relatibong path.

Kapag naidagdag mo na ang tracking ID, i-save at i-push ang mga pagbabago mo upang mag-trigger muli ang workflow at beripikahin ang mga ito.
Kung pumasa ka sa pagsusuri, handa ka nang magpatuloy.

### Suriin kung may Tracking ang mga URL

Tinitiyak ng workflow na ito na may tracking ang bawat web URL.
Available sa lahat ang repositoryong ito, kaya tiyaking nasusubaybayan ang mga pag-access upang malaman kung saan nanggagaling ang trapiko.

Upang matiyak na may tracking ang mga URL mo, tingnan lamang kung naroon ang sumusunod na teksto `?wt.mc_id=` sa hulihan ng URL.
Kung nakadugtong ito sa mga URL mo, papasa ka sa pagsusuring ito.

Kung hindi, maaaring lumitaw ang sumusunod na error.

![Screenshot ng komento sa GitHub check tungkol sa nawawalang tracking sa mga URL](../../translated_images/tl/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Upang ayusin ang isyung ito, subukang buksan ang path ng file na itinampok ng workflow at idagdag ang tracking ID sa hulihan ng mga URL.

Kapag naidagdag mo na ang tracking ID, i-save at i-push ang mga pagbabago mo upang mag-trigger muli ang workflow at beripikahin ang mga ito.
Kung pumasa ka sa pagsusuri, handa ka nang magpatuloy.

### Suriin kung Walang Locale ang mga URL

Tinitiyak ng workflow na ito na walang locale na partikular sa bansa ang anumang web URL.
Available sa lahat ng tao sa buong mundo ang repositoryong ito, kaya tiyaking hindi isinasama sa mga URL ang locale ng bansa mo.

Upang matiyak na walang locale ng bansa ang mga URL mo, tingnan lamang kung naroon ang sumusunod na teksto `/en-us/` o `/en/` o anumang locale para sa ibang wika saanman sa URL.
Kung wala ito sa mga URL mo, papasa ka sa pagsusuring ito.

Kung hindi, maaaring lumitaw ang sumusunod na error.

![Screenshot ng komento sa GitHub check tungkol sa locale ng bansa](../../translated_images/tl/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Upang ayusin ang isyung ito, subukang buksan ang path ng file na itinampok ng workflow at alisin ang locale ng bansa sa mga URL.

Kapag naalis mo na ang locale ng bansa, i-save at i-push ang mga pagbabago mo upang mag-trigger muli ang workflow at beripikahin ang mga ito.
Kung pumasa ka sa pagsusuri, handa ka nang magpatuloy.

Binabati ka namin! Babalikan ka namin sa lalong madaling panahon upang magbigay ng feedback tungkol sa iyong kontribusyon.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->