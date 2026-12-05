
from core.ai_engine import AIEngine

jarvis = AIEngine()

print("Testing JARVIS Local AI...")

try:
    answer = jarvis.get_response(
        "Introduce yourself as JARVIS.",
        provider="cloud"
    )

    print("\nJARVIS:", answer)

except Exception as error:
    print("\nError:", error)
