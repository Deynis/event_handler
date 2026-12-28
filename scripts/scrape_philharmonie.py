"""Programmation de la Philharmonie Luxembourg, à lancer en local.

Depuis décembre 2026, le site répond 403 aux requêtes venant de GitHub Actions :
cette source ne fait donc plus partie de scrape_sources.py. Le parseur est dans
sources/philharmonie.py.

    pip install -r requirements.txt
    python scripts/scrape_philharmonie.py              # met à jour data/events.json
    python scripts/scrape_philharmonie.py --dry-run    # affiche sans écrire events.json
puis commit + push de data/events.json et data/philharmonie-cache.json.
"""
from __future__ import annotations

import sys

import merge
from sources import philharmonie


def main(argv: list[str]) -> int:
    lieu = philharmonie.LIEU
    print(f"[{lieu}] récupération...")
    fresh = philharmonie.fetch_events()
    print(f"[{lieu}] {len(fresh)} événement(s) récupéré(s)")
    if "--dry-run" in argv:
        for e in fresh[:15]:
            print(f"  {e['debut'][:16]}  {e['titre']}  ({e.get('note', '-')})")
        return 0
    events = merge.replace_lieu(merge.load()["events"], lieu, fresh)
    merge.save(merge.purge(events))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
