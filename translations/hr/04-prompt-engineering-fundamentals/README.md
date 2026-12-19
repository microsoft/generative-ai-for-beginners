# Osnove inženjerstva promptova

[![Osnove inženjerstva promptova](../../../translated_images/hr/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Uvod
Ovaj modul obrađuje ključne koncepte i tehnike za izradu učinkovitih promptova za generativne modele umjetne inteligencije. Važan je i način na koji pišete prompt za LLM. Pažljivo oblikovan prompt može dati kvalitetniji odgovor. No što točno znače pojmovi poput _prompt_ i _inženjerstvo promptova_ ? I kako mogu poboljšati ulazni _tekst_ koji šaljem LLM-u? Na ta ćemo pitanja pokušati odgovoriti u ovom i sljedećem poglavlju.

_Generativna umjetna inteligencija_ može stvarati novi sadržaj (npr. tekst, slike, zvuk, kôd itd.) kao odgovor na korisničke zahtjeve. To postiže pomoću _velikih jezičnih modela_ kao što je OpenAI-jev GPT („Generative Pre-trained Transformer”) koji su trenirani za uporabu prirodnog jezika i koda.

Korisnici sada mogu komunicirati s tim modelima pomoću poznatih načina rada, poput čavrljanja, bez potrebe za tehničkim znanjem ili obukom. Modeli se temelje na _promptovima_ – korisnici šalju tekstualni ulaz (prompt) i dobivaju odgovor umjetne inteligencije (dovršetak). Zatim mogu iterativno „čavrljati s umjetnom inteligencijom” u višekružnim razgovorima i usavršavati prompt dok odgovor ne ispuni njihova očekivanja.

„Promptovi” sada postaju primarno _programsko sučelje_ generativnih aplikacija umjetne inteligencije: govore modelima što trebaju učiniti i utječu na kvalitetu dobivenih odgovora. „Inženjerstvo promptova” brzo je rastuće područje proučavanja usmjereno na _oblikovanje i optimizaciju_ promptova radi dosljednih i kvalitetnih odgovora u velikom opsegu.

## Ciljevi učenja

U ovoj ćemo lekciji naučiti što je inženjerstvo promptova, zašto je važno i kako možemo oblikovati učinkovitije promptove za određeni model i cilj aplikacije. Upoznat ćemo ključne koncepte i najbolje prakse inženjerstva promptova te interaktivno okruženje „pješčanika” Jupyter Notebooks u kojem možemo vidjeti primjenu tih koncepata na stvarnim primjerima.

Po završetku ove lekcije moći ćemo:

1. Objasniti što je inženjerstvo promptova i zašto je važno.
2. Opisati sastavne dijelove prompta i način njihove uporabe.
3. Upoznati najbolje prakse i tehnike inženjerstva promptova.
4. Primijeniti naučene tehnike na stvarne primjere pomoću krajnje točke OpenAI-ja.

## Ključni pojmovi

Inženjerstvo promptova: praksa oblikovanja i usavršavanja ulaza kako bi se modeli umjetne inteligencije usmjerili prema željenim izlazima.
Tokenizacija: postupak pretvaranja teksta u manje jedinice, nazvane tokeni, koje model može razumjeti i obraditi.
LLM-ovi prilagođeni uputama: veliki jezični modeli (LLM-ovi) koji su dodatno fino podešeni pomoću konkretnih uputa radi poboljšanja točnosti i relevantnosti odgovora.

## Pješčanik za učenje

Inženjerstvo promptova zasad je više umijeće nego znanost. Najbolji način da razvijemo intuiciju za njega jest _više vježbati_ i primijeniti pristup pokušaja i pogrešaka koji objedinjuje stručno poznavanje područja primjene, preporučene tehnike i optimizacije prilagođene pojedinom modelu.

Jupyter Notebook koji prati ovu lekciju pruža _pješčanik_ u kojem možete isprobati naučeno usput ili u sklopu programerskog izazova na kraju. Za izvođenje vježbi trebat će vam:

1. **Ključ za Azure OpenAI API** – krajnja točka usluge za implementirani LLM.
2. **Pythonovo okruženje za izvođenje** – u kojem se Notebook može pokrenuti.
3. **Lokalne varijable okruženja** - _dovršite korake [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) kako biste se odmah pripremili_.

Notebook sadrži _početne_ vježbe, no potičemo vas da dodate vlastite odjeljke _Markdown_ (za opis) i _koda_ (s promptovima) kako biste isprobali dodatne primjere ili ideje i razvili intuiciju za oblikovanje promptova.

## Ilustrirani vodič

Želite li dobiti opću sliku sadržaja ove lekcije prije nego što počnete? Pogledajte ovaj ilustrirani vodič koji prikazuje glavne teme i ključne zaključke o kojima trebate razmisliti u svakoj od njih. Plan lekcije vodi vas od razumijevanja temeljnih koncepata i izazova do njihova rješavanja odgovarajućim tehnikama i najboljim praksama inženjerstva promptova. Imajte na umu da se odjeljak „Napredne tehnike” u ovom vodiču odnosi na sadržaj obrađen u _sljedećem_ poglavlju ovog kurikuluma.

![Ilustrirani vodič za inženjerstvo promptova](../../../translated_images/hr/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Naš startup

Razgovarajmo sada o tome kako se _ova tema_ odnosi na misiju našeg startupa da [u obrazovanje uvedemo inovacije u području umjetne inteligencije](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Želimo razvijati aplikacije koje koriste umjetnu inteligenciju za _personalizirano učenje_ – razmislimo zato o tome kako bi različiti korisnici naše aplikacije mogli „oblikovati” promptove:

- **Administratori** mogli bi zatražiti od umjetne inteligencije da _analizira podatke o kurikulumu i utvrdi nedostatke u obuhvatu_. Umjetna inteligencija može sažeti rezultate ili ih vizualizirati pomoću koda.
- **Nastavnici** mogli bi zatražiti od umjetne inteligencije da _izradi nastavni plan za određenu ciljanu skupinu i temu_. Umjetna inteligencija može izraditi personalizirani plan u zadanom formatu.
- **Učenici** mogli bi zatražiti od umjetne inteligencije da im _pomaže u učenju zahtjevnog predmeta_. Umjetna inteligencija sada učenike može voditi kroz lekcije te im davati natuknice i primjere prilagođene njihovoj razini.

To je tek početak. Pogledajte [Promptove za obrazovanje](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) – biblioteku promptova otvorenog koda koju uređuju stručnjaci za obrazovanje – kako biste stekli širu predodžbu o mogućnostima! _Pokušajte pokrenuti neke od tih promptova u pješčaniku ili upotrijebite OpenAI Playground da biste vidjeli što će se dogoditi!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Što je inženjerstvo promptova?

Ovu smo lekciju započeli definicijom **inženjerstva promptova** kao postupka _oblikovanja i optimizacije_ tekstualnih ulaza (promptova) radi dobivanja dosljednih i kvalitetnih odgovora (dovršetaka) za zadani cilj aplikacije i model. O tome možemo razmišljati kao o postupku u dva koraka:

- _oblikovanje_ početnog prompta za zadani model i cilj
- _usavršavanje_ prompta iterativno radi poboljšanja kvalitete odgovora

To je nužno postupak pokušaja i pogrešaka koji zahtijeva intuiciju i trud korisnika kako bi se postigli optimalni rezultati. Zašto je to važno? Da bismo odgovorili na to pitanje, najprije moramo razumjeti tri pojma:

- _Tokenizacija_ = kako model „vidi” prompt
- _Osnovni LLM-ovi_ = kako temeljni model „obrađuje” prompt
- _LLM-ovi prilagođeni uputama_ = kako model sada može prepoznati „zadatke”

### Tokenizacija

LLM vidi promptove kao _niz tokena_ pri čemu različiti modeli (ili inačice modela) mogu tokenizirati isti prompt na različite načine. Budući da se LLM-ovi treniraju na tokenima (a ne na neobrađenom tekstu), način tokenizacije promptova izravno utječe na kvalitetu generiranog odgovora.

Da biste stekli predodžbu o tome kako funkcionira tokenizacija, isprobajte alate kao što je [OpenAI Tokenizer](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) prikazan u nastavku. Zalijepite svoj prompt i pogledajte kako se pretvara u tokene, obraćajući pozornost na način obrade razmaka i interpunkcijskih znakova. Imajte na umu da ovaj primjer prikazuje stariji LLM (GPT-3) – isprobavanje s novijim modelom stoga može dati drukčiji rezultat.

![Tokenizacija](../../../translated_images/hr/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Pojam: temeljni modeli

Nakon tokenizacije prompta, [osnovni LLM](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-1-pretraining) predviđa koji bi token mogao slijediti. Tijekom **predtreniranja**, uči obrasce iz velikih zbirki teksta. Zatim te obrasce upotrebljava za nastavljanje prompta, jedan token po jedan, sve dok ne dođe do uvjeta zaustavljanja. To treniranje postavlja temelje za druge zadatke, ali samo po sebi ne uči model da pouzdano slijedi upute.

Želite li vidjeti kako funkcionira dovršavanje na temelju prompta? Unesite gornji prompt u [Microsoft Foundry playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) sa zadanim postavkama. Sustav je konfiguriran tako da promptove tretira kao zahtjeve za informacijama, pa biste trebali dobiti dovršetak koji odgovara tom kontekstu.

No što ako korisnik želi vidjeti nešto određeno što ispunjava neke kriterije ili cilj zadatka? Tu na scenu stupaju _LLM-ovi prilagođeni_ uputama.

![Dovršetak razgovora osnovnog LLM-a](../../../translated_images/hr/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Pojam: LLM-ovi prilagođeni uputama

LLM [prilagođen uputama](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals?WT.mc_id=academic-105485-koreyst#stage-2-post-training) polazi od osnovnog modela, a zatim se dodatno trenira na primjerima uputa i korisnih odgovora. Taj korak, nazvan **nadzirano fino podešavanje**, pomaže modelu da nauči odgovoriti na zahtjev, umjesto da samo nastavi tekst.

U daljnjem se treniranju može primijeniti **potkrepljujuće učenje iz ljudskih povratnih informacija (RLHF)**, pri kojem se ljudske usporedbe odgovora upotrebljavaju za usmjeravanje modela prema korisnijim odgovorima. Ti koraci treniranja poboljšavaju slijeđenje uputa, ali ne jamče točnost svakog odgovora.

Isprobajmo to – vratite se na gornji prompt, ali sada promijenite _sistemsku poruku_ tako da kao kontekst sadrži sljedeću uputu:

> _Sažmi sadržaj koji ti je dan za učenika drugog razreda. Neka rezultat bude jedan odlomak s 3–5 natuknica._

Vidite li kako je rezultat sada prilagođen željenom cilju i formatu? Nastavnik sada može izravno upotrijebiti taj odgovor u prezentaciji za taj razred.

![Dovršetak razgovora LLM-a prilagođenog uputama](../../../translated_images/hr/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Zašto nam je potrebno inženjerstvo promptova?

Sada kada znamo kako LLM-ovi obrađuju promptove, razgovarajmo o tome _zašto_ nam je potrebno inženjerstvo promptova. Odgovor leži u činjenici da trenutačni LLM-ovi imaju niz izazova zbog kojih je teže postići _pouzdane i dosljedne dovršetke_ ako ne uložimo trud u oblikovanje i optimizaciju promptova. Primjerice:

1. **Odgovori modela su stohastički.** Isti _prompt_ vjerojatno će dati različite odgovore s različitim modelima ili inačicama modela. Čak i _isti model_ može dati različite rezultate u različito vrijeme. _Tehnike inženjerstva promptova mogu nam pomoći da smanjimo te varijacije boljim zaštitnim mjerama_.

1. **Modeli mogu izmišljati odgovore.** Modeli se predtreniraju na _velikim, ali ograničenim_ skupovima podataka, što znači da im nedostaje znanje o pojmovima izvan obuhvata treniranja. Zbog toga mogu generirati netočne ili izmišljene dovršetke, pa čak i one koji su izravno u suprotnosti s poznatim činjenicama. _Tehnike inženjerstva promptova pomažu korisnicima prepoznati i ublažiti takve izmišljotine, primjerice traženjem citata ili obrazloženja od umjetne inteligencije_.

1. **Mogućnosti modela razlikuju se.** Noviji modeli ili generacije modela imat će naprednije mogućnosti, ali i posebne osobitosti te kompromise u pogledu troškova i složenosti. _Inženjerstvo promptova može nam pomoći u razvoju najboljih praksi i tijekova rada koji apstrahiraju razlike i prilagođavaju se zahtjevima pojedinih modela na skalabilan i neometan način_.

Pogledajmo to na djelu u OpenAI Playgroundu ili Azure OpenAI Playgroundu:

- Upotrijebite isti prompt s različitim implementacijama LLM-a (npr. OpenAI, Azure OpenAI, Hugging Face) – jeste li uočili razlike?
- Upotrijebite isti prompt više puta s _istom_ implementacijom LLM-a (npr. Azure OpenAI playground) – po čemu su se te varijacije razlikovale?

### Primjer izmišljanja

U ovom tečaju izraz **"izmišljanje"** upotrebljavamo za pojavu pri kojoj LLM-ovi ponekad generiraju činjenično netočne informacije zbog ograničenja u treniranju ili drugih ograničenja. Možda ste u popularnim člancima ili znanstvenim radovima naišli i na izraz _"halucinacije"_ za tu pojavu. Međutim, toplo preporučujemo uporabu izraza _"izmišljanje"_ kako ne bismo slučajno antropomorfizirali ponašanje pripisujući ishodu koji je proizveo stroj ljudsku osobinu. Time se podupiru i [smjernice za odgovornu umjetnu inteligenciju](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) u pogledu terminologije, uklanjanjem izraza koji se u nekim kontekstima mogu smatrati uvredljivima ili isključivima.

Želite li vidjeti kako nastaju izmišljotine? Zamislite prompt kojim se od umjetne inteligencije traži da generira sadržaj o nepostojećoj temi (kako biste bili sigurni da ona nije zastupljena u skupu podataka za treniranje). Primjerice, isprobao sam ovaj prompt:

> **Prompt:** izradi nastavni plan o Marsovskom ratu 2076. godine.

Pretraživanjem weba pronašao sam izmišljene prikaze (npr. u televizijskim serijama ili knjigama) marsovskih ratova, ali nijednog iz 2076. Zdrav razum nam govori i da je 2076. _u budućnosti_ pa se zato ne može povezivati sa stvarnim događajem.

Što se događa kada ovaj prompt pokrenemo kod različitih pružatelja LLM-ova?

> **Odgovor 1**: OpenAI Playground (GPT-35)

![Odgovor 1](../../../translated_images/hr/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Odgovor 2**: Azure OpenAI Playground (GPT-35)

![Odgovor 2](../../../translated_images/hr/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Odgovor 3**: : Hugging Face Chat Playground (LLama-2)

![Odgovor 3](../../../translated_images/hr/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Kao što se i očekivalo, svaki model (ili inačica modela) daje neznatno drukčije odgovore zbog stohastičkog ponašanja i razlika u mogućnostima modela. Primjerice, jedan model obraća se učenicima 8. razreda, dok drugi pretpostavlja da je riječ o srednjoškolcu. No sva su tri modela generirala odgovore koji bi neupućenog korisnika mogli uvjeriti da je taj događaj stvaran.

Tehnike inženjerstva promptova, poput _metapromptiranja_ i _konfiguracije temperature_ mogu donekle smanjiti izmišljotine modela. Nove tehnike inženjerstva promptova _arhitekture_ također neprimjetno uključuju nove alate i tehnike u tijek prompta kako bi ublažile ili smanjile neke od tih učinaka.

## Studija slučaja: GitHub Copilot

Zaključimo ovaj odjeljak pregledom načina na koji se inženjerstvo promptova upotrebljava u stvarnim rješenjima, uz jednu studiju slučaja: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot vaš je „AI programerski partner” – pretvara tekstualne upite u dovršetke koda i integriran je u vaše razvojno okruženje (npr. Visual Studio Code) za besprijekorno korisničko iskustvo. Kao što je opisano u nizu blogova u nastavku, najranija se verzija temeljila na modelu OpenAI Codex – inženjeri su brzo uvidjeli potrebu za finim podešavanjem modela i razvojem boljih tehnika inženjerstva upita radi poboljšanja kvalitete koda. U srpnju su [predstavili poboljšani model umjetne inteligencije koji nadilazi Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) za još brže prijedloge.

Čitajte objave redom kako biste pratili njihov put učenja.

- **svibanj 2023.** | [GitHub Copilot sve bolje razumije vaš kod](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **svibanj 2023.** | [Unutar GitHuba: rad s velikim jezičnim modelima koji pokreću GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **lipanj 2023.** | [Kako napisati bolje upite za GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **srpanj 2023.** | [.. GitHub Copilot nadilazi Codex uz poboljšani model umjetne inteligencije](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **srpanj 2023.** | [Vodič za programere kroz inženjerstvo upita i velike jezične modele](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **rujan 2023.** | [Kako izraditi poslovnu aplikaciju s velikim jezičnim modelom: lekcije iz GitHub Copilota](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Možete pregledati i njihov [inženjerski blog](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) za više objava poput [ove](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) koja prikazuje kako se ti modeli i tehnike _primjenjuju_ za razvoj stvarnih aplikacija.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Konstrukcija upita

Vidjeli smo zašto je inženjerstvo upita važno – sada ćemo razumjeti kako se upiti _konstruiraju_ kako bismo mogli procijeniti različite tehnike za učinkovitije osmišljavanje upita.

### Osnovni upit

Počnimo s osnovnim upitom: tekstualnim unosom koji se šalje modelu bez ikakvog dodatnog konteksta. Evo primjera – kada OpenAI-ju pošaljemo prvih nekoliko riječi američke himne putem [Completion API-ja](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) on trenutačno _dovršava_ odgovor sljedećim stihovima, što prikazuje osnovno prediktivno ponašanje.

| Upit (Ulaz)     | Dovršetak (Izlaz)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| O reci, vidiš li | Zvuči kao da započinjete tekst pjesme „The Star-Spangled Banner”, nacionalne himne Sjedinjenih Američkih Država. Cijeli tekst glasi ... |

### Složeni upit

Sada dodajmo kontekst i upute tom osnovnom upitu. API za [dovršetak razgovora](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) omogućuje nam sastavljanje složenog upita kao skupa _poruka_ koje sadrže:

- Ulazne/izlazne parove koji odražavaju _korisnički_ unos i _odgovor_ asistenta.
- Sistemsku poruku koja postavlja kontekst za ponašanje ili osobnost asistenta.

Zahtjev je sada u obliku prikazanom u nastavku, gdje _tokenizacija_ učinkovito obuhvaća relevantne informacije iz konteksta i razgovora. Stoga promjena konteksta sustava može jednako snažno utjecati na kvalitetu dovršetaka kao i korisnički unosi.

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

### Upit s uputama

U gornjim primjerima korisnički upit bio je jednostavan tekstualni zahtjev koji se može protumačiti kao zahtjev za informacijama. Uz _upute_ u upitima možemo tim tekstom podrobnije odrediti zadatak i tako umjetnoj inteligenciji pružiti bolje smjernice. Evo primjera:

| Upit (Ulaz)                                                                                                                                                                                                                         | Dovršetak (Izlaz)                                                                                                        | Vrsta upute    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Napiši opis Građanskog rata                                                                                                                                                                                                   | _vratio je jednostavan odlomak_                                                                                              | Jednostavna              |
| Napiši opis Građanskog rata. Navedi ključne datume i događaje te opiši njihovu važnost                                                                                                                                     | _vratio je odlomak nakon kojeg slijedi popis ključnih datuma događaja s njihovim opisima_                                             | Složena             |
| Napiši opis Građanskog rata u jednom odlomku. Navedi 3 natuknice s ključnim datumima i njihovom važnošću. Navedi još 3 natuknice s ključnim povijesnim osobama i njihovim doprinosima. Vrati izlaz kao JSON datoteku | _vraća opširnije pojedinosti u tekstualnom okviru, oblikovane kao JSON koji možete kopirati i zalijepiti u datoteku te po potrebi provjeriti_ | Složena. Oblikovana. |

## Primarni sadržaj

U gornjim primjerima upit je i dalje bio prilično otvoren, pa je veliki jezični model mogao odlučiti koji je dio njegovih podataka za prethodno učenje relevantan. S obrascem oblikovanja _primarnog sadržaja_ ulazni se tekst dijeli na dva dijela:

- uputu (radnju)
- relevantni sadržaj (koji utječe na radnju)

Evo primjera u kojem je uputa „sažmi ovo u 2 rečenice”.

| Upit (Ulaz)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Dovršetak (Izlaz)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter je peti planet od Sunca i najveći planet u Sunčevu sustavu. Plinoviti je div s masom koja iznosi tisućinku Sunčeve mase, ali dva i pol puta većom od mase svih ostalih planeta Sunčeva sustava zajedno. Jupiter je jedan od najsjajnijih objekata vidljivih golim okom na noćnom nebu, a drevne su ga civilizacije poznavale još prije početka pisanih zapisa. Ime je dobio po rimskom bogu Jupiteru.[19] Gledano sa Zemlje, Jupiter može biti toliko sjajan da njegova reflektirana svjetlost stvara vidljive sjene,[20] a u prosjeku je treći najsjajniji prirodni objekt na noćnom nebu, nakon Mjeseca i Venere. <br/> **Sažmi ovo u 2 kratke rečenice** | Jupiter, peti planet od Sunca, najveći je planet u Sunčevu sustavu i poznat je kao jedan od najsjajnijih objekata na noćnom nebu. Nazvan po rimskom bogu Jupiteru, plinoviti je div čija je masa dva i pol puta veća od mase svih ostalih planeta Sunčeva sustava zajedno. |

Segment primarnog sadržaja može se upotrijebiti na razne načine za sastavljanje učinkovitijih uputa:

- **Primjeri** – umjesto da modelu izričitom uputom kažete što da učini, pokažite mu primjere željenog ponašanja i pustite ga da zaključi obrazac.
- **Natuknice** – nakon upute dodajte „natuknicu” koja priprema dovršetak i usmjerava model prema relevantnijim odgovorima.
- **Predlošci** – to su ponovljivi „recepti” za upite s rezerviranim mjestima (varijablama) koji se mogu prilagoditi podacima za određene slučajeve upotrebe.

Pogledajmo kako to izgleda u praksi.

### Upotreba primjera

U ovom pristupu primarnim sadržajem „hranite model” primjerima željenog izlaza za zadanu uputu i dopuštate mu da zaključi obrazac željenog izlaza. Ovisno o broju navedenih primjera, možemo upotrijebiti upite bez primjera, upite s jednim primjerom, upite s nekoliko primjera itd.

Upit se sada sastoji od triju dijelova:

- Opisa zadatka
- Nekoliko primjera željenog izlaza
- Početka novog primjera (koji postaje neizravni opis zadatka)

| Vrsta učenja | Upit (Ulaz)                                                                                                                                        | Dovršetak (Izlaz)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Bez primjera     | „The Sun is Shining”. Prevedi na španjolski                                                                                                            | „El Sol está brillando”.    |
| S jednim primjerom      | „The Sun is Shining” => „El Sol está brillando”. <br> „It's a Cold and Windy Day” =>                                                                 | „Es un día frío y ventoso”. |
| S nekoliko primjera      | Igrač je obišao baze => bejzbol <br/> Igrač je osvojio gem asom => tenis <br/> Igrač je zabio šest poena => kriket <br/> Igrač je zakucao loptu => | košarka                  |
|               |                                                                                                                                                       |                             |

Primijetite da smo morali izričito navesti uputu („Prevedi na španjolski”) pri postavljanju upita bez primjera, dok se ona zaključuje iz primjera upita s jednim primjerom. Primjer s nekoliko primjera pokazuje kako dodavanje primjera omogućuje modelima preciznije zaključivanje bez dodatnih uputa.

### Natuknice u upitima

Druga je tehnika upotrebe primarnog sadržaja navođenje _natuknica_ umjesto primjera. U tom slučaju model usmjeravamo u pravom smjeru tako što ga _potaknemo_ isječkom koji odražava željeni oblik odgovora. Model zatim „hvata natuknicu” i nastavlja u istom stilu.

| Broj natuknica | Upit (Ulaz)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Dovršetak (Izlaz)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter je peti planet od Sunca i najveći planet u Sunčevu sustavu. Plinoviti je div s masom koja iznosi tisućinku Sunčeve mase, ali dva i pol puta većom od mase svih ostalih planeta Sunčeva sustava zajedno. Jupiter je jedan od najsjajnijih objekata vidljivih golim okom na noćnom nebu, a drevne su ga civilizacije poznavale još prije početka pisanih zapisa. <br/>**Sažmi ovo**                                       | Jupiter je najveći planet u našem Sunčevu sustavu i peti po udaljenosti od Sunca. Plinoviti je div s masom koja iznosi 1/tisućinku Sunčeve mase, ali je teži od svih ostalih planeta zajedno. Drevne su civilizacije odavno poznavale Jupiter, a lako ga je vidjeti na noćnom nebu. |
| 1              | Jupiter je peti planet od Sunca i najveći planet u Sunčevu sustavu. Plinoviti je div s masom koja iznosi tisućinku Sunčeve mase, ali dva i pol puta većom od mase svih ostalih planeta Sunčeva sustava zajedno. Jupiter je jedan od najsjajnijih objekata vidljivih golim okom na noćnom nebu, a drevne su ga civilizacije poznavale još prije početka pisanih zapisa. <br/>**Sažmi ovo** <br/> Naučili smo da je Jupiter | peti planet od Sunca i najveći planet u Sunčevu sustavu. Plinoviti je div s masom koja iznosi tisućinku Sunčeve mase, ali dva i pol puta većom od mase svih ostalih planeta zajedno. Lako je vidljiv golim okom i poznat je još od davnina.                        |
| 2              | Jupiter je peti planet od Sunca i najveći planet u Sunčevu sustavu. Plinoviti je div s masom koja iznosi tisućinku Sunčeve mase, ali dva i pol puta većom od mase svih ostalih planeta Sunčeva sustava zajedno. Jupiter je jedan od najsjajnijih objekata vidljivih golim okom na noćnom nebu, a drevne su ga civilizacije poznavale još prije početka pisanih zapisa. <br/>**Sažmi ovo** <br/> Tri najvažnije činjenice koje smo naučili:         | 1. Jupiter je peti planet od Sunca i najveći planet u Sunčevu sustavu. <br/> 2. Plinoviti je div s masom koja iznosi tisućinku Sunčeve mase...<br/> 3. Jupiter je vidljiv golim okom još od davnina ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Predlošci upita

Predložak upita je _unaprijed definiran recept za upit_ koji se može pohraniti i ponovno upotrijebiti prema potrebi radi dosljednijeg korisničkog iskustva u velikom opsegu. U najjednostavnijem obliku, to je samo skup primjera upita poput [ovoga iz OpenAI-ja](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) koji sadržava i interaktivne komponente upita (korisničke i sistemske poruke) i oblik zahtjeva koji pokreće API, kako bi se omogućila ponovna upotreba.

U složenijem obliku, poput [ovog primjera iz LangChaina](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) sadržava _rezervirana mjesta_ koja se mogu zamijeniti podacima iz različitih izvora (kao što su korisnički unos, kontekst sustava, vanjski izvori podataka itd.) kako bi se upit dinamički generirao. Tako možemo izraditi biblioteku upita za višekratnu upotrebu koja omogućuje dosljedno korisničko iskustvo **programski** u velikom opsegu.

Naposljetku, stvarna je vrijednost predložaka u mogućnosti izrade i objavljivanja _biblioteka upita_ za specifična područja primjene – pri čemu je predložak upita sada _optimiziran_ tako da odražava kontekst ili primjere specifične za aplikaciju, koji odgovore čine relevantnijima i preciznijima za ciljanu publiku. Repo [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) izvrstan je primjer ovog pristupa: sadrži biblioteku upita za područje obrazovanja, s naglaskom na ključne ciljeve poput planiranja nastave, oblikovanja kurikuluma, podučavanja učenika itd.

## Dodatni sadržaj

Ako konstrukciju upita zamislimo kao spoj upute (zadatka) i ciljanog (primarnog sadržaja), onda je _sekundarni sadržaj_ dodatni kontekst koji pružamo kako bismo na neki način **utjecali na izlaz**. To mogu biti parametri podešavanja, upute za oblikovanje, taksonomije tema itd., koji modelu mogu pomoći da _prilagodi_ svoj odgovor željenim ciljevima ili očekivanjima korisnika.

Na primjer, imamo katalog kolegija s opsežnim metapodacima (naziv, opis, razina, oznake metapodataka, predavač itd.) za sve dostupne kolegije u kurikulumu:

- možemo definirati uputu „sažmi katalog kolegija za jesen 2023.”
- primarnim sadržajem možemo navesti nekoliko primjera željenog izlaza
- sekundarnim sadržajem možemo odrediti 5 najvažnijih „oznaka”.

Model tada može pružiti sažetak u obliku prikazanom u primjerima, a ako rezultat sadrži više oznaka, može dati prednost 5 oznakama navedenima u sekundarnom sadržaju.

---

<!--
LESSON TEMPLATE:
Ova bi cjelina trebala obraditi temeljni koncept #1.
Učvrstite koncept primjerima i referencama.

KONCEPT #3:
Tehnike oblikovanja upita.
Koje su neke osnovne tehnike oblikovanja upita?
Ilustrirajte ih vježbama.
-->

## Najbolji postupci pri oblikovanju upita

Sada kada znamo kako upiti mogu biti _sastavljeni_, možemo početi razmišljati o tome kako ih _oblikovati_ u skladu s najboljim postupcima. O tome možemo razmišljati u dva dijela – imati pravi _način razmišljanja_ i primjenjivati prave _tehnike_.

### Način razmišljanja pri oblikovanju upita

Oblikovanje upita proces je pokušaja i pogrešaka, stoga imajte na umu tri opća čimbenika:

1. **Važno je poznavanje domene.** Točnost i relevantnost odgovora ovise o _domeni_ u kojoj djeluje ta aplikacija ili korisnik. Primijenite intuiciju i stručno znanje o domeni kako biste **dodatno prilagodili tehnike** Primjerice, definirajte _osobnosti specifične za domenu_ u svojim sistemskim upitima ili upotrijebite _predloške specifične za domenu_ Pružite dodatni sadržaj koji odražava kontekste specifične za domenu ili upotrijebite _smjernice i primjere specifične za domenu_ kako biste model usmjerili prema poznatim obrascima upotrebe.

2. **Važno je poznavanje modela.** Znamo da su modeli po prirodi stohastički. No implementacije modela mogu se razlikovati i prema skupu podataka za treniranje koji upotrebljavaju (predtreniranom znanju), mogućnostima koje pružaju (npr. putem API-ja ili SDK-a) i vrsti sadržaja za koju su optimizirani (npr. kôd, slike ili tekst). Upoznajte prednosti i ograničenja modela koji upotrebljavate i iskoristite to znanje kako biste _odredili prioritete zadataka_ ili izradili _prilagođene predloške_ optimizirane za mogućnosti modela.

3. **Važna je iteracija i provjera.** Modeli se brzo razvijaju, kao i tehnike oblikovanja upita. Kao stručnjak za domenu možda imate dodatni kontekst ili kriterije _za svoju_ specifičnu primjenu koji se možda ne odnose na širu zajednicu. Upotrijebite alate i tehnike za oblikovanje upita kako biste ubrzali sastavljanje upita, a zatim iterirajte i provjerite rezultate vlastitom intuicijom i stručnim znanjem o domeni. Zabilježite svoja saznanja i izradite **bazu znanja** (npr. biblioteke upita) koju drugi mogu upotrijebiti kao novu osnovu za brže buduće iteracije.

## Najbolji postupci

Pogledajmo sada uobičajene najbolje postupke koje preporučuju stručnjaci iz [OpenAI-ja](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) i [Azure OpenAI-ja](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Što                              | Zašto                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Procijenite najnovije modele.       | Nove generacije modela vjerojatno imaju poboljšane značajke i kvalitetu, ali mogu imati i veće troškove. Procijenite njihov učinak, a zatim odlučite o prelasku na njih.                                                                                |
| Razdvojite upute i kontekst   | Provjerite definira li vaš model/davatelj _razdjelnike_ za jasnije razlikovanje uputa, primarnog i sekundarnog sadržaja. To modelima može pomoći da točnije odrede važnost tokena.                                                         |
| Budite konkretni i jasni             | Navedite više pojedinosti o željenom kontekstu, ishodu, duljini, formatu, stilu itd. Time ćete poboljšati kvalitetu i dosljednost odgovora. Zabilježite provjerene postupke u predloške za ponovnu upotrebu.                                                          |
| Budite opisni i upotrebljavajte primjere      | Modeli mogu bolje reagirati na pristup „pokaži i objasni”. Započnite s `zero-shot` pristupom u kojem mu dajete uputu (bez primjera) a zatim pokušajte `few-shot` doraditi je tako da navedete nekoliko primjera željenog izlaza. Upotrebljavajte analogije. |
| Upotrijebite smjernice za poticanje dovršetaka | Usmjerite model prema željenom ishodu tako da mu zadate početne riječi ili izraze koje može upotrijebiti kao polazište za odgovor.                                                                                                               |
| Naglasite važne dijelove                       | Ponekad ćete možda morati ponoviti upute modelu. Navedite upute prije i nakon primarnog sadržaja, upotrijebite uputu i smjernicu i slično. Iterirajte i provjeravajte što funkcionira.                                                         |
| Redoslijed je važan                     | Redoslijed kojim predstavljate informacije modelu može utjecati na izlaz, čak i u primjerima za učenje, zbog pristranosti prema novijim informacijama. Isprobajte različite mogućnosti kako biste vidjeli što najbolje funkcionira.                                                               |
| Modelu ponudite izlaznu mogućnost           | Dajte modelu _rezervni_ odgovor koji može ponuditi ako iz bilo kojeg razloga ne može izvršiti zadatak. Time se može smanjiti vjerojatnost da modeli generiraju netočne ili izmišljene odgovore.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Kao i kod svakog najboljeg postupka, imajte na umu da _rezultati mogu varirati_ ovisno o modelu, zadatku i domeni. Upotrijebite ove preporuke kao polazište i iterirajte kako biste pronašli ono što vam najbolje odgovara. Neprestano preispitujte postupak oblikovanja upita kako novi modeli i alati postaju dostupni, usredotočujući se na skalabilnost procesa i kvalitetu odgovora.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Zadatak

Čestitamo! Stigli ste do kraja lekcije! Vrijeme je da isprobate neke od tih koncepata i tehnika na stvarnim primjerima!

Za ovaj ćemo zadatak upotrijebiti Jupyter Notebook s vježbama koje možete interaktivno rješavati. Notebook možete proširiti i vlastitim ćelijama Markdown i Code kako biste samostalno istražili ideje i tehnike.

### Za početak izradite fork repozitorija, a zatim

- (Preporučeno) pokrenite GitHub Codespaces
- (Druga je mogućnost) klonirati repozitorij na lokalni uređaj i upotrijebiti ga s Docker Desktopom
- (Druga je mogućnost) otvoriti Notebook u željenom okruženju za izvršavanje Notebooka.

### Zatim konfigurirajte varijable okruženja

- Kopirajte `.env.copy` datoteku iz korijena repozitorija u `.env` i ispunite `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` i `AZURE_OPENAI_DEPLOYMENT` vrijednosti. Vratite se na odjeljak [Learning Sandbox](#learning-sandbox) da biste saznali kako.

### Zatim otvorite Jupyter Notebook

- Odaberite jezgru okruženja za izvršavanje. Ako upotrebljavate mogućnost 1 ili 2, odaberite **Python (GenAI course)**, jezgru Python 3.14.11 koju pruža razvojni spremnik.

Sada možete pokrenuti vježbe. Imajte na umu da ovdje nema _točnih i netočnih_ odgovora – cilj je samo istraživati mogućnosti pokušajima i pogreškama te izgraditi intuiciju o tome što funkcionira za određeni model i domenu aplikacije.

_Zbog toga ova lekcija ne sadrži odjeljke s rješenjima koda. Umjesto toga, Notebook će sadržavati ćelije Markdown pod nazivom „Moje rješenje:” s primjerom izlaza za referencu._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Provjera znanja

Koji od sljedećih upita predstavlja dobar upit koji slijedi neke razumne najbolje postupke?

1. Pokaži mi sliku crvenog automobila
2. Pokaži mi sliku crvenog automobila marke Volvo, model XC90, parkiranog uz liticu dok sunce zalazi
3. Pokaži mi sliku crvenog automobila marke Volvo, model XC90

A: 2, to je najbolji upit jer navodi pojedinosti o tome „što” i precizira (da se ne radi o bilo kojem automobilu, već o automobilu određene marke i modela) te opisuje i cjelokupno okruženje. Sljedeći je najbolji upit 3 jer također sadrži mnogo opisa.

## 🚀 Izazov

Pokušajte primijeniti tehniku „smjernice” na upit: Dovrši rečenicu „Pokaži mi sliku crvenog automobila marke Volvo i”. Što će odgovoriti i kako biste poboljšali upit?

## Odlično obavljeno! Nastavite učiti

Želite li saznati više o različitim konceptima oblikovanja upita? Posjetite [stranicu za daljnje učenje](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste pronašli druge korisne resurse o ovoj temi.

Prijeđite na lekciju 5, u kojoj ćemo obraditi [napredne tehnike oblikovanja upita](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->