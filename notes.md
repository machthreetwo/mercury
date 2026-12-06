TinyStoies: A dataset of millions of short stories that only use words a 3 year old knows(How small can a language model be and still write proper English)

**wget -P data https://huggingface.co/datasets/roneneldan/TinyStories/resolve/main/
TinyStoriesV2-GPT4-valid.txt**

wget :command line downloader -P data tells to save in the data direc

First look": 
1. "The file begins mid-story; story 0 is a fragment."
2. first 600 chars: b[0:600]
3. total charracters: 22493387 (len(b))
4. no of times <|endoftext|> appears =27630 q.count("<|endoftext|>")
5. <|endoftext|> = no. of stories