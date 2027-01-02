# Izbira in konfiguriranje ponudnika LLM 🔑

Naloge **je mogoče** nastaviti tudi za delo z eno ali več uvedbami velikih jezikovnih modelov (LLM) prek podprtega ponudnika storitev, kot so OpenAI, Azure ali Hugging Face. Ti zagotavljajo _gostovano končno točko_ (API) do katere lahko programsko dostopamo z ustreznimi poverilnicami (ključem ali žetonom API). V tem tečaju obravnavamo te ponudnike:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) z različnimi modeli, vključno z osnovno serijo GPT.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) za modele OpenAI s poudarkom na primernosti za podjetja
 - [Modeli Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) za modele OpenAI, Meta, Mistral, Cohere, Microsoft in drugih, z avtentikacijo Microsoft Entra ID ali ključem API vira, če jo končna točka podpira
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) za odprtokodne modele in strežnik za sklepanje
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) ali [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) za lokalno sklepanje po začetnem prenosu, z ločenimi preverjanji podpore/za izvajalna okolja modelov

**Za te vaje boste morali uporabiti svoje račune**. Naloge niso obvezne, zato lahko glede na svoje zanimanje nastavite enega, vse ali nobenega od ponudnikov. Nekaj napotkov za registracijo:

| Registracija | Stroški | Ključ API | Igrišče | Opombe |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Cenik](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Na podlagi projektov](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Brez kode, splet](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Na voljo je več modelov |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Cenik](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [Hitri začetek SDK](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Hitri začetek v Studiu](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Za dostop je treba zaprositi vnaprej](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Cenik](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Nastavitev projekta](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Igrišče Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Potrebna je naročnina Azure; preverite stroške/orodij, upravičenost do preizkusa in kvote modela |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Cenik](https://huggingface.co/pricing) | [Žetoni za dostop](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [Hugging Chat ima omejeno število modelov](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Deluje v vaši napravi; potrebna je strojna oprema/in prostor za shranjevanje | Ni potrebno | [Lokalni CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Predogled; sklepanje brez povezave po prenosu, ni enakovredno API-ju v oblaku |
| | | | | |

Sledite spodnjim navodilom, da _konfigurirate_ to skladišče za uporabo z različnimi ponudniki. Naloge, ki zahtevajo določenega ponudnika, bodo v imenu datoteke vsebovale eno od teh oznak:

- `aoai` - zahteva končno točko in ključ Azure OpenAI
- `oai` - zahteva končno točko in ključ OpenAI
- `hf` - zahteva žeton Hugging Face
- `githubmodels` - predpona podedovanega imena datoteke; ti primeri uporabljajo modele Microsoft Foundry. Za večino je potreben ključ; samostojni skript z receptom Python v lekciji 06 podpira tudi Entra ID.

Konfigurirate lahko enega, nobenega ali vse ponudnike. Povezane naloge bodo preprosto javile napako, če poverilnice manjkajo.

## Pregled življenjskega cikla modela

Pred uvedbo preverite, ali bo izbrani model na voljo toliko časa, kot ga potrebujete. **Opustitev** lahko novim udeležencem prepreči uvedbo modela, tudi če obstoječe uvedbe še delujejo; **umik** ustavi sklepanje. Ta pregled je bil opravljen **11. decembra 2026** za obdobje učenja, ki se konča **11. junija 2027**.

Spodnje izbire temeljijo na trenutno objavljenih informacijah in ne zagotavljajo, da ponudniki ne bodo objavili novih obvestil. Azure in neposredni OpenAI imata različna časovna načrta. Preverite točen **različico modela**, storitev gostovanja, regijo in vrsto uvedbe (način, kako Azure streže vaš model in zaračunava njegovo uporabo), namesto da se zanašate samo na ime modela.

| Vzorčna pot | Izbira ali obstoječa omejitev | Rezultat pregleda |
| --- | --- | --- |
| Azure/Besedilo Foundry, API Responses | `gpt-6-luna`, različica `2026-09-22` | **Podprt je življenjski cikel v okviru običajnih pravilnikov; omejena preverjanja besedila v živo so bila uspešna.** Njegov potrjeni datum splošne razpoložljivosti je **22. september 2026** in skupaj z Azurejevim pravilnikom za dvanajst mesecev pomeni **datum opustitve, izpeljan iz pravilnika, 22. september 2027**. Ločeno je načrtovani datum umika **11. marec 2028**, potrjen z urnikom in API-jem Models. Oba datuma sta po končnem datumu pregleda; datumi življenjskega cikla ne potrjujejo celotne praktične vaje. Glejte spodnji obseg hitrega preverjanja. |
| Vaje s temperaturo, lekcije 04/06 | `gpt-6-luna` prek API-ja Chat Completions | Nastavite `reasoning_effort="none"` in uporabite `max_completion_tokens`. Kontrole vzorčenja ostajajo del vaje; to ni splošno pravilo za vse modele za sklepanje. |
| Neposredno besedilo OpenAI, API Responses | `gpt-6-luna` | Aktiven, brez napovedanega izklopa v preverjenem urniku; samo to **ne potrjuje, da šest mesecev ne bo prišlo do opustitve**. Neposredni OpenAI `gpt-5-mini` se izklopi **11. decembra 2026**, za razliko od urnika Azure. |
| Vdelave Azure, vključno z lekcijo 20 | `text-embedding-3-small`, različica `1` | Trenutno splošno razpoložljiv; načrtovani umik **9. februar 2028** podpira obdobje sklepanja za naročnine, ki uvedejo model, dokler so do tega upravičene. **Razpoložljivost za nove naročnine skozi celotno obdobje učenja ni preverjena.** Poznejši datum umika ne podaljša dostopa za nove stranke. Za dokumente in poizvedbe uporabite eno uvedbo in enake dimenzije; ob zamenjavi modela ponovno ustvarite vse shranjene vektorje in indekse. |
| Ustvarjanje slik, lekcija 09 | Python/TypeScript: `gpt-image-2.5-flare` prek API-ja Images v1 | **Blokirano za strogo obdobje življenjskega cikla; mogoča je le selitev brez povezave.** Azurejev urnik navaja različico `2026-09-09` in umik **9. september 2027**, referenca API-ja pa navaja posnetek `2026-09-08`; ta podatka nista zamenljiva. V regionalnem katalogu preverjenega vira ni bilo vnosa Flare. Neposredni OpenAI navaja posnetek `gpt-image-2.5-flare-2026-09-08` brez napovedanega izklopa, vendar je za modele slik zagotovljen samo najmanj trimesečni odpovedni rok pred umikom. Pot .NET SDK še ni preverjena. |
| Učenje SFT, lekcija 18 | Obstoječa `gpt-4.1-mini` vaja | **Blokirano.** Samopostrežno fino prilagajanje pri neposrednem OpenAI se zaključi **15. decembra 2026**. Azure navaja, da se usposabljanje ne bo umaknilo pred **14. aprilom 2027** (za obstoječe stranke) umik fino prilagojene uvedbe pa **14. oktobra 2027**; gre za različni zagotovili. Model, namenjen samo sklepanju, ni nadomestilo za SFT. |
| Ustvarjanje z Mistralom, lekcija 20 | Obstoječe vaje z modelom Mistral Small/Large | **Blokirano.** `mistral-small-2503` je opuščen, umik pa je predviden **15. februarja 2027**. `Mistral-Large-3` je v predogledu in datum umika ni objavljen. Predlagana zamenjava Small uporablja upravljano računalniško zmogljivost in ni preverjeno neposredno nadomestilo. |
| Gostovano sklepanje Meta, lekcija 21 | Obstoječa ponudba Llama 3.3/4 | **Blokirano.** Te gostovane ponudbe bodo umaknjene **3. februarja 2027**. Zamenjava Mete z drugim založnikom bi spremenila cilj lekcije. |
| Drugi primeri gostovanega kataloga | Družina Phi-4; vdelave Cohere v3 | **Za to obdobje niso primerne alternative.** Gostovane ponudbe Phi-4 bodo umaknjene **17. januarja 2027**; Gostovane ponudbe vdelav Cohere v3 bodo umaknjene **15. februarja 2027**. Ti datumi ne veljajo za lokalno prenesene uteži. |
| Preneseni modeli/tokenizatorji, lekcija 19 in lokalni deli lekcije 20/21 | Lokalne uteži in datoteke tokenizatorjev | Umik gostovane ponudbe ne **pomeni** umika teh prenosov. Ločeno preverite licenco, strojno opremo in lokalno izvajalno okolje; nadaljnja razpoložljivost za prenos tukaj ni potrjena. |
| Diagnostika Foundry Local, lekcija 19 | CLI `0.14.0`, predpomnjene `Phi-4-mini-instruct-generic-cpu:5` | zahteve za besedilo prek CLI-ja in OpenAI SDK so vrnile neprazne odgovore. **Odobritev podpore za šest mesecev ostaja blokirana:** CLI/REST API je v predogledu, njegova dokumentacija pa dopušča spremembe, ki lahko prekinejo združljivost, brez predhodnega obvestila. To dokazuje današnjo pot besedila, ne pa življenjskega cikla ali veljavnosti celotne lekcije. |

Za primerjavo je Azurejeva različica `gpt-5-mini` različice `2025-08-07` trenutno splošno razpoložljiva,
načrtovani umik sklepanja pa je **13. julij 2027**. Ta datum je po končnem datumu pregleda,
vendar ne določa, kdaj se začne opustitev za nove stranke. Neposredni OpenAI je
napovedal opustitev `gpt-5-mini` / `gpt-5-mini-2025-08-07` dne **11. junija 2026**
in navaja izklop dne **11. decembra 2026**. Urnikov ni mogoče zamenjati
med seboj. Za aktivne splošnonamenske modele OpenAI velja najmanj šestmesečni
odpovedni rok pred umikom, razen izjem zaradi skladnosti/z varnostnimi zahtevami; to ni zagotovilo,
da opustitev ne bo napovedana.

Začetno preverjanje samo za branje ni našlo nobene uvedbe modela. Po ločeni odobritvi
**je bilo v omejenih preverjanjih v živo uspešnih 7 zahtev za besedilo in 4 za vdelave** z uporabo začasnih
uvedb `gpt-6-luna` Azure `text-embedding-3-small` in **preverjanje delovanja** je
majhen, časovno omejen preizkus izbranih funkcij, ne pa popoln zagon lekcije. Obe
začasni uvedbi sta bili po preizkušanju izbrisani.

Pri teh preverjanjih so bili preizkušeni recept za lekcijo 06 brez ključa, izbrani
pomožni programi iz lekcije 04, primerjava vdelav v lekciji 08 in manjše poizvedbe API-ja/za funkcije klepeta.
Ne **potrjujejo** vseh poti v vzorcu, celotnih zvezkov, vzorcev TypeScript
ali celotnega tečaja. Pri preverjanju pomožnih programov v zvezku je bil uporabljen odjemalec Entra ID,
ki ga je zagotovil izvajalnik preizkusov, in ne njihove nastavitvene celice, ki uporabljajo ključ. Nastavitve na podlagi ključev
ostajajo nezdružljive z viri, kjer so ključi API onemogočeni, razen če jih posebej
prilagodite. Pri deljenju
rezultatov ne razkrivajte podatkov o resničnem računu, viru ali končni točki.

Uporabite [urnik umikov Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [pravilnik o življenjskem ciklu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst), pa tudi [obvestila o opustitvah pri neposrednem OpenAI](https://developers.openai.com/api/docs/deprecations) hkrati. Azurejev standardni pravilnik predvideva začetek opustitve po 12 mesecih in umik po 18 mesecih, z izjemami za posamezne založnike. Točnega datuma opustitve ne izračunavajte iz niza različice modela in ne predpostavljajte, da poznejši datum umika podaljša dostop za nove stranke.

Za Azure Luna [uradna objava o splošni razpoložljivosti](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) določa datum **22. september 2026** neodvisno od niza različice. Če prištejemo dvanajst mesecev iz pravilnika, dobimo **22. september 2027**. To je meja, izpeljana iz pravilnika, ne pa ločeno objavljen datum opustitve za ta model. Načrtovani datum umika **11. marec 2028** obravnavajte ločeno in ga ne preračunavajte. Zaveze v okviru običajnega pravilnika so za načrtovanje v tem pregledu zadosten dokaz; ne odpravljajo omejitev regionalne zmogljivosti ali izjemnih umikov zaradi varnostnih razlogov.

Azure opredeljuje obstoječo stranko na ravni **naročnine in točne različice modela** : ta naročnina mora različico uvesti pred tem datumom. Nova naročnina v istem najemniku ne pridobi dostopa samodejno. To je pomembno za vdelave: uvedba trenutno upravičene različice omogoča nadaljnjo uporabo do načrtovanega umika, ne določa pa, kdaj jo bo nova naročnina prihodnjega udeleženca lahko prvič uvedla.

• **Preverite svojo uvedbo**: Preglejte `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` in SKU vsakega modela v `deprecationDate` API-ju [Models](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). [Preslikava API-ja v celotnem pravilniku o življenjskem ciklu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) izrecno opredeljuje `GenerallyAvailable` kot splošno razpoložljiv, `Deprecating` kot opuščenega, vendar še vedno na voljo obstoječim strankam, in `Deprecated` kot umaknjenega. Stanje in datume berite skupaj: `deprecation.inference` je meja umika sklepanja, ne začetek opustitve za nove stranke. Primerjajte z veljavnim urnikom ter ločujte med objavljenimi datumi, mejami, izpeljanimi iz pravilnika, in datumi, ki še niso razjasnjeni.
• **Preverite zahtevo**: Potrdite [podporo za Responses](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [parametre sklepanja in vzorčenja](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)ter [navodila za selitev na GPT-6](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). V naših kratkih primerih z omejenim številom žetonov je sklepanje onemogočeno, da lahko majhen proračun ustvari vidno besedilo. Ne zamenjujte `max_tokens` z `max_output_tokens`.
• **Preizkusite majhen primer**: Pred zagonom celotne lekcije na svoji uvedbi preverite reprezentativne pozive, klice funkcij, vdelave in slikovne izhode. Lokalni sintaktični preizkusi ali preizkusi z lažnimi zahtevami ne morejo dokazati razpoložljivosti storitve, kakovosti odgovorov ali stroškov. Modelna kartica za [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) ga opisuje kot stroškovno učinkovito možnost; preverite dejanske cene in kvote svojega ponudnika.
• **Konfiguracijo ohranite zasebno**: Resnične ključe in končne točke vnesite samo v datoteko, ki je izključena iz nadzora različic `.env`. V izvorni kodi, posnetkih zaslona in izhodih zvezkov uporabite nadomestne vrednosti. Pred vsakim izvajanjem tečaja ponovno preverite datume življenjskega cikla in spremljajte obvestila ponudnika.

## Ustvarite `.env` datoteko

Predpostavljamo, da ste že prebrali zgornja navodila, se registrirali pri ustreznem ponudniku in pridobili zahtevane poverilnice za preverjanje pristnosti (API_KEY ali žeton). Pri Azure OpenAI predpostavljamo tudi, da imate veljavno uvedbo storitve Azure OpenAI (končno točko) z uvedenim vsaj enim modelom GPT za dokončanje klepeta.

Naslednji korak je nastavitev **lokalnih spremenljivk okolja** na naslednji način:

1. V korenski mapi poiščite `.env.copy` datoteko, ki bi morala vsebovati nekaj takega:

   ```bash
   # OpenAI Provider
   OPENAI_API_KEY='<add your OpenAI API key here>'
   OPENAI_IMAGE_MODEL='gpt-image-2.5-flare-2026-09-08'

   ## Azure OpenAI in Microsoft Foundry
   ## (Azure OpenAI Service is now part of Microsoft Foundry: https://ai.azure.com)
   AZURE_OPENAI_API_VERSION='2024-10-21' # Default is set! (current stable GA API version)
   AZURE_OPENAI_API_KEY='<add your Foundry resource key here>'
   AZURE_OPENAI_ENDPOINT='<add your Foundry resource endpoint here, e.g. https://<resource-name>.openai.azure.com>'
   AZURE_OPENAI_DEPLOYMENT='<add your text model deployment name here, e.g. gpt-6-luna>'
   AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='<add your embeddings model deployment name here, e.g. text-embedding-3-small>'
   AZURE_OPENAI_IMAGE_DEPLOYMENT='<add your gpt-image-2.5-flare deployment name here>'

   ## Microsoft Foundry Models (multi-provider model catalogue)
   AZURE_INFERENCE_ENDPOINT='<add your Microsoft Foundry resource endpoint here, e.g. https://<resource-name>.services.ai.azure.com>'
   AZURE_INFERENCE_CREDENTIAL='<add your Microsoft Foundry Models API key here>'
   AZURE_INFERENCE_CHAT_MODEL='<add your gpt-6-luna deployment name here>'
   AZURE_INFERENCE_EMBEDDINGS_MODEL='<add your text-embedding-3-small deployment name here>'

   ## Hugging Face
   HUGGING_FACE_API_KEY='<add your HuggingFace API or token here>'
   ```

2. To datoteko kopirajte v `.env` z uporabo spodnjega ukaza. Ta datoteka je _izključena iz Gita_, zaradi zaščite skrivnosti.

   ```bash
   cp .env.copy .env
   ```

3. Izpolnite vrednosti (zamenjajte nadomestne oznake na desni strani `=`) kot je opisano v naslednjem razdelku.

4. (Možnost) Če uporabljate GitHub Codespaces, lahko spremenljivke okolja shranite kot _skrivnosti Codespaces_ povezane s tem skladiščem. V tem primeru vam ne bo treba nastaviti lokalne datoteke .env. **Vendar upoštevajte, da ta možnost deluje samo, če uporabljate GitHub Codespaces.** Če namesto tega uporabljate Docker Desktop, boste morali še vedno nastaviti datoteko .env.

## Izpolnite datoteko `.env` datoteko

Na hitro si oglejmo imena spremenljivk, da razumemo, kaj predstavljajo:

| Spremenljivka  | Opis  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | To je uporabniški žeton za dostop, ki ste ga nastavili v svojem profilu |
| OPENAI_API_KEY | To je avtorizacijski ključ za uporabo storitve pri končnih točkah, ki ne uporabljajo Azure OpenAI |
| OPENAI_IMAGE_MODEL | Izbirna zamenjava posnetka slike za neposredni skript OpenAI; njen življenjski cikel preverite ločeno od Azure |
| AZURE_OPENAI_API_KEY | To je avtorizacijski ključ za uporabo te storitve |
| AZURE_OPENAI_ENDPOINT | To je uvedena končna točka vira Azure OpenAI |
| AZURE_OPENAI_DEPLOYMENT | To je _ustvarjanje besedila_ končna točka uvedbe modela |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | To je _besedilne vdelave_ končna točka uvedbe modela |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | To je ločeno _ustvarjanje slik_ ime uvedbe, ki ga uporablja lekcija 09 |
| AZURE_INFERENCE_ENDPOINT | To je osnovna končna točka vašega vira Microsoft Foundry (npr. `https://<resource-name>.services.ai.azure.com`), ki se uporablja za modele Microsoft Foundry. Vzorci ji dodajo `/openai/v1/` na koncu |
| AZURE_INFERENCE_CREDENTIAL | Ključ API-ja vira za vzorce Microsoft Foundry, ki uporabljajo ključ, samo kjer je to dovoljeno |
| AZURE_INFERENCE_AUTH | To izbirno stikalo bere samo samostojni vzorec Python v lekciji 06: `key` (privzeto) ali `entra`. To ne spremeni drugih zvezkov ali aplikacij. |
| AZURE_INFERENCE_CHAT_MODEL | Ime uvedbe za vaje s temperaturo in samostojni skript recepta iz lekcije 06, ki uporablja `gpt-6-luna` z izklopljenim sklepanjem |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | Ime uvedbe za vdelave v lekciji 20; za dokumente in poizvedbe uporabite isti model |
| | |

Opomba: Spremenljivke uvedb Azure OpenAI ločujejo modele za besedilo, vdelave in slike. Pri njihovi nastavitvi upoštevajte navodila za model in življenjski cikel posamezne naloge; uvedba besedilnega modela ne more ustvarjati slik.

## Konfiguracija Azure OpenAI: prek portala

> **Opomba:** Storitev Azure OpenAI je zdaj del storitve [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst). Viri in uvedbe so še vedno prikazani v portalu Azure, vsakodnevno upravljanje modelov (uvedbe, igrišče, spremljanje) pa zdaj poteka na portalu Foundry namesto v nekdanjem samostojnem orodju »Azure OpenAI Studio«.

Vrednosti končne točke in ključa Azure OpenAI najdete na [portalu Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) zato začnimo tam.

1. Odprite [portal Azure](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Kliknite možnost **Keys and Endpoint** v stranski vrstici (na levem meniju).
1. Kliknite **Show Keys** – prikazati bi se morali naslednji podatki: KEY 1, KEY 2 in Endpoint.
1. Vrednost KEY 1 uporabite za AZURE_OPENAI_API_KEY
1. Vrednost Endpoint uporabite za AZURE_OPENAI_ENDPOINT

Nato potrebujemo končne točke za določene modele, ki smo jih uvedli.

1. Kliknite možnost **Model deployments** v stranski vrstici (levega menija) za vir Azure OpenAI.
1. Na ciljni strani kliknite **Go to Microsoft Foundry portal** (ali **Manage Deployments**, odvisno od vrste vašega vira)

Odprl se bo portal Microsoft Foundry, kjer bomo našli druge vrednosti, kot je opisano spodaj.

## Konfiguracija Azure OpenAI: prek portala Microsoft Foundry

1. Pomaknite se na [portal Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **za svoj vir** kot je opisano zgoraj.
1. Kliknite zavihek **Deployments** zavihek (v levi stranski vrstici) za ogled trenutno uvedenih modelov.
1. Če želeni model še ni uveden, uporabite možnost **Deploy model** za uvedbo iz [kataloga modelov](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. Potrebovali boste model za _ustvarjanje besedila_ – uporabite **gpt-6-luna**, različico **2026-09-22**, po opravljenih zgornjih preverjanjih življenjskega cikla.
1. Potrebovali boste model za _besedilne vdelave_ – priporočamo **text-embedding-3-small**

Zdaj posodobite spremenljivke okolja, da bodo odražale _ime uvedbe_ ki ga uporabljate. Običajno je enako imenu modela, razen če ste ga izrecno spremenili. Tako bi lahko imeli na primer:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Ko končate, ne pozabite shraniti datoteke .env**. Zdaj lahko zaprete datoteko in se vrnete k navodilom za zagon zvezka.

## Konfiguracija OpenAI: prek profila

Ključ API-ja OpenAI najdete v svojem [računu OpenAI](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst). Če ga še nimate, se lahko registrirate in ustvarite ključ API-ja. Ko ga pridobite, ga lahko uporabite za izpolnitev `OPENAI_API_KEY` spremenljivke v `.env` datoteki.

## Konfiguracija Hugging Face: prek profila

Žeton Hugging Face najdete v svojem profilu pod možnostjo [Access Tokens](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst). Ne objavljajte ga in ga ne delite javno. Namesto tega ustvarite nov žeton za ta projekt in ga kopirajte v `.env` datoteko, pod spremenljivko `HUGGING_FACE_API_KEY` . _Opomba:_ Tehnično to ni ključ API-ja, ampak se uporablja za preverjanje pristnosti, zato zaradi doslednosti ohranjamo to poimenovanje.

## Konfiguracija modelov Microsoft Foundry: prek portala

> **Opomba:** Microsoft Foundry Models ponuja katalog modelov z več ponudniki. Uporaba ni nujno brezplačna: preverite obračun naročnine, cene modelov in kvote. Obstoječi vzorci v tečaju uporabljajo standardni OpenAI SDK prek končne točke `/openai/v1/` vira.

1. Obiščite [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) in ustvarite (ali odprite) projekt Foundry.
1. Prebrskajte [katalog modelov](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) in uvedite `gpt-6-luna` različico `2026-09-22` v podprti regiji in vrsti uvedbe.
1. Kopirajte **osnovni URL vira** za `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, brez `/models` ali `/api/projects/...`.
1. Za vzorec, ki uporablja ključ, pridobite ključ vira samo, če vaša organizacija dovoljuje lokalno/preverjanje pristnosti s ključem, in nastavite `AZURE_INFERENCE_CREDENTIAL`. Če so ključi onemogočeni, namesto spreminjanja varnostnih nastavitev vira uporabite spodnji vzorec brez ključa. Vzorci dodajo `/openai/v1/`; vsak model še vedno potrebuje svojo uvedbo in preverjanje združljivosti.

### Lekcija 06: ustvarjanje besedila brez ključa

Samostojni [vzorec recepta](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
podpira **Microsoft Entra ID**, ki namesto shranjenega ključa modela uporablja vašo prijavljeno identiteto
Tako lahko nadaljujete z vajo recepta tudi pri viru, kjer so ključi
onemogočeni. Drugi `githubmodels-*` vzorci še vedno zahtevajo dokumentirane ključe;
to stikalo jih ne prenese samodejno.

Uporabite identiteto z dovoljenjem za klic modela, na primer **Cognitive Services
OpenAI User** v ustreznem obsegu vira, in upoštevajte
[primer zahteve brez ključa](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Po potrebi se prijavite z `az login` in izberite svojo naročnino. Skrbnik
mora urediti manjkajoči dostop; ta vzorec ne ustvari vlog, virov ali
uvedb.

V prezrti datoteki `.env`v skladišču nastavite:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Prva vrednost izbere način preverjanja pristnosti. Druga je naslov vira, ne
naslov projekta. Tretja je ime **obstoječe uvedbe**, ki se lahko razlikuje
od imena modela v katalogu. `AZURE_INFERENCE_CREDENTIAL` se v načinu Entra ne upošteva.

Ustvarite ločeno okolje Python za lekcijo 06, opisano v vodniku za lokalno nastavitev
nato zaženite te ukaze iz korenske mape skladišča:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

Vzorec uporablja `AzureCliCredential` in ponudnika žetonov, ki jih je mogoče osvežiti, za obseg
`https://cognitiveservices.azure.com/.default` . Izvede eno obračunljivo zahtevo
Responses z omejenim proračunom izhoda. Če že imate dovoljeno nastavitev s ključem, ohranite privzeto možnost s ključem. Neveljavne izbire preverjanja pristnosti
se izrecno zavrnejo, namesto da bi se uporabila druga identiteta.
Lekcija 17: nastavitev agenta brez ključa

### Lekcija 17: nastavitev agenta brez ključa

[Lekcija 17](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) uporablja **projektno
končno točko**, ne pa zgoraj navedenega osnovnega URL-ja vira. Zahteva Python 3.12+ (ali SDK za .NET 8
SDK), uvedbo modela in identiteto Entra z vlogo **Foundry User** vlogo
(prej **Azure AI User**) v
ustreznem obsegu. Ustvarjanje vira in/uvedbe zahteva dodatna dovoljenja.
Upoštevajte [vodnik za hiter začetek z virom Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Zaženite `az login`, izberite svojo naročnino in kopirajte vrednost za lekcijo 17 za
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) v `.env` imenik te lekcije:

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

Namestite zaklenjene odvisnosti za lekcijo, namesto da bi Agent Framework dodali v
okolje za celoten tečaj. Primeri uporabljajo `AzureCliCredential` v Pythonu in
`DefaultAzureCredential` v .NET. Za uvedene aplikacije izrecno konfigurirajte upravljano
identiteto. Ključ API-ja modela ali poverilnice GitHub niso potrebni.

## Brez povezave / Lokalni ponudniki

Lokalno sklepanje pomeni, da model obdela poziv v vašem računalniku
namesto da bi ga poslal v vir v oblaku. To je lahko uporabno za raziskovanje majhnih
jezikovnih modelov, vendar namestitev lokalnega izvajalnega okolja ne pomeni, da je vsaka naloga tečaja
združljiva z njim.

Začnite z [besedilno diagnostiko iz lekcije 19](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
na svojem računalniku. Foundry Local potrebuje internetni dostop za začetni prenos modelov in
ponudnikov izvajanja. Njegova [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
in [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
sta še v predogledu; obdobje podpore šestih mesecev ni bilo določeno.

| Cilj tečaja | Stanje Foundry Local v tem pregledu |
| --- | --- |
| Osnovno ustvarjanje besedila in preprost poziv | Predpomnjena besedilna diagnostika Phi je bila uspešno izvedena prek CLI in OpenAI Chat Completions; pot predogleda je izbirna. |
| Primerjave temperature v lekcijah 04/06 | En sam lokalni odgovor ni primerjalna vaja ali preverjanje kakovosti modela. Pot vzorčenja GPT-6 v oblaku ostaja ločena. |
| Vdelave in RAG v lekcijah 07/08/15/20 | Lokalno ni preverjeno. Preverite dejanski model za vdelave in znova ustvarite vse shranjene vektorje; podpora za ustvarjanje besedila ne zadostuje. |
| Ustvarjanje slik/in urejanje v lekciji 09 | Noben primerljiv lokalni laboratorij za ustvarjanje slik ni bil preverjen. Vhodna slika pri vizualnem modelu ni enaka izhodni sliki. |
| Funkcijska orodja in gostovani agenti v lekcijah 11/17 | Lokalno ni preverjeno. Oznaka v katalogu `supportsToolCalling` ne dokazuje, da klici orodij delujejo. V tem pregledu je imel `mistral-nemo-12b-instruct-generic-cpu:1` to oznako, vendar je Foundry Local vrnil napako strežnika, ko je zahteva ponujala funkcijsko orodje. Noben lokalni potek uporabe orodij, gostovana storitev ali preizkus upravljanja stanja ni bil uspešno opravljen. |
| SFT v lekciji 18 | Lokalna besedilna diagnostika tega ne zagotavlja; sklepanja ne uporabljajte namesto učenja. |
| Ustvarjanje z Mistralom v lekciji 20 | Prenesena različica `mistral-nemo-12b-instruct-generic-cpu:1` različica (približno 7 GB) je odgovorila na en kratek poziv in en prevod v španščino. Zahteva za funkcijsko orodje ni uspela. Ti preizkusi ne morejo potrditi primerjave Large/in Small ali vaje RAG. |
| Orodja Meta/in vizija v lekciji 21 | Noben vnos Meta/Llama ni bil prikazan v preverjenem lokalnem katalogu. Ne trdimo, da je Foundry Local ustrezna zamenjava. |

[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) je ločeno lokalno
izvajalno okolje, obravnavano v lekciji 19. Njegovo podporo modelom in življenjski cikel je treba posebej
preveriti; ni samodejno odobrena nadomestna možnost za laboratorijske vaje Foundry, ki so blokirane.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->