# Panimula sa Maliliit na Language Model para sa Generative AI para sa mga Baguhan
Isang kamangha-manghang larangan ng artificial intelligence ang Generative AI, na nakatuon sa paglikha ng mga sistemang may kakayahang bumuo ng bagong content. Maaaring kabilang sa content na ito ang teksto at mga larawan, musika, at maging ang buong virtual na kapaligiran. Isa sa mga pinakakapana-panabik na aplikasyon ng generative AI ay sa larangan ng mga language model.

## Ano ang mga Small Language Model?

Ang Small Language Model (SLM) ay isang pinaliit na bersyon ng large language model (LLM). Ginagamit nito ang marami sa mga prinsipyong arkitektural at teknik ng mga LLM, ngunit mas maliit nang malaki ang kinakailangang computing resources nito.

Isang subset ng mga language model ang mga SLM na idinisenyo upang bumuo ng tekstong kahawig ng isinulat ng tao. Di-gaya ng mas malalaking katulad nito, gaya ng GPT-4, mas compact at episyente ang mga SLM, kaya mainam ang mga ito para sa mga application na limitado ang computational resources. Sa kabila ng mas maliit na laki ng mga ito, nakakagawa pa rin ang mga ito ng iba’t ibang gawain. Karaniwang ginagawa ang mga SLM sa pamamagitan ng pag-compress o pag-distill ng mga LLM, na naglalayong mapanatili ang malaking bahagi ng functionality at mga kakayahang pangwika ng orihinal na modelo. Dahil sa pagliit ng modelo, nababawasan ang kabuuang pagiging komplikado nito, kaya nagiging mas episyente ang mga SLM sa paggamit ng memory at sa mga kinakailangan nitong computational resources. Sa kabila ng mga pag-optimize na ito, nakakagawa pa rin ang mga SLM ng malawak na hanay ng mga gawain sa natural language processing (NLP):

- Pagbuo ng Teksto: Paglikha ng magkakaugnay at angkop sa konteksto na mga pangungusap o talata.
- Pagkumpleto ng Teksto: Paghula at pagkumpleto ng mga pangungusap batay sa ibinigay na prompt.
- Pagsasalin: Pag-convert ng teksto mula sa isang wika tungo sa iba.
- Pagbubuod: Pagpapaikli sa mahahabang teksto upang maging mas maikli at madaling unawaing mga buod.

Gayunman, may ilang kapalit ito sa performance o lalim ng pag-unawa kumpara sa mas malalaking katulad nito.

## Paano Gumagana ang mga Small Language Model?
Sinasanay ang mga SLM gamit ang napakaraming text data. Sa pagsasanay, natututuhan ng mga ito ang mga pattern at estruktura ng wika, kaya nakakabuo ang mga ito ng tekstong tama sa gramatika at angkop sa konteksto. Kabilang sa proseso ng pagsasanay ang:

- Pangangalap ng Data: Pagtipon ng malalaking dataset ng teksto mula sa iba’t ibang pinagmulan.
- Paunang Pagproseso: Paglilinis at pagsasaayos ng data upang maging angkop ito para sa pagsasanay.
- Pagsasanay: Paggamit ng mga algorithm ng machine learning upang turuan ang modelo kung paano umunawa at bumuo ng teksto.
- Fine-Tuning: Pagsasaayos sa modelo upang mapahusay ang performance nito sa mga partikular na gawain.

Kaayon ng lumalaking pangangailangan para sa mga modelong maaaring i-deploy sa mga kapaligirang limitado ang resources, gaya ng mga mobile device o edge computing platform, ang pagbuo ng mga SLM. Maaaring hindi praktikal gamitin ang mga full-scale LLM sa mga ito dahil sa napakalaki nitong pangangailangan sa resources. Sa pagtutok sa episyensiya, binabalanse ng mga SLM ang performance at pagiging madaling ma-access, kaya nagiging mas malawak ang paggamit sa iba’t ibang larangan.

