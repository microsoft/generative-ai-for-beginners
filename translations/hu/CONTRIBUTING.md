# Közreműködés

A legtöbb közreműködéshez Önnek el kell
fogadnia a közreműködői licencszerződést (CLA) , amelyben kijelenti, hogy jogosult
és ténylegesen meg is adja nekünk a jogot arra, hogy felhasználjuk a hozzájárulását. További részletekért látogasson el ide:
<https://cla.microsoft.com>.

> Fontos: amikor ebben a repóban szöveget fordít, kérjük, ne használjon gépi fordítást. A fordításokat a közösség ellenőrzi, ezért csak olyan nyelvre vállaljon fordítást, amelyet jól ismer.

Amikor pull requestet nyújt be, egy CLA-bot automatikusan megállapítja, hogy szüksége van-e
CLA benyújtására, és ennek megfelelően jelöli meg a PR-t (például címkével vagy megjegyzéssel). Egyszerűen kövesse a
bot utasításait. Ezt csak egyszer kell megtennie az összes olyan repó esetében, amely a CLA-nkat használja.

## Magatartási kódex

Ez a projekt elfogadta a [Microsoft nyílt forráskódú magatartási kódexét](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
További információért olvassa el a [Magatartási kódex GYIK-jét](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) vagy írjon a következő címre: [opencode@microsoft.com](mailto:opencode@microsoft.com) ha további kérdése vagy megjegyzése van.

## Kérdése vagy problémája van?

Kérjük, ne nyisson GitHub-issue-t általános támogatási kérdésekkel, mivel a GitHub-issue-kat funkciókérésekre és hibajelentésekre kell használni. Így könnyebben nyomon követhetjük a tényleges kódhibákat és problémákat, és elkülöníthetjük az általános beszélgetéseket a kóddal kapcsolatosaktól.

## Elírások, problémák, hibák és közreműködés

Amikor bármilyen módosítást nyújt be a Generative AI for Beginners repóhoz, kérjük, kövesse az alábbi ajánlásokat.

* A módosítások elvégzése előtt mindig forkold a repót a saját fiókodba
* Ne vonj össze több módosítást egyetlen pull requestbe. Például a hibajavításokat és a dokumentáció frissítéseit külön PR-ekben nyújtsd be
* Ha a pull requested összeolvadási ütközéseket jelez, a módosítások elvégzése előtt frissítsd a helyi main ágat úgy, hogy az tükrözze a fő repóban lévő állapotot
* Ha fordítást nyújtasz be, egyetlen PR-ben add be az összes lefordított fájlt, mivel a tartalom részleges fordítását nem fogadjuk el
* Ha elírást javítasz vagy a dokumentációt módosítod, ahol célszerű, egyetlen PR-be összevonhatod a módosításokat

## Szerkesztési kör és külső termékek

Ez a tananyag a Microsoft technológiáira és a gyártófüggetlen, nyílt szabványokra összpontosít. A közreműködéseknek világos oktatási célt kell szolgálniuk, és elsődleges céljuk nem lehet külső kereskedelmi termék, hosztolt szolgáltatás, modellútválasztó, SDK, MCP-szerver vagy más gyártóspecifikus ajánlat bevezetése vagy népszerűsítése.

A nyílt forráskódú szoftverekre és külső függőségekre akkor lehet hivatkozni, ha szükségesek egy nyílt szabvány vagy együttműködési helyzet ismertetéséhez, semleges módon mutatják be őket, és nem egy gyártó termékére vagy hosztolt végpontjára összpontosítanak. Ha a javasolt közreműködésed gyártóspecifikus terméket vagy szolgáltatást tartalmaz, nyiss egy issue-t, és pull request benyújtása előtt kérd a karbantartók jóváhagyását.

A közreműködőknek fel kell tüntetniük minden olyan releváns munkaviszonyt, tulajdonosi érdekeltséget, szponzorációt vagy egyéb kapcsolatot, amely a közreműködésükben említett termékhez vagy szolgáltatáshoz fűzi őket. Ne tegyenek alá nem támasztott állításokat az árazásról, a teljesítményről, a biztonságról, az adatvédelemről vagy az összehasonlításokról. A futtatható példák alapértelmezés szerint nem továbbíthatnak tanulói adatokat, és nem hajthatnak végre nyilvános műveleteket külső, harmadik féltől származó szolgáltatáson keresztül.

## Általános írási útmutató

- Ügyeljen arra, hogy minden URL szögletes zárójelek közé kerüljön, amelyet közvetlenül egy zárójel követ, a zárójeleken kívül és belül pedig ne legyenek szóközök `[]()`.
- Ügyeljen arra, hogy minden relatív hivatkozás (vagyis a repóban található más fájlokra és mappákra mutató hivatkozás) egy `./` az aktuális munkakönyvtárban található fájlra vagy mappára mutató vagy `../` egy szülő munkakönyvtárban található fájlra vagy mappára mutató
- Ügyeljen arra, hogy minden relatív hivatkozás (vagyis a repóban található más fájlokra és mappákra mutató hivatkozás) végén legyen követési azonosító (azaz `?` vagy `&` majd `wt.mc_id=` vagy `WT.mc_id=`) .
- Ügyeljen arra, hogy az alábbi domainekről származó URL-ek _github.com, microsoft.com, visualstudio.com, aka.ms és azure.com_ végén legyen követési azonosító (azaz `?` vagy `&` majd `wt.mc_id=` vagy `WT.mc_id=`) .
- Ügyeljen arra, hogy a hivatkozások ne tartalmazzanak országspecifikus területi beállítást (azaz `/en-us/` vagy `/en/`).
- Ügyeljen arra, hogy minden kép a következő `./images` mappában legyen tárolva.
- Ügyeljen arra, hogy a képek leíró nevei angol betűket, számokat és kötőjeleket tartalmazzanak.

## GitHub-munkafolyamatok

A PDF-export beállításáról és a TypeScript-függőségek karbantartásáról itt olvashat:
[Repóeszközök](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Pull request benyújtásakor négy különböző munkafolyamat indul el az előző szabályok ellenőrzésére.
A munkafolyamat-ellenőrzések sikeres teljesítéséhez egyszerűen kövesse az itt felsorolt utasításokat.

- [Hibás relatív útvonalak ellenőrzése](#check-broken-relative-paths)
- [Útvonalak követési azonosítójának ellenőrzése](#check-paths-have-tracking)
- [URL-ek követési azonosítójának ellenőrzése](#check-urls-have-tracking)
- [URL-ek területi beállításának ellenőrzése](#check-urls-dont-have-locale)

### Hibás relatív útvonalak ellenőrzése

Ez a munkafolyamat ellenőrzi, hogy a fájlokban szereplő összes relatív útvonal működik-e.
Ez a repó GitHub Pagesen van közzétéve, ezért nagyon ügyeljen a hivatkozások megadására, hogy ne irányítsa senkit rossz helyre.

Annak ellenőrzéséhez, hogy a hivatkozások megfelelően működnek-e, egyszerűen használja a VS Code-ot.

Például, ha a fájlokban bármelyik hivatkozás fölé viszi az egérmutatót, megjelenik egy felszólítás, hogy a hivatkozás megnyitásához nyomja le a **Ctrl + kattintás**

![Képernyőkép a VS Code hivatkozásmegnyitási lehetőségéről](../../translated_images/hu/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Ha rákattint egy hivatkozásra, és az helyben nem működik, akkor biztosan a munkafolyamat is hibát jelez majd, és GitHubon sem fog működni.

A probléma megoldásához próbálja meg a hivatkozást a VS Code segítségével megadni.

Amikor beírja a `./` vagy `../` a VS Code a beírt szövegnek megfelelően felkínálja a választható lehetőségeket.

![Képernyőkép a VS Code relatív útvonal-választási lehetőségéről](../../translated_images/hu/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Kattintson a kívánt fájlra vagy mappára az útvonal kiválasztásához, így biztos lehet benne, hogy az útvonal nem hibás.

A helyes relatív útvonal hozzáadása után mentse és küldje fel a módosításokat; ekkor a munkafolyamat újra elindul, és ellenőrzi a változtatásokat.
Ha sikeresen teljesíti az ellenőrzést, készen is van.

### Útvonalak követési azonosítójának ellenőrzése

Ez a munkafolyamat ellenőrzi, hogy minden relatív útvonal tartalmaz-e követési azonosítót.
Ez a repó GitHub Pagesen van közzétéve, ezért nyomon kell követnünk a különböző fájlok és mappák közötti navigációt.

Annak ellenőrzéséhez, hogy a relatív útvonalak tartalmaznak-e követési azonosítót, egyszerűen keresse meg a következő szöveget `?wt.mc_id=` az útvonal végén.
Ha ez a relatív útvonalak végéhez van hozzáfűzve, sikeresen teljesíti ezt az ellenőrzést.

Ha nem, a következő hibaüzenetet kaphatja.

![Képernyőkép a GitHub-ellenőrzés követési azonosító hiányát jelző megjegyzéséről az útvonalaknál](../../translated_images/hu/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

A probléma megoldásához nyissa meg a munkafolyamat által megjelölt fájl útvonalát, és fűzze hozzá a relatív útvonalak végéhez a követési azonosítót.

A követési azonosító hozzáadása után mentse és küldje fel a módosításokat; ekkor a munkafolyamat újra elindul, és ellenőrzi a változtatásokat.
Ha sikeresen teljesíti az ellenőrzést, készen is van.

### URL-ek követési azonosítójának ellenőrzése

Ez a munkafolyamat ellenőrzi, hogy minden webes URL tartalmaz-e követési azonosítót.
Ez a repó mindenki számára elérhető, ezért nyomon kell követnünk a hozzáféréseket, hogy tudjuk, honnan érkezik a forgalom.

Annak ellenőrzéséhez, hogy az URL-ek tartalmaznak-e követési azonosítót, egyszerűen keresse meg a következő szöveget `?wt.mc_id=` az URL végén.
Ha ez hozzá van fűzve az URL-ekhez, sikeresen teljesíti ezt az ellenőrzést.

Ha nem, a következő hibaüzenetet kaphatja.

![Képernyőkép a GitHub-ellenőrzés követési azonosító hiányát jelző megjegyzéséről az URL-eknél](../../translated_images/hu/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

A probléma megoldásához nyissa meg a munkafolyamat által megjelölt fájl útvonalát, és fűzze hozzá az URL-ek végéhez a követési azonosítót.

A követési azonosító hozzáadása után mentse és küldje fel a módosításokat; ekkor a munkafolyamat újra elindul, és ellenőrzi a változtatásokat.
Ha sikeresen teljesíti az ellenőrzést, készen is van.

### URL-ek területi beállításának ellenőrzése

Ez a munkafolyamat ellenőrzi, hogy a webes URL-ek tartalmaznak-e országspecifikus területi beállítást.
Ez a repó a világ minden tájáról elérhető, ezért ügyeljen arra, hogy az URL-ek ne tartalmazzák az országa területi beállítását.

Annak ellenőrzéséhez, hogy az URL-ek tartalmaznak-e országspecifikus területi beállítást, egyszerűen keresse meg a következő szöveget `/en-us/` vagy `/en/` vagy bármely más nyelvi területi beállítást az URL-ben.
Ha ezek nincsenek jelen az URL-ekben, sikeresen teljesíti ezt az ellenőrzést.

Ha nem, a következő hibaüzenetet kaphatja.

![Képernyőkép a GitHub-megjegyzésről, amely jelzi az URL-ekhez hozzáadott országspecifikus területi beállítást](../../translated_images/hu/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

A probléma megoldásához nyissa meg a munkafolyamat által megjelölt fájl útvonalát, és távolítsa el az URL-ekből az országspecifikus területi beállítást.

Az országspecifikus területi beállítás eltávolítása után mentse és küldje fel a módosításokat; ekkor a munkafolyamat újra elindul, és ellenőrzi a változtatásokat.
Ha sikeresen teljesíti az ellenőrzést, készen is van.

Gratulálunk! A lehető leghamarabb visszajelzünk a közreműködésével kapcsolatban.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->