# Wprowadzenie do małych modeli językowych dla początkujących w generatywnej AI
Generatywna AI to fascynująca dziedzina sztucznej inteligencji, która koncentruje się na tworzeniu systemów zdolnych do generowania nowych treści. Mogą to być teksty, obrazy, muzyka, a nawet całe środowiska wirtualne. Jednym z najbardziej ekscytujących zastosowań generatywnej AI są modele językowe.

## Czym są małe modele językowe?

Mały model językowy (SLM) to pomniejszona wersja dużego modelu językowego (LLM), która wykorzystuje wiele zasad i technik architektonicznych stosowanych w LLM-ach, a jednocześnie wymaga znacznie mniej zasobów obliczeniowych. 

SLM-y to podzbiór modeli językowych zaprojektowanych do generowania tekstu przypominającego tekst pisany przez człowieka. W przeciwieństwie do ich większych odpowiedników, takich jak GPT-4, SLM-y są bardziej kompaktowe i wydajne, dzięki czemu idealnie nadają się do zastosowań, w których zasoby obliczeniowe są ograniczone. Mimo mniejszych rozmiarów nadal mogą wykonywać różnorodne zadania. SLM-y są zazwyczaj tworzone przez kompresję lub destylację LLM-ów, tak aby zachować znaczną część funkcjonalności i możliwości językowych pierwotnego modelu. Zmniejszenie rozmiaru modelu ogranicza jego ogólną złożoność, dzięki czemu SLM-y wydajniej wykorzystują pamięć i wymagają mniej zasobów obliczeniowych. Pomimo tych optymalizacji SLM-y nadal mogą wykonywać wiele zadań związanych z przetwarzaniem języka naturalnego (NLP):

- Generowanie tekstu: Tworzenie spójnych zdań lub akapitów, które są odpowiednie w danym kontekście.
- Uzupełnianie tekstu: Przewidywanie i uzupełnianie zdań na podstawie podanego polecenia.
- Tłumaczenie: Przekładanie tekstu z jednego języka na inny.
- Streszczanie: Skracanie długich tekstów do zwięzłych, łatwiejszych w odbiorze streszczeń.

Wiąże się to jednak z pewnymi kompromisami w zakresie wydajności lub głębi rozumienia w porównaniu z ich większymi odpowiednikami. 

## Jak działają małe modele językowe?
SLM-y są trenowane na ogromnych zbiorach danych tekstowych. Podczas treningu uczą się wzorców i struktur języka, co pozwala im generować tekst poprawny gramatycznie i odpowiedni w danym kontekście. Proces treningu obejmuje:

- Gromadzenie danych: Zbieranie dużych zbiorów tekstów z różnych źródeł.
- Wstępne przetwarzanie: Oczyszczanie i porządkowanie danych, aby nadawały się do treningu.
- Trening: Wykorzystanie algorytmów uczenia maszynowego do nauczenia modelu rozumienia i generowania tekstu.
- Dostrajanie: Dostosowanie modelu w celu poprawy jego wydajności w konkretnych zadaniach.

Rozwój SLM-ów odpowiada na rosnące zapotrzebowanie na modele, które można wdrażać w środowiskach o ograniczonych zasobach, takich jak urządzenia mobilne lub platformy przetwarzania brzegowego, gdzie pełnowymiarowe LLM-y mogą być niepraktyczne ze względu na wysokie wymagania sprzętowe. Koncentrując się na wydajności, SLM-y łączą skuteczność z dostępnością, umożliwiając szersze zastosowanie w różnych dziedzinach.

![slm](../../../translated_images/pl/slm.4058842744d0444a.webp?WT.mc_id=academic-105485-koreyst)

## Cele nauki

W tej lekcji chcemy wprowadzić podstawowe informacje o SLM-ach i połączyć je z Microsoft Phi-3, aby poznać różne zastosowania związane z treściami tekstowymi, wizją komputerową i MoE.

Po zakończeniu tej lekcji powinieneś umieć odpowiedzieć na następujące pytania:

- Czym jest SLM?
- Czym różni się SLM od LLM?
- Czym jest rodzina Microsoft Phi-3/3.5?
- Jak uruchamiać wnioskowanie za pomocą rodziny Microsoft Phi-3/3.5?

