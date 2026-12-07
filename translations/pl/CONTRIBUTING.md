# Współtworzenie

Ten projekt przyjmuje wkład i sugestie. Większość wkładu wymaga
zaakceptowania umowy licencyjnej współtwórcy (CLA), w której oświadczasz, że masz prawo do
udzielenia nam praw do wykorzystania Twojego wkładu i faktycznie nam ich udzielasz. Szczegóły znajdziesz na stronie
<https://cla.microsoft.com>.

> Ważne: podczas tłumaczenia tekstów w tym repozytorium nie korzystaj z tłumaczenia maszynowego. Zweryfikujemy tłumaczenia za pośrednictwem społeczności, dlatego zgłaszaj się do tłumaczenia tylko na języki, które znasz biegle.

Po przesłaniu pull requesta bot CLA automatycznie ustali, czy musisz
dostarczyć umowę CLA, i odpowiednio oznaczy pull request (np. etykietą lub komentarzem). Wystarczy postępować zgodnie z
instrukcjami bota. Będzie to konieczne tylko raz we wszystkich repozytoriach korzystających z naszej umowy CLA.

## Kodeks postępowania

Ten projekt przyjął [Kodeks postępowania dotyczący oprogramowania typu open source firmy Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Więcej informacji znajdziesz w [FAQ dotyczącym kodeksu postępowania](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) lub kontaktując się z [opencode@microsoft.com](mailto:opencode@microsoft.com), jeśli masz dodatkowe pytania lub uwagi.

## Pytania lub problemy?

Nie zgłaszaj problemów w serwisie GitHub w przypadku ogólnych pytań dotyczących pomocy technicznej, ponieważ lista zgłoszeń GitHub służy do zgłaszania próśb o nowe funkcje i błędów. Dzięki temu możemy łatwiej śledzić rzeczywiste problemy lub błędy w kodzie i oddzielić ogólną dyskusję od dyskusji dotyczącej samego kodu.

## Literówki, problemy, błędy i wkład

Za każdym razem, gdy przesyłasz jakiekolwiek zmiany do repozytorium Generative AI for Beginners, stosuj się do poniższych zaleceń.

* Zawsze utwórz fork repozytorium na swoim koncie przed wprowadzeniem zmian
* Nie łącz wielu zmian w jednym pull requeście. Na przykład poprawki błędów i aktualizacje dokumentacji przesyłaj w osobnych pull requestach
* Jeśli w Twoim pull requeście występują konflikty scalania, przed wprowadzeniem zmian zaktualizuj swoją lokalną gałąź main, aby odzwierciedlała zawartość głównego repozytorium
* Jeśli przesyłasz tłumaczenie, utwórz jeden pull request zawierający wszystkie przetłumaczone pliki, ponieważ nie akceptujemy częściowych tłumaczeń treści
* Jeśli zgłaszasz poprawkę literówki lub dokumentacji, możesz w razie potrzeby połączyć zmiany w jednym pull requeście

## Zakres redakcyjny i produkty innych firm

Ten program nauczania koncentruje się na technologiach firmy Microsoft i otwartych standardach niezależnych od dostawców. Wkład powinien mieć jasno określony cel edukacyjny i nie może służyć przede wszystkim do wprowadzania ani promowania komercyjnego produktu innej firmy, hostowanej usługi, routera modeli, zestawu SDK, serwera MCP ani innej oferty specyficznej dla dostawcy.

Oprogramowanie open source i zależności innych firm można wymieniać, gdy są niezbędne do wyjaśnienia otwartego standardu lub scenariusza współdziałania, są przedstawione w neutralny sposób i nie koncentrują się na produkcie ani hostowanym punkcie końcowym konkretnego dostawcy. Jeśli proponowany wkład obejmuje produkt lub usługę konkretnego dostawcy, otwórz zgłoszenie i uzyskaj zgodę opiekuna projektu przed przesłaniem pull requesta.

Współtwórcy muszą ujawnić wszelkie powiązane zatrudnienie, udziały własnościowe, sponsoring lub inne powiązania z produktem lub usługą wspomnianymi we wkładzie. Nie zamieszczaj niepopartych dowodami twierdzeń dotyczących cen, wydajności, bezpieczeństwa, prywatności ani porównań. Domyślnie uruchamialne przykłady nie mogą przesyłać danych uczniów ani wykonywać publicznych działań za pośrednictwem zewnętrznej usługi innej firmy.

## Ogólne wskazówki dotyczące pisania

- Upewnij się, że wszystkie adresy URL są ujęte w nawiasy kwadratowe, po których następuje nawias okrągły, bez dodatkowych spacji wokół nich ani wewnątrz nich `[]()`.
- Upewnij się, że każdy link względny (czyli link do innych plików i folderów w repozytorium) zaczyna się od `./` wskazującego plik lub folder w bieżącym katalogu roboczym albo od `../` wskazującego plik lub folder w nadrzędnym katalogu roboczym.
- Upewnij się, że każdy link względny (czyli link do innych plików i folderów w repozytorium) ma na końcu identyfikator śledzenia (czyli `?` lub `&`, a następnie `wt.mc_id=` lub `WT.mc_id=`).
- Upewnij się, że każdy adres URL z jednej z następujących domen: _github.com, microsoft.com, visualstudio.com, aka.ms i azure.com_ ma na końcu identyfikator śledzenia (czyli `?` lub `&`, a następnie `wt.mc_id=` lub `WT.mc_id=`).
- Upewnij się, że Twoje linki nie zawierają ustawień regionalnych dotyczących konkretnego kraju (czyli `/en-us/` lub `/en/`).
- Upewnij się, że wszystkie obrazy są przechowywane w folderze `./images`.
- Upewnij się, że obrazy mają opisowe nazwy złożone z angielskich znaków, cyfr i myślników.

## Przepływy pracy GitHub

Informacje o konfiguracji eksportu do formatu PDF i konserwacji zależności TypeScript znajdziesz w sekcji
[Narzędzia repozytorium](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Po przesłaniu pull requesta zostaną uruchomione cztery różne przepływy pracy, które sprawdzą zgodność z powyższymi zasadami.
Aby przejść kontrole przepływów pracy, postępuj zgodnie z instrukcjami zamieszczonymi tutaj.

- [Sprawdzanie poprawności ścieżek względnych](#check-broken-relative-paths)
- [Sprawdzanie, czy ścieżki mają identyfikator śledzenia](#check-paths-have-tracking)
- [Sprawdzanie, czy adresy URL mają identyfikator śledzenia](#check-urls-have-tracking)
- [Sprawdzanie, czy adresy URL nie zawierają ustawień regionalnych](#check-urls-dont-have-locale)

### Sprawdzanie poprawności ścieżek względnych

Ten przepływ pracy sprawdza, czy wszystkie ścieżki względne w Twoich plikach działają.
To repozytorium jest wdrażane w usłudze GitHub Pages, dlatego podczas wpisywania linków łączących poszczególne elementy musisz zachować szczególną ostrożność, aby nie kierować nikogo w niewłaściwe miejsce.

Aby upewnić się, że linki działają prawidłowo, po prostu użyj VS Code do ich sprawdzenia.

Na przykład po najechaniu kursorem na dowolny link w plikach pojawi się prośba o otwarcie go przez naciśnięcie **ctrl + kliknięcie**

![Zrzut ekranu przedstawiający otwieranie linków w VS Code](../../translated_images/pl/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Zrzut ekranu z monitem VS Code o otwarcie linku po najechaniu na niego kursorem.")

Jeśli klikniesz link i nie działa on lokalnie, z pewnością spowoduje to uruchomienie przepływu pracy, a link nie będzie działać w serwisie GitHub.

Aby rozwiązać ten problem, spróbuj wpisać link przy użyciu VS Code.

Po wpisaniu `./` lub `../` VS Code wyświetli dostępne opcje odpowiadające wpisanemu tekstowi.

![Zrzut ekranu przedstawiający wybór ścieżki względnej w VS Code](../../translated_images/pl/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Zrzut ekranu przedstawiający okno podręczne VS Code z listą ścieżek względnych do wyboru.")

Wybierz ścieżkę, klikając żądany plik lub folder, a będziesz mieć pewność, że ścieżka jest poprawna.

Po dodaniu prawidłowej ścieżki względnej zapisz i wypchnij zmiany. Przepływ pracy uruchomi się ponownie, aby je zweryfikować.
Jeśli kontrola zakończy się powodzeniem, wszystko jest gotowe.

### Sprawdzanie, czy ścieżki mają identyfikator śledzenia

Ten przepływ pracy sprawdza, czy wszystkie ścieżki względne zawierają identyfikator śledzenia.
To repozytorium jest wdrażane w usłudze GitHub Pages, dlatego musimy śledzić przejścia między różnymi plikami i folderami.

Aby upewnić się, że ścieżki względne zawierają identyfikator śledzenia, sprawdź, czy na końcu ścieżki znajduje się następujący tekst: `?wt.mc_id=`.
Jeśli znajduje się na końcu ścieżek względnych, kontrola zakończy się powodzeniem.

W przeciwnym razie może pojawić się następujący błąd.

![Zrzut ekranu przedstawiający komentarz GitHub o brakującym identyfikatorze śledzenia w ścieżkach](../../translated_images/pl/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Zrzut ekranu komentarza GitHub wskazującego brak identyfikatora śledzenia w ścieżkach względnych")

Aby rozwiązać ten problem, otwórz ścieżkę pliku wskazaną przez przepływ pracy i dodaj identyfikator śledzenia na końcu ścieżek względnych.

Po dodaniu identyfikatora śledzenia zapisz i wypchnij zmiany. Przepływ pracy uruchomi się ponownie, aby je zweryfikować.
Jeśli kontrola zakończy się powodzeniem, wszystko jest gotowe.

### Sprawdzanie, czy adresy URL mają identyfikator śledzenia

Ten przepływ pracy sprawdza, czy wszystkie adresy URL zawierają identyfikator śledzenia.
Repozytorium jest dostępne dla wszystkich, dlatego należy śledzić dostęp do niego, aby wiedzieć, skąd pochodzi ruch.

Aby upewnić się, że adresy URL zawierają identyfikator śledzenia, sprawdź, czy na końcu adresu URL znajduje się następujący tekst: `?wt.mc_id=`.
Jeśli znajduje się na końcu adresów URL, kontrola zakończy się powodzeniem.

W przeciwnym razie może pojawić się następujący błąd.

![Zrzut ekranu przedstawiający komentarz GitHub o brakującym identyfikatorze śledzenia w adresach URL](../../translated_images/pl/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Zrzut ekranu komentarza GitHub wskazującego brak identyfikatora śledzenia w adresach URL")

Aby rozwiązać ten problem, otwórz ścieżkę pliku wskazaną przez przepływ pracy i dodaj identyfikator śledzenia na końcu adresów URL.

Po dodaniu identyfikatora śledzenia zapisz i wypchnij zmiany. Przepływ pracy uruchomi się ponownie, aby je zweryfikować.
Jeśli kontrola zakończy się powodzeniem, wszystko jest gotowe.

### Sprawdzanie, czy adresy URL nie zawierają ustawień regionalnych

Ten przepływ pracy sprawdza, czy adresy URL nie zawierają ustawień regionalnych dotyczących konkretnego kraju.
Repozytorium jest dostępne dla wszystkich na całym świecie, dlatego należy pamiętać, aby nie umieszczać w adresach URL ustawień regionalnych swojego kraju.

Aby upewnić się, że adresy URL nie zawierają ustawień regionalnych dotyczących kraju, sprawdź, czy w dowolnym miejscu adresu URL nie występuje następujący tekst: `/en-us/`, `/en/` ani żadne inne ustawienie regionalne języka.
Jeśli nie występuje w adresach URL, kontrola zakończy się powodzeniem.

W przeciwnym razie może pojawić się następujący błąd.

![Zrzut ekranu przedstawiający komentarz GitHub o ustawieniach regionalnych kraju](../../translated_images/pl/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Zrzut ekranu komentarza GitHub wskazującego dodanie ustawień regionalnych kraju do adresów URL")

Aby rozwiązać ten problem, otwórz ścieżkę pliku wskazaną przez przepływ pracy i usuń ustawienia regionalne kraju z adresów URL.

Po usunięciu ustawień regionalnych kraju zapisz i wypchnij zmiany. Przepływ pracy uruchomi się ponownie, aby je zweryfikować.
Jeśli kontrola zakończy się powodzeniem, wszystko jest gotowe.

Gratulacje! Jak najszybciej przekażemy Ci opinię na temat Twojego wkładu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->