# Izrada aplikacija za razgovor pokretanih generativnom umjetnom inteligencijom

[![Izrada aplikacija za razgovor pokretanih generativnom umjetnom inteligencijom](../../../translated_images/hr/07-lesson-banner.a279b937f2843833.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/R9V0ZY1BEQo?si=IHuU-fS9YWT8s4sA)

> _(Kliknite gornju sliku da biste pogledali videozapis ove lekcije)_

Sada kada smo vidjeli kako možemo izrađivati aplikacije za generiranje teksta, pogledajmo aplikacije za razgovor.

Aplikacije za razgovor postale su sastavni dio našeg svakodnevnog života i nude više od običnog razgovora. One su važan dio korisničke službe, tehničke podrške, pa čak i sofisticiranih savjetodavnih sustava. Vjerojatno ste nedavno zatražili pomoć od neke aplikacije za razgovor. Kako u te platforme integriramo naprednije tehnologije poput generativne umjetne inteligencije, njihova se složenost povećava, a s njom i izazovi.

Moramo pronaći odgovore na neka pitanja:

- **Izrada aplikacije**. Kako učinkovito izraditi te aplikacije pokretane umjetnom inteligencijom i neometano ih integrirati za određene slučajeve upotrebe?
- **Nadzor**. Nakon uvođenja u rad, kako možemo nadzirati aplikacije i osigurati da rade uz najvišu razinu kvalitete, kako u pogledu funkcionalnosti tako i pridržavanja [šest načela odgovorne umjetne inteligencije](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-105485-koreyst)?

Kako ulazimo u doba koje obilježavaju automatizacija i neometana interakcija između ljudi i strojeva, postaje ključno razumjeti kako generativna umjetna inteligencija mijenja opseg, dubinu i prilagodljivost aplikacija za razgovor. U ovoj ćemo lekciji istražiti aspekte arhitekture koji podupiru te složene sustave, razmotriti metodologije za njihovo dodatno prilagođavanje zadacima specifičnima za određeno područje te procijeniti metrike i razmatranja važna za odgovorno uvođenje umjetne inteligencije.

## Uvod

Ova lekcija obuhvaća:

- Tehnike za učinkovitu izradu i integraciju aplikacija za razgovor.
- Kako primijeniti prilagodbu i dodatno učenje na aplikacije.
- Strategije i razmatranja za učinkovit nadzor aplikacija za razgovor.

## Ciljevi učenja

Do kraja ove lekcije moći ćete:

- Opisati što treba uzeti u obzir pri izradi aplikacija za razgovor i njihovoj integraciji u postojeće sustave.
- Prilagoditi aplikacije za razgovor određenim slučajevima upotrebe.
- Prepoznati ključne metrike i čimbenike koje treba uzeti u obzir za učinkovit nadzor i održavanje kvalitete aplikacija za razgovor pokretanih umjetnom inteligencijom.
- Osigurati odgovornu primjenu umjetne inteligencije u aplikacijama za razgovor.

## Integracija generativne umjetne inteligencije u aplikacije za razgovor

Unaprjeđenje aplikacija za razgovor generativnom umjetnom inteligencijom ne odnosi se samo na to da one postanu pametnije; riječ je i o optimizaciji njihove arhitekture, performansi i korisničkog sučelja kako bi se pružilo kvalitetno korisničko iskustvo. To uključuje proučavanje arhitekturnih temelja, integracija API-ja i razmatranja povezanih s korisničkim sučeljem. Cilj je ovog odjeljka ponuditi sveobuhvatan vodič za snalaženje u tim složenim područjima, bilo da ih povezujete s postojećim sustavima ili izrađujete kao samostalne platforme.

Do kraja ovog odjeljka steći ćete potrebno stručno znanje za učinkovitu izradu i integraciju aplikacija za razgovor.

### Chatbot ili aplikacija za razgovor?

Prije nego što se upustimo u izradu aplikacija za razgovor, usporedimo „chatbotove” s „aplikacijama za razgovor pokretanima umjetnom inteligencijom”, koje imaju različite uloge i funkcije. Glavna je svrha chatbota automatizirati određene razgovorne zadatke, primjerice odgovaranje na često postavljana pitanja ili praćenje paketa. Njime obično upravlja logika temeljena na pravilima ili složeni algoritmi umjetne inteligencije. Nasuprot tome, aplikacija za razgovor pokretana umjetnom inteligencijom mnogo je šire okruženje namijenjeno različitim oblicima digitalne komunikacije, kao što su tekstualni, glasovni i videorazgovori među korisnicima. Njezino je glavno obilježje integracija generativnog modela umjetne inteligencije koji oponaša nijansirane razgovore nalik ljudskima i generira odgovore na temelju raznovrsnih ulaznih podataka i kontekstualnih naznaka. Aplikacija za razgovor pokretana generativnom umjetnom inteligencijom može sudjelovati u raspravama o temama iz različitih područja, prilagođavati se promjenjivom kontekstu razgovora te čak stvarati kreativan ili složen dijalog.

Tablica u nastavku prikazuje ključne razlike i sličnosti kako bismo lakše razumjeli njihove jedinstvene uloge u digitalnoj komunikaciji.

| Chatbot                               | Aplikacija za razgovor pokretana generativnom umjetnom inteligencijom |
| ------------------------------------- | -------------------------------------- |
| Usmjerena na zadatke i temeljena na pravilima           | Svjesna konteksta                          |
| Često integrirana u veće sustave  | Može sadržavati jedan ili više chatbotova      |
| Ograničena na programirane funkcije       | Uključuje generativne modele umjetne inteligencije      |
| Specijalizirane i strukturirane interakcije | Može sudjelovati u raspravama o temama iz različitih područja     |

### Korištenje unaprijed izrađenih funkcionalnosti putem SDK-ova i API-ja

Pri izradi aplikacije za razgovor prvi je korak procijeniti što je već dostupno. Korištenje SDK-ova i API-ja za izradu aplikacija za razgovor korisna je strategija iz više razloga. Integracijom dobro dokumentiranih SDK-ova i API-ja strateški postavljate svoju aplikaciju na put dugoročnog uspjeha te rješavate pitanja skalabilnosti i održavanja.

- **Ubrzava razvojni proces i smanjuje dodatne troškove**: Oslanjanje na unaprijed izrađene funkcionalnosti umjesto na skupi postupak njihove samostalne izrade omogućuje vam da se usredotočite na druge aspekte aplikacije koje smatrate važnijima, kao što je poslovna logika.
- **Bolje performanse**: Kada izrađujete funkcionalnost od početka, prije ili poslije zapitat ćete se: „Kako se skalira? Može li ova aplikacija podnijeti nagli porast broja korisnika?” Dobro održavani SDK-ovi i API-ji često imaju ugrađena rješenja za takve probleme.
- **Jednostavnije održavanje**: Ažuriranjima i poboljšanjima lakše je upravljati jer većina API-ja i SDK-ova zahtijeva samo ažuriranje biblioteke nakon objave novije verzije.
- **Pristup najsuvremenijoj tehnologiji**: Korištenje modela koji su dodatno prilagođeni i trenirani na opsežnim skupovima podataka omogućuje aplikaciji obradu prirodnog jezika.

Pristup funkcionalnostima SDK-a ili API-ja obično podrazumijeva dobivanje dopuštenja za korištenje ponuđenih usluga, najčešće putem jedinstvenog ključa ili tokena za provjeru autentičnosti. Pomoću biblioteke OpenAI za Python istražit ćemo kako to izgleda. Možete i sami isprobati u sljedećoj [bilježnici za OpenAI](./python/oai-assignment.ipynb?WT.mc_id=academic-105485-koreyst) ili [bilježnici za Azure OpenAI Services](./python/aoai-assignment.ipynb?WT.mc_id=academic-105485-koreys) za ovu lekciju.

```python
import os
from openai import OpenAI

API_KEY = os.getenv("OPENAI_API_KEY","")

client = OpenAI(
    api_key=API_KEY
    )

response = client.responses.create(model="gpt-6-luna", input="Suggest two titles for an instructional lesson on chat applications for generative AI.", store=False)
print(response.output_text)
```

U gornjem primjeru za dovršetak upita koristi se model GPT-5 mini s API-jem Responses, no primijetite da se API ključ postavlja prije toga. Ako ne biste postavili ključ, dobili biste pogrešku.

## Korisničko iskustvo (UX)

Opća načela UX-a vrijede i za aplikacije za razgovor, no postoje i dodatna razmatranja koja su posebno važna zbog uključenih komponenti strojnog učenja.

- **Mehanizam za razjašnjavanje nejasnoća**: Generativni modeli umjetne inteligencije povremeno generiraju dvosmislene odgovore. Značajka koja korisnicima omogućuje da zatraže pojašnjenje može biti korisna ako naiđu na taj problem.
- **Zadržavanje konteksta**: Napredni generativni modeli umjetne inteligencije mogu pamtiti kontekst unutar razgovora, što može biti važno za korisničko iskustvo. Mogućnost korisnicima da upravljaju kontekstom i kontroliraju ga poboljšava korisničko iskustvo, ali nosi rizik zadržavanja osjetljivih korisničkih podataka. Razmatranja o tome koliko dugo se ti podaci pohranjuju, primjerice uvođenje pravila o zadržavanju podataka, mogu pomoći u usklađivanju potrebe za kontekstom sa zaštitom privatnosti.
- **Personalizacija**: Zahvaljujući mogućnosti učenja i prilagodbe, modeli umjetne inteligencije korisnicima pružaju personalizirano iskustvo. Prilagodba korisničkog iskustva značajkama kao što su korisnički profili ne samo da korisnicima daje do znanja da ih se razumije nego im pomaže i u pronalaženju konkretnih odgovora, čime interakcija postaje učinkovitija i ugodnija.

Jedan je primjer personalizacije postavka „Prilagođene upute” u OpenAI-ovu ChatGPT-u. Omogućuje vam da navedete informacije o sebi koje mogu biti važan kontekst za vaše upite. U nastavku je primjer prilagođene upute.

![Postavke prilagođenih uputa u ChatGPT-u](../../../translated_images/hr/custom-instructions.b96f59aa69356fcf.webp?WT.mc_id=academic-105485-koreyst)

Ovaj „profil” potiče ChatGPT da izradi nastavni plan o povezanim popisima. Primijetite kako ChatGPT uzima u obzir da korisnica zbog svojeg iskustva možda želi detaljniji nastavni plan.

![Upit u ChatGPT-u za nastavni plan o povezanim popisima](../../../translated_images/hr/lesson-plan-prompt.cc47c488cf1343df.webp?WT.mc_id=academic-105485-koreyst)

### Microsoftov okvir sistemskih poruka za velike jezične modele

[Microsoft je ponudio smjernice](https://learn.microsoft.com/azure/ai-foundry/openai/concepts/system-message#define-the-models-output-format?WT.mc_id=academic-105485-koreyst) za pisanje učinkovitih sistemskih poruka pri generiranju odgovora velikih jezičnih modela, podijeljene u četiri područja:

1. Određivanje namjene modela, kao i njegovih mogućnosti i ograničenja.
2. Određivanje formata izlaza modela.
3. Pružanje konkretnih primjera koji pokazuju željeno ponašanje modela.
4. Pružanje dodatnih zaštitnih ograničenja ponašanja.

### Pristupačnost

Bez obzira na to ima li korisnik oštećenje vida, sluha, motorike ili kognitivnih sposobnosti, dobro osmišljena aplikacija za razgovor trebala bi biti dostupna svima. Sljedeći popis donosi konkretne značajke namijenjene poboljšanju pristupačnosti za korisnike s različitim teškoćama.

- **Značajke za osobe s oštećenjem vida**: Teme s visokim kontrastom i mogućnošću promjene veličine teksta, kompatibilnost s čitačima zaslona.
- **Značajke za osobe s oštećenjem sluha**: Funkcije pretvaranja teksta u govor i govora u tekst, vizualni signali za zvučne obavijesti.
- **Značajke za osobe s motoričkim poteškoćama**: Podrška za navigaciju tipkovnicom, glasovne naredbe.
- **Značajke za osobe s kognitivnim poteškoćama**: Mogućnosti pojednostavnjenog jezika.

## Prilagodba i dodatno učenje jezičnih modela za određeno područje

Zamislite aplikaciju za razgovor koja razumije stručni žargon vaše tvrtke i predviđa pitanja koja korisnici najčešće postavljaju. Vrijedi spomenuti nekoliko pristupa:

- **Korištenje DSL modela**. DSL je kratica za jezik specifičan za određeno područje. Možete koristiti takozvani DSL model, treniran za određeno područje, kako bi razumio njegove pojmove i situacije.
- **Primjena dodatnog učenja**. Dodatno učenje postupak je daljnjeg treniranja modela s pomoću određenih podataka.

## Prilagodba: korištenje DSL-a

Korištenje jezičnih modela specifičnih za određeno područje (DSL modeli) mogu povećati angažman korisnika pružajući specijalizirane interakcije relevantne za kontekst. To je model treniran ili dodatno prilagođen za razumijevanje i generiranje teksta povezanog s određenim područjem, industrijom ili temom. Mogućnosti korištenja DSL modela kreću se od treniranja modela od početka do korištenja već postojećih modela putem SDK-ova i API-ja. Dodatna je mogućnost dodatno učenje, koje podrazumijeva prilagodbu postojećeg prethodno treniranog modela za određeno područje.

## Prilagodba: primjena dodatnog učenja

O dodatnom se učenju često razmišlja kada prethodno trenirani model ne zadovoljava potrebe specijaliziranog područja ili određenog zadatka.

Primjerice, medicinska pitanja složena su i zahtijevaju mnogo konteksta. Kada zdravstveni djelatnik postavlja dijagnozu pacijentu, uzima u obzir razne čimbenike, kao što su životni stil ili postojeća zdravstvena stanja, a za provjeru dijagnoze može se osloniti i na nedavno objavljene medicinske časopise. U takvim složenim situacijama aplikacija za razgovor s umjetnom inteligencijom opće namjene ne može biti pouzdan izvor.

### Scenarij: medicinska aplikacija

Razmotrite aplikaciju za razgovor osmišljenu kao pomoć zdravstvenim djelatnicima, koja im omogućuje brz pristup smjernicama za liječenje, interakcijama lijekova ili rezultatima nedavnih istraživanja.

Model opće namjene mogao bi biti prikladan za odgovaranje na osnovna medicinska pitanja ili pružanje općih savjeta, no mogao bi imati poteškoća sa sljedećim:

- **Vrlo specifični ili složeni slučajevi**. Primjerice, neurolog bi mogao pitati aplikaciju: „Koje su trenutačne najbolje prakse za liječenje epilepsije otporne na lijekove u djece?”
- **Nedostatak informacija o najnovijem napretku**. Model opće namjene mogao bi imati poteškoća s pružanjem aktualnog odgovora koji obuhvaća najnovija dostignuća u neurologiji i farmakologiji.

U takvim slučajevima dodatno treniranje modela na specijaliziranom medicinskom skupu podataka može znatno poboljšati njegovu sposobnost da preciznije i pouzdanije odgovara na složena medicinska pitanja. Za to je potreban pristup velikom i relevantnom skupu podataka koji predstavlja izazove i pitanja specifična za područje kojima se treba baviti.

## Razmatranja za kvalitetno iskustvo razgovora pokretano umjetnom inteligencijom

U ovom se odjeljku navode kriteriji za aplikacije za razgovor „visoke kvalitete”, uključujući prikupljanje korisnih metrika i pridržavanje okvira za odgovorno korištenje tehnologije umjetne inteligencije.

### Ključne metrike

Kako bi se održale visoke performanse aplikacije, nužno je pratiti ključne metrike i čimbenike. Ta mjerenja ne potvrđuju samo funkcionalnost aplikacije nego služe i za procjenu kvalitete modela umjetne inteligencije i korisničkog iskustva. U nastavku je popis osnovnih metrika, metrika umjetne inteligencije i metrika korisničkog iskustva koje treba uzeti u obzir.

| Metrika                        | Definicija                                                                                                             | Razmatranja za razvojne inženjere aplikacija za razgovor                                         |
| ----------------------------- | ---------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **Vrijeme neprekidnog rada**                    | Mjeri koliko je dugo aplikacija operativna i dostupna korisnicima.                                              | Kako ćete svesti vrijeme nedostupnosti na minimum?                                           |
| **Vrijeme odgovora**             | Vrijeme koje je aplikaciji potrebno da odgovori na upit korisnika.                                                          | Kako možete optimizirati obradu upita da biste skratili vrijeme odgovora?           |
| **Preciznost**                 | Omjer točno pozitivnih predviđanja i ukupnog broja pozitivnih predviđanja                                     | Kako ćete provjeriti preciznost svojeg modela?                        |
| **Odziv (Osjetljivost)**      | Omjer točno pozitivnih predviđanja i stvarnog broja pozitivnih slučajeva                                               | Kako ćete mjeriti i poboljšati odziv?                                  |
| **F1-mjera**                  | Harmonijska sredina preciznosti i odziva, koja uravnotežuje kompromis između njih.                                   | Koja je vaša ciljna vrijednost F1-mjere? Kako ćete uravnotežiti preciznost i odziv?  |
| **Perpleksnost**                | Mjeri koliko se distribucija vjerojatnosti koju je model predvidio podudara sa stvarnom distribucijom podataka. | Kako ćete smanjiti perpleksnost?                                         |
| **Metrike zadovoljstva korisnika** | Mjere kako korisnik doživljava aplikaciju. Često se prikupljaju anketama.                                     | Koliko često ćete prikupljati povratne informacije korisnika? Kako ćete postupati na temelju njih? |
| **Stopa pogrešaka**                | Stopa kojom model griješi pri razumijevanju ili generiranju izlaza.                                                 | Koje strategije primjenjujete za smanjenje stope pogrešaka?               |
| **Ciklusi ponovnog treniranja**         | Učestalost ažuriranja modela radi uključivanja novih podataka i uvida.                                    | Koliko često ćete ponovno trenirati model? Što pokreće ciklus ponovnog treniranja?   |
| **Otkrivanje anomalija**         | Alati i tehnike za prepoznavanje neuobičajenih obrazaca koji nisu u skladu s očekivanim ponašanjem.                        | Kako ćete reagirati na anomalije?                                        |

### Primjena praksi odgovorne umjetne inteligencije u aplikacijama za razgovor

Microsoftov pristup odgovornoj umjetnoj inteligenciji utvrdio je šest načela koja bi trebala usmjeravati razvoj i primjenu umjetne inteligencije. U nastavku su navedena načela, njihove definicije te ono što bi razvojni inženjeri aplikacija za razgovor trebali uzeti u obzir i zašto bi ih trebali ozbiljno shvatiti.

| Načela             | Microsoftova definicija                                | Razmatranja za razvojne inženjere aplikacija za razgovor                                      | Zašto je to važno                                                                     |
| ---------------------- | ----------------------------------------------------- | ---------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| Pravednost               | Sustavi umjetne inteligencije trebali bi se prema svim ljudima odnositi pravedno.            | Pobrinite se da aplikacija za razgovor ne diskriminira na temelju korisničkih podataka.  | Izgrađuje povjerenje i potiče uključivost među korisnicima; izbjegava pravne posljedice.                |
| Pouzdanost i sigurnost | Sustavi umjetne inteligencije trebali bi raditi pouzdano i sigurno.        | Provedite testiranje i uvedite zaštitne mehanizme kako biste smanjili broj pogrešaka i rizika.         | Osigurava zadovoljstvo korisnika i sprječava moguću štetu.                                 |
| Privatnost i sigurnost   | Sustavi umjetne inteligencije trebali bi biti sigurni i poštovati privatnost.      | Primijenite snažnu enkripciju i mjere zaštite podataka.              | Za zaštitu osjetljivih korisničkih podataka i usklađenost sa zakonima o privatnosti.                         |
| Uključivost          | Sustavi umjetne inteligencije trebali bi osnažiti sve i uključiti ljude. | Dizajn sučelja/UX-a koji je pristupačan i jednostavan za korištenje raznolikoj publici. | Osigurava da širi krug ljudi može učinkovito koristiti aplikaciju.                   |
| Transparentnost           | Sustavi umjetne inteligencije trebali bi biti razumljivi.                  | Pružite jasnu dokumentaciju i obrazloženja odgovora umjetne inteligencije.            | Korisnici će vjerojatnije vjerovati sustavu ako mogu razumjeti kako se donose odluke. |
| Odgovornost         | Ljudi bi trebali biti odgovorni za sustave umjetne inteligencije.          | Uspostavite jasan postupak za reviziju i poboljšanje odluka umjetne inteligencije.     | Omogućuje stalno poboljšavanje i poduzimanje korektivnih mjera u slučaju pogrešaka.               |

## Zadatak

Pogledajte [zadatak](../../../07-building-chat-applications/python?WT.mc_id=academic-105485-koreyst). Provest ćete niz vježbi, od pokretanja prvih upita za razgovor do klasificiranja i sažimanja teksta i još mnogo toga. Imajte na umu da su zadaci dostupni na različitim programskim jezicima!

## Odličan posao! Nastavite putovanje

Nakon što dovršite ovu lekciju, pogledajte našu [kolekciju za učenje generativne umjetne inteligencije](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili produbljivati svoje znanje o generativnoj umjetnoj inteligenciji!

Prijeđite na lekciju 8 i pogledajte kako možete početi [izrađivati aplikacije za pretraživanje](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->