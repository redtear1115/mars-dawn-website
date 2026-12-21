# Vous héritez d’un vieux code ? La carte avant les changements.

Vous reprenez un ancien projet, celui de quelqu’un d’autre ou le vôtre d’il y a des années ? Ne commencez pas par demander à votre agent de réparer quoi que ce soit. Demandez-lui d’abord une visite guidée : les points d’entrée, les principaux modules, un chemin à travers les données, les zones dangereuses et ce dont il n’est pas sûr, dans un seul fichier Markdown avec un organigramme Mermaid. Puis vérifiez cette visite dans le code.

## Avant le premier prompt

- Si le projet a un `CLAUDE.md` ou un `AGENTS.md`, ouvrez-le d’abord. Claude Code lit `CLAUDE.md` au début de chaque session et Codex lit `AGENTS.md` avant de commencer à travailler : une vieille consigne peut envoyer votre agent là où vous ne l’attendiez pas.
- Si le projet est sous git, lancez `git status` et notez ce qui est déjà modifié.

## 1. Demander une visite guidée, pas une modification

```
Je reprends ce projet. Ne modifie, ne déplace et ne supprime aucun fichier, et n’installe rien. Ne lance ni l’application, ni les tests, ni des scripts sans me le demander d’abord. Le seul fichier que tu écris est TOUR.md.

Lis le code et écris TOUR.md avec ces sections :

1. Ce que ça fait : trois lignes au maximum.
2. Points d’entrée : tous les endroits où l’exécution commence (serveurs, commandes CLI, tâches cron, workers de file d’attente), chacun avec son emplacement et le nom de la fonction.
3. Modules principaux : une ligne chacun : chemin, à quoi il sert, qui l’appelle.
4. Un chemin de bout en bout : choisis le point d’entrée le plus important et suis-le pas à pas, de la donnée reçue au résultat enregistré. Chaque étape donne son emplacement et sa fonction.
5. Un organigramme Mermaid de ce chemin : un nœud par étape, numéroté comme dans la liste ci-dessus. Mets chaque libellé entre guillemets droits ("). Trace les liens déduits en flèches pointillées.
6. Zones dangereuses : le code qui supprime, migre, envoie ou paie ; l’état global partagé ; tout ce qui est important et sans tests.
7. Incertitudes : chaque supposition, chaque appel que tu n’as pas pu suivre et chaque partie que tu n’as pas lue.

Écris chaque emplacement sous la forme `chemin:ligne`, entre backticks. Ne cite pas une ligne que tu n’as pas ouverte. Marque chaque affirmation (lu) si tu as ouvert le code, (déduit) si elle vient des noms, des commentaires ou de la documentation, ou (inconnu). Quand les commentaires ou le README contredisent le code, dis-le. Ne recopie ni clés, ni mots de passe, ni données personnelles dans le fichier.
```

Sur un gros projet, demandez un dossier ou un chemin à la fois. Une visite plus courte, c’est une visite que vous pouvez vérifier jusqu’au bout.

## Ce que vous devriez obtenir

Un backend de boutique inventé :

````markdown
# Visite guidée : shop-backend

## Ce que ça fait

Reçoit les commandes de la boutique en ligne, débite la carte et envoie un reçu par e-mail.

## Points d’entrée

- `server.js:12` `start()` : démarre le serveur HTTP. (lu)
- `jobs/receipts.js:8` `run()` : envoie par e-mail les reçus des commandes qui n’en ont pas encore. (lu)

## Modules principaux

| Chemin | À quoi il sert | Appelé par |
|---|---|---|
| `routes/orders.js` | Vérifie la requête, puis appelle le paiement | `server.js` (lu) |
| `services/checkout.js` | Calcule le panier, débite la carte, enregistre la commande | `routes/orders.js` (lu) |
| `db/orders.js` | Lit et écrit la table des commandes | paiement, tâche des reçus (lu) |

## Un chemin : passer une commande

