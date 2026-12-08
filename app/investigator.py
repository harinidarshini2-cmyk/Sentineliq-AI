from app.rag import LocalKnowledgeBase
from app.llm import generate_explanation

class InvestigationWorkflow:
    """Transparent, bounded investigation stages; no autonomous system changes."""
    def __init__(self):
        self.knowledge = LocalKnowledgeBase()

    def run(self, event: dict, detection: dict):
        # Stage 1: triage
        triage = {
            "severity": detection["severity"],
            "queue": "Priority review" if detection["severity"] == "High" else "Analyst review"
        }
        # Stage 2: retrieve relevant defensive knowledge
        query = " ".join([
            detection["prediction"], str(event.get("failed_logins", "")),
            str(event.get("unique_dst_ports", "")), str(event.get("connection_rate", ""))
        ])
        evidence = self.knowledge.retrieve(query)
        # Stage 3: explain and recommend
        recommendations = []
        if float(event.get("failed_logins", 0)) >= 5:
            recommendations.append("Review authentication logs and verify whether failed attempts belong to an authorized user.")
        if float(event.get("unique_dst_ports", 0)) >= 15:
            recommendations.append("Inspect connection destinations and confirm whether the port diversity is expected.")
        if float(event.get("connection_rate", 0)) >= 50:
            recommendations.append("Compare connection rate with the host's normal baseline.")
        if not recommendations:
            recommendations.append("No single indicator crossed the starter rules; continue routine monitoring and validate context.")
        explanation = generate_explanation(event, detection, evidence)
        return {
            "workflow": ["Triage", "Knowledge retrieval", "Evidence review", "Explanation"],
            "triage": triage,
            "evidence": evidence,
            "recommendations": recommendations,
            "explanation": explanation,
            "human_review_required": True
        }
