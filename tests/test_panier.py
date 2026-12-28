from decimal import Decimal

import pytest

from soukconnect.exceptions import QuantiteInvalide, StockInsuffisant
from soukconnect.panier import Panier


def test_un_panier_neuf_est_vide(youssef):
    panier = Panier(youssef)
    assert panier.est_vide()
    assert panier.nombre_articles() == 0
    assert panier.sous_total() == Decimal("0")


def test_ajouter_cumule_les_quantites(youssef, huile):
    panier = Panier(youssef)
    panier.ajouter(huile, 2)
    panier.ajouter(huile, 3)
    assert panier.quantite_de(huile) == 5
    assert len(panier.lignes) == 1


def test_ajouter_ne_reserve_pas_le_stock(youssef, huile):
    Panier(youssef).ajouter(huile, 4)
    assert huile.stock == 20


def test_ajouter_refuse_de_depasser_le_stock_cumule(youssef, tajine):
    panier = Panier(youssef)
    panier.ajouter(tajine, 4)  # le stock du tajine est de 5
    with pytest.raises(StockInsuffisant):
        panier.ajouter(tajine, 2)
    assert panier.quantite_de(tajine) == 4


@pytest.mark.parametrize("quantite", [0, -1])
def test_une_quantite_invalide_est_refusee(youssef, huile, quantite):
    with pytest.raises(QuantiteInvalide):
        Panier(youssef).ajouter(huile, quantite)


def test_retirer_sans_quantite_supprime_la_ligne(panier_rempli, huile):
    panier_rempli.retirer(huile)
    assert panier_rempli.quantite_de(huile) == 0


def test_retirer_un_produit_absent_leve_keyerror(youssef, huile):
    with pytest.raises(KeyError):
        Panier(youssef).retirer(huile)


def test_sous_total_et_nombre_d_articles(panier_rempli):
    assert panier_rempli.nombre_articles() == 3
    assert panier_rempli.sous_total() == Decimal("519.80")


def test_changer_la_quantite(youssef, huile):
    panier = Panier(youssef)
    panier.ajouter(huile, 2)
    panier.changer_quantite(huile, 7)
    assert panier.quantite_de(huile) == 7
