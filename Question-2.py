def duplicates(name, price, weight):
    x=[]
    count = 0
    for i in range(len(name)):
        d=[name[i],price[i],weight[i]]
        if d in x:
            count+=1
        else:
            x.append(d)
    return count
name = ["ball", "bat", "glove", "glove", "glove"]
price = [2, 3, 1, 2, 1]
weight = [2, 5, 1, 1, 1]
print(duplicates(name, price, weight))
