

from dataclasses import dataclass, asdict, replace
import json
from typing import Any

# -----------------------------
# Classe Livre
# -----------------------------
@dataclass(frozen=True, slots=True, order=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self) -> str:
        """Sérialise le livre en JSON."""
        return json.dumps(asdict(self), ensure_ascii=False)

    def promo(self, prix_reduit: float) -> "Livre":
        """
        Retourne un nouveau Livre avec le prix réduit,
        sans modifier l'objet original.
        """
        if prix_reduit < 0:
            raise ValueError("Le prix réduit doit être positif")
        return replace(self, prix=prix_reduit)

    @classmethod
    def from_json(cls, json_str: str) -> "Livre":
        """Crée un Livre à partir d'une chaîne JSON."""
        try:
            data = json.loads(json_str)
            return cls(**data)
        except (json.JSONDecodeError, TypeError, KeyError) as e:
            raise ValueError(f"Impossible de créer un Livre depuis JSON : {e}")

# -----------------------------
# Exemple d'utilisation
# -----------------------------
if __name__ == "__main__":
    # Création d'un livre
    livre1 = Livre("1984", "George Orwell", 1949, 9.90)
    print("Livre en JSON :", livre1.to_json())

    # Application d'une promo
    livre_promo = livre1.promo(7.99)
    print("Livre promo :", livre_promo.to_json())

    # Reconstruction depuis JSON
    json_str = '{"titre": "1984", "auteur": "George Orwell", "annee": 1949, "prix": 9.9}'
    livre2 = Livre.from_json(json_str)
    print("Livre reconstruit :", livre2.to_json())

    # Comparaison de deux livres par prix
    livre3 = Livre("Brave New World", "Aldous Huxley", 1932, 8.50)
    livres = [livre1, livre3, livre_promo]
    livres_trie = sorted(livres)  # ordre croissant selon les champs définis (ici prix inclus)
    print("Livres triés :", [livre.to_json() for livre in livres_trie])
