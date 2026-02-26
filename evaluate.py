import re

def extract_scores(analysis_text):

    scores = {}

    patterns = {
        "empathy": r"Empathy:\s*(\d+)/10",
        "compliance": r"Compliance:\s*(\d+)/10",
        "resolution": r"Resolution:\s*(\d+)/10",
        "professionalism": r"Professionalism:\s*(\d+)/10",
        "communication": r"Communication:\s*(\d+)/10",
        "final_score": r"Final Score:\s*(\d+)/100"
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, analysis_text, re.IGNORECASE)
        if match:
            scores[key] = int(match.group(1))
        else:
            scores[key] = None

    return scores


def calculate_final_score(scores):

    values = [
        scores.get("empathy"),
        scores.get("compliance"),
        scores.get("resolution"),
        scores.get("professionalism"),
        scores.get("communication")
    ]

    values = [v for v in values if v is not None]

    if not values:
        return 0

    return int(sum(values) * 2)  # convert /50 → /100