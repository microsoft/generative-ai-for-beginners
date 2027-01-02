# Panimula sa Small Language Models para sa Generative AI para sa mga Baguhan
Ang Generative AI ay isang kawili-wiling larangan ng artificial intelligence na nakatuon sa paglikha ng mga sistemang kayang bumuo ng bagong nilalaman. Maaaring mula sa teksto at mga larawan hanggang sa musika at maging sa buong virtual na kapaligiran ang nilalamang ito. Isa sa mga pinakakapana-panabik na aplikasyon ng generative AI ay sa larangan ng mga language model.

## Ano ang Small Language Models?

Ang Small Language Model (SLM) ay isang pinaliit na bersyon ng large language model (LLM), na gumagamit ng marami sa mga prinsipyo at teknik ng arkitektura ng LLM habang nangangailangan ng mas kaunting computational resources. 

Ang mga SLM ay isang uri ng language model na idinisenyo upang bumuo ng tekstong kahawig ng isinulat ng tao. Hindi tulad ng mas malalaking katumbas nito, gaya ng GPT-4, ang mga SLM ay mas maliit at mahusay sa paggamit ng resources, kaya angkop ang mga ito sa mga aplikasyon kung saan limitado ang computational resources. Sa kabila ng mas maliit na sukat, kaya pa rin nilang magsagawa ng iba't ibang gawain. Karaniwang binubuo ang mga SLM sa pamamagitan ng pag-compress o pag-distill ng mga LLM, na naglalayong mapanatili ang malaking bahagi ng functionality at kakayahang pangwika ng orihinal na model. Binabawasan ng pagpapaliit na ito ang kabuuang komplikasyon ng model, kaya mas mahusay ang mga SLM sa paggamit ng memory at computational resources. Sa kabila ng mga optimization na ito, kaya pa rin ng mga SLM na magsagawa ng malawak na hanay ng mga gawain sa natural language processing (NLP) :

- Text Generation: Pagbuo ng magkakaugnay at angkop sa kontekstong mga pangungusap o talata.
- Text Completion: Paghula at pagkumpleto ng mga pangungusap batay sa ibinigay na prompt.
- Translation: Pagsasalin ng teksto mula sa isang wika tungo sa iba.
- Summarization: Pagpapaikli ng mahahabang teksto tungo sa mas maiikli at mas madaling unawaing buod.

Bagaman may ilang kapalit ito sa performance o lalim ng pag-unawa kumpara sa mas malalaking katumbas ng mga ito. 

## Paano Gumagana ang Small Language Models?
Sinasanay ang mga SLM gamit ang napakaraming text data. Sa panahon ng pagsasanay, natututuhan nila ang mga pattern at istruktura ng wika, kaya nakakabuo sila ng tekstong tama sa gramatika at angkop sa konteksto. Kabilang sa proseso ng pagsasanay ang:

- Pagkolekta ng Data: Pagtitipon ng malalaking dataset ng teksto mula sa iba't ibang mapagkukunan.
- Preprocessing: Paglilinis at pag-aayos ng data upang maging angkop ito sa pagsasanay.
- Pagsasanay: Paggamit ng mga machine learning algorithm upang turuan ang model na umunawa at bumuo ng teksto.
- Fine-Tuning: Pag-aayos sa model upang mapahusay ang performance nito sa mga partikular na gawain.

Ang pagbuo ng mga SLM ay tumutugon sa lumalaking pangangailangan para sa mga model na maaaring gamitin sa mga kapaligirang limitado ang resources, gaya ng mga mobile device o edge computing platform, kung saan maaaring hindi praktikal ang mga full-scale na LLM dahil sa malaki nilang pangangailangan sa resources. Sa pagtutok sa episyensiya, binabalanse ng mga SLM ang performance at accessibility, na nagbibigay-daan sa mas malawak na paggamit sa iba't ibang larangan.

