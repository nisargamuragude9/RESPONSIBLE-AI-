def evaluate_response(user_message, assistant_response):

    if not assistant_response:
        return {
            "status": "failed",
            "length": 0
        }

    response_length = len(assistant_response)

    if response_length < 20:
        quality = "short"

    elif response_length < 100:
        quality = "normal"

    else:
        quality = "detailed"

    return {
        "status": "success",
        "quality": quality,
        "length": response_length
    }