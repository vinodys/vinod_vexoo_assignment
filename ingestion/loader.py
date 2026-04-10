def load_document(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print("❌ sample.txt not found. Please create it.")
        return ""