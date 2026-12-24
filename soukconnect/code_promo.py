"""Codes promotionnels : un pourcentage de remise, avec expiration et montant minimum."""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

from soukconnect.exceptions import CodePromoInvalide
from soukconnect.outils import arrondir, formater_prix

MOTIF_CODE = re.compile(r"^[A-Z0-9]{4,20}$")
POURCENTAGE_MIN = 1
POURCENTAGE_MAX = 50


@dataclass(frozen=True)
class CodePromo:
    code: str
    pourcentage: int
    expire_le: date | None = None
    montant_minimum: Decimal = Decimal("0")

    def __post_init__(self) -> None:
        code = self.code.strip().upper()
        if not MOTIF_CODE.match(code):
            raise ValueError(f"Code invalide : {self.code!r} (4 à 20 lettres ou chiffres)")
        if not POURCENTAGE_MIN <= self.pourcentage <= POURCENTAGE_MAX:
            raise ValueError(
                f"Pourcentage hors limites : {self.pourcentage} "
                f"(entre {POURCENTAGE_MIN} et {POURCENTAGE_MAX})"
            )
        object.__setattr__(self, "code", code)  # dataclass figée : on passe par object

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        """Montant de la remise ; lève CodePromoInvalide si le code ne s'applique pas."""
        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalide(f"Le code {self.code} est expiré")
        if sous_total < self.montant_minimum:
            raise CodePromoInvalide(
                f"Le code {self.code} exige un minimum de {formater_prix(self.montant_minimum)}"
            )
        return arrondir(sous_total * self.pourcentage / 100)


class RemiseCodePromo:
    """Adaptateur : un code promo qui respecte le contrat PolitiqueRemise (TP3)."""

    def __init__(self, code: CodePromo, aujourd_hui: date):
        self._code = code
        self._aujourd_hui = aujourd_hui

    def appliquer(self, montant: Decimal) -> Decimal:
        return montant - self._code.remise(montant, self._aujourd_hui)
