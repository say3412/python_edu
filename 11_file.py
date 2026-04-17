# file
with open("test.txt", "r+") as f:
    text = f.read()
    print(text)

print("#######")
with open("test1.txt", "r+") as f:
    lines = f.readlines()

    for line in lines:
        print(line)

print('#######')
text = "안녕하세요. \n 파이썬 입니다. \n 반갑습니다."
with open('test1.txt', 'w') as f:
    f.write(text)

texts = ["안녕하세요.", "파이썬입니다.", "반갑습니다."]
with open('test1.txt', 'a') as f:
    f.writelines(texts)
