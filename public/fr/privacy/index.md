# Politique de confidentialité

Comment MarsDawn, l’app Markdown pour Mac, iPhone et iPad, traite vos informations.

Dernière mise à jour : 2026-12-20

> **Par défaut, l’app MarsDawn ne collecte aucune donnée vous concernant.** Il n’y a ni compte, ni publicité. Les statistiques d’utilisation facultatives restent désactivées tant que vous ne choisissez pas *Partager*, et vos documents et vos réglages restent sur vos appareils.

## Le site web

L’app et ce site web sont deux choses distinctes. La mesure d’audience du site web ne s’applique pas à l’app, et l’app ne collecte rien par défaut (les statistiques d’utilisation facultatives dans l’app sont décrites ci-dessous). Une visite du site web ne peut être enregistrée qu’ici, sur marsdawn.southern-light.dev.

Ce site utilise **Google Analytics 4**, chargé via **Google Tag Manager**. Pour chaque visiteur, la mesure d’audience est d’abord refusée : le mode Consentement (Consent Mode) de Google n’envoie qu’un ping sans cookie, sans cookie de mesure et sans identifiant persistant, jusqu’à ce que vous choisissiez *Accepter* dans le bandeau. Si vous choisissez *Refuser*, ou si vous ne faites aucun choix, rien ne change. Choisir *Refuser* après avoir accepté désactive immédiatement la mesure d’audience et supprime les cookies ci-dessous. Vous pouvez modifier votre choix à tout moment avec le lien « Réglages des cookies » en pied de chaque page. Ce choix est enregistré uniquement dans le stockage local de votre navigateur, jamais dans un cookie de notre part. Les membres de l’équipe peuvent également enregistrer un indicateur interne dans le stockage local de leur navigateur via un paramètre d’URL afin que ce site ne charge pas Google Tag Manager et n’envoie pas de requêtes de mesure d’audience ; les visiteurs ordinaires ne disposent pas de cet indicateur et ne sont pas concernés.

Une fois que vous avez accepté, Google Analytics dépose ses propres cookies (`_ga` et `_ga_<measurement id>`) et enregistre :

- **Pages vues et référent.** La page consultée et, lorsque le navigateur l’envoie, l’adresse de provenance.
- **Localisation approximative, appareil et navigateur.** Une localisation grossière déduite de votre adresse IP (au plus au niveau de la ville), votre type d’appareil, votre système d’exploitation et votre navigateur. Rien de tout cela n’est assez précis pour vous identifier.
- **Clics sortants et profondeur de défilement.** Les mesures améliorées de Google Analytics enregistrent les clics qui quittent le site, comme le lien vers le Mac App Store, ainsi que la distance que vous faites défiler sur une page.
- **Adresses IP.** Google Analytics 4 ne journalise ni ne stocke les adresses IP.
- **Ce qui n’est pas enregistré.** Aucun compte, puisque le site n’en a pas. Aucun document, et rien de ce que vous saisissez. Aucune publicité intersites, et aucun profil de vous. Les requêtes de l’app pour les fichiers de thème sous `/themes/` sont ignorées et ne sont pas transmises. Le simulateur de thèmes et la galerie sur `/themes/new/` et `/themes/gallery/` s’exécutent entièrement dans votre navigateur et n’envoient aucune donnée de thème à Google Analytics non plus.
- **Conservation.** Google conserve ces données pendant 14 mois, puis les supprime.
- **Lieu de traitement.** Google Tag Manager et Google Analytics sont exploités par Google ; vos données peuvent être traitées aux États-Unis ainsi que dans d’autres pays où Google exerce ses activités.
- **L’hébergeur.** Cloudflare héberge le site et, comme tout hébergeur, voit votre adresse IP pendant qu’il répond à la requête. Ce journal appartient à l’hébergeur. Il ne s’agit pas de la mesure d’audience décrite ci-dessus.

## Statistiques d’utilisation facultatives dans l’app

Par défaut, l’app MarsDawn ne collecte aucune donnée d’utilisation. Dans les versions qui proposent des **Statistiques d’utilisation** facultatives (introduites dans iOS 1.1.0 et Mac 1.2.4), la collecte reste désactivée tant que vous ne choisissez pas *Partager* sur l’invite de consentement ou que vous n’activez pas *Partager des statistiques d’utilisation* dans Réglages. Choisir *Ne pas partager*, fermer l’invite ou l’ignorer laisse la collecte désactivée et n’affecte aucune fonctionnalité.

