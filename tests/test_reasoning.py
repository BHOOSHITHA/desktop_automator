import unittest
from core.schemas import IntentPayload
from reasoning.llm_parser import LLMParser
import os
from dotenv import load_dotenv

class TestLLMParser(unittest.TestCase):
    def setUp(self):
        load_dotenv()
        if not os.environ.get("GOOGLE_API_KEY"):
            self.skipTest("GOOGLE_API_KEY not found in environment.")
        self.parser = LLMParser()

    def test_os_create_folder(self):
        payload = self.parser.parse_command("Create a folder named test in documents")
        self.assertEqual(payload.intent, "os_action")
        self.assertEqual(payload.entities.action, "create_folder")
        self.assertIsNotNone(payload.entities.target_path)

    def test_web_search(self):
        payload = self.parser.parse_command("Search for weather in Paris")
        self.assertEqual(payload.intent, "web_action")
        self.assertEqual(payload.entities.action, "search")
        self.assertIsNotNone(payload.entities.value)

    def test_open_app(self):
         payload = self.parser.parse_command("Open the calculator application")
         self.assertEqual(payload.intent, "os_action")
         self.assertEqual(payload.entities.action, "open_app")
         self.assertIsNotNone(payload.entities.app_name)

if __name__ == "__main__":
    unittest.main()
