# Contribuer

Ce projet accueille les contributions et les suggestions. La plupart des contributions exigent que vous
acceptiez un accord de licence de contribution (CLA) déclarant que vous avez le droit de
et que vous accordez effectivement les droits d’utilisation de votre contribution. Pour en savoir plus, consultez
<https://cla.microsoft.com>.

> Important : lorsque vous traduisez du texte dans ce dépôt, veillez à ne pas utiliser de traduction automatique. Nous vérifierons les traductions avec la communauté ; ne proposez donc des traductions que dans les langues que vous maîtrisez.

Lorsque vous soumettez une pull request, un robot CLA déterminera automatiquement si vous devez
fournir un CLA et annotera la PR de manière appropriée (par exemple avec une étiquette ou un commentaire). Suivez simplement les
instructions fournies par le robot. Vous n’aurez à le faire qu’une seule fois pour l’ensemble des dépôts qui utilisent notre CLA.

## Code de conduite

Ce projet a adopté le [Code de conduite Open Source de Microsoft](https://opensource.microsoft.com/codeofconduct/?WT.mc_id=academic-105485-koreyst).
Pour en savoir plus, consultez la [FAQ sur le Code de conduite](https://opensource.microsoft.com/codeofconduct/faq/?WT.mc_id=academic-105485-koreyst) ou contactez [opencode@microsoft.com](mailto:opencode@microsoft.com) si vous avez d’autres questions ou commentaires.

## Question ou problème ?

Veuillez ne pas ouvrir de tickets GitHub pour des questions d’assistance générales : la liste GitHub doit être réservée aux demandes de fonctionnalités et aux rapports de bogues. Nous pourrons ainsi suivre plus facilement les problèmes ou bogues réels du code et séparer les discussions générales du code lui-même.

## Coquilles, problèmes, bogues et contributions

Lorsque vous soumettez des modifications au dépôt Generative AI for Beginners, veuillez suivre ces recommandations.

* Commencez toujours par créer un fork du dépôt dans votre propre compte avant d’y apporter des modifications
* Ne regroupez pas plusieurs modifications dans une seule pull request. Par exemple, soumettez les corrections de bogues et les mises à jour de la documentation dans des PR distinctes
* Si votre pull request présente des conflits de fusion, veillez à mettre à jour votre copie locale de main afin qu’elle reflète celle du dépôt principal avant d’apporter vos modifications
* Si vous soumettez une traduction, créez une seule PR pour tous les fichiers traduits, car nous n’acceptons pas les traductions partielles du contenu
* Si vous soumettez une correction de coquille ou de documentation, vous pouvez regrouper plusieurs modifications dans une seule PR lorsque cela convient

## Périmètre éditorial et produits tiers

Ce programme pédagogique est axé sur les technologies Microsoft et les normes ouvertes indépendantes des fournisseurs. Les contributions doivent répondre à un objectif pédagogique clair et ne doivent pas viser principalement à présenter ou à promouvoir un produit commercial tiers, un service hébergé, un routeur de modèles, un SDK, un serveur MCP ou toute autre offre propre à un fournisseur.

Les logiciels open source et les dépendances tierces peuvent être mentionnés lorsqu’ils sont nécessaires pour expliquer une norme ouverte ou un scénario d’interopérabilité, qu’ils sont présentés de manière neutre et que le contenu n’est pas centré sur le produit ou le point de terminaison hébergé d’un fournisseur. Si votre contribution proposée inclut un produit ou un service propre à un fournisseur, ouvrez un ticket et obtenez l’approbation des responsables de maintenance avant de soumettre une pull request.

Les contributeurs doivent déclarer tout emploi, toute participation au capital, tout parrainage ou toute autre affiliation pertinente avec un produit ou un service mentionné dans leur contribution. N’incluez aucune affirmation non étayée concernant les prix, les performances, la sécurité, la confidentialité ou des comparaisons. Par défaut, les exemples exécutables ne doivent ni transmettre les données des apprenants ni effectuer d’actions publiques par l’intermédiaire d’un service tiers externe.

## Conseils généraux de rédaction

- Veillez à encadrer toutes vos URL entre crochets, suivis de parenthèses, sans espaces supplémentaires autour ni à l’intérieur de ces délimiteurs `[]()`.
- Veillez à ce que tout lien relatif (c’est-à-dire les liens vers d’autres fichiers et dossiers du dépôt) commence par un `./` faisant référence à un fichier ou à un dossier situé dans le répertoire de travail actuel, ou par un `../` faisant référence à un fichier ou à un dossier situé dans un répertoire parent.
- Veillez à ce que tout lien relatif (c’est-à-dire les liens vers d’autres fichiers et dossiers du dépôt) comporte un identifiant de suivi (c’est-à-dire `?` ou `&` puis `wt.mc_id=` ou `WT.mc_id=`) à la fin. Les liens vers le répertoire généré `translations/` ne nécessitent pas d’identifiant de suivi, mais doivent tout de même pointer vers des fichiers existants.
- Veillez à ce que toute URL appartenant aux domaines suivants _github.com, microsoft.com, visualstudio.com, aka.ms et azure.com_ comporte un identifiant de suivi (c’est-à-dire `?` ou `&` puis `wt.mc_id=` ou `WT.mc_id=`) à la fin.
- Veillez à ce que vos liens ne contiennent pas de paramètres régionaux propres à un pays (c’est-à-dire `/en-us/` ou `/en/`).
- Veillez à ce que toutes les images soient stockées dans le `./images` dossier.
- Veillez à donner aux images des noms descriptifs composés de caractères anglais, de chiffres et de tirets.

## Workflows GitHub

Pour configurer l’exportation PDF et gérer les dépendances TypeScript, consultez
[Outils du dépôt](./docs/tooling.md?WT.mc_id=academic-105485-koreyst).

Lorsque vous soumettez une pull request, quatre workflows différents sont déclenchés pour vérifier le respect des règles ci-dessus.
Suivez simplement les instructions indiquées ici pour que les vérifications des workflows réussissent.

- [Vérifier les chemins relatifs invalides](#check-broken-relative-paths)
- [Vérifier la présence d’un identifiant de suivi dans les chemins](#check-paths-have-tracking)
- [Vérifier la présence d’un identifiant de suivi dans les URL](#check-urls-have-tracking)
- [Vérifier l’absence de paramètres régionaux dans les URL](#check-urls-dont-have-locale)

### Vérifier les chemins relatifs invalides

Ce workflow vérifie que tous les chemins relatifs de vos fichiers fonctionnent.
Ce dépôt est publié sur GitHub Pages ; vous devez donc faire très attention aux liens qui relient les différents éléments, afin de ne diriger personne vers un emplacement incorrect.

Pour vérifier simplement que vos liens fonctionnent correctement, utilisez VS Code.

Par exemple, lorsque vous survolez un lien dans vos fichiers, une invite vous propose de suivre le lien en appuyant sur **Ctrl + clic**

![Capture d’écran de la fonctionnalité de suivi des liens dans VS Code](../../translated_images/fr/vscode-follow-link.85520ab6a1237adc.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to follow a link when you hover over a link.")

Si vous cliquez sur un lien et qu’il ne fonctionne pas en local, le workflow se déclenchera certainement et le lien ne fonctionnera pas sur GitHub.

Pour résoudre ce problème, essayez de saisir le lien à l’aide de VS Code.

Lorsque vous saisissez `./` ou `../` VS Code vous propose de choisir parmi les options disponibles en fonction de ce que vous avez saisi.

![Capture d’écran de la sélection d’un chemin relatif dans VS Code](../../translated_images/fr/vscode-select-relative-path.3804eb73c3a9e5f2.webp?WT.mc_id=academic-105485-koreyst "Screenshot from vs code prompt to select relative path from a pop up list.")

Suivez le chemin en cliquant sur le fichier ou le dossier souhaité, et vous aurez la certitude que votre chemin est valide.

Après avoir ajouté le chemin relatif correct, enregistrez et envoyez vos modifications ; le workflow se déclenchera de nouveau pour les vérifier.
Si la vérification réussit, tout est en ordre.

### Vérifier la présence d’un identifiant de suivi dans les chemins

Ce workflow vérifie que les chemins relatifs comportent des identifiants de suivi, à l’exception des liens vers le répertoire généré `translations/` . La vérification des chemins invalides valide toujours ces cibles de traduction.
Ce dépôt est publié sur GitHub Pages ; nous devons donc suivre les déplacements entre les différents fichiers et dossiers.

Pour vérifier que vos chemins relatifs comportent un identifiant de suivi, recherchez simplement le texte suivant `?wt.mc_id=` à la fin du chemin.
S’il est ajouté à vos chemins relatifs, cette vérification réussira.

Dans le cas contraire, vous pourriez obtenir l’erreur suivante.

![Capture d’écran d’un commentaire GitHub signalant l’absence d’identifiant de suivi dans les chemins](../../translated_images/fr/github-check-paths-missing-tracking-comment.880d4afe03e898ff.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from relative paths")

Pour résoudre ce problème, essayez d’ouvrir le chemin du fichier signalé par le workflow et d’ajouter l’identifiant de suivi à la fin des chemins relatifs.

Après avoir ajouté l’identifiant de suivi, enregistrez et envoyez vos modifications ; le workflow se déclenchera de nouveau pour les vérifier.
Si la vérification réussit, tout est en ordre.

### Vérifier la présence d’un identifiant de suivi dans les URL

Ce workflow vérifie que toutes les URL Web comportent un identifiant de suivi.
Ce dépôt est accessible à tous ; vous devez donc veiller à suivre les accès afin de savoir d’où provient le trafic.

Pour vérifier que vos URL comportent un identifiant de suivi, recherchez simplement le texte suivant `?wt.mc_id=` à la fin de l’URL.
S’il est ajouté à vos URL, cette vérification réussira.

Dans le cas contraire, vous pourriez obtenir l’erreur suivante.

![Capture d’écran d’un commentaire GitHub signalant l’absence d’identifiant de suivi dans les URL](../../translated_images/fr/github-check-urls-missing-tracking-comment.1bd00d20b24a1e2e.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows missing tracking from urls")

Pour résoudre ce problème, essayez d’ouvrir le chemin du fichier signalé par le workflow et d’ajouter l’identifiant de suivi à la fin des URL.

Après avoir ajouté l’identifiant de suivi, enregistrez et envoyez vos modifications ; le workflow se déclenchera de nouveau pour les vérifier.
Si la vérification réussit, tout est en ordre.

### Vérifier l’absence de paramètres régionaux dans les URL

Ce workflow vérifie qu’aucune URL Web ne contient de paramètres régionaux propres à un pays.
Ce dépôt est accessible partout dans le monde ; veillez donc à ne pas inclure les paramètres régionaux de votre pays dans les URL.

Pour vérifier que vos URL ne contiennent pas de paramètres régionaux propres à un pays, recherchez simplement le texte suivant `/en-us/` ou `/en/` ou tout autre paramètre régional linguistique, où que ce soit dans l’URL.
Si vos URL ne contiennent pas ce texte, cette vérification réussira.

Dans le cas contraire, vous pourriez obtenir l’erreur suivante.

![Capture d’écran d’un commentaire GitHub signalant la présence de paramètres régionaux de pays](../../translated_images/fr/github-check-country-locale-comment.2f4fe93228161dee.webp?WT.mc_id=academic-105485-koreyst "Screenshot from github comment that shows added country locale to urls")

Pour résoudre ce problème, essayez d’ouvrir le chemin du fichier signalé par le workflow et de supprimer les paramètres régionaux de pays des URL.

Après avoir supprimé les paramètres régionaux de pays, enregistrez et envoyez vos modifications ; le workflow se déclenchera de nouveau pour les vérifier.
Si la vérification réussit, tout est en ordre.

Félicitations! Nous vous répondrons dès que possible pour vous faire part de nos commentaires sur votre contribution.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->