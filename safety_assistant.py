
"""
Assistant IA d'orientation pour victimes de violence conjugale.

Ce module est volontairement prudent :
- il ne remplace pas les services d'urgence ;
- il ne donne pas de diagnostic ;
- il ne stocke pas de données personnelles ;
- il fournit une orientation générale et modifiable.
"""

import re
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


URGENCY_KEYWORDS = [
    "danger", "menace", "menacé", "menacée", "arme", "frapper", "frappé",
    "frappée", "tuer", "mort", "urgence", "peur de rentrer", "enfermé",
    "enfermée", "me surveille", "me suit", "attaque", "étrangler", "étranglé",
    "étranglée", "blessure", "blessé", "blessée"
]

HIGH_RISK_KEYWORDS = [
    "enfants", "partir", "quitter", "fuir", "argent", "papiers",
    "documents", "contrôle", "harcèlement", "stalking", "surveillance",
    "isolement", "passeport", "logement"
]


def load_resources(path="data/ressources_fictives.csv"):
    return pd.read_csv(path)


def assess_urgency(message: str) -> dict:
    """Évalue prudemment un niveau de risque à partir de mots-clés."""
    text = message.lower().strip()

    urgent_hits = [kw for kw in URGENCY_KEYWORDS if kw in text]
    high_hits = [kw for kw in HIGH_RISK_KEYWORDS if kw in text]

    if urgent_hits:
        level = "urgent"
        advice = (
            "Danger possible. Si la personne est en danger immédiat, elle devrait contacter "
            "les services d'urgence locaux ou se rendre dans un lieu sûr dès que possible."
        )
    elif high_hits:
        level = "élevé"
        advice = (
            "Situation possiblement à risque élevé. Il est recommandé de parler à une ressource spécialisée "
            "pour bâtir un plan de sécurité personnalisé."
        )
    else:
        level = "modéré"
        advice = (
            "Situation à écouter avec sérieux. Une ressource d'écoute confidentielle peut aider à clarifier "
            "les options et les prochaines étapes."
        )

    return {
        "niveau": level,
        "mots_detectes": urgent_hits + high_hits,
        "conseil": advice,
    }


def recommend_resources(message: str, resources: pd.DataFrame, top_n: int = 3) -> pd.DataFrame:
    """Recommande des ressources selon similarité textuelle simple."""
    text = message.lower()

    resource_texts = (
        resources["type"].astype(str) + " "
        + resources["ville"].astype(str) + " "
        + resources["description"].astype(str) + " "
        + resources["langues"].astype(str)
    )

    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform(resource_texts)
    query = vectorizer.transform([text])
    scores = cosine_similarity(query, matrix).flatten()

    result = resources.copy()
    result["score_pertinence"] = scores

    # Bonus prudent pour les ressources 24/7 si urgence détectée
    risk = assess_urgency(message)
    if risk["niveau"] == "urgent":
        result.loc[result["disponible_24_7"].str.lower() == "oui", "score_pertinence"] += 0.2

    return result.sort_values("score_pertinence", ascending=False).head(top_n)


def safety_plan_checklist() -> list:
    """Checklist générale, non personnalisée, à adapter avec une ressource spécialisée."""
    return [
        "Identifier un lieu sûr où aller en cas de danger.",
        "Mémoriser ou noter discrètement un numéro d'aide fiable.",
        "Préparer, si possible et sans se mettre en danger, une copie des documents importants.",
        "Prévoir un mot-code avec une personne de confiance.",
        "Éviter de laisser des traces numériques si la personne est surveillée.",
        "Utiliser un appareil sûr pour chercher de l'aide lorsque c'est possible.",
        "Demander l'aide d'une ressource spécialisée pour personnaliser le plan."
    ]


def privacy_notice() -> str:
    return (
        "Confidentialité : ce prototype ne demande pas le nom, l'adresse, la localisation précise "
        "ou les informations personnelles. Dans une vraie application, il faudrait éviter les journaux "
        "de conversation, chiffrer les données, minimiser la collecte et offrir une sortie rapide."
    )
