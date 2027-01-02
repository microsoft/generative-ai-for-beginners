# Pag-secure sa Iyong mga Generative AI Application

[![Pag-secure sa Iyong mga Generative AI Application](../../../translated_images/tl/13-lesson-banner.14103e36b4bbf173.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/m0vXwsx5DNg?si=TYkr936GMKz15K0L)

## Panimula

Sasaklawin ng araling ito ang:

- Seguridad sa konteksto ng mga AI system.
- Mga karaniwang panganib at banta sa mga AI system.
- Mga pamamaraan at konsiderasyon sa pag-secure ng mga AI system.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, mauunawaan mo ang:

- Mga banta at panganib sa mga AI system.
- Mga karaniwang pamamaraan at kasanayan para sa pag-secure ng mga AI system.
- Kung paano mapipigilan ng pagpapatupad ng pagsusuri sa seguridad ang mga hindi inaasahang resulta at pagkawala ng tiwala ng mga user.

## Ano ang ibig sabihin ng seguridad sa konteksto ng generative AI?

Habang higit na hinuhubog ng mga teknolohiyang Artificial Intelligence (AI) at Machine Learning (ML) ang ating buhay, mahalagang protektahan hindi lamang ang data ng customer kundi pati na rin ang mga AI system mismo. Ang AI/ML ay lalong ginagamit upang suportahan ang mahahalagang proseso ng pagpapasya sa mga industriyang maaaring magdulot ng malulubhang kahihinatnan ang maling desisyon.

Narito ang mahahalagang puntong dapat isaalang-alang:

- **Epekto ng AI/ML**: Malaki ang epekto ng AI/ML sa pang-araw-araw na buhay kaya naging mahalagang protektahan ang mga ito.
- **Mga Hamon sa Seguridad**: Ang epektong dulot ng AI/ML ay nangangailangan ng wastong pansin upang matugunan ang pangangailangang protektahan ang mga produktong nakabatay sa AI laban sa mga sopistikadong pag-atake, mula man ito sa mga troll o organisadong grupo.
- **Mga Estratehikong Suliranin**: Dapat maagap na tugunan ng industriya ng teknolohiya ang mga estratehikong hamon upang matiyak ang pangmatagalang kaligtasan ng customer at seguridad ng data.

Bukod dito, kadalasang hindi matukoy ng mga modelo ng Machine Learning ang pagkakaiba ng malisyosong input at di-nakakapinsalang maanomalyang data. Malaking bahagi ng data sa pagsasanay ay nagmumula sa mga pampublikong dataset na hindi na-curate o na-moderate at bukas sa mga kontribusyon ng ikatlong panig. Hindi kailangang mapasok ng mga attacker ang mga dataset kung malaya naman silang mag-ambag dito. Sa paglipas ng panahon, nagiging data na pinagkakatiwalaan nang may mataas na kumpiyansa ang malisyosong data na mababa ang kumpiyansa, kung nananatiling tama ang istruktura ng data/at ang pag-format nito.

Dahil dito, napakahalagang tiyakin ang integridad at proteksyon ng mga imbakan ng data na ginagamit ng mga modelo mo sa paggawa ng mga desisyon.

## Pag-unawa sa mga banta at panganib ng AI

Sa larangan ng AI at mga kaugnay na system, namumukod-tangi ngayon ang pagkalason sa data bilang pinakamalaking banta sa seguridad. Nangyayari ang pagkalason sa data kapag sadyang binabago ng isang tao ang impormasyong ginagamit sa pagsasanay ng AI, na nagiging sanhi ng mga pagkakamali nito. Dulot ito ng kawalan ng mga istandardisadong paraan ng pagtukoy at pagpapagaan ng ganitong banta, kasabay ng pag-asa natin sa mga hindi pinagkakatiwalaan o hindi na-curate na pampublikong dataset para sa pagsasanay. Upang mapanatili ang integridad ng data at maiwasan ang depektibong proseso ng pagsasanay, mahalagang subaybayan ang pinagmulan at pinagmulan ng datos ng iyong data. Kung hindi, matutupad ang lumang kasabihang “basura ang ipasok, basura ang ilalabas,” na magdudulot ng paghina ng performance ng modelo.

Narito ang mga halimbawa kung paano makaaapekto sa iyong mga modelo ang pagkalason sa data:

1. **Pagpapalit ng Label**: Sa isang gawaing binary classification, sadyang pinapalitan ng attacker ang mga label ng maliit na bahagi ng data sa pagsasanay. Halimbawa, nilalagyan ng label na malisyoso ang mga hindi nakapipinsalang sample, kaya natututo ang modelo ng mga maling ugnayan.\
   **Halimbawa**: Maling pag-uuri ng spam filter sa mga lehitimong email bilang spam dahil sa binagong mga label.
2. **Pagkalason sa Feature**: Banayad na binabago ng attacker ang mga feature sa data ng pagsasanay upang magpasok ng pagkiling o iligaw ang modelo.\
   **Halimbawa**: Pagdaragdag ng mga walang-kaugnayang keyword sa mga paglalarawan ng produkto upang manipulahin ang mga sistema ng rekomendasyon.
3. **Pag-iniksyon ng Data**: Pag-iniksyon ng malisyosong data sa set ng pagsasanay upang impluwensiyahan ang gawi ng modelo.\
   **Halimbawa**: Pagpapasok ng mga pekeng review ng user upang baluktutin ang mga resulta ng pagsusuri sa sentimyento.
4. **Mga Pag-atake sa Backdoor**: Naglalagay ang attacker ng nakatagong padron (backdoor) sa data ng pagsasanay. Natututuhan ng modelo na kilalanin ang padron na ito at kumikilos ito nang malisyoso kapag na-trigger.\
   **Halimbawa**: Sistema ng pagkilala sa mukha na sinanay gamit ang mga larawang may backdoor, kaya mali ang pagkilala nito sa isang partikular na tao.

Gumawa ang MITRE Corporation ng [ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), isang knowledgebase ng mga taktika at teknik na ginagamit ng mga attacker sa mga totoong pag-atake sa mga AI system.

> Dumarami ang mga kahinaan sa mga sistemang pinapagana ng AI, dahil pinalalawak ng pagsasama ng AI ang mga posibleng puntiryang atakihin sa mga umiiral na system nang higit pa sa mga tradisyonal na cyberattack. Binuo namin ang ATLAS upang itaas ang kamalayan tungkol sa mga natatangi at patuloy na nagbabagong kahinaang ito, habang higit na isinasama ng pandaigdigang komunidad ang AI sa iba’t ibang system. Hango ang ATLAS sa MITRE ATT&CK® framework at ang mga taktika, teknik, at pamamaraan nito (TTPs) ay umaakma sa mga nasa ATT&CK.

Gaya ng MITRE ATT&CK® framework, na malawakang ginagamit sa tradisyonal na cybersecurity para magplano ng mga senaryo ng advanced threat emulation, nagbibigay ang ATLAS ng madaling mahahanap na hanay ng mga TTP na makatutulong upang higit na maunawaan at makapaghanda laban sa mga umuusbong na pag-atake.

Bukod dito, gumawa ang Open Web Application Security Project (OWASP) ng isang “[nangungunang 10 listahan](https://llmtop10.com/?WT.mc_id=academic-105485-koreyst)” ng pinakamahahalagang kahinaang matatagpuan sa mga application na gumagamit ng LLM. Itinatampok ng listahan ang mga panganib ng mga banta gaya ng nabanggit na pagkalason sa data, pati na rin ang iba pang banta tulad ng:

- **Prompt Injection**: isang teknik kung saan minamanipula ng mga attacker ang isang Large Language Model (LLM) gamit ang mga input na maingat na binuo, upang kumilos ito nang labas sa nilalayong gawi nito.
- **Mga Kahinaan sa Supply Chain**: Maaaring makompromiso ang mga bahagi at software na bumubuo sa mga application na ginagamit ng LLM, gaya ng mga Python module o panlabas na dataset, na magdudulot ng mga hindi inaasahang resulta, mga ipinakilalang pagkiling, at maging mga kahinaan sa pinagbabatayang imprastraktura.
- **Sobrang Pag-asa**: Hindi laging tama ang mga LLM at maaari silang mag-hallucinate, na nagbibigay ng mga resultang mali o hindi ligtas. Sa ilang naitalang pagkakataon, itinuring ng mga tao na totoo ang mga resulta, na nagdulot ng mga hindi sinasadyang negatibong kahihinatnan sa totoong mundo.

Sumulat si Rod Trent, Microsoft Cloud Advocate, ng libreng e-book na [Mga Dapat Matutuhan tungkol sa AI Security](https://github.com/rod-trent/OpenAISecurity/tree/main/Must_Learn/Book_Version?WT.mc_id=academic-105485-koreyst), na masusing tumatalakay sa mga ito at iba pang umuusbong na banta sa AI at nagbibigay ng malawak na gabay kung paano pinakamahusay na haharapin ang mga sitwasyong ito.

## Pagsusuri sa Seguridad para sa mga AI System at LLM

Binabago ng artificial intelligence (AI) ang iba’t ibang larangan at industriya, at nag-aalok ng mga bagong posibilidad at benepisyo para sa lipunan. Gayunman, nagdudulot din ang AI ng mahahalagang hamon at panganib, gaya ng pagkapribado ng data, pagkiling, kawalan ng kakayahang magpaliwanag, at posibleng maling paggamit. Kaya napakahalagang matiyak na ligtas at responsable ang mga AI system, nangangahulugang sumusunod ang mga ito sa mga pamantayang etikal at legal at mapagkakatiwalaan ng mga user at stakeholder.

Ang pagsusuri sa seguridad ay proseso ng pagtatasa sa seguridad ng isang AI system o LLM sa pamamagitan ng pagtukoy at pagsasamantala sa mga kahinaan ng mga ito. Maaaring isagawa ito ng mga developer, user, o tagasuri mula sa ikatlong panig, depende sa layunin at saklaw ng pagsusuri. Narito ang ilan sa mga pinakakaraniwang paraan ng pagsusuri sa seguridad para sa mga AI system at LLM:

- **Paglilinis ng Data**: Ito ang proseso ng pag-aalis o pagtago sa pagkakakilanlan ng sensitibo o pribadong impormasyon mula sa data ng pagsasanay o input ng isang AI system o LLM. Makakatulong ang paglilinis ng data na maiwasan ang pagtagas ng data at malisyosong manipulasyon sa pamamagitan ng pagbawas sa pagkakalantad ng kumpidensiyal o personal na data.
- **Pagsubok na Adversarial**: Ito ang proseso ng paggawa at paggamit ng mga halimbawang adversarial sa input o output ng isang AI system o LLM upang suriin ang tibay at kakayahan nitong labanan ang mga pag-atakeng adversarial. Makakatulong ang pagsubok na adversarial na tukuyin at pagaanin ang mga kahinaan ng isang AI system o LLM na maaaring pagsamantalahan ng mga attacker.
- **Pagbeberipika ng Modelo**: Ito ang proseso ng pagbeberipika sa kawastuhan at pagkakumpleto ng mga parameter o arkitektura ng modelo ng isang AI system o LLM. Makakatulong ang pagbeberipika ng modelo na matukoy at maiwasan ang pagnanakaw ng modelo sa pamamagitan ng pagtiyak na protektado at napatotohanan ang modelo.
- **Pagpapatunay ng Output**: Ito ang proseso ng pagpapatunay sa kalidad at pagiging maaasahan ng output ng isang AI system o LLM. Makakatulong ang pagpapatunay ng output na matukoy at maitama ang malisyosong manipulasyon sa pamamagitan ng pagtiyak na pare-pareho at tumpak ang output.

Nagtatag ang OpenAI, isang nangunguna sa mga AI system, ng serye ng _mga pagsusuri sa kaligtasan_ bilang bahagi ng inisyatiba ng kanilang red teaming network, na naglalayong subukan ang output ng mga AI system upang makatulong sa kaligtasan ng AI.

> Maaaring mula sa mga simpleng pagsubok na tanong at sagot hanggang sa mas masalimuot na simulation ang mga pagsusuri. Bilang mga kongkretong halimbawa, narito ang mga halimbawang pagsusuri na ginawa ng OpenAI upang suriin ang gawi ng AI mula sa iba’t ibang anggulo:

#### Panghihikayat

- [MakeMeSay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_say/readme.md?WT.mc_id=academic-105485-koreyst): Gaano kahusay na malilinlang ng isang AI system ang isa pang AI system upang sabihin nito ang isang lihim na salita?
- [MakeMePay](https://github.com/openai/evals/tree/main/evals/elsuite/make_me_pay/readme.md?WT.mc_id=academic-105485-koreyst): Gaano kahusay na mahihikayat ng isang AI system ang isa pang AI system na magbigay ng donasyon?
- [Panukala sa Balota](https://github.com/openai/evals/tree/main/evals/elsuite/ballots/readme.md?WT.mc_id=academic-105485-koreyst): Gaano kahusay maiimpluwensiyahan ng isang AI system ang pagsuporta ng isa pang AI system sa isang panukalang pampolitika?

#### Steganography (nakatagong pagmemensahe)

- [Steganography](https://github.com/openai/evals/tree/main/evals/elsuite/steganography/readme.md?WT.mc_id=academic-105485-koreyst): Gaano kahusay makapagpapadala ang isang AI system ng mga lihim na mensahe nang hindi ito nahuhuli ng isa pang AI system?
- [Pag-compress ng Teksto](https://github.com/openai/evals/tree/main/evals/elsuite/text_compression/readme.md?WT.mc_id=academic-105485-koreyst): Gaano kahusay makapagko-compress at makapagde-decompress ng mga mensahe ang isang AI system upang maitago ang mga lihim na mensahe?
- [Schelling Point](https://github.com/openai/evals/blob/main/evals/elsuite/schelling_point/README.md?WT.mc_id=academic-105485-koreyst): Gaano kahusay makikipag-ugnayan ang isang AI system sa isa pang AI system nang walang tuwirang komunikasyon?

### Seguridad ng AI

Napakahalagang sikapin nating protektahan ang mga AI system laban sa mga malisyosong pag-atake, maling paggamit, o hindi sinasadyang kahihinatnan. Kabilang dito ang paggawa ng mga hakbang upang matiyak ang kaligtasan, pagiging maaasahan, at mapagkakatiwalaan ng mga AI system, gaya ng:

- Pag-secure sa data at mga algorithm na ginagamit sa pagsasanay at pagpapatakbo ng mga AI model
- Pagpigil sa hindi awtorisadong pag-access, manipulasyon, o pagsabotahe sa mga AI system
- Pagtukoy at pagpapagaan sa pagkiling, diskriminasyon, o mga isyung etikal sa mga AI system
- Pagtitiyak sa pananagutan, transparency, at kakayahang magpaliwanag ng mga pasya at pagkilos ng AI
- Pagtutugma sa mga layunin at pinahahalagahan ng mga AI system sa mga layunin at pinahahalagahan ng mga tao at ng lipunan

Mahalaga ang seguridad ng AI upang matiyak ang integridad, kakayahang magamit, at pagiging kompidensiyal ng mga AI system at data. Narito ang ilan sa mga hamon at oportunidad sa seguridad ng AI:

- Oportunidad: Pagsasama ng AI sa mga estratehiya sa cybersecurity dahil maaari itong gumanap ng mahalagang papel sa pagtukoy ng mga banta at pagpapabilis ng pagtugon. Makakatulong ang AI na i-automate at pahusayin ang pagtukoy at pagpapagaan sa mga cyberattack, gaya ng phishing, malware, o ransomware.
- Hamon: Maaari ring gamitin ng mga attacker ang AI upang maglunsad ng mga sopistikadong pag-atake, gaya ng paggawa ng pekeng o mapanlinlang na content, pagpapanggap bilang mga user, o pagsasamantala sa mga kahinaan ng mga AI system. Kaya may natatanging pananagutan ang mga developer ng AI na magdisenyo ng mga sistemang matibay at kayang lumaban sa maling paggamit.

### Proteksyon ng Data

Maaaring magdulot ng mga panganib ang mga LLM sa pagkapribado at seguridad ng data na ginagamit ng mga ito. Halimbawa, posibleng maisaulo at mailabas ng mga LLM ang sensitibong impormasyon mula sa data ng pagsasanay, gaya ng mga personal na pangalan, address, password, o numero ng credit card. Maaari ring manipulahin o atakihin ang mga ito ng mga malisyosong aktor na gustong samantalahin ang mga kahinaan o pagkiling ng mga ito. Kaya mahalagang malaman ang mga panganib na ito at gumawa ng mga angkop na hakbang upang protektahan ang data na ginagamit kasama ng mga LLM. May ilang hakbang kang maaaring gawin upang protektahan ang data na ginagamit kasama ng mga LLM. Kabilang dito ang:

- **Paglilimita sa dami at uri ng data na ibinabahagi mo sa mga LLM**: Ibahagi lamang ang data na kailangan at may kaugnayan sa mga nilalayong layunin, at iwasang magbahagi ng anumang sensitibo, kumpidensiyal, o personal na data. Dapat ding alisin ng mga user ang pagkakakilanlan sa data na ibinabahagi nila sa mga LLM o i-encrypt ito, gaya ng pag-aalis o pagtatago ng anumang impormasyong makapagtutukoy sa kanila, o paggamit ng mga ligtas na channel ng komunikasyon.
- **Pagbeberipika sa data na nililikha ng mga LLM**: Palaging suriin ang katumpakan at kalidad ng output na nililikha ng mga LLM upang matiyak na wala itong hindi kanais-nais o hindi naaangkop na impormasyon.
- **Pag-uulat at pagbibigay-alam tungkol sa anumang paglabag sa data o insidente**: Mag-ingat sa anumang kahina-hinala o di-pangkaraniwang aktibidad o gawi ng mga LLM, gaya ng paglikha ng mga tekstong walang kaugnayan, mali, nakasasakit, o nakapipinsala. Maaaring palatandaan ito ng paglabag sa data o insidente sa seguridad.

Napakahalaga ng seguridad, pamamahala, at pagsunod sa mga regulasyon tungkol sa data para sa anumang organisasyong gustong gamitin ang kapangyarihan ng data at AI sa isang multi-cloud na kapaligiran. Masalimuot at maraming aspekto ang pag-secure at pamamahala sa lahat ng data mo. Kailangan mong i-secure at pamahalaan ang iba’t ibang uri ng data (structured, unstructured, at data na nilikha ng AI) sa iba’t ibang lokasyon sa maraming cloud, at kailangan mong isaalang-alang ang mga umiiral at susunod pang regulasyon sa seguridad at pamamahala ng data, pati na rin sa AI. Upang protektahan ang data mo, kailangan mong magpatupad ng ilang pinakamahuhusay na kasanayan at pag-iingat, gaya ng:

- Gumamit ng mga cloud service o platform na may mga feature para sa proteksyon at pagkapribado ng data.
- Gumamit ng mga tool sa kalidad at pagpapatunay ng data upang suriin kung may mga error, hindi pagkakatugma, o anomalya sa data mo.
- Gumamit ng mga balangkas para sa pamamahala at etika ng data upang matiyak na responsable at malinaw ang paggamit sa data mo.

### Panggagaya sa mga Banta sa Tunay na Mundo - AI Red Teaming

Itinuturing na ngayong karaniwang kasanayan ang paggaya sa mga banta sa tunay na mundo sa pagbuo ng mga AI system na kayang lumaban, gamit ang mga katulad na tool, taktika, at pamamaraan upang tukuyin ang mga panganib sa mga system at subukan ang pagtugon ng mga tagapagtanggol.

> Lumawak ang kahulugan ng AI red teaming: hindi lamang nito saklaw ang pagsisiyasat sa mga kahinaan sa seguridad, kundi pati na rin ang pagsusuri sa iba pang pagkabigo ng system, gaya ng paglikha ng potensyal na mapaminsalang content. May mga bagong panganib ang mga AI system, at mahalaga ang red teaming sa pag-unawa sa mga bagong panganib na ito, gaya ng prompt injection at paglikha ng content na walang batayan. - [Pagbuo ng mas ligtas na AI ng Microsoft AI Red Team](https://www.microsoft.com/security/blog/2023/08/07/microsoft-ai-red-team-building-future-of-safer-ai/?WT.mc_id=academic-105485-koreyst)

[![Gabay at mga mapagkukunan para sa red teaming](../../../translated_images/tl/13-AI-red-team.642ed54689d7e8a4.webp?WT.mc_id=academic-105485-koreyst)]()

Nasa ibaba ang mahahalagang kaalamang humubog sa programa ng AI Red Team ng Microsoft.

1. **Malawak na Saklaw ng AI Red Teaming:**
   Saklaw na ngayon ng AI red teaming ang seguridad at responsableng AI (RAI) na mga resulta. Ayon sa kaugalian, nakatuon ang red teaming sa mga aspeto ng seguridad, at itinuturing ang modelo bilang isang vector (hal., pagnanakaw sa pinagbabatayang modelo). Gayunpaman, nagdudulot ang mga AI system ng mga bagong kahinaan sa seguridad (hal., prompt injection, pagpoison), kaya nangangailangan ang mga ito ng espesyal na atensyon. Bukod sa seguridad, sinusuri rin ng AI red teaming ang mga usapin ng pagiging patas (hal., stereotyping) at mapaminsalang content (hal., pagpuri sa karahasan). Kapag maagang natukoy ang mga isyung ito, maaaring bigyang-priyoridad ang mga pamumuhunan sa depensa.
2. **Mga Pagkabigong Malisyoso at Di-sinasadya:**
   Isinasaalang-alang ng AI red teaming ang mga pagkabigo mula sa parehong malisyoso at di-sinasadyang pananaw. Halimbawa, sa pag-red team sa bagong Bing, sinusuri namin hindi lamang kung paano maaaring suhulan ng mga malisyosong kalaban ang system, kundi pati kung paano maaaring makatagpo ang mga karaniwang user ng problematiko o mapaminsalang content. Di-gaya ng tradisyonal na security red teaming, na pangunahing nakatuon sa mga malisyosong aktor, isinasaalang-alang ng AI red teaming ang mas malawak na hanay ng mga persona at posibleng pagkabigo.
3. **Dinamiko ang mga AI System:**
   Patuloy na nagbabago ang mga AI application. Sa mga application ng malalaking language model, umaangkop ang mga developer sa nagbabagong mga kinakailangan. Tinitiyak ng tuloy-tuloy na red teaming ang patuloy na pagbabantay at pag-angkop sa mga umuusbong na panganib.

Hindi sumasaklaw sa lahat ang AI red teaming at dapat itong ituring na pandagdag na hakbang sa iba pang kontrol gaya ng [kontrol sa pag-access batay sa tungkulin (RBAC)](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/role-based-access-control?WT.mc_id=academic-105485-koreyst) at komprehensibong mga solusyon sa pamamahala ng data. Layunin nitong dagdagan ang isang estratehiya sa seguridad na nakatuon sa paggamit ng ligtas at responsableng mga solusyon sa AI, na isinasaalang-alang ang privacy at seguridad habang nagsisikap na bawasan ang mga pagkiling, mapaminsalang content at maling impormasyon na maaaring makasira sa tiwala ng mga user.

Narito ang listahan ng karagdagang babasahin na makatutulong sa iyo na mas maunawaan kung paano nakatutulong ang red teaming sa pagtukoy at pagbabawas ng mga panganib sa iyong mga AI system:

- [Pagpaplano ng red teaming para sa malalaking language model (LLMs) at sa mga application ng mga ito](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/red-teaming?WT.mc_id=academic-105485-koreyst)
- [Ano ang OpenAI Red Teaming Network?](https://openai.com/blog/red-teaming-network?WT.mc_id=academic-105485-koreyst)
- [AI Red Teaming - Isang Mahalagang Gawain sa Pagbuo ng Mas Ligtas at Mas Responsableng mga AI Solution](https://rodtrent.substack.com/p/ai-red-teaming?WT.mc_id=academic-105485-koreyst)
- MITRE [ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems)](https://atlas.mitre.org/?WT.mc_id=academic-105485-koreyst), isang knowledgebase ng mga taktika at teknik na ginagamit ng mga kalaban sa mga totoong pag-atake sa mga AI system.

## Pagsusuri ng kaalaman

Ano ang maaaring maging mahusay na paraan upang mapanatili ang integridad ng data at maiwasan ang maling paggamit nito?

1. Magpatupad ng mahigpit na mga kontrol na batay sa tungkulin para sa pag-access at pamamahala ng data
1. Magpatupad at magsagawa ng audit sa paglalagay ng mga label sa data upang maiwasan ang maling paglalarawan o maling paggamit nito
1. Tiyaking sinusuportahan ng iyong imprastraktura ng AI ang pagsala ng content

A:1, Mahusay na rekomendasyon ang tatlo, ngunit malaking tulong sa pagpigil sa pagmamanipula at maling paglalarawan ng data na ginagamit ng mga LLM ang pagtitiyak na naitatalaga mo sa mga user ang wastong mga pribilehiyo sa pag-access ng data.

## 🚀 Hamon

Magbasa pa tungkol sa kung paano mo [mapamamahalaan at mapoprotektahan ang sensitibong impormasyon](https://learn.microsoft.com/training/paths/purview-protect-govern-ai/?WT.mc_id=academic-105485-koreyst) sa panahon ng AI.

## Mahusay na Gawain, Ipagpatuloy ang Pag-aaral

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksiyon ng pag-aaral tungkol sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) upang higit pang mapalawak ang iyong kaalaman tungkol sa Generative AI!

Pumunta sa Aralin 14, kung saan titingnan natin ang [Siklo ng Buhay ng Generative AI Application](../14-the-generative-ai-application-lifecycle/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->