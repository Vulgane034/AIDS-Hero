import json
import re

class ReasoningEngine:
    def __init__(self, knowledge_base_path="knowledge_base.json"):
        with open(knowledge_base_path, 'r', encoding='utf-8') as f:
            self.kb = json.load(f)

        self.fuzzy_degrees = {
            "douleur": {"faible": ["un peu mal", "légère douleur"], "modérée": ["mal", "douleur modérée"], "forte": ["très mal", "douleur intense"]},
            "fatigue": {"basse": ["un peu fatigué"], "moyenne": ["fatigué", "assez fatigué"], "élevée": ["très fatigué", "épuisé"]}
        }
        self.urgency_keywords = {"urgente": ["urgent", "immédiat"], "à surveiller": ["inquiétant", "anormal"]}

    def analyze_prompt(self, user_prompt):
        """
        Analyzes the user's prompt to extract symptoms, context, and fuzzy logic degrees.
        """
        prompt = user_prompt.lower()

        # Identify symptoms
        symptomes_identifies = [symptome for symptome in self.kb["symptomes"] if re.search(r'\b' + symptome + r'\b', prompt)]

        # Identify context
        contexte_detecte = {contexte: details["description"] for contexte, details in self.kb["contexte"].items() if re.search(r'\b' + contexte + r'\b', prompt)}

        # Fuzzy logic degrees
        degres_flous = {}
        for category, levels in self.fuzzy_degrees.items():
            for level, keywords in levels.items():
                if any(re.search(r'\b' + keyword + r'\b', prompt) for keyword in keywords):
                    degres_flous[category] = level

        # Urgency
        urgence = "non urgente"
        for level, keywords in self.urgency_keywords.items():
            if any(re.search(r'\b' + keyword + r'\b', prompt) for keyword in keywords):
                urgence = level
        degres_flous["urgence"] = urgence

        return {
            "symptomes_identifies": symptomes_identifies,
            "contexte_detecte": contexte_detecte,
            "degres_flous": degres_flous
        }

    def reason(self, analysis):
        """
        Generates the internal reasoning structure based on the analysis.
        """
        hypotheses = set()
        for symptome in analysis["symptomes_identifies"]:
            relations = self.kb["symptomes"][symptome]["relations"]
            for relation in relations:
                hypotheses.add(relation)

        # Limit to 3 hypotheses
        hypotheses_list = list(hypotheses)[:3]

        # Determine what's missing
        manque_pour_conclure = "Des informations sur la durée et la fréquence des symptômes aideraient à mieux comprendre la situation."
        if not analysis["symptomes_identifies"]:
            manque_pour_conclure = "Veuillez décrire vos symptômes pour une analyse plus précise."

        reasoning = {
            "Symptômes identifiés": analysis["symptomes_identifies"],
            "Contexte": list(analysis["contexte_detecte"].keys()),
            "Hypothèses possibles": hypotheses_list,
            "Ce qui manque pour conclure": manque_pour_conclure
        }

        return reasoning
