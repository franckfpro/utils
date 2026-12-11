La vidéo courte **5 questions to ask before AI writes your code** de la chaîne **ArjanCodes** ([http://www.youtube.com/watch?v=RWbWcSGIma8](http://www.youtube.com/watch?v=RWbWcSGIma8)) propose cinq questions de conception logicielle à se poser avant de laisser une IA générer du code, afin d'identifier les choix de design et les compromis techniques [[00:00](https://www.youtube.com/watch?v=RWbWcSGIma8&t=0)], [[00:36](https://www.youtube.com/watch?v=RWbWcSGIma8&t=36)].

## Vidéo

### Les 5 questions clés

* **Découplage:** Quelles parties du système peuvent ou doivent être découplées [[00:04](https://www.youtube.com/watch?v=RWbWcSGIma8&t=4)] ?
* **Cohésion et proximité:** Les éléments liés entre eux sont-ils placés à proximité dans le code [[00:08](https://www.youtube.com/watch?v=RWbWcSGIma8&t=8)] ?
* **Pertinence et généricité:** De quelles informations le logiciel a-t-il réellement besoin, et quels détails superflus peut-on retirer pour rendre le code plus générique [[00:13](https://www.youtube.com/watch?v=RWbWcSGIma8&t=13)] ?
* **Protection des règles:** Quelles sont les règles et contraintes du système, et sont-elles bien protégées par l'encapsulation [[00:21](https://www.youtube.com/watch?v=RWbWcSGIma8&t=21)] ?
* **Séparation des préoccupations:** Y a-t-il une séparation claire entre l'architecture et les fonctionnalités ou la logique métier [[00:28](https://www.youtube.com/watch?v=RWbWcSGIma8&t=28)] ?

### Objectif global

Se poser ces questions en amont permet de mieux cerner les décisions de conception nécessaires et les compromis (`trade-offs`) à assumer avant de générer du code avec l'IA [[00:36](https://www.youtube.com/watch?v=RWbWcSGIma8&t=36)]. La description de la vidéo indique également un lien vers la vidéo longue associée (`[https://youtu.be/RwSXwlyuIpI](https://youtu.be/RwSXwlyuIpI)`).

## Détails

Les cinq questions soulevées par ArjanCodes correspondent à des principes fondamentaux de génie logiciel. Lorsqu'une IA génère du code sans contraintes architecturales, elle produit souvent un résultat fonctionnel à court terme mais rigide et difficile à maintenir.

---

### 1. Le découplage (Coupling)

Le découplage consiste à réduire les dépendances directes entre les différents composants d'un système. Si le module A dépend fortement des détails internes du module B, toute modification de B risque de casser A.

* **Piège classique de l'IA:** L'IA importe directement une bibliothèque tierce ou une base de données au cœur d'une fonction métier.
* **Exemple concret:** Au lieu qu'une fonction `creer_commande()` instancie directement un client Stripe ou envoie un e-mail via `smtplib`, elle reçoit une interface abstraite (`PaymentGateway`, `NotificationService`). Tu peux ainsi changer de prestataire de paiement ou tester le code sans réseau en remplaçant simplement l'implémentation injectée.

---

### 2. La cohésion et la proximité (Cohesion)

La cohésion mesure à quel point les éléments regroupés au sein d'un même module, d'une classe ou d'un fichier travaillent ensemble vers un objectif unique. Les éléments qui changent pour les mêmes raisons doivent résider au même endroit.

* **Piège classique de l'IA:** L'IA tend soit à tout regrouper dans un fichier unique massif (`utils.py` ou `helpers.js`), soit à éparpiller une même fonctionnalité sur une multitude de petits fichiers sans logique de domaine.
* **Exemple concret:** Regrouper la validation d'un panier, le calcul des remises et le modèle `Panier` dans un même module `cart/`. À l'inverse, éviter de mélanger dans ce fichier la logique de formatage des dates d'affichage ou les requêtes SQL d'authentification des utilisateurs.

---

### 3. La pertinence et la généricité (Abstraction et modélisation minimale)

Ce principe consiste à n'intégrer dans le modèle de données que les attributs strictement nécessaires à la résolution du problème, en éliminant les détails superflus qui limitent la réutilisabilité.

* **Piège classique de l'IA:** L'IA sur-spécifie les structures de données en ajoutant des champs inutiles ou en liant une logique générique à un cas d'usage trop précis.
* **Exemple concret:** Pour un système d'envoi de notifications, une fonction `envoyer_alerte(utilisateur_objet_complet)` oblige à passer tout l'objet `Utilisateur` (adresse, historique, préférences). En ne demandant que les données pertinentes — `envoyer_alerte(destinataire: str, message: str)` — la fonction devient réutilisable pour un administrateur, un système externe ou un utilisateur sans dépendre du modèle `Utilisateur`.

---

### 4. La protection des règles et l'encapsulation (Encapsulation)

L'encapsulation consiste à masquer l'état interne d'un objet et à n'autoriser sa modification qu'à travers des méthodes contrôlées qui garantissent le respect des règles métier (invariants).

* **Piège classique de l'IA:** L'IA génère souvent des structures de données totalement ouvertes (dictionnaires bruts ou classes dont tous les attributs sont modifiables librement de l'extérieur), permettant au reste du code de contourner les règles de validation.
* **Exemple concret:** Dans une classe `CompteBancaire`, l'attribut `solde` ne doit pas être modifié directement (`compte.solde = -500`). On expose uniquement une méthode `retirer(montant)` qui vérifie que le montant est positif et que le découvert autorisé n'est pas dépassé avant de mettre à jour le solde.

---

### 5. La séparation des préoccupations (Separation of Concerns)

Ce principe sépare l'infrastructure technique (frameworks web, bases de données, interfaces utilisateur, fichiers) de la logique métier pure (les règles de calcul et de décision propres au domaine).

* **Piège classique de l'IA:** L'IA mélange fréquemment les routes HTTP (FastAPI, Flask, Express), les requêtes SQL et les calculs métier dans une seule et même fonction de contrôleur.
* **Exemple concret:** Dans une application de gestion de stock, le calcul du seuil de réapprovisionnement doit être une fonction ou classe Python pure, indépendante de toute bibliothèque web. La route API se contente de recevoir la requête HTTP, d'appeler cette logique métier, puis de formater la réponse JSON. Si tu migres vers une interface en ligne de commande (CLI), la logique métier reste intacte.
