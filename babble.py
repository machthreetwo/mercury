import random
EDGE='\x00'

def read_stories(path:str) ->list[str]:
    """Return the list of stories in the file, stripped, with empty pieces dropped."""
    f=open(path, encoding="utf-8")
    read=f.read()
    # print([p.strip() for p in text_r.split("<|endoftext|>")])
    story=[]
    for p in read.split("<|endoftext|>"):
        cleaned=p.strip()
        if cleaned !="":
            story.append(cleaned)

    f.close()
    return story
    
def count_bigrams(stories:list[str])->dict[str,dict[str,int]]:
    """Finds out what comes after a particluar string and how many times does it comes."""
    table={}
    for story in stories:
        padded=EDGE+story+EDGE
        for i in range(len(padded)-1):
                cur=padded[i]
                nxt=padded[i+1]
                if cur not in table:
                    table[cur]={}
                table[cur][nxt]=table[cur].get(nxt,0)+1

    return table
    
def sample_next(model,current:str, rng:random.Random)->str:
     """Based on how often each character came after the current one in training, 
     it randomly picks the next character, so more frequent ones get picked more often"""
     row=model[current]
     options=list(row.keys())
     weight=list(row.values())
     roll=rng.choices(options, weights=weight)[0]
     return roll

def babble(model,rng,max_chars:int=500)->str:
     """Generate one story: start from EDGE and keep calling sample_next(),
        stopping when the model picks EDGE or the text reaches max_chars.
        The returned text never contains EDGE."""
     current=EDGE
     out=""

     while (len(out)<max_chars):
          nxt=sample_next(model,current,rng)
          if nxt==EDGE:
               break
          out=out+nxt
          current=nxt

     return out

     


if __name__ =="__main__":
     stories=read_stories("data/TinyStoriesV2-GPT4-valid.txt")
     model=count_bigrams(stories)
     rng=random.Random(0)

     for n in range(1,4):
          print(f"---story {n}---")
          print(babble(model,rng))
# stories=read_stories("data/TinyStoriesV2-GPT4-valid.txt")
# # print(storyf)
# # print('\n',len(storyf))
# model=count_bigrams(stories)
# # print(model["q"])
# # print(sorted(model["q"].items(), key=lambda kv: kv[1], reverse=True)[:5])
# # print(sorted(model[EDGE].items(), key=lambda kv: kv[1], reverse=True)[:5])
# # model = count_bigrams(['ab','b'])  
# # rng = random.Random(0)    
# # counts={}
# # for _ in range(27630):

# #     nxt = sample_next(model, EDGE, rng)
# #     counts[nxt]=counts.get(nxt,0)+1  
# # print(counts)                           
     
# rng = random.Random(0)

# # Check 1: ["ab", "b"] can only give "ab" or "b"
# # t = count_bigrams(["ab", "b"])
# results = set()
# for _ in range(1):
#     results.add(babble(model, rng))
# print(results)                      

# results2 = set()
# for _ in range(1):
#     results2.add(babble(model, rng))
# print("\n",results2)  

# results3 = set()
# for _ in range(1):
#     results3.add(babble(model, rng))
# print("\n",results3)  
#   # expect False
# # print("check 2 includes:", [x for x in ["the cat", "the hat", "that", "t"] if x in results2])
# # print("check 2 all start with t?", all(r.startswith("t") for r in results2))  # expect True

# # # Check 3: max_chars = 0 gives an empty string
# # print("check 3:", repr(babble(t, rng, max_chars=0)))    # expect '' 