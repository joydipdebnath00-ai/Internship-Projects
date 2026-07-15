with open("Sample.txt","w") as file:
     file.write("Python is easy language" \
     "Python have a huge libraries")

with open("Sample.txt","r") as file:
    text = file.read()     

words = text.split()

count = {}

for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1

for word in sorted(count):
    print(word, ":", count[word]) 