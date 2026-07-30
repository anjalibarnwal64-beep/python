
def rem(l,word):
    n = []
    for item in l:
        if not(item == word):
            n.append(item.strip(word))
        return n
     

l = ["Harry","Rohan","Shubham","Anjali","harsh"]  

print(rem(l,"harsh"))