Gotowy? Zaczynajmy.

## Różnice między dużymi modelami językowymi (LLM) a małymi modelami językowymi (SLM)

Zarówno LLM-y, jak i SLM-y opierają się na podstawowych zasadach probabilistycznego uczenia maszynowego oraz stosują podobne podejścia do projektowania architektury, metod treningu, procesów generowania danych i technik oceny modeli. Istnieje jednak kilka kluczowych czynników, które je od siebie odróżniają.

## Zastosowania małych modeli językowych

SLM-y mają szeroki zakres zastosowań, między innymi:

- Chatboty: Zapewnianie obsługi klienta i prowadzenie rozmów z użytkownikami.
- Tworzenie treści: Wspomaganie autorów przez generowanie pomysłów lub nawet przygotowywanie całych artykułów.
- Edukacja: Pomoc uczniom i studentom w pisaniu prac lub nauce nowych języków.
- Dostępność: Tworzenie narzędzi dla osób z niepełnosprawnościami, takich jak systemy zamiany tekstu na mowę.

**Rozmiar**
  
Główna różnica między LLM-ami a SLM-ami dotyczy skali modeli. LLM-y, takie jak ChatGPT (GPT-4), mogą zawierać szacunkowo 1,76 biliona parametrów, podczas gdy modele SLM o otwartym kodzie źródłowym, takie jak Mistral 7B, są projektowane z użyciem znacznie mniejszej liczby parametrów — około 7 miliardów. Ta rozbieżność wynika przede wszystkim z różnic w architekturze modeli i procesach treningu. Na przykład ChatGPT wykorzystuje mechanizm samo-uwagi w architekturze enkoder-dekoder, podczas gdy Mistral 7B stosuje uwagę z przesuwanym oknem, co umożliwia wydajniejszy trening modelu składającego się wyłącznie z dekodera. Różnice architektoniczne mają istotny wpływ na złożoność i wydajność tych modeli.

**Rozumienie**

SLM-y są zazwyczaj optymalizowane pod kątem wydajności w konkretnych dziedzinach. Dzięki temu są wysoce wyspecjalizowane, ale mogą mieć ograniczone możliwości szerokiego rozumienia kontekstu w wielu obszarach wiedzy. LLM-y mają natomiast na celu symulowanie inteligencji podobnej do ludzkiej na bardziej kompleksowym poziomie. Trenowane na ogromnych, zróżnicowanych zbiorach danych, są projektowane tak, aby dobrze sprawdzać się w wielu dziedzinach, oferując większą wszechstronność i zdolność adaptacji. W rezultacie LLM-y lepiej nadają się do szerszego zakresu zadań dalszego przetwarzania, takich jak przetwarzanie języka naturalnego i programowanie.

**Obliczenia**

Trenowanie i wdrażanie LLM-ów wymaga dużych zasobów, często w tym rozbudowanej infrastruktury obliczeniowej, takiej jak klastry GPU na dużą skalę. Na przykład wytrenowanie modelu takiego jak ChatGPT od zera może wymagać tysięcy GPU przez dłuższy czas. SLM-y, ze względu na mniejszą liczbę parametrów, są łatwiej dostępne pod względem wymaganych zasobów obliczeniowych. Modele takie jak Mistral 7B można trenować i uruchamiać na lokalnych maszynach z kartami GPU o umiarkowanej wydajności, choć sam trening nadal wymaga wielu godzin pracy na wielu GPU.

**Uprzedzenia**

Uprzedzenia są znanym problemem w przypadku LLM-ów, wynikającym głównie z charakteru danych treningowych. Modele te często korzystają z surowych, ogólnodostępnych danych z internetu, które mogą pomijać lub błędnie przedstawiać niektóre grupy, zawierać nieprawidłowe etykiety albo odzwierciedlać uprzedzenia językowe wynikające z dialektów, różnic geograficznych i reguł gramatycznych. Ponadto złożoność architektur LLM-ów może nieumyślnie nasilać uprzedzenia, które mogą pozostać niezauważone bez starannego dostrajania. Z kolei SLM-y, trenowane na bardziej ograniczonych zbiorach danych dotyczących konkretnych dziedzin, są z natury mniej podatne na takie uprzedzenia, choć nie są na nie całkowicie odporne.

