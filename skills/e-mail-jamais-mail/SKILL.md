---
name: e-mail-jamais-mail
description: "Règle d'écriture des sites et applis en français — toujours « e-mail » (pluriel « e-mails »), jamais « mail », « email », « Email », « courriel » ni « mél ». À appliquer dès qu'on écrit ou corrige un texte visible en français (pages, libellés, boutons, formulaires, messages d'erreur, balises title/meta/alt, fiches Markdown, e-mails envoyés), et à vérifier avant chaque publication d'un site. Déclencheurs : « relis les textes », « vérifie avant de publier », « mail », « e-mail »."
---

# Toujours « e-mail », jamais « mail »

Le mot est **e-mail** : « un e-mail », « des e-mails », « par e-mail », « adresse e-mail », « E-mail » en début
de phrase ou seul sur un bouton. Jamais « mail », « mails », « email », « Email », « E-Mail », « courriel », « mél ».

## En écrivant

Écrire « e-mail » d'emblée dans tout texte français destiné au public. Exemples :

| À ne pas écrire | Écrire |
| --- | --- |
| Écrire et reformuler : mails, courriers, CV | Écrire et reformuler : e-mails, courriers, CV |
| Votre adresse mail / email | Votre adresse e-mail |
| Recevez nos emails | Recevez nos e-mails |
| Envoyer par courriel | Envoyer par e-mail |
| Mél : | E-mail : |

## Avant de publier

1. Lancer `python3 scripts/cherche.py <dossier du site>` (chemin relatif à ce skill). Il liste chaque occurrence
   (`fichier:ligne:colonne « mot » extrait`) et sort en code 1 s'il en trouve. Il ignore `node_modules`, `dist`,
   `.astro`, `_generated`, `vendor`, les commentaires du code et ce qui ressemble à du code.
2. Examiner chaque ligne : corriger le texte visible, à la main.
3. Relancer jusqu'à « Aucun « mail » trouvé. », puis construire et publier.

## Ne pas toucher

- Les noms dans le code : variables, champs, clés, colonnes (`email`, `by_email`, `user.email`), `type="email"`,
  `autocomplete="email"`, les routes et paramètres d'API.
- Les adresses (`contact@mail.fr`), `mailto:`, les noms de marque (Gmail, Hotmail, Mailchimp).
- Les textes dans une autre langue : en anglais, « email » est juste (dossiers `/en/`, fichiers de traduction).
- Une citation exacte d'une source (un texte de loi, une page officielle qui dit « courriel ») : la laisser telle
  quelle, entre guillemets.

Le script peut encore remonter un de ces cas : le laisser, il ne compte pas.
