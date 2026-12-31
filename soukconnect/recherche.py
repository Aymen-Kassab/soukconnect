"""Recherche par mots-clés (US-33) : un index inversé mot → ensemble de SKU."""

from __future__ import annotations

from soukconnect.outils import mots_normalises, sans_accents
from soukconnect.produit import Produit

MOTS_VIDES = frozenset(
    {
        "a",
        "au",
        "aux",
        "d",
        "de",
        "des",
        "du",
        "en",
        "et",
        "l",
        "la",
        "le",
        "les",
        "pour",
        "sur",
        "un",
        "une",
    }
)


class IndexTexte:
    def __init__(self) -> None:
        self._par_mot: dict[str, set[str]] = {}
        self._produits: dict[str, Produit] = {}

    def indexer(self, produit: Produit) -> None:
        self._produits[produit.sku] = produit
        for mot in mots_normalises(produit.nom):
            self._par_mot.setdefault(mot, set()).add(produit.sku)

    def rechercher(self, requete: str) -> list[Produit]:
        """Produits qui contiennent tous les mots de la requête, triés par nom."""
        mots = [m for m in mots_normalises(requete) if m not in MOTS_VIDES]
        if not mots:
            return []
        skus = set.intersection(*(self._par_mot.get(mot, set()) for mot in mots))
        return sorted((self._produits[s] for s in skus), key=lambda p: sans_accents(p.nom).lower())