![slm](../../../translated_images/tl/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Mga Layunin sa Pagkatuto

Sa araling ito, layunin naming ipakilala ang kaalaman tungkol sa SLM at pagsamahin ito sa Microsoft Phi-3 upang matutuhan ang iba't ibang sitwasyon sa nilalamang teksto, vision at MoE.

Sa pagtatapos ng araling ito, dapat mong masagot ang mga sumusunod na tanong:

- Ano ang SLM?
- Ano ang pagkakaiba ng SLM at LLM?
- Ano ang Microsoft Phi-3/3.5 Family?
- Paano magpatakbo ng inference gamit ang Microsoft Phi-3/3.5 Family?

Handa ka na ba? Magsimula na tayo. Ang mga paghahambing ng Phi-3/3.5 sa ibaba ay nananatiling mga
layunin sa pagkatuto ng aralin. Ang [text diagnostic ng Foundry Local](#foundry-local-text-diagnostic)
ay sumusuri ng isang hiwalay na naka-cache na Phi model; hindi nito kinukumpleto ang mga pagsasanay sa vision o
mixture-of-experts.

## Ang mga Pagkakaiba sa pagitan ng Large Language Models (LLMs) at Small Language Models (SLMs)

Parehong nakabatay ang mga LLM at SLM sa mga pangunahing prinsipyo ng probabilistic machine learning, at gumagamit ng magkakatulad na pamamaraan sa disenyo ng arkitektura, mga metodolohiya ng pagsasanay, mga proseso ng pagbuo ng data at mga teknik sa pagsusuri ng model. Gayunman, may ilang mahahalagang salik na nagpapakaiba sa dalawang uri ng model na ito.

## Mga Aplikasyon ng Small Language Models

Maraming aplikasyon ang mga SLM, kabilang ang:

- Mga Chatbot: Pagbibigay ng suporta sa customer at pakikipag-usap sa mga user.
- Paglikha ng Nilalaman: Pagtulong sa mga manunulat sa pamamagitan ng pagbuo ng mga ideya o maging ng mga draft ng buong artikulo.
- Edukasyon: Pagtulong sa mga mag-aaral sa mga takdang-aralin sa pagsusulat o sa pag-aaral ng mga bagong wika.
- Accessibility: Paglikha ng mga tool para sa mga taong may kapansanan, gaya ng mga text-to-speech system.

**Sukat**
  
Ang pangunahing pagkakaiba ng mga LLM at SLM ay nasa laki ng mga model. Ang mga LLM, gaya ng ChatGPT (GPT-4), ay maaaring magkaroon ng tinatayang 1.76 trilyong parameter, samantalang ang mga open-source na SLM gaya ng Mistral 7B ay idinisenyo na may mas kaunting parameter—humigit-kumulang 7 bilyon. Pangunahing dulot ang pagkakaibang ito ng mga pagkakaiba sa arkitektura at proseso ng pagsasanay ng model. Halimbawa, gumagamit ang ChatGPT ng self-attention mechanism sa isang encoder-decoder framework, samantalang gumagamit ang Mistral 7B ng sliding window attention, na nagbibigay-daan sa mas mahusay na pagsasanay sa loob ng isang decoder-only na model. Malaki ang epekto ng pagkakaibang ito sa arkitektura sa komplikasyon at performance ng mga model na ito.

**Pag-unawa**

Karaniwang ino-optimize ang mga SLM para sa performance sa mga partikular na larangan, kaya lubos silang dalubhasa ngunit posibleng limitado ang kakayahan nilang magbigay ng malawak na pag-unawa sa konteksto sa maraming larangan ng kaalaman. Sa kabaligtaran, layunin ng mga LLM na gayahin ang talino ng tao sa mas malawak na antas. Sinasanay ang mga LLM sa malalaki at magkakaibang dataset upang mahusay silang makapagtrabaho sa iba't ibang larangan, kaya mas marami silang gamit at mas madaling umangkop. Dahil dito, mas angkop ang mga LLM sa mas malawak na hanay ng mga susunod na gawain, gaya ng natural language processing at programming.

**Computing**

Nangangailangan ng maraming resources ang pagsasanay at deployment ng mga LLM, at madalas ay nangangailangan ng malaking computational infrastructure, kabilang ang malalaking GPU cluster. Halimbawa, ang pagsasanay ng model gaya ng ChatGPT mula sa simula ay maaaring mangailangan ng libo-libong GPU sa mahabang panahon. Sa kabaligtaran, mas madaling gamitin ang mga SLM sa usapin ng computational resources dahil mas kaunti ang kanilang mga parameter. Maaaring sanayin at patakbuhin ang mga model gaya ng Mistral 7B sa mga lokal na makinang may katamtamang kakayahan sa GPU, bagaman nangangailangan pa rin ang pagsasanay ng ilang oras gamit ang maraming GPU.

**Bias**

Kilala nang isyu ang bias sa mga LLM, pangunahin dahil sa katangian ng data sa pagsasanay. Madalas umaasa ang mga model na ito sa hilaw at hayagang makukuhang data mula sa internet, na maaaring kulang o mali ang representasyon ng ilang grupo, maglaman ng maling label, o sumalamin sa mga linguistic bias na naiimpluwensiyahan ng diyalekto, pagkakaiba-iba ayon sa lugar at mga tuntunin ng gramatika. Bukod dito, maaaring hindi sinasadyang mapalala ng komplikadong arkitektura ng mga LLM ang bias, na maaaring hindi mapansin kung walang maingat na fine-tuning. Sa kabilang banda, dahil sinasanay ang mga SLM sa mas limitado at partikular sa larangang mga dataset, likas na mas mababa ang posibilidad na maapektuhan sila ng gayong mga bias, bagaman hindi sila lubos na ligtas dito.

**Inference**

Ang mas maliit na sukat ng mga SLM ay nagbibigay sa kanila ng malaking bentahe sa bilis ng inference, na nagpapahintulot sa kanilang mahusay na makabuo ng mga output sa lokal na hardware nang hindi nangangailangan ng malawakang parallel processing. Sa kabaligtaran, dahil sa kanilang laki at komplikasyon, madalas nangangailangan ang mga LLM ng malaking parallel computational resources upang makamit ang katanggap-tanggap na oras ng inference. Lalo pang bumabagal ang oras ng pagtugon ng mga LLM kapag maraming user ang sabay-sabay na gumagamit, lalo na kapag malawak ang deployment.

Sa kabuuan, bagaman parehong nakabatay sa machine learning ang mga LLM at SLM, malaki ang pagkakaiba nila sa laki ng model, pangangailangan sa resources, pag-unawa sa konteksto, posibilidad na maapektuhan ng bias at bilis ng inference. Ipinapakita ng mga pagkakaibang ito kung gaano sila kaangkop sa iba't ibang gamit: mas maraming gamit ang mga LLM ngunit nangangailangan ng maraming resources, samantalang mas episyente ang mga SLM sa partikular na mga larangan at nangangailangan ng mas kaunting computational resources.

***Tandaan: Sa araling ito, ipakikilala natin ang SLM gamit ang Phi-3 / 3.5 ng Microsoft bilang halimbawa.***

## Pagpapakilala sa Phi-3 / Phi-3.5 Family

Pangunahing nakatuon ang Phi-3 / 3.5 Family sa mga sitwasyon ng paggamit ng text, vision at Agent (MoE) :

### Phi-3 / 3.5 Instruct

Pangunahin itong ginagamit para sa pagbuo ng teksto, chat completion at pagkuha ng impormasyon mula sa nilalaman, at iba pa.

**Phi-3-mini**

Ang 3.8B language model ay inialok sa Microsoft Foundry at ipinamahagi sa pamamagitan ng Hugging Face at Ollama. Itinigil na ang alok na naka-host sa Microsoft; kailangang hiwalay na suriin ang mga mada-download na weight at lokal na runtime. Mas mahusay ang mga Phi-3 model kaysa sa mga language model na kapantay at mas malaki ang sukat sa mahahalagang benchmark (tingnan ang mga benchmark na numero sa ibaba, mas maganda ang mas mataas na numero). Mas mahusay ang Phi-3-mini kaysa sa mga model na doble ang laki nito, samantalang mas mahusay ang Phi-3-small at Phi-3-medium kaysa sa mas malalaking model, kabilang ang GPT-3.5.

**Phi-3-small at medium**

Sa 7B parameter lamang, nahihigitan ng Phi-3-small ang GPT-3.5T sa iba't ibang benchmark sa wika, pangangatwiran, coding at matematika.

Ipinagpapatuloy ng Phi-3-medium na may 14B parameter ang trend na ito at nahihigitan ang Gemini 1.0 Pro.

**Phi-3.5-mini**

Maaari natin itong ituring na isang upgrade ng Phi-3-mini. Bagaman hindi nagbabago ang mga parameter, pinahuhusay nito ang kakayahang sumuporta sa maraming wika (sumusuporta sa mahigit 20 wika: Arabic, Chinese, Czech, Danish, Dutch, English, Finnish, French, German, Hebrew, Hungarian, Italian, Japanese, Korean, Norwegian, Polish, Portuguese, Russian, Spanish, Swedish, Thai, Turkish, Ukrainian) at nagdaragdag ng mas mahusay na suporta para sa mahabang konteksto.

Ang Phi-3.5-mini na may 3.8B parameter ay mas mahusay kaysa sa mga language model na kapareho nito ang laki at kapantay ng mga model na doble ang laki nito.

### Phi-3 / 3.5 Vision

Maaari nating ituring ang Instruct model ng Phi-3/3.5 bilang kakayahan ng Phi na umunawa, at ang Vision naman ang nagbibigay sa Phi ng mga mata upang maunawaan ang mundo.


**Phi-3-Vision**

Ang Phi-3-vision, na may 4.2B parameter lamang, ay nagpapatuloy sa trend na ito at nahihigitan ang mas malalaking model gaya ng Claude-3 Haiku at Gemini 1.0 Pro V sa mga gawain sa pangkalahatang visual reasoning, OCR, at pag-unawa sa mga table at diagram.


**Phi-3.5-Vision**

Ang Phi-3.5-Vision ay upgrade din ng Phi-3-Vision, na nagdaragdag ng suporta para sa maraming larawan. Maaari mo itong ituring na pagpapahusay sa vision: hindi lamang mga larawan kundi pati mga video ang nakikita nito.

Nahihigitan ng Phi-3.5-vision ang mas malalaking model gaya ng Claude-3.5 Sonnet at Gemini 1.5 Flash sa OCR at mga gawain sa pag-unawa sa table at chart, at kapantay ang mga ito sa mga gawain sa pangangatwiran tungkol sa pangkalahatang visual na kaalaman. Sinusuportahan nito ang multi-frame input, ibig sabihin, maaari itong mangatuwiran batay sa maraming input na larawan.


### Phi-3.5-MoE

***Mixture of Experts(MoE)*** ay nagbibigay-daan sa pretraining ng mga model gamit ang mas kaunting compute, na nangangahulugang maaari mong lubos na palakihin ang model o dataset gamit ang parehong compute budget ng isang dense model. Sa partikular, dapat maabot ng isang MoE model ang kaparehong kalidad ng dense na katumbas nito nang mas mabilis sa panahon ng pretraining.

Binubuo ang Phi-3.5-MoE ng 16x3.8B expert module. Ang Phi-3.5-MoE na may 6.6B aktibong parameter lamang ay umaabot sa katulad na antas ng pangangatwiran, pag-unawa sa wika at matematika gaya ng mas malalaking model.

Maaari nating gamitin ang Phi-3/3.5 Family model batay sa iba't ibang sitwasyon. Hindi tulad ng LLM, maaari mong i-deploy ang Phi-3/3.5-mini o Phi-3/3.5-Vision sa mga edge device.


## Paano gamitin ang mga Phi-3/3.5 Family model

Inaasahan naming gamitin ang Phi-3/3.5 sa iba't ibang sitwasyon. Susunod, gagamitin natin ang Phi-3/3.5 batay sa iba't ibang sitwasyon.

![phi3](../../../translated_images/tl/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Inference sa pamamagitan ng Cloud APIs

**Microsoft Foundry Models**

> **Tandaan:** Itinigil ang GitHub Models sa katapusan ng Hulyo 2026. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) ang direktang kapalit nito.

> **Hadlang sa lifecycle (sinuri noong 11 Disyembre 2026):** Ang mga naka-host na alok ng Phi-3/3.5 ay itinigil sa Microsoft Foundry. Ititigil ang mga naka-host na kahalili sa Phi-4 sa **17 Enero 2027**, kaya hindi nila natutugunan ang cutoff ng pagsusuri ng kurso sa **11 Hunyo 2027** . Huwag i-provision ang mga ito bilang mga kapalit para sa anim na buwan. Tingnan ang [pagsusuri sa lifecycle ng provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Ipinapakita ng mga paghahambing sa ibaba ang mga orihinal na sitwasyon sa pagtuturo, hindi ang kasalukuyang
rekomendasyon sa deployment. Ang mga mada-download na weight, lokal na runtime at third-party
hosting ay may magkakahiwalay na lisensiya at patakaran sa suporta; walang isa man na sertipikado batay sa
petsa ng pagtigil ng isang alok na naka-host sa Microsoft.

- Demo: Paghahambing ng mga epekto ng Phi-3-mini at Phi-3.5-mini sa mga sitwasyong gumagamit ng Chinese

![phi3](../../../translated_images/tl/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/tl/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Nananatiling naka-block ang mga cloud exercise para sa text, vision at MoE hanggang sa maverify ang isang suportadong paraan ng
pagho-host ng Phi para sa kinakailangang panahon ng pag-aaral. Ang text-only na model
ay hindi makapapalit sa vision model, at hindi naipapakita ng inference ng dense model ang
MoE. Nagbibigay ang [Phi Cookbook](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
ng background sa implementasyon, ngunit kailangan ding suriin ang lifecycle
at mga kakayahan ng mga halimbawa nito gaya ng nasa itaas.


**NVIDIA NIM**

Bukod sa cloud-based na katalogo ng Microsoft Foundry Models, maaari mo ring gamitin ang [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) upang isagawa ang mga kaugnay na call. Maaari mong bisitahin ang NVIDIA NIM upang isagawa ang mga API call ng Phi-3/3.5 Family. Ang NVIDIA NIM (NVIDIA Inference Microservices) ay isang hanay ng accelerated inference microservices na idinisenyo upang tulungan ang mga developer na mahusay na mag-deploy ng mga AI model sa iba't ibang kapaligiran, kabilang ang mga cloud, data center at workstation.

Narito ang ilang pangunahing feature ng NVIDIA NIM:

- **Dali ng Pag-deploy:** Pinapayagan ng NIM ang pag-deploy ng mga AI model sa iisang command, kaya madaling isama ang mga ito sa mga kasalukuyang workflow.
- **Na-optimize na Performance:** Ginagamit nito ang mga inference engine ng NVIDIA na na-optimize na, gaya ng TensorRT at TensorRT-LLM, upang matiyak ang mababang latency at mataas na throughput.
- **Scalability:** Sinusuportahan ng NIM ang autoscaling sa Kubernetes, kaya epektibo nitong napangangasiwaan ang pabago-bagong workload.
- **Seguridad at Kontrol:** Mapananatili ng mga organisasyon ang kontrol sa kanilang data at mga application sa pamamagitan ng pagho-host ng mga NIM microservice sa sarili nilang pinamamahalaang imprastraktura.
- **Mga Standard API:** Nagbibigay ang NIM ng mga API na pamantayan sa industriya, kaya madaling bumuo at magsama ng mga AI application gaya ng chatbot, AI assistant, at iba pa.

Bahagi ang NIM ng NVIDIA AI Enterprise, na naglalayong pasimplehin ang pag-deploy at pagpapatakbo ng mga AI model at tiyaking mahusay na tumatakbo ang mga ito sa mga NVIDIA GPU.

- Demo: Paggamit ng NVIDIA NIM para tumawag sa Phi-3.5-Vision-API  [[I-click ang link na ito](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Pagpapatakbo ng Phi-3/3.5 nang Lokal
Ang inference kaugnay ng Phi-3, o anumang language model gaya ng GPT-3, ay tumutukoy sa proseso ng pagbuo ng mga sagot o hula batay sa input na natatanggap nito. Kapag nagbigay ka ng prompt o tanong sa Phi-3, ginagamit nito ang sinanay nitong neural network upang tukuyin ang pinakamalamang at pinakanauugnay na sagot sa pamamagitan ng pagsusuri sa mga pattern at ugnayan sa data na ginamit sa pagsasanay nito.

**Hugging Face Transformer**
Ang Hugging Face Transformers ay isang makapangyarihang library na idinisenyo para sa pagproseso ng natural na wika (NLP) at iba pang gawain sa machine learning. Narito ang ilang mahahalagang punto tungkol dito:

1. **Mga Pretrained Model**: Nagbibigay ito ng libo-libong pretrained model na magagamit sa iba't ibang gawain, gaya ng pag-uuri ng teksto, pagkilala sa mga pinangalanang entity, pagsagot sa tanong, pagbubuod, pagsasalin, at pagbuo ng teksto.

2. **Pagiging Tugma ng mga Framework**: Sinusuportahan ng library ang maraming deep learning framework, kabilang ang PyTorch, TensorFlow, at JAX. Dahil dito, maaari kang magsanay ng model sa isang framework at gamitin ito sa iba.

3. **Mga Kakayahang Multimodal**: Bukod sa NLP, sinusuportahan din ng Hugging Face Transformers ang mga gawain sa computer vision (hal., pag-uuri ng larawan, pagtukoy ng object) at pagproseso ng audio (hal., pagkilala sa pagsasalita, pag-uuri ng audio).

4. **Dali ng Paggamit**: Nagbibigay ang library ng mga API at tool para madaling mag-download at mag-fine-tune ng mga model, kaya magagamit ito kapwa ng mga baguhan at eksperto.

5. **Komunidad at mga Mapagkukunan**: May masiglang komunidad ang Hugging Face at malawak na dokumentasyon, mga tutorial, at gabay upang matulungan ang mga user na makapagsimula at masulit ang library.
[opisyal na dokumentasyon](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) o ang kanilang [repositoryo sa GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

Ito ang pinakakaraniwang ginagamit na paraan, ngunit nangangailangan din ito ng GPU acceleration. Kung tutuusin, nangangailangan ng maraming kalkulasyon ang mga sitwasyong gaya ng Vision at MoE, kaya magiging napakabagal ng mga ito sa CPU kung hindi naka-quantize.


- Demo: Paggamit ng Transformer para tumawag sa Phi-3.5-Instruct [I-click ang link na ito](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Paggamit ng Transformer para tumawag sa Phi-3.5-Vision [I-click ang link na ito](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Paggamit ng Transformer para tumawag sa Phi-3.5-MoE [I-click ang link na ito](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ay isang platform na idinisenyo upang padaliin ang pagpapatakbo ng malalaking language model (LLM) nang lokal sa iyong machine. Sinusuportahan nito ang iba't ibang model gaya ng Llama 3.1, Phi 3, Mistral, at Gemma 2. Pinapasimple ng platform ang proseso sa pamamagitan ng pagsasama-sama ng mga weight, configuration, at data ng model sa iisang package, kaya mas madali para sa mga user na i-customize at gumawa ng sarili nilang mga model. Available ang Ollama para sa macOS, Linux, at Windows. Mahusay itong tool kung gusto mong mag-eksperimento o mag-deploy ng mga LLM nang hindi umaasa sa mga cloud service. Ang Ollama ang pinakadirektang paraan; kailangan mo lang patakbuhin ang sumusunod na command.


```bash

ollama run phi3.5

```

### Text diagnostic ng Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) nagpapatakbo ng
inference sa sarili mong hardware nang hindi nangangailangan ng cloud subscription o model API key.
Nangangailangan ang paunang pag-install, pag-download ng mga model at pag-download ng execution provider ng
koneksyon sa network at sapat na espasyo sa disk. Ang isang **execution provider** ay ang
runtime component na nagpapatakbo ng model sa CPU, GPU o NPU.

Sinuri ang opsyonal na diagnostic na ito gamit ang CLI **0.14.0** at ang naka-cache na CPU
variant **`Phi-4-mini-instruct-generic-cpu:5`**. Nagbalik ng teksto ang mga kahilingan mula sa CLI at OpenAI SDK
kapwa. Preview ang [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
at [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
: pinapayagan ng kanilang dokumentasyon ang mga pagbabagong maaaring makasira sa pagiging tugma, nang walang abiso.
**Hindi pa napatutunayan ang anim na buwang panahon ng suporta.** Ituring ito bilang kasalukuyang text
diagnostic, hindi bilang pagkumpleto ng araling ito o pamalit sa mga cloud lab.

I-install ang runtime gamit ang [gabay sa pag-setup ng Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Patakbuhin ang sumusunod sa iyong native machine, hindi sa loob ng Codespaces o isang dev
container. Sa CLI 0.14.0, tingnan ang kasalukuyang server at ang napiling model:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Kung walang tumatakbong server, simulan ito gamit ang `foundry server start`. Kung hindi naka-cache ang napiling
model, suriin muna ang lisensya nito, laki ng pag-download at sinusuportahang
hardware. Hiwalay at tahasang operasyon ang pag-download:

```shell
foundry model download phi-4-mini
```

Kapag naka-cache na ang model, subukan ang isang maikling kahilingan. Sinusuri nito ang pagbuo ng output, hindi ang
katumpakan o tagal ng suporta ng model:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Pagkatapos, gamitin ang Python environment ng kurso na may naka-install na `openai` package.
Mula sa root ng repositoryo, patakbuhin ang [Python diagnostic](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Binabasa ng script ang kasalukuyang loopback address ng server at ang aktuwal na model ID
na pinili ng CLI. Hindi ito nagda-download ng model, nagsisimula ng server, o gumagamit ng mga kredensyal sa cloud.
Maaaring magbago ang port sa bawat pagpapatakbo, kaya huwag kopyahin ang lumang address.
Kung hindi naka-cache ang napiling model o hindi pa handa ang server, hihinto ito at magbibigay ng
paliwanag.

Ginagamit ng Foundry Local ang `/v1/chat/completions` dito, hindi ang cloud
`/openai/v1/responses` route. Kailangan lang ang placeholder key para sa interface ng OpenAI
client; hindi ito Azure secret. Hindi sapat ang pagpapalit lang ng endpoint upang mailipat ang mga pagsasanay sa Responses history, embeddings, larawan, naka-host na agent o
fine-tuning ng kurso.
Walang lokal na pagsasanay sa vision, MoE o pagpapatupad ng tool na
napatunayan sa diagnostic na ito.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) ay isang cross-platform na accelerator para sa inference at pagsasanay ng machine learning. Ang ONNX Runtime for Generative AI (GENAI) ay isang makapangyarihang tool na tumutulong sa mahusay na pagpapatakbo ng mga generative AI model sa iba't ibang platform. 

## Ano ang ONNX Runtime?
Ang ONNX Runtime ay isang open-source na proyekto na nagbibigay-daan sa high-performance inference ng mga machine learning model. Sinusuportahan nito ang mga model sa format na Open Neural Network Exchange (ONNX) , na pamantayan para sa representasyon ng mga machine learning model. Nagbibigay-daan ang inference gamit ang ONNX Runtime sa mas mabilis na karanasan ng customer at mas mababang gastos, at sinusuportahan nito ang mga model mula sa mga deep learning framework gaya ng PyTorch at TensorFlow/Keras, gayundin ang mga klasikong library ng machine learning gaya ng scikit-learn, LightGBM, XGBoost, at iba pa. Tugma ang ONNX Runtime sa iba't ibang hardware, driver, at operating system, at nagbibigay ito ng pinakamainam na performance sa pamamagitan ng paggamit ng mga hardware accelerator kung naaangkop, kasama ang mga pag-optimize at pagbabago sa graph.

## Ano ang Generative AI?
Tumutukoy ang Generative AI sa mga AI system na kayang bumuo ng bagong content, gaya ng teksto, larawan, o musika, batay sa data na ginamit sa pagsasanay sa mga ito. Kabilang sa mga halimbawa ang mga language model gaya ng GPT-3 at mga model sa pagbuo ng larawan gaya ng Stable Diffusion. Nagbibigay ang ONNX Runtime for GenAI library ng generative AI loop para sa mga ONNX model, kabilang ang inference gamit ang ONNX Runtime, pagproseso ng logits, paghahanap at sampling, at pamamahala ng KV cache.

## ONNX Runtime for GENAI
Pinalalawak ng ONNX Runtime for GENAI ang mga kakayahan ng ONNX Runtime upang masuportahan ang mga generative AI model. Narito ang ilang pangunahing feature:

- **Malawak na Suporta sa mga Platform:** Gumagana ito sa iba't ibang platform, kabilang ang Windows, Linux, macOS, Android, at iOS.
- **Suporta sa mga Model:** Sinusuportahan nito ang maraming sikat na generative AI model, gaya ng LLaMA, GPT-Neo, BLOOM, at iba pa.
- **Pag-optimize ng Performance:** May kasama itong mga pag-optimize para sa iba't ibang hardware accelerator gaya ng mga NVIDIA GPU, AMD GPU, at iba pa2.
- **Dali ng Paggamit:** Nagbibigay ito ng mga API para madaling maisama sa mga application, kaya makakabuo ka ng teksto, larawan, at iba pang content gamit ang kaunting code
- Maaaring tumawag ang mga user ng high-level na generate() method, o patakbuhin ang bawat pag-ulit ng model sa isang loop upang bumuo ng tig-iisang token at, kung nais, mag-update ng mga parameter ng pagbuo sa loob ng loop.
- Sinusuportahan din ng ONNX runtime ang greedy/beam search at TopP, TopK sampling upang bumuo ng mga pagkakasunod-sunod ng token, pati ang built-in na pagproseso ng logits gaya ng mga parusa sa pag-uulit. Madali ka ring makakapagdagdag ng custom scoring.

## Pagsisimula
Para makapagsimula sa ONNX Runtime for GENAI, maaari mong sundin ang mga hakbang na ito:

### I-install ang ONNX Runtime:
```Python
pip install onnxruntime
```
### I-install ang mga Generative AI Extension:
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

Bukod sa mga reference method ng ONNX Runtime, Ollama, at Foundry Local, maaari rin tayong kumpletuhin ang reference para sa mga quantized model batay sa mga model reference method na ibinibigay ng iba't ibang manufacturer. Halimbawa, ang Apple MLX framework na may Apple Metal, Qualcomm QNN na may NPU, at Intel OpenVINO na may CPU/GPU, at iba pa. Makakakuha ka rin ng higit pang content mula sa [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Higit pa

Natutuhan na natin ang mga batayan ng Phi-3/3.5 Family, ngunit para matuto pa tungkol sa SLM, kailangan natin ng higit pang kaalaman. Makikita mo ang mga sagot sa Phi-3 Cookbook. Kung gusto mong matuto pa, bisitahin ang [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->