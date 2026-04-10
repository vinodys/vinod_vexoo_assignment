from unittest import result

from ingestion.loader import load_document
from ingestion.sliding_window import create_sliding_windows
from ingestion.pyramid import build_pyramid
from ingestion.retrieval import retrieve

from reasoning.dataset import load_data
from reasoning.trainer import train_model
from reasoning.evaluator import evaluate

from router.query_router import route_query


def run_ingestion():
    print("🔹 Loading document...")
    text = load_document("sample.txt")

    print("🔹 Creating chunks...")
    chunks = create_sliding_windows(text)

    print("🔹 Building knowledge pyramid...")
    pyramid = build_pyramid(chunks)

    print("✅ System Ready!\n")

    query = input("👉 Enter your query: ")

    route = route_query(query)
    print("🔹 Query Type:", route)

    result = retrieve(query, pyramid)

    print("\n🎯 RESULT:")
    print("Answer:", result.get("answer"))
    print("Source:", result.get("source"))
    print("Score:", result.get("score"))

    # Show fallback if exists
    if "fallback" in result:
        print("Fallback:", result.get("fallback"))


def run_reasoning():
    print("\n🔹 Loading GSM8K dataset...")
    train, test = load_data()

    print("🔹 Training model...")
    model = train_model(train)

    print("🔹 Evaluating model...")
    evaluate(model, test)


if __name__ == "__main__":
    run_ingestion()
    run_reasoning()