![slm](../../../translated_images/tl/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Mga Layunin sa Pagkatuto

Sa araling ito, layunin naming ipakilala ang kaalaman tungkol sa SLM at gamitin ito kasama ng Microsoft Phi-3 upang matutuhan ang iba’t ibang senaryo sa content na teksto, vision, at MoE.

Sa pagtatapos ng araling ito, dapat ay masasagot mo ang mga sumusunod na tanong:

- Ano ang SLM?
- Ano ang pagkakaiba ng SLM at LLM?
- Ano ang Microsoft Phi-3/3.5 Family?
- Paano magpatakbo ng inference gamit ang Microsoft Phi-3/3.5 Family?

Handa ka na ba? Magsimula na tayo.

## Mga Pagkakaiba sa pagitan ng Large Language Model (LLM) at Small Language Model (SLM)

Nakabatay ang mga LLM at SLM sa mga pundamental na prinsipyo ng probabilistic machine learning, at magkahawig ang mga pamamaraang ginagamit ng mga ito sa disenyo ng arkitektura, mga pamamaraan ng pagsasanay, proseso ng pagbuo ng data, at mga teknik sa pagsusuri ng modelo. Gayunman, may ilang pangunahing salik na nagpapakita ng pagkakaiba ng dalawang uri ng modelong ito.

## Mga Aplikasyon ng Small Language Model

Maraming aplikasyon ang mga SLM, kabilang ang:

- Mga Chatbot: Nagbibigay ng suporta sa customer at nakikipag-ugnayan sa mga user sa paraang parang nakikipag-usap.
- Paglikha ng Content: Tinutulungan ang mga manunulat sa pagbuo ng mga ideya o maging sa pagsulat ng buong artikulo.
- Edukasyon: Tinutulungan ang mga mag-aaral sa mga takdang-aralin sa pagsulat o pag-aaral ng mga bagong wika.
- Accessibility: Paglikha ng mga tool para sa mga taong may kapansanan, gaya ng mga sistemang nagko-convert ng teksto tungo sa pagsasalita.

**Laki**

Pangunahing pagkakaiba ng mga LLM at SLM ang laki ng mga modelo. Maaaring binubuo ang mga LLM, gaya ng ChatGPT (GPT-4), ng tinatayang 1.76 trilyong parameter, samantalang sadyang mas kaunti ang parameter ng mga open-source na SLM gaya ng Mistral 7B—humigit-kumulang 7 bilyon. Pangunahing nagmumula ang pagkakaibang ito sa pagkakaiba ng arkitektura ng modelo at mga proseso ng pagsasanay. Halimbawa, gumagamit ang ChatGPT ng mekanismong self-attention sa loob ng encoder-decoder framework, samantalang gumagamit ang Mistral 7B ng sliding window attention, na nagbibigay-daan sa mas episyenteng pagsasanay sa modelong decoder-only. Malaki ang epekto ng pagkakaibang ito sa arkitektura sa pagiging komplikado at performance ng mga modelong ito.

**Pag-unawa**

Karaniwang ino-optimize ang mga SLM para sa performance sa loob ng mga partikular na domain, kaya espesyalisado ang mga ito ngunit maaaring limitado ang kakayahang magbigay ng malawak na pag-unawang pangkonteksto sa maraming larangan ng kaalaman. Sa kabilang banda, layunin ng mga LLM na gayahin ang katalinuhang tulad ng sa tao sa mas malawak na antas. Sinasanay ang mga LLM gamit ang napakarami at sari-saring dataset, at idinisenyo ang mga ito upang mahusay na gumana sa iba’t ibang domain, kaya mas maraming gamit at mas madaling makaangkop ang mga ito. Dahil dito, mas angkop ang mga LLM para sa mas malawak na hanay ng mga downstream na gawain, gaya ng natural language processing at programming.

**Computing**

Nangangailangan ng maraming resources ang pagsasanay at pag-deploy ng mga LLM, at kadalasan ay kailangan ang malaking computational infrastructure, kabilang ang malalaking GPU cluster. Halimbawa, maaaring mangailangan ang pagsasanay ng modelong gaya ng ChatGPT mula sa simula ng libo-libong GPU sa loob ng mahabang panahon. Sa kabilang banda, mas madaling magamit ang mga SLM dahil mas kaunti ang mga parameter ng mga ito at mas kaunti ang computational resources na kailangan. Maaaring sanayin at patakbuhin ang mga modelong gaya ng Mistral 7B sa mga lokal na computer na may katamtamang kakayahan sa GPU, bagaman nangangailangan pa rin ng ilang oras ng pagsasanay gamit ang maraming GPU.

**Pagkiling**

Kilalang suliranin sa mga LLM ang pagkiling, na pangunahing dulot ng katangian ng training data. Kadalasang umaasa ang mga modelong ito sa hilaw at malayang makukuhang data mula sa internet, na maaaring kulang o hindi tumpak ang representasyon ng ilang grupo, maglaman ng maling paglalabel, o magpakita ng mga pagkiling sa wika na naiimpluwensiyahan ng diyalekto, mga pagkakaibang pangheograpiya, at mga tuntuning panggramatika. Bukod dito, maaaring hindi sinasadyang palalain ng pagiging komplikado ng arkitektura ng mga LLM ang pagkiling, at maaaring hindi ito mapansin kung walang maingat na fine-tuning. Sa kabilang banda, mas hindi madaling maapektuhan ng ganitong pagkiling ang mga SLM dahil sinasanay ang mga ito gamit ang mas limitado at nakatuon sa partikular na domain na mga dataset, bagaman hindi lubusang ligtas ang mga ito mula rito.

**Inference**

Malaking bentahe ng mga SLM ang mas maliit na laki ng mga ito pagdating sa bilis ng inference, kaya mahusay na nakakabuo ang mga ito ng output sa lokal na hardware nang hindi nangangailangan ng malawakang parallel processing. Sa kabilang banda, dahil sa laki at pagiging komplikado ng mga LLM, kadalasan ay nangangailangan ang mga ito ng maraming parallel computational resources upang makamit ang katanggap-tanggap na bilis ng inference. Lalo pang bumabagal ang mga tugon ng mga LLM kapag maraming user ang gumagamit nang sabay-sabay, lalo na kapag malawakan ang pag-deploy sa mga ito.

Bilang buod, bagaman iisa ang pundasyon ng mga LLM at SLM sa machine learning, malaki ang pagkakaiba ng mga ito sa laki ng modelo, mga kinakailangang resource, pag-unawang pangkonteksto, pagiging madaling maapektuhan ng pagkiling, at bilis ng inference. Ipinapakita ng mga pagkakaibang ito kung alin ang mas angkop para sa iba’t ibang gamit: mas maraming gamit ang mga LLM ngunit mas malaki ang hinihinging resources ng mga ito, samantalang nagbibigay ang mga SLM ng mas episyenteng solusyong nakatuon sa partikular na domain at nangangailangan ng mas kaunting computational resources.

***Tandaan: Sa araling ito, ipakikilala namin ang SLM gamit ang Microsoft Phi-3 / 3.5 bilang halimbawa.***

## Pagpapakilala sa Phi-3 / Phi-3.5 Family

Pangunahing nakatuon ang Phi-3 / 3.5 Family sa mga senaryo ng application para sa teksto, vision, at Agent (MoE):

### Phi-3 / 3.5 Instruct

Pangunahing ginagamit ito sa pagbuo ng teksto, pagkumpleto ng chat, at pagkuha ng impormasyon mula sa content, at iba pa.

**Phi-3-mini**

Makukuha ang 3.8B na language model sa Microsoft Foundry, Hugging Face, at Ollama. Mas mahusay nang malaki ang mga Phi-3 model kaysa sa mga language model na kapantay o mas malaki ang laki sa mahahalagang benchmark (tingnan sa ibaba ang mga numero ng benchmark; mas maganda ang mas matataas na numero). Mas mahusay ang Phi-3-mini kaysa sa mga modelong doble ang laki nito, samantalang mas mahusay naman ang Phi-3-small at Phi-3-medium kaysa sa mas malalaking modelo, kabilang ang GPT-3.5.

**Phi-3-small & medium**

Sa 7B parameter lamang, nahihigitan ng Phi-3-small ang GPT-3.5T sa iba’t ibang benchmark para sa wika, pangangatwiran, coding, at matematika.

Ipinagpapatuloy ng Phi-3-medium na may 14B parameter ang ganitong kalakaran at nahihigitan nito ang Gemini 1.0 Pro.

**Phi-3.5-mini**

Maituturing natin itong pag-upgrade ng Phi-3-mini. Hindi nagbabago ang mga parameter nito, ngunit pinahusay ang kakayahan nitong sumuporta sa maraming wika (sumusuporta sa mahigit 20 wika: Arabic, Chinese, Czech, Danish, Dutch, English, Finnish, French, German, Hebrew, Hungarian, Italian, Japanese, Korean, Norwegian, Polish, Portuguese, Russian, Spanish, Swedish, Thai, Turkish, Ukrainian) ​​at nagdagdag ng mas mahusay na suporta para sa mahabang konteksto.

Mas mahusay ang Phi-3.5-mini na may 3.8B parameter kaysa sa mga language model na kapareho ng laki nito at kapantay ng mga modelong doble ang laki nito.

### Phi-3 / 3.5 Vision

Maituturing natin ang Instruct model ng Phi-3/3.5 bilang kakayahan ni Phi na umunawa, at ang Vision naman ang nagbibigay kay Phi ng mga mata upang maunawaan ang mundo.


**Phi-3-Vision**

Sa 4.2B parameter lamang, ipinagpapatuloy ng Phi-3-vision ang ganitong kalakaran at nahihigitan nito ang mas malalaking modelo gaya ng Claude-3 Haiku at Gemini 1.0 Pro V sa mga pangkalahatang gawain ng visual reasoning, OCR, at pag-unawa sa mga talahanayan at diagram.


**Phi-3.5-Vision**

Pag-upgrade rin ng Phi-3-Vision ang Phi-3.5-Vision at nagdaragdag ito ng suporta para sa maraming larawan. Maituturing natin itong pagpapahusay sa vision: hindi lamang nakakakita ng mga larawan ang modelo, kundi pati na rin ng mga video.

Nahihigitan ng Phi-3.5-vision ang mas malalaking modelo gaya ng Claude-3.5 Sonnet at Gemini 1.5 Flash sa mga gawain sa OCR at pag-unawa sa mga talahanayan at chart, at kapantay ng mga ito sa mga pangkalahatang gawain ng pangangatwiran gamit ang biswal na kaalaman. Sinusuportahan nito ang input na may maraming frame, ibig sabihin, nagsasagawa ito ng pangangatwiran batay sa maraming input na larawan.


### Phi-3.5-MoE

***Nagbibigay-daan ang Mixture of Experts(MoE)*** sa pagsasanay bago gamitin ng mga modelo gamit ang mas kaunting compute, kaya maaari mong palakihin nang malaki ang laki ng modelo o dataset gamit ang kaparehong compute budget ng isang dense model. Sa partikular, dapat makamit ng isang MoE model ang kaparehong kalidad ng katumbas nitong dense model nang mas mabilis sa yugto ng pretraining.

Binubuo ang Phi-3.5-MoE ng 16x3.8B na mga expert module. Nakakamit ng Phi-3.5-MoE, na 6.6B lamang ang aktibong parameter, ang kahalintulad na antas ng pangangatwiran, pag-unawa sa wika, at matematika gaya ng mas malalaking modelo.

Magagamit natin ang modelo ng Phi-3/3.5 Family ayon sa iba’t ibang senaryo. Di-gaya ng mga LLM, maaari mong i-deploy ang Phi-3/3.5-mini o Phi-3/3.5-Vision sa mga edge device.


## Paano gamitin ang mga modelo ng Phi-3/3.5 Family

Layunin naming gamitin ang Phi-3/3.5 sa iba’t ibang senaryo. Susunod, gagamitin natin ang Phi-3/3.5 ayon sa iba’t ibang senaryo.

![phi3](../../../translated_images/tl/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inference sa pamamagitan ng mga Cloud API

**Mga Modelo ng Microsoft Foundry**

> **Tandaan:** Itinigil ang GitHub Models sa katapusan ng Hulyo 2026. Ang [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ang direktang kapalit nito.

> **Tandaan:** Inalis ang buong pamilya ng Phi-3/3.5 (mga variant na Instruct, Vision, at MoE) sa katalogo ng Microsoft Foundry Models noong 2025-08-30. Sa halip, gamitin doon ang `Phi-4` (Instruct) o `Phi-4-mini-instruct` — gumagana pa rin ang mga halimbawa ng Phi-3/3.5 sa ibaba gamit ang Hugging Face, Ollama, ONNX Runtime, at NVIDIA NIM.

Nagbibigay na ngayon ang Microsoft Foundry Models ng mga kahalili ng Phi-4. Sa halip na mga inalis nang Phi-3/3.5 model, gamitin ang `Phi-4` o `Phi-4-mini-instruct` kapag sinusunod ang mga halimbawa ng cloud API.

- Demo: Paghahambing ng mga epekto ng Phi-3-mini at Phi-3.5-mini sa mga senaryo sa wikang Chinese

![phi3](../../../translated_images/tl/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/tl/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Kung nais mong gumamit ng mga vision (multimodal) model sa cloud, gamitin ang kasalukuyang available na `Phi-4-multimodal-instruct` sa pamamagitan ng Microsoft Foundry sa halip na ang mga inalis nang Phi-3/3.5 Vision model; para sa mga gawaing pangteksto, gamitin ang `Phi-4` o `Phi-4-mini-instruct`. Inalis na ang Phi-3.5 MoE model sa Microsoft Foundry, kaya gamitin ang iba pang opsyong inilalarawan sa araling ito (halimbawa, Hugging Face) kung nais mong mag-eksperimento rito. Kung interesado ka, basahin ang Phi Cookbook upang matutuhan kung paano tumawag sa mga Phi model sa pamamagitan ng Microsoft Foundry [I-click ang link na ito](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Bukod sa katalogo ng mga cloud-based na Microsoft Foundry Models, maaari mo ring gamitin ang [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) upang isagawa ang mga kaugnay na tawag. Bisitahin ang NVIDIA NIM upang maisagawa ang mga API call ng Phi-3/3.5 Family. Ang NVIDIA NIM (NVIDIA Inference Microservices) ay isang hanay ng mga pinabilis na inference microservice na idinisenyo upang tulungan ang mga developer na mahusay na mag-deploy ng mga AI model sa iba’t ibang kapaligiran, kabilang ang mga cloud, data center, at workstation.

Narito ang ilan sa mga pangunahing feature ng NVIDIA NIM:

- **Kadalian ng Pag-deploy:** Pinapahintulutan ng NIM ang pag-deploy ng mga AI model sa iisang command, kaya madaling maisama ang mga ito sa mga kasalukuyang workflow.
- **Na-optimize na Pagganap:** Ginagamit nito ang mga paunang na-optimize na inference engine ng NVIDIA, tulad ng TensorRT at TensorRT-LLM, upang matiyak ang mababang latency at mataas na throughput.
- **Scalability:** Sinusuportahan ng NIM ang autoscaling sa Kubernetes, na nagbibigay-daan dito upang mahusay na pangasiwaan ang pabagu-bagong workload.
- **Seguridad at Kontrol:** Napapanatili ng mga organisasyon ang kontrol sa kanilang data at mga application sa pamamagitan ng self-hosting ng mga microservice ng NIM sa sarili nilang pinamamahalaang imprastraktura.
- **Mga Standard na API:** Nagbibigay ang NIM ng mga API na pamantayan sa industriya, kaya madaling bumuo at magsama ng mga AI application tulad ng mga chatbot, AI assistant, at iba pa.

Bahagi ang NIM ng NVIDIA AI Enterprise, na naglalayong pasimplehin ang pag-deploy at pagpapatakbo ng mga AI model, at tiyaking mahusay na tumatakbo ang mga ito sa mga NVIDIA GPU.

- Demo: Paggamit ng NVIDIA NIM para tumawag sa Phi-3.5-Vision-API  [[I-click ang link na ito](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Lokal na Pagpapatakbo ng Phi-3/3.5
Ang inference kaugnay ng Phi-3, o anumang language model tulad ng GPT-3, ay tumutukoy sa proseso ng pagbuo ng mga tugon o prediksyon batay sa input na natatanggap nito. Kapag nagbigay ka ng prompt o tanong sa Phi-3, ginagamit nito ang sinanay na neural network nito upang mahinuha ang pinakanauugnay at pinakamalamang na tugon sa pamamagitan ng pagsusuri sa mga pattern at ugnayan sa data kung saan ito sinanay.

**Hugging Face Transformer**
Ang Hugging Face Transformers ay isang makapangyarihang library na idinisenyo para sa natural language processing (NLP) at iba pang gawaing pang-machine learning. Narito ang ilang mahahalagang punto tungkol dito:

1. **Mga Pretrained na Model**: Nagbibigay ito ng libu-libong pretrained na model na magagamit sa iba't ibang gawain tulad ng pag-uuri ng teksto, pagkilala sa pinangalanang entity, pagsagot sa tanong, pagbubuod, pagsasalin, at pagbuo ng teksto.

2. **Pagkakatugma ng mga Framework**: Sinusuportahan ng library ang maraming deep learning framework, kabilang ang PyTorch, TensorFlow, at JAX. Nagbibigay-daan ito sa iyong magsanay ng model sa isang framework at gamitin ito sa iba.

3. **Mga Multimodal na Kakayahan**: Bukod sa NLP, sinusuportahan din ng Hugging Face Transformers ang mga gawain sa computer vision (hal., pag-uuri ng larawan, pagtukoy ng bagay) at pagproseso ng audio (hal., pagkilala sa pananalita, pag-uuri ng audio).

4. **Kadalian ng Paggamit**: Nag-aalok ang library ng mga API at tool para madaling mag-download at mag-fine-tune ng mga model, kaya magagamit ito ng mga baguhan at eksperto.

5. **Komunidad at mga Mapagkukunan**: May masiglang komunidad ang Hugging Face at malawak na dokumentasyon, mga tutorial, at gabay upang tulungan ang mga user na makapagsimula at lubos na mapakinabangan ang library.
[opisyal na dokumentasyon](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) o ang kanilang [GitHub repository](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Ito ang pinakakaraniwang ginagamit na paraan, ngunit nangangailangan din ito ng GPU acceleration. Kung tutuusin, nangangailangan ng maraming kalkulasyon ang mga sitwasyon tulad ng Vision at MoE, na magiging napakabagal sa CPU kung hindi naka-quantize ang mga ito.


- Demo: Paggamit ng Transformer para tumawag sa Phi-3.5-Instruct [I-click ang link na ito](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Paggamit ng Transformer para tumawag sa Phi-3.5-Vision [I-click ang link na ito](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Paggamit ng Transformer para tumawag sa Phi-3.5-MoE [I-click ang link na ito](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
Ang [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ay isang platform na idinisenyo upang gawing mas madali ang lokal na pagpapatakbo ng malalaking language model (LLM) sa iyong makina. Sinusuportahan nito ang iba't ibang model tulad ng Llama 3.1, Phi 3, Mistral, at Gemma 2, bukod sa iba pa. Pinapasimple ng platform ang proseso sa pamamagitan ng pagsasama-sama ng mga weight ng model, configuration, at data sa iisang package, kaya mas madali para sa mga user na mag-customize at gumawa ng sarili nilang mga model. Available ang Ollama para sa macOS, Linux, at Windows. Mahusay itong tool kung gusto mong mag-eksperimento o mag-deploy ng mga LLM nang hindi umaasa sa mga serbisyo sa cloud. Ang Ollama ang pinakadirektang paraan; kailangan mo lang isagawa ang sumusunod na command.


```bash

ollama run phi3.5

```

**Foundry Local**

Ang [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ay ang offline na runtime ng Microsoft sa device para magpatakbo ng mga model tulad ng Phi nang buo sa sarili mong hardware—hindi kailangan ng Azure subscription, API key, o koneksyon sa network. Awtomatiko nitong pinipili ang pinakamahusay na available na execution provider (NPU, GPU, o CPU) at nagbibigay ng endpoint na tugma sa OpenAI, kaya maaari itong gamitin ng kasalukuyang `openai`/Azure AI Inference SDK code sa kaunting pagbabago lamang. Tingnan ang [dokumentasyon ng Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst) upang makapagsimula.

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

O gamitin ang SDK nang direkta sa Python:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime para sa GenAI**

Ang [ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) ay isang cross-platform na accelerator para sa inference at pagsasanay ng machine learning. Ang ONNX Runtime para sa Generative AI (GENAI) ay isang makapangyarihang tool na tumutulong sa iyong mahusay na magpatakbo ng mga generative AI model sa iba't ibang platform.

## Ano ang ONNX Runtime?
Ang ONNX Runtime ay isang open-source na proyekto na nagbibigay-daan sa high-performance na inference ng mga model ng machine learning. Sinusuportahan nito ang mga model sa format na Open Neural Network Exchange (ONNX), na pamantayan para sa representasyon ng mga model ng machine learning. Makapagbibigay ang inference ng ONNX Runtime ng mas mabilis na karanasan para sa customer at mas mababang gastos, at sumusuporta ito sa mga model mula sa mga deep learning framework tulad ng PyTorch at TensorFlow/Keras, gayundin sa mga klasikong library ng machine learning tulad ng scikit-learn, LightGBM, XGBoost, atbp. Tugma ang ONNX Runtime sa iba't ibang hardware, driver, at operating system, at nagbibigay ito ng pinakamahusay na pagganap sa pamamagitan ng paggamit ng mga hardware accelerator kung naaangkop, kasama ang mga pag-optimize at pagbabago sa graph.

## Ano ang Generative AI?
Tumutukoy ang Generative AI sa mga AI system na kayang bumuo ng bagong content, gaya ng teksto, mga larawan, o musika, batay sa data kung saan sinanay ang mga ito. Kabilang sa mga halimbawa ang mga language model tulad ng GPT-3 at mga model para sa pagbuo ng larawan tulad ng Stable Diffusion. Nagbibigay ang ONNX Runtime for GenAI library ng generative AI loop para sa mga ONNX model, kabilang ang inference gamit ang ONNX Runtime, pagproseso ng logits, paghahanap at sampling, at pamamahala ng KV cache.

## ONNX Runtime para sa GENAI
Pinalalawak ng ONNX Runtime para sa GENAI ang mga kakayahan ng ONNX Runtime upang masuportahan ang mga generative AI model. Narito ang ilang mahahalagang feature:

- **Malawak na Suporta sa Platform:** Gumagana ito sa iba't ibang platform, kabilang ang Windows, Linux, macOS, Android, at iOS.
- **Suporta sa Model:** Sinusuportahan nito ang maraming sikat na generative AI model, tulad ng LLaMA, GPT-Neo, BLOOM, at iba pa.
- **Pag-optimize ng Pagganap:** Kabilang dito ang mga pag-optimize para sa iba't ibang hardware accelerator tulad ng mga NVIDIA GPU, AMD GPU, at higit pa2.
- **Kadalian ng Paggamit:** Nagbibigay ito ng mga API para sa madaling pagsasama sa mga application, na nagbibigay-daan sa iyong bumuo ng teksto, mga larawan, at iba pang content gamit ang kaunting code
- Maaaring tumawag ang mga user sa high-level na generate() method, o patakbuhin ang bawat pag-ulit ng model sa isang loop, bumuo ng isang token sa bawat pagkakataon, at opsyonal na i-update ang mga parameter ng pagbuo sa loob ng loop.
- Sinusuportahan din ng ONNX runtime ang greedy/beam search at TopP, TopK sampling upang bumuo ng mga pagkakasunod-sunod ng token, at may built-in na pagproseso ng logits tulad ng mga parusa sa pag-uulit. Madali ka ring makakapagdagdag ng custom na pagmamarka.

## Pagsisimula
Upang makapagsimula sa ONNX Runtime para sa GENAI, maaari mong sundin ang mga hakbang na ito:

### I-install ang ONNX Runtime:
```Python
pip install onnxruntime
```
### I-install ang mga Extension ng Generative AI:
```Python
pip install onnxruntime-genai
```

### Magpatakbo ng Model: Narito ang isang simpleng halimbawa sa Python:
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### Demo: Paggamit ng ONNX Runtime GenAI para tumawag sa Phi-3.5-Vision


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


**Iba pa**

Bukod sa mga reference na paraan ng ONNX Runtime, Ollama, at Foundry Local, maaari rin nating kumpletuhin ang reference para sa mga quantized na model batay sa mga paraan ng paggamit ng model na ibinibigay ng iba't ibang manufacturer. Halimbawa, ang Apple MLX framework kasama ang Apple Metal, Qualcomm QNN kasama ang NPU, Intel OpenVINO kasama ang CPU/GPU, atbp. Makakakuha ka rin ng higit pang content mula sa [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Higit pa

Natutuhan na natin ang mga pangunahing kaalaman tungkol sa Phi-3/3.5 Family, ngunit kailangan pa natin ng higit pang kaalaman upang matuto tungkol sa SLM. Mahahanap mo ang mga sagot sa Phi-3 Cookbook. Kung nais mong matuto pa, bisitahin ang [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->