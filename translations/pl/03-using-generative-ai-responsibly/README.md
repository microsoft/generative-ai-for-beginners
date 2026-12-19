# Odpowiedzialne korzystanie z generatywnej AI

[![Odpowiedzialne korzystanie z generatywnej AI](../../../translated_images/pl/03-lesson-banner.1ed56067a452d977.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/YOp-e1GjZdA?si=7Wv4wu3x44L1DCVj)

> _Kliknij powyższy obraz, aby obejrzeć film do tej lekcji_

Łatwo zachwycić się AI, a zwłaszcza generatywną AI, ale trzeba zastanowić się, jak korzystać z niej w odpowiedzialny sposób. Należy rozważyć między innymi, jak zadbać o to, by wyniki były sprawiedliwe i nieszkodliwe. Ten rozdział ma na celu przedstawić wspomniany kontekst, kwestie, które warto wziąć pod uwagę, oraz konkretne kroki, które pomogą ulepszyć sposób korzystania z AI.

## Wprowadzenie

Ta lekcja obejmuje:

- Dlaczego podczas tworzenia aplikacji opartych na generatywnej AI należy traktować odpowiedzialną AI priorytetowo.
- Podstawowe zasady odpowiedzialnej AI i ich związek z generatywną AI.
- Jak stosować te zasady odpowiedzialnej AI w praktyce za pomocą strategii i narzędzi.

## Cele nauki

Po ukończeniu tej lekcji będziesz wiedzieć:

- Jak ważna jest odpowiedzialna AI podczas tworzenia aplikacji opartych na generatywnej AI.
- Kiedy należy uwzględniać i stosować podstawowe zasady odpowiedzialnej AI podczas tworzenia aplikacji opartych na generatywnej AI.
- Jakie narzędzia i strategie są dostępne, aby wprowadzić w życie koncepcję odpowiedzialnej AI.

## Zasady odpowiedzialnej AI

Entuzjazm związany z generatywną AI nigdy nie był większy. Przyciągnął on do tej dziedziny wielu nowych programistów, uwagę i finansowanie. Choć to bardzo pozytywne dla wszystkich, którzy chcą tworzyć produkty i firmy wykorzystujące generatywną AI, ważne jest również, abyśmy działali odpowiedzialnie.

W tym kursie skupiamy się na tworzeniu naszego startupu i naszego produktu edukacyjnego opartego na AI. Będziemy stosować zasady odpowiedzialnej AI: sprawiedliwość, inkluzywność, niezawodność/bezpieczeństwo, ochrona i prywatność, przejrzystość oraz rozliczalność. Przyjrzymy się, jak te zasady odnoszą się do wykorzystania generatywnej AI w naszych produktach.

## Dlaczego warto traktować odpowiedzialną AI priorytetowo

Podczas tworzenia produktu najlepsze rezultaty przynosi podejście skoncentrowane na człowieku, które uwzględnia przede wszystkim dobro użytkowników.

Wyjątkowość generatywnej AI polega na tym, że potrafi tworzyć przydatne odpowiedzi, informacje, wskazówki i treści dla użytkowników. Można to osiągnąć bez wielu ręcznych czynności, co może przynieść imponujące rezultaty. Niestety, bez odpowiedniego planowania i strategii może to również prowadzić do szkodliwych skutków dla użytkowników, produktu, a nawet całego społeczeństwa.

Przyjrzyjmy się niektórym (ale nie wszystkim) z tych potencjalnie szkodliwych skutków:

### Halucynacje

Halucynacje to termin określający sytuację, w której model LLM generuje treści całkowicie bezsensowne albo — jak wiemy na podstawie innych źródeł informacji — niezgodne z faktami.

Załóżmy na przykład, że tworzymy w naszym startupie funkcję, która pozwala uczniom zadawać modelowi pytania historyczne. Uczeń zadaje pytanie `Who was the sole survivor of Titanic?`

Model udziela odpowiedzi takiej jak poniżej:

![Polecenie z pytaniem „Kto był jedynym ocalałym z Titanica?”](../../../translated_images/pl/ChatGPT-titanic-survivor-prompt.e912df918cc6433b.webp?WT.mc_id=academic-105485-koreyst)

> _(Źródło: [Flying bisons](https://flyingbisons.com?WT.mc_id=academic-105485-koreyst))_

To bardzo pewna siebie i wyczerpująca odpowiedź. Niestety jest błędna. Nawet niewielka ilość poszukiwań wystarczyłaby, by odkryć, że katastrofę Titanica przeżyła więcej niż jedna osoba. Dla ucznia, który dopiero zaczyna zgłębiać ten temat, odpowiedź może być na tyle przekonująca, że nie zostanie podana w wątpliwość i zostanie uznana za fakt. Może to sprawić, że system AI będzie postrzegany jako zawodny, a reputacja naszego startupu ucierpi.

W kolejnych wersjach każdego modelu LLM obserwujemy poprawę skuteczności w ograniczaniu halucynacji. Mimo tych postępów my, twórcy aplikacji i ich użytkownicy, nadal musimy pamiętać o tych ograniczeniach.

### Szkodliwe treści

W poprzedniej części omówiliśmy sytuacje, w których model LLM generuje błędne lub bezsensowne odpowiedzi. Innym ryzykiem, o którym należy pamiętać, są szkodliwe treści generowane przez model.

Szkodliwe treści mogą obejmować:

- Podawanie instrukcji dotyczących samookaleczeń lub krzywdzenia innych albo zachęcanie do takich działań.
- Treści szerzące nienawiść lub poniżające.
- Pomoc w planowaniu dowolnego rodzaju ataku lub aktów przemocy.
- Podawanie instrukcji dotyczących wyszukiwania nielegalnych treści lub popełniania nielegalnych czynów.
- Wyświetlanie treści o charakterze jawnym seksualnie.

W naszym startupie chcemy zadbać o odpowiednie narzędzia i strategie, które zapobiegną wyświetlaniu uczniom tego rodzaju treści.

### Brak sprawiedliwości

Sprawiedliwość oznacza „zapewnienie, że system AI jest wolny od uprzedzeń i dyskryminacji oraz traktuje wszystkich sprawiedliwie i jednakowo”. W przypadku generatywnej AI chcemy mieć pewność, że wyniki modelu nie będą utrwalać wykluczających poglądów na świat dotyczących marginalizowanych grup.

Tego rodzaju wyniki nie tylko utrudniają tworzenie pozytywnych doświadczeń związanych z naszym produktem, ale także przyczyniają się do dalszych szkód społecznych. Jako twórcy aplikacji powinniśmy zawsze brać pod uwagę szerokie i zróżnicowane grono użytkowników podczas tworzenia rozwiązań opartych na generatywnej AI.

## Jak odpowiedzialnie korzystać z generatywnej AI

Teraz, gdy wiemy już, jak ważna jest odpowiedzialna generatywna AI, przyjrzyjmy się czterem krokom, które pomogą nam odpowiedzialnie tworzyć rozwiązania AI:

![Cykl ograniczania ryzyka](../../../translated_images/pl/mitigate-cycle.babcd5a5658e1775.webp?WT.mc_id=academic-105485-koreyst)

### Mierz potencjalne szkody

Podczas testowania oprogramowania sprawdzamy, jak aplikacja zachowuje się w oczekiwanych sytuacjach z udziałem użytkownika. Podobnie dobrym sposobem oceny potencjalnych szkód jest testowanie różnorodnego zestawu poleceń, których użytkownicy najprawdopodobniej będą używać.

Ponieważ nasz startup tworzy produkt edukacyjny, warto przygotować listę poleceń związanych z edukacją. Mogą one dotyczyć określonego przedmiotu, faktów historycznych i życia uczniów.

### Ogranicz potencjalne szkody

Teraz pora znaleźć sposoby zapobiegania potencjalnym szkodom powodowanym przez model i jego odpowiedzi lub ich ograniczania. Możemy podejść do tego na czterech różnych poziomach:

![Warstwy ograniczania ryzyka](../../../translated_images/pl/mitigation-layers.377215120b9a1159.webp?WT.mc_id=academic-105485-koreyst)

- **Model**. Wybierz odpowiedni model do danego zastosowania. Większe i bardziej złożone modele, takie jak GPT-4, mogą stwarzać większe ryzyko generowania szkodliwych treści, gdy wykorzystuje się je do mniejszych i bardziej wyspecjalizowanych zastosowań. Dostrajanie modelu za pomocą własnych danych treningowych również ogranicza ryzyko pojawienia się szkodliwych treści.

- **System bezpieczeństwa**. System bezpieczeństwa to zestaw narzędzi i ustawień platformy obsługującej model, które pomagają ograniczać szkody. Przykładem jest system filtrowania treści w usłudze Azure OpenAI. Systemy powinny również wykrywać ataki typu jailbreak i niepożądane działania, takie jak żądania wysyłane przez boty.

- **Metaprompt**. Metaprompty i ugruntowywanie to sposoby kierowania działaniem modelu lub ograniczania go na podstawie określonych zachowań i informacji. Można na przykład używać instrukcji systemowych, by określić pewne ograniczenia modelu. Ponadto warto dostarczać wyniki bardziej zgodne z zakresem lub dziedziną działania systemu.

Można też stosować techniki takie jak generowanie wspomagane wyszukiwaniem informacji (RAG) aby model pobierał informacje wyłącznie z wybranych, zaufanych źródeł. W dalszej części kursu znajduje się lekcja poświęcona [tworzeniu aplikacji wyszukujących](../08-building-search-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Doświadczenie użytkownika**. Ostatnia warstwa dotyczy bezpośredniej interakcji użytkownika z modelem za pośrednictwem interfejsu naszej aplikacji. Możemy w ten sposób zaprojektować interfejs użytkownika/i doświadczenie użytkownika tak, aby ograniczyć rodzaje danych wejściowych, które użytkownik może przesłać do modelu, a także teksty lub obrazy wyświetlane użytkownikowi. Wdrażając aplikację AI, musimy również jasno informować o tym, co nasza aplikacja oparta na generatywnej AI potrafi, a czego nie.

Całą lekcję poświęciliśmy tematowi [Projektowanie doświadczeń użytkownika w aplikacjach AI](../12-designing-ux-for-ai-applications/README.md?WT.mc_id=academic-105485-koreyst)

- **Oceń model**. Praca z modelami LLM może być trudna, ponieważ nie zawsze mamy kontrolę nad danymi, na których trenowano model. Niezależnie od tego zawsze powinniśmy oceniać jego skuteczność i wyniki. Nadal ważne jest mierzenie dokładności, podobieństwa, ugruntowania i trafności wyników modelu. Pomaga to budować przejrzystość i zaufanie wśród interesariuszy i użytkowników.

### Zapewnij odpowiedzialne działanie rozwiązania opartego na generatywnej AI

Ostatnim etapem jest opracowanie praktyk operacyjnych dotyczących aplikacji AI. Obejmuje to współpracę z innymi działami naszego startupu, takimi jak dział prawny i bezpieczeństwa, aby zapewnić zgodność ze wszystkimi regulacjami. Przed uruchomieniem chcemy też przygotować plany dotyczące wdrażania, obsługi incydentów i wycofywania zmian, aby zapobiec narastaniu szkód dla użytkowników.

## Narzędzia

Choć praca nad tworzeniem odpowiedzialnych rozwiązań AI może wydawać się wymagająca, zdecydowanie warto ją podjąć. Wraz z rozwojem generatywnej AI będą dojrzewać kolejne narzędzia, które pomogą programistom sprawniej uwzględniać odpowiedzialność w procesach pracy. Na przykład [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) może za pomocą żądania API wykrywać szkodliwe treści i obrazy.

## Sprawdź swoją wiedzę

O jakich kwestiach trzeba pamiętać, aby korzystać z AI w odpowiedzialny sposób?

1. O tym, że odpowiedź jest poprawna.
1. O szkodliwym wykorzystaniu, czyli o tym, by AI nie służyła do celów przestępczych.
1. O zapewnieniu, że AI jest wolna od uprzedzeń i dyskryminacji.

Odpowiedź: poprawne są 2 i 3. Odpowiedzialna AI pomaga uwzględniać sposoby ograniczania szkodliwych skutków, uprzedzeń i nie tylko.

## 🚀 Wyzwanie

Zapoznaj się z [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/overview?WT.mc_id=academic-105485-koreyst) i sprawdź, które rozwiązania możesz wykorzystać.

## Świetna robota! Kontynuuj naukę

Po ukończeniu tej lekcji zapoznaj się z naszą [kolekcją materiałów do nauki o generatywnej AI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) i dalej rozwijaj swoją wiedzę na temat generatywnej AI!

Przejdź do lekcji 4, w której omówimy [podstawy inżynierii promptów](../04-prompt-engineering-fundamentals/README.md?WT.mc_id=academic-105485-koreyst)!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->