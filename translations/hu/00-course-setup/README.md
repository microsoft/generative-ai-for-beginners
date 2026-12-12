# A kurzus használatának megkezdése

Nagyon örülünk, hogy elkezded ezt a kurzust, és kíváncsian várjuk, milyen ötleteket ad majd a Generatív MI-vel való alkotáshoz!

A sikered érdekében ezen az oldalon ismertetjük a beállítás lépéseit, a technikai követelményeket, valamint azt, hol kérhetsz segítséget, ha szükséged van rá.

## Beállítási lépések

A kurzus elkezdéséhez hajtsd végre az alábbi lépéseket.

### 1. Forkold ezt a repót

[Forkold ezt a teljes repót](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) a saját GitHub-fiókodba, hogy módosíthasd a kódot és teljesíthesd a kihívásokat. Emellett [csillagozhatod (🌟) ezt a repót](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) is, hogy könnyebben megtaláld ezt és a kapcsolódó repókat.

### 2. Hozz létre egy Codespace-et

A kód futtatásakor felmerülő függőségi problémák elkerülése érdekében azt javasoljuk, hogy a kurzust [GitHub Codespaces](https://github.com/features/codespaces?WT.mc_id=academic-105485-koreyst).

A forkodban: **Code –> Codespaces –> New on main**

![Párbeszédablak, amelyen egy Codespace létrehozására szolgáló gombok láthatók](../../../translated_images/hu/who-will-pay.4c0609b1c7780f44.webp?WT.mc_id=academic-105485-koreyst)

#### 2.1 Titok hozzáadása az OpenAI-példákhoz

1. ⚙️ Fogaskerék ikon –> Command Palette –> Codespaces: Manage user secret –> Add a new secret.
2. Név OPENAI_API_KEY, illeszd be a kulcsodat, majd kattints a Save gombra.

A [17. leckénél](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst)hagyd ki ezt az API-kulcsos lépést. A Python- és .NET-példái Microsoft Entra ID-bejelentkezést használnak egy Foundry-projekttel. Kövesd a lecke saját függőségi és környezeti beállítási útmutatóját, beleértve a Python 3.12+-t is (a 3.14.11 ajánlott) vagy a .NET 8 SDK-t vagy újabb verzióját.

### 3. Mi következik?

| Ezt szeretném…          | Ugrás ide…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Az 1. lecke elkezdése      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| Offline munka        | [`setup-local.md`](./02-setup-local.md?WT.mc_id=academic-105485-koreyst)                                   |
| LLM-szolgáltató beállítása | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                        |
| Ismerkedés más tanulókkal | [Csatlakozás a Discord-szerverünkhöz](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## Hibaelhárítás


| Tünet                                   | Megoldás                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| A konténer összeállítása elakadt > 10 perc            | **Codespaces ➜ „Rebuild Container””**                            |
| `python: command not found`               | A terminál nem csatlakozott; kattints a **+** ➜ *bash*                    |
| `401 Unauthorized` OpenAI-tól származó            | Hibás / lejárt `OPENAI_API_KEY`                                |
| A VS Code-ban ez látható: „Dev container mounting…”   | Frissítsd a böngészőlapot — a Codespaces néha megszakítja a kapcsolatot   |
| Hiányzik a notebook-kernel                   | Notebook menü ➜ **Kernel ▸ Select Kernel ▸ Python 3**           |

   Unix-alapú rendszerek:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Szerkeszd a `.env` fájlt**: Nyisd meg a `.env` fájlt egy szövegszerkesztőben (például a VS Code-ban, a Notepad++-ban vagy bármely más szerkesztőben). Add hozzá a következő sorokat a fájlhoz, és cseréld le a helyőrzőket a Microsoft Foundry Models tényleges végpontjára és kulcsára (lásd [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst) az útmutatót ezek megszerzéséhez):

   > **Megjegyzés:** Használd a [Microsoft Foundry Models szolgáltatást](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) hosztolt modellekhez. [A 17. lecke](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst) modell-API-kulcsok helyett Microsoft Entra ID-t használ; kövesd a lecke saját beállítási útmutatóját.

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **A fájl mentése**: Mentsd a módosításokat, és zárd be a szövegszerkesztőt.

5. **Telepítsd `python-dotenv`**: Ha még nem tetted meg, telepítened kell a `python-dotenv` csomagot, hogy a környezeti változókat betölthesd a `.env` fájlból a Python-alkalmazásodba. A következő paranccsal telepítheted: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Környezeti változók betöltése a Python-szkriptbe**: A Python-szkriptedben használd a `python-dotenv` csomagot a környezeti változók betöltéséhez a `.env` fájlból:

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

Ennyi az egész! Sikeresen létrehoztál egy `.env` fájlt, hozzáadtad a Microsoft Foundry Models hitelesítő adatait, és betöltötted őket a Python-alkalmazásodba.

## Futtatás helyben, a számítógépeden

A Python-példák helyi futtatásához [telepítsd a Python 3.14.11-et](https://www.python.org/downloads/release/python-31411/) és kövesd a [helyi beállítási útmutatót](./02-setup-local.md?WT.mc_id=academic-105485-koreyst). A kurzushoz legalább Python 3.12 szükséges. A 17. leckének saját függőségei vannak; a .NET-es változathoz .NET 8 SDK vagy újabb verzió szükséges.

A repó használatához először klónoznod kell:

```shell
git clone https://github.com/microsoft/generative-ai-for-beginners
cd generative-ai-for-beginners
```

Miután mindent letöltöttél, elkezdheted!

## Választható lépések

### A Miniconda telepítése

[A Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) egy könnyű telepítő, amellyel telepíthető a [Conda,](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)a Python, valamint néhány csomag.
Maga a Conda egy csomagkezelő, amely megkönnyíti a különböző Python- [**virtuális környezetek**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) és csomagok beállítását, valamint a közöttük való váltást. Olyan csomagok telepítésére is alkalmas, amelyek nem érhetők el a `pip`.

Kövesd a [Miniconda telepítési útmutatóját](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) a beállításhoz.

A Miniconda telepítése után klónoznod kell a [repót,](https://github.com/microsoft/generative-ai-for-beginners/fork?WT.mc_id=academic-105485-koreyst) (ha még nem tetted meg.)

Használd a mellékelt `.devcontainer/environment.yml` fájlt. Ez kiválasztja a Conda
csatornáján elérhető legfrissebb Python `defaults` 3.14-es javítóverziót:

```yml
name: dev
channels:
  - defaults
dependencies:
  - python=3.14
  - pip
```

A Conda kiadásai lemaradhatnak a Python.org-tól. Ha pontosan a Python 3.14.11-es kiadást szeretnéd használni,
kövesd a natív Pythonra vonatkozó lehetőséget a [helyi beállítási útmutatóban.](./02-setup-local.md?WT.mc_id=academic-105485-koreyst).
Ha egy leckének saját követelményfájlja van, hozz létre külön környezetet, és
az SDK-készletek összekeverése helyett az abban megadott követelményeket telepítsd.

Ezután létrehozhatod a Conda-környezetedet az alábbi parancsok futtatásával a parancssori/terminálban.

```bash
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Ha problémába ütközöl, olvasd el a [Conda-környezetek útmutatóját,](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) amely segítséget nyújt a megoldásban.

### A Visual Studio Code használata a Python-támogató bővítménnyel

A kurzushoz a [Visual Studio Code ((VS Code))](https://code.visualstudio.com/?WT.mc_id=academic-105485-koreyst) szerkesztő használatát javasoljuk, a [Python-támogató bővítménnyel](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) kiegészítve. Ez azonban csak ajánlás, nem kötelező követelmény.

> **Megjegyzés**: Ha a kurzus repóját a VS Code-ban nyitod meg, lehetőséged van arra, hogy a projektet egy konténerben állítsd be. Erre a [speciális `.devcontainer`](https://code.visualstudio.com/docs/devcontainers/containers?itemName=ms-python.python&WT.mc_id=academic-105485-koreyst) könyvtár miatt van lehetőség, amely a kurzus repójában található. Erről később bővebben.

> **Megjegyzés**: Miután klónozod és megnyitod a könyvtárat a VS Code-ban, a program automatikusan felajánlja egy Python-támogató bővítmény telepítését.

> **Megjegyzés**: Ha a VS Code azt javasolja, hogy nyisd meg újra a repót egy konténerben, utasítsd el a kérést, hogy a helyben telepített Python-verziót használhasd.

### Jupyter használata a böngészőben

A projekten a [Jupyter-környezet](https://jupyter.org?WT.mc_id=academic-105485-koreyst) segítségével közvetlenül a böngésződben is dolgozhatsz. A klasszikus Jupyter és a [Jupyter Hub](https://jupyter.org/hub?WT.mc_id=academic-105485-koreyst) egyaránt kényelmes fejlesztői környezetet nyújt olyan funkciókkal, mint az automatikus kiegészítés, a kódkiemelés stb.

A Jupyter helyi indításához nyisd meg a terminált/(parancssort), lépj a kurzus könyvtárába, majd futtasd a következőt:

```bash
jupyter notebook
```

vagy

```bash
jupyterhub
```

Ezzel elindul egy Jupyter-példány, az eléréséhez szükséges URL pedig megjelenik a parancssori ablakban.

Az URL megnyitása után megjelenik a kurzus vázlata, és bármelyik `*.ipynb` fájlhoz odanavigálhatsz. Például: `08-building-search-applications/python/oai-solution.ipynb`.

### Futtatás konténerben

Ahelyett, hogy mindent beállítanál a számítógépeden vagy a Codespace-ben, használhatsz [konténert](../../../00-course-setup/<https:/en.wikipedia.org/wiki/Containerization_(computing)?WT.mc_id=academic-105485-koreyst>). A speciális `.devcontainer` mappa lehetővé teszi, hogy a VS Code konténerben állítsa be a projektet. A Codespaces szolgáltatáson kívül ehhez telepíteni kell a Dockert, és őszintén szólva némi munkával jár, ezért ezt csak azoknak ajánljuk, akiknek van tapasztalatuk a konténerekkel.

A GitHub Codespaces használatakor az API-kulcsok biztonságos tárolásának egyik legjobb módja a Codespace Secrets használata. További információért olvasd el a [Codespaces-titkok kezeléséről szóló](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-secrets-for-your-codespaces?WT.mc_id=academic-105485-koreyst) útmutatót.


## Leckék és technikai követelmények

A kurzus „Learn” leckéi a Generatív MI fogalmait magyarázzák el, a „Build” leckék pedig gyakorlati kódpéldákat tartalmaznak **Pythonban** és **TypeScriptben,** ahol ez lehetséges.

A kódolási leckékhez Azure OpenAI-t használunk a Microsoft Foundryban. Szükséged lesz egy Azure-előfizetésre és egy API-kulcsra. A hozzáférés nyitott — nem szükséges kérelmet benyújtani —, így [létrehozhatsz egy Microsoft Foundry-erőforrást, és telepíthetsz egy modellt,](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst) hogy megszerezd a végpontot és a kulcsot.

Minden kódolási leckéhez tartozik egy `README.md` fájl is, amelyben futtatás nélkül megtekintheted a kódot és a kimeneteket.

## Az Azure OpenAI szolgáltatás első használata

Ha most dolgozol először az Azure OpenAI szolgáltatással, olvasd el ezt az útmutatót arról, hogyan [hozhatsz létre és telepíthetsz egy Azure OpenAI szolgáltatási erőforrást.](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal&WT.mc_id=academic-105485-koreyst)

## Az OpenAI API első használata

Ha most használod először az OpenAI API-t, olvasd el az útmutatót arról, hogyan [hozhatod létre és használhatod az interfészt.](https://platform.openai.com/docs/quickstart?context=pythont&WT.mc_id=academic-105485-koreyst)

## Ismerkedés más tanulókkal

Hivatalos [AI Community Discord-szerverünkön](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst) csatornákat hoztunk létre, ahol megismerkedhetsz más tanulókkal. Ez remek lehetőség arra, hogy kapcsolatokat építs hasonló gondolkodású vállalkozókkal, alkotókkal, diákokkal és mindazokkal, akik szeretnének magasabb szintre lépni a Generatív MI területén.

[![Csatlakozás a Discord-csatornához](https://dcbadge.limes.pink/api/server/ByRwuEEgH4)](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)

A projektcsapat is jelen lesz ezen a Discord-szerveren, hogy segítsen a tanulóknak.

## Közreműködés

Ez a kurzus nyílt forráskódú kezdeményezés. Ha fejlesztendő területet vagy problémát találsz, hozz létre egy [pull requestet](https://github.com/microsoft/generative-ai-for-beginners/pulls?WT.mc_id=academic-105485-koreyst) vagy jelents be egy [GitHub-problémát](https://github.com/microsoft/generative-ai-for-beginners/issues?WT.mc_id=academic-105485-koreyst).

A projektcsapat nyomon követi az összes közreműködést. A nyílt forráskódú projektekben való közreműködés nagyszerű lehetőség arra, hogy építsd a karrieredet a Generatív MI területén.

A legtöbb közreműködéshez el kell fogadnod egy közreműködői licencszerződést ((CLA),) amelyben kijelented, hogy jogosult vagy átadni nekünk a közreműködésed felhasználásához szükséges jogokat, és ezt meg is teszed. Részletekért látogasd meg a [CLA, Contributor License Agreement weboldalát.](https://cla.microsoft.com?WT.mc_id=academic-105485-koreyst).

Fontos: a repó szövegének fordításakor ne használj gépi fordítást. A fordításokat a közösség ellenőrzi, ezért csak olyan nyelven vállalj fordítást, amelyet jól ismersz.

Pull request beküldésekor egy CLA-bot automatikusan megállapítja, hogy alá kell-e írnod egy CLA-t, és ennek megfelelően jelöli meg a PR-t ((például címkével vagy megjegyzéssel).)Egyszerűen kövesd a bot utasításait. Ezt csak egyszer kell megtenned az összes olyan repó esetében, amely a CLA-nkat használja.

A projekt elfogadta a [Microsoft nyílt forráskódú magatartási kódexét](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst). További információért olvasd el a Magatartási kódex GYIK-jét, vagy vedd fel a kapcsolatot a következővel: [e-mail az opencode címére](mailto:opencode@microsoft.com) további kérdések vagy megjegyzések esetén.

## Kezdjük el

Most, hogy elvégezted a kurzushoz szükséges lépéseket, kezdjük el a tanulást egy [bevezetővel a Generatív MI és az LLM-ek világába.](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->