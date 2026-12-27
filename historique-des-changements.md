Origine : tenu par Claude au fil des sessions de travail sur le site.
Date : créé le 2026-10-03.
Usage : savoir ce qui a changé sur le site, pourquoi, et où on en est.

# Historique des changements du site « Carte des compétences »

## 2026-12-27 : version texte du site pour les IA

Statut : fait, testé en local, mis en ligne avec l'accord de Léon.

- Pourquoi : un GPT ne voyait presque rien du site, car le contenu est construit par du JavaScript et la page pèse 2,9 Mo.
- Quoi : `texte_ia.py`, appelé par `build.py`, écrit le dossier `ia/` : une page d'accueil, une page courte par compétence et `carte-competences.txt` (tout en un fichier). Branches et ressources avec titre, auteurs, étape, date et lien Notion. Ni rapports personnels, ni niveaux de chacun. La mise à jour du lundi régénère aussi ce dossier.
- Correction au passage : `liens-lus.json` désignait les ressources par un numéro qui se décale quand une fiche est ajoutée dans Notion (185 numéros décalés ce jour-là). Il utilise maintenant l'identifiant Notion. Contrôle : 147 critères sur 147 identiques à la version du 21.12.
- Correction : un AR renommé dans Notion était sorti de ses deux branches (compétences 11 et 12), référence mise à jour dans `arbres.json`.

## 2026-12-20 : rapports personnels ouverts à tous, avec forces et compétences à renforcer

Statut : fait et testé en local (Arthur, une personne sans niveaux, un faux ancien lien). Pas encore en ligne, en attente de l'accord de Léon.

