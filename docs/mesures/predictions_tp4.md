# Prédictions · TP4 (IA éteinte)

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | | | O(…) |
| Préparer les commandes dans l'ordre d'arrivée | | | O(…) |
| Retrouver un produit par sa référence (SKU) | | | O(…) |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | — | | O(…) |

Prédiction : si la recherche linéaire prend 1 unité pour 1 000 produits, elle prendra … unités pour 100 000.

## Mesures (médiane de 5 séries, en ms)

```
            n | linéaire (ms) |    index (ms) |   pop(0) (ms) | popleft (ms)
         1000 |       0.07212 |       0.00019 |       0.13150 |       0.06080
        10000 |       0.50362 |       0.00011 |       5.63330 |       0.41730
       100000 |       6.70418 |       0.00011 |     668.68790 |       6.26130
```

## Interprétation

Quand n est multiplié par 10 :

- **Recherche linéaire** : ×7 puis ×13 (prévu ×10). Elle est en O(n) : le temps suit la taille.
- **Index par SKU** : constant, environ 0,0001 ms. Il est en O(1), la taille n'a aucun effet.
- **`list.pop(0)`** : ×43 puis ×119 (prévu ×100). Il est en O(n²) pour vider la liste.
- **`deque.popleft`** : ×7 puis ×15 (prévu ×10). Il est en O(n) pour vider le deque.

Les ratios s'écartent un peu de la théorie à cause du coût fixe de Python aux petites tailles
et du cache du processeur aux grandes. Sur l'ensemble de 1 000 à 100 000 (×100), on trouve ×93
pour la recherche linéaire et ×103 pour popleft, proches du ×100 attendu.

Un seul `pop(0)` paraît instantané car il ne décale qu'une fois les n éléments d'un tableau
contigu, ce qui prend quelques microsecondes. Vider une liste de n éléments répète ce décalage
n fois : environ n²/2 déplacements au total, d'où 668 ms pour 100 000 éléments contre 6 ms
avec un deque, qui ne déplace rien.

Conclusion : l'index par SKU et le deque sont les bons choix pour le catalogue et la file
des commandes à préparer.