from datetime import datetime


def log_message(user_message, assistant_response, evaluation):

    try:

        with open("chat_log.txt", "a", encoding="utf-8") as file:

            timestamp = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            file.write("\n")
            file.write("=" * 60 + "\n")
            file.write(f"Time: {timestamp}\n")
            file.write(f"User: {user_message}\n")
            file.write(f"Assistant: {assistant_response}\n")
            file.write(f"Evaluation: {evaluation}\n")

    except Exception:
        pass