**Wnioskowanie**

Mniejsze rozmiary SLM-ów zapewniają im znaczną przewagę pod względem szybkości wnioskowania, umożliwiając wydajne generowanie wyników na lokalnym sprzęcie bez konieczności rozbudowanego przetwarzania równoległego. LLM-y ze względu na swój rozmiar i złożoność często wymagają znacznych zasobów obliczeniowych do przetwarzania równoległego, aby osiągnąć akceptowalny czas wnioskowania. Obecność wielu równoczesnych użytkowników dodatkowo wydłuża czas odpowiedzi LLM-ów, zwłaszcza przy wdrożeniu na dużą skalę.

Podsumowując, choć zarówno LLM-y, jak i SLM-y opierają się na podstawach uczenia maszynowego, znacznie różnią się rozmiarem modelu, zapotrzebowaniem na zasoby, rozumieniem kontekstu, podatnością na uprzedzenia i szybkością wnioskowania. Różnice te wpływają na ich przydatność w różnych zastosowaniach: LLM-y są bardziej wszechstronne, ale wymagają więcej zasobów, natomiast SLM-y zapewniają wydajność dostosowaną do konkretnych dziedzin przy mniejszych wymaganiach obliczeniowych.

***Uwaga: W tej lekcji przedstawimy SLM-y na przykładzie Microsoft Phi-3 / 3.5.***

## Przedstawiamy rodzinę Phi-3 / Phi-3.5

Rodzina Phi-3 / 3.5 jest przeznaczona głównie do zastosowań związanych z tekstem, wizją komputerową oraz agentami (MoE):

### Phi-3 / 3.5 Instruct

Przeznaczona głównie do generowania tekstu, uzupełniania rozmów, wyodrębniania informacji z treści itp.

**Phi-3-mini**

Model językowy o 3,8 mld parametrów jest dostępny w Microsoft Foundry, Hugging Face i Ollama. W kluczowych testach porównawczych modele Phi-3 osiągają znacznie lepsze wyniki niż modele językowe o takiej samej lub większej liczbie parametrów (wyniki testów znajdują się poniżej; wyższe wartości oznaczają lepsze rezultaty). Phi-3-mini przewyższa modele dwukrotnie większe, a Phi-3-small i Phi-3-medium osiągają lepsze wyniki niż większe modele, w tym GPT-3.5.

**Phi-3-small i medium**

Model Phi-3-small, mający zaledwie 7 mld parametrów, osiąga lepsze wyniki niż GPT-3.5T w różnych testach dotyczących języka, rozumowania, programowania i matematyki.

Phi-3-medium z 14 mld parametrów kontynuuje ten trend i osiąga lepsze wyniki niż Gemini 1.0 Pro.

**Phi-3.5-mini**

Można go uznać za ulepszoną wersję Phi-3-mini. Liczba parametrów pozostaje bez zmian, ale model lepiej obsługuje wiele języków (obsługuje ponad 20 języków: arabski, chiński, czeski, duński, niderlandzki, angielski, fiński, francuski, niemiecki, hebrajski, węgierski, włoski, japoński, koreański, norweski, polski, portugalski, rosyjski, hiszpański, szwedzki, tajski, turecki, ukraiński) ​​i lepiej radzi sobie z długim kontekstem.

Phi-3.5-mini z 3,8 mld parametrów osiąga lepsze wyniki niż modele językowe o takim samym rozmiarze i dorównuje modelom dwukrotnie większym.

### Phi-3 / 3.5 Vision

Model Instruct z rodziny Phi-3/3.5 można uznać za zdolność Phi do rozumienia, a Vision daje Phi oczy, dzięki którym może rozumieć świat.


**Phi-3-Vision**

Phi-3-vision, mający zaledwie 4,2 mld parametrów, kontynuuje ten trend i osiąga lepsze wyniki niż większe modele, takie jak Claude-3 Haiku i Gemini 1.0 Pro V, w ogólnych zadaniach rozumowania wizualnego, OCR oraz rozumienia tabel i diagramów.


