import speech_recognition as sr
from utils.logger import get_logger

logger = get_logger("VoiceListener")

class VoiceListener:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        
    def listen(self) -> str:
        """
        Listens to microphone input and converts it to text.
        """
        with sr.Microphone() as source:
            logger.info("Calibrating for ambient noise... Please wait.")
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            logger.info("Listening... Speak your command!")
            
            try:
                audio = self.recognizer.listen(source, timeout=8, phrase_time_limit=15)
                logger.info("Processing speech...")
                # We use recognize_google for immediate, free performance without offline models weight.
                text = self.recognizer.recognize_google(audio)
                logger.info(f"Heard: '{text}'")
                return text
            except sr.WaitTimeoutError:
                logger.warning("Listening timed out. No speech detected.")
                return ""
            except sr.UnknownValueError:
                logger.warning("Could not understand audio. Please specify clearly.")
                return ""
            except sr.RequestError as e:
                logger.error(f"Could not request results from STT service: {e}")
                return ""
            except Exception as e:
                logger.error(f"Unexpected error in voice listener: {e}")
                return ""
