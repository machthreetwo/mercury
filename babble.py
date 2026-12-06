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
    

storyf=read_stories("data/TinyStoriesV2-GPT4-valid.txt")
print(storyf)
print('\n',len(storyf))