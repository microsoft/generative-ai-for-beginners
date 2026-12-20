# Raziskovanje in primerjava različnih LLM-jev

[![Raziskovanje in primerjava različnih LLM-jev](../../../translated_images/sl/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Kliknite zgornjo sliko za ogled videoposnetka te lekcije_

V prejšnji lekciji smo videli, kako generativna umetna inteligenca spreminja tehnološko okolje, kako delujejo veliki jezikovni modeli (LLM-ji) in kako jih lahko podjetje – kot naše zagonsko podjetje – uporabi za svoje primere uporabe in raste! V tem poglavju bomo primerjali različne vrste velikih jezikovnih modelov (LLM-jev) da bi razumeli njihove prednosti in slabosti.

Naslednji korak na poti našega zagonskega podjetja je raziskovanje trenutnega okolja LLM-jev in ugotavljanje, kateri modeli so primerni za naš primer uporabe.

## Uvod

V tej lekciji bomo obravnavali:

- Različne vrste LLM-jev v trenutnem okolju.
- Preizkušanje, iteriranje in primerjanje različnih modelov za vaš primer uporabe v okolju Azure.
- Kako namestiti LLM.

## Učni cilji

Po zaključku te lekcije boste znali:

- Izbrati ustrezen model za svoj primer uporabe.
- Razumeti, kako preizkušati, iterirati in izboljševati zmogljivost svojega modela.
- Vedeti, kako podjetja nameščajo modele.

## Razumevanje različnih vrst LLM-jev

LLM-je lahko razvrščamo na več načinov glede na njihovo arhitekturo, učne podatke in primer uporabe. Razumevanje teh razlik bo našemu zagonskemu podjetju pomagalo izbrati ustrezen model za dani scenarij ter razumeti, kako preizkušati, iterirati in izboljševati zmogljivost.

Obstaja veliko različnih vrst modelov LLM; izbira modela je odvisna od tega, za kaj ga nameravate uporabljati, katere podatke imate, koliko ste pripravljeni plačati in še od česa.

Glede na to, ali nameravate modele uporabljati za besedilo, zvok, video, ustvarjanje slik in podobno, se boste morda odločili za drugo vrsto modela.

- **Prepoznavanje zvoka in govora**. Modeli v slogu Whisper so še vedno uporabni splošnonamenski modeli za prepoznavanje govora, vendar so med današnjimi možnostmi za produkcijsko uporabo tudi novejši modeli za pretvorbo govora v besedilo, kot je `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, ter različice z diarizacijo. Za svoj scenarij ocenite jezikovno pokritost, diarizacijo, podporo za sprotno obdelavo, zakasnitev in stroške. Več preberite v [dokumentaciji OpenAI za pretvorbo govora v besedilo](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Ustvarjanje slik**. DALL-E in Midjourney sta dobro znani možnosti za ustvarjanje slik, vendar se današnji API-ji OpenAI za slike osredotočajo na modele GPT Image, kot je `gpt-image-2`, med pogostimi možnostmi pa so tudi Stable Diffusion, Imagen, Flux in druge družine modelov. Primerjajte upoštevanje pozivov, podporo za urejanje, nadzor sloga, varnostne zahteve in licenciranje. Več preberite v [vodniku OpenAI za ustvarjanje slik](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) in 9. poglavju tega učnega načrta.

- **Ustvarjanje besedila**. Besedilni modeli danes zajemajo najnaprednejše modele, modele za sklepanje, manjše modele z majhno zakasnitvijo in modele z odprtimi utežmi. Med aktualne primere spadajo modeli OpenAI GPT-5.x, Anthropic Claude 4.x, Google Gemini 3.x, Meta Llama 4 in modeli Mistral. Pri izbiri se ne ravnajte samo po datumu izdaje ali ceni; primerjajte kakovost pri posameznih nalogah, zakasnitev, velikost kontekstnega okna, uporabo orodij, varnostno vedenje, regionalno razpoložljivost in skupne stroške. Dober vir za primerjavo je [katalog modelov Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) v katerem lahko primerjate modele, ki so na voljo v okolju Azure.

- **Večmodalnost**. Številni današnji modeli lahko obdelujejo več kot le besedilo. Nekateri sprejemajo slikovne, zvočne ali video vhode, nekateri lahko kličejo orodja, specializirani modeli pa lahko ustvarjajo slike, zvok ali video. Današnji modeli OpenAI na primer podpirajo besedilne in slikovne vhode, modeli Gemini lahko glede na različico podpirajo besedilne, kodne, slikovne, zvočne in video vhode, Llama 4 Scout in Maverick pa sta večmodalna modela z odprtimi utežmi. Preden na določenem modelu zasnujete potek dela, vedno preverite njegovo kartico modela in podprte vhodne ter izhodne modalnosti.

Z izbiro modela pridobite nekatere osnovne zmogljivosti, ki pa morda ne bodo zadostovale. Pogosto ima podjetje podatke, s katerimi morate nekako seznaniti LLM. Na voljo je več različnih pristopov; o njih več v naslednjih razdelkih.

### Temeljni modeli in LLM-ji

Izraz temeljni model so [uvedli raziskovalci univerze Stanford](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) in ga opredelili kot model umetne inteligence, ki izpolnjuje nekatera merila, na primer:

- **Učijo se z nenadzorovanim ali samonadzorovanim učenjem**, kar pomeni, da se učijo na neoznačenih večmodalnih podatkih in za njihov učni proces ni potrebno človeško označevanje podatkov.
- **So zelo veliki modeli**, ki temeljijo na zelo globokih nevronskih mrežah, naučenih na milijardah parametrov.
- **Običajno so namenjeni temu, da služijo kot »temelj« za druge modele**, kar pomeni, da se lahko uporabijo kot izhodišče za gradnjo drugih modelov, na primer z natančnim prilagajanjem.

![Temeljni modeli in LLM-ji](../../../translated_images/sl/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Vir slike: [Essential Guide to Foundation Models and Large Language Models | avtorja Babarja M Bhattija | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Za dodatno pojasnitev te razlike si oglejmo ChatGPT kot zgodovinski primer. Zgodnje različice ChatGPT so kot temeljni model uporabljale GPT-3.5. OpenAI je nato uporabil podatke, značilne za pogovore, in tehnike poravnave ter ustvaril prilagojeno različico, ki se je bolje obnesla v pogovornih scenarijih, na primer pri klepetalnih robotih. Sodobne storitve umetne inteligence pogosto preklapljajo med več različicami modelov, zato ime storitve in ime modela v njenem ozadju nista vedno enaka.

![Temeljni model](../../../translated_images/sl/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Vir slike: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Odprte uteži/odprtokodni modeli in lastniški modeli

LLM-je lahko razvrščamo tudi glede na to, ali imajo odprte uteži, so odprtokodni ali lastniški.

Pri odprtokodnih modelih in modelih z odprtimi utežmi so artefakti modela na voljo za pregled, prenos ali prilagoditev, vendar se njihove licence razlikujejo. Nekateri so povsem odprtokodni, drugi pa so modeli z odprtimi utežmi, za katere veljajo omejitve uporabe. Uporabni so lahko, kadar podjetje potrebuje več nadzora nad uvajanjem, lokacijo podatkov, stroški ali prilagajanjem. Pred uporabo v produkciji pa morajo ekipe še vedno pregledati licenčne pogoje, stroške streženja, vzdrževanje, varnostne posodobitve in kakovost vrednotenja. Med primere spadajo [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), nekateri modeli [Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst)in številni modeli, gostovani na platformi [Hugging Face](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Lastniške modele ima v lasti in jih gosti ponudnik. Ti modeli so pogosto optimizirani za upravljano produkcijsko uporabo ter lahko zagotavljajo dobro podporo, varnostne sisteme, integracijo orodij in razširljivost. Stranke običajno ne morejo pregledati ali spreminjati uteži modela, zato morajo preveriti ponudnikove pogoje glede zasebnosti, hrambe podatkov, skladnosti in sprejemljive uporabe. Med primere spadajo [modeli OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst), in [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Vdelave, ustvarjanje slik ter ustvarjanje besedila in kode

LLM-je lahko razvrščamo tudi glede na izhod, ki ga ustvarjajo.

Vdelave so modeli, ki lahko besedilo pretvorijo v številsko obliko, imenovano vdelava, ki predstavlja številski prikaz vhodnega besedila. Vdelave strojem olajšajo razumevanje odnosov med besedami ali stavki, drugi modeli pa jih lahko uporabijo kot vhode, na primer modeli za razvrščanje ali gručenje, ki se bolje obnesejo pri numeričnih podatkih. Modeli za vdelave se pogosto uporabljajo pri prenosnem učenju: model se zgradi za nadomestno nalogo, za katero je na voljo veliko podatkov, nato pa se uteži modela (vdelav) znova uporabijo za druge nadaljnje naloge. Primer te kategorije so [vdelave OpenAI](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Vdelava](../../../translated_images/sl/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Modeli za ustvarjanje slik so modeli, ki ustvarjajo slike. Pogosto se uporabljajo za urejanje, sintezo in pretvorbo slik. Ti modeli se pogosto učijo na velikih zbirkah slikovnih podatkov, kot je [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), in se lahko uporabljajo za ustvarjanje novih slik ali urejanje obstoječih z metodami, kot so zapolnjevanje, superločljivost in barvanje. Med primere spadajo [modeli GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [modeli Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst)in modeli Imagen.

![Ustvarjanje slik](../../../translated_images/sl/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Modeli za ustvarjanje besedila in kode so modeli, ki ustvarjajo besedilo ali kodo. Pogosto se uporabljajo za povzemanje besedil, prevajanje in odgovarjanje na vprašanja. Modeli za ustvarjanje besedila se pogosto učijo na velikih zbirkah besedilnih podatkov, kot je [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), in se lahko uporabljajo za ustvarjanje novega besedila ali odgovarjanje na vprašanja. Modeli za ustvarjanje kode, kot je [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), se pogosto učijo na velikih zbirkah kode, kot je GitHub, in se lahko uporabljajo za ustvarjanje nove kode ali odpravljanje napak v obstoječi kodi.

![Ustvarjanje besedila in kode](../../../translated_images/sl/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Kodirnik–dekodirnik in samo dekodirnik

Za ponazoritev različnih vrst arhitektur LLM-jev uporabimo analogijo.

Predstavljajte si, da vam je vodja zaupal pripravo kviza za študente. Imate dva sodelavca; eden skrbi za pripravo vsebine, drugi pa za njen pregled.

Ustvarjalec vsebine je podoben modelu samo z dekodirnikom: lahko si ogleda temo in že napisano vsebino ter nato nadaljuje ustvarjanje na podlagi tega konteksta. Zelo dobro ustvarja privlačno in informativno vsebino, ni pa vedno najboljša izbira, kadar je naloga zgolj razvrščanje, pridobivanje ali kodiranje informacij. Primeri družin modelov samo z dekodirnikom so modeli GPT in Llama.

Pregledovalec je podoben modelu samo s kodirnikom: pregleda napisano učno gradivo in odgovore, opazi povezave med njimi ter razume kontekst, ni pa dober pri ustvarjanju vsebine. Primer takega modela je BERT.

Predstavljajte si, da imamo še nekoga, ki lahko kviz pripravi in pregleda; to je model kodirnik–dekodirnik. Primera sta BART in T5.

### Storitev in model

Zdaj si oglejmo razliko med storitvijo in modelom. Storitev je izdelek, ki ga ponuja ponudnik storitev v oblaku in je pogosto kombinacija modelov, podatkov ter drugih komponent. Model je osrednja komponenta storitve in je pogosto temeljni model, na primer LLM.

Storitve so pogosto optimizirane za produkcijsko uporabo in jih je prek grafičnega uporabniškega vmesnika pogosto lažje uporabljati kot modele. Vendar niso vedno brezplačne; za njihovo uporabo je morda potrebna naročnina ali plačilo, s čimer izkoristite opremo in vire lastnika storitve ter optimizirate stroške in preprosto povečujete obseg. Primer storitve je [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), ki ponuja cenovni načrt s plačilom po porabi, kar pomeni, da uporabniki plačajo sorazmerno z obsegom uporabe storitve. Azure OpenAI Service poleg zmogljivosti modelov ponuja tudi varnost na ravni podjetij in okvir za odgovorno umetno inteligenco.

Modeli so artefakti nevronske mreže: parametri, uteži, arhitektura, tokenizer in podporna konfiguracija. Za lokalno izvajanje modela ali izvajanje v zasebnem okolju so potrebni ustrezna strojna oprema, infrastruktura za streženje, nadzor in združljiva odprtokodna licenca/ali licenca za komercialno uporabo. Modele z odprtimi utežmi, kot sta Llama 4 ali modeli Mistral, je mogoče gostiti samostojno, vendar še vedno zahtevajo računsko moč in operativno strokovno znanje.

## Kako preizkušati in iterirati z različnimi modeli ter razumeti njihovo zmogljivost v okolju Azure

Ko naša ekipa razišče trenutno okolje LLM-jev in za svoje scenarije določi nekaj ustreznih kandidatov, jih mora naslednji korak preizkusiti na svojih podatkih in v svoji delovni obremenitvi. Gre za iterativen proces, ki temelji na poskusih in meritvah.
Večina modelov, ki smo jih omenili v prejšnjih odstavkih, (modeli OpenAI, modeli z odprtimi utežmi, kot sta Llama 4 in Mistral, ter modeli Hugging Face,) je na voljo v [Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), prej Azure AI Studio/Azure AI Foundry je enotna platforma Azure za izdelavo aplikacij in agentov umetne inteligence. Razvijalcem pomaga upravljati celoten življenjski cikel, od eksperimentiranja in vrednotenja do uvajanja, nadzora in upravljanja. Katalog modelov v Microsoft Foundry uporabnikom omogoča:

- V katalogu poiskati želeni temeljni model, vključno z modeli, ki jih prodaja Azure, ter modeli partnerjev in ponudnikov iz skupnosti. Uporabniki lahko filtrirajo po nalogi, ponudniku, licenci, možnosti uvajanja ali imenu.

![Katalog modelov](../../../translated_images/sl/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Pregledati kartico modela, vključno s podrobnim opisom predvidene uporabe in učnih podatkov, vzorci kode ter rezultati vrednotenja v interni knjižnici vrednotenj.

![Kartica modela](../../../translated_images/sl/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Primerjati merila uspešnosti različnih modelov in zbirk podatkov, ki so na voljo v panogi, ter tako oceniti, kateri ustreza poslovnemu scenariju, in sicer prek podokna [Merila uspešnosti modelov](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) .

![Merila uspešnosti modelov](../../../translated_images/sl/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Podprte modele natančno prilagoditi na podlagi lastnih učnih podatkov in tako izboljšati njihovo zmogljivost pri določeni delovni obremenitvi, pri čemer lahko uporabite zmožnosti Microsoft Foundry za eksperimentiranje in sledenje.

![Natančno prilagajanje modela](../../../translated_images/sl/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Izvirni vnaprej naučeni model ali njegovo natančno prilagojeno različico namestiti na oddaljeno končno točko za sklepanje v realnem času, pri čemer lahko uporabite upravljano računsko okolje ali možnosti brezstrežniške namestitve, da ga aplikacije lahko uporabljajo.

![Namestitev modela](../../../translated_images/sl/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Vsi modeli v katalogu trenutno niso na voljo za fino nastavljanje in/ali uvedbo s sprotnim plačilom. Podrobnosti o zmogljivostih in omejitvah modela najdete na njegovi kartici.

## Izboljšanje rezultatov LLM-jev

Z našo zagonsko ekipo smo raziskali različne vrste LLM-jev in platformo v oblaku (Microsoft Foundry) ki nam omogoča primerjavo različnih modelov, njihovo vrednotenje na testnih podatkih, izboljšanje zmogljivosti in uvedbo na končnih točkah za sklepanje.

Kdaj pa naj razmislijo o finem nastavljanju modela namesto o uporabi predhodno naučenega modela? Ali obstajajo drugi pristopi za izboljšanje zmogljivosti modela pri specifičnih delovnih obremenitvah?

Podjetje lahko na več načinov doseže želene rezultate z LLM-jem. Pri uvedbi LLM-ja v produkcijo lahko izberete različne vrste modelov z različnimi stopnjami naučenosti ter različnimi stopnjami kompleksnosti, stroškov in kakovosti. Tukaj je nekaj različnih pristopov:

- **Inženiring pozivov s kontekstom**. Ideja je, da v pozivu navedete dovolj konteksta, da dobite želene odgovore.

- **Generiranje, podprto s pridobivanjem, RAG**. Vaši podatki so lahko na primer v zbirki podatkov ali na spletni končni točki. Če želite zagotoviti, da so ti podatki ali njihova podmnožica vključeni ob pošiljanju poziva, lahko pridobite ustrezne podatke in jih vključite v uporabnikov poziv.

- **Fino nastavljeni model**. Pri tem model dodatno naučite na svojih podatkih, zaradi česar postane natančnejši in bolje prilagojen vašim potrebam, vendar je to lahko drago.

![Uvajanje LLM-jev](../../../translated_images/sl/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Vir slike: [Štirje načini uvajanja LLM-jev v podjetjih | Spletni dnevnik Fiddler AI](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Inženiring pozivov s kontekstom

Predhodno naučeni LLM-ji se zelo dobro obnesejo pri splošnih nalogah obdelave naravnega jezika, tudi če jim podamo kratek poziv, na primer stavek za dokončanje ali vprašanje – takemu učenju pravimo učenje z nič primeri.

Vendar pa bo odgovor tem natančnejši in bližji uporabnikovim pričakovanjem, čim bolje bo uporabnik opredelil svojo poizvedbo s podrobno zahtevo in primeri – torej s kontekstom. V tem primeru govorimo o učenju z enim primerom, če poziv vsebuje le en primer, in o učenju z nekaj primeri, če jih vsebuje več.
Inženiring pozivov s kontekstom je stroškovno najučinkovitejši pristop za začetek.

### Generiranje, podprto s pridobivanjem (RAG)

LLM-ji imajo omejitev: za ustvarjanje odgovora lahko uporabijo le podatke, ki so bili uporabljeni med njihovim učenjem. To pomeni, da ne poznajo dejstev, ki so se zgodila po končanem učenju, in nimajo dostopa do nejavnih informacij (kot so podatki podjetja).
To lahko presežemo z RAG-om, tehniko, ki poziv obogati z zunanjimi podatki v obliki odlomkov iz dokumentov, pri čemer upošteva omejitve dolžine poziva. To podpirajo orodja za vektorske zbirke podatkov, (kot je [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) ki iz različnih vnaprej določenih virov podatkov pridobijo uporabne odlomke in jih dodajo v kontekst poziva.

Ta tehnika je zelo uporabna, kadar podjetje nima dovolj podatkov, časa ali virov za fino nastavljanje LLM-ja, vendar želi izboljšati njegovo zmogljivost pri določeni delovni obremenitvi in zmanjšati tveganje za halucinirane, zastarele ali nepodprte odgovore.

### Fino nastavljeni model

Fino nastavljanje je postopek, pri katerem se s prenosnim učenjem model »prilagodi« nadaljnji nalogi ali reševanju določene težave. V nasprotju z učenjem z nekaj primeri in RAG-om se pri tem ustvari nov model s posodobljenimi utežmi in odmiki. Potreben je nabor učnih primerov, sestavljen iz enega samega vnosa (poziva) in z njim povezanega izhoda (dokončanja).
Ta pristop je najprimernejši v naslednjih primerih:

- **Uporaba manjših modelov, prilagojenih nalogi**. Podjetje želi za ozko opredeljeno nalogo fino nastaviti manjši model, namesto da bi večji vrhunski model vedno znova pozivalo, s čimer doseže stroškovno učinkovitejšo in hitrejšo rešitev.

- **Upoštevanje zakasnitve**. Zakasnitev je pri določenem primeru uporabe pomembna, zato ni mogoče uporabiti zelo dolgih pozivov, ali pa število primerov, iz katerih naj bi se model učil, presega omejitev dolžine poziva.

- **Prilagajanje stabilnega vedenja**. Podjetje ima veliko kakovostnih primerov in želi, da model dosledno sledi vzorcu naloge, obliki izhoda, tonu ali slogu, specifičnemu za določeno področje. Če je glavna težava pridobivanje svežih dejstev ali zasebnega znanja, ki se pogosto spreminja, namesto da bi se zanašali samo na fino nastavljanje, uporabite RAG.

### Naučeni model

Učenje LLM-ja od začetka je nedvomno najtežji in najzahtevnejši pristop, saj zahteva ogromne količine podatkov, usposobljene strokovnjake in ustrezno računsko moč. O tej možnosti velja razmisliti le, če ima podjetje primer uporabe, specifičen za določeno področje, in veliko količino podatkov s tega področja.

## Preverjanje znanja

Kateri pristop bi bil primeren za izboljšanje rezultatov dokončanja LLM-ja?

1. Inženiring pozivov s kontekstom
1. RAG
1. Fino nastavljeni model

O: Pomagajo lahko vsi trije pristopi. Za hitre izboljšave začnite z inženiringom pozivov in kontekstom, RAG pa uporabite, kadar model potrebuje aktualna dejstva ali zasebne poslovne podatke. Fino nastavljanje izberite, kadar imate dovolj kakovostnih primerov in želite, da model dosledno sledi nalogi, obliki, tonu ali vzorcu, specifičnemu za določeno področje.

## 🚀 Izziv

Preberite več o tem, kako lahko [uporabite RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) v svojem podjetju.

## Odlično opravljeno, nadaljujte z učenjem

Po končani tej lekciji si oglejte našo [zbirko učnih gradiv o generativni UI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) in še naprej poglabljajte svoje znanje o generativni UI!

Nadaljujte z lekcijo 3, v kateri bomo pogledali, kako [odgovorno ustvarjati z generativno UI](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->