"""Alerte de stock bas (US-32) : un observateur de l'événement « commande_payee »."""

from __future__ import annotations

from dataclasses import dataclass

from soukconnect.commande import Commande
from soukconnect.produit import ProduitEnStock

SEUIL_PAR_DEFAUT = 5


@dataclass(frozen=True)
class Alerte:
    cooperative: str
    sku: str
    stock_restant: int


class AlerteStock:
    """Observe les commandes payées et alerte la coopérative quand un stock passe sous le seuil."""

    def __init__(self, seuil: int = SEUIL_PAR_DEFAUT):
        self.seuil = seuil
        self.alertes: list[Alerte] = []

    def sur_commande_payee(self, commande: Commande) -> None:
        for ligne in commande.lignes:
            produit = ligne.produit
            if not isinstance(produit, ProduitEnStock) or produit.cooperative is None:
                continue
            if produit.stock < self.seuil:
                self.alertes.append(Alerte(produit.cooperative.nom, produit.sku, produit.stock))
