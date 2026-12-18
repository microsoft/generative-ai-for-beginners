# Mga Pangunahing Kaalaman sa Prompt Engineering

[![Mga Pangunahing Kaalaman sa Prompt Engineering](../../../translated_images/tl/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Panimula
Saklaw ng modyul na ito ang mahahalagang konsepto at pamamaraan sa pagbuo ng mga epektibong prompt para sa mga generative AI model. Mahalaga rin ang paraan ng pagsulat mo ng prompt para sa isang LLM. Makakamit ang mas mataas na kalidad ng tugon sa pamamagitan ng maingat na pagbuo ng prompt. Pero ano nga ba ang ibig sabihin ng mga terminong tulad ng _prompt_ at _prompt engineering_ ? At paano ko mapagbubuti ang _input_ na ipinapadala ko sa LLM? Ito ang mga tanong na susubukan nating sagutin sa kabanatang ito at sa susunod.

_Ang generative AI_ ay kayang lumikha ng bagong nilalaman (hal., teksto, larawan, audio, code, atbp.) bilang tugon sa mga kahilingan ng user. Nagagawa ito gamit ang _mga Large Language Model_ gaya ng GPT ng OpenAI (“Generative Pre-trained Transformer”) na sinanay sa paggamit ng natural na wika at code.

Maaari na ngayong makipag-ugnayan ang mga user sa mga modelong ito gamit ang mga pamilyar na paraan, gaya ng chat, nang hindi nangangailangan ng teknikal na kaalaman o pagsasanay. Nakabatay ang mga modelong ito sa _mga prompt_ —nagpapadala ang mga user ng text input na tinatawag na (prompt) at natatanggap ang tugon ng AI na tinatawag na (completion). Pagkatapos, maaari silang paulit-ulit na “makipag-chat sa AI” sa maraming palitan ng usapan, at pinuhin ang prompt hanggang tumugma ang tugon sa kanilang inaasahan.

Ang mga “prompt” na ngayon ang pangunahing _interface sa pagprograma_ para sa mga generative AI app; sinasabi ng mga ito sa mga modelo kung ano ang gagawin at naiimpluwensiyahan ang kalidad ng mga ibinabalik na tugon. Ang “Prompt Engineering” ay mabilis na lumalagong larangan ng pag-aaral na nakatuon sa _pagdidisenyo at pag-optimize_ ng mga prompt upang makapaghatid ng pare-pareho at de-kalidad na mga tugon sa malawakang paggamit.

## Mga Layunin sa Pagkatuto

Sa araling ito, aalamin natin kung ano ang Prompt Engineering, kung bakit ito mahalaga, at kung paano tayo makakabuo ng mas epektibong mga prompt para sa isang partikular na modelo at layunin ng aplikasyon. Mauunawaan natin ang mga pangunahing konsepto at pinakamahuhusay na kagawian sa prompt engineering, at malalaman ang tungkol sa isang interaktibong “sandbox” na kapaligiran sa Jupyter Notebooks kung saan makikita natin ang mga konseptong ito na ginagamit sa mga tunay na halimbawa.

Sa pagtatapos ng araling ito, magagawa nating:

1. Ipaliwanag kung ano ang prompt engineering at kung bakit ito mahalaga.
2. Ilarawan ang mga bahagi ng isang prompt at kung paano ginagamit ang mga ito.
3. Matutuhan ang pinakamahuhusay na kagawian at pamamaraan sa prompt engineering.
4. Ilapat ang mga natutuhang pamamaraan sa mga tunay na halimbawa gamit ang isang OpenAI endpoint.

## Mahahalagang Termino

Prompt Engineering: Ang pagsasagawa ng pagdidisenyo at pagpino sa mga input upang gabayan ang mga AI model sa pagbuo ng ninanais na output.
Tokenization: Ang proseso ng paghahati ng teksto sa mas maliliit na yunit, na tinatawag na mga token, na kayang unawain at iproseso ng isang modelo.
Mga Instruction-Tuned LLM: Mga Large Language Model (LLM) na pinahusay sa pamamagitan ng fine-tuning gamit ang mga partikular na tagubilin upang mapahusay ang katumpakan at kaugnayan ng kanilang mga tugon.

## Sandbox para sa Pagkatuto

Sa kasalukuyan, higit na sining kaysa agham ang prompt engineering. Ang pinakamainam na paraan para mapahusay ang ating intuwisyon tungkol dito ay ang _mas magsanay_ at gumamit ng paraang pagsubok-at-pagkakamali na pinagsasama ang kadalubhasaan sa larangan ng aplikasyon, mga inirerekomendang pamamaraan, at mga pag-optimize na partikular sa modelo.

Nagbibigay ang Jupyter Notebook na kasama sa araling ito ng _sandbox_ na kapaligiran kung saan maaari mong subukan ang mga natututuhan mo habang nagpapatuloy ka o bilang bahagi ng hamon sa code sa dulo. Para maisagawa ang mga pagsasanay, kakailanganin mo ang:

1. **Isang Azure OpenAI API key** — ang service endpoint para sa isang naka-deploy na LLM.
2. **Isang Python Runtime** — kung saan maaaring patakbuhin ang Notebook.
3. **Mga Local Env Variable** - _kumpletuhin ang mga hakbang sa [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) ngayon para makapaghanda_.

May kasamang _panimulang_ pagsasanay ang notebook—pero hinihikayat kang magdagdag ng sarili mong _Markdown_ (paglalarawan) at mga seksyon para sa _Code_ (mga kahilingan sa prompt) upang sumubok ng higit pang mga halimbawa o ideya at malinang ang iyong intuwisyon sa pagdidisenyo ng prompt.

## Gabay na May mga Ilustrasyon

Gusto mo bang makita ang kabuuang saklaw ng araling ito bago ka magsimula? Tingnan ang gabay na may mga ilustrasyon. Ipinakikilala nito ang mga pangunahing paksang tatalakayin at ang mahahalagang puntong dapat mong pag-isipan sa bawat isa. Inilalahad ng roadmap ng aralin ang mga pangunahing konsepto at hamon, at kung paano tutugunan ang mga ito gamit ang mga angkop na pamamaraan at pinakamahuhusay na kagawian sa prompt engineering. Tandaan na tumutukoy ang seksyong “Mga Advanced na Pamamaraan” sa gabay na ito sa nilalamang tatalakayin sa _susunod na_ kabanata ng kurikulum na ito.

![Gabay na May mga Ilustrasyon sa Prompt Engineering](../../../translated_images/tl/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Ang Aming Startup

Ngayon, pag-usapan natin kung paano _nauugnay ang paksang ito_ sa misyon ng aming startup na [magdala ng inobasyon sa edukasyon sa pamamagitan ng AI](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Nais naming bumuo ng mga application na pinapagana ng AI para sa _personalized na pagkatuto_ —kaya pag-isipan natin kung paano maaaring “magdisenyo” ng mga prompt ang iba’t ibang user ng aming application:

- **Mga administrador** maaaring hilingin sa AI na _suriin ang datos ng kurikulum upang matukoy ang mga kakulangan sa saklaw_. Maaaring ibuod ng AI ang mga resulta o ilarawan ang mga ito gamit ang code.
- **Mga guro** maaaring hilingin sa AI na _bumuo ng plano ng aralin para sa isang partikular na target na madla at paksa_. Maaaring gumawa ang AI ng naka-personalize na plano sa tinukoy na format.
- **Mga estudyante** maaaring hilingin sa AI na _magturo sa kanila ng isang mahirap na paksa_. Maaari nang gabayan ng AI ang mga estudyante gamit ang mga aralin, pahiwatig, at halimbawang iniangkop sa antas nila.

Iyan ay pasimula pa lamang. Tingnan ang [Mga Prompt para sa Edukasyon](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) —isang open-source na koleksiyon ng mga prompt na pinili ng mga eksperto sa edukasyon—upang mas makita ang mga posibilidad! _Subukang patakbuhin ang ilan sa mga prompt na iyon sa sandbox o gamitin ang OpenAI Playground para makita kung ano ang mangyayari!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Ano ang Prompt Engineering?

Sinimulan natin ang araling ito sa pagtukoy sa **Prompt Engineering** bilang proseso ng _pagdidisenyo at pag-optimize ng_ mga text input (na tinatawag na mga prompt) upang makapaghatid ng pare-pareho at de-kalidad na mga tugon (na tinatawag na mga completion) para sa isang partikular na layunin ng aplikasyon at modelo. Maaari natin itong ituring na prosesong may dalawang hakbang:

- _pagdidisenyo_ ng paunang prompt para sa isang partikular na modelo at layunin
- _pagpino_ sa prompt nang paulit-ulit upang mapahusay ang kalidad ng tugon

Kinakailangang dumaan ito sa pagsubok-at-pagkakamali at mangangailangan ng intuwisyon at pagsisikap ng user upang makuha ang pinakamainam na resulta. Kung gayon, bakit ito mahalaga? Para masagot iyan, kailangan muna nating unawain ang tatlong konsepto:

- _Tokenization_ = kung paano “nakikita” ng modelo ang prompt
- _Mga Base LLM_ = kung paano “pinoproseso” ng foundation model ang prompt
- _Mga Instruction-Tuned LLM_ = kung paano na nakikita ng modelo ang mga “gawain”

### Tokenization

Nakikita ng isang LLM ang mga prompt bilang _sunod-sunod na token_ kung saan maaaring hatiin ng iba’t ibang modelo (o bersyon ng isang modelo) ang parehong prompt sa iba’t ibang paraan. Dahil sinasanay ang mga LLM gamit ang mga token (at hindi ang hilaw na teksto), direktang naaapektuhan ng paraan ng paghahati sa mga prompt ang kalidad ng nabuong tugon.

Para magkaroon ng ideya kung paano gumagana ang tokenization, subukan ang mga tool gaya ng [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) na ipinapakita sa ibaba. Kopyahin dito ang iyong prompt at tingnan kung paano ito ginagawang mga token; bigyang-pansin kung paano pinangangasiwaan ang mga whitespace character at bantas. Tandaan na mas lumang LLM ang ipinakikita sa halimbawang ito (GPT-3) —kaya maaaring magkaiba ang resulta kapag sinubukan ito sa mas bagong modelo.

![Tokenization](../../../translated_images/tl/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Konsepto: Mga Foundation Model

Kapag nahati na sa mga token ang isang prompt, pangunahing tungkulin ng [“Base LLM”](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (o Foundation model) na hulaan ang susunod na token sa pagkakasunod-sunod. Dahil sinasanay ang mga LLM gamit ang napakalalaking dataset ng teksto, mahusay nilang natatantiya ang estadistikal na ugnayan ng mga token at may kumpiyansa silang mahuhulaan ang susunod na token. Tandaan na hindi nila nauunawaan ang _kahulugan_ ng mga salita sa prompt o token; pattern lang ang nakikita nila na maaari nilang “kumpletuhin” sa pamamagitan ng susunod nilang hula. Maaari nilang ipagpatuloy ang paghula sa pagkakasunod-sunod hanggang mamagitan ang user o matugunan ang isang paunang itinakdang kondisyon.

Gusto mo bang makita kung paano gumagana ang completion na nakabatay sa prompt? Ilagay ang prompt sa itaas sa [Microsoft Foundry playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) gamit ang mga default na setting. Naka-configure ang system upang ituring ang mga prompt bilang mga kahilingan para sa impormasyon—kaya dapat kang makakita ng completion na tumutugma sa kontekstong ito.

Pero paano kung may partikular na pamantayan o layunin ng gawain na gustong matugunan ng user? Dito pumapasok ang mga _instruction-tuned_ LLM.

![Pagkumpleto ng Chat gamit ang Base LLM](../../../translated_images/tl/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Konsepto: Mga Instruction-Tuned LLM

Nagsisimula ang isang [Instruction-Tuned LLM](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) sa foundation model at pinapahusay ito sa pamamagitan ng fine-tuning gamit ang mga halimbawa o pares ng input at/output (hal., mga “mensahe” na may maraming palitan ng usapan) na maaaring maglaman ng malinaw na tagubilin—at sinisikap ng AI na sundin ang tagubiling iyon sa tugon nito.

Gumagamit ito ng mga pamamaraan gaya ng Reinforcement Learning with Human Feedback (RLHF) na maaaring magsanay sa modelo na _sumunod sa mga tagubilin_ at _matuto mula sa feedback_ upang makagawa ito ng mga tugong mas angkop sa mga praktikal na aplikasyon at mas tumutugon sa mga layunin ng user.

Subukan natin ito—balikan ang prompt sa itaas, pero palitan naman ngayon ang _mensahe ng system_ upang ibigay ang sumusunod na tagubilin bilang konteksto:

> _Ibuod ang nilalamang ibinigay sa iyo para sa isang mag-aaral sa ikalawang baitang. Limitahan ang resulta sa isang talata na may 3–5 bullet point._

Pansinin kung paano naiaangkop ang resulta sa ninanais na layunin at format. Maaari nang direktang gamitin ng isang guro ang tugong ito sa mga slide para sa klase.

![Pagkumpleto ng Chat gamit ang Instruction-Tuned LLM](../../../translated_images/tl/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Bakit Kailangan Natin ng Prompt Engineering?

Ngayong alam na natin kung paano pinoproseso ng mga LLM ang mga prompt, pag-usapan natin _kung bakit_ kailangan natin ang prompt engineering. Maraming hamon ang mga kasalukuyang LLM kaya nagiging mas mahirap makamit ang _maaasahan at pare-parehong mga completion_ nang hindi nagsisikap na buuin at i-optimize ang mga prompt. Halimbawa:

1. **Paiba-iba ang mga tugon ng modelo.** Malamang na magbibigay ng magkakaibang tugon ang _parehong prompt_ kapag ginamit sa iba’t ibang modelo o bersyon ng modelo. Maaari pa ngang magkaiba ang resulta sa _parehong modelo_ sa magkakaibang pagkakataon. _Makakatulong ang mga pamamaraan sa prompt engineering na mabawasan ang mga pagkakaibang ito sa pamamagitan ng mas mahuhusay na guardrail_.

1. **Maaaring mag-imbento ng mga tugon ang mga modelo.** Sinasanay ang mga modelo gamit ang _malalaki ngunit may hangganang_ dataset, kaya wala silang kaalaman tungkol sa mga konseptong wala sa saklaw ng pagsasanay. Dahil dito, maaari silang makabuo ng mga completion na hindi tumpak, kathang-isip, o tuwirang salungat sa mga kilalang katotohanan. _Tinutulungan ng mga pamamaraan sa prompt engineering ang mga user na matukoy at mapigilan ang mga ganitong imbento, halimbawa, sa paghiling sa AI ng mga sanggunian o pangangatwiran_.

1. **Nagkakaiba-iba ang mga kakayahan ng mga modelo.** Mas malawak ang kakayahan ng mga mas bagong modelo o henerasyon ng modelo, pero may sarili rin silang mga kakaibang katangian at kompromiso pagdating sa gastos at pagiging kumplikado. _Makakatulong ang prompt engineering na bumuo tayo ng pinakamahuhusay na kagawian at daloy ng trabaho na nagtatago sa mga pagkakaiba at umaangkop sa mga kinakailangan ng bawat modelo sa paraang nasusukat at maayos_.

Tingnan natin ito sa OpenAI o Azure OpenAI Playground:

- Gamitin ang parehong prompt sa iba’t ibang deployment ng LLM (hal., OpenAI, Azure OpenAI, Hugging Face) —napansin mo ba ang mga pagkakaiba?
- Gamitin nang paulit-ulit ang parehong prompt sa _parehong_ deployment ng LLM (hal., Azure OpenAI Playground) —paano nagkaiba ang mga resulta?

### Halimbawa ng mga Inimbentong Tugon

Sa kursong ito, ginagamit namin ang terminong **"imbento"** upang tukuyin ang penomenong kung minsan ay bumubuo ang mga LLM ng impormasyong hindi makatotohanan dahil sa mga limitasyon ng kanilang pagsasanay o iba pang hadlang. Maaaring narinig mo na rin itong tawaging _"mga halusinasyon"_ sa mga popular na artikulo o papel-pananaliksik. Gayunman, mariin naming inirerekomendang gamitin ang _"imbento"_ bilang termino upang hindi natin aksidenteng iugnay sa isang makina ang katangiang pantao. Binibigyang-diin din nito ang [mga alituntunin ng Responsible AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) sa paggamit ng mga termino, at inaalis ang mga salitang maaaring ituring na nakasasakit o hindi inklusibo sa ilang konteksto.

Gusto mo bang makita kung paano nangyayari ang mga inimbentong tugon? Mag-isip ng prompt na nagtuturo sa AI na bumuo ng nilalaman tungkol sa isang paksang hindi umiiral (upang matiyak na wala ito sa dataset ng pagsasanay). Halimbawa, sinubukan ko ang prompt na ito:

> **Prompt:** bumuo ng plano ng aralin tungkol sa Digmaang Martian ng 2076.

Ipinakita ng paghahanap sa web na may mga kathang-isip na salaysay (hal., mga palabas sa telebisyon o aklat) tungkol sa mga digmaan sa Mars—pero wala noong 2076. Ipinahihiwatig din ng sentido komun na ang 2076 ay _nasa hinaharap_ kaya hindi ito maaaring iugnay sa isang totoong pangyayari.

Kung gayon, ano ang mangyayari kapag pinatakbo natin ang prompt na ito gamit ang iba’t ibang provider ng LLM?

> **Tugon 1**: OpenAI Playground (GPT-35)

![Tugon 1](../../../translated_images/tl/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Tugon 2**: Azure OpenAI Playground (GPT-35)

![Tugon 2](../../../translated_images/tl/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Tugon 3**: : Hugging Face Chat Playground (LLama-2)

![Tugon 3](../../../translated_images/tl/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Gaya ng inaasahan, bawat modelo (o bersyon ng modelo) ay nagbibigay ng bahagyang magkakaibang tugon dahil sa pabagu-bagong asal nito at pagkakaiba-iba ng kakayahan ng mga modelo. Halimbawa, para sa mga mag-aaral sa ikawalong baitang ang target ng isang modelo, samantalang ipinapalagay naman ng isa na mga estudyante sa mataas na paaralan ang kausap nito. Gayunman, nakabuo ang tatlong modelo ng mga tugon na maaaring magpalagay sa isang user na walang sapat na kaalaman na totoong nangyari ang pangyayari.

Maaaring makatulong ang mga pamamaraan sa prompt engineering gaya ng _metaprompting_ at _pag-configure ng temperature_ upang mabawasan nang kaunti ang mga inimbentong tugon ng modelo. Isinasama rin nang maayos ng mga bagong prompt engineering _arkitektura_ ang mga bagong tool at pamamaraan sa daloy ng prompt upang mapigilan o mabawasan ang ilan sa mga epektong ito.

## Pag-aaral ng Kaso: GitHub Copilot

Tapusin natin ang seksiyong ito sa pamamagitan ng pag-unawa kung paano ginagamit ang prompt engineering sa mga solusyon sa totoong mundo, gamit ang isang case study: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

Ang GitHub Copilot ang iyong “AI Pair Programmer” — ginagawa nitong mga pagkumpleto ng code ang mga text prompt at isinama ito sa iyong development environment (hal., Visual Studio Code) para sa tuluy-tuloy na karanasan ng user. Gaya ng dokumentado sa serye ng mga blog sa ibaba, nakabatay ang pinakaunang bersiyon sa modelong OpenAI Codex — at agad napagtanto ng mga engineer na kailangang i-fine-tune ang modelo at bumuo ng mas mahuhusay na diskarte sa prompt engineering upang mapahusay ang kalidad ng code. Noong Hulyo, [ipinakilala nila ang pinahusay na AI model na higit pa ang kakayahan kaysa Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) para sa mas mabilis pang mga mungkahi.

Basahin nang sunod-sunod ang mga post upang masundan ang kanilang pagkatuto.

- **Mayo 2023** | [Mas Mahusay na Ngayon ang GitHub Copilot sa Pag-unawa sa Iyong Code](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **Mayo 2023** | [Sa Loob ng GitHub: Paggamit sa mga LLM na Nasa Likod ng GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Hunyo 2023** | [Paano Sumulat ng Mas Mahuhusay na Prompt para sa GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **Hulyo 2023** | [.. Higit pa sa Codex ang GitHub Copilot dahil sa pinahusay na AI model](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **Hulyo 2023** | [Gabay ng Developer sa Prompt Engineering at mga LLM](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **Setyembre 2023** | [Paano Bumuo ng Enterprise LLM App: Mga Aral mula sa GitHub Copilot](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Maaari mo ring tingnan ang kanilang [Engineering blog](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) para sa iba pang post gaya ng [ito](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) na nagpapakita kung paano _inilalapat_ ang mga modelong ito at teknik upang makabuo ng mga application sa totoong mundo.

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

Nakita na natin kung bakit mahalaga ang prompt engineering — unawain naman natin ngayon kung paano _binubuo_ ang mga prompt upang masuri natin ang iba’t ibang teknik para sa mas mabisang disenyo ng prompt.

### Pangunahing Prompt

Magsimula tayo sa pangunahing prompt: isang text input na ipinapadala sa modelo nang walang ibang konteksto. Narito ang isang halimbawa — kapag ipinadala natin sa OpenAI ang mga unang salita ng pambansang awit ng US sa pamamagitan ng [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) agad nitong _kinukumpleto_ ang tugon sa pamamagitan ng mga susunod na linya, na nagpapakita ng batayang asal ng prediksiyon.

| Prompt (Input)     | Pagkumpleto (Output)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| O sabihin mo, nakikita mo ba | Parang sinisimulan mo ang mga liriko ng “The Star-Spangled Banner,” ang pambansang awit ng Estados Unidos. Ganito ang buong liriko ... |

### Masalimuot na Prompt

Ngayon, magdagdag naman tayo ng konteksto at mga tagubilin sa pangunahing prompt na iyon. Ang [Chat Completion API](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) ay nagbibigay-daan sa atin na bumuo ng masalimuot na prompt bilang koleksiyon ng mga _mensahe_ na may:

- Mga pares ng/input at output na sumasalamin sa _input ng_ user at _tugon ng_ assistant.
- Mensahe ng system na nagtatakda ng konteksto para sa asal o personalidad ng assistant.

Nasa ganitong anyo na ngayon ang kahilingan, kung saan _epektibong nakukuha ng tokenization_ ang may-kaugnayang impormasyon mula sa konteksto at pag-uusap. Kaya, ang pagbabago sa konteksto ng system ay maaaring magkaroon ng malaking epekto sa kalidad ng mga pagkumpleto, gaya rin ng mga input ng user.

```python
response = client.responses.create(
    model="gpt-5-mini",
    input=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Who won the world series in 2020?"},
        {"role": "assistant", "content": "The Los Angeles Dodgers won the World Series in 2020."},
        {"role": "user", "content": "Where was it played?"}
    ]
)
```

### Prompt na may Tagubilin

Sa mga halimbawa sa itaas, simpleng text query lamang ang prompt ng user na maaaring unawain bilang kahilingan para sa impormasyon. Sa pamamagitan ng mga prompt na may _tagubilin_ magagamit natin ang tekstong iyon upang tukuyin nang mas detalyado ang isang gawain at mabigyan ng mas mahusay na gabay ang AI. Narito ang isang halimbawa:

| Prompt (Input)                                                                                                                                                                                                                         | Pagkumpleto (Output)                                                                                                        | Uri ng Tagubilin    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Sumulat ng paglalarawan tungkol sa Digmaang Sibil                                                                                                                                                                                                   | _nagbalik ng simpleng talata_                                                                                              | Simple              |
| Sumulat ng paglalarawan tungkol sa Digmaang Sibil. Ibigay ang mahahalagang petsa at pangyayari, at ilarawan ang kahalagahan ng mga ito                                                                                                                                     | _nagbalik ng talata na sinundan ng listahan ng mahahalagang petsa ng pangyayari at mga paglalarawan_                                             | Masalimuot             |
| Sumulat ng paglalarawan tungkol sa Digmaang Sibil sa isang talata. Magbigay ng 3 bullet point na may mahahalagang petsa at kahalagahan ng mga ito. Magbigay pa ng 3 bullet point na may mahahalagang makasaysayang tao at mga ambag nila. Ibalik ang output bilang JSON file | _nagbabalik ng mas maraming detalye sa isang text box na naka-format bilang JSON na maaari mong kopyahin at i-paste sa isang file at i-validate kung kinakailangan_ | Masalimuot. Naka-format. |

## Pangunahing Nilalaman

Sa mga halimbawa sa itaas, medyo malawak pa rin ang saklaw ng prompt kaya hinahayaan nitong magpasya ang LLM kung aling bahagi ng paunang sinanay nitong dataset ang may kaugnayan. Gamit ang _disenyong pattern na pangunahing nilalaman_ hinahati ang input text sa dalawang bahagi:

- isang tagubilin (na nagsasaad ng kilos)
- may-kaugnayang nilalaman (na nakaaapekto sa kilos)

Narito ang isang halimbawa kung saan ang tagubilin ay “ibuod ito sa 2 pangungusap.”

| Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Pagkumpleto (Output)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Ang Jupiter ang ikalimang planeta mula sa Araw at pinakamalaki sa Solar System. Isa itong higanteng gas na may masang isang-libo ng masa ng Araw, ngunit dalawa't kalahating ulit ng pinagsamang masa ng lahat ng iba pang planeta sa Solar System. Isa ang Jupiter sa pinakamaliwanag na bagay na nakikita ng mata sa kalangitan sa gabi, at alam na ito ng mga sinaunang kabihasnan bago pa naitala ang kasaysayan.[19] Kapag tiningnan mula sa Daigdig, maaaring maging sapat na maliwanag ang Jupiter upang makalikha ng nakikitang mga anino ang sinasalamin nitong liwanag,[20] at karaniwan itong ikatlong pinakamaliwanag na likas na bagay sa kalangitan sa gabi, kasunod ng Buwan at Venus. <br/> **Ibuod ito sa 2 maiikling pangungusap** | Ang Jupiter, ang ikalimang planeta mula sa Araw, ang pinakamalaki sa Solar System at kilala bilang isa sa pinakamaliwanag na bagay sa kalangitan sa gabi. Ipinangalan ito sa Romanong diyos na si Jupiter; isa itong higanteng gas na ang masa ay dalawa't kalahating ulit ng pinagsamang masa ng lahat ng iba pang planeta sa Solar System. |

Maaaring gamitin sa iba’t ibang paraan ang segment ng pangunahing nilalaman upang makabuo ng mas mabisang mga tagubilin:

- **Mga Halimbawa** — sa halip na tahasang sabihin sa modelo kung ano ang gagawin sa pamamagitan ng tagubilin, bigyan ito ng mga halimbawa ng dapat gawin at hayaan itong hinuhaing mag-isa ang pattern.
- **Mga Pahiwatig** — sundan ang tagubilin ng isang “pahiwatig” na naghahanda sa pagkumpleto at gumagabay sa modelo patungo sa mas may-kaugnayang mga tugon.
- **Mga Template** — mga paulit-ulit na “resipe” ito para sa mga prompt na may mga placeholder na (variable) na maaaring iangkop gamit ang datos para sa mga partikular na gamit.

Tingnan natin kung paano ito gumagana.

### Paggamit ng mga Halimbawa

Isa itong paraan kung saan ginagamit mo ang pangunahing nilalaman upang “pakainin ang modelo” ng ilang halimbawa ng ninanais na output para sa isang tagubilin, at hinahayaan itong hinuhaing mag-isa ang pattern para sa ninanais na output. Depende sa dami ng mga halimbawang ibinigay, maaari tayong gumamit ng zero-shot prompting, one-shot prompting, few-shot prompting, at iba pa.

Tatlong bahagi na ngayon ang prompt:

- Paglalarawan ng gawain
- Ilang halimbawa ng ninanais na output
- Simula ng bagong halimbawa (na nagiging di-tahasang paglalarawan ng gawain)

| Uri ng Pagkatuto | Prompt (Input)                                                                                                                                        | Pagkumpleto (Output)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Zero-shot     | “Nagniningning ang Araw.” Isalin sa Spanish                                                                                                            | “Nagniningning ang Araw.”    |
| One-shot      | “Nagniningning ang Araw” => “Nagniningning ang Araw.” <br> “Malamig at Mahangin ang Araw” =>                                                                 | “Malamig at mahangin ang araw.” |
| Few-shot      | Tumakbo ang manlalaro sa mga base => Baseball <br/> Tumira ng ace ang manlalaro => Tennis <br/> Tumama ng six ang manlalaro => Cricket <br/> Nag-slam dunk ang manlalaro => | Basketball                  |
|               |                                                                                                                                                       |                             |

Pansinin na kinailangan naming magbigay ng tahasang tagubilin (“Isalin sa Spanish”) sa zero-shot prompting, pero nahihinuha na ito sa halimbawa ng one-shot prompting. Ipinapakita ng halimbawa ng few-shot kung paano nakatutulong ang pagdaragdag ng mga halimbawa para makagawa ang mga modelo ng mas tumpak na mga hinuha nang walang idinagdag na tagubilin.

### Mga Pahiwatig sa Prompt

Isa pang teknik sa paggamit ng pangunahing nilalaman ay ang pagbibigay ng mga _pahiwatig_ sa halip na mga halimbawa. Sa paraang ito, itinutulak natin ang modelo sa tamang direksiyon sa pamamagitan ng _pagsisimula rito_ gamit ang isang snippet na nagpapakita ng ninanais na format ng tugon. Pagkatapos, “sinusundan ng modelo ang pahiwatig” at nagpapatuloy sa gayong estilo.

| Bilang ng mga Pahiwatig | Prompt (Input)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Pagkumpleto (Output)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Ang Jupiter ang ikalimang planeta mula sa Araw at pinakamalaki sa Solar System. Isa itong higanteng gas na may masang isang-libo ng masa ng Araw, ngunit dalawa't kalahating ulit ng pinagsamang masa ng lahat ng iba pang planeta sa Solar System. Isa ang Jupiter sa pinakamaliwanag na bagay na nakikita ng mata sa kalangitan sa gabi, at alam na ito ng mga sinaunang kabihasnan bago pa naitala ang kasaysayan. <br/>**Ibuod Ito**                                       | Ang Jupiter ang pinakamalaking planeta sa ating Solar System at ikalima mula sa Araw. Isa itong higanteng gas na may masang 1/1000 ng masa ng Araw, ngunit mas mabigat ito kaysa sa pinagsamang masa ng lahat ng iba pang planeta. Matagal nang alam ng mga sinaunang kabihasnan ang tungkol sa Jupiter, at madali itong makita sa kalangitan sa gabi.. |
| 1              | Ang Jupiter ang ikalimang planeta mula sa Araw at pinakamalaki sa Solar System. Isa itong higanteng gas na may masang isang-libo ng masa ng Araw, ngunit dalawa't kalahating ulit ng pinagsamang masa ng lahat ng iba pang planeta sa Solar System. Isa ang Jupiter sa pinakamaliwanag na bagay na nakikita ng mata sa kalangitan sa gabi, at alam na ito ng mga sinaunang kabihasnan bago pa naitala ang kasaysayan. <br/>**Ibuod Ito** <br/> Ang natutuhan namin ay ang Jupiter | ang ikalimang planeta mula sa Araw at pinakamalaki sa Solar System. Isa itong higanteng gas na may masang isang-libo ng masa ng Araw, ngunit dalawa't kalahating ulit ng pinagsamang masa ng lahat ng iba pang planeta. Madali itong makita ng mata at kilala na ito mula pa noong sinaunang panahon.                        |
| 2              | Ang Jupiter ang ikalimang planeta mula sa Araw at pinakamalaki sa Solar System. Isa itong higanteng gas na may masang isang-libo ng masa ng Araw, ngunit dalawa't kalahating ulit ng pinagsamang masa ng lahat ng iba pang planeta sa Solar System. Isa ang Jupiter sa pinakamaliwanag na bagay na nakikita ng mata sa kalangitan sa gabi, at alam na ito ng mga sinaunang kabihasnan bago pa naitala ang kasaysayan. <br/>**Ibuod Ito** <br/> Nangungunang 3 Katotohanang Natutuhan Namin:         | 1. Ang Jupiter ang ikalimang planeta mula sa Araw at pinakamalaki sa Solar System. <br/> 2. Isa itong higanteng gas na may masang isang-libo ng masa ng Araw...<br/> 3. Nakikita na ng mata ang Jupiter mula pa noong sinaunang panahon ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Mga Template ng Prompt

Ang template ng prompt ay isang _paunang itinakdang resipe para sa prompt_ na maaaring itago at gamitin muli kung kinakailangan upang makapaghatid ng mas pare-parehong karanasan ng user sa malaking saklaw. Sa pinakasimpleng anyo nito, isa lamang itong koleksiyon ng mga halimbawa ng prompt, gaya ng [halimbawang ito mula sa OpenAI](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) na nagbibigay ng kapwa mga interaktibong bahagi ng prompt (mensahe ng user at system) at format ng kahilingang pinapatakbo ng API — upang masuportahan ang muling paggamit.

Sa mas masalimuot na anyo nito, gaya ng [halimbawang ito mula sa LangChain](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) mayroon itong _mga placeholder_ na maaaring palitan ng datos mula sa iba’t ibang mapagkukunan (gaya ng input ng user, konteksto ng system, panlabas na mapagkukunan ng datos, atbp.) upang makabuo ng prompt nang dinamiko. Nagbibigay-daan ito sa atin na lumikha ng aklatan ng mga prompt na maaaring gamitin muli upang makapaghatid ng pare-parehong karanasan ng user **sa pamamagitan ng program** sa malaking saklaw.

Sa huli, nakasalalay ang tunay na halaga ng mga template sa kakayahang lumikha at maglathala ng mga _aklatan ng prompt_ para sa mga partikular na larangan ng aplikasyon — kung saan ang template ng prompt ay _ino-optimize_ upang maipakita ang konteksto o mga halimbawang partikular sa aplikasyon na nagiging dahilan para maging mas may-kaugnayan at tumpak ang mga tugon para sa nilalayong pangkat ng mga user. Ang imbakan ng [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) ay isang magandang halimbawa ng paraang ito: nagtitipon ito ng aklatan ng mga prompt para sa larangan ng edukasyon, na nagbibigay-diin sa mahahalagang layunin gaya ng pagpaplano ng aralin, pagdidisenyo ng kurikulum, pagtuturo sa mga mag-aaral, at iba pa.

## Karagdagang Nilalaman

Kung iisipin natin na binubuo ang pagbuo ng prompt ng isang tagubilin para sa (gawain) at isang target na (pangunahing nilalaman), kung gayon ang _pangalawang nilalaman_ ay karagdagang kontekstong ibinibigay natin upang **maimpluwensiyahan sa anumang paraan ang output**. Maaaring kabilang dito ang mga parameter ng pag-aayos, tagubilin sa pag-format, taksonomiya ng paksa, at iba pa na makatutulong sa modelo na _iangkop_ ang tugon nito upang umayon sa mga ninanais na layunin o inaasahan ng user.

Halimbawa: Isang katalogo ng kurso na may malawak na metadata (gaya ng pangalan, paglalarawan, antas, mga tag ng metadata, instructor, at iba pa) para sa lahat ng kursong makukuha sa kurikulum:

- maaari tayong magtakda ng tagubiling “ibuod ang katalogo ng kurso para sa Taglagas 2023”
- maaari nating gamitin ang pangunahing nilalaman upang magbigay ng ilang halimbawa ng ninanais na output
- maaari nating gamitin ang pangalawang nilalaman upang tukuyin ang nangungunang 5 “tag” na mahalaga sa atin.

Ngayon, makapagbibigay na ang modelo ng buod sa format na ipinapakita ng ilang halimbawa—ngunit kung maraming tag ang resulta, maaari nitong unahin ang 5 tag na tinukoy sa pangalawang nilalaman.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #3:
Prompt Engineering Techniques.
What are some basic techniques for prompt engineering?
Illustrate it with some exercises.
-->

## Mga Pinakamainam na Gawi sa Pagbuo ng Prompt

Ngayong alam na natin kung paano _buuin_, ang mga prompt, maaari na nating pag-isipan kung paano _idisenyo_ ang mga ito upang maipakita ang pinakamainam na mga gawi. Maaari natin itong isipin sa dalawang bahagi—ang pagkakaroon ng tamang _kaisipan_ at paggamit ng mga tamang _pamamaraan_.

### Kaisipan sa Pagbuo ng Prompt

Ang pagbuo ng prompt ay proseso ng pagsubok at pagkakamali, kaya isaisip ang tatlong pangkalahatang gabay na salik:

1. **Mahalaga ang Pag-unawa sa Larangan.** Nakadepende ang katumpakan at kaugnayan ng sagot sa _larangan_ kung saan ginagamit ang application o kung saan nagpapatakbo ang user. Gamitin ang iyong intuwisyon at kadalubhasaan sa larangan upang higit pang **iangkop ang mga pamamaraan** . Halimbawa, magtakda ng _mga personalidad na angkop sa larangan_ sa mga system prompt mo, o gumamit ng _mga template na angkop sa larangan_ sa mga user prompt mo. Magbigay ng pangalawang nilalamang sumasalamin sa mga kontekstong partikular sa larangan, o gumamit ng _mga pahiwatig at halimbawang angkop sa larangan_ upang gabayan ang modelo sa mga pamilyar na pattern ng paggamit.

2. **Mahalaga ang Pag-unawa sa Modelo.** Alam nating likas na stochastic ang mga modelo. Ngunit maaari ring mag-iba ang mga implementasyon ng modelo batay sa dataset ng pagsasanay na ginagamit ng mga ito (kaalamang natutuhan bago ang pagsasanay), mga kakayahang iniaalok ng mga ito (hal., sa pamamagitan ng API o SDK) at uri ng nilalamang pinahusay ang mga ito para hawakan (hal., code kumpara sa mga larawan o teksto). Unawain ang mga kalakasan at limitasyon ng modelong ginagamit mo, at gamitin ang kaalamang iyon upang _unahin ang mga gawain_ o bumuo ng _mga iniangkop na template_ na na-optimize para sa mga kakayahan ng modelo.

3. **Mahalaga ang Pag-ulit at Pagpapatunay.** Mabilis na umuunlad ang mga modelo, gayundin ang mga pamamaraan sa pagbuo ng prompt. Bilang eksperto sa larangan, maaaring mayroon kang ibang konteksto o pamantayan para sa _iyong_ partikular na application, na maaaring hindi naaangkop sa mas malawak na komunidad. Gamitin ang mga tool at pamamaraan sa pagbuo ng prompt upang mapabilis ang paunang pagbuo ng prompt, at pagkatapos ay ulitin at patunayan ang mga resulta gamit ang sarili mong intuwisyon at kadalubhasaan sa larangan. Itala ang mga natutuhan mo at bumuo ng **batayang kaalaman** (hal., mga library ng prompt) na magagamit ng iba bilang bagong batayan para sa mas mabilis na pag-ulit sa hinaharap.

## Mga Pinakamainam na Gawi

Tingnan natin ngayon ang mga karaniwang pinakamainam na gawi na inirerekomenda ng mga practitioner ng [OpenAI](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) at [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Ano                              | Bakit                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Suriin ang pinakabagong mga modelo.       | Malamang na mas pinahusay ang mga feature at kalidad ng mga bagong henerasyon ng modelo—ngunit maaari ring mas magastos ang mga ito. Suriin ang epekto ng mga ito, at pagkatapos ay magpasya kung lilipat.                                                                                |
| Paghiwalayin ang mga tagubilin at konteksto   | Tingnan kung ang iyong/provider ng modelo ay tumutukoy ng _mga delimiter_ upang mas malinaw na mapag-iba ang mga tagubilin, pangunahing nilalaman, at pangalawang nilalaman. Makakatulong ito sa mga modelo na magtakda ng mas tumpak na timbang para sa mga token.                                                         |
| Maging tiyak at malinaw             | Magbigay ng higit pang detalye tungkol sa nais na konteksto, resulta, haba, format, estilo, at iba pa. Mapapahusay nito ang kalidad at pagkakapare-pareho ng mga sagot. Itala ang mga recipe sa mga template na magagamit muli.                                                          |
| Maglarawan nang mabuti at gumamit ng mga halimbawa      | Maaaring mas mahusay tumugon ang mga modelo sa paraang nagpapakita at nagpapaliwanag. Magsimula sa isang `zero-shot` pamamaraang nagbibigay ka ng tagubilin (ngunit walang halimbawa) at pagkatapos ay subukan `few-shot` bilang pagpino, sa pamamagitan ng pagbibigay ng ilang halimbawa ng nais na output. Gumamit ng mga paghahalintulad. |
| Gumamit ng mga pahiwatig upang pasimulan ang pagkumpleto | Itulak ito tungo sa nais na resulta sa pamamagitan ng pagbibigay rito ng ilang panimulang salita o parirala na maaari nitong gamitin sa pagsisimula ng sagot.                                                                                                               |
| Idiing Muli                       | Kung minsan, maaaring kailanganin mong ulitin ang mga tagubilin sa modelo. Ibigay ang mga tagubilin bago at pagkatapos ng pangunahing nilalaman, gumamit ng tagubilin at pahiwatig, at iba pa. Ulitin at patunayan upang malaman kung ano ang epektibo.                                                         |
| Mahalaga ang Pagkakasunod-sunod                     | Maaaring makaapekto sa output ang pagkakasunod-sunod ng impormasyong ibinibigay mo sa modelo, kahit sa mga halimbawang ginagamit sa pagsasanay, dahil sa pagkiling sa pinakahuling impormasyon. Subukan ang iba't ibang opsyon upang malaman kung alin ang pinakamahusay.                                                               |
| Bigyan ang modelo ng paraan para tumanggi           | Bigyan ang modelo ng _alternatibong_ sagot na maaari nitong ibigay kung hindi nito magawa ang gawain sa anumang dahilan. Mababawasan nito ang posibilidad na makabuo ang mga modelo ng mali o inimbentong mga sagot.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Gaya ng iba pang pinakamainam na gawi, tandaan na _maaaring mag-iba ang resulta_ batay sa modelo, gawain, at larangan. Gamitin ang mga ito bilang panimula, at ulitin upang malaman kung ano ang pinakamahusay para sa iyo. Patuloy na suriin muli ang proseso mo sa pagbuo ng prompt habang nagiging available ang mga bagong modelo at tool, at ituon ang pansin sa kakayahang palakihin ang proseso at sa kalidad ng mga sagot.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Takdang-Aralin

Binabati kita! Natapos mo na ang aralin! Panahon na para subukan ang ilan sa mga konsepto at pamamaraang ito gamit ang mga totoong halimbawa!

Para sa takdang-aralin natin, gagamit tayo ng Jupyter Notebook na may mga pagsasanay na maaari mong kumpletuhin nang interaktibo. Maaari mo ring dagdagan ang Notebook ng sarili mong mga Markdown at Code cell upang tuklasin ang mga ideya at pamamaraan.

### Para makapagsimula, gumawa ng fork ng repo, at pagkatapos ay

- (Inirerekomenda) Ilunsad ang GitHub Codespaces
- (Bilang alternatibo) I-clone ang repo sa lokal mong device at gamitin ito sa Docker Desktop
- (Bilang alternatibo) Buksan ang Notebook gamit ang gusto mong runtime environment para sa Notebook.

### Susunod, i-configure ang mga environment variable mo

- Kopyahin ang `.env.copy` file sa ugat ng repo papunta sa `.env` at punan ang `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` at `AZURE_OPENAI_DEPLOYMENT` mga value. Bumalik sa seksyong [Learning Sandbox](#learning-sandbox) upang malaman kung paano.

### Susunod, buksan ang Jupyter Notebook

- Piliin ang runtime kernel. Kung gagamit ka ng opsyon 1 o 2, piliin ang **Python (kursong GenAI)**, Python 3.14.11 kernel na ibinigay ng dev container.

Handa ka nang patakbuhin ang mga pagsasanay. Tandaan na walang _tama at maling_ sagot dito—tungkol lamang ito sa pagtuklas ng mga opsyon sa pamamagitan ng pagsubok at pagkakamali, at pagbuo ng intuwisyon tungkol sa kung ano ang gumagana para sa isang partikular na modelo at larangan ng aplikasyon.

_Dahil dito, walang mga segment ng Code Solution sa araling ito. Sa halip, magkakaroon ang Notebook ng mga Markdown cell na may pamagat na "Aking Solusyon:" na nagpapakita ng isang halimbawang output bilang sanggunian._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Pagsubok sa kaalaman

Alin sa mga sumusunod ang magandang prompt na sumusunod sa ilang makatwirang pinakamainam na gawi?

1. Ipakita sa akin ang larawan ng pulang kotse
2. Ipakita sa akin ang larawan ng pulang Volvo XC90 na nakaparada sa tabi ng bangin habang papalubog ang araw
3. Ipakita sa akin ang larawan ng pulang Volvo XC90

A: 2, ito ang pinakamahusay na prompt dahil nagbibigay ito ng detalye tungkol sa "ano" at naglalahad ng mga tiyak na detalye (hindi basta-bastang kotse, kundi partikular na tatak at modelo) at inilalarawan din nito ang kabuuang tagpuan. Sunod na pinakamainam ang 3 dahil naglalaman din ito ng maraming paglalarawan.

## 🚀 Hamon

Tingnan kung magagamit mo ang pamamaraang "pahiwatig" sa prompt na ito: Kumpletuhin ang pangungusap na "Ipakita sa akin ang larawan ng pulang Volvo na ". Ano ang isasagot nito, at paano mo ito pagagandahin?

## Mahusay! Ipagpatuloy ang Pagkatuto Mo

Gusto mo bang matuto pa tungkol sa iba't ibang konsepto ng Prompt Engineering? Pumunta sa [pahina ng karagdagang pagkatuto](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) upang makahanap ng iba pang magagandang mapagkukunan tungkol sa paksang ito.

Pumunta sa Aralin 5 kung saan tatalakayin natin ang [mga advanced na pamamaraan sa pagbuo ng prompt](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->