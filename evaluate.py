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
    """returns a sorted list of characters inside the stories with the EDGE"""
    v=set()
    for story in stories:
        for ch in story:
            v.add(ch)
    v.add(EDGE)
    return(sorted(v))

def bigram_prob(table,current:str,nxt:str,alpha:float,vocab_size:int)->float:
    for i in table:
        if i==nxt:
            count=count+1
        else:
            bcount=bcount+1




if __name__ =="__main__":
    # stories=read_stories("data/TinyStoriesV2-GPT4-valid.txt")
    # train,val=split_train_val(stories)
    # assert len(train)+len(val)==len(stories), "Sum of both the list's len should be equal to the total len"
    # print(len(vocabulary(stories)))
    # voc=vocabulary( stories)
    # print(voc)
    print(count_bigrams(['ab', 'b']))
