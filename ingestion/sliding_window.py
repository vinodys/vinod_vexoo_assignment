def create_sliding_windows(text, window_size=500, overlap=100):
    chunks = []
    start = 0

    while start < len(text):
        end = start + window_size
        chunk = text[start:end]

        chunks.append({
            "text": chunk,
            "start": start,
            "end": end
        })

        start += (window_size - overlap)

    return chunks