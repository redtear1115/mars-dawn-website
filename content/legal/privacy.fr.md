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
