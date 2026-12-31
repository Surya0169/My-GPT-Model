# GPT from Scratch

![Chat demo](demo.png)

A character-level transformer language model in PyTorch, with a FastAPI server and a React chat interface.

## Model and training
- 6 blocks, 6 heads, embedding size 384, context 256 characters
- 10.8M parameters
- About 19 MB of short children's stories (TinyStories format), 90/10 train/validation split
- AdamW, batch size 32, 3,000 steps, warmup + cosine LR decay, gradient clipping
- MacBook Air (Apple MPS)

## Results
| Step | Train loss | Validation loss |
|-----:|-----------:|----------------:|
| 500 | 1.62 | 1.65 |
| 1000 | 1.23 | 1.25 |
| 2000 | 1.01 | 1.05 |
| 3000 | 0.97 | 1.00 |

## Sample output
Prompt: `Once upon a time`

> Once upon a time there was all and of the woods from the penderful and were happy and everyone happy to go out for birds.

## Run it
Put training text in `data/input.txt`, then:

```bash
pip install -r requirements.txt
python train.py
python generate.py
```

Chat interface, in two terminals:

```bash
uvicorn app:app --reload
```

```bash
cd gpt-chat && npm install && npm run dev
```

## Limitations and next steps
- Character-level model: it continues text and does not answer questions
- Sentences are often incoherent and some words are invented
- Next: compare a BPE tokenizer and different model sizes

## Tokenizer comparison
| Model | Parameters | Bits per character |
|---|---:|---:|
| Character | 10.8M | 1.414 |
| BPE (vocab 2000) | 12.3M | 0.977 |

Measured on the same 200,000 validation characters. Both ran 3,000 steps at batch 32 and context 256 tokens, so the BPE model saw about 3.6x more text. BPE uses the Hugging Face `tokenizers` library.
