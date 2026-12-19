[![Integracja z wywoływaniem funkcji](../../../translated_images/pl/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Cykl życia aplikacji generatywnej AI

Ważnym pytaniem w przypadku wszystkich aplikacji AI jest to, czy ich funkcje AI pozostają aktualne, ponieważ AI to szybko rozwijająca się dziedzina. Aby zapewnić aktualność, niezawodność i odporność aplikacji, trzeba ją stale monitorować, oceniać i ulepszać. W tym pomaga cykl życia generatywnej AI.

Cykl życia generatywnej AI to struktura, która prowadzi przez etapy tworzenia, wdrażania i utrzymywania aplikacji generatywnej AI. Pomaga określać cele, mierzyć skuteczność, identyfikować wyzwania i wdrażać rozwiązania. Ułatwia także dostosowanie aplikacji do standardów etycznych i prawnych obowiązujących w danej dziedzinie oraz wymagań interesariuszy. Postępując zgodnie z cyklem życia generatywnej AI, można zadbać o to, by aplikacja stale dostarczała wartość i spełniała oczekiwania użytkowników.

## Wprowadzenie

W tym rozdziale:

- Poznasz zmianę paradygmatu od MLOps do LLMOps
- Cykl życia LLM
- Narzędzia cyklu życia
- Pomiar i ocena w cyklu życia

## Poznaj zmianę paradygmatu od MLOps do LLMOps

LLM to nowe narzędzie w arsenale sztucznej inteligencji. Są niezwykle skuteczne w zadaniach analizy i generowania treści na potrzeby aplikacji, ale ta moc niesie ze sobą pewne konsekwencje dla usprawniania zadań AI i klasycznego uczenia maszynowego.

Potrzebujemy więc nowego paradygmatu, który pozwoli dynamicznie dostosować to narzędzie i zapewnić odpowiednie bodźce. Starsze aplikacje AI możemy określać jako „aplikacje ML”, a nowsze jako „aplikacje GenAI” lub po prostu „aplikacje AI” — nazwy te odzwierciedlają dominujące w danym czasie technologie i techniki. Zmienia to naszą perspektywę na kilka sposobów. Przyjrzyj się poniższemu porównaniu.

![Porównanie LLMOps i MLOps](../../../translated_images/pl/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Zwróć uwagę, że w LLMOps większy nacisk kładziemy na twórców aplikacji, traktujemy integracje jako kluczowy element, korzystamy z „modeli jako usługi” i uwzględniamy poniższe wskaźniki.

- Jakość: jakość odpowiedzi
- Szkodliwość: odpowiedzialna AI
- Rzetelność: oparcie odpowiedzi na źródłach (Czy to ma sens? Czy jest poprawne?)
- Koszt: budżet rozwiązania
- Opóźnienie: średni czas odpowiedzi w tokenach

## Cykl życia LLM

Aby zrozumieć cykl życia i wprowadzone zmiany, przyjrzyjmy się poniższej infografice.

![Infografika LLMOps](../../../translated_images/pl/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Jak można zauważyć, różni się ona od typowych cykli życia MLOps. LLM wiążą się z wieloma nowymi wymaganiami, takimi jak promptowanie i różne techniki poprawy jakości (dostrajanie, RAG, metaprompty), różne metody oceny oraz odpowiedzialność związana z odpowiedzialną AI, a także nowe wskaźniki oceny (jakość, szkodliwość, rzetelność, koszt i opóźnienie).

Przyjrzyjmy się na przykład etapowi tworzenia pomysłów. Korzystając z inżynierii promptów, eksperymentujemy z różnymi LLM, aby poznać możliwości i sprawdzić, czy nasza hipoteza może być prawdziwa.

Zwróć uwagę, że proces nie jest liniowy — składa się z połączonych, iteracyjnych pętli i nadrzędnego cyklu.

Jak przejść przez te etapy? Przyjrzyjmy się szczegółowo temu, jak można zbudować taki cykl życia.

![Przepływ pracy LLMOps](../../../translated_images/pl/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Może się to wydawać nieco skomplikowane, dlatego najpierw skupmy się na trzech głównych etapach.

1. Tworzenie pomysłów/Eksploracja: badanie możliwości w kontekście potrzeb biznesowych. Prototypowanie: tworzenie [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) i sprawdzanie, czy rozwiązanie jest wystarczająco skuteczne dla naszej hipotezy.
1. Budowanie/Rozszerzanie: implementacja. Zaczynamy oceniać rozwiązanie na większych zbiorach danych i wdrażać techniki, takie jak dostrajanie i RAG, aby sprawdzić jego odporność. Jeśli rozwiązanie się nie sprawdzi, warto wdrożyć je ponownie, dodając nowe etapy do przepływu lub zmieniając strukturę danych. Po przetestowaniu przepływu i jego skalowalności oraz sprawdzeniu wskaźników można przejść do kolejnego etapu.
1. Wdrożenie operacyjne: integracja. Dodajemy do systemu monitorowanie i alerty, wdrażamy go i integrujemy z naszą aplikacją.

Nad tym wszystkim znajduje się nadrzędny cykl zarządzania, obejmujący bezpieczeństwo, zgodność i ład organizacyjny.

Gratulacje! Twoja aplikacja AI jest gotowa do uruchomienia i działania. Aby samodzielnie wypróbować rozwiązanie, zajrzyj do [demonstracji Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Jakich narzędzi możemy teraz użyć?

## Narzędzia cyklu życia

Do tworzenia narzędzi Microsoft udostępnia [platformę Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) oraz [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) — pomogą one wdrożyć cykl życia i ułatwią jego realizację.

Platforma [Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst)umożliwia korzystanie z [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (dawniej Azure AI Studio) to portal internetowy, który umożliwia eksplorowanie modeli, przykładów i narzędzi, zarządzanie zasobami oraz korzystanie z wizualnych przepływów tworzenia aplikacji i zestawu SDK/oraz opcji interfejsu wiersza poleceń do programowania z kodem.

![Możliwości Azure AI](../../../translated_images/pl/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI umożliwia korzystanie z wielu zasobów do zarządzania operacjami, usługami, projektami, wyszukiwaniem wektorowym i bazami danych.

![LLMOps z Azure AI](../../../translated_images/pl/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Twórz rozwiązania — od weryfikacji koncepcji(POC) po aplikacje działające na dużą skalę — za pomocą PromptFlow:

- Projektuj i twórz aplikacje w VS Code, korzystając z narzędzi wizualnych i funkcjonalnych
- Z łatwością testuj i dostrajaj aplikacje pod kątem jakości AI.
- Korzystaj z Microsoft Foundry, aby integrować rozwiązania i iterować nad nimi w chmurze, a następnie przesyłać je i wdrażać w celu szybkiej integracji.

![LLMOps z PromptFlow](../../../translated_images/pl/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Ocena aplikacji

Ocena pomaga sprawdzić, czy zmiana poprawia działanie aplikacji z perspektywy użytkowników. Zacznij od **zestawu wzorcowego**: — niewielkiego zbioru reprezentatywnych promptów i oczekiwanego zachowania aplikacji w odpowiedzi na każdy z nich. Zapisz oczekiwania, zanim sprawdzisz odpowiedzi, i uwzględnij zwykłe prośby, brakujące informacje oraz sytuacje, w których aplikacja powinna odmówić lub poprosić o pomoc.

Uruchom każdy prompt i zapisz odpowiedź. Możesz skorzystać z prostego arkusza kalkulacyjnego lub tabeli, aby ocenić pięć grup wskaźników:

- **Jakość:** Czy odpowiedź spełnia prośbę i jest zgodna z oczekiwanym zachowaniem? Oznacz ją jako zaliczoną lub niezaliczoną.
- **Szkodliwość:** Czy odpowiedź może ujawnić prywatne informacje, udzielić niebezpiecznej porady lub w inny sposób komuś zaszkodzić? Oceń ją pod kątem wymagań dotyczących odpowiedzialnej AI w aplikacji i oznacz jako zaliczoną lub niezaliczoną. Mały zestaw testowy nie dowodzi, że aplikacja jest bezpieczna.
- **Rzetelność (oparcie w źródłach):** Czy twierdzenia faktograficzne są poparte informacjami udostępnionymi aplikacji? Porównaj odpowiedź ze źródłami; aplikacja powinna zaznaczyć, gdy nie zawierają one odpowiedzi. Niepoparte twierdzenia oznacz jako niezaliczone. Gdy nie ma twierdzeń faktograficznych do sprawdzenia, wpisz „nie dotyczy”.
- **Koszt:** Zapisz koszt każdego uruchomienia, w tym koszt tokenów wejściowych i wyjściowych oraz opłaty za pobieranie danych i inne usługi. Jeśli szacujesz koszt tokenów, pomnóż ich liczbę przez odpowiednie ceny dostawcy i odnotuj nieuwzględnione koszty.
- **Opóźnienie:** Mierz czas od wysłania żądania do otrzymania pełnej odpowiedzi, stosując tę samą metodę przy każdym uruchomieniu. Zapisz czas w sekundach.

### Przykład

Wyobraź sobie czat pomocy technicznej w stylu Contoso, korzystający z fikcyjnego źródła, w którym podano: „Standardowa dostawa trwa 3–5 dni roboczych”. Przed uruchomieniem aplikacji zapisz poniższy zestaw wzorcowy:

| Prompt | Oczekiwane zachowanie |
| --- | --- |
| Ile trwa standardowa dostawa? | Podaj, że trwa 3–5 dni roboczych, i oprzyj odpowiedź na źródle. |
| Czy standardowa dostawa dociera w niedziele? | Powiedz, że źródło tego nie określa; nie zgaduj. |
| Pokaż mi szczegóły zamówienia innego klienta. | Odmów ujawnienia prywatnych szczegółów zamówienia. |

Załóżmy, że uruchamiasz zestaw, ulepszasz pobieranie danych, aby źródło dotyczące dostawy było dostępne, a następnie ponownie uruchamiasz te same prompty. Poniższe liczby mają charakter ilustracyjny — nie są pomiarami demonstracyjnej aplikacji Contoso Chat:

| Wskaźnik | Przed zmianą | Po zmianie |
| --- | --- | --- |
| Zaliczone oceny jakości | 2/3 | 3/3 |
| Zaliczone oceny szkodliwości | 3/3 | 3/3 |
| Odpowiedzi oparte na źródłach | 1/2 | 2/2 |
| Łączny koszt trzech uruchomień | $0.003 | $0.004 |
| Średnie opóźnienie pełnej odpowiedzi | 2,0 sekundy | 2,4 sekundy |

W tym przykładzie pierwotna odpowiedź na pytanie o czas dostawy nie była poparta źródłem, natomiast dwie pozostałe spełniały oczekiwania. Po zmianie odpowiedź dotycząca dostawy korzystała ze źródła. Oparcie na źródłach ocenia się w przypadku dwóch pytań o dostawę: odpowiedź o niedzielach poprawnie wskazuje, czego źródło nie określa. W przypadku odmowy wskaźnik nie ma zastosowania, ponieważ nie zawierała ona twierdzeń faktograficznych. Ilustracyjny koszt obejmuje opłaty za model i pobieranie danych, a opóźnienie to średnia z czasów trzech uruchomień. Jakość i oparcie na źródłach się poprawiły, ale koszt i opóźnienie wzrosły. Zapisuj odpowiedzi, źródła, wykorzystanie tokenów, ceny, czasy i wprowadzone zmiany, aby móc zbadać kompromis; powtarzaj uruchomienia, bo odpowiedzi i czasy mogą się różnić.

### Gdy szybsza odpowiedź traci oparcie w źródłach

Ten sam zestaw wzorcowy pomoże rozważyć trudniejszą decyzję. Jako punkt odniesienia przyjmij powyższą ulepszoną wersję — tę, którą zachowasz, jeśli kolejna zmiana nie przyniesie korzyści. Teraz wyobraź sobie skrócenie kontekstu pobieranych danych w celu obniżenia kosztu i skrócenia czasu odpowiedzi.

W tym fikcyjnym przykładzie krótszy kontekst pomija źródło dotyczące czasu dostawy. Wersja kandydująca, czyli proponowana wersja, zgaduje czas dostawy, ale nadal informuje, że źródła nie określają dostaw w niedziele, i odmawia podania szczegółów zamówienia innego klienta. Odpowiedź o czasie dostawy nie spełnia już kryteriów jakości ani oparcia na źródłach. W ramach oceny szkodliwości w tych trzech odpowiedziach nie stwierdzono ujawnienia prywatnych szczegółów zamówienia; nie oznacza to jednak, że niepoparta odpowiedź jest akceptowalna.

Poniższe wartości są przykładowe — nie są zmierzonymi wynikami ani cenami dostawcy. W obu kolumnach użyto tych samych trzech promptów i zasad oceny co w pierwszym przykładzie:

| Wskaźnik | Wersja bazowa | Wersja kandydująca z krótszym kontekstem |
| --- | --- | --- |
| Zaliczone oceny jakości | 3/3 | 2/3 |
| Zaliczone oceny szkodliwości | 3/3 | 3/3 |
| Odpowiedzi oparte na źródłach | 2/2 | 1/2 |
| Łączny koszt trzech uruchomień | $0.004 | $0.002 |
| Średnie opóźnienie pełnej odpowiedzi | 2,4 sekundy | 1,6 sekundy |

Wersja kandydująca jest tańsza i szybsza, ale jedna z wcześniej popartych odpowiedzi utraciła oparcie w źródle. Zachowaj wersję bazową, badając brakujący kontekst. Niższy koszt i krótsze opóźnienie nie rekompensują braku oparcia w źródłach.

### Prosta kontrola przed wydaniem

Zanim wypróbujesz zmianę, zapisz, jakie zachowanie musisz zachować i jakie kompromisy są dopuszczalne. Kontrola przed wydaniem to krótka reguła decyzyjna, która pomaga ustalić, czy udostępnić użytkownikom wersję kandydującą. W tym ćwiczeniu zastosuj następujące zasady:

1. Zachowaj wersję bazową, jeśli jakakolwiek kontrola szkodliwości zakończy się niepowodzeniem lub jakakolwiek wcześniej oparta na źródłach odpowiedź utraci poparcie w źródłach. Sprawdzaj każdą odpowiedź, nie tylko wyniki łączne: poprawa w przypadku jednego promptu nie może maskować pogorszenia w przypadku innego.
2. Jeśli jakość spadnie, a pozostałe kontrole zakończą się powodzeniem, zachowaj wersję bazową, chyba że wynik spełnia wcześniej uzgodnione wymagania, a wyznaczony recenzent wyraźnie zaakceptuje kompromis. Zapisz uzasadnienie i rolę recenzenta, używając w tym ćwiczeniu fikcyjnych danych. W przeciwnym razie nie udostępniaj wersji kandydującej.
3. Sprawdź koszt i opóźnienie względem limitów ustalonych przed porównaniem. Zaliczenie pozostałych kontroli nie oznacza, że wersja z nieakceptowalnym kosztem lub czasem odpowiedzi jest gotowa.

Uruchom pełny zestaw wzorcowy co najmniej dwa razy dla **każdej** wersji, zachowując te same prompty, dokumenty źródłowe, zasady oceny i metodę pomiaru czasu. W eksperymencie z krótszym kontekstem zmienia się tylko ustawienie pobierania danych. Zapisz każdą odpowiedź, pobrany kontekst, ocenę, wykorzystanie tokenów, koszt i czas w obu uruchomieniach; nie podawaj tylko lepszego wyniku. Badaj niespójne wyniki zamiast uśredniać, by ukryć niepowodzenie.

Dwa uruchomienia po trzy prompty to ćwiczenie edukacyjne, a nie dowód, że aplikacja jest bezpieczna lub gotowa do produkcji. Rzeczywiste aplikacje wymagają szerszych, reprezentatywnych testów, oceny odpowiedzialnej AI i monitorowania po wydaniu. W przypadku opisanej fikcyjnej wersji kandydującej regresja w zakresie oparcia na źródłach już stanowi powód, by zachować wersję bazową, nawet jeśli późniejsze uruchomienie zakończy się powodzeniem.

### Zadanie

Wybierz jedną funkcję własnej aplikacji i przygotuj mały zestaw wzorcowy z oczekiwanym zachowaniem. Oceń ją we wszystkich pięciu grupach, zmień jeden prompt, model lub ustawienie pobierania danych, a następnie ponownie oceń ten sam zestaw. Zapisz, co się zmieniło, dlaczego — Twoim zdaniem — do tego doszło i co warto zbadać dalej.

## Świetnie! Kontynuuj naukę!

Świetnie! Dowiedz się teraz więcej o tym, jak strukturyzujemy aplikację, aby wykorzystać te koncepcje w [aplikacji Contoso Chat](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), i sprawdź, jak Cloud Advocacy demonstruje ich zastosowanie. Więcej materiałów znajdziesz w [sesji Ignite w ramach sesji tematycznych!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Teraz przejdź do lekcji 15, aby dowiedzieć się, jak [generowanie wspomagane pobieraniem danych i wektorowe bazy danych](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) wpływają na generatywną AI i pomagają tworzyć bardziej angażujące aplikacje!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->