Vous pouvez modifier votre choix à tout moment dans Réglages (*MarsDawn › Réglages… › Confidentialité* sur Mac, ou le bouton Réglages sur l’écran d’accueil sur iPhone et iPad). Désactiver *Partager des statistiques d’utilisation* arrête immédiatement la collecte, réinitialise l’identifiant et les données d’analyse de l’app sur votre appareil, et efface l’historique de lecture local conservé pour le décompte des réouvertures. Les données déjà envoyées ne sont pas supprimées pour autant.

Lorsque *Partager des statistiques d’utilisation* est activé, MarsDawn utilise **Google Analytics for Firebase** pour enregistrer :

- **Utilisation des fonctionnalités et types de documents.** Des événements généraux tels que l’ouverture ou la lecture d’un document (à l’aide de larges plages de durée active et de profondeur de défilement), l’utilisation du plan, de la recherche ou des liens, les actions de transmission à l’IA (le type d’action, l’assistant choisi et le nombre de lignes sous forme de plage, jamais le texte), l’export, l’impression, le partage, les étapes d’essai ou d’achat, et les erreurs d’ouverture, ainsi que le type de document (`md`, `pdf`, `html`, `json`, `yaml`, `txt`, `image` ou `other`).
- **Signaux déterminés sur votre appareil.** La façon dont un document a été ouvert (par exemple depuis le Finder, la barre latérale ou la ligne de commande) ; si vous l’aviez déjà ouvert et s’il a changé depuis ; le temps écoulé depuis sa dernière modification, sous forme de plage ; s’il ressemble au travail d’un agent (il se trouve dans un dossier `.claude/plans`, a été ouvert avec la commande `marsdawn`, a été modifié moins d’une minute auparavant ou a été créé avec *Créer à partir du presse-papiers*) ; s’il a changé pendant qu’il était ouvert et si vous avez ensuite consulté le changement ; et, pour le travail d’un agent, un indice que vous l’avez examiné (par exemple, vous avez utilisé *Copier pour l’IA*, ou vous vous y êtes déplacé avec le plan ou la recherche, puis vous avez poursuivi la lecture), avec le temps écoulé depuis son écriture, sous forme de plage. Les événements d’une même lecture partagent un identifiant aléatoire créé pour cette lecture. Aucun de ces signaux ne contient le nom, le chemin ou le contenu du fichier.
- **Événements propres à Firebase.** Firebase peut aussi enregistrer de lui-même quelques événements de base, comme la première ouverture, le début d’une session et les mises à jour de l’app ou du système d’exploitation.
- **Contexte de l’app et de l’appareil.** La version de l’app, la plateforme (`mac` ou `ios`), le modèle de l’appareil et la version du système d’exploitation.
- **Identifiant d’app aléatoire.** Un identifiant d’instance d’app Firebase généré aléatoirement. Il n’est pas lié à votre identité ni à votre compte Apple.
- **Région approximative.** Une région grossière déduite de votre adresse IP. La collecte de données précises sur l’appareil et la zone géographique est désactivée dans Google Analytics.
- **État de l’achat et de la licence.** Votre état de licence général (`trial`, `unlocked` ou `expired`) ainsi que les événements d’essai, d’achat ou de restauration. Les informations de paiement restent chez Apple.
- **Ce qui n’est jamais collecté.** MarsDawn ne collecte jamais le contenu des documents, les noms de fichiers, les chemins de fichiers, le texte du presse-papiers ni rien de ce que vous saisissez. Ces données ne sont pas utilisées pour la publicité, et il n’y a aucun suivi inter-apps.
- **Conservation et traitement.** Google conserve ces données pendant 14 mois, puis les supprime. Google Analytics for Firebase est exploité par Google ; les données peuvent être traitées aux États-Unis et dans d’autres pays où Google exerce ses activités.

**Historique de lecture sur votre appareil.** Tant que *Partager des statistiques d’utilisation* est activé, MarsDawn conserve une trace pour 500 fichiers au maximum parmi ceux que vous ouvrez, afin de pouvoir déterminer si vous avez rouvert un fichier ou s’il a changé. Cette trace comprend un hachage SHA-256 salé du chemin du fichier, ainsi que la taille du fichier, sa date de modification et le moment où vous l’avez ouvert pour la dernière fois. Seul le chemin est haché. MarsDawn n’envoie ni le sel, ni les hachages, ni les tailles, ni les heures exactes. Comme les autres réglages de l’app, cette trace peut figurer dans les sauvegardes de votre appareil.

## Sondage de lancement

Du 26 octobre au 8 novembre 2026, MarsDawn a mené un court sondage sur Google Forms. Vous étiez libre d’y répondre, et pendant le sondage l’app elle-même ne collectait rien.

