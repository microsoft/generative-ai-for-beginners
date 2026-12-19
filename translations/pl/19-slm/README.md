# Wprowadzenie do małych modeli językowych w generatywnej sztucznej inteligencji dla początkujących
Generatywna sztuczna inteligencja to fascynująca dziedzina sztucznej inteligencji, która koncentruje się na tworzeniu systemów zdolnych do generowania nowych treści. Mogą to być teksty, obrazy, muzyka, a nawet całe wirtualne środowiska. Jednym z najbardziej ekscytujących zastosowań generatywnej sztucznej inteligencji są modele językowe.

## Czym są małe modele językowe?

Mały model językowy (SLM) to pomniejszony wariant dużego modelu językowego (LLM), wykorzystujący wiele zasad i technik architektonicznych stosowanych w LLM, a jednocześnie wymagający znacznie mniej mocy obliczeniowej. 

SLM-y to podzbiór modeli językowych zaprojektowanych do generowania tekstu przypominającego tekst tworzony przez człowieka. W przeciwieństwie do większych modeli, takich jak GPT-4, SLM-y są bardziej kompaktowe i wydajne, dzięki czemu sprawdzają się w zastosowaniach, w których zasoby obliczeniowe są ograniczone. Mimo mniejszych rozmiarów nadal mogą wykonywać różnorodne zadania. SLM-y są zwykle tworzone przez kompresowanie lub destylowanie LLM-ów, aby zachować znaczną część funkcjonalności i możliwości językowych modelu źródłowego. Zmniejszenie rozmiaru modelu ogranicza jego ogólną złożoność, zwiększając wydajność zarówno pod względem zużycia pamięci, jak i wymagań obliczeniowych. Mimo tych optymalizacji SLM-y nadal mogą wykonywać wiele zadań z zakresu przetwarzania języka naturalnego (NLP) takich jak:

- Generowanie tekstu: tworzenie spójnych zdań lub akapitów trafnych w danym kontekście.
- Uzupełnianie tekstu: przewidywanie i uzupełnianie zdań na podstawie podanego promptu.
- Tłumaczenie: przekładanie tekstu z jednego języka na inny.
- Podsumowywanie: skracanie długich tekstów do krótszych, łatwiejszych do przyswojenia podsumowań.

Choć wiąże się to z pewnymi kompromisami w zakresie wydajności lub głębi rozumienia w porównaniu z większymi modelami. 

## Jak działają małe modele językowe?
SLM-y są trenowane na ogromnych zbiorach danych tekstowych. Podczas trenowania poznają wzorce i struktury języka, co pozwala im generować tekst poprawny gramatycznie i odpowiedni do kontekstu. Proces trenowania obejmuje:

- Gromadzenie danych: zbieranie dużych zbiorów tekstów z różnych źródeł.
- Przetwarzanie wstępne: oczyszczanie i porządkowanie danych, aby przygotować je do trenowania.
- Trenowanie: wykorzystywanie algorytmów uczenia maszynowego do uczenia modelu rozumienia i generowania tekstu.
- Dostrajanie: modyfikowanie modelu w celu poprawy jego wydajności w określonych zadaniach.

Rozwój SLM-ów odpowiada na rosnące zapotrzebowanie na modele, które można wdrażać w środowiskach o ograniczonych zasobach, takich jak urządzenia mobilne czy platformy przetwarzania brzegowego, gdzie pełnowymiarowe LLM-y mogą być niepraktyczne ze względu na duże wymagania sprzętowe. Koncentrując się na wydajności, SLM-y równoważą osiągi z dostępnością, umożliwiając szersze zastosowanie w różnych dziedzinach.

