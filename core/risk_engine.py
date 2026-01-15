def calculate_risk_score(result):
    score = 0

    # Multi-engine detections
    score += result.get("malicious_engines", 0) * 15

    # Entropy
    if result.get("entropy", 0) > 7.2:
        score += 20

    # Suspicious strings
    if len(result.get("suspicious_strings", [])) > 0:
        score += 15

    # Hash reputation
    if result.get("hash_status") == "malicious":
        score += 30

    score = min(score, 100)

    if score <= 30:
        verdict = "Safe"
    elif score <= 70:
        verdict = "Suspicious"
    else:
        verdict = "Malicious"

    return {
        "risk_score": score,
        "verdict": verdict
    }
