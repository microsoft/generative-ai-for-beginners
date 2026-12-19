[![Mga Open Source Model](../../../translated_images/tl/16-lesson-banner.6b56555e8404fda1.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/CuICgfuHFSg?si=x8SpFRUsIxM9dohN)

## Panimula

Kapana-panabik at patuloy na nagbabago ang mundo ng mga open-source na LLM. Layunin ng araling ito na magbigay ng masusing pagtalakay sa mga open-source na modelo. Kung naghahanap ka ng impormasyon tungkol sa paghahambing ng mga proprietary na modelo at mga open-source na modelo, pumunta sa [araling “Pagtuklas at Paghahambing ng Iba't Ibang LLM”](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst). Tatalakayin din sa araling ito ang fine-tuning, ngunit makakakita ka ng mas detalyadong paliwanag sa [araling “Fine-Tuning ng mga LLM”](../18-fine-tuning/README.md?WT.mc_id=academic-105485-koreyst).

## Mga layunin sa pagkatuto

- Maunawaan ang mga open-source na modelo
- Maunawaan ang mga pakinabang ng paggamit ng mga open-source na modelo
- Tuklasin ang mga open model na makukuha sa Hugging Face at sa katalogo ng modelo ng Microsoft Foundry

## Ano ang mga Open-Source na Modelo?

Mahalaga ang naging papel ng open-source software sa paglago ng teknolohiya sa iba't ibang larangan. Ang Open Source Initiative (OSI) ay nagtakda ng [10 pamantayan para sa software](https://web.archive.org/web/20241126001143/https://opensource.org/osd?WT.mc_id=academic-105485-koreyst) upang mauri ito bilang open source. Dapat malayang ibahagi ang source code sa ilalim ng lisensyang inaprubahan ng OSI.

Bagama't may pagkakatulad ang pagbuo ng mga LLM sa pagbuo ng software, hindi eksaktong pareho ang proseso. Dahil dito, nagkaroon ng maraming talakayan sa komunidad tungkol sa kahulugan ng open source sa konteksto ng mga LLM. Upang umayon ang isang modelo sa tradisyonal na depinisyon ng open source, dapat na pampublikong makuha ang sumusunod na impormasyon:

- Mga dataset na ginamit sa pagsasanay ng modelo.
- Buong mga timbang ng modelo bilang bahagi ng pagsasanay.
- Ang code para sa pagsusuri.
- Ang code para sa fine-tuning.
- Buong mga timbang ng modelo at mga sukatan sa pagsasanay.

Sa kasalukuyan, iilang modelo lamang ang tumutugon sa mga pamantayang ito. Ang [modelong OLMo na ginawa ng Allen Institute for Artificial Intelligence (AllenAI)](https://huggingface.co/allenai/OLMo-7B?WT.mc_id=academic-105485-koreyst) ay kabilang sa kategoryang ito.

Para sa araling ito, tatawagin na lang natin ang mga modelo na “open model” dahil maaaring hindi tumutugon ang mga ito sa mga pamantayan sa itaas sa oras ng pagsulat nito.

## Mga Pakinabang ng mga Open Model

**Lubos na Nako-customize** - Dahil inilalabas ang mga open model kasama ang detalyadong impormasyon tungkol sa pagsasanay, maaaring baguhin ng mga mananaliksik at developer ang mga panloob na bahagi ng modelo. Dahil dito, maaaring gumawa ng mga modelong lubos na espesyalisado at ini-fine-tune para sa isang partikular na gawain o larangan ng pag-aaral. Kabilang sa mga halimbawa nito ang pagbuo ng code, mga operasyong matematikal, at biyolohiya.

**Gastos** - Mas mababa ang gastos kada token sa paggamit at pag-deploy ng mga modelong ito kaysa sa mga proprietary na modelo. Kapag bumubuo ng mga application ng Generative AI, dapat isaalang-alang ang performance kumpara sa presyo kapag ginagamit ang mga modelong ito para sa iyong use case.

![Gastos ng Modelo](../../../translated_images/tl/model-price.3f5a3e4d32ae00b4.webp?WT.mc_id=academic-105485-koreyst)
Pinagmulan: Artificial Analysis

**Kakayahang Umangkop** - Nagbibigay-daan sa iyo ang paggamit ng mga open model na maging flexible sa pagpili o pagsasama-sama ng iba't ibang modelo. Isang halimbawa nito ang [Mga Assistant ng HuggingChat ](https://huggingface.co/chat?WT.mc_id=academic-105485-koreyst) kung saan maaaring direktang pumili ang user ng modelong gagamitin sa user interface:

![Pumili ng Modelo](../../../translated_images/tl/choose-model.f095d15bbac92214.webp?WT.mc_id=academic-105485-koreyst)

## Pagtuklas sa Iba't Ibang Open Model

### Llama 2

[LLama2](https://huggingface.co/meta-llama?WT.mc_id=academic-105485-koreyst), na binuo ng Meta, ay isang open model na na-optimize para sa mga application na nakabatay sa chat. Ito ay dahil sa paraan ng fine-tuning nito, na kinabibilangan ng maraming diyalogo at feedback ng tao. Sa paraang ito, nakagagawa ang modelo ng mas maraming resultang umaayon sa mga inaasahan ng tao, na nagbibigay ng mas magandang karanasan sa user.

Kabilang sa ilang halimbawa ng mga bersyong ini-fine-tune mula sa Llama ang [Japanese Llama](https://huggingface.co/elyza/ELYZA-japanese-Llama-2-7b?WT.mc_id=academic-105485-koreyst), na espesyalisado sa wikang Hapon, at [Llama Pro](https://huggingface.co/TencentARC/LLaMA-Pro-8B?WT.mc_id=academic-105485-koreyst), na pinahusay na bersyon ng batayang modelo.

### Mistral

[Mistral](https://huggingface.co/mistralai?WT.mc_id=academic-105485-koreyst) ay isang open model na lubos na nakatuon sa mataas na performance at kahusayan. Ginagamit nito ang paraang Mixture-of-Experts, na pinagsasama ang isang pangkat ng mga espesyalisadong expert model sa iisang sistema. Depende sa input, pinipili ang ilang modelo na gagamitin. Dahil dito, nagiging mas epektibo ang pagkukuwenta, dahil mga input lamang na saklaw ng espesyalisasyon ng mga modelo ang pinoproseso ng mga ito.

Kabilang sa ilang halimbawa ng mga bersyong ini-fine-tune mula sa Mistral ang [BioMistral](https://huggingface.co/BioMistral/BioMistral-7B?text=Mon+nom+est+Thomas+et+mon+principal?WT.mc_id=academic-105485-koreyst), na nakatuon sa larangang medikal, at [OpenMath Mistral](https://huggingface.co/nvidia/OpenMath-Mistral-7B-v0.1-hf?WT.mc_id=academic-105485-koreyst), na nagsasagawa ng mga pagkukuwentang matematikal.

### Falcon

[Falcon](https://huggingface.co/tiiuae?WT.mc_id=academic-105485-koreyst) ay isang LLM na ginawa ng Technology Innovation Institute (**TII**). Sinanay ang Falcon-40B gamit ang 40 bilyong parameter, at ipinakitang mas mahusay ang performance nito kaysa sa GPT-3 sa mas maliit na badyet sa pagkukuwenta. Dahil ito sa paggamit nito ng FlashAttention algorithm at multiquery attention, na nagpapababa sa mga kinakailangan sa memorya habang nag-i-inference. Dahil mas maikli ang inference time, angkop ang Falcon-40B para sa mga chat application.

Kabilang sa ilang halimbawa ng mga bersyong ini-fine-tune mula sa Falcon ang [OpenAssistant](https://huggingface.co/OpenAssistant/falcon-40b-sft-top1-560?WT.mc_id=academic-105485-koreyst), isang assistant na binuo gamit ang mga open model, at [GPT4ALL](https://huggingface.co/nomic-ai/gpt4all-falcon?WT.mc_id=academic-105485-koreyst), na naghahatid ng mas mataas na performance kaysa sa batayang modelo.

## Paano Pumili

Walang iisang tamang sagot sa pagpili ng open model. Mainam na panimulang hakbang ang paggamit sa feature na pagsala ayon sa gawain sa katalogo ng modelo ng Microsoft Foundry. Makakatulong ito sa iyo na maunawaan kung anong mga uri ng gawain ang pinag-aralan ng modelo. Nagpapanatili rin ang Hugging Face ng LLM Leaderboard na nagpapakita ng mga modelong may pinakamahusay na performance batay sa ilang partikular na sukatan.

Kapag naghahambing ng mga LLM sa iba't ibang uri, [Artificial Analysis](https://artificialanalysis.ai/?WT.mc_id=academic-105485-koreyst) ay isa pang mahusay na sanggunian:

![Kalidad ng Modelo](../../../translated_images/tl/model-quality.aaae1c22e00f7ee1.webp?WT.mc_id=academic-105485-koreyst)
Pinagmulan: Artificial Analysis

Kung may partikular kang use case, maaaring maging mabisa ang paghahanap ng mga bersyong ini-fine-tune na nakatuon sa kaparehong larangan. Mahusay ding magsubok ng maraming open model upang makita kung paano tumutugma ang performance ng mga ito sa mga inaasahan mo at ng iyong mga user

## Mga Susunod na Hakbang

Ang pinakamagandang bagay tungkol sa mga open model ay mabilis kang makapagsisimulang gumamit ng mga ito. Tingnan ang [katalogo ng modelo ng Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst), na nagtatampok ng partikular na koleksiyon sa Hugging Face na kinabibilangan ng mga modelong tinalakay natin dito.

## Hindi nagtatapos dito ang pagkatuto; ipagpatuloy ang paglalakbay

Pagkatapos makumpleto ang araling ito, tingnan ang aming [koleksiyon ng pagkatuto sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) upang patuloy na mapalawak ang iyong kaalaman sa Generative AI!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->