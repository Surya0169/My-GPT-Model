from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import torch

from tokenizer import Tokenizer
from model import GPT

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
         "http://localhost:5173",
         "http://127.0.0.1:5173",
         "http://localhost:5174",
         "http://127.0.0.1:5174",
         "http://localhost:5175",
         "http://127.0.0.1:5175",
         "http://localhost:5176",
         "http://127.0.0.1:5176"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Model settings
embed_dim = 384
block_size = 256
num_heads = 6
num_layers = 6

# Load training text
with open("data/input.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Tokenizer
tok = Tokenizer(text)

# Model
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


class Prompt(BaseModel):
    text: str


def generate(prompt, max_new_tokens=200):

    x = torch.tensor(
        [tok.encode(prompt) or [0]],
        dtype=torch.long
    )

    for _ in range(max_new_tokens):

        with torch.no_grad():

            x_cond = x[:, -block_size:]

            logits = model(x_cond)

            logits = logits[:, -1, :]

            probs = torch.softmax(
                logits / 0.8,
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
        x[0, len(tok.encode(prompt) or [0]):].tolist()
    )


@app.get("/")
def home():
    return {
        "message": "GPT Server Running"
    }


@app.post("/generate")
def generate_text(prompt: Prompt):

    result = generate(
        prompt.text
    )

    return {
        "response": result
    }