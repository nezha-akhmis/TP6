
from dataclasses import dataclass, asdict, replace
import json
from typing import List

# -----------------------------
# Classe Film
# -----------------------------
@dataclass(frozen=True, slots=True, order=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float  # 0 à 10

    def __post_init__(self):
        if not (0 <= self.note <= 10):
            raise ValueError(f"La note doit être entre 0 et 10, valeur reçue : {self.note}")

    def to_json(self) -> str:
        """Sérialise le film en JSON."""
        return json.dumps(asdict(self), ensure_ascii=False)

    def est_classique(self) -> bool:
        """Retourne True si le film est antérieur à l'an 2000."""
        return self.annee < 2000

    @classmethod
    def from_json(cls, json_str: str) -> "Film":
        """Crée un Film à partir d'une chaîne JSON."""
        try:
            data = json.loads(json_str)
            return cls(**data)
        except (json.JSONDecodeError, TypeError, KeyError) as e:
            raise ValueError(f"Impossible de créer un Film depuis JSON : {e}")

# -----------------------------
# Gestion de liste de favoris
# -----------------------------
def films_to_json(films: List[Film]) -> str:
    """Sérialise une liste de films en JSON."""
    return json.dumps([asdict(f) for f in films], ensure_ascii=False)

def films_from_json(json_str: str) -> List[Film]:
    """Reconstruit une liste de films depuis JSON."""
    try:
        data_list = json.loads(json_str)
        return [Film(**data) for data in data_list]
    except (json.JSONDecodeError, TypeError, KeyError) as e:
        raise ValueError(f"Impossible de créer la liste de films depuis JSON : {e}")

# -----------------------------
# Exemple d'utilisation
# -----------------------------
if __name__ == "__main__":
    # Création de films
    film1 = Film("Le Seigneur des Anneaux", "Peter Jackson", 2001, 9.1)
    film2 = Film("Titanic", "James Cameron", 1997, 8.5)
    film3 = Film("Inception", "Christopher Nolan", 2010, 8.8)

    print("Film en JSON :", film1.to_json())
    print("Est classique ?", film2.est_classique())

    # Liste de favoris
    favoris = [film1, film2, film3]
    json_favoris = films_to_json(favoris)
    print("Favoris JSON :", json_favoris)

    # Reconstruction depuis JSON
    favoris_reconstitues = films_from_json(json_favoris)
    print("Favoris reconstitués :", [f.to_json() for f in favoris_reconstitues])

    # Tri par note croissante
    films_tries = sorted(favoris)
    print("Films triés :", [f.to_json() for f in films_tries])
