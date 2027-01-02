# Muutosloki

Kaikki Generative AI for Beginners -opetussuunnitelman merkittävät muutokset dokumentoidaan tässä tiedostossa.

Muoto perustuu julkaisuun [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Koska kyseessä on
oppimiseen tarkoitettu opetussuunnitelma eikä versioitu ohjelmistopaketti, merkinnät on ryhmitelty päivämäärän mukaan.

## [2026-12-04] — Oppitunnin 17 agenttikehityksen päivitys

### Muutettu

- Microsoft Agent Frameworkista tehtiin oppitunnin 17 ensisijainen kehys, ja vanhat
  executor- ja tutkimusprojektien opetusohjelmat korvattiin Foundry Modelsilla, hallituilla agenttien
  elinkaarilla, työkalujen käyttöoikeuksilla, havainnoitavuudella ja koulutusalan startup-yrityksen työnkululla.
- Lisättiin lukitut Python 3.11+ -esimerkit ja vastaava .NET-toteutus, jossa käytetään Entra ID:tä, tyypitettyjä työkaluja
  ja pysyviä istuntoja; jaetut asennusohjeet ja kuvien vaihtoehtoiset tekstit päivitettiin.
- Luodut käännökset ja kuvan metatiedot merkittiin työnkulun uudelleenluontia varten;
  käännetyt tiedostot jätettiin ennalleen.

## [2026-11-03] — Siirtyminen pois käytöstä poistetusta Azure AI Inference SDK:sta

### Muutettu

- Beeta- `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK poistettiin käytöstä
  [26.8.2026](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Oppituntien 04, 06, 07, 08, 11 ja 21 Microsoft Foundry Models -esimerkeissä (`githubmodels-*` sekä
  `js-githubmodels`) käytetään nyt vakaata `openai` SDK:ta Foundry- `/openai/v1/` päätepistettä vasten:
  `client.responses.create()` kohdassa `gpt-5-mini`, ja `client.chat.completions.create()` Llama-esittelyissä sekä oppitunnin 21 Llama-malleissa. Oppitunnin 11 JS-työkalukutsuesimerkissä käytetään nyt
  Llama- `temperature` Responses API
  -kohteita. `function_call` / `function_call_output` kohteita.
- `AZURE_INFERENCE_ENDPOINT` on nyt Foundry-resurssin perus-URL
  (`https://<resource-name>.services.ai.azure.com`, ilman `/models` päätettä); esimerkit lisäävät `/openai/v1/`.
- Poistettiin `azure-ai-inference` kohteesta `requirements.txt`, `pyproject.toml`, ja kehityssäiliön
  ympäristöstä sekä `@azure-rest/ai-inference` / `@azure/core-auth` juuren ja
  `js-githubmodels` `package.json` tiedostoista. Pythonin vähimmäisversioksi nostettiin `openai` versioon `>=1.66.0` (Responses API).

## [2026-07-16] — Sisällön tarkistus ja oppitunnin 09 kuvaresurssit

### Muutettu

- **Oppitunnin 10 (vähäkoodiset tekoälysovellukset):** kaksi vanhentunutta `docs.microsoft.com/powerapps/...` Dataverse-
  linkkiä päivitettiin nykyisiin `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (toimiviksi vahvistettuihin linkkeihin.).
- **Oppitunnin 17 (tekoälyagentit):** vanhentunutta malli-esimerkkiä nykyaikaistettiin (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) sekä paikkamerkkinä ollut käyttöönoton nimi Agent Framework -esimerkissä
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Juureen `README.md`:** lisättiin puuttuva `?WT.mc_id=academic-105485-koreyst` seurantatunnus
  *Microsoft for Startups -* linkkiin.
- **Oppitunnin 09 kuvaresurssit** luotiin uudelleen käyttäen `gpt-image` mallia: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, ja
  `images/startup.png` (muokkausesimerkin ennen-/ja jälkeen-kuvapari tuotettiin oikealla
  `client.images.edit` kutsulla ja luodulla maskilla).

### Vahvistettu

- Tarkistettiin oppituntien 01, 03, 05, 12, 14 ja 16 README-tiedostot – kaikki olivat ajan tasalla (ja niissä käytettiin Microsoft Foundryn oikeita nimiä ja linkkejä
  ja linkkejä); muutoksia ei tarvittu.
- Kaikki 41 arkistossa olevaa Markdown-tiedostoa validoitiin kokonaisuudessaan (käännökset pois lukien) seuraavien varalta:
  vanhentuneet dokumentaatiopolut, `/en-us/` Microsoftin kielialueet, vanhentuneet tuote-/ja mallinimet, puuttuvat seuranta-
  tunnukset ja rikkinäiset suhteelliset linkit/ja kuvat. Vain yksi *Microsoft for Startups -* seurantatunnuksen puute vaati toimenpiteitä; kaikki muut löydökset osoittautuivat virheellisiksi positiivisiksi
  havainnoiksi (automaattisesti luodut käännöslinkit,
  kommentoidut paikkamerkit ja kolmansien osapuolten `/en/` rakenteelliset URL-osoitteet).

## [2026-07-15] — Oppitunti 09 (Kuvia hyödyntävät sovellukset) GPT Image -mallien uudelleenkirjoitus

### Muutettu

- **Oppitunnin 09 "Kuvien luontisovellusten rakentaminen" kirjoitettiin uudelleen"** nykyisen **`gpt-image`**
  malliperheen (oletusmallin **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` ja yleisesti saatavilla olevan mallin mukaiseksi), ja vanha sisältö korvattiin
  vanhalla DALL·E 2:n/ja 3:n sisällöllä. Keskeiset korjaukset:
  - `gpt-image` mallit palauttavat kuvan muodossa **base64 (`b64_json`)**, eivätkä URL-osoitteena. Kaikki esimerkit päivitettiin käyttämään
    `base64.b64decode(...)` sen sijaan, että kuva ladattaisiin `url` kanssa `requests`.
  - Kuvien API-versio nostettiin arvoon `2025-04-01-preview`.
  - Keksitty "temperature"-osio korvattiin (kuvamallit eivät hyväksy `temperature`) ja
    vain DALL·E 2:ta koskeva **muunnelmien** sisältö korvattiin **kuvien muokkauksen** (maski-/ja täydennystoimintoja käsittelevällä) osiolla.
  - Päivitettiin `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, molemmat
    tehtävämuistikirjat (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)sekä .NET- `.dib` muistikirja.

### Poistettiin

- Vanhentunut `python/aoai-app-variation.py` ja `python/oai-app-variation.py` esimerkki poistettiin
  (`images.create_variation` koskee vain DALL·E 2:ta, eikä sitä tueta `gpt-image`).
- Neljä poistettuun lämpötilavertailuosioon liittynyttä orpoa kuvaresurssia poistettiin
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Tarpeeton `requests` riippuvuus poistettiin oppitunnin Python-esimerkeistä ja requirements-tiedostosta.

### Vahvistettu

- Suoritettiin `aoai-app.py` päästä päähän käytössä olevaa `gpt-image-1.5` mallia vasten ja varmistettiin, että base64-merkkijonon
  purku-/ja tallennusvaihe tuottaa PNG-tiedoston. Muistikirjojen vahvistettiin olevan kelvollista JSON-muotoa.

## [2026-07-14] — Oletusmallin päivitys ja päättelymalleja koskevat ohjeet

### Muutettu

- **Oletusarvoinen chat-malli `gpt-4o-mini` → `gpt-5-mini`** opetussuunnitelman suoritettavissa esimerkeissä,
  dokumentaatiossa ja asetuksissa. Muutoksen syynä oli mallien elinkaaritilanne: Microsoft Foundryssa
  `gpt-4o-mini` (poistuu käytöstä 1.10.2026) ja koko `gpt-4.1` perhe (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`poistuvat käytöstä 14.10.2026) ovat **vanhentumassa**, , kun taas **GPT-5-perhe
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) on yleisesti saatavilla** (poistuu käytöstä 6.2.2027). Päivitettiin:
  - `.env.copy`, `00-course-setup/03-providers.md` (suositeltu käyttöönotto ja `az cognitiveservices`
    käyttöönottokomennot)sekä oppituntien 04, 06, 07 ja 15 README-tiedostot.
  - Oppitunnin 06 Python-esimerkit (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) ja oppitunnin 08 komentosarjat.
  - TypeScript- / ja JavaScript-esimerkit oppitunneissa 06, 07 ja 11 sekä `.dib` .NET-muistikirjat
    oppitunneissa 06 ja 07.
  - Oppituntien 04, 06, 07 ja 11 tehtävämuistikirjat (koodisolut)sekä `shared/python/api_utils.py`
    docstring-esimerkit.
