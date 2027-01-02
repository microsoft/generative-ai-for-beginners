# Istraživanje i usporedba različitih LLM-ova

[![Istraživanje i usporedba različitih LLM-ova](../../../translated_images/hr/02-lesson-banner.ef94c84979f97f60.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/KIRUeDKscfI?si=8BHX1zvwzQBn-PlK)

> _Kliknite gornju sliku da biste pogledali videozapis ove lekcije_

U prethodnoj smo lekciji vidjeli kako generativna umjetna inteligencija mijenja tehnološki krajolik, kako funkcioniraju veliki jezični modeli (LLM-ovi) i kako ih poduzeće — poput našeg startupa — može primijeniti u svojim slučajevima upotrebe i rasti! U ovom poglavlju želimo usporediti različite vrste velikih jezičnih modela (LLM-ova) kako bismo razumjeli njihove prednosti i nedostatke.

Sljedeći je korak na putu našeg startupa istražiti trenutačno stanje LLM-ova i utvrditi koji su prikladni za naš slučaj upotrebe.

## Uvod

U ovoj ćemo lekciji obraditi:

- Različite vrste LLM-ova u trenutačnom tehnološkom krajoliku.
- Testiranje, iteriranje i usporedba različitih modela za vaš slučaj upotrebe u Azureu.
- Kako implementirati LLM.

## Ciljevi učenja

Nakon završetka ove lekcije moći ćete:

- Odabrati odgovarajući model za svoj slučaj upotrebe.
- Razumjeti kako testirati, iterirati i poboljšati performanse svojeg modela.
- Znati kako poduzeća implementiraju modele.

## Razumijevanje različitih vrsta LLM-ova

LLM-ove je moguće razvrstati u više kategorija na temelju njihove arhitekture, podataka za treniranje i slučaja upotrebe. Razumijevanje tih razlika pomoći će našem startupu odabrati odgovarajući model za određeni scenarij te razumjeti kako testirati, iterirati i poboljšati performanse.

Postoji mnogo različitih vrsta LLM modela, a izbor modela ovisi o tome za što ih namjeravate upotrebljavati, kojim podacima raspolažete, koliko ste spremni platiti i o drugim čimbenicima.

Ovisno o tome namjeravate li modele upotrebljavati za tekst, zvuk, videozapis, generiranje slika i slično, možete odabrati drugu vrstu modela.

- **Prepoznavanje zvuka i govora**. Modeli za prepoznavanje govora u stilu Whispera i dalje su korisni modeli opće namjene, no među današnjim opcijama za produkcijsku upotrebu nalaze se i noviji modeli za pretvorbu govora u tekst, kao što su `gpt-4o-transcribe`, `gpt-4o-mini-transcribe`, kao i inačice koje podržavaju diarizaciju. Za svoj scenarij procijenite podršku za jezike, diarizaciju, rad u stvarnom vremenu, latenciju i trošak. Saznajte više u [dokumentaciji za OpenAI pretvorbu govora u tekst](https://platform.openai.com/docs/guides/speech-to-text?WT.mc_id=academic-105485-koreyst).

- **Generiranje slika**. DALL-E i Midjourney poznate su opcije za generiranje slika, no trenutačna OpenAI API sučelja za slike temelje se na modelima GPT Image, kao što je `gpt-image-2`, dok su Stable Diffusion, Imagen, Flux i druge obitelji modela također čest izbor. Usporedite praćenje uputa, podršku za uređivanje, kontrolu stila, sigurnosne zahtjeve i licenciranje. Saznajte više u [vodiču za generiranje slika u OpenAI-ju](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst) i 9. poglavlju ovog kurikuluma.

- **Generiranje teksta**. Tekstualni modeli obuhvaćaju najnaprednije modele, modele za zaključivanje, manje modele s niskom latencijom i modele s otvorenim težinama. Današnji primjeri uključuju modele OpenAI GPT-5.x, Anthropic Claude 4.x, Google Gemini 3.x, Meta Llama 4 i Mistral. Nemojte birati samo na temelju datuma izdavanja ili cijene; usporedite kvalitetu za zadatak, latenciju, duljinu kontekstnog prozora, upotrebu alata, sigurnosno ponašanje, regionalnu dostupnost i ukupni trošak. Dobro mjesto za usporedbu modela dostupnih na Azureu jest [katalog modela Microsoft Foundry](https://ai.azure.com/catalog?WT.mc_id=academic-105485-koreyst) .

- **Multimodalnost**. Mnogi današnji modeli mogu obrađivati više od samog teksta. Neki prihvaćaju slike, zvuk ili videozapise kao ulaz; neki mogu pozivati alate; a specijalizirani modeli mogu generirati slike, zvuk ili videozapise. Primjerice, današnji modeli OpenAI-ja podržavaju tekstualne i slikovne ulaze, modeli Gemini, ovisno o inačici, mogu podržavati tekstualne, kodne, slikovne, zvučne i videosadržaje, a Llama 4 Scout i Maverick multimodalni su modeli s otvorenim težinama. Prije nego što izgradite tijek rada na temelju nekog modela, uvijek provjerite karticu modela i podržane ulazne i izlazne modalitete.

Odabirom modela dobivate određene osnovne mogućnosti, no one možda neće biti dovoljne. Često imate vlastite podatke poduzeća koje nekako morate prenijeti LLM-u. Postoji nekoliko mogućih pristupa, o kojima će biti više riječi u sljedećim odjeljcima.

### Temeljni modeli i LLM-ovi

Pojam temeljni model [skovali su istraživači sa Stanforda](https://arxiv.org/abs/2108.07258?WT.mc_id=academic-105485-koreyst) i definirali ga kao model umjetne inteligencije koji ispunjava određene kriterije, primjerice:

- **Treniraju se nenadziranim ili samonadziranim učenjem**, što znači da se treniraju na neoznačenim multimodalnim podacima te da im za treniranje nisu potrebni ljudsko označavanje ni anotacije podataka.
- **To su vrlo veliki modeli**, utemeljeni na vrlo dubokim neuronskim mrežama treniranima na milijardama parametara.
- **U pravilu su namijenjeni tome da služe kao „temelj” za druge modele**, što znači da se mogu upotrijebiti kao početna točka za izgradnju drugih modela, primjerice njihovim finim podešavanjem.

![Temeljni modeli i LLM-ovi](../../../translated_images/hr/FoundationModel.e4859dbb7a825c94.webp?WT.mc_id=academic-105485-koreyst)

Izvor slike: [Osnovni vodič za temeljne modele i velike jezične modele | autora Babar M. Bhattija | Medium
](https://thebabar.medium.com/essential-guide-to-foundation-models-and-large-language-models-27dab58f7404)

Kako bismo dodatno pojasnili tu razliku, osvrnimo se na ChatGPT kao povijesni primjer. Rane inačice ChatGPT-ja upotrebljavale su GPT-3.5 kao temeljni model. OpenAI je zatim upotrijebio podatke specifične za razgovore i tehnike usklađivanja kako bi stvorio prilagođenu inačicu koja je bolje funkcionirala u razgovornim scenarijima, primjerice u chatbotovima. Suvremene usluge umjetne inteligencije često usmjeravaju upite između više inačica modela, pa naziv usluge i naziv temeljnog modela nisu uvijek isto.

![Temeljni model](../../../translated_images/hr/Multimodal.2c389c6439e0fc51.webp?WT.mc_id=academic-105485-koreyst)

Izvor slike: [2108.07258.pdf (arxiv.org)](https://arxiv.org/pdf/2108.07258.pdf?WT.mc_id=academic-105485-koreyst)

### Modeli s otvorenim težinama/nasuprot modelima otvorenog koda i vlasničkim modelima

LLM-ove možemo razvrstati i prema tome jesu li modeli s otvorenim težinama, otvorenog koda ili vlasnički modeli.

Kod modela otvorenog koda i modela s otvorenim težinama artefakti modela dostupni su za pregled, preuzimanje ili prilagodbu, ali njihove se licence razlikuju. Neki su u potpunosti otvorenog koda, dok su drugi modeli s otvorenim težinama čija je upotreba ograničena. Mogu biti korisni kada poduzeću treba veća kontrola nad implementacijom, lokacijom podataka, troškovima ili prilagodbom. Međutim, prije produkcijske upotrebe timovi i dalje moraju pregledati uvjete licence, troškove posluživanja, održavanje, sigurnosna ažuriranja i kvalitetu evaluacije. Primjeri uključuju [Meta Llama 4](https://ai.meta.com/blog/llama-4-multimodal-intelligence/?WT.mc_id=academic-105485-koreyst), neke [modele Mistral](https://docs.mistral.ai/models/overview?WT.mc_id=academic-105485-koreyst), kao i mnoge modele dostupne na [Hugging Faceu](https://huggingface.co/models?WT.mc_id=academic-105485-koreyst).

Vlasnički modeli u vlasništvu su pružatelja usluge i on ih ugošćuje. Ti su modeli često optimizirani za upravljanu produkcijsku upotrebu te mogu nuditi snažnu podršku, sigurnosne sustave, integraciju alata i skalabilnost. Međutim, korisnici obično ne mogu pregledati ni izmijeniti težine modela te moraju proučiti uvjete pružatelja koji se odnose na privatnost, zadržavanje podataka, usklađenost i prihvatljivu upotrebu. Primjeri uključuju [modele OpenAI-ja](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst), [Google Gemini](https://deepmind.google/models/gemini/pro/?WT.mc_id=academic-105485-koreyst), kao i [Anthropic Claude](https://platform.claude.com/docs/en/about-claude/models/overview?WT.mc_id=academic-105485-koreyst).

### Ugradnje, generiranje slika te generiranje teksta i koda

LLM-ove možemo razvrstati i prema izlazu koji generiraju.

Modeli za ugradnje pretvaraju tekst u numerički oblik, koji se naziva ugradnja i predstavlja numerički prikaz ulaznog teksta. Ugradnje strojevima olakšavaju razumijevanje odnosa između riječi ili rečenica, a mogu poslužiti i kao ulazni podaci za druge modele, primjerice modele za klasifikaciju ili klasteriranje, koji bolje rade s numeričkim podacima. Modeli za ugradnje često se upotrebljavaju za prijenosno učenje, pri kojem se model trenira za zamjenski zadatak za koji postoji obilje podataka, a zatim se težine modela (ugradnje) ponovno upotrebljavaju za druge daljnje zadatke. Primjer te kategorije su [ugradnje OpenAI-ja](https://platform.openai.com/docs/guides/embeddings?WT.mc_id=academic-105485-koreyst).

![Ugradnja](../../../translated_images/hr/Embedding.c3708fe988ccf760.webp?WT.mc_id=academic-105485-koreyst)

Modeli za generiranje slika generiraju slike. Često se upotrebljavaju za uređivanje, sintezu i prevođenje slika. Obično se treniraju na velikim skupovima slikovnih podataka, kao što je [LAION-5B](https://laion.ai/blog/laion-5b/?WT.mc_id=academic-105485-koreyst), a mogu se upotrebljavati za generiranje novih slika ili uređivanje postojećih tehnikama poput popunjavanja nedostajućih dijelova, povećanja razlučivosti i kolorizacije. Primjeri uključuju [modele GPT Image](https://platform.openai.com/docs/guides/images?WT.mc_id=academic-105485-koreyst), [modele Stable Diffusion](https://github.com/Stability-AI/generative-models?WT.mc_id=academic-105485-koreyst)i modele Imagen.

![Generiranje slika](../../../translated_images/hr/Image.349c080266a763fd.webp?WT.mc_id=academic-105485-koreyst)

Modeli za generiranje teksta i koda generiraju tekst ili kod. Često se upotrebljavaju za sažimanje i prevođenje teksta te odgovaranje na pitanja. Modeli za generiranje teksta obično se treniraju na velikim tekstualnim skupovima podataka, kao što je [BookCorpus](https://www.cv-foundation.org/openaccess/content_iccv_2015/html/Zhu_Aligning_Books_and_ICCV_2015_paper.html?WT.mc_id=academic-105485-koreyst), a mogu se upotrebljavati za generiranje novog teksta ili odgovaranje na pitanja. Modeli za generiranje koda, poput [CodeParrot](https://huggingface.co/codeparrot?WT.mc_id=academic-105485-koreyst), često se treniraju na velikim skupovima kodnih podataka, primjerice s GitHuba, te se mogu upotrebljavati za generiranje novog koda ili ispravljanje pogrešaka u postojećem kodu.

![Generiranje teksta i koda](../../../translated_images/hr/Text.a8c0cf139e5cc2a0.webp?WT.mc_id=academic-105485-koreyst)

### Arhitektura enkoder-dekoder nasuprot arhitekturi samo s dekoderom

Za objašnjenje različitih vrsta arhitektura LLM-ova poslužit ćemo se analogijom.

Zamislite da vam je voditelj zadao da napišete kviz za učenike. Imate dvoje kolega; jedan je zadužen za izradu sadržaja, a drugi za njegov pregled.

Osoba koja izrađuje sadržaj nalik je modelu samo s dekoderom: može pogledati temu, vidjeti što ste već napisali i nastaviti stvarati sadržaj na temelju tog konteksta. Vrlo je dobra u pisanju zanimljivog i informativnog sadržaja, ali nije uvijek najbolji izbor kada je zadatak samo klasificirati, dohvatiti ili kodirati informacije. Primjeri obitelji modela samo s dekoderom uključuju modele GPT i Llama.

Osoba koja pregledava sadržaj nalik je modelu samo s enkoderom: pregledava napisani tečaj i odgovore, uočava odnose među njima i razumije kontekst, ali nije dobra u generiranju sadržaja. Primjer modela samo s enkoderom jest BERT.

Zamislite da imamo i osobu koja može izrađivati i pregledavati kviz; to bi bio model enkoder-dekoder. Primjeri takvih modela su BART i T5.

### Usluga nasuprot modelu

Razgovarajmo sada o razlici između usluge i modela. Usluga je proizvod koji nudi pružatelj usluga u oblaku i često predstavlja kombinaciju modela, podataka i drugih komponenti. Model je temeljna komponenta usluge i često je temeljni model, primjerice LLM.

Usluge su često optimizirane za produkcijsku upotrebu i jednostavnije za korištenje od modela, primjerice putem grafičkog korisničkog sučelja. Međutim, usluge nisu uvijek besplatne te za njihovu upotrebu može biti potrebna pretplata ili plaćanje. Zauzvrat se koriste oprema i resursi vlasnika usluge, što omogućuje optimizaciju troškova i jednostavno skaliranje. Primjer usluge je [Azure OpenAI Service](https://learn.microsoft.com/azure/ai-foundry/openai/overview?WT.mc_id=academic-105485-koreyst), koji nudi tarifni model plaćanja prema potrošnji, što znači da se korisnicima naplaćuje razmjerno tome koliko se uslugom koriste. Azure OpenAI Service uz mogućnosti modela nudi i sigurnost na razini poduzeća te okvir za odgovornu umjetnu inteligenciju.

Modeli su artefakti neuronske mreže: parametri, težine, arhitektura, tokenizator i prateća konfiguracija. Za pokretanje modela lokalno ili u privatnom okruženju potrebni su odgovarajući hardver, infrastruktura za posluživanje, nadzor te kompatibilna licenca za model otvorenog/koda ili model s otvorenim težinama odnosno komercijalna licenca. Modele s otvorenim težinama, kao što su Llama 4 ili modeli Mistral, moguće je samostalno ugošćivati, no za to su i dalje potrebni računalni resursi i operativno znanje.

## Kako testirati i iterirati s različitim modelima da biste razumjeli njihove performanse na Azureu

Nakon što naš tim istraži trenutačno stanje LLM-ova i utvrdi koji su modeli dobri kandidati za njihove scenarije, sljedeći je korak testirati ih na vlastitim podacima i u vlastitom radnom opterećenju. To je iterativan proces koji se provodi eksperimentima i mjerenjima.
Većina modela koje smo spomenuli u prethodnim odlomcima (modeli OpenAI-ja, modeli s otvorenim težinama kao što su Llama 4 i Mistral te modeli s Hugging Facea) dostupna je u [modelima Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/foundry-models-overview?WT.mc_id=academic-105485-koreyst).

[Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry?WT.mc_id=academic-105485-koreyst), nekadašnjem Azure AI Studiju/Azure AI Foundry objedinjuje Azureovu platformu za izradu aplikacija i agenata umjetne inteligencije. Razvojni inženjeri mogu njome upravljati cijelim životnim ciklusom, od eksperimentiranja i evaluacije do implementacije, nadzora i upravljanja. Katalog modela u Microsoft Foundryju korisnicima omogućuje:

- Pronaći željeni temeljni model u katalogu, uključujući modele koje prodaje Azure te modele partnerskih i zajedničkih pružatelja. Korisnici mogu filtrirati prema zadatku, pružatelju, licenci, mogućnosti implementacije ili nazivu.

![Katalog modela](../../../translated_images/hr/AzureAIStudioModelCatalog.3cf8a499aa8ba031.webp?WT.mc_id=academic-105485-koreyst)

- Pregledati karticu modela s detaljnim opisom namjene i podataka za treniranje, oglednim kodom i rezultatima evaluacije iz interne biblioteke evaluacija.

![Kartica modela](../../../translated_images/hr/ModelCard.598051692c6e400d.webp?WT.mc_id=academic-105485-koreyst)

- Usporediti referentne rezultate različitih modela i skupova podataka dostupnih u industriji kako bi procijenili koji odgovara poslovnom scenariju, putem okna [Referentni rezultati modela](https://learn.microsoft.com/azure/ai-foundry/concepts/model-benchmarks?WT.mc_id=academic-105485-koreyst) .

![Referentni rezultati modela](../../../translated_images/hr/ModelBenchmarks.254cb20fbd06c03a.webp?WT.mc_id=academic-105485-koreyst)

- Fino podesiti podržane modele na prilagođenim podacima za treniranje kako bi se poboljšale performanse modela u određenom radnom opterećenju, koristeći mogućnosti eksperimentiranja i praćenja u Microsoft Foundryju.

![Fino podešavanje modela](../../../translated_images/hr/FineTuning.aac48f07142e36fd.webp?WT.mc_id=academic-105485-koreyst)

- Implementirati izvorni prethodno trenirani model ili njegovu fino podešenu inačicu na udaljenu krajnju točku za zaključivanje u stvarnom vremenu, koristeći upravljano računalstvo ili mogućnosti implementacije bez poslužitelja, kako bi ga aplikacije mogle upotrebljavati.

![Implementacija modela](../../../translated_images/hr/ModelDeploy.890da48cbd0bccdb.webp?WT.mc_id=academic-105485-koreyst)

> [!NOTE]
> Nisu svi modeli u katalogu trenutačno dostupni za fino podešavanje ni/za implementaciju uz plaćanje prema potrošnji. Pojedinosti o mogućnostima i ograničenjima modela potražite na njegovoj kartici.

## Poboljšanje rezultata velikih jezičnih modela

S našim smo startup timom istražili različite vrste velikih jezičnih modela i platformu u oblaku (Microsoft Foundry) koja nam omogućuje usporedbu različitih modela, njihovo vrednovanje na testnim podacima, poboljšanje performansi i implementaciju na krajnjim točkama za zaključivanje.

No kada bi trebalo razmotriti fino podešavanje modela umjesto korištenja unaprijed treniranog modela? Postoje li drugi načini za poboljšanje performansi modela za određena radna opterećenja?

Tvrtke mogu primijeniti nekoliko pristupa kako bi dobile željene rezultate od velikog jezičnog modela. Pri implementaciji velikog jezičnog modela u produkciju možete odabrati različite vrste modela s različitim stupnjevima treniranja, složenosti, troškova i kvalitete. Evo nekoliko pristupa:

- **Oblikovanje upita uz kontekst**. Ideja je u upit uključiti dovoljno konteksta kako biste dobili odgovore koji su vam potrebni.

- **Generiranje potpomognuto dohvatom, RAG**. Vaši podaci mogu se, primjerice, nalaziti u bazi podataka ili na web-krajnjoj točki. Kako biste osigurali da ti podaci ili njihov podskup budu uključeni prilikom slanja upita, dohvatite relevantne podatke i dodajte ih u korisnikov upit.

- **Fino podešeni model**. U ovom slučaju dodatno ste trenirali model na vlastitim podacima, zbog čega je postao precizniji i bolje odgovara vašim potrebama, no to može biti skupo.

![Implementacija velikih jezičnih modela](../../../translated_images/hr/Deploy.18b2d27412ec8c02.webp?WT.mc_id=academic-105485-koreyst)

Izvor slike: [Četiri načina na koja poduzeća implementiraju velike jezične modele | Fiddler AI Blog](https://www.fiddler.ai/blog/four-ways-that-enterprises-deploy-llms?WT.mc_id=academic-105485-koreyst)

### Oblikovanje upita uz kontekst

Unaprijed trenirani veliki jezični modeli vrlo dobro obavljaju općenite zadatke obrade prirodnog jezika, čak i kada im se zada kratak upit, kao što je rečenica koju treba dovršiti ili pitanje – takozvano učenje „bez primjera”.

Međutim, što korisnik bolje oblikuje upit detaljnim zahtjevom i primjerima – odnosno kontekstom – to će odgovor biti točniji i bliži korisnikovim očekivanjima. U tom slučaju govorimo o učenju „s jednim primjerom” ako upit sadrži samo jedan primjer, odnosno o učenju „s nekoliko primjera” ako ih sadrži više.
Oblikovanje upita uz kontekst najisplativiji je pristup za početak.

### Generiranje potpomognuto dohvatom (RAG)

Veliki jezični modeli ograničeni su time što za generiranje odgovora mogu koristiti samo podatke na kojima su trenirani. To znači da ne znaju ništa o činjenicama koje su se dogodile nakon njihova treniranja i da ne mogu pristupiti nejavnim informacijama (kao što su podaci tvrtke).
To se može prevladati primjenom RAG-a, tehnike koja upit nadopunjuje vanjskim podacima u obliku dijelova dokumenata, uzimajući u obzir ograničenja duljine upita. To omogućuju alati za vektorske baze podataka (kao što je [Azure Vector Search](https://learn.microsoft.com/azure/search/vector-search-overview?WT.mc_id=academic-105485-koreyst)) koji dohvaćaju korisne dijelove iz različitih unaprijed definiranih izvora podataka i dodaju ih u kontekst upita.

Ova je tehnika vrlo korisna kada tvrtka nema dovoljno podataka, vremena ili resursa za fino podešavanje velikog jezičnog modela, ali ipak želi poboljšati performanse za određeno radno opterećenje i smanjiti rizik od haluciniranih, zastarjelih ili neutemeljenih odgovora.

### Fino podešeni model

Fino podešavanje proces je kojim se koristi prijenosno učenje kako bi se model „prilagodio” naknadnom zadatku ili rješavanju određenog problema. Za razliku od učenja s nekoliko primjera i RAG-a, ovim se postupkom generira novi model s ažuriranim težinama i pomacima. Potreban je skup primjera za treniranje, od kojih se svaki sastoji od jednog ulaza (upita) i pripadajućeg izlaza (dovršetka).
Ovaj bi pristup bio poželjan ako:

- **Upotrebljavate manje modele prilagođene zadatku**. Tvrtka želi fino podesiti manji model za usko definirani zadatak umjesto da opetovano šalje upite velikom najsuvremenijem modelu, čime dobiva isplativije i brže rješenje.

- **Važno je kašnjenje**. Kašnjenje je važno za određeni slučaj upotrebe, pa se ne mogu upotrebljavati vrlo dugi upiti, ili broj primjera iz kojih bi model trebao učiti ne stane u ograničenje duljine upita.

- **Prilagođavate stabilno ponašanje**. Tvrtka ima mnogo kvalitetnih primjera i želi da model dosljedno slijedi obrazac zadatka, format izlaza, ton ili stil specifičan za određenu domenu. Ako je glavni problem pristup novim činjenicama ili privatnom znanju koje se često mijenja, upotrijebite RAG umjesto da se oslanjate samo na fino podešavanje.

### Trenirani model

Treniranje velikog jezičnog modela od nule nedvojbeno je najteži i najsloženiji pristup, za koji su potrebne goleme količine podataka, stručni resursi i odgovarajuća računalna snaga. Ovu mogućnost treba razmotriti samo ako tvrtka ima slučaj upotrebe specifičan za određenu domenu i veliku količinu podataka usmjerenih na tu domenu.

## Provjera znanja

Koji bi pristup mogao biti dobar za poboljšanje rezultata koje generira veliki jezični model?

1. Oblikovanje upita uz kontekst
1. RAG
1. Fino podešeni model

O: Sva tri pristupa mogu pomoći. Za brza poboljšanja počnite s oblikovanjem upita i kontekstom, a RAG upotrijebite kada su modelu potrebne aktualne činjenice ili privatni poslovni podaci. Fino podešavanje odaberite kada imate dovoljno kvalitetnih primjera i želite da model dosljedno slijedi određeni zadatak, format, ton ili obrazac specifičan za određenu domenu.

## 🚀 Izazov

Saznajte više o tome kako možete [upotrijebiti RAG](https://learn.microsoft.com/azure/search/retrieval-augmented-generation-overview?WT.mc_id=academic-105485-koreyst) u svojoj tvrtki.

## Odlično ste obavili posao, nastavite učiti

Nakon što završite ovu lekciju, pogledajte našu [kolekciju materijala za učenje o generativnoj umjetnoj inteligenciji](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili produbljivati svoje znanje o generativnoj umjetnoj inteligenciji!

Prijeđite na lekciju 3, u kojoj ćemo razmotriti kako [odgovorno razvijati uz generativnu umjetnu inteligenciju](../03-using-generative-ai-responsibly/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->