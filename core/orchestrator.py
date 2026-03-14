from reasoning.llm_parser import LLMParser
from execution.router import ExecutionRouter
from utils.logger import get_logger

logger = get_logger("Orchestrator")

class AgentOrchestrator:
    def __init__(self):
        logger.info("Initializing Agent Orchestrator...")
        self.parser = LLMParser()
        self.router = ExecutionRouter()

    def process_command(self, command_text: str) -> bool:
        """
        Processes a raw text command through the LLM and executes the extracted intent.
        """
        if not command_text or not command_text.strip():
            logger.warning("Empty command received. Skipping.")
            return False

        logger.info("--- Starting Command Flow ---")
        
        # 1. Parsing
        payload = self.parser.parse_command(command_text)
        
        if payload.intent == "unknown":
            logger.warning(f"Could not classify intent for command: '{command_text}'")
            return False

        # 2. Execution
        success = self.router.route_and_execute(payload)
        
        if success:
            logger.info("--- Command Flow Completed Successfully ---")
        else:
            logger.error("--- Command Flow Failed during Execution ---")
            
        return success
