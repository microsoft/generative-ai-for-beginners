# A kurzus első lépései

Nagy izgalommal várjuk, hogy elkezdd ezt a kurzust, és meglássuk, minek a megalkotására inspirál a generatív MI!

A sikeres kezdés érdekében ez az oldal ismerteti a beállítás lépéseit, a technikai követelményeket és a segítségkérés lehetőségeit.

## A beállítás lépései

A kurzus megkezdéséhez az alábbi lépéseket kell elvégezned.

### 1. Készíts forkot erről a tárolóról

[Készíts forkot a teljes tárolóról](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) a saját GitHub-fiókodban, hogy módosíthasd a kódot és megoldhasd a feladatokat. Ezenkívül [csillaggal (🌟) is megjelölheted ezt a tárolót](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) hogy könnyebben megtaláld ezt és a kapcsolódó tárolókat.

### 2. Hozz létre egy codespace-t

A kód futtatásakor fellépő függőségi problémák elkerülése érdekében azt javasoljuk, hogy a kurzust ebben a környezetben végezd el: [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

A forkodban: **Code -> Codespaces -> New on main**

![A codespace létrehozására szolgáló gombokat megjelenítő párbeszédablak](../../../translated_images/hu/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Adj hozzá egy titkos kulcsot az OpenAI-példákhoz

1. ⚙️ Fogaskerék ikon -> Command Palette -> Codespaces : Manage user secret -> Add a new secret.
2. Név: OPENAI_API_KEY, illeszd be a kulcsodat, majd mentsd el.

A következő esetén: [17. lecke](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst): hagyd ki ezt az API-kulcsra vonatkozó lépést. A Python- és .NET-példák Microsoft Entra ID-bejelentkezést használnak egy Foundry-projekttel. Kövesd a lecke saját függőségi és környezeti beállításait, beleértve a Python 3.11 vagy újabb verziót, illetve a .NET 8 SDK-t vagy újabbat.

### 3. Hogyan tovább?

| Ezt szeretném…          | Ide lépj…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Az 1. lecke megkezdése      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Offline munka        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM-szolgáltató beállítása | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Találkozás más tanulókkal | [Csatlakozz a Discord-szerverünkhöz](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Hibaelhárítás


| Jelenség                                   | Megoldás                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| A konténer létrehozása elakadt > 10 perc            | **Codespaces ➜ „Rebuild Container”**                            |
| `python: command not found`               | A terminál nem csatlakozott; kattints a **+** ➜ *bash elemre*                    |
| `401 Unauthorized` az OpenAI-tól            | Hibás / lejárt `OPENAI_API_KEY`                                |
| A VS Code ezt mutatja: „Dev container mounting…”   | Frissítsd a böngészőlapot – a Codespaces néha elveszíti a kapcsolatot   |
| Hiányzik a notebook kernelje                   | Notebook menü ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-alapú rendszerek:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **A `.env` fájl szerkesztése**: Nyisd meg a `.env` fájlt egy szövegszerkesztőben (például VS Code, Notepad++ vagy bármely más szerkesztő). Add hozzá az alábbi sorokat a fájlhoz, és helyettesítsd a helyőrzőket a saját Microsoft Foundry Models-végpontoddal és -kulcsoddal (lásd [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) a beszerzésük módjáért):

   > **Megjegyzés:** Használd ezt: [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) a hosztolt modellekhez. [A 17. lecke](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) modell-API-kulcsok helyett Microsoft Entra ID-t használ; kövesd a lecke saját beállítási útmutatóját.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **A fájl mentése**: Mentsd a módosításokat, és zárd be a szövegszerkesztőt.

5. **Telepítsd ezt: `python-dotenv`**: Ha még nem tetted meg, telepítened kell a `python-dotenv` csomagot, hogy betölthesd a környezeti változókat a `.env` fájlból a Python-alkalmazásodba. A telepítéshez használd ezt: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Környezeti változók betöltése a Python-szkriptbe**: A Python-szkriptedben használd a `python-dotenv` csomagot a környezeti változók betöltéséhez ebből a fájlból: `.env` :

   ```python
   from dotenv import load_dotenv
   import os

   # Load environment variables from .env file
   load_dotenv()

   # Access the Microsoft Foundry Models variables
   endpoint = os.getenv("AZURE_INFERENCE_ENDPOINT")
   token = os.getenv("AZURE_INFERENCE_CREDENTIAL")

   print(endpoint)
   ```

Ennyi az egész! Sikeresen létrehoztad a `.env` fájlt, hozzáadtad a Microsoft Foundry Models-hitelesítő adataidat, és betöltötted őket a Python-alkalmazásodba.

## Helyi futtatás a számítógépeden

A Python-példák helyi futtatásához [telepítsd a Pythont](https://www.python.org/downloads/?WT.mc_id=academic-105485-koreyst) és ellenőrizd az adott lecke követelményeit. A 17. leckéhez Python 3.11 vagy újabb verzió és a lecke saját függőségei szükségesek; a .NET-alternatívához .NET 8 SDK vagy újabb verzió kell.

A tároló használatához ezután klónoznod kell azt:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Miután mindent letöltöttél, hozzá is kezdhetsz!

## Opcionális lépések

### A Miniconda telepítése

[A Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) egy könnyű telepítő, amellyel telepíthető a [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst), a Python, valamint néhány csomag.
Maga a Conda egy csomagkezelő, amely megkönnyíti a különböző Python [**virtuális környezetek**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) és csomagok beállítását, valamint a köztük való váltást. Olyan csomagok telepítéséhez is hasznos, amelyek nem érhetők el ezen keresztül: `pip`.

A beállításhoz kövesd a [Miniconda telepítési útmutatóját](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) .

A Miniconda telepítése után klónoznod kell a [tárolót](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ha még nem tetted meg)

Ezután létre kell hoznod egy virtuális környezetet. Ehhez a Conda használatával hozz létre egy új környezeti fájlt (_environment.yml_). Ha Codespaces használatával követed a kurzust, ezt a `.devcontainer` könyvtárban hozd létre, így: `.devcontainer/environment.yml`.

Töltsd fel a környezeti fájlt az alábbi részlettel:

```yml
name: <environment-name>
channels:
  - defaults
  - microsoft
dependencies:
  - python=<python-version>
  - openai
  - python-dotenv
  - pip
  - pip:
      - azure-ai-ml
```

Ha hibákat tapasztalsz a conda használatakor, a következő parancsot egy terminálban futtatva manuálisan telepítheted a Microsoft AI Libraries könyvtárakat.

```
conda install -c microsoft azure-ai-ml
```

A környezeti fájl megadja a szükséges függőségeket. `<environment-name>` a Conda-környezetedhez használni kívánt névre utal, míg `<python-version>` a használni kívánt Python-verziót jelöli. A 17. leckéhez válaszd ezt: `3.11` vagy egy újabb verziót, és telepítsd a lecke saját követelményeit ahelyett, hogy csak erre az általános környezetre hagyatkoznál.

Ha ezzel elkészültél, létrehozhatod a Conda-környezetet az alábbi parancsok futtatásával a parancssorban/terminálban

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml # .devcontainer sub path applies to only Codespace setups
conda activate ai4beg
```

Probléma esetén olvasd el a [Conda-környezetek útmutatóját](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

### A Visual Studio Code használata a Python-támogatási bővítménnyel

A kurzushoz a [Visual Studio Code (VS Code)](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) szerkesztő használatát javasoljuk a [Python-támogatási bővítmény](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) telepítésével. Ez azonban csupán ajánlás, nem feltétlen követelmény.

> **Megjegyzés**: Ha megnyitod a kurzus tárolóját a VS Code-ban, lehetőséged van a projektet konténerben beállítani. Ezt a kurzus tárolójában található [speciális `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) könyvtár teszi lehetővé. Erről később lesz szó.

> **Megjegyzés**: Miután klónoztad és megnyitottad a könyvtárat a VS Code-ban, a program automatikusan javasolni fogja egy Python-támogatási bővítmény telepítését.

> **Megjegyzés**: Ha a VS Code javasolja a tároló újbóli megnyitását egy konténerben, utasítsd el a kérést, hogy a helyileg telepített Python-verziót használhasd.

### A Jupyter használata a böngészőben

A projekten a [Jupyter-környezet](https://jupyter.org?WT.mc_id=academic-105485-koreyst) használatával is dolgozhatsz közvetlenül a böngészőben. A klasszikus Jupyter és a [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) is kellemes fejlesztői környezetet biztosít olyan funkciókkal, mint az automatikus kiegészítés és a szintaxiskiemelés.

A Jupyter helyi indításához nyisd meg a terminált/parancssort, lépj a kurzus könyvtárába, és futtasd:

```bash
jupyter notebook
```

vagy

```bash
jupyterhub
```

Ez elindít egy Jupyter-példányt, és az eléréséhez szükséges URL megjelenik a parancssori ablakban.

Az URL megnyitása után látnod kell a kurzus vázlatát, és el kell tudnod navigálni bármely `*.ipynb` fájlhoz. Például: `08-building-search-applications/python/oai-solution.ipynb`.

### Futtatás konténerben

A számítógépen vagy Codespace-ben történő teljes beállítás alternatívája egy [konténer](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>)használata. A kurzus tárolójában található speciális `.devcontainer` mappa lehetővé teszi, hogy a VS Code konténerben állítsa be a projektet. A Codespaces-en kívül ehhez a Docker telepítése szükséges, és némi munkával is jár, ezért csak azoknak ajánljuk, akiknek van tapasztalatuk a konténerekkel.

A GitHub Codespaces használatakor az API-kulcsok biztonságban tartásának egyik legjobb módja a Codespace Secrets használata. További információkért kövesd a [Codespaces titkos adatainak kezeléséről szóló](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) útmutatót.


## Leckék és technikai követelmények

A kurzus generatív MI-fogalmakat ismertető „Learn” leckékből és gyakorlati kódpéldákat tartalmazó „Build” leckékből áll. A példák lehetőség szerint **Python** és **TypeScript** nyelven is elérhetők.

A programozási leckékhez az Azure OpenAI-t használjuk a Microsoft Foundryban. Szükséged lesz egy Azure-előfizetésre és egy API-kulcsra. A hozzáférés nyitott, külön jelentkezés nem szükséges, így [létrehozhatsz egy Microsoft Foundry-erőforrást és üzembe helyezhetsz egy modellt](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) a végpont és a kulcs beszerzéséhez.

Minden programozási lecke tartalmaz egy `README.md` fájlt is, amelyben futtatás nélkül megtekintheted a kódot és a kimeneteket.

## Az Azure OpenAI Service első használata

Ha most először használod az Azure OpenAI szolgáltatást, kövesd az útmutatót az alábbiakhoz: [Azure OpenAI Service-erőforrás létrehozása és üzembe helyezése.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Az OpenAI API első használata

Ha most először használod az OpenAI API-t, kövesd az útmutatót az alábbiakhoz: [az interfész létrehozása és használata.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Találkozz más tanulókkal

Hivatalos [AI Community Discord-szerverünkön](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) csatornákat hoztunk létre, ahol találkozhatsz más tanulókkal. Ez remek lehetőség arra, hogy kapcsolatba lépj hasonló gondolkodású vállalkozókkal, alkotókkal, diákokkal és bárkivel, aki fejlődni szeretne a generatív MI területén.

[![Csatlakozz a Discord-csatornához](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

A projektcsapat szintén jelen lesz ezen a Discord-szerveren, hogy segítsen a tanulóknak.

## Közreműködés

Ez a kurzus nyílt forráskódú kezdeményezés. Ha fejlesztési lehetőséget vagy problémát találsz, kérjük, hozz létre egy [pull requestet](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) vagy jelents be egy [GitHub issue-t](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

A projektcsapat minden hozzájárulást nyomon követ. A nyílt forráskódú projektekhez való hozzájárulás nagyszerű módja annak, hogy építsd a karrieredet a generatív MI területén.

A legtöbb hozzájáruláshoz el kell fogadnod egy közreműködői licencmegállapodást (CLA) amelyben kijelented, hogy jogosult vagy megadni és meg is adod nekünk a hozzájárulásod felhasználásához szükséges jogokat. Részletekért keresd fel a [CLA, Contributor License Agreement weboldalát](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Fontos: amikor szöveget fordítasz ebben a tárolóban, kérjük, ne használj gépi fordítást. A fordításokat a közösség segítségével ellenőrizzük, ezért csak olyan nyelvekre vállalj fordítást, amelyeket jól ismersz.

Amikor beküldesz egy pull requestet, egy CLA-bot automatikusan megállapítja, hogy szükséged van-e CLA-ra, és ennek megfelelően jelöli a PR-t (például címkével vagy megjegyzéssel). Egyszerűen kövesd a bot utasításait. Ezt a CLA-t használó összes tárolóban csak egyszer kell megtenned.

Ez a projekt elfogadta a [Microsoft nyílt forráskódú magatartási kódexét](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). További információkért olvasd el a magatartási kódex GYIK-ját, vagy keresd ezt a címet: [opencode e-mail-cím](mailto:opencode@microsoft.com) ha további kérdésed vagy észrevételed van.

## Kezdjünk hozzá

Most, hogy elvégezted a kurzushoz szükséges lépéseket, kezdjük egy [bevezetéssel a generatív MI és az LLM-ek világába](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->