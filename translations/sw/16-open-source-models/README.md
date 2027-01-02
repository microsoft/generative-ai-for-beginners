[![Miundo ya Chanzo Huria](../../../translated_images/sw/16-lesson-banner.6b56555e8404fda1.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/CuICgfuHFSg?si=x8SpFRUsIxM9dohN)

## Utangulizi

Ulimwengu wa LLM za chanzo huria unasisimua na unabadilika kila wakati. Somo hili linalenga kutoa uchunguzi wa kina wa miundo ya chanzo huria. Ikiwa unatafuta maelezo kuhusu jinsi miundo ya umiliki inavyolinganishwa na miundo ya chanzo huria, tembelea somo la ["Kuchunguza na Kulinganisha LLM Tofauti"](../02-exploring-and-comparing-different-llms/README.md?WT.mc_id=academic-105485-koreyst). Somo hili pia litajadili mada ya urekebishaji mzuri, lakini maelezo ya kina zaidi yanapatikana katika somo la ["Urekebishaji Mzuri wa LLM"](../18-fine-tuning/README.md?WT.mc_id=academic-105485-koreyst).

## Malengo ya kujifunza

- Kuelewa miundo ya chanzo huria
- Kuelewa manufaa ya kufanya kazi na miundo ya chanzo huria
- Kuchunguza miundo huria inayopatikana kwenye Hugging Face na katalogi ya miundo ya Microsoft Foundry

## Miundo ya Chanzo Huria ni Nini?

Programu huria imekuwa na jukumu muhimu katika ukuaji wa teknolojia katika nyanja mbalimbali. Open Source Initiative (OSI) imefafanua [vigezo 10 vya programu](https://web.archive.org/web/20241126001143/https://opensource.org/osd?WT.mc_id=academic-105485-koreyst) ili programu iainishwe kuwa ya chanzo huria. Msimbo chanzo lazima ushirikishwe waziwazi chini ya leseni iliyoidhinishwa na OSI.

Ingawa uundaji wa LLM una vipengele vinavyofanana na uundaji wa programu, mchakato huo si sawa kabisa. Hili limezua mijadala mingi katika jamii kuhusu maana ya chanzo huria katika muktadha wa LLM. Ili modeli iendane na ufafanuzi wa jadi wa chanzo huria, taarifa zifuatazo zinapaswa kupatikana kwa umma:

- Seti za data zilizotumiwa kufundisha modeli.
- Uzani kamili wa modeli kama sehemu ya mafunzo.
- Msimbo wa tathmini.
- Msimbo wa urekebishaji mzuri.
- Uzani kamili wa modeli na vipimo vya mafunzo.

Kwa sasa kuna modeli chache tu zinazokidhi vigezo hivi. Modeli ya [OLMo iliyoundwa na Allen Institute for Artificial Intelligence (AllenAI)](https://huggingface.co/allenai/OLMo-7B?WT.mc_id=academic-105485-koreyst) ni mojawapo ya modeli zinazokidhi kategoria hii.

Katika somo hili, kuanzia sasa tutaziita modeli hizi "modeli huria", kwani huenda zisikidhi vigezo vilivyo hapo juu wakati wa kuandika.

## Manufaa ya Modeli Huria

**Zinazoweza Kubinafsishwa Sana** - Kwa kuwa modeli huria hutolewa pamoja na maelezo ya kina kuhusu mafunzo yake, watafiti na wasanidi programu wanaweza kurekebisha vipengele vya ndani vya modeli. Hili huwezesha kuundwa kwa modeli maalum sana zilizofanyiwa urekebishaji mzuri kwa kazi au eneo maalum la utafiti. Baadhi ya mifano ni uundaji wa msimbo, shughuli za hisabati na biolojia.

**Gharama** - Gharama kwa kila tokeni ya kutumia na kupeleka modeli hizi ni ya chini kuliko ya modeli za umiliki. Unapounda programu za AI zalishi, unapaswa kuzingatia utendaji dhidi ya bei unapofanya kazi na modeli hizi kwa matumizi yako.

![Gharama ya Modeli](../../../translated_images/sw/model-price.3f5a3e4d32ae00b4.webp?WT.mc_id=academic-105485-koreyst)
Chanzo: Artificial Analysis

**Unyumbufu** - Kufanya kazi na modeli huria hukuwezesha kuwa na unyumbufu wa kutumia modeli tofauti au kuzichanganya. Mfano wa hili ni [Wasaidizi wa HuggingChat ](https://huggingface.co/chat?WT.mc_id=academic-105485-koreyst) ambapo mtumiaji anaweza kuchagua modeli itakayotumiwa moja kwa moja kwenye kiolesura cha mtumiaji:

![Chagua Modeli](../../../translated_images/sw/choose-model.f095d15bbac92214.webp?WT.mc_id=academic-105485-koreyst)

## Kuchunguza Modeli Tofauti za Huria

### Llama 2

[LLama2](https://huggingface.co/meta-llama?WT.mc_id=academic-105485-koreyst), iliyoundwa na Meta, ni modeli huria iliyoboreshwa kwa programu za mazungumzo. Hii ni kwa sababu ya mbinu yake ya urekebishaji mzuri, iliyojumuisha kiasi kikubwa cha mazungumzo na mrejesho kutoka kwa binadamu. Kwa kutumia mbinu hii, modeli hutoa matokeo mengi zaidi yanayolingana na matarajio ya binadamu, na hivyo kutoa uzoefu bora zaidi kwa mtumiaji.

Baadhi ya mifano ya matoleo ya Llama yaliyofanyiwa urekebishaji mzuri ni pamoja na [Japanese Llama](https://huggingface.co/elyza/ELYZA-japanese-Llama-2-7b?WT.mc_id=academic-105485-koreyst), inayobobea katika Kijapani, na [Llama Pro](https://huggingface.co/TencentARC/LLaMA-Pro-8B?WT.mc_id=academic-105485-koreyst), ambalo ni toleo lililoboreshwa la modeli ya msingi.

### Mistral

[Mistral](https://huggingface.co/mistralai?WT.mc_id=academic-105485-koreyst) ni modeli huria inayolenga sana utendaji wa juu na ufanisi. Inatumia mbinu ya Mixture-of-Experts inayounganisha kundi la modeli za kitaalamu maalum kuwa mfumo mmoja, ambapo modeli fulani huchaguliwa kutumika kutegemea ingizo. Hili hufanya ukokotoaji kuwa na ufanisi zaidi kwa kuwa modeli hushughulikia tu ingizo katika maeneo ambayo zimebobea.

Baadhi ya mifano ya matoleo ya Mistral yaliyofanyiwa urekebishaji mzuri ni pamoja na [BioMistral](https://huggingface.co/BioMistral/BioMistral-7B?text=Mon+nom+est+Thomas+et+mon+principal?WT.mc_id=academic-105485-koreyst), inayolenga nyanja ya tiba, na [OpenMath Mistral](https://huggingface.co/nvidia/OpenMath-Mistral-7B-v0.1-hf?WT.mc_id=academic-105485-koreyst), inayofanya ukokotoaji wa hisabati.

### Falcon

[Falcon](https://huggingface.co/tiiuae?WT.mc_id=academic-105485-koreyst) ni LLM iliyoundwa na Technology Innovation Institute (**TII**). Falcon-40B ilifunzwa kwa kutumia vigezo bilioni 40, na imeonyesha utendaji bora kuliko GPT-3 huku ikitumia bajeti ndogo ya ukokotoaji. Hii ni kutokana na matumizi yake ya algoriti ya FlashAttention na umakinifu wa hoja nyingi, vinavyoiwezesha kupunguza mahitaji ya kumbukumbu wakati wa utabiri. Kwa muda huu mfupi wa utabiri, Falcon-40B inafaa kwa programu za mazungumzo.

Baadhi ya mifano ya matoleo ya Falcon yaliyofanyiwa urekebishaji mzuri ni [OpenAssistant](https://huggingface.co/OpenAssistant/falcon-40b-sft-top1-560?WT.mc_id=academic-105485-koreyst), msaidizi aliyejengwa kwa kutumia modeli huria, na [GPT4ALL](https://huggingface.co/nomic-ai/gpt4all-falcon?WT.mc_id=academic-105485-koreyst), inayotoa utendaji wa juu kuliko modeli ya msingi.

## Jinsi ya Kuchagua

Hakuna jibu moja la kuchagua modeli huria. Mahali pazuri pa kuanzia ni kutumia kipengele cha kuchuja kwa kazi katika katalogi ya modeli za Microsoft Foundry. Hili litakusaidia kuelewa aina za kazi ambazo modeli imefunzwa kufanya. Hugging Face pia hudumisha LLM Leaderboard inayoonyesha modeli zinazofanya vizuri zaidi kulingana na vipimo fulani.

Unapotaka kulinganisha LLM katika aina tofauti, [Artificial Analysis](https://artificialanalysis.ai/?WT.mc_id=academic-105485-koreyst) ni nyenzo nyingine nzuri:

![Ubora wa Modeli](../../../translated_images/sw/model-quality.aaae1c22e00f7ee1.webp?WT.mc_id=academic-105485-koreyst)
Chanzo: Artificial Analysis

Ikiwa unashughulikia matumizi mahususi, kutafuta matoleo yaliyofanyiwa urekebishaji mzuri yanayolenga eneo hilo hilo kunaweza kuwa na manufaa. Kufanyia majaribio modeli nyingi huria ili kuona jinsi zinavyofanya kulingana na matarajio yako na ya watumiaji wako pia ni desturi nzuri

## Hatua Zinazofuata

Jambo bora zaidi kuhusu modeli huria ni kwamba unaweza kuanza kuzitumia haraka sana. Angalia [katalogi ya modeli za Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst), inayojumuisha mkusanyiko maalum wa Hugging Face wenye modeli tulizojadili hapa.

## Kujifunza hakuishii hapa, endelea na safari

Baada ya kukamilisha somo hili, angalia [mkusanyiko wetu wa mafunzo ya AI zalishi](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) ili uendelee kuongeza ujuzi wako kuhusu AI zalishi!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->