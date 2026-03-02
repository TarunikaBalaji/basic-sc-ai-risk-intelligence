def determine_state(risk, confidence):
    if risk > 70 and confidence > 0.40:
        return "EMERGENCY"
    elif risk > 50 and confidence > 0.30:
        return "SUSPICION"
    else:
        return "NORMAL"