1. `routes/orders.js:21` `createOrder()` vérifie le corps de la requête. (lu)
2. `services/checkout.js:14` `priceCart()` additionne le total. (lu)
3. `services/checkout.js:40` `charge()` appelle le prestataire de paiement. Une carte refusée donne un 402. (lu)
4. `db/orders.js:9` `insertOrder()` enregistre la commande. (lu)
5. `jobs/receipts.js:8` `run()` la récupère plus tard et envoie le reçu. (déduit : les deux utilisent la colonne `receipt_sent`, et je n’ai trouvé aucun appel direct)

## Organigramme

```mermaid
flowchart TD
    S1["1. createOrder()<br/>routes/orders.js:21"] --> S2["2. priceCart()<br/>services/checkout.js:14"]
    S2 --> S3["3. charge()<br/>services/checkout.js:40"]
    S3 -->|"payé"| S4["4. insertOrder()<br/>db/orders.js:9"]
    S3 -->|"refusé"| E["Renvoyer 402"]
    S4 -.->|"déduit"| S5["5. run()<br/>jobs/receipts.js:8"]
```

## Zones dangereuses

- `services/checkout.js:40` : débite la carte avant que la commande soit enregistrée. Si l’enregistrement échoue, le client a payé et il n’y a pas de commande. (lu)
- `jobs/receipts.js:8` : envoie des e-mails à de vrais clients. (lu)
- Je n’ai trouvé aucun test pour `services/checkout.js`. (lu)

## Incertitudes

- Ce qui lance `jobs/receipts.js`, et à quelle fréquence. Il n’y a pas de crontab dans le dépôt. (inconnu)
- Je n’ai pas lu `admin/`. (inconnu)
````

