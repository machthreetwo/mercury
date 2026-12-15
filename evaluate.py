from babble import read_stories,count_bigrams,EDGE

def split_train_val(stories: list[str]) -> tuple[list[str], list[str]]:
    """Splits the data into training and validation data so that the score is honest"""
    train=[]
    val=[]
    for i, s in enumerate(stories):
        if(i%10==0):
            val.append(s)
        else:
            train.append(s)
    
    return train,val

def vocabulary(stories:list[str])->list[str]:
    v=set()
    for story in stories:
        for ch in story:
            v.add(ch)
    v.add(EDGE)
    return(sorted(v))


if __name__ =="__main__":
    stories=read_stories("data/TinyStoriesV2-GPT4-valid.txt")
    train,val=split_train_val(stories)
    assert len(train)+len(val)==len(stories), "Sum of both the list's len should be equal to the total len"
    print(len(vocabulary(stories)))
    voc=vocabulary( stories)
    print(voc)
