import torch

from tokenizer import Tokenizer
from model import GPT


# Must match train.py
embed_dim = 384
block_size = 256
num_heads = 6
num_layers = 6


# Load training text
with open("data/input.txt", "r", encoding="utf-8") as f:
    text = f.read()


# Rebuild tokenizer
tok = Tokenizer(text)


# Create model
model = GPT(
    vocab_size=len(tok.stoi),
    embed_dim=embed_dim,
    block_size=block_size,
    num_heads=num_heads,
    num_layers=num_layers
)


# Load weights
model.load_state_dict(
    torch.load(
        "checkpoints/gpt_small.pt",
        map_location="cpu"
    )
)

model.eval()


def generate(prompt, max_new_tokens=200, temperature=0.8):

    tokens = tok.encode(prompt) or [0]

    x = torch.tensor(
        [tokens],
        dtype=torch.long
    )

    for _ in range(max_new_tokens):

        with torch.no_grad():

            x_cond = x[:, -block_size:]

            logits = model(x_cond)

            logits = logits[:, -1, :]

            probs = torch.softmax(
                logits / temperature,
                dim=-1
            )

            next_token = torch.multinomial(
                probs,
                num_samples=1
            )

            x = torch.cat(
                [x, next_token],
                dim=1
            )

    return tok.decode(
        x[0].tolist()
    )


if __name__ == "__main__":

    prompt = input("Prompt: ")

    result = generate(
        prompt,
        max_new_tokens=300,
        temperature=0.8
    )

    print("\nGenerated Text:\n")
    print(result)