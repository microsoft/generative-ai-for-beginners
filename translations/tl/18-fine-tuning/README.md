[![Mga Open Source na Modelo](../../../translated_images/tl/18-lesson-banner.f30176815b1a5074.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/6UAwhL9Q-TQ?si=5jJd8yeQsCfJ97em)

# Pag-fine-tune sa Iyong LLM

May mga bagong hamon sa paggamit ng malalaking language model upang bumuo ng mga generative AI application. Isang mahalagang isyu ang pagtitiyak sa kalidad ng tugon (katumpakan at kaugnayan) ng content na nililikha ng modelo para sa isang partikular na kahilingan ng user. Sa mga nakaraang aralin, tinalakay natin ang mga teknik gaya ng prompt engineering at retrieval-augmented generation na nagtatangkang lutasin ang problemang ito sa pamamagitan ng _pagbabago sa input ng prompt_ para sa umiiral na modelo.

Sa aralin ngayon, tatalakayin natin ang ikatlong teknik, ang **fine-tuning**, na nagtatangkang tugunan ang hamon sa pamamagitan ng _muling pagsasanay sa mismong modelo_ gamit ang karagdagang data. Talakayin natin ang mga detalye.

## Mga Layunin sa Pagkatuto

Ipinapakilala sa araling ito ang konsepto ng fine-tuning para sa mga paunang sinanay na language model, tinatalakay ang mga pakinabang at hamon ng paraang ito, at nagbibigay ng gabay kung kailan at paano gagamit ng fine-tuning upang pahusayin ang performance ng iyong mga generative AI model.

Sa pagtatapos ng araling ito, dapat mong masagot ang mga sumusunod na tanong:

- Ano ang fine-tuning para sa mga language model?
- Kailan at bakit kapaki-pakinabang ang fine-tuning?
- Paano ko mape-fine-tune ang isang paunang sinanay na modelo?
- Ano ang mga limitasyon ng fine-tuning?

Handa ka na ba? Magsimula na tayo.

## Gabay na may mga Ilustrasyon

Gusto mo bang makita ang kabuuang larawan ng tatalakayin natin bago tayo magsimula? Tingnan ang gabay na ito na may mga ilustrasyon. Inilalarawan nito ang paglalakbay sa pagkatuto para sa araling ito—mula sa pag-aaral ng mga pangunahing konsepto at dahilan ng fine-tuning, hanggang sa pag-unawa sa proseso at pinakamahuhusay na kagawian sa pagsasagawa ng fine-tuning. Kaakit-akit talakayin ang paksang ito, kaya huwag kalimutang tingnan ang pahina ng [Mga Mapagkukunan](./RESOURCES.md?WT.mc_id=academic-105485-koreyst) para sa mga karagdagang link na susuporta sa iyong paglalakbay sa sariling pagkatuto!

![Gabay na may mga Ilustrasyon sa Fine-Tuning ng mga Language Model](../../../translated_images/tl/18-fine-tuning-sketchnote.11b21f9ec8a70346.webp?WT.mc_id=academic-105485-koreyst)

## Ano ang fine-tuning para sa mga language model?

Ayon sa depinisyon, ang malalaking language model ay _paunang sinanay_ gamit ang napakaraming tekstong nagmula sa iba-ibang mapagkukunan, kabilang ang internet. Gaya ng natutuhan natin sa mga nakaraang aralin, kailangan natin ng mga teknik gaya ng _prompt engineering_ at _retrieval-augmented generation_ upang mapahusay ang kalidad ng mga tugon ng modelo sa mga tanong ng user (na “prompt”).

Kabilang sa isang popular na teknik ng prompt engineering ang pagbibigay sa modelo ng higit na gabay tungkol sa inaasahang tugon, sa pamamagitan man ng pagbibigay ng _mga tagubilin_ (tahasang gabay) o _pagbibigay rito ng ilang halimbawa_ (di-tuwirang gabay). Tinatawag itong _few-shot learning_ ngunit mayroon itong dalawang limitasyon:

- Maaaring limitahan ng mga token limit ng modelo ang bilang ng mga halimbawang maibibigay mo at bawasan ang pagiging epektibo ng mga ito.
- Maaaring magastos ang mga token ng modelo kaya mahal magdagdag ng mga halimbawa sa bawat prompt, at nalilimitahan ang kakayahang umangkop.

Karaniwang gawain sa mga machine learning system ang fine-tuning: kumukuha tayo ng paunang sinanay na modelo at sinasanay itong muli gamit ang bagong data upang pahusayin ang performance nito sa isang partikular na gawain. Sa konteksto ng mga language model, maaari nating i-fine-tune ang paunang sinanay na modelo _gamit ang piling hanay ng mga halimbawa para sa isang partikular na gawain o domain ng application_ upang lumikha ng **na-customize na modelo** na maaaring maging mas tumpak at mas may kaugnayan sa partikular na gawain o domain na iyon. Isa pang pakinabang ng fine-tuning ay maaari nitong bawasan ang bilang ng mga halimbawang kailangan sa few-shot learning—kaya nababawasan ang paggamit ng token at mga kaugnay na gastos.

## Kailan at bakit natin dapat i-fine-tune ang mga modelo?

Sa _ganitong_ konteksto, kapag pinag-uusapan natin ang fine-tuning, ang tinutukoy natin ay **supervised** fine-tuning kung saan isinasagawa ang muling pagsasanay sa pamamagitan ng **pagdaragdag ng bagong data** na hindi kabilang sa orihinal na training dataset. Naiiba ito sa unsupervised fine-tuning, kung saan muling sinasanay ang modelo gamit ang orihinal na data ngunit may ibang hyperparameter.

Ang mahalagang tandaan ay isa itong mas mataas na antas na teknik na nangangailangan ng sapat na kadalubhasaan upang makuha ang ninanais na resulta. Kung hindi ito gagawin nang tama, maaaring hindi nito maibigay ang inaasahang mga pagpapabuti at maaari pa nitong pababain ang performance ng modelo para sa iyong target na domain.

Kaya bago mo matutuhan “kung paano” i-fine-tune ang mga language model, kailangan mong malaman “kung bakit” mo dapat piliin ang paraang ito at “kailan” sisimulan ang proseso ng fine-tuning. Magsimula sa pagtatanong sa iyong sarili ng mga sumusunod:

- **Gamit**: Ano ang iyong _gamit_ para sa fine-tuning? Anong aspeto ng kasalukuyang paunang sinanay na modelo ang gusto mong pahusayin?
- **Mga Alternatibo**: Nasubukan mo na ba ang _iba pang mga teknik_ upang makamit ang mga ninanais na resulta? Gamitin ang mga ito upang makabuo ng batayan sa paghahambing.
  - Prompt engineering: Subukan ang mga teknik gaya ng few-shot prompting na may mga halimbawang tumutugon sa mga kaugnay na prompt. Suriin ang kalidad ng mga tugon.
  - Retrieval Augmented Generation: Subukang dagdagan ang mga prompt ng mga resulta ng query na nakuha sa paghahanap sa iyong data. Suriin ang kalidad ng mga tugon.
- **Mga Gastos**: Natukoy mo na ba ang mga gastos sa fine-tuning?
  - Kakayahang i-fine-tune—maaari bang i-fine-tune ang paunang sinanay na modelo?
  - Pagsisikap—para sa paghahanda ng data ng pagsasanay, pagsusuri at pagpino sa modelo.
  - Compute—para sa pagpapatakbo ng mga fine-tuning job at pag-deploy ng na-fine-tune na modelo
  - Data—pagkakaroon ng sapat at de-kalidad na mga halimbawang makaaapekto sa fine-tuning
- **Mga Benepisyo**: Nakumpirma mo na ba ang mga benepisyo ng fine-tuning?
  - Kalidad—mas mahusay ba ang na-fine-tune na modelo kaysa sa batayan?
  - Gastos—binabawasan ba nito ang paggamit ng token sa pamamagitan ng pagpapasimple ng mga prompt?
  - Napapalawak na gamit—maaari mo bang gamitin muli ang batayang modelo para sa mga bagong domain?

Sa pagsagot sa mga tanong na ito, dapat mong matukoy kung ang fine-tuning ang tamang paraan para sa iyong gamit. Sa pinakamainam na kalagayan, wasto lamang ang paraang ito kung mas malaki ang mga benepisyo kaysa sa mga gastos. Kapag napagpasyahan mong magpatuloy, panahon na para pag-isipan _kung paano_ mo mape-fine-tune ang paunang sinanay na modelo.

Gusto mo pa ba ng mga pananaw tungkol sa proseso ng pagpapasya? Panoorin ang [Mag-fine-tune o hindi mag-fine-tune](https://www.youtube.com/watch?v=0Jo-z-MFxJs)

## Paano natin mape-fine-tune ang isang paunang sinanay na modelo?

Para ma-fine-tune ang isang paunang sinanay na modelo, kailangan mo ng:

- paunang sinanay na modelong ifi-fine-tune
- dataset na gagamitin sa fine-tuning
- kapaligiran ng pagsasanay na pagdarausan ng fine-tuning job
- kapaligirang pagho-host na pagdedeply-an ng na-fine-tune na modelo

## Pag-fine-tune sa Microsoft Foundry

[Ang Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) ang lugar kung saan mo maaaring i-fine-tune, i-deploy, at pamahalaan ang mga customized na modelo sa Azure ngayon (pinagsasama nito ang dating Azure OpenAI Studio at Azure AI Studio). Bago ka magsimula ng job, makatutulong na maunawaan ang mga pagpipiliang ibinibigay ng Foundry at ang pinakamahuhusay na kagawiang inirerekomenda ng platform. Sa likod nito, ginagamit ng Foundry ang **LoRA (low-rank adaptation)** upang mahusay na i-fine-tune ang mga modelo, kaya mas mabilis at mas abot-kaya ang pagsasanay kumpara sa muling pagsasanay sa bawat weight.

### Hakbang 1: Pumili ng teknik sa pagsasanay

Sinusuportahan ng Foundry ang tatlong teknik ng fine-tuning. **Magsimula sa SFT** — saklaw nito ang pinakamalawak na hanay ng mga sitwasyon.

| Teknik | Ginagawa nito | Kailan ito gagamitin |
| --- | --- | --- |
| **Supervised Fine-Tuning (SFT)** | Sinasanay gamit ang mga pares na halimbawa ng input/at output upang matutuhan ng modelo na gumawa ng mga tugong gusto mo. | Default para sa karamihan ng mga gawain: pag-aangkop sa domain, performance ng gawain, estilo at tono, pagsunod sa mga tagubilin, at pag-aangkop sa wika. |
| **Direct Preference Optimization (DPO)** | Natututo mula sa mga pares ng tugon na _mas gusto at hindi gaanong gusto_ upang iayon ang mga output sa mga kagustuhan ng tao. | Pagpapahusay ng kalidad, kaligtasan, at pagkakaayon ng mga tugon kapag mayroon kang paghahambing na feedback. |
| **Reinforcement Fine-Tuning (RFT)** | Gumagamit ng mga reward signal mula sa mga _tagasuri_ upang i-optimize ang mga kumplikadong gawi gamit ang reinforcement learning. | Mga domain na may obhetibong pamantayan at nangangailangan ng masusing pangangatwiran (matematika, kimika, pisika) na may malinaw na tama at/maling sagot. Nangangailangan ng higit na kadalubhasaan sa ML. |

### Hakbang 2: Pumili ng antas ng pagsasanay

Hinahayaan ka ng Foundry na piliin kung paano at saan tatakbo ang pagsasanay:

- **Standard** — nagsasanay sa rehiyon ng iyong resource at ginagarantiyahan ang pananatili ng data roon. Gamitin ito kapag kailangang manatili ang data sa isang partikular na rehiyon.
- **Global** — mas mura at mas mabilis mailagay sa pila dahil gumagamit ito ng kapasidad sa labas ng iyong rehiyon (kinokopya ang data at mga weight sa rehiyon ng pagsasanay). Magandang default ito kapag hindi kinakailangan ang pananatili ng data sa isang partikular na rehiyon.
- **Developer** — pinakamura ito at gumagamit ng hindi nagagamit na kapasidad, nang walang garantiya sa latency/ng SLA (maaaring maantala at ipagpatuloy ang mga job). Tamang-tama ito para sa pag-eeksperimento.

### Hakbang 3: Pumili ng batayang modelo

> **Hadlang sa lifecycle (sinuri noong 11 Disyembre 2026):** Ang `gpt-4.1-mini` ehersisyong SFT ay hindi sertipikado pagkalipas ng **11 Hunyo 2027**. hiwalay na itinakda ng Azure ang petsa ng pagretiro ng pagsasanay (na hindi mas maaga sa **14 Abril 2027** para sa mga kasalukuyang customer) mula sa petsa ng pagretiro ng deployment ng mga na-fine-tune na modelo (**14 Oktubre 2027**). Ihihinto ang self-serve fine-tuning ng OpenAI nang direkta sa **15 Disyembre 2026**. Panatilihin ang layunin ng pagkatuto sa SFT: hindi awtomatikong maituturing na kapalit ng SFT ang modelong sumusuporta sa inference o reinforcement fine-tuning. Suriin ang [pagsusuri ng lifecycle ng provider](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review) bago magsimula ng job.

Inililista ng [kasalukuyang talahanayan ng suporta sa pagsasanay](https://learn.microsoft.com/azure/foundry/fine-tuning/overview?WT.mc_id=academic-105485-koreyst#supported-models) ang suporta sa SFT, DPO, at RFT para sa bawat modelo. Hiwalay ang suporta sa pagsasanay sa suporta sa paghahatid ng resulta: hindi garantiya sa pagsasanay ang petsa ng pagretiro ng isang inference model.

Ang `gpt-oss-20b` ng OpenAI ay posibleng landas ng paglipat para sa SFT, ngunit hindi ito kumpirmadong kapalit. Itinatala ng Foundry ang Managed Training gamit ang Data zone o Global training at **Global Standard serverless deployment lamang**; hindi mo kailangang maglaan ng mga GPU para sa pagsasanay. Gayunman, hindi pinatutunayan ng sinuring iskedyul ng pagretiro na tatagal ang pagsasanay at paghahatid ng na-fine-tune na modelong ito hanggang **11 Hunyo 2027**. Hindi naaangkop ang petsa ng `gpt-oss-120b` alok para sa inference sa `gpt-oss-20b`.

Bago ilipat ang notebook, kailangang kumpirmahin ng tagapangasiwa ang panahon ng lifecycle, kwalipikadong resource at rehiyon para sa pagsasanay, access sa napiling modelo, at badyet para sa pagsasanay at paghahatid. Inilalarawan ng [gabay sa SFT gamit ang Python](https://learn.microsoft.com/azure/foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst) ang v1 upload at job API ng Azure. Kailangan ding magsagawa ng tahasang hakbang sa deployment ang paglipat bago ang inference; hindi pangalan ng Azure deployment ang direktang fine-tuned model ID ng OpenAI. Panatilihing naka-block ang kasalukuyang ehersisyo hanggang makumpleto ang mga pagsusuring ito sa halip na palihim na palitan ang SFT ng RFT.

> Nag-aalok ang Foundry ng dalawang paraan: **serverless** (pagpepresyo batay sa paggamit, walang quota sa GPU na kailangang pamahalaan, at mga modelo ng OpenAI at piling modelo) at **managed compute** (mga VM na ikaw ang naglalaan sa pamamagitan ng Azure Machine Learning para sa pinakamalawak na hanay ng mga modelo). Dapat magsimula sa serverless ang karamihan.

### Pinakamahuhusay na kagawian sa Foundry

- **Magtakda muna ng batayan.** Sukatin ang batayang modelo gamit ang prompt engineering at RAG _bago_ ka mag-fine-tune upang mapatunayan mo ang pagbuti.
- **Magsimula sa maliit, saka palakihin.** Magsimula sa 50–100 de-kalidad na halimbawa upang patunayan ang bisa ng paraan, saka dagdagan sa 500 o higit pa para sa production. Mas mahalaga ang kalidad kaysa dami—alisin ang mga halimbawang mababa ang kalidad.
- **I-format nang tama ang data.** Dapat JSONL at UTF-8 ang mga file ng pagsasanay at validation **na may BOM**, at hindi lalampas sa 512 MB; gamitin ang format ng mensahe ng chat-completions. Laging magsama ng validation file upang mabantayan ang overfitting.
- **Panatilihin ang system prompt ng pagsasanay sa inference.** Gamitin sa pagtawag sa modelo ang parehong system message na ginamit mo sa pagsasanay.
- **Suriin ang mga checkpoint—huwag basta i-deploy ang pinakahuli.** Pinananatili ng Foundry ang huling tatlong epoch bilang mga checkpoint na maaaring i-deploy; piliin ang pinakamahusay na nagge-generalize sa pamamagitan ng pagsubaybay sa `train_loss` / `valid_loss` at katumpakan ng token.
- **Sukatin ang gastos sa token kasabay ng kalidad** kapag ikinukumpara ang na-fine-tune na modelo sa batayan.
- **Ulit-ulitin ang proseso sa tuloy-tuloy na fine-tuning.** Maaari mong i-fine-tune gamit ang bagong data ang isang modelong na-fine-tune na (sinusuportahan para sa mga modelo ng OpenAI).
- **Isaalang-alang ang mga gastos sa pagho-host.** Sinisingil kada oras ang naka-deploy na customized na modelo, at inaalis ang deployment na walang aktibidad pagkalipas ng 15 araw—alisin ang mga hindi mo kailangan.

Sundan ang kumpletong gabay sa bawat hakbang sa [Pag-customize ng modelo gamit ang fine-tuning](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning?WT.mc_id=academic-105485-koreyst), at tingnan ang mga gabay para sa [DPO](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/fine-tuning-direct-preference-optimization?WT.mc_id=academic-105485-koreyst) at [RFT](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/reinforcement-fine-tuning?WT.mc_id=academic-105485-koreyst) kapag handa ka nang subukan ang iba pang mga teknik.

## Fine-Tuning sa Aktuwal

Ipinapakita ng mga sumusunod na mapagkukunan ang daloy ng trabaho sa fine-tuning gamit ang mga piling dataset. Suriin ang modelo at serbisyo ng pagho-host ng bawat tutorial batay sa pagsusuri ng lifecycle sa itaas bago magsimula ng may bayad na job. Kailangan mo ng account sa partikular na provider, pati na rin ng access sa nauugnay na modelo at mga dataset.

| Provider     | Tutorial                                                                                                                                                                       | Paglalarawan                                                                                                                                                                                                                                                                                                                                                                                                                        |
| ------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| OpenAI       | [Paano i-fine-tune ang mga chat model](https://github.com/openai/openai-cookbook/blob/main/examples/How_to_finetune_chat_models.ipynb?WT.mc_id=academic-105485-koreyst)                | Alamin kung paano i-fine-tune ang isang bagong modelo ng chat ng OpenAI para sa isang partikular na domain (“recipe assistant”) sa pamamagitan ng paghahanda ng data ng pagsasanay, pagpapatakbo ng fine-tuning job, at paggamit ng na-fine-tune na modelo para sa inference.                                                                                                                                                                                                                                              |
| Microsoft Foundry | [Pag-customize ng modelo gamit ang fine-tuning](https://learn.microsoft.com/azure/ai-foundry/openai/tutorials/fine-tune?WT.mc_id=academic-105485-koreyst) | Alamin kung paano i-fine-tune ang kasalukuyang sinusuportahang modelo gaya ng `gpt-4.1-mini` **sa Azure** gamit ang Microsoft Foundry: ihanda at i-upload ang data ng pagsasanay at validation, patakbuhin ang fine-tuning job, at pagkatapos ay i-deploy at gamitin ang bagong modelo.                                                                                                                                                                                                                                                                 |
| Hugging Face | [Pag-fine-tune ng mga LLM gamit ang Hugging Face](https://www.philschmid.de/fine-tune-llms-in-2024-with-trl?WT.mc_id=academic-105485-koreyst)                                               | Gagabayan ka ng blog post na ito sa pag-fine-tune ng isang _open LLM_ (hal.: `CodeLlama 7B`) gamit ang [transformers](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) library at [Transformer Reinforcement Learning (TRL)](https://huggingface.co/docs/trl/index?WT.mc_id=academic-105485-koreyst) gamit ang mga open [dataset](https://huggingface.co/docs/datasets/index?WT.mc_id=academic-105485-koreyst) sa Hugging Face. |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🤗 AutoTrain | [Pag-fine-tune ng mga LLM gamit ang AutoTrain](https://github.com/huggingface/autotrain-advanced/?WT.mc_id=academic-105485-koreyst)                                                         | AutoTrain (o AutoTrain Advanced) ay isang Python library na binuo ng Hugging Face na nagbibigay-daan sa pag-fine-tune para sa maraming iba't ibang gawain, kabilang ang pag-fine-tune ng LLM. Solusyong walang code ang AutoTrain, at maaaring gawin ang pag-fine-tune sa sarili mong cloud, sa Hugging Face Spaces, o lokal. Sinusuportahan nito ang GUI na nakabatay sa web, CLI, at pagsasanay gamit ang mga YAML config file.                                                                               |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 🦥 Unsloth | [Pag-fine-tune ng mga LLM gamit ang Unsloth](https://github.com/unslothai/unsloth?WT.mc_id=academic-105485-koreyst)                                                         | Ang Unsloth ay isang open-source na framework na sumusuporta sa pag-fine-tune ng LLM at reinforcement learning (RL). Pinadadali ng Unsloth ang lokal na pagsasanay, pagsusuri, at pag-deploy gamit ang mga handa nang gamitin na [notebook](https://github.com/unslothai/notebooks?WT.mc_id=academic-105485-koreyst). Sinusuportahan din nito ang text-to-speech (TTS), BERT, at mga multimodal na modelo. Para makapagsimula, basahin ang kanilang sunod-sunod na [Gabay sa Pag-fine-tune ng mga LLM](https://docs.unsloth.ai/get-started/fine-tuning-llms-guide).                                                                          |
|              |                                                                                                                                                                                |                                                                                                                                                                                                                                                                                                                                                                                                                                    |
## Takdang-aralin

Pumili ng isa sa mga tutorial sa itaas at sundan ang mga hakbang nito. _Maaari kaming gumawa ng bersyon ng mga tutorial na ito sa Jupyter Notebooks sa repo na ito bilang sanggunian lamang. Gamitin nang direkta ang mga orihinal na source para makuha ang pinakabagong bersyon_.

## Magaling! Ipagpatuloy ang Pag-aaral Mo.

Pagkatapos mong makumpleto ang araling ito, tingnan ang aming [koleksiyon ng mga mapagkukunan sa Generative AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) para patuloy na mapalawak ang kaalaman mo sa Generative AI!

Binabati ka namin!! Natapos mo na ang huling aralin sa seryeng v2 ng kursong ito! Huwag tumigil sa pag-aaral at pagbuo. \*\*Tingnan ang pahina ng [MGA MAPAGKUKUNAN](RESOURCES.md?WT.mc_id=academic-105485-koreyst) para sa listahan ng iba pang mungkahi tungkol mismo sa paksang ito.

Na-update din ang serye ng mga aralin v1 namin at dinagdagan ng mga takdang-aralin at konsepto. Kaya maglaan ng sandali para sariwain ang iyong kaalaman—at pakip [ibahagi ang iyong mga tanong at feedback](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst) upang matulungan kaming pagbutihin ang mga araling ito para sa komunidad.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->