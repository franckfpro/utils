#!/usr/bin/env python3
import argparse
import random
import sys

parser = argparse.ArgumentParser(
    description="Affiche une ligne aléatoire d'un fichier."
)
parser.add_argument("fichier", help="Chemin du fichier à lire")
args = parser.parse_args()

try:
    with open(args.fichier, "r", encoding="utf-8") as fichier:
        lignes = fichier.readlines()

    if not lignes:
        parser.error("Le fichier est vide.")

    print(random.choice(lignes), end="")
except OSError as erreur:
    print(f"Erreur lors de l'ouverture du fichier : {erreur}", file=sys.stderr)
    sys.exit(1)
