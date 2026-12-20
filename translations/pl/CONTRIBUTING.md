# Współtworzenie

Ten projekt zachęca do współtworzenia i zgłaszania sugestii. Większość wkładów wymaga od Ciebie
wyrażenia zgody na Umowę licencyjną współtwórcy (CLA) potwierdzającą, że masz prawo do
i faktycznie przyznajesz nam prawa do wykorzystania Twojego wkładu. Szczegółowe informacje znajdziesz pod adresem
<https://cla.microsoft.com>.

> Ważne: tłumacząc tekst w tym repozytorium, nie używaj tłumaczenia maszynowego. Tłumaczenia będą weryfikowane przez społeczność, dlatego zgłaszaj się do tłumaczenia wyłącznie na języki, którymi biegle władasz.

Po przesłaniu pull requesta bot CLA automatycznie ustali, czy musisz
dostarczyć CLA, i odpowiednio oznaczy PR (np. etykietą lub komentarzem). Wystarczy postępować zgodnie z
instrukcjami przekazanymi przez bota. Wystarczy zrobić to raz we wszystkich repozytoriach korzystających z naszej umowy CLA.

## Kodeks postępowania

W tym projekcie obowiązuje [Kodeks postępowania Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Więcej informacji znajdziesz w [FAQ dotyczących Kodeksu postępowania](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) lub kontaktując się pod adresem [opencode@microsoft.com](mailto:opencode@microsoft.com) w razie dodatkowych pytań lub uwag.

## Pytanie lub problem?

Nie zgłaszaj w serwisie GitHub problemów dotyczących ogólnego wsparcia. Lista GitHub służy do zgłaszania próśb o dodanie funkcji i raportów o błędach. Dzięki temu możemy łatwiej śledzić rzeczywiste problemy lub błędy w kodzie i oddzielić ogólną dyskusję od dyskusji o samym kodzie.

## Literówki, problemy, błędy i współtworzenie

Przesyłając jakiekolwiek zmiany do repozytorium Generative AI for Beginners, stosuj się do poniższych zaleceń.

* Przed wprowadzeniem zmian zawsze utwórz fork repozytorium na swoim koncie
* Nie łącz wielu zmian w jednym pull requeście. Na przykład poprawki błędów i aktualizacje dokumentacji przesyłaj w osobnych PR-ach
* Jeśli w pull requeście występują konflikty scalania, przed wprowadzeniem zmian zaktualizuj lokalną gałąź main, aby odpowiadała zawartości głównego repozytorium
* Jeśli przesyłasz tłumaczenie, utwórz jeden PR obejmujący wszystkie przetłumaczone pliki, ponieważ nie akceptujemy niekompletnych tłumaczeń treści
* Jeśli zgłaszasz poprawkę literówki lub dokumentacji, w razie potrzeby możesz połączyć zmiany w jednym PR

## Zakres redakcyjny i produkty innych firm

Ten program nauczania koncentruje się na technologiach Microsoft i neutralnych względem dostawców otwartych standardach. Współtworzone materiały powinny mieć jasno określony cel edukacyjny i nie mogą służyć przede wszystkim wprowadzaniu ani promowaniu komercyjnego produktu innej firmy, hostowanej usługi, routera modeli, zestawu SDK, serwera MCP ani innej oferty konkretnego dostawcy.

Oprogramowanie open source i zależności innych firm można wymieniać, jeśli są niezbędne do wyjaśnienia otwartego standardu lub scenariusza interoperacyjności, są przedstawione neutralnie i nie stanowią głównego tematu produktu ani hostowanego punktu końcowego danego dostawcy. Jeśli proponowany przez Ciebie wkład obejmuje produkt lub usługę konkretnego dostawcy, przed przesłaniem pull requesta zgłoś problem i uzyskaj zgodę opiekunów projektu.

Współtwórcy muszą ujawnić wszelkie istotne powiązania z produktem lub usługą wymienioną we wkładzie, w tym zatrudnienie, własność, sponsoring lub inne relacje. Nie zamieszczaj niepopartych dowodami twierdzeń dotyczących cen, wydajności, bezpieczeństwa, prywatności ani porównań. Przykłady możliwe do uruchomienia nie mogą domyślnie przesyłać danych osób uczących się ani wykonywać publicznych działań za pośrednictwem zewnętrznej usługi innej firmy.

## Ogólne wskazówki dotyczące pisania

- Upewnij się, że wszystkie adresy URL są ujęte w nawiasy kwadratowe, po których następują nawiasy okrągłe, bez dodatkowych spacji wokół nich ani wewnątrz nich `[]()`.
- Upewnij się, że każdy link względny (czyli link do innych plików i folderów w repozytorium) zaczyna się od `./` wskazującego plik lub folder znajdujący się w bieżącym katalogu roboczym albo `../` wskazującego plik lub folder znajdujący się w nadrzędnym katalogu roboczym.
- Upewnij się, że każdy link względny (czyli link do innych plików i folderów w repozytorium) ma identyfikator śledzenia (np. `?` lub `&` następnie `wt.mc_id=` lub `WT.mc_id=`) na końcu. Linki prowadzące do wygenerowanego `translations/` katalogu nie wymagają identyfikatorów śledzenia, ale nadal muszą prowadzić do istniejących plików.
- Upewnij się, że każdy adres URL z następujących domen _github.com, microsoft.com, visualstudio.com, aka.ms i azure.com_ ma identyfikator śledzenia (np. `?` lub `&` następnie `wt.mc_id=` lub `WT.mc_id=`) na końcu.
- Upewnij się, że linki nie zawierają oznaczeń lokalizacji językowej konkretnego kraju (np. `/en-us/` lub `/en/`).
- Upewnij się, że wszystkie obrazy są zapisane w folderze `./images` .
- Upewnij się, że nazwy obrazów są opisowe i składają się z angielskich liter, cyfr oraz łączników.

## Przepływy pracy GitHub

Informacje o konfiguracji eksportu do PDF i utrzymywaniu zależności TypeScript znajdziesz w sekcji
[Narzędzia repozytorium](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Po przesłaniu pull requesta uruchomione zostaną cztery różne przepływy pracy, które sprawdzą zgodność z powyższymi zasadami.
Postępuj zgodnie z instrukcjami podanymi tutaj, aby przejść kontrole przepływu pracy.

- [Sprawdź, czy ścieżki względne nie są uszkodzone](#check-broken-relative-paths)
- [Sprawdź, czy ścieżki mają identyfikator śledzenia](#check-paths-have-tracking)
- [Sprawdź, czy adresy URL mają identyfikator śledzenia](#check-urls-have-tracking)
- [Sprawdź, czy adresy URL nie zawierają oznaczeń lokalizacji](#check-urls-dont-have-locale)

### Sprawdź, czy ścieżki względne nie są uszkodzone

Ten przepływ pracy sprawdza, czy każda ścieżka względna w plikach działa.
To repozytorium jest wdrożone w usłudze GitHub Pages, dlatego podczas wpisywania linków łączących poszczególne elementy zachowaj szczególną ostrożność, aby nie kierować nikogo w niewłaściwe miejsce.

Aby sprawdzić, czy linki działają prawidłowo, użyj VS Code.

Na przykład po wskazaniu dowolnego linku w plikach pojawi się monit z możliwością przejścia do niego przez naciśnięcie **ctrl + kliknięcie**

![Zrzut ekranu przedstawiający otwieranie linków w VS Code](../../translated_images/pl/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Jeśli klikniesz link i nie zadziała on lokalnie, z pewnością spowoduje to niepowodzenie przepływu pracy i nie będzie działać w GitHub.

Aby rozwiązać ten problem, spróbuj wpisać link z pomocą VS Code.

Podczas wpisywania `./` lub `../` VS Code wyświetli monit z dostępnymi opcjami pasującymi do wpisanego tekstu.

![Zrzut ekranu przedstawiający wybór ścieżki względnej w VS Code](../../translated_images/pl/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Przejdź do ścieżki, klikając żądany plik lub folder, a będziesz mieć pewność, że ścieżka nie jest uszkodzona.

Po dodaniu prawidłowej ścieżki względnej zapisz i wypchnij zmiany. Przepływ pracy uruchomi się ponownie, aby je zweryfikować.
Jeśli kontrola zakończy się pomyślnie, wszystko jest gotowe.

### Sprawdź, czy ścieżki mają identyfikator śledzenia

Ten przepływ pracy sprawdza, czy ścieżki względne mają identyfikatory śledzenia, z wyjątkiem linków do katalogu `translations/` . Kontrola uszkodzonych ścieżek nadal sprawdza te docelowe ścieżki tłumaczeń.
To repozytorium jest wdrożone w usłudze GitHub Pages, dlatego musimy śledzić przechodzenie między różnymi plikami i folderami.

Aby sprawdzić, czy ścieżki względne zawierają identyfikator śledzenia, sprawdź, czy na ich końcu znajduje się następujący tekst `?wt.mc_id=` .
Jeśli zostanie on dodany do ścieżek względnych, kontrola zakończy się pomyślnie.

W przeciwnym razie może pojawić się następujący błąd.

![Zrzut ekranu komentarza z kontroli GitHub informującego o braku identyfikatora śledzenia w ścieżkach](../../translated_images/pl/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Aby rozwiązać ten problem, otwórz ścieżkę pliku wskazaną przez przepływ pracy i dodaj identyfikator śledzenia na końcu ścieżek względnych.

Po dodaniu identyfikatora śledzenia zapisz i wypchnij zmiany. Przepływ pracy uruchomi się ponownie, aby je zweryfikować.
Jeśli kontrola zakończy się pomyślnie, wszystko jest gotowe.

### Sprawdź, czy adresy URL mają identyfikator śledzenia

Ten przepływ pracy sprawdza, czy każdy adres URL w sieci zawiera identyfikator śledzenia.
To repozytorium jest dostępne dla wszystkich, dlatego należy śledzić dostęp, aby wiedzieć, skąd pochodzi ruch.

Aby sprawdzić, czy adresy URL zawierają identyfikator śledzenia, sprawdź, czy na ich końcu znajduje się następujący tekst `?wt.mc_id=` .
Jeśli zostanie on dodany do adresów URL, kontrola zakończy się pomyślnie.

W przeciwnym razie może pojawić się następujący błąd.

![Zrzut ekranu komentarza z kontroli GitHub informującego o braku identyfikatora śledzenia w adresach URL](../../translated_images/pl/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Aby rozwiązać ten problem, otwórz ścieżkę pliku wskazaną przez przepływ pracy i dodaj identyfikator śledzenia na końcu adresów URL.

Po dodaniu identyfikatora śledzenia zapisz i wypchnij zmiany. Przepływ pracy uruchomi się ponownie, aby je zweryfikować.
Jeśli kontrola zakończy się pomyślnie, wszystko jest gotowe.

### Sprawdź, czy adresy URL nie zawierają oznaczeń lokalizacji

Ten przepływ pracy sprawdza, czy adresy URL w sieci nie zawierają oznaczeń lokalizacji językowej konkretnego kraju.
To repozytorium jest dostępne dla osób na całym świecie, dlatego upewnij się, że adresy URL nie zawierają oznaczeń lokalizacji Twojego kraju.

Aby sprawdzić, czy adresy URL nie zawierają oznaczeń lokalizacji kraju, sprawdź, czy występuje w nich następujący tekst `/en-us/` lub `/en/` ani żadne inne oznaczenie lokalizacji językowej w adresie URL.
Jeśli nie występuje ono w adresach URL, kontrola zakończy się pomyślnie.

W przeciwnym razie może pojawić się następujący błąd.

![Zrzut ekranu komentarza z kontroli GitHub informującego o oznaczeniu lokalizacji kraju](../../translated_images/pl/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Aby rozwiązać ten problem, otwórz ścieżkę pliku wskazaną przez przepływ pracy i usuń oznaczenie lokalizacji kraju z adresów URL.

Po usunięciu oznaczenia lokalizacji kraju zapisz i wypchnij zmiany. Przepływ pracy uruchomi się ponownie, aby je zweryfikować.
Jeśli kontrola zakończy się pomyślnie, wszystko jest gotowe.

Gratulacje! Wkrótce skontaktujemy się z Tobą i przekażemy opinię na temat Twojego wkładu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->