- Plus de liens privés chiffrés : un onglet « Rapports » avec la liste des 20 personnes (18 avec niveaux, 2 auteurs sans questionnaire). Tout le monde voit le rapport de tout le monde (décision de Léon : transparence dans l'équipe). Les anciens liens personnels ouvrent toujours la bonne personne.
- Sur la roue : à côté de chaque compétence, le nombre de LI et d'AR écrites par la personne depuis le début (les SF ne comptent pas, ni les ressources rattachées à presque toutes les compétences).
- Dans le panneau : les deux points forts (le plus de LI et AR, avec la liste) et les deux compétences à renforcer (le moins de LI et AR, avec deux LI ou AR validées de l'équipe pour démarrer), puis les prochains pas comme avant.
- `perso.py` écrit les niveaux en clair dans `perso.json`.
- Même jour, à la demande de Léon (« trop d'infos, allons à l'essentiel ») : le panneau ne garde que les deux points forts et les deux compétences à renforcer (nom et nombre de LI et AR, une seule lecture conseillée pour chaque compétence à renforcer). Les « prochains pas » et les longues phrases disparaissent de la première vue ; le détail s'ouvre en cliquant sur une compétence. Tient sur un écran d'ordinateur sans faire défiler.
- Même jour, retours de Léon (« pas clair, par rapport à quoi ? ») : « Points forts » et « À renforcer » deviennent « Le plus écrit » et « Le moins écrit », avec une phrase qui dit que le calcul se fait sur les LI et AR écrites par la personne, pas sur ses niveaux. La lecture conseillée n'est plus proposée deux fois. Prénom de Julie corrigé dans `perso/niveaux-personnes.json` (« Julien » venait d'une faute dans sa réponse Tally). Les learning contracts (LCI, LCE) de la compétence 8 sont marqués « à prouver soi-même » dans `exigences.json` : ce ne sont pas des lectures, ils ne s'affichent plus en « À lire ».

## 2026-10-03 : style Apple, finitions

Statut : fait, vérifié par captures d'écran (ordinateur clair et sombre, mobile 390 px).

- Couleurs, typographie, panneaux en verre dépoli et cartes arrondies inspirés des sites Apple (fait en début de journée).
- Carte : la disposition est calculée avant l'affichage, puis cadrée entre les deux panneaux et affichée en fondu. Avant, le graphe bougeait au chargement et débordait sous les panneaux.
- Carte : les noms des compétences gardent la même taille à l'écran quel que soit le zoom. Quand la carte est très dézoomée (sur téléphone par exemple), seuls les numéros s'affichent, pour éviter que les noms se chevauchent.
- Ressources : les filtres tiennent sur une ligne, les menus déroulants ont un style sobre, les statuts sont affichés en pastilles (vertes quand la ressource est validée), les colonnes Type, Semestre et Notion ne se coupent plus.
- Mobile : la page ne dépasse plus de l'écran (onglets, tableau des ressources, menus déroulants).

## 2026-10-03 : écart de taille des points réduit

Statut : fait, vérifié par capture d'écran.

- À la demande de Léon, l'écart entre les ronds des compétences et les points des ressources est réduit : les compétences vont de 9 à 21 (au lieu de 10 à 32), les ressources passent de 4,5 à 6. Les ressources sont un peu plus espacées pour ne pas se toucher.

## 2026-10-03 : la carte reprend les réglages de la vue graphique Obsidian

Statut : fait, vérifié par captures d'écran (ordinateur et mobile). À la demande de Léon, d'après ses captures et le fichier `.obsidian/graph.json` du classeur.

- Réglages repris tels quels : force centrale 0,52, répulsion 10, force des liens 1, distance des liens 250, taille des nœuds 1, épaisseur des liens 1, fondu du texte 0, pas de flèches. Ils sont regroupés en haut du code (`OBSIDIAN`) pour pouvoir les changer facilement.
- Taille des nœuds calculée comme dans Obsidian : selon le nombre de liens, entre 8 et 30. Une ressource rattachée à une seule compétence est donc petite, une ressource transversale un peu plus grosse, une compétence plus grosse encore.
- Comme dans Obsidian, les nœuds gardent une taille lisible quand on dézoome, les liens restent fins à tout zoom, et les titres des ressources apparaissent quand on zoome.
- Le mode « Compétences » (14 ronds seulement) garde ses anciens réglages, puisqu'il n'a pas d'équivalent dans Obsidian.

## 2026-10-09

Demande de Léon : « il y a un bug avec certaines pages reliées à plein de compétences, je te laisse corriger ».

- Cinq LI étaient cochées sur 13 compétences dans Notion, sans doute un « tout cocher » par erreur : Rifkin, Branson, Kotter, Confessions d'un entrepreneur, Sempels.
- Notion garde l'ordre des coches. Le site ne garde donc que les compétences cochées avant la longue suite rangée dans l'ordre (02, 03, 04...), ou la première s'il n'y en a pas : Rifkin et Branson gardent la 02, Kotter la 04, Confessions la 14, Sempels les 02, 09 et 14.
- Une note le signale dans le détail de chacune de ces fiches.

Puis, retours de Léon sur le site (même jour) :

- Le panneau de gauche (Chercher, Afficher, Ressources, Statut) est retiré. À la place, une molette en haut à gauche, comme dans Obsidian, avec des curseurs : fondu du texte, taille des nœuds, épaisseur des liens, force centrale, force de répulsion, force des liens, distance des liens. Les réglages par défaut restent ceux d'Obsidian, et le navigateur retient ceux de chacun. Une petite légende reste en bas à gauche.
- La carte reste « vivante » : quand on tire un point ou qu'on bouge un curseur, elle se réorganise en douceur au lieu de se redessiner d'un coup.
- Bug corrigé : on ne pouvait plus sortir d'un point après avoir cliqué dessus. Maintenant, un clic dans le vide, un second clic sur le point, la touche Échap ou la croix du panneau ramènent à la vue d'ensemble.
- La force vers le centre est plus forte et les compétences s'écartent davantage entre elles, pour que le nuage forme un rond.
- Nouvelle page « arbre de la compétence » : un clic sur une compétence (carte de l'onglet Compétences, barre de l'onglet Trous, bouton dans le panneau de la carte) ouvre l'arbre, avec les sous-compétences (à définir) puis les LI, AR et SF. Lien direct possible, par exemple `index.html#C08`. Les sous-compétences se remplissent dans `sous-competences.json`, à définir avec les responsables de compétence.
- Les mentions des retours de projet sont retirées.
- Onglet Trous : la même règle de comptage partout (LI et AR validées, SF suivies), avec le détail LI, AR et SF pour chaque compétence et la date de l'export Notion. Le panneau de la carte compte de la même façon et liste à part les ressources en cours.

- Les données viennent maintenant de Notion en direct : `notion_direct.py` lit seulement les 4 bases utiles (LI, AR, SF, Compétences) en quelques secondes, au lieu de l'export complet de 3 300 pages. Résultat dans `donnees-direct/`, que `build.py` lit en priorité. Lecture du 2026-10-09 : 163 LI, 96 AR et 18 SF reliées à une compétence.
- Recherche de l'onglet Ressources plus tolérante : sans accents, et une ou deux fautes de frappe acceptées par mot. Demande de Léon, qui ne trouvait pas sa LI : elle est titrée « Enssentialism » dans Notion.
- Mise en ligne, avec l'accord de Léon (« public, en ligne ») : dépôt public https://github.com/1000xO/carte-competences et page web https://1000xo.github.io/carte-competences/ (GitHub Pages, gratuit). Les données brutes de `donnees-direct/` ne sont pas publiées.

## 2026-10-18 : données Notion remises à jour

Statut : fait en local, publication en ligne en attente de l'accord de Léon.

- Demande de Léon : « fetch les infos sur Notion pour qu'il soit à jour ». Relance de `notion_direct.py` puis `build.py`.
- Lecture du 2026-10-18 : 209 LI, 105 AR et 25 SF dans les bases, dont 168 LI, 100 AR et 18 SF reliées à une compétence (contre 163, 96 et 18 le 2026-10-09).

## 2026-10-18 : ce qui est en cours, et les niveaux des compétences

Statut : fait et vérifié dans le navigateur (carte, page d'une compétence, Trous), en local. Publication en attente de l'accord de Léon. Plan : `plan-niveaux-et-en-cours.md`.

- Demande de Léon : voir les LI en cours sur le site, afficher les niveaux des compétences, mettre en évidence la théorie explicitement demandée pour valider un niveau, et la cocher quand une lecture la couvre.
- Chaque ressource a une étape (validée, en cours, annoncée). Les ressources pas encore validées sont dessinées en anneau sur la carte et dans l'arbre. Le filtre « Validées seulement » est remplacé par un menu d'étapes. Les SF futures sont « à venir ».
- Page d'une compétence : les 5 niveaux du référentiel, avec sous chacun la théorie demandée (écrite à la main dans `exigences.json`), cochée automatiquement d'après les titres des LI, AR et SF de l'équipe. Les exigences invisibles dans un titre (workshop ou AR en anglais) sont marquées « à prouver soi-même ».
- Onglet Trous : nouvelle liste de la théorie demandée que personne ne couvre encore, compétence par compétence.
- Relecture à la main des coches : une dizaine de faux positifs corrigés (par exemple « Geoff Smart » pris pour les objectifs SMART, « Libérer la Suisse » pour l'entreprise libérée).

## 2026-10-20 : mise en ligne sur Vercel

Statut : fait et vérifié (page publique, données brutes non publiées).

- Demande de Léon : « push le site du knowledge manager sur Vercel ».
- Projet Vercel `carte-competences`, adresse https://carte-competences.vercel.app, avec la version locale du 18.10 (niveaux des compétences, ressources en cours).
- Ajout de `.vercelignore` pour ne pas envoyer `donnees-direct/`. La version GitHub Pages reste en ligne mais n'a pas encore la mise à jour du 18.10 (commit local pas encore poussé).

## 2026-10-20 : données Notion remises à jour

Statut : fait, en ligne sur Vercel et vérifié.

- Demande de Léon : « mets à jour avec le notion actuel le site ». Relance de `notion_direct.py` puis `build.py`, puis mise en ligne sur Vercel.
- Lecture du 2026-10-20 : 211 LI, 106 AR et 25 SF dans les bases, dont 170 LI, 100 AR et 18 SF reliées à une compétence (contre 168, 100 et 18 le 2026-10-18).

## 2026-10-20 : bouton « Donner un avis »

Statut : en ligne sur Vercel depuis le 2026-10-20 (vérifié). Le formulaire Tally reste à publier : tant qu'il ne l'est pas, la pop up s'ouvre mais reste vide.

- Demande de Léon : une pop up pour que les visiteurs donnent leur avis, sur le modèle des boutons « signaler un problème », mais pour les retours en général.
- Un bouton « 💬 Donner un avis » flotte en bas à droite de toutes les vues. Il ouvre en pop up le formulaire Tally « Ton avis sur la carte des compétences » (modifier : https://tally.so/forms/pebxPy/edit). Si Tally ne charge pas, le formulaire s'ouvre dans un nouvel onglet.
- Le formulaire : le genre de retour (idée, manque, quelque chose qui ne marche pas, avis général), le message, le prénom en facultatif. La vue d'où vient l'avis (carte, compétences, C08…) est notée toute seule dans un champ caché. Léon reçoit un mail à chaque réponse.
- Vérifié dans le navigateur : le bouton s'affiche et ouvre la pop up. Le contenu ne s'affichera qu'une fois le formulaire publié.

## 2026-10-20 : ouverture plus rapide de la pop up d'avis

Statut : fait en local, pas encore en ligne (à envoyer sur Vercel avec la prochaine mise à jour).

- Remarque de Léon : la pop up met longtemps à s'ouvrir. Cause principale : le formulaire Tally est encore en brouillon, la pop up attend un formulaire qui n'existe pas encore en public et tourne sans fin.
- Ajout d'une connexion préparée vers Tally dès le chargement de la page, pour gagner un peu de temps à l'ouverture une fois le formulaire publié.

## 2026-10-23 : « Qui demander », les noms derrière chaque ressource

Statut : fait en local et vérifié dans le navigateur (aucune erreur), pas encore en ligne. La publication attend l'accord de Léon, car le site est public et affiche maintenant les noms de l'équipe.

- Demande de Léon : savoir qui a fait quelle LI, pour trouver la personne compétente sur un sujet.
- Pourquoi les noms manquaient : le Notion public de Sedniner donne seulement des identifiants de personne et refuse de les traduire en noms (erreur 403). Les noms ont été relevés une fois depuis la session Notion de Léon dans Chrome, et rangés dans `personnes.json` (21 personnes, une inconnue). `notion_direct.py` s'en sert pour remplacer les « ‣ » par des noms.
- Page d'une compétence : nouvelle section « Qui demander », avec les personnes classées par nombre de LI et AR validées et de SF portées, puis ce qu'elles ont en cours. Le panneau de la carte en montre les 5 premières.
- Fiche d'une ressource : ses auteurs (ou les responsables, pour une SF), cliquables.
- Ressources : colonne « Par », filtre par personne, et la recherche trouve aussi les noms. Un clic sur un nom, n'importe où, ouvre cet onglet filtré sur la personne.
- Niveaux : l'info-bulle d'une ressource qui coche une théorie donne aussi ses auteurs.
- À savoir : quand une nouvelle personne apparaît dans Notion, son nom reste vide sur le site tant qu'on ne l'a pas ajoutée à `personnes.json`. `personnes.json` n'est pas envoyé sur GitHub.

## 2026-10-23 : liste « Qui demander » remplacée par le responsable de compétence

Statut : fait en local, pas encore en ligne.

- Retour de Léon : le but n'était pas d'afficher toute la liste des personnes. Vérification faite : dans 13 compétences sur 14, la personne en tête est à égalité avec la deuxième ou n'a qu'une ressource d'avance. Personne ne se démarque, un classement serait arbitraire.
- La liste classée est retirée (page de la compétence et panneau de la carte). À la place : le responsable de compétence et son suppléant, lus dans la base Compétences de Notion, cliquables.
- Gardés : les auteurs sur chaque ressource, la colonne « Par » et le filtre par personne de l'onglet Ressources.
- Piste pour plus tard : quand les responsables auront défini leurs tags (sous-catégories de l'arbre), regarder si une personne se démarque sur un tag. Sur une thématique plus fine, l'écart a plus de chances d'être net.

- Même jour, retour de Léon : le responsable et le suppléant sont affichés en texte simple, plus cliquables.

## 2026-10-23 : niveaux masqués, mention « En cours »

Statut : fait en local, pas encore en ligne.

- Demande de Léon : dire simplement que les niveaux sont en cours, en attendant le niveau actuel et le niveau visé de chacun.
- Page d'une compétence et onglet Trous : le détail des niveaux et la théorie non couverte sont remplacés par un encadré « En cours ». Le compteur « Théorie des niveaux » des cartes de compétence est masqué.
- Rien n'est supprimé : un interrupteur (`NIVEAUX_PRETS` dans `template.html`) les réaffiche. La suite prévue est dans `plan-niveaux-et-en-cours.md`.

- Même jour : section « Les recommandations » ajoutée sur la page de chaque compétence, entre les niveaux et les ressources, avec la mention « En cours ». Pas d'onglet à part (voir plan-niveaux-et-en-cours.md).

## 2026-10-23 : carte « 15e compétence, en attente »

Statut : fait et publié.

- Demande de Léon : une 15e carte dans l'onglet Compétences, non cliquable, pour montrer que la 15e compétence arrive. Carte en pointillés, sans lien.

## 2026-10-23 : experts des SF et mise à jour automatique chaque semaine

Statut : prêt en local, pas encore publié (Léon dira « publie »).

- Experts des SF : sur la page d'une compétence et dans le panneau de la carte, la ligne « Experts des SF » donne les experts externes qui ont animé une SF sur la compétence (le titre de la SF au survol). La fiche d'une SF affiche son ou ses experts. Notion ne donne que les noms, pas les mails. Trois noms mal saisis dans Notion sont corrigés dans `build.py` (`EXPERTS_CORRECTIONS`).
- Mise à jour automatique : `.github/workflows/mise-a-jour-hebdo.yml` fait tourner `notion_direct.py` puis `build.py` chaque lundi matin sur GitHub, et envoie le résultat. Bouton « Run workflow » sur GitHub pour la lancer à la main.
- Pour que ça marche sur GitHub, le site ne dépend plus du reste du classeur : `notion_api.py` (copie des appels Notion de l'export complet) et `referentiel.md` (copie du référentiel). `personnes.json` est maintenant envoyé sur GitHub (les noms sont de toute façon publics sur le site).
- Reste à faire par Léon pour que Vercel suive aussi : créer une clé Vercel et l'ajouter dans GitHub sous le nom `VERCEL_TOKEN` (Settings, Secrets and variables, Actions). Sans elle, seule l'adresse GitHub se met à jour.
- Même jour : « Comment ça marche » indique que le site se met à jour chaque lundi matin.

## 2026-10-23 : les SF à venir

Statut : prêt en local, pas encore publié.

- Demande de Léon : voir quelles SF arrivent, et pouvoir les trier.
- Source : le calendrier de l'école (agenda Google importé), car Notion n'a pas encore de fiche pour ces SF. Relevé dans `sf-a-venir.json` : Comptabilité (28.10 et 25.11), Economie (03.11), Statistiques (01.12), Stratégie d'entreprise (02.12 et 15.12). Dès qu'une fiche Notion a la même date, c'est elle qui compte.
- Onglet Trous : nouvelle section « Les SF à venir », avec dates et compétences. Onglet Ressources : choix « SF à venir » dans le filtre des étapes. Sur la carte, elles apparaissent en anneau, comme tout ce qui n'est pas encore fait.
- À savoir : la mise à jour du lundi ne lit pas le calendrier. Une SF ajoutée plus tard au calendrier doit être ajoutée à la main dans `sf-a-venir.json` (ou avoir sa fiche Notion).

- Même jour, retour de Léon : « Les compétences les plus nourries » retiré du panneau d'accueil de la carte (rendu jugé peu réussi). Publié.

## 2026-10-23 : onglet Roadmap

Statut : prêt en local, pas encore publié.

- Demande de Léon, sur le modèle de la page Roadmap de Tally : un onglet qui liste ce qui est fait, en cours et prévu, avec un bouton pour proposer une idée.
- Contenu dans `roadmap.json` (16 éléments : 9 faits, 3 en cours, 4 prévus), à tenir à jour à chaque changement du site. Le bouton « Proposer une idée » ouvre le même formulaire Tally que « Donner un avis ».
- Le système de relance n'y figure pas : Léon veut d'abord le proposer en SD.
- Même jour, retour de Léon : liste raccourcie à 14 titres courts comme chez Tally (retrait du bouton d'avis et des SF à venir), et un bloc repliable par statut (En cours et Prévu ouverts, Fait replié).
- Même jour : « Choix des prochaines SF du semestre » passe dans En cours (questionnaire envoyé à l'équipe).

## 2026-10-23 : couleurs plus unies

Statut : publié le 2026-10-23 (GitHub Pages et Vercel).

- Demande de Léon : le bleu, l'orange et le vert ne faisaient pas uni. Les trois types de ressources sont maintenant trois nuances d'un même bleu ardoise (LI foncé, AR moyen, SF clair ; l'inverse en mode sombre), et la couleur des liens et boutons passe dans ce même bleu.
- Compétences : les cartes gardent le nombre de LI, d'AR et de SF, mais sans les pastilles de couleur.
- Coches des niveaux et pastilles de statut (validée, en cours) : en noir et gris au lieu du vert et de l'orange.
- Vérifié par captures (cartes, page d'une compétence, carte en graphe, mode sombre).

## 2026-10-23 : roadmap, document de validation

Statut : publié le 2026-10-23 (GitHub Pages et Vercel).

- Demande de Léon : ajout dans « Prévu » du document de validation des 15e et 16e compétences. L'idée : un seul document qui rassemble toutes les compétences proposées, envoyé d'un coup à Antoine pour qu'il les valide toutes en une fois.

## 2026-10-23 : retouches des couleurs

Statut : publié le 2026-10-23 (GitHub Pages et Vercel).

- Retour de Léon : la Roadmap retrouve son vert (Fait) et son orange (En cours) d'origine.
- Retour de Léon : pas assez de contraste entre les trois bleus. Nouvelle palette plus écartée : bleu nuit pour les LI, bleu vif pour les AR, bleu ciel pour les SF (en mode sombre : presque blanc, bleu vif, bleu profond).

## 2026-11-07 : niveaux visés et recommandations

Statut : prêt en local, pas encore publié (Léon dira « publie »).

- Demande de Léon : afficher les niveaux maintenant que les niveaux visés sont connus. Afficher en priorité les niveaux visés (3, et 4 quand quelqu'un le vise), avec leurs critères et leurs lectures ; les autres restent visibles mais signalés comme non visés.
- Source : questionnaire Tally « Tes niveaux et la prochaine SF » (17 réponses) et les niveaux visés de Léon. Seuls les totaux sont gardés, dans `niveaux-vises.json` (site public, pas de noms).
- Page d'une compétence : chaque niveau affiche « visé par N » ou « pas visé ce semestre » ; les niveaux visés sont ouverts, les autres repliés et grisés. La section « Les recommandations » liste la théorie des niveaux visés que personne n'a couverte, puis celle qui est en cours.
- Onglet Trous et cartes des compétences : ne comptent plus que la théorie des niveaux visés.
- Roadmap : niveaux et recommandations passent dans Fait ; ajout de « Ressources par critère » dans Prévu (idée de la discussion du 02.11, voir `../idees-equipe-2026-11-02.md`).
- Vérifié en local sur la compétence 6 (niveaux 2 et 3 visés par 10 et 8 personnes).

## 2026-11-07 : ressources par critère et recherche dans le contenu

Statut : prêt en local, pas encore publié (Léon regarde le site en local avant).

- Demande de Léon, d'après la discussion d'équipe du 02.11 : cliquer sur un critère d'un niveau et voir toutes les LI, AR et SF liées ; chercher un outil (« Gantt ») et le trouver même dans une LI faite en anglais.
- Nouveau `contenus.py` : lit le texte des 284 fiches LI et AR qui ont un contenu sur le Notion public (lecture seule). Ajouté à la mise à jour du lundi.
- Nouveau `criteres.json` : les 147 critères des niveaux visés, avec des mots-clés en français et en anglais écrits par Claude. Une ressource est rattachée si un mot-clé est dans son titre, ou s'il revient au moins 2 fois dans son contenu (5 fois si elle n'est pas rattachée à la compétence). 128 critères ont au moins une ressource ; les 19 autres affichent « rien pour l'instant ».
- Page d'une compétence : dans un niveau visé, la liste des critères, chacun dépliable avec ses ressources (les validées d'abord).
- Recherche de l'onglet Ressources : titre et auteurs, puis contenu de la fiche (mention « trouvé dans le contenu de la fiche »), avec les équivalents de `synonymes.json` et une faute de frappe tolérée (« gants » trouve Gantt).
- Notion compte maintenant une 15e compétence (« Compétence personnelle ») : la carte « 15e compétence, en attente » disparaît quand elle existe.
- Vérifié en local : compétence 3 (7 critères au niveau 2, Gantt et planification reliés à 13 ressources), recherche « gants » (8 fiches) et « negociation » (5).
- Même jour, retour de Léon : tous les niveaux fermés au départ (les niveaux visés gardent leur fond et leur pastille « visé par N ») ; les critères redeviennent un seul paragraphe, comme le texte du référentiel. Chaque phrase se surligne au survol, les phrases soulignées en pointillé ont des ressources, et un clic les affiche sous le paragraphe (un second clic referme).
- Même jour, retour de Léon : « Gantt » trouvait *Measure What Matters* alors que le mot venait de la question « Quelles sont les lectures, articles et SF en lien » (les ressources des autres). `contenus.py` lit maintenant la fiche dans l'ordre et saute cette question et sa réponse, ainsi que « En quoi cette lecture vient enrichir… », l'origine du livre, la co-création et le texte des questions du modèle. Les 328 fiches ont été relues. La recherche montre aussi l'extrait de la fiche où le mot apparaît (« Mentionné dans la fiche : … »), pour juger si la ressource en parle vraiment ; une fiche peut citer un outil sans l'enseigner. Les critères utilisent le même texte nettoyé.

## 2026-11-07 : la 15e compétence retirée du site

Statut : prêt en local, pas encore publié.

- Décision de Léon : la 15e compétence est personnelle à chacun, elle n'a pas sa place sur le site commun. Le site ne garde que les compétences 1 à 14 (`build.py` ignore la « Compétence personnelle » ajoutée dans Notion, et ce lien dans les ressources) ; la carte « 15e compétence, en attente » est supprimée.
- Roadmap : retrait de « 15e compétence » et de « Document de validation des 15e et 16e compétences ».
- Même jour : le compteur des niveaux devient « Théorie : 1 / 2 couverte » (avec une explication au survol), pour ne pas le confondre avec les critères.

## 2026-11-07 : fichiers joints, fiches SF et arbres de compétence

Statut : prêt en local, pas encore publié ; arbres pas encore affichés sur le site (Léon les relit d'abord).

- Nouveau `fichiers.py` : télécharge les PDF, PowerPoint et Word joints aux fiches LI, AR et SF du Notion public (393 fichiers, 231 fiches ; un seul PDF scanné illisible) dans `donnees-direct/fichiers/` (jamais envoyé en ligne), et n'en garde que la liste des mots dans `contenus-fichiers.json` (envoyé sur GitHub, sans le texte des supports). Les critères et la recherche s'en servent ; la recherche affiche « Dans le fichier joint : nom », sans extrait.
- `contenus.py` lit aussi les fiches SF (26). « Gantt » ressort maintenant par la SF Gestion de projet 2.
- Nouveau `arbres.json` : les 14 arbres de compétence (106 branches), couvrant les niveaux 1 à 5, chaque ressource rangée. Relecture dans `../arbres/arbres-finaux.md`. Pas encore utilisés par la page.
- Même jour, accord de Léon (« go mettre sur le site ») : la page de chaque compétence montre son arbre (section « L'arbre de la compétence ») : une branche par sous-compétence, avec ses ressources, une description et ses niveaux au survol, « Aucune ressource pour l'instant » pour une branche vide, et un groupe « Pas encore rangées » pour les ressources arrivées après l'arbre. `build.py` lit `arbres.json` et note les références introuvables dans `donnees-direct/verification-arbres.txt` (aucune). Roadmap : « Sous-compétences et tags » devient « Arbres de compétence », fait. Vérifié en local sur la compétence 14.
- Même jour, demande de Léon (« mettre les nœuds sur la mindmap ») : sur la carte, les 106 branches deviennent des nœuds gris entre la compétence et ses ressources (compétence, branche, ressources). Une ressource rangée dans une branche est reliée à la branche ; sinon elle reste reliée à la compétence. Le nom des branches apparaît en zoomant, avant celui des ressources. Un clic sur une branche ouvre son panneau (description, niveaux, ressources, bouton vers l'arbre). Légende : ajout de « Branche ». Vérifié en local.
- Même jour, retour de Léon (carte trop emmêlée) : nouvelle disposition fixe. Les 14 compétences (gros ronds) sur un grand cercle, chacune entourée du cercle de ses branches ; cette structure ne bouge plus. Seules les LI, AR et SF sont placées par les forces, autour de leurs branches, avec des liens plus fins et plus clairs ; une ressource partagée entre plusieurs compétences se place entre elles. On peut toujours déplacer un point à la souris. Vérifié en local.
- Même jour, retour de Léon : trois tailles de points seulement (compétence un peu plus grosse que ses branches, toutes les ressources pareilles, même contour fin pour celles pas encore validées) ; la molette de réglages façon Obsidian est supprimée, les réglages sont fixes.

## 2026-11-07, carte moins rigide et plus remplie

Quoi : les compétences ne sont plus bloquées sur un cercle parfait (rayon et angle un peu décalés), les branches sont à des distances et angles irréguliers, les ressources sont attirées vers le centre, et des liens pointillés discrets relient les compétences qui partagent au moins 3 ressources. Pourquoi : Léon trouvait la carte trop régulière et vide au milieu. Statut : en local, pas publié.


## 2026-11-07, résumés par ressource et grande fiche

Quoi : 303 fiches résumées par IA (2 paragraphes, rangés dans resumes.json, clé = page Notion ; 300 ressources du site en ont un, 34 sont des annonces seulement). build.py les ajoute aux ressources. Un clic sur une LI, un AR ou une SF ouvre une grande fiche (type, titre, résumé, compétences, branches, critères couverts, ressources liées, lien Notion) et la carte passe dans un petit cadran en haut à droite, avec un bouton « Grande carte ». Pourquoi : demande de Léon, le petit cadran ne montrait que le statut. Limite : la mise à jour automatique du lundi ne résume pas les nouvelles fiches ; les relancer à la demande (« résumés »). Statut : en local, pas publié.


## 2026-11-07, onglet « Vérifier une idée »

Quoi : nouvel onglet où l'on écrit une idée de LI ou d'AR ; le site donne un verdict (déjà bien traité, abordé en partie, sujet neuf), les ressources qui en parlent (titre, résumé, fiche, fichiers joints), les critères des niveaux visés touchés (avec le nombre de ressources qui les couvrent déjà) et les branches où la ranger. Tout se calcule dans le navigateur, rien n'est enregistré ni envoyé. build.py transmet maintenant les mots-clés des critères. Roadmap : « Vérifier une idée de lecture » passe en fait. Le texte périmé sur les sous-compétences de l'onglet Trous est remplacé. Pourquoi : étape 5 du plan, validée par Léon. Statut : en local, pas publié.


## 2026-11-07, « Vérifier une idée » : mots rares, onglet mis en avant, publication

Quoi : chaque mot de l'idée pèse selon sa rareté dans la base (« crise » compte beaucoup, « équipe » presque rien) ; « Déjà bien traité » demande le mot le plus rare et la plupart des mots dans le titre ou le résumé ; nouveau verdict « Proche, mais le cœur du sujet manque ». Onglet « ✦ Vérifier une idée » en couleur, page sur fond teinté. Tout publié sur GitHub et Vercel. Le fichier de mise à jour hebdomadaire (.github/workflows) n'a pas pu être envoyé : l'accès GitHub de Claude n'a pas le droit « workflow ». Statut : en ligne.

## 2026-11-07, mise à jour automatique en place

Quoi : Léon a donné le droit « workflow » à l'accès GitHub ; le fichier .github/workflows/mise-a-jour-hebdo.yml est envoyé. Premier essai lancé à la main : réussi en 5 min, le site a été reconstruit depuis Notion et renvoyé sur GitHub (300 résumés et « Vérifier une idée » intacts). Reste : la clé VERCEL_TOKEN dans les secrets GitHub, sans laquelle l'étape Vercel est sautée. Statut : en ligne sur GitHub Pages, Vercel à brancher.

## 2026-11-08, Vercel branché

Quoi : Léon a créé une clé Vercel (sans expiration) et l'a ajoutée dans les secrets GitHub sous le nom VERCEL_TOKEN. Test lancé à la main : réussi en 5 min 58 s, le site a été reconstruit depuis Notion et publié sur Vercel (carte-competences.vercel.app répond). La mise à jour du lundi met donc à jour GitHub et Vercel. Premier passage automatique : lundi 09.11 vers 5 h. Statut : en ligne.

Même jour, roadmap : « Mise à jour automatique chaque lundi » passe en fait, « Résumé de chaque ressource » ajouté (fait). Site reconstruit et publié sur GitHub et Vercel.

## 2026-11-10, emplacement pour Microsoft Clarity

Quoi : `template.html` a un emplacement `<!--CLARITY-->` ; `build.py` y place le script de Clarity si `clarity.txt` contient l'identifiant du projet, sinon il le retire. Pourquoi : Léon veut voir comment le site est utilisé (clics, visites). Même jour : projet Clarity créé par Léon (identifiant zbhwnw88bz dans clarity.txt), site reconstruit et publié sur GitHub et Vercel, sans mention sur le site (choix de Léon). Statut : en ligne.

## 2026-12-02, onglet « Trous » : recherche dans le contenu des fiches

Quoi : l'onglet « Trous » ne cherchait les mots-clés que dans les titres des ressources. Il cherche maintenant aussi dans le texte de la fiche, les fichiers joints et le résumé, avec la même règle que les critères (mot-clé dans le titre, ou au moins 2 mentions dans une ressource de la compétence, 5 sinon). Mots-clés ajoutés pour la microéconomie (« offre et demande », « élasticité », « micro et macroéconomie ») et le KDD (« découverte de connaissances ») ; « sentiment » remplacé par « sentiment analysis » pour ne plus attraper la communication non violente. Sujets vides : de 26 à 8. Pourquoi : retour de Lionel, la fiscalité (LI Comptabilité financière 1, SF Comptabilité), le customer journey, Belbin, l'analyse univariée et bivariée, le KDD, la microéconomie, les normes APA et l'IA générative étaient marqués non couverts alors que les fiches en parlent. Statut : en ligne (GitHub et Vercel).

## 2026-12-19, mise à jour à la main depuis Notion

Quoi : relecture des bases Notion et reconstruction du site, hors de la mise à jour automatique du lundi. 182 LI, 124 AR et 29 SF reliées aux 14 compétences. Depuis le 14.12 : 2 LI ajoutées (Everybody Lies, Seth Stephens-Davidowitz ; The Effective Executive, Peter F. Drucker), la fiche Effectuation renommée. Pourquoi : Léon met le site à jour pour qu'il serve au portfolio (SD du 17.12). Statut : en ligne (GitHub et Vercel).

## 2026-12-19, pages personnelles « Mon rapport »

Quoi : une vue « Mon rapport » ouverte seulement par un lien personnel (`#moi=<jeton>`), sans bouton dans le menu. Elle montre, compétence par compétence : niveau de départ et niveau visé, les critères de chaque niveau à franchir avec les LI, AR et SF de l'équipe qui en parlent, « à qui demander » (auteurs des ressources validées), la théorie demandée, et les ressources de la personne. En tête : 4 chiffres et « par où commencer » (les 3 compétences où l'équipe offre le moins d'appui). Les niveaux viennent du questionnaire Tally (17 réponses) et du LCI de Léon, rangés hors du dépôt dans `../perso/niveaux-personnes.json` ; `perso.py` les chiffre (AES-GCM, clé tirée du jeton) dans `perso.json`, seul fichier publié : sans le lien, les niveaux de chacun restent illisibles. Liens dans `../perso/liens.md`. Pourquoi : rapport de connaissances personnalisé voulu par Léon (19.12), pour que chacun voie où il en est et sur quoi s'appuyer pour son portfolio. Statut : testé en local (bon lien et lien faux), pas encore en ligne, attend l'accord de Léon.

## 2026-12-19, liens lus entre ressources et critères

Quoi : `liens-lus.json` relie chaque critère des 5 niveaux aux ressources qui en parlent vraiment, après lecture du titre et du résumé de chaque fiche par Claude (un sous-agent, 147 critères, 405 rattachements, 8 ressources au plus par critère). `build.py` l'utilise à la place des mots-clés quand il existe. Écartés par exemple : Propaganda sous « méthodes de recherche ». 21 critères n'ont aucune ressource (surtout expérience et anglais). Niveau 3 : 51 critères couverts sur 61 (52 avec les mots-clés). Pourquoi : Léon trouvait les liens par mots-clés peu fiables. Coût : environ 137 000 tokens. Statut : en local ; les nouvelles fiches ne sont pas encore lues automatiquement (elles gardent la méthode par mots-clés tant que le fichier n'est pas refait).

## 2026-12-19, roue plus calme et « Tes prochains pas »

Quoi : la roue garde sa taille quand on passe d'une compétence à l'autre (colonnes fixes, le panneau ne déborde plus). Les étoiles et « par où commencer » (3 compétences où l'équipe offre le moins d'appui) sont retirés. À la place, l'accueil du panneau montre « Tes prochains pas » : les 3 fiches de l'équipe qui couvrent le plus de critères à franchir pour la personne (sans ses propres fiches), et les 3 personnes qui ont travaillé le plus de ses critères. Pourquoi : Léon trouvait le changement de taille pas beau, ne voulait plus des étoiles, et veut que la page soit vraiment utile (une action concrète, pas un constat). Statut : testé en local sur le lien de Léon, pas encore en ligne.

## 2026-12-19, les ressources récentes rangées dans les branches

Quoi : 29 ressources validées n'étaient rangées dans aucune branche (les arbres datent du 07.11). Après lecture des fiches, chacune est ajoutée dans `arbres.json` à une ou deux branches de sa compétence (49 rattachements). 3 anciens renvois cassés par un renommage dans Notion sont retirés (Hack VS, gaspillage Boosty, SF Statistiques du 01.12) : les fiches renommées sont rangées sous leur nouveau titre. Résultat : 335 ressources sur 335 dans une branche, « Tout est trouvé » à la vérification. Branches vides : de 5 à 3 (Outils bureautiques, Apprendre par l'action, Réseau international) ; Cadre juridique et fiscal se remplit avec la LI Comptabilité financière 1 et la SF Finance, Données non structurées avec Everybody Lies. Pourquoi : Léon présente les branches dans le rapport de connaissances de la SD du 21.12. Statut : en local, pas publié (part avec les pages personnelles quand Léon donnera son accord).

## 2026-12-21, rapports : les manques d'abord, chaque lecture avec son auteur

Quoi : dans l'onglet « Rapports », l'accueil commence par un encadré orange « À combler » (nombre de critères des niveaux à franchir sans aucune LI ni AR validée de l'équipe, plus la théorie demandée non lue, compétence par compétence). Dans le détail d'une compétence, les critères manquants passent en tête dans le même encadré, puis « Avec un appui de l'équipe ». Chaque ressource est maintenant suivie de ses auteurs (« par … »), et toutes les ressources d'un critère sont montrées : avant, la page coupait à 3 ressources et à 2 noms (« Demande à X ou Y »), d'où 3 lectures de 3 personnes avec seulement 2 noms cités. Pourquoi : retours reçus par Léon sur le rapport. Statut : en ligne le 21.12 (GitHub et Vercel), avec les changements du 19 et du 20.12 restés en local jusque-là (pages personnelles, liens lus, branches complétées).

## 2026-12-21, rapports : retour à l'affichage des noms d'avant

Quoi : à la demande de Léon, les lectures d'un critère couvert reprennent leur présentation d'avant (côte à côte, puis « Demande à … »), sans la ligne « par … » sous chaque lecture ni le « (niveau n) ». La correction reste : toutes les lectures sont montrées et tous leurs auteurs sont cités dans « Demande à » (plus de coupe à 2 noms). Les manques en tête (encadrés « À combler ») sont gardés. Statut : en ligne (GitHub et Vercel).
