# LLM-szolgáltató kiválasztása és konfigurálása 🔑

A feladatok **akár** úgy is beállíthatók, hogy egy vagy több nagy nyelvi modell (LLM) telepítésével is működjenek egy támogatott szolgáltatón, például az OpenAI-on, az Azure-on vagy a Hugging Face-en keresztül. Ezek egy _hosztolt végpontot_ (API-t) biztosítanak, amelyet a megfelelő hitelesítő adatokkal programozottan érhetünk el (API-kulcs vagy token)segítségével. Ebben a kurzusban a következő szolgáltatókat tárgyaljuk:

 - [OpenAI](https://platform.openai.com/docs/models?WT.mc_id=academic-105485-koreyst) különféle modellekkel, köztük az alapvető GPT-sorozattal.
 - [Azure OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst) OpenAI-modellekhez, a vállalati felhasználásra való alkalmasságra összpontosítva
 - [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) az OpenAI, a Meta, a Mistral, a Cohere, a Microsoft és mások modelljeihez; Microsoft Entra ID- vagy erőforrás-API-kulcsos hitelesítéssel, a végpont támogatásától függően
 - [Hugging Face](https://huggingface.co/docs/hub/index?WT.mc_id=academic-105485-koreyst) nyílt forráskódú modellekhez és következtetési kiszolgálóhoz
 - [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) vagy [Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) eszközön történő következtetéshez az első letöltést követően, külön modell-/futtatókörnyezet-támogatás ellenőrzésével

**Ezekhez a gyakorlatokhoz saját fiókokat kell használnia**. A feladatok opcionálisak, így érdeklődésétől függően egy, az összes vagy egyik szolgáltatót sem kell beállítania. Néhány útmutató a regisztrációhoz:

| Regisztráció | Költség | API-kulcs | Játszótér | Megjegyzések |
|:---|:---|:---|:---|:---|
| [OpenAI](https://platform.openai.com/signup?WT.mc_id=academic-105485-koreyst)| [Árazás](https://openai.com/pricing#language-models?WT.mc_id=academic-105485-koreyst)| [Projektalapú](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst) | [Kódolás nélküli webes felület](https://platform.openai.com/playground?WT.mc_id=academic-105485-koreyst) | Több modell érhető el |
| [Azure](https://aka.ms/azure/free?WT.mc_id=academic-105485-koreyst)| [Árazás](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/?WT.mc_id=academic-105485-koreyst)| [SDK – gyorsútmutató](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst)| [Studio – gyorsútmutató](https://learn.microsoft.com/azure/ai-foundry/openai/quickstart?WT.mc_id=academic-105485-koreyst) |  [Előzetes hozzáférési kérelem szükséges](https://learn.microsoft.com/azure/ai-foundry/openai/?WT.mc_id=academic-105485-koreyst)|
| [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) | [Árazás](https://azure.microsoft.com/pricing/details/ai-foundry/?WT.mc_id=academic-105485-koreyst) | [Projekt beállítása](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst) | [Foundry játszótér](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) | Azure-előfizetés szükséges; ellenőrizze a modell/eszközhasználati díjait, a próbaidőszakra való jogosultságot és a kvótákat |
| [Hugging Face](https://huggingface.co/join?WT.mc_id=academic-105485-koreyst) | [Árazás](https://huggingface.co/pricing) | [Hozzáférési tokenek](https://huggingface.co/docs/hub/security-tokens?WT.mc_id=academic-105485-koreyst) | [Hugging Chat](https://huggingface.co/chat/?WT.mc_id=academic-105485-koreyst)| [A Hugging Chaten korlátozott számú modell érhető el](https://huggingface.co/chat/models?WT.mc_id=academic-105485-koreyst) |
| [Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) | Az eszközén fut; hardverre és/tárhelyre van szükség | Nem szükséges | [Helyi parancssori felület](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst) | Előzetes verzió; letöltés után offline következtetés, nem egyenértékű a felhőbeli API-val |
| | | | | |

Kövesse az alábbi útmutatást a tárház _konfigurálásához_ a különböző szolgáltatókkal való használathoz. Az adott szolgáltatót igénylő feladatok fájlnevében az alábbi címkék egyike szerepel:

- `aoai` - Azure OpenAI-végpontot és -kulcsot igényel
- `oai` - OpenAI-végpontot és -kulcsot igényel
- `hf` - Hugging Face-tokent igényel
- `githubmodels` - örökölt fájlnévi előtag; ezek a példák Microsoft Foundry Modelst használnak. A legtöbbhöz kulcs szükséges; az önálló Lesson 06 Python-receptszkript az Entra ID-t is támogatja.

Beállíthat egy, egyetlen szolgáltatót sem vagy akár az összeset is. A kapcsolódó feladatok egyszerűen hibát jeleznek, ha hiányoznak a hitelesítő adatok.

## A modell életciklusának áttekintése

Telepítés előtt ellenőrizze, hogy a kiválasztott modell a szükséges ideig elérhető marad-e. **Az elavulttá nyilvánítás** megakadályozhatja, hogy az új tanulók telepítsenek egy modellt, miközben a meglévő telepítések továbbra is működnek; a **kivezetés** megszünteti a következtetési szolgáltatást. Ezt az áttekintést **2026. december 11-én** ellenőriztük egy olyan tanulási időszakra vonatkozóan, amely **2027. június 11-én**.

ér véget. Az alábbi lehetőségek a jelenleg közzétett információkon alapulnak, és nem jelentenek garanciát arra, hogy a szolgáltatók nem tesznek további bejelentéseket. Az Azure és a közvetlen OpenAI ütemezése eltér. Ellenőrizze a pontos modell **verzióját,**, a szolgáltatást, a régiót és a telepítés típusát (azt, hogy az Azure hogyan szolgáltatja és számlázza a modellt,)ne csak a modell nevére hagyatkozzon.

| Példaútvonal | Választás vagy meglévő korlátozás | Az áttekintés eredménye |
| --- | --- | --- |
| Azure/Foundry szöveges, Responses API | `gpt-6-luna`verzióval `2026-09-22` | **A normál szabályzat szerinti életciklus-időszak támogatott; a korlátozott élő szöveges ellenőrzések sikeresek voltak.** A hitelesített általános rendelkezésre állás (GA) indulása **2026. szeptember 22-én** és az Azure tizenkét hónapos szabályzata alapján a **szabályzatból levezetett elavulttá nyilvánítási határnap 2027. szeptember 22.**. Ettől különálló, ütemezett kivezetési dátum **2028. március 11.,**, amelyet az ütemezés és a Models API is megerősít. Mindkét dátum az ellenőrzési határidőn túl van; az életciklus-dátumok nem igazolják egy teljes labor működését. Lásd alább a füsttesztek hatókörét. |
| Hőmérséklet-gyakorlatok, 04. lecke/06 | `gpt-6-luna` a Chat Completions API-n keresztül | Állítsa be a `reasoning_effort="none"` értéket, és használja a `max_completion_tokens`paramétert. A mintavételezés szabályozása továbbra is a gyakorlat része; ez nem általános szabály minden következtető modellre. |
| Közvetlen OpenAI-szöveg, Responses API | `gpt-6-luna` | Az ellenőrzött ütemezés szerint aktív, és nincs bejelentett leállítása; ez önmagában **nem igazolja, hogy hat hónapig nem nyilvánítják elavulttá**. A közvetlen OpenAI-szolgáltatás `gpt-5-mini` leáll **2026. december 11-én,**, az Azure ütemezésétől eltérően. |
| Azure-beágyazások, köztük a 20. lecke | `text-embedding-3-small`verziója `1` | Jelenleg általánosan elérhető; az ütemezett kivezetés **2028. február 9-én** támogatja a következtetési időszakot azoknál az előfizetéseknél, amelyek jogosultságuk idején telepítik. **Nem igazolt, hogy az új előfizetések a teljes tanulási időszak alatt hozzáférnek.** A kivezetés későbbi dátuma nem hosszabbítja meg az új ügyfelek hozzáférését. A dokumentumokhoz és a lekérdezésekhez egyetlen telepítést és azonos dimenziókat használjon; modellváltáskor építsen újra minden tárolt vektort és indexet. |
| Képgenerálás, 09. lecke | Python/TypeScript: `gpt-image-2.5-flare` a v1 Images API-n keresztül | **A szigorú életciklus-időszakra blokkolva; csak offline migrálás lehetséges.** Az Azure ütemezése a következő verziót sorolja fel: `2026-09-09` a kivezetés dátuma **2027. szeptember 9.,**, miközben az API-referencia egy ilyen pillanatfelvételt sorol fel: `2026-09-08`; ezek nem felcserélhetők. Az ellenőrzött erőforrás regionális katalógusában nem találtunk Flare-bejegyzést. A közvetlen OpenAI egy ilyen pillanatfelvételt sorol fel: `gpt-image-2.5-flare-2026-09-08` leállítási bejelentés nélkül, de a képi modellek esetében a minimális kivezetési értesítési idő mindössze három hónap. A .NET SDK útvonalát még nem validáltuk. |
| SFT-tanítás, 18. lecke | Meglévő `gpt-4.1-mini` gyakorlat | **Blokkolva.** A közvetlen OpenAI önkiszolgáló finomhangolása lezárul **2026. december 15-én.**. Az Azure a tanítás kivezetését nem korábbanra teszi, mint **2027. április 14.** (a meglévő ügyfelek számára,) a finomhangolt telepítések kivezetését pedig **2027. október 14-re;**; ezek különböző garanciák. Egy kizárólag következtetésre használható modell nem helyettesíti az SFT-t. |
| Mistral-szöveggenerálás, 20. lecke | Meglévő Mistral Small- és/Large-gyakorlatok | **Blokkolva.** `mistral-small-2503` elavulttá nyilvánították, és a kivezetése **2027. február 15-én**. `Mistral-Large-3` történik; előzetes verziójú, közzétett kivezetési dátum nélkül. A javasolt Small-helyettesítő felügyelt számítási kapacitást használ, és nem ellenőrzött, közvetlenül behelyettesíthető alternatíva. |
| Meta által hosztolt következtetés, 21. lecke | Meglévő Llama 3.3- és/4-ajánlat | **Blokkolva.** Ezeknek a hosztolt ajánlatoknak a kivezetése **2027. február 3-án**. történik. Ha a Metát egy másik kiadó modelljére cseréljük, az megváltoztatná a lecke célját. |
| Más hosztolt katalóguspéldák | Phi-4 család; Cohere v3 beágyazások | **Erre az időszakra nem jelentenek alternatívát.** A hosztolt Phi-4-ajánlatok kivezetése **2027. január 17-én,**; a Cohere v3 beágyazási ajánlatoké pedig **2027. február 15-én**. történik. Ezek a dátumok nem vonatkoznak a helyben letöltött súlyokra. |
| Letöltött modellek,/tokenizálók, 19. lecke és a 20. lecke helyi részei/21 | Helyi súlyok és tokenizálófájlok | A hosztolt ajánlat kivezetése **nem** szünteti meg ezeket a letöltéseket. Külön ellenőrizze a licencet, a hardvert és a helyi futtatókörnyezetet; itt nem garantáljuk, hogy a letöltési lehetőség továbbra is elérhető marad. |
| Foundry Local, a 19. lecke diagnosztikai része | CLI `0.14.0`gyorsítótárazott `Phi-4-mini-instruct-generic-cpu:5` | A CLI- és az OpenAI SDK-n keresztüli szöveges kérések nem üres válaszokat adtak. **A hathónapos támogatási jóváhagyás továbbra sem teljesül::** a CLI és a/REST API előzetes verziójú, a dokumentáció pedig figyelmeztetés nélküli, visszafelé nem kompatibilis módosításokat tesz lehetővé. Ez a mai szöveges útvonal működését bizonyítja, nem az életciklusra vonatkozó ígéretet, és nem igazolja a teljes lecke működését. |

Összehasonlításképpen: az Azure `gpt-5-mini` verziója `2025-08-07` jelenleg általánosan elérhető; a
következtetési szolgáltatás ütemezett kivezetése **2027. július 13-án**. esedékes. Ez a dátum túl van az ellenőrzési határidőn,
de nem határozza meg, mikor kezdődik az új ügyfelek hozzáférésének elavulttá nyilvánítása. A közvetlen OpenAI
bejelentette a következő elavulttá nyilvánítását: `gpt-5-mini` / `gpt-5-mini-2025-08-07` 2026. június 11-én; a leállítás dátuma **2026. június 11.**
A leállítást pedig **2026. december 11-re**. ütemezi. A két ütemezés nem helyettesíthető egymással. Az OpenAI aktív, általános célú modelljeire legalább hat hónapos
kivezetési értesítési idő vonatkozik,
a biztonsági és megfelelőségi/kivételek függvényében; ez nem ígéret arra,
hogy nem jelentenek be elavulttá nyilvánítást.

Az első, csak olvasási műveleteket végző ellenőrzés nem talált modelltelepítéseket. Külön jóváhagyást követően
**7 szöveges és 4 beágyazási kérés sikeresen lefutott** ideiglenes
Azure- `gpt-6-luna` és `text-embedding-3-small` telepítések használatával végzett, korlátozott élő ellenőrzésekben. A **füstteszt** egy
kis, időben korlátozott próba néhány kiválasztott viselkedés ellenőrzésére, nem pedig egy teljes lecke lefuttatása. Mindkét
ideiglenes telepítést töröltük a tesztelés után.

Ezek az ellenőrzések a 06. lecke kulcs nélküli receptjét, a 04. lecke kiválasztott
segédfüggvényeit, a 08. lecke beágyazás-összehasonlítását és kisebb csevegési/függvény-API-próbákat teszteltek.
Ezek **nem** érvényesítik a példák összes útvonalát, a teljes jegyzetfüzeteket, a TypeScript-
példákat vagy a teljes kurzust. A jegyzetfüzet-segédprogramok ellenőrzése a tesztfuttató által biztosított Entra ID-ügyféllel történt, nem a kulcsalapú beállítási cellákkal. A kulcsalapú beállítások
továbbra sem kompatibilisek azokkal az erőforrásokkal, amelyekben le vannak tiltva az API-kulcsok, kivéve, ha külön
átalakítják őket. Az eredmények megosztásakor tartsa bizalmasan a valódi fiók-, erőforrás- és végpontadatokat.
Az eredmények megosztásakor tartsa bizalmasan a valódi fiók-, erőforrás- és végpontadatokat.
adatokat.

Használja együtt az [Foundry kivezetési ütemezését,](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule?WT.mc_id=academic-105485-koreyst), [az életciklus-szabályzatot](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst)és a [közvetlen OpenAI-elavulttá nyilvánításokat.](https://developers.openai.com/api/docs/deprecations) Az Azure normál szabályzata szerint az elavulttá nyilvánítás 12 hónap után, a kivezetés pedig 18 hónap után kezdődik, a kiadóspecifikus kivételekkel együtt. Ne számítson ki pontos elavulttá nyilvánítási dátumot a modell verziókarakterlánca alapján, és ne feltételezze, hogy a későbbi kivezetési dátum meghosszabbítja az új ügyfelek hozzáférését.

Az Azure Luna esetében a [hivatalos GA-bejelentés](https://azure.microsoft.com/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/?WT.mc_id=academic-105485-koreyst) igazolja a **2026. szeptember 22-i** dátumot, a verziókarakterlánctól függetlenül. A szabályzat szerinti tizenkét hónapot hozzáadva a dátumhoz **2027. szeptember 22-ét**. kapjuk. Ez a szabályzatból levezetett határnap, nem pedig külön közzétett, modellre vonatkozó elavulttá nyilvánítási dátum. Az ütemezett kivezetés dátumát, **2028. március 11-ét,** ettől külön kezelje, és ne számítsa újra. A normál szabályzat szerinti kötelezettségvállalások elegendő tervezési alapot nyújtanak ehhez az áttekintéshez; nem szüntetik meg a regionális kapacitáskorlátokat vagy a rendkívüli, biztonsági okból történő kivezetéseket.

Az Azure meghatározása szerint egy meglévő ügyfél a **előfizetés és a pontos modellverzió** szintjén értendő: az adott előfizetésnek korábban már telepítenie kellett a verziót. Ugyanabban a bérlőben egy új előfizetés nem örökli a hozzáférést. Ez a beágyazásoknál fontos: a jelenleg jogosult verzió telepítése támogatja annak tervezett kivezetésig tartó használatát, de nem igazolja, hogy egy jövőbeli tanuló új előfizetése mikortól telepítheti először.

• **A telepítés ellenőrzése**: Vizsgálja meg a `lifecycleStatus`, `deprecation.inference`, `deprecation.fineTune` mezőt és az egyes termékváltozatok `deprecationDate` értékét a [Models API-ban](https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list?WT.mc_id=academic-105485-koreyst). A [teljes életciklus-szabályzat API-megfeleltetése](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements?WT.mc_id=academic-105485-koreyst#programmatic-methods-to-check-model-lifecycle-and-deprecation) kifejezetten meghatározza, hogy `GenerallyAvailable` az általánosan elérhető (GA), `Deprecating` az elavult, de a meglévő ügyfelek számára továbbra is működő, míg `Deprecated` a kivezetett állapotot jelenti. Az állapotot és a dátumokat együtt értelmezze: a `deprecation.inference` a következtetési szolgáltatás kivezetésének határnapja, nem pedig az új ügyfelek hozzáférése elavulttá nyilvánításának kezdete. Hasonlítsa össze az aktuális ütemezéssel, és különböztesse meg a közzétett dátumokat, a szabályzatból levezetett határnapokat és a még tisztázatlan dátumokat.
• **A kérés ellenőrzése**: Győződjön meg a [Responses-támogatásról, a](https://learn.microsoft.com/azure/foundry/openai/how-to/responses?WT.mc_id=academic-105485-koreyst), [következtetési és mintavételezési paraméterekről](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst)valamint a [GPT-6 migrációs útmutatóról](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra). A rövid, tokenszámban korlátozott példáink letiltják a következtetést, hogy a kis keret látható szöveget eredményezhessen. Ne helyettesítse a `max_tokens` paramétert ezzel: `max_output_tokens`.
• **Próbáljon ki egy kis példát**: Mielőtt egy teljes leckét lefuttatna, saját telepítésén ellenőrizze a jellemző promptokat, függvényhívásokat, beágyazásokat és képkimeneteket. A helyi szintaxis- vagy szimuláltkérés-tesztek nem bizonyítják a szolgáltatás elérhetőségét, a válaszok minőségét vagy a költségeket. A [GPT-6 Luna modellkártyája](https://developers.openai.com/api/docs/models/gpt-6-luna) költséghatékony megoldásként írja le; ellenőrizze a szolgáltatójánál érvényes árakat és kvótákat.
• **A konfigurációt tartsa bizalmasan**: A valódi kulcsokat és végpontokat kizárólag a Git által figyelmen kívül hagyott `.env`fájlba tegye. A forráskódban, képernyőképeken és jegyzetfüzet-kimenetekben helyőrzőket osszon meg. Minden kurzusfuttatás előtt ellenőrizze újra az életciklus-dátumokat, és kövesse a szolgáltatói értesítéseket.

## Hozza létre a `.env` fájlt

Feltételezzük, hogy már elolvastad a fenti útmutatót, regisztráltál a megfelelő szolgáltatónál, és megszerezted a szükséges hitelesítési adatokat (API_KEY vagy tokent). Azure OpenAI esetén azt is feltételezzük, hogy rendelkezel egy érvényes Azure OpenAI Service-telepítéssel (végponttal) és legalább egy, csevegéshez használt GPT-modellel.

A következő lépés a **helyi környezeti változók** beállítása a következők szerint:

1. A gyökérmappában keresd meg a `.env.copy` fájlt, amelynek tartalma ehhez hasonló:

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

2. Másold át ezt a fájlt ide: `.env` az alábbi paranccsal. Ez a fájl _szerepel a .gitignore fájlban_, így biztonságban maradnak a titkos adatok.

   ```bash
   cp .env.copy .env
   ```

3. Töltsd ki az értékeket (cseréld le a jobb oldali helyőrzőket a `=`) következő szakaszban leírtak szerint.

4. (Lehetőség) Ha GitHub Codespaces-t használsz, a környezeti változókat _Codespaces-titkos adatként_ is elmentheted ehhez az adattárhoz. Ebben az esetben nem kell helyi .env fájlt beállítanod. **Vedd azonban figyelembe, hogy ez a lehetőség csak GitHub Codespaces használatakor működik.** Ha ehelyett Docker Desktopot használsz, továbbra is be kell állítanod a .env fájlt.

## A `.env` fájl kitöltése

Röviden tekintsük át a változóneveket, hogy megértsük, mit jelentenek:

| Változó  | Leírás  |
| :--- | :--- |
| HUGGING_FACE_API_KEY | Ez a felhasználói hozzáférési token, amelyet a profilodban állítottál be |
| OPENAI_API_KEY | Ez a hitelesítési kulcs a szolgáltatás használatához nem Azure OpenAI-végpontok esetén |
| OPENAI_IMAGE_MODEL | Opcionális felülbírálás a közvetlen OpenAI-szkript képrögzítéséhez; az életciklusát az Azure-étól külön tekintsd át |
| AZURE_OPENAI_API_KEY | Ez a szolgáltatás használatához szükséges hitelesítési kulcs |
| AZURE_OPENAI_ENDPOINT | Ez egy Azure OpenAI-erőforrás üzembe helyezett végpontja |
| AZURE_OPENAI_DEPLOYMENT | Ez a _szöveggenerálási_ modell üzembehelyezési végpontja |
| AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT | Ez a _szövegbeágyazási_ modell üzembehelyezési végpontja |
| AZURE_OPENAI_IMAGE_DEPLOYMENT | Ez a különálló _képgenerálási_ üzembehelyezés neve, amelyet a 09. lecke használ |
| AZURE_INFERENCE_ENDPOINT | Ez a Microsoft Foundry-erőforrásod alapvégpontja (pl. `https://<resource-name>.services.ai.azure.com`), Microsoft Foundry Modelshez használatos. A minták ehhez fűzik hozzá a `/openai/v1/` értéket |
| AZURE_INFERENCE_CREDENTIAL | Erőforrás API-kulcs a kulcsalapú Microsoft Foundry-mintákhoz, kizárólag ott, ahol ez engedélyezett |
| AZURE_INFERENCE_AUTH | Ezt az opcionális kapcsolót csak a 06. lecke önálló Python-mintája olvassa be: `key` (alapértelmezés) vagy `entra`. Ez nem módosítja a többi jegyzetfüzetet vagy alkalmazást. |
| AZURE_INFERENCE_CHAT_MODEL | A hőmérsékleti gyakorlatokhoz és a 06. lecke önálló receptszkriptjéhez használt üzembehelyezési név, amely ezt használja: `gpt-6-luna` kikapcsolt következtetéssel |
| AZURE_INFERENCE_EMBEDDINGS_MODEL | A 20. lecke beágyazásainak üzembehelyezési neve; ugyanazt a modellt használd a dokumentumokhoz és a lekérdezésekhez |
| | |

Megjegyzés: Az Azure OpenAI üzembehelyezési változói külön kezelik a szöveges, beágyazási és képi modelleket. Beállításukkor kövesd az egyes feladatok modell- és életciklus-útmutatóját; egy szöveges üzembe helyezés nem képes képeket létrehozni.

## Az Azure OpenAI beállítása: a portálról

> **Megjegyzés:** Az Azure OpenAI Service immár a [Microsoft Foundry](https://ai.azure.com?WT.mc_id=academic-105485-koreyst)része. Az erőforrások és az üzembe helyezések továbbra is megjelennek az Azure Portalon, de a modellek napi szintű kezelése (– az üzembe helyezések, a játszótér és a monitorozás –) mostantól a Foundry-portálon történik, nem a régi, önálló „Azure OpenAI Studio” felületén.

Az Azure OpenAI-végpont és -kulcs értékei az [Azure Portalon](https://portal.azure.com?WT.mc_id=academic-105485-koreyst) találhatók, ezért kezdjük ott.

1. Nyisd meg az [Azure Portalt](https://portal.azure.com?WT.mc_id=academic-105485-koreyst)
1. Kattints a bal oldali menü **Kulcsok és végpont** lehetőségére (a bal oldali menüben).
1. Kattints a **Kulcsok megjelenítése** lehetőségre – a következőknek kell megjelenniük: KEY 1, KEY 2 és Endpoint.
1. A KEY 1 értékét használd ehhez: AZURE_OPENAI_API_KEY
1. Az Endpoint értékét használd ehhez: AZURE_OPENAI_ENDPOINT

Ezután meg kell keresnünk az általunk üzembe helyezett konkrét modellek végpontjait.

1. Kattints az Azure OpenAI-erőforrás bal oldali menüjének **Modellüzembe helyezések** lehetőségére (a bal oldali menüben) .
1. A céloldalon kattints erre: **Ugrás a Microsoft Foundry-portálra** (vagy **Üzembe helyezések kezelése**, az erőforrás típusától függően)

Ezzel megnyílik a Microsoft Foundry-portál, ahol az alábbiak szerint megtaláljuk a többi értéket.

## Az Azure OpenAI beállítása: a Microsoft Foundry-portálról

1. Lépj a [Microsoft Foundry-portálra](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) **az erőforrásodból** a fent leírtak szerint.
1. Kattints az oldalsávon található **Üzembe helyezések** lapra (a bal oldali) menüben az aktuálisan üzembe helyezett modellek megtekintéséhez.
1. Ha a kívánt modell nincs üzembe helyezve, használd a **Modell üzembe helyezése** lehetőséget, hogy a [modellkatalógusból](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).
1. egy _szöveggeneráló_ modellt üzembe helyezz – használd a **gpt-6-luna**, verziót **2026-09-22**, a fenti életciklus-ellenőrzések elvégzése után.
1. Szükséged lesz egy _szövegbeágyazó_ modellre – a következőt ajánljuk: **text-embedding-3-small**

Most frissítsd a környezeti változókat, hogy a _üzembehelyezési nevet_ tükrözzék. Ez általában megegyezik a modell nevével, kivéve, ha kifejezetten megváltoztattad. Például így nézhet ki:

```bash
AZURE_OPENAI_DEPLOYMENT='gpt-6-luna'
AZURE_OPENAI_EMBEDDINGS_DEPLOYMENT='text-embedding-3-small'
```

**Ha elkészültél, ne felejtsd el menteni a .env fájlt**. Most kiléphetsz a fájlból, és visszatérhetsz a jegyzetfüzet futtatására vonatkozó utasításokhoz.

## Az OpenAI beállítása: a profilból

Az OpenAI API-kulcsodat az [OpenAI-fiókodban](https://platform.openai.com/api-keys?WT.mc_id=academic-105485-koreyst)találod. Ha még nincs fiókod, regisztrálhatsz, és létrehozhatsz egy API-kulcsot. Ha már megvan a kulcs, ezzel töltheted ki a `OPENAI_API_KEY` változót a `.env` fájlban.

## A Hugging Face beállítása: a profilból

A Hugging Face-tokenedet a profilodban, a [Hozzáférési tokenek](https://huggingface.co/settings/tokens?WT.mc_id=academic-105485-koreyst)részben találod. Ne tedd közzé és ne oszd meg másokkal. Ehelyett hozz létre egy új tokent ehhez a projekthez, és másold be a `.env` fájlba, a `HUGGING_FACE_API_KEY` változóhoz. _Megjegyzés:_ Technikailag ez nem API-kulcs, de hitelesítésre szolgál, ezért az egységesség érdekében megtartjuk ezt az elnevezési konvenciót.

## A Microsoft Foundry Models beállítása: a portálról

> **Megjegyzés:** A Microsoft Foundry Models több szolgáltató modellkatalógusát kínálja. A használat nem feltétlenül ingyenes: ellenőrizd az előfizetés számlázását, a modellárakat és a kvótákat. A meglévő kurzuspéldák az OpenAI szabványos SDK-ját használják egy erőforrás `/openai/v1/` végpontján keresztül.

1. Lépj a [Microsoft Foundryba](https://ai.azure.com?WT.mc_id=academic-105485-koreyst) és hozz létre (vagy nyiss meg) egy Foundry-projektet.
1. Böngészd a [modellkatalógust](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) és helyezd üzembe a `gpt-6-luna` verziót `2026-09-22` egy támogatott régióban és üzembehelyezési típusban.
1. Másold ki az **erőforrás alap-URL-jét** ehhez: `AZURE_INFERENCE_ENDPOINT`: `https://<resource-name>.services.ai.azure.com`, a `/models` és a `/api/projects/...`.
1. Kulcsalapú minta esetén csak akkor kérd le az erőforráskulcsot, ha a szervezeted engedélyezi a helyi/kulcsalapú hitelesítést, és állítsd be a `AZURE_INFERENCE_CREDENTIAL`értékét. Ha a kulcsok le vannak tiltva, az alábbi kulcs nélküli mintát használd az erőforrás biztonsági beállításainak módosítása helyett. A minták hozzáfűzik a `/openai/v1/`értéket; minden modellhez külön üzembe helyezésre és kompatibilitás-ellenőrzésre van szükség.

### 06. lecke: kulcs nélküli szöveggenerálás

Az [önálló receptminta](../../../06-text-generation-apps/python/githubmodels-app.py?WT.mc_id=academic-105485-koreyst)
támogatja a **Microsoft Entra ID-t**, amely a bejelentkezett felhasználói identitásodat használja a
tárolt modellkulcs helyett. Így a receptgyakorlat kulcsok
letiltása esetén is használható marad. Más `githubmodels-*` mintákhoz továbbra is szükség van a dokumentált kulcsaikra;
ez a kapcsoló nem állítja át őket észrevétlenül.

Olyan identitást használj, amelynek van engedélye a modell meghívására, például a következőt: **Cognitive Services
OpenAI User** a megfelelő erőforrás-hatókörben, és kövesd a
[kulcs nélküli kérésre vonatkozó példát](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning?WT.mc_id=academic-105485-koreyst#usage).
Jelentkezz be ezzel: `az login` ha szükséges, majd válaszd ki az előfizetésedet. Az adminisztrátornak
kell gondoskodnia a hiányzó hozzáférésről; ez a minta nem hoz létre szerepköröket, erőforrásokat vagy
üzembe helyezéseket.

Az adattár figyelmen kívül hagyott `.env`fájljában állítsd be a következőket:

```env
AZURE_INFERENCE_AUTH=entra
AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
AZURE_INFERENCE_CHAT_MODEL=<your-gpt-6-luna-deployment-name>
```

Az első érték választja ki a hitelesítést. A második az erőforrás címe, nem
a projekt címe. A harmadik egy **meglévő üzembehelyezési név**, amely eltérhet
a katalógusbeli modell nevétől. `AZURE_INFERENCE_CREDENTIAL` Entra-módban a rendszer figyelmen kívül hagyja.

Hozd létre a helyi beállítási útmutatóban ismertetett, különálló 06. lecke szerinti Python-környezetet,
majd futtasd ezeket a parancsokat az adattár gyökeréből:

```shell
python -m pip install -r 06-text-generation-apps/python/requirements.txt
python 06-text-generation-apps/python/githubmodels-app.py
```

A minta a következőt használja: `AzureCliCredential` és egy frissíthető token-szolgáltatót a
`https://cognitiveservices.azure.com/.default` hatókörhöz. Egy számlázott
Responses-kérést küld korlátozott kimeneti kerettel. Ha már van engedélyezett kulcsalapú beállításod, használd az alapértelmezett kulcsalapú módot.
A rendszer kifejezetten hibát jelez érvénytelen hitelesítési beállítások esetén,
nem vált át automatikusan egy másik identitásra.

### 17. lecke: kulcs nélküli ügynök beállítása

[A 17. lecke](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) a **projekt
végpontját használja,**, nem a fenti erőforrás-alap URL-t. Python 3.12-es vagy újabb verziót, (vagy a .NET 8
SDK-ját)igényli, továbbá modellüzembe helyezést és olyan Entra-identitást, amely rendelkezik a **Foundry User** szerepkörrel
(korábban **Azure AI User**) szerepkörrel a
megfelelő hatókörben. Az erőforrások/üzembehelyezésének létrehozásához további engedélyek szükségesek.
Kövesd a [Foundry-erőforrás gyorsindítási útmutatóját](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources?WT.mc_id=academic-105485-koreyst).

Futtasd `az login`válaszd ki az előfizetésedet, majd másold ki a 17. lecke
[`.env.example`](../../../17-ai-agents/.env.example?WT.mc_id=academic-105485-koreyst) értékét ide: `.env` annak a leckekönyvtárnak a

```env
FOUNDRY_PROJECT_ENDPOINT=https://<resource-name>.services.ai.azure.com/api/projects/<project-name>
FOUNDRY_MODEL=<your-gpt-6-luna-deployment-name>
```

fájlja helyett telepítsd a lecke rögzített követelményeit. A példák Pythonban a
elemet, `AzureCliCredential` a .NET-ben pedig a
`DefaultAzureCredential` elemet használják. Üzembe helyezett alkalmazásokhoz külön állíts be felügyelt
identitást. Nincs szükség modell-API-kulcsra vagy GitHub-hitelesítő adatra.

## Offline / helyi szolgáltatók

Az eszközön végzett következtetés azt jelenti, hogy a modell a számítógépeden dolgozza fel a promptot,
nem pedig felhőbeli erőforrásnak küldi el. Ez hasznos lehet kisebb
nyelvi modellek felfedezéséhez, de egy helyi futtatókörnyezet telepítése nem teszi kompatibilissé vele a kurzus összes
feladatát.

Kezdd a [19. lecke szöveges diagnosztikájával](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic)
a saját gépeden. A Foundry Localnak internet-hozzáférésre van szüksége a kezdeti modell- és
végrehajtásszolgáltató-letöltésekhez. A [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
és a [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
továbbra is előzetes verziójú; a hathónapos támogatási időszak még nincs megállapítva.

| Kurzuscél | A Foundry Local állapota az áttekintésben |
| --- | --- |
| Alapvető szöveggenerálás és egyszerű prompt | A gyorsítótárazott Phi szöveges diagnosztika sikeres volt a CLI-n és az OpenAI Chat Completions felületén keresztül; csak opcionális, előzetes verziójú útvonal. |
| Hőmérséklet-összehasonlítások a 04./06 | Egyetlen helyi válasz nem jelent összehasonlító gyakorlatot vagy modellminőség-ellenőrzést. A felhőbeli GPT-6-mintavételezési útvonal különálló marad. |
| Beágyazások és RAG a 07./08/15/20 | Helyileg nem ellenőriztük. Ellenőrizz egy tényleges beágyazási modellt, és generáld újra az összes tárolt vektort; a szöveggenerálás támogatása nem elegendő. |
| Képgenerálás/és -szerkesztés a 09. leckében | Nincs ellenőrzött, ezzel egyenértékű helyi képgenerálási labor. Egy látásmodellel végzett képbemenet nem jelent képkimenetet. |
| Függvényeszközök és üzemeltetett ügynökök a 11./17 | Helyileg nem ellenőriztük. Egy katalógusbeli `supportsToolCalling` jelző nem bizonyítja, hogy az eszközhívások működnek. Ebben az áttekintésben a `mistral-nemo-12b-instruct-generic-cpu:1` rendelkezett ezzel a jelzővel, a Foundry Local azonban kiszolgálóhibát adott, amikor a kérés függvényeszközt kínált fel. Nem sikerült igazolni helyi eszközhurkot, üzemeltetett szolgáltatást vagy állapotkezelési tesztet. |
| SFT a 18. leckében | A helyi szöveges diagnosztika ezt nem biztosítja; ne helyettesítsd a tanítást következtetéssel. |
| Mistral-generálás a 20. leckében | A letöltött `mistral-nemo-12b-instruct-generic-cpu:1` változat (körülbelül 7 GB-os) egy rövid promptra és egy spanyol fordításra válaszolt. A függvényeszköz-kérés sikertelen volt. Ezek az ellenőrzések nem igazolják a Large és/Small összehasonlító vagy RAG-gyakorlatot. |
| Meta-eszközök/és látás a 21. leckében | Egyetlen Meta/Llama-bejegyzés sem jelent meg az ellenőrzött helyi katalógusban. Nem állítjuk, hogy létezik Foundry Local-helyettesítő. |

[Az](https://ollama.com/?WT.mc_id=academic-105485-koreyst) Ollama egy különálló helyi
futtatókörnyezet, amelyről a 19. lecke szól. Modelljeinek támogatását és életciklusát külön kell
ellenőrizni; nem tekinthető automatikusan jóváhagyott tartaléknak a blokkolt Foundry-laborok helyett.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->