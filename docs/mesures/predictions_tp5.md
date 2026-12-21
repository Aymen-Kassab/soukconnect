## Mesures

![Temps de recherche selon n](courbe_tp5.png)

```
        n |    h |   linéaire |     arbre |    bisect   (ms/requête)
     1000 |   23 |     0.1524 |    0.0050 |    0.0011
    10000 |   30 |     1.1088 |    0.0032 |    0.0010
   100000 |   39 |    11.6764 |    0.0030 |    0.0011

Arbre dégénéré (prix insérés dans l'ordre croissant) :
  n =  1000 : hauteur  1000, construction en     84.1 ms
  n =  2000 : hauteur  2000, construction en    331.1 ms
  n =  4000 : hauteur  4000, construction en   1318.5 ms
```

## Interprétation

**Prédiction contre mesure.**
- Filtre linéaire (prédit O(n), ×10 quand n est multiplié par 10) : mesuré ×7,3 puis ×10,5, soit
  ×77 de 1 000 à 100 000 pour ×100 de données. C'est une droite de pente proche de 1 sur la
  courbe log-log.
- Arbre binaire de recherche (prédit O(h + k)) : mesuré ×0,6 puis ×0,9. Le temps est constant,
  environ 0,003 ms, alors que n est multiplié par 100. La hauteur ne grimpe que de 23 à 39, ce
  qui correspond à une croissance logarithmique, et k reste petit. La courbe est quasi horizontale.
- Bisect sur liste triée : constant aussi, environ 0,001 ms, soit 3 fois plus rapide que l'arbre.
- Arbre dégénéré : la hauteur vaut n (1 000, 2 000, 4 000). Chaque doublement de n multiplie la
  construction par ×3,9 puis ×4,0, ce qui est la signature de O(n²), car chaque insertion
  parcourt toute la branche.

**Écarts avec la théorie.**
- Constantes : à n = 1 000, le linéaire est déjà 30 fois plus lent que l'arbre, donc l'avantage
  de l'arbre apparaît très tôt ici. Le ratio du linéaire à petit n (×7,3 au lieu de ×10) vient du
  coût fixe de l'appel Python, qui pèse davantage quand n est petit.
- Cache du processeur : une liste est contiguë en mémoire, alors que les nœuds d'un arbre sont
  éparpillés. Le bisect en profite, et c'est une des raisons de son avance de ×3 sur l'arbre
  malgré le même nombre de comparaisons (de l'ordre de log n).
- Comparaisons de `Decimal` : plus lentes que celles d'entiers, et payées h fois par recherche
  dans l'arbre. Elles ajoutent une constante, mais ne changent pas la pente.

**Recommandation.** Pour l'écran « produits entre 100 et 300 DH », je recommande l'arbre binaire
de recherche : le filtre linéaire coûte 11,7 ms à 100 000 produits contre 0,003 ms, et le résultat
sort déjà trié. Condition : l'arbre doit rester équilibré. Rempli avec des prix déjà triés, il
devient une branche de hauteur n, et la construction suit O(n²), comme le montre la mesure
(1 318 ms pour 4 000 produits). Il faut donc insérer dans un ordre mélangé, ou utiliser un arbre
auto-équilibré (AVL, rouge-noir) si le catalogue arrive trié. Si le catalogue change rarement,
une liste triée avec `bisect` est encore plus simple et plus rapide, mais chaque insertion y
coûte O(n).