![MarsDawn sur un Mac avec TOUR.md ouvert : la source Markdown à gauche, l’organigramme de la commande dessiné à droite.](https://marsdawn.southern-light.dev/assets/screens/tour-en-2360.png)

N’importe quelle visionneuse qui dessine Mermaid fera l’affaire. Sur Mac, MarsDawn peut afficher la source et l’organigramme dessiné côte à côte (⌘2), et quand un diagramme ne se dessine pas, l’aperçu affiche [le message d’erreur de Mermaid](/fr/mermaid-preview-mac/).

L’une des causes qui empêchent un organigramme de se dessiner : des parenthèses dans un libellé sans guillemets. `A[createOrder()]` échoue, `A["createOrder()"]` fonctionne. Pour écrire votre propre organigramme, partez du [modèle d’organigramme](/fr/templates/flowchart/).

## 2. Vérifier dans le code

1. Sous git : relancez `git status`. La seule nouveauté devrait être `TOUR.md`.
2. Lisez d’abord « Incertitudes ». C’est là que la carte est blanche.
3. Affichez chaque ligne que la visite cite (depuis la racine du projet, dans un shell Unix) :

   ```sh
   grep -oE '`[^` ]+:[0-9]+`' TOUR.md | tr -d '`' | sort -u | while IFS=: read -r f n; do printf '%s:%s  %s\n' "$f" "$n" "$(sed -n "${n}p" "$f")"; done
   ```

   Un fichier introuvable, une ligne vide ou une ligne qui ne correspond pas à l’affirmation : la section n’est pas vérifiée. Faites-la refaire par l’agent.
4. Parcourez ce chemin dans le code source, dans l’ordre. Chaque étape mène-t-elle vraiment à la suivante ? Manque-t-il des branches ou des retours d’erreur ? Cherchez les autres appelants : `grep -rn "priceCart" .`
5. Regardez l’organigramme. Pour chaque flèche pleine, vous devez pouvoir montrer la ligne qui déclenche l’étape suivante. Sinon, considérez que c’est une supposition.
6. Une fois ce chemin validé, passez au point d’entrée suivant. Quand vous trouvez une erreur, faites corriger `TOUR.md` par l’agent, pour que la version conservée soit la bonne.

## 3. Repérer les suppositions

« (lu) » est une étiquette posée par l’agent lui-même, pas une preuve : vérifiez-en aussi quelques-unes. Redoublez d’attention devant :

- Une ligne citée qui ne contient pas la fonction annoncée.
- Des mots comme « probablement », « sans doute », « généralement » ou « devrait ».
- Une description qui ne fait que répéter le nom : « `UserManager` gère les utilisateurs. »
- Une explication bien tournée, mais sans numéro de ligne.
- Des appels qui passent par des noms d’événements, des chaînes, la réflexion ou la configuration. Demandez : « Quelle ligne fait cet appel ? »

## Avant de changer quoi que ce soit

Quand la visite correspond au code, demandez un plan avant toute modification, et [relisez le plan](/fr/reviewing-agent-plans/) avant son exécution.

## Pour aller plus loin

- Comment lire ce qu’écrit votre agent : [Lire ce que votre agent vous rend](/fr/reading-agent-output/).
- Claude Code sur Mac : [Laissez l’agent ouvrir ce qu’il a écrit](/fr/claude-code-markdown-viewer/).

## Plus

- [MarsDawn](https://marsdawn.southern-light.dev/fr/index.md): Relisez le Markdown, JSON et YAML de votre agent sur Mac : aperçu en direct, Mermaid, KaTeX, Coup d’œil, export PDF. Essai gratuit, puis 9,99 USD une fois.
- [Fonctionnalités](https://marsdawn.southern-light.dev/fr/features/index.md): Éditeur Mac natif pour Markdown, JSON et YAML : aperçu en direct, Mermaid, formules, thèmes et pages PDF ou imprimées pour réunions et dossiers papier.
- [Vos textes restent sur votre Mac](https://marsdawn.southern-light.dev/fr/yours/index.md): MarsDawn n’a ni compte, ni synchronisation, ni cloud. Vos documents Markdown restent sur votre Mac, dans les fichiers et dossiers que vous choisissez.
- [Essai gratuit, achat unique](https://marsdawn.southern-light.dev/fr/pay-once/index.md): MarsDawn se télécharge gratuitement. Essayez tout pendant 14 jours, puis déverrouillez-le une fois pour 9,99 USD. Sans abonnement, sans compte.
- [Imprimer et PDF](https://marsdawn.southern-light.dev/fr/pdf/index.md): Prévisualisez votre Markdown, puis imprimez-le ou enregistrez-le en PDF sur Mac, en disposition Document, Guide ou Polycopié, avec diagrammes et code coloré.
- [Une app Mac](https://marsdawn.southern-light.dev/fr/native/index.md): Un éditeur Markdown qui est une vraie app Mac : fenêtres et onglets natifs, enregistrement automatique, historique des versions, Coup d’œil dans le Finder et un éditeur de texte qui se comporte comme sur Mac.
- [Ce que MarsDawn ne fait pas](https://marsdawn.southern-light.dev/fr/limits/index.md): Pas de synchronisation, pas de modification sur iPhone ou iPad, pas de plug-ins, pas de comptes. Des thèmes, mais pas de CSS personnalisé. À savoir avant d’acheter.
- [Assistance](https://marsdawn.southern-light.dev/fr/support/index.md): De l’aide pour MarsDawn, l’éditeur Markdown pour macOS.
- [Politique de confidentialité](https://marsdawn.southern-light.dev/fr/privacy/index.md): MarsDawn ne collecte aucune donnée par défaut. Les statistiques d’utilisation facultatives restent désactivées tant que vous n’y consentez pas, et vos documents et vos réglages restent sur vos appareils.
- [Ouvrir un fichier .md sur Mac](https://marsdawn.southern-light.dev/fr/view-markdown-on-mac/index.md): Ouvrir un fichier .md sur Mac : double-clic, app par défaut, Coup d’œil dans le Finder. Les .md écrits par un agent IA se lisent mis en forme dans MarsDawn.
- [Aperçu Mermaid sur Mac](https://marsdawn.southern-light.dev/fr/mermaid-preview-mac/index.md): Diagrammes Mermaid dessinés à côté de votre Markdown sur Mac : aperçu en direct, Coup d’œil et export PDF. Un diagramme erroné affiche l’erreur et la ligne.
- [Formules Markdown sur Mac](https://marsdawn.southern-light.dev/fr/markdown-math-preview-mac/index.md): Écrivez vos formules Markdown avec $ et $$ et voyez-les dessinées sur Mac. Ce qui marche, ce que devient \( \), et un prompt pour votre agent.
- [Coup d’œil pour Markdown](https://marsdawn.southern-light.dev/fr/quicklook/index.md): Avec MarsDawn, Coup d’œil affiche le Markdown mis en forme dans le Finder avec Espace : Mermaid, KaTeX, code coloré. Il fonctionne toujours après l’essai.
- [Copier pour l’IA](https://marsdawn.southern-light.dev/fr/copy-for-ai/index.md): Copiez le texte sélectionné avec son chemin de fichier et ses numéros de ligne, puis collez-le dans Claude Code ou tout autre agent. Sur votre Mac, sans IDE ni plug-in.
- [Passer de HackMD à votre Mac](https://marsdawn.southern-light.dev/fr/from-hackmd/index.md): Téléchargez vos notes HackMD en .md et lisez-les dans MarsDawn sur votre Mac. Comment tout télécharger, partir d’un dépôt GitHub et garder vos images.
- [Markdown vers PDF](https://marsdawn.southern-light.dev/fr/markdown-to-pdf/index.md): Convertissez du Markdown en PDF sur Mac avec l’outil en ligne de commande gratuit marsdawn. Installez-le avec Homebrew et lancez une seule commande : tableaux, maths, Mermaid et code.
- [MarsDawn comparé : aperçu VS Code, Obsidian, QLMarkdown, LynxOffice](https://marsdawn.southern-light.dev/fr/vs/index.md): Pour celles et ceux qui choisissent comment lire et relire du Markdown sur Mac, souvent écrit par un agent. Chaque cellule ci-dessous vient des pages du fournisseur ou de notre propre vérification, toutes au 16 octobre 2026, sauf la cellule PDF de MarsDawn, mise à jour le 7 novembre 2026 ; les produits évoluent, une cellule peut donc vieillir. Le prix de MarsDawn est celui en vigueur à partir du 13 janvier 2027. Si vous repérez une erreur, écrivez à l’adresse indiquée sur Assistance.
- [MacMD Viewer vs MarsDawn](https://marsdawn.southern-light.dev/fr/vs/macmd-viewer/index.md): MacMD Viewer est une visionneuse Markdown en lecture seule à 19,99 USD. MarsDawn modifie avec l’aperçu à côté : 14 jours gratuits, puis 9,99 USD une seule fois.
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
- [English](https://marsdawn.southern-light.dev/understand-legacy-codebase/index.md): Before your AI agent touches old code, have it write a tour in Markdown with a Mermaid flowchart. A prompt to copy, a sample, and how to check it.
- [繁體中文](https://marsdawn.southern-light.dev/zh-hant/understand-legacy-codebase/index.md): 讓 agent 改舊專案之前，先叫它寫一份 Markdown 導覽和 Mermaid 流程圖。附可直接複製的提示詞、範例導覽，以及怎麼抓出猜的和寫錯的地方。
- [简体中文](https://marsdawn.southern-light.dev/zh-hans/understand-legacy-codebase/index.md): 让代理改旧项目之前，先叫它写一份 Markdown 导览和 Mermaid 流程图。附可直接复制的提示词、范例导览，以及怎么抓出猜的和写错的地方。
- [日本語](https://marsdawn.southern-light.dev/ja/understand-legacy-codebase/index.md): AI エージェントに古いコードを触らせる前に、Mermaid フローチャートつきの案内書を Markdown で書かせる。コピーできるプロンプト、サンプル、確かめ方も。
- [Deutsch](https://marsdawn.southern-light.dev/de/understand-legacy-codebase/index.md): Bevor dein KI-Agent alten Code anfasst, lass ihn eine Tour in Markdown mit Mermaid-Flussdiagramm schreiben. Prompt zum Kopieren, Beispiel und Prüfweg.
- [Español](https://marsdawn.southern-light.dev/es/understand-legacy-codebase/index.md): Antes de que tu agente de IA toque código antiguo, pídele un recorrido en Markdown con un diagrama de flujo Mermaid. Prompt, ejemplo y cómo comprobarlo.
- [한국어](https://marsdawn.southern-light.dev/ko/understand-legacy-codebase/index.md): 에이전트가 오래된 코드를 건드리기 전에, Mermaid 순서도를 담은 Markdown 안내서부터 쓰게 하세요. 복사해 쓰는 프롬프트, 예시, 확인하는 방법을 담았습니다.
