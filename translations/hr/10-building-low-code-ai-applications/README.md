# Izrada aplikacija s umjetnom inteligencijom uz malo kodiranja

[![Izrada aplikacija s umjetnom inteligencijom uz malo kodiranja](../../../translated_images/hr/10-lesson-banner.a01ac8fe3fd86310.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/1vzq3Nd8GBA?si=h6LHWJXdmqf6mhDg)

> _(Kliknite gornju sliku da biste pogledali videozapis ove lekcije)_

## Uvod

Sada kada smo naučili kako izraditi aplikacije za generiranje slika, razgovarajmo o razvoju uz malo kodiranja. Generativna umjetna inteligencija može se upotrebljavati u raznim područjima, uključujući razvoj uz malo kodiranja, no što je to i kako mu možemo dodati umjetnu inteligenciju?

Izrada aplikacija i rješenja postala je jednostavnija tradicionalnim programerima i osobama koje se ne bave programiranjem zahvaljujući platformama za razvoj uz malo kodiranja. Te platforme omogućuju izradu aplikacija i rješenja uz malo koda ili bez njega. To je moguće zahvaljujući vizualnom razvojnom okruženju koje omogućuje povlačenje i ispuštanje komponenti za izradu aplikacija i rješenja. Tako ih možete izraditi brže i uz manje resursa. U ovoj ćemo lekciji detaljno proučiti kako se koristiti razvojem uz malo kodiranja i kako ga poboljšati umjetnom inteligencijom putem platforme Power Platform.

Power Platform organizacijama pruža priliku da osnaže svoje timove za izradu vlastitih rješenja u intuitivnom okruženju za razvoj uz malo kodiranja ili bez kodiranja. To okruženje pojednostavnjuje postupak izrade rješenja. Uz Power Platform rješenja se mogu izraditi za nekoliko dana ili tjedana, umjesto za nekoliko mjeseci ili godina. Power Platform obuhvaća pet ključnih proizvoda: Power Apps, Power Automate, Power BI, Power Pages i Copilot Studio.

Ova lekcija obuhvaća:

- Uvod u generativnu umjetnu inteligenciju u platformi Power Platform
- Uvod u Copilot i načine njegove upotrebe
- Upotreba generativne umjetne inteligencije za izradu aplikacija i tokova u platformi Power Platform
- Razumijevanje modela umjetne inteligencije u platformi Power Platform uz AI Builder
- Izrada inteligentnih agenata uz Microsoft Copilot Studio

## Ciljevi učenja

Do kraja ove lekcije moći ćete:

- Razumjeti kako Copilot funkcionira u platformi Power Platform.

- Izraditi aplikaciju za praćenje studentskih zadataka za naš obrazovni startup.

- Izraditi tijek obrade računa koji upotrebljava umjetnu inteligenciju za izdvajanje podataka iz računa.

- Primijeniti najbolje prakse pri upotrebi modela umjetne inteligencije Create Text with GPT.

- Razumjeti što je Microsoft Copilot Studio i kako s njim izraditi inteligentne agente.

Alati i tehnologije koje ćete upotrebljavati u ovoj lekciji su:

- **Power Apps**, za aplikaciju za praćenje studentskih zadataka, koja pruža razvojno okruženje s malo kodiranja za izradu aplikacija za praćenje, upravljanje podacima i njihovu interakciju.

- **Dataverse**, za pohranu podataka aplikacije za praćenje studentskih zadataka; Dataverse će pružiti podatkovnu platformu s malo kodiranja za pohranu podataka aplikacije.

- **Power Automate**, za tijek obrade računa, u kojem ćete imati razvojno okruženje s malo kodiranja za izradu tijekova rada kojima se automatizira obrada računa.

- **AI Builder**, za model umjetne inteligencije za obradu računa, u kojem ćete upotrebljavati unaprijed izrađene modele umjetne inteligencije za obradu računa našeg startupa.

## Generativna umjetna inteligencija u platformi Power Platform

Poboljšanje razvoja uz malo kodiranja i izrade aplikacija generativnom umjetnom inteligencijom jedno je od ključnih područja na koja se Power Platform usredotočuje. Cilj je svima omogućiti izradu aplikacija, web-mjesta i nadzornih ploča pogonjenih umjetnom inteligencijom te automatizaciju procesa pomoću umjetne inteligencije, _bez potrebe za stručnošću u području znanosti o podacima_. Taj se cilj ostvaruje integracijom generativne umjetne inteligencije u iskustvo razvoja uz malo kodiranja u platformi Power Platform, u obliku alata Copilot i AI Builder.

### Kako to funkcionira?

Copilot je pomoćnik s umjetnom inteligencijom koji vam omogućuje izradu rješenja na platformi Power Platform tako da prirodnim jezikom, kroz niz razgovornih koraka, opišete svoje zahtjeve. Primjerice, pomoćniku s umjetnom inteligencijom možete reći koja će polja vaša aplikacija upotrebljavati, a on će izraditi aplikaciju i temeljni model podataka. Možete i navesti kako postaviti tijek u alatu Power Automate.

Funkcionalnosti koje pokreće Copilot možete upotrebljavati kao značajku na zaslonima aplikacije kako biste korisnicima omogućili otkrivanje uvida kroz razgovor.

AI Builder je mogućnost umjetne inteligencije dostupna u platformi Power Platform za razvoj uz malo kodiranja. Omogućuje upotrebu modela umjetne inteligencije za automatizaciju procesa i predviđanje ishoda. Uz AI Builder možete dodati umjetnu inteligenciju u aplikacije i tokove povezane s podacima u Dataverseu ili različitim izvorima podataka u oblaku, kao što su SharePoint, OneDrive ili Azure.

Copilot je dostupan u svim proizvodima platforme Power Platform: Power Apps, Power Automate, Power BI, Power Pages i Copilot Studio (prije Power Virtual Agents). AI Builder dostupan je u alatima Power Apps i Power Automate. U ovoj ćemo se lekciji usredotočiti na upotrebu alata Copilot i AI Builder u alatima Power Apps i Power Automate radi izrade rješenja za naš obrazovni startup.

### Copilot u alatu Power Apps

Kao dio platforme Power Platform, Power Apps pruža razvojno okruženje s malo kodiranja za izradu aplikacija za praćenje podataka, upravljanje njima i interakciju s njima. To je paket usluga za razvoj aplikacija sa skalabilnom podatkovnom platformom i mogućnošću povezivanja s uslugama u oblaku i lokalnim podacima. Power Apps omogućuje izradu aplikacija koje se pokreću u preglednicima, na tabletima i telefonima te se mogu dijeliti sa suradnicima. Power Apps olakšava korisnicima početak razvoja aplikacija jednostavnim sučeljem, tako da prilagođene aplikacije može izraditi svaki poslovni korisnik ili profesionalni programer. Iskustvo razvoja aplikacija dodatno je poboljšano generativnom umjetnom inteligencijom putem alata Copilot.

Značajka pomoćnika Copilot s umjetnom inteligencijom u alatu Power Apps omogućuje vam da opišete kakvu aplikaciju trebate i koje informacije želite pratiti, prikupljati ili prikazivati u njoj. Copilot zatim na temelju vašeg opisa generira prilagodljivu aplikaciju Canvas. Nakon toga aplikaciju možete prilagoditi svojim potrebama. Copilot s umjetnom inteligencijom generira i predlaže tablicu u Dataverseu s poljima potrebnima za pohranu podataka koje želite pratiti te nekim oglednim podacima. Kasnije ćemo u ovoj lekciji razmotriti što je Dataverse i kako ga možete upotrebljavati u alatu Power Apps. Zatim tablicu možete prilagoditi svojim potrebama putem razgovornih koraka uz pomoćnika Copilot s umjetnom inteligencijom. Ta je značajka odmah dostupna na početnom zaslonu alata Power Apps.

### Copilot u alatu Power Automate

Kao dio platforme Power Platform, Power Automate korisnicima omogućuje stvaranje automatiziranih tijekova rada između aplikacija i usluga. Pomaže automatizirati ponavljajuće poslovne procese, kao što su komunikacija, prikupljanje podataka i odobravanje odluka. Jednostavno sučelje omogućuje korisnicima svih razina tehničke stručnosti (od početnika do iskusnih programera) automatizaciju radnih zadataka. Iskustvo razvoja tijekova rada dodatno je poboljšano generativnom umjetnom inteligencijom putem alata Copilot.

Značajka pomoćnika Copilot s umjetnom inteligencijom u alatu Power Automate omogućuje vam da opišete kakav vam je tijek potreban i koje radnje želite da izvršava. Copilot zatim na temelju vašeg opisa generira tijek. Nakon toga možete ga prilagoditi svojim potrebama. Copilot s umjetnom inteligencijom također generira i predlaže radnje potrebne za izvršavanje zadatka koji želite automatizirati. Kasnije ćemo u ovoj lekciji razmotriti što su tokovi i kako ih možete upotrebljavati u alatu Power Automate. Zatim radnje možete prilagoditi svojim potrebama putem razgovornih koraka uz pomoćnika Copilot s umjetnom inteligencijom. Ta je značajka odmah dostupna na početnom zaslonu alata Power Automate.

## Izrada inteligentnih agenata uz Microsoft Copilot Studio

[Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/fundamentals-what-is-copilot-studio?WT.mc_id=academic-105485-koreyst) (prije Power Virtual Agents) član je platforme Power Platform namijenjen razvoju uz malo kodiranja i izradi **agenata s umjetnom inteligencijom** — razgovornih pomoćnika koji mogu odgovarati na pitanja, izvršavati radnje i automatizirati zadatke za vaše korisnike. Kao i u ostatku platforme Power Platform, te agente izrađujete u vizualnom okruženju koje daje prednost prirodnom jeziku: opišete što želite da agent radi, a Copilot Studio pomaže sastaviti njegove upute, znanje i radnje.

Za naš obrazovni startup mogli biste izraditi agenta koji odgovara na pitanja studenata o kolegijima, provjerava rokove za zadatke, pa čak i šalje e-poštu nastavniku — sve bez pisanja koda.

Ovo su neke od najnovijih mogućnosti koje Copilot Studio čine moćnim:

- **Generiranje odgovora na temelju vašeg znanja**. Umjesto da ručno sastavljate svaki razgovor, možete povezati **izvore znanja** — javna web-mjesta, SharePoint, OneDrive, Dataverse, prenesene datoteke ili poslovne podatke putem poveznika — a agent će na temelju njih generirati odgovore utemeljene na izvorima.

- **Generativna orkestracija**. Umjesto oslanjanja na krute okidačke izraze, agent upotrebljava umjetnu inteligenciju za razumijevanje zahtjeva i dinamički odabir znanja, tema i radnji koje će kombinirati da bi ga ispunio, uključujući povezivanje nekoliko koraka.

- **Radnje i poveznici**. Agenti mogu *raditi* stvari, a ne samo razgovarati. Agentu možete dodijeliti radnje koje se temelje na više od 1500 unaprijed izrađenih poveznika platforme Power Platform, tokova alata Power Automate, prilagođenih REST API-ja, upita ili poslužitelja **Model Context Protocol (MCP)** .

- **Autonomni agenti**. Agenti nisu ograničeni na odgovaranje u prozoru za razgovor. Možete izraditi **autonomne agente** koje pokreću događaji — primjerice nova poruka e-pošte, novi zapis u Dataverseu ili prijenos datoteke — a zatim rade u pozadini kako bi dovršili zadatak.

- **Orkestracija više agenata**. Agenti mogu pozivati druge agente. Agent u alatu Copilot Studio može predati zadatak drugim agentima ili se njima proširiti, uključujući agente objavljene u alatu Microsoft 365 Copilot i agente izrađene u alatu Microsoft Foundry.

- **Odabir modela**. Uz ugrađene modele možete dodati modele iz kataloga modela Microsoft Foundryja kako biste prilagodili način na koji agent zaključuje i odgovara.

- **Objavljivanje na bilo kojem mjestu**. Kada je izrađen, agent se može objaviti na više kanala — u alatima Microsoft Teams i Microsoft 365 Copilot, na web-mjestu ili u prilagođenoj aplikaciji i drugdje — uz upravljanje sigurnošću, provjerom autentičnosti i analitikom putem okruženja za administraciju platforme Power Platform.

Prvog agenta možete početi izrađivati na adresi [copilotstudio.microsoft.com](https://copilotstudio.microsoft.com?WT.mc_id=academic-105485-koreyst) a više možete saznati u [dokumentaciji za Microsoft Copilot Studio](https://learn.microsoft.com/microsoft-copilot-studio/?WT.mc_id=academic-105485-koreyst).

## Zadatak: Upravljanje studentskim zadacima i računima za naš startup uz Copilot

Naš startup nudi internetske tečajeve studentima. Startup je brzo narastao i sada teško prati potražnju za svojim tečajevima. Zaposlio vas je kao razvojnog inženjera platforme Power Platform kako biste mu pomogli izraditi rješenje s malo kodiranja za upravljanje studentskim zadacima i računima. Rješenje bi trebalo omogućiti praćenje i upravljanje studentskim zadacima putem aplikacije te automatizaciju obrade računa putem tijeka rada. Zatraženo je da za razvoj rješenja upotrijebite generativnu umjetnu inteligenciju.

Kada počinjete upotrebljavati Copilot, možete se poslužiti [bibliotekom upita Copilot za Power Platform](https://github.com/pnp/powerplatform-prompts?WT.mc_id=academic-109639-somelezediko) kako biste započeli s upitima. Ta biblioteka sadrži popis upita koje možete upotrijebiti za izradu aplikacija i tokova pomoću alata Copilot. Možete se poslužiti upitima iz biblioteke i kao primjerima koji pokazuju kako Copilotu opisati svoje zahtjeve.

### Izradite aplikaciju za praćenje studentskih zadataka za naš startup

Nastavnici u našem startupu teško prate studentske zadatke. Za njihovo su praćenje upotrebljavali proračunsku tablicu, no upravljanje njome postalo je teško s porastom broja studenata. Zatražili su od vas da izradite aplikaciju koja će im pomoći pratiti studentske zadatke i upravljati njima. Aplikacija bi im trebala omogućiti dodavanje novih zadataka, pregled zadataka, ažuriranje zadataka i njihovo brisanje. Nastavnicima i studentima trebala bi omogućiti i pregled ocijenjenih i neocijenjenih zadataka.

Aplikaciju ćete izraditi pomoću alata Copilot u alatu Power Apps prema sljedećim koracima:

1. Otvorite [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) početni zaslon.

1. Upotrijebite tekstno polje na početnom zaslonu da biste opisali aplikaciju koju želite izraditi. Primjerice, **_Želim izraditi aplikaciju za praćenje studentskih zadataka i upravljanje njima_**. Kliknite gumb **Pošalji** da biste poslali upit pomoćniku Copilot s umjetnom inteligencijom.

![Opišite aplikaciju koju želite izraditi](../../../translated_images/hr/copilot-chat-prompt-powerapps.84250f341d060830.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot s umjetnom inteligencijom predložit će tablicu u Dataverseu s poljima potrebnima za pohranu podataka koje želite pratiti te nekim oglednim podacima. Zatim tablicu možete prilagoditi svojim potrebama putem razgovornih koraka uz pomoćnika Copilot s umjetnom inteligencijom.

   > **Važno**: Dataverse je temeljna podatkovna platforma za Power Platform. To je podatkovna platforma s malo kodiranja za pohranu podataka aplikacije. Riječ je o potpuno upravljanoj usluzi koja sigurno pohranjuje podatke u Microsoftov oblak i omogućuje se unutar vašeg okruženja Power Platform. Uključuje ugrađene mogućnosti upravljanja podacima, kao što su klasifikacija podataka, porijeklo podataka, precizna kontrola pristupa i drugo. Više o Dataverseu možete saznati [ovdje](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

   ![Predložena polja u novoj tablici](../../../translated_images/hr/copilot-dataverse-table-powerapps.f4cc07b5d5f9327b.webp?WT.mc_id=academic-105485-koreyst)

1. Nastavnici žele slati e-poštu studentima koji su predali svoje zadatke kako bi ih obavještavali o napretku. Pomoću alata Copilot možete dodati novo polje u tablicu za pohranu studentske adrese e-pošte. Primjerice, sljedećim upitom možete dodati novo polje u tablicu: **_Želim dodati stupac za pohranu studentske adrese e-pošte_**. Kliknite gumb **Pošalji** da biste poslali upit pomoćniku Copilot s umjetnom inteligencijom.

![Dodavanje novog polja](../../../translated_images/hr/copilot-new-column.35e15ff21acaf274.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot s umjetnom inteligencijom generirat će novo polje, a zatim ga možete prilagoditi svojim potrebama.

1. Kada završite s tablicom, kliknite gumb **Izradi aplikaciju** da biste izradili aplikaciju.

1. Copilot s umjetnom inteligencijom generirat će prilagodljivu aplikaciju Canvas na temelju vašeg opisa. Nakon toga aplikaciju možete prilagoditi svojim potrebama.

1. Kako bi nastavnici mogli slati e-poštu studentima, pomoću alata Copilot možete dodati novi zaslon u aplikaciju. Primjerice, sljedećim upitom možete dodati novi zaslon u aplikaciju: **_Želim dodati zaslon za slanje e-pošte studentima_**. Kliknite gumb **Pošalji** da biste poslali upit pomoćniku Copilot s umjetnom inteligencijom.

![Dodavanje novog zaslona pomoću upute u upitu](../../../translated_images/hr/copilot-new-screen.2e0bef7132a17392.webp?WT.mc_id=academic-105485-koreyst)

1. Copilot s umjetnom inteligencijom generirat će novi zaslon, a zatim ga možete prilagoditi svojim potrebama.

1. Kada završite s aplikacijom, kliknite gumb **Spremi** da biste spremili aplikaciju.

1. Da biste aplikaciju podijelili s nastavnicima, kliknite gumb **Zajedničko korištenje** pa ponovno kliknite gumb **Zajedničko korištenje** Aplikaciju zatim možete podijeliti s nastavnicima tako da unesete njihove adrese e-pošte.

> **Domaća zadaća**: Aplikacija koju ste upravo izradili dobar je početak, ali može se poboljšati. Uz značajku e-pošte nastavnici mogu slati poruke učenicima samo ručno, tako da upisuju njihove adrese e-pošte. Možete li uz Copilot izraditi automatizaciju koja će nastavnicima omogućiti automatsko slanje poruka učenicima kada predaju zadatke? Savjet: uz odgovarajući upit možete upotrijebiti Copilot u usluzi Power Automate da biste to izradili.

### Izradite tablicu s podacima o računima za naš startup

Financijski tim našeg startupa teško prati račune. Za njihovo praćenje koristili su proračunsku tablicu, no zbog sve većeg broja računa postalo je teško upravljati njima. Zatražili su od vas da izradite tablicu koja će im pomoći pohraniti, pratiti i upravljati podacima o primljenim računima. Tablica bi se trebala upotrijebiti za izradu automatizacije koja će izdvojiti sve podatke o računima i pohraniti ih u tablicu. Tablica bi financijskom timu trebala omogućiti i pregled plaćenih i neplaćenih računa.

Power Platform obuhvaća temeljnu podatkovnu platformu naziva Dataverse koja omogućuje pohranu podataka za vaše aplikacije i rješenja. Dataverse je podatkovna platforma s malo kodiranja za pohranu podataka aplikacija. Riječ je o potpuno upravljanoj usluzi koja sigurno pohranjuje podatke u Microsoftovu oblaku i omogućena je u vašem okruženju Power Platform. Uključuje ugrađene mogućnosti upravljanja podacima, kao što su klasifikacija podataka, porijeklo podataka, detaljna kontrola pristupa i još mnogo toga. Više možete saznati [o Dataverseu ovdje](https://learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro?WT.mc_id=academic-109639-somelezediko).

Zašto bismo za svoj startup trebali upotrebljavati Dataverse? Standardne i prilagođene tablice u Dataverseu pružaju sigurnu mogućnost pohrane podataka u oblaku. Tablice omogućuju pohranu različitih vrsta podataka, slično kao što biste mogli upotrijebiti više radnih listova u jednoj radnoj knjizi programa Excel. Tablice možete upotrebljavati za pohranu podataka specifičnih za potrebe vaše organizacije ili tvrtke. Neke od prednosti koje će naš startup ostvariti uporabom Dataversea uključuju, između ostaloga:

- **Jednostavno upravljanje**: Metapodaci i podaci pohranjuju se u oblaku, pa ne morate brinuti o pojedinostima njihove pohrane ili upravljanja njima. Možete se usredotočiti na izradu aplikacija i rješenja.

- **Sigurnost**: Dataverse pruža sigurnu mogućnost pohrane podataka u oblaku. Možete kontrolirati tko ima pristup podacima u vašim tablicama i kako im može pristupiti, koristeći sigurnost temeljenu na ulogama.

- **Bogati metapodaci**: Vrste podataka i odnosi upotrebljavaju se izravno u aplikaciji Power Apps

- **Logika i provjera valjanosti**: Možete upotrebljavati poslovna pravila, izračunata polja i pravila provjere valjanosti da biste nametnuli poslovnu logiku i održali točnost podataka.

Sada kada znate što je Dataverse i zašto biste ga trebali upotrebljavati, pogledajmo kako uz Copilot možete izraditi tablicu u Dataverseu koja će zadovoljiti potrebe našeg financijskog tima.

> **Napomena** : Ovu ćete tablicu upotrijebiti u sljedećem odjeljku za izradu automatizacije koja će izdvojiti sve podatke o računima i pohraniti ih u tablicu.

Da biste uz Copilot izradili tablicu u Dataverseu, slijedite ove korake:

1. Otvorite početni zaslon [Power Apps](https://make.powerapps.com?WT.mc_id=academic-105485-koreyst) .

2. Na lijevoj navigacijskoj traci odaberite **Tablice** pa kliknite **Opišite novu tablicu**.

![Odaberite novu tablicu](../../../translated_images/hr/describe-new-table.0792373eb757281e.webp?WT.mc_id=academic-105485-koreyst)

1. Na zaslonu **Opišite novu tablicu** opišite tablicu koju želite izraditi u tekstnom polju. Na primjer, **_Želim izraditi tablicu za pohranu podataka o računima_**. Kliknite gumb **Pošalji** da biste upit poslali AI Copilotu.

![Opišite tablicu](../../../translated_images/hr/copilot-chat-prompt-dataverse.feb2f81e5872b9d2.webp?WT.mc_id=academic-105485-koreyst)

1. AI Copilot predložit će tablicu Dataverse s poljima potrebnima za pohranu podataka koje želite pratiti i nekim oglednim podacima. Zatim tablicu možete prilagoditi svojim potrebama pomoću značajke asistenta AI Copilot kroz razgovorne korake.

![Predložena tablica Dataverse](../../../translated_images/hr/copilot-dataverse-table.b3bc936091324d9d.webp?WT.mc_id=academic-105485-koreyst)

1. Financijski tim želi poslati dobavljaču poruku e-pošte kako bi ga obavijestio o trenutačnom statusu računa. Uz Copilot možete u tablicu dodati novo polje za pohranu adrese e-pošte dobavljača. Primjerice, za dodavanje novog polja u tablicu možete upotrijebiti sljedeći upit: **_Želim dodati stupac za pohranu adrese e-pošte dobavljača_**. Kliknite gumb **Pošalji** da biste upit poslali AI Copilotu.

1. AI Copilot generirat će novo polje koje zatim možete prilagoditi svojim potrebama.

1. Kada završite s tablicom, kliknite gumb **Stvori** da biste izradili tablicu.

## Modeli umjetne inteligencije u Power Platformu uz AI Builder

AI Builder je mogućnost umjetne inteligencije s malo kodiranja dostupna u platformi Power Platform koja omogućuje upotrebu modela umjetne inteligencije za automatizaciju procesa i predviđanje ishoda. Uz AI Builder možete dodati umjetnu inteligenciju svojim aplikacijama i tijekovima koji se povezuju s podacima u Dataverseu ili različitim izvorima podataka u oblaku, kao što su SharePoint, OneDrive ili Azure.

## Unaprijed izrađeni modeli umjetne inteligencije i prilagođeni modeli umjetne inteligencije

AI Builder nudi dvije vrste modela umjetne inteligencije: unaprijed izrađene modele umjetne inteligencije i prilagođene modele umjetne inteligencije. Unaprijed izrađeni modeli spremni su za upotrebu, obučio ih je Microsoft i dostupni su u platformi Power Platform. Omogućuju vam da svojim aplikacijama i tijekovima dodate inteligenciju bez prikupljanja podataka i izrade, obuke i objavljivanja vlastitih modela. Te modele možete upotrebljavati za automatizaciju procesa i predviđanje ishoda.

Neki od unaprijed izrađenih modela umjetne inteligencije dostupnih u platformi Power Platform obuhvaćaju:

- **Izdvajanje ključnih izraza**: Ovaj model izdvaja ključne izraze iz teksta.
- **Prepoznavanje jezika**: Ovaj model prepoznaje jezik teksta.
- **Analiza sentimenta**: Ovaj model prepoznaje pozitivan, negativan, neutralan ili mješovit sentiment u tekstu.
- **Čitač posjetnica**: Ovaj model izdvaja podatke s posjetnica.
- **Prepoznavanje teksta**: Ovaj model izdvaja tekst iz slika.
- **Otkrivanje objekata**: Ovaj model otkriva i izdvaja objekte iz slika.
- **Obrada dokumenata**: Ovaj model izdvaja podatke iz obrazaca.
- **Obrada računa**: Ovaj model izdvaja podatke iz računa.

Uz prilagođene modele umjetne inteligencije možete dodati vlastiti model u AI Builder kako bi funkcionirao kao bilo koji prilagođeni model AI Buildera te ga obučiti vlastitim podacima. Te modele možete upotrebljavati za automatizaciju procesa i predviđanje ishoda u aplikacijama Power Apps i Power Automate. Pri upotrebi vlastitog modela primjenjuju se određena ograničenja. Pročitajte više o tim [ograničenjima](https://learn.microsoft.com/ai-builder/byo-model#limitations?WT.mc_id=academic-105485-koreyst).

![Modeli AI Buildera](../../../translated_images/hr/ai-builder-models.8069423b84cfc47f.webp?WT.mc_id=academic-105485-koreyst)

## Zadatak #2 – Izradite tijek obrade računa za naš startup

Financijski tim teško obrađuje račune. Za njihovo praćenje koristili su proračunsku tablicu, no zbog sve većeg broja računa postalo je teško upravljati njima. Zatražili su od vas da izradite tijek rada koji će im pomoći obrađivati račune pomoću umjetne inteligencije. Tijek rada trebao bi im omogućiti izdvajanje podataka iz računa i njihovu pohranu u tablicu Dataverse. Trebao bi im omogućiti i slanje poruke e-pošte financijskom timu s izdvojenim podacima.

Sada kada znate što je AI Builder i zašto biste ga trebali upotrebljavati, pogledajmo kako možete upotrijebiti model umjetne inteligencije za obradu računa u AI Builderu, koji smo ranije obradili, da biste izradili tijek rada koji će financijskom timu pomoći u obradi računa.

Da biste izradili tijek rada koji će financijskom timu pomoći obrađivati račune pomoću modela umjetne inteligencije za obradu računa u AI Builderu, slijedite ove korake:

1. Otvorite početni zaslon [Power Automate](https://make.powerautomate.com?WT.mc_id=academic-105485-koreyst) .

2. U tekstnom polju na početnom zaslonu opišite tijek rada koji želite izraditi. Na primjer, **_Obradi račun kada stigne u moj poštanski sandučić_**. Kliknite gumb **Pošalji** da biste upit poslali AI Copilotu.

   ![Copilot za Power Automate](../../../translated_images/hr/copilot-chat-prompt-powerautomate.f377e478cc8412de.webp?WT.mc_id=academic-105485-koreyst)

3. AI Copilot predložit će radnje koje trebate izvršiti za automatizaciju željenog zadatka. Možete kliknuti gumb **Dalje** da biste prošli sljedeće korake.

4. U sljedećem koraku Power Automate zatražit će da postavite veze potrebne za tijek. Kada završite, kliknite gumb **Stvori tijek** da biste izradili tijek.

5. AI Copilot generirat će tijek koji zatim možete prilagoditi svojim potrebama.

6. Ažurirajte okidač tijeka i postavite vrijednost za **Mapa** na mapu u koju će se pohraniti računi. Primjerice, mapu možete postaviti na **Pristigla pošta**. Kliknite **Prikaži dodatne mogućnosti** i postavite **Samo s privicima** na **Da**. Tako će se osigurati da se tijek pokreće samo kada u mapu stigne poruka e-pošte s privitkom.

7. Uklonite sljedeće radnje iz tijeka: **HTML u tekst**, **Sastavi**, **Sastavi 2**, **Sastavi 3** i **Sastavi 4** jer ih nećete upotrebljavati.

8. Uklonite radnju **Uvjet** iz tijeka jer je nećete upotrebljavati. Tijek bi trebao izgledati kao na sljedećoj snimci zaslona:

   ![power automate, uklanjanje radnji](../../../translated_images/hr/powerautomate-remove-actions.7216392fe684ceba.webp?WT.mc_id=academic-105485-koreyst)

9. Kliknite gumb **Dodaj radnju** i potražite **Dataverse**. Odaberite radnju **Dodaj novi redak** .

10. U radnji **Izdvoji podatke iz računa** ažurirajte polje **Datoteka računa** tako da pokazuje na polje **Sadržaj privitka** iz poruke e-pošte. Tako će se osigurati da tijek izdvaja podatke iz privitka računa.

11. Odaberite **tablicu** koju ste ranije izradili. Primjerice, možete odabrati tablicu **Podaci o računu** . Odaberite dinamički sadržaj iz prethodne radnje da biste popunili sljedeća polja:

    - ID
    - Iznos
    - Datum
    - Naziv
    - Status – postavite **Status** na **Na čekanju**.
    - Adresa e-pošte dobavljača – upotrijebite dinamički sadržaj **From** iz okidača **When a new email arrives** .

    ![power automate, dodavanje retka](../../../translated_images/hr/powerautomate-add-row.5edce45e5dd3d51e.webp?WT.mc_id=academic-105485-koreyst)

12. Kada završite s tijekom, kliknite gumb **Spremi** da biste spremili tijek. Zatim ga možete testirati slanjem poruke e-pošte s računom u mapu koju ste naveli u okidaču.

> **Domaća zadaća**: Tijek koji ste upravo izradili dobar je početak. Sada razmislite kako možete izraditi automatizaciju koja će našem financijskom timu omogućiti slanje poruke e-pošte dobavljaču kako bi ga obavijestio o trenutačnom statusu računa. Savjet: tijek se mora pokrenuti kada se promijeni status računa.

## Upotrijebite model umjetne inteligencije za generiranje teksta u usluzi Power Automate

Model umjetne inteligencije Create Text with GPT u AI Builderu omogućuje generiranje teksta na temelju upita, a pokreće ga usluga Microsoft Azure OpenAI. Ta vam mogućnost omogućuje uključivanje tehnologije GPT-a (Generative Pre-Trained Transformer) u aplikacije i tijekove radi izrade raznih automatiziranih tijekova i naprednih aplikacija.

GPT modeli prolaze opsežnu obuku na velikim količinama podataka, što im omogućuje da na temelju upita stvaraju tekst koji vrlo nalikuje ljudskom jeziku. Kada se integriraju s automatizacijom tijeka rada, modeli umjetne inteligencije poput GPT-a mogu pojednostavniti i automatizirati širok raspon zadataka.

Primjerice, možete izraditi tijekove koji automatski generiraju tekst za različite namjene, kao što su nacrti poruka e-pošte, opisi proizvoda i drugo. Model možete upotrijebiti i za generiranje teksta za različite aplikacije, primjerice chatbotove i aplikacije za korisničku podršku koje agentima omogućuju učinkovito odgovaranje na upite korisnika.

![izraditi upit](../../../translated_images/hr/create-prompt-gpt.69d429300c2e870a.webp?WT.mc_id=academic-105485-koreyst)

Da biste saznali kako upotrijebiti ovaj model umjetne inteligencije u usluzi Power Automate, prođite kroz modul [Dodajte inteligenciju uz AI Builder i GPT](https://learn.microsoft.com/training/modules/ai-builder-text-generation/?WT.mc_id=academic-109639-somelezediko) .

## Odlično obavljeno! Nastavite učiti

Nakon što dovršite ovu lekciju, pogledajte našu [kolekciju za učenje o generativnoj umjetnoj inteligenciji](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) kako biste nastavili produbljivati svoje znanje o generativnoj umjetnoj inteligenciji!

Želite prilagoditi Copilot i izvući više iz njega? Istražite [Awesome Copilot](https://github.com/github/awesome-copilot?WT.mc_id=academic-105485-koreyst) — kolekciju uputa, agenata, vještina i konfiguracija koju je pridonijela zajednica, a koja će vam pomoći da najbolje iskoristite GitHub Copilot.

Prijeđite na lekciju 11, u kojoj ćemo pogledati kako [integrirati generativnu umjetnu inteligenciju uz pozivanje funkcija](../11-integrating-with-function-calling/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->