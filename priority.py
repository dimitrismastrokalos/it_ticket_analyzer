def calculate_priority(text):
    score = 0
    text = text.lower()

    if "server" in text or "vpn" in text:
        score += 5  # High priority
    if "login" in text or "password" in text or "account locked" in text:
        score += 3  # Medium priority
    if "keyboard" in text or "mouse" in text or "monitor" in text or "slow" in text:
        score += 1  # Low priority

    return score