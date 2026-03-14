import os
import json
from google import genai
from google.genai import types
from dotenv import load_dotenv
from utils.logger import get_logger
from core.schemas import IntentPayload, ActionEntities

logger = get_logger("LLMParser")

# Load environment variables (API key)
load_dotenv()

SYSTEM_PROMPT = """You are the 'Brain' of a Desktop Automation Agent. Your job is to classify natural language commands into one of three intents and extract parameters.
Intents:
1. 'os_action': File system operations (create folder, delete file), opening local apps (Calculator, Notepad).
2. 'web_action': Anything taking place in a web browser (searching Google, opening a URL, filling a web form).
3. 'ui_action': Moving the mouse, clicking specific coordinates, or generic keyboard shortcuts not tied to a specific app/web operation.
4. 'unknown': If the request is unsafe, nonsensical, or cannot be parsed.

Strictly return JSON matching the schema."""

class LLMParser:
    def __init__(self):
        # Initialize the GenAI client
        # Requires GOOGLE_API_KEY environment variable
        self.client = genai.Client()
        self.model_name = "gemini-2.5-flash"

    def parse_command(self, command: str) -> IntentPayload:
        """
        Parses a natural language command into a structured JSON payload.
        """
        logger.info(f"Parsing command: '{command}'")
        try:
            prompt = f"{SYSTEM_PROMPT}\n\nUser Command: {command}"
            
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=IntentPayload,
                    temperature=0.1 # Low temperature for more deterministic JSON
                )
            )
            
            if response.text:
                data = json.loads(response.text)
                payload = IntentPayload(**data)
                logger.debug(f"Parsed Payload: {payload.model_dump()}")
                return payload
            else:
                raise ValueError("Empty response from Gemini")
                
        except Exception as e:
            logger.error(f"Error parsing command: {e}")
            # Return a safe fallback
            return IntentPayload(
                intent="unknown",
                entities=ActionEntities(),
                explanation=f"Error during parsing: {str(e)}"
            )

if __name__ == "__main__":
    # Simple test script
    parser = LLMParser()
    test_commands = [
        "Open Chrome, go to my bank, and type my email",
        "Create a text file called secret in the documents folder",
        "Click the mouse at 100, 200"
    ]
    for cmd in test_commands:
        print(f"\\nCommand: {cmd}")
        result = parser.parse_command(cmd)
        print(result.model_dump_json(indent=2))
