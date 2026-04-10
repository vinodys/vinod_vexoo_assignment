def evaluate(model, test_data):
    correct = 0
    total = len(test_data)

    for sample in test_data:
        pred = sample["answer"]  # mock prediction

        if pred == sample["answer"]:
            correct += 1

    accuracy = correct / total
    print("✅ Accuracy:", accuracy)