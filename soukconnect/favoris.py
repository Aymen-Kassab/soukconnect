"""Liste de favoris d'un client (US-34)."""

from __future__ import annotations

from soukconnect.exceptions import SoukConnectError
from soukconnect.produit import Produit

TAILLE_MAXIMALE = 50


class ListeFavorisPleine(SoukConnectError):
    """La liste de favoris a atteint sa taille maximale."""


class ListeFavoris:
    """Les produits favoris d'un client, dans l'ordre d'ajout, sans doublon."""

    def __init__(self) -> None:
        self._produits: dict[str, Produit] = {}  # un dict conserve l'ordre d'insertion

    def ajouter(self, produit: Produit) -> bool:
        """Renvoie False si le produit est déjà présent ; refuse au-delà de 50."""
        if produit.sku in self._produits:
            return False
        if len(self._produits) >= TAILLE_MAXIMALE:
            raise ListeFavorisPleine(
                f"Une liste de favoris contient au plus {TAILLE_MAXIMALE} produits"
            )
        self._produits[produit.sku] = produit
        return True

    def retirer(self, produit: Produit) -> None:
        self._produits.pop(produit.sku, None)

    def produits(self) -> list[Produit]:
        return list(self._produits.values())

    def __contains__(self, produit: object) -> bool:
        return isinstance(produit, Produit) and produit.sku in self._produits

    def __len__(self) -> int:
        return len(self._produits)
