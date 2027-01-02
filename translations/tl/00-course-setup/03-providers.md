# Pagpili at Pag-configure ng Provider ng LLM 🔑

Mga takdang-aralin **maaari ring** i-setup upang gumana sa isa o higit pang deployment ng Large Language Model (LLM) sa pamamagitan ng sinusuportahang service provider gaya ng OpenAI, Azure o Hugging Face. Nagbibigay ang mga ito ng _naka-host na endpoint_ (API) na maa-access natin sa pamamagitan ng programa gamit ang wastong mga kredensyal (API key o token). Sa kursong ito, tatalakayin natin ang mga provider na ito:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) na may iba't ibang modelo, kabilang ang pangunahing serye ng GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) para sa mga modelo ng OpenAI na nakatuon sa kahandaan para sa enterprise
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) para sa mga modelo mula sa OpenAI, Meta, Mistral, Cohere, Microsoft at iba pa, na may pagpapatotoo gamit ang Microsoft Entra ID o resource API key depende sa sinusuportahan ng endpoint
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) para sa mga open-source na modelo at inference server
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) o [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) para sa inference sa device matapos ang paunang pag-download, na may magkakahiwalay na pagsusuri sa suporta ng model/runtime

**Kakailanganin mong gamitin ang sarili mong mga account para sa mga pagsasanay na ito**. Opsyonal ang mga takdang-aralin, kaya maaari kang mag-setup ng isa, lahat—o wala—sa mga provider, depende sa mga interes mo. Narito ang ilang gabay sa pag-sign up:

