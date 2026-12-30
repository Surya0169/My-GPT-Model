import csv
import math
import os
import time

import torch
import torch.nn as nn

from tokenizer import Tokenizer
from dataset import TextDataset
from model import GPT


# Device
device = "mps" if torch.backends.mps.is_available() else "cpu"
print("Using device:", device)
torch.manual_seed(42)


# Load dataset
with open("data/input.txt", "r", encoding="utf-8") as f:
    text = f.read()

tok = Tokenizer(text)
encoded = torch.tensor(tok.encode(text), dtype=torch.long)


# Hyperparameters
block_size = 256
batch_size = 32
embed_dim = 384
learning_rate = 3e-4
max_steps = 3000
warmup_steps = 200
grad_clip = 1.0
eval_every = 500

weights_path = "checkpoints/gpt_small.pt"   # used by app.py and generate.py
resume_path = "checkpoints/resume.pt"       # used to continue training
log_path = "losses.csv"


# Dataset: 90% train, 10% validation
n = int(0.9 * len(encoded))
train_ds = TextDataset(encoded[:n], block_size)
val_ds = TextDataset(encoded[n:], block_size)


# Model, optimizer, loss
model = GPT(
    vocab_size=len(tok.stoi),
    embed_dim=embed_dim,
    block_size=block_size,
    num_heads=6,
    num_layers=6
).to(device)

optimizer = torch.optim.AdamW(model.parameters(), lr=learning_rate)
loss_fn = nn.CrossEntropyLoss()

print(f"Parameters: {sum(p.numel() for p in model.parameters()):,}")


def get_lr(step):
    """Linear warmup, then cosine decay to 10% of the peak."""
    if step < warmup_steps:
        return learning_rate * (step + 1) / warmup_steps
    progress = (step - warmup_steps) / max(1, max_steps - warmup_steps)
    cosine = 0.5 * (1 + math.cos(math.pi * min(progress, 1.0)))
    return learning_rate * (0.1 + 0.9 * cosine)


@torch.no_grad()
def estimate_loss(ds, iters=20):
    model.eval()
    total = 0.0
    for _ in range(iters):
        x, y = ds.get_batch(batch_size)
        logits = model(x.to(device))
        total += loss_fn(logits.flatten(0, 1), y.to(device).flatten()).item()
    model.train()
    return total / iters


def save(next_step):
    torch.save(model.state_dict(), weights_path)
    torch.save(
        {
            "model": model.state_dict(),
            "optimizer": optimizer.state_dict(),
            "step": next_step,
        },
        resume_path,
    )
    print(f"Saved at step {next_step}")


# Resume if a previous run exists
os.makedirs("checkpoints", exist_ok=True)
start_step = 0
if os.path.exists(resume_path):
    state = torch.load(resume_path, map_location=device)
    model.load_state_dict(state["model"])
    optimizer.load_state_dict(state["optimizer"])
    start_step = state["step"]
    print(f"Resuming from step {start_step}")

if not os.path.exists(log_path):
    with open(log_path, "w", newline="") as f:
        csv.writer(f).writerow(["step", "train_loss", "val_loss"])


# Training loop
step = start_step
last_time, last_step = time.time(), start_step

try:
    while step < max_steps:
        for group in optimizer.param_groups:
            group["lr"] = get_lr(step)

        x, y = train_ds.get_batch(batch_size)
        logits = model(x.to(device))
        loss = loss_fn(logits.flatten(0, 1), y.to(device).flatten())

        optimizer.zero_grad()
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), grad_clip)
        optimizer.step()
        step += 1

        if step % 100 == 0:
            speed = (step - last_step) / (time.time() - last_time)
            print(f"Step {step} | Loss: {loss.item():.4f} | {speed:.2f} steps/sec")
            last_time, last_step = time.time(), step

        if step % eval_every == 0 or step == max_steps:
            train_loss = estimate_loss(train_ds)
            val_loss = estimate_loss(val_ds)
            print(f"Step {step} | Train: {train_loss:.4f} | Val: {val_loss:.4f}")
            with open(log_path, "a", newline="") as f:
                csv.writer(f).writerow([step, train_loss, val_loss])
            save(step)
            last_time, last_step = time.time(), step

    print("Training complete!")

except KeyboardInterrupt:
    print("\nStopped by you, saving...")
    save(step)