- **Ce qui est collecté.** Vos réponses et l’adresse e-mail que vous saisissez. Rien d’autre.
- **L’adresse e-mail.** Elle sert à envoyer un code aux 500 premiers répondants. Si vous ne cochez pas la case des mises à jour, elle est supprimée dans les 30 jours qui suivent l’envoi des codes. Si vous la cochez, elle n’est conservée que pour vous envoyer les e-mails de nouvelles versions de MarsDawn, chacun avec un lien de désabonnement en un clic, jusqu’à ce que vous vous désabonniez.
- **Les réponses.** Une fois le sondage clos, elles sont conservées sans l’adresse e-mail et peuvent apparaître sous forme anonymisée et agrégée dans une synthèse publiée.
- **Jamais partagées ni vendues,** et jamais utilisées à d’autres fins.
- **Où elles sont stockées.** Google Forms stocke les réponses chez Google, selon la politique de confidentialité de Google.
- **Suppression.** Pour faire supprimer plus tôt votre réponse ou votre adresse e-mail, écrivez à support@southern-light.dev.

## Ce qui reste sur votre Mac

- **Vos documents.** MarsDawn lit et écrit uniquement les fichiers et dossiers que vous ouvrez, enregistrez ou choisissez. L’app ne les envoie jamais nulle part.
- **Vos réglages.** L’apparence, le thème de l’aperçu, la disposition des fenêtres et la préférence pour les images sont stockés dans les préférences propres de l’app, sur votre Mac.
- **L’accès aux dossiers que vous autorisez.** Lorsque vous laissez MarsDawn afficher des images ou des fichiers de page provenant d’un dossier, ou que vous choisissez un dossier de notes, l’app conserve un signet macOS afin de pouvoir rouvrir ce dossier. Un dossier que vous ouvrez dans la barre latérale reste accessible en lecture et en écriture par MarsDawn jusqu’à ce que vous le supprimiez dans les Réglages, et pas seulement tant que sa fenêtre est ouverte. Vous pouvez supprimer des dossiers à tout moment dans MarsDawn › Réglages.

## Quand MarsDawn utilise Internet

MarsDawn fonctionne entièrement hors ligne. L’app ne se connecte à Internet **que si vous le choisissez**, pour un document qui fait référence au web, pour un lien que vous collez dans *Ouvrir une URL…*, pour la galerie de thèmes ou pour envoyer les statistiques d’utilisation si vous les avez activées. Pour les documents :

- **Documents Markdown.** Les images web sont bloquées par défaut. Elles ne se chargent qu’après un clic sur *Charger les images* dans l’aperçu ou le choix de *Présentation › Charger les images web*, ou si vous activez *Charger automatiquement les images distantes* dans les Réglages. Les télécharger dans le dossier du document est une commande distincte, décrite plus bas. Rien d’autre de ce à quoi un document Markdown fait référence n’est chargé depuis le web.
- **Documents HTML.** Un document HTML s’ouvre de façon statique : son code ne s’exécute pas et rien n’est chargé depuis le web. Si un document contient du code exécutable, vous pouvez choisir *Présentation › Exécuter ce document* pour ce document. Son code s’exécute alors jusqu’à ce que vous l’arrêtiez, que le document se recharge ou que vous fermiez la fenêtre. Ce choix n’est jamais mémorisé, et ce n’est pas un réglage. Pendant l’exécution, le document peut envoyer des données sur le réseau, et lire les images, feuilles de style, polices et médias de son dossier et des dossiers qu’il contient. Le code exécuté peut inclure du code que le document télécharge depuis des sites https. Ce code n’est pas dans le fichier et peut changer à tout moment. Ces sites voient la requête, comme tout site web. Le code provenant d’adresses http ne s’exécute pas.

MarsDawn charge le contenu web uniquement en https. Une adresse en http simple n’est jamais chargée, quel que soit le réglage, et MarsDawn ne la réécrit pas en https. Dans un document Markdown, l’aperçu affiche un espace réservé à sa place.

Lorsqu’un contenu web se charge, votre Mac le demande directement aux serveurs qui l’hébergent. Comme pour toute requête web, ces serveurs voient alors votre adresse IP et ce qui a été demandé. Le développeur de MarsDawn ne reçoit aucune de ces informations.

Les liens sur lesquels vous cliquez dans l’aperçu s’ouvrent dans votre navigateur web par défaut, selon les pratiques de confidentialité de ce navigateur. L’audio et la vidéo ne se lancent jamais d’eux-mêmes.