| Pag-sign up | Gastos | API Key | Playground | Mga Komento |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Pagpepresyo](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Batay sa proyekto](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Walang code, Web](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | May maraming modelong mapagpipilian |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Pagpepresyo](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Mabilisang pagsisimula ng SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Mabilisang pagsisimula ng Studio](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Kailangang mag-apply nang maaga para makakuha ng access](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Pagpepresyo](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Pag-setup ng proyekto](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry Playground](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Kailangan ng Azure subscription; tingnan ang mga singil sa model/tool, pagiging kwalipikado sa trial at mga quota |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Pagpepresyo](https://huggingface.co/pricing) | [Mga Access Token](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Limitado ang mga modelong nasa Hugging Chat](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Tumatakbo sa device mo; kailangan ng hardware/at storage | Hindi kailangan | [Lokal na CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Preview; offline na inference pagkatapos mag-download, hindi kapantay ng cloud API |
| | | | | |

Sundin ang mga tagubilin sa ibaba upang _i-configure_ ang repository na ito para magamit sa iba't ibang provider. Ang mga takdang-araling nangangailangan ng partikular na provider ay may isa sa mga tag na ito sa pangalan ng file:

- `aoai` - nangangailangan ng Azure OpenAI endpoint at key
- `oai` - nangangailangan ng OpenAI endpoint at key
- `hf` - nangangailangan ng Hugging Face token
- `githubmodels` - lumang prefix ng filename; ginagamit ng mga sample na ito ang Microsoft Foundry Models. Karamihan ay nangangailangan ng key; sinusuportahan din ng standalone na Python recipe script ng Lesson 06 ang Entra ID.

Maaari kang mag-configure ng isa, wala o lahat ng provider. Magbibigay lang ng error ang mga kaugnay na takdang-aralin kapag nawawala ang mga kredensyal.

## Pagsusuri sa lifecycle ng modelo

Bago mag-deploy, tiyaking mananatiling available ang napili mong modelo sa panahong kailangan mo ito. **Ang paghinto sa paggamit** ay maaaring pumigil sa mga bagong mag-aaral na mag-deploy ng modelo kahit gumagana pa ang mga kasalukuyang deployment; **ang pagreretiro** ay humihinto sa inference. Sinuri ang pagsusuring ito noong **11 Disyembre 2026** para sa panahon ng pag-aaral na nagtatapos sa **11 Hunyo 2027**.

Ginagamit ng mga pagpipilian sa ibaba ang kasalukuyang nailathalang impormasyon, hindi pangakong wala nang bagong anunsyo ang mga provider. Magkakaiba ang mga iskedyul ng Azure at ng direktang OpenAI. Tingnan ang eksaktong bersyon ng modelo **bersyon**, serbisyo ng hosting, rehiyon at uri ng deployment (ang paraan ng paghahatid at pagsingil ng Azure para sa iyong modelo), sa halip na umasa lamang sa pangalan ng modelo.

| Halimbawang path | Pagpipilian o kasalukuyang limitasyon | Resulta ng pagsusuri |
| --- | --- | --- |
| Azure/Foundry text, Responses API | `gpt-6-luna`, bersyon `2026-09-22` | **Sinusuportahan ng lifecycle window ng karaniwang patakaran; pumasa ang mga limitadong live na pagsusuri sa text.** Ang napatunayang GA launch nito noong **22 Setyembre 2026** kasama ng labindalawang-buwang patakaran ng Azure ay nagbibigay ng **hangganan ng paghinto sa paggamit na batay sa patakaran na 22 Setyembre 2027**. Hiwalay dito, nakatakda ang pagreretiro sa **11 Marso 2028**, at kinumpirma ito ng iskedyul at Models API. Pareho itong lampas sa cutoff ng pagsusuri; hindi pinapatunayan ng mga petsa ng lifecycle ang buong lab. Tingnan sa ibaba ang saklaw ng smoke check. |
| Mga pagsasanay sa Temperature, lessons 04/06 | `gpt-6-luna` sa pamamagitan ng Chat Completions | Itakda ang `reasoning_effort="none"` at gamitin ang `max_completion_tokens`. Bahagi pa rin ng pagsasanay ang mga kontrol sa sampling; hindi ito pangkalahatang tuntunin para sa lahat ng reasoning model. |
| Direktang OpenAI text, Responses API | `gpt-6-luna` | Aktibo at walang inanunsyong pagsasara sa nasuring iskedyul; hindi nito **pinatutunayan nang mag-isa na walang paghinto sa paggamit sa loob ng anim na buwan**. Direktang OpenAI `gpt-5-mini` ay isasara sa **11 Disyembre 2026**, di-gaya ng iskedyul ng Azure. |
| Azure embeddings, kabilang ang lesson 20 | `text-embedding-3-small`, bersyon `1` | Kasalukuyang GA; nakatakda ang pagreretiro sa **9 Pebrero 2028** na sumusuporta sa panahon ng inference para sa mga subscription na magde-deploy habang kwalipikado pa. **Hindi pa napatutunayan ang pagiging available sa mga bagong subscription sa buong panahon ng pag-aaral.** Hindi pinalalawig ng mas huling petsa ng pagreretiro ang access ng mga bagong customer. Gumamit ng iisang deployment at magkakatugmang dimensyon para sa mga dokumento at query; buuin muli ang bawat nakaimbak na vector at index kapag nagpapalit ng modelo. |
| Pagbuo ng larawan, lesson 09 | Python/TypeScript: `gpt-image-2.5-flare` sa pamamagitan ng v1 Images API | **Hindi pumapasa sa mahigpit na lifecycle window; offline na migration lamang.** Nakalista sa iskedyul ng Azure ang bersyon `2026-09-09` at ang pagreretiro sa **9 Setyembre 2027**, samantalang nakalista sa API reference ang snapshot `2026-09-08`; hindi mapagpapalit ang mga ito. Walang ibinalik na Flare entry sa panrehiyong katalogo ng nasuring resource. Nakalista sa direktang OpenAI ang snapshot `gpt-image-2.5-flare-2026-09-08` nang walang inanunsyong pagsasara, ngunit tatlong buwan lamang ang minimum na abiso sa pagreretiro para sa mga image model. Hindi pa napatutunayan ang path ng .NET SDK. |
| Pagsasanay ng SFT, lesson 18 | Kasalukuyang `gpt-4.1-mini` pagsasanay | **Hindi pumapasa.** Isinasara ng self-serve fine-tuning ng direktang OpenAI ang serbisyo sa **15 Disyembre 2026**. nakalista sa Azure na hindi mas maaga sa **14 Abril 2027 ang pagreretiro ng pagsasanay** (para sa mga kasalukuyang customer) at nakatakda ang pagreretiro ng fine-tuned deployment sa **14 Oktubre 2027**; magkaibang garantiya ang mga petsang iyon. Hindi kapalit ng SFT ang modelong pang-inference lamang. |
| Pagbuo gamit ang Mistral, lesson 20 | Kasalukuyang pagsasanay sa Mistral Small/at Large | **Hindi pumapasa.** `mistral-small-2503` hindi na ginagamit at magreretiro sa **15 Pebrero 2027**. `Mistral-Large-3` nasa preview at walang nailathalang petsa ng pagreretiro. Gumagamit ng managed compute ang iminungkahing kapalit na Small at hindi ito napatunayang direktang pamalit. |
| Naka-host na inference ng Meta, lesson 21 | Kasalukuyang Llama 3.3/at 4 na alok | **Hindi pumapasa.** Magreretiro ang mga naka-host na alok na ito sa **3 Pebrero 2027**. Mababago ang layunin ng lesson kung papalitan ang Meta ng ibang publisher. |
| Iba pang halimbawa ng naka-host na katalogo | Pamilya ng Phi-4; Cohere v3 embeddings | **Hindi mga alternatibo para sa panahong ito.** Magreretiro ang mga naka-host na alok ng Phi-4 sa **17 Enero 2027**; Magreretiro ang mga alok ng Cohere v3 embedding sa **15 Pebrero 2027**. Hindi naaangkop ang mga petsang ito sa mga timbang na lokal na na-download. |
| Mga na-download na modelo/mga tokenizer, lesson 19 at mga lokal na bahagi ng 20/21 | Mga lokal na timbang at file ng tokenizer | Ang pagreretiro ng isang naka-host na alok ay **hindi** nagreretiro sa mga na-download na ito. Hiwalay na tiyakin ang lisensya, hardware at lokal na runtime; hindi ginagarantiyahan dito ang patuloy na pagiging available ng mga download. |
| Diagnostic ng Foundry Local, lesson 19 | CLI `0.14.0`, naka-cache `Phi-4-mini-instruct-generic-cpu:5` | Nagbalik ng mga hindi bakanteng tugon ang mga text request sa CLI at OpenAI SDK. **Hindi pa naaprubahan ang anim na buwang suporta:** Ang CLI/REST API ay nasa preview at pinahihintulutan ng dokumentasyon nito ang mga pagbabagong maaaring magdulot ng hindi pagkakatugma nang walang abiso. Katibayan ito ng kasalukuyang text path, hindi pangako sa lifecycle o pagpapatunay sa buong lesson. |

Bilang paghahambing, ang Azure `gpt-5-mini` bersyon `2025-08-07` ay kasalukuyang GA na may
nakaiskedyul na pagreretiro ng inference sa **13 Hulyo 2027**. Lampas sa cutoff ang petsang iyon,
ngunit hindi nito itinatatag kung kailan magsisimula ang paghinto sa paggamit para sa mga bagong customer. Direktang OpenAI
ang nag-anunsyo ng paghinto sa paggamit ng `gpt-5-mini` / `gpt-5-mini-2025-08-07` noong **11 Hunyo 2026**
at nakalista ang pagsasara sa **11 Disyembre 2026**. Hindi maaaring ipalit ang isang iskedyul
sa isa pa. May minimum na anim na buwang
abiso sa pagreretiro ang mga aktibong general-purpose model ng OpenAI, maliban sa mga eksepsiyong may kinalaman sa pagsunod sa mga tuntunin/sa kaligtasan; hindi ito pangakong
walang ihahayag na paghinto sa paggamit.

Walang nakitang deployment ng modelo sa paunang read-only na pagsusuri. Matapos ang hiwalay na pag-apruba,
**pumasa ang 7 text at 4 embedding request** sa mga limitadong live na pagsusuring gumamit ng pansamantalang
Azure `gpt-6-luna` na `text-embedding-3-small` deployment. Ang **smoke check** ay
maliit at panandaliang pagsubok sa piling gawi, hindi kumpletong pagpapatakbo ng lesson. Pareho
namang tinanggal ang mga pansamantalang deployment pagkatapos ng pagsubok.

Sinubukan ng mga pagsusuring ito ang recipe ng Lesson 06 na hindi nangangailangan ng key, mga piling helper ng Lesson 04
ang paghahambing ng embedding sa Lesson 08, at maliliit na pagsusuri sa chat/function API.
Hindi **nila** pinatutunayan ang lahat ng path sa isang sample, buong notebook, mga sample ng TypeScript
o ang buong kurso. Gumamit ang mga pagsusuri sa notebook helper ng Entra ID client
na ibinigay ng test runner, hindi ng kanilang mga setup cell na nakabatay sa key. Nananatiling
hindi tugma ang mga setup na nakabatay sa key sa mga resource na naka-disable ang API key, maliban kung hiwalay na
iaangkop. Panatilihing pribado ang totoong detalye ng account, resource at endpoint kapag ibinabahagi ang
mga resulta.

Gamitin nang magkasama ang [iskedyul ng pagreretiro ng Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [at ang patakaran sa lifecycle](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst), pati ang [mga paghinto sa paggamit ng direktang OpenAI](https://developers.openai.com/api/docs/deprecations) . Nagsisimula ang karaniwang patakaran ng Azure sa paghinto sa paggamit makalipas ang 12 buwan at sa pagreretiro makalipas ang 18 buwan, na may mga eksepsiyong partikular sa publisher. Huwag kalkulahin ang eksaktong petsa ng paghinto sa paggamit mula sa string ng bersyon ng modelo o ipagpalagay na pinalalawig ng mas huling petsa ng pagreretiro ang access ng mga bagong customer.

Para sa Azure Luna, itinatatag ng [opisyal na anunsyo ng GA launch](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) ang **22 Setyembre 2026** nang hiwalay sa string ng bersyon. Kapag idinagdag ang labindalawang buwan ng patakaran, makukuha ang **22 Setyembre 2027**. Ito ay hangganang batay sa patakaran, hindi hiwalay na nailathalang petsa ng paghinto sa paggamit para sa partikular na modelo. Panatilihing **11 Marso 2028** ang nakatakdang petsa ng pagreretiro sa halip na muling kalkulahin ito. Sapat na ebidensiya sa pagpaplano para sa pagsusuring ito ang mga pangako ng karaniwang patakaran; hindi nito inaalis ang mga limitasyon sa kapasidad ng rehiyon o ang mga pambihirang pagreretiro dahil sa seguridad.

Tinutukoy ng Azure ang kasalukuyang customer sa antas ng **subscription at eksaktong bersyon ng modelo** : dapat na na-deploy na ng subscription ang bersyong iyon bago ang petsang ito. Hindi namamana ng bagong subscription sa parehong tenant ang access. Mahalaga ito para sa embeddings: sinusuportahan ng pag-deploy sa kasalukuyang kwalipikadong bersyon ang patuloy na paggamit hanggang sa nakatakdang pagreretiro nito, ngunit hindi nito itinatatag kung kailan ito unang maide-deploy ng bagong subscription ng isang mag-aaral sa hinaharap.

• **Suriin ang iyong deployment**: Tingnan ang `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` at ang SKU ng bawat isa sa `deprecationDate` Models API [Models API](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). Tahasang tinutukoy ng [pagmamapa ng API sa buong patakaran ng lifecycle](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) ang `GenerallyAvailable` bilang GA, `Deprecating` bilang hindi na ginagamit ngunit naghahatid pa rin sa mga kasalukuyang customer, at `Deprecated` bilang nagretiro na. Basahing magkasama ang status at mga petsa: `deprecation.inference` ang hangganan ng pagreretiro ng inference ito, hindi ang pagsisimula ng paghinto sa paggamit para sa mga bagong customer. Ihambing sa kasalukuyang iskedyul at pag-ibahin ang mga nailathalang petsa, mga hangganang batay sa patakaran at mga petsang hindi pa natitiyak.
• **Suriin ang request**: Tiyakin ang suporta sa [Responses](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [sa mga parameter ng reasoning at sampling](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst), at ang [gabay sa paglipat sa GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). Ino-off ng aming maiikli at may limitasyon sa token na mga halimbawa ang reasoning upang makapaglabas ng nakikitang text ang maliit na badyet. Huwag ipalit ang `max_tokens` sa `max_output_tokens`.
• **Subukan ang isang maliit na halimbawa**: Subukan ang mga kinatawang prompt, function call, embedding at output ng larawan sa sarili mong deployment bago patakbuhin ang buong lesson. Hindi mapatutunayan ng mga lokal na pagsusuri ng syntax o mga kunwaring request ang availability ng serbisyo, kalidad ng sagot o gastos. Inilalarawan ng [GPT-6 Luna model card](https://developers.openai.com/api/docs/models/gpt-6-luna) ito bilang matipid na opsyon; tingnan ang aktuwal na presyo at quota ng provider mo.
• **Panatilihing pribado ang configuration**: Ilagay lamang ang totoong mga key at endpoint sa hindi sinusubaybayang `.env`. Gumamit ng mga placeholder sa source, screenshot at output ng notebook. Suriing muli ang mga petsa ng lifecycle bago ang bawat pagpapatakbo ng kurso at subaybayan ang mga abiso ng provider.

## Gumawa ng `.env` file

Ipinapalagay naming nabasa mo na ang gabay sa itaas, nag-sign up sa kaukulang provider, at nakuha ang kinakailangang mga kredensyal sa pagpapatotoo (API_KEY o token). Para sa Azure OpenAI, ipinapalagay din naming mayroon kang wastong deployment ng Azure OpenAI Service (endpoint) na may kahit isang GPT model na naka-deploy para sa pagkumpleto ng chat.

Ang susunod na hakbang ay i-configure ang iyong **mga variable ng lokal na kapaligiran** gaya ng sumusunod:

1. Hanapin sa root folder ang isang `.env.copy` file na dapat maglaman ng ganitong mga nilalaman:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. Kopyahin ang file na iyon sa `.env` gamit ang command sa ibaba. Ang file na ito ay _hindi isinasama sa Git_, para mapanatiling ligtas ang mga lihim.

   ```bash
   cp .env.copy .env
   ```

3. Punan ang mga value (palitan ang mga placeholder sa kanang bahagi ng `=`) gaya ng inilalarawan sa susunod na seksyon.

4. (Opsyon) Kung gumagamit ka ng GitHub Codespaces, maaari mong i-save ang mga variable ng kapaligiran bilang _mga lihim sa Codespaces_ na nauugnay sa repositoryong ito. Sa gayong kaso, hindi mo kailangang mag-set up ng lokal na .env file. **Gayunman, tandaan na gagana lang ang opsyong ito kung gumagamit ka ng GitHub Codespaces.** Kakailanganin mo pa ring mag-set up ng .env file kung Docker Desktop naman ang ginagamit mo.

## Punan ang `.env` file

Tingnan natin nang mabilis ang mga pangalan ng variable upang maunawaan kung ano ang kinakatawan ng mga ito:

| Variable  | Paglalarawan  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Ito ang user access token na na-set up mo sa iyong profile |
| OPENAI_API_KEY | Ito ang authorization key para magamit ang serbisyo sa mga endpoint na hindi Azure OpenAI |
| OPENAI_IMAGE_MODEL | Opsyonal na pag-override ng snapshot ng larawan para sa direktang OpenAI script; suriin nang hiwalay ang lifecycle nito mula sa Azure |
| AZURE_OPENAI_API_KEY | Ito ang authorization key para magamit ang serbisyong iyon |
| AZURE_OPENAI_ENDPOINT | Ito ang naka-deploy na endpoint para sa isang Azure OpenAI resource |
| AZURE_OPENAI_DEPLOYMENT | Ito ang _pagbuo ng teksto_ endpoint ng deployment ng modelo |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Ito ang _mga embedding ng teksto_ endpoint ng deployment ng modelo |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Ito ang hiwalay na _pagbuo ng larawan_ pangalan ng deployment na ginagamit ng lesson 09 |
| AZURE_INFERENCE_ENDPOINT | Ito ang base endpoint ng iyong Microsoft Foundry resource (hal. `https://<resource-name>.services.ai.azure.com`), ginagamit para sa Microsoft Foundry Models. Idinadagdag ng mga sample ang `/openai/v1/` dito |
| AZURE_INFERENCE_CREDENTIAL | Resource API key para sa mga sample ng Microsoft Foundry na gumagamit ng key, kung pinahihintulutan lamang |
| AZURE_INFERENCE_AUTH | Ang standalone na Python sample lang ng Lesson 06 ang bumabasa sa opsyonal na switch na ito: `key` (default) o `entra`. Hindi nito binabago ang ibang notebook o app. |
| AZURE_INFERENCE_CHAT_MODEL | Pangalan ng deployment para sa mga pagsasanay sa temperature at sa standalone na recipe script ng Lesson 06 na gumagamit ng `gpt-6-luna` kapag naka-disable ang reasoning |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Pangalan ng deployment para sa mga embedding ng lesson 20; gamitin ang iisang modelo para sa mga dokumento at query |
| | |

Tandaan: Pinananatiling magkakahiwalay ng mga variable ng Azure OpenAI deployment ang mga modelo para sa teksto, embedding, at larawan. Sundin ang gabay sa modelo at lifecycle ng bawat takdang-aralin kapag sine-set up ang mga ito; hindi makakabuo ng mga larawan ang text deployment.

## I-configure ang Azure OpenAI: Mula sa Portal

> **Tandaan:** Bahagi na ngayon ng [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)ang Azure OpenAI Service. Makikita pa rin sa Azure Portal ang mga resource at deployment, ngunit ang pang-araw-araw na pamamahala ng modelo (mga deployment, playground, monitoring) ay ginagawa na ngayon sa Foundry portal sa halip na sa dating hiwalay na “Azure OpenAI Studio.”

Makikita ang mga value ng endpoint at key ng Azure OpenAI sa [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) kaya magsimula tayo roon.

1. Pumunta sa [Azure Portal](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. I-click ang **Keys and Endpoint** na opsyon sa sidebar (sa menu sa kaliwa).
1. I-click ang **Show Keys** — dapat mong makita ang sumusunod: KEY 1, KEY 2 at Endpoint.
1. Gamitin ang value ng KEY 1 para sa AZURE_OPENAI_API_KEY
1. Gamitin ang value ng Endpoint para sa AZURE_OPENAI_ENDPOINT

Susunod, kailangan natin ang mga endpoint para sa mga partikular na modelong na-deploy natin.

1. I-click ang **Model deployments** na opsyon sa sidebar (sa menu sa kaliwa) para sa Azure OpenAI resource.
1. Sa pahinang pupuntahan, i-click ang **Go to Microsoft Foundry portal** (o **Manage Deployments**, depende sa uri ng iyong resource)

Dadalhin ka nito sa Microsoft Foundry portal, kung saan makikita natin ang iba pang value gaya ng inilalarawan sa ibaba.

## I-configure ang Azure OpenAI: Mula sa Microsoft Foundry portal

1. Pumunta sa [Microsoft Foundry portal](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **mula sa iyong resource** gaya ng inilalarawan sa itaas.
1. I-click ang **Deployments** tab (sa sidebar sa kaliwa) upang makita ang mga modelong kasalukuyang naka-deploy.
1. Kung hindi naka-deploy ang modelong gusto mo, gamitin ang **Deploy model** upang i-deploy ito mula sa [katalogo ng modelo](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Kakailanganin mo ng _text-generation_ na modelo — gamitin ang **gpt-6-luna**, bersyon **2026-09-22**, pagkatapos makumpleto ang mga pagsusuri sa lifecycle sa itaas.
1. Kakailanganin mo ng _text-embedding_ na modelo — inirerekomenda namin ang **text-embedding-3-small**

I-update ngayon ang mga variable ng kapaligiran upang tumugma sa _Pangalan ng deployment_ na ginamit. Karaniwan, kapareho ito ng pangalan ng modelo maliban kung tahasan mo itong pinalitan. Halimbawa, maaaring ganito ang mayroon ka:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Huwag kalimutang i-save ang .env file kapag tapos ka na**. Maaari ka nang lumabas sa file at bumalik sa mga tagubilin para patakbuhin ang notebook.

## I-configure ang OpenAI: Mula sa Profile

Makikita ang iyong OpenAI API key sa iyong [OpenAI account](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Kung wala ka pa nito, maaari kang mag-sign up para sa account at gumawa ng API key. Kapag mayroon ka na ng key, magagamit mo ito para punan ang `OPENAI_API_KEY` variable sa `.env` file.

## I-configure ang Hugging Face: Mula sa Profile

Makikita ang iyong Hugging Face token sa iyong profile sa ilalim ng [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Huwag itong i-post o ibahagi sa publiko. Sa halip, gumawa ng bagong token para sa proyektong ito at kopyahin iyon sa `.env` file sa ilalim ng `HUGGING_FACE_API_KEY` variable. _Tandaan:_ Sa teknikal na kahulugan, hindi ito API key, ngunit ginagamit ito para sa pagpapatotoo kaya pinananatili namin ang kumbensyon sa pagpapangalan na iyon para maging pare-pareho.

## I-configure ang Microsoft Foundry Models: Mula sa Portal

> **Tandaan:** Nag-aalok ang Microsoft Foundry Models ng katalogo ng modelo mula sa maraming provider. Hindi nangangahulugang libre ang paggamit nito: tingnan ang pagsingil ng subscription, presyo ng modelo, at quota. Gumagamit ang mga kasalukuyang sample ng kurso ng karaniwang OpenAI SDK sa pamamagitan ng `/openai/v1/` endpoint ng isang resource.

1. Pumunta sa [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) at gumawa ng (o magbukas ng) Foundry project.
1. Tingnan ang [katalogo ng modelo](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) at i-deploy ang `gpt-6-luna` bersyon `2026-09-22` sa suportadong rehiyon at uri ng deployment.
1. Kopyahin ang **base URL ng resource** para sa `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, nang walang `/models` o `/api/projects/...`.
1. Para sa sample na gumagamit ng key, kunin lamang ang resource key kung pinahihintulutan ng iyong organisasyon ang lokal na/pagpapatotoo gamit ang key, at itakda ang `AZURE_INFERENCE_CREDENTIAL`. Kung naka-disable ang mga key, gamitin ang sample sa ibaba na hindi nangangailangan ng key sa halip na baguhin ang mga setting ng seguridad ng resource. Idinadagdag ng mga sample ang `/openai/v1/`; kailangan pa rin ng bawat modelo ng sarili nitong deployment at pagsusuri sa compatibility.

### Lesson 06: pagbuo ng teksto nang walang key

Sinusuportahan ng [standalone na recipe sample](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
ang **Microsoft Entra ID**, na gumagamit ng iyong naka-sign-in na pagkakakilanlan sa halip na isang
nakaimbak na model key. Dahil dito, magagamit pa rin ang recipe exercise sa resource na naka-disable ang mga key.
Nangangailangan pa rin ng mga dokumentadong key ang ibang `githubmodels-*` sample; hindi inililipat ng switch na ito ang mga iyon nang hindi ipinapaalam.
Ang switch na ito ay hindi nagsasagawa ng awtomatikong paglipat ng mga ito.

Gumamit ng pagkakakilanlang may pahintulot na tumawag sa modelo, gaya ng **Cognitive Services
OpenAI User** sa naaangkop na saklaw ng resource, at sundin ang
[halimbawa ng kahilingang walang key](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Mag-sign in gamit ang `az login` kung kinakailangan, at piliin ang iyong subscription. Dapat asikasuhin ng isang administrator
ang anumang nawawalang access; hindi gumagawa ng mga role, resource o
deployment ang sample na ito.

Sa hindi sinusubaybayang `.env`ng repository, itakda ang:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Pinipili ng unang value ang paraan ng pagpapatotoo. Ang ikalawa ang address ng resource, hindi
ang address ng project. Ang ikatlo ay pangalan ng **kasalukuyang deployment**, na maaaring iba
sa pangalan ng modelo sa katalogo. `AZURE_INFERENCE_CREDENTIAL` Hindi ginagamit ang value na ito sa Entra mode.

Gumawa ng hiwalay na Python environment para sa Lesson 06 gaya ng inilalarawan sa lokal na setup
gabay, pagkatapos ay patakbuhin ang mga command na ito mula sa root ng repository:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Ginagamit ng sample ang `AzureCliCredential` at isang token provider na maaaring i-refresh para sa
`https://cognitiveservices.azure.com/.default` scope. Nagpapadala ito ng iisang
Responses request na may limitadong badyet sa output. Panatilihin ang default na gumagamit ng key kung
gumagamit ng kasalukuyan at pinahihintulutang setup ng key. Tahasang mabibigo ang mga hindi wastong pagpili ng pagpapatotoo
sa halip na lumipat sa ibang pagkakakilanlan.

### Lesson 17: setup ng agent na walang key

[Lesson 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) ay gumagamit ng **project
endpoint**, hindi ng base URL ng resource sa itaas. Nangangailangan ito ng Python 3.12+ (o ng .NET 8
SDK), isang model deployment, at Entra identity na may **Foundry User** role
(dating **Azure AI User**) sa
naaangkop na saklaw. Nangangailangan ng karagdagang pahintulot ang paggawa ng resource/at deployment.
Sundin ang [gabay sa mabilisang pagsisimula ng Foundry resource](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Patakbuhin ang `az login`, piliin ang iyong subscription, pagkatapos ay kopyahin ang
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) ng Lesson 17 papunta sa `.env` direktoryo ng lesson na iyon:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

I-install ang mga naka-pin na requirement ng lesson sa halip na idagdag ang Agent Framework sa
kapaligiran ng buong kurso. Ginagamit ng mga halimbawa ang `AzureCliCredential` sa Python at
`DefaultAzureCredential` sa .NET. Para sa mga naka-deploy na application, tahasang i-configure ang isang managed
identity. Hindi kailangan ng model API key o kredensyal ng GitHub.

## Offline / Mga Lokal na Provider

Nangangahulugan ang on-device inference na pinoproseso ng modelo ang prompt sa iyong computer sa halip na ipadala ito sa cloud resource. Makakatulong ito sa paggalugad ng maliliit na
language model, ngunit hindi nangangahulugang magiging tugma rito ang lahat ng takdang-aralin sa kurso kapag nag-install ka ng lokal na runtime.
Hindi nito ginagawang tugma rito ang lahat ng takdang-aralin sa kurso ang pag-install ng lokal na runtime.
Gayunman, hindi nangangahulugan ang pag-install ng lokal na runtime na tugma rito ang bawat takdang-aralin sa kurso.

Magsimula sa [text diagnostic ng Lesson 19](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
sa iyong native na makina. Kailangan ng Foundry Local ng internet access para sa paunang pag-download ng modelo at execution provider. Nasa preview pa ang
nito [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
at [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
; hindi pa naitatakda ang anim na buwang panahon ng suporta.

| Layunin ng kurso | Status ng Foundry Local sa pagsusuring ito |
| --- | --- |
| Pangunahing pagbuo ng teksto at simpleng prompt | Matagumpay na naipasa sa CLI at OpenAI Chat Completions ang diagnostic ng naka-cache na Phi text; opsyonal na preview path lamang. |
| Mga paghahambing ng temperature sa mga lesson 04/06 | Hindi maituturing na paghahambing o pagpapatunay sa kalidad ng modelo ang iisang lokal na tugon. Nananatiling hiwalay ang cloud GPT-6 sampling path. |
| Mga embedding at RAG sa mga lesson 07/08/15/20 | Hindi napatunayan nang lokal. Suriin ang aktuwal na embedding model at buuing muli ang lahat ng nakaimbak na vector; hindi sapat ang suporta sa text-generation. |
| Pagbuo ng larawan/at pag-edit sa lesson 09 | Walang napatunayang katumbas na lokal na lab para sa pagbuo ng larawan. Hindi katumbas ng pagbuo ng larawan ang input ng larawan sa vision model. |
| Mga function tool at naka-host na agent sa mga lesson 11/17 | Hindi napatunayan nang lokal. Hindi pinatutunayan ng isang catalog `supportsToolCalling` flag na gumagana ang mga tool call. Sa pagsusuring ito, may flag na iyon ang `mistral-nemo-12b-instruct-generic-cpu:1` , ngunit nagbalik ng server error ang Foundry Local nang mag-alok ng function tool ang kahilingan. Walang pumasa sa pagsusuri ng lokal na tool loop, naka-host na serbisyo, o pamamahala ng estado. |
| SFT sa lesson 18 | Hindi ito ibinibigay ng lokal na text diagnostic; huwag palitan ng inference ang training. |
| Pagbuo gamit ang Mistral sa lesson 20 | Ang na-download na `mistral-nemo-12b-instruct-generic-cpu:1` variant (na humigit-kumulang 7 GB) ay sumagot sa isang maikling prompt at isang pagsasalin sa Espanyol. Nabigo ang kahilingan nitong gumamit ng function tool. Hindi sapat ang mga pagsusuring ito para patunayan ang paghahambing ng Large/at Small o ang pagsasanay sa RAG. |
| Mga tool ng Meta/at vision sa lesson 21 | Walang Meta/Llama entry na lumabas sa sinuring lokal na katalogo. Hindi namin inaangking kapalit nito ang Foundry Local. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) ay hiwalay na lokal na
runtime na tinatalakay sa Lesson 19. Kailangan ng sarili nitong pagsusuri sa suporta ng modelo at lifecycle; hindi ito awtomatikong aprubadong alternatibo para sa mga naka-block na Foundry lab.
Kailangan ng sarili nitong mga pagsusuri; hindi ito awtomatikong aprubadong alternatibo para sa mga naka-block na Foundry lab.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->