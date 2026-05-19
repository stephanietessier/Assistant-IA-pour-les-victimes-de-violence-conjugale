
# 🕊️ Assistant IA pour victimes de violence conjugale

Prototype progressiste d'IA pour orienter les personnes victimes ou à risque de violence conjugale vers des ressources, avec une approche prudente, confidentielle et non culpabilisante.

## ⚠️ Avertissement important

Ce projet est un prototype éducatif.  
Il ne remplace pas les services d'urgence, les refuges, les intervenant·es, les psychologues, les avocat·es ou les ressources spécialisées.

Si une personne est en danger immédiat, elle doit contacter les services d'urgence de son pays ou chercher un lieu sûr.

## Fonctionnalités

- Évaluation prudente du niveau d'urgence par mots-clés.
- Recommandation de ressources selon le message.
- Répertoire de ressources fictives.
- Checklist générale de plan de sécurité.
- Bouton “Sortie rapide”.
- Aucune collecte de nom, adresse ou localisation précise.
- Notebook Colab prêt à utiliser.
- Application Streamlit prête à lancer.

## Structure

```text
assistant_ia_violence_conjugale/
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── data/
│   ├── ressources_fictives.csv
│   └── scenarios_fictifs.csv
├── src/
│   └── safety_assistant.py
└── notebooks/
    └── Assistant_IA_violence_conjugale_Colab.ipynb
```

## Installation locale

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Utilisation dans Google Colab

1. Ouvrir Google Colab.
2. Importer `notebooks/Assistant_IA_violence_conjugale_Colab.ipynb`.
3. Exécuter les cellules.
4. Modifier les ressources fictives selon votre région.

## Données

Les données sont fictives et doivent être remplacées par des ressources réelles validées localement avant tout usage public.

## Principes éthiques

- Ne pas diagnostiquer.
- Ne pas prédire automatiquement le danger avec certitude.
- Ne pas enregistrer les conversations sensibles.
- Ne pas demander de données personnelles.
- Donner priorité à la sécurité immédiate.
- Mentionner clairement les limites de l'IA.
- Prévoir une sortie rapide.
- Concevoir pour des appareils possiblement surveillés.
- Référer à des ressources humaines spécialisées.

## Améliorations possibles

- Ajouter des ressources réelles par pays/province.
- Ajouter plusieurs langues.
- Ajouter un mode hors ligne.
- Ajouter une interface mobile discrète.
- Ajouter un bouton pour effacer l'historique local.
- Ajouter des tests unitaires.
- Ajouter un module de traduction simple.
- Ajouter un mode “information générale” sans formulaire de texte.
- Ajouter une base de ressources mise à jour par organismes partenaires.

## Licence

MIT pour le code.  
Données fictives fournies pour démonstration seulement.
