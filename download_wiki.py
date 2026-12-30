from datasets import load_dataset

dataset = load_dataset(
    "wikipedia",
    "20220301.en",
    split="train[:0.1%]"
)

with open("data/wiki.txt", "w", encoding="utf-8") as f:
    for row in dataset:
        f.write(row["text"])
        f.write("\n\n")

print("Saved to data/wiki.txt")
