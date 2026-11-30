import argparse
import json
from pathlib import Path

TASKS_FILE = Path("tasks.json")


def load_tasks():
    if TASKS_FILE.exists():
        return json.loads(TASKS_FILE.read_text(encoding="utf-8"))
    return []


def save_tasks(tasks):
    TASKS_FILE.write_text(
        json.dumps(tasks, indent=2, ensure_ascii=False), encoding="utf-8"
    )


def main():
    parser = argparse.ArgumentParser(
        description="Petit outil pour gérer ses tâches du quotidien."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    add = sub.add_parser("add", help="Ajouter une tâche")
    add.add_argument("text", help="Texte de la tâche")

    sub.add_parser("list", help="Lister les tâches")

    done = sub.add_parser("done", help="Marquer une tâche comme faite")
    done.add_argument("index", type=int, help="Numéro de la tâche (1-based)")

    sub.add_parser("clear", help="Supprimer toutes les tâches")

    args = parser.parse_args()
    tasks = load_tasks()

    if args.command == "add":
        tasks.append({"text": args.text, "done": False})
        save_tasks(tasks)
        print(f"Tâche ajoutée : {args.text}")
    elif args.command == "list":
        if not tasks:
            print("Aucune tâche pour le moment.")
        for i, task in enumerate(tasks, 1):
            state = "[x]" if task["done"] else "[ ]"
            print(f"{i}. {state} {task['text']}")
    elif args.command == "done":
        if 1 <= args.index <= len(tasks):
            tasks[args.index - 1]["done"] = True
            save_tasks(tasks)
            print(f"Tâche {args.index} terminée.")
        else:
            print(f"Numéro invalide (1-{len(tasks)}).")
    elif args.command == "clear":
        save_tasks([])
        print("Toutes les tâches ont été supprimées.")


if __name__ == "__main__":
    main()
