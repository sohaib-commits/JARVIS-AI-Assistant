
from core.ai_engine import AIEngine
from core.command_processor import CommandProcessor


class Assistant:

    def __init__(self):
        self.ai = AIEngine()
        self.processor = CommandProcessor()

    def respond(self, user_input, provider="local"):

        result = self.processor.process(user_input)

        if result["intent"] == "empty":
            return "Please enter a command."

        query = result["query"]

        response = self.ai.get_response(
            query,
            provider=provider
        )

        return response