![slm](../../../translated_images/pl/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Cele nauki

W tej lekcji chcemy przedstawić wiedzę na temat SLM-ów i połączyć ją z Microsoft Phi-3, aby poznać różne scenariusze dotyczące tekstu, obrazu i MoE.

Po zakończeniu tej lekcji powinieneś umieć odpowiedzieć na następujące pytania:

- Czym jest SLM?
- Czym różnią się SLM i LLM?
- Czym jest rodzina Microsoft Phi-3/3.5?
- Jak uruchomić wnioskowanie z użyciem rodziny Microsoft Phi-3/3.5?

Gotowi? Zaczynajmy. Porównania Phi-3/3.5 przedstawione poniżej nadal stanowią cele tej lekcji
nauki. Narzędzie [Foundry Local do diagnostyki tekstu](#foundry-local-text-diagnostic)
sprawdza osobny, zapisany w pamięci podręcznej model Phi; nie realizuje ćwiczeń dotyczących obrazu ani
mieszanki ekspertów.

## Różnice między dużymi modelami językowymi (LLM-ami) a małymi modelami językowymi (SLM-ami)

Zarówno LLM-y, jak i SLM-y opierają się na podstawowych zasadach probabilistycznego uczenia maszynowego i wykorzystują podobne podejścia w projektowaniu architektury, metodach trenowania, procesach generowania danych oraz technikach oceny modeli. Istnieje jednak kilka kluczowych czynników, które odróżniają te dwa typy modeli.

## Zastosowania małych modeli językowych

SLM-y mają wiele zastosowań, między innymi:

- Chatboty: zapewnianie obsługi klienta i prowadzenie rozmów z użytkownikami.
- Tworzenie treści: wspieranie autorów przez generowanie pomysłów, a nawet przygotowywanie całych artykułów.
- Edukacja: pomaganie uczniom w zadaniach pisemnych lub nauce nowych języków.
- Dostępność: tworzenie narzędzi dla osób z niepełnosprawnościami, takich jak systemy zamiany tekstu na mowę.

**Rozmiar**
  
Jedną z głównych różnic między LLM-ami a SLM-ami jest skala modeli. LLM-y, takie jak ChatGPT (GPT-4), mogą zawierać szacunkowo 1,76 biliona parametrów, podczas gdy modele SLM typu open source, takie jak Mistral 7B, zaprojektowano z dużo mniejszą liczbą parametrów — około 7 miliardów. Ta rozbieżność wynika przede wszystkim z różnic w architekturze modeli i procesach trenowania. Na przykład ChatGPT wykorzystuje mechanizm samouwagi w architekturze enkoder-dekoder, podczas gdy Mistral 7B stosuje uwagę z przesuwanym oknem, co umożliwia wydajniejsze trenowanie modelu opartego wyłącznie na dekoderze. Ta różnica architektoniczna ma istotny wpływ na złożoność i wydajność tych modeli.

**Rozumienie**

SLM-y są zwykle optymalizowane pod kątem działania w określonych dziedzinach, dzięki czemu są wyspecjalizowane, ale mogą mieć ograniczoną zdolność do szerokiego rozumienia kontekstu w wielu obszarach wiedzy. Z kolei LLM-y mają na celu symulowanie ludzkiej inteligencji w bardziej wszechstronny sposób. Trenowane na ogromnych, zróżnicowanych zbiorach danych, LLM-y są projektowane tak, aby dobrze działać w różnych dziedzinach, oferując większą wszechstronność i zdolność adaptacji. W konsekwencji LLM-y lepiej nadają się do szerszego zakresu zadań końcowych, takich jak przetwarzanie języka naturalnego i programowanie.

**Moc obliczeniowa**

Trenowanie i wdrażanie LLM-ów wymaga dużych zasobów, często także rozbudowanej infrastruktury obliczeniowej, w tym klastrów GPU na dużą skalę. Na przykład trenowanie modelu takiego jak ChatGPT od podstaw może wymagać tysięcy procesorów GPU przez dłuższy czas. Natomiast SLM-y, ze względu na mniejszą liczbę parametrów, są bardziej dostępne pod względem wymaganych zasobów obliczeniowych. Modele takie jak Mistral 7B można trenować i uruchamiać na komputerach lokalnych wyposażonych w umiarkowanie wydajne procesory GPU, choć trenowanie nadal wymaga wielu godzin pracy na kilku procesorach GPU.

**Uprzedzenia**

Uprzedzenia są znanym problemem LLM-ów, wynikającym przede wszystkim z charakteru danych treningowych. Modele te często bazują na surowych, ogólnodostępnych danych z internetu, które mogą niedostatecznie reprezentować lub błędnie przedstawiać niektóre grupy, zawierać niepoprawne etykiety albo odzwierciedlać uprzedzenia językowe wynikające z dialektów, różnic geograficznych i reguł gramatycznych. Ponadto złożoność architektury LLM-ów może nieumyślnie nasilać uprzedzenia, które mogą pozostać niezauważone bez starannego dostrajania. Z kolei SLM-y, trenowane na bardziej ograniczonych zbiorach danych dotyczących konkretnych dziedzin, są z natury mniej podatne na takie uprzedzenia, choć nie są na nie odporne.

**Wnioskowanie**

Mniejszy rozmiar SLM-ów zapewnia im znaczną przewagę pod względem szybkości wnioskowania, pozwalając wydajnie generować wyniki na lokalnym sprzęcie bez potrzeby intensywnego przetwarzania równoległego. Natomiast LLM-y, ze względu na swoje rozmiary i złożoność, często wymagają znacznych zasobów do obliczeń równoległych, aby osiągnąć akceptowalny czas wnioskowania. Wielu użytkowników korzystających jednocześnie z modelu dodatkowo wydłuża czas odpowiedzi LLM-ów, zwłaszcza przy wdrożeniu na dużą skalę.

Podsumowując, choć zarówno LLM-y, jak i SLM-y mają wspólne podstawy w uczeniu maszynowym, znacznie różnią się rozmiarem modelu, wymaganiami dotyczącymi zasobów, rozumieniem kontekstu, podatnością na uprzedzenia i szybkością wnioskowania. Różnice te odzwierciedlają ich przydatność w różnych zastosowaniach: LLM-y są bardziej wszechstronne, ale wymagają więcej zasobów, natomiast SLM-y oferują wydajność dostosowaną do konkretnych dziedzin przy mniejszych wymaganiach obliczeniowych.

***Uwaga: w tej lekcji omówimy SLM na przykładzie Microsoft Phi-3 / 3.5.***

## Przedstawiamy rodzinę / Phi-3.5

Rodzina Phi-3 / 3.5 jest przeznaczona głównie do zastosowań związanych z tekstem, obrazem i agentami (MoE) :

### Phi-3 / 3.5 Instruct

Przeznaczony głównie do generowania tekstu, uzupełniania rozmów i wyodrębniania informacji z treści itp.

**Phi-3-mini**

Model językowy o 3,8 mld parametrów był dostępny w Microsoft Foundry oraz rozpowszechniany za pośrednictwem Hugging Face i Ollama. Oferta hostowana przez Microsoft została już wycofana; dostępność pobieranych wag i lokalnych środowisk uruchomieniowych wymaga osobnej weryfikacji. Modele Phi-3 znacznie przewyższają modele językowe o tej samej i większej liczbie parametrów w kluczowych testach porównawczych (zobacz wyniki testów poniżej; wyższe wartości są lepsze). Phi-3-mini przewyższa modele dwukrotnie większe, a Phi-3-small i Phi-3-medium osiągają lepsze wyniki niż większe modele, w tym GPT-3.5.

**Phi-3-small i medium**

Phi-3-small, mający zaledwie 7 mld parametrów, przewyższa GPT-3.5T w różnych testach porównawczych dotyczących języka, rozumowania, programowania i matematyki.

Phi-3-medium z 14 mld parametrów kontynuuje ten trend i osiąga lepsze wyniki niż Gemini 1.0 Pro.

**Phi-3.5-mini**

Można uznać go za ulepszoną wersję Phi-3-mini. Liczba parametrów się nie zmieniła, ale poprawiono obsługę wielu języków (obsługa ponad 20 języków: arabskiego, chińskiego, czeskiego, duńskiego, niderlandzkiego, angielskiego, fińskiego, francuskiego, niemieckiego, hebrajskiego, węgierskiego, włoskiego, japońskiego, koreańskiego, norweskiego, polskiego, portugalskiego, rosyjskiego, hiszpańskiego, szwedzkiego, tajskiego, tureckiego i ukraińskiego) ​​oraz dodano lepszą obsługę długiego kontekstu.

Phi-3.5-mini z 3,8 mld parametrów przewyższa modele językowe o podobnym rozmiarze i dorównuje modelom dwukrotnie większym.

### Phi-3 / 3.5 Vision

Model Instruct Phi-3/3.5 można uznać za zdolność Phi do rozumienia, a Vision zapewnia Phi oczy, dzięki którym może poznawać świat.


**Phi-3-Vision**

Phi-3-vision, mający zaledwie 4,2 mld parametrów, kontynuuje ten trend i przewyższa większe modele, takie jak Claude-3 Haiku i Gemini 1.0 Pro V, w ogólnych zadaniach rozumowania wizualnego, OCR oraz rozumienia tabel i diagramów.


**Phi-3.5-Vision**

Phi-3.5-Vision jest również ulepszoną wersją Phi-3-Vision i dodaje obsługę wielu obrazów. Można uznać to za rozwinięcie możliwości widzenia: model potrafi nie tylko analizować obrazy, ale także wideo.

Phi-3.5-vision przewyższa większe modele, takie jak Claude-3.5 Sonnet i Gemini 1.5 Flash, w zadaniach OCR oraz rozumienia tabel i wykresów, a w zadaniach ogólnego rozumowania opartego na wiedzy wizualnej osiąga porównywalne wyniki. Obsługuje wejście wieloklatkowe, czyli rozumowanie na podstawie wielu obrazów wejściowych


### Phi-3.5-MoE

***Mieszanka ekspertów(MoE)*** umożliwia wstępne trenowanie modeli przy znacznie mniejszych nakładach obliczeniowych, co oznacza, że przy takim samym budżecie obliczeniowym jak w przypadku modelu gęstego można znacząco zwiększyć rozmiar modelu lub zbioru danych. W szczególności model MoE powinien osiągnąć podczas wstępnego trenowania taką samą jakość jak jego gęsty odpowiednik znacznie szybciej.

Phi-3.5-MoE składa się z 16 modułów eksperckich po 3,8 mld parametrów. Phi-3.5-MoE, mający zaledwie 6,6 mld aktywnych parametrów, osiąga poziom rozumowania, rozumienia języka i matematyki zbliżony do znacznie większych modeli

Możemy używać modelu z rodziny Phi-3/3.5 w różnych scenariuszach. W przeciwieństwie do LLM-ów Phi-3/3.5-mini lub Phi-3/3.5-Vision można wdrażać na urządzeniach brzegowych.


## Jak korzystać z modeli z rodziny/Phi-3.5

Chcemy używać Phi-3/3.5 w różnych scenariuszach. Następnie pokażemy, jak używać Phi-3/3.5 w zależności od scenariusza.

![phi3](../../../translated_images/pl/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Wnioskowanie za pośrednictwem interfejsów API w chmurze

**Modele Microsoft Foundry**

> **Uwaga:** Usługa GitHub Models została wycofana z końcem lipca 2026 r. [Modele Microsoft Foundry](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) stanowią jej bezpośredni zamiennik.

> **Blokada cyklu życia (weryfikacja na 11 grudnia 2026 r.):** Oferty hostowanych modeli Phi-3/3.5 zostały wycofane z Microsoft Foundry. Hostowane modele Phi-4, które je zastępują, zostaną wycofane **17 stycznia 2027 r.**, dlatego nie spełniają wymogu kursu dotyczącego daty **11 czerwca 2027 r.** przeglądu. Nie należy wdrażać ich jako zamienników na sześć miesięcy. Zobacz [przegląd cyklu życia dostawcy](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review).

Poniższe porównania przedstawiają pierwotne scenariusze dydaktyczne, a nie aktualne
zalecenia dotyczące wdrażania. Pobierane wagi, lokalne środowiska uruchomieniowe i hosting stron trzecich
podlegają odrębnym licencjom i zasadom wsparcia; żadna z tych opcji nie jest objęta certyfikacją wynikającą z daty
wycofania oferty hostowanej przez Microsoft.

- Demonstracja: porównanie efektów działania Phi-3-mini i Phi-3.5-mini w scenariuszach chińskojęzycznych

![phi3](../../../translated_images/pl/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/pl/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Ćwiczenia w chmurze dotyczące tekstu, obrazu i MoE pozostają zablokowane do czasu zweryfikowania obsługiwanej ścieżki hostingu Phi
na wymagany okres nauki. Model obsługujący wyłącznie tekst
nie może zastąpić modelu wizyjnego, a wnioskowanie z użyciem modelu gęstego nie demonstruje
MoE. Książka kucharska [Phi](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)
zawiera informacje o implementacji, ale jej przykłady również wymagają powyższej weryfikacji cyklu życia
i możliwości.


**NVIDIA NIM**

Oprócz katalogu modeli Microsoft Foundry dostępnego w chmurze można również użyć [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) do wykonania powiązanych wywołań. Możesz odwiedzić NVIDIA NIM, aby wykonać wywołania API rodziny Phi-3/3.5. NVIDIA NIM (mikrousługi wnioskowania NVIDIA) to zestaw przyspieszonych mikrousług wnioskowania zaprojektowanych tak, aby pomagać programistom we wdrażaniu modeli AI w różnych środowiskach, takich jak chmury, centra danych i stacje robocze.

Oto kilka kluczowych funkcji NVIDIA NIM:

- **Łatwość wdrażania:** NIM umożliwia wdrażanie modeli AI za pomocą jednego polecenia, co ułatwia integrację z istniejącymi przepływami pracy.
- **Zoptymalizowana wydajność:** Wykorzystuje wstępnie zoptymalizowane silniki wnioskowania NVIDIA, takie jak TensorRT i TensorRT-LLM, aby zapewnić niskie opóźnienia i wysoką przepustowość.
- **Skalowalność:** NIM obsługuje automatyczne skalowanie w Kubernetes, dzięki czemu skutecznie radzi sobie ze zmiennym obciążeniem.
- **Bezpieczeństwo i kontrola:** Organizacje mogą zachować kontrolę nad danymi i aplikacjami, samodzielnie hostując mikrousługi NIM we własnej, zarządzanej infrastrukturze.
- **Standardowe interfejsy API:** NIM udostępnia standardowe w branży interfejsy API, ułatwiając tworzenie i integrowanie aplikacji AI, takich jak chatboty, asystenci AI i inne.

NIM jest częścią NVIDIA AI Enterprise, którego celem jest uproszczenie wdrażania i operacjonalizacji modeli AI oraz zapewnienie ich wydajnego działania na procesorach graficznych NVIDIA.

- Demo: używanie NVIDIA NIM do wywoływania Phi-3.5-Vision-API  [[Kliknij ten link](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Uruchamianie Phi-3/3.5 lokalnie
Wnioskowanie w odniesieniu do Phi-3 lub dowolnego modelu językowego, takiego jak GPT-3, oznacza proces generowania odpowiedzi lub przewidywań na podstawie otrzymanych danych wejściowych. Gdy przekazujesz Phi-3 prompt lub pytanie, model wykorzystuje wytrenowaną sieć neuronową, aby wywnioskować najbardziej prawdopodobną i trafną odpowiedź, analizując wzorce i zależności w danych treningowych.

**Hugging Face Transformers**
Hugging Face Transformers to zaawansowana biblioteka przeznaczona do przetwarzania języka naturalnego (NLP) oraz innych zadań uczenia maszynowego. Oto kilka kluczowych informacji na jej temat:

1. **Wstępnie wytrenowane modele**: Udostępnia tysiące wstępnie wytrenowanych modeli do różnych zadań, takich jak klasyfikacja tekstu, rozpoznawanie nazwanych jednostek, odpowiadanie na pytania, podsumowywanie, tłumaczenie i generowanie tekstu.

2. **Interoperacyjność frameworków**: Biblioteka obsługuje wiele frameworków głębokiego uczenia, w tym PyTorch, TensorFlow i JAX. Dzięki temu możesz wytrenować model w jednym frameworku i używać go w innym.

3. **Możliwości multimodalne**: Oprócz NLP Hugging Face Transformers obsługuje również zadania z zakresu widzenia komputerowego (np. klasyfikację obrazów i wykrywanie obiektów) oraz przetwarzanie dźwięku (np. rozpoznawanie mowy i klasyfikację dźwięku).

4. **Łatwość obsługi**: Biblioteka udostępnia interfejsy API i narzędzia ułatwiające pobieranie i dostrajanie modeli, dzięki czemu jest dostępna zarówno dla początkujących, jak i ekspertów.

5. **Społeczność i zasoby**: Hugging Face ma aktywną społeczność oraz obszerną dokumentację, samouczki i przewodniki, które pomagają użytkownikom rozpocząć pracę i w pełni wykorzystać możliwości biblioteki.
[oficjalna dokumentacja](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) lub ich [repozytorium GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

To najczęściej stosowana metoda, ale wymaga też akceleracji GPU. W końcu scenariusze takie jak Vision i MoE wymagają wielu obliczeń, które na CPU będą przebiegać bardzo wolno, jeśli modele nie zostaną poddane kwantyzacji.


- Demo: używanie Transformer do wywoływania Phi-3.5-Instruct [Kliknij ten link](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: używanie Transformer do wywoływania Phi-3.5-Vision [Kliknij ten link](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: używanie Transformer do wywoływania Phi-3.5-MoE [Kliknij ten link](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) to platforma zaprojektowana z myślą o ułatwieniu lokalnego uruchamiania dużych modeli językowych (LLM) na własnym komputerze. Obsługuje różne modele, między innymi Llama 3.1, Phi 3, Mistral i Gemma 2. Platforma upraszcza ten proces, łącząc wagi modelu, konfigurację i dane w jednym pakiecie, co ułatwia użytkownikom dostosowywanie modeli i tworzenie własnych. Ollama jest dostępna dla systemów macOS, Linux i Windows. To świetne narzędzie, jeśli chcesz eksperymentować z LLM lub je wdrażać bez korzystania z usług chmurowych. Ollama to najprostsza metoda — wystarczy wykonać następujące polecenie.


```bash

ollama run phi3.5

```

### Diagnostyka tekstowa Foundry Local

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) wykonuje
wnioskowanie na Twoim sprzęcie, bez subskrypcji chmurowej ani klucza API modelu.
Początkowa instalacja, pobieranie modeli i pobieranie dostawców wykonawczych wymagają
połączenia z siecią i wystarczającej ilości miejsca na dysku. Dostawca **wykonawczy** to
komponent środowiska uruchomieniowego, który uruchamia model na procesorze CPU, GPU lub NPU.

Tę opcjonalną diagnostykę sprawdzono za pomocą CLI **0.14.0** i buforowanej wersji CPU
wariant **`Phi-4-mini-instruct-generic-cpu:5`**. Żądania zarówno przez CLI, jak i OpenAI SDK
zwróciły tekst. CLI [CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli?WT.mc_id=academic-105485-koreyst)
i [REST API](https://learn.microsoft.com/azure/foundry-local/reference/reference-rest?WT.mc_id=academic-105485-koreyst)
są w wersji zapoznawczej: ich dokumentacja dopuszcza wprowadzanie zmian niezgodnych z wcześniejszymi wersjami bez uprzedzenia.
**Nie potwierdzono sześciomiesięcznego okresu wsparcia.** Potraktuj to jako bieżącą diagnostykę tekstową
a nie jako ukończenie tej lekcji ani zamiennik laboratoriów w chmurze.

Zainstaluj środowisko uruchomieniowe, korzystając z [przewodnika konfiguracji Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).
Wykonaj poniższe czynności na komputerze lokalnym, a nie w Codespaces ani w kontenerze
deweloperskim. W CLI 0.14.0 sprawdź działający serwer i wybrany model:

```shell
foundry server status --output json
foundry model info phi-4-mini --output json
```

Jeśli żaden serwer nie działa, uruchom go poleceniem `foundry server start`. Jeśli wybrany
model nie znajduje się w pamięci podręcznej, najpierw sprawdź jego licencję, rozmiar do pobrania i obsługiwany
sprzęt. Pobieranie to odrębna, jawna operacja:

```shell
foundry model download phi-4-mini
```

Gdy model znajdzie się w pamięci podręcznej, wypróbuj krótkie żądanie. Pozwoli to sprawdzić generowanie, a nie
dokładność modelu ani okres jego wsparcia:

```shell
foundry complete phi-4-mini "Explain what a small language model is in one short sentence." --max-tokens 64 --temperature 0
```

Następnie użyj środowiska Python z kursu, w którym zainstalowano pakiet `openai` .
Uruchom z katalogu głównego repozytorium skrypt [diagnostyczny Pythona](../../../19-slm/python/foundrylocal-chat.py?WT.mc_id=academic-105485-koreyst):

```shell
python 19-slm/python/foundrylocal-chat.py phi-4-mini
```

Skrypt odczytuje aktualny adres loopback serwera oraz rzeczywisty identyfikator modelu
wybranego przez CLI. Nie pobiera modelu, nie uruchamia serwera ani nie używa danych uwierzytelniających do chmury.
Port może się zmieniać między uruchomieniami, więc nie kopiuj starego adresu.
Jeśli wybrany model nie znajduje się w pamięci podręcznej lub serwer nie jest gotowy, skrypt kończy działanie i wyświetla
wyjaśnienie.

Foundry Local używa `/v1/chat/completions` tutaj, a nie ścieżki chmurowej
`/openai/v1/responses` . Klucz zastępczy jest wymagany wyłącznie przez interfejs klienta OpenAI; nie jest tajnym kluczem Azure.
Sama podmiana punktu końcowego nie umożliwia przeniesienia ćwiczeń z kursu dotyczących historii Responses, embeddings, obrazów, hostowanych agentów ani dostrajania
. W tej diagnostyce nie zweryfikowano ćwiczeń dotyczących lokalnego widzenia komputerowego, MoE ani wykonywania narzędzi.
W tej diagnostyce nie zweryfikowano ćwiczeń dotyczących lokalnego widzenia komputerowego, MoE ani wykonywania narzędzi.
W tej diagnostyce nie zweryfikowano ćwiczeń dotyczących lokalnego widzenia komputerowego, MoE ani wykonywania narzędzi.

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) to wieloplatformowy akcelerator uczenia maszynowego do wnioskowania i trenowania. ONNX Runtime for Generative AI (GENAI) to zaawansowane narzędzie, które pomaga wydajnie uruchamiać modele generatywnej AI na różnych platformach. 

## Czym jest ONNX Runtime?
ONNX Runtime to projekt open source umożliwiający wydajne wnioskowanie z modeli uczenia maszynowego. Obsługuje modele w formacie Open Neural Network Exchange (ONNX) — standardzie reprezentowania modeli uczenia maszynowego. Wnioskowanie za pomocą ONNX Runtime może przyspieszyć działanie aplikacji dla użytkowników i obniżyć koszty. Obsługuje modele z frameworków głębokiego uczenia, takich jak PyTorch i TensorFlow,/Keras, a także z klasycznych bibliotek uczenia maszynowego, takich jak scikit-learn, LightGBM, XGBoost itp. ONNX Runtime jest zgodny z różnym sprzętem, sterownikami i systemami operacyjnymi oraz zapewnia optymalną wydajność, wykorzystując w razie potrzeby akceleratory sprzętowe, a także optymalizacje i transformacje grafów.

## Czym jest generatywna AI?
Generatywna AI odnosi się do systemów AI, które na podstawie danych treningowych potrafią generować nowe treści, takie jak tekst, obrazy lub muzyka. Przykładami są modele językowe, takie jak GPT-3, oraz modele generowania obrazów, takie jak Stable Diffusion. Biblioteka ONNX Runtime for GenAI udostępnia pętlę generatywnej AI dla modeli ONNX, obejmującą wnioskowanie za pomocą ONNX Runtime, przetwarzanie logits, wyszukiwanie i próbkowanie oraz zarządzanie pamięcią podręczną KV.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI rozszerza możliwości ONNX Runtime o obsługę modeli generatywnej AI. Oto kilka kluczowych funkcji:

- **Szeroka obsługa platform:** Działa na różnych platformach, w tym Windows, Linux, macOS, Android i iOS.
- **Obsługa modeli:** Obsługuje wiele popularnych modeli generatywnej AI, takich jak LLaMA, GPT-Neo, BLOOM i inne.
- **Optymalizacja wydajności:** Zawiera optymalizacje dla różnych akceleratorów sprzętowych, takich jak procesory graficzne NVIDIA i AMD oraz inne2.
- **Łatwość obsługi:** Udostępnia interfejsy API ułatwiające integrację z aplikacjami, dzięki czemu można generować tekst, obrazy i inne treści przy użyciu minimalnej ilości kodu
- Użytkownicy mogą wywołać wysokopoziomową metodę generate() albo uruchamiać każdą iterację modelu w pętli, generując po jednym tokenie i opcjonalnie aktualizując parametry generowania w jej trakcie.
- ONNX Runtime obsługuje również zachłanne wyszukiwanie/wiązki oraz próbkowanie TopP i TopK do generowania sekwencji tokenów, a także wbudowane przetwarzanie logits, takie jak kary za powtórzenia. Można też łatwo dodać własne funkcje oceniające.

## Pierwsze kroki
Aby rozpocząć pracę z ONNX Runtime for GENAI, wykonaj następujące czynności:

### Zainstaluj ONNX Runtime:
```Python
pip install onnxruntime
```
### Zainstaluj rozszerzenia Generative AI:
```Python
pip install onnxruntime-genai
```

### Uruchom model: Oto prosty przykład w Pythonie:
```Python
import onnxruntime_genai as og

model = og.Model('path_to_your_model.onnx')

tokenizer = og.Tokenizer(model)

input_text = "Hello, how are you?"

input_tokens = tokenizer.encode(input_text)

output_tokens = model.generate(input_tokens)

output_text = tokenizer.decode(output_tokens)

print(output_text) 
```
### Demo: używanie ONNX Runtime GenAI do wywoływania Phi-3.5-Vision


```python

import onnxruntime_genai as og

model_path = './Your Phi-3.5-vision-instruct ONNX Path'

img_path = './Your Image Path'

model = og.Model(model_path)

processor = model.create_multimodal_processor()

tokenizer_stream = processor.create_stream()

text = "Your Prompt"

prompt = "<|user|>\n"

prompt += "<|image_1|>\n"

prompt += f"{text}<|end|>\n"

prompt += "<|assistant|>\n"

image = og.Images.open(img_path)

inputs = processor(prompt, images=image)

params = og.GeneratorParams(model)

params.set_inputs(inputs)

params.set_search_options(max_length=3072)

generator = og.Generator(model, params)

while not generator.is_done():

    generator.compute_logits()
    
    generator.generate_next_token()

    new_token = generator.get_next_tokens()[0]
    
    output = tokenizer_stream.decode(new_token)
    
    print(tokenizer_stream.decode(new_token), end='', flush=True)

```


**Inne**

Oprócz metod referencyjnych ONNX Runtime, Ollama i Foundry Local możemy również przygotować odniesienia do modeli skwantyzowanych na podstawie metod referencyjnych udostępnianych przez różnych producentów. Na przykład z użyciem frameworka Apple MLX i Apple Metal, Qualcomm QNN z NPU, Intel OpenVINO z CPU/GPU itp. Więcej informacji znajdziesz w [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Więcej

Poznaliśmy podstawy rodziny Phi-3/3.5, ale aby dowiedzieć się więcej o SLM, potrzebujemy dodatkowej wiedzy. Odpowiedzi można znaleźć w Phi-3 Cookbook. Więcej informacji znajdziesz na stronie [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->