**Phi-3.5-Vision**

Phi-3.5-Vision to również ulepszona wersja Phi-3-Vision, która dodaje obsługę wielu obrazów. Można uznać ją za udoskonalenie możliwości widzenia: model potrafi nie tylko oglądać obrazy, ale także filmy.

Phi-3.5-vision osiąga lepsze wyniki niż większe modele, takie jak Claude-3.5 Sonnet i Gemini 1.5 Flash, w zadaniach OCR oraz rozumienia tabel i wykresów, a w ogólnych zadaniach rozumowania opartego na wiedzy wizualnej im dorównuje. Obsługuje dane wejściowe w postaci wielu klatek, czyli umożliwia wnioskowanie na podstawie wielu obrazów wejściowych.


### Phi-3.5-MoE

***Mieszanka ekspertów (MoE)*** umożliwia wstępne trenowanie modeli przy znacznie mniejszym zapotrzebowaniu na moc obliczeniową. Oznacza to, że przy takim samym budżecie obliczeniowym jak w przypadku gęstego modelu można znacznie zwiększyć rozmiar modelu lub zbioru danych. W szczególności podczas wstępnego treningu model MoE powinien osiągnąć tę samą jakość co jego gęsty odpowiednik znacznie szybciej.

Phi-3.5-MoE składa się z 16 modułów eksperckich po 3,8 mld parametrów. Phi-3.5-MoE, mający zaledwie 6,6 mld aktywnych parametrów, osiąga poziom rozumowania, rozumienia języka i matematyki zbliżony do znacznie większych modeli.

Możemy używać modeli z rodziny Phi-3/3.5 zależnie od konkretnego zastosowania. W przeciwieństwie do LLM-ów modele Phi-3/3.5-mini lub Phi-3/3.5-Vision można wdrażać na urządzeniach brzegowych.


## Jak korzystać z modeli z rodziny Phi-3/3.5

Chcemy używać Phi-3/3.5 w różnych zastosowaniach. W dalszej części pokażemy, jak korzystać z Phi-3/3.5 w zależności od konkretnego zastosowania.

![phi3](../../../translated_images/pl/phi3.655208c3186ae381.webp?WT.mc_id=academic-105485-koreyst)

### Wnioskowanie za pośrednictwem interfejsów API w chmurze

**Modele Microsoft Foundry**

> **Uwaga:** GitHub Models został wycofany z końcem lipca 2026 r. [Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst) jest jego bezpośrednim następcą.

> **Uwaga:** Cała rodzina Phi-3/3.5 (warianty Instruct, Vision i MoE) została wycofana z katalogu Microsoft Foundry Models 2025-08-30. Zamiast niej użyj tam `Phi-4` (Instruct) lub `Phi-4-mini-instruct` — przykłady Phi-3/3.5 poniżej nadal działają za pośrednictwem Hugging Face, Ollama, ONNX Runtime i NVIDIA NIM.

Microsoft Foundry Models oferuje teraz następców z rodziny Phi-4. Korzystając z przykładów dotyczących interfejsu API w chmurze, zamiast wycofanych modeli Phi-3/3.5 użyj `Phi-4` lub `Phi-4-mini-instruct`.

- Demo: Porównanie efektów działania Phi-3-mini i Phi-3.5-mini w scenariuszach chińskojęzycznych

![phi3](../../../translated_images/pl/gh1.126c6139713b622b.webp?WT.mc_id=academic-105485-koreyst)

![phi35](../../../translated_images/pl/gh2.07d7985af66f178d.webp?WT.mc_id=academic-105485-koreyst)


**Microsoft Foundry**

