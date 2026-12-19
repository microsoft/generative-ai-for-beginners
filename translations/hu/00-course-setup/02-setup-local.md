# Helyi beállítás 🖥️

**Használd ezt az útmutatót, ha inkább mindent a saját laptopodon futtatnál.**   
Két lehetőséged van: **(A) natív Python + virtuális környezet** vagy **(B) VS Code Dev Container Dockerrel**.  
Válaszd azt, amelyik egyszerűbbnek tűnik – mindkettő ugyanazokhoz a leckékhez vezet.

**A helyi kód és a helyi következtetés (inference) különböző.** Az alábbi lehetőségek telepítik a kurzus
eszközeit a gépedre; a felhőalapú példákhoz továbbra is szükség van a szolgáltatójukra. Az eszközön történő
következtetéshez használd a natív környezetet és a [Foundry Local diagnosztikát](../19-slm/README.md?WT.mc_id=academic-105485-koreyst#foundry-local-text-diagnostic).
A Codespaces nem tud hozzáférni a laptopod loopback-címéhez, a tároló
`localhost` cím pedig a tárolóra mutat, nem a gazdagépre.

## 1. Előfeltételek

| Eszköz               | Verzió / Megjegyzések                                                                      |
|--------------------|--------------------------------------------------------------------------------------|
| **Python**         | [Python 3.14.11](https://www.python.org/downloads/release/python-31411/) ajánlott; legalább Python 3.12 |
| **Node.js**        | [Node.js 22 LTS](https://nodejs.org/download/release/latest-v22.x/) a 6–9. és 11. leckében szereplő TypeScript-példákhoz |
| **Git**            | Legújabb (az Xcode része / Git for Windows / Linux csomagkezelője)                   |
| **VS Code**        | Nem kötelező, de ajánlott <https://code.visualstudio.com>                             |
| **Docker Desktop** | *Csak* a B lehetőséghez. Ingyenesen telepíthető: <https://docs.docker.com/desktop/>                |

> 💡 **Tipp** – Ellenőrizd az eszközöket egy terminálban:  
> `python --version`, `git --version`, `docker --version`, `code --version`  

A TypeScript-példák esetében ellenőrizd a `node --version` függőségek telepítése előtt. Minden példakönyvtárban futtasd a `npm ci`, `npm run build`parancsot, majd a `npm start`parancsot. Tartsd meg a mellékelt TypeScript 5 fordítót: a példák a `ts-node`eszközt használják, amelyhez olyan fordító-API szükséges, amelyet a TypeScript 7 nem biztosít.

A Python 3.14 hibajavításokat és biztonsági frissítéseket kap a Python-projekttől. A Python
3.12 és 3.13 továbbra is kap biztonsági frissítéseket, de új környezethez nem ezek az ajánlott
kiindulási verziók. Az értelmező kiválasztásakor nézd meg a [Python-verziók támogatási állapotát](https://devguide.python.org/versions/)
.

Az ajánlott verzióval kezdj, és ne feltételezd, hogy egy újabb Python-kiadáshoz
már minden leckéhez elérhető csomag. Különösen a 20. leckében használt FAISS-könyvtárhoz
olyan összeállítás szükséges, amely megfelel a Python-verziódnak és az operációs rendszerednek.

## 2. A lehetőség – natív Python (leggyorsabb)

### 1. lépés: klónozd ezt a tárolót

```bash
git clone https://github.com/<your-github>/generative-ai-for-beginners
cd generative-ai-for-beginners
```

### 2. lépés: hozz létre és aktiválj egy virtuális környezetet

Először futtasd a `python --version` parancsot, hogy ellenőrizd, melyik értelmezőt használja a terminálod.
Ha egy meglévő környezetet frissítesz, másold át a régi környezet helyett egy újba az újabb
Python-telepítést. A virtuális környezet
elkülöníti a kurzus csomagjait a többi projektétől.

```bash
python -m venv .venv          # make one
source .venv/bin/activate     # macOS / Linux
.\.venv\Scripts\activate      # Windows PowerShell
```

✅ A parancssori promptnak most ezzel kell kezdődnie: (.venv)— ez azt jelenti, hogy a környezeten belül vagy.

### 3. lépés: telepítsd a függőségeket

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Ha egy leckének saját `requirements.txt`fájlja van, hozz létre külön virtuális környezetet
ahhoz a leckéhez, és inkább azt a fájlt telepítsd. Így együtt maradnak az SDK-verziói;
például a 17. lecke külön rögzített Agent Framework-csomagkészletet használ.

Ugorj a 3. szakaszhoz, a következő témához: [API-kulcsok](#3-add-your-api-keys)

## 2. B lehetőség – VS Code Dev Container (Docker)

Ezt a tárolót és a kurzust egy olyan [fejlesztői tárolóval](https://containers.dev?WT.mc_id=academic-105485-koreyst) állítottuk be, amely tartalmazza az Universal lemezkép .NET-, Node.js- és Java-eszközeit, és a Python 3.14.11-et választja. A konfiguráció itt található: `.devcontainer/devcontainer.json`. Jegyzetfüzet megnyitásakor válaszd a **Python (GenAI course)** kernelt.

>**Miért ezt válaszd?**
>A Codespacesével azonos környezet; nincsenek eltérő függőségek.

### 0. lépés: telepítsd a kiegészítőket

Docker Desktop – ellenőrizd, hogy ```docker --version``` működik-e.
VS Code Remote – Containers bővítmény (Azonosító: ms-vscode-remote.remote-containers).

### 1. lépés: nyisd meg a tárolót a VS Code-ban

Fájl ▸ Mappa megnyitása… → generative-ai-for-beginners

A VS Code észleli a .devcontainer mappát,/ és megjelenít egy párbeszédpanelt.

### 2. lépés: nyisd meg újra a tárolóban

Kattints az „Újranyitás a tárolóban” lehetőségre. Az első összeállítás több percig is eltarthat, amíg települ a Python és a kurzus csomagjai.
Amikor megjelenik a terminálprompt, már a tárolón belül vagy.

## 2. C lehetőség – Miniconda

[A Miniconda](https://conda.io/en/latest/miniconda.html?WT.mc_id=academic-105485-koreyst) egy könnyű telepítő a [Conda](https://docs.conda.io/en/latest?WT.mc_id=academic-105485-koreyst)és a Python, valamint néhány csomag telepítéséhez.
Maga a Conda egy csomagkezelő, amely megkönnyíti a különböző Python- [**virtuális környezetek**](https://docs.python.org/3/tutorial/venv.html?WT.mc_id=academic-105485-koreyst) és csomagok beállítását, illetve az ezek közötti váltást. Olyan csomagok telepítésénél is hasznos, amelyek nem érhetők el a `pip`.

### 0. lépés: telepítsd a Minicondát

Kövesd a [MiniConda telepítési útmutatót](https://docs.anaconda.com/free/miniconda/#quick-command-line-install?WT.mc_id=academic-105485-koreyst) a beállításhoz.

```bash
conda --version
```

### 1. lépés: hozz létre egy virtuális környezetet

Használd a tároló gyökérkönyvtárában található `.devcontainer/environment.yml` fájlt.

### 2. lépés: töltsd fel a környezetfájlt

A fájl a Conda `defaults`
csatornáján elérhető legújabb Python 3.14-es javítókiadást választja. A Conda-csomagok később jelenhetnek meg, mint a Python.org kiadásai; használd az A lehetőséget,
ha azonnal a pontos Python 3.14.11-es értelmezőre van szükséged.

```yml
name: dev
channels:
 - defaults
dependencies:
- python=3.14
- pip
```

### 3. lépés: hozd létre a Conda-környezetet

Futtasd az alábbi parancsokat a parancssorban,/a terminálban

```bash 
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
python -m pip install -r requirements.txt
python -m pip check
```

Ha problémába ütközöl, olvasd el a [Conda-környezetek útmutatóját](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html?WT.mc_id=academic-105485-koreyst) .

## 2. D lehetőség – klasszikus Jupyter / Jupyter Lab (a böngésződben)

> **Kinek szól ez??**  
> Bárkinek, aki szereti a klasszikus Jupyter felületet, vagy VS Code nélkül szeretné futtatni a jegyzetfüzeteket.  

### 1. lépés: ellenőrizd, hogy telepítve van-e a Jupyter

A Jupyter helyi indításához nyisd meg a/parancssort, navigálj a kurzus könyvtárába, majd futtasd a következőt:

```bash
jupyter notebook
```

vagy

```bash
jupyterhub
```

Ez elindít egy Jupyter-példányt, és a hozzáféréshez szükséges URL megjelenik a parancssori ablakban.

Az URL megnyitása után meg kell jelennie a kurzus vázlatának, és bármelyik `*.ipynb` fájlhoz odanavigálhatsz. Például: `08-building-search-applications/python/oai-solution.ipynb`.

## 3. API-kulcsok hozzáadása

Bármilyen alkalmazás készítésekor fontos az API-kulcsok biztonságos tárolása. Azt javasoljuk, hogy ne tárolj API-kulcsokat közvetlenül a kódban. Ha ezeket az adatokat nyilvános tárolóba commitolod, biztonsági problémákhoz, sőt akár nem kívánt költségekhez is vezethet, ha rosszindulatú szereplő használja fel őket.
Íme egy lépésről lépésre követhető útmutató egy `.env` fájl létrehozásához Pythonhoz és a Microsoft Foundry Models hitelesítő adatainak hozzáadásához:

> **Megjegyzés:** Ez a szakasz kulcsalapú [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) példákat állít be. Ha az erőforrásodnál le vannak tiltva az API-kulcsok, ne engedélyezd őket csak a kurzus kedvéért: használd a [6. lecke kulcs nélküli beállítását](./03-providers.md?WT.mc_id=academic-105485-koreyst#lesson-06-keyless-text-generation) vagy a [17. leckét](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst). A Foundry Localhoz nem kell felhőkulcs, de a modell/futtatókörnyezetének első letöltéséhez hálózati kapcsolat szükséges, az előzetes verzió támogatási időtartama pedig még nem igazolt.

1. **Navigálj a projekt könyvtárába**: Nyisd meg a terminált vagy a parancssort, és navigálj a projekt gyökérkönyvtárába, ahol létre szeretnéd hozni a `.env` fájlt.

   ```bash
   cd path/to/your/project
   ```

2. **Hozd létre a `.env` fájlt**: A kívánt szövegszerkesztővel hozz létre egy új, következő nevű fájlt: `.env`. Ha parancssort használsz, futtathatod a `touch` (parancsot Unix-alapú rendszereken,) vagy a `echo` (parancsot Windowson.):

   Unix-alapú rendszerek:

   ```bash
   touch .env
   ```

   Windows:

   ```cmd
   echo . > .env
   ```

3. **Szerkeszd a `.env` fájlt**: Nyisd meg a `.env` fájlt egy szövegszerkesztőben (például VS Code-ban, Notepad++-ban vagy bármely más szerkesztőben). Add hozzá a következő sorokat a fájlhoz, és cseréld le a helyőrzőket a Microsoft Foundry-projekted tényleges végpontjára és API-kulcsára:

   ```env
   AZURE_INFERENCE_ENDPOINT=https://<resource-name>.services.ai.azure.com
   AZURE_INFERENCE_CREDENTIAL=your_foundry_api_key_here
   ```

4. **Mentsd a fájlt**: Mentsd a módosításokat, majd zárd be a szövegszerkesztőt.

5. **Telepítsd a `python-dotenv`**: Ha még nem tetted meg, telepítened kell a `python-dotenv` csomagot, amellyel a környezeti változókat betöltheted a `.env` fájlból a Python-alkalmazásodba. A következő paranccsal telepítheted: `pip`:

   ```bash
   pip install python-dotenv
   ```

6. **Környezeti változók betöltése a Python-szkriptbe**: A Python-szkriptedben használd a `python-dotenv` csomagot a környezeti változók `.env` fájlból való betöltéséhez:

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

Ennyi az egész!! Sikeresen létrehoztad a `.env` fájlt, hozzáadtad a Microsoft Foundry Models hitelesítő adatait, és betöltötted őket a Python-alkalmazásodba.

🔐 Soha ne commitold a .env fájlt – már szerepel a .gitignore fájlban.
A teljes szolgáltatói útmutató itt található: [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst).

## 4. Mi következik?

| Ezt szeretném…          | Ugrás ide…                                                                  |
|---------------------|-------------------------------------------------------------------------|
| Az 1. lecke elkezdése      | [`01-introduction-to-genai`](../01-introduction-to-genai/README.md?WT.mc_id=academic-105485-koreyst)     |
| LLM-szolgáltató beállítása | [`providers.md`](./03-providers.md?WT.mc_id=academic-105485-koreyst)                                       |
| Találkozni más tanulókkal | [Csatlakozás a Discordhoz](https://aka.ms/genai-discord?WT.mc_id=academic-105485-koreyst)   |

## 5. Hibaelhárítás

| Tünet                                   | Megoldás                                                             |
|-------------------------------------------|-----------------------------------------------------------------|
| `python not found`                        | Add hozzá a Pythont a PATH-hoz, vagy telepítés után nyisd meg újra a terminált            |
| `pip` nem sikerül wheel-csomagokat készíteni (Windows)       | `pip install --upgrade pip setuptools wheel` majd próbáld újra.        |
| `ModuleNotFoundError: dotenv`             | Futtasd a `pip install -r requirements.txt` (környezet nem volt telepítve).   |
| A Docker összeállítása nem sikerül *Nincs több szabad hely*        | Docker Desktop ▸ *Beállítások* ▸ *Erőforrások* → növeld a lemez méretét. |
| A VS Code folyamatosan az újranyitást kéri         | Lehet, hogy mindkét lehetőséget aktívra állítottad; válassz egyet: (venv **vagy** tároló)|
| OpenAI 401-es / 429-es hibák                   | Ellenőrizd a `OPENAI_API_KEY` értéket és a / kérések sebességkorlátait.             |
| A Conda nem találja a kért Python-verziót    | Ellenőrizd a kiválasztott csatornán elérhető verziókat, vagy használd az A lehetőséget a Python.org-os kiadáshoz. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->