# Retrieval-Augmented Generation (RAG) und Vektordatenbanken

[![Retrieval-Augmented Generation (RAG) und Vektordatenbanken](../../../translated_images/de/15-lesson-banner.ac49e59506175d4f.webp?WT.mc_id=academic-105485-koreyst)](https://youtu.be/4l8zhHUBeyI?si=BmvDmL1fnHtgQYkL)

In der Lektion zu Suchanwendungen haben wir kurz gelernt, wie sich eigene Daten in große Sprachmodelle integrieren lassen (LLMs). In dieser Lektion gehen wir näher auf die Konzepte ein, die Daten in Ihrer LLM-Anwendung zu verankern, auf die Abläufe und auf die Methoden zur Datenspeicherung, einschließlich Embeddings und Text.

> **Video folgt in Kürze**

## Einführung

In dieser Lektion behandeln wir Folgendes:

- Eine Einführung in RAG: was es ist und warum es in der künstlichen Intelligenz eingesetzt wird (künstliche Intelligenz).

- Verstehen, was Vektordatenbanken sind, und eine für unsere Anwendung erstellen.

- Ein praktisches Beispiel dafür, wie sich RAG in eine Anwendung integrieren lässt.

## Lernziele

Nach Abschluss dieser Lektion können Sie:

- Die Bedeutung von RAG für den Datenabruf und die Datenverarbeitung erklären.

- Eine RAG-Anwendung einrichten und ein LLM mit Ihren Daten verankern

- RAG und Vektordatenbanken effektiv in LLM-Anwendungen integrieren.

## Unser Szenario: unsere LLMs mit eigenen Daten erweitern

In dieser Lektion möchten wir eigene Notizen in das Bildungs-Startup einbringen, damit der Chatbot weitere Informationen zu den verschiedenen Themen erhält. Mit unseren Notizen können Lernende besser lernen und die unterschiedlichen Themen verstehen, wodurch die Vorbereitung auf Prüfungen erleichtert wird. Für unser Szenario verwenden wir:

- `Azure OpenAI:` das LLM, mit dem wir unseren Chatbot erstellen

- `AI for beginners' lesson on Neural Networks`: Dies sind die Daten, mit denen wir unser LLM verankern

- `Azure AI Search` und `Azure Cosmos DB:` eine Vektordatenbank, in der wir unsere Daten speichern und einen Suchindex erstellen

Nutzer können aus ihren Notizen Übungsquizze und Lernkarteikarten zur Wiederholung erstellen und die Notizen zu knappen Übersichten zusammenfassen. Sehen wir uns zunächst an, was RAG ist und wie es funktioniert:

## Retrieval-Augmented Generation (RAG)

Ein von einem LLM unterstützter Chatbot verarbeitet Benutzeranfragen, um Antworten zu generieren. Er ist auf Interaktion ausgelegt und kann mit Nutzern über zahlreiche Themen sprechen. Seine Antworten sind jedoch durch den bereitgestellten Kontext und die Trainingsdaten seiner Grundlagen beschränkt. So endet beispielsweise der Wissensstand von GPT-4 im September 2021; Ereignisse nach diesem Zeitpunkt sind ihm daher nicht bekannt. Außerdem enthalten die zum Trainieren von LLMs verwendeten Daten keine vertraulichen Informationen wie persönliche Notizen oder das Produkthandbuch eines Unternehmens.

### Wie funktionieren (Retrieval-Augmented-Generation-Systeme) ?

![Darstellung der Funktionsweise von RAG-Systemen](../../../translated_images/de/how-rag-works.f5d0ff63942bd3a6.webp?WT.mc_id=academic-105485-koreyst)

Angenommen, Sie möchten einen Chatbot bereitstellen, der aus Ihren Notizen Quizze erstellt. Dazu benötigen Sie eine Verbindung zur Wissensdatenbank. Hier kommt RAG ins Spiel. RAG funktioniert folgendermaßen:

- **Wissensdatenbank:** Vor dem Abruf müssen diese Dokumente aufgenommen und vorverarbeitet werden. Dabei werden umfangreiche Dokumente normalerweise in kleinere Abschnitte unterteilt, in Text-Embeddings umgewandelt und in einer Datenbank gespeichert.

- **Benutzeranfrage:** Der Benutzer stellt eine Frage

- **Abruf:** Wenn ein Benutzer eine Frage stellt, ruft das Embedding-Modell relevante Informationen aus unserer Wissensdatenbank ab, um zusätzlichen Kontext bereitzustellen, der in die Eingabeaufforderung einfließt.

- **Erweiterte Generierung:** Das LLM verbessert seine Antwort anhand der abgerufenen Daten. So basiert die generierte Antwort nicht nur auf vorab trainierten Daten, sondern berücksichtigt auch relevante Informationen aus dem hinzugefügten Kontext. Die abgerufenen Daten erweitern die Antworten des LLM. Anschließend gibt das LLM eine Antwort auf die Frage des Benutzers zurück.

![Diagramm mit der RAG-Architektur](../../../translated_images/de/encoder-decode.f2658c25d0eadee2.webp?WT.mc_id=academic-105485-koreyst)

RAG kombiniert einen Retriever mit einem Generator: Die Anfrage wird in einen Vektor umgewandelt und mit dem Dokumentindex abgeglichen, um relevante Textabschnitte zu finden. Diese Abschnitte werden einem LLM als Kontext bereitgestellt, das daraus die Antwort generiert. Retriever und Generator können unterschiedliche Modelle verwenden; RAG setzt keinen Encoder-Decoder-Transformer voraus.

Laut der vorgeschlagenen Veröffentlichung gibt es bei der Implementierung von RAG zwei Ansätze: [Retrieval-Augmented Generation for Knowledge Intensive NLP (Software für die Verarbeitung natürlicher Sprache) Aufgaben](https://arxiv.org/pdf/2005.11401.pdf?WT.mc_id=academic-105485-koreyst) sind:

- **_RAG-Sequence_** abgerufene Dokumente verwenden, um die bestmögliche Antwort auf eine Benutzeranfrage vorherzusagen

- **RAG-Token** Dokumente verwenden, um das nächste Token zu generieren, und sie anschließend abrufen, um die Anfrage des Benutzers zu beantworten

### Warum sollte man RAG-Systeme verwenden? 

- **Informationsvielfalt:** sorgt dafür, dass Textantworten aktuell sind. Dadurch verbessert sich die Leistung bei domänenspezifischen Aufgaben, da auf die interne Wissensdatenbank zugegriffen wird.

- Verringert das Erfinden von Fakten durch die Verwendung von **überprüfbaren Daten** aus der Wissensdatenbank, um den Benutzeranfragen Kontext zu geben.

- Es ist **kostengünstig** da es wirtschaftlicher ist als die Feinabstimmung eines LLM

## Eine Wissensdatenbank erstellen

Unsere Anwendung basiert auf unseren persönlichen Daten, nämlich der Lektion zu neuronalen Netzen aus dem Lehrplan „AI for Beginners“.

### Vektordatenbanken

Im Gegensatz zu herkömmlichen Datenbanken ist eine Vektordatenbank eine spezialisierte Datenbank, die zum Speichern, Verwalten und Durchsuchen von Vektor-Embeddings entwickelt wurde. Sie speichert numerische Darstellungen von Dokumenten. Wenn Daten in numerische Embeddings umgewandelt werden, kann unser KI-System sie leichter verstehen und verarbeiten.

Da die Anzahl der Eingabetoken bei LLMs begrenzt ist, teilen wir Dokumente vor dem Erstellen von Embeddings in Abschnitte auf. Wenn ein Benutzer eine Frage stellt, werden anhand der der Anfrage ähnlichsten Embeddings die relevanten Textabschnitte ermittelt, die zusammen mit der Eingabeaufforderung zurückgegeben werden. Durch die Aufteilung in Abschnitte sinkt außerdem die Zahl der an das LLM übergebenen Token, wodurch sich Kosten senken lassen.

Zu den beliebten Vektordatenbanken gehören Azure Cosmos DB, Clarifyai, Pinecone, Chromadb, ScaNN, Qdrant und DeepLake. Mit dem folgenden Befehl können Sie mithilfe der Azure CLI ein Azure Cosmos DB-Modell erstellen:

```bash
az login
az group create -n <resource-group-name> -l <location>
az cosmosdb create -n <cosmos-db-name> -r <resource-group-name>
az cosmosdb list-keys -n <cosmos-db-name> -g <resource-group-name>
```

### Von Text zu Embeddings

Bevor wir unsere Daten speichern, müssen wir sie in Vektor-Embeddings umwandeln. Wenn Sie mit umfangreichen Dokumenten oder langen Texten arbeiten, können Sie diese anhand erwarteter Anfragen in Abschnitte unterteilen. Die Unterteilung kann auf Satz- oder Absatzebene erfolgen. Da sich die Bedeutung der Abschnitte aus den umgebenden Wörtern ergibt, können Sie zusätzliche Informationen hinzufügen, beispielsweise den Dokumenttitel oder Text vor oder nach dem Abschnitt. Sie können die Daten wie folgt in Abschnitte unterteilen:

```python
def split_text(text, max_length, min_length):
    words = text.split()
    chunks = []
    current_chunk = []

    for word in words:
        current_chunk.append(word)
        if len(' '.join(current_chunk)) < max_length and len(' '.join(current_chunk)) > min_length:
            chunks.append(' '.join(current_chunk))
            current_chunk = []

    # If the last chunk didn't reach the minimum length, add it anyway
    if current_chunk:
        chunks.append(' '.join(current_chunk))

    return chunks
```

Nach der Unterteilung können wir unseren Text mithilfe verschiedener Embedding-Modelle in Embeddings umwandeln. Dazu zählen beispielsweise word2vec, ada-002 von OpenAI, Azure Computer Vision und viele mehr. Welches Modell sich eignet, hängt von den verwendeten Sprachen, der Art der codierten Inhalte (Text/Bilder/Audio), der Größe der Eingabe, die es codieren kann, und der Länge der Embedding-Ausgabe ab.

Ein Beispiel für Text-Embeddings mit dem `text-embedding-ada-002` Modell von OpenAI:
![Ein Embedding des Wortes cat](../../../translated_images/de/cat.74cbd7946bc9ca38.webp?WT.mc_id=academic-105485-koreyst)

## Abruf und Vektorsuche

Wenn ein Benutzer eine Frage stellt, wandelt der Retriever sie mithilfe des Anfrage-Encoders in einen Vektor um. Anschließend durchsucht er unseren Dokumentensuchindex nach relevanten Vektoren in Dokumenten, die mit der Eingabe zusammenhängen. Danach wandelt er sowohl den Eingabevektor als auch die Dokumentvektoren in Text um und übergibt sie an das LLM.

### Abruf

Ein Abruf findet statt, wenn das System versucht, die Dokumente im Index, die den Suchkriterien entsprechen, schnell zu finden. Ziel des Retrievers ist es, Dokumente abzurufen, die als Kontext dienen und das LLM in Ihren Daten verankern.

Für die Suche in unserer Datenbank gibt es verschiedene Möglichkeiten, darunter:

- **Stichwortsuche** – für die Textsuche

- **Vektorsuche** – wandelt Dokumente mithilfe von Embedding-Modellen von Text in Vektordarstellungen um und ermöglicht so eine **semantische Suche** anhand der Wortbedeutung. Beim Abruf werden die Dokumente abgefragt, deren Vektordarstellungen der Benutzerfrage am nächsten kommen.

- **Hybridsuche** – eine Kombination aus Stichwort- und Vektorsuche.

Eine Herausforderung beim Abruf entsteht, wenn es in der Datenbank keine Antwort gibt, die der Anfrage ähnelt. Dann gibt das System die besten verfügbaren Informationen zurück. Sie können jedoch Methoden wie das Festlegen einer maximalen Relevanzdistanz oder eine Hybridsuche nutzen, die Stichwort- und Vektorsuche kombiniert. In dieser Lektion verwenden wir die Hybridsuche, eine Kombination aus Vektor- und Stichwortsuche. Wir speichern unsere Daten in einem DataFrame mit Spalten für die Textabschnitte und die Embeddings.

### Vektorähnlichkeit

Der Retriever durchsucht die Wissensdatenbank nach nahe beieinanderliegenden Embeddings – den nächsten Nachbarn –, da sie ähnliche Texte darstellen. In diesem Szenario wird eine Anfrage eines Benutzers zunächst in ein Embedding umgewandelt und dann mit ähnlichen Embeddings abgeglichen. Das gängigste Maß zum Vergleichen der Vektorähnlichkeit ist die Kosinusähnlichkeit, die auf dem Winkel zwischen zwei Vektoren beruht.

Zu den weiteren Maßen für Ähnlichkeit zählen die euklidische Distanz, also die gerade Linie zwischen den Endpunkten zweier Vektoren, und das Skalarprodukt, das die Summe der Produkte entsprechender Elemente in zwei Vektoren misst.

### Suchindex

Für den Abruf müssen wir einen Suchindex für unsere Wissensdatenbank erstellen, bevor wir die Suche ausführen. In einem Index werden unsere Embeddings gespeichert, sodass selbst in einer großen Datenbank schnell die ähnlichsten Abschnitte abgerufen werden können. Wir können unseren Index lokal mit folgendem Befehl erstellen:

```python
from sklearn.neighbors import NearestNeighbors

embeddings = flattened_df['embeddings'].to_list()

# Create the search index
nbrs = NearestNeighbors(n_neighbors=5, algorithm='ball_tree').fit(embeddings)

# To query the index, you can use the kneighbors method
distances, indices = nbrs.kneighbors(embeddings)
```

### Neusortierung

Nach einer Datenbankabfrage müssen Sie die Ergebnisse möglicherweise nach Relevanz sortieren. Ein LLM zur Neusortierung nutzt maschinelles Lernen, um die Relevanz der Suchergebnisse zu verbessern und sie von den relevantesten bis zu den am wenigsten relevanten zu ordnen. In Azure AI Search erfolgt die Neusortierung automatisch mithilfe eines semantischen Rerankers. Ein Beispiel für die Neusortierung mithilfe nächster Nachbarn:

```python
# Find the most similar documents
distances, indices = nbrs.kneighbors([query_vector])

# Print the three most similar documents with their distance to the question
for distance, index in zip(distances[0][:3], indices[0][:3]):
    print(flattened_df['chunks'].iloc[index])
    print(flattened_df['path'].iloc[index])
    print(distance)
```

### Optionale Übung: Fragen ohne unterstützende Textstellen zurückweisen

Der obige Index verwendet standardmäßig die euklidische Distanz: **Kleinere Distanzen sind besser**. `kneighbors` gibt auch dann die nächstgelegenen Textstellen zurück, wenn keine davon die Frage beantwortet. Versuchen Sie, vor der Verwendung dieser Textstellen eine maximale Distanz festzulegen:

1. Erstellen Sie einen beschrifteten Kalibrierungsdatensatz mit mehreren Fragen, die sich anhand der Daten aus der Lektion beantworten lassen, etwa „Welche Art von Klassifikation führt ein Perzeptron durch?“ und „Welche Frameworks für neuronale Netze werden behandelt?“, sowie mehreren Fragen, die sich ausdrücklich nicht beantworten lassen, etwa „Was ist die Hauptstadt von Japan?“ und „Wie backe ich Sauerteigbrot?“. Prüfen Sie anhand der Quelltextstellen, ob die Beschriftungen stimmen.
2. Erstellen Sie für jede Frage ein Embedding mit `create_embeddings`, fragen Sie die Datenbank ab `nbrs.kneighbors([query_vector])`und notieren Sie die nächste Distanz (`distances[0][0]`) zusammen mit der jeweiligen Beschriftung. Vergleichen Sie die Distanzen und wählen Sie anhand dieser beschrifteten Beispiele einen Höchstwert aus. Die Werte können sich überschneiden; berücksichtigen Sie daher sowohl unterstützte Fragen, die zurückgewiesen werden, als auch nicht unterstützte Fragen, die akzeptiert werden.
3. Testen Sie den gewählten Höchstwert mit anderen unterstützten und nicht unterstützten Fragen, die nicht für die Kalibrierung verwendet wurden. Prüfen Sie die abgerufenen Textstellen und vergleichen Sie die Entscheidungen mit den Beschriftungen. Sind die Ergebnisse schlecht, überarbeiten Sie den Kalibrierungsdatensatz und wiederholen Sie die Auswertung mit neuen, zurückgehaltenen Fragen.
4. Erweitern Sie den untenstehenden Chatbot, indem Sie jede zurückgegebene Distanz ihrem Index zuordnen und nur Abschnitte einbeziehen, deren Distanz **kleiner oder gleich** Ihrem Höchstwert ist. Wenn kein Abschnitt diesen Wert unterschreitet, geben Sie vor dem Aufruf des Modells eine Meldung wie „Die bereitgestellten Dokumente enthalten nicht genügend Belege, um diese Frage zu beantworten.“ zurück. Verwenden Sie andernfalls nur die Abschnitte, die den Wert unterschreiten, als Kontext.

Die Distanz ist ein Näherungswert und kein Beweis dafür, dass eine Textstelle die Frage beantwortet. Kalibrieren Sie den Höchstwert neu, wenn sich der Korpus oder die Embeddings ändern; verwenden Sie keinen Schwellenwert einer anderen Distanz- oder Ähnlichkeitsmetrik wieder.

## Alles zusammenführen

Im letzten Schritt fügen wir unser LLM hinzu, damit es Antworten liefern kann, die auf unseren Daten beruhen. Wir können das wie folgt umsetzen:

```python
user_input = "what is a perceptron?"

def chatbot(user_input):
    # Convert the question to a query vector
    query_vector = create_embeddings(user_input)

    # Find the most similar documents
    distances, indices = nbrs.kneighbors([query_vector])

    # add documents to query  to provide context
    history = []
    for index in indices[0]:
        history.append(flattened_df['chunks'].iloc[index])

    # combine the history and the user input
    history.append(user_input)

    # create a message object
    messages=[
        {"role": "system", "content": "You are an AI assistant that helps with AI questions."},
        {"role": "user", "content": "\n\n".join(history) }
    ]

    # use the Responses API to generate a response
    response = client.responses.create(
        model="gpt-6-luna",
        max_output_tokens=800,
        reasoning={"effort": "none"},
        input=messages,
        store=False,
    )

    return response.output_text

chatbot(user_input)
```

## Unsere Anwendung evaluieren

### Evaluierungsmetriken

- Qualität der Antworten: Sicherstellen, dass sie natürlich, flüssig und menschlich klingen

- Fundierung in den Daten: Prüfen, ob die Antwort aus den bereitgestellten Dokumenten hervorgeht

- Relevanz: Prüfen, ob die Antwort zur gestellten Frage passt und sich auf sie bezieht

- Sprachfluss – prüfen, ob die Antwort grammatikalisch sinnvoll ist

## Anwendungsfälle für RAG (Retrieval-Augmented Generation) und Vektordatenbanken

Es gibt viele Anwendungsfälle, in denen RAG Ihre Anwendung verbessern kann, zum Beispiel:

- Fragen und Antworten: Unternehmensdaten in einen Chat einbinden, über den Mitarbeiter Fragen stellen können.

- Empfehlungssysteme: Ein System erstellen, das die ähnlichsten Elemente zuordnet, beispielsweise Filme, Restaurants und vieles mehr.

- Chatbot-Dienste: Chatverläufe speichern und Gespräche anhand der Benutzerdaten personalisieren.

- Bildersuche auf Basis von Vektor-Embeddings, nützlich für Bilderkennung und Anomalieerkennung.

## Zusammenfassung

In dieser Lektion wurden die Grundlagen von RAG behandelt – vom Hinzufügen von Daten zu Ihrer Anwendung bis zur Verarbeitung einer Anfrage und der Generierung einer Antwort. Frameworks wie Semantic Kernel und LangChain können beim Organisieren von Abruf-Pipelines helfen. Wenn Ihre Anwendung einen Agenten benötigt, der entscheidet, wann Informationen abgerufen oder andere Tools aufgerufen werden sollen, fahren Sie fort mit [Lektion 17: KI-Agenten erstellen](../17-ai-agents/README.md?WT.mc_id=academic-105485-koreyst), in der Microsoft Agent Framework und Microsoft Foundry verwendet werden.

## Aufgabe

Um sich weiter mit Retrieval-Augmented Generation ((RAG)) zu beschäftigen, können Sie Folgendes erstellen:

- Erstellen Sie mit einem Framework Ihrer Wahl ein Frontend für die Anwendung

- Verwenden Sie entweder LangChain oder Semantic Kernel und erstellen Sie Ihre Anwendung nach.

Herzlichen Glückwunsch zum Abschluss der Lektion 👏.

## Das Lernen hört hier nicht auf – setzen Sie Ihre Lernreise fort

Sehen Sie sich nach Abschluss dieser Lektion unsere Sammlung [zum Lernen generativer KI](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) an, um Ihre Kenntnisse über generative KI weiter auszubauen!!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->