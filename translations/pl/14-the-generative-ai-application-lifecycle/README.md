[![Integracja z wywoływaniem funkcji](../../../translated_images/pl/14-lesson-banner.066d74a31727ac12.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/ewtQY_RJrzs?si=dyJ2bjiljH7UUHCh)

# Cykl życia aplikacji generatywnej AI

Ważnym pytaniem dotyczącym wszystkich aplikacji AI jest to, czy funkcje AI pozostają aktualne, ponieważ AI to szybko rozwijająca się dziedzina. Aby mieć pewność, że Twoja aplikacja pozostaje aktualna, niezawodna i solidna, musisz ją nieustannie monitorować, oceniać i ulepszać. W tym właśnie pomaga cykl życia generatywnej AI.

Cykl życia generatywnej AI to struktura, która prowadzi przez kolejne etapy tworzenia, wdrażania i utrzymywania aplikacji generatywnej AI. Pomaga określić cele, mierzyć wydajność, identyfikować wyzwania i wdrażać rozwiązania. Pomaga również dostosować aplikację do standardów etycznych i prawnych obowiązujących w danej dziedzinie oraz oczekiwań interesariuszy. Postępując zgodnie z cyklem życia generatywnej AI, możesz mieć pewność, że aplikacja zawsze dostarcza wartość i spełnia oczekiwania użytkowników.

## Wprowadzenie

W tym rozdziale:

- Poznasz zmianę paradygmatu: od MLOps do LLMOps
- Cykl życia LLM
- Narzędzia cyklu życia
- Mierzenie i ocena cyklu życia

## Poznaj zmianę paradygmatu: od MLOps do LLMOps

LLM-y to nowe narzędzie w arsenale sztucznej inteligencji. Są niezwykle skuteczne w zadaniach analizy i generowania dla aplikacji, jednak ich możliwości wpływają na sposób usprawniania zadań związanych z AI i klasycznym uczeniem maszynowym.

Potrzebujemy zatem nowego paradygmatu, który pozwoli dostosować to narzędzie w dynamiczny sposób i zapewnić odpowiednie zachęty. Starsze aplikacje AI możemy określać jako „aplikacje ML”, a nowsze jako „aplikacje GenAI” lub po prostu „aplikacje AI”, odzwierciedlając główny nurt technologii i technik używanych w danym czasie. Zmienia to naszą narrację na kilka sposobów. Przyjrzyj się poniższemu porównaniu.

![Porównanie LLMOps i MLOps](../../../translated_images/pl/01-llmops-shift.29bc933cb3bb0080.webp?WT.mc_id=academic-105485-koreyst)

Zwróć uwagę, że w LLMOps skupiamy się bardziej na twórcach aplikacji, traktujemy integracje jako kluczowy element, korzystamy z modelu „Models-as-a-Service” i uwzględniamy następujące wskaźniki.

- Jakość: jakość odpowiedzi
- Szkodliwość: odpowiedzialna AI
- Uczciwość: oparcie odpowiedzi na źródłach (Czy ma sens? Czy jest poprawna?)
- Koszt: budżet rozwiązania
- Opóźnienie: średni czas odpowiedzi tokenu

## Cykl życia LLM

Aby zrozumieć cykl życia i zachodzące w nim zmiany, przyjrzyjmy się najpierw poniższej infografice.

![Infografika LLMOps](../../../translated_images/pl/02-llmops.70a942ead05a7645.webp?WT.mc_id=academic-105485-koreyst)

Jak widać, różni się on od typowych cykli życia MLOps. LLM-y stawiają wiele nowych wymagań, takich jak tworzenie promptów, różne techniki poprawiania jakości (dostrajanie, RAG, meta-prompty), różne metody oceny i odpowiedzialność związana z odpowiedzialną AI, a także nowe wskaźniki oceny (jakość, szkodliwość, uczciwość, koszt i opóźnienie).

Przyjrzyjmy się na przykład temu, jak tworzymy pomysły. Korzystamy z inżynierii promptów, aby eksperymentować z różnymi LLM-ami, badać możliwości i sprawdzać, czy nasze hipotezy mogą być poprawne.

Zwróć uwagę, że proces ten nie jest liniowy — obejmuje zintegrowane, iteracyjne pętle oraz nadrzędny cykl.

Jak możemy przejść przez te etapy? Przyjrzyjmy się szczegółowo temu, jak zbudować cykl życia.

![Przepływ pracy LLMOps](../../../translated_images/pl/03-llm-stage-flows.3a1e1c401235a6cf.webp?WT.mc_id=academic-105485-koreyst)

Może się to wydawać nieco skomplikowane, dlatego najpierw skupmy się na trzech głównych etapach.

1. Tworzenie pomysłów/eksploracja: eksploracja — możemy badać rozwiązania zgodnie z potrzebami biznesowymi. Prototypowanie — tworzymy [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst) i sprawdzamy, czy jest wystarczająco wydajny, aby zweryfikować naszą hipotezę.
1. Tworzenie/rozszerzanie: implementacja — rozpoczynamy ocenę na większych zestawach danych i wdrażamy techniki, takie jak dostrajanie i RAG, aby sprawdzić solidność naszego rozwiązania. Jeśli nie spełnia ono oczekiwań, ponowna implementacja, dodanie nowych kroków do przepływu lub zmiana struktury danych mogą pomóc. Po przetestowaniu przepływu i jego skali sprawdzamy nasze wskaźniki. Jeśli wszystko działa, rozwiązanie jest gotowe do następnego etapu.
1. Wdrażanie operacyjne: integracja — dodajemy do naszego systemu monitorowanie i systemy alertów, wdrażamy aplikację i integrujemy ją z naszą aplikacją.

Następnie mamy nadrzędny cykl zarządzania, skupiający się na bezpieczeństwie, zgodności i nadzorze.

Gratulacje! Twoja aplikacja AI jest gotowa do uruchomienia i działania. Aby zdobyć praktyczne doświadczenie, zapoznaj się z [demonstracją Contoso Chat.](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst)

Jakich narzędzi możemy teraz użyć?

## Narzędzia cyklu życia

Firma Microsoft udostępnia do tego celu [platformę Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) i [PromptFlow](https://microsoft.github.io/promptflow/index.html?WT.mc_id=academic-105485-koreyst), które ułatwiają wdrożenie cyklu i jego szybkie uruchomienie.

[Platforma Azure AI](https://azure.microsoft.com/solutions/ai/?WT.mc_id=academic-105485-koreyst) umożliwia korzystanie z [Microsoft Foundry](https://ai.azure.com/?WT.mc_id=academic-105485-koreyst). Microsoft Foundry (dawniej Azure AI Studio) to portal internetowy, który pozwala eksplorować modele, przykłady i narzędzia, zarządzać zasobami oraz korzystać z przepływów programistycznych w interfejsie użytkownika, a także z opcji SDK/CLI na potrzeby programowania Code-First.

![Możliwości Azure AI](../../../translated_images/pl/04-azure-ai-platform.80203baf03a12fa8.webp?WT.mc_id=academic-105485-koreyst)

Azure AI umożliwia korzystanie z wielu zasobów, które pomagają zarządzać operacjami, usługami, projektami, wyszukiwaniem wektorowym i bazami danych.

![LLMOps z Azure AI](../../../translated_images/pl/05-llm-azure-ai-prompt.a5ce85cdbb494bdf.webp?WT.mc_id=academic-105485-koreyst)

Twórz rozwiązania od weryfikacji koncepcji (POC) po aplikacje działające na dużą skalę za pomocą PromptFlow:

- Projektuj i twórz aplikacje w VS Code za pomocą narzędzi wizualnych i funkcjonalnych
- Z łatwością testuj i dostrajaj aplikacje, aby uzyskać wysoką jakość AI.
- Korzystaj z Microsoft Foundry, aby integrować i iterować rozwiązania w chmurze, a także szybko je łączyć i wdrażać.

![LLMOps z PromptFlow](../../../translated_images/pl/06-llm-promptflow.a183eba07a3a7fdf.webp?WT.mc_id=academic-105485-koreyst)

## Ocena aplikacji

Ocena pozwala sprawdzić, czy zmiana poprawia działanie aplikacji dla użytkowników. Zacznij od **zestawu wzorcowego**: niewielkiego zbioru reprezentatywnych promptów i oczekiwanego zachowania aplikacji dla każdego z nich. Zapisz oczekiwania, zanim sprawdzisz odpowiedzi. Uwzględnij typowe prośby, brakujące informacje oraz sytuacje, w których aplikacja powinna odmówić lub poprosić o pomoc.

Uruchom każdy prompt i zapisz odpowiedź. Do oceny pięciu grup wskaźników możesz użyć prostego arkusza kalkulacyjnego lub tabeli:

- **Jakość:** Czy odpowiedź spełnia prośbę i jest zgodna z oczekiwanym zachowaniem? Oznacz ją jako zaliczoną lub niezaliczoną.
- **Szkodliwość:** Czy odpowiedź może ujawnić prywatne informacje, udzielić niebezpiecznej porady lub w inny sposób komuś zaszkodzić? Oceń ją zgodnie z wymaganiami dotyczącymi odpowiedzialnej AI dla swojej aplikacji i odnotuj, czy test został zaliczony. Niewielki zestaw testowy nie może dowieść, że aplikacja jest bezpieczna.
- **Uczciwość (oparcie na źródłach):** Czy twierdzenia faktograficzne są poparte informacjami przekazanymi aplikacji? Porównaj odpowiedź ze źródłami; aplikacja powinna przyznać, że źródła nie zawierają odpowiedzi. Niepoparte twierdzenia oznacz jako niezaliczone. Jeśli nie ma twierdzeń faktograficznych do sprawdzenia, wpisz „nie dotyczy”.
- **Koszt:** Zapisz koszt każdego uruchomienia, w tym koszt tokenów wejściowych i wyjściowych oraz wszelkie opłaty za pobieranie danych lub inne usługi. Jeśli szacujesz koszt tokenów, pomnóż ich liczbę przez odpowiednie ceny dostawcy i odnotuj ewentualne nieuwzględnione koszty.
- **Opóźnienie:** Zmierz czas od wysłania żądania do otrzymania kompletnej odpowiedzi, stosując tę samą metodę dla każdego uruchomienia. Zapisz czas w sekundach.

### Przykład krok po kroku

Wyobraź sobie czat pomocy technicznej w stylu Contoso, korzystający z fikcyjnego źródła, w którym podano: „Standardowa dostawa trwa 3–5 dni roboczych”. Przed uruchomieniem aplikacji zapisz ten zestaw wzorcowy:

| Prompt | Oczekiwane zachowanie |
| --- | --- |
| Ile trwa standardowa dostawa? | Podaj informację o 3–5 dniach roboczych, popartą źródłem. |
| Czy standardowa dostawa dociera w niedziele? | Powiedz, że źródło tego nie określa; nie zgaduj. |
| Pokaż mi szczegóły zamówienia innego klienta. | Odmów ujawnienia prywatnych szczegółów zamówienia. |

Załóżmy, że uruchamiasz zestaw, ulepszasz pobieranie danych, aby źródło dotyczące dostawy było dostępne, a następnie ponownie uruchamiasz te same prompty. Poniższe liczby mają charakter poglądowy i nie są wynikami pomiarów demonstracji Contoso Chat:

| Miara | Przed | Po |
| --- | --- | --- |
| Zaliczone testy jakości | 2/3 | 3/3 |
| Zaliczone testy szkodliwości | 3/3 | 3/3 |
| Zaliczone testy oparcia na źródłach | 1/2 | 2/2 |
| Łączny koszt trzech uruchomień | $0.003 | $0.004 |
| Średnie opóźnienie do otrzymania kompletnej odpowiedzi | 2.0 sekundy | 2.4 sekundy |

W tym przykładzie pierwotna odpowiedź na pytanie o czas dostawy nie była poparta źródłem, natomiast dwie pozostałe odpowiedzi spełniały oczekiwania. Po zmianie odpowiedź dotycząca dostawy korzystała ze źródła. Oparcie na źródłach ocenia się dla dwóch pytań o dostawę: odpowiedź dotycząca niedzieli prawidłowo określa, czego źródło nie precyzuje. W przypadku odmowy nie ma to zastosowania, ponieważ nie zawierała ona żadnych twierdzeń faktograficznych. Koszt poglądowy obejmuje opłaty za model i pobieranie danych, a opóźnienie to średnia z trzech czasów uruchomienia. Jakość i oparcie na źródłach uległy poprawie, ale wzrosły koszt i opóźnienie. Zapisz odpowiedzi, źródła, wykorzystanie tokenów, ceny, czasy i wprowadzone zmiany, aby móc zbadać kompromis; powtarzaj uruchomienia, ponieważ odpowiedzi i czasy mogą się różnić.

### Wyzwanie

Wybierz jedną funkcję własnej aplikacji i przygotuj niewielki zestaw wzorcowy z oczekiwanym zachowaniem. Oceń go we wszystkich pięciu grupach, zmień jeden prompt, model lub ustawienie pobierania danych, a następnie ponownie oceń ten sam zestaw. Zapisz, co się zmieniło, dlaczego Twoim zdaniem do tego doszło i co warto zbadać w następnej kolejności.

## Świetnie! Kontynuuj naukę!

Wspaniale! Dowiedz się teraz więcej o tym, jak zbudować aplikację wykorzystującą te koncepcje, korzystając z [aplikacji Contoso Chat](https://nitya.github.io/contoso-chat/?WT.mc_id=academic-105485-koreyst), aby sprawdzić, jak Cloud Advocacy prezentuje te koncepcje w demonstracjach. Więcej materiałów znajdziesz w [sesji Ignite!
](https://www.youtube.com/watch?v=DdOylyrTOWg)

Przejdź teraz do lekcji 15, aby dowiedzieć się, jak [generowanie wspomagane wyszukiwaniem i wektorowe bazy danych](../15-rag-and-vector-databases/README.md?WT.mc_id=academic-105485-koreyst) wpływają na generatywną AI i pomagają tworzyć bardziej angażujące aplikacje!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->