
from core.assistant import Assistant


def main():

    jarvis = Assistant()

    print("\n================================")
    print("       JARVIS AI ASSISTANT")
    print("================================")
    print("Type 'exit' to close JARVIS.\n")

    while True:

        user_input = input("You: ").strip()

        if user_input.lower() in ["exit", "quit", "bye"]:
            print("JARVIS: Goodbye!")
            break

        try:
            response = jarvis.respond(
                user_input,
                provider="local"
            )

            print("\nJARVIS:", response, "\n")

        except Exception as error:
            print("\nError:", error, "\n")


if __name__ == "__main__":
    main()
