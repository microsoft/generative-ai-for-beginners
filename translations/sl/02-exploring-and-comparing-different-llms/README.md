# Raziskovanje in primerjava različnih LLM-jev

[![Raziskovanje in primerjava različnih LLM-jev](../../../translated_images/sl/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Kliknite zgornjo sliko za ogled videoposnetka te lekcije_

V prejšnji lekciji smo videli, kako generativna umetna inteligenca spreminja tehnološko okolje, kako delujejo veliki jezikovni modeli (LLM-ji) in kako jih lahko podjetje – kot je naše zagonsko podjetje – uporabi za svoje primere uporabe in rast! V tem poglavju želimo primerjati različne vrste velikih jezikovnih modelov (LLM-jev), da bi razumeli njihove prednosti in slabosti.

Naslednji korak na poti našega zagonskega podjetja je raziskati trenutno okolje LLM-jev in ugotoviti, kateri so primerni za naš primer uporabe.

## Uvod

Ta lekcija obravnava:

- Različne vrste LLM-jev v trenutnem okolju.
- Preizkušanje, iteriranje in primerjanje različnih modelov za vaš primer uporabe v Azure.
- Kako uvesti LLM.

## Cilji učenja

Po koncu te lekcije boste znali:

- Izbrati pravi model za svoj primer uporabe.
- Razumeti, kako preizkusiti model, iterirati in izboljšati njegovo zmogljivost.
- Vedeti, kako podjetja uvajajo modele.

## Razumevanje različnih vrst LLM-jev

LLM-je lahko razvrstimo na več načinov glede na njihovo arhitekturo, podatke za učenje in primer uporabe. Razumevanje teh razlik bo našemu zagonskemu podjetju pomagalo izbrati pravi model za določen scenarij ter razumeti, kako preizkušati model, iterirati in izboljševati njegovo zmogljivost.

Obstaja veliko različnih vrst modelov LLM; izbira modela je odvisna od tega, za kaj ga nameravate uporabljati, kakšne podatke imate, koliko ste pripravljeni plačati in še več.

Glede na to, ali nameravate modele uporabljati za ustvarjanje besedila, zvoka, videa, slik in podobno, boste morda izbrali drugo vrsto modela.

- **Prepoznavanje zvoka in govora**. Modeli tipa Whisper so še vedno uporabni splošnonamenski modeli za prepoznavanje govora, vendar so med novejšimi možnostmi za produkcijska okolja tudi novejši modeli za pretvorbo govora v besedilo, kot so `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` in različice za diarizacijo. Za svoj scenarij ocenite jezikovno pokritost, diarizacijo, podporo za sprotno obdelavo, zakasnitev in stroške. Več informacij najdete v [dokumentaciji za pretvorbo govora v besedilo OpenAI](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Ustvarjanje slik**. DALL-E in Midjourney sta znani možnosti za ustvarjanje slik, vendar se trenutni API-ji za slike OpenAI osredotočajo na modele GPT Image, kot je `gpt-image-2`, medtem ko so pogoste izbire tudi Stable Diffusion, Imagen, Flux in druge družine modelov. Primerjajte upoštevanje pozivov, podporo za urejanje, nadzor sloga, varnostne zahteve in licenciranje. Več informacij najdete v [vodniku za ustvarjanje slik OpenAI](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) in 9. poglavju tega učnega načrta.

- **Ustvarjanje besedila**. Besedilni modeli zdaj vključujejo najsodobnejše modele, modele za sklepanje, manjše modele z majhno zakasnitvijo in modele z odprtimi utežmi. Med trenutne primere spadajo modeli OpenAI GPT-5.x, modeli Anthropic Claude 4.x, modeli Google Gemini 3.x, modeli Meta Llama 4 in modeli Mistral. Modela ne izbirajte samo na podlagi datuma izdaje ali cene; primerjajte kakovost pri izvajanju nalog, zakasnitev, kontekstno okno, uporabo orodij, varnostno vedenje, regionalno razpoložljivost in skupne stroške. [Katalog modelov Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) je dobro mesto za primerjavo modelov, ki so na voljo v Azure.

- **Večmodalnost**. Številni trenutni modeli lahko obdelujejo več kot le besedilo. Nekateri sprejemajo slikovne, zvočne ali video vhode; nekateri lahko kličejo orodja; specializirani modeli pa lahko ustvarjajo slike, zvok ali video. Trenutni modeli OpenAI na primer podpirajo besedilne in slikovne vhode, modeli Gemini lahko glede na različico podpirajo besedilne, kodne, slikovne, zvočne in video vhode, Llama 4 Scout in Maverick pa sta večmodalna modela z odprtimi utežmi, ki sta večmodalna že po zasnovi. Preden okoli modela zgradite potek dela, vedno preverite kartico modela in se prepričajte, katere vhodne in izhodne modalnosti podpira.

Z izbiro modela dobite nekaj osnovnih zmogljivosti, vendar te morda ne bodo zadostovale. Pogosto imate podatke, značilne za svoje podjetje, s katerimi morate nekako seznaniti LLM. Na voljo je več različnih pristopov; več o tem v naslednjih razdelkih.

### Temeljni modeli v primerjavi z LLM-ji

Izraz »temeljni model« so [uvedli raziskovalci z univerze Stanford](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) in ga opredelili kot model umetne inteligence, ki izpolnjuje nekatera merila, na primer:

- **Učijo se z nenadzorovanim ali samonadzorovanim učenjem**, kar pomeni, da se učijo na neoznačenih večmodalnih podatkih in za učni proces ne potrebujejo človeškega označevanja podatkov.
- **Gre za zelo velike modele**, ki temeljijo na zelo globokih nevronskih mrežah, naučenih na milijardah parametrov.
- **Običajno so namenjeni temu, da služijo kot »temelj« za druge modele**, kar pomeni, da jih je mogoče uporabiti kot izhodišče za gradnjo drugih modelov, na primer z natančnim prilagajanjem.

![Temeljni modeli v primerjavi z LLM-ji](../../../translated_images/sl/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Vir slike: [Bistveni vodnik po temeljnih modelih in velikih jezikovnih modelih | avtor Babar M Bhatti | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Za dodatno pojasnitev te razlike si oglejmo ChatGPT kot zgodovinski primer. Zgodnje različice ChatGPT so kot temeljni model uporabljale GPT-3.5. OpenAI je nato uporabil podatke, značilne za klepet, in tehnike usklajevanja, da je ustvaril prilagojeno različico, ki se je bolje obnesla v pogovornih scenarijih, kot so klepetalni roboti. Sodobne storitve umetne inteligence pogosto preklapljajo med več različicami modelov, zato ime storitve in ime osnovnega modela nista vedno enaka.

![Temeljni model](../../../translated_images/sl/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Vir slike: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Modeli z odprtimi utežmi/odprtokodni modeli v primerjavi z lastniškimi modeli

LLM-je lahko razvrstimo tudi glede na to, ali imajo odprte uteži, so odprtokodni ali lastniški.

Odprtokodni modeli in modeli z odprtimi utežmi omogočajo pregled, prenos ali prilagajanje artefaktov modela, vendar se njihove licence razlikujejo. Nekateri so v celoti odprtokodni, drugi pa so modeli z odprtimi utežmi, za katere veljajo omejitve uporabe. Uporabni so lahko, kadar podjetje potrebuje več nadzora nad uvedbo, lokacijo podatkov, stroški ali prilagajanjem. Vendar morajo ekipe pred uporabo v produkciji še vedno pregledati licenčne pogoje, stroške zagotavljanja storitve, vzdrževanje, varnostne posodobitve in kakovost vrednotenja. Med primere spadajo [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), nekateri [modeli Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst) in številni modeli, gostovani na [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Lastniške modele ima v lasti in jih gosti ponudnik. Ti modeli so pogosto optimizirani za upravljano produkcijsko uporabo ter lahko ponujajo kakovostno podporo, varnostne sisteme, integracijo orodij in razširljivost. Vendar stranke običajno ne morejo pregledovati ali spreminjati uteži modela, zato morajo preveriti pogoje ponudnika glede zasebnosti, hrambe podatkov, skladnosti in sprejemljive uporabe. Med primere spadajo [modeli OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst) in [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Vdelave v primerjavi z ustvarjanjem slik ter ustvarjanjem besedila in kode

LLM-je lahko razvrstimo tudi glede na to, kakšen izhod ustvarjajo.

Vdelave so nabor modelov, ki lahko besedilo pretvorijo v številčno obliko, imenovano vdelava, ki je številčna predstavitev vhodnega besedila. Vdelave strojem olajšajo razumevanje odnosov med besedami ali stavki. Kot vhode jih lahko uporabljajo drugi modeli, na primer modeli za razvrščanje ali gručenje, ki se bolje obnesejo pri številčnih podatkih. Modeli za vdelave se pogosto uporabljajo pri prenosnem učenju, pri katerem je model naučen za nadomestno nalogo, za katero je na voljo veliko podatkov, nato pa se uteži modela (vdelave) znova uporabijo pri drugih nadaljnjih nalogah. Primer te kategorije so [vdelave OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Vdelava](../../../translated_images/sl/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Modeli za ustvarjanje slik so modeli, ki ustvarjajo slike. Pogosto se uporabljajo za urejanje slik, sintezo slik in pretvorbo slik. Običajno se učijo na velikih zbirkah slik, kot je [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), in jih je mogoče uporabiti za ustvarjanje novih slik ali urejanje obstoječih s tehnikami zapolnjevanja, superločljivosti in kolorizacije. Med primere spadajo [modeli GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [modeli Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst) in modeli Imagen.

![Ustvarjanje slik](../../../translated_images/sl/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Modeli za ustvarjanje besedila in kode so modeli, ki ustvarjajo besedilo ali kodo. Pogosto se uporabljajo za povzemanje besedila, prevajanje in odgovarjanje na vprašanja. Modeli za ustvarjanje besedila se običajno učijo na velikih zbirkah besedil, kot je [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), in jih je mogoče uporabiti za ustvarjanje novega besedila ali odgovarjanje na vprašanja. Modeli za ustvarjanje kode, kot je [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), se običajno učijo na velikih zbirkah kode, na primer iz GitHuba, in jih je mogoče uporabiti za ustvarjanje nove kode ali odpravljanje napak v obstoječi kodi.

![Ustvarjanje besedila in kode](../../../translated_images/sl/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Arhitektura kodirnik-dekodirnik v primerjavi z arhitekturo samo z dekodirnikom

Za razlago različnih vrst arhitektur LLM-jev uporabimo primerjavo.

Predstavljajte si, da vam je vodja dodelil nalogo, da za učence sestavite kviz. Imate dva sodelavca; eden skrbi za pripravo vsebine, drugi pa za njen pregled.

Ustvarjalec vsebine je podoben modelu samo z dekodirnikom: lahko si ogleda temo, prebere že napisano in nato na podlagi tega konteksta nadaljuje ustvarjanje vsebine. Zelo dobro ustvarja privlačno in informativno vsebino, vendar ni vedno najboljša izbira, kadar je naloga zgolj razvrščanje, pridobivanje ali kodiranje informacij. Primera družin modelov samo z dekodirnikom sta GPT in Llama.

Pregledovalec je podoben modelu samo s kodirnikom. Ogleda si napisano učno gradivo in odgovore, opazi povezave med njimi ter razume kontekst, vendar ni dober pri ustvarjanju vsebine. Primer modela samo s kodirnikom je BERT.

Predstavljajte si, da bi lahko imeli tudi nekoga, ki bi kviz ustvaril in pregledal; to bi bil model s kodirnikom in dekodirnikom. Primeri takih modelov so BART in T5.

### Storitev v primerjavi z modelom

Zdaj si oglejmo razliko med storitvijo in modelom. Storitev je izdelek, ki ga ponuja ponudnik storitev v oblaku in pogosto združuje modele, podatke ter druge komponente. Model je osrednja komponenta storitve in je pogosto temeljni model, kot je LLM.

Storitve so pogosto optimizirane za produkcijsko uporabo in jih je zaradi grafičnega uporabniškega vmesnika pogosto lažje uporabljati kot modele. Vendar storitve niso vedno na voljo brezplačno in lahko za uporabo zahtevajo naročnino ali plačilo, s čimer uporabnik izkoristi opremo in vire lastnika storitve, optimizira stroške in omogoči preprosto prilagajanje obsegu. Primer storitve je [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), ki ponuja cenovni načrt s plačilom glede na porabo, kar pomeni, da uporabniki plačajo sorazmerno s tem, koliko storitev uporabljajo. Azure OpenAI Service poleg zmogljivosti modelov ponuja tudi varnost na ravni podjetij in okvir za odgovorno umetno inteligenco.

Modeli so artefakti nevronske mreže: parametri, uteži, arhitektura, tokenizer in podporna konfiguracija. Za izvajanje modela lokalno ali v zasebnem okolju so potrebni ustrezna strojna oprema, infrastruktura za zagotavljanje storitve, nadzor ter združljiva odprtokodna licenca/licenca za odprte uteži ali komercialna licenca. Modele z odprtimi utežmi, kot so Llama 4 ali modeli Mistral, je mogoče gostiti samostojno, vendar za to še vedno potrebujete računsko moč in operativno znanje.

## Kako v Azure preizkušati in iterirati z različnimi modeli ter razumeti njihovo zmogljivost

Ko naša ekipa razišče trenutno okolje LLM-jev in prepozna nekaj primernih kandidatov za svoje scenarije, je naslednji korak njihovo preizkušanje na lastnih podatkih in pri lastnih delovnih obremenitvah. Gre za iterativen proces, ki poteka z eksperimenti in meritvami.
Večina modelov, ki smo jih omenili v prejšnjih odstavkih (modeli OpenAI, modeli z odprtimi utežmi, kot sta Llama 4 in Mistral, ter modeli Hugging Face), je na voljo v [modelih Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), prej Azure AI Studio/Azure AI Foundry, je enotna platforma Azure za izdelavo aplikacij in agentov umetne inteligence. Razvijalcem pomaga upravljati celoten življenjski cikel, od eksperimentiranja in vrednotenja do uvajanja, nadzora in upravljanja. Katalog modelov v Microsoft Foundry uporabnikom omogoča:

- V katalogu poiščejo želeni temeljni model, vključno z modeli, ki jih prodaja Azure, ter modeli partnerskih in skupnostnih ponudnikov. Uporabniki lahko filtrirajo po nalogi, ponudniku, licenci, možnosti uvedbe ali imenu.

![Katalog modelov](../../../translated_images/sl/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Pregledajo kartico modela, ki vključuje podroben opis predvidene uporabe in podatkov za učenje, vzorce kode ter rezultate vrednotenja v interni knjižnici vrednotenj.

![Kartica modela](../../../translated_images/sl/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- V podoknu [Primerjalna merila modelov](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) primerjajo rezultate modelov na zbirkah podatkov, ki so na voljo v panogi, da ocenijo, kateri model ustreza poslovnemu scenariju.

![Primerjalna merila modelov](../../../translated_images/sl/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Podprte modele natančno prilagodijo na lastnih učnih podatkih, da izboljšajo njihovo zmogljivost pri določeni delovni obremenitvi, pri čemer izkoristijo zmožnosti Microsoft Foundry za eksperimentiranje in sledenje.

![Natančno prilagajanje modela](../../../translated_images/sl/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Izvirni predhodno naučeni model ali njegovo natančno prilagojeno različico uvedejo na oddaljeno končno točko za sprotno sklepanje z uporabo upravljanega računalništva ali možnosti uvedbe brez strežnika, da ga lahko uporabljajo aplikacije.

![Uvedba modela](../../../translated_images/sl/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Vsi modeli v katalogu trenutno niso na voljo za fino prilagajanje in/ali uvajanje s plačilom po porabi. Podrobnosti o zmogljivostih in omejitvah modela najdete na kartici modela.

## Izboljšanje rezultatov LLM-jev

Z našo zagonsko ekipo smo raziskali različne vrste LLM-jev in platformo v oblaku (Microsoft Foundry), ki nam omogoča primerjavo različnih modelov, njihovo vrednotenje na testnih podatkih, izboljšanje zmogljivosti ter uvajanje na končne točke za sklepanje.

Kdaj pa naj se odločijo za fino prilagajanje modela namesto uporabe vnaprej naučenega modela? Ali obstajajo drugi pristopi za izboljšanje zmogljivosti modela pri določenih delovnih obremenitvah?

Podjetje lahko za pridobitev želenih rezultatov z LLM-jem uporabi več pristopov. Pri uvajanju LLM-ja v produkcijo lahko izberete različne vrste modelov z različnimi stopnjami učenja ter različnimi stopnjami kompleksnosti, stroškov in kakovosti. Tukaj je nekaj različnih pristopov:

- **Oblikovanje pozivov s kontekstom**. Ideja je, da ob pozivu zagotovite dovolj konteksta, da dobite odgovore, ki jih potrebujete.

- **Generiranje z razširitvijo iskanja, RAG**. Vaši podatki so lahko na primer v zbirki podatkov ali na spletni končni točki. Da zagotovite, da so ti podatki ali njihova podmnožica vključeni v poziv, lahko pridobite ustrezne podatke in jih vključite v uporabnikov poziv.

- **Fino prilagojen model**. Tukaj model dodatno naučite na lastnih podatkih, zaradi česar postane natančnejši in bolj odziven na vaše potrebe, vendar je to lahko drago.

![Uvajanje LLM-jev](../../../translated_images/sl/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Vir slike: [Four Ways that Enterprises Deploy LLMs | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Oblikovanje pozivov s kontekstom

Vnaprej naučeni LLM-ji se zelo dobro obnesejo pri splošnih nalogah obdelave naravnega jezika, tudi če jih pozovemo s kratkim pozivom, na primer stavkom za dokončanje ali vprašanjem – tako imenovanim učenjem »zero-shot«.

Vendar pa bo odgovor tem natančnejši in bliže uporabnikovim pričakovanjem, čim bolje bo uporabnik oblikoval poizvedbo s podrobno zahtevo in primeri – to je kontekstom. V tem primeru govorimo o učenju »one-shot«, če poziv vsebuje samo en primer, in o učenju »few-shot«, če vsebuje več primerov.
Oblikovanje pozivov s kontekstom je stroškovno najučinkovitejši pristop za začetek.

### Generiranje z razširitvijo iskanja (RAG)

LLM-ji imajo omejitev, saj lahko za ustvarjanje odgovora uporabijo samo podatke, uporabljene med učenjem. To pomeni, da ne poznajo dejstev, ki so se zgodila po koncu njihovega učnega procesa, in nimajo dostopa do nejavnih informacij (na primer podatkov podjetja).
To je mogoče preseči z uporabo RAG, tehnike, ki poziv razširi z zunanjimi podatki v obliki kosov dokumentov, pri čemer upošteva omejitve dolžine poziva. To podpirajo orodja za vektorske zbirke podatkov (kot je [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)), ki iz različnih vnaprej določenih virov podatkov pridobijo uporabne kose in jih dodajo v kontekst poziva.

Ta tehnika je zelo uporabna, kadar podjetje nima dovolj podatkov, časa ali virov za fino prilagajanje LLM-ja, vendar želi kljub temu izboljšati zmogljivost pri določeni delovni obremenitvi in zmanjšati tveganje za halucinirane, zastarele ali nepodprte odgovore.

### Fino prilagojen model

Fino prilagajanje je proces, ki uporablja prenosno učenje za »prilagoditev« modela nadaljnji nalogi ali reševanju določenega problema. Za razliko od učenja »few-shot« in RAG se pri tem ustvari nov model s posodobljenimi utežmi in odmiki. Potreben je nabor učnih primerov, sestavljenih iz enega samega vhoda (poziva) in z njim povezanega izhoda (dopolnitve).
Ta pristop je najprimernejši, če:

- **Uporabljate manjše modele za specifične naloge**. Podjetje želi fino prilagoditi manjši model za ozko usmerjeno nalogo, namesto da bi vedno znova pozivalo večji vrhunski model, s čimer bi dobilo stroškovno učinkovitejšo in hitrejšo rešitev.

- **Upoštevate zakasnitev**. Zakasnitev je pomembna za določen primer uporabe, zato ni mogoče uporabiti zelo dolgih pozivov ali pa števila primerov, iz katerih naj bi se model učil, ni mogoče prilagoditi omejitvi dolžine poziva.

- **Prilagajate stabilno vedenje**. Podjetje ima veliko kakovostnih primerov in želi, da model dosledno upošteva vzorec naloge, izhodno obliko, ton ali slog, specifičen za določeno področje. Če je glavna težava pridobivanje svežih dejstev ali zasebnega znanja, ki se pogosto spreminja, namesto da bi se zanašali samo na fino prilagajanje, uporabite RAG.

### Naučen model

Učenje LLM-ja od začetka je nedvomno najtežji in najzahtevnejši pristop, saj zahteva ogromno podatkov, usposobljene kadre in ustrezno računsko moč. O tej možnosti je smiselno razmisliti le, če ima podjetje primer uporabe, specifičen za določeno področje, in veliko podatkov, osredotočenih na to področje.

## Preverjanje znanja

Kateri pristop bi bil primeren za izboljšanje rezultatov dopolnjevanja LLM-ja?

1. Oblikovanje pozivov s kontekstom
1. RAG
1. Fino prilagojen model

O: Pomagajo lahko vsi trije. Za hitre izboljšave najprej uporabite oblikovanje pozivov in kontekst, RAG pa takrat, ko model potrebuje aktualna dejstva ali zasebne poslovne podatke. Za fino prilagajanje se odločite, ko imate dovolj kakovostnih primerov in potrebujete, da model dosledno upošteva nalogo, obliko, ton ali vzorec, značilen za določeno področje.

## 🚀 Izziv

Preberite več o tem, kako lahko za svoje podjetje [uporabite RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst).

## Odlično opravljeno, nadaljujte z učenjem

Po končani lekciji si oglejte našo [zbirko učnih gradiv o generativni umetni inteligenci](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še nadgradite svoje znanje o generativni umetni inteligenci!

Nadaljujte z lekcijo 3, kjer si bomo ogledali, kako [odgovorno graditi z generativno umetno inteligenco](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->