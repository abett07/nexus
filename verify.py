STOPWORDS = {"the", "and", "with", "this", "that", "from", "into", "your", "mode", "use", "for", "are"}

def key_words(text):
    clean = text.lower()
    for ch in ".,:;()":
        clean = clean.replace(ch, " ")
    words = []
    for w in clean.split():
        if len(w) > 3 and w not in STOPWORDS and w not in words:
            words.append(w)
    return words

def verify(answer, evidence):
    keys = key_words(evidence)
    answer_words = answer.lower().replace(".", " ").replace(",", " ").split()
    found = [w for w in keys if w in answer_words]
    score = len(found) / max(len(keys), 1)
    missing = [w for w in keys if w not in answer_words]
    return score >= 0.5, round(score, 2), missing

if __name__ == "__main__":
    evidence = "frobnicate mode turns the widget on."
    good = "frobnicate mode turns the widget on."
    bad = "I don't know anything about WidgetLib."
    print("GOOD:", verify(good, evidence))
    print("BAD:", verify(bad, evidence))