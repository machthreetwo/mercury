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

     
     


stories=read_stories("data/TinyStoriesV2-GPT4-valid.txt")
# print(storyf)
# print('\n',len(storyf))
model=count_bigrams(stories)
# print(model["q"])
# print(sorted(model["q"].items(), key=lambda kv: kv[1], reverse=True)[:5])
# print(sorted(model[EDGE].items(), key=lambda kv: kv[1], reverse=True)[:5])
# model = count_bigrams(['ab','b'])  
rng = random.Random(0)    
counts={}
for _ in range(27630):

    nxt = sample_next(model, EDGE, rng)
    counts[nxt]=counts.get(nxt,0)+1  
print(counts)                           
     
    