"""Compare character and BPE models in bits per character on the same text."""
import math

import torch
import torch.nn.functional as F

from model import GPT
from tokenizer import Tokenizer as CharTokenizer
from train_bpe import Tokenizer, encode, make_model

device = "mps" if torch.backends.mps.is_available() else "cpu"
with open("data/input.txt", "r", encoding="utf-8") as f:
    text = f.read()
sample = text[int(0.9 * len(text)):][:200_000]


@torch.no_grad()
def bits_per_char(model, ids, path):
    model.load_state_dict(torch.load(path, map_location=device))
    model.to(device).eval()
    total = 0.0
    for i in range(0, len(ids) - 1, 256):
        y = ids[i + 1:i + 257].to(device)
        x = ids[i:i + len(y)].unsqueeze(0).to(device)
        total += F.cross_entropy(model(x)[0], y, reduction="sum").item()
    return total / math.log(2) / len(sample)


char_tok = CharTokenizer(text)
char_model = GPT(len(char_tok.stoi), 384, 256, 6, 6)
char_ids = torch.tensor(char_tok.encode(sample), dtype=torch.long)
print(f"Character model: {bits_per_char(char_model, char_ids, 'checkpoints/gpt_small.pt'):.3f} bits/char")

bpe_tok = Tokenizer.from_file("bpe.json")
bpe_ids = encode(bpe_tok, sample)
print(f"BPE model:       {bits_per_char(make_model(bpe_tok), bpe_ids, 'checkpoints/gpt_bpe.pt'):.3f} bits/char")
print(f"Characters per BPE token: {len(sample) / len(bpe_ids):.2f}")
