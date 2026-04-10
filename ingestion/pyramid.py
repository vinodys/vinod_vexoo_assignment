def summarize(text):
    return text[:150]  # placeholder

def classify(text):
    if "AI" in text:
        return "Technology"
    elif "law" in text:
        return "Legal"
    return "General"

def extract_keywords(text):
    words = text.split()
    return list(set(words[:10]))

def build_pyramid(chunks):
    pyramid = []

    for chunk in chunks:
        node = {
            "raw": chunk["text"],
            "summary": summarize(chunk["text"]),
            "theme": classify(chunk["text"]),
            "keywords": extract_keywords(chunk["text"])
        }
        pyramid.append(node)

    return pyramid