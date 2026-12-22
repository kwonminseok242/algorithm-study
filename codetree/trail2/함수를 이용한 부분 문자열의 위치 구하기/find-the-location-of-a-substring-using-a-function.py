text = input()
pattern = input()
l = len(pattern)

# Please write your code here.
def find():
    for i,elem in enumerate(text):
        if elem == pattern[0]:
            if text[i:i+l] == pattern:
                return print(i)
            else:
                continue
    return print(-1)

find()
