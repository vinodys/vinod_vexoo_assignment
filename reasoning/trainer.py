def train_model(train_data):
    print("Training started...")

    for i, sample in enumerate(train_data):
        if i % 500 == 0:
            print(f"Processed {i} samples")

    print("Training completed.")
    return "mock_model"