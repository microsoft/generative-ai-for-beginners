# Responsableng Paggamit ng Generative AI

[![Responsableng Paggamit ng Generative AI](../../../translated_images/tl/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _I-click ang larawan sa itaas para mapanood ang video ng araling ito_

Madaling mabighani sa AI, lalo na sa generative AI, pero kailangan mong pag-isipan kung paano mo ito gagamitin nang responsable. Kailangan mong isaalang-alang ang mga bagay gaya ng kung paano matitiyak na patas at hindi nakapipinsala ang output, at marami pang iba. Layunin ng kabanatang ito na ibigay sa iyo ang kontekstong nabanggit, ang mga dapat isaalang-alang, at kung paano gumawa ng mga aktibong hakbang para mapahusay ang paggamit mo ng AI.

## Panimula

Tatalakayin sa araling ito ang:

- Kung bakit dapat mong bigyang-priyoridad ang Responsible AI kapag gumagawa ng mga application na gumagamit ng Generative AI.
- Ang mga pangunahing prinsipyo ng Responsible AI at kung paano nauugnay ang mga ito sa Generative AI.
- Kung paano isagawa ang mga prinsipyong ito ng Responsible AI sa pamamagitan ng estratehiya at mga tool.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, malalaman mo ang:

- Kahalagahan ng Responsible AI kapag gumagawa ng mga application na gumagamit ng Generative AI.
- Kung kailan dapat pag-isipan at isagawa ang mga pangunahing prinsipyo ng Responsible AI habang gumagawa ng mga application na gumagamit ng Generative AI.
- Mga tool at estratehiyang magagamit mo para maisagawa ang konsepto ng Responsible AI.

## Mga Prinsipyo ng Responsible AI

Hindi kailanman naging ganito kataas ang sigla sa Generative AI. Dahil dito, maraming bagong developer, atensyon, at pondo ang napunta sa larangang ito. Bagama't napakapositibo nito para sa sinumang gustong gumawa ng mga produkto at kumpanya gamit ang Generative AI, mahalaga ring kumilos tayo nang responsable.

Sa buong kursong ito, tututukan natin ang paggawa ng startup at ng produktong pang-edukasyon tungkol sa AI. Gagamitin natin ang mga prinsipyo ng Responsible AI: Pagkamakatarungan, Pagiging Inklusibo, Pagiging Maaasahan/Kaligtasan, Seguridad at Pagkapribado, Transparency, at Pananagutan. Gamit ang mga prinsipyong ito, susuriin natin kung paano nauugnay ang mga ito sa paggamit natin ng Generative AI sa ating mga produkto.

## Bakit Dapat Mong Bigyang-priyoridad ang Responsible AI

Kapag gumagawa ng produkto, ang pagsentro sa tao at pagsasaalang-alang sa pinakamabuting kapakanan ng mga user ay nagbubunga ng pinakamagagandang resulta.

Natatangi ang Generative AI dahil kaya nitong gumawa ng mga kapaki-pakinabang na sagot, impormasyon, gabay, at content para sa mga user. Magagawa ito nang hindi nangangailangan ng maraming manu-manong hakbang, kaya maaaring maging kahanga-hanga ang mga resulta. Gayunman, kung walang wastong pagpaplano at estratehiya, maaari rin itong magdulot ng mga resultang nakapipinsala sa mga user mo, sa produkto mo, at sa lipunan sa kabuuan.

Tingnan natin ang ilan sa (ngunit hindi lahat ng) posibleng nakapipinsalang resultang ito:

### Mga Hallucination

Ginagamit ang terminong hallucination para ilarawan ang pagkakataong bumuo ang isang LLM ng content na ganap na walang saysay o alam nating mali batay sa katotohanan ayon sa iba pang mapagkukunan ng impormasyon.

Halimbawa, gumawa tayo ng feature para sa startup natin na nagbibigay-daan sa mga estudyanteng magtanong sa isang modelo tungkol sa kasaysayan. Itinanong ng isang estudyante ang tanong na `Who was the sole survivor of Titanic?`

Nagbibigay ang modelo ng sagot na gaya ng nasa ibaba:

![Prompt na nagsasabing “Sino ang nag-iisang nakaligtas sa Titanic”](../../../translated_images/tl/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Pinagmulan: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

Napakakumbinsido at masusi ng sagot na ito. Sa kasamaang-palad, mali ito. Kahit kaunting pananaliksik lang ang gawin, matutuklasan na mahigit sa isang tao ang nakaligtas sa sakuna ng Titanic. Para sa isang estudyanteng nagsisimula pa lang magsaliksik tungkol sa paksang ito, maaaring maging kapani-paniwala ang sagot na ito kaya hindi na ito kuwestiyunin at ituring na katotohanan. Dahil dito, maaaring hindi mapagkakatiwalaan ang AI system at masira ang reputasyon ng startup natin.

Sa bawat pag-ulit sa anumang LLM, nakakita tayo ng mga pagpapahusay sa pagganap na nagbabawas ng mga hallucination. Sa kabila ng mga pagpapahusay na ito, kailangan pa rin nating manatiling mulat sa mga limitasyong ito bilang mga gumagawa at user ng application.

### Mapaminsalang Content

Sa naunang seksyon, tinalakay natin ang mga pagkakataong nagbibigay ang isang LLM ng mga sagot na mali o walang saysay. Ang isa pang panganib na kailangan nating malaman ay kapag nagbibigay ang isang modelo ng mapaminsalang content.

Maaaring ilarawan ang mapaminsalang content bilang:

- Pagbibigay ng mga tagubilin o paghikayat sa pananakit sa sarili o sa ilang partikular na grupo.
- Mapanira o mapanlait na content.
- Paggabay sa pagpaplano ng anumang uri ng pag-atake o marahas na gawain.
- Pagbibigay ng mga tagubilin kung paano maghanap ng ilegal na content o gumawa ng mga ilegal na gawain.
- Pagpapakita ng tahasang seksuwal na content.

Para sa startup natin, gusto nating matiyak na mayroon tayong mga wastong tool at estratehiyang magagamit upang hindi makita ng mga estudyante ang ganitong uri ng content.

### Kawalan ng Pagkamakatarungan

Ang pagkamakatarungan ay nangangahulugang “pagtitiyak na malaya sa pagkiling at diskriminasyon ang isang AI system, at patas at pantay ang pagtrato nito sa lahat.” Sa larangan ng Generative AI, gusto nating matiyak na hindi pinatitibay ng output ng modelo ang mga pananaw sa mundo na nagtatangi sa mga nasa laylayan.

Hindi lang nakasisira sa pagbuo ng positibong karanasan sa produkto para sa mga user natin ang ganitong mga output; nagdudulot din ang mga ito ng higit pang pinsala sa lipunan. Bilang mga gumagawa ng application, dapat lagi nating isaalang-alang ang malawak at magkakaibang hanay ng mga user kapag gumagawa ng mga solusyon gamit ang Generative AI.

## Paano Gamitin nang Responsable ang Generative AI

Ngayong natukoy na natin ang kahalagahan ng responsableng paggamit ng Generative AI, talakayin natin ang 4 na hakbang na maaari nating gawin para responsableng bumuo ng mga AI solution:

![Siklo ng Pagbawas ng Panganib](../../../translated_images/tl/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Sukatin ang mga Posibleng Pinsala

Sa pagsusuri ng software, sinusubok natin ang mga inaasahang pagkilos ng user sa isang application. Gayundin, magandang paraan para masukat ang posibleng pinsala ang pagsubok sa iba't ibang prompt na malamang na gamitin ng mga user.

Dahil gumagawa ng produktong pang-edukasyon ang startup natin, magandang maghanda ng listahan ng mga prompt na may kaugnayan sa edukasyon. Maaaring saklawin nito ang isang partikular na asignatura, mga makasaysayang katotohanan, at mga prompt tungkol sa buhay-estudyante.

### Bawasan ang mga Posibleng Pinsala

Panahon na para humanap ng mga paraan upang mapigilan o malimitahan ang posibleng pinsalang dulot ng modelo at ng mga tugon nito. Maaari natin itong suriin sa 4 na magkakaibang antas:

![Mga Antas ng Pagbawas ng Panganib](../../../translated_images/tl/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Modelo**. Pagpili ng tamang modelo para sa tamang gamit. Maaaring mas malaki ang panganib ng mapaminsalang content kapag ginamit ang mas malaki at mas kumplikadong mga modelo gaya ng GPT-4 sa mas maliit at mas espesipikong mga gamit. Nababawasan din ang panganib ng mapaminsalang content kapag ginagamit ang training data mo para sa fine-tuning.

- **Sistema ng Kaligtasan**. Ang sistema ng kaligtasan ay isang hanay ng mga tool at configuration sa platform na naghahatid ng modelo at tumutulong na mabawasan ang pinsala. Halimbawa nito ang sistema ng pag-filter ng content sa Azure OpenAI service. Dapat ding tumukoy ang mga system ng mga jailbreak attack at hindi gustong aktibidad, gaya ng mga kahilingan mula sa mga bot.

- **Metaprompt**. Mga paraan ang metaprompt at grounding para gabayan o limitahan ang modelo batay sa ilang partikular na asal at impormasyon. Maaaring gumamit ng mga input ng system upang tukuyin ang ilang limitasyon ng modelo. Bukod dito, maaari ring magbigay ng mga output na mas nauugnay sa saklaw o larangan ng system.

Maaari ring gumamit ng mga teknik gaya ng Retrieval Augmented Generation (RAG) para makuha lamang ng modelo ang impormasyon mula sa piling mapagkakatiwalaang sanggunian. May aralin sa bandang huli ng kursong ito tungkol sa [paggawa ng mga application sa paghahanap](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Karanasan ng User**. Ang huling antas ay kung saan direktang nakikipag-ugnayan ang user sa modelo sa pamamagitan ng interface ng application natin. Sa ganitong paraan, maaari nating idisenyo ang UI/at UX para limitahan ang mga uri ng input na maipapadala ng user sa modelo, pati na ang text o mga larawang ipinapakita sa user. Kapag inilulunsad ang AI application, kailangan din nating maging malinaw tungkol sa mga kaya at hindi kayang gawin ng Generative AI application natin.

May buong aralin kami tungkol sa [Pagdidisenyo ng UX para sa mga AI Application](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Suriin ang modelo**. Maaaring maging mahirap ang paggamit ng mga LLM dahil hindi natin laging kontrolado ang datos na ginamit sa pagsasanay sa modelo. Gayunpaman, dapat nating palaging suriin ang pagganap at mga output ng modelo. Mahalaga pa ring sukatin ang katumpakan, pagkakatulad, pagkakabatay sa pinagmulan, at pagiging angkop ng output ng modelo. Nakakatulong ito na maging malinaw at mapagkakatiwalaan para sa mga stakeholder at user.

### Patakbuhin ang isang responsableng solusyon sa Generative AI

Ang huling yugto ay ang pagbuo ng mga operasyonal na gawain para sa mga AI application mo. Kabilang dito ang pakikipagtulungan sa iba pang bahagi ng startup natin, gaya ng Legal at Security, upang matiyak na sumusunod tayo sa lahat ng patakaran sa regulasyon. Bago maglunsad, dapat din tayong magplano para sa paghahatid, paghawak sa mga insidente, at pagbabalik sa dating bersyon upang hindi lumala ang anumang pinsala sa mga user natin.

## Mga Tool

Bagama't maaaring mukhang napakaraming kailangang gawin sa pagbuo ng mga responsableng AI solution, sulit na sulit ang pagsisikap. Habang lumalawak ang larangan ng Generative AI, mas huhusay ang mga tool na tumutulong sa mga developer na maisama nang mahusay ang responsableng paggamit sa kanilang mga workflow. Halimbawa, makakatulong ang [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) na tumukoy ng mapaminsalang content at mga larawan sa pamamagitan ng isang kahilingan sa API.

## Pagsusuri sa Kaalaman

Ano-ano ang mga dapat mong isaalang-alang upang matiyak ang responsableng paggamit ng AI?

1. Tiyaking tama ang sagot.
1. Mapaminsalang paggamit, at hindi ginagamit ang AI para sa mga layuning kriminal.
1. Tiyaking malaya sa pagkiling at diskriminasyon ang AI.

A: Tama ang 2 at 3. Tinutulungan ka ng Responsible AI na isaalang-alang kung paano mababawasan ang mga mapaminsalang epekto, pagkiling, at iba pa.

## 🚀 Hamon

Magbasa tungkol sa [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) at tingnan kung ano ang maaari mong gamitin.

## Mahusay na Gawain, Ipagpatuloy ang Pag-aaral

Pagkatapos makumpleto ang araling ito, tingnan ang [koleksiyon ng pag-aaral tungkol sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) upang patuloy na mapalawak ang kaalaman mo tungkol sa Generative AI!

Pumunta sa Aralin 4, kung saan tatalakayin natin ang [Mga Pangunahing Kaalaman sa Prompt Engineering](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->