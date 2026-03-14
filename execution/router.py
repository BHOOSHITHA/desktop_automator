from core.schemas import IntentPayload
from execution.os_router import OSRouter
from execution.ui_router import UIRouter
from execution.web_router import WebRouter
from utils.logger import get_logger

logger = get_logger("ExecutionRouter")

class ExecutionRouter:
    def __init__(self):
        self.os_router = OSRouter()
        self.ui_router = UIRouter()  
        self.web_router = WebRouter()

    def route_and_execute(self, payload: IntentPayload) -> bool:
        """
        Routes the structured intent payload to the specialized execution module.
        """
        intent = payload.intent
        logger.info(f"Routing intent: {intent}")
        logger.debug(f"Entities: {payload.entities.model_dump()}")
        logger.info(f"LLM Explanation: {payload.explanation}")

        # Safety Guardrails
        if intent == "os_action" and payload.entities.action in ["delete_file", "delete_folder", "format"]:
            logger.error(f"BLOCKED: Destructive OS action '{payload.entities.action}' is disabled by safety guardrails.")
            return False

        if intent == "os_action":
            return self.os_router.execute(payload.entities)
        elif intent == "ui_action":
            return self.ui_router.execute(payload.entities)
        elif intent == "web_action":
            return self.web_router.execute(payload.entities)
        else:
            logger.warning(f"Unknown or unparseable intent: {intent}. No action taken.")
            return False
