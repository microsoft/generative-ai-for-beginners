# Pag-aambag

Tinatanggap ng proyektong ito ang mga ambag at mungkahi. Karamihan sa mga ambag ay nangangailangan na
sumang-ayon ka sa isang Contributor License Agreement (CLA) na nagsasaad na may karapatan kang
ibigay, at talagang ibinibigay mo sa amin, ang mga karapatang gamitin ang iyong ambag. Para sa mga detalye, bisitahin ang
<https://cla.microsoft.com>.

> Mahalaga: kapag nagsasalin ng teksto sa repo na ito, tiyaking hindi ka gumagamit ng machine translation. Ive-verify namin ang mga pagsasalin sa pamamagitan ng komunidad, kaya mangyaring magboluntaryo lamang sa pagsasalin sa mga wikang bihasa ka.

Kapag nagsumite ka ng pull request, awtomatikong tutukuyin ng isang CLA-bot kung kailangan mong
magbigay ng CLA at lalagyan nito ang PR ng naaangkop na marka (hal., label, komento). Sundin lamang ang
mga tagubiling ibinigay ng bot. Isang beses mo lamang itong kailangang gawin para sa lahat ng repository na gumagamit ng aming CLA.

## Code of Conduct

Pinagtibay ng proyektong ito ang [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Para sa karagdagang impormasyon, basahin ang [FAQ ng Code of Conduct](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) o makipag-ugnayan sa [opencode@microsoft.com](mailto:opencode@microsoft.com) para sa anumang karagdagang tanong o komento.

## May Tanong o Problema?

Huwag magbukas ng GitHub issue para sa mga pangkalahatang tanong tungkol sa suporta dahil ang listahan sa GitHub ay para sa mga kahilingan sa feature at ulat ng bug. Sa ganitong paraan, mas madali naming masusubaybayan ang mga aktuwal na issue o bug sa code at maihihiwalay ang pangkalahatang talakayan sa aktuwal na code.

## Mga Typo, Issue, Bug at Ambag

Sa tuwing magsusumite ka ng anumang pagbabago sa Generative AI for Beginners repository, sundin ang mga rekomendasyong ito.

* Palaging i-fork ang repository sa sarili mong account bago gawin ang iyong mga pagbabago.
* Huwag pagsamahin ang maraming pagbabago sa isang pull request. Halimbawa, magsumite ng mga pag-aayos ng bug at update sa dokumentasyon sa magkahiwalay na PR.
* Kung may merge conflict ang iyong pull request, tiyaking i-update ang iyong lokal na main upang tumugma sa nasa pangunahing repository bago gawin ang iyong mga pagbabago.
* Kung magsusumite ka ng pagsasalin, gumawa ng isang PR para sa lahat ng isinaling file dahil hindi kami tumatanggap ng bahagyang pagsasalin ng nilalaman.
* Kung magsusumite ka ng pag-aayos ng typo o dokumentasyon, maaari mong pagsamahin ang mga pagbabago sa isang PR kung naaangkop.

## Saklaw ng editoryal at mga produkto ng third party

Nakatuon ang kurikulum na ito sa mga teknolohiya ng Microsoft at mga bukas na pamantayang hindi nakatali sa isang vendor. Dapat may malinaw na layuning pang-edukasyon ang mga ambag at hindi pangunahing nilalayong magpakilala o mag-promote ng isang komersyal na produkto ng third party, hosted service, model router, SDK, MCP server, o iba pang alok na partikular sa isang vendor.

Maaaring banggitin ang open-source na software at mga dependency ng third party kapag kailangan ang mga ito upang ipaliwanag ang isang bukas na pamantayan o sitwasyon ng interoperability, inilalahad ang mga ito nang walang kinikilingan, at hindi nakasentro sa produkto o hosted endpoint ng isang vendor. Kung may produkto o serbisyo na partikular sa isang vendor sa iyong iminungkahing ambag, magbukas ng issue at kumuha ng pag-apruba ng maintainer bago magsumite ng pull request.

Dapat ibunyag ng mga nag-aambag ang anumang kaugnay na trabaho, pagmamay-ari, sponsorship, o iba pang kaugnayan sa isang produkto o serbisyong binanggit sa kanilang ambag. Huwag magsama ng mga pahayag tungkol sa presyo, performance, seguridad, privacy, o paghahambing na walang batayan. Bilang default, hindi dapat magpadala ng data ng mag-aaral o magsagawa ng mga pampublikong pagkilos sa pamamagitan ng panlabas na serbisyo ng third party ang mga halimbawang maaaring patakbuhin.

## Pangkalahatang Gabay sa Pagsulat

- Tiyaking ang lahat ng iyong URL ay nakapaloob sa mga square bracket na sinusundan ng panaklong, na walang sobrang espasyo sa paligid o loob ng mga ito `[]()`.
- Tiyaking ang anumang relative link (ibig sabihin, mga link sa iba pang file at folder sa repository) ay nagsisimula sa `./` na tumutukoy sa isang file o folder sa kasalukuyang working directory o sa `../` na tumutukoy sa isang file o folder sa isang parent working directory.
- Tiyaking ang anumang relative link (ibig sabihin, mga link sa iba pang file at folder sa repository) ay may tracking ID (ibig sabihin, `?` o `&` pagkatapos ay `wt.mc_id=` o `WT.mc_id=`) sa dulo nito.
- Tiyaking ang anumang URL mula sa mga sumusunod na domain _github.com, microsoft.com, visualstudio.com, aka.ms, at azure.com_ ay may tracking ID (ibig sabihin, `?` o `&` pagkatapos ay `wt.mc_id=` o `WT.mc_id=`) sa dulo nito.
- Tiyaking walang locale na partikular sa bansa ang iyong mga link (ibig sabihin, `/en-us/` o `/en/`).
- Tiyaking nakaimbak ang lahat ng larawan sa `./images` na folder.
- Tiyaking may mapaglarawang pangalan ang mga larawan gamit ang mga English na character, numero, at gitling sa pangalan ng iyong larawan.

## Mga GitHub Workflow

Para sa pag-set up ng PDF export at pagpapanatili ng mga TypeScript dependency, tingnan ang
[Mga tool ng repository](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Kapag nagsumite ka ng pull request, apat na magkakaibang workflow ang tatakbo upang i-validate ang mga naunang tuntunin.
Sundin lamang ang mga tagubiling nakalista rito upang makapasa sa mga pagsusuri ng workflow.

- [Suriin ang mga Sirang Relative Path](#check-broken-relative-paths)
- [Suriin kung May Tracking ang mga Path](#check-paths-have-tracking)
- [Suriin kung May Tracking ang mga URL](#check-urls-have-tracking)
- [Suriin kung Walang Locale ang mga URL](#check-urls-dont-have-locale)

### Suriin ang mga Sirang Relative Path

Tinitiyak ng workflow na ito na gumagana ang bawat relative path sa iyong mga file.
Naka-deploy ang repository na ito sa GitHub Pages kaya kailangan mong maging maingat sa pag-type ng mga link na nagdurugtong sa lahat upang hindi madala ang sinuman sa maling lugar.

Upang matiyak na gumagana nang maayos ang iyong mga link, gamitin lamang ang VS Code upang suriin ang mga ito.

Halimbawa, kapag itinapat mo ang cursor sa anumang link sa iyong mga file, sasabihan kang sundan ang link sa pamamagitan ng pagpindot sa **ctrl + click**

![Screenshot ng pagsunod sa mga link sa VS Code](../../translated_images/tl/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Kung mag-click ka ng link at hindi ito gumagana nang lokal, tiyak na magti-trigger ito ng workflow at hindi rin gagana sa GitHub.

Upang ayusin ang problemang ito, subukang i-type ang link sa tulong ng VS Code.

Kapag nag-type ka ng `./` o `../` sasabihan ka ng VS Code na pumili mula sa mga available na opsyon batay sa iyong na-type.

![Screenshot ng pagpili ng relative path sa VS Code](../../translated_images/tl/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Sundan ang path sa pamamagitan ng pag-click sa nais na file o folder at matitiyak mong hindi sira ang iyong path.

Kapag naidagdag mo na ang tamang relative path, i-save at i-push ang iyong mga pagbabago upang muling tumakbo ang workflow at i-verify ang mga ito.
Kung pumasa ka sa pagsusuri, maaari ka nang magpatuloy.

### Suriin kung May Tracking ang mga Path

Tinitiyak ng workflow na ito na may tracking ang bawat relative path.
Naka-deploy ang repository na ito sa GitHub Pages kaya kailangan naming subaybayan ang paglipat sa pagitan ng iba't ibang file at folder.

Upang matiyak na may tracking ang iyong mga relative path, suriin lamang kung may sumusunod na teksto `?wt.mc_id=` sa dulo ng path.
Kung idinagdag ito sa dulo ng iyong mga relative path, papasa ka sa pagsusuring ito.

Kung wala ito, maaari mong makita ang sumusunod na error.

![Screenshot ng komento sa GitHub tungkol sa mga path na walang tracking](../../translated_images/tl/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Upang ayusin ang problemang ito, subukang buksan ang file path na itinampok ng workflow at idagdag ang tracking ID sa dulo ng mga relative path.

Kapag naidagdag mo na ang tracking ID, i-save at i-push ang iyong mga pagbabago upang muling tumakbo ang workflow at i-verify ang mga ito.
Kung pumasa ka sa pagsusuri, maaari ka nang magpatuloy.

### Suriin kung May Tracking ang mga URL

Tinitiyak ng workflow na ito na may tracking ang bawat web URL.
Available ang repository na ito sa lahat kaya kailangan mong tiyaking nasusubaybayan ang pag-access upang malaman kung saan nanggagaling ang traffic.

Upang matiyak na may tracking ang iyong mga URL, suriin lamang kung may sumusunod na teksto `?wt.mc_id=` sa dulo ng URL.
Kung idinagdag ito sa dulo ng iyong mga URL, papasa ka sa pagsusuring ito.

Kung wala ito, maaari mong makita ang sumusunod na error.

![Screenshot ng komento sa GitHub tungkol sa mga URL na walang tracking](../../translated_images/tl/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Upang ayusin ang problemang ito, subukang buksan ang file path na itinampok ng workflow at idagdag ang tracking ID sa dulo ng mga URL.

Kapag naidagdag mo na ang tracking ID, i-save at i-push ang iyong mga pagbabago upang muling tumakbo ang workflow at i-verify ang mga ito.
Kung pumasa ka sa pagsusuri, maaari ka nang magpatuloy.

### Suriin kung Walang Locale ang mga URL

Tinitiyak ng workflow na ito na walang locale na partikular sa bansa ang bawat web URL.
Available ang repository na ito sa lahat ng tao sa buong mundo kaya kailangan mong tiyaking hindi isasama ang locale ng iyong bansa sa mga URL.

Upang matiyak na walang locale ng bansa ang iyong mga URL, suriin lamang kung may sumusunod na teksto `/en-us/` o `/en/` o anumang iba pang locale ng wika saanman sa URL.
Kung wala ito sa iyong mga URL, papasa ka sa pagsusuring ito.

Kung mayroon nito, maaari mong makita ang sumusunod na error.

![Screenshot ng komento sa GitHub tungkol sa locale ng bansa](../../translated_images/tl/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Upang ayusin ang problemang ito, subukang buksan ang file path na itinampok ng workflow at alisin ang locale ng bansa sa mga URL.

Kapag naalis mo na ang locale ng bansa, i-save at i-push ang iyong mga pagbabago upang muling tumakbo ang workflow at i-verify ang mga ito.
Kung pumasa ka sa pagsusuri, maaari ka nang magpatuloy.

Binabati kita! Makikipag-ugnayan kami sa iyo sa lalong madaling panahon upang magbigay ng feedback tungkol sa iyong ambag.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->