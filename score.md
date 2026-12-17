| Chapter | Model | Data | Val bits per symbol | Notes |
|---|---|---|---|---|
| 0 | none | TinyStories V2 valid, 22493387 chars, 27630 stories | – | first look |
| 1 | bigram (chars) | same | – | table has 88 characters; no loss yet |
| 2 | bigram (chars), add-1 smoothing (α=1, V=89) | same file, split: 24867 train / 2763 val (every 10th story) | 3.298 | first real loss: 2.286 nats/char |
