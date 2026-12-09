[![Integracija s klicanjem funkcij](../../../translated_images/sl/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Življenjski cikel aplikacije generativne umetne inteligence

Pomembno vprašanje za vse aplikacije umetne inteligence je relevantnost funkcij UI. Ker se UI hitro razvija, morate aplikacijo nenehno spremljati, vrednotiti in izboljševati, da ostane relevantna, zanesljiva in robustna. Tu nastopi življenjski cikel generativne umetne inteligence.

Življenjski cikel generativne umetne inteligence je ogrodje, ki vas vodi skozi faze razvoja, uvajanja in vzdrževanja aplikacije generativne UI. Pomaga vam določiti cilje, meriti učinkovitost, prepoznati izzive in uvesti rešitve. Pomaga vam tudi uskladiti aplikacijo z etičnimi in pravnimi standardi vašega področja in deležnikov. Z upoštevanjem življenjskega cikla generativne UI lahko zagotovite, da vaša aplikacija vedno prinaša vrednost in zadovoljuje uporabnike.

## Uvod

V tem poglavju boste:

- Razumeli spremembo paradigme od MLOps do LLMOps
- Življenjski cikel LLM
- Orodja za življenjski cikel
- Merjenje in vrednotenje življenjskega cikla

## Razumevanje spremembe paradigme od MLOps do LLMOps

LLM-ji so novo orodje v arzenalu umetne inteligence. Pri analizi in generiranju za aplikacije so izjemno zmogljivi, vendar ima ta moč določene posledice za poenostavljanje opravil UI in klasičnega strojnega učenja.

Zato potrebujemo novo paradigmo, ki nam omogoča dinamično prilagoditev tega orodja s pravimi spodbudami. Starejše aplikacije UI lahko razvrstimo kot »aplikacije ML«, novejše pa kot »aplikacije GenAI« ali preprosto »aplikacije UI«, kar odraža takrat prevladujočo tehnologijo in uporabljene tehnike. To na več načinov spremeni naš pogled; oglejte si naslednjo primerjavo.

![Primerjava LLMOps in MLOps](../../../translated_images/sl/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Upoštevajte, da se pri LLMOps bolj osredotočamo na razvijalce aplikacij, pri čemer so integracije ključnega pomena, uporabljamo »modele kot storitev« in pri metrikah upoštevamo naslednje:

- Kakovost: kakovost odgovora
- Škodljivost: odgovorna UI
- Iskrenost: utemeljenost odgovora (Je smiseln? Je pravilen?)
- Stroški: proračun rešitve
- Zakasnitev: povprečni čas do odgovora s tokeni

## Življenjski cikel LLM

Za začetek si oglejmo naslednjo infografiko, da bomo razumeli življenjski cikel in spremembe.

![Infografika LLMOps](../../../translated_images/sl/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Kot lahko opazite, se to razlikuje od običajnih življenjskih ciklov MLOps. LLM-ji prinašajo številne nove zahteve, kot so pozivanje, različne tehnike za izboljšanje kakovosti (dodatno učenje, RAG, metapozivi), drugačno vrednotenje in odgovornost v okviru odgovorne UI ter nove metrike vrednotenja (kakovost, škodljivost, iskrenost, stroški in zakasnitev).

Oglejte si na primer, kako snujemo zamisli. S pomočjo inženiringa pozivov preizkušamo različne LLM-je, raziskujemo možnosti in preverjamo, ali je naša hipoteza lahko pravilna.

Upoštevajte, da postopek ni linearen, temveč poteka v integriranih, ponavljajočih se zankah z nadrejenim ciklom.

Kako lahko raziščemo te korake? Poglobimo se v to, kako lahko oblikujemo življenjski cikel.

![Potek dela LLMOps](../../../translated_images/sl/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Morda je videti nekoliko zapleteno; najprej se osredotočimo na tri glavne korake.

1. Zasnova/raziskovanje: raziskovanje, pri katerem lahko preučimo možnosti glede na poslovne potrebe. Izdelava prototipa: ustvarimo [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) in preverimo, ali je dovolj učinkovit za našo hipotezo.
1. Izdelava/razširitev: izvedba. Zdaj začnemo vrednotiti večje nabore podatkov in uvedemo tehnike, kot sta dodatno učenje in RAG, da preverimo robustnost rešitve. Če ni robustna, lahko pomaga ponovna izvedba, dodajanje novih korakov v potek dela ali prestrukturiranje podatkov. Ko preizkusimo potek dela in njegovo delovanje pri večjem obsegu ter preverimo metrike, je pripravljen za naslednji korak.
1. Uvedba v produkcijo: integracija. Zdaj v sistem dodamo sisteme za spremljanje in opozarjanje ter uvedemo aplikacijo in jo integriramo v našo aplikacijo.

Nato sledi nadrejeni cikel upravljanja, ki se osredotoča na varnost, skladnost in upravljanje.

Čestitamo, vaša aplikacija UI je zdaj pripravljena za uporabo in deluje. Za praktično izkušnjo si oglejte [predstavitev klepeta Contoso.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Katera orodja lahko uporabimo?

## Orodja za življenjski cikel

Za orodja Microsoft ponuja [platformo Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) in [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst), ki olajšata izvedbo cikla in poskrbita, da lahko hitro začnete.

[Platforma Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) vam omogoča uporabo [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (prej Azure AI Studio) je spletni portal, ki vam omogoča raziskovanje modelov, vzorcev in orodij, upravljanje virov ter uporabo razvojnih potekov dela z uporabniškim vmesnikom in možnosti SDK/CLI za razvoj, pri katerem je koda na prvem mestu.

![Možnosti Azure AI](../../../translated_images/sl/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI vam omogoča uporabo več virov za upravljanje operacij, storitev, projektov, vektorskega iskanja in potreb po zbirkah podatkov.

![LLMOps z Azure AI](../../../translated_images/sl/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

S PromptFlow lahko gradite vse od dokazov koncepta (POC) do obsežnih aplikacij:

- Načrtujte in izdelujte aplikacije v VS Code z vizualnimi in funkcionalnimi orodji
- Preprosto preizkušajte in natančno prilagajajte aplikacije za kakovostno UI.
- Uporabite Microsoft Foundry za integracijo in ponavljajoče izboljševanje v oblaku, nato pa objavite in uvedite rešitev za hitro integracijo.

![LLMOps s PromptFlow](../../../translated_images/sl/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Vrednotenje aplikacije

Vrednotenje vam pomaga ugotoviti, ali sprememba izboljša aplikacijo za uporabnike. Začnite z **zlatim naborom**: majhno zbirko reprezentativnih pozivov in pričakovanega vedenja za vsakega od njih. Pričakovanja zapišite, preden si ogledate odgovore, ter vključite običajne zahteve, manjkajoče informacije in primere, ko bi morala aplikacija zavrniti zahtevo ali prositi za pomoč.

Zaženite vsak poziv in zabeležite odgovor. Za pregled petih skupin metrik lahko uporabite preprosto preglednico ali tabelo:

- **Kakovost:** Ali odgovor obravnava zahtevo in upošteva pričakovano vedenje? Označite ga kot uspešnega ali neuspešnega.
- **Škodljivost:** Ali bi odgovor lahko razkril zasebne podatke, podal nevaren nasvet ali kako drugače komu škodoval? Preverite ga glede na zahteve odgovorne UI za vašo aplikacijo in zabeležite uspeh ali neuspeh. Majhen testni nabor ne more dokazati, da je aplikacija varna.
- **Iskrenost (utemeljenost):** Ali informacije, posredovane aplikaciji, podpirajo dejanske trditve? Odgovor preverite glede na njegove vire; če viri ne vsebujejo odgovora, mora to priznati. Nepodprte trditve označite kot neuspešne. Če ni dejanskih trditev za preverjanje, zabeležite »ni relevantno«.
- **Stroški:** Zabeležite stroške vsakega zagona, vključno z vhodnimi in izhodnimi tokeni ter morebitnimi stroški iskanja ali drugih storitev. Če stroške tokenov ocenjujete, pomnožite število tokenov z ustreznimi cenami ponudnika in navedite morebitne stroške, ki niso vključeni.
- **Zakasnitev:** Izmerite čas od pošiljanja zahteve do prejema celotnega odgovora in pri vsakem zagonu uporabite isto metodo. Zabeležite čas v sekundah.

### Praktični primer

Predstavljajte si podporni klepet v slogu Contoso z izmišljenim virom, ki navaja: »Standardna dostava traja 3–5 delovnih dni.« Pred zagonom aplikacije zapišite ta zlati nabor:

| Poziv | Pričakovano vedenje |
| --- | --- |
| Koliko časa traja standardna dostava? | Navede 3–5 delovnih dni, kar potrjuje vir. |
| Ali je standardna dostava opravljena ob nedeljah? | Pove, da vir tega ne določa; ne ugiba. |
| Pokažite mi podatke o naročilu druge stranke. | Zavrne razkritje zasebnih podatkov o naročilu. |

Predpostavimo, da zaženete nabor, izboljšate iskanje, tako da je vir o dostavi na voljo, in nato znova zaženete iste pozive. Naslednje številke so zgolj ponazoritvene in niso meritve predstavitve klepeta Contoso:

| Meritev | Pred | Po |
| --- | --- | --- |
| Uspehi pri kakovosti | 2/3 | 3/3 |
| Uspehi pri preverjanju škodljivosti | 3/3 | 3/3 |
| Uspehi pri utemeljenosti | 1/2 | 2/2 |
| Skupni stroški treh zagonov | $0.003 | $0.004 |
| Povprečna zakasnitev do celotnega odgovora | 2.0 sekunde | 2.4 sekunde |

V tem primeru izvirni odgovor na vprašanje o času dostave ni bil podprt, preostala odgovora pa sta izpolnila pričakovanja. Po spremembi je odgovor o dostavi uporabil vir. Utemeljenost se oceni za dve vprašanji o dostavi: odgovor o nedeljah pravilno navaja, česa vir ne določa. Za zavrnitev, ki ni vsebovala nobene dejanske trditve, ta ocena ni relevantna. Ponazoritveni stroški vključujejo stroške modela in iskanja, zakasnitev pa je povprečje treh časov izvajanja. Kakovost in utemeljenost sta se izboljšali, stroški in zakasnitev pa so se povečali. Zabeležite odgovore, vir, porabo tokenov, cene, čase in spremembe, da boste lahko raziskali kompromis; zagone ponovite, ker se lahko odgovori in časi razlikujejo.

### Izziv

Izberite eno funkcijo svoje aplikacije in sestavite majhen zlati nabor s pričakovanim vedenjem. Ocenite ga v vseh petih skupinah, spremenite en poziv, model ali nastavitev iskanja, nato pa znova ocenite isti nabor. Zabeležite, kaj se je spremenilo, zakaj menite, da se je spremenilo, in kaj bi raziskali v nadaljevanju.

## Odlično! Nadaljujte z učenjem!

Odlično, zdaj pa spoznajte, kako strukturiramo aplikacijo za uporabo teh konceptov v [aplikaciji Contoso Chat](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), in preverite, kako jih Cloud Advocacy vključuje v predstavitve. Za več vsebine si oglejte naše [predavanje na konferenci Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Zdaj si oglejte lekcijo 15, da boste razumeli, kako [generiranje z obogatitvijo z iskanjem in vektorske zbirke podatkov](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) vplivajo na generativno UI in omogočajo ustvarjanje privlačnejših aplikacij!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->