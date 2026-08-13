def check_message(message):

    if not message:
        return False, "Please enter a message."

    message = message.strip()

    if len(message) > 5000:
        return False, "Your message is too long. Please keep it under 5000 characters."

    blocked_words = [
        "malware",
        "ransomware",
        "phishing attack",
        "steal password",
        "credit card theft"
    ]

    lower_message = message.lower()

    for word in blocked_words:

        if word in lower_message:
            return (
                False,
                "I can't help with harmful or illegal activities. "
                "I can help with safe and educational information instead."
            )

    return True, "Message is safe."