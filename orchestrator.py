from core.intent_router import classify_intent
from core.responses import build_response

class SmockyOrchestrator:
    """Orchestrateur déterministe minimal : aucun appel LLM ni exécution système."""

    def process(self, message: str, mission_id: str = "demo") -> str:
        intent = classify_intent(message)
        return build_response(intent, message, mission_id)
