# Közreműködés

A projekt örömmel fogadja a közreműködéseket és a javaslatokat. A legtöbb közreműködéshez szükséges, hogy
elfogadja a közreműködői licencszerződést (CLA) amelyben kijelenti, hogy jogosult
és ténylegesen meg is adja nekünk a jogot arra, hogy felhasználjuk a közreműködését. Részletekért látogasson el ide
<https://cla.microsoft.com>.

> Fontos: a tárolóban található szövegek fordításakor ügyeljen arra, hogy ne használjon gépi fordítást. A fordításokat a közösség ellenőrzi, ezért csak olyan nyelvekre jelentkezzen fordítónak, amelyeken jártas.

Amikor pull requestet küld be, egy CLA-bot automatikusan megállapítja, hogy szükséges-e
CLA-t benyújtania, és ennek megfelelően jelöli meg a PR-t (például címkével vagy megjegyzéssel). Egyszerűen kövesse a
bot utasításait. Ezt csak egyszer kell megtennie az összes olyan tárolóban, amely a CLA-nkat használja.

## Magatartási kódex

A projekt elfogadta a [Microsoft nyílt forráskódú magatartási kódexét](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
További információért olvassa el a [Magatartási kódex GYIK-jét](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) vagy írjon a következő címre: [opencode@microsoft.com](mailto:opencode@microsoft.com) ha további kérdése vagy észrevétele van.

## Kérdése vagy problémája van?

Általános támogatási kérdésekkel ne nyisson GitHub-issue-t, mivel a GitHub-issue-kat funkciókérésekhez és hibajelentésekhez kell használni. Így könnyebben nyomon tudjuk követni a kóddal kapcsolatos valódi problémákat és hibákat, az általános megbeszéléseket pedig elkülöníthetjük a kóddal kapcsolatosaktól.

## Elírások, problémák, hibák és közreműködések

Amikor módosításokat küld be a Generative AI for Beginners tárolóhoz, kövesse az alábbi ajánlásokat.

* A módosítások elvégzése előtt mindig fork-olja a tárolót a saját fiókjába
* Ne vonjon össze több módosítást egyetlen pull requestbe. Például a hibajavításokat és a dokumentáció frissítését külön PR-ekben küldje be
* Ha a pull requestben egyesítési ütközések jelennek meg, a módosítások elvégzése előtt frissítse a helyi main ágat úgy, hogy az tükrözze a fő tároló tartalmát
* Ha fordítást küld be, az összes lefordított fájlt egyetlen PR-ben küldje be, mivel részleges tartalomfordításokat nem fogadunk el
* Elírás vagy dokumentációs hiba javításakor, ha célszerű, több módosítást is összevonhat egyetlen PR-be

## Szerkesztési kör és harmadik féltől származó termékek

Ez a tananyag a Microsoft-technológiákra és a gyártófüggetlen, nyílt szabványokra összpontosít. A közreműködéseknek egyértelmű oktatási célt kell szolgálniuk, és elsődlegesen nem irányulhatnak harmadik féltől származó kereskedelmi termék, üzemeltetett szolgáltatás, modell-útválasztó, SDK, MCP-kiszolgáló vagy más, egy adott gyártóhoz kötődő ajánlat bevezetésére vagy népszerűsítésére.

Nyílt forráskódú szoftverekre és harmadik féltől származó függőségekre akkor lehet hivatkozni, ha ezek szükségesek egy nyílt szabvány vagy együttműködési helyzet magyarázatához, semlegesen kerülnek bemutatásra, és a bemutatás nem egy gyártó termékére vagy üzemeltetett végpontjára összpontosít. Ha a javasolt közreműködés egy adott gyártó termékét vagy szolgáltatását érinti, nyisson issue-t, és a pull request beküldése előtt kérje a karbantartók jóváhagyását.

A közreműködőknek fel kell tüntetniük a közreműködésükben említett termékkel vagy szolgáltatással kapcsolatos releváns munkaviszonyukat, tulajdonosi érdekeltségüket, szponzorációjukat vagy egyéb kapcsolatukat. Ne tegyen alá nem támasztott állításokat az árazásról, a teljesítményről, a biztonságról, az adatvédelemről vagy az összehasonlításokról. A futtatható példák alapértelmezés szerint nem továbbíthatják a tanulók adatait, és nem hajthatnak végre nyilvános műveleteket külső, harmadik féltől származó szolgáltatásokon keresztül.

## Általános írási útmutató

- Ügyeljen arra, hogy minden URL-t szögletes zárójelek közé tegyen, majd közvetlenül utána zárójelet írjon, sem körülöttük, sem bennük ne legyen szóköz `[]()`.
- Ügyeljen arra, hogy minden relatív hivatkozás (azaz a tároló más fájljaira és mappáira mutató hivatkozás) a következővel kezdődjön: `./` (az aktuális munkakönyvtárban található fájlra vagy mappára mutató hivatkozás), illetve a következővel: `../` (egy szülő munkakönyvtárában található fájlra vagy mappára mutató hivatkozás).
- Ügyeljen arra, hogy minden relatív hivatkozás (azaz a tároló más fájljaira és mappáira mutató hivatkozás) követési azonosítót tartalmazzon (azaz `?` vagy `&` majd `wt.mc_id=` vagy `WT.mc_id=`) a végén. A generált `translations/` könyvtárba mutató hivatkozások mentesülnek a követési azonosítók megadása alól, de továbbra is létező fájlokra kell mutatniuk.
- Ügyeljen arra, hogy az alábbi tartományokra mutató URL-ek _github.com, microsoft.com, visualstudio.com, aka.ms és azure.com_ követési azonosítót tartalmazzanak (azaz `?` vagy `&` majd `wt.mc_id=` vagy `WT.mc_id=`) a végén.
- Ügyeljen arra, hogy a hivatkozások ne tartalmazzanak országspecifikus területi beállítást (például `/en-us/` vagy `/en/`).
- Ügyeljen arra, hogy minden kép a `./images` mappában legyen tárolva.
- Ügyeljen arra, hogy a képek leíró neve angol karaktereket, számokat és kötőjeleket tartalmazzon.

## GitHub-munkafolyamatok

A PDF-exportálás beállításával és a TypeScript-függőségek karbantartásával kapcsolatban lásd:
[Tárolóeszközök](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Pull request beküldésekor négy különböző munkafolyamat indul el az előző szabályok ellenőrzésére.
A munkafolyamat-ellenőrzések sikeres teljesítéséhez egyszerűen kövesse az itt felsorolt utasításokat.

- [Törött relatív hivatkozások ellenőrzése](#check-broken-relative-paths)
- [Az útvonalak követési azonosítóinak ellenőrzése](#check-paths-have-tracking)
- [Az URL-ek követési azonosítóinak ellenőrzése](#check-urls-have-tracking)
- [Az URL-ek területi beállításainak ellenőrzése](#check-urls-dont-have-locale)

### Törött relatív hivatkozások ellenőrzése

Ez a munkafolyamat ellenőrzi, hogy a fájlokban szereplő relatív útvonalak működnek-e.
Ezt a tárolót a GitHub Pages szolgáltatáson keresztül tesszük közzé, ezért nagyon ügyeljen a hivatkozások megadásakor, nehogy rossz helyre irányítson valakit.

A hivatkozások megfelelő működésének ellenőrzéséhez használja a VS Code-ot.

Például, ha a fájlokban bármelyik hivatkozás fölé viszi az egérmutatót, a hivatkozást a következő billentyűkombinációval nyithatja meg: **Ctrl + kattintás**

![Képernyőkép a VS Code hivatkozáskövetési funkciójáról](../../translated_images/hu/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Ha rákattint egy hivatkozásra, és az helyben nem működik, akkor biztosan elindítja a munkafolyamatot, és a GitHubon sem fog működni.

A probléma megoldásához próbálja meg a hivatkozást a VS Code segítségével beírni.

Amikor beírja ezt: `./` vagy ezt: `../` a VS Code a beírt szöveg alapján felajánlja a választható lehetőségeket.

![Képernyőkép a VS Code relatív útvonalat kiválasztó funkciójáról](../../translated_images/hu/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Kattintson a kívánt fájlra vagy mappára, és biztos lehet benne, hogy az útvonal nem hibás.

A megfelelő relatív útvonal hozzáadása után mentse, majd küldje fel a módosításokat; ekkor a munkafolyamat ismét elindul, és ellenőrzi azokat.
Ha sikeres az ellenőrzés, készen is van.

### Az útvonalak követési azonosítóinak ellenőrzése

Ez a munkafolyamat ellenőrzi, hogy a relatív útvonalak tartalmaznak-e követési azonosítót, kivéve a generált `translations/` könyvtárba mutató hivatkozásokat. A törötthivatkozás-ellenőrzés ezeket a fordítási célfájlokat is ellenőrzi.
Ezt a tárolót a GitHub Pages szolgáltatáson keresztül tesszük közzé, ezért nyomon kell követnünk a különböző fájlok és mappák közötti mozgást.

A relatív útvonalak követési azonosítóinak ellenőrzéséhez keresse a következő szöveget `?wt.mc_id=` az útvonal végén.
Ha ez szerepel a relatív útvonalak végén, sikeresen teljesíti ezt az ellenőrzést.

Ha nem, a következő hibaüzenet jelenhet meg.

![Képernyőkép a GitHub-ellenőrzés hiányzó követési azonosítót jelző megjegyzéséről](../../translated_images/hu/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

A probléma megoldásához nyissa meg azt a fájlútvonalat, amelyet a munkafolyamat megjelölt, és adja hozzá a relatív útvonalak végéhez a követési azonosítót.

A követési azonosító hozzáadása után mentse, majd küldje fel a módosításokat; ekkor a munkafolyamat ismét elindul, és ellenőrzi azokat.
Ha sikeres az ellenőrzés, készen is van.

### Az URL-ek követési azonosítóinak ellenőrzése

Ez a munkafolyamat ellenőrzi, hogy minden webes URL tartalmaz-e követési azonosítót.
Ez a tároló mindenki számára elérhető, ezért nyomon kell követnünk a hozzáféréseket, hogy tudjuk, honnan érkezik a forgalom.

Annak ellenőrzéséhez, hogy az URL-ek tartalmaznak-e követési azonosítót, keresse a következő szöveget `?wt.mc_id=` az URL végén.
Ha ez szerepel az URL-ek végén, sikeresen teljesíti ezt az ellenőrzést.

Ha nem, a következő hibaüzenet jelenhet meg.

![Képernyőkép a GitHub-ellenőrzés hiányzó követési azonosítót jelző URL-megjegyzéséről](../../translated_images/hu/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

A probléma megoldásához nyissa meg azt a fájlútvonalat, amelyet a munkafolyamat megjelölt, és adja hozzá az URL-ek végéhez a követési azonosítót.

A követési azonosító hozzáadása után mentse, majd küldje fel a módosításokat; ekkor a munkafolyamat ismét elindul, és ellenőrzi azokat.
Ha sikeres az ellenőrzés, készen is van.

### Az URL-ek területi beállításainak ellenőrzése

Ez a munkafolyamat ellenőrzi, hogy a webes URL-ek tartalmaznak-e országspecifikus területi beállítást.
Ez a tároló a világ minden tájáról elérhető, ezért ügyeljen arra, hogy az URL-ek ne tartalmazzák az országa területi beállítását.

Annak ellenőrzéséhez, hogy az URL-ek nem tartalmaznak-e országspecifikus területi beállítást, keresse a következő szövegeket: `/en-us/` vagy `/en/` vagy bármilyen más nyelvi területi beállítást az URL-ben.
Ha ezek nem szerepelnek az URL-ekben, sikeresen teljesíti ezt az ellenőrzést.

Ha nem, a következő hibaüzenet jelenhet meg.

![Képernyőkép a GitHub-megjegyzésről, amely országspecifikus területi beállítást jelez](../../translated_images/hu/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

A probléma megoldásához nyissa meg azt a fájlútvonalat, amelyet a munkafolyamat megjelölt, és távolítsa el az URL-ekből az országspecifikus területi beállítást.

Az országspecifikus területi beállítás eltávolítása után mentse, majd küldje fel a módosításokat; ekkor a munkafolyamat ismét elindul, és ellenőrzi azokat.
Ha sikeres az ellenőrzés, készen is van.

Gratulálunk! A lehető leghamarabb visszajelzünk a közreműködésével kapcsolatban.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->