import math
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
    """Smoothing function using the add alpha smoothing"""
    row=table.get(current,{})
    top=row.get(nxt,0)
    bottom=sum(row.values())
    return (top+alpha)/(bottom+alpha*vocab_size)


def avg_nll(table, stories:list[str],alpha:float,vocab_size:int)->float:
    """Gives a score to the model, the lower the score, the less surprised the model is.
    Returns the average of −ln(p) over every step of every story"""
    total_surprise=0
    step_count=0
    for s in stories:
        story=EDGE+s+EDGE
        for a in range(len(story)-1):
            cur=story[a]
            nxt=story[a+1]
            p=bigram_prob(table,cur,nxt,alpha,vocab_size)
            if p!=0:
                total_surprise=total_surprise-math.log(p)
                step_count=step_count+1
            else:
                return math.inf

    return total_surprise/step_count       

def to_bits(nats)->float:
    """converts the loss in nats into loss in bits using the formula 
    bits=nats/ln2"""
    bits=nats/math.log(2)
    return bits



if __name__ =="__main__":
    # stories=read_stories("data/TinyStoriesV2-GPT4-valid.txt")
    # train,val=split_train_val(stories)
    # assert len(train)+len(val)==len(stories), "Sum of both the list's len should be equal to the total len"
    # print(len(vocabulary(stories)))
    # voc=vocabulary( stories)
    # print(voc)
    # print(count_bigrams(['ab', 'b']))
    t = count_bigrams(['ab', 'b'])
    # n=avg_nll(t, ['ab', 'b'], 1, 3)
    # print(f"{n} nats")
    # print(f"{to_bits(n)} bits") 
    # print(avg_nll(t, ['ba'], 0, 3))
    import math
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
    """Smoothing function using the add alpha smoothing"""
    row=table.get(current,{})
    top=row.get(nxt,0)
    bottom=sum(row.values())
    return (top+alpha)/(bottom+alpha*vocab_size)


def avg_nll(table, stories:list[str],alpha:float,vocab_size:int)->float:
    """Gives a score to the model, the lower the score, the less surprised the model is.
    Returns the average of −ln(p) over every step of every story"""
    total_surprise=0
    step_count=0
    for s in stories:
        story=EDGE+s+EDGE
        for a in range(len(story)-1):
            cur=story[a]
            nxt=story[a+1]
            p=bigram_prob(table,cur,nxt,alpha,vocab_size)
            if p!=0:
                total_surprise=total_surprise-math.log(p)
                step_count=step_count+1
            else:
                return math.inf

    return total_surprise/step_count       

def to_bits(nats)->float:
    """converts the loss in nats into loss in bits using the formula 
    bits=nats/ln2"""
    bits=nats/math.log(2)
    return bits



if __name__ =="__main__":
    # stories=read_stories("data/TinyStoriesV2-GPT4-valid.txt")
    # train,val=split_train_val(stories)
    # assert len(train)+len(val)==len(stories), "Sum of both the list's len should be equal to the total len"
    # print(len(vocabulary(stories)))
    # voc=vocabulary( stories)
    # print(voc)
    # print(count_bigrams(['ab', 'b']))
    t = count_bigrams(['ab', 'b'])
    # n=avg_nll(t, ['ab', 'b'], 1, 3)
    # print(f"{n} nats")
    # print(f"{to_bits(n)} bits") 
    print(avg_nll(t, ['z'], 0, 3))



