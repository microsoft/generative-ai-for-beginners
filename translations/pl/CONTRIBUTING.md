# Współtworzenie

Ten projekt zachęca do współtworzenia i zgłaszania sugestii. W przypadku większości zmian wymagamy od Ciebie
wyrażenia zgody na Umowę licencyjną współtwórcy (CLA) co oznacza zadeklarowanie, że masz prawo do
i faktycznie udzielasz nam praw do korzystania z Twojego wkładu. Szczegóły znajdziesz na stronie
<https://cla.microsoft.com>.

> Ważne: tłumacząc tekst w tym repozytorium, nie korzystaj z tłumaczenia maszynowego. Tłumaczenia będą weryfikowane przez społeczność, dlatego zgłaszaj się do tłumaczenia tylko na języki, w których biegle się posługujesz.

Po przesłaniu pull requesta bot CLA automatycznie ustali, czy musisz
dostarczyć CLA, i odpowiednio oznaczy PR (np. etykietą lub komentarzem). Wystarczy postępować zgodnie z
instrukcjami przekazanymi przez bota. Wystarczy zrobić to tylko raz we wszystkich repozytoriach korzystających z naszego CLA.

## Kodeks postępowania

W tym projekcie obowiązuje [Kodeks postępowania firmy Microsoft dotyczący oprogramowania open source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Więcej informacji znajdziesz w [FAQ dotyczących Kodeksu postępowania](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) lub napisz na adres [opencode@microsoft.com](mailto:opencode@microsoft.com) w razie dodatkowych pytań lub uwag.

## Pytania lub problemy?

Nie zgłaszaj problemów związanych z ogólną pomocą techniczną w GitHub. Zgłoszenia w GitHub służą do propozycji funkcji i raportowania błędów. Dzięki temu możemy łatwiej śledzić rzeczywiste problemy lub błędy w kodzie i oddzielić ogólną dyskusję od dyskusji o samym kodzie.

## Literówki, problemy, błędy i współtworzenie

Przesyłając jakiekolwiek zmiany do repozytorium Generative AI for Beginners, postępuj zgodnie z poniższymi zaleceniami.

* Zanim wprowadzisz zmiany, zawsze utwórz fork repozytorium na swoim koncie
* Nie łącz wielu zmian w jednym pull requeście. Na przykład poprawki błędów i aktualizacje dokumentacji zgłaszaj w osobnych PR-ach
* Jeśli w Twoim pull requeście występują konflikty scalania, przed wprowadzeniem zmian zaktualizuj lokalną gałąź main, aby odzwierciedlała zawartość gałęzi main w głównym repozytorium
* Jeśli przesyłasz tłumaczenie, utwórz jeden PR obejmujący wszystkie przetłumaczone pliki, ponieważ nie akceptujemy tłumaczeń częściowych
* Jeśli zgłaszasz poprawkę literówki lub dokumentacji, w razie potrzeby możesz połączyć zmiany w jednym PR

## Zakres redakcyjny i produkty innych firm

Ten program nauczania koncentruje się na technologiach firmy Microsoft i neutralnych wobec dostawców otwartych standardach. Wkład powinien służyć jasno określonemu celowi edukacyjnemu i nie może być przede wszystkim przeznaczony do wprowadzania ani promowania komercyjnego produktu innej firmy, hostowanej usługi, routera modeli, zestawu SDK, serwera MCP ani innej oferty specyficznej dla dostawcy.

Oprogramowanie open source i zależności innych firm można przywoływać, gdy są niezbędne do objaśnienia otwartego standardu lub scenariusza interoperacyjności, są przedstawione w neutralny sposób i nie stanowią głównego tematu produktu ani hostowanego punktu końcowego danego dostawcy. Jeśli proponowana zmiana obejmuje produkt lub usługę konkretnego dostawcy, otwórz zgłoszenie i uzyskaj zgodę opiekuna projektu przed przesłaniem pull requesta.

Współtwórcy muszą ujawnić wszelkie istotne informacje o zatrudnieniu, własności, sponsoringu lub innych powiązaniach z produktem lub usługą wspomnianymi w ich wkładzie. Nie zamieszczaj niepopartych dowodami twierdzeń dotyczących cen, wydajności, bezpieczeństwa, prywatności ani porównań. Przykłady, które można uruchomić, nie mogą domyślnie przesyłać danych uczących się ani wykonywać publicznych działań za pośrednictwem zewnętrznej usługi innej firmy.

## Ogólne wskazówki dotyczące pisania

- Upewnij się, że wszystkie adresy URL są ujęte w nawiasy kwadratowe, po których następują nawiasy okrągłe, bez dodatkowych spacji przed nawiasami ani wewnątrz nich `[]()`.
- Upewnij się, że każdy link względny (czyli link do innych plików i folderów w repozytorium) zaczyna się od `./` wskazującego plik lub folder znajdujący się w bieżącym katalogu roboczym albo `../` wskazującego plik lub folder znajdujący się w nadrzędnym katalogu roboczym.
- Upewnij się, że każdy link względny (czyli link do innych plików i folderów w repozytorium) ma identyfikator śledzenia (czyli `?` lub `&` następnie `wt.mc_id=` lub `WT.mc_id=`) na końcu. Linki prowadzące do wygenerowanego katalogu `translations/` nie wymagają identyfikatorów śledzenia, ale nadal muszą prowadzić do istniejących plików.
- Upewnij się, że każdy adres URL z następujących domen _github.com, microsoft.com, visualstudio.com, aka.ms i azure.com_ ma identyfikator śledzenia (czyli `?` lub `&` następnie `wt.mc_id=` lub `WT.mc_id=`) na końcu.
- Upewnij się, że linki nie zawierają lokalizacji językowej przypisanej do kraju (czyli `/en-us/` lub `/en/`).
- Upewnij się, że wszystkie obrazy są przechowywane w folderze `./images` .
- Upewnij się, że obrazy mają opisowe nazwy składające się z liter angielskiego alfabetu, cyfr i łączników.

## Przepływy pracy GitHub

Informacje o konfiguracji eksportu PDF i utrzymywaniu zależności TypeScript znajdziesz w sekcji
[Narzędzia repozytorium](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Po przesłaniu pull requesta uruchomione zostaną cztery różne przepływy pracy, które sprawdzą zgodność z powyższymi zasadami.
Aby przejść kontrole przepływów pracy, postępuj zgodnie z instrukcjami zamieszczonymi tutaj.

- [Sprawdź nieprawidłowe ścieżki względne](#check-broken-relative-paths)
- [Sprawdź, czy ścieżki mają identyfikatory śledzenia](#check-paths-have-tracking)
- [Sprawdź, czy adresy URL mają identyfikatory śledzenia](#check-urls-have-tracking)
- [Sprawdź, czy adresy URL nie zawierają lokalizacji językowej](#check-urls-dont-have-locale)

### Sprawdź nieprawidłowe ścieżki względne

Ten przepływ pracy sprawdza, czy każda ścieżka względna w plikach działa.
To repozytorium jest publikowane w GitHub Pages, dlatego podczas wpisywania łączy łączących poszczególne elementy należy bardzo uważać, aby nie kierować nikogo w niewłaściwe miejsce.

Aby sprawdzić, czy linki działają prawidłowo, skorzystaj z VS Code.

Na przykład po najechaniu kursorem na dowolny link w plikach pojawi się monit z prośbą o kliknięcie linku z wciśniętym klawiszem **Ctrl**

![Zrzut ekranu przedstawiający otwieranie linków w VS Code](../../translated_images/pl/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Jeśli kliknięcie linku nie działa lokalnie, przepływ pracy na pewno go wykryje i link nie będzie działać w GitHub.

Aby rozwiązać ten problem, wpisz link, korzystając z pomocy VS Code.

Podczas wpisywania `./` lub `../` VS Code wyświetli dostępne opcje odpowiadające wpisanemu tekstowi.

![Zrzut ekranu przedstawiający wybieranie ścieżki względnej w VS Code](../../translated_images/pl/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Kliknij żądany plik lub folder, aby przejść do niego — dzięki temu będziesz mieć pewność, że ścieżka jest prawidłowa.

Po dodaniu prawidłowej ścieżki względnej zapisz i wypchnij zmiany. Przepływ pracy uruchomi się ponownie, aby je zweryfikować.
Jeśli kontrola zakończy się pomyślnie, wszystko jest gotowe.

### Sprawdź, czy ścieżki mają identyfikatory śledzenia

Ten przepływ pracy sprawdza, czy ścieżki względne mają identyfikatory śledzenia, z wyjątkiem linków prowadzących do wygenerowanego katalogu `translations/` . Kontrola nieprawidłowych ścieżek nadal weryfikuje wskazane cele tłumaczeń.
To repozytorium jest publikowane w GitHub Pages, dlatego musimy śledzić przejścia między różnymi plikami i folderami.

Aby sprawdzić, czy ścieżki względne mają identyfikatory śledzenia, sprawdź, czy na ich końcu znajduje się następujący tekst `?wt.mc_id=` na końcu ścieżki.
Jeśli ten tekst jest dodany do ścieżek względnych, kontrola zakończy się pomyślnie.

W przeciwnym razie może pojawić się następujący błąd.

![Zrzut ekranu komentarza GitHub dotyczącego ścieżek bez identyfikatorów śledzenia](../../translated_images/pl/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Aby rozwiązać ten problem, otwórz ścieżkę pliku wskazaną przez przepływ pracy i dodaj identyfikator śledzenia na końcu ścieżek względnych.

Po dodaniu identyfikatora śledzenia zapisz i wypchnij zmiany. Przepływ pracy uruchomi się ponownie, aby je zweryfikować.
Jeśli kontrola zakończy się pomyślnie, wszystko jest gotowe.

### Sprawdź, czy adresy URL mają identyfikatory śledzenia

Ten przepływ pracy sprawdza, czy każdy adres URL do strony internetowej zawiera identyfikator śledzenia.
To repozytorium jest dostępne dla wszystkich, dlatego należy śledzić dostęp do niego, aby wiedzieć, skąd pochodzi ruch.

Aby sprawdzić, czy adresy URL mają identyfikatory śledzenia, sprawdź, czy zawierają następujący tekst `?wt.mc_id=` na końcu adresu URL.
Jeśli ten tekst jest dodany do adresów URL, kontrola zakończy się pomyślnie.

W przeciwnym razie może pojawić się następujący błąd.

![Zrzut ekranu komentarza GitHub dotyczącego adresów URL bez identyfikatorów śledzenia](../../translated_images/pl/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Aby rozwiązać ten problem, otwórz ścieżkę pliku wskazaną przez przepływ pracy i dodaj identyfikator śledzenia na końcu adresów URL.

Po dodaniu identyfikatora śledzenia zapisz i wypchnij zmiany. Przepływ pracy uruchomi się ponownie, aby je zweryfikować.
Jeśli kontrola zakończy się pomyślnie, wszystko jest gotowe.

### Sprawdź, czy adresy URL nie zawierają lokalizacji językowej

Ten przepływ pracy sprawdza, czy adresy URL do stron internetowych nie zawierają lokalizacji językowej przypisanej do kraju.
To repozytorium jest dostępne dla wszystkich na całym świecie, dlatego adresy URL nie powinny zawierać lokalizacji językowej Twojego kraju.

Aby sprawdzić, czy adresy URL nie zawierają lokalizacji językowej kraju, upewnij się, że nie ma w nich następującego tekstu `/en-us/` ani `/en/` ani żadnej innej lokalizacji językowej w adresie URL.
Jeśli ten tekst nie występuje w adresach URL, kontrola zakończy się pomyślnie.

W przeciwnym razie może pojawić się następujący błąd.

![Zrzut ekranu komentarza GitHub dotyczącego lokalizacji językowej kraju](../../translated_images/pl/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Aby rozwiązać ten problem, otwórz ścieżkę pliku wskazaną przez przepływ pracy i usuń lokalizację językową kraju z adresów URL.

Po usunięciu lokalizacji językowej kraju zapisz i wypchnij zmiany. Przepływ pracy uruchomi się ponownie, aby je zweryfikować.
Jeśli kontrola zakończy się pomyślnie, wszystko jest gotowe.

Gratulacje! Skontaktujemy się z Tobą tak szybko, jak to możliwe, i przekażemy opinię na temat Twojego wkładu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->