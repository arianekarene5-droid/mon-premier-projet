# mon-premier-projet

Exemple : Un petit outil qui simplifie des tâches quotidiennes

`daily_tasks.py` est un petit outil en ligne de commande (sans dépendance externe) pour gérer une liste de tâches du quotidien : ajouter, lister, marquer comme faites et nettoyer.

## Installation

- Python 3.8 ou plus récent requis
- Aucune dépendance externe

```bash
git clone https://github.com/arianekarene5-droid/mon-premier-projet.git
cd mon-premier-projet
```

## Utilisation

```bash
python daily_tasks.py add "Faire les courses"
python daily_tasks.py list
python daily_tasks.py done 1
python daily_tasks.py clear
```

Les tâches sont enregistrées dans un fichier `tasks.json` créé automatiquement dans le dossier courant.

## Licence

MIT — voir [LICENSE](LICENSE).
