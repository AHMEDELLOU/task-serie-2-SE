
def predict(text: str):
    if "good" in text.lower():
        return "POSITIVE", 0.9
    return "NEGATIVE", 0.6
