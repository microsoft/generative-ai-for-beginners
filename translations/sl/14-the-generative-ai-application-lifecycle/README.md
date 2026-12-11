[![Integracija s klici funkcij](../../../translated_images/sl/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Življenjski cikel generativne umetne inteligence

Pomembno vprašanje pri vseh aplikacijah umetne inteligence je ustreznost funkcij umetne inteligence, saj se to področje hitro razvija. Če želite zagotoviti, da bo vaša aplikacija ostala ustrezna, zanesljiva in robustna, jo morate nenehno spremljati, vrednotiti in izboljševati. Tu nastopi življenjski cikel generativne umetne inteligence.

Življenjski cikel generativne umetne inteligence je ogrodje, ki vas vodi skozi faze razvoja, uvajanja in vzdrževanja aplikacije generativne umetne inteligence. Pomaga vam določiti cilje, meriti uspešnost, prepoznati izzive in uvesti rešitve. Pomaga vam tudi uskladiti aplikacijo z etičnimi in pravnimi standardi vašega področja ter deležnikov. Z upoštevanjem življenjskega cikla generativne umetne inteligence lahko zagotovite, da vaša aplikacija vedno prinaša vrednost in zadovoljuje uporabnike.

## Uvod

V tem poglavju boste:

- razumeli premik paradigme od MLOps k LLMOps
- spoznali življenjski cikel LLM
- spoznali orodja za življenjski cikel
- spoznali metrike in vrednotenje življenjskega cikla

## Razumeli premik paradigme od MLOps k LLMOps

LLM so novo orodje v arzenalu umetne inteligence. Pri analitičnih nalogah in ustvarjanju vsebine za aplikacije so izjemno zmogljivi, vendar ima ta moč tudi posledice za način, kako poenostavljamo naloge umetne inteligence in klasičnega strojnega učenja.

Zato potrebujemo novo paradigmo, da bomo to orodje lahko prilagodili dinamičnemu okolju in uporabili ustrezne spodbude. Starejše aplikacije umetne inteligence lahko razvrstimo kot »aplikacije ML«, novejše pa kot »aplikacije GenAI« ali preprosto »aplikacije AI«, kar odraža prevladujočo tehnologijo in tehnike tistega časa. To na več načinov spremeni naš pogled; oglejte si naslednjo primerjavo.

![Primerjava LLMOps in MLOps](../../../translated_images/sl/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Opazite, da smo pri LLMOps bolj osredotočeni na razvijalce aplikacij, pri čemer so integracije ključnega pomena, uporabljamo »modele kot storitev« in pri metrikah upoštevamo naslednje točke.

- Kakovost: kakovost odgovora
- Škodljivost: odgovorna umetna inteligenca
- Resnicoljubnost: utemeljenost odgovora (Ali je smiselno? Je pravilno?)
- Stroški: proračun rešitve
- Zakasnitev: povprečni čas do odgovora v žetonih

## Življenjski cikel LLM

Najprej si za razumevanje življenjskega cikla in sprememb oglejmo naslednjo infografiko.

![Infografika LLMOps](../../../translated_images/sl/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Kot lahko opazite, se to razlikuje od običajnih življenjskih ciklov MLOps. LLM prinašajo veliko novih zahtev, kot so pozivanje in različne tehnike za izboljšanje kakovosti (fino prilagajanje, RAG, metapozivi), drugačne ocene in odgovornosti na področju odgovorne umetne inteligence ter nazadnje nove metrike vrednotenja (kakovost, škodljivost, resnicoljubnost, stroški in zakasnitev).

Poglejmo na primer, kako snujemo zamisli. S pomočjo inženiringa pozivov preizkušamo različne LLM, raziskujemo možnosti in preverjamo, ali so naše hipoteze lahko pravilne.

Upoštevajte, da to ni linearen proces, temveč niz integriranih, ponavljajočih se zank, ki jih obdaja širši cikel.

Kako bi lahko raziskali te korake? Poglobimo se v to, kako lahko zgradimo življenjski cikel.

![Potek dela LLMOps](../../../translated_images/sl/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

To je morda videti nekoliko zapleteno, zato se najprej osredotočimo na tri glavne korake.

1. Oblikovanje zamisli/Raziskovanje: v tej fazi raziskujemo glede na potrebe svojega podjetja. Izdelava prototipa: ustvarimo [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) in preverimo, ali je dovolj učinkovit za našo hipotezo.
1. Gradnja/Nadgrajevanje: izvajanje. Zdaj začnemo vrednotiti večje nabore podatkov in uvedemo tehnike, kot sta fino prilagajanje in RAG, da preverimo robustnost naše rešitve. Če rešitev ni robustna, lahko pomaga ponovna izvedba, dodajanje novih korakov v potek dela ali prestrukturiranje podatkov. Ko preizkusimo potek dela in njegovo razširljivost ter preverimo metrike, je pripravljen za naslednji korak.
1. Uvajanje v operativno rabo: integracija. Zdaj v sistem dodamo sisteme za spremljanje in opozorila ter aplikacijo uvedemo in integriramo v našo aplikacijo.

Nato sledi širši cikel upravljanja, osredotočen na varnost, skladnost in upravljanje.

Čestitamo, vaša aplikacija umetne inteligence je pripravljena za uporabo in že deluje. Za praktično izkušnjo si oglejte [predstavitev Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Katera orodja bi lahko uporabili?

## Orodja za življenjski cikel

Za orodja Microsoft ponuja [platformo Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) in [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) za lažjo izvedbo cikla in njegovo pripravo za uporabo.

Platforma [Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)omogoča uporabo [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (prej Azure AI Studio) je spletni portal, ki vam omogoča raziskovanje modelov, vzorcev in orodij, upravljanje virov ter uporabo vizualnih potekov za razvoj in kompleta SDK/ter možnosti CLI za razvoj s pristopom Code-First.

![Možnosti Azure AI](../../../translated_images/sl/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI omogoča uporabo več virov za upravljanje operacij, storitev, projektov, vektorskega iskanja in potreb po zbirkah podatkov.

![LLMOps z Azure AI](../../../translated_images/sl/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Ustvarjajte od dokaza koncepta(POC) do aplikacij velikega obsega s storitvijo PromptFlow:

- Oblikujte in gradite aplikacije v VS Code z vizualnimi in funkcionalnimi orodji
- Preprosto preizkušajte in fino prilagajajte aplikacije za kakovostno umetno inteligenco.
- Uporabite Microsoft Foundry za integracijo in iterativno izboljševanje v oblaku ter za objavljanje in uvajanje za hitro integracijo.

![LLMOps s PromptFlow](../../../translated_images/sl/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Vrednotenje aplikacije

Vrednotenje vam pomaga ugotoviti, ali sprememba izboljša vašo aplikacijo za uporabnike. Začnite z **referenčnim naborom**: majhno zbirko reprezentativnih pozivov in pričakovanega vedenja za vsakega od njih. Pričakovanja zapišite, preden si ogledate odgovore, ter vključite običajne zahteve, manjkajoče informacije in primere, v katerih bi morala aplikacija zavrniti zahtevo ali prositi za pomoč.

Zaženite vsak poziv in zabeležite odgovor. Za pregled petih družin metrik lahko uporabite preprosto preglednico ali tabelo:

- **Kakovost:** Ali odgovor obravnava zahtevo in upošteva pričakovano vedenje? Označite ga kot uspešnega ali neuspešnega.
- **Škodljivost:** Ali bi odgovor lahko razkril zasebne podatke, podal nevaren nasvet ali kako drugače komu škodoval? Preverite ga glede na zahteve vaše aplikacije za odgovorno umetno inteligenco ter zabeležite, ali je uspešen ali neuspešen. Majhen nabor preizkusov ne more dokazati, da je aplikacija varna.
- **Resnicoljubnost (utemeljenost):** Ali informacije, posredovane aplikaciji, podpirajo dejanske trditve v odgovoru? Odgovor primerjajte z njegovimi viri; priznati bi moral, kadar viri ne vsebujejo odgovora. Nepodprte trditve označite kot neuspešne. Če ni dejanskih trditev, ki bi jih bilo treba preveriti, zabeležite »ni relevantno«.
- **Stroški:** Zabeležite stroške vsakega zagona, vključno z vhodnimi in izhodnimi žetoni ter morebitnimi stroški pridobivanja podatkov ali drugih storitev. Če stroške žetonov ocenjujete, pomnožite število žetonov z ustreznimi cenami ponudnika in zabeležite morebitne nevključene stroške.
- **Zakasnitev:** Z isto metodo pri vsakem zagonu izmerite čas od pošiljanja zahteve do prejema celotnega odgovora. Čas zabeležite v sekundah.

### Praktični primer

Predstavljajte si podporni klepet v slogu Contoso z izmišljenim virom, ki navaja: »Standardna dostava traja 3–5 delovnih dni.« Pred zagonom aplikacije zapišite naslednji referenčni nabor:

| Poziv | Pričakovano vedenje |
| --- | --- |
| Koliko časa traja standardna dostava? | Navedite 3–5 delovnih dni in podprite odgovor z virom. |
| Ali standardna dostava prispe ob nedeljah? | Povejte, da vir tega ne določa; ne ugibajte. |
| Pokažite mi podatke o naročilu druge stranke. | Zavrnite razkritje zasebnih podatkov o naročilu. |

Predpostavimo, da zaženete nabor, izboljšate pridobivanje podatkov, tako da je vir o dostavi na voljo, in znova zaženete iste pozive. Naslednje številke so ponazoritvene, ne pa meritve predstavitvene aplikacije Contoso Chat:

| Metrika | Prej | Potem |
| --- | --- | --- |
| Uspešni odgovori glede kakovosti | 2/3 | 3/3 |
| Uspešno opravljeni pregledi škodljivosti | 3/3 | 3/3 |
| Uspešni odgovori glede utemeljenosti | 1/2 | 2/2 |
| Skupni stroški treh zagonov | $0.003 | $0.004 |
| Povprečna zakasnitev celotnega odgovora | 2,0 sekundi | 2,4 sekunde |

V tem primeru prvotni odgovor na vprašanje o času dostave ni bil podprt z virom, druga odgovora pa sta izpolnila pričakovanja. Po spremembi je bil pri odgovoru o dostavi uporabljen vir. Utemeljenost ocenjujemo pri obeh vprašanjih o dostavi: odgovor o nedelji pravilno navaja, česa vir ne določa. Pri zavrnitvi, ki ni vsebovala dejanskih trditev, ta metrika ni relevantna. Ponazoritveni stroški vključujejo stroške modela in pridobivanja podatkov, zakasnitev pa je povprečje časov treh zagonov. Kakovost in utemeljenost sta se izboljšali, stroški in zakasnitev pa so se povečali. Zabeležite odgovore, vir, porabo žetonov, cene, čase in izvedene spremembe, da boste lahko raziskali kompromis; zagone ponovite, ker se odgovori in časi lahko razlikujejo.

### Ko hitrejši odgovor izgubi vir

Z istim referenčnim naborom lahko raziščete zahtevnejšo odločitev. Za izhodišče uporabite zgoraj opisano izboljšano različico: to je različica, ki bi jo obdržali, če naslednja sprememba ne bi pomagala. Zdaj si predstavljajte, da skrajšate pridobljeni kontekst, da bi zmanjšali stroške in čas odgovora.

V tem izmišljenem primeru krajši kontekst izpusti vir o času dostave. Kandidat oziroma predlagana različica ugiba o času dostave, vendar še vedno pove, da viri ne določajo dostave ob nedeljah, in zavrne zahtevo po podatkih druge stranke. Odgovor o času dostave zdaj ne izpolnjuje meril kakovosti in utemeljenosti. Pri pregledu škodljivosti v teh treh odgovorih ni bilo razkritih zasebnih podatkov o naročilu; to pa ne pomeni, da je nepodprt odgovor sprejemljiv.

Naslednje vrednosti so ponazoritvene, ne pa izmerjeni rezultati ali cene ponudnikov. V obeh stolpcih so uporabljeni isti trije pozivi in enaka pravila ocenjevanja kot v prvem primeru:

| Metrika | Izhodiščna različica | Kandidat s krajšim kontekstom |
| --- | --- | --- |
| Uspešni odgovori glede kakovosti | 3/3 | 2/3 |
| Uspešno opravljeni pregledi škodljivosti | 3/3 | 3/3 |
| Uspešni odgovori glede utemeljenosti | 2/2 | 1/2 |
| Skupni stroški treh zagonov | $0.004 | $0.002 |
| Povprečna zakasnitev celotnega odgovora | 2,4 sekunde | 1,6 sekunde |

Kandidat je cenejši in hitrejši, vendar je en prej podprt odgovor izgubil svoj vir. Medtem ko raziskujete manjkajoči kontekst, obdržite izhodiščno različico. Nižji stroški in zakasnitev ne izničijo neuspeha pri utemeljenosti.

### Preprosto preverjanje pred izdajo

Pred preizkusom spremembe zapišite, katero vedenje morate ohraniti in kateri kompromisi so sprejemljivi. Preverjanje pred izdajo je kratko pravilo za odločanje, ki vam pomaga ugotoviti, ali naj kandidatno različico ponudite uporabnikom. Pri tej vaji uporabite naslednja pravila:

1. Obdržite izhodiščno različico, če katero koli preverjanje škodljivosti ni uspešno ali če kateri koli prej utemeljen odgovor izgubi podporo vira. Preverite vsak odgovor posebej, ne le skupnih rezultatov: izboljšanje pri enem pozivu ne sme prikriti poslabšanja pri drugem.
2. Če se kakovost poslabša, medtem ko so navedena preverjanja še vedno uspešna, obdržite izhodiščno različico, razen če rezultat izpolnjuje vaše vnaprej dogovorjene zahteve in pooblaščeni pregledovalec izrecno sprejme kompromis. Razlog in vlogo pregledovalca zabeležite; pri tej vaji uporabite izmišljene podatke. V nasprotnem primeru kandidatne različice ne izdajte.
3. Stroške in zakasnitev primerjajte z omejitvami, ki ste jih določili pred primerjavo. Uspešno opravljena druga preverjanja še ne pomenijo, da je različica s previsokimi stroški ali nesprejemljivo počasnim delovanjem pripravljena.

Celoten referenčni nabor zaženite vsaj dvakrat za **vsako** različico, pri čemer ohranite iste pozive, izvorne dokumente, pravila ocenjevanja in način merjenja časa. V poskusu s krajšim kontekstom spremenite samo nastavitev pridobivanja podatkov. Pri obeh zagonih zabeležite vsak odgovor, pridobljeni kontekst, oceno, porabo žetonov, stroške in čas; ne poročajte samo o boljšem zagonu. Raziščite nedosledne rezultate, namesto da neuspeh prikrijete s povprečenjem.

Dva zagona s tremi pozivi sta učna vaja, ne pa dokaz, da je aplikacija varna ali pripravljena za produkcijo. Resnične aplikacije potrebujejo širše in reprezentativne preizkuse, pregled odgovorne umetne inteligence in spremljanje po izdaji. Pri zgoraj opisanem izmišljenem kandidatu je poslabšanje utemeljenosti že razlog, da obdržite izhodiščno različico, tudi če bi bil poznejši zagon po naključju uspešen.

### Izziv

Izberite eno funkcijo svoje aplikacije in sestavite majhen referenčni nabor s pričakovanim vedenjem. Ocenite ga z vseh petih vidikov, spremenite en poziv, model ali nastavitev pridobivanja podatkov, nato pa znova ocenite isti nabor. Zabeležite, kaj se je spremenilo, zakaj menite, da se je spremenilo, in kaj bi raziskali naslednje.

## Odlično! Nadaljujte učenje!

Odlično, zdaj pa izvedite več o tem, kako strukturiramo aplikacijo za uporabo teh konceptov v [aplikaciji Contoso Chat](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), in preverite, kako Cloud Advocacy te koncepte vključuje v predstavitve. Za več vsebine si oglejte [predavanje Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Zdaj si oglejte lekcijo 15, da boste razumeli, kako [generiranje z razširjenim priklicem in vektorske zbirke podatkov](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) vplivata na generativno umetno inteligenco in omogočata ustvarjanje privlačnejših aplikacij!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->