# Panimula sa Generative AI at Large Language Models

[![Panimula sa Generative AI at Large Language Models](../../../translated_images/tl/01-lesson-banner.2424cfd092f43366.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/lFXQkBvEe0o?si=6ZBcQTwLJJDpnX0K)

_(I-click ang larawan sa itaas para mapanood ang video ng araling ito)_

Ang Generative AI ay isang uri ng artificial intelligence na kayang bumuo ng teksto, mga larawan, at iba pang uri ng nilalaman. Ang dahilan kung bakit kahanga-hanga ang teknolohiyang ito ay ginagawa nitong naaabot ng lahat ang AI—magagamit ito ng sinuman gamit lamang ang isang text prompt, isang pangungusap na isinulat sa natural na wika. Hindi mo kailangang matuto ng wikang gaya ng Java o SQL para makagawa ng kapaki-pakinabang na bagay. Gamitin lang ang sarili mong wika, sabihin kung ano ang gusto mo, at magbibigay ng mungkahi ang isang AI model. Napakalawak ng mga aplikasyon at epekto nito: makapagsusulat ka o makauunawa ng mga ulat, makabubuo ng mga application, at marami pang iba—sa loob lamang ng ilang segundo.

Sa kurikulum na ito, tatalakayin natin kung paano ginagamit ng aming startup ang Generative AI para magbukas ng mga bagong posibilidad sa larangan ng edukasyon, at kung paano natin hinaharap ang mga di-maiiwasang hamon kaugnay ng mga implikasyon nito sa lipunan at mga limitasyon ng teknolohiya.

## Panimula

Tatalakayin sa araling ito ang:

- Panimula sa sitwasyon ng negosyo: ang ideya at misyon ng aming startup.
- Generative AI at kung paano tayo napunta sa kasalukuyang kalagayan ng teknolohiya.
- Kung paano gumagana ang isang large language model.
- Mga pangunahing kakayahan at praktikal na gamit ng Large Language Models.

## Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang araling ito, mauunawaan mo ang:

- Kung ano ang generative AI at kung paano gumagana ang Large Language Models.
- Kung paano mo magagamit ang large language models sa iba’t ibang gamit, lalo na sa mga sitwasyon sa edukasyon.

## Sitwasyon: ang aming startup sa edukasyon

Ang Generative Artificial Intelligence (AI) ay kumakatawan sa rurok ng teknolohiya ng AI, at itinutulak ang mga hangganan ng dating inaakalang imposible. Maraming kakayahan at aplikasyon ang mga generative AI model, ngunit sa kurikulum na ito, tutuklasin natin kung paano nito binabago ang edukasyon sa pamamagitan ng isang kathang-isip na startup. Tatawagin natin ang startup na ito na _aming startup_. Nasa larangan ng edukasyon ang aming startup, at ang ambisyosong pahayag ng misyon nito ay

> _pagpapahusay sa aksesibilidad ng pagkatuto sa buong mundo, pagtiyak ng pantay na akses sa edukasyon, at pagbibigay ng mga karanasan sa pagkatutong naaayon sa pangangailangan ng bawat mag-aaral_.

Alam ng pangkat ng aming startup na hindi natin makakamit ang layuning ito nang hindi ginagamit ang isa sa pinakamakapangyarihang kasangkapan sa makabagong panahon—ang Large Language Models (LLMs).

Inaasahang babaguhin ng Generative AI ang paraan ng ating pagkatuto at pagtuturo ngayon. Magkakaroon ang mga mag-aaral ng mga virtual na guro na magagamit 24 oras bawat araw at makapagbibigay ng maraming impormasyon at halimbawa, habang magagamit naman ng mga guro ang mga makabagong kasangkapan para tasahin ang kanilang mga mag-aaral at magbigay ng puna.

![Limang batang mag-aaral na nakatingin sa monitor - larawan mula sa DALLE2](../../../translated_images/tl/students-by-DALLE2.b70fddaced1042ee.webp?WT.mc_id=academic-105485-koreyst)

Bilang panimula, bigyang-kahulugan natin ang ilang pangunahing konsepto at terminolohiyang gagamitin natin sa buong kurikulum.

## Paano nabuo ang Generative AI?

Sa kabila ng pambihirang _ingay_ na nalikha kamakailan dahil sa pag-aanunsyo ng mga generative AI model, ilang dekada nang ginagawa ang teknolohiyang ito; noon pang dekada 60 nagsimula ang mga unang pagsisikap sa pananaliksik. Nasa yugto na tayo ngayon kung saan may mga kakayahang kognitibo na tulad ng sa tao ang AI, gaya ng pakikipag-usap na makikita, halimbawa, sa [OpenAI ChatGPT](https://openai.com/chatgpt) o sa [Microsoft Copilot](https://copilot.microsoft.com/?WT.mc_id=academic-105485-koreyst), na gumagamit din ng GPT model para sa karanasan nito sa pakikipag-usap at paghahanap sa web.

Kung babalikan natin ang nakaraan, binubuo ang pinakaunang prototype ng AI ng mga chatbot na tina-type ang mga mensahe at umaasa sa isang knowledge base na hinango mula sa isang pangkat ng mga eksperto at inilagay sa computer. Naibibigay ang mga sagot mula sa knowledge base kapag lumitaw sa input na teksto ang mga keyword.
Gayunman, di-nagtagal ay naging malinaw na hindi madaling palawakin ang ganitong pamamaraan na gumagamit ng mga chatbot na tina-type ang mga mensahe.

### Isang estadistikal na pamamaraan sa AI: Machine Learning

Dumating ang isang mahalagang pagbabago noong dekada 90, nang gamitin ang estadistikal na pamamaraan sa pagsusuri ng teksto. Nagbunga ito ng mga bagong algorithm—na kilala bilang machine learning—na kayang matuto ng mga pattern mula sa datos nang hindi tahasang ipinoprograma. Nagbibigay-daan ang pamamaraang ito sa mga makina na gayahin ang pag-unawa ng tao sa wika: sinasanay ang isang statistical model gamit ang mga pares ng teksto at label, upang maiuri nito ang hindi pa nakikilalang input na teksto gamit ang paunang itinakdang label na kumakatawan sa layunin ng mensahe.

### Mga neural network at makabagong virtual assistant

Sa mga nagdaang taon, nag-udyok sa pananaliksik sa AI ang teknolohikal na pag-unlad ng hardware, na kayang humawak ng mas maraming datos at mas masalimuot na pagkukuwenta. Nagbunga ito ng pagbuo ng mga advanced na machine learning algorithm na kilala bilang neural network o deep learning algorithm.

Ang mga neural network (at lalo na ang Recurrent Neural Networks – RNNs) ay lubhang nagpahusay sa pagpoproseso ng natural na wika. Dahil dito, mas makahulugan nang naipapakita ang kahulugan ng teksto, at napahahalagahan ang konteksto ng isang salita sa pangungusap.

Ito ang teknolohiyang nagpaandar sa mga virtual assistant na nagsimulang lumitaw noong unang dekada ng bagong siglo. Mahusay silang umunawa ng wika ng tao, tumukoy ng pangangailangan, at magsagawa ng aksiyong tutugon dito—gaya ng pagsagot gamit ang paunang itinakdang script o paggamit ng serbisyo ng third party.

### Generative AI sa kasalukuyan

Iyan ang naging daan natin tungo sa Generative AI sa kasalukuyan, na maituturing na bahagi ng deep learning.

![AI, ML, DL at Generative AI](../../../translated_images/tl/AI-diagram.c391fa518451a40d.webp?WT.mc_id=academic-105485-koreyst)

Matapos ang ilang dekadang pananaliksik sa larangan ng AI, nalampasan ng isang bagong arkitektura ng modelo—na tinatawag na _Transformer_ —ang mga limitasyon ng RNN. Kaya nitong tumanggap ng mas mahahabang pagkakasunod-sunod ng teksto bilang input. Nakabatay ang mga Transformer sa mekanismo ng attention, na nagbibigay-daan sa modelo na magtalaga ng magkakaibang bigat sa mga input na natatanggap nito at “mas bigyang-pansin” ang mga bahaging naglalaman ng pinakamahalagang impormasyon, saanman matatagpuan ang mga iyon sa pagkakasunod-sunod ng teksto.

Karamihan sa mga kamakailang generative AI model—na kilala rin bilang Large Language Models (LLMs)—ay nakabatay nga sa arkitekturang ito, dahil gumagana ang mga ito gamit ang tekstuwal na input at output. Kapansin-pansin sa mga modelong ito—na sinanay gamit ang napakaraming walang label na datos mula sa iba’t ibang mapagkukunan gaya ng mga aklat, artikulo, at website—na maaari silang iakma sa napakaraming gawain at makabuo ng tekstong wasto ang balarila at tila malikhain. Kaya hindi lamang nila lubhang pinahusay ang kakayahan ng makina na “umunawa” ng input na teksto; nagbigay-daan din sila sa kakayahan nitong bumuo ng orihinal na sagot sa wika ng tao.

## Paano gumagana ang large language models?

Sa susunod na kabanata, tatalakayin natin ang iba’t ibang uri ng Generative AI model. Pero sa ngayon, tingnan natin kung paano gumagana ang large language models, lalo na ang OpenAI GPT (Generative Pre-trained Transformer) models.

- **Tokenizer: mula teksto tungo sa mga numero**: Tumatanggap ng teksto bilang input at bumubuo ng teksto bilang output ang Large Language Models. Gayunman, dahil mga statistical model ang mga ito, mas mahusay silang gumana sa mga numero kaysa sa mga pagkakasunod-sunod ng teksto. Kaya pinoproseso muna ng tokenizer ang bawat input ng modelo bago ito gamitin ng pangunahing modelo. Ang token ay isang tipak ng teksto na binubuo ng pabagu-bagong bilang ng mga karakter, kaya pangunahing gawain ng tokenizer na hatiin ang input sa isang array ng mga token. Pagkatapos, itinatapat sa bawat token ang isang token index, na siyang integer encoding ng orihinal na tipak ng teksto.

![Halimbawa ng tokenization](../../../translated_images/tl/tokenizer-example.80a5c151ee7d1bd4.webp?WT.mc_id=academic-105485-koreyst)

- **Paghula sa mga output token**: Kapag may n token bilang input (kung saan nag-iiba ang pinakamataas na bilang na n sa bawat modelo), kayang hulaan ng modelo ang isang token bilang output. Isinasama ang token na ito sa input ng susunod na pag-ulit, sa paraang lumalawak ang window. Dahil dito, mas nagiging maayos para sa user ang pagkuha ng isa (o maraming) pangungusap bilang sagot. Ipinapaliwanag nito kung bakit, kung nakagamit ka na ng ChatGPT, maaaring napansin mong kung minsan ay tila tumitigil ito sa gitna ng pangungusap.

- **Proseso ng pagpili: distribusyon ng probabilidad**: Pinipili ng modelo ang output token batay sa posibilidad na sumunod ito sa kasalukuyang pagkakasunod-sunod ng teksto. Ito ay dahil hinuhulaan ng modelo ang distribusyon ng probabilidad ng lahat ng posibleng “susunod na token,” batay sa pagsasanay nito. Gayunman, hindi palaging pinipili ang token na may pinakamataas na probabilidad mula sa nabubuong distribusyon. Nagdaragdag ng antas ng pagiging random sa pagpiling ito, kaya hindi deterministiko ang kilos ng modelo—hindi tayo nakakakuha ng eksaktong parehong output para sa parehong input. Idinaragdag ang pagiging random na ito para gayahin ang malikhaing pag-iisip, at maaari itong iakma gamit ang parameter ng modelo na tinatawag na temperature.

## Paano magagamit ng aming startup ang Large Language Models?

Ngayong mas nauunawaan na natin kung paano gumagana ang large language model, tingnan natin ang ilang praktikal na halimbawa ng mga karaniwang gawaing mahusay nitong maisasagawa, habang isinasaalang-alang ang sitwasyon ng aming negosyo.
Sinabi natin na ang pangunahing kakayahan ng Large Language Model ay _ang bumuo ng teksto mula sa simula, batay sa input na teksto na isinulat sa natural na wika_.

Pero anong uri ng input at output na teksto?
Tinatawag na prompt ang input ng large language model, samantalang completion naman ang output. Tumutukoy ang terminong ito sa mekanismo ng modelo na bumubuo ng susunod na token upang kumpletuhin ang kasalukuyang input. Tatalakayin natin nang malaliman kung ano ang prompt at kung paano ito idisenyo para masulit ang ating modelo. Pero sa ngayon, sabihin na lang natin na maaaring kabilang sa prompt ang:

- Isang **tagubilin** na tumutukoy sa uri ng output na inaasahan natin mula sa modelo. Maaaring may kasamang ilang halimbawa o karagdagang datos ang tagubiling ito.

  1. Pagbubuod ng isang artikulo, aklat, mga review ng produkto at iba pa, pati pagkuha ng mga kaalaman mula sa hindi nakaayos na datos.
    
    ![Halimbawa ng pagbubuod](../../../translated_images/tl/summarization-example.7b7ff97147b3d790.webp?WT.mc_id=academic-105485-koreyst)
  
  2. Malikhaing pagbuo ng ideya at disenyo ng isang artikulo, sanaysay, takdang-aralin at iba pa.
      
     ![Halimbawa ng malikhaing pagsulat](../../../translated_images/tl/creative-writing-example.e24a685b5a543ad1.webp?WT.mc_id=academic-105485-koreyst)

- Isang **tanong**, na inihaharap bilang pakikipag-usap sa isang agent.
  
  ![Halimbawa ng pakikipag-usap](../../../translated_images/tl/conversation-example.60c2afc0f595fa59.webp?WT.mc_id=academic-105485-koreyst)

- Isang tipak ng **tekstong kukumpletuhin**, na di-tuwirang humihingi ng tulong sa pagsulat.
  
  ![Halimbawa ng pagkumpleto ng teksto](../../../translated_images/tl/text-completion-example.cbb0f28403d42752.webp?WT.mc_id=academic-105485-koreyst)

- Isang tipak ng **code** kasama ang kahilingang ipaliwanag at idokumento ito, o komentong humihiling na bumuo ng piraso ng code na gagawa ng partikular na gawain.
  
  ![Halimbawa ng coding](../../../translated_images/tl/coding-example.50ebabe8a6afff20.webp?WT.mc_id=academic-105485-koreyst)

Payak lamang ang mga halimbawa sa itaas at hindi nilalayong ipakita nang lubusan ang mga kakayahan ng Large Language Models. Layunin ng mga ito na ipakita ang potensyal ng paggamit ng generative AI, lalo na ngunit hindi lamang sa mga konteksto ng edukasyon.

Hindi rin perpekto ang output ng isang generative AI model, at kung minsan ay maaari itong makasama sa output kapag naging labis ang pagiging malikhain ng modelo. Maaari itong magresulta sa kombinasyon ng mga salita na maaaring unawain ng tao bilang pagbaluktot sa realidad, o kaya ay makainsulto. Hindi matalino ang Generative AI—kahit man lang kung gagamitin ang mas malawak na kahulugan ng katalinuhan, na kinabibilangan ng kritikal at malikhaing pangangatwiran o emosyonal na katalinuhan. Hindi ito deterministiko at hindi ito mapagkakatiwalaan, dahil maaari nitong pagsamahin ang mga imbentong bagay, gaya ng mga maling sanggunian, nilalaman, at pahayag, sa tamang impormasyon at iharap ang mga ito sa mapanghikayat at kumpiyansang paraan. Sa mga susunod na aralin, tatalakayin natin ang lahat ng limitasyong ito at aalamin kung ano ang magagawa natin para mabawasan ang mga ito.

## Takdang-aralin

Magbasa pa tungkol sa [generative AI](https://en.wikipedia.org/wiki/Generative_artificial_intelligence?WT.mc_id=academic-105485-koreyst) at subukang tukuyin ang isang larangang paglalagyan mo ng generative AI sa kasalukuyan na wala pa nito. Paano mag-iiba ang epekto nito kumpara sa paggawa sa “lumang paraan”? May magagawa ka ba na hindi mo nagagawa noon, o mas mabilis ka ba? Sumulat ng 300-salitang buod tungkol sa magiging hitsura ng pinapangarap mong AI startup at magsama ng mga pamagat gaya ng “Problema,” “Paano ko gagamitin ang AI,” “Epekto,” at kung gusto mo, isang business plan.

Kung ginawa mo ang gawaing ito, maaaring handa ka na ring mag-apply sa incubator program ng Microsoft, ang [Microsoft for Startups Founders Hub](https://www.microsoft.com/startups?WT.mc_id=academic-105485-koreyst) kung saan nag-aalok kami ng mga kredito para sa Azure at OpenAI, mentoring, at marami pang iba. Tingnan ito!

## Pagsusulit sa kaalaman

Alin ang totoo tungkol sa large language models?

1. Palagi kang makakakuha ng eksaktong parehong sagot.
1. Perpekto ang ginagawa nito; mahusay ito sa pagdaragdag ng mga numero, paggawa ng gumaganang code, at iba pa.
1. Maaaring mag-iba ang sagot kahit iisang prompt ang gamitin. Mahusay din ito sa pagbibigay sa iyo ng unang burador ng isang bagay, teksto man o code. Pero kailangan mo pang pagandahin ang mga resulta.

A: 3. Hindi deterministiko ang isang LLM kaya nag-iiba ang sagot, ngunit makokontrol mo ang antas ng pagbabago nito gamit ang setting na temperature. Hindi mo rin dapat asahang perpekto nitong magagawa ang mga bagay. Nariyan ito para akuin ang mabibigat na gawain, kaya madalas ay makakakuha ka ng mahusay na unang pagsubok sa isang bagay na kailangan mo pang unti-unting pagandahin.

## Mahusay na Gawain! Ipagpatuloy ang Paglalakbay

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksiyon ng pag-aaral tungkol sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para patuloy na mapalawak ang iyong kaalaman tungkol sa Generative AI!

Pumunta sa Aralin 2, kung saan titingnan natin kung paano [suriin at paghambingin ang iba’t ibang uri ng LLM](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->