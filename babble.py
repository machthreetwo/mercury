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
    """Training and the table returned is the model"""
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
    

    
    




# storyf=read_stories("data/TinyStoriesV2-GPT4-valid.txt")
# print(storyf)
# print('\n',len(storyf))
# s=count_bigrams(["ab", "b"])
# print(s)