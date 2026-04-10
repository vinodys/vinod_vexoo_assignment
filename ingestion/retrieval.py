def simple_similarity(a, b):
    a = a.lower()
    b = b.lower()

    synonyms = {
        "general": ["ai", "technology", "system"],
        "math": ["calculate", "number", "data"],
        "legal": ["law", "rule", "policy"],
        "education": ["learning", "school"],
        "finance": ["money", "bank"],
    }

    a_words = set(a.split())
    b_words = set(b.split())

    score = len(a_words & b_words)

    # semantic boost
    for word in a_words:
        if word in synonyms:
            for syn in synonyms[word]:
                if syn in b_words:
                    score += 1

    return score

def retrieve(query, pyramid):
    best_score = -1
    best_result = None

    # 🔍 Search across all pyramid levels
    for node in pyramid:
        for level in ["raw", "summary", "theme", "keywords"]:
            
            # Convert keywords list to string
            if level == "keywords":
                text = " ".join(node[level])
            else:
                text = node[level]

            score = simple_similarity(query, text)

            if score > best_score:
                best_score = score
                best_result = {
                    "answer": text,
                    "source": level,
                    "score": score
                }

    # ⚠️ Handle no-match case (THIS IS YOUR MAIN FIX)
    if best_score == 0:
        return {
            "answer": "No strong match found. Showing closest context.",
            "fallback": pyramid[0]["summary"],
            "source": "fallback",
            "score": 0
        }

    return best_result