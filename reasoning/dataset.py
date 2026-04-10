from datasets import load_dataset

def load_data():
    dataset = load_dataset("gsm8k", "main")

    train_data = dataset["train"].select(range(3000))
    test_data = dataset["train"].select(range(3000, 4000))

    return train_data, test_data