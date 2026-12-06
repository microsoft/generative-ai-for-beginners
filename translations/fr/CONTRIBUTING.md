# Contribution

Ce projet accepte les contributions et suggestions. La plupart des contributions nécessitent que vous
acceptiez un Accord de Licence de Contributeur (CLA) déclarant que vous avez le droit de,
et que vous concédez effectivement, les droits de nous permettre d'utiliser votre contribution. Pour plus de détails, visitez
<https://cla.microsoft.com>.

> Important : lors de la traduction de texte dans ce dépôt, veuillez vous assurer de ne pas utiliser la traduction automatique. Nous vérifierons les traductions via la communauté, merci donc de ne proposer vos services de traduction que pour les langues que vous maîtrisez.

Lorsque vous soumettez une pull request, un bot CLA déterminera automatiquement si vous devez
fournir un CLA et décorera la PR en conséquence (par exemple, étiquette, commentaire). Il suffit de suivre les
instructions fournies par le bot. Vous n’aurez à le faire qu’une seule fois pour tous les dépôts utilisant notre CLA.

## Code de conduite

Ce projet a adopté le [Code de conduite pour les projets open source Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Pour plus d'informations, consultez la [FAQ du Code de conduite](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) ou contactez [opencode@microsoft.com](mailto:opencode@microsoft.com) pour toute question ou commentaire supplémentaire.

## Question ou problème ?

Veuillez ne pas ouvrir de issues GitHub pour des questions de support général, car la liste GitHub doit être utilisée pour les demandes de fonctionnalités et les rapports de bugs. Cela nous permet de suivre plus facilement les problèmes réels issus du code et de maintenir la discussion générale séparée du code lui-même.

## Fautes de frappe, problèmes, bugs et contributions

Chaque fois que vous soumettez une modification au dépôt Generative AI for Beginners, merci de suivre ces recommandations.

* Forkez toujours le dépôt sur votre propre compte avant d’apporter vos modifications
* Ne combinez pas plusieurs modifications dans une seule pull request. Par exemple, soumettez toute correction de bug et mise à jour de documentation via des PR distinctes
* Si votre pull request affiche des conflits de fusion, assurez-vous de mettre à jour votre branche main locale pour qu’elle soit miroir de celle du dépôt principal avant de faire vos modifications
* Si vous soumettez une traduction, veuillez créer une seule PR pour tous les fichiers traduits car nous n’acceptons pas les traductions partielles du contenu
* Si vous soumettez une correction de faute de frappe ou de documentation, vous pouvez combiner les modifications en une seule PR lorsque cela convient

## Portée éditoriale et produits tiers

Ce programme se concentre sur les technologies Microsoft et les standards ouverts neutres vis-à-vis des fournisseurs. Les contributions doivent avoir un objectif éducatif clair et ne doivent pas être principalement destinées à introduire ou promouvoir un produit commercial tiers, un service hébergé, un routeur de modèle, un SDK, un serveur MCP ou toute autre offre spécifique à un fournisseur.

Les logiciels open source et les dépendances tierces peuvent être mentionnés lorsqu'ils sont nécessaires pour expliquer un standard ouvert ou un scénario d’interopérabilité, sont présentés de manière neutre, et ne sont pas centrés sur un produit ou point de terminaison spécifique à un fournisseur. Si votre contribution proposée inclut un produit ou service spécifique à un fournisseur, ouvrez une issue et obtenez l’approbation d’un mainteneur avant de soumettre une pull request.

Les contributeurs doivent divulguer tout emploi pertinent, propriété, parrainage ou autre affiliation à un produit ou service mentionné dans leur contribution. N’insérez pas de revendications non fondées relatives au prix, à la performance, à la sécurité, à la confidentialité ou des comparaisons. Les exemples exécutables ne doivent pas transmettre de données d’apprenants ni effectuer d'actions publiques via un service externe tiers par défaut.

## Directives générales pour la rédaction

- Assurez-vous que toutes vos URLs sont encadrées par des crochets suivis d’une parenthèse sans espaces supplémentaires autour ou à l’intérieur `[]()`.
- Assurez-vous que tout lien relatif (c.-à-d. vers d’autres fichiers et dossiers du dépôt) commence par un `./` désignant un fichier ou dossier situé dans le répertoire actif ou un `../` désignant un fichier ou dossier situé dans un répertoire parent.
- Assurez-vous que tout lien relatif (c.-à-d. vers d’autres fichiers et dossiers du dépôt) possède un ID de suivi (c.-à-d. `?` ou `&` suivi de `wt.mc_id=` ou `WT.mc_id=`) à la fin.
- Assurez-vous que toute URL provenant des domaines _github.com, microsoft.com, visualstudio.com, aka.ms, et azure.com_ possède un ID de suivi (c.-à-d. `?` ou `&` suivi de `wt.mc_id=` ou `WT.mc_id=`) à la fin.
- Assurez-vous que vos liens ne contiennent pas de localisateur spécifique à un pays (c.-à-d. `/en-us/` ou `/en/`).
- Assurez-vous que toutes les images sont stockées dans le dossier `./images`.
- Assurez-vous que les images ont des noms descriptifs utilisant des caractères anglais, des chiffres et des traits d’union dans le nom de l’image.

## Workflows GitHub

Pour la configuration de l’export PDF et la maintenance des dépendances TypeScript, voir
[Outils du dépôt](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Lorsque vous soumettez une pull request, quatre workflows différents sont déclenchés pour valider les règles précédentes.
Il suffit de suivre les instructions listées ici pour réussir les vérifications du workflow.

- [Vérifier les chemins relatifs cassés](#check-broken-relative-paths)
- [Vérifier que les chemins ont un suivi](#check-paths-have-tracking)
- [Vérifier que les URLs ont un suivi](#check-urls-have-tracking)
- [Vérifier que les URLs n’ont pas de locale](#check-urls-dont-have-locale)

### Vérifier les chemins relatifs cassés

Ce workflow vérifie que tout chemin relatif dans vos fichiers fonctionne.
Ce dépôt est déployé sur GitHub pages, vous devez donc être très vigilant en tapant les liens qui relient tout pour ne diriger personne vers un mauvais endroit.

Pour vérifier que vos liens fonctionnent correctement, utilisez simplement VS Code pour cela.

Par exemple, lorsque vous survolez un lien dans vos fichiers, une invite vous propose de suivre le lien en appuyant sur **ctrl + clic**

![Capture d'écran VS code suivi des liens](../../translated_images/fr/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Capture d'écran de VS code invitant à suivre un lien lors du survol.")

Si vous cliquez sur un lien et qu’il ne fonctionne pas localement, il déclenchera sûrement un problème dans le workflow et ne fonctionnera pas non plus sur GitHub.

Pour corriger ce problème, essayez de taper le lien avec l’aide de VS Code.

Lorsque vous tapez `./` ou `../`, VS Code vous proposera de choisir parmi les options disponibles selon ce que vous avez tapé.

![Capture d'écran VS code sélection chemin relatif](../../translated_images/fr/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Capture d'écran de VS code invitant à sélectionner un chemin relatif depuis une liste déroulante.")

Suivez le chemin en cliquant sur le fichier ou dossier souhaité, et vous serez sûr que votre chemin n’est pas cassé.

Une fois que vous avez ajouté le bon chemin relatif, enregistrez et poussez vos modifications, le workflow sera déclenché à nouveau pour vérifier vos changements.
Si vous réussissez la vérification, alors vous êtes prêt.

### Vérifier que les chemins ont un suivi

Ce workflow vérifie que tout chemin relatif possède un suivi.
Ce dépôt est déployé sur GitHub pages, donc nous devons suivre le déplacement entre les différents fichiers et dossiers.

Pour vérifier que vos chemins relatifs ont un suivi, vérifiez simplement la présence du texte `?wt.mc_id=` à la fin du chemin.
S’il est ajouté à vos chemins relatifs, alors vous réussirez cette vérification.

Sinon, vous pourriez recevoir l’erreur suivante.

![Capture d'écran commentaire GitHub vérification chemins sans suivi](../../translated_images/fr/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Capture d'écran d’un commentaire GitHub montrant le suivi manquant des chemins relatifs")

Pour corriger ce problème, essayez d’ouvrir le chemin de fichier mis en évidence par le workflow et ajoutez l’ID de suivi à la fin des chemins relatifs.

Une fois que vous avez ajouté l’ID de suivi, enregistrez et poussez vos modifications, le workflow sera déclenché à nouveau pour vérifier vos changements.
Si vous réussissez la vérification, alors vous êtes prêt.

### Vérifier que les URLs ont un suivi

Ce workflow vérifie que toute URL web possède un suivi.
Ce dépôt est accessible à tout le monde, vous devez donc vous assurer de suivre l’accès pour savoir d’où vient le trafic.

Pour vérifier que vos URLs ont un suivi, vérifiez simplement la présence du texte `?wt.mc_id=` à la fin de l’URL.
S’il est ajouté à vos URLs, alors vous réussirez cette vérification.

Sinon, vous pourriez recevoir l’erreur suivante.

![Capture d'écran commentaire GitHub vérification URLs sans suivi](../../translated_images/fr/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Capture d'écran d’un commentaire GitHub montrant le suivi manquant des URLs")

Pour corriger ce problème, essayez d’ouvrir le chemin de fichier mis en évidence par le workflow et ajoutez l’ID de suivi à la fin des URLs.

Une fois que vous avez ajouté l’ID de suivi, enregistrez et poussez vos modifications, le workflow sera déclenché à nouveau pour vérifier vos changements.
Si vous réussissez la vérification, alors vous êtes prêt.

### Vérifier que les URLs n’ont pas de locale

Ce workflow vérifie que toute URL web ne contient pas de localisateur spécifique à un pays.
Ce dépôt est accessible à tout le monde dans le monde, vous devez donc vous assurer de ne pas inclure la locale de votre pays dans les URLs.

Pour vérifier que vos URLs ne contiennent pas de locale de pays, vérifiez simplement la présence des textes `/en-us/` ou `/en/` ou toute autre locale de langue n’importe où dans l’URL.
Si ce n’est pas présent dans vos URLs, alors vous réussirez cette vérification.

Sinon, vous pourriez recevoir l’erreur suivante.

![Capture d'écran commentaire GitHub vérification locale pays dans URLs](../../translated_images/fr/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Capture d'écran d’un commentaire GitHub montrant une locale pays ajoutée aux URLs")

Pour corriger ce problème, essayez d’ouvrir le chemin de fichier mis en évidence par le workflow et retirez la locale pays des URLs.

Une fois que vous avez retiré la locale pays, enregistrez et poussez vos modifications, le workflow sera déclenché à nouveau pour vérifier vos changements.
Si vous réussissez la vérification, alors vous êtes prêt.

Félicitations ! Nous reviendrons vers vous dès que possible avec un retour sur votre contribution.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->