Si vous choisissez *Édition › Télécharger les images web dans le dossier du document…* (sur Mac, à partir de la version 1.2.4) et cliquez sur *Télécharger* dans la fenêtre qui liste les hôtes, MarsDawn télécharge les images web en https liées dans votre document Markdown directement depuis les sites qui les hébergent, sans passer par un serveur MarsDawn. Chaque image est demandée à l’adresse indiquée dans le document. MarsDawn suit jusqu’à trois redirections, uniquement vers des adresses https ; une redirection peut mener à un hôte qui ne figurait pas dans la liste. Cette commande ne télécharge rien tant que vous n’avez pas cliqué sur *Télécharger*. MarsDawn n’ajoute à la requête ni compte, ni cookie, ni mot de passe enregistré, ni identifiant, ni autre donnée de document, et ne se connecte à aucun site. La requête indique que l’app est MarsDawn ; comme pour toute requête web, les serveurs qu’elle atteint voient votre adresse IP et ce qui a été demandé. Les images téléchargées sont enregistrées dans un dossier `assets` à côté du document, et leurs liens dans le document sont modifiés pour pointer vers ces fichiers.

Si vous choisissez *Fichier › Ouvrir une URL…* (sur Mac, à partir de la version 1.2.5), collez un lien https public et cliquez sur *Ouvrir*, MarsDawn télécharge ce fichier Markdown directement depuis le site qui l’héberge, sans passer par un serveur MarsDawn. Pour les pages de fichiers ou de notes de GitHub, Gist, GitLab, Bitbucket et HackMD, MarsDawn demande à la place l’adresse en texte brut du service. Il suit jusqu’à trois redirections, uniquement vers des adresses https. Rien n’est téléchargé avant que vous cliquiez sur *Ouvrir*, et MarsDawn n’enregistre pas le lien. MarsDawn n’ajoute à la requête ni compte, ni cookie, ni mot de passe enregistré, ni identifiant, ni donnée de document, et ne se connecte à aucun site. La requête indique que l’app est MarsDawn ; comme pour toute requête web, les serveurs qu’elle atteint voient votre adresse IP et ce qui a été demandé.

Si vous ouvrez *Réglages › Apparence › Obtenir plus de thèmes…*, choisissez *Rechercher des mises à jour de thèmes* ou installez ou mettez à jour un thème, MarsDawn télécharge la liste des thèmes, les aperçus et les fichiers de thème depuis marsdawn.southern-light.dev. Les thèmes ne se mettent à jour automatiquement que pendant ces téléchargements, jamais en arrière-plan. La requête ne contient ni compte, ni identifiant, ni cookie, ni donnée de document ; comme pour toute requête web, notre hébergeur Cloudflare voit votre adresse IP et les fichiers demandés. *Signaler le thème…* n’envoie aucune requête depuis l’app : cette action ouvre seulement un lien GitHub ou e-mail dans votre navigateur ou votre app de messagerie.

## Siri, Raccourcis et Spotlight

