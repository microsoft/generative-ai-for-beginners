# Construire avec les modèles de la famille Meta 

## Introduction 

Cette leçon abordera : 

- Découvrir les deux principaux modèles de la famille Meta — Llama 3.1 et Llama 3.2 — ainsi que les alternatives actuellement disponibles utilisées dans les exemples de code (Llama 3.3 et Llama 4) 
- Comprendre les cas d’utilisation et les scénarios propres à chaque modèle 
- Exemple de code montrant les fonctionnalités propres à chaque modèle 


## La famille de modèles Meta 

Dans cette leçon, nous allons découvrir 2 modèles de la famille Meta, ou « troupeau Llama » : Llama 3.1 et Llama 3.2. Les exemples de code existants utilisent les offres hébergées Llama 3.3 et Llama 4, mais restent bloqués pendant la période d’apprentissage de six mois décrite ci-dessous.

Ces modèles existent en plusieurs variantes et sont disponibles dans le [catalogue Microsoft Foundry Models](https://ai.azure.com/catalog/models?WT.mc_id=academic-105485-koreyst).

> **Remarque:** GitHub Models a été retiré à la fin du mois de juillet 2026. Voici plus d’informations sur l’utilisation de [Microsoft Foundry Models](https://learn.microsoft.com/azure/ai-foundry/model-inference/overview?WT.mc_id=academic-105485-koreyst) pour créer des prototypes avec des modèles d’IA.

> **Blocage lié au cycle de vie (vérifié le 11 décembre 2026):** Les offres hébergées `Llama-3.3-70B-Instruct` et `Llama-4-Scout-17B-16E-Instruct` utilisées ci-dessous seront retirées le **3 février 2027**, avant la date limite du **11 juin 2027** Leurs choix de génération restent inchangés, car aucun remplacement Meta compatible répondant à l’horizon requis n’a été vérifié. Consultez l’ [examen du cycle de vie du fournisseur](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#model-lifecycle-review). Cela ne signifie pas que les poids Llama téléchargeables sont retirés, ni qu’un autre éditeur constitue un remplacement équivalent pour cette leçon sur Meta.

Pour débloquer le labo hébergé, une personne responsable de la maintenance doit choisir une solution d’hébergement du même éditeur dont le cycle de vie est documenté : un déploiement approuvé sur calcul géré ou un environnement d’exécution local bénéficiant d’une prise en charge distincte. Avant de modifier le code, vérifiez la licence Llama, les exigences en matière d’accélérateur ou de matériel local, les coûts, ainsi que les comportements d’appel d’outils et d’entrée d’images utilisés ci-dessous. Aucune offre de remplacement pour ces offres hébergées ne figure dans le calendrier vérifié ; ne passez pas à un autre éditeur et ne supposez pas que le téléchargement des poids prouve que le labo hébergé fonctionne toujours.

Aucune entrée Meta/Llama n’a été renvoyée par le catalogue Foundry Local vérifié pour cet
examen. Aucun substitut Foundry Local ni labo local fonctionnel pour les outils et la/vision n’est revendiqué.
Consultez la [matrice de compatibilité locale](../00-course-setup/03-providers.md?WT.mc_id=academic-105485-koreyst#offline--local-providers).

Variantes de modèles (telles qu’elles étaient présentées à l’origine dans cette leçon): 
- Llama 3.1 - 70B Instruct (retiré) 
- Llama 3.1 - 405B Instruct (retiré) 
- Llama 3.2 - 11B Vision Instruct (retiré) 
- Llama 3.2 - 90B Vision Instruct (retiré) 

Alternatives actuellement disponibles utilisées dans les exemples de code : 
- Llama 3.3 - 70B Instruct (`Llama-3.3-70B-Instruct`) 
- Llama 4 Scout - 17B 16E Instruct (`Llama-4-Scout-17B-16E-Instruct`) 

*Remarque : les variantes Llama 3 présentées ci-dessus sont conservées à titre de contexte historique et ne sont plus disponibles dans Microsoft Foundry Models.*

## Llama 3.1 

Avec 405 milliards de paramètres, Llama 3.1 entre dans la catégorie des grands modèles de langage open source. 

Ce modèle constitue une amélioration par rapport à la version précédente, Llama 3, en offrant : 

- Une fenêtre de contexte plus grande : 128k jetons contre 8k 
- Un nombre maximal de jetons en sortie plus élevé : 4096 contre 2048 
- Une meilleure prise en charge multilingue grâce à l’augmentation du nombre de jetons d’entraînement 

Ces améliorations permettent à Llama 3.1 de traiter des cas d’utilisation plus complexes lors de la création d’applications d’IA générative, notamment : 
- Appel natif de fonctions — capacité à appeler des outils et des fonctions externes au flux de travail du LLM
- Meilleures performances RAG — grâce à une fenêtre de contexte plus grande 
- Génération de données synthétiques — capacité à créer des données pertinentes pour des tâches telles que le réglage fin 

### Appel natif de fonctions 

Llama 3.1 a été affiné pour améliorer l’exécution d’appels de fonctions ou d’outils. Il intègre également deux outils que le modèle peut reconnaître comme nécessaires selon la requête de l’utilisateur. Ces outils sont : 

- **Brave Search** - Peut servir à obtenir des informations à jour, comme la météo, en effectuant une recherche sur le Web 
- **Wolfram Alpha** - Peut être utilisé pour effectuer des calculs mathématiques plus complexes, sans avoir à écrire vos propres fonctions. 

Vous pouvez également créer vos propres outils personnalisés que le LLM peut appeler. 

Dans l’exemple de code ci-dessous : 

- Nous définissons les outils disponibles (brave_search, wolfram_alpha) dans l’invite système. 
- Envoyez une requête utilisateur demandant la météo dans une ville donnée. 
- Le LLM répondra par un appel à l’outil Brave Search, qui ressemblera à ceci `<|python_tag|>brave_search.call(query="Stockholm weather")` 

*Remarque : cet exemple effectue uniquement l’appel à l’outil. Pour obtenir les résultats, vous devez créer un compte gratuit sur la page de l’API Brave et définir la fonction elle-même.

```python 
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Meta-Llama-3.1-405B-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-3.3-70B-Instruct, a currently available alternative, instead
model_name = "Llama-3.3-70B-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)


tool_prompt=f"""
<|begin_of_text|><|start_header_id|>system<|end_header_id|>

Environment: ipython
Tools: brave_search, wolfram_alpha
Cutting Knowledge Date: December 2023
Today Date: 23 July 2024

You are a helpful assistant<|eot_id|>
"""

messages = [
    {"role": "system", "content": tool_prompt},
    {"role": "user", "content": "What is the weather in Stockholm?"},

]

response = client.chat.completions.create(messages=messages, model=model_name)

print(response.choices[0].message.content)
```

## Llama 3.2 

Bien qu’il s’agisse d’un LLM, l’une des limites de Llama 3.1 est son absence de multimodalité, c’est-à-dire son incapacité à utiliser différents types d’entrées, comme des images, dans les requêtes et à fournir des réponses. Cette capacité est l’une des principales fonctionnalités de Llama 3.2. Parmi les autres fonctionnalités, on trouve : 

- Multimodalité : capacité à analyser des requêtes contenant du texte et des images 
- Variantes de petite à moyenne taille (11B et 90B) - ce qui offre des options de déploiement flexibles, 
- Variantes uniquement textuelles (1B et 3B) - ce qui permet de déployer le modèle à la périphérie, / sur des appareils mobiles et d’obtenir une faible latence 

La prise en charge multimodale représente une avancée majeure dans le monde des modèles open source. L’exemple de code ci-dessous prend une image et une requête textuelle pour analyser l’image. Comme Llama 3.2 90B Vision Instruct a été retiré, l’exemple utilise `Llama-4-Scout-17B-16E-Instruct`, une alternative multimodale native actuellement disponible. 


### Prise en charge multimodale (Concept de Llama 3.2 ; l’exemple utilise `Llama-4-Scout-17B-16E-Instruct`)

```python 
import base64
import os
from openai import OpenAI

# Get these from your Microsoft Foundry project's "Overview" page
token = os.environ["AZURE_INFERENCE_CREDENTIAL"]
endpoint = os.environ["AZURE_INFERENCE_ENDPOINT"]
# Llama-3.2-90B-Vision-Instruct was retired from Microsoft Foundry on 2026-06-13 with no replacement listed;
# using Llama-4-Scout-17B-16E-Instruct, a currently available natively multimodal alternative, instead
model_name = "Llama-4-Scout-17B-16E-Instruct"

# The OpenAI client points at the Microsoft Foundry OpenAI-compatible /openai/v1/ endpoint,
# which serves OpenAI models as well as models like Llama, Mistral, and Phi.
client = OpenAI(
    base_url=f"{endpoint.rstrip('/')}/openai/v1/",
    api_key=token,
)

# Images are sent as a base64-encoded data URL inside the user message
with open("sample.jpg", "rb") as image_file:
    image_data = base64.b64encode(image_file.read()).decode("utf-8")

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that describes images in detail.",
        },
        {
            "role": "user",
            "content": [
                {"type": "text", "text": "What's in this image?"},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{image_data}",
                        "detail": "low",
                    },
                },
            ],
        },
    ],
    model=model_name,
)

print(response.choices[0].message.content)
```

## L’apprentissage ne s’arrête pas là : poursuivez votre parcours

Après avoir terminé cette leçon, découvrez notre [collection d’apprentissage sur l’IA générative](https://aka.ms/genai-collection?WT.mc_id=academic-105485-koreyst) pour approfondir vos connaissances en IA générative !!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->