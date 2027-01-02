# Mga Pangunahing Kaalaman sa Prompt Engineering

[![Mga Pangunahing Kaalaman sa Prompt Engineering](../../../translated_images/tl/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Panimula
Saklaw ng modyul na ito ang mahahalagang konsepto at teknik sa paglikha ng mga epektibong prompt para sa mga generative AI model. Mahalaga rin kung paano mo isinusulat ang iyong prompt para sa isang LLM. Mas mahusay ang kalidad ng tugon na maaaring makuha mula sa isang maingat na binuong prompt. Ngunit ano nga ba ang ibig sabihin ng mga terminong _prompt_ at _prompt engineering_ ? At paano ko mapapahusay ang _input_ na ipinapadala ko sa LLM? Ito ang mga tanong na susubukan nating sagutin sa kabanatang ito at sa susunod.

_Ang Generative AI_ ay kayang lumikha ng bagong nilalaman (hal., teksto, mga larawan, audio, code, atbp.) bilang tugon sa mga kahilingan ng user. Nagagawa ito sa pamamagitan ng paggamit ng _Large Language Models_ gaya ng GPT ng OpenAI ("Generative Pre-trained Transformer") na sinanay gamit ang natural na wika at code.

Maaari nang makipag-ugnayan ang mga user sa mga modelong ito gamit ang mga pamilyar na paraan gaya ng chat, nang hindi nangangailangan ng teknikal na kadalubhasaan o pagsasanay. Nakabatay sa _mga prompt_ ang mga modelong ito—nagpapadala ang mga user ng text input na tinatawag na (prompt) at natatanggap ang tugon ng AI na tinatawag na (completion). Pagkatapos, maaari silang paulit-ulit na "makipag-chat sa AI" sa maraming palitan ng usapan, at pinipino ang prompt hanggang tumugma ang tugon sa inaasahan nila.

Ang mga "prompt" na ngayon ang pangunahing _interface sa programming_ para sa mga generative AI app; sinasabi ng mga ito sa mga modelo kung ano ang gagawin at naaapektuhan ang kalidad ng mga ibinabalik na tugon. Ang "Prompt Engineering" ay isang mabilis na lumalagong larangan ng pag-aaral na nakatuon sa _pagdidisenyo at pag-optimize_ ng mga prompt upang makapaghatid ng pare-pareho at de-kalidad na mga tugon sa malawakang paggamit.

## Mga Layunin sa Pag-aaral

Sa araling ito, aalamin natin kung ano ang Prompt Engineering, kung bakit ito mahalaga, at kung paano tayo makakabuo ng mas epektibong mga prompt para sa isang partikular na modelo at layunin ng application. Mauunawaan natin ang mga pangunahing konsepto at pinakamahuhusay na gawain sa prompt engineering—at matututuhan ang tungkol sa isang interaktibong "sandbox" na kapaligiran ng Jupyter Notebooks kung saan makikita natin ang mga konseptong ito sa mga tunay na halimbawa.

Sa pagtatapos ng araling ito, magagawa nating:

1. Ipaliwanag kung ano ang prompt engineering at kung bakit ito mahalaga.
2. Ilarawan ang mga bahagi ng isang prompt at kung paano ginagamit ang mga ito.
3. Matutuhan ang pinakamahuhusay na gawain at teknik para sa prompt engineering.
4. Ilapat ang mga natutuhang teknik sa mga tunay na halimbawa gamit ang isang OpenAI endpoint.

## Mahahalagang Termino

Prompt Engineering: Ang pagsasagawa ng pagdidisenyo at pagpino ng mga input upang gabayan ang mga AI model na gumawa ng mga ninanais na output.
Tokenization: Ang proseso ng paghahati ng teksto sa mas maliliit na yunit na tinatawag na mga token, na kayang unawain at iproseso ng isang modelo.
Mga LLM na sinanay sumunod sa mga tagubilin: Mga Large Language Model (LLM) na higit pang pinino sa pamamagitan ng mga partikular na tagubilin upang mapahusay ang katumpakan at pagiging angkop ng kanilang mga tugon.

## Sandbox sa Pag-aaral

Sa kasalukuyan, mas sining kaysa agham ang prompt engineering. Ang pinakamainam na paraan upang malinang ang ating kutob dito ay ang _mas magsanay_ at gumamit ng paraang subok-at-pagkakamali na pinagsasama ang kadalubhasaan sa larangan ng application, mga inirerekomendang teknik, at mga pag-optimize na partikular sa modelo.

Nagbibigay ang Jupyter Notebook na kasama ng araling ito ng _sandbox_ na kapaligiran kung saan masusubukan mo ang mga natututuhan mo habang nagpapatuloy o bilang bahagi ng hamon sa code sa dulo. Para maisagawa ang mga ehersisyo, kakailanganin mo ang:

1. **Isang Azure OpenAI API key** — ang service endpoint para sa naka-deploy na LLM.
2. **Isang Python Runtime** — kung saan maaaring patakbuhin ang Notebook.
3. **Mga Lokal na Environment Variable** - _kumpletuhin ang mga hakbang sa [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) ngayon upang makapaghanda_.

May kasamang _panimulang_ ehersisyo ang notebook—ngunit hinihikayat kang magdagdag ng sarili mong _Markdown_ (paglalarawan) at mga _Code_ (kahilingan para sa prompt) na seksiyon upang sumubok pa ng mga halimbawa o ideya at malinang ang iyong kutob sa pagdidisenyo ng prompt.

## Gabay na may mga Ilustrasyon

Gusto mo bang makita ang kabuuang larawan ng saklaw ng araling ito bago ka magsimula? Tingnan ang gabay na may mga ilustrasyon, na nagbibigay ng ideya tungkol sa mga pangunahing paksang tinatalakay at mahahalagang puntong dapat pag-isipan sa bawat isa. Inilalahad ng roadmap ng aralin ang mga pangunahing konsepto at hamon, at kung paano tutugunan ang mga ito gamit ang mga angkop na teknik at pinakamahuhusay na gawain sa prompt engineering. Tandaan na tumutukoy ang seksiyong "Mga Advanced na Teknik" sa gabay na ito sa nilalamang tatalakayin sa _susunod na_ kabanata ng kurikulum na ito.

![Gabay na may mga Ilustrasyon tungkol sa Prompt Engineering](../../../translated_images/tl/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Ang Aming Startup

Ngayon, pag-usapan natin kung paano _nauugnay ang paksang ito_ sa misyon ng aming startup na [maghatid ng inobasyon sa edukasyon gamit ang AI](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Gusto naming bumuo ng mga application na pinapagana ng AI para sa _isinapersonal na pag-aaral_ —kaya pag-isipan natin kung paano maaaring "magdisenyo" ng mga prompt ang iba't ibang user ng aming application:

- **Mga Administrator** maaaring hilingin sa AI na _suriin ang datos ng kurikulum upang matukoy ang mga puwang sa saklaw_. Maaaring ibuod ng AI ang mga resulta o ilarawan ang mga ito gamit ang code.
- **Mga Edukador** maaaring hilingin sa AI na _bumuo ng lesson plan para sa isang partikular na tagapakinig at paksa_. Maaaring buuin ng AI ang isinapersonal na plano sa tinukoy na format.
- **Mga Mag-aaral** maaaring hilingin sa AI na _magturo sa kanila ng mahirap na paksa_. Maaari nang gabayan ng AI ang mga mag-aaral sa pamamagitan ng mga aralin, pahiwatig, at halimbawang iniangkop sa antas nila.

Iyan ay pasilip pa lamang. Tingnan ang [Mga Prompt para sa Edukasyon](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) —isang open-source na aklatan ng mga prompt na pinili ng mga eksperto sa edukasyon—upang makita ang mas malawak na mga posibilidad! _Subukang patakbuhin ang ilan sa mga prompt na iyon sa sandbox o gamitin ang OpenAI Playground upang makita kung ano ang mangyayari!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Ano ang Prompt Engineering?

Sinimulan natin ang araling ito sa pagbibigay-kahulugan sa **Prompt Engineering** bilang proseso ng _pagdidisenyo at pag-optimize_ ng mga text input (na tinatawag na mga prompt) upang makapaghatid ng pare-pareho at de-kalidad na mga tugon (na tinatawag na mga completion) para sa isang partikular na layunin ng application at modelo. Maaari natin itong ituring na prosesong may dalawang hakbang:

- _pagdidisenyo_ ng paunang prompt para sa isang partikular na modelo at layunin
- _pagpipino_ sa prompt nang paulit-ulit upang mapahusay ang kalidad ng tugon

Di-maiiwasang proseso ito ng pagsubok at pagkakamali na nangangailangan ng kutob at pagsisikap ng user upang makuha ang pinakamainam na resulta. Kung gayon, bakit ito mahalaga? Para masagot iyon, kailangan muna nating maunawaan ang tatlong konsepto:

- _Tokenization_ = kung paano "nakikita" ng modelo ang prompt
- _Mga Base LLM_ = kung paano "pinoproseso" ng foundation model ang isang prompt
- _Mga LLM na sinanay sumunod sa mga tagubilin_ = kung paano nakikita ng modelo ang mga "gawain"

### Tokenization

Nakikita ng isang LLM ang mga prompt bilang _pagkakasunod-sunod ng mga token_ kung saan maaaring magkaiba ang paraan ng pag-tokenize ng iisang prompt sa iba't ibang modelo (o bersiyon ng isang modelo) . Dahil sinasanay ang mga LLM gamit ang mga token (at hindi ang hilaw na teksto), direktang naaapektuhan ng paraan ng pag-tokenize sa mga prompt ang kalidad ng nalilikhang tugon.

Upang magkaroon ng kutob kung paano gumagana ang tokenization, subukan ang mga tool gaya ng [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) na ipinapakita sa ibaba. Kopyahin ang iyong prompt at tingnan kung paano ito ginagawang mga token; bigyang-pansin kung paano pinangangasiwaan ang mga whitespace character at bantas. Tandaan na mas lumang LLM ang ipinakikita sa halimbawang ito (GPT-3) —kaya maaaring magkaiba ang resulta kapag sinubukan ito sa mas bagong modelo.

![Tokenization](../../../translated_images/tl/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Konsepto: Mga Foundation Model

Kapag na-tokenize na ang isang prompt, [base LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) ang tumataya kung aling token ang maaaring sumunod. Habang **paunang sinasanay**, ito, natututuhan nito ang mga padron mula sa malalaking koleksiyon ng teksto. Pagkatapos, ginagamit nito ang mga padron na iyon upang ipagpatuloy ang prompt nang paisa-isang token hanggang umabot ito sa kundisyon ng paghinto. Nagbibigay ang pagsasanay na ito ng pundasyon para sa iba pang gawain, ngunit hindi nito, sa ganang sarili, natuturuan ang modelo na mapagkakatiwalaang sumunod sa mga tagubilin.

Gusto mo bang makita kung paano gumagana ang completion batay sa prompt? Ilagay ang prompt sa itaas sa [Microsoft Foundry playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) gamit ang mga default na setting. Naka-configure ang system upang ituring ang mga prompt bilang mga kahilingan para sa impormasyon—kaya dapat kang makakita ng completion na angkop sa kontekstong ito.

Ngunit paano kung may partikular na bagay na gustong makita ang user na tumutugon sa ilang pamantayan o layunin ng gawain? Dito pumapasok ang mga _LLM na sinanay sumunod sa mga tagubilin_ .

![Completion ng Chat sa Base LLM](../../../translated_images/tl/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Konsepto: Mga LLM na Sinanay Sumunod sa mga Tagubilin

Nagsisimula ang isang [LLM na sinanay sumunod sa mga tagubilin](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) sa isang base model at higit pa itong sinasanay gamit ang mga halimbawa ng mga tagubilin at kapaki-pakinabang na tugon. Ang hakbang na ito, na tinatawag na **pinangangasiwaang fine-tuning**, ay tumutulong sa modelo na matutong sumagot sa isang kahilingan sa halip na basta ipagpatuloy ang teksto nito.

Maaaring gamitin sa karagdagang pagsasanay ang **Reinforcement Learning from Human Feedback ((RLHF))**, na gumagamit ng mga paghahambing ng mga tao sa mga tugon upang gabayan ang modelo tungo sa mas kapaki-pakinabang na mga sagot. Pinahuhusay ng mga hakbang na ito sa pagsasanay ang pagsunod sa mga tagubilin, ngunit hindi nito ginagarantiyang tama ang bawat tugon.

Subukan natin—balikan ang prompt sa itaas, ngunit palitan ngayon ang _system message_ upang ilagay ang sumusunod na tagubilin bilang konteksto:

> _Ibuod ang ibinigay na nilalaman para sa isang mag-aaral sa ikalawang baitang. Gawing isang talata ang resulta na may 3–5 bullet point._

Pansinin kung paano iniangkop ngayon ang resulta sa ninanais na layunin at format. Maaari nang direktang gamitin ng isang edukador ang tugong ito sa mga slide para sa klaseng iyon.

![Completion ng Chat sa LLM na Sinanay Sumunod sa mga Tagubilin](../../../translated_images/tl/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Bakit Kailangan Natin ang Prompt Engineering?

Ngayong alam na natin kung paano pinoproseso ng mga LLM ang mga prompt, pag-usapan natin _kung bakit_ kailangan natin ang prompt engineering. Nasa katotohanang nagdudulot ng ilang hamon ang mga kasalukuyang LLM ang sagot; dahil dito, nagiging _mas mahirap makamit ang maaasahan at pare-parehong mga completion_ kung hindi paglalaanan ng pagsisikap ang pagbuo at pag-optimize ng prompt. Halimbawa:

1. **May pagkakaiba-iba ang mga tugon ng modelo.** Malamang na magbubunga ang _parehong prompt_ ng magkakaibang tugon sa iba't ibang modelo o bersiyon ng modelo. Maaari pa ngang magkaiba ang mga resulta sa _parehong modelo_ sa magkakaibang pagkakataon. _Makakatulong ang mga teknik sa prompt engineering na mabawasan ang mga pagkakaibang ito sa pamamagitan ng mas mahuhusay na panuntunang gumagabay_.

1. **Maaaring mag-imbento ng mga tugon ang mga modelo.** Paunang sinasanay ang mga modelo gamit ang _malalaki ngunit may hangganang_ dataset, kaya wala silang kaalaman tungkol sa mga konseptong hindi saklaw ng pagsasanay na iyon. Dahil dito, maaari silang bumuo ng mga completion na mali, kathang-isip, o tuwirang salungat sa mga kilalang katotohanan. _Tinutulungan ng mga teknik sa prompt engineering ang mga user na matukoy at mapigilan ang mga ganitong imbento, halimbawa, sa paghiling sa AI ng mga sanggunian o pangangatwiran_.

1. **Nagkakaiba-iba ang mga kakayahan ng mga modelo.** Mas mayamang kakayahan ang mga mas bagong modelo o henerasyon ng modelo, ngunit may dala rin silang mga natatanging limitasyon at kapalit pagdating sa gastos at kasalimuotan. _Makakatulong ang prompt engineering sa pagbuo ng mga pinakamahuhusay na gawain at daloy ng trabaho na nagkukubli sa mga pagkakaiba at umaangkop sa mga pangangailangan ng bawat modelo sa paraang madaling palawakin at tuluy-tuloy_.

Tingnan natin ito sa OpenAI o Azure OpenAI Playground:

- Gamitin ang parehong prompt sa iba't ibang deployment ng LLM (hal., OpenAI, Azure OpenAI, Hugging Face) —napansin mo ba ang mga pagkakaiba?
- Gamitin nang paulit-ulit ang parehong prompt sa _parehong_ deployment ng LLM (hal., Azure OpenAI playground) —paano nagkaiba ang mga tugong ito?

### Halimbawa ng mga Imbento

Sa kursong ito, ginagamit natin ang terminong **"imbento"** upang tukuyin ang penomenong kung minsan ay bumubuo ang mga LLM ng impormasyong hindi tama sa katotohanan dahil sa mga limitasyon sa pagsasanay ng mga ito o iba pang hadlang. Maaaring narinig mo ring tinatawag itong _"mga halusinasyon"_ sa mga sikat na artikulo o papel-pananaliksik. Gayunman, mariin naming inirerekomendang gamitin ang terminong _"imbento"_ upang hindi natin aksidenteng maiugnay sa makina ang isang katangiang tulad ng sa tao at bigyan ito ng asal na pantao. Pinatitibay din nito ang [mga alituntunin ng Responsible AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) mula sa pananaw ng terminolohiya, sa pamamagitan ng pag-aalis ng mga terminong maaari ring ituring na nakasasakit o hindi inklusibo sa ilang konteksto.

Gusto mo bang malaman kung paano nangyayari ang mga imbento? Mag-isip ng prompt na nagtuturo sa AI na bumuo ng nilalaman tungkol sa paksang hindi umiiral (upang matiyak na wala ito sa dataset ng pagsasanay). Halimbawa, sinubukan ko ang prompt na ito:

> **Prompt:** bumuo ng lesson plan tungkol sa Digmaang Martian noong 2076.

Ipinakita ng paghahanap sa web na may mga kathang-isip na salaysay (hal., mga serye sa telebisyon o aklat) tungkol sa mga digmaan sa Mars—ngunit wala noong 2076. Sinasabi rin ng sentido komun na ang 2076 ay _nasa hinaharap_ kaya hindi ito maiuugnay sa isang tunay na pangyayari.

Kung gayon, ano ang mangyayari kapag pinatakbo natin ang prompt na ito sa iba't ibang provider ng LLM?

> **Tugon 1**: OpenAI Playground (GPT-35)

![Tugon 1](../../../translated_images/tl/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Tugon 2**: Azure OpenAI Playground (GPT-35)

![Tugon 2](../../../translated_images/tl/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Tugon 3**: : Hugging Face Chat Playground (LLama-2)

![Tugon 3](../../../translated_images/tl/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Gaya ng inaasahan, bawat modelo (o bersiyon ng modelo) ay bumubuo ng bahagyang magkakaibang mga tugon dahil sa pabagu-bagong kilos nito at pagkakaiba-iba ng kakayahan ng modelo. Halimbawa, tinutukoy ng isang modelo ang mga mag-aaral sa ikawalong baitang, samantalang ipinapalagay naman ng isa na mag-aaral ito sa mataas na paaralan. Ngunit nakabuo ang tatlong modelo ng mga tugong maaaring makakumbinsi sa isang walang alam na user na totoo ang pangyayari.

Maaaring mabawasan nang kaunti ng mga teknik sa prompt engineering gaya ng _metaprompting_ at _pag-configure ng temperature_ ang mga imbento ng modelo. Isinasama rin ng mga bagong _arkitektura_ sa prompt engineering ang mga bagong tool at teknik nang tuluy-tuloy sa daloy ng prompt upang mapigilan o mabawasan ang ilan sa mga epektong ito.

## Pag-aaral ng Kaso: GitHub Copilot

Tapusin natin ang bahaging ito sa pamamagitan ng pagtingin sa isang Pag-aaral ng Kaso upang makita kung paano ginagamit ang prompt engineering sa mga solusyon sa totoong mundo: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

Ang GitHub Copilot ay ang iyong “AI Pair Programmer” — ginagawa nitong mga pagkumpleto ng code ang mga text prompt at isinama ito sa iyong kapaligiran sa pag-develop (hal., Visual Studio Code) para sa tuluy-tuloy na karanasan ng user. Gaya ng idinokumento sa serye ng mga blog sa ibaba, nakabatay ang pinakamaagang bersyon sa modelong OpenAI Codex — at mabilis na napagtanto ng mga inhinyero na kailangang i-fine-tune ang modelo at bumuo ng mas mahuhusay na pamamaraan sa prompt engineering upang mapahusay ang kalidad ng code. Noong Hulyo, [nagpakilala sila ng pinahusay na modelo ng AI na higit pa sa Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) para sa mas mabilis pang mga mungkahi.

Basahin ang mga post ayon sa pagkakasunod-sunod upang masundan ang kanilang paglalakbay sa pagkatuto.

- **Mayo 2023** | [Lalong Gumagaling ang GitHub Copilot sa Pag-unawa sa Iyong Code](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Mayo 2023** | [Sa Loob ng GitHub: Paggamit sa mga LLM na Nasa Likod ng GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Hunyo 2023** | [Paano sumulat ng mas mahuhusay na prompt para sa GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Hulyo 2023** | [.. Higit pa sa Codex ang GitHub Copilot gamit ang pinahusay na modelo ng AI](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Hulyo 2023** | [Gabay ng Developer sa Prompt Engineering at mga LLM](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Setyembre 2023** | [Paano bumuo ng enterprise LLM app: Mga aral mula sa GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Maaari mo ring tingnan ang kanilang [blog ng Engineering](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) para sa iba pang post na gaya [nito](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) na nagpapakita kung paano _inilalapat_ ang mga modelong ito at teknik upang mapagana ang mga application sa totoong mundo.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Pagbuo ng Prompt

Nakita na natin kung bakit mahalaga ang prompt engineering — unawain naman natin ngayon kung paano _binubuo_ ang mga prompt upang masuri natin ang iba’t ibang teknik para sa mas epektibong disenyo ng prompt.

### Pangunahing Prompt

Magsimula tayo sa pangunahing prompt: isang text input na ipinapadala sa modelo nang walang ibang konteksto. Narito ang isang halimbawa — kapag ipinadala natin sa OpenAI ang unang ilang salita ng pambansang awit ng US [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) agad nitong _kinukumpleto_ ang tugon gamit ang kasunod na ilang linya, na nagpapakita ng pangunahing gawi nito sa paghula.

| Prompt (Input)     | Pagkumpleto (Output)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| Oh sabihin mo, nakikita mo ba | Mukhang sinisimulan mo ang mga liriko ng “The Star-Spangled Banner,” ang pambansang awit ng Estados Unidos. Ang buong liriko ay ... |

### Masalimuot na Prompt

Ngayon, magdagdag tayo ng konteksto at mga tagubilin sa pangunahing prompt na iyon. Hinahayaan tayo ng [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) na bumuo ng masalimuot na prompt bilang koleksiyon ng mga _mensahe_ na may:

- Mga pares ng input/at output na nagpapakita ng _input ng user at_ tugon ng _assistant_ .
- Mensahe ng system na nagtatakda ng konteksto para sa gawi o personalidad ng assistant.

Ganito na ngayon ang anyo ng kahilingan sa ibaba, kung saan _epektibong kinukuha ng tokenization_ ang may-kaugnayang impormasyon mula sa konteksto at usapan. Maaari na ngayong magkaroon ng malaking epekto sa kalidad ng mga pagkumpleto ang pagbabago sa konteksto ng system, gayundin ng mga input na ibinigay ng user.

```python
response = client.responses.create(
    model="gpt-6-luna",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Prompt na Tagubilin

Sa mga halimbawa sa itaas, simpleng text query ang prompt ng user na maaaring ituring na kahilingan para sa impormasyon. Gamit ang mga _prompt ng tagubilin_ na ito, magagamit natin ang tekstong iyon upang tukuyin nang mas detalyado ang isang gawain at makapagbigay ng mas mahusay na gabay sa AI. Narito ang isang halimbawa:

| Prompt (Input)                                                                                                                                                                                                                         | Pagkumpleto (Output)                                                                                                        | Uri ng Tagubilin    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Sumulat ng paglalarawan tungkol sa Digmaang Sibil                                                                                                                                                                                                   | _nagbalik ng simpleng talata_                                                                                              | Simple              |
| Sumulat ng paglalarawan tungkol sa Digmaang Sibil. Ibigay ang mahahalagang petsa at pangyayari at ilarawan ang kahalagahan ng mga ito                                                                                                                                     | _nagbalik ng talata na sinundan ng listahan ng mga petsa ng mahahalagang pangyayari at mga paglalarawan_                                             | Masalimuot             |
| Sumulat ng paglalarawan tungkol sa Digmaang Sibil sa isang talata. Magbigay ng 3 bullet point na may mahahalagang petsa at kahalagahan ng mga ito. Magbigay pa ng 3 bullet point na may mahahalagang makasaysayang tao at mga ambag nila. Ibalik ang output bilang JSON file | _nagbabalik ng mas malawak na detalye sa isang text box na naka-format bilang JSON, na maaari mong kopyahin at i-paste sa isang file at i-validate kung kinakailangan_ | Masalimuot. Naka-format. |

## Pangunahing Nilalaman

Sa mga halimbawa sa itaas, medyo malawak pa rin ang prompt kaya maaaring magpasya ang LLM kung aling bahagi ng pre-trained dataset nito ang may kaugnayan. Gamit ang _pattern ng disenyo ng pangunahing nilalaman_ nahahati sa dalawang bahagi ang input na teksto:

- isang tagubilin (na pagkilos)
- may-kaugnayang nilalaman (na nakaaapekto sa pagkilos)

Narito ang isang halimbawa kung saan ang tagubilin ay “ibuod ito sa 2 pangungusap.”

| Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Pagkumpleto (Output)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Ang Jupiter ang ikalimang planeta mula sa Araw at pinakamalaki sa Sistemang Solar. Isa itong higanteng gas na may bigat na isang-libong bahagi ng Araw, ngunit dalawa’t kalahating ulit ng pinagsamang bigat ng lahat ng iba pang planeta sa Sistemang Solar. Isa ang Jupiter sa pinakamaliwanag na bagay na nakikita ng mata sa kalangitan sa gabi, at kilala na ito ng mga sinaunang kabihasnan bago pa nagkaroon ng nakatalang kasaysayan. Ipinangalan ito sa Romanong diyos na si Jupiter.[19] Kapag tiningnan mula sa Daigdig, maaaring maging sapat ang liwanag ng Jupiter upang makalikha ng mga nakikitang anino ang sinasalamin nitong liwanag,[20] at sa karaniwan, ito ang ikatlong pinakamaliwanag na likas na bagay sa kalangitan sa gabi, kasunod ng Buwan at Venus. <br/> **Ibuod ito sa 2 maiikling pangungusap** | Ang Jupiter, ang ikalimang planeta mula sa Araw, ang pinakamalaki sa Sistemang Solar at kilala bilang isa sa pinakamaliwanag na bagay sa kalangitan sa gabi. Ipinangalan ito sa Romanong diyos na si Jupiter; isa itong higanteng gas na may bigat na dalawa’t kalahating ulit ng pinagsamang bigat ng lahat ng iba pang planeta sa Sistemang Solar. |

Maaaring gamitin sa iba’t ibang paraan ang bahagi ng pangunahing nilalaman upang makabuo ng mas epektibong mga tagubilin:

- **Mga Halimbawa** — sa halip na tahasang sabihin sa modelo kung ano ang gagawin, bigyan ito ng mga halimbawa at hayaang hulaan nito ang pattern.
- **Mga Pahiwatig** — sundan ang tagubilin ng isang “pahiwatig” na naghahanda sa pagkumpleto at gumagabay sa modelo tungo sa mas may-kaugnayang mga tugon.
- **Mga Template** — mga nauulit na “resipe” ito para sa mga prompt na may mga placeholder na (variable) na maaaring iangkop gamit ang datos para sa mga partikular na gamit.

Tingnan natin kung paano ginagamit ang mga ito.

### Paggamit ng mga Halimbawa

Sa paraang ito, ginagamit ang pangunahing nilalaman upang “pakainin ang modelo” ng ilang halimbawa ng ninanais na output para sa isang tagubilin, at hinahayaang hulaan nito ang pattern ng ninanais na output. Depende sa dami ng ibinigay na halimbawa, maaari tayong gumamit ng zero-shot prompting, one-shot prompting, few-shot prompting, at iba pa.

Binubuo na ngayon ang prompt ng tatlong bahagi:

- Paglalarawan ng gawain
- Ilang halimbawa ng ninanais na output
- Simula ng isang bagong halimbawa (na nagiging di-tahasang paglalarawan ng gawain)

| Uri ng Pagkatuto | Prompt (Input)                                                                                                                                        | Pagkumpleto (Output)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | “Sumisikat ang Araw.” Isalin sa Espanyol                                                                                                            | “El Sol está brillando.”    |
| One-shot      | “Sumisikat ang Araw” => “El Sol está brillando.” <br> “Malamig at mahangin na araw” =>                                                                 | “Es un día frío y ventoso.” |
| Few-shot      | Tumakbo ang manlalaro sa mga base => Baseball <br/> Tumira ng ace ang manlalaro => Tennis <br/> Tumira ng six ang manlalaro => Cricket <br/> Nag-slam dunk ang manlalaro => | Basketball                  |
|               |                                                                                                                                                       |                             |

Pansinin na kinailangan nating magbigay ng tahasang tagubilin na (“Isalin sa Espanyol”) sa zero-shot prompting, pero nahihinuha ito sa halimbawa ng one-shot prompting. Ipinapakita ng halimbawa ng few-shot kung paanong nakatutulong ang pagdaragdag ng mga halimbawa sa mga modelo na makagawa ng mas tumpak na hinuha nang walang idinadagdag na tagubilin.

### Mga Prompt Cue

Ang isa pang teknik sa paggamit ng pangunahing nilalaman ay ang pagbibigay ng _mga cue_ sa halip na mga halimbawa. Sa kasong ito, bahagya nating itinutulak ang modelo sa tamang direksiyon sa pamamagitan ng _pagsisimula rito_ gamit ang snippet na nagpapakita ng gustong format ng tugon. Pagkatapos, “sinusundan ng modelo ang pahiwatig” at ipinagpapatuloy iyon sa kaparehong paraan.

| Bilang ng mga Cue | Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Pagkumpleto (Output)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Ang Jupiter ang ikalimang planeta mula sa Araw at pinakamalaki sa Sistemang Solar. Isa itong higanteng gas na may bigat na isang-libong bahagi ng Araw, ngunit dalawa’t kalahating ulit ng pinagsamang bigat ng lahat ng iba pang planeta sa Sistemang Solar. Isa ang Jupiter sa pinakamaliwanag na bagay na nakikita ng mata sa kalangitan sa gabi, at kilala na ito ng mga sinaunang kabihasnan bago pa nagkaroon ng nakatalang kasaysayan. <br/>**Ibuod Ito**                                       | Ang Jupiter ang pinakamalaking planeta sa ating Sistemang Solar at ikalima mula sa Araw. Isa itong higanteng gas na may bigat na 1/1000 bahagi ng bigat ng Araw, ngunit mas mabigat ito kaysa sa lahat ng iba pang planeta kapag pinagsama. Matagal nang kilala ng mga sinaunang kabihasnan ang Jupiter, at madali itong makita sa kalangitan sa gabi.. |
| 1              | Ang Jupiter ang ikalimang planeta mula sa Araw at pinakamalaki sa Sistemang Solar. Isa itong higanteng gas na may bigat na isang-libong bahagi ng Araw, ngunit dalawa’t kalahating ulit ng pinagsamang bigat ng lahat ng iba pang planeta sa Sistemang Solar. Isa ang Jupiter sa pinakamaliwanag na bagay na nakikita ng mata sa kalangitan sa gabi, at kilala na ito ng mga sinaunang kabihasnan bago pa nagkaroon ng nakatalang kasaysayan. <br/>**Ibuod Ito** <br/> Ang natutuhan natin ay ang Jupiter | ang ikalimang planeta mula sa Araw at pinakamalaki sa Sistemang Solar. Isa itong higanteng gas na may bigat na isang-libong bahagi ng Araw, ngunit dalawa’t kalahating ulit ng pinagsamang bigat ng lahat ng iba pang planeta. Madali itong makita ng mata at kilala na ito mula pa noong sinaunang panahon.                        |
| 2              | Ang Jupiter ang ikalimang planeta mula sa Araw at pinakamalaki sa Sistemang Solar. Isa itong higanteng gas na may bigat na isang-libong bahagi ng Araw, ngunit dalawa’t kalahating ulit ng pinagsamang bigat ng lahat ng iba pang planeta sa Sistemang Solar. Isa ang Jupiter sa pinakamaliwanag na bagay na nakikita ng mata sa kalangitan sa gabi, at kilala na ito ng mga sinaunang kabihasnan bago pa nagkaroon ng nakatalang kasaysayan. <br/>**Ibuod Ito** <br/> Nangungunang 3 Katotohanang Natutuhan Natin:         | 1. Ang Jupiter ang ikalimang planeta mula sa Araw at pinakamalaki sa Sistemang Solar. <br/> 2. Isa itong higanteng gas na may bigat na isang-libong bahagi ng Araw...<br/> 3. Nakikita na ng mata ang Jupiter mula pa noong sinaunang panahon ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Mga Template ng Prompt

Ang template ng prompt ay isang _paunang itinakdang resipe para sa isang prompt_ na maaaring itago at gamitin muli kung kinakailangan upang makapagbigay ng mas pare-parehong karanasan ng user sa malawakang saklaw. Sa pinakasimpleng anyo nito, koleksiyon lamang ito ng mga halimbawa ng prompt gaya ng [isang ito mula sa OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) na nagbibigay kapwa ng mga interaktibong bahagi ng prompt (mga mensahe ng user at system) at ng format ng kahilingang pinapagana ng API — upang masuportahan ang muling paggamit.

Sa mas masalimuot na anyo nito, gaya ng [halimbawang ito mula sa LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) mayroon itong _mga placeholder_ na maaaring palitan ng datos mula sa iba’t ibang pinagmumulan (gaya ng input ng user, konteksto ng system, panlabas na pinagmumulan ng datos, atbp.) upang makabuo ng prompt nang dinamiko. Nagbibigay-daan ito sa atin na lumikha ng aklatan ng mga prompt na magagamit muli upang makapaghatid ng pare-parehong karanasan ng user **sa pamamagitan ng program** sa malawakang saklaw.

Sa huli, nakasalalay ang tunay na halaga ng mga template sa kakayahang lumikha at maglathala ng mga _aklatan ng prompt_ para sa mga partikular na larangan ng aplikasyon — kung saan ang template ng prompt ay _ino-optimize_ upang maipakita ang konteksto o mga halimbawang partikular sa aplikasyon, na siyang magpapahusay sa kaugnayan at katumpakan ng mga tugon para sa nilalayong pangkat ng user. Mahusay na halimbawa ng paraang ito ang [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) repository; nagtitipon ito ng aklatan ng mga prompt para sa larangan ng edukasyon at nagbibigay-diin sa mahahalagang layunin gaya ng pagpaplano ng aralin, pagdidisenyo ng kurikulum, pagtuturo sa mga mag-aaral, atbp.

## Karagdagang Nilalaman

Kung iisipin natin na ang pagbuo ng prompt ay may kasamang isang tagubilin para sa (gawain) at isang target na (pangunahing nilalaman), kung gayon _ang pangalawang nilalaman_ ay karagdagang kontekstong ibinibigay natin upang **maimpluwensiyahan ang output sa isang paraan**. Maaaring kabilang dito ang mga parameter ng pag-aayos, mga tagubilin sa pag-format, mga taxonomy ng paksa, at iba pa, na makatutulong sa modelo na _iangkop_ ang tugon nito upang umayon sa mga ninanais na layunin o inaasahan ng user.

Halimbawa: Kung mayroon tayong katalogo ng kurso na may malawak na metadata (gaya ng pangalan, paglalarawan, antas, mga tag ng metadata, tagapagturo, atbp.) para sa lahat ng kursong makukuha sa kurikulum:

- maaari tayong magtakda ng tagubiling “ibuod ang katalogo ng kurso para sa Taglagas 2023”
- maaari nating gamitin ang pangunahing nilalaman upang magbigay ng ilang halimbawa ng ninanais na output
- maaari nating gamitin ang pangalawang nilalaman upang tukuyin ang 5 pinakamahahalagang “tag” na nais nating pagtuunan

Maaari na ngayong magbigay ang modelo ng buod sa format na ipinakita ng ilang halimbawa — ngunit kung maraming tag ang isang resulta, maaari nitong unahin ang 5 tag na tinukoy sa pangalawang nilalaman.

---

<!--
LESSON TEMPLATE:
Dapat saklawin ng yunit na ito ang pangunahing konsepto #1.
Patibayin ang konsepto sa pamamagitan ng mga halimbawa at sanggunian.

KONSEPTO #3:
Mga Teknik sa Prompt Engineering.
Ano ang ilang pangunahing teknik sa Prompt Engineering?
Ilarawan ito sa pamamagitan ng ilang pagsasanay.
-->

## Mga Pinakamahusay na Kasanayan sa Pagbuo ng Prompt

Ngayong alam na natin kung paano maaaring _buoin_, maaari na nating pag-isipan kung paano _idisenyo_ ang mga ito upang maipakita ang pinakamahuhusay na kasanayan. Maiisip natin ito sa dalawang bahagi—ang pagkakaroon ng wastong _pananaw_ at paggamit ng mga wastong _teknik_.

### Pananaw sa Prompt Engineering

Proseso ng pagsubok at pagkakamali ang Prompt Engineering, kaya tandaan ang tatlong malawak na gabay na salik:

1. **Mahalaga ang Pag-unawa sa Domain.** Nakadepende ang katumpakan at kaugnayan ng tugon sa _domain_ kung saan ginagamit ang application o kung saan kumikilos ang user. Gamitin ang iyong intuwisyon at kadalubhasaan sa domain upang **iangkop pa ang mga teknik** nang higit pa. Halimbawa, tukuyin ang _mga katauhang partikular sa domain_ sa iyong mga system prompt, o gumamit ng _mga template na partikular sa domain_ sa iyong mga user prompt. Magbigay ng karagdagang nilalamang nagpapakita ng mga kontekstong partikular sa domain, o gumamit ng _mga pahiwatig at halimbawang partikular sa domain_ upang gabayan ang modelo tungo sa mga pamilyar na padron ng paggamit.

2. **Mahalaga ang Pag-unawa sa Modelo.** Alam nating likas na stochastic ang mga modelo. Ngunit maaari ring magkaiba ang mga implementasyon ng modelo batay sa dataset ng pagsasanay na ginagamit ng mga ito (kaalamang natutuhan bago ang pagsasanay), sa mga kakayahang iniaalok ng mga ito (hal., sa pamamagitan ng API o SDK) at sa uri ng nilalamang pinag-ibayuhan ang mga ito (hal., code, larawan, o teksto). Unawain ang mga kalakasan at limitasyon ng modelong ginagamit mo, at gamitin ang kaalamang iyon upang _bigyang-priyoridad ang mga gawain_ o bumuo ng _mga pasadyang template_ na iniangkop sa mga kakayahan ng modelo.

3. **Mahalaga ang Pag-uulit at Pagpapatunay.** Mabilis na umuunlad ang mga modelo, gayundin ang mga teknik sa Prompt Engineering. Bilang eksperto sa domain, maaaring mayroon kang ibang konteksto o pamantayan para sa _iyong_ partikular na aplikasyon na maaaring hindi naaangkop sa mas malawak na komunidad. Gamitin ang mga tool at teknik sa Prompt Engineering upang pasimulan ang pagbuo ng prompt, pagkatapos ay ulitin at patunayan ang mga resulta gamit ang sarili mong intuwisyon at kadalubhasaan sa domain. Itala ang iyong mga natutuhan at bumuo ng **batayang kaalaman** (hal., mga library ng prompt) na magagamit ng iba bilang bagong panimulang batayan para sa mas mabilis na mga pag-ulit sa hinaharap.

## Mga Pinakamahusay na Kasanayan

Tingnan naman natin ang mga karaniwang pinakamahusay na kasanayang inirerekomenda ng mga [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) at ng mga [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) practitioner.

| Ano                              | Bakit                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Suriin ang pinakabagong mga modelo.       | Malamang na mas mahusay ang mga feature at kalidad ng mga bagong henerasyon ng modelo, ngunit maaari ring mas mataas ang gastos ng mga ito. Suriin ang magiging epekto ng mga ito, saka magpasya kung lilipat.                                                                                |
| Paghiwalayin ang mga tagubilin at konteksto   | Tingnan kung ang iyong provider ng modelo ay/nagtatakda ng mga _delimiter_ upang mas malinaw na mapag-iba ang mga tagubilin, pangunahing nilalaman, at karagdagang nilalaman. Makakatulong ito sa mga modelo na magtalaga ng mga timbang sa mga token nang mas tumpak.                                                         |
| Maging tiyak at malinaw             | Magbigay ng mas maraming detalye tungkol sa nais na konteksto, resulta, haba, format, estilo, atbp. Mapagbubuti nito ang kalidad at pagkakapare-pareho ng mga tugon. Itala ang mga recipe sa mga template na magagamit muli.                                                          |
| Maglarawan nang mabuti at gumamit ng mga halimbawa      | Maaaring mas mahusay tumugon ang mga modelo sa paraang “ipakita at ipaliwanag.” Magsimula sa isang `zero-shot` paraan kung saan nagbibigay ka rito ng tagubilin (ngunit walang mga halimbawa) pagkatapos ay subukan `few-shot` bilang pagpino, sa pamamagitan ng pagbibigay ng ilang halimbawa ng nais na output. Gumamit ng mga paghahambing. |
| Gumamit ng mga pahiwatig upang pasimulan ang pagkumpleto | Itulak ito tungo sa nais na resulta sa pamamagitan ng pagbibigay rito ng ilang panimulang salita o parirala na magagamit nito bilang panimula sa tugon.                                                                                                               |
| Bigyang-diin Muli                       | May mga pagkakataong kailangan mong ulitin ang iyong sarili sa modelo. Magbigay ng mga tagubilin bago at pagkatapos ng pangunahing nilalaman, gumamit ng tagubilin at pahiwatig, at iba pa. Ulitin at patunayan upang malaman kung ano ang gumagana.                                                         |
| Mahalaga ang Pagkakasunod-sunod                     | Maaaring makaapekto sa output ang pagkakasunod-sunod ng impormasyong inilalahad mo sa modelo, kahit sa mga halimbawa sa pagkatuto, dahil sa pagkiling sa pinakabago. Subukan ang iba't ibang opsyon upang malaman kung alin ang pinakamahusay.                                                               |
| Bigyan ang modelo ng “lusutan”           | Bigyan ang modelo ng _fallback_ na tugon ng pagkumpleto na maibibigay nito kung hindi nito magawa ang gawain sa anumang dahilan. Maaari nitong mabawasan ang posibilidad na bumuo ang mga modelo ng mali o gawa-gawang tugon.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Tulad ng anumang pinakamahuhusay na kasanayan, tandaan na _maaaring mag-iba ang resulta_ depende sa modelo, gawain, at domain. Gamitin ang mga ito bilang panimulang hakbang, at ulitin ang proseso upang malaman kung ano ang pinakamainam para sa iyo. Patuloy na suriin muli ang proseso mo sa Prompt Engineering habang nagiging available ang mga bagong modelo at tool, at pagtuunan ng pansin ang kakayahang palawakin ang proseso at ang kalidad ng tugon.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Takdang-Aralin

Binabati ka namin! Natapos mo na ang aralin! Oras na upang subukan ang ilan sa mga konsepto at teknik na ito gamit ang mga totoong halimbawa!

Para sa ating takdang-aralin, gagamit tayo ng Jupyter Notebook na may mga pagsasanay na maaari mong kumpletuhin nang interaktibo. Maaari mo ring dagdagan ang Notebook ng sarili mong mga Markdown at Code cell upang magsiyasat ng mga ideya at teknik.

### Upang makapagsimula, i-fork ang repo, at pagkatapos ay

- (Inirerekomenda) Ilunsad ang GitHub Codespaces
- (Bilang kahalili) I-clone ang repo sa iyong lokal na device at gamitin ito kasama ng Docker Desktop
- (Bilang kahalili) Buksan ang Notebook gamit ang gusto mong kapaligiran para sa pagpapatakbo ng Notebook.

### Susunod, i-configure ang iyong mga variable ng kapaligiran

- Kopyahin ang `.env.copy` file sa root ng repo papunta sa `.env` at punan ang `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` at `AZURE_OPENAI_DEPLOYMENT` mga value. Bumalik sa seksyong [Learning Sandbox](#learning-sandbox) upang malaman kung paano.

### Susunod, buksan ang Jupyter Notebook

- Piliin ang runtime kernel. Kung gagamitin ang opsyon 1 o 2, piliin ang **Python (kursong GenAI)**, Python 3.14.11 kernel na ibinigay ng dev container.

Handa ka nang patakbuhin ang mga pagsasanay. Tandaan na walang mga _tama at maling_ sagot dito—pagsisiyasat lamang ng mga opsyon sa pamamagitan ng pagsubok at pagkakamali, at pagbuo ng intuwisyon tungkol sa kung ano ang gumagana para sa isang partikular na modelo at domain ng aplikasyon.

_Dahil dito, walang mga segment na Code Solution sa araling ito. Sa halip, magkakaroon ang Notebook ng mga Markdown cell na pinamagatang “My Solution:” na nagpapakita ng isang halimbawang output bilang sanggunian._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Pagsusuri ng Kaalaman

Alin sa mga sumusunod ang magandang prompt na sumusunod sa ilang makatwirang pinakamahuhusay na kasanayan?

1. Ipakita sa akin ang larawan ng pulang kotse
2. Ipakita sa akin ang larawan ng pulang kotseng Volvo XC90 na nakaparada sa tabi ng bangin habang lumulubog ang araw
3. Ipakita sa akin ang larawan ng pulang kotseng Volvo XC90

A: 2, ito ang pinakamagandang prompt dahil nagbibigay ito ng mga detalye tungkol sa “ano” at naglalahad ng mga espesipikong impormasyon (hindi basta anumang kotse kundi isang partikular na tatak at modelo) at inilalarawan din nito ang pangkalahatang tagpo. Kasunod na pinakamainam ang 3 dahil marami rin itong paglalarawan.

## 🚀 Hamon

Tingnan kung magagamit mo ang teknik na “pahiwatig” sa prompt na ito: Kumpletuhin ang pangungusap na “Ipakita sa akin ang larawan ng pulang kotseng Volvo at ”. Ano ang isasagot nito, at paano mo ito pagbubutihin?

## Magaling! Ipagpatuloy ang Pag-aaral

Gusto mo bang matuto pa tungkol sa iba't ibang konsepto ng Prompt Engineering? Pumunta sa [pahina ng pagpapatuloy ng pag-aaral](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) upang makahanap ng iba pang magagandang sanggunian tungkol sa paksang ito.

Pumunta sa Aralin 5 kung saan tatalakayin natin ang [mga advanced na teknik sa pagbuo ng prompt](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->