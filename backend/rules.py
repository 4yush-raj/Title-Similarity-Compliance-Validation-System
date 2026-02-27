DISALLOWED_WORDS = {"police", "army", "crime", "cbi", "cid"}
PERIODICITY = {"daily", "weekly", "monthly"}

def rule_check(title: str):
    t = title.lower()
    for w in DISALLOWED_WORDS:
        if w in t:
            return False, f"Disallowed word: {w}"

    for p in PERIODICITY:
        if p in t:
            return False, "Periodicity not allowed"

    return True, "Passed rules"