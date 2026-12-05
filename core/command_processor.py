
class CommandProcessor:

    def process(self, user_input):

        command = user_input.lower().strip()

        if not command:
            return {
                "intent": "empty",
                "query": ""
            }

        if any(word in command for word in ["search", "research", "find"]):
            intent = "research"

        elif any(word in command for word in ["summarize", "summary", "read file"]):
            intent = "documents"

        elif any(word in command for word in ["email", "gmail", "send mail"]):
            intent = "communication"

        else:
            intent = "chat"

        return {
            "intent": intent,
            "query": user_input
        }
