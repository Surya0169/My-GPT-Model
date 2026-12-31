"""Train the same transformer with a BPE tokenizer instead of characters."""
import csv
import math
import os

import torch
import torch.nn.functional as F
from tokenizers import Tokenizer, decoders, models, pre_tokenizers, trainers

from dataset import TextDataset
from model import GPT

block_size, batch_size = 256, 32
learning_rate, max_steps, warmup_steps = 3e-4, 3000, 200
vocab_size = 2000
tok_path = "bpe.json"
weights_path = "checkpoints/gpt_bpe.pt"
resume_path = "checkpoints/resume_bpe.pt"
log_path = "losses_bpe.csv"


def build_tokenizer(train_text):
    if os.path.exists(tok_path):
        return Tokenizer.from_file(tok_path)
    tok = Tokenizer(models.BPE())
    tok.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
    tok.decoder = decoders.ByteLevel()
    trainer = trainers.BpeTrainer(
        vocab_size=vocab_size,
        special_tokens=["<|endoftext|>"],
        initial_alphabet=pre_tokenizers.ByteLevel.alphabet(),
    )
    tok.train_from_iterator(train_text.splitlines(keepends=True), trainer)
    tok.save(tok_path)
    return tok


def encode(tok, text):
    ids = []
    for part in tok.encode_batch(text.splitlines(keepends=True)):
        ids.extend(part.ids)
    return torch.tensor(ids, dtype=torch.long)


def make_model(tok):
    return GPT(tok.get_vocab_size(), 384, block_size, 6, 6)


def get_lr(step):
    if step < warmup_steps:
        return learning_rate * (step + 1) / warmup_steps
    progress = (step - warmup_steps) / (max_steps - warmup_steps)
    return learning_rate * (0.1 + 0.45 * (1 + math.cos(math.pi * progress)))


def main():
    device = "mps" if torch.backends.mps.is_available() else "cpu"
    torch.manual_seed(42)
    with open("data/input.txt", "r", encoding="utf-8") as f:
        text = f.read()

    # Split by characters, so both models share the same validation text
    n = int(0.9 * len(text))
    tok = build_tokenizer(text[:n])
    print("Encoding data...")
    train_ds = TextDataset(encode(tok, text[:n]), block_size)
    val_ds = TextDataset(encode(tok, text[n:]), block_size)

    model = make_model(tok).to(device)
    print(f"Vocab: {tok.get_vocab_size()} | "
          f"Parameters: {sum(p.numel() for p in model.parameters()):,}")
    optimizer = torch.optim.AdamW(model.parameters(), lr=learning_rate)

    def loss_on(ds):
        x, y = ds.get_batch(batch_size)
        logits = model(x.to(device))
        return F.cross_entropy(logits.flatten(0, 1), y.to(device).flatten())

    os.makedirs("checkpoints", exist_ok=True)
    step = 0
    if os.path.exists(resume_path):
        state = torch.load(resume_path, map_location=device)
        model.load_state_dict(state["model"])
        optimizer.load_state_dict(state["optimizer"])
        step = state["step"]
        print("Resuming from step", step)
    if not os.path.exists(log_path):
        with open(log_path, "w", newline="") as f:
            csv.writer(f).writerow(["step", "val_loss"])

    def save():
        torch.save(model.state_dict(), weights_path)
        torch.save({"model": model.state_dict(),
                    "optimizer": optimizer.state_dict(),
                    "step": step}, resume_path)

    try:
        while step < max_steps:
            for group in optimizer.param_groups:
                group["lr"] = get_lr(step)
            loss = loss_on(train_ds)
            optimizer.zero_grad()
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            optimizer.step()
            step += 1
            if step % 100 == 0:
                print(f"Step {step} | Loss: {loss.item():.4f}")
            if step % 500 == 0:
                model.eval()
                with torch.no_grad():
                    val = sum(loss_on(val_ds).item() for _ in range(20)) / 20
                model.train()
                print(f"Step {step} | Val: {val:.4f}")
                with open(log_path, "a", newline="") as f:
                    csv.writer(f).writerow([step, val])
                save()
        print("Training complete!")
    except KeyboardInterrupt:
        print("\nStopped, saving...")
        save()


if __name__ == "__main__":
    main()
