# Narzędzia repozytorium

## Eksport programu nauczania do PDF

Użyj Node.js w wersji 22 lub nowszej. W katalogu głównym repozytorium uruchom:

```shell
npm ci
npm run pdf:install
npm run convert
```

W systemie Linux Playwright może również wymagać systemowych zależności przeglądarki. Zainstaluj je
za pomocą `npx playwright install --with-deps chromium`.

Konwerter odczytuje linki do rozdziałów w formacie Markdown z `docs/_sidebar.md`, w podanej kolejności,
i zapisuje `pdf/readme.pdf`. Edytuj `docsifytopdf.js`, aby zmienić pliki z treścią,
ścieżkę wyjściową, marginesy wydruku lub tryb mediów. Ścieżki do obrazów względne względem rozdziału są rozwiązywane na podstawie
ich oryginalnych katalogów. Tymczasowy kod HTML jest zawsze usuwany, również w przypadku błędu.

Eksport korzysta z Markdown-it i Chromium z Playwrighta zamiast wycofanego
zestawu narzędzi docsify-to-pdf. JavaScript w renderowanym dokumencie jest wyłączony.

## Zależności lekcji TypeScript

Aplikacje lekcji TypeScript wymagają Node.js w wersji 20 lub 22 bądź nowszej. Tymczasowo
nadpisują wyłącznie zależność minimatch pakietu nodemon, ustawiając wersję 11.0.8 lub nowszą, ponieważ
nodemon 3.1.14 nadal wymaga podatnej wersji 10. Usuń nadpisanie, gdy
nodemon będzie obsługiwał poprawioną wersję minimatch w swoim repozytorium nadrzędnym.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->