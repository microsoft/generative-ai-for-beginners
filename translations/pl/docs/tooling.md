# Narzędzia repozytorium

## Eksportowanie programu nauczania do PDF

Użyj Node.js 22 lub nowszego. W katalogu głównym repozytorium uruchom:

```shell
npm ci
npm run pdf:install
npm run convert
```

W systemie Linux Playwright może również wymagać systemowych zależności przeglądarki. Zainstaluj je
za pomocą `npx playwright install --with-deps chromium`.

Konwerter odczytuje odnośniki do rozdziałów w formacie Markdown z pliku `docs/_sidebar.md`, w podanej kolejności,
i zapisuje wynik w pliku `pdf/readme.pdf`. Edytuj plik `docsifytopdf.js` , aby zmienić pliki zawartości,
ścieżkę wyjściową, marginesy wydruku lub tryb mediów. Ścieżki do obrazów rozdziałów względne są rozwiązywane względem
ich pierwotnych katalogów. Tymczasowy kod HTML jest zawsze usuwany, również w przypadku błędu.

Eksport korzysta z Markdown-it i przeglądarki Chromium z Playwright zamiast wycofanego łańcucha narzędzi
docsify-to-pdf. JavaScript w renderowanym dokumencie jest wyłączony.

## Zależności lekcji TypeScript

Aplikacje lekcji TypeScript wymagają Node.js w wersji 20 lub 22 albo nowszej. Tymczasowo
nadpisują wyłącznie zależność nodemon o nazwie minimatch, ustawiając jej wersję 11, ponieważ nodemon 3.1.14
nadal wymaga wersji 10. Wszystkie zablokowane kopie minimatch powinny mieć wersję 11.0.10 lub
nowszą, w tym zależność pośrednią glob, której nie obejmuje nadpisanie nodemon.
Wersje od 11.0.6 do 11.0.9 są podatne na
[GHSA-3924-r96c-gp9w](https://github.com/advisories/GHSA-3924-r96c-gp9w?WT.mc_id=academic-105485-koreyst).
Usuń nadpisanie, gdy nodemon będzie obsługiwać poprawioną wersję minimatch w upstreamie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->