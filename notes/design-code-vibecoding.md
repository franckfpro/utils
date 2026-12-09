---
title: "5 concepts de conception logicielle pour le Vibe Coding"
source: "https://www.youtube.com/watch?v=RwSXwlyuIpI"
auteur: "ArjanCodes"
date_publication: 2026-12-04
date_note: 2026-12-08
type: note-litteraire
tags:
  - architecture-logicielle
  - conception-logicielle
  - vibe-coding
  - ia-generative
  - python
  - clean-code
---

# 5 concepts de conception logicielle pour le Vibe Coding

> **Idée centrale** : Lorsqu'on développe avec l'IA (*vibe coding*), l'outil prend des décisions d'architecture implicites pour produire du code court et fonctionnel. Sans maîtrise des principes fondamentaux de conception, l'ajout de fonctionnalités finit par tout casser. Comprendre ces 5 concepts permet de repérer les défauts tôt et de guider efficacement les agents IA [00:00:00].

---

## Contexte et problématique du Vibe Coding

* **Le piège de l'IA** : Les outils IA (et certains plugins optimisant le nombre de tokens comme *Ponytail*) cherchent la solution la plus courte, mélangeant souvent configuration, appels bas niveau et logique métier [00:02:38].
* **La conséquence** : Modifier une fonctionnalité en casse trois autres, créant une dette technique ingérable.
* **L'objectif** : Ne pas tout réécrire soi-même, mais poser les bonnes questions d'architecture pour contraindre et guider l'IA [00:00:28].
* **Fil rouge de la vidéo** : Un système d'optimisation d'énergie domestique intelligent (gestion des tarifs électriques, panneaux solaires, batterie et recharge de véhicule électrique) [00:00:46].

---

## Les 5 concepts fondamentaux

### 1. Le Couplage (Coupling) [00:01:14]
* **Question clé** : *Que se passe-t-il lorsqu'une partie du système change ?*
* **Définition** : Degré d'interdépendance entre les différents modules ou composants d'un logiciel. Un couplage fort signifie qu'une modification à un endroit oblige à modifier d'autres parties du code [00:01:49].
* **Exemple concret** : 
  * *Mauvaise pratique* : Disperser les identifiants d'API, les variables d'environnement et la logique de requête réseau directement au cœur de l'algorithme de calcul des heures de recharge [00:02:16].
  * *Bonne pratique* : Isoler la configuration dans un objet dédié (ex. `Settings` avec Pydantic) et séparer l'appel à l'API du fournisseur d'énergie de la fonction pure qui calcule le planning [00:03:01].
* **Instruction à donner à l'IA** : Identifier les dépendances directes (API, base de données, environnement) et demander leur découplage.

### 2. La Cohésion (Cohesion) [00:03:49]
* **Question clé** : *Quels éléments appartiennent réellement ensemble ?*
* **Définition** : Mesure dans laquelle les éléments à l'intérieur d'un même module ou d'une même classe participent à une responsabilité unique et bien définie [00:03:53].
* **Analogie** : **Le supermarché vs la fromagerie** [00:05:28]. Le supermarché vend de tout (faible cohésion), tandis que la fromagerie ne vend que du fromage, mais avec une expertise et une qualité supérieures (haute cohésion). L'IA a tendance à créer des classes « supermarchés » en empilant les méthodes au même endroit [00:04:34].
* **Exemple concret** : 
  * *Mauvaise pratique* : Une classe `HomeController` qui gère à la fois les tarifs, la température cible du chauffage, les heures de recharge et l'estimation des coûts [00:04:13].
  * *Bonne pratique* : Diviser en composants spécialisés : une politique de confort (`ComfortPolicy`), un gestionnaire de tarifs (`Tariffs`) et un plan de recharge (`ChargingPlan`) [00:04:59].