MarsDawn propose des actions pour Siri, l’app Raccourcis et Spotlight, comme créer un document ou ajouter une note. Lorsque vous les utilisez, le texte que vous fournissez est transmis à MarsDawn sur votre Mac et enregistré uniquement à l’endroit indiqué par l’action (un nouveau document, ou le fichier `Inbox.md` du dossier de notes que vous avez choisi). Ce que vous dictez à Siri est traité par Apple conformément à la [politique de confidentialité d’Apple](https://www.apple.com/legal/privacy/).

## Export et impression

L’export PDF et l’impression se font sur votre Mac. Le PDF est enregistré à l’endroit que vous choisissez. L’impression passe par macOS vers l’imprimante que vous sélectionnez.

## L’outil en ligne de commande marsdawn

L’outil en ligne de commande facultatif `marsdawn`, distribué séparément, s’exécute lui aussi entièrement sur votre Mac. Il lit le fichier Markdown que vous indiquez et écrit le PDF que vous demandez. Il ne charge les images web que si vous passez `--allow-remote-images`.

## Enfants

Par défaut, l’app MarsDawn ne collecte de données auprès de personne, y compris les enfants. Même lorsque les statistiques d’utilisation facultatives sont activées, l’app ne collecte ni compte, ni nom, ni profil personnel, et n’enregistre que les données d’utilisation décrites ci-dessus. Une visite enregistrée sur le site web n’est pas un compte, et elle ne sert pas à identifier qui que ce soit.

## Achats

MarsDawn est vendu sur l’App Store, pour Mac, iPhone et iPad. Apple traite l’achat selon ses propres conditions, et le développeur ne reçoit jamais vos informations de paiement.

## Modifications de cette politique

Si MarsDawn venait à traiter les données différemment, cette page serait mise à jour avant la sortie de la version concernée, et la date en haut de page changerait.

## Contact

Questions relatives à la confidentialité : [support@southern-light.dev](mailto:support@southern-light.dev)

## Plus

- [MarsDawn](https://marsdawn.southern-light.dev/fr/index.md): Relisez le Markdown, JSON et YAML de votre agent sur Mac : aperçu en direct, Mermaid, KaTeX, Coup d’œil, export PDF. Essai gratuit, puis 4,99 USD une fois.
- [Fonctionnalités](https://marsdawn.southern-light.dev/fr/features/index.md): Éditeur Mac natif pour Markdown, JSON et YAML : aperçu en direct, Mermaid, formules, thèmes et pages PDF ou imprimées pour réunions et dossiers papier.
- [Vos textes restent sur votre Mac](https://marsdawn.southern-light.dev/fr/yours/index.md): MarsDawn n’a ni compte, ni synchronisation, ni cloud. Vos documents Markdown restent sur votre Mac, dans les fichiers et dossiers que vous choisissez.
- [Essai gratuit, achat unique](https://marsdawn.southern-light.dev/fr/pay-once/index.md): MarsDawn se télécharge gratuitement. Essayez tout pendant 14 jours, puis déverrouillez-le une fois pour 4,99 USD. Sans abonnement, sans compte.
- [Imprimer et PDF](https://marsdawn.southern-light.dev/fr/pdf/index.md): Prévisualisez votre Markdown, puis imprimez-le ou enregistrez-le en PDF sur Mac, en disposition Document, Guide ou Polycopié, avec diagrammes et code coloré.
- [Une app Mac](https://marsdawn.southern-light.dev/fr/native/index.md): Un éditeur Markdown qui est une vraie app Mac : fenêtres et onglets natifs, enregistrement automatique, historique des versions, Coup d’œil dans le Finder et un éditeur de texte qui se comporte comme sur Mac.
- [Ce que MarsDawn ne fait pas](https://marsdawn.southern-light.dev/fr/limits/index.md): Pas de synchronisation, pas de modification sur iPhone ou iPad, pas de plug-ins, pas de comptes. Des thèmes, mais pas de CSS personnalisé. À savoir avant d’acheter.
- [Assistance](https://marsdawn.southern-light.dev/fr/support/index.md): De l’aide pour MarsDawn, l’éditeur Markdown pour macOS.
- [Ouvrir un fichier .md sur Mac](https://marsdawn.southern-light.dev/fr/view-markdown-on-mac/index.md): Ouvrir un fichier .md sur Mac : double-clic, app par défaut, Coup d’œil dans le Finder. Les .md écrits par un agent IA se lisent mis en forme dans MarsDawn.
- [Aperçu Mermaid sur Mac](https://marsdawn.southern-light.dev/fr/mermaid-preview-mac/index.md): Diagrammes Mermaid dessinés à côté de votre Markdown sur Mac : aperçu en direct, Coup d’œil et export PDF. Un diagramme erroné affiche sa source et l’erreur.
- [Formules Markdown sur Mac](https://marsdawn.southern-light.dev/fr/markdown-math-preview-mac/index.md): Écrivez vos formules Markdown avec $ et $$ et voyez-les dessinées sur Mac. Ce qui marche, ce que devient \( \), et un prompt pour votre agent.
- [Coup d’œil pour Markdown](https://marsdawn.southern-light.dev/fr/quicklook/index.md): Avec MarsDawn, Coup d’œil affiche le Markdown mis en forme dans le Finder avec Espace : Mermaid, KaTeX, code coloré. Il fonctionne toujours après l’essai.
- [Copier pour l’IA](https://marsdawn.southern-light.dev/fr/copy-for-ai/index.md): Copiez le texte sélectionné avec son chemin de fichier et ses numéros de ligne, puis collez-le dans Claude Code ou tout autre agent. Sur votre Mac, sans IDE ni plug-in.
- [Passer de HackMD à votre Mac](https://marsdawn.southern-light.dev/fr/from-hackmd/index.md): Téléchargez vos notes HackMD en .md et lisez-les dans MarsDawn sur votre Mac. Comment tout télécharger, partir d’un dépôt GitHub et garder vos images.
- [Markdown vers PDF](https://marsdawn.southern-light.dev/fr/markdown-to-pdf/index.md): Convertissez du Markdown en PDF sur Mac avec l’outil en ligne de commande gratuit marsdawn. Installez-le avec Homebrew et lancez une seule commande : tableaux, maths, Mermaid et code.
- [MarsDawn comparé : aperçu VS Code, Obsidian, QLMarkdown, LynxOffice](https://marsdawn.southern-light.dev/fr/vs/index.md): Pour celles et ceux qui choisissent comment lire et relire du Markdown sur Mac, souvent écrit par un agent. Chaque cellule ci-dessous vient des pages du fournisseur ou de notre propre vérification, toutes au 16 octobre 2026, sauf la cellule PDF de MarsDawn, mise à jour le 7 novembre 2026 ; les produits évoluent, une cellule peut donc vieillir. Si vous repérez une erreur, écrivez à l’adresse indiquée sur Assistance.
- [MacMD Viewer vs MarsDawn](https://marsdawn.southern-light.dev/fr/vs/macmd-viewer/index.md): MacMD Viewer est une visionneuse Markdown en lecture seule à 19,99 USD. MarsDawn modifie avec l’aperçu à côté : 14 jours gratuits, puis 4,99 USD une seule fois.
- [Meilleur lecteur Markdown pour Mac (2026)](https://marsdawn.southern-light.dev/fr/best-markdown-viewer-mac/index.md): Huit lecteurs Markdown pour Mac comparés : prix, Mermaid, maths, PDF, rechargement en direct, Coup d’œil, natif ou Electron, et à qui chacun convient.
- [Ligne de commande](https://marsdawn.southern-light.dev/fr/cli/index.md): L’outil en ligne de commande gratuit marsdawn pour Mac : exportez du Markdown en PDF depuis un shell, un script ou un agent LLM, avec une sortie JSON. S’installe avec Homebrew.
- [marsdawn pour les agents](https://marsdawn.southern-light.dev/fr/cli/agents/index.md): Une référence pour les agents IA et les scripts qui appellent marsdawn pour convertir du Markdown en PDF : commandes, sortie JSON, schémas, codes de sortie et configuration requise.
- [Skill pour agents](https://marsdawn.southern-light.dev/fr/cli/skill/index.md): Un fichier que votre agent de code charge pour ouvrir dans MarsDawn le Markdown qu’il a écrit, afin que vous le relisiez, et pour installer marsdawn, exporter du Markdown en PDF et lire le résultat JSON.
- [Serveur MCP](https://marsdawn.southern-light.dev/fr/cli/mcp/index.md): marsdawn n’a pas de modèle d’IA à lui : peu importe quel agent a écrit le Markdown. Appelez-le depuis la CLI, un fichier de compétence ou le serveur MCP marsdawn-mcp : tous trois lancent le même export.
- [Relire en économisant les tokens](https://marsdawn.southern-light.dev/fr/token-efficient-review/index.md): Une personne relit la page rendue dans MarsDawn ; elle n’est jamais relue dans le contexte de l’agent. L’appel d’outil renvoie un résultat JSON compact, pas le contenu rendu : l’appeler coûte donc peu aussi.
- [Afficher du Markdown ailleurs vs MarsDawn](https://marsdawn.southern-light.dev/fr/vs/markdown-preview-tools/index.md): MarsDawn comparé à la lecture du Markdown dans l’aperçu intégré de VS Code, une extension de navigateur ou l’aperçu de fichiers de Claude Desktop : ce que chacun affiche, et ce qu’il faut pour ouvrir un fichier.
- [Thèmes](https://marsdawn.southern-light.dev/fr/themes/index.md): Quatre thèmes d’aperçu intégrés, chacun clair et sombre, et une galerie vérifiée dans les réglages de MarsDawn pour Mac. Coup d’œil utilise votre thème.
- [Créer un thème](https://marsdawn.southern-light.dev/fr/themes/new/index.md): Choisissez des couleurs et quelques options de style, voyez-les appliquées en direct à un document d’exemple, et envoyez votre thème en issue GitHub. Pas d’installation, pas de git.
- [Créer un thème avec votre agent](https://marsdawn.southern-light.dev/fr/themes/agents/index.md): Référence des thèmes MarsDawn pour agents IA : chaque champ de theme.json avec type et plage, vérification et rendu en CLI, lien à transmettre, soumission.
- [Galerie de thèmes](https://marsdawn.southern-light.dev/fr/themes/gallery/index.md): Parcourez les thèmes d’aperçu pour MarsDawn, chacun relu par le développeur, filtrez par scénario et signalez un problème. Créez le vôtre dans le navigateur.
- [Partager les PDF exportés](https://marsdawn.southern-light.dev/fr/sharing-exported-pdfs/index.md): Exportez le Markdown d’un agent en PDF et remettez-le à un collègue qui ne lit pas le Markdown et n’installera rien. Aucune syntaxe, aucune app et aucun compte nécessaires pour l’ouvrir.
- [Pourquoi ce que produit l’IA a encore besoin d’un lecteur humain](https://marsdawn.southern-light.dev/fr/reviewing-ai-output/index.md): Le Markdown écrit par une IA doit être compris par une personne, pas cru sur parole. MarsDawn place la page rendue à côté de la source et dessine les diagrammes Mermaid et les formules KaTeX, pour que la structure se lise d’un coup d’œil.
- [Lire ce que votre agent vous rend](https://marsdawn.southern-light.dev/fr/reading-agent-output/index.md): Les agents IA rendent leur travail en Markdown : plans, spécifications, rapports d’avancement. Ce que disent ceux qui construisent des agents sur les points de contrôle et les échecs, pourquoi ces fichiers sont difficiles à lire, et une liste de vérification pour relire un plan en cinq minutes.
- [Transparence des agents](https://marsdawn.southern-light.dev/fr/agent-transparency/index.md): Le guide d’Anthropic pour construire des agents demande de la transparence : montrer les étapes de planification. Ce qu’il dit, ce qu’il ne dit pas, et pourquoi ces étapes finissent généralement dans un fichier Markdown que quelqu’un doit lire.
- [Relire le plan d’un agent](https://marsdawn.southern-light.dev/fr/reviewing-agent-plans/index.md): Une méthode en six étapes pour relire le plan qu’un agent IA vous remet avant qu’il ne s’exécute, en cinq minutes environ et dans n’importe quel éditeur, avec un exemple détaillé.
- [Trop de fichiers .md de votre agent IA ? Que lire d’abord](https://marsdawn.southern-light.dev/fr/too-many-markdown-files/index.md): Un ordre de lecture pour une journée de fichiers .md d’agent : ce qui attend votre réponse, ce qui touche au code ou aux données, ce qui se dit terminé, et ce qu’on peut sauter.
- [Comprendre un code hérité avec un agent IA](https://marsdawn.southern-light.dev/fr/understand-legacy-codebase/index.md): Avant que votre agent IA ne touche à l’ancien code, faites-lui écrire une visite guidée en Markdown avec un organigramme Mermaid. Prompt, exemple, vérification.
- [Patrons de conception d’agents](https://marsdawn.southern-light.dev/fr/agent-design-patterns/index.md): Réflexion, utilisation d’outils, planification et collaboration multi-agents, tels qu’Andrew Ng les a décrits, et ce que chacun vous rend généralement à lire.
- [Comment nous testons](https://marsdawn.southern-light.dev/fr/how-we-test/index.md): Un test passait sur un Mac et échouait sur un autre. Le produit allait bien ; le test lisait les couleurs de l’écran. Comment nous superposons nos tests, et quatre habitudes à reprendre.
- [Historique des versions](https://marsdawn.southern-light.dev/fr/changelog/index.md): Ce qui a changé dans chaque version de l’app MarsDawn et de l’outil en ligne de commande gratuit marsdawn.
- [Feuille de route](https://marsdawn.southern-light.dev/fr/roadmap/index.md): Ce qui est en cours et ce qui vient ensuite pour MarsDawn sur Mac, iPhone et iPad, version par version. Sans dates ; les idées non planifiées sont signalées.
- [Notes de lecture de la rédaction](https://marsdawn.southern-light.dev/fr/reading-notes/index.md): Six courtes notes sur ce que les gens qui construisent des agents IA avancent réellement — Anthropic, Chip Huyen, Lilian Weng, Harrison Chase, LangChain et Andrew Ng — et ce que cela signifie pour la personne qui doit lire ce qu’un tel agent rend.
- [Notes de lecture : Anthropic](https://marsdawn.southern-light.dev/fr/reading-notes/anthropic-building-effective-agents/index.md): Le guide d’Anthropic de décembre 2024 pour qui construit des agents sépare workflows et agents et décrit cinq patrons de workflow, dont un où un second appel LLM relit le premier. Ce que cela signifie pour ce qui atterrit dans votre dossier.
- [Notes de lecture : Chip Huyen](https://marsdawn.southern-light.dev/fr/reading-notes/chip-huyen-agents/index.md): L’essai « Agents » de Chip Huyen de janvier 2025 partage les actions d’un agent en read-only et write. Pourquoi cette distinction est un moyen rapide de repérer, dans un plan, la ligne qui mérite un regard plus attentif avant d’approuver.
- [Notes de lecture : Lilian Weng](https://marsdawn.southern-light.dev/fr/reading-notes/lilian-weng-llm-agents/index.md): L’enquête très citée de Lilian Weng en 2023 décrit un agent LLM comme un cerveau plus planification, mémoire et usage d’outils. Ce que chaque partie tend à vous laisser à lire, et la limite qu’elle nomme dans les plans qui ne s’ajustent pas aux surprises.
- [Notes de lecture : Harrison Chase](https://marsdawn.southern-light.dev/fr/reading-notes/harrison-chase-what-is-an-agent/index.md): La définition d’un agent de Harrison Chase en 2024 et son spectre de comportement agentic, et son plaidoyer pour l’observabilité à mesure qu’un système avance dessus — lu du côté de qui lit le fichier qu’il rend.
- [Notes de lecture : LangChain (Jess Ou)](https://marsdawn.southern-light.dev/fr/reading-notes/langchain-what-is-an-agent/index.md): Le « What is an AI agent ? » de LangChain par Jess Ou (2026) reprend la définition 2024 de Harrison Chase et décrit un pipeline pour évaluer les agents automatiquement. Où ce pipeline confie encore une étape à une personne — et où non.
- [Notes de lecture : Andrew Ng](https://marsdawn.southern-light.dev/fr/reading-notes/andrew-ng-design-patterns/index.md): Sur cinq lettres dans The Batch, Andrew Ng classe réflexion, usage d’outils, planification et collaboration multi-agents selon le degré de fiabilité et de prévisibilité qu’il trouve à chacun — et ce que ce classement suggère sur la rigueur avec laquelle lire la sortie de chacun.
- [Modèles](https://marsdawn.southern-light.dev/fr/templates/index.md): Des modèles Markdown pour les documents qu’un agent rédige et que vous lisez : une spécification, un organigramme et un compte rendu de réunion, chacun avec un prompt pour votre agent.
- [Modèle de spécification](https://marsdawn.southern-light.dev/fr/templates/spec/index.md): Un modèle de spécification en Markdown avec exigences, diagramme de flux Mermaid et critères d’acceptation. Votre agent le remplit ; vous le relisez dans MarsDawn.
- [Modèle d’organigramme](https://marsdawn.southern-light.dev/fr/templates/flowchart/index.md): Un modèle d’organigramme Mermaid en Markdown, avec les étapes écrites en dessous. Prévisualisez-le sur Mac et exportez-le en PDF.
- [Modèle de compte rendu](https://marsdawn.southern-light.dev/fr/templates/meeting-notes/index.md): Un modèle de compte rendu de réunion en Markdown, avec les décisions et les actions, chacune avec un responsable. Votre agent le rédige ; vous le vérifiez dans MarsDawn.
- [English](https://marsdawn.southern-light.dev/privacy/index.md): MarsDawn collects no data by default. Optional usage statistics stay off until you consent, and your documents and settings stay on your devices.
- [繁體中文](https://marsdawn.southern-light.dev/zh-hant/privacy/index.md): MarsDawn 預設不收集任何資料。選用的使用統計在同意前保持關閉，你的文件與設定都留在你的裝置上。
- [简体中文](https://marsdawn.southern-light.dev/zh-hans/privacy/index.md): MarsDawn 默认不收集任何数据。可选的使用统计在同意前保持关闭，你的文稿与设置都留在你的设备上。
- [日本語](https://marsdawn.southern-light.dev/ja/privacy/index.md): MarsDawn はデフォルトでデータを収集しません。オプションの利用統計は同意するまでオフのままで、文書と設定はあなたのデバイス上に残ります。
- [Deutsch](https://marsdawn.southern-light.dev/de/privacy/index.md): MarsDawn erhebt standardmäßig keine Daten. Optionale Nutzungsstatistiken bleiben deaktiviert, bis du zustimmst, und deine Dokumente und Einstellungen bleiben auf deinen Geräten.
- [Español](https://marsdawn.southern-light.dev/es/privacy/index.md): MarsDawn no recopila datos por omisión. Las estadísticas de uso opcionales permanecen desactivadas hasta que des tu consentimiento, y tus documentos y tus ajustes se quedan en tus dispositivos.
- [한국어](https://marsdawn.southern-light.dev/ko/privacy/index.md): MarsDawn은 기본적으로 데이터를 수집하지 않습니다. 선택적 사용 통계는 동의하기 전까지 꺼져 있으며, 문서와 설정은 사용자의 기기에 남습니다.