- **Päättelymallien parametreja koskevat ohjeet (uusi).** `gpt-5-mini` on *päättely-* malli: se **ei**
  tue `temperature`/`top_p`ja käyttää `max_completion_tokens` (chat completions -rajapinnan) /
  `max_output_tokens` (Responses APIa) sijaan `max_tokens`. Tämän vuoksi:
  - Poistettiin `temperature`/`top_p`/`max_tokens` esimerkeistä, joissa oletusarvona on `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, oppitunnin 15 RAG-README).
  - Lisättiin **"Päättelymallit eivät käytä `temperature`"** -huomautus oppituntiin 06. Siinä kerrotaan, että
    päättelymalleja ohjataan **kehotesuunnittelulla ja päättelyn ohjaustoiminnoilla** eikä
    otantaparametreilla, jotka puolestaan `temperature`/`top_p` toimivat edelleen muissa kuin päättelymalleissa
    (GPT-4.x-, Mistral-, Llama-, Phi- ja avoimissa malleissa).
- **`gpt-5-mini` ei käytetä hienosäätöopetusohjelmassa (oppitunnissa 18).** GPT-5 tukee vain
  vahvistusoppimiseen perustuvaa hienosäätöä ((RFT)); oppitunnin 18 valvotun hienosäädön ((SFT)) esimerkissä käytetään edelleen
  `gpt-4.1-mini`, joka tukee SFT:tä/ja DPO:ta.
- **Lämpötilaesimerkeissä käytetään Llama-mallia.** Jotta voidaan edelleen opettaa `temperature` (mitä päättelymallit
  hylkäävät), käytetään `Llama-3.3-70B-Instruct` mallia Foundry Models -päätepisteen kautta. Lisättiin uusi
  `AZURE_INFERENCE_CHAT_MODEL` muuttuja, jota käytetään `.env.copy`oppitunnin 04/06 `githubmodels` muistikirjoissa, ja
  koodiesimerkki `06` `js-githubmodels` lukee sen (ja käyttää varalla `Llama-3.3-70B-Instruct`) sekä säilyttää niiden
  `temperature`/`top_p`/`max_tokens` esittelyt.
- **JS- / .NET-esimerkit päivitettiin GPT-5:lle.** Poistettiin `temperature`/`top_p`/`max_tokens` GPT-5-
  esimerkeistä (`06` `recipe-app` TypeScript- `06` `.dib` ja .NET-esimerkeistä – samalla myös `MaxOutputTokenCount`
  jotta päättelyn tulosta ei katkaista). `06` `js-githubmodels` esimerkissä käytetään nyt Llamaa, jotta
  lämpötilaesittely säilyy. Oppitunnin `.dib` muistiossa kerrotaan, että `Azure.AI.Inference` ja Llama-malli ovat oikea tapa
  havainnollistaa `Temperature` asiaa .NETissä.
- Jätettiin `gpt-4o-mini` / `gpt-5-mini` ennalleen siltä osin kuin ne ovat edelleen oikein: `tiktoken` tunnisteiden koodausta koskevat
  viittaukset, malliluettelon saatavuuslistat ja oppitunnin 02 puhemallit (`gpt-4o-transcribe`).
- Oppitunnin 20 (Mistral-) ja 21 (Meta-) esimerkeissä käytetään edelleen `temperature`/`max_tokens` koska ne kohdistuvat
  Mistral-/ja Llama-malleihin, jotka tukevat näitä parametreja.

## [2026-07-06] — Sisällön nykyaikaistaminen

Laaja päivitys, jolla opetussuunnitelma pidetään ajan tasalla vuonna 2026: modernit API-rajapinnat, nykyiset tuote- ja
mallinimet, päivitetyt palveluntarjoajaohjeet ja uudet kehittäjäkokemusta parantavat työkalut.

### Lisätty

- **Microsoft Agent Framework -** osio oppituntiin `17-ai-agents` yksittäisistä chat-agenteista,
  työkaluista,/funktiokutsuista, Azure OpenAI -palvelun (Microsoft Foundry -) asetuksista ja moniagentti-
  työnkulkujen orkestroinnista (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** kuvattiin offline- / ja paikallisena laitteessa toimivana palveluntarjoajana (Ollaman) rinnalla
  `00-course-setup/03-providers.md` ja oppitunnissa `19-slm`.
- **Jatkuvan integraation työnkulut**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (otettiin käyttöön ylläpidetyssä `shared/`
    moduulissa, neuvoa-antavina muualla opetussuunnitelmassa), neuvoa-antava ESLint-tarkistus sekä pytest-tehtävä.
  - `.github/workflows/security.yml` — CodeQL-analyysi (Pythonille ja JavaScriptille/sekä TypeScriptille) ja
    riippuvuuksien tarkistus pull requesteissa.
- **Testikokonaisuus** käyttää `tests/` — 41 pytest-testiä, jotka kattavat jaetun apuohjelmamoduulin.
- **Azure OpenAI → Responses API -siirtymätaito** sijoitettiin
  `.github/skills/azure-openai-to-responses/` käyttöön API-siirtymän ohjaamisessa.

### Muutettu

- **Chat Completions API → Responses API** kaikissa Python- ja TypeScript-chat-esimerkeissä
  (`client.responses.create(...)` → `response.output_text`), mukaan lukien oppitunnit 04, 06, 07 ja 11,
  15 ja 18 sekä niiden README-tiedostot.
- **GitHub Models → Microsoft Foundry Models** tekstissä, linkeissä ja esimerkeissä. GitHub Models
  poistuu käytöstä heinäkuun 2026 lopussa; esimerkit osoittavat nyt Microsoft Foundry -malliluetteloon ja käyttävät
  seuraavia `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` ympäristömuuttujia.
- **`.env.copy`, `AGENTS.md`, ja palveluntarjoajien dokumentaatio** päivitettiin vastaamaan sitä, että Azure OpenAI on nyt osa
  Microsoft Foundrya, ja oletusarvoinen API-versio päivitettiin arvoon `2024-10-21`.
- **TypeScript-esimerkit** (oppitunneissa 06, 07, 08 ja 11) siirrettiin pois vanhentuneesta `@azure/openai`
  beta-SDK:sta `openai` pakettiin (keskustelusovellukset käyttävät Responses API:a; hakusovellus käyttää
  upotusasiakasohjelmaa).
- **.NET-muistikirjat** (`dotnet/*.dib`) siirtyivät yhtenäisesti käyttämään `Azure.AI.OpenAI` **2.1.0**: oppitunneissa 06 ja 07
  käyttävät `ChatClient` API:a; oppitunti 08 käyttää `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`), ja
  oppitunti 09 käyttää `ImageClient` (`GenerateImage`) yhdessä `gpt-image-1`, mikä korvaa vanhan
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` versiosta `1.0.0-beta.9`.
- **Tuotenimien päivittäminen**: "Azure AI Studio” / ”Azure AI Foundry” → **Microsoft Foundry**
  (oppitunneissa 14, 16 ja 17) ja ”Bing” → **Microsoft Copilot** (oppitunnilla 12), joissa niillä viitattiin
  nykyisiin tuotteisiin.
- **DevContainer** (`.devcontainer/`) sisältää nyt Pylancen, Blackin, Ruffin, ESLintin, Prettierin ja Copilotin
  laajennukset, ottaa käyttöön muotoilun tallennuksen yhteydessä ja asentaa `ruff`, `black`, `mypy`, ja `pytest` jotta CI:n
  tarkistukset voidaan toistaa paikallisesti.
- **Kuvien generointi** (oppitunti 09) suosittelee `gpt-image-1` Azurea varten (Azure-luettelosta poistettiin
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** päivitetty vastaamaan tehtyä työtä (API-siirto, CI,
  DevContainer, testit) ja ajantasaiset tiedot (käännökset tuottaa automaattisesti
  Azure Co-op Translator; Assistants API:n on korvannut Responses API).

### Korjaukset

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` palauttaa nyt
  tyhjän merkkijonon, kun syöte sisältää vain välilyöntejä, sen sijaan että ilmoittaisi ”liian lyhyt” -virheestä (mikä vastaa
  `None` tapausta). Uusi testisarja löysi ja kattaa tämän.
- **Oppitunnin 09 kuvien esimerkit** — korjattiin todellisia virheitä: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  ja muuttuja, joka peitti alleen `openai` moduulin.
- **Oppitunnin 15 RAG-muistikirja** — korjattiin asiakasohjelman määritys, korvattiin poistettu `DataFrame.append`
  arvolla `pd.concat`, ja uudistettiin vanhentuneen SDK:n käyttö.
- Vanhentuneet / käytöstä poistetut mallien nimet (`gpt-3.5-turbo`, `gpt-35-turbo`) korvattiin nimillä `gpt-4o-mini`
  aktiivisissa esimerkeissä; oppitunnin 18 historialliset hienosäätötulokset säilytettiin ja niihin lisättiin huomautukset
  sen sijaan, että ne olisi kirjoitettu uudelleen.

### Vanhentuneet / Huomautukset

- **Microsoft Foundry Models -esimerkit** jotka käyttävät `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK:ta (`client.complete()`) — `githubmodels-*` ja `js-githubmodels` esimerkit sekä oppitunnit 19 ja 20,
  ja 21 — käyttävät edelleen Model Inference API:a, joka ei **tue** Responses API:a. Nämä
  on tarkoituksella jätetty käyttämään kyseistä SDK:ta.
- `AzureOpenAI()` säilytetään tarkoituksella siellä, missä se on edelleen asianmukaista (upotukset ja kuvien generointi),
  koska nämä työnkulut eivät kuulu Responses API -siirtoon.
- `text-embedding-ada-002` viittaukset säilytetään siellä, missä valmiiksi lasketussa upotusindeksissä tarvitaan niitä.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->