### 3. L'Abstraction (Abstraction) [00:06:11]
* **Question clé** : *Que modélisons-nous réellement et de quelles informations avons-nous besoin ?*
* **Définition** : Capacité à ignorer les détails non pertinents d'un objet réel pour ne conserver que les propriétés strictement nécessaires au problème traité [00:06:22]. (Ne se limite pas aux classes abstraites ou protocoles en Python [00:07:29]).
* **Exemple concret** : Une batterie domestique possède des centaines de paramètres physiques (chimie, température interne, version du firmware, tension cellule par cellule). Pour optimiser les coûts d'énergie, l'application n'a besoin que de quelques données (capacité, charge actuelle, réserve) [00:06:36].
* **Avantages et risques** :
  * *Avantage* : Rend le code plus générique et compatible avec différents matériels [00:07:50].
  * *Risque* : Une abstraction trop générique peut devenir difficile à encadrer et introduire des cas limites complexes [00:08:25].

### 4. L'Encapsulation (Encapsulation) [00:08:43]
* **Question clé** : *Qui protège les règles et les invariants du système ?*
* **Définition** : Contrôle de l'accès à l'état interne d'un objet et de la manière dont il peut être modifié, afin de garantir que les règles métier (invariants) soient toujours respectées [00:08:54].
* **Exemple concret** : 
  * *Mauvaise pratique* : Utiliser une simple `dataclass` exposant directement l'attribut `stored_wh`. Une fonction externe peut soustraire de l'énergie pour la revendre au réseau sans vérifier la réserve de secours minimale, créant une incohérence physique [00:09:55].
  * *Bonne pratique* : Exposer des méthodes métier explicites (`charge()`, `discharge()`, `set_reserve()`) qui vérifient les contraintes avant de modifier l'état interne [00:10:52].
* **Instruction à donner à l'IA** : Définir explicitement les contrats, les limites et les garanties de sécurité des données plutôt que de laisser des structures de données ouvertes [00:11:26].

### 5. La Séparation des préoccupations (Separation of Concerns) [00:12:02]
* **Question clé** : *Les différentes couches décisionnelles peuvent-elles être comprises et modifiées indépendamment ?*
* **Définition** : Principe architectural consistant à découper le logiciel en sections distinctes selon la nature des décisions (ex. ne pas mélanger la logique de base de données avec la logique métier) [00:12:12].
* **Nuance** : Nul besoin d'une architecture complexe en microservices ; quelques modules Python bien organisés suffisent [00:12:46].
* **Instruction à donner à l'IA** : Fournir des frontières architecturales claires dans les prompts (ex. « sépare la couche d'accès aux données de la logique de décision ») en plus des besoins fonctionnels [00:12:59].

---

## Synthèse : Checklist pour guider un agent IA

Avant de générer ou de valider des centaines de lignes de code avec une IA, se poser ces 5 questions [00:13:39] :

| Concept | Question de contrôle à poser | Objectif recherché |
| :--- | :--- | :--- |
| **Couplage** | Quelles parties du système peuvent ou doivent être découplées ? | Limiter l'impact des changements. |
| **Cohésion** | Les éléments regroupés partagent-ils la même responsabilité ? | Éviter les classes « fourre-tout ». |
| **Abstraction** | Quels détails inutiles puis-je supprimer de mon modèle ? | Simplifier et généraliser le code. |
| **Encapsulation** | Quelles règles et contraintes doivent être protégées contre toute modification directe ? | Garantir l'intégrité des données (invariants). |
| **Séparation** | L'architecture technique est-elle bien séparée de la logique métier ? | Faciliter la maintenance et l'évolution. |

> **Règle d'or** : Ne pas tomber dans la sur-ingénierie (*overengineering*), mais challenger systématiquement les choix par défaut de l'IA avant qu'ils ne figent l'architecture du projet [00:14:37].

---

## Liens et notes atomiques connexes (Zettelkasten)
* [[Principes SOLID]]
* [[Dette technique et IA générative]]
* [[Architecture hexagonale et séparation des couches]]
* [[Modélisation par invariants et contrats]]