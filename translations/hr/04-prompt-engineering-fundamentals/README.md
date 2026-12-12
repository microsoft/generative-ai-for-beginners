# Osnove inženjeringa upita

[![Osnove inženjeringa upita](../../../translated_images/hr/04-lesson-banner.a2c90deba7fedacd.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/GElCu2kUlRs?si=qrXsBvXnCW12epb8)

## Uvod
Ovaj modul obrađuje ključne koncepte i tehnike za izradu učinkovitih upita za generativne modele umjetne inteligencije. Važno je i kako sastavite upit koji šaljete LLM-u. Pažljivo oblikovan upit može polučiti kvalitetniji odgovor. No što točno znače pojmovi kao što su _upit_ i _inženjering upita_ ? I kako mogu poboljšati _ulaz_ upita koji šaljem LLM-u? To su pitanja na koja ćemo pokušati odgovoriti u ovom i sljedećem poglavlju.

_Generativna umjetna inteligencija_ može stvarati novi sadržaj (npr. tekst, slike, zvuk, kod itd.) kao odgovor na korisničke zahtjeve. To postiže pomoću _velikih jezičnih modela_ kao što je OpenAI-jev GPT („Generative Pre-trained Transformer”) koji se treniraju za rad s prirodnim jezikom i kodom.

Korisnici sada mogu komunicirati s tim modelima putem poznatih načina rada, poput razgovora, bez potrebe za tehničkim znanjem ili obukom. Modeli se temelje na _upitima_ — korisnici šalju tekstualni unos (upit) i dobivaju odgovor umjetne inteligencije (dovršetak). Zatim mogu iterativno „razgovarati s umjetnom inteligencijom” kroz više izmjena, usavršavajući upit dok odgovor ne ispuni njihova očekivanja.

„Upiti” sada postaju primarno _programsko sučelje_ za generativne aplikacije umjetne inteligencije: govore modelima što trebaju učiniti i utječu na kvalitetu dobivenih odgovora. „Inženjering upita” brzo je rastuće područje proučavanja usmjereno na _oblikovanje i optimizaciju_ upita radi dosljednih i kvalitetnih odgovora u velikom opsegu.

## Ciljevi učenja

U ovoj lekciji naučit ćemo što je inženjering upita, zašto je važan i kako možemo sastaviti učinkovitije upite za određeni model i cilj aplikacije. Upoznat ćemo ključne koncepte i najbolje prakse inženjeringa upita te naučiti o interaktivnom okruženju „sandbox” u Jupyter Notebooksu, u kojem ćemo vidjeti primjenu tih koncepata na konkretnim primjerima.

Do kraja ove lekcije moći ćemo:

1. Objasniti što je inženjering upita i zašto je važan.
2. Opisati sastavne dijelove upita i način na koji se koriste.
3. Naučiti najbolje prakse i tehnike inženjeringa upita.
4. Primijeniti naučene tehnike na konkretne primjere koristeći krajnju točku OpenAI-ja.

## Ključni pojmovi

Inženjering upita: praksa osmišljavanja i dorade unosa kako bi se modeli umjetne inteligencije usmjerili na željene rezultate.
Tokenizacija: postupak pretvaranja teksta u manje jedinice, nazvane tokeni, koje model može razumjeti i obraditi.
LLM-ovi prilagođeni uputama: veliki jezični modeli (LLM-ovi) koji su dodatno prilagođeni posebnim uputama radi veće točnosti i relevantnosti odgovora.

## Okruženje za učenje

Inženjering upita trenutačno je više umjetnost nego znanost. Najbolji način da razvijemo osjećaj za njega jest _više vježbati_ i primjenjivati pristup pokušaja i pogrešaka koji objedinjuje stručnost u području primjene s preporučenim tehnikama i optimizacijama prilagođenima modelu.

Jupyter Notebook priložen ovoj lekciji nudi _sandbox_ okruženje u kojem možete isprobati naučeno — usput ili u sklopu programerskog izazova na kraju. Za izvođenje vježbi trebat će vam:

1. **API ključ za Azure OpenAI** — krajnja točka usluge za implementirani LLM.
2. **Pythonovo okruženje za izvođenje** u kojem se Notebook može pokrenuti.
3. **Lokalne varijable okruženja** - _dovršite [SETUP](./../00-course-setup/02-setup-local.md?WT.mc_id=academic-105485-koreyst) korake kako biste se pripremili_.

Notebook sadrži _početne_ vježbe, no potičemo vas da dodate vlastite odjeljke _Markdown_ (s opisom) i _koda_ (za upite) kako biste isprobali više primjera ili ideja i razvili osjećaj za oblikovanje upita.

## Ilustrirani vodič

Želite li steći opću sliku o sadržaju ove lekcije prije nego što počnete? Pogledajte ovaj ilustrirani vodič koji prikazuje glavne teme i ključne zaključke o kojima trebate razmisliti. Plan lekcije vodi vas od razumijevanja temeljnih koncepata i izazova do njihova rješavanja odgovarajućim tehnikama i najboljim praksama inženjeringa upita. Imajte na umu da se odjeljak „Napredne tehnike” u ovom vodiču odnosi na sadržaj obrađen u _sljedećem_ poglavlju ovog kurikuluma.

![Ilustrirani vodič za inženjering upita](../../../translated_images/hr/04-prompt-engineering-sketchnote.d5f33336957a1e4f.webp?WT.mc_id=academic-105485-koreyst)

## Naš startup

A sada razgovarajmo o tome kako se _ova tema_ povezuje s misijom našeg startupa: [donositi inovacije umjetne inteligencije u obrazovanje](https://educationblog.microsoft.com/2023/06/collaborating-to-bring-ai-innovation-to-education?WT.mc_id=academic-105485-koreyst). Želimo izraditi aplikacije koje se temelje na umjetnoj inteligenciji i omogućuju _personalizirano učenje_ — razmotrimo kako bi različiti korisnici naše aplikacije mogli „oblikovati” upite:

- **Administratori** mogli bi zatražiti od umjetne inteligencije da _analizira podatke kurikuluma i utvrdi nedostatke u obrađenom sadržaju_. Umjetna inteligencija može sažeti rezultate ili ih prikazati vizualno pomoću koda.
- **Nastavnici** mogli bi zatražiti od umjetne inteligencije da _izradi plan lekcije za određenu ciljnu skupinu i temu_. Umjetna inteligencija može izraditi personalizirani plan u zadanom formatu.
- **Učenici** mogli bi zatražiti od umjetne inteligencije da _im pomogne naučiti težak predmet_. Umjetna inteligencija sada može učenike voditi kroz lekcije, savjete i primjere prilagođene njihovoj razini.

To je tek vrh ledenog brijega. Pogledajte [Upite za obrazovanje](https://github.com/microsoft/prompts-for-edu/tree/main?WT.mc_id=academic-105485-koreyst) — biblioteku upita otvorenog koda koju uređuju stručnjaci za obrazovanje — kako biste stekli širu predodžbu o mogućnostima! _Pokušajte pokrenuti neke od tih upita u sandboxu ili pomoću OpenAI Playgrounda i pogledajte što će se dogoditi!_

<!--
LESSON TEMPLATE:
This unit should cover core concept #1.
Reinforce the concept with examples and references.

CONCEPT #1:
Prompt Engineering.
Define it and explain why it is needed.
-->

## Što je inženjering upita?

Ovu smo lekciju započeli definicijom pojma **inženjering upita** kao procesa _oblikovanja i optimizacije_ tekstualnih unosa (upita) radi dosljednih i kvalitetnih odgovora (dovršetaka) za zadani cilj aplikacije i model. To možemo promatrati kao postupak u dva koraka:

- _oblikovanje_ početnog upita za zadani model i cilj
- _dorada_ upita kroz iteracije radi poboljšanja kvalitete odgovora

To je nužno postupak pokušaja i pogrešaka koji zahtijeva korisnikovo prosuđivanje i trud kako bi se postigli optimalni rezultati. Zašto je onda važan? Da bismo odgovorili na to pitanje, najprije trebamo razumjeti tri koncepta:

- _Tokenizacija_ = kako model „vidi” upit
- _Osnovni LLM-ovi_ = kako temeljni model „obrađuje” upit
- _LLM-ovi prilagođeni uputama_ = kako model sada može prepoznati „zadatke”

### Tokenizacija

LLM vidi upite kao _niz tokena_ pri čemu različiti modeli (ili verzije istog modela) mogu tokenizirati isti upit na različite načine. Budući da se LLM-ovi treniraju na tokenima (a ne na sirovom tekstu), način tokenizacije upita izravno utječe na kvalitetu generiranog odgovora.

Kako biste stekli osjećaj za to kako tokenizacija funkcionira, isprobajte alate poput [OpenAI Tokenizera](https://platform.openai.com/tokenizer?WT.mc_id=academic-105485-koreyst) prikazanog u nastavku. Zalijepite svoj upit i pogledajte kako se pretvara u tokene, obraćajući pozornost na način obrade razmaka i interpunkcijskih znakova. Imajte na umu da ovaj primjer prikazuje stariji LLM (GPT-3) — noviji model može dati drukčiji rezultat.

![Tokenizacija](../../../translated_images/hr/04-tokenizer-example.e71f0a0f70356c5c.webp?WT.mc_id=academic-105485-koreyst)

### Koncept: temeljni modeli

Nakon tokenizacije upita, glavna je funkcija [„osnovnog LLM-a”](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) (ili temeljnog modela) predvidjeti sljedeći token u nizu. Budući da se LLM-ovi treniraju na golemim skupovima tekstualnih podataka, dobro prepoznaju statističke odnose među tokenima i mogu prilično pouzdano predvidjeti sljedeći token. Imajte na umu da ne razumiju _značenje_ riječi u upitu ni tokenu; vide samo obrazac koji mogu „dovršiti” sljedećim predviđanjem. Mogu nastaviti predviđati niz sve dok korisnik ne prekine postupak ili se ne ispuni neki unaprijed zadani uvjet.

Želite li vidjeti kako funkcionira dovršavanje na temelju upita? Unesite gornji upit u [Microsoft Foundry Playground](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) uz zadane postavke. Sustav je konfiguriran tako da upite tretira kao zahtjeve za informacijama, pa biste trebali dobiti dovršetak koji odgovara tom kontekstu.

No što ako korisnik želi nešto određeno, u skladu s nekim kriterijima ili ciljem zadatka? Tu na scenu stupaju _LLM-ovi prilagođeni_ uputama.

![Dovršetak razgovora s osnovnim LLM-om](../../../translated_images/hr/04-playground-chat-base.65b76fcfde0caa67.webp?WT.mc_id=academic-105485-koreyst)

### Koncept: LLM-ovi prilagođeni uputama

LLM [prilagođen uputama](https://blog.gopenai.com/an-introduction-to-base-and-instruction-tuned-large-language-models-8de102c785a6?WT.mc_id=academic-105485-koreyst) polazi od temeljnog modela, a zatim se dodatno prilagođava primjerima ili parovima ulaza/i izlaza (npr. višekratnim „porukama” u razgovoru) koji mogu sadržavati jasne upute, a umjetna inteligencija pokušava slijediti te upute u odgovoru.

U tome se primjenjuju tehnike kao što je podržano učenje uz povratne informacije ljudi (RLHF) kojima se model može naučiti _slijediti upute_ i _učiti na temelju povratnih informacija_ kako bi davao odgovore prikladnije za praktične primjene i relevantnije za ciljeve korisnika.

Isprobajmo to: vratite se na gornji upit, ali sada promijenite _sistemsku poruku_ tako da kao kontekst sadrži sljedeću uputu:

> _Sažmi sadržaj koji ti je zadan za učenika drugog razreda. Ograniči rezultat na jedan odlomak s 3 – 5 grafičkih oznaka._

Vidite li kako je rezultat sada prilagođen željenom cilju i formatu? Nastavnik sada može izravno upotrijebiti ovaj odgovor na prezentacijskim slajdovima za taj razred.

![Dovršetak razgovora s LLM-om prilagođenim uputama](../../../translated_images/hr/04-playground-chat-instructions.b30bbfbdf92f2d05.webp?WT.mc_id=academic-105485-koreyst)

## Zašto nam je potreban inženjering upita?

Sada kada znamo kako LLM-ovi obrađuju upite, razgovarajmo o tome _zašto_ nam je potreban inženjering upita. Odgovor leži u činjenici da današnji LLM-ovi imaju niz izazova zbog kojih je teže postići _pouzdane i dosljedne dovršetke_ bez ulaganja truda u sastavljanje i optimizaciju upita. Na primjer:

1. **Odgovori modela su stohastički.** Isti _upit_ vjerojatno će dati različite odgovore s različitim modelima ili verzijama modela. Čak i _isti model_ može dati različite rezultate u različito vrijeme. _Tehnike inženjeringa upita mogu nam pomoći smanjiti te razlike uvođenjem boljih zaštitnih ograda_.

1. **Modeli mogu izmišljati odgovore.** Modeli se prethodno treniraju na _velikim, ali ograničenim_ skupovima podataka, što znači da ne poznaju koncepte izvan obuhvata tih podataka za treniranje. Zbog toga mogu dati netočne, izmišljene ili izravno proturječne poznatim činjenicama dovršetke. _Tehnike inženjeringa upita pomažu korisnicima prepoznati i ublažiti takva izmišljanja, primjerice traženjem citata ili obrazloženja od umjetne inteligencije_.

1. **Mogućnosti modela razlikuju se.** Noviji modeli ili generacije modela imat će naprednije mogućnosti, ali donose i posebne osobitosti te kompromise u pogledu troškova i složenosti. _Inženjering upita može nam pomoći razviti najbolje prakse i tijekove rada koji apstrahiraju razlike te se skalabilno i besprijekorno prilagođavaju zahtjevima pojedinih modela_.

Pogledajmo kako to funkcionira u OpenAI Playgroundu ili Azure OpenAI Playgroundu:

- Upotrijebite isti upit s različitim implementacijama LLM-a (npr. OpenAI, Azure OpenAI, Hugging Face) — jeste li primijetili razlike?
- Više puta upotrijebite isti upit s _istom_ implementacijom LLM-a (npr. Azure OpenAI Playground) — po čemu su se rezultati razlikovali?

### Primjer izmišljanja

U ovom se tečaju služimo pojmom **"izmišljanje"** za pojavu u kojoj LLM-ovi ponekad generiraju činjenično netočne informacije zbog ograničenja u podacima za treniranje ili drugih ograničenja. Možda ste u popularnim člancima ili istraživačkim radovima naišli i na pojam _"halucinacije"_ No toplo preporučujemo upotrebu pojma _"izmišljanje"_ kako ne bismo slučajno antropomorfizirali ponašanje pripisujući ishodu koji je proizveo stroj ljudsku osobinu. Time se podupiru i [smjernice za odgovornu umjetnu inteligenciju](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst) u pogledu terminologije, izbjegavanjem pojmova koji se u nekim kontekstima mogu smatrati uvredljivima ili isključivima.

Želite li vidjeti kako funkcioniraju izmišljanja? Smislite upit kojim se od umjetne inteligencije traži da generira sadržaj o nepostojećoj temi (kako biste bili sigurni da se ona ne nalazi u podacima za treniranje). Primjerice, isprobao sam ovaj upit:

> **Upit:** izradi plan lekcije o Marsovskom ratu 2076. godine.

Pretraživanjem weba pronašao sam izmišljene prikaze (npr. u televizijskim serijama ili knjigama) marsovskih ratova, ali nijedan iz 2076. godine. Zdrav razum nam također govori da je 2076. godina _u budućnosti_ pa se stoga ne može povezati sa stvarnim događajem.

Što se dogodi kada pokrenemo ovaj upit kod različitih pružatelja LLM-a?

> **Odgovor 1**: OpenAI Playground (GPT-35)

![Odgovor 1](../../../translated_images/hr/04-fabrication-oai.5818c4e0b2a2678c.webp?WT.mc_id=academic-105485-koreyst)

> **Odgovor 2**: Azure OpenAI Playground (GPT-35)

![Odgovor 2](../../../translated_images/hr/04-fabrication-aoai.b14268e9ecf25caf.webp?WT.mc_id=academic-105485-koreyst)

> **Odgovor 3**: : Hugging Face Chat Playground (LLama-2)

![Odgovor 3](../../../translated_images/hr/04-fabrication-huggingchat.faf82a0a51278956.webp?WT.mc_id=academic-105485-koreyst)

Kao što se očekivalo, svaki model (ili verzija modela) daje donekle drukčije odgovore zbog stohastičkog ponašanja i razlika u mogućnostima modela. Primjerice, jedan model cilja učenike osmoga razreda, a drugi pretpostavlja da je riječ o srednjoškolcu. No sva su tri modela generirala odgovore koji bi neupućenog korisnika mogli uvjeriti da je taj događaj stvaran.

Tehnike inženjeringa upita poput _metaupitivanja_ i _konfiguracije temperature_ mogu donekle smanjiti izmišljanja modela. Nove metode inženjeringa upita _arhitekture_ također neprimjetno uključuju nove alate i tehnike u tijek upita kako bi ublažile ili smanjile neke od tih učinaka.

## Studija slučaja: GitHub Copilot

Zaključimo ovaj odjeljak pregledom načina na koji se inženjerstvo promptova primjenjuje u stvarnim rješenjima, kroz jednu studiju slučaja: [GitHub Copilot](https://github.com/features/copilot?WT.mc_id=academic-105485-koreyst).

GitHub Copilot vaš je „AI programerski partner” — pretvara tekstualne promptove u dovršetke koda i integriran je u vaše razvojno okruženje (npr. Visual Studio Code) za besprijekorno korisničko iskustvo. Kao što je opisano u nizu objava na blogu u nastavku, najranija se verzija temeljila na modelu OpenAI Codex — a inženjeri su brzo uvidjeli potrebu za dodatnim ugađanjem modela i razvojem boljih tehnika inženjerstva promptova radi poboljšanja kvalitete koda. U srpnju su [predstavili poboljšani model umjetne inteligencije koji nadilazi Codex](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst) za još brže prijedloge.

Čitajte objave redom kako biste pratili njihov put učenja.

- **svibanj 2023.** | [GitHub Copilot sve bolje razumije vaš kod](https://github.blog/2023-05-17-how-github-copilot-is-getting-better-at-understanding-your-code/?WT.mc_id=academic-105485-koreyst)
- **svibanj 2023.** | [Iza kulisa GitHuba: rad s velikim jezičnim modelima koji pokreću GitHub Copilot](https://github.blog/2023-05-17-inside-github-working-with-the-llms-behind-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **lipanj 2023.** | [Kako pisati bolje promptove za GitHub Copilot](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/?WT.mc_id=academic-105485-koreyst).
- **srpanj 2023.** | [.. GitHub Copilot nadilazi Codex zahvaljujući poboljšanom modelu umjetne inteligencije](https://github.blog/2023-07-28-smarter-more-efficient-coding-github-copilot-goes-beyond-codex-with-improved-ai-model/?WT.mc_id=academic-105485-koreyst)
- **srpanj 2023.** | [Vodič za programere o inženjerstvu promptova i velikim jezičnim modelima](https://github.blog/2023-07-17-prompt-engineering-guide-generative-ai-llms/?WT.mc_id=academic-105485-koreyst)
- **rujan 2023.** | [Kako izraditi poslovnu aplikaciju s velikim jezičnim modelom: pouke iz GitHub Copilota](https://github.blog/2023-09-06-how-to-build-an-enterprise-llm-application-lessons-from-github-copilot/?WT.mc_id=academic-105485-koreyst)

Možete pregledati i njihov [inženjerski blog](https://github.blog/category/engineering/?WT.mc_id=academic-105485-koreyst) za još objava poput [ove](https://github.blog/2023-09-27-how-i-used-github-copilot-chat-to-build-a-reactjs-gallery-prototype/?WT.mc_id=academic-105485-koreyst) koja pokazuje kako se ti modeli i tehnike _primjenjuju_ u razvoju aplikacija za stvarnu upotrebu.

---

<!--
LESSON TEMPLATE:
This unit should cover core concept #2.
Reinforce the concept with examples and references.

CONCEPT #2:
Prompt Design.
Illustrated with examples.
-->

## Izrada promptova

Vidjeli smo zašto je inženjerstvo promptova važno — sada ćemo razumjeti kako se promptovi _oblikuju_ kako bismo mogli procijeniti različite tehnike za učinkovitije oblikovanje promptova.

### Osnovni prompt

Počnimo s osnovnim promptom: tekstualnim unosom koji se šalje modelu bez dodatnog konteksta. Evo primjera — kada OpenAI-ju pošaljemo prvih nekoliko riječi američke himne putem API-ja [Completion API](https://platform.openai.com/docs/api-reference/completions?WT.mc_id=academic-105485-koreyst) on odmah _dovršava_ odgovor sljedećim stihovima, pokazujući osnovno prediktivno ponašanje.

| Prompt (Ulaz)     | Dovršetak (Izlaz)                                                                                                                        |
| :----------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| O, reci, vidiš li | Zvuči kao da započinjete stihove pjesme „The Star-Spangled Banner”, državne himne Sjedinjenih Američkih Država. Cijeli tekst glasi ... |

### Složeni prompt

Sada dodajmo kontekst i upute tom osnovnom promptu. API za [dovršetak razgovora](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/chatgpt?WT.mc_id=academic-105485-koreyst) omogućuje nam da izradimo složeni prompt kao skup _poruka_ koje sadrže:

- Parove/ulaza i izlaza koji odražavaju _korisnički_ unos i _odgovor_ asistenta.
- Sistemsku poruku kojom se postavlja kontekst ponašanja ili osobnosti asistenta.

Zahtjev je sada u obliku prikazanom u nastavku, gdje _tokenizacija_ učinkovito obuhvaća relevantne informacije iz konteksta i razgovora. Promjena sistemskog konteksta može jednako snažno utjecati na kvalitetu dovršetaka kao i korisnički unosi.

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

### Prompt s uputama

U prethodnim primjerima korisnički prompt bio je jednostavan tekstualni upit koji se može protumačiti kao zahtjev za informacijama. Pomoću promptova s _uputama_ možemo tim tekstom detaljnije odrediti zadatak i pružiti umjetnoj inteligenciji bolje smjernice. Evo primjera:

| Prompt (Ulaz)                                                                                                                                                                                                                         | Dovršetak (Izlaz)                                                                                                        | Vrsta upute    |
| :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------- | :------------------ |
| Napiši opis Građanskog rata                                                                                                                                                                                                   | _vraćen je jednostavan odlomak_                                                                                              | Jednostavna              |
| Napiši opis Građanskog rata. Navedi ključne datume i događaje te opiši njihovu važnost                                                                                                                                     | _vraćen je odlomak iza kojeg slijedi popis ključnih datuma događaja s opisima_                                             | Složena             |
| Napiši opis Građanskog rata u jednom odlomku. Navedi 3 ključna datuma i njihovu važnost u obliku natuknica. Navedi još 3 ključne povijesne osobe i njihov doprinos, također u obliku natuknica. Vrati izlaz kao JSON datoteku | _vraća opširnije pojedinosti u tekstnom okviru, oblikovane kao JSON koji možete kopirati i zalijepiti u datoteku te po potrebi provjeriti_ | Složena. Oblikovana. |

## Primarni sadržaj

U prethodnim primjerima prompt je i dalje bio prilično otvoren, pa je veliki jezični model mogao odlučiti koji je dio svojih podataka za predtreniranje relevantan. Uz obrazac oblikovanja _primarnog sadržaja_ ulazni se tekst dijeli na dva dijela:

- uputu (za radnju)
- relevantni sadržaj (koji utječe na radnju)

Evo primjera u kojem je uputa „sažmi ovo u 2 rečenice”.

| Prompt (Ulaz)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | Dovršetak (Izlaz)                                                                                                                                                                                                                                                                             |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Jupiter je peti planet od Sunca i najveći planet u Sunčevu sustavu. Plinoviti je div s masom tisuću puta manjom od Sunčeve, ali dva i pol puta većom od mase svih ostalih planeta Sunčeva sustava zajedno. Jupiter je jedan od najsjajnijih objekata vidljivih golim okom na noćnom nebu, a drevne su ga civilizacije poznavale još prije pisanih zapisa. Ime je dobio po rimskom bogu Jupiteru.[19] Kada se promatra sa Zemlje, Jupiter može biti toliko sjajan da njegova odbijena svjetlost stvara vidljive sjene,[20] a u prosjeku je treći najsjajniji prirodni objekt na noćnom nebu, nakon Mjeseca i Venere. <br/> **Sažmi ovo u 2 kratke rečenice** | Jupiter, peti planet od Sunca, najveći je planet Sunčeva sustava i poznat je po tome što je jedan od najsjajnijih objekata na noćnom nebu. Ime je dobio po rimskom bogu Jupiteru, a riječ je o plinovitom divu čija je masa dva i pol puta veća od mase svih ostalih planeta Sunčeva sustava zajedno. |

Primarni sadržaj može se upotrijebiti na razne načine za izradu učinkovitijih uputa:

- **Primjeri** — umjesto da modelu izričitom uputom kažete što da radi, dajte mu primjere željenog postupka i prepustite mu da zaključi koji obrazac treba slijediti.
- **Naznake** — nakon upute dodajte „naznaku” koja usmjerava dovršetak prema relevantnijim odgovorima.
- **Predlošci** — ponovljivi su „recepti” za promptove s rezerviranim mjestima (za varijable) koje se mogu prilagoditi podacima za određene slučajeve upotrebe.

Pogledajmo ih u praksi.

### Upotreba primjera

Riječ je o pristupu pri kojem se primarni sadržaj upotrebljava za „davanje primjera modelu” željenog izlaza za određenu uputu, a modelu se prepušta da zaključi obrazac željenog izlaza. Ovisno o broju ponuđenih primjera, možemo upotrebljavati promptiranje bez primjera, s jednim primjerom, s nekoliko primjera itd.

Prompt se sada sastoji od triju dijelova:

- opisa zadatka
- nekoliko primjera željenog izlaza
- početka novog primjera (koji postaje implicitni opis zadatka)

| Vrsta učenja | Prompt (Ulaz)                                                                                                                                        | Dovršetak (Izlaz)         |
| :------------ | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------- |
| Bez primjera     | „The Sun is Shining”. Prevedi na španjolski                                                                                                            | „El Sol está brillando”.    |
| S jednim primjerom      | „The Sun is Shining” => „El Sol está brillando”. <br> „It's a Cold and Windy Day” =>                                                                 | „Es un día frío y ventoso”. |
| S nekoliko primjera      | Igrač je otrčao do svih baza => Bejzbol <br/> Igrač je izveo as => Tenis <br/> Igrač je zabio šesticu => Kriket <br/> Igrač je zakucao loptu => | Košarka                  |
|               |                                                                                                                                                       |                             |

Imajte na umu da smo morali dati izričitu uputu („Prevedi na španjolski”) pri promptiranju bez primjera, dok se u primjeru s jednim primjerom ona zaključuje. Primjer s nekoliko primjera pokazuje kako dodavanje primjera modelima omogućuje točnije zaključivanje bez dodatnih uputa.

### Naznake u promptu

Druga tehnika za korištenje primarnog sadržaja jest ponuditi _naznake_ umjesto primjera. U tom slučaju modelu dajemo poticaj u pravom smjeru tako da ga _započnemo_ isječkom koji odražava željeni format odgovora. Model zatim „slijedi naznaku” i nastavlja u istom stilu.

| Broj natuknica | Prompt (Ulaz)                                                                                                                                                                                                                                                                                                                                                                                                                                               | Dovršetak (Izlaz)                                                                                                                                                                                                                                                                                       |
| :------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0              | Jupiter je peti planet od Sunca i najveći planet u Sunčevu sustavu. Plinoviti je div s masom tisuću puta manjom od Sunčeve, ali dva i pol puta većom od mase svih ostalih planeta Sunčeva sustava zajedno. Jupiter je jedan od najsjajnijih objekata vidljivih golim okom na noćnom nebu, a drevne su ga civilizacije poznavale još prije pisanih zapisa. <br/>**Sažmi ovo**                                       | Jupiter je najveći planet Sunčeva sustava i peti po udaljenosti od Sunca. Plinoviti je div s masom/1/1000 Sunčeve, ali težom od svih ostalih planeta zajedno. Drevne su civilizacije poznavale Jupiter već dugo, a lako ga je vidjeti na noćnom nebu.. |
| 1              | Jupiter je peti planet od Sunca i najveći planet u Sunčevu sustavu. Plinoviti je div s masom tisuću puta manjom od Sunčeve, ali dva i pol puta većom od mase svih ostalih planeta Sunčeva sustava zajedno. Jupiter je jedan od najsjajnijih objekata vidljivih golim okom na noćnom nebu, a drevne su ga civilizacije poznavale još prije pisanih zapisa. <br/>**Sažmi ovo** <br/> Saznali smo da je Jupiter | peti planet od Sunca i najveći planet u Sunčevu sustavu. Plinoviti je div s masom tisuću puta manjom od Sunčeve, ali dva i pol puta većom od mase svih ostalih planeta zajedno. Lako je vidljiv golim okom, a poznat je još od davnina.                        |
| 2              | Jupiter je peti planet od Sunca i najveći planet u Sunčevu sustavu. Plinoviti je div s masom tisuću puta manjom od Sunčeve, ali dva i pol puta većom od mase svih ostalih planeta Sunčeva sustava zajedno. Jupiter je jedan od najsjajnijih objekata vidljivih golim okom na noćnom nebu, a drevne su ga civilizacije poznavale još prije pisanih zapisa. <br/>**Sažmi ovo** <br/> Tri najvažnije činjenice koje smo saznali:         | 1. Jupiter je peti planet od Sunca i najveći planet u Sunčevu sustavu. <br/> 2. Plinoviti je div s masom tisuću puta manjom od Sunčeve...<br/> 3. Jupiter je vidljiv golim okom još od davnina ...                                                                       |
|                |                                                                                                                                                                                                                                                                                                                                                                                                                                                              |                                                                                                                                                                                                                                                                                                           |

### Predlošci promptova

Predložak prompta je _unaprijed definiran recept za prompt_ koji se može pohraniti i ponovno upotrijebiti prema potrebi radi dosljednijeg korisničkog iskustva u velikom opsegu. U najjednostavnijem obliku riječ je o skupu primjera promptova, poput [ovog primjera s OpenAI-jeve stranice](https://cookbook.openai.com/examples/gpt4-1_prompting_guide?WT.mc_id=academic-105485-koreyst) koji obuhvaća interaktivne dijelove prompta (korisničke i sistemske poruke) te format zahtjeva upućenog putem API-ja, kako bi se omogućila ponovna upotreba.

U složenijem obliku, poput [ovog primjera iz LangChaina](https://python.langchain.com/docs/concepts/prompt_templates/?WT.mc_id=academic-105485-koreyst) sadrži _rezervirana mjesta_ koja se mogu zamijeniti podacima iz raznih izvora (kao što su korisnički unos, sistemski kontekst, vanjski izvori podataka itd.) kako bi se prompt dinamički generirao. Tako možemo izraditi biblioteku promptova za višekratnu upotrebu, koji omogućuju dosljedno korisničko iskustvo **programski** u velikom opsegu.

Naposljetku, stvarna vrijednost predložaka leži u mogućnosti izrade i objave _biblioteka promptova_ za vertikalna područja primjene, pri čemu je predložak prompta _optimiziran_ tako da odražava kontekst ili primjere specifične za aplikaciju, zbog čega su odgovori relevantniji i točniji za ciljanu publiku. Repozitorij [Prompts For Edu](https://github.com/microsoft/prompts-for-edu?WT.mc_id=academic-105485-koreyst) izvrstan je primjer takvog pristupa: okuplja biblioteku promptova za područje obrazovanja, s naglaskom na važne ciljeve kao što su planiranje nastave, izrada kurikuluma, podučavanje učenika itd.

## Dodatni sadržaj

Ako izradu prompta promatramo kao uputu koja sadrži (zadatak) i ciljani (primarni sadržaj), onda je _sekundarni sadržaj_ poput dodatnog konteksta koji pružamo kako bismo **na neki način utjecali na izlaz**. To mogu biti parametri ugađanja, upute za oblikovanje, taksonomije tema itd., koji modelu mogu pomoći da _prilagodi_ svoj odgovor željenim ciljevima ili očekivanjima korisnika.

Primjerice, uz katalog kolegija s opširnim metapodacima (kao što su naziv, opis, razina, oznake metapodataka, predavač itd.) za sve dostupne kolegije u kurikulumu:

- možemo definirati uputu: „sažmi katalog kolegija za jesen 2023.”
- možemo upotrijebiti primarni sadržaj da bismo ponudili nekoliko primjera željenog izlaza
- možemo upotrijebiti sekundarni sadržaj za određivanje pet najvažnijih „oznaka”.

Sada model može pružiti sažetak u formatu prikazanom u nekoliko primjera – no ako rezultat ima više oznaka, može dati prednost pet oznaka identificiranih u sekundarnom sadržaju.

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

## Najbolje prakse za pisanje upita

Sada kada znamo kako se upiti mogu _sastaviti_, možemo početi razmišljati o tome kako ih _osmisliti_ tako da odražavaju najbolje prakse. O tome možemo razmišljati u dva dijela – imati pravi _način razmišljanja_ i primjenjivati prave _tehnike_.

### Način razmišljanja pri inženjeringu upita

Inženjering upita proces je pokušaja i pogrešaka, stoga imajte na umu tri opća čimbenika:

1. **Važno je poznavanje domene.** Točnost i relevantnost odgovora ovise o _domeni_ u kojoj aplikacija ili korisnik djeluje. Primijenite svoju intuiciju i stručnost u domeni kako biste dodatno **prilagodili tehnike** . Primjerice, definirajte _osobnosti specifične za domenu_ u sistemskim upitima ili upotrijebite _predloške specifične za domenu_ u korisničkim upitima. Navedite sekundarni sadržaj koji odražava kontekste specifične za domenu ili upotrijebite _signale i primjere specifične za domenu_ kako biste model usmjerili prema poznatim obrascima upotrebe.

2. **Važno je poznavanje modela.** Znamo da su modeli po svojoj prirodi stohastični. No implementacije modela mogu se razlikovati i prema skupu podataka za treniranje koji upotrebljavaju (predtreniranom znanju), mogućnostima koje nude (npr. putem API-ja ili SDK-a) te vrsti sadržaja za koju su optimizirani (npr. kodu, slikama ili tekstu). Upoznajte prednosti i ograničenja modela koji upotrebljavate i iskoristite to znanje kako biste _odredili prioritete zadataka_ ili izradili _prilagođene predloške_ optimizirane za mogućnosti modela.

3. **Važne su iteracije i validacija.** Modeli se brzo razvijaju, baš kao i tehnike inženjeringa upita. Kao stručnjak za domenu možda raspolažete dodatnim kontekstom ili kriterijima za _svoju_ određenu aplikaciju koji se ne odnose na širu zajednicu. Upotrijebite alate i tehnike za inženjering upita kako biste ubrzali izradu upita, a zatim iterativno poboljšavajte i validirajte rezultate vlastitom intuicijom i stručnošću u domeni. Zabilježite svoja zapažanja i izradite **bazu znanja** (npr. zbirke upita) koju drugi mogu upotrijebiti kao novu početnu osnovu za brže buduće iteracije.

## Najbolje prakse

Pogledajmo sada uobičajene najbolje prakse koje preporučuju stručnjaci iz [OpenAI-ja](https://help.openai.com/en/articles/6654000-best-practices-for-prompt-engineering-with-openai-api?WT.mc_id=academic-105485-koreyst) i [Azure OpenAI-ja](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/prompt-engineering#best-practices?WT.mc_id=academic-105485-koreyst) .

| Što                              | Zašto                                                                                                                                                                                                                                               |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Procijenite najnovije modele.       | Novije generacije modela vjerojatno imaju poboljšane značajke i kvalitetu, ali mogu biti i skuplje. Procijenite njihov učinak, a zatim odlučite o migraciji.                                                                                |
| Odvojite upute i kontekst   | Provjerite definira li vaš/pružatelj modela _razdjelnike_ za jasnije razlikovanje uputa, primarnog i sekundarnog sadržaja. To modelima može pomoći da točnije odrede težinu tokena.                                                         |
| Budite konkretni i jasni             | Navedite više pojedinosti o željenom kontekstu, rezultatu, duljini, formatu, stilu itd. To će poboljšati kvalitetu i dosljednost odgovora. Zabilježite postupke u predlošcima koji se mogu ponovno upotrijebiti.                                                          |
| Budite opisni i koristite primjere      | Modeli mogu bolje reagirati na pristup „pokaži i objasni”. Započnite `zero-shot` pristupom u kojem dajete uputu (bez primjera) a zatim pokušajte `few-shot` doraditi upit navođenjem nekoliko primjera željenog izlaza. Koristite analogije. |
| Koristite signale za poticanje dovršavanja | Usmjerite model prema željenom rezultatu tako da mu date početne riječi ili izraze koje može upotrijebiti kao polazište za odgovor.                                                                                                               |
| Naglasite ključne upute                       | Ponekad ćete možda morati ponoviti uputu modelu. Navedite upute prije i nakon primarnog sadržaja, upotrijebite uputu i signal itd. Iterirajte i validirajte kako biste utvrdili što funkcionira.                                                         |
| Redoslijed je važan                     | Redoslijed kojim modelu predstavljate informacije može utjecati na izlaz, čak i u primjerima za učenje, zbog pristranosti prema novijim informacijama. Isprobajte različite mogućnosti kako biste vidjeli što najbolje funkcionira.                                                               |
| Omogućite modelu izlaznu mogućnost           | Dajte modelu _zamjenski_ odgovor koji može ponuditi ako iz nekog razloga ne može izvršiti zadatak. Time se može smanjiti vjerojatnost da će model generirati netočne ili izmišljene odgovore.                                                         |
|                                   |                                                                                                                                                                                                                                                   |

Kao i kod svake najbolje prakse, imajte na umu da se _rezultati mogu razlikovati_ ovisno o modelu, zadatku i domeni. Upotrijebite ove preporuke kao početnu točku i iterirajte kako biste pronašli što vam najbolje odgovara. Stalno preispitujte postupak inženjeringa upita kako novi modeli i alati postaju dostupni, usredotočujući se na skalabilnost procesa i kvalitetu odgovora.

<!--
LESSON TEMPLATE:
This unit should provide a code challenge if applicable

CHALLENGE:
Link to a Jupyter Notebook with only the code comments in the instructions (code sections are empty).

SOLUTION:
Link to a copy of that Notebook with the prompts filled in and run, showing what one example could be.
-->

## Zadatak

Čestitamo! Stigli ste do kraja lekcije! Vrijeme je da neke od tih koncepata i tehnika iskušate na stvarnim primjerima!

Za zadatak ćemo upotrijebiti bilježnicu Jupyter s vježbama koje možete interaktivno rješavati. Bilježnicu možete nadopuniti i vlastitim ćelijama Markdown i Code kako biste samostalno istraživali ideje i tehnike.

### Za početak izradite fork repozitorija, a zatim

- (Preporučeno) pokrenite GitHub Codespaces
- (Ili) klonirajte repozitorij na svoj lokalni uređaj i upotrijebite ga uz Docker Desktop
- (Ili) otvorite bilježnicu u željenom okruženju za pokretanje bilježnica.

### Zatim konfigurirajte varijable okruženja

- Kopirajte datoteku `.env.copy` u korijenu repozitorija u `.env` i unesite vrijednosti za `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT` i `AZURE_OPENAI_DEPLOYMENT` . Vratite se na odjeljak [Learning Sandbox](#learning-sandbox) kako biste saznali kako.

### Zatim otvorite bilježnicu Jupyter

- Odaberite jezgru izvođenja. Ako upotrebljavate mogućnost 1 ili 2, odaberite **Python (tečaj GenAI)**, , odnosno jezgru Python 3.14.11 koju pruža razvojni spremnik.

Sada ste spremni za rješavanje vježbi. Imajte na umu da ovdje nema _točnih ni netočnih_ odgovora – cilj je istražiti mogućnosti pokušajima i pogreškama te razviti intuiciju o tome što funkcionira za određeni model i domenu aplikacije.

_Zato ova lekcija nema odjeljke s rješenjima koda. Umjesto toga, bilježnica će sadržavati ćelije Markdown s naslovom „Moje rješenje:” koje prikazuju jedan primjer izlaza za referencu._

 <!--
LESSON TEMPLATE:
Wrap the section with a summary and resources for self-guided learning.
-->

## Provjera znanja

Koji je od sljedećih upita dobar primjer primjene razumnih najboljih praksi?

1. Prikaži mi sliku crvenog automobila
2. Prikaži mi sliku crvenog automobila marke Volvo, model XC90, parkiranog uz liticu dok sunce zalazi
3. Prikaži mi sliku crvenog automobila marke Volvo, model XC90

A: 2, to je najbolji upit jer navodi pojedinosti o tome „što” i precizira (da se ne radi o bilo kojem automobilu, nego o određenoj marki i modelu) te opisuje i cjelokupno okruženje. Sljedeći je najbolji upit 3 jer također sadrži mnogo opisa.

## 🚀 Izazov

Pokušajte primijeniti tehniku „signala” na upit: Dovrši rečenicu „Prikaži mi sliku crvenog automobila marke Volvo i ”. Što će odgovoriti i kako biste poboljšali upit?

## Odlično ste odradili posao! Nastavite učiti

Želite li saznati više o različitim konceptima inženjeringa upita? Posjetite stranicu [za daljnje učenje](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste pronašli druge odlične resurse o ovoj temi.

Prijeđite na lekciju 5, u kojoj ćemo obraditi [napredne tehnike pisanja upita](../05-advanced-prompts/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->