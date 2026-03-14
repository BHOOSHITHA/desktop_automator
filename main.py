import argparse
from core.orchestrator import AgentOrchestrator
from input.listener import VoiceListener
from utils.logger import get_logger

logger = get_logger("MainApp")

def main():
    parser = argparse.ArgumentParser(description="Desktop Automation Agent")
    parser.add_argument("--mode", type=str, choices=["text", "voice"], default="text", 
                        help="Input mode: 'text' to type commands, 'voice' to speak them.")
    args = parser.parse_args()

    # Pre-flight check for GOOGLE_API_KEY
    import os
    if not os.environ.get("GOOGLE_API_KEY"):
        logger.error("GOOGLE_API_KEY environment variable is missing. Please set it in a .env file or export it.")
        return

    orchestrator = AgentOrchestrator()

    if args.mode == "voice":
        listener = VoiceListener()
        logger.info("Starting in VOICE mode. Press Ctrl+C to exit.")
        try:
            while True:
                command = listener.listen()
                if command:
                    orchestrator.process_command(command)
        except KeyboardInterrupt:
            logger.info("Exiting...")
    else:
        logger.info("Starting in TEXT mode. Type 'exit' or 'quit' to close.")
        try:
            while True:
                command = input("\nEnter command: ")
                if command.strip().lower() in ["exit", "quit"]:
                    break
                if command.strip():
                     orchestrator.process_command(command)
        except KeyboardInterrupt:
            logger.info("Exiting...")
        except Exception as e:
            logger.error(f"Fatal error: {e}")

if __name__ == "__main__":
    main()
