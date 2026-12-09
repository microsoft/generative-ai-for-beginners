# Muutosloki

Kaikki Generative AI for Beginners -oppimateriaalin merkittävät muutokset dokumentoidaan tähän tiedostoon.

Muoto perustuu [Keep a Changelog -käytäntöön](https://keepachangelog.com/en/1.1.0/). Koska kyseessä on
oppimateriaali eikä versioitu ohjelmistopaketti, merkinnät on ryhmitelty päivämäärän mukaan.

## [2026-12-04] — Oppitunnin 17 agenttikehityksen päivitys

### Muutettu

- Microsoft Agent Framework asetettiin oppitunnin 17 ensisijaiseksi kehykseksi. Vanhat
  suoritin- ja tutkimusprojektioppaat korvattiin Foundry Models -malleilla, hallituilla agenttien
  elinkaarilla, työkalujen käyttöoikeuksilla, havainnoitavuudella ja koulutusalan startup-työnkululla.
- Lisättiin tiettyihin versioihin kiinnitetyt Python 3.11+ -esimerkit ja vastaava .NET-esimerkki, jotka käyttävät Entra ID:tä, tyypitettyjä työkaluja
  ja pysyviä istuntoja; päivitettiin yhteiset asennusohjeet ja kuvien vaihtoehtoiset tekstit.
- Merkittiin generoidut käännökset ja kuvien metatiedot työnkulussa uudelleen luotaviksi;
  käännetyt tiedostot säilyvät ennallaan.

## [2026-11-03] — Siirtyminen pois käytöstä poistetusta Azure AI Inference SDK:sta

### Muutettu

- Beta-vaiheessa ollut `azure-ai-inference` (Python) / `@azure-rest/ai-inference` (JS) SDK
  [poistettiin käytöstä 26.8.2026](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/endpoints?WT.mc_id=academic-105485-koreyst).
  Oppituntien 04, 06, 07, 08, 11 ja 21 Microsoft Foundry Models -esimerkit (`githubmodels-*` ja
  `js-githubmodels`) käyttävät nyt vakaata `openai` SDK:ta Foundryn `/openai/v1/` päätepisteen kanssa:
  `client.responses.create()` käytössä `gpt-5-mini`, ja `client.chat.completions.create()` käytössä
  Llama `temperature` -demoissa ja oppitunnin 21 Llama-malleissa. Oppitunnin 11 JS-työkalukutsuesimerkki käyttää nyt
  Responses API `function_call` / `function_call_output` -elementtejä.
- `AZURE_INFERENCE_ENDPOINT` on nyt Foundry-resurssin perus-URL
  (`https://<resource-name>.services.ai.azure.com`, ilman `/models` -jälkiliitettä); esimerkit lisäävät loppuun `/openai/v1/`.
- Poistettiin `azure-ai-inference` seuraavista: `requirements.txt`, `pyproject.toml`, ja kehityssäiliön
  ympäristö sekä `@azure-rest/ai-inference` / `@azure/core-auth` juurihakemiston ja
  `js-githubmodels` `package.json` tiedostoista. Pythonin `openai` vähimmäisversioksi nostettiin `>=1.66.0` (Responses API).

## [2026-07-16] — Sisällön validointi ja oppitunnin 09 kuvatiedostot

### Muutettu

- **Oppitunti 10 (vähäkoodiset tekoälysovellukset):** päivitettiin kaksi käytöstä poistunutta `docs.microsoft.com/powerapps/...` Dataverse
  -linkkiä nykyiseen osoitteeseen `learn.microsoft.com/power-apps/maker/data-platform/data-platform-intro`
  (toimivuus tarkistettu).
- **Oppitunti 17 (tekoälyagentit):** ajantasaistettiin vanhentunut malliesimerkki (`GPT-3.5, GPT-4, Llama-2` →
  `GPT-5, GPT-4o, and Llama 3.3`) ja paikkamerkkinä käytetty käyttöönoton nimi Agent Framework -esimerkissä
  (`my-gpt-4o-deployment` → `my-gpt-5-mini-deployment`).
- **Juurihakemiston `README.md`:** lisättiin puuttuva `?WT.mc_id=academic-105485-koreyst` -seurantatunnus
  *Microsoft for Startups* -linkkiin.
- **Oppitunnin 09 kuvatiedostot** luotiin uudelleen käyttäen `gpt-image` -mallia: `images/generated-image.png`,
  `images/sunlit_lounge.png`, `images/mask.png`, `images/sunlit_lounge_result.png`, ja
  `images/startup.png` (muokkausesimerkin ennen/jälkeen-kuvapari tuotettiin oikealla
  `client.images.edit` -kutsulla käyttäen generoituä maskia).

### Validoitu

- Tarkistettiin oppituntien 01, 03, 05, 12, 14 ja 16 README-tiedostot — kaikki ajan tasalla (oikeat Microsoft Foundry
  -nimet ja linkit); muutoksia ei tarvittu.
- Suoritettiin täydellinen Markdown-validointi kaikille 41 repositorion Markdown-tiedostolle (käännökset pois lukien) ja etsittiin
  vanhentuneita dokumentaatiopolkuja, `/en-us/` Microsoftin maa-asetuksia, vanhentuneita tuote/mallinimiä, puuttuvia seuranta
  tunnuksia ja rikkinäisiä suhteellisia linkkejä/kuvia. Vain yksittäinen *Microsoft for Startups* -seurantatunnuksen puute
  vaati toimenpiteitä; kaikki muut merkinnät todettiin vääriksi hälytyksiksi (automaattisesti luodut käännöslinkit,
  pois kommentoidut paikkamerkit ja kolmansien osapuolten `/en/` rakenteelliset URL-osoitteet).

## [2026-07-15] — Oppitunnin 09 (kuvasovellukset) uudelleenkirjoitus GPT Image -malleja varten

### Muutettu

- **Oppitunti 09 "Kuvien generointisovellusten rakentaminen"** kirjoitettiin uudelleen nykyisen **`gpt-image`**
  -malliperheen ympärille (oletus **`gpt-image-2`**; `gpt-image-1.5` / `gpt-image-1-mini` myös yleisesti saatavilla), ja sillä korvattiin
  vanha DALL·E 2/3 -sisältö. Keskeiset korjaukset:
  - `gpt-image` -mallit palauttavat kuvan muodossa **base64 (`b64_json`)**, eivät URL-osoitteena. Kaikki esimerkit päivitettiin käyttämään
    `base64.b64decode(...)` sen sijaan, että ladattaisiin `url` käyttäen `requests`.
  - Kuva-API:n versioksi päivitettiin `2025-04-01-preview`.
  - Korvattiin keksitty "temperature"-osio (kuvamallit eivät hyväksy parametria `temperature`) sekä
    vain DALL·E 2:ta koskeva kuvien **variaatioita** käsittelevä sisältö **kuvanmuokkausta** (maski/inpainting) käsittelevällä osiolla.
  - Päivitettiin `README.md`, `python/aoai-app.py`, `python/oai-app.py`, `python/aoai-solution.py`, molemmat
    tehtävämuistiot (`aoai-assignment.ipynb`, `oai-assignment.ipynb`),
    `typescript/image-generation-app` (`main.ts`, `.env-sample`)ja .NET `.dib` -muistio.

### Poistettu

- Poistettiin vanhentuneet `python/aoai-app-variation.py` ja `python/oai-app-variation.py` -esimerkit
  (`images.create_variation` on vain DALL·E 2:lle eikä sitä tue `gpt-image`).
- Poistettiin neljä käyttämätöntä kuvatiedostoa, jotka liittyivät poistettuun lämpötilavertailuosioon
  (`v1-generated-image.png`, `v2-generated-image.png`, `v1-temp-generated-image.png`,
  `v2-temp-generated-image.png`).
- Poistettiin tarpeeton `requests` -riippuvuus oppitunnin Python-esimerkeistä ja riippuvuusluettelosta.

### Validoitu

- Suoritettiin `aoai-app.py` kokonaisuudessaan käyttöönotettua `gpt-image-1.5` -mallia vastaan ja vahvistettiin, että base64
  -purku/tallennustyönkulku tuottaa PNG-kuvan. Muistioiden vahvistettiin olevan kelvollista JSONia.

## [2026-07-14] — Oletusmallin päivitys ja päättelymallien ohjeistus

### Muutettu

- **Oletuskeskustelumalli `gpt-4o-mini` → `gpt-5-mini`** koko oppimateriaalin suoritettavissa esimerkeissä,
  dokumentaatiossa ja määrityksissä. Muutoksen syynä oli mallien elinkaaritilanne: Microsoft Foundryssa
  `gpt-4o-mini` (poistuu käytöstä 1.10.2026) ja koko `gpt-4.1` -perhe (`gpt-4.1`, `gpt-4.1-mini`,
  `gpt-4.1-nano`, poistuvat käytöstä 14.10.2026) ovat **poistumassa käytöstä**, kun taas **GPT-5-perhe
  (`gpt-5-mini`, `gpt-5`, `gpt-5-nano`) on yleisesti saatavilla** (poistuu käytöstä 6.2.2027). Päivitettiin:
  - `.env.copy`, `00-course-setup/03-providers.md` (suositeltu käyttöönotto ja `az cognitiveservices`
    -käyttöönottokomennot)sekä oppituntien 04, 06, 07 ja 15 README-tiedostot.
  - Oppitunnin 06 Python-esimerkit (`oai-app.py`, `oai-app-recipe.py`, `oai-history-bot.py`,
    `oai-study-buddy.py`, `githubmodels-app.py`) ja oppitunnin 08 skriptit.
  - TypeScript / JavaScript-esimerkit oppitunneilla 06, 07 ja 11 sekä `.dib` .NET-muistiot
    oppitunneilla 06 ja 07.
  - Oppituntien 04, 06, 07 ja 11 tehtävämuistiot (koodisolut)sekä `shared/python/api_utils.py`
    -dokumentaatiomerkkijonoesimerkit.
- **Päättelymallien parametriohjeistus (uusi).** `gpt-5-mini` on *päättely* malli: se **ei**
  tue parametreja `temperature`/`top_p`ja käyttää parametreja `max_completion_tokens` (keskustelutäydennykset) /
  `max_output_tokens` (Responses API) parametrin sijaan `max_tokens`. Sen mukaisesti:
  - Poistettiin `temperature`/`top_p`/`max_tokens` esimerkeistä, joiden oletusmalli on nyt `gpt-5-mini`
    (`githubmodels-app.py`, `aoai-app-recipe.py`, `oai-app-recipe.py`, oppitunnin 15 RAG-README).
  - Lisättiin **"Päättelymallit eivät käytä parametria `temperature`"** -huomautus oppitunnille 06. Siinä selitetään, että
    päättelymalleja ohjataan **kehotesuunnittelulla ja päättelyn ohjaimilla** eikä
    otantaparametreilla, mutta `temperature`/`top_p` ovat edelleen kelvollisia muissa kuin päättelymalleissa
    (GPT-4.x, Mistral, Llama, Phi, avoimet mallit).
- **`gpt-5-mini` ei käytetä hienosäätöoppaassa (oppitunti 18).** GPT-5 tukee vain
  vahvistamiseen perustuvaa hienosäätöä (RFT); oppitunnin 18 ohjatun hienosäädön (SFT) oppaassa säilytetään
  `gpt-4.1-mini`, joka tukee SFT/DPO-menetelmää.
- **Lämpötilademot käyttävät Llama-mallia.** Jotta voidaan edelleen opettaa parametria `temperature` (jonka päättelymallit
  hylkäävät), käytetään `Llama-3.3-70B-Instruct` -mallia Foundry Models -päätepisteen kautta. Lisättiin uusi
  `AZURE_INFERENCE_CHAT_MODEL` -muuttuja tiedostoon `.env.copy`; oppitunnin 04/06 `githubmodels` -muistiot ja
  seuraava `06` `js-githubmodels` -esimerkki lukevat sen (varautuvat käyttämään arvoa `Llama-3.3-70B-Instruct`) ja säilyttävät
  `temperature`/`top_p`/`max_tokens` -demonsa.
- **JS / .NET-esimerkit päivitetty GPT-5:tä varten.** Poistettiin `temperature`/`top_p`/`max_tokens` GPT-5
  -esimerkeistä (`06` `recipe-app` TypeScript, `06` `.dib` .NET – jossa myös nostetaan `MaxOutputTokenCount`
  jotta päättelytuloste ei katkea). `06` `js-githubmodels` -esimerkki käyttää nyt Llamaa säilyttääkseen
  -lämpötilademonsa. `.dib` huomauttaa, että `Azure.AI.Inference` ja Llama-malli ovat tapa
  havainnollistaa parametria `Temperature` .NETissä.
- Säilytettiin `gpt-4o-mini` / `gpt-5-mini` kohdissa, joissa ne ovat edelleen oikein: `tiktoken` token-koodaus
  -viitteet, malliluettelon saatavuuslistat ja oppitunnin 02 puhemallit (`gpt-4o-transcribe`).
- Oppitunnin 20 (Mistral) ja 21 (Meta) esimerkeissä säilytetään `temperature`/`max_tokens` koska ne käyttävät
  Mistral/Llama-malleja, jotka tukevat näitä parametreja.

## [2026-07-06] — Sisällön ajantasaistaminen

Laaja päivitys oppimateriaalin pitämiseksi ajan tasalla vuonna 2026: nykyaikaiset API:t, nykyiset tuotenimet ja
mallien nimet, päivitetyt palveluntarjoajaohjeet ja uudet kehittäjäkokemuksen työkalut.

### Lisätty

- **Microsoft Agent Framework** -osio oppitunnille `17-ai-agents` käsittelee yksittäisiä keskusteluagentteja,
  työkaluja/funktiokutsuja, Azure OpenAI (Microsoft Foundry) -määrityksiä ja usean agentin
  työnkulkujen orkestrointia (`SequentialBuilder` / `ConcurrentBuilder`).
- **Foundry Local** dokumentoitu offline / laitteessa toimivana palveluntarjoajana (Ollaman rinnalla) kohdassa
  `00-course-setup/03-providers.md` ja oppitunnilla `19-slm`.
- **Jatkuvan integroinnin työnkulut**:
  - `.github/workflows/code-quality.yml` — Ruff + Black (pakollinen ylläpidetyssä `shared/`
    -moduulissa, ohjeellinen muualla oppimateriaalissa), ohjeellinen ESLint-tarkistus ja pytest-työ.
  - `.github/workflows/security.yml` — CodeQL-analyysi (Python ja JavaScript/TypeScript) sekä
    riippuvuuksien tarkistus pull requesteissa.
- **Testikokonaisuus** sijainnissa `tests/` — 41 pytest-testiä, jotka kattavat yhteisen apuohjelmamoduulin.
- **Azure OpenAI → Responses API -migraatiotaito** sijainnissa
  `.github/skills/azure-openai-to-responses/` käytetään API-migraation ohjaamiseen.

### Muutettu

- **Chat Completions API → Responses API** kaikissa Python- ja TypeScript-keskusteluesimerkeissä
  (`client.responses.create(...)` → `response.output_text`), mukaan lukien oppitunnit 04, 06, 07, 11,
  15 ja 18 sekä niiden README-tiedostot.
- **GitHub Models → Microsoft Foundry Models** tekstissä, linkeissä ja esimerkeissä. GitHub Models
  poistuu käytöstä heinäkuun 2026 lopussa; esimerkit osoittavat nyt Microsoft Foundryn malliluetteloon ja käyttävät
  seuraavia `AZURE_INFERENCE_ENDPOINT` / `AZURE_INFERENCE_CREDENTIAL` ympäristömuuttujia.
- **`.env.copy`, `AGENTS.md`sekä palveluntarjoajan dokumentaatio** päivitettiin vastaamaan sitä, että Azure OpenAI on nyt osa
  Microsoft Foundrya ja oletusarvoinen API-versio nostettiin arvoon `2024-10-21`.
- **TypeScript-esimerkit** (oppitunnit 06, 07, 08 ja 11) siirrettiin pois vanhentuneesta `@azure/openai`
  beta-SDK:sta `openai` pakettiin (keskustelusovellukset käyttävät Responses API:a; hakusovellus käyttää
  embedding-asiakasohjelmaa).
- **..NET-muistikirjat** (`dotnet/*.dib`) yhtenäistettiin käyttämään `Azure.AI.OpenAI` **2.1.0**: oppitunneilla 06 ja 07
  käyttävät `ChatClient` API:a, oppitunnilla 08 käytetään `EmbeddingClient` (`GenerateEmbedding` / `ToFloats`)ja
  oppitunnilla 09 käytetään `ImageClient` (`GenerateImage`) seuraavia `gpt-image-1`korvaten vanhan
  `OpenAIClient` / `GetEmbeddingsAsync` / `GetImageGenerationsAsync` SDK:n `1.0.0-beta.9`.
- **Tuotenimien päivitys**: "Azure AI Studio / Azure AI Foundry **Microsoft Foundry**
  (oppitunneilla 14, 16 ja 17) ja ”Bing” → **Microsoft Copilot** (oppitunnilla 12), joissa nimillä viitattiin
  nykyisiin tuotteisiin.
- **DevContainer** (`.devcontainer/`) sisältää nyt Pylancen, Blackin, Ruffin, ESLintin, Prettierin ja Copilotin
  laajennukset, ottaa käyttöön muotoilun tallennuksen yhteydessä ja asentaa `ruff`, `black`, `mypy`, jotta `pytest` CI:n
  tarkistukset voidaan toistaa paikallisesti.
- **Kuvien generointi** (oppitunti 09) suosittelee `gpt-image-1` Azurea varten (Azuren luettelo ei enää sisällä
  `dall-e-3`).
- **`docs/ENHANCED_FEATURES_ROADMAP.md`** päivitetty vastaamaan valmiiksi saatettua työtä (API-siirto, CI,
  DevContainer, testit) ja ajantasaiset tiedot (kääntää automaattisesti
  Azure Co-op Translator; Assistants API:n on korvannut Responses API).

### Korjaukset

- **`shared/python/input_validation.py`** — `validate_text_input(allow_empty=True)` palauttaa nyt
  tyhjän merkkijonon pelkkiä välilyöntejä sisältävälle syötteelle sen sijaan, että antaisi ”liian lyhyt” -virheen (mikä vastaa
  `None` tapausta). Uusi testikokonaisuus löysi tämän ja kattaa sen.
- **Oppitunnin 09 kuvagenerointiesimerkit** — korjattiin todellisia virheitä: `InvalidRequestError` → `BadRequestError`,
  `images.create` → `images.generate`, `Image.create_variation` → `client.images.create_variation`,
  ja muuttuja, joka peitti `openai` moduulin.
- **Oppitunnin 15 RAG-muistikirja** — korjattiin asiakasohjelman asetukset, korvattiin käytöstä poistettu `DataFrame.append`
  käyttämällä `pd.concat`ja modernisoitiin vanhan SDK:n käyttö.
- Vanhentuneet / käytöstä poistetut mallien nimet (`gpt-3.5-turbo`, `gpt-35-turbo`) korvattiin nimillä `gpt-4o-mini`
  aktiivisissa esimerkeissä; oppitunnin 18 historialliset hienosäätötulokset säilytettiin ja niihin lisättiin huomautukset
  sen sijaan, että ne olisi kirjoitettu uudelleen.

### Vanhentuneet / Huomautukset

- **Microsoft Foundry Models -esimerkit** jotka käyttävät `azure-ai-inference` / `@azure-rest/ai-inference`
  SDK:ta (`client.complete()`) — `githubmodels-*` ja `js-githubmodels` esimerkit sekä oppitunnit 19 ja 20,
  ja 21 — pysyvät Model Inference API:ssa, joka ei **ei** tue Responses API:a. Ne
  on tarkoituksella jätetty käyttämään kyseistä SDK:ta.
- `AzureOpenAI()` säilytetään tarkoituksella siellä, missä ne ovat yhä asianmukaisia (upotusten ja kuvien generoinnin),
  koska nämä työnkulut eivät kuulu Responses API -siirtoon.
- `text-embedding-ada-002` viittaukset säilytetään, jos valmiiksi lasketut upotusindeksit riippuvat niistä.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->