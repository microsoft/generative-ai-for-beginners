# Közreműködés

A projekt örömmel fogadja a közreműködéseket és javaslatokat. A legtöbb közreműködéshez szükséges, hogy
elfogadja a közreműködői licencszerződést (CLA) amelyben kijelenti, hogy jogosult erre,
és ténylegesen meg is adja nekünk a közreműködése felhasználásához szükséges jogokat. Részletekért látogasson el ide
<https://cla.microsoft.com>.

> Fontos: a tárolóban található szövegek fordításakor ügyeljen arra, hogy ne használjon gépi fordítást. A fordításokat a közösség ellenőrzi, ezért csak olyan nyelvekre vállaljon fordítást, amelyeket jól ismer.

Pull request beküldésekor egy CLA-bot automatikusan megállapítja, hogy szükséges-e
CLA-t benyújtania, és ennek megfelelően jelöli meg a PR-t (például címkével vagy megjegyzéssel). Egyszerűen kövesse a
bot utasításait. Ezt csak egyszer kell megtennie az összes olyan tároló esetében, amely a CLA-nkat használja.

## Magatartási kódex

A projekt elfogadta a [Microsoft nyílt forráskódú magatartási kódexét](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
További információért olvassa el a [Magatartási kódex GYIK-jét](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) vagy lépjen kapcsolatba a következő címen: [opencode@microsoft.com](mailto:opencode@microsoft.com) ha további kérdése vagy megjegyzése van.

## Kérdése vagy problémája van?

Általános támogatási kérdésekkel ne nyisson GitHub-problát, mivel a GitHub-listát funkciókérésre és hibajelentésre kell használni. Így könnyebben nyomon követhetjük a kóddal kapcsolatos tényleges problémákat vagy hibákat, és elkülönítve tarthatjuk az általános beszélgetéseket a kóddal kapcsolatosaktól.

## Elírások, problémák, hibák és közreműködések

Amikor módosításokat küld be a Generative AI for Beginners tárolóhoz, kérjük, tartsa be az alábbi ajánlásokat.

* Módosítások előtt mindig készítsen elágazást a tárolóról a saját fiókjába
* Ne vonjon össze több módosítást egyetlen pull requestbe. Például a hibajavításokat és a dokumentáció frissítéseit külön PR-ekben küldje be
* Ha a pull requestben egyesítési ütközések jelennek meg, a módosítások előtt frissítse a helyi main ágat úgy, hogy az tükrözze a fő tároló main ágának állapotát
* Fordítás beküldésekor egyetlen PR-ben küldje be az összes lefordított fájlt, mivel részleges fordításokat nem fogadunk el
* Elírás vagy dokumentációs hiba javításakor szükség esetén több módosítást is összevonhat egyetlen PR-be

## Szerkesztési kör és harmadik féltől származó termékek

Ez a tananyag a Microsoft-technológiákra és a gyártófüggetlen nyílt szabványokra összpontosít. A közreműködéseknek egyértelmű oktatási célt kell szolgálniuk, és nem irányulhatnak elsősorban harmadik féltől származó kereskedelmi termék, üzemeltetett szolgáltatás, modellútválasztó, SDK, MCP-kiszolgáló vagy más, adott gyártóhoz kötődő ajánlat bemutatására vagy népszerűsítésére.

Nyílt forráskódú szoftverekre és harmadik féltől származó függőségekre akkor lehet hivatkozni, ha azok egy nyílt szabvány vagy együttműködési helyzet bemutatásához szükségesek, semleges módon vannak ismertetve, és nem egy gyártó terméke vagy üzemeltetett végpontja áll a középpontban. Ha a javasolt közreműködés egy adott gyártó termékét vagy szolgáltatását tartalmazza, nyisson egy issue-t, és kérje a karbantartók jóváhagyását a pull request beküldése előtt.

A közreműködőknek fel kell tüntetniük minden olyan munkaviszonyt, tulajdonosi érdekeltséget, szponzorációt vagy egyéb kapcsolatot, amely a közreműködésükben említett termékhez vagy szolgáltatáshoz köti őket. Ne tegyen nem igazolt állításokat az árról, a teljesítményről, a biztonságról, az adatvédelemről vagy az összehasonlításokról. A futtatható példák alapértelmezés szerint nem továbbíthatják a tanulók adatait, és nem hajthatnak végre nyilvános műveleteket külső, harmadik féltől származó szolgáltatáson keresztül.

## Általános útmutató az íráshoz

- Ügyeljen arra, hogy minden URL-t szögletes zárójelbe, majd közvetlenül utána zárójelbe tegyen, fölösleges szóközök nélkül, sem a jelölések között, sem azokon belül `[]()`.
- Ügyeljen arra, hogy minden relatív hivatkozás (azaz a tároló más fájljaira és mappáira mutató hivatkozás) a következővel kezdődjön: `./` az aktuális munkakönyvtárban található fájlra vagy mappára hivatkozó, illetve `../` a szülő munkakönyvtárban található fájlra vagy mappára hivatkozó jelölés.
- Ügyeljen arra, hogy minden relatív hivatkozás (azaz a tároló más fájljaira és mappáira mutató hivatkozás) tartalmazzon követési azonosítót (azaz `?` vagy `&` majd `wt.mc_id=` vagy `WT.mc_id=`) a végén. A létrehozott `translations/` könyvtárra mutató hivatkozások mentesülnek a követési azonosító használata alól, de továbbra is létező fájlokra kell mutatniuk.
- Ügyeljen arra, hogy az alábbi tartományokból származó URL-ek _github.com, microsoft.com, visualstudio.com, aka.ms és azure.com_ tartalmazzanak követési azonosítót (azaz `?` vagy `&` majd `wt.mc_id=` vagy `WT.mc_id=`) a végén.
- Ügyeljen arra, hogy hivatkozásai ne tartalmazzanak országspecifikus területi beállítást (azaz `/en-us/` vagy `/en/`).
- Ügyeljen arra, hogy minden kép a következő `./images` mappában legyen.
- Ügyeljen arra, hogy a képek leíró neve angol karaktereket, számokat és kötőjeleket tartalmazzon.

## GitHub-munkafolyamatok

A PDF-exportálás beállításáról és a TypeScript-függőségek karbantartásáról lásd:
[Tárolóeszközök](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Pull request beküldésekor négy különböző munkafolyamat indul el az előző szabályok ellenőrzésére.
A munkafolyamat-ellenőrzések sikeres teljesítéséhez egyszerűen kövesse az itt felsorolt utasításokat.

- [Sérült relatív útvonalak ellenőrzése](#check-broken-relative-paths)
- [Az útvonalak követésének ellenőrzése](#check-paths-have-tracking)
- [Az URL-ek követésének ellenőrzése](#check-urls-have-tracking)
- [Az URL-ek területi beállításának ellenőrzése](#check-urls-dont-have-locale)

### Sérült relatív útvonalak ellenőrzése

Ez a munkafolyamat ellenőrzi, hogy a fájlokban szereplő relatív útvonalak működnek-e.
Ez a tároló a GitHub Pages szolgáltatásban van közzétéve, ezért a hivatkozások összeállításakor különösen ügyeljen arra, hogy ne irányítsa a felhasználókat rossz helyre.

A hivatkozások megfelelő működésének ellenőrzéséhez használja a VS Code-ot.

Például, ha az egérmutatót a fájlokban lévő valamelyik hivatkozás fölé viszi, megjelenik egy felszólítás, amely szerint a hivatkozás megnyitásához nyomja le a következő billentyűt: **ctrl + kattintás**

![Képernyőkép a VS Code hivatkozásmegnyitási funkciójáról](../../translated_images/hu/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Ha rákattint egy hivatkozásra, és az helyben nem működik, akkor biztosan elindítja a munkafolyamatot, és a GitHubon sem fog működni.

A probléma megoldásához próbálja meg a hivatkozást a VS Code segítségével beírni.

Amikor beírja a következőt: `./` vagy `../` a VS Code a beírt szövegnek megfelelően felkínálja a választható lehetőségeket.

![Képernyőkép arról, hogyan választ ki a VS Code relatív útvonalat](../../translated_images/hu/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

A kívánt fájlra vagy mappára kattintva kövesse az útvonalat; így biztos lehet benne, hogy az útvonal nem hibás.

A helyes relatív útvonal megadása után mentse és küldje fel a módosításokat; a munkafolyamat ismét elindul, és ellenőrzi a módosításokat.
Ha sikeres az ellenőrzés, készen is van.

### Az útvonalak követésének ellenőrzése

Ez a munkafolyamat ellenőrzi, hogy a relatív útvonalak tartalmaznak-e követési azonosítót, kivéve a létrehozott `translations/` könyvtárra mutató hivatkozásokat. A sérült útvonalakat ellenőrző munkafolyamat a fordítási célútvonalakat is ellenőrzi.
Ez a tároló a GitHub Pages szolgáltatásban van közzétéve, ezért nyomon kell követnünk a különböző fájlok és mappák közötti mozgást.

Annak ellenőrzéséhez, hogy a relatív útvonalak tartalmaznak-e követési azonosítót, keresse a következő szöveget `?wt.mc_id=` az útvonal végén.
Ha hozzáfűzi a relatív útvonalakhoz, sikeresen teljesíti ezt az ellenőrzést.

Ha nem, a következő hibaüzenet jelenhet meg.

![Képernyőkép a GitHub ellenőrzési megjegyzéséről, amely jelzi, hogy az útvonalakból hiányzik a követési azonosító](../../translated_images/hu/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

A probléma megoldásához nyissa meg a munkafolyamat által megjelölt fájlútvonalat, és fűzze hozzá a követési azonosítót a relatív útvonalak végéhez.

A követési azonosító hozzáadása után mentse és küldje fel a módosításokat; a munkafolyamat ismét elindul, és ellenőrzi a módosításokat.
Ha sikeres az ellenőrzés, készen is van.

### Az URL-ek követésének ellenőrzése

Ez a munkafolyamat ellenőrzi, hogy minden webes URL tartalmaz-e követési adatokat.
Ez a tároló mindenki számára elérhető, ezért nyomon kell követnie a hozzáféréseket, hogy megtudja, honnan érkezik a forgalom.

Annak ellenőrzéséhez, hogy az URL-ek tartalmaznak-e követési adatokat, keresse a következő szöveget `?wt.mc_id=` az URL végén.
Ha hozzáfűzi az URL-ekhez, sikeresen teljesíti ezt az ellenőrzést.

Ha nem, a következő hibaüzenet jelenhet meg.

![Képernyőkép a GitHub ellenőrzési megjegyzéséről, amely jelzi, hogy az URL-ekből hiányzik a követési azonosító](../../translated_images/hu/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

A probléma megoldásához nyissa meg a munkafolyamat által megjelölt fájlútvonalat, és fűzze hozzá a követési azonosítót az URL-ek végéhez.

A követési azonosító hozzáadása után mentse és küldje fel a módosításokat; a munkafolyamat ismét elindul, és ellenőrzi a módosításokat.
Ha sikeres az ellenőrzés, készen is van.

### Az URL-ek területi beállításának ellenőrzése

Ez a munkafolyamat ellenőrzi, hogy egyik webes URL sem tartalmaz-e országspecifikus területi beállítást.
Ez a tároló a világ minden tájáról elérhető, ezért ügyeljen arra, hogy az URL-ek ne tartalmazzák az Ön országának területi beállítását.

Annak ellenőrzéséhez, hogy az URL-ek nem tartalmaznak-e országspecifikus területi beállítást, keresse a következő szöveget `/en-us/` vagy `/en/` vagy bármely más nyelv területi beállítását az URL-ben.
Ha ezek nem szerepelnek az URL-ekben, sikeresen teljesíti ezt az ellenőrzést.

Ha igen, a következő hibaüzenet jelenhet meg.

![Képernyőkép a GitHub megjegyzéséről, amely jelzi az URL-ekhez hozzáadott országspecifikus területi beállítást](../../translated_images/hu/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

A probléma megoldásához nyissa meg a munkafolyamat által megjelölt fájlútvonalat, és távolítsa el az országspecifikus területi beállítást az URL-ekből.

Az országspecifikus területi beállítás eltávolítása után mentse és küldje fel a módosításokat; a munkafolyamat ismét elindul, és ellenőrzi a módosításokat.
Ha sikeres az ellenőrzés, készen is van.

Gratulálunk! A lehető leghamarabb visszajelzést adunk a közreműködéséről.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->