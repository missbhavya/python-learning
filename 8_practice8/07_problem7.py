def rem(l, word):
    n = []
    for item in l:
        if not(item == word):
            n.append(item.strip(word))
    return n
       

l = ["bhavya", "garian", "an", "arohi", "khushi"]
print(rem(l, "an"))