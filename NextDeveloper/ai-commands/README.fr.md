# Commandes IA de NextDeveloper

[Anglais — version de référence](README.md)

**Statut :** commandes de travail approuvées par Murat Delen. Cette approbation n’est ni une décision de NextCouncil ni une autorisation de mise en production.

## Terminé / Restant

**Déclencheur :** « Bitenler kalanlar », « Completed / Remaining » ou demande équivalente.

Vérifier l’état et les preuves. Présenter un seul rapport bref : **✅ Terminé** (résultats vérifiés, une phrase et lien direct par élément ; distinguer localhost, test et production ; préférer la page effectivement utilisée à un port temporaire) et **⏳ Restant** (écart, prochain contrôle, décision requise si nécessaire et lien vers le brouillon ou la tâche sans les présenter comme vérifiés). Employer des titres brefs et des liens descriptifs ; pas de répétition, sortie brute, pourcentage inventé, données privées ni identifiants. Ne pas deviner de lien ; signaler les contrôles ou déploiements non effectués. Le rapport n’autorise aucune action et ne publie, ne fusionne ni ne déploie rien.

## Envoyer sur GitHub

**Déclencheur :** « github gönder », sans « onaylı » ni « ön onaylı ».

Pousser uniquement la modification précisément délimitée dont la publication a été autorisée, vers le bon dépôt et la bonne branche de travail. Ouvrir ou actualiser la PR si pertinent. **Ne pas fusionner dans la branche par défaut.** Exclure changements étrangers, secrets et données privées. Signaler un périmètre ambigu ou une protection bloquante. Donner le lien de la branche ou de la PR ; ne pas déployer.

## Envoyer sur GitHub avec approbation

**Déclencheur :** « github gönder onaylı » ou « github gönder ön onaylı ».

Vérifier l’autorisation explicite préalable, les changements exacts, le dépôt, la branche par défaut et les opérations permises. Ne publier que ce qui a déjà été autorisé à la fois pour l’envoi et la fusion. Réutiliser une PR ou créer une branche et une PR dédiées. Fusionner la révision vérifiée selon le processus normal uniquement après les contrôles et revues obligatoires. Exclure changements étrangers, secrets et données privées ; ne contourner aucune protection. S’arrêter et signaler l’écart si l’autorisation ne couvre pas l’action, si le périmètre ou la révision a changé, si un contrôle échoue ou si la fusion déclencherait un déploiement inattendu. Donner séparément le lien de la PR, le résultat de la fusion et tout blocage. Une fusion n’autorise pas la production.

## Montrer sur localhost

**Déclencheur :** « localhost göster ».

Appliquer la modification préparée dans le dépôt Git local propriétaire, sous `YERELDOSYA/Human Centered Computing/İLGİLİDOKÜMAN`, en préservant les modifications de l’utilisateur. Exécuter les contrôles, reconstruire l’image Docker depuis ce dépôt, et actualiser uniquement les services locaux concernés. Vérifier la page ou l’API à jour, puis donner son lien localhost direct. En cas d’échec, signaler le blocage plutôt que montrer une ancienne page ou un port de précontrôle. Aucun envoi GitHub, fusion ni déploiement en production.

## Propositions non approuvées, sans effet

- **ND-PROP-001 :** comparer la route attendue, l’autorisation, la disponibilité et l’action principale de l’interface. Une réponse de santé ou un 401 n’établit pas que le parcours fonctionne. Indiquer ce qui reste inconnu ; accompagner les couleurs d’un texte d’état.
- **ND-PROP-002 :** conserver une seule étape de projet enregistrée faisant autorité. La navigation et les brouillons ne modifient ni n’approuvent cette étape. Exiger un enregistrement explicite, autorisé et tenant compte de la version.
- **ND-PROP-003 :** garder le premier masquage lié à son justificatif de vérification. Modifier seulement une copie ; conserver chaque jeton généré une seule fois. Tester avec des données synthétiques et ne jamais journaliser de données réelles.

## Présenter un rapport · `rapor ver`

Résumer les travaux en trois parties : Terminé, Restant et Prochaine étape. Lier les résultats vérifiés sans présenter la prochaine étape comme terminée.

## Examiner les autorisations

- `onay`: Présenter une seule décision en attente à la fois, avec Approuver, Refuser et Reporter. Préciser l’action, sa portée et sa destination. Attendre la réponse.
- `onay listele`: Lister les décisions en attente sans donner d’accord ni agir.

Si l’action le permet, utiliser une carte d’approbation courte avec des boutons. Indiquer l’action, sa portée, sa destination et sa conséquence principale. Séparer approuver, refuser et reporter sans supprimer les confirmations requises.