Jeśli chcesz korzystać z modeli wizyjnych (multimodalnych) w chmurze, użyj obecnie dostępnego `Phi-4-multimodal-instruct` za pośrednictwem Microsoft Foundry zamiast wycofanych modeli Phi-3/3.5 Vision; do zadań tekstowych użyj `Phi-4` lub `Phi-4-mini-instruct`. Model Phi-3.5 MoE został wycofany z Microsoft Foundry, więc jeśli chcesz z nim poeksperymentować, skorzystaj z innych opcji opisanych w tej lekcji (na przykład Hugging Face). Jeśli chcesz dowiedzieć się, jak wywoływać modele Phi za pośrednictwem Microsoft Foundry, przeczytaj Phi Cookbook [Kliknij ten link](https://github.com/microsoft/PhiCookBook/blob/main/md/02.QuickStart/AzureAIFoundry_QuickStart.md?WT.mc_id=academic-105485-koreyst)


**NVIDIA NIM**

Oprócz katalogu Microsoft Foundry Models dostępnego w chmurze możesz również użyć [NVIDIA NIM](https://developer.nvidia.com/nim?WT.mc_id=academic-105485-koreyst) do wykonywania powiązanych wywołań. Odwiedź NVIDIA NIM, aby wykonywać wywołania API modeli z rodziny Phi-3/3.5. NVIDIA NIM (NVIDIA Inference Microservices) to zestaw przyspieszonych mikrousług wnioskowania, które pomagają deweloperom wydajnie wdrażać modele AI w różnych środowiskach, w tym w chmurach, centrach danych i stacjach roboczych.

Oto niektóre kluczowe funkcje NVIDIA NIM:

- **Łatwość wdrażania:** NIM umożliwia wdrażanie modeli AI za pomocą jednego polecenia, co ułatwia integrację z istniejącymi przepływami pracy.
- **Zoptymalizowana wydajność:** Wykorzystuje wstępnie zoptymalizowane silniki wnioskowania NVIDIA, takie jak TensorRT i TensorRT-LLM, aby zapewnić niskie opóźnienia i wysoką przepustowość.
- **Skalowalność:** NIM obsługuje automatyczne skalowanie w Kubernetes, dzięki czemu skutecznie radzi sobie ze zmiennym obciążeniem.
- **Bezpieczeństwo i kontrola:** Organizacje mogą zachować kontrolę nad swoimi danymi i aplikacjami, samodzielnie hostując mikrousługi NIM we własnej zarządzanej infrastrukturze.
- **Standardowe interfejsy API:** NIM udostępnia standardowe w branży interfejsy API, ułatwiając tworzenie i integrowanie aplikacji AI, takich jak chatboty, asystenci AI i inne.

NIM jest częścią NVIDIA AI Enterprise, której celem jest uproszczenie wdrażania i operacjonalizacji modeli AI oraz zapewnienie ich wydajnego działania na procesorach graficznych NVIDIA.

- Demo: Używanie NVIDIA NIM do wywołania Phi-3.5-Vision-API  [[Kliknij ten link](./python/Phi-3-Vision-Nividia-NIM.ipynb?WT.mc_id=academic-105485-koreyst)]


### Uruchamianie Phi-3/3.5 lokalnie
Wnioskowanie w przypadku Phi-3 lub dowolnego modelu językowego, takiego jak GPT-3, odnosi się do procesu generowania odpowiedzi lub przewidywań na podstawie otrzymanych danych wejściowych. Gdy przekazujesz Phi-3 polecenie lub pytanie, model wykorzystuje wytrenowaną sieć neuronową, aby wywnioskować najbardziej prawdopodobną i trafną odpowiedź, analizując wzorce i zależności w danych, na których został wytrenowany.

**Hugging Face Transformer**
Hugging Face Transformers to zaawansowana biblioteka zaprojektowana do przetwarzania języka naturalnego (NLP) i innych zadań związanych z uczeniem maszynowym. Oto kilka najważniejszych informacji na jej temat:

1. **Wstępnie wytrenowane modele**: Udostępnia tysiące wstępnie wytrenowanych modeli, których można używać do różnych zadań, takich jak klasyfikacja tekstu, rozpoznawanie nazwanych jednostek, odpowiadanie na pytania, podsumowywanie, tłumaczenie i generowanie tekstu.

2. **Współdziałanie z frameworkami**: Biblioteka obsługuje wiele frameworków głębokiego uczenia, w tym PyTorch, TensorFlow i JAX. Dzięki temu można wytrenować model w jednym frameworku i używać go w innym.

3. **Możliwości multimodalne**: Oprócz NLP Hugging Face Transformers obsługuje również zadania z zakresu widzenia komputerowego (np. klasyfikację obrazów, wykrywanie obiektów) i przetwarzania dźwięku (np. rozpoznawanie mowy, klasyfikację dźwięków).

4. **Łatwość użycia**: Biblioteka oferuje interfejsy API i narzędzia umożliwiające łatwe pobieranie i dostrajanie modeli, dzięki czemu jest dostępna zarówno dla początkujących, jak i ekspertów.

5. **Społeczność i zasoby**: Hugging Face ma prężnie działającą społeczność oraz obszerną dokumentację, samouczki i przewodniki, które pomagają użytkownikom rozpocząć pracę i w pełni wykorzystać możliwości biblioteki.
[oficjalna dokumentacja](https://huggingface.co/docs/transformers/index?WT.mc_id=academic-105485-koreyst) lub ich [repozytorium GitHub](https://github.com/huggingface/transformers?WT.mc_id=academic-105485-koreyst).

To najczęściej stosowana metoda, ale wymaga również akceleracji GPU. W końcu scenariusze takie jak Vision i MoE wymagają wielu obliczeń, które będą przebiegać bardzo wolno na CPU, jeśli modele nie zostaną poddane kwantyzacji.


- Demo: Używanie Transformer do wywołania Phi-3.5-Instruct [Kliknij ten link](./python/phi35-instruct-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Używanie Transformer do wywołania Phi-3.5-Vision [Kliknij ten link](./python/phi35-vision-demo.ipynb?WT.mc_id=academic-105485-koreyst)

- Demo: Używanie Transformer do wywołania Phi-3.5-MoE [Kliknij ten link](./python/phi35_moe_demo.ipynb?WT.mc_id=academic-105485-koreyst)

**Ollama**
[Ollama](https://ollama.com/?WT.mc_id=academic-105485-koreyst) to platforma zaprojektowana, aby ułatwić lokalne uruchamianie dużych modeli językowych (LLM) na komputerze. Obsługuje różne modele, takie jak Llama 3.1, Phi 3, Mistral i Gemma 2. Platforma upraszcza ten proces, łącząc wagi modelu, konfigurację i dane w jednym pakiecie, co ułatwia użytkownikom dostosowywanie i tworzenie własnych modeli. Ollama jest dostępna dla systemów macOS, Linux i Windows. To świetne narzędzie, jeśli chcesz eksperymentować z modelami LLM lub je wdrażać bez korzystania z usług chmurowych. Ollama to najprostsza metoda — wystarczy wykonać następujące polecenie.


```bash

ollama run phi3.5

```

**Foundry Local**

[Foundry Local](https://foundrylocal.ai?WT.mc_id=academic-105485-koreyst) to lokalne środowisko uruchomieniowe firmy Microsoft, działające offline na urządzeniu i umożliwiające uruchamianie modeli takich jak Phi w całości na własnym sprzęcie — bez subskrypcji Azure, klucza API ani połączenia z siecią. Automatycznie wybiera najlepszego dostępnego dostawcę wykonania (NPU, GPU lub CPU) i udostępnia punkt końcowy zgodny z OpenAI, dzięki czemu istniejący kod `openai`/Azure AI Inference SDK może z niego korzystać po wprowadzeniu minimalnych zmian. Aby rozpocząć, zapoznaj się z [dokumentacją Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started?WT.mc_id=academic-105485-koreyst).

```bash

winget install Microsoft.FoundryLocal
foundry model run phi-3.5-mini

```

Możesz też użyć SDK bezpośrednio w Pythonie:

```bash

pip install foundry-local-sdk

```

```python

from foundry_local import FoundryLocalManager

manager = FoundryLocalManager("phi-3.5-mini")
print(manager.endpoint, manager.api_key)

```

**ONNX Runtime for GenAI**

[ONNX Runtime](https://github.com/microsoft/onnxruntime-genai?WT.mc_id=academic-105485-koreyst) to wieloplatformowe narzędzie do wnioskowania i przyspieszania uczenia maszynowego. ONNX Runtime for Generative AI (GENAI) to zaawansowane narzędzie, które pomaga wydajnie uruchamiać modele generatywnej AI na różnych platformach.

## Czym jest ONNX Runtime?
ONNX Runtime to projekt open source umożliwiający wydajne wnioskowanie z modeli uczenia maszynowego. Obsługuje modele w formacie Open Neural Network Exchange (ONNX), który jest standardem reprezentowania modeli uczenia maszynowego.ONNX Runtime umożliwia szybsze działanie usług dla klientów i obniżenie kosztów, obsługując modele z frameworków głębokiego uczenia, takich jak PyTorch i TensorFlow/Keras, a także z klasycznych bibliotek uczenia maszynowego, takich jak scikit-learn, LightGBM, XGBoost itp. ONNX Runtime jest zgodny z różnymi urządzeniami, sterownikami i systemami operacyjnymi, a także zapewnia optymalną wydajność, wykorzystując w stosownych przypadkach akceleratory sprzętowe oraz optymalizacje i transformacje grafów.

## Czym jest generatywna AI?
Generatywna AI odnosi się do systemów AI, które potrafią generować nowe treści, takie jak tekst, obrazy lub muzyka, na podstawie danych, na których zostały wytrenowane. Przykłady obejmują modele językowe, takie jak GPT-3, oraz modele generowania obrazów, takie jak Stable Diffusion. Biblioteka ONNX Runtime for GenAI udostępnia pętlę generatywnej AI dla modeli ONNX, obejmującą wnioskowanie za pomocą ONNX Runtime, przetwarzanie logitów, wyszukiwanie i próbkowanie oraz zarządzanie pamięcią podręczną KV.

## ONNX Runtime for GENAI
ONNX Runtime for GENAI rozszerza możliwości ONNX Runtime o obsługę modeli generatywnej AI. Oto kilka najważniejszych funkcji:

- **Szeroka obsługa platform:** Działa na różnych platformach, w tym Windows, Linux, macOS, Android i iOS.
- **Obsługa modeli:** Obsługuje wiele popularnych modeli generatywnej AI, takich jak LLaMA, GPT-Neo, BLOOM i inne.
- **Optymalizacja wydajności:** Zawiera optymalizacje dla różnych akceleratorów sprzętowych, takich jak procesory graficzne NVIDIA i AMD, oraz innych2.
- **Łatwość użycia:** Udostępnia interfejsy API ułatwiające integrację z aplikacjami, pozwalając generować tekst, obrazy i inne treści przy użyciu minimalnej ilości kodu
- Użytkownicy mogą wywołać metodę wysokiego poziomu generate() lub wykonywać każdą iterację modelu w pętli, generując po jednym tokenie naraz i opcjonalnie aktualizując parametry generowania w pętli.
- ONNX Runtime obsługuje również zachłanne wyszukiwanie/wyszukiwanie wiązkowe oraz próbkowanie TopP i TopK do generowania sekwencji tokenów, a także wbudowane przetwarzanie logitów, takie jak kary za powtórzenia. Można też łatwo dodać własne ocenianie.

## Pierwsze kroki
Aby rozpocząć pracę z ONNX Runtime for GENAI, wykonaj następujące kroki:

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
### Demo: Używanie ONNX Runtime GenAI do wywołania Phi-3.5-Vision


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

Oprócz metod referencyjnych ONNX Runtime, Ollama i Foundry Local możemy również przygotować modele skwantyzowane, korzystając z metod referencyjnych modeli udostępnianych przez różnych producentów. Przykładami są framework Apple MLX z Apple Metal, Qualcomm QNN z NPU oraz Intel OpenVINO z CPU/GPU. Więcej informacji znajdziesz również w [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst)


## Więcej

Poznaliśmy podstawy rodziny Phi-3/3.5, ale aby dowiedzieć się więcej o SLM, potrzebujemy dodatkowej wiedzy. Odpowiedzi znajdziesz w Phi-3 Cookbook. Jeśli chcesz dowiedzieć się więcej, odwiedź [Phi-3 Cookbook](https://github.com/microsoft/phi-3cookbook?WT.mc_id=academic-105485-koreyst).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->