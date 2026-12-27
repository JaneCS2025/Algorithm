

def encode(strs):
    res = ""
    for s in strs:
        res += str(len(s)) + '#' + s
    return res


def decode(strs):
    res = []
    i = 0

    while i < len(strs):
        j=i
        while strs[j] != '#':
            j+=1

        length = int(strs[i:j])
        res.append(strs[j+1 : j+1+length])
        i = j + 1 + length

    return res

print(encode(["hi", "you"])) # input is list encode to -> 2#hi3#you
print(decode("2#hi3#you")) # "2#hi3#you" decode to -> ['hi', 'you']

