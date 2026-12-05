
import os
from dotenv import load_dotenv
from ollama import chat as ollama_chat
from google import genai


class AIEngine:

    def __init__(self):
        load_dotenv()

        # Model configuration
        self.local_model = os.getenv(
            "OLLAMA_MODEL", "qwen2.5:3b"
        )

        self.cloud_model = os.getenv(
            "GEMINI_MODEL", "gemini-3.8-flash"
        )

        # Gemini client
        api_key = os.getenv("GEMINI_API_KEY")

        self.gemini_client = (
            genai.Client(api_key=api_key)
            if api_key else None
        )

        self.system_prompt = (
            "You are JARVIS, an intelligent and helpful "
            "personal AI assistant. Give clear, accurate "
            "and concise answers."
        )

    # Local AI response
    def _local_response(self, prompt):

        response = ollama_chat(
            model=self.local_model,
            messages=[
                {
                    "role": "system",
                    "content": self.system_prompt
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.message.content

    # Cloud AI response
    def _cloud_response(self, prompt):

        if not self.gemini_client:
            raise ValueError(
                "Gemini API key is missing from .env"
            )

        response = self.gemini_client.models.generate_content(
            model=self.cloud_model,
            contents=(
                self.system_prompt + "\n\nUser: " + prompt
            )
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response")

        return response.text

    # Main response controller
    def get_response(
        self,
        prompt,
        provider="local",
        allow_cloud_fallback=False
    ):

        if not isinstance(prompt, str) or not prompt.strip():
            raise ValueError("Prompt cannot be empty")

        provider = provider.lower()

        if provider == "local":
            return self._local_response(prompt)

        elif provider == "cloud":
            return self._cloud_response(prompt)

        elif provider == "auto":

            try:
                return self._local_response(prompt)

            except Exception as error:

                if not allow_cloud_fallback:
                    raise RuntimeError(
                        "Local AI failed. Cloud fallback "
                        "is disabled to protect your privacy."
                    ) from error

                return self._cloud_response(prompt)

        else:
            raise ValueError(
                "Invalid provider. Use local, cloud or auto."
            )
